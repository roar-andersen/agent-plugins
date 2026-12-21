"""Tester for EHDS-pluginens kunnskapsgrunnlag: kilder, påstander, modell, deling og skillens oppbygning."""
from datetime import date
import importlib.util
import json
from pathlib import Path
import re
import sys
import unittest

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


class ModelTests(unittest.TestCase):
    def test_model_is_generated_from_sources(self):
        self.assertEqual(MODEL['sourceHash'], diagram.source_hash(),
                         'Kjør python plugins/ehds/skills/ehds/scripts/diagram.py eksporter')

    def test_model_consistency(self):
        self.assertEqual(valider.check_model(MODEL, {c['id'] for c in CLAIMS['claims']}), [])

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
        samples = {'C:\\Users\\x': 'lokal filsti', 'HN l. 4151': 'linjehenvisning',
                   'navn@example.no': 'e-postadresse'}
        for sample, label in samples.items():
            with self.subTest(sample=sample):
                self.assertTrue(any(p.search(sample) and l.startswith(label) for p, l in valider.FORBIDDEN))
        self.assertFalse(any(p.search('art. 51 nr. 1 bokstav b, kl. 12') for p, _ in valider.FORBIDDEN))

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


class SkillTests(unittest.TestCase):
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


if __name__ == '__main__':
    unittest.main()
