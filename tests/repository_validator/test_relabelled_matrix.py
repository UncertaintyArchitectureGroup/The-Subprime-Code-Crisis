"""Re-labelled matrices, coherence lines and occurrence parts (#236)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools.repository_validator.derived_verdict import (
    OPEN,
    PROVISIONAL,
    SUPPORTED,
    Row,
    derive_verdict,
    record_says_results_seen,
)
from tools.repository_validator.evidence_matrix import (
    NOT_INFORMATIVE_CODES,
    OCCURRENCE_DISCLAIMER,
    coherence_line,
    validate_evidence_matrices,
)
from tools.repository_validator.hypothesis_cards import status_rows

SOURCES = {"P-2026-01", "P-2026-04", "P-2025-03", "P-2025-04"}
HEADER = (
    "| Source | Direction | Reason | Strength | Independence family |\n"
    "| --- | --- | --- | --- | --- |\n"
)
OLD_HEADER = (
    "| Source | Direction | Strength | Independence family |\n"
    "| --- | --- | --- | --- |\n"
)
PRE = "**Pre-registration —** record: governance/reviews/pre.md · date: 2026-12-26 · post hoc: none"
RETRO = "**Pre-registration —** record: retrospective · date: 2026-12-26 · post hoc: none"
DIS = "**Disconfirmation —** record: governance/reviews/dis.md · queries: 8 · contrary found: 0"
EXISTING = {"governance/reviews/pre.md", "governance/reviews/dis.md"}
OPEN_LINE = "**Assessment —** direction: Open · certainty: Not assessed · derived: yes"
PART = "occurrence: pull requests per available reviewer; one firm"

ROWS = (
    "| P-2026-01 | Consistent | neighbour, ALT-3 | Weak | nber |\n"
    "| P-2026-04 | Consistent | ALT-3 | Weak | chen |\n"
    "| P-2025-03 | Not informative | null-imprecise | Weak | lab |\n"
    "| P-2025-04 | Not informative | no-measure | Weak | lab |\n"
)
ROWS_COHERENCE = (
    "**Coherence —** supports: 0/0 · consistent: 2/2 · against: 0/0 · null: 1 "
    "· not informative: 1 · blocked by: ALT-3 ×2; neighbour ×1"
)


def summary(name: str, verdict: str, direction: str, certainty: str, downgrades: str,
            flag: str, families: int, heading: str = "Summary of findings") -> str:
    return (
        f"\n### {heading}\n\n"
        "| Hypothesis | Outcome | Verdict | Direction | Certainty | Downgrades | Triangulated "
        "| Supporting families | Test type | What would change it |\n"
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n"
        f"| {name} | Outcome | {verdict} | {direction} | {certainty} | {downgrades} | {flag} "
        f"| {families} | Hoop | A null replication |\n"
    )


OPEN_SUMMARY = summary("COD-1", "Open", "Open", "Not assessed", "—", "—", 0)


def card(rows: str, assessment: str, lines: list[str], *, verdict: str = "Open",
         part: str | None = None, header: str = HEADER, prose: str = "Prose.",
         after: str = "") -> str:
    name = "COD-1" + (f" ({part})" if part else "")
    return (
        "### ALT-3 — A rival\n\nA rival.\n\n"
        "### COD-1 — Example card\n\n"
        f"{prose}\n\n"
        f"**Evidence matrix — {name} — verdict: {verdict}**\n\n"
        + header
        + rows
        + "\n"
        + assessment
        + "\n\n"
        + "\n\n".join(lines)
        + "\n"
        + (f"\n{after}\n" if after else "")
    )


def codes(text: str, records: dict[str, str] | None = None) -> list[str]:
    """Issue codes for ``text``. ``records`` maps a record path to its text;
    without it the validator is not given a way to read record files."""
    read_text = None if records is None else records.get
    return [
        issue.code
        for issue in validate_evidence_matrices(
            text, SOURCES, lambda p: p in EXISTING, read_text
        )
    ]


def graded(certainty: str, start: str, downgrades: str, flag: str = "no") -> str:
    return (
        f"**Assessment —** direction: Supports · certainty: {certainty} · start: {start} "
        f"· downgrades: {downgrades} · triangulated: {flag} · derived: yes"
    )


class DerivationTests(unittest.TestCase):
    def test_consistent_and_not_informative_rows_count_for_nothing(self) -> None:
        rows = [
            Row("S1", "Consistent", "Strong", "a"),
            Row("S2", "Consistent", "Strong", "b"),
            Row("S3", "Not informative", "Strong", "c"),
        ]
        for certainty in ("High", "Moderate", "Low", "Very low"):
            for triangulated in (True, False):
                self.assertEqual(derive_verdict(rows, certainty, triangulated), OPEN)

    def test_occurrence_supported_needs_a_material_supports_row(self) -> None:
        weak = [Row("S1", "Supports", "Weak", "a")]
        moderate = [Row("S1", "Supports", "Moderate", "a")]
        self.assertEqual(derive_verdict(weak, "Moderate", False, occurrence=True), PROVISIONAL)
        self.assertEqual(derive_verdict(moderate, "Moderate", False, occurrence=True), SUPPORTED)
        # Without the occurrence rule a Weak row at Moderate certainty derives Supported.
        self.assertEqual(derive_verdict(weak, "Moderate", False), SUPPORTED)

    def test_occurrence_is_never_triangulated(self) -> None:
        rows = [Row("S1", "Supports", "Moderate", "a"), Row("S2", "Supports", "Moderate", "b")]
        self.assertEqual(derive_verdict(rows, "Moderate", True, occurrence=True), SUPPORTED)


class RelabelledMatrixTests(unittest.TestCase):
    def test_relabelled_open_matrix_passes(self) -> None:
        text = card(ROWS, OPEN_LINE, [PRE, ROWS_COHERENCE]) + OPEN_SUMMARY
        self.assertEqual(codes(text), [])

    def test_only_consistent_rows_derive_open_not_support(self) -> None:
        text = card(
            ROWS, graded("Low", "Low", "none"), [PRE, ROWS_COHERENCE],
            verdict="Provisional support",
        ) + summary("COD-1", "Provisional support", "Supports", "Low", "none", "no", 0)
        self.assertIn("derived-verdict-mismatch", codes(text))

    def test_old_value_in_relabelled_matrix_is_rejected(self) -> None:
        rows = ROWS + "| P-2026-04 | Cannot distinguish | — | Weak | chen |\n"
        self.assertIn(
            "evidence-matrix-direction-mixed",
            codes(card(rows, OPEN_LINE, [PRE, ROWS_COHERENCE]) + OPEN_SUMMARY),
        )

    def test_new_value_in_old_matrix_is_rejected(self) -> None:
        rows = "| P-2026-01 | Consistent | Weak | nber |\n"
        text = card(rows, OPEN_LINE, [], header=OLD_HEADER) + OPEN_SUMMARY
        self.assertIn("evidence-matrix-direction-mixed", codes(text))

    def test_old_matrix_is_unchanged(self) -> None:
        rows = "| P-2026-01 | Cannot distinguish | Weak | nber |\n"
        text = card(rows, OPEN_LINE, [], header=OLD_HEADER) + OPEN_SUMMARY
        self.assertEqual(codes(text), [])

    def reason_codes(self, row: str) -> list[str]:
        return [
            code
            for code in codes(card(row, OPEN_LINE, [PRE, "x"]) + OPEN_SUMMARY)
            if code == "evidence-matrix-reason-invalid"
        ]

    def test_consistent_needs_a_reason(self) -> None:
        self.assertTrue(self.reason_codes("| P-2026-01 | Consistent | — | Weak | nber |\n"))

    def test_consistent_reason_must_be_neighbour_or_known_id(self) -> None:
        self.assertTrue(self.reason_codes("| P-2026-01 | Consistent | ALT-9 | Weak | nber |\n"))
        self.assertTrue(self.reason_codes("| P-2026-01 | Consistent | plausible | Weak | nber |\n"))
        self.assertTrue(
            self.reason_codes("| P-2026-01 | Consistent | ALT-3, ALT-3 | Weak | nber |\n")
        )
        self.assertFalse(
            self.reason_codes("| P-2026-01 | Consistent | neighbour, ALT-3 | Weak | nber |\n")
        )

    def test_measurement_code_is_not_a_reason_in_a_causal_matrix(self) -> None:
        self.assertTrue(
            self.reason_codes("| P-2026-01 | Consistent | definition-change | Weak | nber |\n")
        )

    def test_not_informative_needs_one_code(self) -> None:
        self.assertTrue(self.reason_codes("| P-2026-01 | Not informative | — | Weak | nber |\n"))
        self.assertTrue(
            self.reason_codes(
                "| P-2026-01 | Not informative | no-measure, no-exposure | Weak | nber |\n"
            )
        )
        self.assertTrue(self.reason_codes("| P-2026-01 | Not informative | ALT-3 | Weak | nber |\n"))

    def test_outside_population_is_the_sixth_code(self) -> None:
        # Version 3 of the rules (#236): a favourable result from a setting
        # outside the registered population has a code of its own.
        row = "| P-2026-01 | Not informative | outside-population | Weak | nber |\n"
        self.assertFalse(self.reason_codes(row))
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 0/0 · against: 0/0 · null: 0 "
            "· not informative: 1 · blocked by: —"
        )
        self.assertEqual(codes(card(row, OPEN_LINE, [PRE, coherence]) + OPEN_SUMMARY), [])
        # The tuple is in the order of precedence the playbook gives for a row
        # that more than one code fits.
        self.assertEqual(
            NOT_INFORMATIVE_CODES,
            ("no-measure", "no-exposure", "other-part", "mixed-results",
             "null-imprecise", "outside-population"),
        )
        # Still exactly one code, and a code is not a blocking reason.
        self.assertTrue(
            self.reason_codes(
                "| P-2026-01 | Not informative | no-exposure, outside-population | Weak | nber |\n"
            )
        )
        self.assertTrue(
            self.reason_codes("| P-2026-01 | Consistent | outside-population | Weak | nber |\n")
        )

    def test_outside_population_is_not_in_the_null_count(self) -> None:
        rows = [
            ("Not informative", "outside-population", "a"),
            ("Not informative", "null-imprecise", "b"),
        ]
        self.assertIn("· null: 1 · not informative: 1 ·", coherence_line(rows))

    def test_supports_and_weakens_rows_carry_no_reason(self) -> None:
        self.assertTrue(self.reason_codes("| P-2026-01 | Weakens | ALT-3 | Weak | nber |\n"))
        self.assertFalse(self.reason_codes("| P-2026-01 | Weakens | — | Weak | nber |\n"))

    def test_relabelled_open_matrix_needs_preregistration(self) -> None:
        text = card(ROWS, OPEN_LINE, [ROWS_COHERENCE]) + OPEN_SUMMARY
        self.assertIn("derived-verdict-preregistration", codes(text))

    def test_relabelled_matrix_must_be_derived(self) -> None:
        line = "**Assessment —** direction: Open · certainty: Not assessed"
        text = card(ROWS, line, [PRE, ROWS_COHERENCE]) + OPEN_SUMMARY
        self.assertIn("evidence-matrix-relabelled-derived", codes(text))

    def test_coherence_line_is_required(self) -> None:
        text = card(ROWS, OPEN_LINE, [PRE]) + OPEN_SUMMARY
        self.assertIn("evidence-matrix-coherence-missing", codes(text))

    def test_coherence_line_must_match_the_table(self) -> None:
        wrong = ROWS_COHERENCE.replace("consistent: 2/2", "consistent: 3/3")
        text = card(ROWS, OPEN_LINE, [PRE, wrong]) + OPEN_SUMMARY
        self.assertIn("evidence-matrix-coherence-mismatch", codes(text))

    def test_coherence_line_carries_no_verdict_word(self) -> None:
        text = card(ROWS, OPEN_LINE, [PRE, ROWS_COHERENCE + " · pattern: yes"]) + OPEN_SUMMARY
        self.assertIn("evidence-matrix-coherence-mismatch", codes(text))

    def test_coherence_counts(self) -> None:
        rows = [
            ("Supports", "—", "a"),
            ("Consistent", "ALT-5, neighbour", "a"),
            ("Consistent", "ALT-5", "b"),
            ("Consistent", "ALT-1", "b"),
            ("Weakens", "—", "c"),
            ("Contradicts", "—", "c"),
            ("Not informative", "null-imprecise", "d"),
            ("Not informative", "no-exposure", "e"),
            ("Not informative", "mixed-results", "e"),
        ]
        self.assertEqual(
            coherence_line(rows),
            "**Coherence —** supports: 1/1 · consistent: 3/2 · against: 2/1 · null: 1 "
            "· not informative: 2 · blocked by: ALT-5 ×2; ALT-1 ×1; neighbour ×1",
        )
        self.assertTrue(coherence_line([("Supports", "—", "a")]).endswith("blocked by: —"))

    def test_consistent_rows_are_not_supporting_families(self) -> None:
        text = card(ROWS, OPEN_LINE, [PRE, ROWS_COHERENCE]) + summary(
            "COD-1", "Open", "Open", "Not assessed", "—", "—", 2
        )
        self.assertIn("evidence-matrix-summary-mismatch", codes(text))


OCC_ROWS = "| P-2026-01 | Supports | — | Moderate | nber |\n"
OCC_COHERENCE = (
    "**Coherence —** supports: 1/1 · consistent: 0/0 · against: 0/0 · null: 0 "
    "· not informative: 0 · blocked by: —"
)
OCC_NAME = f"COD-1 ({PART})"


def occurrence_summary(verdict: str, certainty: str, downgrades: str,
                       heading: str = "Occurrence, not cause") -> str:
    return summary(OCC_NAME, verdict, "Supports", certainty, downgrades, "no", 1, heading)


class OccurrencePartTests(unittest.TestCase):
    def occurrence(self, **changes) -> str:
        options = dict(
            rows=OCC_ROWS,
            assessment=graded("Low", "Moderate", "imprecision"),
            lines=[PRE, OCC_COHERENCE],
            verdict="Provisional support",
            part=PART,
            after=OCCURRENCE_DISCLAIMER + " The count rose in one firm.",
        )
        options.update(changes)
        rows, assessment, lines = options.pop("rows"), options.pop("assessment"), options.pop("lines")
        return card(rows, assessment, lines, **options)

    def test_occurrence_part_passes(self) -> None:
        text = self.occurrence() + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertEqual(codes(text), [])

    def test_occurrence_part_listed_among_hypothesis_verdicts_is_rejected(self) -> None:
        text = self.occurrence() + occurrence_summary(
            "Provisional support", "Low", "imprecision", heading="Summary of findings"
        )
        self.assertIn("occurrence-summary", codes(text))

    def test_causal_part_listed_under_occurrence_is_rejected(self) -> None:
        text = card(ROWS, OPEN_LINE, [PRE, ROWS_COHERENCE]) + summary(
            "COD-1", "Open", "Open", "Not assessed", "—", "—", 0, "Occurrence, not cause"
        )
        self.assertIn("occurrence-summary", codes(text))

    def test_occurrence_never_starts_at_high(self) -> None:
        text = self.occurrence(
            assessment=graded("Moderate", "High", "imprecision"), lines=[PRE, DIS, OCC_COHERENCE],
            verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Moderate", "imprecision")
        self.assertIn("occurrence-certainty", codes(text))

    def test_supported_within_scope_needs_a_material_row(self) -> None:
        weak = "| P-2026-01 | Supports | — | Weak | nber |\n"
        text = self.occurrence(
            rows=weak, assessment=graded("Moderate", "Moderate", "none"),
            lines=[PRE, DIS, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Moderate", "none")
        self.assertIn("derived-verdict-mismatch", codes(text))
        material = self.occurrence(
            assessment=graded("Moderate", "Moderate", "none"),
            lines=[PRE, DIS, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Moderate", "none")
        self.assertEqual(codes(material), [])

    def test_occurrence_is_never_triangulated(self) -> None:
        text = self.occurrence(
            assessment=graded("Moderate", "Moderate", "none", "yes"),
            lines=[PRE, DIS, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Moderate", "none")
        self.assertIn("occurrence-triangulated", codes(text))
        labelled = self.occurrence(verdict="Plausible — triangulated")
        self.assertIn("occurrence-triangulated", codes(labelled))

    def test_triangulation_line_on_an_occurrence_part_is_rejected(self) -> None:
        line = "**Triangulation —** designs: nber = quasi-experiment; lab = randomised-experiment"
        text = self.occurrence(lines=[PRE, line, OCC_COHERENCE]) + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        self.assertIn("occurrence-triangulated", codes(text))

    def test_flag_with_only_consistent_rows_is_rejected(self) -> None:
        rows = "| P-2026-01 | Consistent | neighbour | Weak | nber |\n"
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
            "· not informative: 0 · blocked by: neighbour ×1"
        )
        text = self.occurrence(
            rows=rows, assessment=graded("Low", "Moderate", "imprecision", "yes"),
            lines=[PRE, coherence],
        )
        self.assertIn("occurrence-triangulated", codes(text))

    def test_override_does_not_lift_the_material_row_rule(self) -> None:
        weak = "| P-2026-01 | Supports | — | Weak | nber |\n"
        override = (
            "**Verdict override —** derived: Provisional support · reason: maintainer view "
            "· decision: #236"
        )
        text = self.occurrence(
            rows=weak, assessment=graded("Moderate", "Moderate", "none"),
            lines=[PRE, DIS, override, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Moderate", "none")
        self.assertIn("derived-verdict-override", codes(text))

    def test_override_does_not_give_supported_to_a_moderate_row_below_moderate_certainty(
        self,
    ) -> None:
        # Rule 8 as version 3 words it: the verdict is given "only when the rows
        # and the assessment derive it". Here the row is Moderate and the
        # certainty is Low, so the rows derive Provisional support.
        override = (
            "**Verdict override —** derived: Provisional support · reason: maintainer view "
            "· decision: #236"
        )
        text = self.occurrence(
            lines=[PRE, DIS, override, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Low", "imprecision")
        self.assertIn("derived-verdict-override", codes(text))
        # Without the override the label is a plain mismatch.
        plain = self.occurrence(
            lines=[PRE, DIS, OCC_COHERENCE], verdict="Supported within scope",
        ) + occurrence_summary("Supported within scope", "Low", "imprecision")
        self.assertIn("derived-verdict-mismatch", codes(plain))

    def test_override_can_still_give_another_verdict(self) -> None:
        # Unchanged by version 3: an override may give a verdict other than
        # Supported within scope, here Provisional support where the rows
        # derive Open.
        rows = "| P-2026-01 | Consistent | neighbour | Weak | nber |\n"
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
            "· not informative: 0 · blocked by: neighbour ×1"
        )
        override = (
            "**Verdict override —** derived: Open · reason: maintainer view · decision: #236"
        )
        text = self.occurrence(
            rows=rows, assessment=OPEN_LINE, lines=[PRE, override, coherence],
            verdict="Provisional support",
        )
        found = codes(text)
        self.assertNotIn("derived-verdict-override", found)
        self.assertNotIn("derived-verdict-mismatch", found)

    def test_any_spelling_of_the_part_name_keeps_the_guards(self) -> None:
        # Review 1, F1: the guards key on the word, not on one spelling.
        for part in (
            "Occurrence: PRs per reviewer; one firm",
            "OCCURRENCE: PRs per reviewer; one firm",
            "occurrence : PRs per reviewer; one firm",
            "occurrence — PRs per reviewer; one firm",
            "the occurrence: PRs per reviewer; one firm",
            "occurrence:PRs per reviewer; one firm",
        ):
            text = self.occurrence(part=part) + summary(
                f"COD-1 ({part})", "Provisional support", "Supports", "Low", "imprecision",
                "no", 1,
            )
            found = codes(text)
            self.assertIn("occurrence-label", found, part)
            self.assertIn("occurrence-summary", found, part)
            high = self.occurrence(
                part=part, assessment=graded("Moderate", "High", "imprecision"),
            )
            self.assertIn("occurrence-certainty", codes(high), part)
        self.assertNotIn("occurrence-label", codes(self.occurrence()))

    def test_status_lists_any_spelling_apart(self) -> None:
        from tools.repository_validator.evidence_matrix import names_occurrence

        self.assertTrue(names_occurrence("COD-1 (Occurrence: x; y)"))
        self.assertFalse(names_occurrence("COD-1 (mechanism)"))

    def test_wrapped_attribution_sentence_is_rejected(self) -> None:
        # Review 1, F2: cards are hard-wrapped.
        for phrase in (
            "The COD-1 occurrence part records a rise\ndriven by AI adoption.",
            "COD-1 review load, in the\noccurrence part, rose because of AI use.",
        ):
            text = self.occurrence(prose=phrase) + occurrence_summary(
                "Provisional support", "Low", "imprecision"
            )
            self.assertIn("occurrence-attribution", codes(text), phrase)

    def test_attribution_sentence_in_another_section_is_rejected(self) -> None:
        other = "### ALT-5 — Another card\n\nThe COD-1 occurrence part rose because of AI use.\n\n"
        text = other + self.occurrence() + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        self.assertIn("occurrence-attribution", codes(text))
        below = self.occurrence() + (
            "\n#### Notes\n\nThe COD-1 occurrence part rose\nbecause of AI use.\n"
        ) + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertIn("occurrence-attribution", codes(below))

    def test_a_hypothesis_does_not_block_its_own_row(self) -> None:
        rows = "| P-2026-01 | Consistent | COD-1 | Weak | nber |\n"
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
            "· not informative: 0 · blocked by: COD-1 ×1"
        )
        text = card(rows, OPEN_LINE, [PRE, coherence])
        self.assertIn("evidence-matrix-reason-invalid", codes(text))
        suffixed = card(rows.replace("COD-1", "COD-1a"), OPEN_LINE,
                        [PRE, coherence.replace("COD-1", "COD-1a")])
        self.assertIn("evidence-matrix-reason-invalid", codes(suffixed))

    def test_a_sibling_sub_hypothesis_blocks_a_row_of_a_suffixed_part(self) -> None:
        # In the matrix of ``COD-1 (COD-1a)`` the sibling ``COD-1b`` is a rival
        # like any other; the part and its base ID are the matrix's own hypothesis.
        def part_matrix(blocker: str) -> str:
            rows = f"| P-2026-01 | Consistent | {blocker} | Weak | nber |\n"
            coherence = (
                "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
                f"· not informative: 0 · blocked by: {blocker} ×1"
            )
            return card(rows, OPEN_LINE, [PRE, coherence], part="COD-1a")

        self.assertNotIn("evidence-matrix-reason-invalid", codes(part_matrix("COD-1b")))
        for own in ("COD-1a", "COD-1"):
            self.assertIn("evidence-matrix-reason-invalid", codes(part_matrix(own)), own)

    def test_a_matrix_labelled_with_a_suffixed_id_is_not_blocked_by_its_base_id(self) -> None:
        # A matrix labelled directly ``COD-1a`` is the matrix of that
        # sub-hypothesis: its base ID is its own hypothesis, a sibling is a rival.
        def direct_matrix(blocker: str) -> str:
            rows = f"| P-2026-01 | Consistent | {blocker} | Weak | nber |\n"
            coherence = (
                "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
                f"· not informative: 0 · blocked by: {blocker} ×1"
            )
            text = card(rows, OPEN_LINE, [PRE, coherence])
            label = "**Evidence matrix — COD-1 — verdict"
            self.assertEqual(text.count(label), 1)
            return text.replace(label, "**Evidence matrix — COD-1a — verdict")

        self.assertNotIn("evidence-matrix-reason-invalid", codes(direct_matrix("COD-1b")))
        for own in ("COD-1a", "COD-1"):
            self.assertIn("evidence-matrix-reason-invalid", codes(direct_matrix(own)), own)

    def test_attribution_in_a_blockquote_is_rejected(self) -> None:
        text = self.occurrence(
            prose="> The COD-1 occurrence part rose due\n> to AI use."
        ) + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertIn("occurrence-attribution", codes(text))

    def test_retrospective_occurrence_names_risk_of_bias(self) -> None:
        text = self.occurrence(lines=[RETRO, OCC_COHERENCE]) + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        self.assertIn("derived-verdict-preregistration", codes(text))
        named = self.occurrence(
            assessment=graded("Very low", "Moderate", "imprecision, risk of bias"),
            lines=[RETRO, OCC_COHERENCE],
        ) + occurrence_summary("Provisional support", "Very low", "imprecision, risk of bias")
        self.assertEqual(codes(named), [])

    def test_record_that_says_results_were_seen_needs_the_word_retrospective(self) -> None:
        # Rule 4 (version 3): an occurrence part whose record was written after
        # its results were seen writes ``record: retrospective``. Naming the
        # record's path instead would skip the ``risk of bias`` check above.
        path = "governance/reviews/pre.md"
        seen = "# Pre-registration\n\n- Written before assessing: retrospective: results already seen.\n"
        before = "# Pre-registration\n\n- Written before assessing: the search of 2026-12-30.\n"
        text = self.occurrence() + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertIn("derived-verdict-preregistration", codes(text, {path: seen}))
        self.assertEqual(codes(text, {path: before}), [])
        # A record that exists and cannot be read inside the repository is
        # reported; without a reader the check is skipped.
        self.assertEqual(codes(text, {}), ["derived-verdict-record-invalid"])
        self.assertEqual(codes(text), [])
        # The word on the line is what the rule asks for; the record is then
        # not read, and the part names ``risk of bias``.
        named = self.occurrence(
            assessment=graded("Very low", "Moderate", "imprecision, risk of bias"),
            lines=[RETRO, OCC_COHERENCE],
        ) + occurrence_summary("Provisional support", "Very low", "imprecision, risk of bias")
        self.assertEqual(codes(named, {path: seen}), [])

    def test_record_check_applies_to_an_open_occurrence_part(self) -> None:
        rows = "| P-2026-01 | Consistent | denominator-undefined | Weak | nber |\n"
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
            "· not informative: 0 · blocked by: denominator-undefined ×1"
        )
        text = self.occurrence(
            rows=rows, assessment=OPEN_LINE, lines=[PRE, coherence], verdict="Open",
        ) + summary(OCC_NAME, "Open", "Open", "Not assessed", "—", "—", 0, "Occurrence, not cause")
        self.assertEqual(codes(text), [])
        seen = "- Written before assessing: retrospective: results already seen.\n"
        self.assertEqual(
            codes(text, {"governance/reviews/pre.md": seen}),
            ["derived-verdict-preregistration"],
        )

    def test_record_check_is_for_occurrence_parts_only(self) -> None:
        # E5 lets a causal part name a retrospective record; rule 4 of
        # *Occurrence parts* is what ties the word to a required downgrade.
        seen = "- Written before assessing: retrospective: results already seen.\n"
        text = card(ROWS, OPEN_LINE, [PRE, ROWS_COHERENCE]) + OPEN_SUMMARY
        self.assertEqual(codes(text, {"governance/reviews/pre.md": seen}), [])
        # Nor is the record of a causal part read at all.
        self.assertEqual(codes(text, {}), [])

    def test_missing_record_of_an_occurrence_part_is_reported_once(self) -> None:
        # A path that does not exist is reported as missing, and the reader is
        # not asked for it.
        absent = PRE.replace("pre.md", "absent.md")
        text = self.occurrence(lines=[absent, OCC_COHERENCE]) + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        self.assertEqual(codes(text, {}), ["derived-verdict-record-missing"])
        # Nor is a path of the wrong form read, even where such a file exists
        # and says that its results were seen: it is reported once, as a path
        # of the wrong form.
        wrong = PRE.replace("governance/reviews/pre.md", "notes/pre.md")
        text = self.occurrence(lines=[wrong, OCC_COHERENCE]) + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        seen = "- Written before assessing: retrospective: results already seen.\n"
        issues = validate_evidence_matrices(
            text, SOURCES, lambda path: True, {"notes/pre.md": seen}.get
        )
        self.assertEqual(
            [issue.code for issue in issues], ["derived-verdict-record-invalid"]
        )

    def test_what_a_record_says_about_itself(self) -> None:
        for text in (
            "- Written before assessing: retrospective: results already seen.",
            "- Written before assessing: Retrospective (every source was briefed first)",
            "* **Written before assessing:** retrospective",
            "> - Written before assessing: no; results already seen",
            "Written before assessing: \"retrospective: results already seen\"",
            # The answer is read to the end of the field's paragraph or list
            # item (independent review 1, point 1).
            "- Written before assessing:\n  retrospective: results already seen",
            "- Written before assessing: no. The results\n  already seen are listed below.",
            "1. Written before assessing: retrospective",
            "2) Written before assessing: retrospective",
            "| Written before assessing | retrospective: results already seen |",
            "- Written before assessing: (retrospective)",
            "> - Written before assessing:\n>   retrospective",
            "WRITTEN BEFORE ASSESSING: RETROSPECTIVE",
            # Fails closed: the words are there, although the answer denies them.
            "- Written before assessing: no results already seen",
            # An item nested under the field is part of its list item, and a
            # wrapped line that begins with "#" or a year is no heading and no
            # list item (independent review 2, point 2).
            "- Written before assessing:\n  - retrospective: results already seen",
            "- Written before assessing: no. Sources read for\n  #236; results already seen.",
            "- Written before assessing: no. Read in\n2025. Results already seen then.",
            "> 1. Written before assessing:\n>    - retrospective",
            "Written before assessing:\n  * retrospective: results already seen",
            # Emphasis or code marks around the name alone, and a question
            # mark, may stand before the colon.
            "- **Written before assessing**: retrospective: results already seen",
            "- `Written before assessing`: retrospective",
            "- Written before assessing?: retrospective",
            # Seven number signs make no heading (independent review 3,
            # point 2), so the paragraph goes on.
            "- Written before assessing: no\n####### results already seen",
            # A tab is counted in columns (independent review 3, point 3): the
            # item is deeper than a field that is indented by two spaces, and
            # six spaces are deeper than one tab.
            "  - Written before assessing:\n\t- retrospective",
            "- Part A\n\t- Written before assessing:\n      - retrospective",
        ):
            self.assertTrue(record_says_results_seen(text), text)
        for text in (
            "- Written before assessing: the search of 2026-12-30; sources P-2026-50 to 55",
            "- Written before assessing: yes. No result was seen.",
            "This record is not retrospective.",
            "- Written before assessing: this is not retrospective",
            "",
            # Not seen: an answer in another paragraph than the field, the
            # next list item, and a mention of the field inside a sentence.
            "- Written before assessing:\n\nretrospective",
            "- Written before assessing: the search of 2026-12-30\n- Retrospective parts: none",
            "The field Written before assessing: retrospective is the template's.",
            # The words without the colon are not the field (independent
            # review 2, point 3).
            "- Comment: every entry below was\n  written before assessing, so none had results already seen.",
            # Where the answer ends: the next list item, a heading, a table
            # row (independent review 2, point 4), and an item that is no
            # deeper than a nested field.
            "- Written before assessing: yes\n- Earlier reading: results already seen",
            "Written before assessing: yes\n## Results already seen",
            "| Written before assessing | yes |\n| Note | results already seen |",
            "- Part A\n  - Written before assessing: yes\n  - Note: results already seen",
            "- Part A\n  - Written before assessing: yes\n- Part B: results already seen",
            "> - Part A\n>   - Written before assessing: yes\n>   - Note: results already seen",
            "Written before assessing: yes\n- retrospective",
            # The other forms of a next list item and of a heading, and two
            # quote marks (independent review 3, point 2). A number of one to
            # three digits begins an item; a year does not (above).
            "- Written before assessing: no; read on\n26. December. Results already seen then.",
            "- Written before assessing: yes\n100. Results already seen",
            "- Written before assessing: yes\n* Note: results already seen",
            "- Written before assessing: yes\n+ Note: results already seen",
            "Written before assessing: yes\n##\nresults already seen",
            "> Written before assessing: yes\n> ## Results already seen",
            "> > - A\n> >   - Written before assessing: yes\n> >   - Note: results already seen",
            # A tab is counted in columns (independent review 3, point 3): the
            # next item is no deeper than the field. After a quote mark the
            # tab ends at the tab stop of the whole line.
            "\t- Written before assessing: yes\n    - Note: results already seen",
            "- Part A\n\t- Written before assessing: yes\n    - Note: results already seen",
            "- Part A\n    - Written before assessing: yes\n\t- Note: results already seen",
            "> - Part A\n>\t- Written before assessing: yes\n>   - Note: results already seen",
        ):
            self.assertFalse(record_says_results_seen(text), text)
        # One retrospective part in a file of several is enough: the check
        # fails closed for a file that mixes the two kinds.
        mixed = (
            "## A\n\n- Written before assessing: the search of 2026-12-30.\n\n"
            "## B\n\n- Written before assessing: retrospective: results already seen.\n"
        )
        self.assertTrue(record_says_results_seen(mixed))

    def test_a_tab_can_end_the_answer_early(self) -> None:
        # Pinned limit, stated in the function (independent review 1 of step
        # 7, M3): Markdown shows each field line as running text with the
        # answer under it (as a list in the first input, as running text in
        # the second), and the function reads the answer's line as the next
        # item.
        for text in (
            "- Part A\n\t10. Written before assessing:\n    1. retrospective",
            "- Part A\n\t\t- Written before assessing:\n\t  - retrospective",
        ):
            self.assertFalse(record_says_results_seen(text), text)

    def test_material_contrary_row_needs_a_graded_assessment(self) -> None:
        # Rule 7 gives an occurrence part whose material rows are all against
        # it a start of certainty, so it is not "Not assessed" (#236, step 7).
        def occurrence_open(strength: str) -> list[str]:
            rows = f"| P-2026-01 | Weakens | — | {strength} | nber |\n"
            counts = coherence_line([("Weakens", "—", "nber")])
            return codes(
                self.occurrence(
                    rows=rows, assessment=OPEN_LINE, verdict="Open", lines=[PRE, counts]
                )
                + summary(
                    OCC_NAME, "Open", "Open", "Not assessed", "—", "—", 0,
                    "Occurrence, not cause",
                )
            )

        self.assertEqual(occurrence_open("Moderate"), ["derived-verdict-mismatch"])
        self.assertEqual(occurrence_open("Weak"), [])

    def test_disclaimer_must_follow_the_coherence_line(self) -> None:
        text = self.occurrence(after="The count rose in one firm.") + occurrence_summary(
            "Provisional support", "Low", "imprecision"
        )
        self.assertIn("occurrence-disclaimer", codes(text))

    def test_attribution_wording_is_rejected(self) -> None:
        for phrase in (
            "In the COD-1 occurrence part the count rose because of AI use.",
            "In the COD-1 occurrence part review load rose, driven by adoption.",
            "For the COD-1 occurrence part the count rose with AI use.",
            "The occurrence part of COD-1 is the effect of adoption.",
        ):
            text = self.occurrence(prose=phrase) + occurrence_summary(
                "Provisional support", "Low", "imprecision"
            )
            self.assertIn("occurrence-attribution", codes(text), phrase)

    def test_the_three_words_added_in_version_3_are_rejected(self) -> None:
        for phrase in (
            "AI use causes the rise recorded in the COD-1 occurrence part.",
            "In the COD-1 occurrence part the count rose owing to adoption.",
            "The rise in the COD-1 occurrence part is attributable to adoption.",
            "The rise in the COD-1 occurrence part is\nattributable to adoption.",
            # Capitals, emphasis and odd white space do not hide a word
            # (independent review 1, points 3 and 7).
            "AI use CAUSES the rise recorded in the COD-1 occurrence part.",
            "In the COD-1 occurrence part the count rose Owing To adoption.",
            "The rise in the COD-1 occurrence part is ATTRIBUTABLE TO adoption.",
            "In the COD-1 occurrence part the count rose owing  to adoption.",
            "In the COD-1 occurrence part the count rose *owing* to adoption.",
            "In the COD-1 occurrence part the count rose owing\u00a0to adoption.",
            "The rise in the COD-1 occurrence part is **attributable** to adoption.",
            # A comparison sign before and after the word does not hide it
            # (independent review 2, point 1).
            "In the COD-1 occurrence part the count (p<0.001) rose because of AI use, "
            "an effect of >10%.",
            "In the COD-1 occurrence part the count (p<0.001) rose owing to adoption (>10%).",
            # Nor does emphasis or a doubled space inside a phrase that has
            # such signs around it.
            "In the COD-1 occurrence part the count (p<0.001) rose owing **to** adoption (>10%).",
            "In the COD-1 occurrence part the count (p<0.001) rose owing  to adoption (>10%).",
            # A tag between the words of a phrase does not hide it.
            "In the COD-1 occurrence part the count rose owing <br>to adoption.",
            # Nor does odd white space before a mark that joins the phrase to
            # a letter once the mark is dropped (independent review 3, point 1).
            "In the COD-1 occurrence part the count rose with  AI_assisted tools.",
            "In the COD-1 occurrence part the count rose with   AI_assisted tools.",
            # Fails closed, as before version 3: a word of the list in the
            # address of a link.
            "In the COD-1 occurrence part the count rose ([note](notes/what-caused-it.md)).",
        ):
            text = self.occurrence(prose=phrase) + occurrence_summary(
                "Provisional support", "Low", "imprecision"
            )
            self.assertIn("occurrence-attribution", codes(text), phrase)

    def test_a_mark_inside_a_phrase_can_still_hide_it(self) -> None:
        # Pinned limits, stated in the comment on the three forms: a tag with
        # no space beside it, a tag after a "<" with no ">" between
        # (independent review 3 of version 3, point 4), a tag with ">" inside
        # an attribute value (review 2 of step 7, N2), a reference-style link,
        # an image, a character entity and a line break written with a
        # backslash (review 1 of step 7, M4). Independent review reads such
        # sentences.
        for phrase in (
            "In the COD-1 occurrence part the count rose due<br>to adoption.",
            "In the COD-1 occurrence part the count (p<0.001) rose due <br>to adoption (>10%).",
            "In the COD-1 occurrence part the count rose (p<0.001) due <br>to adoption.",
            'In the COD-1 occurrence part the count rose due <span title="a>b">to</span> adoption.',
            "In the COD-1 occurrence part the count rose due [to][r] adoption.",
            "In the COD-1 occurrence part the count rose due ![to](i.png) adoption.",
            "In the COD-1 occurrence part the count rose due&nbsp;to adoption.",
            "In the COD-1 occurrence part the count rose due\\\nto adoption.",
        ):
            text = self.occurrence(prose=phrase) + occurrence_summary(
                "Provisional support", "Low", "imprecision"
            )
            self.assertNotIn("occurrence-attribution", codes(text), phrase)

    def test_cause_and_causing_still_pass_the_word_list(self) -> None:
        # Pinned limit, stated in rule 9's note of the approved text: the list
        # has "caused" and "causes" only, and independent review checks the
        # sense of the other forms.
        for phrase in (
            "The COD-1 occurrence part names no cause.",
            "The COD-1 occurrence part does not speak of AI use causing the rise.",
        ):
            text = self.occurrence(prose=phrase) + occurrence_summary(
                "Provisional support", "Low", "imprecision"
            )
            self.assertNotIn("occurrence-attribution", codes(text), phrase)

    def test_attribution_check_is_per_sentence(self) -> None:
        # Pinned limit: a colon ends a sentence, so the ID and the causal word
        # fall in different sentences and the check does not see them together.
        # Independent review checks such sentences.
        text = self.occurrence(
            prose="The COD-1 occurrence part: review load rose, driven by adoption."
        ) + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertNotIn("occurrence-attribution", codes(text))

    def test_neutral_wording_passes(self) -> None:
        text = self.occurrence(
            prose="In the COD-1 occurrence part the count rose in one firm over the same period."
        ) + occurrence_summary("Provisional support", "Low", "imprecision")
        self.assertEqual(codes(text), [])

    def test_occurrence_uses_the_relabelled_format(self) -> None:
        rows = "| P-2026-01 | Supports | Moderate | nber |\n"
        text = self.occurrence(rows=rows, header=OLD_HEADER, lines=[PRE])
        self.assertIn("occurrence-format", codes(text))

    def test_only_measurement_rivals_block_an_occurrence_row(self) -> None:
        def reason(cell: str) -> list[str]:
            rows = f"| P-2026-01 | Consistent | {cell} | Weak | nber |\n"
            return [
                code
                for code in codes(self.occurrence(rows=rows, assessment=OPEN_LINE, verdict="Open"))
                if code == "evidence-matrix-reason-invalid"
            ]

        self.assertTrue(reason("ALT-3"))
        self.assertFalse(reason("denominator-undefined"))
        self.assertFalse(reason("neighbour, definition-change"))

    def test_outside_population_is_a_code_in_an_occurrence_matrix(self) -> None:
        # Rule 5 (version 3): a named neighbour from a setting the label does
        # not name is Not informative (outside-population).
        rows = (
            "| P-2026-01 | Consistent | denominator-undefined | Weak | nber |\n"
            "| P-2026-04 | Not informative | outside-population | Weak | chen |\n"
        )
        coherence = (
            "**Coherence —** supports: 0/0 · consistent: 1/1 · against: 0/0 · null: 0 "
            "· not informative: 1 · blocked by: denominator-undefined ×1"
        )
        text = self.occurrence(
            rows=rows, assessment=OPEN_LINE, lines=[PRE, coherence], verdict="Open",
        ) + summary(OCC_NAME, "Open", "Open", "Not assessed", "—", "—", 0, "Occurrence, not cause")
        self.assertEqual(codes(text), [])
        blocked = rows.replace("Not informative | outside-population", "Consistent | outside-population")
        self.assertIn(
            "evidence-matrix-reason-invalid",
            codes(self.occurrence(rows=blocked, assessment=OPEN_LINE, verdict="Open")),
        )


class StatusTests(unittest.TestCase):
    def test_status_lists_occurrence_parts_apart(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            folder = root / "research" / "hypotheses" / "COD-1"
            folder.mkdir(parents=True)
            (root / "research" / "hypotheses" / "register.md").write_text("x\n", encoding="utf-8")
            (folder / "state.toml").write_text(
                'id = "COD-1"\nkind = "cross-cutting"\ntitle = "t"\ncluster = "C1"\nowning_issue = 1\n'
                'stage = "review"\nnext_action = "n"\nblocked_on = ""\n',
                encoding="utf-8",
            )
            (folder / "card.md").write_text("Card.\n", encoding="utf-8")
            (folder / "matrix-a.md").write_text(
                "**Evidence matrix — COD-1 (mechanism) — verdict: Open**\n", encoding="utf-8"
            )
            (folder / "matrix-b.md").write_text(
                f"**Evidence matrix — COD-1 ({PART}) — verdict: Provisional support**\n",
                encoding="utf-8",
            )
            row = status_rows(root)[0]
        self.assertIn("COD-1 (mechanism): Open || occurrence, not cause: ", row)
        self.assertIn(f"COD-1 ({PART}): Provisional support", row)


if __name__ == "__main__":
    unittest.main()
