"""Kontroll av EHDS-kunnskapsgrunnlaget. Bare Python-standardbiblioteket (3.10+).

  python scripts/valider.py          Kontroller alt. Avslutter med kode 1 ved feil.
  python scripts/valider.py skriv    Oppdater avledede felt: usedIn, references i paastander.json og knowledge-index.json.
  python scripts/valider.py hash ORD Skriv SHA-256 for et internt navn som skal sperres (FORBIDDEN_TERM_HASHES).

Kontrollene: kildemerker og påstands-ID-er i referansene finnes i registrene, påstandene har gyldige
statusfelt og kilder, kildevakten peker på registrerte kilder, modell.json er generert fra gjeldende
LikeC4-filer, og ingen fil i pluginen har lokale stier, linjehenvisninger eller interne navn.
Funn i delingskontrollen skrives bare med kategori, fil og linje, fordi CI-loggen er offentlig.
"""
from __future__ import annotations

from datetime import date
import hashlib
import json
from pathlib import Path
import re
import sys

SKILL_DIR = Path(__file__).resolve().parents[1]
PLUGIN_DIR = SKILL_DIR.parents[1]
LOOKUP = SKILL_DIR / 'lookup'
REFERENCES = SKILL_DIR / 'references'
BASIS_FILE = LOOKUP / 'knowledge-basis.json'
INDEX_FILE = LOOKUP / 'knowledge-index.json'
CLAIMS_FILE = LOOKUP / 'paastander.json'
WATCH_FILE = LOOKUP / 'kildevakt.json'
MODEL_FILE = LOOKUP / 'modell.json'

DECISION = {'Gjeldende', 'Besluttet', 'Forslag', 'Plan', 'Åpent'}
IMPLEMENTATION = {'I bruk', 'Delvis innført', 'Under utvikling', 'Må etableres', 'Uavklart'}
ACT = {'Utkast', 'På høring', 'Vedtatt', 'I kraft', 'Anvendelig'}
EVIDENCE = {'Kilde', 'Tolkning'}
SCOPE = {'EU', 'EØS', 'Norge'}
KINDS = {'rettsakt', 'gjennomforingsrettsakt', 'delegert-rettsakt', 'utkast', 'rettelse', 'lov', 'forskrift',
         'proposisjon', 'horingsnotat', 'horingssvar', 'tildelingsbrev', 'radsdokument', 'teknisk-dokument',
         'prosjektleveranse', 'rapport', 'dokument', 'nettside', 'datasett'}

SOURCE_ID = r'[A-Z0-9][A-Z0-9]*(?:[.-][A-Z0-9]+)*'
# Kildemerke: [ID plassering] eller [ID plassering; ID plassering]. Ikke Markdown-lenker ([tekst](url)).
SOURCE_MARK = re.compile(r'\[(' + SOURCE_ID + r')((?:[ ,][^\]\n]*)?)\](?!\()')
CLAIM_ID = re.compile(r'(?<![\w-])((?:EU|NO)-[A-Z]{2,6}-\d{3})(?![\w-])')
CLAIM_ID_FORMAT = re.compile(r'(?:EU|NO)-[A-Z]{2,6}-\d{3}')
# Filer som beskriver reglene og derfor kan nevne eksempler på ID-er. Unntaket gjelder bare oppslag av
# kildemerker og påstands-ID-er, ikke delingskontrollen.
META_FILES = ('00-kilder-merking-og-deling.md', '20-oppdatering-av-kunnskapsgrunnlaget.md')

# Interne navn som ikke skal finnes i den offentlige pluginen, lagret som SHA-256 av små bokstaver.
# Navnene står ikke i klartekst, så sperren avslører ikke det den beskytter. Både enkeltord og
# ord med skråstrek (som eier/repo) sjekkes. Ny verdi: python scripts/valider.py hash ORD
FORBIDDEN_TERM_HASHES = {
    'f2393d8cf9c0fe876402cdccaaab90d289153650142b3a31f77b1b989a35fed3': 'internt kallenavn',
    'ab8835a6b4edff5dac284124b842c3f89b4a2c4aa3bd8df1671e7ce8ca6f015f': 'internt kallenavn',
    '0459d206924876827746c8fea706d3d6a9b5192d3608864b92f9d931f344ca1c': 'privat repo',
    '4684edf71ae2e56844ab1fb44256f2263a3fc6ca1ad4bf372af3e7e1255cbbb5': 'privat repo',
}
TERM = re.compile(r'[\w-]+(?:/[\w-]+)?')

# Mønstre som ikke skal finnes i den offentlige pluginen. Se references/00-kilder-merking-og-deling.md.
FORBIDDEN = [
    (re.compile(r'(?i)[a-z]:[\\/]+(?:users|brukere)\b|/(?:home|users|share)/[a-z]|%(?:LOCAL)?APPDATA%|%USERPROFILE%'), 'lokal filsti'),
    (re.compile(r'\b(?:l|linje)\.? ?\d{2,}(?:[–-]\d+)?\b(?! ?(?:kroner|mill))'), 'linjehenvisning til lokalt tekstuttrekk'),
    (re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,}'), 'e-postadresse'),
]
TEXT_SUFFIXES = {'.md', '.json', '.c4', '.py', '.yaml', '.yml', '.txt'}
SKIP_PARTS = {'results', '__pycache__'}


def term_hash(term: str) -> str:
    return hashlib.sha256(term.lower().encode('utf-8')).hexdigest()


def term_hits(text: str, hashes: dict[str, str] | None = None):
    """Gir (treff, merkelapp) for ord i teksten som har en sperret hash. Ord med skråstrek eller bindestrek sjekkes også delt."""
    hashes = FORBIDDEN_TERM_HASHES if hashes is None else hashes
    for match in TERM.finditer(text):
        word = match.group(0)
        for candidate in (word, *re.split(r'[/-]', word)):
            label = hashes.get(term_hash(candidate))
            if label:
                yield match, label
                break


def read_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def is_date(value) -> bool:
    try:
        date.fromisoformat(value)
    except (TypeError, ValueError):
        return False
    return True


def reference_texts() -> dict[str, str]:
    return {f'references/{p.name}': p.read_text(encoding='utf-8') for p in sorted(REFERENCES.glob('*.md'))}


def content_texts() -> dict[str, str]:
    """Filer der kildemerker og påstands-ID-er brukes faglig."""
    texts = reference_texts()
    for path in sorted((SKILL_DIR / 'assets').glob('*.md')):
        texts[f'assets/{path.name}'] = path.read_text(encoding='utf-8')
    texts['SKILL.md'] = (SKILL_DIR / 'SKILL.md').read_text(encoding='utf-8')
    return texts


def cited_articles(text: str) -> set[int]:
    """Artikler i EHDS det vises til. Kilde-ID-en videreføres i sammensatte merker: «EHDS art. 67 nr. 3; art. 68 nr. 8»."""
    found = set()
    for match in re.finditer(r'(?<![\w-])EHDS (?=art\.|fortale)[^\]|\n{}]*', text):
        for index, part in enumerate(match.group(0).split(';')):
            part = part.strip()
            if index and not re.match(r'(?:EHDS )?(?:art\.|fortale) ', part):
                break  # neste kilde-ID eller vanlig tekst
            article = re.match(r'(?:EHDS )?art\. (\d+)(?:[–-](\d+))?', part)
            if article:
                first, last = int(article.group(1)), int(article.group(2) or article.group(1))
                found.update(range(first, last + 1) if first <= last <= 105 else [first])
    return found


def cited_sources(text: str) -> set[str]:
    found = set()
    for match in SOURCE_MARK.finditer(text):
        found.add(match.group(1))
        for part in match.group(2).split(';')[1:]:
            token = part.strip().split(' ')[0] if part.strip() else ''
            if re.fullmatch(SOURCE_ID, token):
                found.add(token)
    # Kildemerker i tabellceller: «HN pkt. 2.3; EHDS art. 5» uten klammer står i kolonnen «Kilde».
    return {s for s in found if len(s) >= 2}


def claim_references(claim_id: str, texts: dict[str, str]) -> list[str]:
    return sorted(name for name, text in texts.items()
                  if claim_id in CLAIM_ID.findall(text) and not name.endswith(META_FILES))


def used_in(source_id: str, texts: dict[str, str]) -> list[str]:
    return sorted(name for name, text in texts.items()
                  if source_id in cited_sources(text) and not name.endswith(META_FILES))


# ---------------------------------------------------------------- kontroller

def check_basis(basis: dict, texts: dict[str, str], today: date | None = None) -> list[str]:
    errors = []
    today_iso = (today or date.today()).isoformat()
    if is_date(basis.get('knowledgeDate')) and basis['knowledgeDate'] > today_iso:
        errors.append('knowledge-basis.json: knowledgeDate er fram i tid')
    for key in ('schemaVersion', 'knowledgeDate', 'staleAfterDays', 'sources'):
        if key not in basis:
            errors.append(f'knowledge-basis.json: mangler {key}')
    if not is_date(basis.get('knowledgeDate')):
        errors.append('knowledge-basis.json: knowledgeDate er ikke en dato')
    ids = [s.get('id') for s in basis.get('sources', [])]
    duplicates = {i for i in ids if ids.count(i) > 1}
    if duplicates:
        errors.append(f'knowledge-basis.json: ID brukt flere ganger: {", ".join(sorted(duplicates))}')
    for source in basis.get('sources', []):
        sid = source.get('id', '?')
        for key in ('id', 'title', 'publisher', 'kind', 'level', 'jurisdiction', 'documentDate', 'url', 'checkedAt',
                    'sha256', 'usedIn'):
            if key not in source:
                errors.append(f'{sid}: mangler {key}')
        if not re.fullmatch(SOURCE_ID, sid) or len(sid) < 2:
            errors.append(f'{sid}: ugyldig kilde-ID')
        if source.get('kind') not in KINDS:
            errors.append(f'{sid}: ukjent kind {source.get("kind")}')
        if source.get('level') not in range(1, 7):
            errors.append(f'{sid}: level må være 1–6')
        if source.get('jurisdiction') not in SCOPE:
            errors.append(f'{sid}: jurisdiction må være EU, EØS eller Norge')
        for key in ('documentDate', 'checkedAt', 'effectiveFrom'):
            if source.get(key) is not None and not is_date(source[key]):
                errors.append(f'{sid}: {key} er ikke en dato')
        # En enkeltkilde kan være kontrollert etter siste samlede gjennomgang (knowledgeDate), men ikke fram i tid.
        if is_date(source.get('checkedAt')) and source['checkedAt'] > today_iso:
            errors.append(f'{sid}: checkedAt er fram i tid')
        if source.get('checkedAt') is None and not source.get('note'):
            errors.append(f'{sid}: en kilde som ikke er kontrollert, skal ha en forklaring i note')
        if source.get('sha256') is not None and not re.fullmatch(r'[0-9a-f]{64}', source['sha256']):
            errors.append(f'{sid}: sha256 må være 64 heksadesimale tegn')
        urls = [source.get('url'), *source.get('relatedUrls', [])]
        for url in urls:
            if url is not None and not url.startswith(('https://', 'http://data.europa.eu/', 'http://publications.europa.eu/')):
                errors.append(f'{sid}: adressen må være offentlig https: {url}')
        if source.get('url') is None and not source.get('note'):
            errors.append(f'{sid}: kilde uten adresse skal ha en forklaring i note')
        expected = used_in(sid, texts)
        if sorted(source.get('usedIn', [])) != expected:
            errors.append(f'{sid}: usedIn stemmer ikke med referansene (kjør valider.py skriv)')
    registered = set(ids)
    for name, text in texts.items():
        if name.endswith(META_FILES):
            continue
        for sid in sorted(cited_sources(text) - registered):
            errors.append(f'{name}: kildemerket [{sid} …] er ikke registrert i knowledge-basis.json')
    return errors


def check_claims(claims_doc: dict, basis_ids: set[str], texts: dict[str, str]) -> list[str]:
    errors = []
    claims = claims_doc.get('claims', [])
    ids = [c.get('id') for c in claims]
    duplicates = {i for i in ids if ids.count(i) > 1}
    if duplicates:
        errors.append(f'paastander.json: ID brukt flere ganger: {", ".join(sorted(duplicates))}')
    for claim in claims:
        cid = claim.get('id', '?')
        if not CLAIM_ID_FORMAT.fullmatch(cid):
            errors.append(f'{cid}: ugyldig påstands-ID')
        for key in ('text', 'scope', 'decisionStatus', 'implementationStatus', 'actStatus', 'evidence', 'sources',
                    'asOf', 'references'):
            if key not in claim:
                errors.append(f'{cid}: mangler {key}')
        if claim.get('scope') not in SCOPE:
            errors.append(f'{cid}: scope må være EU, EØS eller Norge')
        if claim.get('decisionStatus') not in DECISION | {None}:
            errors.append(f'{cid}: ugyldig decisionStatus {claim.get("decisionStatus")}')
        if claim.get('implementationStatus') not in IMPLEMENTATION | {None}:
            errors.append(f'{cid}: ugyldig implementationStatus {claim.get("implementationStatus")}')
        if claim.get('actStatus') not in ACT | {None}:
            errors.append(f'{cid}: ugyldig actStatus {claim.get("actStatus")}')
        if not any(claim.get(k) for k in ('decisionStatus', 'implementationStatus', 'actStatus')):
            errors.append(f'{cid}: minst ett statusfelt må være satt')
        if claim.get('evidence') not in EVIDENCE:
            errors.append(f'{cid}: evidence må være Kilde eller Tolkning i det offentlige grunnlaget')
        if claim.get('evidence') == 'Kilde' and not claim.get('sources'):
            errors.append(f'{cid}: belegg Kilde krever minst én kilde')
        for source in claim.get('sources', []):
            if source.get('id') not in basis_ids:
                errors.append(f'{cid}: kilden {source.get("id")} finnes ikke i knowledge-basis.json')
            if not source.get('loc'):
                errors.append(f'{cid}: kilden {source.get("id")} mangler plassering (loc)')
        for key in ('asOf', 'decisionDate', 'effectiveFrom'):
            if claim.get(key) is not None and not is_date(claim[key]):
                errors.append(f'{cid}: {key} er ikke en dato')
        expected = claim_references(cid, texts)
        if not expected:
            errors.append(f'{cid}: påstanden brukes ikke i noen referanse')
        elif sorted(claim.get('references', [])) != expected:
            errors.append(f'{cid}: references stemmer ikke med filene som viser til påstanden (kjør valider.py skriv)')
    known = set(ids)
    for name, text in texts.items():
        if name.endswith(META_FILES):
            continue
        for cid in sorted(set(CLAIM_ID.findall(text)) - known):
            errors.append(f'{name}: påstanden {cid} finnes ikke i paastander.json')
    return errors


def check_model(model: dict, claim_ids: set[str]) -> list[str]:
    errors = []
    sys.path.insert(0, str(SKILL_DIR / 'scripts'))
    import diagram  # noqa: PLC0415
    if model.get('sourceHash') != diagram.source_hash():
        errors.append('modell.json er ikke generert fra gjeldende .c4-filer (kjør diagram.py eksporter)')
    for element in model.get('elements', []):
        eid = element['id']
        tags = set(element.get('tags', []))
        if 'foring' in tags:
            errors.append(f'modell: {eid} har taggen foring, som ikke hører hjemme i det offentlige grunnlaget')
        if element.get('kind') != 'person' and element.get('scope') == 'Norge':
            if element.get('decisionStatus') not in tuple(DECISION):
                errors.append(f'modell: {eid} skal ha nøyaktig én gyldig beslutningsstatus')
            if element.get('implementationStatus') not in tuple(IMPLEMENTATION):
                errors.append(f'modell: {eid} skal ha nøyaktig én gyldig implementasjonsstatus')
            if not element.get('claims'):
                errors.append(f'modell: {eid} mangler påstander (metadata paastander)')
        for field, mapping in (('decisionStatus', diagram.DECISION_TAGS),
                               ('implementationStatus', diagram.IMPLEMENTATION_TAGS), ('scope', diagram.SCOPE_TAGS)):
            if element.get(field) != diagram.pick(element.get('tags', []), mapping):
                errors.append(f'modell: {eid} har {field} som ikke stemmer med taggene (kjør diagram.py eksporter)')
        for cid in element.get('claims', []):
            if cid not in claim_ids:
                errors.append(f'modell: {eid} viser til ukjent påstand {cid}')
    relation_ids = set()
    for relation in model.get('relations', []):
        expected = diagram.relation_id(relation['source'], relation['target'], relation.get('kind'), relation.get('title'))
        relation_ids.add(relation.get('id'))
        if relation.get('id') != expected:
            errors.append(f'modell: relasjonen {relation["source"]} -> {relation["target"]} har feil ID (kjør diagram.py eksporter)')
        if relation.get('uncertain') != (relation.get('kind') == 'uavklart'):
            errors.append(f'modell: relasjonen {relation["source"]} -> {relation["target"]} har feil verdi i uncertain')
        for cid in relation.get('claims', []):
            if cid not in claim_ids:
                errors.append(f'modell: relasjonen {relation["source"]} -> {relation["target"]} viser til ukjent påstand {cid}')
    for view in model.get('views', []):
        for edge in view.get('edges', []):
            for rid in edge.get('relations', []):
                if rid not in relation_ids:
                    errors.append(f'modell: visningen {view["id"]} viser til ukjent relasjon {rid}')
    return errors


def check_templates(basis: dict) -> list[str]:
    """Hver Mermaid-mal skal ha gjeldende kunnskapsdato og si at forordningen ikke gjelder i Norge ennå."""
    import diagram  # noqa: PLC0415
    text = diagram.TEMPLATES_MD.read_text(encoding='utf-8')
    templates = diagram.load_templates()
    errors = []
    if len(templates) != text.count('```mermaid'):
        errors.append('mermaid-maler.md: hver kodeblokk skal stå rett under en overskrift på formen «## `navn`: Spørsmål»')
    day = '.'.join(str(int(part)) for part in reversed(basis['knowledgeDate'].split('-')))
    for name, template in templates.items():
        flat = ' '.join(template['code'].replace('<br/>', ' ').split())
        if set(re.findall(r'Status per (\d+\.\d+\.\d{4})', flat)) != {day}:
            errors.append(f'mermaid-maler.md: malen {name} skal ha «Status per {day}»')
        if not re.search(r'jelder ikke (?:i Norge )?før EØS-innlemmelse og lov', flat):
            errors.append(f'mermaid-maler.md: malen {name} mangler EØS-forbeholdet')
        for line in re.findall(r'^  classDef .*$', template['code'], re.M):
            if line not in diagram.style_lines():
                errors.append(f'mermaid-maler.md: malen {name} har en annen stil enn diagram.py stil')
    return errors


def check_sharing() -> list[str]:
    errors = []
    for path in sorted(PLUGIN_DIR.rglob('*')):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES or SKIP_PARTS & set(path.parts):
            continue
        relative = path.relative_to(PLUGIN_DIR).as_posix()
        text = path.read_text(encoding='utf-8')
        # valider.py inneholder selve mønstrene og ville treffe seg selv. Hash-sjekken gjelder også den.
        patterns = [] if relative.endswith('scripts/valider.py') else FORBIDDEN
        for pattern, label in patterns:
            for match in pattern.finditer(text):
                line = text.count('\n', 0, match.start()) + 1
                errors.append(f'{relative}:{line}: {label}')
        for match, label in term_hits(text):
            line = text.count('\n', 0, match.start()) + 1
            errors.append(f'{relative}:{line}: {label}')
    return errors


def check_skill(texts: dict[str, str]) -> list[str]:
    errors = []
    skill = texts['SKILL.md']
    lines = skill.count('\n') + 1
    if lines > 500:
        errors.append(f'SKILL.md har {lines} linjer (grense 500)')
    match = re.search(r'^description: (.+)$', skill, re.M)
    if not match or len(match.group(1)) > 1024:
        errors.append('SKILL.md: description mangler eller er over 1024 tegn')
    for name in texts:
        if name.startswith('references/') and name not in skill:
            errors.append(f'SKILL.md peker ikke til {name}')
    for ref in re.findall(r'references/[0-9]{2}-[a-z0-9-]+\.md', skill):
        if ref not in texts:
            errors.append(f'SKILL.md peker til {ref}, som ikke finnes')
    for name, text in texts.items():
        if name.startswith('references/') and len(text.splitlines()) > 100 and '\n## Innhold' not in text:
            errors.append(f'{name}: over 100 linjer uten «## Innhold»')
        if name.startswith('references/') and 'Søkeord:' not in text:
            errors.append(f'{name}: mangler linjen «Søkeord:»')
    return errors


def build_index(texts: dict[str, str], claims_doc: dict) -> dict:
    files = []
    claims_by_file: dict[str, list[str]] = {}
    for claim in claims_doc.get('claims', []):
        for ref in claim.get('references', []):
            claims_by_file.setdefault(ref, []).append(claim['id'])
    for name, text in texts.items():
        if not name.startswith('references/'):
            continue
        title = re.search(r'^# (.+)$', text, re.M)
        keywords = re.search(r'^Søkeord: (.+)$', text, re.M)
        articles = sorted(cited_articles(text))
        files.append({
            'path': name,
            'title': title.group(1).strip() if title else None,
            'keywords': [k.strip() for k in keywords.group(1).split(',')] if keywords else [],
            'ehdsArticles': articles,
            'sources': sorted(cited_sources(text)),
            'claims': sorted(claims_by_file.get(name, [])),
        })
    extra = [
        {'path': 'lookup/knowledge-basis.json', 'title': 'Kilderegister'},
        {'path': 'lookup/paastander.json', 'title': 'Påstandsregister med statusfelt'},
        {'path': 'lookup/kildevakt.json', 'title': 'Kildevakt: kilder som følges, kalender, ledetråder, søketemaer'},
        {'path': 'lookup/modell.json', 'title': 'Arkitekturmodell generert fra LikeC4'},
    ]
    for path in sorted((SKILL_DIR / 'assets').glob('*.md')):
        title = re.search(r'^# (.+)$', path.read_text(encoding='utf-8'), re.M)
        extra.append({'path': f'assets/{path.name}', 'title': title.group(1).strip() if title else path.stem})
    return {'schemaVersion': 1, 'note': 'Generert av scripts/valider.py skriv. Ikke rediger for hånd.',
            'files': files + extra}


def check_index(texts: dict[str, str], claims_doc: dict) -> list[str]:
    if not INDEX_FILE.exists():
        return ['knowledge-index.json mangler (kjør valider.py skriv)']
    if read_json(INDEX_FILE) != build_index(texts, claims_doc):
        return ['knowledge-index.json er ikke oppdatert (kjør valider.py skriv)']
    return []


def run_all() -> list[str]:
    texts = content_texts()
    basis = read_json(BASIS_FILE)
    basis_ids = {s['id'] for s in basis['sources']}
    claims_doc = read_json(CLAIMS_FILE)
    claim_ids = {c['id'] for c in claims_doc['claims']}
    sys.path.insert(0, str(SKILL_DIR / 'scripts'))
    import kildevakt  # noqa: PLC0415
    errors = []
    errors += check_basis(basis, texts)
    errors += check_claims(claims_doc, basis_ids, texts)
    errors += [f'kildevakt.json: {e}' for e in kildevakt.validate_watch(read_json(WATCH_FILE), basis_ids)]
    if MODEL_FILE.exists():
        errors += check_model(read_json(MODEL_FILE), claim_ids)
    else:
        errors.append('modell.json mangler (kjør diagram.py eksporter)')
    errors += check_templates(basis)
    errors += check_sharing()
    errors += check_skill(texts)
    errors += check_index(texts, claims_doc)
    return errors


def write_derived() -> int:
    texts = content_texts()
    basis = read_json(BASIS_FILE)
    for source in basis['sources']:
        source['usedIn'] = used_in(source['id'], texts)
    BASIS_FILE.write_text(json.dumps(basis, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    claims_doc = read_json(CLAIMS_FILE)
    for claim in claims_doc['claims']:
        claim['references'] = claim_references(claim['id'], texts)
    CLAIMS_FILE.write_text(json.dumps(claims_doc, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    INDEX_FILE.write_text(json.dumps(build_index(texts, claims_doc), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('Oppdaterte usedIn i knowledge-basis.json, references i paastander.json og skrev knowledge-index.json.')
    return 0


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv[:1] == ['skriv']:
        return write_derived()
    if argv[:1] == ['hash'] and len(argv) == 2:
        print(term_hash(argv[1]))
        return 0
    errors = run_all()
    for error in errors:
        print(f'FEIL: {error}')
    if errors:
        print(f'{len(errors)} feil.')
        return 1
    print('Kunnskapsgrunnlaget er konsistent.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
