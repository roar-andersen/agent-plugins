"""Kildevakt for EHDS-skillen. Bare Python-standardbiblioteket (3.10+).

Kommandoer:
  status            Hva står for tur: kilder etter takt, kalender, ledetråder, kunnskapsdato.
  sjekk-eu          Nye rettsakter og rettelser (Cellar SPARQL) og EHDS-initiativer (Have your say).
  sjekk-stortinget  Saker på Stortinget som gjelder helsedataområdet.
  hent URL          Last ned til en midlertidig mappe utenfor repoet, beregn SHA-256 og trekk ut tekst.
  marker ID         Registrer en kontroll i den lokale tilstandsfila (aldri i repoet).
  valider           Kontroller kildevakt.json mot kilderegisteret.

status, sjekk-eu, sjekk-stortinget, hent og valider skriver ingenting i pluginen.
"""
from __future__ import annotations

import argparse
from datetime import date, timedelta
import hashlib
import html.parser
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

SKILL_DIR = Path(__file__).resolve().parents[1]
PLUGIN_DIR = SKILL_DIR.parents[1]
LOOKUP = SKILL_DIR / 'lookup'
WATCH_FILE = LOOKUP / 'kildevakt.json'
BASIS_FILE = LOOKUP / 'knowledge-basis.json'

EHDS_CELEX = '32025R0327'
SPARQL = 'https://publications.europa.eu/webapi/rdf/sparql'
HYS_SEARCH = ('https://ec.europa.eu/info/law/better-regulation/brpapi/searchInitiatives'
              '?text=European%20Health%20Data%20Space&size=100&language=EN')
# Detaljoppslag med planlagt vedtaksperiode (plannedPeriod) per publikasjon.
HYS_DETAILS = 'https://ec.europa.eu/info/law/better-regulation/brpapi/groupInitiatives/{id}'
STORTINGET_SESJONER = 'https://data.stortinget.no/eksport/sesjoner'
STORTINGET_SAKER = 'https://data.stortinget.no/eksport/saker?sesjonid={sesjon}'
# Nettstedene avviser ofte forespørsler uten nettleserlignende User-Agent.
USER_AGENT = 'Mozilla/5.0 (kompatibel; ehds-kildevakt)'
# De fleste svar kommer innen sekunder. SPARQL og Stortingets eksport kan bruke opptil et halvt minutt.
TIMEOUT = 60
# Kalenderhendelser så mange dager fram vises sammen med passerte.
CALENDAR_HORIZON_DAYS = 30
CALENDAR_KINDS = {'frist', 'periode', 'ikrafttredelse', 'hendelse'}
METHODS = {'cellar-sparql', 'hys-api', 'stortinget-api', 'lovdata', 'web', 'webfetch', 'search'}
STORTINGET_TERMS = ('helsedataområde', 'helsedataforordning', 'ehds', 'helseregisterlov', 'helsedata')


def read_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def parse_day(value):
    try:
        return date.fromisoformat(value) if value else None
    except ValueError:
        return None


def calendar_start(value):
    """Første dag hendelsen gjelder: ÅÅÅÅ-MM-DD, eller ÅÅÅÅ-MM (passert når måneden har begynt)."""
    if not value:
        return None
    if re.fullmatch(r'\d{4}-\d{2}', value):
        return parse_day(value + '-01')
    return parse_day(value)


def day_argument(value: str) -> date:
    day = parse_day(value)
    if day is None:
        raise argparse.ArgumentTypeError(f'ugyldig dato {value!r}, bruk ÅÅÅÅ-MM-DD')
    return day


def default_state_path() -> Path:
    if os.name == 'nt' and os.environ.get('LOCALAPPDATA'):
        base = Path(os.environ['LOCALAPPDATA'])
    else:
        base = Path(os.environ.get('XDG_STATE_HOME') or Path.home() / '.local' / 'state')
    return base / 'ehds-plugin' / 'kildevakt-status.json'


def inside_plugin_or_repo(path: Path) -> bool:
    resolved = path.resolve()
    roots = [PLUGIN_DIR]
    repo = PLUGIN_DIR.parents[1]
    if (repo / '.git').exists():
        roots.append(repo)
    return any(resolved == root or resolved.is_relative_to(root) for root in roots)


def load_state(path: Path) -> dict:
    if path.exists():
        try:
            return read_json(path)
        except (OSError, json.JSONDecodeError) as error:
            print(f'Advarsel: kunne ikke lese tilstandsfila {path}: {error}. Bruker bare kildevakt.json.', file=sys.stderr)
    return {'sources': {}}


def fetch(url: str, accept: str | None = None) -> bytes:
    headers = {'User-Agent': USER_AGENT}
    if accept:
        headers['Accept'] = accept
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return response.read()


# ---------------------------------------------------------------- status

def due_sources(watch: dict, state: dict, today: date):
    rows = []
    for source in watch['sources']:
        local = state.get('sources', {}).get(source['id'], {})
        checks = [parse_day(source.get('lastSuccessfulCheck')), parse_day(local.get('lastSuccessfulCheck'))]
        last = max((d for d in checks if d), default=None)
        due = last + timedelta(days=source['cadenceDays']) if last else None
        if due is None or due <= today:
            rows.append((source, last, due, local))
    return rows


def pending_findings(watch: dict, state: dict):
    """Det som er sett i lokale kontroller, men ikke ført i kildevakt.json. Vises uansett takt til det er innarbeidet."""
    rows = []
    for source in watch['sources']:
        local = state.get('sources', {}).get(source['id'], {})
        seen, checked = local.get('lastSeen'), parse_day(local.get('lastSuccessfulCheck'))
        repo = parse_day(source.get('lastSuccessfulCheck'))
        if seen and seen != source.get('lastSeen') and checked and (repo is None or checked >= repo):
            rows.append({'id': source['id'], 'name': source['name'], 'seen': seen, 'checkedAt': checked.isoformat()})
    return rows


def calendar_items(watch: dict, today: date):
    """Gir (passert, i dag, kommer, ukjent). Frister og perioder løper ut dagen og er passert først dagen etter."""
    horizon = today + timedelta(days=CALENDAR_HORIZON_DAYS)
    passed, due_today, coming, unknown = [], [], [], []
    for item in watch.get('calendar', []):
        start = calendar_start(item.get('date'))
        if start is None:
            unknown.append(item)
        elif start == today and item.get('kind') in ('frist', 'periode'):
            due_today.append(item)
        elif start <= today:
            passed.append(item)
        elif start <= horizon:
            coming.append(item)
    return passed, due_today, coming, unknown


def knowledge_age(today: date):
    if not BASIS_FILE.exists():
        return None
    basis = read_json(BASIS_FILE)
    knowledge = parse_day(basis.get('knowledgeDate'))
    if not knowledge:
        return None
    age = (today - knowledge).days
    return {'knowledgeDate': knowledge.isoformat(), 'ageDays': age,
            'staleAfterDays': basis.get('staleAfterDays'), 'stale': age > basis.get('staleAfterDays', 90)}


def command_status(args) -> int:
    watch = read_json(WATCH_FILE)
    state_path = Path(args.tilstand) if args.tilstand else default_state_path()
    state = load_state(state_path)
    today = args.idag or date.today()
    pending = pending_findings(watch, state)
    due = due_sources(watch, state, today)
    passed, due_today, coming, unknown = calendar_items(watch, today)
    age = knowledge_age(today)
    if args.json:
        print(json.dumps({
            'today': today.isoformat(), 'stateFile': str(state_path) if state_path.exists() else None,
            'knowledge': age,
            'dueSources': [{'id': s['id'], 'name': s['name'], 'entry': s['entry'], 'method': s['method'],
                            'lookFor': s['lookFor'], 'lastSuccessfulCheck': last.isoformat() if last else None,
                            'dueSince': due.isoformat() if due else None} for s, last, due, _ in due],
            'pendingFindings': pending,
            'calendarPassed': passed, 'calendarToday': due_today, 'calendarComing': coming, 'calendarUnknown': unknown,
            'leads': watch.get('leads', []),
        }, ensure_ascii=False, indent=2))
        return 0
    print(f'Kildevakt per {today.isoformat()}')
    if state_path.exists():
        print(f'Lokal tilstand: {state_path}')
    if age:
        flag = ' – ELDRE ENN GRENSEN, full gjennomgang trengs' if age['stale'] else ''
        print(f"Kunnskapsdato {age['knowledgeDate']} ({age['ageDays']} dager, grense {age['staleAfterDays']}){flag}")
    print(f'\nKilder som står for tur: {len(due)} av {len(watch["sources"])}')
    for source, last, due_date, local in due:
        when = f'sist vellykket {last.isoformat()}' if last else 'aldri sjekket'
        failed = f", siste forsøk {local['lastAttemptedAt']} mislyktes" if local.get('lastAttemptedAt') and local.get('lastAttemptedAt') != local.get('lastSuccessfulCheck') else ''
        print(f"  {source['id']:<6} [{source['method']}] {source['name']} ({when}{failed})")
        print(f"         {source['entry']}")
        print(f"         Se etter: {source['lookFor']}")
    print(f'\nSett lokalt, ikke ført i kildevakt.json: {len(pending)}')
    for row in pending:
        print(f"  {row['id']} ({row['checkedAt']}): {row['seen']}")
    print(f'\nKalender, i dag (løper ut dagen, sjekk utfallet i morgen): {len(due_today)}')
    for item in due_today:
        print(f"  {item['date']}: {item['event']} -> {item['check']}")
    print(f'Kalender, passert (sjekk utfallet): {len(passed)}')
    for item in passed:
        print(f"  {item['date']}: {item['event']} -> {item['check']}")
    print(f'Kalender, neste {CALENDAR_HORIZON_DAYS} dager: {len(coming)}')
    for item in coming:
        days = (calendar_start(item['date']) - today).days
        warning = 'FRIST ' if item.get('kind') == 'frist' else ''
        print(f"  {warning}{item['date']} (om {days} dager): {item['event']}")
    print(f'Kalender, ukjent dato (sjekk hver gang): {len(unknown)}')
    for item in unknown:
        print(f"  {item['event']} -> {item['check']}")
    leads = watch.get('leads', [])
    print(f'\nÅpne ledetråder: {len(leads)}')
    for lead in leads:
        print(f"  {lead['id']}: {lead['lead']} ({lead['where']})")
    return 0


# ---------------------------------------------------------------- sjekk-eu

SPARQL_QUERY = """PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
SELECT DISTINCT ?celex ?rel ?date ?title WHERE {
  ?base cdm:resource_legal_id_celex "%s"^^<http://www.w3.org/2001/XMLSchema#string> .
  ?w ?rel ?base .
  FILTER(?rel IN (cdm:resource_legal_based_on_resource_legal, cdm:resource_legal_corrects_resource_legal,
                  cdm:resource_legal_amends_resource_legal, cdm:resource_legal_implements_resource_legal))
  ?w cdm:resource_legal_id_celex ?celex .
  OPTIONAL { ?w cdm:work_date_document ?date }
  OPTIONAL { ?e cdm:expression_belongs_to_work ?w ;
               cdm:expression_uses_language <http://publications.europa.eu/resource/authority/language/ENG> ;
               cdm:expression_title ?title }
} ORDER BY ?date"""


def eu_acts():
    url = SPARQL + '?' + urllib.parse.urlencode({'query': SPARQL_QUERY % EHDS_CELEX})
    data = json.loads(fetch(url, 'application/sparql-results+json'))
    acts = {}
    for row in data['results']['bindings']:
        celex = row['celex']['value']
        acts[celex] = {'celex': celex, 'relation': row['rel']['value'].rsplit('#', 1)[-1],
                       'date': row.get('date', {}).get('value'),
                       'title': ' '.join(row.get('title', {}).get('value', '').split())}
    return acts


def hys_initiatives():
    """Gir (initiativer, full dekning). Dekningen er ufullstendig når svaret er avkortet."""
    data = json.loads(fetch(HYS_SEARCH, 'application/json'))
    result = {}
    page = data['initiativeResultDtoPage']
    for item in page['content']:
        statuses = item.get('currentStatuses') or [{}]
        # Et initiativ kan ha flere publikasjoner. En åpen høring går foran.
        status = next((s for s in statuses if s.get('receivingFeedbackStatus') == 'OPEN'), statuses[0])
        key = str(item['id']).split('.')[0]
        result[key] = {'title': ' '.join((item.get('shortTitle') or '').split()),
                       'status': status.get('receivingFeedbackStatus'),
                       'feedbackEnd': (status.get('feedbackEndDate') or '')[:10].replace('/', '-') or None}
    complete = page.get('last', True) and page.get('totalElements', len(result)) <= len(result)
    return result, complete


def hys_planned_period(initiative: str):
    data = json.loads(fetch(HYS_DETAILS.format(id=initiative), 'application/json'))
    return next((p['plannedPeriod'] for p in reversed(data.get('publications', [])) if p.get('plannedPeriod')), None)


FETCH_ERRORS = (urllib.error.URLError, TimeoutError, KeyError, TypeError, json.JSONDecodeError)


def command_sjekk_eu(args) -> int:
    watch = read_json(WATCH_FILE)
    known = watch.get('known', {})
    report = {'eurLex': None, 'haveYourSay': None, 'errors': []}
    try:
        acts = eu_acts()
        known_acts = set(known.get('eurlexBasedOn', [])) | set(known.get('eurlexCorrigenda', []))
        report['eurLex'] = {'total': len(acts), 'new': [a for c, a in acts.items() if c not in known_acts],
                            'missing': sorted(known_acts - set(acts))}
    except FETCH_ERRORS as error:
        report['errors'].append(f'Cellar SPARQL: {error}')
    try:
        initiatives, complete = hys_initiatives()
        known_hys = known.get('hysInitiatives', {})
        new = {k: v for k, v in initiatives.items() if k not in known_hys}
        changed = {k: {'før': known_hys[k], 'nå': v} for k, v in initiatives.items()
                   if k in known_hys and (known_hys[k].get('status'), known_hys[k].get('feedbackEnd'))
                   != (v['status'], v['feedbackEnd'])}
        report['haveYourSay'] = {'total': len(initiatives), 'new': new, 'changed': changed,
                                 'missing': sorted(set(known_hys) - set(initiatives)), 'periodChanged': {},
                                 'open': {k: v for k, v in initiatives.items() if v['status'] == 'OPEN'}}
        if not initiatives:
            report['errors'].append('Have your say: tomt svar. Ingen initiativer er kontrollert')
        elif not complete:
            report['errors'].append(f'Have your say: avkortet svar, bare {len(initiatives)} initiativer er kontrollert')
        for key, item in known_hys.items():
            if 'plannedPeriod' not in item or key not in initiatives:
                continue
            try:
                period = hys_planned_period(key)
            except FETCH_ERRORS as error:
                report['errors'].append(f'Have your say {key}, planlagt periode: {error}')
                continue
            if period != item['plannedPeriod']:
                report['haveYourSay']['periodChanged'][key] = {'før': item['plannedPeriod'], 'nå': period}
    except FETCH_ERRORS as error:
        report['errors'].append(f'Have your say: {error}')
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        if report['eurLex']:
            e = report['eurLex']
            print(f"Cellar: {e['total']} rettsakter som bygger på, retter eller endrer {EHDS_CELEX}.")
            for act in e['new']:
                print(f"  NY: {act['celex']} ({act['relation']}, {act['date']}) {act['title']}")
            for celex in e['missing']:
                print(f'  Kjent, men ikke i svaret: {celex}')
            if not e['new']:
                print('  Ingen nye.')
        if report['haveYourSay']:
            h = report['haveYourSay']
            print(f"Have your say: {h['total']} EHDS-initiativer.")
            for key, item in h['new'].items():
                print(f"  NY: {key} {item['title']} ({item['status']}, frist {item['feedbackEnd']})")
            for key, item in h['changed'].items():
                print(f"  ENDRET: {key} {item['nå']['title']}: {item['før'].get('status')} -> {item['nå']['status']}, "
                      f"frist {item['før'].get('feedbackEnd')} -> {item['nå']['feedbackEnd']}")
            for key, item in h['periodChanged'].items():
                print(f"  ENDRET PLAN: {key}: {item['før']} -> {item['nå']}")
            for key in h['missing']:
                print(f'  Kjent, men ikke i svaret: {key}')
            for key, item in h['open'].items():
                print(f"  ÅPEN HØRING: {key} {item['title']} (frist {item['feedbackEnd']})")
            hys_ok = not any(e.startswith('Have your say') for e in report['errors'])
            if hys_ok and not any(h[k] for k in ('new', 'changed', 'missing', 'periodChanged')):
                print('  Ingen nye eller endrede.')
        for error in report['errors']:
            print(f'IKKE SJEKKET – {error}')
    return 1 if report['errors'] else 0


# ---------------------------------------------------------------- sjekk-stortinget

def stortinget_saker(sesjon: str):
    root = ET.fromstring(fetch(STORTINGET_SAKER.format(sesjon=sesjon), 'application/xml'))
    namespace = root.tag.split('}')[0] + '}' if root.tag.startswith('{') else ''
    for sak in root.iter(namespace + 'sak'):
        fields = {child.tag.replace(namespace, ''): (child.text or '') for child in sak}
        yield fields


def current_session() -> str:
    root = ET.fromstring(fetch(STORTINGET_SESJONER, 'application/xml'))
    namespace = root.tag.split('}')[0] + '}' if root.tag.startswith('{') else ''
    session = root.findtext(f'{namespace}innevaerende_sesjon/{namespace}id')
    if not session:
        raise ValueError('fant ikke inneværende sesjon i sesjonslisten')
    return session


def command_sjekk_stortinget(args) -> int:
    watch = read_json(WATCH_FILE)
    known = set(watch.get('known', {}).get('stortingetSaker', []))
    try:
        sesjon = args.sesjon or current_session()
        hits, total = [], 0
        for sak in stortinget_saker(sesjon):
            total += 1
            text = ' '.join([sak.get('tittel', ''), sak.get('korttittel', '')]).lower()
            # Kjente saker følges etter ID, også når tittelen ikke har søkeordene.
            if sak.get('id') in known or any(term in text for term in STORTINGET_TERMS):
                hits.append(sak)
        if not total:
            raise ValueError(f'tom saksliste for {sesjon}')
    except (urllib.error.URLError, TimeoutError, ET.ParseError, ValueError) as error:
        print(f'IKKE SJEKKET – Stortingets åpne data: {error}')
        return 1
    if args.json:
        print(json.dumps([{'id': s.get('id'), 'tittel': s.get('tittel'), 'status': s.get('status'),
                           'type': s.get('type'), 'kjent': s.get('id') in known} for s in hits],
                         ensure_ascii=False, indent=2))
        return 0
    missing = sorted(known - {s.get('id') for s in hits})
    print(f'Stortinget {sesjon}: {len(hits)} av {total} saker er kjente eller har {", ".join(STORTINGET_TERMS)} i tittelen.')
    print('  Søket ser bare på titler. Se også på høringssiden og sidene til departementet.')
    for key in missing:
        print(f'  Kjent, men ikke i sesjonens liste: {key}')
    for sak in hits:
        flag = '' if sak.get('id') in known else 'NY: '
        print(f"  {flag}{sak.get('id')} [{sak.get('status')}] {sak.get('korttittel') or sak.get('tittel')}")
    return 0


# ---------------------------------------------------------------- hent

class _Text(html.parser.HTMLParser):
    BLOCK = {'p', 'div', 'tr', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'br', 'table', 'section', 'article'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style', 'nav', 'footer'):
            self.skip += 1
        if tag in self.BLOCK:
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style', 'nav', 'footer') and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def html_to_text(raw: bytes) -> str:
    parser = _Text()
    parser.feed(raw.decode('utf-8', errors='replace'))
    text = re.sub(r'[ \t\xa0]+', ' ', ''.join(parser.parts))
    return re.sub(r'\n\s*\n+', '\n\n', text).strip() + '\n'


def pdf_to_text(path: Path):
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError:
        return None
    reader = PdfReader(str(path))
    return ''.join(f'===== SIDE {n} =====\n{page.extract_text() or ""}\n' for n, page in enumerate(reader.pages, 1))


def command_hent(args) -> int:
    target = Path(args.ut) if args.ut else Path(tempfile.mkdtemp(prefix='ehds-kilde-'))
    if inside_plugin_or_repo(target):
        print(f'Avvist: {target} ligger i pluginen eller repoet. Kildekopier skal ikke legges der.')
        return 2
    target.mkdir(parents=True, exist_ok=True)
    try:
        raw = fetch(args.url, args.accept)
    except (urllib.error.URLError, TimeoutError) as error:
        print(f'IKKE HENTET – {args.url}: {error}. Prøv agentens nettverktøy eller en nettleser.')
        return 1
    name = re.sub(r'[^A-Za-z0-9._-]+', '_', urllib.parse.urlparse(args.url).path.rsplit('/', 1)[-1]) or 'dokument'
    is_pdf = raw[:5] == b'%PDF-'
    if is_pdf and not name.lower().endswith('.pdf'):
        name += '.pdf'
    path = target / name
    path.write_bytes(raw)
    print(f'Lagret: {path}\nStørrelse: {len(raw)} byte\nSHA-256: {hashlib.sha256(raw).hexdigest()}')
    text_path = path.with_suffix(path.suffix + '.txt')
    if is_pdf:
        text = pdf_to_text(path)
        if text is None:
            print('Tekstuttrekk krever pypdf. Kjør for eksempel:\n'
                  f'  uvx --with pypdf python -I {Path(__file__).resolve()} hent "{args.url}" --ut {target}')
            return 0
    else:
        text = html_to_text(raw)
    text_path.write_text(text, encoding='utf-8')
    print(f'Tekst: {text_path}')
    return 0


# ---------------------------------------------------------------- marker

def command_marker(args) -> int:
    watch = read_json(WATCH_FILE)
    ids = {s['id'] for s in watch['sources']}
    if args.id not in ids:
        print(f'Ukjent kilde-ID {args.id}. Kjente: {", ".join(sorted(ids))}')
        return 2
    path = Path(args.tilstand) if args.tilstand else default_state_path()
    if inside_plugin_or_repo(path):
        print(f'Avvist: tilstandsfila skal ligge utenfor pluginen og repoet, ikke i {path}.')
        return 2
    state = load_state(path)
    entry = state.setdefault('sources', {}).setdefault(args.id, {})
    today = (args.idag or date.today()).isoformat()
    if args.innarbeidet:
        if entry.pop('lastSeen', None) is None:
            print(f'{args.id}: ingen ventende funn i {path}')
            return 0
        path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'{args.id}: funnet er merket som innarbeidet i {path}')
        return 0
    entry['lastAttemptedAt'] = today
    if args.resultat == 'ok':
        entry['lastSuccessfulCheck'] = today
        if args.sett:
            entry['lastSeen'] = args.sett
    elif args.sett:
        entry['lastError'] = args.sett
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{args.id}: {args.resultat} {today} registrert i {path}')
    return 0


# ---------------------------------------------------------------- valider

def validate_watch(watch: dict, basis_ids: set[str]) -> list[str]:
    errors = []
    seen = set()
    for source in watch.get('sources', []):
        sid = source.get('id')
        for key in ('id', 'group', 'name', 'sourceIds', 'entry', 'method', 'lookFor', 'cadenceDays',
                    'lastSeen', 'lastSuccessfulCheck'):
            if key not in source:
                errors.append(f'{sid}: mangler {key}')
        if sid in seen:
            errors.append(f'{sid}: ID brukt flere ganger')
        seen.add(sid)
        if source.get('method') not in METHODS:
            errors.append(f'{sid}: ukjent metode {source.get("method")}')
        if not isinstance(source.get('cadenceDays'), int) or source.get('cadenceDays', 0) < 1:
            errors.append(f'{sid}: cadenceDays må være et positivt heltall')
        if source.get('lastSuccessfulCheck') and not parse_day(source['lastSuccessfulCheck']):
            errors.append(f'{sid}: ugyldig dato i lastSuccessfulCheck')
        if source.get('method') != 'search' and not str(source.get('entry', '')).startswith(('https://', 'http://data.europa.eu/', 'http://publications.europa.eu/')):
            errors.append(f'{sid}: inngangen må være en offentlig adresse')
        for ref in source.get('sourceIds', []):
            if ref not in basis_ids:
                errors.append(f'{sid}: kilde-ID {ref} finnes ikke i knowledge-basis.json')
    for item in watch.get('calendar', []):
        if item.get('date') is not None and calendar_start(item['date']) is None:
            errors.append(f"Kalender: ugyldig dato {item['date']}")
        if item.get('kind') not in CALENDAR_KINDS:
            errors.append(f"Kalender: kind må være en av {', '.join(sorted(CALENDAR_KINDS))} i {item.get('event')}")
        for key in ('event', 'check'):
            if not item.get(key):
                errors.append(f'Kalender: mangler {key} i {item}')
    lead_ids = [lead.get('id') for lead in watch.get('leads', [])]
    if len(lead_ids) != len(set(lead_ids)):
        errors.append('Ledetråder: ID brukt flere ganger')
    if not watch.get('searchTopics'):
        errors.append('searchTopics mangler')
    text = json.dumps(watch, ensure_ascii=False)
    if re.search(r'[A-Za-z]:\\\\|/home/|/Users/|/share/', text):
        errors.append('Lokale filstier skal ikke stå i kildevakt.json')
    return errors


def command_valider(args) -> int:
    watch = read_json(WATCH_FILE)
    basis_ids = {s['id'] for s in read_json(BASIS_FILE)['sources']} if BASIS_FILE.exists() else set()
    errors = validate_watch(watch, basis_ids)
    for error in errors:
        print(f'FEIL: {error}')
    if not errors:
        print(f"kildevakt.json OK: {len(watch['sources'])} kilder, {len(watch.get('calendar', []))} kalenderhendelser, "
              f"{len(watch.get('leads', []))} ledetråder, {len(watch['searchTopics'])} søketemaer.")
    return 1 if errors else 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    status = sub.add_parser('status')
    status.add_argument('--idag', type=day_argument, help='Dato å regne fra (ÅÅÅÅ-MM-DD). Standard: i dag')
    status.add_argument('--tilstand', help='Lokal tilstandsfil. Standard: ' + str(default_state_path()))
    status.add_argument('--json', action='store_true')
    eu = sub.add_parser('sjekk-eu')
    eu.add_argument('--json', action='store_true')
    storting = sub.add_parser('sjekk-stortinget')
    storting.add_argument('--sesjon', help='For eksempel 2026-2027. Standard: inneværende sesjon fra Stortingets sesjonsliste')
    storting.add_argument('--json', action='store_true')
    hent = sub.add_parser('hent')
    hent.add_argument('url')
    hent.add_argument('--ut', help='Mappe utenfor repoet. Standard: ny midlertidig mappe')
    hent.add_argument('--accept', help='Accept-header, f.eks. application/xhtml+xml for Cellar')
    marker = sub.add_parser('marker')
    marker.add_argument('id')
    marker.add_argument('--resultat', choices=('ok', 'feil'), default='ok')
    marker.add_argument('--sett', help='Hva som ble sett (ok) eller feilmeldingen (feil)')
    marker.add_argument('--innarbeidet', action='store_true', help='Funnet er ført i repoet og skal ikke lenger vises som ventende')
    marker.add_argument('--idag', type=day_argument)
    marker.add_argument('--tilstand')
    sub.add_parser('valider')
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(errors='replace')  # Omdirigert utskrift på Windows bruker ofte cp1252.
    handlers = {'status': command_status, 'sjekk-eu': command_sjekk_eu, 'sjekk-stortinget': command_sjekk_stortinget,
                'hent': command_hent, 'marker': command_marker, 'valider': command_valider}
    return handlers[args.command](args)


if __name__ == '__main__':
    sys.exit(main())
