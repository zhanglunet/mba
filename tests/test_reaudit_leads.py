import json
import pathlib
import sys
import unittest
from unittest import mock

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts/watch-tools'))
import reaudit_evidence as evidence_mod
import reaudit_judges as judges_mod
import reaudit_report as report_mod


def lead(event_id, severity='P1', direction='neg', day='2026-11-20', title=None, **extra):
    return {'id': event_id, 'date': day, 'severity': severity, 'direction': direction,
            'title': title or event_id, 'url': 'https://example.com/a', 'lens_map': ['signal'],
            'source_type': 'media', 'verification': 'unverified', **extra}


def verified(event_id='e1', day='2026-11-15'):
    return {**lead(event_id, direction='pos', day=day), 'verification': 'verified',
            'verification_source': 'https://example.com/a', 'verification_excerpt': 'x',
            'verification_reason': 'reviewed'}


class SelectLeadsTest(unittest.TestCase):
    def ids(self, items, **kwargs):
        return [x['id'] for x in evidence_mod.select_leads(items, **kwargs)]

    def test_keeps_adverse_and_major_leads_only(self):
        items = [verified(), lead('neg-p1'), lead('mixed-p1', direction='mixed'), lead('pos-p0', 'P0', 'pos'),
                 lead('neutral-p0', 'P0', 'neutral'), lead('pos-p1', direction='pos'), lead('neg-p2', 'P2')]
        self.assertEqual(set(self.ids(items)), {'neg-p1', 'mixed-p1', 'pos-p0', 'neutral-p0'})

    def test_adverse_leads_survive_a_flood_of_positive_news(self):
        items = [lead(f'pos{i}', 'P0', 'pos') for i in range(50)] + [lead('neg', 'P1', 'neg', '2026-07-22')]
        chosen = self.ids(items, limit=10)
        self.assertEqual(len(chosen), 10)
        self.assertEqual(chosen[0], 'neg')

    def test_major_non_adverse_news_survives_a_flood_of_adverse_news(self):
        items = [lead(f'neg{i}') for i in range(50)] + [lead('reinstated', 'P0', 'pos')]
        chosen = self.ids(items, limit=8)
        self.assertEqual(len(chosen), 8)
        self.assertIn('reinstated', chosen)

    def test_major_then_recent_first_and_reprints_are_merged(self):
        items = [lead('old', day='2026-11-01'), lead('new', day='2026-11-22'), lead('p0', 'P0', day='2026-10-01'),
                 lead('copy', day='2026-11-21', title='NEW ')]
        self.assertEqual(self.ids(items), ['p0', 'new', 'old'])

    def test_leads_after_review_date_are_excluded(self):
        items = [lead('past'), lead('future', 'P0', day='2026-11-25')]
        self.assertEqual(self.ids(items, as_of='2026-11-24'), ['past'])

    def test_lead_payload_carries_no_verification_fields(self):
        item = evidence_mod.select_leads([lead('n')])[0]
        self.assertEqual(set(item), {'id', 'date', 'severity', 'direction', 'title', 'lens_map', 'source_type', 'url'})


class FetchOrderTest(unittest.TestCase):
    def test_limited_fetches_go_to_major_and_recent_sources(self):
        items = [lead('old', 'P2', day='2026-08-01'), lead('new', 'P2', day='2026-11-20'), lead('p0', 'P0', day='2026-09-01')]
        self.assertEqual([x['id'] for x in evidence_mod.fetch_order(items)], ['p0', 'new', 'old'])


class JudgeInputTest(unittest.TestCase):
    def run_judge(self, evidence, scores=None, links=None):
        lenses = judges_mod.LENSES
        baseline = {'naval': dict.fromkeys(lenses, 8)}
        reply = [{'judge': 'naval', 'scores': {**baseline['naval'], **(scores or {})}, 'as_of': '2026-11-24', 'reason': 'r',
                  'lens_evidence': {**{x: [] for x in lenses}, **(links or {})}, 'lens_reasons': dict.fromkeys(lenses, 'r')}]
        with mock.patch.object(judges_mod.llm, 'call_llm', return_value=reply) as call:
            judges_mod.generate_judgments('report', [e for e in evidence if e['verification'] == 'verified'],
                                          ('x', 'key', 'url', 'model'), baseline, '2026-11-24', judges=('naval',),
                                          leads=evidence_mod.select_leads(evidence))
        return call

    def test_judges_see_unverified_leads_separately(self):
        call = self.run_judge([verified(), lead('bad', 'P0')])
        item = call.call_args.args[0][0]
        self.assertEqual([x['id'] for x in item['unverified_leads']], ['bad'])
        self.assertEqual([x['id'] for x in item['verified_evidence']], ['e1'])

    def test_unverified_lead_still_cannot_move_a_score(self):
        with self.assertRaisesRegex(ValueError, 'unverified'):
            self.run_judge([verified(), lead('bad', 'P0')], {'signal': 7}, {'signal': ['bad']})

    def test_prompt_has_no_brand_specific_event(self):
        system = self.run_judge([verified()]).call_args.kwargs['system'].split('\n')[0]
        self.assertNotIn('The founder departure', system)
        self.assertNotIn('predating the departure', system)


class ReportLeadsTest(unittest.TestCase):
    def build(self, evidence, signal=8):
        lenses = judges_mod.LENSES
        baseline = {'version': 'v1', 'scores': {'naval': dict.fromkeys(lenses, 8)}}
        js = [{'judge': 'naval', 'scores': {**baseline['scores']['naval'], 'signal': signal}, 'as_of': '2026-11-24', 'reason': 'r',
               'lens_evidence': {**{x: [] for x in lenses}, 'signal': ['e1']}, 'lens_reasons': dict.fromkeys(lenses, 'r')}]
        reviews = [{'judge': 'naval', 'lens': 'signal', 'verdict': 'supported', 'reason': 'ok'}] if signal != 8 else []
        digest = report_mod.evidence_hash(evidence)
        draft = {'status': 'draft', 'brand': 'x', 'baseline': baseline, 'judgments': js, 'evidence_sha256': digest}
        review = {'evidence_review': 'passed', 'reviews': reviews, 'evidence_sha256': digest,
                  'judgments_sha256': report_mod.judgment_hash(js)}
        return report_mod.build_draft(draft, review, baseline, evidence)

    def test_lists_adverse_leads_and_coverage(self):
        text = self.build([verified(), lead('bad', 'P0', title='Outage [x]')])
        self.assertIn('2 条线索中 1 条', text)
        self.assertIn('负面 1 条', text)
        self.assertIn('bad', text)
        self.assertIn(r'Outage \[x\]', text)

    def test_events_after_review_date_are_not_reported(self):
        text = self.build([verified(), lead('future', 'P0', day='2026-11-25')], signal=9)
        self.assertNotIn('future', text)
        self.assertIn('1 条线索中 1 条', text)

    def test_discloses_truncated_leads(self):
        text = self.build([verified()] + [lead(f'n{i}') for i in range(45)])
        self.assertIn('另有 5 条重大线索未列出', text)

    def test_flags_raise_on_a_lens_with_open_major_adverse_lead(self):
        warning = '加分前须先核实'
        self.assertIn(warning, self.build([verified(), lead('bad', 'P0')], signal=9))
        self.assertNotIn(warning, self.build([verified(), lead('bad', 'P0')], signal=7))
        self.assertNotIn(warning, self.build([verified()], signal=9))


if __name__ == '__main__':
    unittest.main()
