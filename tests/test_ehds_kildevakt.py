"""Tester for EHDS-kildevakten. Kjører uten nett."""
from datetime import date
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from contextlib import redirect_stdout

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'plugins/ehds/skills/ehds'
spec = importlib.util.spec_from_file_location('ehds_kildevakt', SKILL / 'scripts/kildevakt.py')
kildevakt = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = kildevakt
spec.loader.exec_module(kildevakt)

WATCH = json.loads((SKILL / 'lookup/kildevakt.json').read_text(encoding='utf-8'))
BASIS_IDS = {s['id'] for s in json.loads((SKILL / 'lookup/knowledge-basis.json').read_text(encoding='utf-8'))['sources']}


def source(sid='T-1', cadence=30, last=None):
    return {'id': sid, 'group': 'Test', 'name': 'Test', 'sourceIds': [], 'entry': 'https://example.org/',
            'method': 'web', 'lookFor': 'x', 'cadenceDays': cadence, 'lastSeen': None, 'lastSuccessfulCheck': last}


class WatchFileTests(unittest.TestCase):
    def test_watch_file_is_valid(self):
        self.assertEqual(kildevakt.validate_watch(WATCH, BASIS_IDS), [])

    def test_groups_cover_eu_and_norway(self):
        groups = {s['group'] for s in WATCH['sources']}
        for group in ('EU', 'Norsk rett', 'Råd og styring', 'FHI og helsedata.no'):
            self.assertIn(group, groups)

    def test_machine_checks_are_configured(self):
        methods = {s['method'] for s in WATCH['sources']}
        self.assertTrue({'cellar-sparql', 'hys-api', 'stortinget-api'} <= methods)
        self.assertTrue(WATCH['known']['eurlexBasedOn'])
        self.assertTrue(WATCH['known']['hysInitiatives'])

    def test_search_topics_have_queries(self):
        for topic in WATCH['searchTopics']:
            self.assertTrue(topic['queries'], topic['topic'])

    def test_validation_catches_errors(self):
        bad = {'sources': [source(), source(), {**source('T-2'), 'method': 'telepati', 'cadenceDays': 0,
                                                  'sourceIds': ['FINNES-IKKE']}],
               'calendar': [{'date': '2027-13-01', 'event': 'x', 'check': 'y'}], 'searchTopics': []}
        errors = kildevakt.validate_watch(bad, BASIS_IDS)
        for needle in ('brukt flere ganger', 'ukjent metode', 'positivt heltall', 'FINNES-IKKE', 'ugyldig dato',
                       'searchTopics'):
            self.assertTrue(any(needle in e for e in errors), needle)


class DueTests(unittest.TestCase):
    def test_never_checked_is_due(self):
        due = kildevakt.due_sources({'sources': [source()]}, {'sources': {}}, date(2027, 1, 1))
        self.assertEqual([s['id'] for s, *_ in due], ['T-1'])

    def test_cadence(self):
        watch = {'sources': [source(last='2026-12-21', cadence=7)]}
        self.assertEqual(kildevakt.due_sources(watch, {'sources': {}}, date(2026, 12, 27)), [])
        self.assertEqual(len(kildevakt.due_sources(watch, {'sources': {}}, date(2026, 12, 28))), 1)

    def test_local_state_counts_only_successful_checks(self):
        watch = {'sources': [source(last='2026-11-01', cadence=30)]}
        failed = {'sources': {'T-1': {'lastAttemptedAt': '2026-12-20'}}}
        self.assertEqual(len(kildevakt.due_sources(watch, failed, date(2026, 12, 21))), 1)
        ok = {'sources': {'T-1': {'lastAttemptedAt': '2026-12-20', 'lastSuccessfulCheck': '2026-12-20'}}}
        self.assertEqual(kildevakt.due_sources(watch, ok, date(2026, 12, 21)), [])

    def test_calendar(self):
        watch = {'calendar': [{'date': '2027-01', 'event': 'måned'}, {'date': '2027-01-20', 'event': 'snart'},
                              {'date': '2027-06-01', 'event': 'senere'}, {'date': None, 'event': 'ukjent'}]}
        passed, coming, unknown = kildevakt.calendar_items(watch, date(2027, 1, 2))
        self.assertEqual([i['event'] for i in passed], ['måned'])
        self.assertEqual([i['event'] for i in coming], ['snart'])
        self.assertEqual([i['event'] for i in unknown], ['ukjent'])


class StateFileTests(unittest.TestCase):
    def test_marker_refuses_repo(self):
        with redirect_stdout(io.StringIO()) as out:
            code = kildevakt.main(['marker', 'EU-1', '--tilstand', str(SKILL / 'lookup/tilstand.json')])
        self.assertEqual(code, 2)
        self.assertIn('Avvist', out.getvalue())
        self.assertFalse((SKILL / 'lookup/tilstand.json').exists())

    def test_marker_success_and_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'status.json'
            with redirect_stdout(io.StringIO()):
                kildevakt.main(['marker', 'EU-1', '--tilstand', str(path), '--idag', '2027-01-05', '--sett', 'ingen nye'])
                kildevakt.main(['marker', 'EU-2', '--tilstand', str(path), '--idag', '2027-01-05', '--resultat', 'feil',
                                '--sett', 'tidsavbrudd'])
            state = json.loads(path.read_text(encoding='utf-8'))['sources']
            self.assertEqual(state['EU-1']['lastSuccessfulCheck'], '2027-01-05')
            self.assertEqual(state['EU-2']['lastAttemptedAt'], '2027-01-05')
            self.assertNotIn('lastSuccessfulCheck', state['EU-2'])

    def test_hent_refuses_repo(self):
        with redirect_stdout(io.StringIO()) as out:
            code = kildevakt.main(['hent', 'https://example.org/x.pdf', '--ut', str(SKILL / 'lookup')])
        self.assertEqual(code, 2)
        self.assertIn('Avvist', out.getvalue())

    def test_status_runs_offline(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()) as out:
            code = kildevakt.main(['status', '--json', '--idag', '2027-01-02', '--tilstand', str(Path(tmp) / 'x.json')])
        self.assertEqual(code, 0)
        report = json.loads(out.getvalue())
        self.assertIn('knowledge', report)
        self.assertTrue(any(i['date'] == '2027-01-01' for i in report['calendarPassed']))


class TextExtractionTests(unittest.TestCase):
    def test_html_to_text_skips_scripts(self):
        text = kildevakt.html_to_text(b'<html><script>x()</script><h1>Tittel</h1><p>A &amp; B</p></html>')
        self.assertIn('Tittel', text)
        self.assertIn('A & B', text)
        self.assertNotIn('x()', text)


if __name__ == '__main__':
    unittest.main()
