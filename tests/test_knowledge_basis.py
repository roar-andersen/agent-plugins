from datetime import date
import json
from pathlib import Path
import re
import unittest

SKILL = Path(__file__).resolve().parents[1] / 'plugins/fest-251-ekspert/skills/instructions'
BASIS = json.loads((SKILL / 'lookup/knowledge-basis.json').read_text(encoding='utf-8'))
INDEX = json.loads((SKILL / 'lookup/knowledge-index.json').read_text(encoding='utf-8'))
REFERENCES = {p.name: p.read_text(encoding='utf-8') for p in (SKILL / 'references').glob('*.md')}
SKILL_MD = (SKILL / 'SKILL.md').read_text(encoding='utf-8')
SOURCE_ID = re.compile(
    r'\b(?:DMP-IMPL-3\.6|HIS-3020-2018|DMP-GRENSESNITT-\d{4}-\d{2}-\d{2}|XSD-[A-Z0-9][A-Z0-9-]*[A-Z0-9]'
    r'|FEST-WSDL-251|TEST-\d{4}-\d{2}-\d{2}|DMP-NEDLASTING)\b')


# 00 (kilderegisteret) og 11 (oppdateringsrutinen) beskriver kildene, men bygger ikke faglig på dem.
META = ('00-', '11-')


def is_date(value):
    try:
        date.fromisoformat(value)
    except (TypeError, ValueError):
        return False
    return True


class KnowledgeBasisTests(unittest.TestCase):
    def test_top_level_fields(self):
        self.assertEqual(BASIS['festVersion'], '2.5.1')
        self.assertTrue(is_date(BASIS['knowledgeDate']))
        self.assertIsInstance(BASIS['staleAfterDays'], int)
        self.assertGreater(BASIS['staleAfterDays'], 0)
        self.assertTrue(BASIS['sources'])
        for url in BASIS['sourcePages'].values():
            self.assertTrue(url.startswith('https://www.dmp.no/'))

    def test_source_fields(self):
        ids = [s['id'] for s in BASIS['sources']]
        self.assertEqual(len(ids), len(set(ids)), 'Kilde-ID-er må være unike.')
        for source in BASIS['sources']:
            with self.subTest(source=source['id']):
                for key in ('title', 'kind', 'file', 'documentVersion', 'documentDate', 'url',
                            'checkedAt', 'sha256', 'usedIn'):
                    self.assertIn(key, source)
                for key in ('documentDate', 'checkedAt'):
                    self.assertTrue(source[key] is None or is_date(source[key]), key)
                self.assertTrue(source['sha256'] is None or re.fullmatch(r'[0-9a-f]{64}', source['sha256']))
                if source['checkedAt'] is None:
                    self.assertTrue(source.get('note'), 'En kilde som ikke er kontrollert, skal ha en forklaring i note.')
                for url in [source['url'], *source.get('relatedUrls', [])]:
                    self.assertTrue(url is None or url.startswith('https://'))
                # Lokale stier og personlige opplysninger skal aldri føres inn.
                self.assertNotRegex(json.dumps(source), r'[A-Za-z]:\\|/home/|/Users/|%LOCALAPPDATA%')

    def test_registered_sources_match_references(self):
        registered = {s['id'] for s in BASIS['sources']}
        cited = set().union(*(set(SOURCE_ID.findall(text)) for text in REFERENCES.values()))
        self.assertEqual(cited - registered, set(), 'Kilde brukt i referansene, men ikke i knowledge-basis.json.')
        register = REFERENCES['00-kildebruk-og-svarregler.md']
        for source_id in registered:
            self.assertIn(source_id, register, f'{source_id} mangler i kilderegisteret i 00.')

    def test_used_in_matches_references(self):
        for source in BASIS['sources']:
            actual = sorted(f'references/{name}' for name, text in REFERENCES.items()
                            if source['id'] in text and not name.startswith(META))
            with self.subTest(source=source['id']):
                self.assertEqual(sorted(source['usedIn']), actual)

    def test_affected_paths_exist(self):
        for source in BASIS['sources']:
            for relative in [*source['usedIn'], *source.get('affects', [])]:
                self.assertTrue((SKILL / relative).exists(), f'{source["id"]}: {relative} finnes ikke.')

    def test_download_sources_match_script(self):
        script = (SKILL / 'scripts/fest_catalog.py').read_text(encoding='utf-8')
        source = next(s for s in BASIS['sources'] if s['id'] == 'DMP-NEDLASTING')
        page = re.search(r'SOURCE_PAGE = "([^"]+)"', script).group(1)
        base = re.search(r'BASE = "([^"]+)"', script).group(1)
        self.assertEqual(source['url'], page)
        for url in source['relatedUrls']:
            self.assertTrue(url.startswith(base), url)
            self.assertIn(url.rsplit('/', 1)[1], script)

    def test_index_and_skill_point_to_new_files(self):
        paths = {entry['path'] for entry in INDEX['files']}
        for path in ('references/11-oppdatering-av-kunnskapsgrunnlaget.md', 'lookup/knowledge-basis.json'):
            self.assertIn(path, paths)
        for entry in INDEX['files']:
            self.assertTrue((SKILL / entry['path']).exists(), entry['path'])
        for needle in ('lookup/knowledge-basis.json', 'references/11-oppdatering-av-kunnskapsgrunnlaget.md',
                       'knowledgeDate', 'staleAfterDays'):
            self.assertIn(needle, SKILL_MD)

    def test_update_procedure_keeps_core_rules(self):
        procedure = REFERENCES['11-oppdatering-av-kunnskapsgrunnlaget.md']
        for needle in ('Ikke merge', 'utenfor repoet', 'knowledgeDate', 'sha256sum', 'plugin_versions.py',
                       'TESTET', 'UAVKLART', 'eksplisitt beslutning'):
            self.assertIn(needle, procedure)


if __name__ == '__main__':
    unittest.main()
