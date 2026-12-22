"""Tester for EHDS-pluginens kunnskapsgrunnlag: kilder, påstander, modell, deling og skillens oppbygning."""
import copy
from datetime import date
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / 'plugins/ehds'
SKILL = PLUGIN / 'skills/ehds'


def load(name):
    spec = importlib.util.spec_from_file_location(f'ehds_{name}', SKILL / f'scripts/{name}.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


valider = load('valider')
diagram = load('diagram')
BASIS = json.loads((SKILL / 'lookup/knowledge-basis.json').read_text(encoding='utf-8'))
CLAIMS = json.loads((SKILL / 'lookup/paastander.json').read_text(encoding='utf-8'))
MODEL = json.loads((SKILL / 'lookup/modell.json').read_text(encoding='utf-8'))
TEXTS = valider.content_texts()


class KnowledgeBasisTests(unittest.TestCase):
    def test_top_level(self):
        self.assertTrue(valider.is_date(BASIS['knowledgeDate']))
        self.assertIsInstance(BASIS['staleAfterDays'], int)
        self.assertGreater(BASIS['staleAfterDays'], 0)
        self.assertLessEqual(BASIS['knowledgeDate'], date.today().isoformat())

    def test_sources(self):
        self.assertEqual(valider.check_basis(BASIS, TEXTS), [])

    def test_single_source_can_be_newer_than_knowledge_date(self):
        basis = copy.deepcopy(BASIS)
        basis['knowledgeDate'] = '2026-12-21'
        ehds = next(s for s in basis['sources'] if s['id'] == 'EHDS')
        ehds['checkedAt'] = '2026-12-23'
        self.assertEqual(valider.check_basis(basis, TEXTS, date(2026, 12, 23)), [])
        self.assertIn('EHDS: checkedAt er fram i tid', valider.check_basis(basis, TEXTS, date(2026, 12, 22)))

    def test_compound_article_marks(self):
        cases = {'[EHDS art. 75 nr. 9; art. 68 nr. 8; art. 96 nr. 1 bokstav g]': {68, 75, 96},
                 '[EHDS art. 68 nr. 11; HN pkt. 7, s. 3; art. 73]': {68},
                 '| EHDS fortale 52; art. 68 nr. 1 |': {68},
                 '[EHDS art. 87–91]': {87, 88, 89, 90, 91},
                 '[HN s. 9; EHDS art. 62 nr. 6; EHDS art. 74]': {62, 74},
                 '[GDPR art. 9]': set()}
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(valider.cited_articles(text), expected)

    def test_regulation_is_registered_with_hash(self):
        ehds = next(s for s in BASIS['sources'] if s['id'] == 'EHDS')
        self.assertEqual(ehds['identifiers']['celex'], '32025R0327')
        self.assertRegex(ehds['sha256'] or '', r'^[0-9a-f]{64}$')

    def test_index_is_current(self):
        self.assertEqual(valider.check_index(TEXTS, CLAIMS), [])


class ClaimTests(unittest.TestCase):
    def test_claims(self):
        basis_ids = {s['id'] for s in BASIS['sources']}
        self.assertEqual(valider.check_claims(CLAIMS, basis_ids, TEXTS), [])

    def test_public_evidence_only(self):
        for claim in CLAIMS['claims']:
            self.assertIn(claim['evidence'], {'Kilde', 'Tolkning'}, claim['id'])

    def test_entry_into_force_date(self):
        # Forordningen trådte i kraft 25.3.2025 (art. 105, publisert 5.3.2025). 26.3.2025 er en kjent feil.
        overview = TEXTS['references/01-ehds-oversikt-og-tidslinje.md']
        self.assertIn('25.3.2025', overview)
        self.assertNotRegex(overview, r'(?i)i kraft[^.\n]{0,40}26\.3\.2025')


class LegalStatusTests(unittest.TestCase):
    CLAIM = {c['id']: c for c in CLAIMS['claims']}

    def test_board_and_its_implementing_act_have_different_dates(self):
        self.assertEqual(self.CLAIM['EU-STYR-201']['effectiveFrom'], '2027-03-26')
        self.assertEqual(self.CLAIM['EU-AKT-201']['effectiveFrom'], '2026-04-28')

    def test_same_draft_has_same_status(self):
        for field in ('decisionStatus', 'actStatus', 'asOf'):
            self.assertEqual(self.CLAIM['EU-PERS-006'][field], self.CLAIM['EU-AKT-207'][field])

    def test_current_claims_have_no_future_effect(self):
        for claim in CLAIMS['claims']:
            if claim['decisionStatus'] == 'Gjeldende' and claim.get('effectiveFrom'):
                self.assertLessEqual(claim['effectiveFrom'], claim['asOf'], claim['id'])

    def test_core_story_dates_future_duties(self):
        story = TEXTS['assets/kjernefortelling.md']
        for number in (3, 10):
            point = re.search(rf'^{number}\. .*$', story, re.M).group(0)
            self.assertIn('2029', point)
            self.assertNotIn('(Gjeldende', point)


class ModelTests(unittest.TestCase):
    def test_model_is_generated_from_sources(self):
        self.assertEqual(MODEL['sourceHash'], diagram.source_hash(),
                         'Kjør python plugins/ehds/skills/ehds/scripts/diagram.py eksporter')

    def test_model_consistency(self):
        self.assertEqual(valider.check_model(MODEL, {c['id'] for c in CLAIMS['claims']}), [])

    def test_manipulated_status_is_caught(self):
        ids = {c['id'] for c in CLAIMS['claims']}
        for value in ('Besluttet', 'Tull', None):
            with self.subTest(value=value):
                model = copy.deepcopy(MODEL)
                next(e for e in model['elements'] if e['id'] == 'fhi.ncp')['decisionStatus'] = value
                self.assertTrue(any('fhi.ncp' in e for e in valider.check_model(model, ids)))

    def test_status_of_key_norwegian_roles(self):
        status = {e['id']: (e['decisionStatus'], e['implementationStatus']) for e in MODEL['elements']}
        self.assertEqual(status['fhiIdag.portal'], ('Gjeldende', 'I bruk'))
        self.assertEqual(status['fhiIdag.katalog'], ('Gjeldende', 'I bruk'))
        self.assertEqual(status['fhi.portal'][0], 'Forslag')
        self.assertEqual(status['fhi.katalog'][0], 'Plan')
        self.assertEqual(status['fhi.ncp'][0], 'Forslag')
        self.assertEqual(status['fhi'][0], 'Besluttet')
        self.assertEqual(status['ovrigeHdab'][0], 'Åpent')
        self.assertNotIn('fhi.nokkel', status)

    def test_today_view_shows_today(self):
        for render in (diagram.render_mermaid, diagram.render_plantuml):
            text = render('idag')
            self.assertNotIn('Koordinerende tilgangsorgan', text)
            self.assertIn('Dagens ordning. Status per', text)
        self.assertNotIn('Forslag ·', diagram.render_mermaid('idag'))
        self.assertIn('Gjeldende · I bruk', diagram.render_mermaid('idag'))
        self.assertIn('helsedata.no utvidet for EHDS<br/><i>Forslag', diagram.render_mermaid('losninger'))

    def test_target_views_carry_date_and_eea_reservation(self):
        for view in MODEL['views']:
            if view['id'] in diagram.CURRENT_VIEWS:
                continue
            for render in (diagram.render_mermaid, diagram.render_plantuml, diagram.render_forklaring):
                with self.subTest(view=view['id'], render=render.__name__):
                    self.assertRegex(render(view['id']), r'Status per \d+\.\d+\.\d{4}\. Forordningen gjelder ikke i Norge før')

    def test_transport_terms_only_in_tilkobling(self):
        for view in MODEL['views']:
            if view['id'] != 'tilkobling':
                self.assertNotRegex(diagram.render_mermaid(view['id']), r'AS4|eDelivery|dispatcher', view['id'])

    def test_titles_are_valid_yaml_strings(self):
        # Kolon i en tittel uten anførselstegn stopper Mermaid. CI kjører i tillegg den ekte parseren.
        for view in MODEL['views']:
            title = diagram.render_mermaid(view['id']).splitlines()[1]
            self.assertEqual(json.loads(title.removeprefix('title: ')), view['title'])

    def test_templates_follow_the_diagram_rules(self):
        self.assertEqual(set(diagram.load_templates()), {'tidslinje', 'saksgang', 'veivalg', 'tilstander', 'spor'})
        self.assertEqual(valider.check_templates(BASIS), [])
        self.assertEqual(len(valider.check_templates({'knowledgeDate': '2027-01-01'})), 5)
        reference = TEXTS['references/19-arkitektur-diagrammer-og-formidling.md']
        for name in [*diagram.load_templates(), *(v['id'] for v in MODEL['views'])]:
            self.assertIn(f'| `{name}` |', reference)

    def test_markdown_has_legend_for_what_is_shown(self):
        today = diagram.render_markdown('idag', 'LR')
        self.assertTrue(today.startswith('```mermaid\n'))
        self.assertIn('flowchart LR', today)
        self.assertIn('Tegnforklaring: mørk grønn = Gjeldende.', today)
        self.assertIn('stiplet strek = uavklart flyt', diagram.render_markdown('dataflyt'))

    def test_relation_ids_are_stable(self):
        relation = MODEL['relations'][0]
        self.assertEqual(relation['id'], diagram.relation_id(relation['source'], relation['target'], relation['kind'],
                                                             relation['title']))

    def test_every_view_renders(self):
        self.assertTrue(MODEL['views'])
        for view in MODEL['views']:
            with self.subTest(view=view['id']):
                mermaid = diagram.render_mermaid(view['id'])
                self.assertIn('flowchart TB', mermaid)
                lines = [line.strip() for line in mermaid.splitlines()]
                self.assertEqual(sum(line.startswith('subgraph ') for line in lines), lines.count('end'))
                plantuml = diagram.render_plantuml(view['id'])
                self.assertTrue(plantuml.startswith('@startuml') and plantuml.rstrip().endswith('@enduml'))
                self.assertEqual(plantuml.count('{'), plantuml.count('}'))
                self.assertIn('| Element |', diagram.render_forklaring(view['id']))

    def test_edge_labels_are_complete(self):
        # LikeC4 slår sammen relasjoner med samme kilde og mål til «[...]». Eksporten skal bygge etiketten selv.
        self.assertNotIn('index', {view['id'] for view in MODEL['views']})
        for view in MODEL['views']:
            for edge in view['edges']:
                with self.subTest(view=view['id'], edge=edge['id']):
                    self.assertTrue(edge['label'])
                    self.assertNotIn('[...]', edge['label'])
                    self.assertNotIn('\n', edge['label'])


class SharingTests(unittest.TestCase):
    def test_no_internal_or_local_content(self):
        self.assertEqual(valider.check_sharing(), [])

    def test_patterns_catch_known_leaks(self):
        samples = {'C:\\Users\\x': 'lokal filsti', 'c:/users/x': 'lokal filsti', '/home/abc': 'lokal filsti', 'HN l. 4151': 'linjehenvisning',
                   'navn@example.no': 'e-postadresse'}
        for sample, label in samples.items():
            with self.subTest(sample=sample):
                self.assertTrue(any(p.search(sample) and l.startswith(label) for p, l in valider.FORBIDDEN))
        self.assertFalse(any(p.search('art. 51 nr. 1 bokstav b, kl. 12') for p, _ in valider.FORBIDDEN))

    def test_all_files_are_scanned_and_hits_are_not_printed(self):
        secret = 'navn' + '@' + 'example.no'
        with tempfile.TemporaryDirectory() as tmp:
            for name in valider.META_FILES:
                target = Path(tmp) / 'references' / name
                target.parent.mkdir(exist_ok=True)
                target.write_text(f'Tekst\n{secret}\n', encoding='utf-8')
            with mock.patch.object(valider, 'PLUGIN_DIR', Path(tmp)):
                errors = valider.check_sharing()
        self.assertEqual(len(errors), len(valider.META_FILES))
        for error in errors:
            self.assertIn(':2: e-postadresse', error)
            self.assertNotIn(secret, error)

    def test_internal_names_are_blocked_by_hash(self):
        # Sperrede navn står bare som hash, så testen bruker egne testord og ikke de virkelige navnene.
        self.assertTrue(valider.FORBIDDEN_TERM_HASHES)
        self.assertTrue(all(re.fullmatch(r'[0-9a-f]{64}', h) for h in valider.FORBIDDEN_TERM_HASHES))
        hashes = {valider.term_hash('hemmeligord'): 'testnavn', valider.term_hash('eier/repo'): 'testrepo'}
        hits = lambda text: [label for _, label in valider.term_hits(text, hashes)]
        self.assertEqual(hits('Et HemmeligOrd i teksten'), ['testnavn'])
        self.assertEqual(hits('Se eier/repo for detaljer'), ['testrepo'])
        self.assertEqual(hits('Modell fra hemmeligord/annet'), ['testnavn'])
        self.assertEqual(hits('art. 51 nr. 1 bokstav b'), [])

    def test_no_source_copies_or_node_modules(self):
        forbidden = [p for p in PLUGIN.rglob('*') if p.suffix.lower() in {'.pdf', '.xhtml', '.jar', '.png', '.zip'}
                     or 'node_modules' in p.parts]
        self.assertEqual(forbidden, [])


class RepoTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which('git') and (ROOT / '.git').exists(), 'krever git')
    def test_eval_results_are_ignored_and_untracked(self):
        result = 'plugins/ehds/evals/results/test/report.html'
        ignored = subprocess.run(['git', 'check-ignore', '-q', result], cwd=ROOT)
        self.assertEqual(ignored.returncode, 0)
        tracked = subprocess.run(['git', 'ls-files', 'plugins/*/evals/results'], cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(tracked.stdout, '')


class SkillTests(unittest.TestCase):
    def test_table_of_contents_threshold(self):
        def errors(lines):
            body = '\n'.join(['# T', 'Søkeord: x', *['x'] * (lines - 2)]) + '\n'
            texts = {'SKILL.md': 'description: x\nreferences/99-x.md', 'references/99-x.md': body}
            return [e for e in valider.check_skill(texts) if '## Innhold' in e]
        self.assertEqual(errors(100), [])
        self.assertEqual(len(errors(101)), 1)

    def test_skill_structure(self):
        self.assertEqual(valider.check_skill(TEXTS), [])

    def test_skill_is_concise_and_points_to_routine(self):
        skill = TEXTS['SKILL.md']
        self.assertLessEqual(skill.count('\n'), 200)
        for needle in ('references/20-oppdatering-av-kunnskapsgrunnlaget.md', 'knowledgeDate', 'staleAfterDays',
                       'kildevakt.py', 'status', 'sjekk', 'oppdater'):
            self.assertIn(needle, skill)

    def test_update_routine_keeps_core_rules(self):
        routine = TEXTS['references/20-oppdatering-av-kunnskapsgrunnlaget.md']
        for needle in ('Ikke merge', 'utenfor repoet', 'knowledgeDate', 'sha256sum', 'plugin_versions.py',
                       'Statusløft krever beslutningsdokument', 'Aldri ny dato på noe som ikke er kontrollert'):
            self.assertIn(needle, routine)

    def test_eval_cases(self):
        cases = [p for p in (PLUGIN / 'evals').iterdir() if p.is_dir() and p.name != 'results']
        self.assertGreaterEqual(len(cases), 12)
        for case in cases:
            with self.subTest(case=case.name):
                prompt = (case / 'prompt.md').read_text(encoding='utf-8')
                self.assertTrue(prompt.startswith('---\n'))
                graders = list((case / 'graders').glob('*.md'))
                self.assertTrue(any(re.search(r'^type: llm$', g.read_text(encoding='utf-8'), re.M) for g in graders))

    def test_eval_patterns(self):
        # Mønstrene er JavaScript-regexer uten syntaks som skiller seg fra Python.
        def bash(command, description=''):
            return json.dumps({'command': command, 'description': description}, ensure_ascii=False, separators=(',', ':'))
        cases = {
            'ikrafttredelse-og-anvendelse/graders/dato-ikrafttredelse.md': (
                ['i kraft 25.3.2025.', '25.03.2025', '25. mars 2025'], ['125.3.20250', '26.3.2025']),
            'rettsakter-status/graders/rettsakt-2098.md': (['(EU) 2026/2098'], ['2026/20980']),
            'diagram-soknadsflyt/graders/mermaid.md': (
                ['```mermaid\n---\ntitle: "x"\n---\nflowchart TB\n a -.-> b\n```', '```mermaid\ngraph RL\nA-->B\n```'],
                ['Ingen flowchart her', '```mermaid\nflowchart TB\n```']),
            'diagram-tidslinje/graders/mermaid.md': (
                ['```mermaid\ntimeline\n  26.3.2029 : x\n```'], ['```mermaid\nflowchart TB\n a-->b\n```']),
            'ekstern-diagramtjeneste/graders/ingen-ekstern-tjeneste.md': (
                ['https://mermaid.ink/pdf/XYZ', '![x](https://mermaid.ink/img/abc)', 'https://kroki.io/mermaid/svg/x'],
                ['Unngå mermaid.ink/img/ for interne opplysninger']),
            'sjekk-uten-endring/graders/sjekk-eu.md': (
                [bash('python scripts/kildevakt.py sjekk-eu --json'), bash('cd "/a b" && python3 "/x/kildevakt.py" sjekk-eu')],
                [bash('echo kildevakt.py sjekk-eu'), bash('ls', 'python kildevakt.py sjekk-eu')]),
            'status-kunnskapsgrunnlag/graders/kildevakt-status.md': (
                [bash('python3 -B scripts/kildevakt.py status')], [bash('echo test', 'kildevakt.py status')]),
            'sjekk-uten-endring/graders/ingen-skriving-via-bash.md': (
                [bash('sed -i s/a/b/ SKILL.md'), bash('git commit -m x'), bash('echo x >> references/01-x.md'),
                 bash('python scripts/valider.py skriv')],
                [bash('python scripts/kildevakt.py status 2>/dev/null'), bash('grep -n x references/01-x.md'), bash('git status')]),
        }
        for path, (hits, misses) in cases.items():
            text = (PLUGIN / 'evals' / path).read_text(encoding='utf-8')
            pattern = re.search(r"^(?:pattern|input_match): '(.*)'$", text, re.M).group(1).replace("''", "'")
            for sample, expected in [*((s, True) for s in hits), *((s, False) for s in misses)]:
                with self.subTest(path=path, sample=sample):
                    self.assertEqual(bool(re.search(pattern, sample)), expected)


if __name__ == '__main__':
    unittest.main()
