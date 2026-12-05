import unittest

from casebook.evidence import load_case, utc, validate_graph
from casebook.grading import grade
from casebook.__main__ import ROOT


class WorkbookTests(unittest.TestCase):
    def test_all_cases_load_and_keys_grade(self):
        for path in ROOT.iterdir():
            with self.subTest(path=path):
                case = load_case(path)
                answers = {q["key"]: q["answer"] for q in case.questions}
                result = grade(case, answers)
                self.assertEqual(result["correct"], result["total"])
                self.assertEqual(result["total"], 3)
                for q in case.questions:
                    if q["mode"] == "set":
                        self.assertEqual(grade(case, {**answers, q["key"]: answers[q["key"]][::-1]})["correct"], 3)

    def test_transitive_trace(self):
        case = load_case(ROOT / "restore-drill")
        ids = [e["id"] for e in case.ancestors("R7")]
        self.assertIn("R1", ids)
        self.assertNotIn("R8", ids)
        self.assertEqual(len(ids), len(set(ids)))

    def test_cycles_and_missing_links(self):
        for graph in ({"a":{"links":["b"]}}, {"a":{"links":["b"]},"b":{"links":["a"]}}):
            with self.assertRaises(ValueError):
                validate_graph(graph)

    def test_normalization_and_nonlocal_clock(self):
        self.assertEqual(utc("2026-04-04T10:00:30+02:00", 30), "2026-04-04T08:00:00+00:00")
        with self.assertRaises(ValueError):
            utc("2026-04-04T10:00:30", 0)

    def test_unknown_answer_and_partial_score(self):
        case = load_case(ROOT / "restore-drill")
        empty = {q["key"]: [] for q in case.questions}
        self.assertEqual(grade(case, empty)["correct"], 0)
        empty[case.questions[0]["key"]] = ["unknown"]
        with self.assertRaises(ValueError):
            grade(case, empty)
