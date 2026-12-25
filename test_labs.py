import unittest
from evidence import review

A = "Registration closes 2032-06-12."
B = "Revised cutoff 2032-06-19."
D = "2032-06-19"


class EvidenceTests(unittest.TestCase):
    def test_revision_wins_in_either_order(self):
        for source in (A + "\n" + B, B + "\n" + A):
            self.assertEqual(review(source, D, B), "SUPPORTED")

    def test_real_but_stale_quote(self):
        self.assertEqual(review(A + "\n" + B, "2032-06-12", A), "REVIEW_EVIDENCE")

    def test_wrong_quote(self):
        self.assertEqual(review(B, D, A), "REVIEW_EVIDENCE")

    def test_conflicting_revisions(self):
        source = B + "\nRevised cutoff 2032-06-20."
        self.assertEqual(review(source, D, B), "REVIEW_CONFLICT")

    def test_missing(self):
        self.assertEqual(review("Show starts 2032-06-19.", None, None), "REVIEW_MISSING")

    def test_invalid_calendar_date(self):
        self.assertEqual(review("Registration closes 2032-02-30.", D, B), "REVIEW_DATE")

    def test_unparsed_revision(self):
        self.assertEqual(review(A + "\nRevised cutoff TBD", D, B), "REVIEW_FORMAT")
