"""Labellers' copies (#236, *After a rule change*): passages removed by
script from a filed list, the fields of the pre-registration record kept."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools import labelling_copies
from tools.labelling_copies import MARKER, ListError

REPOSITORY = Path(__file__).resolve().parents[1]
BRIEF_PATH = "evidence/primary/2026-example.md"
CARDS_PATH = "evidence/primary/2026-cards.md"
RECORD_PATH = "governance/reviews/issue-1-2026-01-01-preregistration.md"

BRIEF = """# Example brief

Registered after #1. This source appears in these matrix rows: HUM-3
(premise) `Weakens` / `Weak` (`example-family`).

## Findings

Review time rose by 12% (Table 2). Consistent with earlier studies, the
authors report longer waits.

## Hypothesis relevance

| Part | Reading | Why |
| --- | --- | --- |
| Premise | Cannot distinguish (indirect) | Volume per reviewer is not reported. |
| Mechanism | Cannot distinguish (indirect) | No checking time. |
| Remedy | Not applicable | Not tested. |

The result supports the authors' own claim and may weaken the card's
prediction.
"""

RECORD = """# Pre-registration — HUM-3 (premise) — 2026-01-01

## HUM-3 premise

- Written before assessing: retrospective: results already seen.
- Population and setting: one handoff.
- Exposure or intervention (defined independently of the outcome): measured AI use.
- Comparator: the same handoff before.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, volume per receiver.
  - *Not neighbours:* a source that reports only totals has no measure (`no-measure`).

  A second paragraph of the same field.
- Prediction: direction and meaningful size: the volume rises.
- Falsifier: stable or lower volume weakens it.
- Competing explanations and what each predicts: ALT-3.
- Expected strongest test type: straw in the wind.
- Registered sources already known (IDs): P-2026-01.

## Sibling measures

1. P-2026-01 reports a ratio; the row was expected to read `Supports`.

## Post hoc changes

- 2026-01-02: the row of P-2026-01 was expected to read `Supports` / `Moderate`.
"""

# The table and the paragraph under it have the form that the briefs of this
# repository give them.
CARDS = """# Example brief

## Directly observed findings

Closure time rose by 42% (Table 3).

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-2 | Mixed | Comments were resolved, but closure time rose. |
| REV-1 | Context | Not the REV-1 exposure. |
| ALT-6b | Supports (weak) | Extra closure time. |
| ALT-5 |  | Single firm. |

**Source hypothesis comparison.** REV-2 predicts lower cost. Strength if
used: weak (one firm, unadjusted).

### Later note

The row stays as it is.

## Source strength

- Design: before and after, one firm.
"""

HEADER = """
[[file.remove]]
text = '''
This source appears in these matrix rows: HUM-3 (premise)
`Weakens` / `Weak` (`example-family`).
'''
"""
CELLS = """
[[file.remove]]
text = "Cannot distinguish (indirect)"
occurrences = 2
"""
KEEP = """
[[file.keep]]
text = "Consistent with earlier studies"
reason = "the authors' own words about earlier work, not a row"
"""


def brief_list(*parts: str) -> str:
    return f'version = 1\n\n[[file]]\npath = "{BRIEF_PATH}"\n' + "".join(parts)


def record_list(*parts: str, sections: str = "") -> str:
    return f'version = 1\n\n[[file]]\npath = "{RECORD_PATH}"\n{sections}' + "".join(parts)


def cards_list(*parts: str, sections: str = "") -> str:
    return f'version = 1\n\n[[file]]\npath = "{CARDS_PATH}"\n{sections}' + "".join(parts)


def lines_of(items: list[dict]) -> list[tuple[str, int]]:
    return [(item["term"], item["copy_line"]) for item in items]


def one(listed: str, source: str) -> labelling_copies.FileResult:
    (entry,) = labelling_copies.read_list(listed)
    return labelling_copies.make_copy(entry, source)


class RepositoryCase(unittest.TestCase):
    """A small repository in a temporary directory, and the list beside it."""

    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.tmp = Path(directory.name)
        self.root = self.tmp / "repository"
        for path, text in ((BRIEF_PATH, BRIEF), (RECORD_PATH, RECORD)):
            target = self.root / path
            target.parent.mkdir(parents=True)
            target.write_text(text, encoding="utf-8")
        self.listed = self.tmp / "passages.toml"

    def run_tool(self, listed: str, *arguments: str) -> tuple[int, str, str]:
        self.listed.write_text(listed, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", str(self.root), *arguments])
        return status, out.getvalue(), err.getvalue()


class RemovalTest(unittest.TestCase):
    def test_listed_passages_are_replaced_by_the_marker(self) -> None:
        result = one(brief_list(HEADER, CELLS, KEEP), BRIEF)
        self.assertEqual(result.copy.count(MARKER), 3)
        self.assertNotIn("`Weakens`", result.copy)
        self.assertNotIn("Cannot distinguish", result.copy)
        self.assertIn(f"Registered after #1. {MARKER}\n", result.copy)
        self.assertIn(f"| Premise | {MARKER} | Volume per reviewer is not reported. |", result.copy)
        # Everything that was not listed is still there, in its place.
        self.assertEqual(
            result.copy.replace(MARKER, ""),
            BRIEF.replace(
                "This source appears in these matrix rows: HUM-3\n(premise) `Weakens` / `Weak` (`example-family`).", ""
            ).replace("Cannot distinguish (indirect)", ""),
        )
        self.assertEqual(result.unaccounted, [])
        removed = result.report["removed"]
        self.assertEqual([item["passage"] for item in removed], [1, 2, 2])
        self.assertEqual([item["source_line"] for item in removed], [3, 15, 16])
        self.assertEqual(removed[0]["source_end_line"], 4)
        self.assertEqual(removed[0]["heading"], "# Example brief")
        self.assertEqual(removed[1]["heading"], "## Hypothesis relevance")
        self.assertEqual(removed[1]["characters"], len("Cannot distinguish (indirect)"))

    def test_white_space_in_a_passage_does_not_count(self) -> None:
        # The list wraps the sentence differently from the brief and indents it.
        listed = brief_list(
            "\n[[file.remove]]\ntext = '''\n    This   source appears in these\n    matrix rows: HUM-3 (premise)"
            " `Weakens` /\n    `Weak` (`example-family`).\n'''\n",
            CELLS, KEEP,
        )
        self.assertEqual(one(listed, BRIEF).copy, one(brief_list(HEADER, CELLS, KEEP), BRIEF).copy)

    def test_a_passage_is_found_at_word_edges_only(self) -> None:
        # "Weak" is in "`Weak`" and not in "`Weakens`".
        listed = brief_list('\n[[file.remove]]\ntext = "Weak"\n')
        self.assertIn(f"`Weakens` / `{MARKER}`", one(listed, BRIEF).copy)
        with self.assertRaisesRegex(ListError, "found 1 time"):
            one(brief_list('\n[[file.remove]]\ntext = "Weak"\noccurrences = 2\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "found 0 time"):
            one(brief_list('\n[[file.remove]]\ntext = "(pre"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "found 0 time"):
            one(brief_list('\n[[file.remove]]\ntext = "eak`"\n'), BRIEF)
        # Where a passage begins or ends with a mark, it is not held to a word edge there.
        self.assertIn(f"{MARKER}premise)", one(brief_list('\n[[file.remove]]\ntext = "HUM-3 ("\n'), BRIEF).copy)
        self.assertIn(f"(premise{MARKER} /", one(brief_list('\n[[file.remove]]\ntext = ") `Weakens`"\n'), BRIEF).copy)

    def test_letter_case_counts(self) -> None:
        with self.assertRaisesRegex(ListError, "found 0 time"):
            one(brief_list('\n[[file.remove]]\ntext = "cannot distinguish (indirect)"\noccurrences = 2\n'), BRIEF)

    def test_a_passage_must_be_found_the_stated_number_of_times(self) -> None:
        with self.assertRaisesRegex(ListError, r"remove 1: found 2 time\(s\), the list says 1"):
            one(brief_list('\n[[file.remove]]\ntext = "Cannot distinguish (indirect)"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, r"found 0 time\(s\)"):
            one(brief_list('\n[[file.remove]]\ntext = "a sentence the brief does not have"\n'), BRIEF)

    def test_passages_are_taken_in_the_order_of_the_list(self) -> None:
        row = '\n[[file.remove]]\ntext = "| Premise | Cannot distinguish (indirect) |"\n'
        cell = '\n[[file.remove]]\ntext = "Cannot distinguish (indirect)"\n'
        result = one(brief_list(row, cell, HEADER, KEEP), BRIEF)
        self.assertIn(f"{MARKER} Volume per reviewer", result.copy)
        self.assertIn(f"| Mechanism | {MARKER} | No checking time. |", result.copy)
        # In the other order the cell is found twice, and the list says once.
        with self.assertRaisesRegex(ListError, "remove 1: found 2"):
            one(brief_list(cell, row), BRIEF)
        # A later passage is not found inside, or across, what is already gone.
        with self.assertRaisesRegex(ListError, "remove 2: found 0"):
            one(brief_list(row, '\n[[file.remove]]\ntext = "Premise"\n'), BRIEF)

    def test_a_source_that_holds_the_marker_is_refused(self) -> None:
        with self.assertRaisesRegex(ListError, "already contains the marker"):
            one(brief_list(HEADER), BRIEF + f"\n{MARKER}\n")


class LabelCheckTest(unittest.TestCase):
    def test_a_label_that_is_left_is_not_accounted_for(self) -> None:
        result = one(brief_list(HEADER), BRIEF)
        self.assertEqual(
            [(item["term"], item["copy_line"]) for item in result.unaccounted],
            [("Consistent", 7), ("Cannot distinguish", 14), ("Cannot distinguish", 15)],
        )
        self.assertIn("Consistent with earlier studies", result.unaccounted[0]["excerpt"])
        self.assertEqual(result.unaccounted[0]["path"], BRIEF_PATH)

    def test_a_kept_label_needs_its_passage_and_reason(self) -> None:
        result = one(brief_list(HEADER, CELLS, KEEP), BRIEF)
        self.assertEqual(
            result.report["kept"],
            [{"term": "Consistent", "copy_line": 7, "keep": 1,
              "reason": "the authors' own words about earlier work, not a row"}],
        )
        with self.assertRaisesRegex(ListError, "needs a reason"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "Consistent with earlier studies"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "needs a reason"):
            one(brief_list('\n[[file.keep]]\ntext = "Consistent"\nreason = "  "\n'), BRIEF)

    def test_a_keep_passage_must_be_found_and_must_cover_a_label(self) -> None:
        with self.assertRaisesRegex(ListError, r"keep 1: found 0 time\(s\) in the copy"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "Consistent with later studies"\nreason = "r"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "holds no label"):
            one(brief_list(HEADER, CELLS, KEEP, '\n[[file.keep]]\ntext = "Review time rose"\nreason = "r"\n'), BRIEF)
        # A keep passage is found in the copy, so it cannot bring back a passage that was removed.
        with self.assertRaisesRegex(ListError, r"keep 1: found 0 time\(s\) in the copy"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "`Weakens` / `Weak`"\nreason = "r"\n'), BRIEF)

    def test_labels_are_found_as_the_rules_write_them(self) -> None:
        text = (
            "It is `Not\n  informative` (`no-exposure`), earlier Cannot distinguish; `Consistent`\n"
            "(`neighbour, ALT-3`) / `Moderate`. A neighbour of it. Consistently so. Weakens.\n"
            "no-measurement, sample-change, `Supports`, Contradicts, cannot distinguish, not informative."
        )
        self.assertEqual(
            [term for _, _, term in labelling_copies.label_hits(text)],
            ["Not informative", "no-exposure", "Cannot distinguish", "Consistent", "neighbour", "Moderate",
             "Weakens", "sample-change", "Supports", "Contradicts"],
        )
        # Beside a hyphen a label is still a label; beside a letter or a digit it is part of another word.
        self.assertEqual(
            [term for _, _, term in labelling_copies.label_hits(
                "Supports-like, non-Consistent, no-exposure-like, Supportsx, 2Weak, Weak_x")],
            ["Supports", "Consistent", "no-exposure"],
        )

    def test_a_strength_word_is_a_label_in_any_letter_case(self) -> None:
        text = "Strength if used: weak to moderate. STRONG; Weak-to-Moderate; strong-form. Weaker, strongly, Weakens."
        self.assertEqual(
            [term for _, _, term in labelling_copies.label_hits(text)],
            ["weak", "moderate", "STRONG", "Weak", "Moderate", "strong", "Weakens"],
        )
        # The sentence in which a brief states the strength it expects stops the run until it is listed.
        result = one(cards_list(sections='remove_sections = ["Hypothesis cards this source bears on (AC-2)"]\n'),
                     CARDS + "\nStrength if used: moderate.\n")
        self.assertEqual(lines_of(result.unaccounted), [("moderate", 13)])

    def test_words_of_direction_in_running_text_are_listed_not_checked(self) -> None:
        result = one(brief_list(HEADER, CELLS, KEEP), BRIEF)
        self.assertEqual(
            [(item["term"], item["copy_line"]) for item in result.report["prose"]],
            [("not applicable", 16), ("supports", 18), ("weakens", 18)],
        )
        # "Consistent with" in line 7 is a label, kept with its reason, so it is not listed twice.
        self.assertEqual([item["copy_line"] for item in result.report["kept"]], [7])
        self.assertEqual(result.unaccounted, [])
        text = (
            "It supported the claim; support for it; customer support. A contradiction, inconsistent with\n"
            "the rest. The verdict was Provisional support, then Plausible – triangulated, then `Open`.\n"
            "| x | Not applicable (not measured) |\n- Grey literature only: Not applicable.\n"
        )
        self.assertEqual(
            [term for _, _, term in labelling_copies.prose_hits(text)],
            ["supports", "supports", "contradicts", "consistent with", "verdict", "verdict", "verdict",
             "not applicable"],
        )
        # "support" as a verb after a helping word is listed; as a noun ("funding support") it is not.
        verbs = "It does not support ALT-5, may\nsupport a rival and is supportive; funding support from a project."
        self.assertEqual(
            [verbs[start:end] for start, end, _ in labelling_copies.prose_hits(verbs)],
            ["not support", "may\nsupport", "supportive"],
        )


class ColumnTest(unittest.TestCase):
    def test_the_cells_under_a_label_column_are_found(self) -> None:
        self.assertEqual(
            [(CARDS[start:end], column) for start, end, column in labelling_copies.column_cells(CARDS)],
            [("Mixed", "Direction"), ("Context", "Direction"), ("Supports (weak)", "Direction")],
        )
        # The header may be in bold, in a code span or in another letter case; a last cell needs no closing bar;
        # a bar after a backslash is part of its cell.
        table = (
            "| Source | **direction** | `Strength`\n|---|:--|--:|\n| a \\| b | Context | weak\n| c | Mixed |\n\n"
            "After | the | table\n"
        )
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("Context", "Direction"), ("weak", "Strength"), ("Mixed", "Direction")],
        )
        # Rows with bars and no row of dashes under the first are not a table.
        rows = "| Card | Direction |\n| REV-1 | Context |\n| REV-2 | Mixed |\n"
        self.assertEqual(labelling_copies.column_cells(rows), [])
        # A column with another heading is not read in this way ("Reading" in the first brief of these tests).
        self.assertEqual(labelling_copies.column_cells(BRIEF), [])
        self.assertEqual(
            labelling_copies.LABEL_COLUMNS, ("Direction", "Reason", "Strength", "Verdict", "Certainty")
        )

    def test_what_is_left_of_such_a_cell_must_be_accounted_for(self) -> None:
        # "Mixed" and "Context" are no labels of a matrix; under "Direction" they state a direction all the same.
        result = one(cards_list(), CARDS)
        self.assertEqual(
            lines_of(result.unaccounted),
            [("cell under Direction", 11), ("cell under Direction", 12), ("Supports", 13),
             ("cell under Direction", 13), ("weak", 13), ("weak", 17)],
        )
        # A cell is accounted for when it is removed whole or kept whole with a reason. The marker of an earlier
        # removal is longer than the word it replaces, and the kept cell is still found in its place.
        removals = "".join(
            f'\n[[file.remove]]\ntext = "{text}"\n'
            for text in ("Mixed", "Supports (weak)", "Strength if used: weak (one firm, unadjusted).")
        )
        keep = '\n[[file.keep]]\ntext = "| REV-1 | Context |"\nreason = "says that the source is no evidence on REV-1"\n'
        result = one(cards_list(removals, keep), CARDS)
        self.assertEqual(result.unaccounted, [])
        self.assertEqual(lines_of(result.report["kept"]), [("cell under Direction", 12)])
        self.assertIn(f"| REV-2 | {MARKER} | Comments were resolved", result.copy)
        # A keep passage that covers part of a cell accounts for that part only.
        partly = removals.replace('text = "Supports (weak)"', 'text = "Extra closure time."')
        result = one(cards_list(partly, keep, '\n[[file.keep]]\ntext = "Supports"\nreason = "r"\n'), CARDS)
        self.assertEqual(lines_of(result.unaccounted), [("cell under Direction", 13), ("weak", 13)])
        self.assertEqual(lines_of(result.report["kept"]), [("cell under Direction", 12), ("Supports", 13)])

    def test_part_of_a_cell_removed_leaves_the_rest_to_account_for(self) -> None:
        result = one(cards_list('\n[[file.remove]]\ntext = "Supports"\n'), CARDS)
        self.assertIn(f"| ALT-6b | {MARKER} (weak) | Extra closure time. |", result.copy)
        self.assertEqual(
            [item["term"] for item in result.unaccounted if item["copy_line"] == 13], ["cell under Direction", "weak"]
        )
        # A removal that begins before the cell and ends inside it, and one that ends after it.
        result = one(cards_list('\n[[file.remove]]\ntext = "| ALT-6b | Supports"\n'), CARDS)
        self.assertEqual(
            [item["term"] for item in result.unaccounted if item["copy_line"] == 13], ["cell under Direction", "weak"]
        )
        result = one(cards_list('\n[[file.remove]]\ntext = "(weak) | Extra closure time."\n'), CARDS)
        self.assertEqual(
            [item["term"] for item in result.unaccounted if item["copy_line"] == 13], ["Supports", "cell under Direction"]
        )
        # What is left is taken without the white space around it, so a keep passage of its words covers it.
        for removed, kept in (("Supports", "(weak)"), ("(weak)", "Supports")):
            with self.subTest(removed=removed):
                result = one(
                    cards_list(
                        f'\n[[file.remove]]\ntext = "{removed}"\n',
                        f'\n[[file.keep]]\ntext = "{kept}"\nreason = "r"\n',
                    ),
                    CARDS,
                )
                self.assertEqual([item for item in result.unaccounted if item["copy_line"] == 13], [])
        # Two removals with a space between them leave nothing of the cell.
        both = '\n[[file.remove]]\ntext = "Supports"\n\n[[file.remove]]\ntext = "(weak)"\n'
        result = one(cards_list(both), CARDS)
        self.assertIn(f"| ALT-6b | {MARKER} {MARKER} | Extra closure time. |", result.copy)
        self.assertEqual([item for item in result.unaccounted if item["copy_line"] == 13], [])

    def test_a_removed_header_or_row_does_not_hide_the_rows_after_it(self) -> None:
        for text in ("| Card | Direction | Why |", "| --- | --- | --- |",
                     "| REV-2 | Mixed | Comments were resolved, but closure time rose. |"):
            with self.subTest(text=text):
                result = one(cards_list(f"\n[[file.remove]]\ntext = '{text}'\n"), CARDS)
                self.assertIn(("cell under Direction", 12), lines_of(result.unaccounted))
                self.assertIn(("cell under Direction", 13), lines_of(result.unaccounted))

    def test_a_cell_in_a_field_of_a_record_is_left(self) -> None:
        record = RECORD.replace(
            "## Sibling measures\n",
            "## Sibling measures\n\n| Source | Direction |\n| --- | --- |\n| P-2026-01 | Context |\n",
        )
        sections = 'field_sections = ["Sibling measures"]\n'
        result = one(record_list(PreRegistrationTest.POST_HOC, sections=sections), record)
        self.assertEqual(result.unaccounted, [])
        self.assertIn(
            {"term": "cell under Direction", "copy_line": 23, "field": "section Sibling measures"},
            result.report["in_fields"],
        )
        # Outside a field the same cell stops the run.
        result = one(record_list(PreRegistrationTest.SIBLING, PreRegistrationTest.POST_HOC), record)
        self.assertEqual(lines_of(result.unaccounted), [("cell under Direction", 23)])


class SectionTest(unittest.TestCase):
    CARDS_SECTION = 'remove_sections = ["Hypothesis cards this source bears on (AC-2)"]\n'

    def test_a_named_section_is_removed_whole(self) -> None:
        result = one(cards_list(sections=self.CARDS_SECTION), CARDS)
        start, after = CARDS.index("## Hypothesis cards"), CARDS.index("\n\n## Source strength")
        # The heading, the table, the paragraph and the sub-section under it give way to one marker.
        self.assertEqual(result.copy, CARDS[:start] + MARKER + CARDS[after:])
        self.assertEqual(result.unaccounted, [])
        self.assertEqual(
            result.report["removed"],
            [{"section": "Hypothesis cards this source bears on (AC-2)", "source_line": 7, "source_end_line": 21,
              "characters": after - start, "heading": "## Directly observed findings"}],
        )
        self.assertEqual(
            (result.report["source_characters"], result.report["removed_characters"]), (len(CARDS), after - start)
        )
        # The heading after it is still a heading of the copy.
        self.assertEqual(
            [name for _, _, name in labelling_copies.headings(result.copy)],
            ["Example brief", "Directly observed findings", "Source strength"],
        )

    def test_sections_are_removed_before_passages(self) -> None:
        # A passage inside a removed section is no longer there to be found.
        with self.assertRaisesRegex(ListError, "remove 1: found 0"):
            one(cards_list('\n[[file.remove]]\ntext = "Mixed"\n', sections=self.CARDS_SECTION), CARDS)
        # A sub-section can be removed by itself; the rest of its parent stays and is still checked.
        result = one(cards_list(sections='remove_sections = ["Later note"]\n'), CARDS)
        self.assertIn(f"used: weak (one firm, unadjusted).\n\n{MARKER}\n\n## Source strength", result.copy)
        self.assertEqual(result.report["removed"][0]["heading"], "## Hypothesis cards this source bears on (AC-2)")
        self.assertEqual(len(result.unaccounted), 6)
        # A section at the end of the file ends with the file.
        result = one(cards_list(sections='remove_sections = ["Source strength"]\n'), CARDS)
        self.assertTrue(result.copy.endswith(f"The row stays as it is.\n\n{MARKER}\n"))

    def test_a_section_is_named_by_one_heading_and_removed_once(self) -> None:
        with self.assertRaisesRegex(ListError, "remove_sections names 'Findings', found as a heading 0 time"):
            one(cards_list(sections='remove_sections = ["Findings"]\n'), CARDS)
        with self.assertRaisesRegex(ListError, "found as a heading 2 time"):
            one(cards_list(sections='remove_sections = ["Later note"]\n'), CARDS + "\n### Later note\n\nAgain.\n")
        for names in ('"Later note", "Hypothesis cards this source bears on (AC-2)"',
                      '"Hypothesis cards this source bears on (AC-2)", "Later note"',
                      '"Later note", "Later note"'):
            with self.subTest(names=names):
                with self.assertRaisesRegex(ListError, "a section that the list already removes"):
                    one(cards_list(sections=f"remove_sections = [{names}]\n"), CARDS)

    def test_a_line_in_a_fenced_block_is_not_a_heading(self) -> None:
        fenced = CARDS.replace(
            "The row stays as it is.\n", "```text\n## Source strength\n# a comment\n```\n\n~~~\n## Not a heading\n~~~\n"
        )
        self.assertEqual(
            [name for _, _, name in labelling_copies.headings(fenced)],
            ["Example brief", "Directly observed findings", "Hypothesis cards this source bears on (AC-2)",
             "Later note", "Source strength"],
        )
        # The sub-section runs past the fenced lines to the heading that ends it.
        result = one(cards_list(sections='remove_sections = ["Later note"]\n'), fenced)
        self.assertNotIn("a comment", result.copy)
        self.assertTrue(result.copy.endswith(f"{MARKER}\n\n## Source strength\n\n- Design: before and after, one firm.\n"))
        # A fence is closed by a line of the same mark, at least as long, with nothing after it.
        for block, names in (
            ("# A\n\n````\n```\n# no\n````\n\n## B\n", ["A", "B"]),
            ("```\n~~~\n# no\n```\n## C\n", ["C"]),
            ("```\n```python\n# no\n```\n## D\n", ["D"]),
            ("> ```\n> # no\n> ```\n## E\n", ["E"]),
            ("```a``` b\n# F\n```\n# no\n```\n", ["F"]),
        ):
            with self.subTest(block=block):
                self.assertEqual([name for _, _, name in labelling_copies.headings(block)], names)

    def test_a_section_of_a_record_that_holds_a_field_is_refused(self) -> None:
        with self.assertRaisesRegex(
            ListError,
            r"section 'HUM-3 premise': line 5 lies in a field of the pre-registration record \(Written before assessing\)",
        ):
            one(record_list(sections='remove_sections = ["HUM-3 premise"]\n'), RECORD)
        both = 'field_sections = ["Sibling measures"]\nremove_sections = ["Sibling measures"]\n'
        with self.assertRaisesRegex(ListError, r"\(section Sibling measures\); the fields are not removed"):
            one(record_list(sections=both), RECORD)
        result = one(record_list(PreRegistrationTest.SIBLING, sections='remove_sections = ["Post hoc changes"]\n'), RECORD)
        self.assertEqual(result.unaccounted, [])
        self.assertTrue(
            result.copy.endswith(f"## Sibling measures\n\n1. P-2026-01 reports a ratio; {MARKER}.\n\n{MARKER}\n")
        )
        self.assertEqual(
            [sorted(item)[2] for item in result.report["removed"]], ["passage", "section"]
        )


class PreRegistrationTest(unittest.TestCase):
    POST_HOC = "\n[[file.remove]]\ntext = 'was expected to read `Supports` / `Moderate`'\n"
    SIBLING = "\n[[file.remove]]\ntext = 'the row was expected to read `Supports`'\n"

    def test_the_fields_are_found_with_their_continuation(self) -> None:
        regions = labelling_copies.field_regions(RECORD)
        self.assertEqual([region.name for region in regions], list(labelling_copies.CORE_FIELDS))
        outcome = RECORD[regions[4].start:regions[4].end]
        self.assertTrue(outcome.startswith("- Outcome, unit and horizon"))
        self.assertIn("(`no-measure`)", outcome)
        self.assertTrue(outcome.endswith("A second paragraph of the same field.\n"))
        # The item after the last field is not part of it.
        self.assertTrue(RECORD[regions[-1].start:regions[-1].end].rstrip().endswith("P-2026-01."))

    def test_a_passage_outside_the_fields_is_removed_and_labels_in_fields_stay(self) -> None:
        result = one(record_list(self.SIBLING, self.POST_HOC), RECORD)
        self.assertEqual(result.copy.count(MARKER), 2)
        self.assertEqual(result.unaccounted, [])
        self.assertEqual(
            result.report["in_fields"],
            [{"term": "no-measure", "copy_line": 10, "field": "Outcome, unit and horizon"}],
        )
        # "weakens" in the falsifier is part of a field, so it is not listed as running text.
        self.assertEqual(result.report["prose"], [])
        for region in labelling_copies.field_regions(RECORD):
            self.assertIn(RECORD[region.start:region.end], result.copy)

    def test_a_passage_that_reaches_into_a_field_is_refused(self) -> None:
        for text in ("`no-measure`", "weakens it", "A second paragraph of the same field.",
                     "P-2026-01.\n\n## Sibling measures"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ListError, "the fields are not removed"):
                    one(record_list(f"\n[[file.remove]]\ntext = '''{text}'''\n", self.SIBLING, self.POST_HOC), RECORD)
        # The message names the line of the field, also where the passage begins above it.
        with self.assertRaisesRegex(ListError, r"remove 1: line 5 lies in a field .*\(Written before assessing\)"):
            one(record_list("\n[[file.remove]]\ntext = '''## HUM-3 premise\n\n- Written before'''\n"), RECORD)

    def test_a_named_section_is_a_field(self) -> None:
        sections = 'field_sections = ["Sibling measures"]\n'
        result = one(record_list(self.POST_HOC, sections=sections), RECORD)
        self.assertEqual(result.unaccounted, [])
        self.assertEqual(
            result.report["in_fields"][-1],
            {"term": "Supports", "copy_line": 21, "field": "section Sibling measures"},
        )
        with self.assertRaisesRegex(ListError, r"section Sibling measures\); the fields are not removed"):
            one(record_list(self.SIBLING, self.POST_HOC, sections=sections), RECORD)
        # The section ends at the next heading of its level: the entry after it can still be removed.
        self.assertIn(f"- 2026-01-02: the row of P-2026-01 {MARKER}.", result.copy)
        with self.assertRaisesRegex(ListError, "found as a heading 0 time"):
            one(record_list(self.POST_HOC, sections='field_sections = ["Measurement rivals"]\n'), RECORD)
        # A heading that bounds a field section cannot be removed.
        with self.assertRaisesRegex(ListError, "the fields of the copy differ"):
            one(record_list("\n[[file.remove]]\ntext = '## Post hoc changes'\n", self.POST_HOC, sections=sections), RECORD)

    def test_without_the_section_named_its_label_must_be_accounted_for(self) -> None:
        result = one(record_list(self.POST_HOC), RECORD)
        self.assertEqual([(item["term"], item["copy_line"]) for item in result.unaccounted], [("Supports", 21)])

    def test_a_record_without_a_template_field_is_refused(self) -> None:
        broken = RECORD.replace("- Comparator: the same handoff before.\n", "")
        with self.assertRaisesRegex(ListError, "no field 'Comparator'"):
            one(record_list(self.SIBLING, self.POST_HOC), broken)

    def test_field_names_in_bold_and_the_occurrence_fields(self) -> None:
        record = RECORD.replace(
            "## Sibling measures",
            "- **Occurrence proposition, in the measured quantity:** the measure rose; a rise is `Supports`.\n"
            "- **Sibling measures of the same symptom at this handoff, all listed:** see below.\n"
            "- **Rows.** The row of P-2026-01.\n\n## Sibling measures",
        )
        names = [region.name for region in labelling_copies.field_regions(record)]
        self.assertEqual(names[-2:], ["Occurrence proposition", "Sibling measures"])
        result = one(record_list(self.SIBLING, self.POST_HOC), record)
        self.assertEqual(result.report["in_fields"][-1]["field"], "Occurrence proposition")
        with self.assertRaisesRegex(ListError, r"\(Occurrence proposition\); the fields are not removed"):
            one(record_list("\n[[file.remove]]\ntext = 'a rise is `Supports`'\n", self.SIBLING, self.POST_HOC), record)

    def test_a_field_is_read_in_the_forms_the_validator_reads(self) -> None:
        def field_texts(record: str) -> list[str]:
            return [record[region.start:region.end] for region in labelling_copies.field_regions(record)]

        base = field_texts(RECORD)
        # A numbered item, a quoted item, a paragraph and a table row.
        for old, new in (
            ("- Comparator: the same handoff before.\n", "4. Comparator: the same handoff before.\n"),
            ("- Comparator: the same handoff before.\n", "> - Comparator: the same handoff before.\n"),
            ("- Comparator: the same handoff before.\n", "\nComparator: the same handoff before.\n\n"),
            ("- Comparator: the same handoff before.\n", "\n| Comparator | the same handoff before. |\n\n"),
            ("- Comparator:", "- *Comparator*:"),
        ):
            with self.subTest(form=new):
                texts = field_texts(RECORD.replace(old, new))
                self.assertEqual(len(texts), len(base))
                self.assertIn("the same handoff before.", texts[3])
        # A table row is a field by itself: a line of text after the table is not part of it.
        table = RECORD.replace(
            "- Comparator: the same handoff before.\n",
            "\n| Comparator | the same handoff before. |\nA line after the table, `Weakens`.\n\n",
        )
        self.assertEqual(field_texts(table)[3], "| Comparator | the same handoff before. |\n")
        # A wrapped line continues the field, indented or not; the next item ends it.
        wrapped = RECORD.replace(
            "- Comparator: the same handoff before.\n", "- Comparator: the same\nhandoff before, as `Weakens`.\n"
        )
        self.assertIn("handoff before, as `Weakens`.\n", field_texts(wrapped)[3])
        self.assertTrue(field_texts(wrapped)[4].startswith("- Outcome"))
        # A field nested under another item ends at an item of its own depth.
        nested = RECORD.replace(
            "- Comparator: the same handoff before.\n",
            "- Part:\n  - Comparator: the same handoff before,\n    wrapped.\n  - Note: no field, `Weakens`.\n",
        )
        self.assertEqual(field_texts(nested)[3], "  - Comparator: the same handoff before,\n    wrapped.\n")
        # Words that only begin like a field name are not a field.
        for line in ("- Prediction 2 says: the volume rises.", "- Comparator groups differ: see above.",
                     "- Falsifiers: none.", "- Prediction without a colon"):
            with self.subTest(line=line):
                self.assertEqual(len(field_texts(RECORD + line + "\n")), len(base))

    def test_the_report_counts_the_fields(self) -> None:
        result = one(record_list(self.SIBLING, self.POST_HOC), RECORD)
        self.assertEqual(result.report["fields"], {name: 1 for name in labelling_copies.CORE_FIELDS})
        # A dated entry that restates one field: the counts differ, and the summary says so.
        entry = RECORD + "- Prediction: direction and meaningful size: the volume rises by a fifth.\n"
        result = one(record_list(self.SIBLING, self.POST_HOC), entry)
        self.assertEqual(result.report["fields"]["Prediction"], 2)
        report = {
            "files": [result.report], "unaccounted": [],
            "totals": {"files": 1, "passages": 2, "sections": 0, "removed": 2, "labels_kept": 0,
                       "labels_in_fields": 1, "prose": 0},
        }
        summary = labelling_copies.render(report)
        self.assertIn("fields found: 11", summary)
        self.assertIn("note: the ten fields are not found the same number of times", summary)
        self.assertIn("in a field, line 10: no-measure (Outcome, unit and horizon)", summary)

    def test_the_records_of_this_repository_have_the_template_fields(self) -> None:
        records = sorted((REPOSITORY / "governance" / "reviews").glob("*preregistration*.md"))
        self.assertGreaterEqual(len(records), 3)
        for record in records:
            with self.subTest(record=record.name):
                regions = labelling_copies.field_regions(record.read_text(encoding="utf-8"), where=record.name)
                names = [region.name for region in regions]
                # Every part of every record gives all ten fields.
                self.assertEqual(len({names.count(name) for name in labelling_copies.CORE_FIELDS}), 1)


class ListFormatTest(unittest.TestCase):
    def test_what_the_format_does_not_have_is_refused(self) -> None:
        cases = {
            "not TOML": ("version = ", "not valid TOML"),
            "no version": (f'[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "another version": (f'version = 2\n[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "no file": ("version = 1\n", "names no file"),
            "file not a table": ("version = 1\nfile = [1]\n", "file 1: not a table"),
            "unknown key at the top": (brief_list() + "\n[extra]\na = 1\n", "the list: unknown key extra"),
            "misspelt key": (brief_list('\n[[file.remove]]\ntext = "x"\noccurences = 2\n'), "unknown key occurences"),
            "reason on a removal": (brief_list('\n[[file.remove]]\ntext = "x"\nreason = "y"\n'), "unknown key reason"),
            "no path": ("version = 1\n[[file]]\nremove = []\n", "path is missing"),
            "path outside": ('version = 1\n[[file]]\npath = "report/01_the_illusion.md"\n', "not under evidence/"),
            "path upward": ('version = 1\n[[file]]\npath = "evidence/../AGENTS.md"\n', "not a plain path"),
            "absolute path": ('version = 1\n[[file]]\npath = "/etc/evidence/x.md"\n', "not a plain path"),
            "not Markdown": ('version = 1\n[[file]]\npath = "evidence/primary/x.txt"\n', "not a Markdown file"),
            "listed twice": (brief_list() + f'\n[[file]]\npath = "{BRIEF_PATH}"\n', "listed twice"),
            "sections on a brief": (brief_list('field_sections = ["Findings"]\n'), "pre-registration record only"),
            "sections not texts": (record_list(sections="field_sections = [1]\n"),
                                   "field_sections must be an array of heading texts"),
            "sections to remove not texts": (brief_list('remove_sections = [" "]\n'),
                                             "remove_sections must be an array of heading texts"),
            "sections to remove not an array": (brief_list('remove_sections = "Findings"\n'),
                                                "remove_sections must be an array of heading texts"),
            "empty text": (brief_list('\n[[file.remove]]\ntext = "  "\n'), "text is missing or empty"),
            "marker in a removal": (brief_list(f'\n[[file.remove]]\ntext = "x {MARKER}"\n'), "cannot contain the marker"),
            "occurrences zero": (brief_list('\n[[file.remove]]\ntext = "x"\noccurrences = 0\n'), "whole number of 1 or more"),
            "occurrences true": (brief_list('\n[[file.remove]]\ntext = "x"\noccurrences = true\n'), "whole number of 1 or more"),
            "occurrences text": (brief_list('\n[[file.remove]]\ntext = "x"\noccurrences = "2"\n'), "whole number of 1 or more"),
            "remove not tables": (brief_list('remove = ["x"]\n'), "remove 1: not a table"),
            "remove not an array": (brief_list('remove = "x"\n'), "remove: not an array of tables"),
        }
        for name, (listed, message) in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(ListError) as caught:
                    labelling_copies.read_list(listed)
                self.assertIn(message, str(caught.exception))

    def test_kind_follows_from_the_path(self) -> None:
        entries = labelling_copies.read_list(brief_list() + f'\n[[file]]\npath = "{RECORD_PATH}"\n')
        self.assertEqual([entry.kind for entry in entries], ["evidence", "pre-registration"])
        self.assertEqual(labelling_copies.kind_of("evidence/SOURCES.md"), "evidence")


class CommandTest(RepositoryCase):
    FULL = (
        brief_list(HEADER, CELLS, KEEP)
        + f'\n[[file]]\npath = "{RECORD_PATH}"\nfield_sections = ["Sibling measures"]\n'
        + PreRegistrationTest.POST_HOC
    )

    def test_check_writes_nothing_and_reports(self) -> None:
        status, out, err = self.run_tool(self.FULL, "--check")
        self.assertEqual((status, err), (0, ""))
        self.assertIn("Files: 2; passages listed: 3; sections listed: 0; places removed: 4", out)
        header = "This source appears in these matrix rows: HUM-3\n(premise) `Weakens` / `Weak` (`example-family`)."
        self.assertIn(header, BRIEF)
        characters = len(header) + 2 * len("Cannot distinguish (indirect)")
        self.assertIn(f"{BRIEF_PATH} (evidence): 3 removed ({characters} of {len(BRIEF)} characters), 1 kept", out)
        self.assertIn("Labels left: 1 kept with a reason, 2 in fields, 0 not accounted for", out)
        self.assertIn("kept, line 7: Consistent (the authors' own words about earlier work, not a row)", out)
        self.assertIn("running text, line 18:", out)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])

    def test_copies_are_written_at_the_paths_of_their_sources(self) -> None:
        out_dir = self.tmp / "copies"
        status, out, err = self.run_tool(self.FULL, "--out", str(out_dir), "--json")
        self.assertEqual((status, err), (0, ""))
        report = json.loads(out)
        self.assertEqual(report["unaccounted"], [])
        self.assertEqual(report["marker"], MARKER)
        self.assertEqual(report["list_sha256"], hashlib.sha256(self.listed.read_bytes()).hexdigest())
        self.assertEqual([item["path"] for item in report["files"]], [BRIEF_PATH, RECORD_PATH])
        written = sorted(str(path.relative_to(out_dir)) for path in out_dir.rglob("*") if path.is_file())
        self.assertEqual(written, [BRIEF_PATH, RECORD_PATH])
        for item, source in zip(report["files"], (BRIEF, RECORD)):
            copy = (out_dir / item["path"]).read_bytes()
            self.assertEqual(item["copy_sha256"], hashlib.sha256(copy).hexdigest())
            self.assertEqual(item["source_sha256"], hashlib.sha256(source.encode("utf-8")).hexdigest())
            # The file in the repository is as it was.
            self.assertEqual((self.root / item["path"]).read_text(encoding="utf-8"), source)
        self.assertNotIn("Cannot distinguish", (out_dir / BRIEF_PATH).read_text(encoding="utf-8"))
        # The report is the same whether or not the copies are written.
        self.assertEqual(self.run_tool(self.FULL, "--check", "--json")[1], out)

    def test_a_label_left_gives_status_1_and_no_copies(self) -> None:
        out_dir = self.tmp / "copies"
        status, out, _ = self.run_tool(brief_list(HEADER, CELLS), "--out", str(out_dir))
        self.assertEqual(status, 1)
        self.assertIn(f"not accounted for: {BRIEF_PATH}, line 7 of the copy: Consistent:", out)
        self.assertFalse(out_dir.exists())
        status, out, _ = self.run_tool(brief_list(HEADER, CELLS), "--check", "--json")
        self.assertEqual(status, 1)
        self.assertEqual([item["term"] for item in json.loads(out)["unaccounted"]], ["Consistent"])

    def test_an_error_gives_status_2_and_no_copies(self) -> None:
        out_dir = self.tmp / "copies"
        status, out, err = self.run_tool(brief_list(HEADER, CELLS.replace("2", "3"), KEEP), "--out", str(out_dir))
        self.assertEqual((status, out), (2, ""))
        self.assertIn("error: evidence/primary/2026-example.md, remove 2: found 2 time(s), the list says 3", err)
        self.assertFalse(out_dir.exists())
        missing = brief_list().replace("2026-example", "2026-missing")
        self.assertEqual(self.run_tool(missing, "--check")[0], 2)
        self.listed.unlink()
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", str(self.root), "--check"])
        self.assertEqual(status, 2)
        self.assertIn("cannot be read", err.getvalue())

    def test_a_path_that_leaves_the_repository_is_refused(self) -> None:
        outside = self.tmp / "outside.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        (self.root / "evidence" / "primary" / "2026-link.md").symlink_to(outside)
        status, out, err = self.run_tool(brief_list().replace("2026-example", "2026-link"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertIn("leads out of the repository", err)

    def test_the_output_directory_is_outside_the_repository_and_empty(self) -> None:
        status, _, err = self.run_tool(self.FULL, "--out", str(self.root / "copies"))
        self.assertEqual(status, 2)
        self.assertIn("outside the repository", err)
        self.assertFalse((self.root / "copies").exists())
        status, _, err = self.run_tool(self.FULL, "--out", str(self.root))
        self.assertEqual(status, 2)
        used = self.tmp / "used"
        used.mkdir()
        (used / "note.txt").write_text("x", encoding="utf-8")
        status, _, err = self.run_tool(self.FULL, "--out", str(used))
        self.assertEqual(status, 2)
        self.assertIn("not an empty directory", err)
        self.assertEqual([path.name for path in used.iterdir()], ["note.txt"])
        empty = self.tmp / "empty"
        empty.mkdir()
        self.assertEqual(self.run_tool(self.FULL, "--out", str(empty))[0], 0)
        self.assertTrue((empty / BRIEF_PATH).is_file())

    def test_the_summary_gives_one_entry_for_each_line(self) -> None:
        items = [
            {"copy_line": 9, "term": "Weak", "excerpt": "third"},
            {"copy_line": 4, "term": "Weakens", "excerpt": "first"},
            {"copy_line": 4, "term": "Weak", "excerpt": "second"},
            {"copy_line": 4, "term": "Weak", "excerpt": "second again"},
        ]
        self.assertEqual(
            labelling_copies._by_line(items),
            [(4, "Weakens, Weak (2)", "first"), (9, "Weak", "third")],
        )
        status, out, _ = self.run_tool(brief_list(KEEP), "--check")
        self.assertEqual(status, 1)
        self.assertIn(f"not accounted for: {BRIEF_PATH}, line 4 of the copy: Weakens, Weak:", out)
        self.assertIn(f"not accounted for: {BRIEF_PATH}, line 15 of the copy: Cannot distinguish:", out)

    def test_the_summary_counts_sections_and_characters(self) -> None:
        listed = record_list(PreRegistrationTest.SIBLING, sections='remove_sections = ["Post hoc changes"]\n')
        status, out, _ = self.run_tool(listed, "--check")
        self.assertEqual(status, 0)
        self.assertIn("Files: 1; passages listed: 1; sections listed: 1; places removed: 2", out)
        characters = len("the row was expected to read `Supports`") + len(RECORD[RECORD.index("## Post hoc changes"):].rstrip())
        self.assertIn(f"2 removed ({characters} of {len(RECORD)} characters)", out)

    def test_one_of_check_and_out_is_required(self) -> None:
        self.listed.write_text(self.FULL, encoding="utf-8")
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            labelling_copies.main([str(self.listed), "--root", str(self.root)])


if __name__ == "__main__":
    unittest.main()
