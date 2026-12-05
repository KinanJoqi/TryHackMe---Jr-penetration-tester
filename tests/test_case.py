import csv
import unittest

from check_case import EVENTS, grade


class CaseTests(unittest.TestCase):
    def check(self, allow, deny):
        with EVENTS.open(newline="") as stream:
            return grade(dict(unexpected_allow=allow, later_denial=deny), csv.DictReader(stream))

    def test_evidence_pair(self):
        self.assertTrue(all(self.check("E03", "E05").values()))

    def test_scope_and_order(self):
        for wrong in ("E01", "E02", "E04", "missing"):
            self.assertFalse(any(self.check(wrong, "E05").values()))
        self.assertFalse(self.check("E03", "E03")["later_denial"])

    def test_answer_schema(self):
        with self.assertRaises(ValueError):
            grade({}, [])
