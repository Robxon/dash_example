"""Run with python -m unittest discover -s example -p test_store_contract.py -v."""
import unittest
import json
from copy import deepcopy
from store_contract import InvalidSnapshot, previous_results, read_event, rejection, success


def valid(result, metadata):
    return (set(result) == {"April"} and type(result["April"].get("total")) is int
            and metadata in ({}, {"focus": "Pickup"}))


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.payload = {"April": {"total": 0}}
        self.meta = {"focus": "Pickup"}
        self.first = success(self.payload, self.meta, validate=valid, revision=True)

    def test_error_error_retry(self):
        a = rejection("Invalid count", self.first, validate=valid, revision=True)
        b = rejection("Invalid month", a, validate=valid, revision=True)
        c = rejection("Invalid month", b, validate=valid, revision=True)
        restored = previous_results(json.loads(json.dumps(c, allow_nan=False)),
                                    mode="events-v1", validate=valid)
        self.assertEqual(restored, self.payload)
        last = success(restored, self.meta, validate=valid, revision=True)
        self.assertIsNone(last["error_message"])
        self.assertEqual(len({x["revision"] for x in (self.first, a, b, c, last)}), 5)
        for event in (a, b, c):
            self.assertEqual(event["metadata"], self.meta)
            self.assertEqual(event["results"], self.payload)
        restored["April"]["total"] = 5
        self.assertEqual(c["results"]["April"]["total"], 0)

    def test_first_rejection_and_no_revision(self):
        event = rejection("Wrong value", None, validate=valid)
        self.assertNotIn("revision", event)
        self.assertIsNone(event["results"])
        self.assertEqual(event["metadata"], {})

    def test_formats(self):
        self.assertEqual(previous_results(self.payload, mode="flat", validate=valid), self.payload)
        collision = {"status": {"n": 0}, "results": {"n": 7}}
        self.assertEqual(previous_results(collision, mode="flat", validate=lambda r,m: True), collision)
        for value, mode in ((self.first,"flat"), (self.payload,"events-v1"), (self.payload,"unknown")):
            with self.assertRaises(InvalidSnapshot):
                previous_results(value, mode=mode, validate=valid)

    def test_damaged_records(self):
        for name,value in (("schema","v2"), ("status","maybe"), ("results",None),
                           ("results",{"April":{"total":True}}), ("results",{"April":{}}),
                           ("results",{"April":{"total":float("nan")}}), ("metadata",None),
                           ("metadata",{"focus":"Unknown"}), ("error_message","oops"),
                           ("revision",False), ("extra",4)):
            with self.subTest(field=name), self.assertRaises(InvalidSnapshot):
                read_event(dict(self.first, **{name:value}), validate=valid)
        for key in ("schema","status","metadata","results","error_message"):
            item = deepcopy(self.first)
            del item[key]
            with self.assertRaises(InvalidSnapshot):
                read_event(item, validate=valid)


if __name__ == "__main__":
    unittest.main()
