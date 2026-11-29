from __future__ import annotations

from pathlib import Path
import unittest

from tools.repository_validator.evidence_matrix import (
    HYPOTHESIS_REGISTER,
    hypothesis_ids,
    validate_evidence_matrices,
)
from tools.repository_validator.validator import validate_repository


REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCES = {"P-2026-01", "P-2026-04", "P-2025-03"}
HEADER = (
    "| Source | Direction | Strength | Independence family |\n"
    "| --- | --- | --- | --- |\n"
)


def card(verdict: str, rows: str, *, card_id: str = "H0-A", label_id: str = "H0-A") -> str:
    return (
        f"### {card_id} — Example card\n\n"
        "Prose verdict text.\n\n"
        f"**Evidence matrix — {label_id} — verdict: {verdict}**\n\n"
        + HEADER
        + rows
    )


TRIANGULATED_ROWS = (
    "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
    "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
)


def codes(text: str, sources: set[str] | None = SOURCES) -> list[str]:
    return [issue.code for issue in validate_evidence_matrices(text, sources)]


def register() -> str:
    return (REPO_ROOT / HYPOTHESIS_REGISTER).read_text(encoding="utf-8")


def inject(text: str, heading: str, addition: str) -> str:
    """Insert ``addition`` as a paragraph after the first line starting with ``heading``."""
    lines = text.splitlines()
    index = next(i for i, line in enumerate(lines) if line.startswith(heading))
    return "\n".join(lines[: index + 1] + ["", addition, ""] + lines[index + 1 :]) + "\n"


class EvidenceMatrixTests(unittest.TestCase):
    def test_current_repository_passes(self) -> None:
        self.assertEqual(validate_repository(REPO_ROOT), ())
        text = (REPO_ROOT / HYPOTHESIS_REGISTER).read_text(encoding="utf-8")
        self.assertEqual(codes(text, None), [])

    def test_register_without_matrix_passes(self) -> None:
        self.assertEqual(codes("### H0-A — Card\n\nNo matrix yet.\n"), [])

    def test_valid_provisional_matrix_passes(self) -> None:
        text = card(
            "Provisional support",
            "| P-2026-01 | Supports | Moderate | nber-marketplace |\n",
        )
        self.assertEqual(codes(text), [])

    def test_triangulated_with_two_supporting_families_passes(self) -> None:
        text = card(
            "Plausible — triangulated",
            "| `P-2026-01` | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n",
        )
        self.assertEqual(codes(text), [])

    def test_triangulated_with_one_family_fails(self) -> None:
        text = card(
            "Plausible — triangulated",
            "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | nber-marketplace |\n",
        )
        self.assertEqual(codes(text), ["evidence-matrix-triangulation"])

    def test_triangulated_with_opposite_directions_fails(self) -> None:
        text = card(
            "Plausible — triangulated",
            "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Weakens | Strong | chen-stratton-firms |\n",
        )
        self.assertEqual(codes(text), ["evidence-matrix-triangulation"])

    def test_unknown_source_fails(self) -> None:
        text = card("Open", "| P-2099-99 | Supports | Weak | other |\n")
        self.assertEqual(codes(text), ["evidence-matrix-source-unknown"])

    def test_vocabularies_are_enforced(self) -> None:
        text = card("Likely", "| P-2026-01 | Confirms | Huge | Not A Label |\n")
        self.assertEqual(
            sorted(codes(text)),
            sorted(
                [
                    "evidence-matrix-verdict-invalid",
                    "evidence-matrix-direction-invalid",
                    "evidence-matrix-strength-invalid",
                    "evidence-matrix-family-invalid",
                ]
            ),
        )

    def test_issue_line_points_to_row(self) -> None:
        text = card(
            "Open",
            "| P-2026-01 | Supports | Weak | one |\n| P-2099-99 | Supports | Weak | two |\n",
        )
        issues = validate_evidence_matrices(text, SOURCES)
        self.assertEqual(len(issues), 1)
        self.assertEqual(text.splitlines()[issues[0].line - 1].split("|")[1].strip(), "P-2099-99")

    def test_label_must_match_card_heading(self) -> None:
        text = card(
            "Open",
            "| P-2026-01 | Supports | Weak | one |\n",
            label_id="H0-B",
        )
        self.assertEqual(codes(text), ["evidence-matrix-card-mismatch"])

    def test_matrix_without_label_fails(self) -> None:
        text = "### H0-A — Card\n\n" + HEADER + "| P-2026-01 | Supports | Weak | one |\n"
        self.assertEqual(codes(text), ["evidence-matrix-label-missing"])

    def test_label_without_matrix_fails(self) -> None:
        text = "### H0-A — Card\n\n**Evidence matrix — H0-A — verdict: Open**\n\nProse.\n"
        self.assertEqual(codes(text), ["evidence-matrix-table-missing"])

    def test_empty_matrix_fails(self) -> None:
        self.assertEqual(codes(card("Open", "")), ["evidence-matrix-empty"])

    def test_repeated_source_in_one_matrix_fails(self) -> None:
        text = card(
            "Plausible — triangulated",
            "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-01 | Supports | Strong | other-family |\n",
        )
        self.assertEqual(
            sorted(codes(text)),
            ["evidence-matrix-source-repeated", "evidence-matrix-triangulation"],
        )

    def test_second_matrix_for_same_hypothesis_fails(self) -> None:
        text = (
            card("Open", "| P-2026-01 | Supports | Weak | one |\n")
            + "\n**Evidence matrix — H0-A — verdict: Provisional support**\n\n"
            + HEADER
            + "| P-2026-04 | Supports | Moderate | two |\n"
        )
        self.assertEqual(codes(text), ["evidence-matrix-duplicate"])

    def test_split_verdict_with_distinct_parts_passes(self) -> None:
        text = (
            "### H0-B — Example card\n\n"
            "**Evidence matrix — H0-B (attenuation premise) — verdict: Provisional support**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n\n"
            "**Evidence matrix — H0-B (capacity mechanism) — verdict: Open**\n\n"
            + HEADER
            + "| P-2026-04 | Cannot distinguish | Weak | chen-stratton-firms |\n"
        )
        self.assertEqual(codes(text), [])

    def test_split_verdict_with_repeated_part_fails(self) -> None:
        text = (
            "### H0-B — Example card\n\n"
            "**Evidence matrix — H0-B (premise) — verdict: Provisional support**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | one |\n\n"
            "**Evidence matrix — H0-B (premise) — verdict: Open**\n\n"
            + HEADER
            + "| P-2026-04 | Supports | Weak | two |\n"
        )
        self.assertEqual(codes(text), ["evidence-matrix-duplicate"])

    def test_split_part_mixed_with_unscoped_matrix_fails(self) -> None:
        text = (
            card("Open", "| P-2026-01 | Supports | Weak | one |\n")
            + "\n**Evidence matrix — H0-A (premise) — verdict: Open**\n\n"
            + HEADER
            + "| P-2026-04 | Supports | Weak | two |\n"
        )
        self.assertEqual(codes(text), ["evidence-matrix-duplicate"])

    def test_triangulated_verdict_without_matrix_fails(self) -> None:
        text = (
            "### COD-1 — Example card\n\n"
            "**Assessment verdict, 2026-12-01:** COD-1 **Plausible — triangulated**\n"
            "for the bounded proposition.\n"
        )
        self.assertEqual(codes(text), ["evidence-matrix-triangulated-missing"])

    def test_triangulated_verdict_with_matrix_passes(self) -> None:
        text = (
            "### COD-1 — Example card\n\n"
            "**Verdict:** **Plausible — triangulated**.\n\n"
            "**Evidence matrix — COD-1 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
        )
        self.assertEqual(codes(text), [])

    def test_assessment_paragraph_without_verdict_word_fails(self) -> None:
        # The register's second convention: "**Assessment after #N, date:**".
        text = (
            "### COD-1 — Example card\n\n"
            "**Assessment after #150, 2026-12-01:** COD-1 is now\n"
            "**Plausible — triangulated** for the bounded proposition.\n"
        )
        self.assertEqual(codes(text), ["evidence-matrix-triangulated-missing"])

    def test_plain_paragraph_and_list_item_fail(self) -> None:
        paragraph = (
            "### COD-1 — Example card\n\n"
            "The verdict on 2026-12-01 is Plausible — triangulated.\n"
        )
        self.assertEqual(codes(paragraph), ["evidence-matrix-triangulated-missing"])
        list_item = (
            "### COD-1 — Example card\n\n"
            "Assessment on 2026-12-01:\n"
            "- first point, no verdict;\n"
            "- COD-1: Plausible — triangulated.\n"
        )
        issues = validate_evidence_matrices(list_item, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertEqual(issues[0].line, 5)

    def test_hyphen_and_case_variants_fail(self) -> None:
        for spelling in (
            "Plausible - triangulated",
            "Plausible – triangulated",
            "Plausible—triangulated",
            "plausible - Triangulated",
        ):
            with self.subTest(spelling=spelling):
                text = f"### COD-1 — Example card\n\nVerdict: {spelling}.\n"
                self.assertEqual(codes(text), ["evidence-matrix-triangulated-missing"])

    def test_two_id_card_needs_matrix_for_each_triangulated_id(self) -> None:
        text = (
            "### Code — COD-1 and COD-2\n\n"
            "**Assessment after #150, 2026-12-01:** COD-1 and COD-2 are both\n"
            "**Plausible — triangulated**.\n\n"
            + "**Evidence matrix — COD-1 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
        )
        issues = validate_evidence_matrices(text, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertIn("COD-2", issues[0].message)

    def test_every_triangulated_sentence_in_a_paragraph_is_checked(self) -> None:
        text = (
            "### Code — COD-1 and COD-2\n\n"
            "COD-1 is Plausible — triangulated. COD-2 is Plausible — triangulated.\n\n"
            + "**Evidence matrix — COD-1 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        issues = validate_evidence_matrices(text, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertIn("COD-2", issues[0].message)

    def test_two_id_card_with_one_triangulated_id_passes(self) -> None:
        text = (
            "### Code — COD-1 and COD-2\n\n"
            "**Assessment, 2026-12-01:** COD-1 is **Plausible — triangulated**;\n"
            "COD-2 remains **Open**.\n\n"
            + "**Evidence matrix — COD-1 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
        )
        self.assertEqual(codes(text), [])

    def test_mention_without_id_covers_every_card_id(self) -> None:
        text = (
            "### Code — COD-1 and COD-2\n\n"
            "Verdict: Plausible — triangulated.\n\n"
            + "**Evidence matrix — COD-1 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
        )
        issues = validate_evidence_matrices(text, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertIn("COD-2", issues[0].message)

    def test_triangulated_split_part_covers_its_id(self) -> None:
        text = (
            "### H0-B — Example card\n\n"
            "The attenuation premise is Plausible — triangulated.\n\n"
            "**Evidence matrix — H0-B (attenuation premise) — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + "| P-2026-01 | Supports | Moderate | nber-marketplace |\n"
            "| P-2026-04 | Supports | Strong | chen-stratton-firms |\n"
        )
        self.assertEqual(codes(text), [])

    def test_documented_limits(self) -> None:
        # Limit 1: a negated mention inside a card still fails (fails closed).
        negated = (
            "### COD-1 — Example card\n\n"
            "**Assessment history:** no **Plausible — triangulated** verdict is assigned.\n\n"
            "**Verdict: Open.**\n"
        )
        self.assertEqual(codes(negated), ["evidence-matrix-triangulated-missing"])
        # Limit 2: text outside a card (a heading without a hypothesis ID) is not
        # checked, including evidence entries such as E-NBER, comparisons such as
        # "C1 — P-2026-01" and a sub-heading inside a card.
        outside = (
            "## Common assessment contract\n\n"
            "No full-chain **Plausible — triangulated** verdict is assigned.\n"
        )
        self.assertEqual(codes(outside), [])
        for heading in (
            "### E-NBER",
            "### E-PENG",
            "### E-Xu",
            "### C1 — P-2026-01: NBER, coding activity and releases",
            "### Q1. Does additional work exceed delivery capability?",
        ):
            with self.subTest(heading=heading):
                self.assertEqual(codes(f"{heading}\n\nNo Plausible — triangulated verdict.\n"), [])
        subheading = "### COD-1 — Example card\n\n#### Assessment\n\nPlausible — triangulated.\n"
        self.assertEqual(codes(subheading), [])
        # Limit 3: a verdict not spelled as the canonical words is not detected.
        paraphrase = "### COD-1 — Example card\n\nCOD-1 is now triangulated and plausible.\n"
        self.assertEqual(codes(paraphrase), [])
        # Limit 4: a colon ends a sentence, so "COD-2: Plausible — triangulated."
        # names no ID in its own sentence and is attributed to every ID in the
        # unit (fails closed for COD-1 here).
        colon = (
            "### Code — COD-1 and COD-2\n\n"
            "COD-1: Open. COD-2: Plausible — triangulated.\n\n"
            "**Evidence matrix — COD-2 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        issues = validate_evidence_matrices(colon, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertIn("COD-1", issues[0].message)
        # Limit 5: an ID named only for contrast in the verdict sentence takes the
        # mention, so the hypothesis the sentence describes is not checked.
        contrast = (
            "### Code — COD-1 and COD-2\n\n"
            "Unlike COD-2, the first hypothesis is Plausible — triangulated.\n\n"
            "**Evidence matrix — COD-2 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        self.assertEqual(codes(contrast), [])

    def test_existing_card_without_matrix_and_with_other_verdict_passes(self) -> None:
        # Existing cards receive matrices through their owning cluster issue.
        text = "### COD-1 — Example card\n\n**Starting verdict:** COD-1 **Provisional support**.\n"
        self.assertEqual(codes(text), [])

    def test_register_id_forms_are_recognised(self) -> None:
        cases = {
            "## H0: separate the premise, mechanism, consequences and remedy": ["H0"],
            "### H0-B — Complementary constraints": ["H0-B"],
            "### H0-R — Rebalancing improves the system": ["H0-R"],
            "## H1–H5 continuity": ["H1", "H2", "H3", "H4", "H5"],
            "### H3 — Scope and verification demand": ["H3"],
            "### Code — COD-1 and COD-2": ["COD-1", "COD-2"],
            "### Integration — INTG-1 and INTG-2": ["INTG-1", "INTG-2"],
            "### DEBT-1 — Retained obligations": ["DEBT-1"],
            "### ALT-6 — Net value": ["ALT-6"],
            "### ALT-6a — Positive net value": ["ALT-6a"],
            "### E-NBER": [],
            "### E-PENG": [],
            "### E-METR-Horizon": [],
            "### C1 — P-2026-01: NBER, coding activity and releases": [],
            "### Q1. Does additional work exceed delivery capability?": [],
        }
        for heading, expected in cases.items():
            with self.subTest(heading=heading):
                self.assertEqual(hypothesis_ids(heading), expected)

    def test_live_register_headings_cover_every_card(self) -> None:
        headings = [
            line for line in register().splitlines() if line.startswith("#")
        ]
        ids = [i for heading in headings for i in hypothesis_ids(heading)]
        for expected in ("H0", "H0-A", "H0-R", "H1", "H5", "ALT-6", "COD-1", "BAL-1"):
            self.assertIn(expected, ids)
        # No evidence entry (E-NBER), Source ID (P-2026-01), comparison (C1) or
        # question (Q1) heading is read as a hypothesis ID.
        self.assertFalse(
            [i for i in ids if i.startswith(("E-", "P-")) or i[:2] in ("C1", "Q1")]
        )

    def test_h0_heading_is_a_card(self) -> None:
        heading = "## H0: separate the premise, mechanism, consequences and remedy"
        text = f"{heading}\n\n**Whole-thesis verdict:** H0 **Plausible — triangulated**.\n"
        self.assertEqual(codes(text), ["evidence-matrix-triangulated-missing"])
        with_matrix = (
            text
            + "\n**Evidence matrix — H0 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        self.assertEqual(codes(with_matrix), [])
        # The live register: a whole-thesis verdict under its H0 heading is checked.
        live = inject(register(), "## H0: ", "H0 is **Plausible — triangulated**.")
        issues = validate_evidence_matrices(live, None)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertTrue(issues[0].message.startswith("H0:"))

    def test_h1_to_h5_headings_are_cards(self) -> None:
        for number in range(1, 6):
            with self.subTest(hypothesis=f"H{number}"):
                text = (
                    f"### H{number} — Earlier test\n\n"
                    "Verdict: Plausible — triangulated.\n"
                )
                self.assertEqual(codes(text), ["evidence-matrix-triangulated-missing"])
                with_matrix = (
                    text
                    + f"\n**Evidence matrix — H{number} — verdict: Plausible — triangulated**\n\n"
                    + HEADER
                    + TRIANGULATED_ROWS
                )
                self.assertEqual(codes(with_matrix), [])
        # A range heading names every ID in it, in both checks.
        live = inject(register(), "## H1–H5 continuity", "H3 is Plausible — triangulated.")
        issues = validate_evidence_matrices(live, None)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertTrue(issues[0].message.startswith("H3:"))
        ranged = (
            "## H1–H5 continuity\n\n"
            "H3 is Plausible — triangulated.\n\n"
            "**Evidence matrix — H3 — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        self.assertEqual(codes(ranged), [])

    def test_lower_case_suffix_ids(self) -> None:
        mention = "### ALT-6 — Net value\n\nALT-6a is Plausible — triangulated.\n"
        issues = validate_evidence_matrices(mention, SOURCES)
        self.assertEqual([i.code for i in issues], ["evidence-matrix-triangulated-missing"])
        self.assertTrue(issues[0].message.startswith("ALT-6a:"))
        # The same ID form is accepted by label validation and by the triangulated
        # check: a matrix labelled ALT-6a, or ALT-6 (ALT-6a), under the ALT-6 heading.
        for label in ("ALT-6a", "ALT-6 (ALT-6a)"):
            with self.subTest(label=label):
                text = (
                    mention
                    + f"\n**Evidence matrix — {label} — verdict: Plausible — triangulated**\n\n"
                    + HEADER
                    + TRIANGULATED_ROWS
                )
                self.assertEqual(codes(text), [])
        # A matrix for ALT-6b does not cover a mention of ALT-6a.
        other = (
            mention
            + "\n**Evidence matrix — ALT-6b — verdict: Plausible — triangulated**\n\n"
            + HEADER
            + TRIANGULATED_ROWS
        )
        self.assertEqual(codes(other), ["evidence-matrix-triangulated-missing"])
        # A card headed with the suffixed ID itself.
        headed = "### ALT-6a — Positive net value\n\nVerdict: Plausible — triangulated.\n"
        self.assertEqual(codes(headed), ["evidence-matrix-triangulated-missing"])
        # A suffixed ID does not belong to another base ID's card.
        foreign = card(
            "Open", "| P-2026-01 | Supports | Weak | one |\n", card_id="ALT-5", label_id="ALT-6a"
        )
        self.assertEqual(codes(foreign), ["evidence-matrix-card-mismatch"])

    def test_evidence_entries_are_not_cards(self) -> None:
        for heading in ("### E-NBER", "### E-PENG"):
            with self.subTest(heading=heading):
                live = inject(register(), heading, "No **Plausible — triangulated** verdict.")
                self.assertEqual(codes(live, None), [])
                # Nor can a matrix be labelled with an evidence-entry ID.
                text = card(
                    "Open",
                    "| P-2026-01 | Supports | Weak | one |\n",
                    card_id=heading[4:],
                    label_id=heading[4:],
                )
                self.assertEqual(codes(text), ["evidence-matrix-card-mismatch"])

    def test_fenced_example_is_ignored(self) -> None:
        text = "```markdown\n" + card("Plausible — triangulated", "| X | Y | Z | W |\n") + "```\n"
        self.assertEqual(codes(text), [])


if __name__ == "__main__":
    unittest.main()
