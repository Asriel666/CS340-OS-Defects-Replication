import sqlite3
import unittest

from label_sensitivity import compare, overlay, ranks
from review_audit import read_decisions, reconcile


class ReviewAuditTests(unittest.TestCase):
    def test_reject_duplicate_decision_even_if_identical(self):
        line = "| 1 | task | 系统层次 | Kernel | Framework | Kernel | **Kernel** | evidence |"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            read_decisions(line + "\n" + line)

    def test_every_archived_disagreement_points_to_a_unique_signed_decision(self):
        rows, summary = reconcile()
        decisions = [row["decision_row"] for row in rows if row["decision_row"]]
        self.assertEqual(len(set(decisions)), 12)
        self.assertEqual(len(rows), 36)
        self.assertEqual(summary["different_from_paper"], 9)
        self.assertEqual(summary["agreement"]["a_vs_b"]["matched"], 34)

    def test_mismatched_source_label_rolls_back_entire_overlay(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.execute("CREATE TABLE labels(os, bug, field, label)")
        db.execute("INSERT INTO labels VALUES ('Linux','1','os_layer','Kernel')")
        db.commit()
        item = dict(os="Linux", bug_id="1", dimension="os_layer", paper="Kernel", final="Framework")
        with self.assertRaisesRegex(ValueError, "released data"):
            overlay(db, [item, dict(item, bug_id="unknown")])
        self.assertEqual(db.execute("SELECT label FROM labels").fetchone(), ("Kernel",))

    def test_tied_zeros_and_positive_counts_take_average_ranks(self):
        self.assertEqual(ranks([2, 0, 2, 0, 5]), [3.5, 1.5, 3.5, 1.5, 5])

    def test_missing_comparison_fails_even_if_available_values_agree(self):
        with self.assertRaisesRegex(ValueError, "561"):
            compare({}, {}, {})


if __name__ == "__main__":
    unittest.main()
