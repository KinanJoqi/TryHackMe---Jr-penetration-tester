import unittest

from casebook.__main__ import ROOT
from casebook.evidence import load_case
from casebook.notebook import render


class NotebookTests(unittest.TestCase):
    def test_report_contains_each_event_once_and_reference_anchors(self):
        case = load_case(ROOT / "restore-drill")
        doc = render(case)
        for key in case.events:
            self.assertEqual(doc.count('id="e-' + key + '"'), 1)
        self.assertIn('href="#e-R1"', doc)

    def test_escaped_observations(self):
        case = load_case(ROOT / "restore-drill")
        case.events["R1"]["summary"] = "<img onerror=alert(1)>"
        self.assertNotIn("<img", render(case))
        self.assertIn("&lt;img", render(case))
