"""E7 claim check (#181): quotes and numbers in a brief against the original's text."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from tools import claim_check

BRIEF = """# Example brief

## Bibliographic data

Published 2026; arXiv:2607.08885, Section 4.2.

## Directly observed findings

- The authors report that "participants correctly identified
  incorrect specifications in 63.5% of cases" (§5.1).
- Odds were higher with explanations (OR = 2.94, p < 0.001); 1,234 tasks.
- A short "two words" quote is ignored, as is Table 3.
- About 2.1 times more often (read from Figure 2).

## Source-author interpretation

"Explanations could impair ... assessment accuracy."

## Repository integration audit

"This section is not checked at all by default." 7 uses.

## Reported results and exact locator

1. There were 8 failures in this run.
"""

ORIGINAL = """Results. Participants correctly identi-
fied incorrect specifications in 63.5 % of cases. The odds ratio was
O​R=2.94 (p<0.001) over 1234 tasks. Low-quality explanations could impair
specification assessment accuracy, as shown.
"""


class ClaimCheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.brief = root / "brief.md"
        self.brief.write_text(BRIEF, encoding="utf-8")
        self.source = root / "original.txt"
        self.source.write_text(ORIGINAL, encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def items(self, result: dict, kind: str) -> dict[str, dict]:
        return {item["text"]: item for item in result["items"] if item["kind"] == kind}

    def test_quotes_found_after_normalisation(self) -> None:
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        quotes = self.items(result, "quote")
        self.assertEqual(
            quotes["participants correctly identified incorrect specifications in 63.5% of cases"]["status"],
            "found",
        )
        self.assertEqual(quotes["Explanations could impair ... assessment accuracy."]["status"], "found")
        self.assertNotIn("two words", quotes)
        self.assertNotIn("This section is not checked at all by default.", quotes)
        self.assertEqual(result["summary"]["quotes"]["not found"], 0)

    def test_numbers_found_or_flagged_for_manual_check(self) -> None:
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        numbers = self.items(result, "number")
        for token in ("2.94", "0.001", "1,234"):
            self.assertEqual(numbers[token]["status"], "found", token)
        self.assertEqual(numbers["2.1"]["status"], "not found")
        self.assertIn("check by hand", numbers["2.1"]["note"])
        for context in ("2026", "4.2", "5.1", "3", "2", "1", "7"):
            self.assertNotIn(context, numbers)
        # A single-digit count is a finding too; the list marker "1." is not.
        self.assertEqual(numbers["8"]["status"], "not found")

    def test_default_scope_lists_checked_sections(self) -> None:
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        self.assertEqual(
            result["sections"],
            ["Directly observed findings", "Source-author interpretation", "Reported results and exact locator"],
        )

    def test_default_scope_on_real_heading_variants(self) -> None:
        read = (
            "Research question, design and observed findings",
            "Reported results and exact locator",
            "4 August 2026 edition: published estimates and reproduced calculations (history)",
            "Limitations, conflicts and claims not established",
            "Identity, question and population",
            "Findings and derived result",
        )
        skipped = (
            "New chapter-opening changed use — 2026-10-24, #124 (pre-merge Flow D)",
            "Final accepted README use — 2026-10-24, #123",
            "Changed Design-chapter integration checkpoint — 2026-10-24, #133",
            "Repository use and non-findings",
            "Claim-to-source trace",
            "Source content versus adopted evidence",
            "Findings, author claims and repository interpretation",
            "Derived findings",
            "Calculations and interpretations",
            "Citation, version and access",
            "What the source does not establish",
            "Independent review",
            "v1 assessment, 21 October 2026 (history)",
        )
        for heading in read:
            self.assertTrue(claim_check.heading_in_scope(heading, ()), heading)
        for heading in skipped:
            self.assertFalse(claim_check.heading_in_scope(heading, ()), heading)

    def test_no_section_in_scope_is_not_checked(self) -> None:
        self.brief.write_text("## Independent review\n\n\"Confirmed with no findings at all.\"\n", encoding="utf-8")
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        self.assertTrue(result["no_sections"])
        self.assertIn("Sections checked: none", claim_check.render(result))
        self.assertEqual(claim_check.main([str(self.brief), "--source", str(self.source)]), 2)

    def test_missing_quote_is_a_finding(self) -> None:
        self.brief.write_text(
            '## Directly observed findings\n\n"participants always identified every specification"\n',
            encoding="utf-8",
        )
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        self.assertEqual(result["summary"]["quotes"]["not found"], 1)
        self.assertEqual(claim_check.main([str(self.brief), "--source", str(self.source)]), 1)

    def test_ellipsis_part_missing_is_reported(self) -> None:
        self.brief.write_text(
            '## Directly observed findings\n\n"Explanations could impair ... the whole delivery pipeline"\n',
            encoding="utf-8",
        )
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        item = self.items(result, "quote")["Explanations could impair ... the whole delivery pipeline"]
        self.assertEqual(item["status"], "not found")
        self.assertIn("the whole delivery pipeline", item["note"])

    def test_no_original_is_not_checked_never_a_pass(self) -> None:
        result = claim_check.check(self.brief, None, claim_check.DEFAULT_SECTIONS)
        statuses = {item["status"] for item in result["items"]}
        self.assertEqual(statuses, {"not checked"})
        self.assertIsNone(result["sha256"])
        self.assertEqual(claim_check.main([str(self.brief)]), 2)

    def test_number_is_not_matched_as_prefix_of_longer_number(self) -> None:
        self.brief.write_text("## Directly observed findings\n\nAbout 63 and 2.9 and 0.00 here.\n", encoding="utf-8")
        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        numbers = self.items(result, "number")
        for token in ("63", "2.9", "0.00"):
            self.assertEqual(numbers[token]["status"], "not found", token)

    def test_mistyped_source_path_is_named(self) -> None:
        missing = self.source.with_name("typo.txt")
        result = claim_check.check(self.brief, missing, claim_check.DEFAULT_SECTIONS)
        self.assertEqual(result["source_missing"], str(missing))
        self.assertIn("source file not found", claim_check.render(result))
        self.assertEqual(claim_check.main([str(self.brief), "--source", str(missing)]), 2)

    def test_strict_numbers_fails_on_unmatched_number(self) -> None:
        argv = [str(self.brief), "--source", str(self.source)]
        self.assertEqual(claim_check.main(argv), 0)
        self.assertEqual(claim_check.main(argv + ["--strict-numbers"]), 1)

    def test_hash_identifies_the_original_checked(self) -> None:
        import hashlib

        result = claim_check.check(self.brief, self.source, claim_check.DEFAULT_SECTIONS)
        self.assertEqual(result["sha256"], hashlib.sha256(self.source.read_bytes()).hexdigest())


if __name__ == "__main__":
    unittest.main()
