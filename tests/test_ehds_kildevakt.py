"""Tester for EHDS-kildevakten. Kjører uten nett."""
from datetime import date
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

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
               'calendar': [{'date': '2027-13-01', 'event': 'x', 'check': 'y', 'kind': 'frist'},
                            {'date': '2027-13', 'event': 'x', 'check': 'y'}], 'searchTopics': []}
        errors = kildevakt.validate_watch(bad, BASIS_IDS)
        for needle in ('brukt flere ganger', 'ukjent metode', 'positivt heltall', 'FINNES-IKKE', 'ugyldig dato 2027-13-01', 'ugyldig dato 2027-13',
                       'kind må være',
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
        passed, _, coming, unknown = kildevakt.calendar_items(watch, date(2027, 1, 2))
        self.assertEqual([i['event'] for i in passed], ['måned'])
        self.assertEqual([i['event'] for i in coming], ['snart'])
        self.assertEqual([i['event'] for i in unknown], ['ukjent'])


    def test_deadline_runs_through_the_day(self):
        watch = {'calendar': [{'date': '2026-12-21', 'event': 'frist', 'kind': 'frist'},
                              {'date': '2026-12-21', 'event': 'regel', 'kind': 'ikrafttredelse'}]}
        passed, due_today, _, _ = kildevakt.calendar_items(watch, date(2026, 12, 21))
        self.assertEqual(([i['event'] for i in passed], [i['event'] for i in due_today]), (['regel'], ['frist']))
        passed, due_today, _, _ = kildevakt.calendar_items(watch, date(2026, 12, 22))
        self.assertEqual((len(passed), due_today), (2, []))

    def test_pending_findings_survive_cadence(self):
        watch = {'sources': [source(last='2026-12-21', cadence=60)]}
        state = {'sources': {'T-1': {'lastSuccessfulCheck': '2026-12-21', 'lastSeen': 'NYTT'}}}
        self.assertEqual(kildevakt.due_sources(watch, state, date(2026, 12, 21)), [])
        self.assertEqual([p['seen'] for p in kildevakt.pending_findings(watch, state)], ['NYTT'])
        watch['sources'][0]['lastSuccessfulCheck'] = '2026-12-22'
        self.assertEqual(kildevakt.pending_findings(watch, state), [])


class RemoteCheckTests(unittest.TestCase):
    ACTS = {c: {'celex': c, 'relation': 'x', 'date': None, 'title': ''}
            for c in [*WATCH['known']['eurlexBasedOn'], *WATCH['known']['eurlexCorrigenda']]}
    KNOWN = WATCH['known']['hysInitiatives']

    def run_eu(self, initiatives, complete=True, period=None):
        with mock.patch.object(kildevakt, 'eu_acts', return_value=self.ACTS), \
                mock.patch.object(kildevakt, 'hys_initiatives', return_value=(initiatives, complete)), \
                mock.patch.object(kildevakt, 'hys_planned_period',
                                  side_effect=lambda i: period or self.KNOWN[i]['plannedPeriod']), \
                redirect_stdout(io.StringIO()) as out:
            return kildevakt.main(['sjekk-eu']), out.getvalue()

    def all_known(self):
        return {k: {'title': k, 'status': v['status'], 'feedbackEnd': v['feedbackEnd']} for k, v in self.KNOWN.items()}

    def test_unchanged(self):
        code, out = self.run_eu(self.all_known())
        self.assertEqual(code, 0)
        self.assertIn('Ingen nye eller endrede', out)

    def test_empty_truncated_and_missing_are_reported(self):
        code, out = self.run_eu({})
        self.assertEqual(code, 1)
        self.assertIn('IKKE SJEKKET', out)
        self.assertNotIn('Ingen nye eller endrede', out)
        code, out = self.run_eu(self.all_known(), complete=False)
        self.assertEqual(code, 1)
        self.assertIn('avkortet', out)
        partial = self.all_known()
        partial.pop('16712')
        _, out = self.run_eu(partial)
        self.assertIn('Kjent, men ikke i svaret: 16712', out)
        self.assertNotIn('Ingen nye eller endrede', out)

    def test_changed_plan_is_reported(self):
        _, out = self.run_eu(self.all_known(), period='Q-2028-1')
        self.assertIn('ENDRET PLAN: 16712', out)

    def test_open_hearing_wins_and_truncation_is_detected(self):
        page = {'initiativeResultDtoPage': {'last': False, 'totalElements': 2, 'content': [
            {'id': 1, 'shortTitle': 'x', 'currentStatuses': [
                {'receivingFeedbackStatus': 'CLOSED'},
                {'receivingFeedbackStatus': 'OPEN', 'feedbackEndDate': '2027/01/04 23:59:59'}]}]}}
        with mock.patch.object(kildevakt, 'fetch', return_value=json.dumps(page).encode()):
            result, complete = kildevakt.hys_initiatives()
        self.assertFalse(complete)
        self.assertEqual((result['1']['status'], result['1']['feedbackEnd']), ('OPEN', '2027-01-04'))

    def test_session_comes_from_stortinget(self):
        xml = b'<o xmlns="http://data.stortinget.no"><innevaerende_sesjon><id>2027-2028</id></innevaerende_sesjon></o>'
        with mock.patch.object(kildevakt, 'fetch', return_value=xml):
            self.assertEqual(kildevakt.current_session(), '2027-2028')

    def test_empty_case_list_is_not_a_clean_result(self):
        with mock.patch.object(kildevakt, 'fetch', return_value=b'<o/>'), redirect_stdout(io.StringIO()) as out:
            self.assertEqual(kildevakt.main(['sjekk-stortinget', '--sesjon', '2026-2027']), 1)
        self.assertIn('IKKE SJEKKET', out.getvalue())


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

    def test_finding_is_shown_until_incorporated(self):
        with tempfile.TemporaryDirectory() as tmp:
            state = ['--tilstand', str(Path(tmp) / 'status.json')]

            def pending():
                with redirect_stdout(io.StringIO()) as out:
                    kildevakt.main(['status', '--json', '--idag', '2027-01-05', *state])
                return [p['id'] for p in json.loads(out.getvalue())['pendingFindings']]
            with redirect_stdout(io.StringIO()):
                kildevakt.main(['marker', 'AN-4', '--sett', 'NYTT', '--idag', '2027-01-05', *state])
            self.assertEqual(pending(), ['AN-4'])
            with redirect_stdout(io.StringIO()):
                kildevakt.main(['marker', 'AN-4', '--innarbeidet', *state])
            self.assertEqual(pending(), [])

    def test_invalid_day_is_rejected(self):
        with redirect_stderr(io.StringIO()) as err, self.assertRaises(SystemExit):
            kildevakt.main(['status', '--idag', '2027-02-30'])
        self.assertIn('ugyldig dato', err.getvalue())

    def test_status_can_be_redirected_with_windows_encoding(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = subprocess.run([sys.executable, '-B', str(SKILL / 'scripts/kildevakt.py'), 'status', '--tilstand',
                                  str(Path(tmp) / 'x.json')], capture_output=True,
                                 env={**os.environ, 'PYTHONIOENCODING': 'cp1252'})
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertIn('Kildevakt per', run.stdout.decode('cp1252'))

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
