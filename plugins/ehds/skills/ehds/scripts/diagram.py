"""Diagrammer fra EHDS-modellen. Bare Python-standardbiblioteket (3.10+).

Modellen vedlikeholdes i LikeC4 (plugins/ehds/modell/*.c4). lookup/modell.json genereres fra den.

Kommandoer:
  liste                      Visningene i modellen.
  mermaid VISNING            Mermaid-flytdiagram (standard: virker i GitHub, Markdown og de fleste verktøy).
                             --retning LR gir liggende diagram (lysbilder). --markdown gir kodeblokk med tegnforklaring.
  mal [NAVN]                 Ferdige Mermaid-maler (tidslinje, saksgang og andre). Uten navn: list opp.
  stil                       Statusfargene som classDef-linjer, til flytskjemaer du skriver selv.
  plantuml VISNING           C4-PlantUML (krever PlantUML for å lage bilde).
  forklaring VISNING         Elementer og relasjoner i visningen med status, påstander og kilder (til foredragsnotater).
  eksporter                  Generer lookup/modell.json fra LikeC4 (krever Node.js og nett første gang: npx likec4).
  sjekk                      Kontroller at lookup/modell.json er generert fra gjeldende .c4-filer.

Diagrammene lages lokalt. Send aldri modell eller diagramkilde til eksterne tjenester for gjengivelse
hvis de inneholder opplysninger fra et privat tillegg.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

SKILL_DIR = Path(__file__).resolve().parents[1]
PLUGIN_DIR = SKILL_DIR.parents[1]
MODEL_DIR = PLUGIN_DIR / 'modell'
MODEL_JSON = SKILL_DIR / 'lookup' / 'modell.json'
CLAIMS_JSON = SKILL_DIR / 'lookup' / 'paastander.json'
BASIS_JSON = SKILL_DIR / 'lookup' / 'knowledge-basis.json'
TEMPLATES_MD = SKILL_DIR / 'assets' / 'mermaid-maler.md'
LIKEC4_VERSION = '1.62.0'

DECISION_TAGS = {'gjeldende': 'Gjeldende', 'besluttet': 'Besluttet', 'forslag': 'Forslag', 'plan': 'Plan', 'aapent': 'Åpent'}
IMPLEMENTATION_TAGS = {'iBruk': 'I bruk', 'delvisInnfort': 'Delvis innført', 'underUtvikling': 'Under utvikling',
                       'maEtableres': 'Må etableres', 'ikkeAvklart': 'Uavklart'}
SCOPE_TAGS = {'eu': 'EU', 'norge': 'Norge'}
RELATION_KINDS = {'metadataflyt': 'Metadata', 'sak': 'Sak', 'helsedata': 'Helsedata', 'nokkelflyt': 'Nøkler og reservasjon',
                  'uavklart': 'Uavklart'}

# Farger valgt for kontrast mot hvit tekst (statusfarger) og mot hvit bakgrunn (strekfarger).
DECISION_COLORS = {'Gjeldende': '#2E6B3F', 'Besluttet': '#428A4F', 'Forslag': '#A35829', 'Plan': '#7A5A12', 'Åpent': '#AC4D39'}
EXTERNAL_COLOR = '#5B6B7F'
PERSON_COLOR = '#3F4A8A'
RELATION_COLORS = {'metadataflyt': '#0E7490', 'sak': '#6D28D9', 'helsedata': '#BE185D', 'nokkelflyt': '#1D4ED8',
                   'uavklart': '#555555', None: '#555555'}


# Visninger av gjeldende ordning. Alle andre er målbilder og får merknad om EØS og lov.
CURRENT_VIEWS = {'idag'}


def read_json(path: Path):
    return json.loads(path.read_text(encoding='utf-8'))


def model_files() -> list[Path]:
    return sorted([*MODEL_DIR.glob('*.c4'), MODEL_DIR / 'likec4.config.json'], key=lambda p: p.name)


def source_hash() -> str:
    digest = hashlib.sha256()
    for path in model_files():
        digest.update(path.name.encode('utf-8') + b'\0')
        digest.update(path.read_bytes().replace(b'\r\n', b'\n') + b'\0')
    return digest.hexdigest()


def text_of(value):
    if isinstance(value, dict):
        return value.get('txt') or value.get('md')
    return value


def split_ids(value) -> list[str]:
    if not value:
        return []
    if isinstance(value, list):
        value = ' '.join(value)
    return [part for part in value.replace(',', ' ').split() if part]


def pick(tags, mapping):
    found = [mapping[t] for t in tags if t in mapping]
    return found[0] if len(found) == 1 else (found if found else None)


# ---------------------------------------------------------------- eksporter

def relation_id(source: str, target: str, kind: str | None, title: str | None) -> str:
    """LikeC4 lager nye relasjons-ID-er ved hver eksport. Denne avhenger bare av innholdet."""
    return 'r' + hashlib.sha256('|'.join([source, target, kind or '', title or '']).encode('utf-8')).hexdigest()[:10]


def normalize(raw: dict) -> dict:
    elements = []
    for fqn, element in raw['elements'].items():
        tags = element.get('tags') or []
        metadata = element.get('metadata') or {}
        elements.append({
            'id': fqn,
            'parent': fqn.rsplit('.', 1)[0] if '.' in fqn else None,
            'kind': element.get('kind'),
            'title': element.get('title'),
            'summary': text_of(element.get('summary')),
            'description': text_of(element.get('description')),
            'technology': element.get('technology'),
            'external': 'ekstern' in tags,
            'scope': pick(tags, SCOPE_TAGS),
            'decisionStatus': pick(tags, DECISION_TAGS),
            'implementationStatus': pick(tags, IMPLEMENTATION_TAGS),
            'claims': split_ids(metadata.get('paastander')),
            'tags': tags,
        })
    relations = []
    stable = {}
    for rid, relation in raw['relations'].items():
        metadata = relation.get('metadata') or {}
        kind = relation.get('kind')
        stable[rid] = relation_id(relation['source']['model'], relation['target']['model'], kind, relation.get('title'))
        relations.append({
            'id': stable[rid],
            'source': relation['source']['model'],
            'target': relation['target']['model'],
            'kind': kind,
            'title': relation.get('title'),
            'description': text_of(relation.get('description')),
            'technology': relation.get('technology'),
            'uncertain': kind == 'uavklart',
            'claims': split_ids(metadata.get('paastander')),
        })
    duplicates = [rid for rid, count in Counter(stable.values()).items() if count > 1]
    if duplicates:
        raise SystemExit(f'To relasjoner har samme kilde, mål, type og tittel: {", ".join(duplicates)}')
    by_id = {r['id']: r for r in relations}

    def edge_of(edge: dict) -> dict:
        # LikeC4 slår sammen relasjoner med samme kilde og mål til én kant med etiketten «[...]».
        # Da bygges etiketten av relasjonstitlene, og typen beholdes bare når alle er like.
        ids = sorted(stable[r] for r in edge.get('relations', []) if r in stable)
        members = [by_id[r] for r in ids]
        label, kind = ' '.join((edge.get('label') or '').split()) or None, edge.get('kind')
        if len(members) > 1:
            label = ' / '.join(m['title'] for m in members if m.get('title')) or label
            kinds = {m['kind'] for m in members}
            kind = kinds.pop() if len(kinds) == 1 else None
        return {'id': edge['id'], 'source': edge['source'], 'target': edge['target'], 'label': label,
                'kind': kind, 'technology': edge.get('technology'), 'relations': ids}

    views = []
    for vid, view in raw['views'].items():
        if vid == 'index':
            continue  # LikeC4 lager index automatisk med alle elementene. Den hører ikke hjemme i diagramsettet.
        views.append({
            'id': vid,
            'title': view.get('title'),
            'description': text_of(view.get('description')),
            'nodes': [{'id': n['id'], 'element': n.get('modelRef'), 'title': n.get('title'), 'parent': n.get('parent'),
                       'children': n.get('children', [])} for n in view.get('nodes', [])],
            'edges': [edge_of(e) for e in view.get('edges', [])],
        })
    elements.sort(key=lambda e: e['id'])
    relations.sort(key=lambda r: (r['source'], r['target'], r['title'] or ''))
    views.sort(key=lambda v: v['id'])
    return {
        'schemaVersion': 1,
        'generatedBy': f'scripts/diagram.py eksporter (likec4 {LIKEC4_VERSION}). Ikke rediger for hånd.',
        'sourceHash': source_hash(),
        'sourceFiles': [f'modell/{p.name}' for p in model_files()],
        'title': raw.get('project', {}).get('title') or raw.get('projectId'),
        'elements': elements,
        'relations': relations,
        'views': views,
    }


def command_eksporter(args) -> int:
    npx = shutil.which('npx')
    if not npx:
        print('Fant ikke npx. Installer Node.js 22 eller nyere. Pakken hentes til npm-hurtigbufferen, ikke til repoet.')
        return 2
    with tempfile.TemporaryDirectory(prefix='ehds-likec4-') as tmp:
        out = Path(tmp) / 'modell.json'
        command = [npx, '--yes', f'likec4@{LIKEC4_VERSION}']
        validate = subprocess.run([*command, 'validate', str(MODEL_DIR)], capture_output=True, text=True)
        if validate.returncode != 0:
            print(validate.stdout[-4000:] + validate.stderr[-4000:])
            print('LikeC4-validering feilet. modell.json er ikke endret.')
            return 1
        export = subprocess.run([*command, 'export', 'json', str(MODEL_DIR), '-o', str(out)], capture_output=True, text=True)
        if export.returncode != 0 or not out.exists():
            print(export.stdout[-4000:] + export.stderr[-4000:])
            return 1
        model = normalize(read_json(out))
    MODEL_JSON.write_text(json.dumps(model, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f"Skrev {MODEL_JSON.relative_to(PLUGIN_DIR)}: {len(model['elements'])} elementer, "
          f"{len(model['relations'])} relasjoner, {len(model['views'])} visninger.")
    return 0


def command_sjekk(args) -> int:
    if not MODEL_JSON.exists():
        print('lookup/modell.json mangler. Kjør: python scripts/diagram.py eksporter')
        return 1
    model = read_json(MODEL_JSON)
    if model.get('sourceHash') != source_hash():
        print('lookup/modell.json er ikke generert fra gjeldende .c4-filer. Kjør: python scripts/diagram.py eksporter')
        return 1
    print('lookup/modell.json stemmer med .c4-filene.')
    return 0


# ---------------------------------------------------------------- tegning

def load_view(view_id: str):
    model = read_json(MODEL_JSON)
    views = {v['id']: v for v in model['views']}
    if view_id not in views:
        raise SystemExit(f'Ukjent visning {view_id}. Kjente: {", ".join(views)}')
    elements = {e['id']: e for e in model['elements']}
    relations = {r['id']: r for r in model['relations']}
    return model, views[view_id], elements, relations


def safe_id(value: str) -> str:
    return 'n_' + ''.join(ch if ch.isalnum() else '_' for ch in value)


def view_note(view_id: str) -> str:
    """Merknaden alle diagrammer skal ha: kunnskapsdato, og for målbilder at forordningen ikke gjelder i Norge ennå."""
    day = '.'.join(str(int(part)) for part in reversed(read_json(BASIS_JSON)['knowledgeDate'].split('-')))
    if view_id in CURRENT_VIEWS:
        return f'Dagens ordning. Status per {day}.'
    return f'Målbilde. Status per {day}. Forordningen gjelder ikke i Norge før EØS-innlemmelse og lov.'


def status_line(element: dict) -> str:
    if element.get('kind') == 'person':
        return ''
    if element.get('external') and not isinstance(element.get('decisionStatus'), str):
        return 'Eksternt EU-system' if element.get('scope') == 'EU' else 'Eksternt'
    parts = [element.get('decisionStatus'), element.get('implementationStatus')]
    return ' · '.join(p for p in parts if isinstance(p, str))


def node_class(element: dict) -> str:
    if element.get('kind') == 'person':
        return 'person'
    status = element.get('decisionStatus')
    if isinstance(status, str):
        return class_name(status)
    return 'ekstern' if element.get('external') else 'ukjent'


def edge_kind(edge: dict, relations: dict):
    kinds = {relations[r]['kind'] for r in edge.get('relations', []) if r in relations}
    if edge.get('kind'):
        return edge['kind']
    return kinds.pop() if len(kinds) == 1 else None


def mermaid_text(value: str | None) -> str:
    return (value or '').replace('"', '#quot;').replace('\n', ' ').replace('[', '(').replace(']', ')')


def accessible_text(value: str) -> str:
    """Tekst til skjermlesere (accTitle og accDescr) på én linje."""
    return ' '.join(value.split()).replace(';', ',')


def class_name(status: str) -> str:
    return {'Åpent': 'aapent'}.get(status, status.lower())


def style_lines() -> list[str]:
    lines = [f'  classDef {class_name(s)} fill:{c},stroke:{c},color:#ffffff' for s, c in DECISION_COLORS.items()]
    lines.append(f'  classDef ekstern fill:{EXTERNAL_COLOR},stroke:{EXTERNAL_COLOR},color:#ffffff')
    lines.append(f'  classDef person fill:{PERSON_COLOR},stroke:{PERSON_COLOR},color:#ffffff')
    lines.append('  classDef merknad fill:#ffffff,stroke:#999999,color:#333333,stroke-dasharray:3 3')
    lines.append('  classDef ukjent fill:#ffffff,stroke:#333333,color:#111111')
    return lines


def load_templates() -> dict[str, dict]:
    """Malene i assets/mermaid-maler.md: overskriften gir navn og spørsmål, kodeblokken under gir diagrammet."""
    text = TEMPLATES_MD.read_text(encoding='utf-8')
    found = re.finditer(r'^## `([\w-]+)`: ([^\n]+)\n+```mermaid\n(.*?)^```$', text, re.M | re.S)
    return {m.group(1): {'title': m.group(2).strip(), 'code': m.group(3)} for m in found}


def render_markdown(view_id: str, direction: str = 'TB') -> str:
    """Kodeblokk klar for Markdown, med tegnforklaring for det visningen faktisk bruker. Mermaid har ingen egen."""
    _, view, elements, relations = load_view(view_id)
    shown = [elements.get(n['element'], {}) for n in view['nodes'] if not n['children']]
    used = {e.get('decisionStatus') for e in shown if isinstance(e.get('decisionStatus'), str)}
    names = {'Gjeldende': 'mørk grønn', 'Besluttet': 'grønn', 'Forslag': 'oransje', 'Plan': 'brun', 'Åpent': 'rød'}
    legend = [f'{names[s]} = {s}' for s in DECISION_COLORS if s in used]
    if any(node_class(e) == 'ekstern' for e in shown):
        legend.append('grå = eksternt system')
    if any(edge_kind(e, relations) == 'uavklart' for e in view['edges']):
        legend.append('stiplet strek = uavklart flyt')
    parts = ['```mermaid\n' + render_mermaid(view_id, direction) + '```', view_note(view_id)]
    if legend:
        parts.append('Tegnforklaring: ' + ', '.join(legend) + '.')
    return '\n\n'.join(parts) + '\n'


# Uten marg havner en gruppetittel på to linjer bak den øverste boksen. Avstanden holder piltekster fra hverandre.
FLOWCHART_CONFIG = ['config:', '  flowchart:', '    nodeSpacing: 70', '    subGraphTitleMargin:', '      top: 4', '      bottom: 28']


def render_mermaid(view_id: str, direction: str = 'TB') -> str:
    model, view, elements, relations = load_view(view_id)
    lines = ['---', f'title: {json.dumps(view["title"] or view_id, ensure_ascii=False)}', *FLOWCHART_CONFIG, '---', f'flowchart {direction}',
             f'  accTitle: {accessible_text(view["title"] or view_id)}',
             f'  accDescr: {accessible_text(view.get("description") or view_note(view_id))}']
    nodes = {n['id']: n for n in view['nodes']}

    def emit(node, indent):
        element = elements.get(node['element'], {})
        label = mermaid_text(node['title'])
        status = status_line(element)
        if node['children']:
            lines.append(f'{indent}subgraph {safe_id(node["id"])}["{label}"]')
            for child in node['children']:
                if child in nodes:
                    emit(nodes[child], indent + '  ')
            lines.append(f'{indent}end')
        else:
            text = f'{label}<br/><i>{mermaid_text(status)}</i>' if status else label
            lines.append(f'{indent}{safe_id(node["id"])}["{text}"]:::{node_class(element)}')

    for node in view['nodes']:
        if node['parent'] is None or node['parent'] not in nodes:
            emit(node, '  ')
    lines.append(f'  merknad["{mermaid_text(view_note(view_id))}"]:::merknad')
    link_styles = []
    for index, edge in enumerate(view['edges']):
        kind = edge_kind(edge, relations)
        arrow = '-.->' if kind == 'uavklart' else '-->'
        label = mermaid_text(edge.get('label'))
        lines.append(f'  {safe_id(edge["source"])} {arrow}|"{label}"| {safe_id(edge["target"])}' if label
                     else f'  {safe_id(edge["source"])} {arrow} {safe_id(edge["target"])}')
        link_styles.append(f'  linkStyle {index} stroke:{RELATION_COLORS.get(kind, RELATION_COLORS[None])},stroke-width:2px')
    lines.extend(link_styles)
    lines.extend(style_lines())
    return '\n'.join(lines) + '\n'


def ascii_tag(status: str) -> str:
    return status.replace('Å', 'Aa').replace('å', 'aa')


def plantuml_text(value: str | None) -> str:
    return (value or '').replace('"', "'").replace('\n', ' ')


def render_plantuml(view_id: str) -> str:
    model, view, elements, relations = load_view(view_id)
    lines = ['@startuml', '!include <C4/C4_Container>', f'title {plantuml_text(view["title"] or view_id)}',
             f'caption {plantuml_text(view_note(view_id))}', '']
    for status, color in DECISION_COLORS.items():
        lines.append(f'AddElementTag("{ascii_tag(status)}", $bgColor="{color}", $borderColor="{color}", '
                     f'$fontColor="#ffffff", $legendText="{status}")')
    lines.append(f'AddElementTag("Eksternt", $bgColor="{EXTERNAL_COLOR}", $borderColor="{EXTERNAL_COLOR}", '
                 f'$fontColor="#ffffff", $legendText="Eksternt system")')
    for kind, color in RELATION_COLORS.items():
        if kind:
            style = ', $lineStyle=DashedLine()' if kind == 'uavklart' else ''
            lines.append(f'AddRelTag("{kind}", $textColor="{color}", $lineColor="{color}"{style}, '
                         f'$legendText="{RELATION_KINDS[kind]}")')
    lines.append('')
    nodes = {n['id']: n for n in view['nodes']}

    def emit(node, indent):
        element = elements.get(node['element'], {})
        alias = safe_id(node['id'])
        title = plantuml_text(node['title'])
        desc = plantuml_text(element.get('summary') or element.get('description'))
        status = status_line(element)
        tag = ascii_tag(element['decisionStatus']) if isinstance(element.get('decisionStatus'), str) else (
            'Eksternt' if element.get('external') else '')
        tags = f', $tags="{tag}"' if tag else ''
        tech = plantuml_text(element.get('technology') or status)
        # System og System_Ext har ikke teknologifelt. Statusen skal likevel stå som tekst, ikke bare som farge.
        system_desc = f'{status}. {desc}' if status else desc
        if node['children']:
            lines.append(f'{indent}System_Boundary({alias}, "{title}") {{')
            for child in node['children']:
                if child in nodes:
                    emit(nodes[child], indent + '  ')
            lines.append(f'{indent}}}')
            return
        kind = element.get('kind')
        if kind == 'person':
            lines.append(f'{indent}Person({alias}, "{title}", "{desc}")')
        elif kind == 'datalager':
            lines.append(f'{indent}ContainerDb({alias}, "{title}", "{tech}", "{desc}"{tags})')
        elif kind in ('container', 'komponent', 'nettflate'):
            lines.append(f'{indent}Container({alias}, "{title}", "{tech}", "{desc}"{tags})')
        elif element.get('external'):
            lines.append(f'{indent}System_Ext({alias}, "{title}", "{system_desc}"{tags})')
        else:
            lines.append(f'{indent}System({alias}, "{title}", "{system_desc}"{tags})')

    for node in view['nodes']:
        if node['parent'] is None or node['parent'] not in nodes:
            emit(node, '')
    lines.append('')
    for edge in view['edges']:
        kind = edge_kind(edge, relations)
        tag = f', $tags="{kind}"' if kind else ''
        lines.append(f'Rel({safe_id(edge["source"])}, {safe_id(edge["target"])}, "{plantuml_text(edge.get("label"))}", '
                     f'"{plantuml_text(edge.get("technology"))}"{tag})')
    lines.extend(['', 'SHOW_LEGEND()', '@enduml'])
    return '\n'.join(lines) + '\n'


def render_forklaring(view_id: str) -> str:
    model, view, elements, relations = load_view(view_id)
    claims = {c['id']: c for c in read_json(CLAIMS_JSON)['claims']} if CLAIMS_JSON.exists() else {}

    def claim_text(ids):
        parts = []
        for cid in ids:
            claim = claims.get(cid)
            if not claim:
                parts.append(f'{cid} (ukjent)')
                continue
            sources = '; '.join(f"{s['id']} {s.get('loc') or ''}".strip() for s in claim.get('sources', []))
            parts.append(f'{cid}: {claim.get("decisionStatus") or claim.get("actStatus") or ""} [{sources}]')
        return '<br>'.join(parts) or '–'

    lines = [f'# {view["title"] or view_id}', '', view_note(view_id), '']
    if view.get('description'):
        lines += [view['description'], '']
    lines += ['## Elementer', '', '| Element | Status | Påstander og kilder |', '|---|---|---|']
    for node in view['nodes']:
        element = elements.get(node['element'], {})
        lines.append(f"| {node['title']} | {status_line(element) or '–'} | {claim_text(element.get('claims', []))} |")
    lines += ['', '## Relasjoner', '', '| Fra | Til | Hva | Type | Påstander og kilder |', '|---|---|---|---|---|']
    titles = {n['id']: n['title'] for n in view['nodes']}
    for edge in view['edges']:
        rel_claims = list(dict.fromkeys(c for r in edge.get('relations', []) for c in relations.get(r, {}).get('claims', [])))
        kind = edge_kind(edge, relations)
        lines.append(f"| {titles.get(edge['source'], edge['source'])} | {titles.get(edge['target'], edge['target'])} | "
                     f"{edge.get('label') or ''} | {RELATION_KINDS.get(kind, '–')} | {claim_text(rel_claims)} |")
    lines += ['', f'Modell: lookup/modell.json, generert fra {", ".join(model["sourceFiles"])}.']
    return '\n'.join(lines) + '\n'


def command_liste(args) -> int:
    model = read_json(MODEL_JSON)
    for view in model['views']:
        print(f"{view['id']:<28} {view['title'] or ''}")
    return 0


def command_mal(args) -> int:
    templates = load_templates()
    if not args.navn:
        for name, template in templates.items():
            print(f"{name:<28} {template['title']}")
        return 0
    if args.navn not in templates:
        raise SystemExit(f'Ukjent mal {args.navn}. Kjente: {", ".join(templates)}')
    return write_or_print(templates[args.navn]['code'], args.ut)


def write_or_print(text: str, target: str | None) -> int:
    if target:
        Path(target).write_text(text, encoding='utf-8')
        print(f'Skrev {target}')
    else:
        sys.stdout.write(text)
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('liste')
    for name in ('mermaid', 'plantuml', 'forklaring'):
        p = sub.add_parser(name)
        p.add_argument('visning')
        p.add_argument('--ut', help='Skriv til fil i stedet for standard ut')
        if name == 'mermaid':
            p.add_argument('--retning', choices=['TB', 'LR'], default='TB', help='TB = stående (standard), LR = liggende')
            p.add_argument('--markdown', action='store_true', help='Kodeblokk med merknad og tegnforklaring')
    mal = sub.add_parser('mal')
    mal.add_argument('navn', nargs='?')
    mal.add_argument('--ut', help='Skriv til fil i stedet for standard ut')
    sub.add_parser('stil')
    sub.add_parser('eksporter')
    sub.add_parser('sjekk')
    args = parser.parse_args(argv)
    if args.command == 'liste':
        return command_liste(args)
    if args.command == 'eksporter':
        return command_eksporter(args)
    if args.command == 'sjekk':
        return command_sjekk(args)
    if args.command == 'mal':
        return command_mal(args)
    if args.command == 'stil':
        return write_or_print('\n'.join(style_lines()) + '\n', None)
    if args.command == 'mermaid':
        render = render_markdown if args.markdown else render_mermaid
        return write_or_print(render(args.visning, args.retning), args.ut)
    render = { 'plantuml': render_plantuml, 'forklaring': render_forklaring}[args.command]
    return write_or_print(render(args.visning), args.ut)


if __name__ == '__main__':
    sys.exit(main())
