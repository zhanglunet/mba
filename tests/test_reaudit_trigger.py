import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts/watch-tools'))
import reaudit_trigger as mod

class TriggerTest(unittest.TestCase):
    def test_prior_events_do_not_retrigger(self):
        events=[{'id':'old','date':'2026-11-14','severity':'P0'}, {'id':'new','date':'2026-11-15','severity':'P1'}]
        self.assertFalse(mod.evaluate_new(events,'2026-11-14','2026-11-16')['hit'])
    def test_three_fresh_p1_trigger(self):
        events=[{'id':str(i),'date':'2026-11-15','severity':'P1'} for i in range(3)]
        self.assertTrue(mod.evaluate_new(events,'2026-11-14','2026-11-16')['hit'])
    def test_new_event_on_baseline_day_triggers_but_snapshot_events_do_not(self):
        events=[{'id':'old','date':'2026-11-14','severity':'P0'}, {'id':'new','date':'2026-11-14','severity':'P0'}]
        result=mod.evaluate_new(events,'2026-11-14','2026-11-14',baseline_ids={'old'})
        self.assertTrue(result['hit'])
        self.assertEqual(result['considered_ids'],['new'])
class PartialReviewCutoffTest(unittest.TestCase):
    def test_partial_review_keeps_unreviewed_backlog_eligible(self):
        from reaudit_evidence import evidence_cutoff
        panel={'published_at':'2026-12-26','evidence_reviewed_through':'2026-11-14'}
        events=[{'id':'backlog','date':'2026-12-22','severity':'P0'}]
        self.assertTrue(mod.evaluate_new(events,evidence_cutoff(panel),'2026-12-27')['hit'])
        self.assertEqual(evidence_cutoff({'published_at':'2026-12-26'}),'2026-12-26')

    def test_cutoff_after_publication_is_rejected(self):
        from reaudit_evidence import evidence_cutoff
        with self.assertRaises(ValueError):
            evidence_cutoff({'published_at':'2026-11-14','evidence_reviewed_through':'2026-12-26'})
