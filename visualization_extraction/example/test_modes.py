"""Cross-check every property in both architectures and both wire formats."""
from copy import deepcopy
import csv
from pathlib import Path
from unittest.mock import patch
import sys
import unittest

from test_example import AppClient, STORE, TARGETS, strict

ALERT = "error.children"
SEQUENCE = [(2, -1), (2, 0), (10, 25), (10, -1), (10, -2), (10, -2),
            (10, 25), (10, 25), (2, 0)]


def compare(grouped, events):
    ref = AppClient(True, events=events)
    candidate = AppClient(grouped=grouped, events=events)
    outputs = [*TARGETS, *([ALERT] if events else [])]
    deps = [d for d in candidate.dependencies if d["output"] != STORE]
    assert len(deps) == (1 if grouped else len(outputs))
    actual_targets = []
    for dep in deps:
        assert dep["inputs"] == [{"id": "results-store", "property": "data"}]
        assert dep["state"] == []
        reg = candidate.app.callback_map[dep["output"]]["output"]
        if grouped:
            actual_targets.extend(str(v) for v in reg)
        else:
            actual_targets.append(str(reg))
    assert actual_targets == outputs
    old_ui, new_ui = {}, {}
    prior, revisions = None, set()
    rows = []
    for i, args in enumerate(SEQUENCE):
        triggers = [] if not i else ["horizon.value", "extra.value"]
        expected = ref.call(ref.dependencies[0]["output"], args, triggers, [None] if events else [])
        publication = candidate.call(STORE, args, triggers, [prior] if events else [])
        received = {}
        if publication:
            value = publication[STORE]
            if events:
                assert value["revision"] not in revisions
                revisions.add(value["revision"])
                if args[1] < 0:
                    assert value["status"] == "error"
                    assert value["results"] == (prior["results"] if prior else None)
                    assert value["metadata"] == (prior["metadata"] if prior else {})
                    assert value["error_message"] == expected[ALERT]
                else:
                    assert value["status"] == "success" and value["error_message"] is None
            before = deepcopy(value)
            for dep in reversed(deps):
                response = candidate.call(dep["output"], [value], [STORE])
                assert received.keys().isdisjoint(response)
                received.update(response)
            assert strict(before) == strict(value)
            prior = value
        old_ui.update(expected)
        new_ui.update(received)
        for slot, key in enumerate(outputs):
            action = "write" if key in expected else "retain"
            observed = "write" if key in received else "retain"
            same = ((key in old_ui) == (key in new_ui)
                    and strict(old_ui.get(key)) == strict(new_ui.get(key)))
            rows.append((i, "grouped" if grouped else "separate", "events-v1" if events else "flat",
                         key, deps[0]["output"] if grouped else key, slot if grouped else "",
                         "write" if publication else "skip", bool(publication), action, observed,
                         same, f"Dash test client, SEQUENCE[{i}]"))
    return rows


class TestModes(unittest.TestCase):
    def test_detect_all_property_regressions(self):
        import render_callbacks as readers
        # Alter one property function at a time in a disposable registration.
        original = readers._PROPERTIES
        for i, (component, prop, fn) in enumerate(original):
            def fault(snapshot, renderer=fn, index=i):
                result = renderer(snapshot)
                if snapshot is None:
                    return result
                if index == 0:
                    result[0]["w1"] += 1
                elif index == 1:
                    result[1]["id"] = "typo"
                elif index == 2:
                    result["data"][0]["y"][0] += 1
                else:
                    result += " "
                return result
            altered = list(original)
            altered[i] = (component, prop, fault)
            with patch.object(readers, "_PROPERTIES", tuple(altered)):
                for grouped in (False, True):
                    rows = compare(grouped, True)
                    self.assertEqual({row[3] for row in rows if not row[10]}, {TARGETS[i]})
        decode = readers._decode
        def faulty_alert(value, events):
            result, alert = decode(value, events)
            return result, "Wrong" if value and value["status"] == "error" else alert
        with patch.object(readers, "_decode", faulty_alert):
            for grouped in (False, True):
                rows = compare(grouped, True)
                self.assertEqual({row[3] for row in rows if not row[10]}, {ALERT})
        swapped = (original[1], original[0], *original[2:])
        with patch.object(readers, "_PROPERTIES", swapped):
            with self.assertRaises(AssertionError):
                compare(True, True)
        self.assertTrue(all(row[10] for row in compare(True, True)))

    def test_all_modes(self):
        for grouped in (False, True):
            for events in (False, True):
                with self.subTest(grouped=grouped, events=events):
                    for row in compare(grouped, events):
                        self.assertEqual(row[8], row[9], row)
                        self.assertTrue(row[10], row)

    def test_corrupt_wrapper_retains_data_and_reports_problem(self):
        for grouped in (False, True):
            app = AppClient(grouped=grouped, events=True)
            out = {}
            for dep in app.dependencies:
                if dep["output"] != STORE:
                    out.update(app.call(dep["output"], [{"schema": "unknown"}], [STORE]))
            self.assertEqual(out, {ALERT: "Invalid stored calculation. Recalculate."})


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    if len(sys.argv) == 1:
        unittest.main()
    else:
        path = Path(sys.argv[1])
        rows = [r for g in (False, True) for e in (False, True) for r in compare(g, e)]
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("x", encoding="utf-8", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(("case_id", "architecture", "wire_format", "target", "binding",
                             "slot", "publication", "invoked", "expected_action", "observed_action",
                             "effective_equal", "evidence"))
            writer.writerows(rows)
        print(len(rows), "property comparisons written to", path)
        if any(row[8] != row[9] or not row[10] for row in rows):
            raise SystemExit("Compatibility mismatch")
