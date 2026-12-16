"""E6 blind double rating (#181): agreement between two strength tables."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools import rating_compare

A = """# Rater A (sonnet)

| Source ID | Hypothesis | Strength | Reason |
| --- | --- | --- | --- |
| P-2026-01 | REV-2 | Moderate | randomised, indirect fit |
| P-2026-02 | REV-2 | Weak | survey |
| P-2026-03 | TST-2 | Strong | RCT, direct |
| P-2026-04 | TST-2 | Weak | vendor cap |
"""

B = """# Rater B (opus)

| Hypothesis | Source ID | Strength |
| --- | --- | --- |
| REV-2 | P-2026-01 | Moderate |
| REV-2 | P-2026-02 | Weak |
| TST-2 | P-2026-03 | Moderate |
| TST-2 | P-2026-05 | Weak |
"""


class RatingCompareTest(unittest.TestCase):
    def test_agreement_disagreement_and_unmatched_rows(self) -> None:
        result = rating_compare.compare(rating_compare.read_ratings(A), rating_compare.read_ratings(B))
        self.assertEqual(result["rated_by_both"], 3)
        self.assertEqual(result["agreed"], 2)
        self.assertAlmostEqual(result["agreement_rate"], 0.667)
        self.assertEqual(len(result["disagreements"]), 1)
        item = result["disagreements"][0]
        self.assertEqual((item["source"], item["rater_a"], item["rater_b"]), ("P-2026-03", "Strong", "Moderate"))
        self.assertEqual(item["cautious"], "Moderate")
        self.assertEqual(result["only_rater_a"], [["P-2026-04", "TST-2"]])
        self.assertEqual(result["only_rater_b"], [["P-2026-05", "TST-2"]])

    def test_kappa(self) -> None:
        self.assertEqual(rating_compare.cohen_kappa([("Weak", "Weak"), ("Strong", "Strong")]), 1.0)
        self.assertIsNone(rating_compare.cohen_kappa([("Weak", "Weak"), ("Weak", "Weak")]))
        self.assertIsNone(rating_compare.cohen_kappa([]))
        # observed 0.5, expected 0.5 -> 0
        pairs = [("Weak", "Weak"), ("Weak", "Strong"), ("Strong", "Weak"), ("Strong", "Strong")]
        self.assertAlmostEqual(rating_compare.cohen_kappa(pairs), 0.0)

    def test_bad_tables_are_rejected(self) -> None:
        with self.assertRaises(rating_compare.TableError):
            rating_compare.read_ratings("no table here")
        with self.assertRaises(rating_compare.TableError):
            rating_compare.read_ratings("| Source ID | Hypothesis | Strength |\n| --- | --- | --- |\n| P-1 | H | High |\n")
        with self.assertRaises(rating_compare.TableError):
            rating_compare.read_ratings(
                "| Source ID | Hypothesis | Strength |\n| --- | --- | --- |\n| P-1 | H | Weak |\n| P-1 | H | Strong |\n"
            )

    def test_exit_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.md", Path(tmp) / "b.md"
            a.write_text(A, encoding="utf-8")
            b.write_text(B, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b)]), 1)
            self.assertEqual(rating_compare.main([str(a), str(a)]), 0)
            self.assertEqual(rating_compare.main([str(a), str(Path(tmp) / "missing.md")]), 2)


if __name__ == "__main__":
    unittest.main()
