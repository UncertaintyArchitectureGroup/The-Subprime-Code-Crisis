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


DIRECTION_A = """| Source ID | Hypothesis | Direction | Reason |
| --- | --- | --- | --- |
| P-2026-01 | HUM-3 premise | Consistent | neighbour, ALT-3 |
| P-2026-02 | HUM-3 premise | Consistent | ALT-5 |
| P-2026-03 | HUM-3 premise | Not informative | no-measure |
| P-2026-04 | HUM-3 premise | Supports | — |
"""

DIRECTION_B = """| Source ID | Hypothesis | Direction | Reason |
| --- | --- | --- | --- |
| P-2026-01 | HUM-3 premise | Consistent | neighbour |
| P-2026-02 | HUM-3 premise | Not informative | no-exposure |
| P-2026-03 | HUM-3 premise | Weakens | — |
| P-2026-04 | HUM-3 premise | Consistent | ALT-3 |
"""


class DirectionCompareTest(unittest.TestCase):
    """#236: two blind labellings of row direction."""

    def result(self) -> dict:
        levels = rating_compare.DIRECTION_LEVELS
        return rating_compare.compare(
            rating_compare.read_ratings(DIRECTION_A, "Direction", levels),
            rating_compare.read_ratings(DIRECTION_B, "Direction", levels),
            levels,
        )

    def test_the_more_cautious_label_prevails(self) -> None:
        result = self.result()
        self.assertEqual(result["agreed"], 1)
        prevailing = {item["source"]: item["cautious"] for item in result["disagreements"]}
        self.assertEqual(prevailing["P-2026-02"], "Not informative")  # over Consistent
        self.assertEqual(prevailing["P-2026-03"], "Weakens")  # a contrary label over both
        self.assertEqual(prevailing["P-2026-04"], "Consistent")  # over Supports

    def test_reason_differences_are_reported(self) -> None:
        levels = rating_compare.DIRECTION_LEVELS
        a = rating_compare.read_ratings(DIRECTION_A, "Direction", levels)
        b = rating_compare.read_ratings(DIRECTION_B, "Direction", levels)
        differences = rating_compare.reason_differences(
            a, b,
            rating_compare.read_ratings(DIRECTION_A, "Reason", None),
            rating_compare.read_ratings(DIRECTION_B, "Reason", None),
        )
        # Same direction (Consistent), different blocking reasons.
        self.assertEqual([item["source"] for item in differences], ["P-2026-01"])
        self.assertEqual(differences[0]["rater_a"], "ALT-3, neighbour")
        self.assertEqual(differences[0]["rater_b"], "neighbour")

    def test_reason_difference_alone_is_unresolved(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            a, b = Path(directory) / "a.md", Path(directory) / "b.md"
            a.write_text(DIRECTION_A, encoding="utf-8")
            b.write_text(DIRECTION_A.replace("neighbour, ALT-3", "ALT-3"), encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 1)
            # Order and spacing of the items do not count as a difference.
            b.write_text(DIRECTION_A.replace("neighbour, ALT-3", "ALT-3,neighbour"), encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 0)

    def test_unknown_reason_items_are_reported(self) -> None:
        # #236, version 3: a ``Reason`` item that is not a code the rules
        # define is reported, and the row stays unresolved.
        table = DIRECTION_A.replace("no-measure", "no-data").replace(
            "neighbour, ALT-3", "neighbour, a plausible rival"
        )
        reasons = rating_compare.read_ratings(table, "Reason", None)
        clean = rating_compare.read_ratings(DIRECTION_A, "Reason", None)
        found = rating_compare.unknown_reasons(reasons, clean)
        self.assertEqual(
            [(item["source"], item["rater"], item["items"]) for item in found],
            [("P-2026-01", "A", ["a plausible rival"]), ("P-2026-03", "A", ["no-data"])],
        )
        self.assertEqual(rating_compare.unknown_reasons(clean, clean), [])
        with tempfile.TemporaryDirectory() as directory:
            a, b = Path(directory) / "a.md", Path(directory) / "b.md"
            # Both labellers wrote the same unknown item: the directions and
            # the reasons agree, and the row is still unresolved.
            a.write_text(table, encoding="utf-8")
            b.write_text(table, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 1)
            self.assertEqual(
                rating_compare.main([str(a), str(b), "--direction", "--json"]), 1
            )
            # A known code in place of the unknown items resolves the row.
            a.write_text(DIRECTION_A, encoding="utf-8")
            b.write_text(DIRECTION_A, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 0)

    def test_known_reason_codes_are_the_validators(self) -> None:
        from tools.repository_validator.evidence_matrix import (
            MEASUREMENT_CODES,
            NOT_INFORMATIVE_CODES,
        )

        self.assertIn("outside-population", NOT_INFORMATIVE_CODES)
        for item in (*NOT_INFORMATIVE_CODES, *MEASUREMENT_CODES, "neighbour", "—",
                     "ALT-3", "ALT-6b", "H0-A", "COD-1"):
            self.assertTrue(rating_compare.is_known_reason(item), item)
        for item in ("", "-", "no-data", "P-2026-01", "ALT-3 and ALT-5", "Neighbour",
                     "outside population"):
            self.assertFalse(rating_compare.is_known_reason(item), item)

    def test_empty_reason_cell_is_reported(self) -> None:
        table = DIRECTION_A.replace("| Supports | — |", "| Supports |  |")
        reasons = rating_compare.read_ratings(table, "Reason", None)
        found = rating_compare.unknown_reasons(reasons, reasons)
        self.assertEqual(
            [(item["source"], item["rater"], item["items"]) for item in found],
            [("P-2026-04", "A", [""]), ("P-2026-04", "B", [""])],
        )

    def test_code_marks_around_reason_items_are_ignored(self) -> None:
        # Independent review 1 of version 3, point 6: one labeller writes the
        # items as code and the other does not; the reasons are the same.
        marked = DIRECTION_A.replace("neighbour, ALT-3", "`neighbour`, `ALT-3`").replace(
            "no-measure", "`no-measure`"
        )
        a = rating_compare.read_ratings(DIRECTION_A, "Direction", rating_compare.DIRECTION_LEVELS)
        plain_reasons = rating_compare.read_ratings(DIRECTION_A, "Reason", None)
        marked_reasons = rating_compare.read_ratings(marked, "Reason", None)
        self.assertEqual(rating_compare.reason_differences(a, a, marked_reasons, plain_reasons), [])
        self.assertEqual(rating_compare.unknown_reasons(marked_reasons, plain_reasons), [])
        self.assertEqual(
            rating_compare.reason_items(" `neighbour` , `ALT-3`"), ["neighbour", "ALT-3"]
        )
        with tempfile.TemporaryDirectory() as directory:
            left, right = Path(directory) / "a.md", Path(directory) / "b.md"
            left.write_text(marked, encoding="utf-8")
            right.write_text(DIRECTION_A, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(left), str(right), "--direction"]), 0)

    def test_old_value_is_rejected(self) -> None:
        with self.assertRaises(rating_compare.TableError):
            rating_compare.read_ratings(
                DIRECTION_A.replace("Supports", "Cannot distinguish"),
                "Direction",
                rating_compare.DIRECTION_LEVELS,
            )

    def test_cli_flag(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            a, b = Path(directory) / "a.md", Path(directory) / "b.md"
            a.write_text(DIRECTION_A, encoding="utf-8")
            b.write_text(DIRECTION_A, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 0)
            b.write_text(DIRECTION_B, encoding="utf-8")
            self.assertEqual(rating_compare.main([str(a), str(b), "--direction"]), 1)


if __name__ == "__main__":
    unittest.main()
