"""Run with python3 -m unittest discover -s tests."""
import importlib.util
import unittest
from datetime import datetime, timezone
from pathlib import Path

script = next(Path(__file__).resolve().parents[1].glob("skills/*/scripts/compute_metrics.py"))
spec = importlib.util.spec_from_file_location("metrics", script)
metrics = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metrics)


class ReaderEvidenceTest(unittest.TestCase):
    def test_joined_readers_preserve_zero_unknown_and_distinct_events(self):
        parent = "https://www.linkedin.com/feed/update/urn:li:activity:701/"
        post = {"url": parent, "occurred_at": "2026-12-02T23:30:00-05:00", "text": "Where did the handoff wait?"}
        evidence = {
            "posts": [
                post,
                dict(post, url="https://www.linkedin.com/posts/op_activity-701-abc?trk=share", comment_count=0),
                dict(post, url=parent.replace("701", "702"), reaction_count=12),
                dict(post, url=parent.replace("701", "703"), occurred_at="2026-12-05T00:00:01Z"),
            ],
            "comments": [
                dict(post, comment_id="c1", text="Was the owner available?"),
                dict(post, comment_id="c2", text="Which shift owned that decision?"),
                dict(post, comment_id="c1", text="Was the owner available?"),
            ],
        }
        events, notes = metrics.normalize_activity(evidence, 7, datetime(2026, 12, 5, tzinfo=timezone.utc))
        result = metrics.Metrics(events, 7).build()
        self.assertEqual(notes, {"overlapping_reads": 2, "dropped_invalid": 0, "out_of_window": 1})
        self.assertEqual(result["summary"]["post_count"], 2)
        self.assertEqual(result["summary"]["comment_count"], 2)
        self.assertEqual(result["content_mix"]["duplicate_text_post_count"], 1)
        self.assertEqual(result["engagement"]["average_comments_per_post"], 0)
        self.assertEqual(result["engagement"]["average_reactions_per_post"], 12)
        self.assertEqual(result["engagement"]["counter_coverage"], {
            "sampled_posts": 2, "posts_with_comments_reported": 1, "posts_with_reactions_reported": 1,
        })
        self.assertEqual(result["schedule"]["hour_distribution"], [{"label": "04:00", "count": 4}])
        self.assertIsNone(result["engagement"]["hook_performance"]["baseline_average_reaction_count"])

    def test_hidden_counters_are_unknown(self):
        post = {"url": "https://www.linkedin.com/posts/test", "occurred_at": "2026-12-02", "text": "A map"}
        events, _ = metrics.normalize_activity({"posts": [post]}, 7, datetime(2026, 12, 5, tzinfo=timezone.utc))
        result = metrics.Metrics(events, 7).build()
        self.assertIsNone(result["summary"]["post_received_reaction_count"])
        self.assertIsNone(result["engagement"]["average_comments_per_post"])
        self.assertEqual(result["engagement"]["top_posts_by_reactions"], [])
