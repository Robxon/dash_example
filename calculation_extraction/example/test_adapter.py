import unittest
from copy import deepcopy

from adapter import calculate, publish, InvalidSnapshot


class AdapterTests(unittest.TestCase):
    def test_baseline_after_two_rejections(self):
        first = publish(10, 3, None, triggered_id="calculate-button")
        bad = publish(-1, 0, first, triggered_id="orders-table")
        worse = publish(None, 0, bad, triggered_id="orders-table")
        fixed = publish(15, 3, worse, triggered_id="orders-table")
        self.assertEqual(first["results"]["April"]["total"], 13)
        self.assertEqual(worse["results"], first["results"])
        self.assertEqual(bad["error_message"], "Quantity cannot be negative.")
        self.assertEqual(worse["error_message"], "Enter a whole quantity.")
        self.assertEqual(fixed["results"]["April"], {"total": 15, "delta": 2})
        self.assertIsNone(fixed["error_message"])

    def test_migration(self):
        flat = calculate(12, 0, None, triggered_id=None)
        event = publish(-1, 0, flat, prior_mode="flat", triggered_id=None)
        self.assertEqual(event["results"], flat)
        repaired = publish(16, 0, event, triggered_id=None, revision=False)
        self.assertEqual(repaired["results"]["April"]["delta"], 4)
        self.assertNotIn("revision", repaired)
        with self.assertRaises(InvalidSnapshot):
            publish(1, 0, flat, prior_mode="unknown", triggered_id=None)

    def test_incomplete_history_is_not_a_valid_baseline(self):
        first = publish(12, 0, None, triggered_id=None)
        broken = deepcopy(first)
        del broken["results"]["April"]["total"]
        for prior in (broken, dict(first, schema="unsupported"), {"status": "success"}):
            result = publish(16, 0, prior, triggered_id=None)
            self.assertEqual(result["results"]["April"], {"total": 16, "delta": None})
