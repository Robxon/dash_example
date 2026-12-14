"""Exercise the actual Dash server endpoints without launching a browser."""
import copy
import json
import unittest

from app import create_app

STORE = "results-store.data"
TARGETS = (
    "orders-table.data", "orders-table.columns", "orders-plot.figure", "total.children"
)
CONTROLS = [{"id": name, "property": "value"} for name in ("horizon", "extra")]


def strict(value):
    # This fixture contains only ordinary JSON values. Keep all list ordering.
    return json.dumps(value, allow_nan=False, sort_keys=True, ensure_ascii=False)


class AppClient:
    def __init__(self, original=False, **settings):
        self.app = create_app(original, **settings)
        self.client = self.app.server.test_client()
        self.dependencies = self.client.get("/_dash-dependencies").get_json()

    def call(self, key, values, changes, states=()):
        binding = self.app.callback_map[key]
        outputs = binding["output"]

        def descriptor(out):
            return {"id": out.component_id, "property": out.component_property}

        spec = (list(map(descriptor, outputs)) if isinstance(outputs, (list, tuple))
                else descriptor(outputs))
        response = self.client.post("/_dash-update-component", json={
            "output": key,
            "outputs": spec,
            "inputs": [{**d, "value": v} for d, v in zip(binding["inputs"], values, strict=True)],
            "state": [{**d, "value": v} for d, v in zip(binding["state"], states, strict=True)],
            "changedPropIds": changes,
        })
        if response.status_code == 204:
            return {}
        if response.status_code != 200:
            raise AssertionError((key, response.status_code, response.get_data(as_text=True)[:300]))
        return {f"{component}.{prop}": value
                for component, props in response.get_json()["response"].items()
                for prop, value in props.items()}

    def render(self, snapshot, order=TARGETS):
        result = {}
        for key in order:
            update = self.call(key, [snapshot], [STORE])
            if update and set(update) != {key}:
                raise AssertionError((key, update.keys()))
            result.update(update)
        return result


class RenderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.old = AppClient(original=True)
        cls.new = AppClient()
        cls.old_key = cls.old.dependencies[0]["output"]

    def test_registered_graph(self):
        self.assertEqual(len(self.old.dependencies), 1)
        self.assertEqual(self.old.dependencies[0]["inputs"], CONTROLS)
        self.assertCountEqual([d["output"] for d in self.new.dependencies], [STORE, *TARGETS])
        for dep in self.new.dependencies:
            self.assertEqual(dep["state"], [])
            inputs = CONTROLS if dep["output"] == STORE else [
                {"id": "results-store", "property": "data"}
            ]
            self.assertEqual(dep["inputs"], inputs)
            self.assertFalse(dep["prevent_initial_call"])

    def test_no_snapshot(self):
        self.assertEqual(self.new.render(None), {})

    def test_event_sequence(self):
        old_ui, new_ui = {}, {}
        cases = [
            (2, 0, []), (2, 25, ["extra.value"]), (10, 25, ["horizon.value"]),
            (10, 25, ["extra.value"]), (10, None, ["extra.value"]),
            (10, 0, ["extra.value"]), (2, 25, ["horizon.value", "extra.value"]),
        ]
        for n, extra, changed in cases:
            with self.subTest(horizon=n, extra=extra, changed=changed):
                original = self.old.call(self.old_key, [n, extra], changed)
                event = self.new.call(STORE, [n, extra], changed)
                if extra is None:
                    self.assertEqual(original, {})
                    self.assertEqual(event, {})
                    self.assertTrue(old_ui)
                else:
                    self.assertEqual(set(original), set(TARGETS))
                    self.assertEqual(set(event), {STORE})
                # Simulate delivery only on a write. Browser scheduling is a separate check.
                rendered = self.new.render(event[STORE], reversed(TARGETS)) if STORE in event else {}
                self.assertEqual(strict(original), strict(rendered))
                old_ui.update(original)
                new_ui.update(rendered)
                self.assertEqual(strict(old_ui), strict(new_ui))

    def test_order_and_isolation(self):
        event = self.new.call(STORE, [10, 0], ["horizon.value"])
        snapshot = dict(reversed(list(event[STORE].items())))
        before = copy.deepcopy(snapshot)
        result = self.new.render(snapshot)
        self.assertEqual(strict(result), strict(self.old.call(self.old_key, [10, 0], [])))
        self.assertEqual(result[TARGETS[1]][-1]["id"], "w10")
        self.assertEqual(result[TARGETS[2]]["data"][0]["x"][1], "W2")
        self.assertEqual(strict(self.new.render(snapshot, reversed(TARGETS))), strict(result))
        for key in TARGETS:
            # Exercise the actual passed object, since an HTTP request serializes its own copy.
            fn = self.new.app.callback_map[key]["callback"].__wrapped__
            fn(snapshot)
            self.assertEqual(strict(snapshot), strict(before))

    def test_negative_controls(self):
        reference = self.old.call(self.old_key, [2, 0], [])
        snapshot = self.new.call(STORE, [2, 0], [])[STORE]
        actual = self.new.render(snapshot)
        self.assertEqual(strict(reference), strict(actual))
        for key, path, wrong in [
            (TARGETS[0], (0, "w1"), 62),
            (TARGETS[1], (1, "id"), "w2"),
            (TARGETS[2], ("data", 0, "y", 0), 62),
            (TARGETS[3], (), "000 orders"),
        ]:
            with self.subTest(key=key):
                changed = copy.deepcopy(actual)
                node = changed
                keys = (key, *path)
                for part in keys[:-1]:
                    node = node[part]
                node[keys[-1]] = wrong
                with self.assertRaises(AssertionError):
                    self.assertEqual(strict(reference), strict(changed))


if __name__ == "__main__":
    unittest.main()
