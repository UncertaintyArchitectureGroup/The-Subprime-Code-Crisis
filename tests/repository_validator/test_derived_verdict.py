"""Derived verdicts (#181, E1-E5 and E8)."""

from __future__ import annotations

import unittest

from tools.repository_validator.derived_verdict import (
    MIXED,
    OPEN,
    PROVISIONAL,
    SUPPORTED,
    TRIANGULATED,
    WEAKENED,
    Row,
    derive_verdict,
)
from tools.repository_validator.evidence_matrix import validate_evidence_matrices

SOURCES = {"P-2026-01", "P-2026-04", "P-2025-03", "P-2025-04"}
HEADER = (
    "| Source | Direction | Strength | Independence family |\n"
    "| --- | --- | --- | --- |\n"
)
PRE = "**Pre-registration —** record: governance/reviews/pre.md · date: 2026-12-14 · post hoc: none"
DIS = "**Disconfirmation —** record: governance/reviews/dis.md · queries: 8 · contrary found: 0"
TRI = "**Triangulation —** designs: nber = quasi-experiment; lab = randomised-experiment"
EXISTING = {"governance/reviews/pre.md", "governance/reviews/dis.md"}

TWO_MODERATE = (
    "| P-2026-01 | Supports | Moderate | nber |\n"
    "| P-2025-03 | Supports | Moderate | lab |\n"
)
MODERATE_AND_WEAK = (
    "| P-2026-01 | Supports | Moderate | nber |\n"
    "| P-2026-04 | Supports | Weak | chen |\n"
)


def summary(verdict: str, direction: str, certainty: str, downgrades: str, flag: str, families: int) -> str:
    return (
        "\n### Summary of findings\n\n"
        "| Hypothesis | Outcome | Verdict | Direction | Certainty | Downgrades | Triangulated "
        "| Supporting families | Test type | What would change it |\n"
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
        f"| COD-1 | Merge rate | {verdict} | {direction} | {certainty} | {downgrades} | {flag} "
        f"| {families} | Hoop | A null replication |\n"
    )


def register(verdict: str, rows: str, assessment: str, records: list[str], prose: str = "Prose.") -> str:
    return (
        "### COD-1 — Example card\n\n"
        f"{prose}\n\n"
        f"**Evidence matrix — COD-1 — verdict: {verdict}**\n\n"
        + HEADER
        + rows
        + "\n"
        + assessment
        + "\n\n"
        + "\n\n".join(records)
        + "\n"
    )


def derived_codes(text: str) -> list[str]:
    return [
        issue.code
        for issue in validate_evidence_matrices(text, SOURCES, lambda p: p in EXISTING)
        if issue.code.startswith("derived-verdict") or issue.code.endswith("assessment-invalid")
    ]


def assessment(certainty: str, start: str, downgrades: str, flag: str, direction: str = "Supports") -> str:
    return (
        f"**Assessment —** direction: {direction} · certainty: {certainty} · start: {start} "
        f"· downgrades: {downgrades} · triangulated: {flag} · derived: yes"
    )


def all_codes(text: str) -> list[str]:
    return [
        issue.code
        for issue in validate_evidence_matrices(text, SOURCES, lambda p: p in EXISTING)
    ]


class DeriveTableTests(unittest.TestCase):
    def rows(self, *specs: tuple[str, str, str]) -> list[Row]:
        return [Row(f"S{i}", d, s, f) for i, (d, s, f) in enumerate(specs)]

    def test_table(self) -> None:
        sup_mod = ("Supports", "Moderate", "a")
        against_mod = ("Weakens", "Moderate", "b")
        against_weak = ("Contradicts", "Weak", "b")
        cannot = ("Cannot distinguish", "Strong", "c")
        self.assertEqual(derive_verdict(self.rows(cannot), "Low", False), OPEN)
        self.assertEqual(derive_verdict(self.rows(sup_mod, against_mod), "Low", False), MIXED)
        self.assertEqual(derive_verdict(self.rows(against_mod), "Low", False), WEAKENED)
        self.assertEqual(derive_verdict(self.rows(against_mod), "Very low", False), OPEN)
        self.assertEqual(derive_verdict(self.rows(sup_mod, against_weak), "Low", False), PROVISIONAL)
        self.assertEqual(derive_verdict(self.rows(sup_mod), "Moderate", False), SUPPORTED)
        self.assertEqual(derive_verdict(self.rows(sup_mod), "Moderate", True), TRIANGULATED)
        self.assertEqual(derive_verdict(self.rows(sup_mod), "Low", True), PROVISIONAL)


class DerivedMatrixTests(unittest.TestCase):
    def test_triangulated_passes_with_all_records(self) -> None:
        text = register(
            TRIANGULATED, TWO_MODERATE, assessment("Moderate", "Moderate", "none", "yes"), [PRE, DIS, TRI]
        ) + summary(TRIANGULATED, "Supports", "Moderate", "none", "yes", 2)
        self.assertEqual(derived_codes(text), [])

    def test_moderate_plus_weak_is_not_triangulated(self) -> None:
        text = register(
            TRIANGULATED,
            MODERATE_AND_WEAK,
            assessment("Moderate", "Moderate", "none", "yes"),
            [PRE, DIS, "**Triangulation —** designs: nber = quasi-experiment; chen = staggered-did"],
        )
        found = derived_codes(text)
        self.assertIn("derived-verdict-triangulation", found)
        self.assertIn("derived-verdict-mismatch", found)

    def test_same_design_is_not_triangulated(self) -> None:
        text = register(
            SUPPORTED,
            TWO_MODERATE,
            assessment("Moderate", "Moderate", "none", "yes"),
            [PRE, DIS, "**Triangulation —** designs: nber = quasi-experiment; lab = quasi-experiment"],
        )
        self.assertIn("derived-verdict-triangulation", derived_codes(text))

    def test_supported_needs_disconfirmation(self) -> None:
        text = register(SUPPORTED, TWO_MODERATE, assessment("Moderate", "Moderate", "none", "no"), [PRE])
        found = derived_codes(text)
        self.assertIn("derived-verdict-disconfirmation", found)
        self.assertIn("derived-verdict-mismatch", found)

    def test_too_few_disconfirmation_queries(self) -> None:
        few = DIS.replace("queries: 8", "queries: 3")
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE, few])
        self.assertIn("derived-verdict-disconfirmation", derived_codes(text))

    def test_low_certainty_derives_provisional(self) -> None:
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE])
        self.assertEqual(derived_codes(text), [])

    def test_preregistration_required_and_post_hoc_downgrade(self) -> None:
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "indirectness", "no"), [])
        self.assertIn("derived-verdict-preregistration", derived_codes(text))
        post_hoc = PRE.replace("post hoc: none", "post hoc: margin changed after results")
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "indirectness", "no"), [post_hoc])
        self.assertIn("derived-verdict-preregistration", derived_codes(text))
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [post_hoc])
        self.assertEqual(derived_codes(text), [])

    def test_missing_record_file(self) -> None:
        missing = PRE.replace("pre.md", "absent.md")
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [missing])
        self.assertIn("derived-verdict-record-missing", derived_codes(text))

    def test_override_must_name_the_derived_verdict(self) -> None:
        good = "**Verdict override —** derived: Provisional support · reason: maintainer view · decision: #181"
        text = register(OPEN, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE, good])
        self.assertNotIn("evidence-matrix-assessment-direction", all_codes(text))
        text += summary(OPEN, "Supports", "Low", "risk of bias", "no", 2)
        self.assertEqual(all_codes(text), [])
        bad = good.replace("Provisional support", "Open")
        text = register(OPEN, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE, bad])
        self.assertIn("derived-verdict-override", derived_codes(text))

    def test_open_derived(self) -> None:
        rows = "| P-2026-01 | Cannot distinguish | Moderate | nber |\n"
        text = register(OPEN, rows, "**Assessment —** direction: Open · certainty: Not assessed · derived: yes", [])
        self.assertEqual(derived_codes(text), [])

    def test_graded_open_from_very_low_contrary_rows(self) -> None:
        rows = "| P-2026-01 | Weakens | Moderate | nber |\n"
        graded = assessment("Very low", "Low", "imprecision", "no", direction="Open")
        text = register(OPEN, rows, graded, [PRE]) + summary(OPEN, "Open", "Very low", "imprecision", "no", 0)
        self.assertEqual(all_codes(text), [])
        ungraded_row = register(OPEN, rows, graded, [PRE]) + summary(OPEN, "Open", "Not assessed", "—", "—", 0)
        self.assertIn("evidence-matrix-summary-mismatch", all_codes(ungraded_row))
        text = register(OPEN, rows, graded.replace(" · derived: yes", ""), [])
        self.assertIn("evidence-matrix-assessment-invalid", all_codes(text))
        no_contrary = "| P-2026-01 | Cannot distinguish | Moderate | nber |\n"
        text = register(OPEN, no_contrary, graded, [PRE])
        self.assertIn("derived-verdict-mismatch", all_codes(text))

    def test_material_contrary_rows_need_a_graded_assessment(self) -> None:
        # The other half of the graded Open: a material contrary row is graded
        # (E1: without a Supports row the verdict depends on the certainty,
        # with one it is Mixed), so "Not assessed" is not for such a matrix
        # (#236, step 7).
        ungraded = "**Assessment —** direction: Open · certainty: Not assessed · derived: yes"
        listed = summary(OPEN, "Open", "Not assessed", "—", "—", 0)
        for direction in ("Weakens", "Contradicts"):
            for strength in ("Moderate", "Strong"):
                rows = f"| P-2026-01 | {direction} | {strength} | nber |\n"
                text = register(OPEN, rows, ungraded, []) + listed
                self.assertEqual(all_codes(text), ["derived-verdict-mismatch"], rows)
            weak = f"| P-2026-01 | {direction} | Weak | nber |\n"
            self.assertEqual(all_codes(register(OPEN, weak, ungraded, []) + listed), [], weak)
        rows = "| P-2026-01 | Weakens | Moderate | nber |\n"
        # A verdict override does not lift it: the assessment still grades the
        # derived verdict that the override names.
        override = "**Verdict override —** derived: Open · reason: maintainer view · decision: #181"
        text = register(PROVISIONAL, rows, ungraded, [override]) + summary(
            PROVISIONAL, "Open", "Not assessed", "—", "—", 0
        )
        self.assertEqual(all_codes(text), ["derived-verdict-mismatch"])
        # With a Supports row as well the rows derive Mixed: the label and the
        # missing grade are both reported.
        both = rows + "| P-2025-03 | Supports | Weak | lab |\n"
        text = register(OPEN, both, ungraded, []) + summary(
            OPEN, "Open", "Not assessed", "—", "—", 1
        )
        self.assertEqual(all_codes(text), ["derived-verdict-mismatch"] * 2)
        # A matrix without "derived: yes" keeps the earlier checks only.
        text = register(OPEN, rows, ungraded.replace(" · derived: yes", ""), []) + listed
        self.assertEqual(all_codes(text), [])

    def test_calibrated_language(self) -> None:
        prose = "The NBER result shows that COD-1 holds."
        text = register(
            PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE], prose
        )
        self.assertIn("derived-verdict-language", derived_codes(text))
        prose = "The NBER result does not show that COD-1 holds; there are signs."
        text = register(
            PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [PRE], prose
        )
        self.assertNotIn("derived-verdict-language", derived_codes(text))

    def test_low_certainty_two_families_is_not_triangulated(self) -> None:
        text = register(
            PROVISIONAL,
            TWO_MODERATE,
            assessment("Low", "Moderate", "indirectness", "no"),
            [PRE, DIS, TRI],
        )
        self.assertEqual(derived_codes(text), [])

    def test_language_boundaries_and_past_forms(self) -> None:
        base = assessment("Low", "Moderate", "risk of bias", "no")
        prose = "The trial showed that COD-1 holds."
        self.assertIn("derived-verdict-language", derived_codes(register(PROVISIONAL, MODERATE_AND_WEAK, base, [PRE], prose)))
        for prose in ("The trial shows that COD-10 holds.", "It can't show that COD-1 holds."):
            self.assertNotIn(
                "derived-verdict-language",
                derived_codes(register(PROVISIONAL, MODERATE_AND_WEAK, base, [PRE], prose)),
            )

    def test_impossible_preregistration_date(self) -> None:
        bad = PRE.replace("2026-12-14", "2026-13-45")
        text = register(PROVISIONAL, MODERATE_AND_WEAK, assessment("Low", "Moderate", "risk of bias", "no"), [bad])
        self.assertIn("derived-verdict-record-invalid", derived_codes(text))

    def test_not_derived_keeps_old_checks(self) -> None:
        text = register(
            TRIANGULATED,
            MODERATE_AND_WEAK,
            "**Assessment —** direction: Supports · certainty: Moderate · start: Moderate "
            "· downgrades: none · triangulated: yes",
            [],
        )
        self.assertEqual(derived_codes(text), [])

    def test_invalid_derived_value(self) -> None:
        text = register(
            PROVISIONAL, MODERATE_AND_WEAK,
            assessment("Low", "Moderate", "risk of bias", "no").replace("derived: yes", "derived: no"),
            [PRE],
        )
        self.assertIn("evidence-matrix-assessment-invalid", derived_codes(text))


if __name__ == "__main__":
    unittest.main()
