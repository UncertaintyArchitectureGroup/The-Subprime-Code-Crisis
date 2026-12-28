"""Labellers' copies (#236, *After a rule change*): passages removed by
script from a filed list, the fields of the pre-registration record kept."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

from tools import labelling_copies
from tools.labelling_copies import COMMENT, CORE_FIELDS, FENCED, MARKER, OCCURRENCE_FIELDS, WRAPPED, ListError
from tools.repository_validator.evidence_matrix import VERDICTS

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
        # Each removal is shown with its text and with what stands before and after it.
        self.assertEqual(removed[1]["text"], "Cannot distinguish (indirect)")
        self.assertTrue(removed[1]["before"].endswith("| Premise |"))
        self.assertTrue(removed[1]["after"].startswith("| Volume per reviewer is not reported. |"))
        self.assertEqual(
            removed[0]["text"],
            "This source appears in these matrix rows: HUM-3 (premise) `Weakens` / `Weak` (`example-family`).",
        )
        # What stands after it is shown for sixty characters, not to the end of the file.
        end = BRIEF.index("(`example-family`).") + len("(`example-family`).")
        self.assertEqual(removed[0]["after"], " ".join(BRIEF[end:end + 60].split()))
        self.assertEqual(removed[0]["after"], "## Findings Review time rose by 12% (Table 2). Consistent")
        self.assertEqual(removed[0]["before"], "# Example brief Registered after #1.")

    def test_a_passage_that_takes_part_of_a_label_is_refused(self) -> None:
        # What is left of the label would not be found as one, and a labeller could still read it.
        with self.assertRaisesRegex(
            ListError,
            r"remove 1: takes part of the label 'Cannot distinguish' in line 15 and would leave the rest of it",
        ):
            one(brief_list('\n[[file.remove]]\ntext = "distinguish (indirect)"\noccurrences = 2\n'), BRIEF)
        brief = "# Brief\n\nThe code is `null-imprecise` here, and the row is Not\ninformative.\n"
        for text, label in (("imprecise", "null-imprecise"), ("null-", "null-imprecise"),
                            ("the row is Not", "Not informative"), ("informative.", "Not informative")):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ListError, f"takes part of the label '{label}' in line [34] "):
                    one(brief_list(f"\n[[file.remove]]\ntext = '{text}'\n"), brief)
        # The whole label can be removed, with or without the words around it.
        result = one(brief_list("\n[[file.remove]]\ntext = 'is Not informative'\n",
                                "\n[[file.remove]]\ntext = '`null-imprecise`'\n"), brief)
        self.assertEqual(result.copy, f"# Brief\n\nThe code is {MARKER} here, and the row {MARKER}.\n")
        self.assertEqual(result.unaccounted, [])
        # A section that ends inside a label cannot be formed, since a section ends at a line's end; a section
        # that holds the whole label takes it whole.
        result = one(cards_list(sections='remove_sections = ["Hypothesis cards this source bears on (AC-2)"]\n'), CARDS)
        self.assertEqual(result.unaccounted, [])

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
        # A letter with an accent is a letter: "tudes" is not found inside "études".
        french = BRIEF.replace("earlier studies", "earlier études")
        with self.assertRaisesRegex(ListError, "found 0 time"):
            one(brief_list('\n[[file.remove]]\ntext = "tudes"\n'), french)

    def test_a_passage_is_found_across_the_lines_of_a_quotation(self) -> None:
        brief = "# Brief\n\n> The row was expected to read Cannot\n> distinguish (indirect) in the\n> > first matrix.\n"
        listed = brief_list(
            "\n[[file.remove]]\ntext = 'expected to read Cannot distinguish (indirect) in the first matrix'\n"
        )
        result = one(listed, brief)
        self.assertEqual(result.copy, f"# Brief\n\n> The row was {MARKER}.\n")
        self.assertEqual(result.unaccounted, [])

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
        (kept,) = result.report["kept"]
        self.assertEqual(sorted(kept), ["copy_line", "excerpt", "keep", "reason", "term", "text"])
        self.assertEqual(
            {key: kept[key] for key in ("term", "copy_line", "keep", "reason", "text")},
            {"term": "Consistent", "copy_line": 7, "keep": 1,
             "reason": "the authors' own words about earlier work, not a row",
             "text": "Consistent with earlier studies"},
        )
        # The words around the label show a reviewer of the list what was kept.
        self.assertIn(
            "Review time rose by 12% (Table 2). Consistent with earlier studies, the authors report", kept["excerpt"]
        )
        with self.assertRaisesRegex(ListError, "needs a reason"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "Consistent with earlier studies"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "needs a reason"):
            one(brief_list('\n[[file.keep]]\ntext = "Consistent"\nreason = "  "\n'), BRIEF)
        # The reason is reported without the white space around it.
        spaced = '\n[[file.keep]]\ntext = "Consistent with earlier studies"\nreason = "  the authors\' words \\n"\n'
        self.assertEqual(one(brief_list(HEADER, CELLS, spaced), BRIEF).report["kept"][0]["reason"], "the authors' words")
        # The report gives the words of the passage with one space between them, however the list breaks them.
        broken = "\n[[file.keep]]\ntext = \'\'\'\nConsistent with\n    earlier studies\n\'\'\'\nreason = \'r\'\n"
        self.assertEqual(one(brief_list(HEADER, CELLS, broken), BRIEF).report["kept"][0]["text"],
                         "Consistent with earlier studies")
        # A passage that is kept is found in the copy, so it may reach across a marker.
        across = '\n[[file.remove]]\ntext = "indeed"\n\n[[file.keep]]\ntext = "Weak [passage removed]."\nreason = "r"\n'
        result = one(brief_list(across), "# Brief\n\nIt was Weak indeed.\n")
        self.assertEqual((result.unaccounted, lines_of(result.report["kept"])), ([], [("Weak", 3)]))

    def test_a_keep_passage_must_be_found_and_must_cover_a_label(self) -> None:
        with self.assertRaisesRegex(ListError, r"keep 1: found 0 time\(s\) in the copy"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "Consistent with later studies"\nreason = "r"\n'), BRIEF)
        with self.assertRaisesRegex(ListError, "keep 2: line 7 of the copy holds no label outside a field"):
            one(brief_list(HEADER, CELLS, KEEP, '\n[[file.keep]]\ntext = "Review time rose"\nreason = "r"\n'), BRIEF)
        # A second passage over a label that the first one covers adds nothing, and the message says so.
        again = '\n[[file.keep]]\ntext = "Consistent with earlier"\nreason = "again"\n'
        with self.assertRaisesRegex(
            ListError, "keep 2: line 7 of the copy holds no label that an earlier keep passage does not already cover"
        ):
            one(brief_list(HEADER, CELLS, KEEP, again), BRIEF)
        # Like a passage to remove, it is found the stated number of times.
        with self.assertRaisesRegex(ListError, r"keep 1: found 2 time\(s\) in the copy, the list says 1"):
            one(brief_list(HEADER, '\n[[file.keep]]\ntext = "Cannot distinguish"\nreason = "r"\n'), BRIEF)
        twice = one(brief_list(HEADER, KEEP, '\n[[file.keep]]\ntext = "Cannot distinguish"\noccurrences = 2\nreason = "r"\n'), BRIEF)
        self.assertEqual(lines_of(twice.report["kept"]), [("Consistent", 7), ("Cannot distinguish", 14), ("Cannot distinguish", 15)])
        # A keep passage is found in the copy, so it cannot bring back a passage that was removed.
        with self.assertRaisesRegex(ListError, r"keep 1: found 0 time\(s\) in the copy"):
            one(brief_list(HEADER, CELLS, '\n[[file.keep]]\ntext = "`Weakens` / `Weak`"\nreason = "r"\n'), BRIEF)

    def test_labels_are_found_as_the_rules_write_them(self) -> None:
        text = (
            "It is `Not\n  informative` (`no-exposure`), earlier Cannot distinguish; `Consistent`\n"
            "(`neighbour, ALT-3`) / `Moderate`. Consistently so. Weakens.\n"
            "no-measurement, sample-change, `Supports`, Contradicts, cannot distinguish, not informative.\n\n"
            "A neighbour of it, in a paragraph without code.\n"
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

    def test_a_label_in_emphasis_marks_made_of_underscores_is_found(self) -> None:
        text = (
            "It reads _Weakens_, __Strong__ and _Not\ninformative_ (_no-measure_); snake_weak_case, Weak_x, x_Weak "
            "and no_exposure are other words."
        )
        # The place of the label is that of its words, without the marks.
        self.assertEqual(
            [(text[start:end], term) for start, end, term in labelling_copies.label_hits(text)],
            [("Weakens", "Weakens"), ("Strong", "Strong"), ("Not\ninformative", "Not informative"),
             ("no-measure", "no-measure")],
        )
        # So the label can be removed with its marks or without them, and is not accounted for while it is left.
        brief = "# Brief\n\nThe row is _Weakens_ / __Weak__.\n"
        self.assertEqual(lines_of(one(brief_list(), brief).unaccounted), [("Weakens", 3), ("Weak", 3)])
        for passage in ("_Weakens_ / __Weak__", "is _Weakens_ / __Weak__."):
            with self.subTest(passage=passage):
                result = one(brief_list(f"\n[[file.remove]]\ntext = '{passage}'\n"), brief)
                self.assertEqual(result.unaccounted, [])
        # Words of direction in running text are listed in such marks too.
        prose = "It _supports_ the claim, which is _not informative_ and __weakened__; the part _remains Open_."
        self.assertEqual(
            [prose[start:end] for start, end, _ in labelling_copies.prose_hits(prose)],
            ["supports", "not informative", "weakened", "remains Open"],
        )

    def test_the_reason_code_neighbour_is_found_wherever_marks_stand_on_both_sides(self) -> None:
        def count(text: str) -> int:
            return len(labelling_copies.neighbour_hits(text))

        # In running text the word is no label; in a code span it is.
        self.assertEqual(count("A named neighbour of it, and `neighbour, ALT-3`."), 1)
        self.assertEqual(count("The cell reads `ALT-3, neighbour` there."), 1)
        # A stray mark in an earlier paragraph, or in the same one, does not hide it; two marks a side do not either.
        self.assertEqual(count("A stray ` mark.\n\nIt stays `neighbour, ALT-3` as before."), 1)
        self.assertEqual(count("A stray ` mark and `neighbour, ALT-3` here."), 1)
        self.assertEqual(count("It reads ``neighbour, ALT-3`` there."), 1)
        self.assertEqual(count("One `code that goes on\nwith the neighbour` in it."), 1)
        # Neither does a stray mark in an earlier list item, table cell or heading, or one behind a backslash:
        # Markdown pairs marks inside one of these only, and this tool does not ask how they pair.
        for text in (
            "- A stray ` mark.\n- It stays `ALT-3, neighbour` as before.\n",
            "| Note | Code |\n| --- | --- |\n| a stray ` mark | x |\n| y | `ALT-3, neighbour` |\n",
            "## A ` heading\nIt stays `ALT-3, neighbour`.\n",
            "A stray \\` mark and `ALT-3, neighbour` here.\n",
        ):
            with self.subTest(text=text):
                self.assertEqual(
                    [text[start:end] for start, end, _ in labelling_copies.neighbour_hits(text)], ["neighbour"]
                )
                self.assertEqual(text[labelling_copies.neighbour_hits(text)[0][0] - 7:][:16], "ALT-3, neighbour")
                self.assertEqual(lines_of(one(brief_list(), "# Brief\n\n" + text).unaccounted)[-1][0], "neighbour")
        # The price of not asking: the everyday word between two code spans of one paragraph is listed too.
        self.assertEqual(count("The `x` code, a neighbour of it, and `y`."), 1)
        self.assertEqual(count("The `x` code.\n\nA neighbour of it.\n\nAnd `y`.\n"), 0)
        # A blank line ends the stretch in which marks are looked for. A line that holds only white space is
        # blank; a line with the mark of a block quote, or with a no-break space, is not.
        self.assertEqual(count("One ` mark, then a neighbour.\n\nA second ` mark."), 0)
        self.assertEqual(count("One ` mark, then a neighbour.\n \t\r\nA second ` mark."), 0)
        self.assertEqual(count("> One ` mark, then a neighbour.\n>\n> A second ` mark."), 1)
        self.assertEqual(count("One ` mark, then a neighbour.\n\xa0\nA second ` mark."), 1)
        # In a fenced block the word is code, with or without a blank line in the block.
        self.assertEqual(count("```\nfirst\n\nneighbour, ALT-3\n```\n\nA neighbour.\n"), 1)
        # Beside a letter, a digit or an underscore it is another word.
        self.assertEqual(count("`neighbours`, `neighbourhood`, `a_neighbour` and `neighbour2`"), 0)
        # The marks on the two sides are runs of the same length.
        self.assertEqual(count("A `` double mark, then a neighbour, then ` a single one."), 0)
        self.assertEqual(count("It reads ``a ` neighbour`` there."), 1)
        # Directly after a mark it is taken as the code also where nothing closes the mark.
        self.assertEqual(count("An open mark, `neighbour, ALT-3 and no mark after it."), 1)
        self.assertEqual(count("An open mark, ` neighbour, ALT-3 and no mark after it."), 0)
        # An HTML comment is not code.
        self.assertEqual(count("<!--\na neighbour of it\n-->\n"), 0)
        # A long line of marks is read in a time that grows with its length, not with its square. Each word in
        # it has a single mark before it and one after it, or a double mark on both sides.
        started = time.perf_counter()
        self.assertEqual(count("` neighbour `` " * 20000), 20000)
        self.assertLess(time.perf_counter() - started, 5)

    def test_a_removal_that_takes_a_mark_of_a_code_span_does_not_hide_the_code(self) -> None:
        brief = "# Brief\n\nThe cell read `Weakens` there.\n\nIt stays `neighbour, ALT-3` as before.\n"
        # The removal takes one of the two marks around "Weakens".
        result = one(brief_list("\n[[file.remove]]\ntext = 'read `Weakens'\n"), brief)
        self.assertIn(f"The cell {MARKER}` there.", result.copy)
        self.assertEqual(lines_of(result.unaccounted), [("neighbour", 5)])
        # It takes the mark that opens the code's own span: the word is still there to read.
        first = "\n[[file.remove]]\ntext = 'read `Weakens` there.'\n"
        result = one(brief_list(first, "\n[[file.remove]]\ntext = 'stays `'\n"), brief)
        self.assertIn(f"It {MARKER}neighbour, ALT-3` as before.", result.copy)
        self.assertEqual(lines_of(result.unaccounted), [("neighbour", 5)])
        # Removed with its marks, it is gone.
        result = one(brief_list(first, "\n[[file.remove]]\ntext = '`neighbour, ALT-3`'\n"), brief)
        self.assertEqual(result.unaccounted, [])

    def test_a_label_parted_by_a_line_break_in_a_quotation_is_found(self) -> None:
        text = "> The row is Cannot\n> distinguish, and its\n>   neighbour is Not\n> > informative.\n"
        self.assertEqual(
            [term for _, _, term in labelling_copies.label_hits(text)], ["Cannot distinguish", "Not informative"]
        )
        result = one(brief_list(), "# Brief\n\n" + text)
        self.assertEqual(lines_of(result.unaccounted), [("Cannot distinguish", 3), ("Not informative", 5)])
        # Words of direction in running text are listed in the same way.
        prose = "> it may\n> support the rival and is consistent\n> with it; that is not\n> informative."
        self.assertEqual(
            [term for _, _, term in labelling_copies.prose_hits(prose)], ["supports", "consistent with", "not informative"]
        )

    def test_a_code_parted_at_its_hyphen_by_a_line_break_is_found(self) -> None:
        text = "The code is no-\n  measure, and in a quotation\n> it reads null-\n> imprecise. A no-\n\nmeasure is none.\n"
        self.assertEqual(
            [(term, text[start:end]) for start, end, term in labelling_copies.label_hits(text)],
            [("no-measure", "no-\n  measure"), ("null-imprecise", "null-\n> imprecise")],
        )
        # A line may end with a carriage return and a line feed.
        self.assertEqual([term for _, _, term in labelling_copies.label_hits("It is other-\r\npart.\r\n")], ["other-part"])

    def test_every_verdict_of_the_validators_list_is_listed(self) -> None:
        def named(text: str) -> list[str]:
            return [text[start:end] for start, end, term in labelling_copies.prose_hits(text) if term == "verdict"]

        self.assertEqual(len(VERDICTS), 6)
        for verdict in VERDICTS:
            with self.subTest(verdict=verdict):
                self.assertEqual(len(named(f"The part is `{verdict}` for now.")), 1)
        # In any letter case, across a line break, and with any dash.
        self.assertEqual(
            named("provisional support; Supported within\nscope; Plausible - triangulated; Mixed/context-dependent"),
            ["provisional support", "Supported within\nscope", "Plausible - triangulated", "Mixed/context-dependent"],
        )
        # "Open" is an everyday word: it is listed in code or emphasis marks, and after "remains", "stays" or "still".
        self.assertEqual(
            named("DES-1 is `Open`; the mechanism remains **Open**, the remedy still\nOpen. An *Open* part stays Open."),
            ["Open", "remains **Open", "still\nOpen", "Open", "stays Open"],
        )
        self.assertEqual(named("Open-Source projects; Open questions remain; an open issue; `open`; it remains open."), [])
        self.assertEqual(
            named("An _Open_ part; both remain Open and stay\nOpen, and DES-2 stays `Open`."),
            ["Open", "remain Open", "stay\nOpen", "stays `Open"],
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
        # The noun is listed where it is said of a hypothesis: after "some" or "the", before "for" or "to", and in
        # "in support of".
        nouns = (
            "It lends some support to ALT-5; the support is for REV-1; it gives support to a rival and cannot support\n"
            "the card; evidence in support of it. Customer support and support staff."
        )
        self.assertEqual(
            [nouns[start:end] for start, end, _ in labelling_copies.prose_hits(nouns)],
            ["some support", "the support", "support to", "cannot support", "in support of"],
        )
        # Every form that the documentation lists.
        forms = (
            "supporting; might support, would support, could support, can support, do support, did support, "
            "will support, should support; weakened, weakening; contradicted, contradicting, contradictions, "
            "contradictory."
        )
        self.assertEqual(
            [forms[start:end] for start, end, _ in labelling_copies.prose_hits(forms)],
            ["supporting", "might support", "would support", "could support", "can support", "do support",
             "did support", "will support", "should support", "weakened", "weakening", "contradicted",
             "contradicting", "contradictions", "contradictory"],
        )
        other = "The result is not informative here, and Not\n informative there. The data cannot\ndistinguish them."
        self.assertEqual(
            [(other[start:end], term) for start, end, term in labelling_copies.prose_hits(other)],
            [("not informative", "not informative"), ("Not\n informative", "not informative"),
             ("cannot\ndistinguish", "cannot distinguish")],
        )
        # The place of a cell or a code span that begins with "Not applicable" is that of its words.
        cell = "| Remedy |   Not applicable | and `Not applicable` in code"
        self.assertEqual(
            [cell[start:end] for start, end, _ in labelling_copies.prose_hits(cell)], ["Not applicable", "Not applicable"]
        )
        # Also behind a tab and in emphasis marks; the place is still that of the words.
        marked = "|\tNot applicable | **Not applicable** (untested) | `_Not applicable_` | x"
        self.assertEqual(
            [(start, marked[start:end]) for start, end, _ in labelling_copies.prose_hits(marked)],
            [(marked.index("Not"), "Not applicable"), (marked.index("Not", 3), "Not applicable"),
             (marked.rindex("Not"), "Not applicable")],
        )
        # Each place is shown with the words around it.
        (hit,) = [item for item in result.report["prose"] if item["term"] == "weakens"]
        self.assertIn("The result supports the authors' own claim and may weaken the card's prediction.", hit["excerpt"])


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
        # A bar ends a cell unless a backslash stands directly before it, as GitHub reads a table: that is so
        # after two backslashes too, although in running text two backslashes are a backslash that escapes
        # nothing. So the first row has one cell and none under ``Direction``, and the second row has two.
        table = "| Source | Direction |\n|---|---|\n| a \\\\| Context |\n| a \\\\\\| b | Mixed |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("Mixed", "Direction")],
        )
        # The cell after such a bar stands one column further to the left than a count of all bars puts it, and
        # what it says must be accounted for.
        table = "| Card | Direction |\n| - | - |\n| x \\\\| | Context |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("Context", "Direction")],
        )
        result = one(brief_list(), "# Example brief\n\n" + table)
        self.assertEqual(lines_of(result.unaccounted), [("cell under Direction", 5)])
        # Rows with bars and no row of dashes under the first are not a table.
        rows = "| Card | Direction |\n| REV-1 | Context |\n| REV-2 | Mixed |\n"
        self.assertEqual(labelling_copies.column_cells(rows), [])
        # A row with a row of dashes under it begins a table also among the rows of another. Where a quotation
        # or a list item begins or ends there, GitHub shows a second table, and the cell stands under the
        # header of that one.
        first = ("| Card | Why |\n", "| --- | --- |\n", "| REV-1 | x |\n")
        second = ("| Why | Direction |\n", "| --- | --- |\n", "| y | Context |\n")

        def behind(lead: str, rows: tuple[str, ...]) -> str:
            return "".join(lead + row for row in rows)

        for table in (behind("", first) + behind("> ", second), behind("> ", first) + behind("", second),
                      "- An item\n\n" + behind("  ", first) + behind("", second),
                      behind("", first) + second[0] + "--- | ---\n" + second[2]):
            with self.subTest(table=table):
                self.assertEqual(
                    [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
                    [("Context", "Direction")],
                )
        table = behind("", first) + behind("> ", second)
        result = one(brief_list(), "# Example brief\n\n" + table)
        self.assertEqual(lines_of(result.unaccounted), [("cell under Direction", 8)])
        # Where the first table has not ended there, GitHub reads on in it: the row, its row of dashes and
        # the rows below them are rows of that table. The tool reads them so, and the rows below also under
        # the label columns that the row names; a column that both name has the name given last.
        table = "| Direction | Why |\n| --- | --- |\n| Context | a |\n| Card | Verdict |\n| --- | --- |\n| Mixed | Openish |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("Context", "Direction"), ("Card", "Direction"), ("---", "Direction"), ("Mixed", "Direction"),
             ("Openish", "Verdict")],
        )
        table = "| Direction | B |\n| - | - |\n| a | b |\n| Card | Strength |\n--- | ---\n| Mixed | weak |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("a", "Direction"), ("Card", "Direction"), ("Mixed", "Direction"), ("weak", "Strength")],
        )
        table = "| Direction |\n| - |\n| a |\n> | Reason |\n> | - |\n> | b |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("a", "Direction"), ("Reason", "Direction"), ("-", "Direction"), ("b", "Reason")],
        )
        # A blank line ends the rows of a table, also one that is blank in its quotation. A line without a bar
        # at its beginning does not: for GitHub it is a row of the table too, and the rows go on under it. What
        # stands in that line is not read (a limit that the documentation states).
        for between, cells in (
            ("Some text\n", ["Context", "Mixed"]), ("c | Supports\n", ["Context", "Mixed"]), ("\n", ["Context"]),
            (" \t\n", ["Context"]), ("\xa0\n", ["Context", "Mixed"]),
        ):
            with self.subTest(between=between):
                table = "| Card | Direction |\n| - | - |\n| a | Context |\n" + between + "| b | Mixed |\n"
                self.assertEqual(
                    [table[start:end] for start, end, column in labelling_copies.column_cells(table)], cells
                )
        for between, cells in ((">\n", ["Context"]), ("> \n", ["Context"]), ("> Some text\n", ["Context", "Mixed"])):
            with self.subTest(between=between):
                table = "> | Card | Direction |\n> | - | - |\n> | a | Context |\n" + between + "> | b | Mixed |\n"
                self.assertEqual(
                    [table[start:end] for start, end, column in labelling_copies.column_cells(table)], cells
                )
        # A cell of white space only is empty. White space is what GitHub's reading of a table takes from the
        # ends of a cell: a vertical tab and a form feed too, and not a no-break space.
        table = (
            "| Card | Direction |\n| --- | --- |\n| a |   |\n| b | \t |\n| c | \x0b |\n| d | \x0c |\n| e | \xa0 |\n"
            "| f | \x0bMixed\x0c |\n"
        )
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("\xa0", "Direction"), ("Mixed", "Direction")],
        )
        # Such white space after the last bar of a row is no further cell.
        self.assertEqual(len(labelling_copies._cells("| f | Mixed |\x0b\x0c \t\n")), 2)
        self.assertEqual(len(labelling_copies._cells("| f | Mixed |\xa0\n")), 3)
        # A table in a block quote is read behind its marks, and one whose lines end with a carriage return and a
        # line feed is read without them.
        for table in ("> | Card | Direction |\n> | --- | --- |\n> | REV-1 | Context |\n",
                      "| Card | Direction |\r\n| --- | --- |\r\n| REV-1 | Context |\r\n"):
            with self.subTest(table=table):
                self.assertEqual(
                    [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
                    [("Context", "Direction")],
                )
        # The row of dashes may have colons, and spaces around its bars; a line of other characters is none.
        for dashes, found in (("|:--|--:|", 1), ("| :-: | - |", 1), ("|---|---", 1), ("| --- | -- - |", 0),
                              ("| --- | === |", 0), ("| --- |  | --- |", 0)):
            with self.subTest(dashes=dashes):
                table = f"| Card | Direction |\n{dashes}\n| REV-1 | Context |\n"
                self.assertEqual(len(labelling_copies.column_cells(table)), found)
        # A column with another heading is not read in this way ("Reading" in the first brief of these tests).
        self.assertEqual(labelling_copies.column_cells(BRIEF), [])
        self.assertEqual(
            labelling_copies.LABEL_COLUMNS, ("Direction", "Reason", "Strength", "Verdict", "Certainty", "Judgment")
        )
        # A heading is read by its first word, behind any marks.
        for heading, column in (("Judgment", "Judgment"), ("Direction (this card)", "Direction"),
                                ("[Direction](#cards)", "Direction"), ("*strength* if used", "Strength")):
            with self.subTest(heading=heading):
                table = f"| Card | {heading} |\n| --- | --- |\n| REV-1 | Context |\n"
                self.assertEqual(
                    [(table[start:end], name) for start, end, name in labelling_copies.column_cells(table)],
                    [("Context", column)],
                )
        for heading in ("Directional accuracy", "Reasoning", "Card direction", "Why", ""):
            with self.subTest(heading=heading):
                table = f"| Card | {heading} |\n| --- | --- |\n| REV-1 | Context |\n"
                self.assertEqual(labelling_copies.column_cells(table), [])

    def test_a_long_run_of_white_space_is_read_in_a_time_that_grows_with_its_length(self) -> None:
        # Under a row with bars, a line of a hundred thousand spaces is tried as the row of dashes of a table.
        started = time.perf_counter()
        for line in ("|" + " " * 100000 + "x", "| --- |" + " " * 100000 + "x", " " * 100000 + "x"):
            self.assertEqual(labelling_copies.column_cells(f"| Card | Direction |\n{line}\n| REV-1 | Context |\n"), [])
        # And a heading with as many spaces before its last word is read whole.
        text = "# A" + " " * 100000 + "B #\n"
        self.assertEqual(labelling_copies.headings(text), [(0, 1, "A" + " " * 100000 + "B")])
        self.assertLess(time.perf_counter() - started, 5)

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
        # A long removal is shown by its first and last sixty characters, between the sixty before and after it.
        flat = " ".join(CARDS[start:after].split())
        self.assertEqual(
            result.report["removed"],
            [{"section": "Hypothesis cards this source bears on (AC-2)", "source_line": 7, "source_end_line": 21,
              "characters": after - start, "heading": "## Directly observed findings",
              "text": flat[:60] + " […] " + flat[-60:],
              "before": " ".join(CARDS[start - 60:start].split()),
              "after": " ".join(CARDS[after:after + 60].split())}],
        )
        self.assertTrue(result.report["removed"][0]["text"].startswith("## Hypothesis cards this source bears on (AC-2) | Card |"))
        self.assertTrue(result.report["removed"][0]["text"].endswith("### Later note The row stays as it is."))
        self.assertTrue(result.report["removed"][0]["before"].endswith("Closure time rose by 42% (Table 3)."))
        self.assertTrue(result.report["removed"][0]["after"].startswith("## Source strength - Design:"))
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
            # Tildes open a block whatever follows them, and backticks close no block of tildes.
            ("~~~ `py`\n# no\n```\n# no\n~~~\n## G\n", ["G"]),
            # An HTML comment that begins a line hides the lines to the one that closes it.
            ("<!--\n## old\n-->\n## H\n", ["H"]),
            ("<!-- on one line -->\n## I\n", ["I"]),
            ("<!--\na note\n## old\n-->\n## O\n", ["O"]),
            ("  <!-- begun\n## old\nended --> text\n## J\n", ["J"]),
            # A comment that begins inside a line of text is no block, and neither is one inside a fenced block.
            ("text <!--\n## K\n-->\n", ["K"]),
            ("```\n<!--\n```\n## L\n", ["L"]),
            # A fence may open on the line of a list mark; it is closed by a line without one.
            ("- ```\n  # no\n  ```\n\n## M\n", ["M"]),
            ("1. ~~~\n   # no\n   - ~~~\n   # no\n   ~~~\n## N\n", ["N"]),
            # A comment may begin behind the mark of a block quote; a line in it is no heading, also where it
            # has not that mark (a limit the documentation names: Markdown ends the comment with the quotation).
            ("> <!--\n## old\n> -->\n## P\n", ["P"]),
            # A fence is closed only by a line with nothing but spaces or tabs after its marks.
            ("```\n# no\n```\xa0\n# no\n```  \n## Q\n", ["Q"]),
        ):
            with self.subTest(block=block):
                self.assertEqual([name for _, _, name in labelling_copies.headings(block)], names)

    def test_a_heading_may_be_empty_or_closed_by_a_run_of_marks(self) -> None:
        text = "# A\n\n##\n\n## B ##\n### C #\n## D#\n####### seven\n#E\n## F \\#\n"
        self.assertEqual(
            labelling_copies.headings(text),
            [(0, 1, "A"), (2, 2, ""), (4, 2, "B"), (5, 3, "C"), (6, 2, "D#"), (9, 2, "F \\#")],
        )
        # A heading without text ends the section before it, and a closed heading is named by its text.
        brief = "# Brief\n\n## Cards ##\n\nIt reads Weakens.\n\n##\n\nText.\n"
        result = one(cards_list(sections='remove_sections = ["Cards"]\n'), brief)
        self.assertEqual(result.copy, f"# Brief\n\n{MARKER}\n\n##\n\nText.\n")

    def test_a_heading_that_is_underlined_indented_or_quoted_is_not_read(self) -> None:
        # A limit the documentation names: such a heading does not end a named section, which then runs further.
        text = "# A\n\nB\n===\n\nC\n---\n\n  ## D\n\n> ## E\n\n## F\n"
        self.assertEqual(labelling_copies.headings(text), [(0, 1, "A"), (12, 2, "F")])
        brief = (
            "# Brief\n\n## Cards\n\nIt reads Weakens.\n\n> ## Quoted\n\nMore\n----\n\n  ## Indented\n\n"
            "It reads Supports.\n\n## Findings\n\nText.\n"
        )
        result = one(cards_list(sections='remove_sections = ["Cards"]\n'), brief)
        self.assertEqual(result.copy, f"# Brief\n\n{MARKER}\n\n## Findings\n\nText.\n")
        removal = result.report["removed"][0]
        self.assertEqual((removal["source_line"], removal["source_end_line"]), (3, 14))

    def test_a_section_runs_past_fenced_lines_and_comments(self) -> None:
        for inner in ("~~~ `py`\n# comment\n~~~", "<!--\n## an old heading\n-->"):
            with self.subTest(inner=inner):
                brief = (
                    f"# Brief\n\n## Cards\n\n{inner}\n\nREV-1 is expected to gain ground.\n\n## Findings\n\nText.\n"
                )
                result = one(cards_list(sections='remove_sections = ["Cards"]\n'), brief)
                self.assertEqual(result.copy, f"# Brief\n\n{MARKER}\n\n## Findings\n\nText.\n")

    def test_only_a_line_feed_ends_a_line(self) -> None:
        # A form feed or a line separator inside a line begins no new line, so no heading either.
        text = "# A\n\ntext\x0c## not a heading\u2028## nor this\n\n## B\r\n\r\nend\n"
        self.assertEqual(labelling_copies.headings(text), [(0, 1, "A"), (4, 2, "B")])
        result = one(cards_list(sections='remove_sections = ["B"]\n'), text)
        self.assertEqual(result.report["removed"][0]["source_line"], 5)
        self.assertTrue(result.copy.endswith(f"nor this\n\n{MARKER}\n"))

    def test_the_name_of_a_section_is_taken_without_the_space_around_it(self) -> None:
        plain = one(cards_list(sections='remove_sections = ["Later note"]\n'), CARDS)
        spaced = one(cards_list(sections='remove_sections = ["  Later note "]\n'), CARDS)
        self.assertEqual(spaced.copy, plain.copy)
        self.assertEqual(spaced.report["removed"][0]["section"], "Later note")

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
            [(item.get("passage"), item.get("section")) for item in result.report["removed"]],
            [(1, None), (None, "Post hoc changes")],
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

    @staticmethod
    def field_text(record: str, name: str) -> str:
        (region,) = [item for item in labelling_copies.field_regions(record) if item.name == name]
        return record[region.start:region.end]

    def refused(self, record: str, text: str, name: str) -> None:
        with self.assertRaisesRegex(ListError, rf"\({re.escape(name)}\); the fields are not removed"):
            one(record_list(f"\n[[file.remove]]\ntext = \'\'\'{text}\'\'\'\n", self.SIBLING, self.POST_HOC), record)

    PREDICTION = "- Prediction: direction and meaningful size: the volume rises.\n"
    FALSIFIER = "- Falsifier: stable or lower volume weakens it.\n"
    COMPARATOR = "- Comparator: the same handoff before.\n"

    def test_what_is_indented_under_a_field_item_belongs_to_it(self) -> None:
        # A table under the item, after a blank line.
        table = RECORD.replace(
            self.PREDICTION,
            "- Prediction: per part:\n\n  | Part | Size |\n  | --- | --- |\n  | premise | the volume rises by a fifth |\n",
        )
        self.assertTrue(self.field_text(table, "Prediction").endswith("  | premise | the volume rises by a fifth |\n"))
        self.refused(table, "the volume rises by a fifth", "Prediction")
        # A fenced block under the item, with a line in it that begins with a hash mark.
        fenced = RECORD.replace(
            self.FALSIFIER, "- Falsifier: as computed:\n  ```\n  # comment line\n  ratio stays flat\n  ```\n"
        )
        self.assertTrue(self.field_text(fenced, "Falsifier").endswith("  ratio stays flat\n  ```\n"))
        self.refused(fenced, "ratio stays flat", "Falsifier")
        # A heading that is indented under the item, after a blank line and without one.
        for gap in ("", "\n"):
            headed = RECORD.replace(self.FALSIFIER, f"- Falsifier: in two parts.\n{gap}  ## First part\n  stable volume\n")
            self.assertTrue(self.field_text(headed, "Falsifier").endswith("  stable volume\n"))
        # Without the indentation a fenced block or a comment is a block of its own: it ends the field, and a
        # label in it is checked.
        for block, line in (("```\nthe row reads Weakens\n```\n", 16), ("<!-- the row reads Weakens -->\n", 15)):
            with self.subTest(block=block):
                loose = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed.\n" + block)
                self.assertEqual(self.field_text(loose, "Falsifier"), "- Falsifier: as computed.\n")
                result = one(record_list(self.SIBLING, self.POST_HOC), loose)
                self.assertEqual(lines_of(result.unaccounted), [("Weakens", line)])
        # A heading without the indentation ends the field too, with text or without.
        for heading in ("## Next part\n\n", "##\n\n"):
            headed = RECORD.replace(self.COMPARATOR, self.COMPARATOR + heading)
            self.assertEqual(self.field_text(headed, "Comparator"), self.COMPARATOR)
        # A blank line ends the item unless what follows it is indented under the item. A line of white space
        # only is a blank line, also where it holds a tab.
        for after, lines in (("\n  More, under the item.\n", 3), ("\n More, by one space.\n", 1), ("\nMore.\n\n", 1),
                             ("\t\n  More, under the item.\n", 3), ("  \t \n", 1)):
            with self.subTest(after=after):
                record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed.\n" + after)
                self.assertEqual(self.field_text(record, "Falsifier").count("\n"), lines)
        # Under an item that is itself indented, what is indented under its text belongs to it.
        item = "  - Comparator: the same handoff before.\n"
        record = RECORD.replace(self.COMPARATOR, f"\nA note.\n\n{item}    - a nested note\n\n")
        self.assertEqual(self.field_text(record, "Comparator"), item + "    - a nested note\n")

    def test_a_block_that_begins_under_a_field_item_and_leaves_it_stops_the_run(self) -> None:
        # A fenced block or a comment that begins under the item is part of the field. Where a line of it is not
        # indented under the item, Markdown ends the item, and the block with it, at that line, while this tool
        # would read the lines after it as lines of the block: it stops.
        why = ("lies in a fenced code block or an HTML comment that begins under the field, and is not indented "
               "under it; this tool cannot tell whether it continues the field")
        for under, line in (
            ("  ```\nratio at the margin\n  ```\n", 16),
            ("  ```\n  ratio\n\nratio at the margin\n  ```\n", 18),
            ("  <!-- a note\nthat goes on -->\n", 16),
        ):
            with self.subTest(under=under):
                record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n" + under)
                with self.assertRaisesRegex(
                    ListError, f"the record: line {line}, after the bulleted field 'Falsifier', {re.escape(why)}$"
                ):
                    labelling_copies.field_regions(record)
        # The same where the block is still open at the blank line that ends the item: at the end of the record,
        # and where a blank line without the mark of the field's quotation ends that quotation.
        with self.assertRaisesRegex(ListError, f"line 29, after the bulleted field 'Sibling measures', {re.escape(why)}$"):
            labelling_copies.field_regions(RECORD + "- Sibling measures: none:\n  ```\n  code\n\n")
        quoted = "> - Falsifier: as computed:\n>   ```\n>   ratio\n\nA line after the quotation.\n"
        with self.assertRaisesRegex(ListError, f"line 17, after the bulleted field 'Falsifier', {re.escape(why)}$"):
            labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, quoted))

    def test_a_field_item_ends_at_what_plainly_ends_it_and_the_run_stops_elsewhere(self) -> None:
        listed = record_list(self.SIBLING, self.POST_HOC)
        row = "The row of P-2026-01 reads `Weakens` / `Strong`.\n"
        # The next item ends it, behind any bullet mark and also where it is indented by one space, where
        # Markdown begins a new item; so do a list mark without text, a rule and a quotation that opens.
        for after, line in (("* Note: ", 15), ("+ Note: ", 15), (" - Note: ", 15), ("-\n  ", 16), ("---\n", 16),
                            ("***\n", 16), ("___\n", 16), ("- - -\n", 16), ("> ", 15)):
            with self.subTest(after=after):
                record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed.\n" + after + row)
                self.assertEqual(self.field_text(record, "Falsifier"), "- Falsifier: as computed.\n")
                self.assertEqual(lines_of(one(listed, record).unaccounted), [("Weakens", line), ("Strong", line)])
        # A line that is not indented under the item and plainly begins no block may be a wrapped line of the
        # item or the beginning of a paragraph after it. Markdown decides by the block before the line; this tool
        # does not guess, whatever stands under the item.
        for under in ("", "  ```\n  ratio\n  ```\n", "\n  | a | b |\n  | - | - |\n", "  <!-- note -->\n", "  ## Part\n",
                      "  more text of the field\n"):
            with self.subTest(under=under):
                record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n" + under + row)
                with self.assertRaisesRegex(
                    ListError,
                    r"the record: line 1[5-8] stands directly after the bulleted field 'Falsifier' and is not "
                    r"indented under it; this tool cannot tell whether it continues the field \(put a blank line "
                    r"before it, or, where it belongs to the field, indent it under the field\)$",
                ):
                    labelling_copies.field_regions(record)
        # Indented under the item, the same line is part of the field; after a blank line it is not.
        record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n  " + row)
        self.assertEqual(self.field_text(record, "Falsifier"), "- Falsifier: as computed:\n  " + row)
        record = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n\n" + row + "\n")
        self.assertEqual(lines_of(one(listed, record).unaccounted), [("Weakens", 16), ("Strong", 16)])
        # The same for a row with bars, two hyphens, a line of equal signs and a link definition.
        for line in ("| a | b |\n", "--\n", "===\n", "[note]: /address\n", "a number of more than nine digits:\n",
                     "1234567890. no list number\n"):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ListError, "is not indented under it; this tool cannot tell"):
                    labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n" + line))
        # A tab, or more than four spaces after the list mark, leaves the width of the item unknown.
        for item, why in (("-\tFalsifier: x.\n", "a tab stands before the name"),
                          ("-     Falsifier: x.\n", "more than four spaces after its list mark"),
                          ("- Falsifier: x.\n\tunder a tab\n", "is indented with a tab")):
            with self.subTest(item=item):
                with self.assertRaisesRegex(ListError, why):
                    labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, item))

    def test_a_field_paragraph_ends_as_markdown_ends_a_paragraph(self) -> None:
        listed = record_list(self.SIBLING, self.POST_HOC)
        plain = "Falsifier: as computed.\n"
        # It ends at a blank line, whatever follows it, at a list item, a heading, a rule, a quotation, a fenced
        # block and a comment, each also where it is indented by up to three spaces.
        for after in ("\n  More that is indented.\n\n", "- An item.\n\n", "  - An indented item.\n\n", "1. An item.\n\n",
                      "## A heading\n\n", "   ## A heading\n\n", "***\n\n", "  ---\n\n", "> A quotation.\n\n",
                      "  > A quotation.\n\n", "```\ncode\n```\n\n", "<!-- a note -->\n\n"):
            with self.subTest(after=after):
                record = RECORD.replace(self.FALSIFIER, "\n" + plain + after)
                self.assertEqual(self.field_text(record, "Falsifier"), plain)
        # A line of hyphens or of equal signs under it makes a heading of it, which ends there as well. One
        # hyphen does so too.
        for under in ("---\n", "--\n", "-\n", "===\n", "=\n"):
            with self.subTest(under=under):
                record = RECORD.replace(self.FALSIFIER, "\n" + plain + under + "The row reads `Weakens`.\n\n")
                self.assertEqual(self.field_text(record, "Falsifier"), plain)
                self.assertEqual(lines_of(one(listed, record).unaccounted), [("Weakens", 17)])
        # A line of text is a wrapped line of it, and so is a line that begins like a list number other than 1,
        # with text or without, a link definition, and any line that is indented by four or more characters:
        # Markdown reads a hash mark, a bar or a list mark there as text.
        for line in ("that goes on.\n", "12. The size is a fifth.\n", "2026 was the year.\n", "[note]: /address\n",
                     "    # 236 for the size of a fifth.\n", "    | x | absolute value.\n", "    - not an item.\n",
                     "      > not a quotation.\n", "12.\n"):
            with self.subTest(line=line):
                record = RECORD.replace(self.FALSIFIER, "\n" + plain + line + "\n")
                self.assertEqual(self.field_text(record, "Falsifier"), plain + line)
                self.refused(record, " ".join(line.split()[-2:]), "Falsifier")
        # A fence behind a list number other than 1 opens no block in the middle of a paragraph, and neither
        # does one behind a list mark that is indented by four or more: Markdown reads a wrapped line, and the
        # lines after it as wrapped lines too. This tool would read those as lines of a fenced block, so it stops
        # at the first of them. It does not end the field before the fence, which would leave the rest of the
        # paragraph to a list.
        for fence in ("2. ``` by a fifth\n", "2. ~~~ by a fifth\n", "3) ~~~ by a fifth\n", "   2. ``` by a fifth\n",
                      "    - ``` by a fifth\n"):
            for rest in ("and more of the size\n\n", "\n"):
                with self.subTest(fence=fence, rest=rest):
                    with self.assertRaisesRegex(
                        ListError,
                        "the record: line 17, after the field 'Falsifier', follows a wrapped line of the field with "
                        "a fence behind a list mark, which this tool would read as the beginning of a fenced code "
                        "block; this tool cannot tell whether it continues the field$",
                    ):
                        labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, "\n" + plain + fence + rest))
        # In a quotation too. At the end of the record such a line is the last line of the field.
        with self.assertRaisesRegex(ListError, "line 17, after the field 'Falsifier', follows a wrapped line"):
            labelling_copies.field_regions(
                RECORD.replace(self.FALSIFIER, "\n> " + plain + "> 2. ``` by a fifth\n> and more of the size\n\n")
            )
        last = "Comparator: the same handoff before.\n2. ``` by a fifth\n"
        self.assertEqual(self.field_text(self.after_heading(last), "Comparator"), last)
        # Behind a bullet or the number 1 the fence stands in a list item that begins there, which ends the
        # paragraph as any such item does. (A field name further down would stop the run, as after every fence
        # behind a list mark, so these stand at the end of the record.)
        for item in ("- ``` text\n", "1. ~~~\n"):
            with self.subTest(item=item):
                record = self.after_heading("Comparator: the same handoff before.\n" + item)
                self.assertEqual(self.field_text(record, "Comparator"), "Comparator: the same handoff before.\n")
        # A table that begins under it ends it: a row with bars and under it a row of dashes with as many cells.
        table = "| a | b |\n| - | - |\n| the row | `Weakens` |\n\n"
        record = RECORD.replace(self.FALSIFIER, "\n" + plain + table)
        self.assertEqual(self.field_text(record, "Falsifier"), plain)
        self.assertEqual(lines_of(one(listed, record).unaccounted), [("Weakens", 18)])
        # A row with bars that begins no table, a line that begins like a list number written with zeros, a
        # list mark without text other than a hyphen, and two hyphens, equal signs or a table that are indented
        # otherwise than the paragraph may be a wrapped line or not, by what holds the paragraph: the run stops.
        # It stops too at a row of dashes with a bar or a colon, which makes a table of the paragraph in some
        # readings; at a line of HTML, which ends a paragraph or not by its tag; at a footnote, which GitHub
        # reads as a block of its own; and at a fenced block or a comment that is indented by four or more
        # characters, which Markdown reads as text of the paragraph and this tool as a block.
        for line in ("| a | b |\n", "| a | b |\n| - |\n", "01. A list in some readings.\n", "*\n", "+\n", "1.\n",
                     "  --\n", "  ===\n", "  | a | b |\n  | - | - |\n", "\tA tab.\n",
                     "- | -\n", ":-- | --:\n", ":--\n", "<div>\n", "</div>\n", "<?php\n", "<!DOCTYPE html>\n",
                     "[^1]: A footnote.\n", "    <!-- a note -->\n", "    ```\n    code\n    ```\n"):
            with self.subTest(line=line):
                with self.assertRaisesRegex(
                    ListError, r"line 16\b.*; this tool cannot tell whether it continues the field$"
                ):
                    labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, "\n" + plain + line + "\n"))
        # A paragraph that is itself indented may stand in a list item, where a line that is indented by less
        # than four characters more begins a block of that item, and a line to the left of it stands outside
        # the item: the run stops. Indented by four more, a line is a wrapped line wherever the paragraph stands.
        indented = "  Comparator: the same handoff before.\n"
        deep = "      # 236 for the size of a fifth.\n"
        self.assertEqual(self.field_text(self.after_heading(indented + deep), "Comparator"), indented + deep)
        for line in ("    # 236 for the size of a fifth.\n", "12. The size is a fifth.\n"):
            with self.subTest(line=line):
                with self.assertRaisesRegex(
                    ListError, r"line 29\b.*; this tool cannot tell whether it continues the field$"
                ):
                    labelling_copies.field_regions(self.after_heading(indented + line))

    def test_a_quotation_under_or_around_a_field_is_followed(self) -> None:
        listed = record_list(self.SIBLING, self.POST_HOC)
        # A quotation that is indented under the item belongs to the field, directly under it and after a blank line.
        for gap in ("", "\n"):
            with self.subTest(gap=gap):
                nested = RECORD.replace(
                    self.FALSIFIER, f"- Falsifier: in the authors' words:\n{gap}  > stable volume is a null\n"
                )
                self.assertTrue(self.field_text(nested, "Falsifier").endswith("  > stable volume is a null\n"))
                self.refused(nested, "stable volume is a null", "Falsifier")
        # A quotation that opens at the item's own depth is a block of its own: it ends the field, and a label in
        # it is checked. The same after a field that is a paragraph.
        loose = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed.\n> The row reads Weakens.\n")
        self.assertEqual(self.field_text(loose, "Falsifier"), "- Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, loose).unaccounted), [("Weakens", 15)])
        plain = RECORD.replace(self.FALSIFIER, "\nFalsifier: as computed.\n  > The row reads Weakens.\n\n")
        self.assertEqual(self.field_text(plain, "Falsifier"), "Falsifier: as computed.\n")
        # A record that stands in a quotation: the fields are read behind its marks, with what is indented under
        # them.
        quoted = "".join("> " + line if line.strip() else ">\n" for line in RECORD.splitlines(keepends=True))
        self.assertEqual([region.name for region in labelling_copies.field_regions(quoted)], list(CORE_FIELDS))
        self.assertTrue(
            self.field_text(quoted, "Outcome, unit and horizon").endswith(">   A second paragraph of the same field.\n")
        )
        self.assertEqual(self.field_text(quoted, "Registered sources already known").count("\n"), 1)
        falsifier = "> " + self.FALSIFIER
        # In the quotation a blank line with its mark does not end the item where what follows is indented under it.
        closed = quoted.replace(falsifier, "> - Falsifier: as computed.\n>\n>   Stable volume, `Weakens`.\n")
        result = one(listed, closed)
        self.assertEqual(result.unaccounted, [])
        self.assertIn({"term": "Weakens", "copy_line": 16, "field": "Falsifier"}, result.report["in_fields"])
        # A blank line without the mark ends the quotation, and the field with it.
        ended = quoted.replace(falsifier, "> - Falsifier: as computed.\n\n  The row reads Weakens.\n\n")
        self.assertEqual(self.field_text(ended, "Falsifier"), "> - Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, ended).unaccounted), [("Weakens", 16)])
        # The same where the quotation is taken up again after that blank line, or where what follows a blank
        # line of the quotation has not its mark.
        for text in ("> - Falsifier: as computed.\n\n>   The row reads Weakens.\n\n",
                     "> - Falsifier: as computed.\n>\n  The row reads Weakens.\n\n"):
            with self.subTest(text=text):
                again = quoted.replace(falsifier, text)
                self.assertEqual(self.field_text(again, "Falsifier"), "> - Falsifier: as computed.\n")
                self.assertEqual(lines_of(one(listed, again).unaccounted), [("Weakens", 16)])
        # A blank line without the mark ends the quotation also after a blank line that has it.
        twice = quoted.replace(falsifier, "> - Falsifier: as computed.\n>\n\n>   The row reads Weakens.\n\n")
        self.assertEqual(self.field_text(twice, "Falsifier"), "> - Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, twice).unaccounted), [("Weakens", 17)])
        # A blank line of the quotation that has a further mark opens a quotation of its own, which ends the item.
        deeper = quoted.replace(falsifier, "> - Falsifier: as computed.\n> >\n>   Stable volume, `Weakens`.\n")
        self.assertEqual(self.field_text(deeper, "Falsifier"), "> - Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, deeper).unaccounted), [("Weakens", 16)])
        # A list item without the mark of the quotation is not part of the field. A line of text without it may
        # be a wrapped line of the field, and the run stops, as it does for such a line outside a quotation.
        outside = quoted.replace(falsifier, "> - Falsifier: as computed.\n  - The row reads `Weakens`.\n")
        self.assertEqual(self.field_text(outside, "Falsifier"), "> - Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, outside).unaccounted), [("Weakens", 15)])
        lazy = quoted.replace(falsifier, "> - Falsifier: stable or lower\nvolume, which reads `Weakens`.\n")
        with self.assertRaisesRegex(ListError, "line 15 stands directly after the bulleted field 'Falsifier'"):
            labelling_copies.field_regions(lazy)
        # After a field that is a paragraph in the quotation, such a line is a wrapped line, as Markdown reads it.
        lazy = quoted.replace(falsifier, ">\n> Falsifier: stable or lower\nvolume, which reads `Weakens`.\n>\n")
        self.assertEqual(
            self.field_text(lazy, "Falsifier"), "> Falsifier: stable or lower\nvolume, which reads `Weakens`.\n"
        )
        # Other lines without the mark stop the run: one that begins like a list number, where Markdown begins
        # a list; two hyphens or equal signs, which make no heading of the paragraph without the mark; and a
        # line that is indented by four or more characters and begins like a heading. Markdown reads the last
        # three as text here; without the mark this tool takes only plain text as a wrapped line.
        paragraph = "line 16 stands directly after the field 'Falsifier', which is a paragraph"
        for line, why in (("12. The size is a fifth.\n", "line 16 begins like a list number directly after the field 'Falsifier'"),
                          ("--\n", paragraph), ("===\n", paragraph), ("    # 236 for the size.\n", paragraph)):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ListError, why):
                    labelling_copies.field_regions(
                        quoted.replace(falsifier, ">\n> Falsifier: stable or lower\n" + line + ">\n")
                    )
        # A numbered line without the mark begins a list of its own with the number 1; with another number the
        # run stops.
        numbered = "> 7. Falsifier: stable or lower volume over month\n"
        one_more = quoted.replace(falsifier, numbered + "1. The size is a fifth.\n")
        self.assertEqual(self.field_text(one_more, "Falsifier"), numbered)
        with self.assertRaisesRegex(ListError, "line 15 begins like a list number directly after the field 'Falsifier'"):
            labelling_copies.field_regions(quoted.replace(falsifier, numbered + "12. The size is a fifth.\n"))
        # A mark of the quotation in another place than the field's line has it, and a mark behind a tab, stop
        # the run: such a line may stand in a quotation of its own.
        for line, why in ((" > a mark after one space\n", "has a mark of a block quote in another place"),
                          ("  > a mark after two spaces\n", "has a mark of a block quote in another place"),
                          (">\t  under a tab\n", "is indented with a tab")):
            with self.subTest(line=line):
                with self.assertRaisesRegex(ListError, why):
                    labelling_copies.field_regions(quoted.replace(falsifier, "> - Falsifier: as computed.\n" + line))
        # A further mark behind the field's own marks is a quotation under the item where it is indented under it.
        under = quoted.replace(falsifier, "> - Falsifier: as computed.\n>    > quoted under the item\n")
        self.assertTrue(self.field_text(under, "Falsifier").endswith(">    > quoted under the item\n"))
        # Between two marks of a quotation, no space and one space are the same place.
        double = "> > - Falsifier: as computed.\n>>   more of the field\n"
        self.assertEqual(self.field_text(RECORD.replace(self.FALSIFIER, double + "\n"), "Falsifier"), double)
        # Any other distance is another place: three spaces between the marks of the field's line and one
        # between those of the line after it.
        wide = ">   > - Falsifier: as computed.\n> >   more of the field\n"
        with self.assertRaisesRegex(ListError, "line 15, after the bulleted field 'Falsifier', has a mark of a block"):
            labelling_copies.field_regions(RECORD.replace(self.FALSIFIER, wide + "\n"))

    def test_a_line_that_begins_like_a_list_number_continues_a_paragraph_only(self) -> None:
        # After a field that is a paragraph such a line is a wrapped line, as Markdown reads it.
        paragraph = RECORD.replace(
            self.PREDICTION, "\nPrediction: the volume rises over month\n12. The size is a fifth.\n\n"
        )
        self.assertTrue(self.field_text(paragraph, "Prediction").endswith("12. The size is a fifth.\n"))
        self.refused(paragraph, "The size is a fifth.", "Prediction")
        # After a bulleted field Markdown begins a new list there, but the line may be meant as a wrapped one:
        # the run stops. The same where the field is nested in a numbered list that goes on under it.
        wrapped = RECORD.replace(self.PREDICTION, "- Prediction: the volume rises over month\n12. The size is a fifth.\n")
        outer = RECORD + (
            "\n## Other\n\n1. Part one\n   - Falsifier: stable volume.\n2. The row of P-2026-01 was `Weakens` / `Strong`.\n"
        )
        later = RECORD.replace(self.FALSIFIER, "- Falsifier: as computed:\n2. The row of P-2026-01 reads `Weakens` / `Strong`.\n")
        bare = RECORD.replace(self.PREDICTION, "- Prediction: the volume rises over month\n12.\n")
        # The same where a fence stands behind the number: the line is read by its number, not as a block.
        fenced = RECORD.replace(self.PREDICTION, "- Prediction: the volume rises over month\n2. ~~~\n")
        for record, line, name in ((wrapped, 14, "Prediction"), (bare, 14, "Prediction"), (outer, 31, "Falsifier"),
                                   (later, 15, "Falsifier"), (fenced, 14, "Prediction")):
            with self.subTest(line=line):
                with self.assertRaisesRegex(
                    ListError,
                    f"the record: line {line} begins like a list number directly after the bulleted field '{name}'; "
                    "this tool cannot tell whether it continues the field",
                ):
                    labelling_copies.field_regions(record)
        # The number 1 begins a list of its own after either kind of field, and any number is the next item
        # after a numbered field.
        for text in ("- Prediction: the volume rises.\n1. A list of its own, `Weakens`.\n",
                     "- Prediction: the volume rises.\n01) A list of its own, `Weakens`.\n",
                     "- Prediction: the volume rises.\n1.\n",
                     "\nPrediction: the volume rises.\n1) A list of its own, `Weakens`.\n\n",
                     "6. Prediction: the volume rises.\n12. The next item, `Weakens`.\n",
                     "6. Prediction: the volume rises.\n7.\n"):
            with self.subTest(text=text):
                record = RECORD.replace(self.PREDICTION, text)
                self.assertEqual(self.field_text(record, "Prediction"), text.lstrip("\n").splitlines(keepends=True)[0])
        # A fence behind the number changes none of this. (These stand at the end of the record: a field name
        # after a fence behind a list mark would stop the run.)
        for text in ("- Comparator: the same handoff before.\n1. ~~~\n", "6. Comparator: the same handoff before.\n7. ~~~\n",
                     "- Comparator: the same handoff before.\n- ~~~\n"):
            with self.subTest(text=text):
                found = self.field_text(self.after_heading(text), "Comparator")
                self.assertEqual(found, text.splitlines(keepends=True)[0])
        # A number of thousands of digits is no list number: after a paragraph it is a wrapped line, and after a
        # bulleted field the run stops as for any line of text.
        long = "1" * 5000 + ". The size is a fifth.\n"
        record = RECORD.replace(self.PREDICTION, "\nPrediction: the volume rises.\n" + long + "\n")
        self.assertEqual(self.field_text(record, "Prediction"), "Prediction: the volume rises.\n" + long)
        with self.assertRaisesRegex(ListError, "line 14 stands directly after the bulleted field 'Prediction'"):
            labelling_copies.field_regions(RECORD.replace(self.PREDICTION, "- Prediction: the volume rises.\n" + long))
        # A field behind a number of more than nine digits is a paragraph and no list item: a line under it
        # that is indented by less than that number is wide is a wrapped line of it.
        ten = "1234567890. Prediction: the volume rises\n  over a month.\n"
        self.assertEqual(self.field_text(RECORD.replace(self.PREDICTION, "\n" + ten + "\n"), "Prediction"), ten)
        # A numbered line that begins a field ends the field before it, and is a field itself.
        both = RECORD.replace(self.PREDICTION + "- Falsifier:", "- Prediction: the volume rises.\n7. Falsifier:")
        self.assertEqual(self.field_text(both, "Prediction"), "- Prediction: the volume rises.\n")
        self.assertEqual(self.field_text(both, "Falsifier"), "7. Falsifier: stable or lower volume weakens it.\n")

    def test_a_field_name_is_read_in_any_letter_case(self) -> None:
        record = RECORD + "- written before ASSESSING: retrospective: results already seen, the row was expected strong.\n"
        names = [region.name for region in labelling_copies.field_regions(record)]
        self.assertEqual(names.count("Written before assessing"), 2)
        self.refused(record, "the row was expected strong", "Written before assessing")
        result = one(record_list(self.SIBLING, self.POST_HOC), record)
        self.assertIn(
            {"term": "strong", "copy_line": 26, "field": "Written before assessing"}, result.report["in_fields"]
        )
        self.assertEqual(result.report["fields"]["Written before assessing"], 2)

    def test_a_wrapped_line_that_begins_with_a_field_name_is_not_a_field(self) -> None:
        entry = "- 2026-01-03: the labels changed as follows, see the\n  Falsifier: P-2026-01 `Weakens` / `Strong`.\n"
        result = one(record_list(self.SIBLING, self.POST_HOC), RECORD + entry)
        self.assertEqual(lines_of(result.unaccounted), [("Weakens", 27), ("Strong", 27)])
        self.assertEqual(result.report["fields"], {name: 1 for name in CORE_FIELDS})
        self.assertEqual(
            result.report["not_fields"], [{"name": "Falsifier", "source_line": 27, "in": WRAPPED}]
        )
        # What such a line says can be removed.
        listed = record_list(
            self.SIBLING, self.POST_HOC, "\n[[file.remove]]\ntext = 'Falsifier: P-2026-01 `Weakens` / `Strong`.'\n"
        )
        removed = one(listed, RECORD + entry)
        self.assertEqual(removed.unaccounted, [])
        # It is still reported, since the list is read against the record.
        self.assertEqual([item["source_line"] for item in removed.report["not_fields"]], [27])
        # The same for a name with the rest of the template's label, inside a fenced block and inside a comment.
        for text, where in (
            ("- 2026-01-03: the label changed, by the\n  Prediction, so it was expected to read `Supports`: see above.\n",
             WRAPPED),
            ("```text\nPrediction: the row reads `Supports`.\n```\n", FENCED),
            ("<!--\n- Prediction: the row reads `Supports`.\n-->\n", COMMENT),
        ):
            with self.subTest(text=text):
                result = one(record_list(self.SIBLING, self.POST_HOC), RECORD + text)
                self.assertEqual(lines_of(result.unaccounted), [("Supports", 27)])
                self.assertEqual(
                    [(item["name"], item["in"]) for item in result.report["not_fields"]], [("Prediction", where)]
                )
        # A wrapped line inside a field is part of that field and is not reported.
        inside = RECORD.replace(self.FALSIFIER, "- Falsifier: stable volume, which the\n  Prediction: line does not expect.\n")
        self.assertEqual(one(record_list(self.SIBLING, self.POST_HOC), inside).report["not_fields"], [])

    UNTOLD = "this tool cannot tell whether it begins a field"

    def after_heading(self, text: str) -> str:
        """The record with its Comparator field taken out and ``text`` put at its end, under a heading of its
        own: there nothing that stands above the text is open, and no list item holds it."""
        return RECORD.replace(self.COMPARATOR, "") + "\n## Part\n\n" + text

    def test_a_paragraph_begins_a_field_only_where_a_block_plainly_begins(self) -> None:
        plain = "Comparator: the same handoff before.\n"
        # After a blank line, a heading, a rule, a fenced block and a comment.
        for before in ("\n", "\n## Part two\n", "\n---\n", "\n```\ncode\n```\n", "\n<!-- a note -->\n",
                       "\n<!--\na note\n-->\n", "\n~~~ text\n## no heading\n\nComparator: no field\n~~~\n"):
            with self.subTest(before=before):
                record = RECORD.replace(self.COMPARATOR, before + plain + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), plain)
        # The first line of the file begins one too, and so does a line that is indented by up to three spaces.
        self.assertEqual(self.field_text(plain + "\n" + RECORD.replace(self.COMPARATOR, ""), "Comparator"), plain)
        self.assertEqual(self.field_text(self.after_heading("   " + plain), "Comparator"), "   " + plain)
        # After a line of text it is the next line of that text: no field, and listed as such. The line of text
        # may be that of a list item, behind one mark or two and up to twenty, or a wrapped line that hangs on
        # such a line. A row with bars that no row of dashes follows is a line of text for the line after it,
        # and a line of text is one after whatever stands above it.
        for before in ("Some text that goes on\n", "- An item that goes on\n", "1. - An item in an item\n",
                       "- " * 20 + "An item behind twenty marks\n", "1. - " * 10 + "An item behind twenty marks\n",
                       "Some text\n      that goes on, indented\n", "> Some quoted text that goes on\n",
                       ">    > Text in a quotation inside a quotation\n",
                       "\xa0\n", "---\xa0\n", "-\xa0no list mark\n", "1234567890. no list number\n",
                       "| a | b |\nSome text that goes on\n", "| : |\nSome text that goes on\n"):
            with self.subTest(before=before):
                record = RECORD + "\n" + before + plain + "\n"
                self.assertEqual(self.field_text(record, "Comparator"), self.COMPARATOR)
                (unread,) = labelling_copies._scan_fields(record)[1]
                self.assertEqual((unread["name"], unread["in"]), ("Comparator", WRAPPED))
                self.assertEqual(record.splitlines()[unread["source_line"] - 1], plain.rstrip("\n"))
        # A line that is blank in its quotation is a blank line for the line after it, also where a link
        # definition, a footnote or a row of dashes stands above it.
        for before in ("> Some quoted text\n>\n", "> [note]: /address\n>\n", "> [^1]: A footnote.\n>\n",
                       "> a | b\n> - | -\n>\n"):
            with self.subTest(before=before):
                record = self.after_heading(before + "> " + plain)
                self.assertEqual(self.field_text(record, "Comparator"), "> " + plain)
        # A quotation that opens with the line begins a paragraph.
        opened = RECORD.replace(self.COMPARATOR, "\nSome text that goes on\n> " + plain + "\n")
        self.assertEqual(self.field_text(opened, "Comparator"), "> " + plain)
        # After any other line Markdown may begin a paragraph there or not, by what that line is part of: a row
        # of a table, a list item without text or with something else than text in it, a link definition, a
        # line of HTML, a line behind a tab. The run stops.
        # A line of text is not plainly one either where a line above it, back to a blank line, may change
        # what it is part of: a link definition or a footnote, which may take the lines under it; a row of
        # dashes with a bar or a colon, which makes a table of the lines around it in some readings; a line
        # behind a tab; a line of a quotation further up, of which the line before may be a wrapped line.
        neither = "directly after a line that is neither blank, nor a heading or a rule, nor plainly a line of text"
        html = "after a line that begins with '<' and may open a block of HTML, or that lies in one"
        displaced = ("after a line with a mark of a block quote that is indented by four or more characters or stands "
                     "in another place than the marks of this line")
        for before, why in (
            ("| a | b |\n", neither), ("a | b\n- | -\n", neither), ("-\n", neither),
            ("- # A heading in an item\n", neither), ("-     code in an item\n", neither),
            # Behind more than twenty list marks the text is not looked for.
            ("- " * 21 + "An item behind twenty-one marks\n", neither),
            ("1. - " * 10 + "+ An item behind twenty-one marks\n", neither),
            ("- > A quotation in an item\n", neither), ("[note]: /address\n", neither),
            ("[^1]: A footnote.\n", neither), ("Some text\n===\n", neither), ("\tSome text behind a tab\n", neither),
            ("        code, by its indentation\n", neither), (">     code in a quotation\n", neither),
            ("> >     code in two quotations\n", neither),
            ("Some text\n>     code in a quotation that opens\n", neither),
            ("Some text\n    ## no heading by its indentation\n", neither),
            ("-\tAn item behind a tab\n", neither), ("\tSome text behind a tab\nmore text\n", neither),
            ('[note]: /address\n"A title"\n', neither), ('[^1]: /address\n"A title"\n', neither),
            ("[a label that\ngoes on]: /address\n", neither),
            ("[a label with an escaped \\] bracket, which does not close it\n", neither),
            ("> Some quoted text\n>\tmore of it behind a tab\n>\n> ", neither),
            ("a | b\n- | -\nc | d\n", neither), ("Some text\n:--\nmore text\n", neither),
            ("> Some quoted text\nthat goes on without its mark\n> ", neither),
            ("- An item\n  > A quotation in the item\n>     code in another quotation\n", neither),
            ("<div>\n", html), ("<div>\nSome text in it\n", html), ("- <details>\n", html), ("</div>\n", html),
            ("<h2>A heading in HTML</h2>\n", html), ("</h2>\n", html),
            ("<?php\n\ncode\n?>\n", html),
            ("    > Some text\n", displaced), (">     > Some text\n", displaced),
            ("    > Some text\n## A heading\n", displaced), ("  > Some text\n> ", displaced),
            (" > Some text\n> that goes on\n> ", displaced),
        ):
            with self.subTest(before=before):
                with self.assertRaisesRegex(
                    ListError, f"begins with the field name 'Comparator' {re.escape(why)}; {self.UNTOLD}$"
                ):
                    labelling_copies.field_regions(self.after_heading(before + plain))
        # The line itself: indented as a code block is, behind a tab, or behind a mark of a block quote that is
        # indented too far to be one.
        for line, why in (("    " + plain, "indented by four or more characters, as a code block is"),
                          ("\t" + plain, "behind a tab"), (">\t" + plain, "behind a tab"),
                          ("    > " + plain, "behind a mark of a block quote that is indented by four or more characters")):
            with self.subTest(line=line):
                with self.assertRaisesRegex(
                    ListError, f"line 28 begins with the field name 'Comparator' {why}; {self.UNTOLD}$"
                ):
                    labelling_copies.field_regions(self.after_heading(line))
        # An address in angle brackets and a comparison are no HTML: the line after them is a line of their text.
        for before in ("<https://example.org/a> was read\n", "< 0.001 in all models\n"):
            with self.subTest(before=before):
                (unread,) = labelling_copies._scan_fields(RECORD + "\n" + before + plain)[1]
                self.assertEqual(unread["in"], WRAPPED)

    def test_a_list_item_begins_a_field_behind_a_bullet_or_the_number_1_wherever_it_stands(self) -> None:
        plain = "Comparator: the same handoff before.\n"
        # Markdown begins a list item there also in the middle of a paragraph.
        for mark in ("- ", "* ", "+ ", "1. ", "1) ", "-  ", "-    "):
            with self.subTest(mark=mark):
                record = RECORD.replace(self.COMPARATOR, "\nSome text that goes on\n" + mark + plain + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), mark + plain)
        # Another number begins one only where no paragraph is open: after a blank line or a heading, and
        # directly after a field that is a list item, which leaves nothing open.
        for before in ("\n", "\n## Part\n", ""):
            with self.subTest(before=before):
                record = RECORD.replace(self.COMPARATOR, before + "12. " + plain + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), "12. " + plain)
        # The same directly after a field that is a paragraph, which such a line ends.
        for before in ("\nSome text that goes on\n", "\n| a | b |\n", "\n- An item\n", "\nSibling measures: none\n"):
            with self.subTest(before=before):
                with self.assertRaisesRegex(
                    ListError,
                    "begins with the field name 'Comparator' behind a list number other than 1 that follows neither "
                    f"a blank line nor a field that is a list item; {self.UNTOLD}",
                ):
                    labelling_copies.field_regions(RECORD.replace(self.COMPARATOR, before + "12. " + plain + "\n"))
        # An item that is indented by four or more characters is one only inside another item: the nearest line
        # above it that is indented less begins an item whose text begins no more than three characters to the
        # left of it.
        for parent, indent in (("- Part:\n", "    "), ("- Part:\n", "     "), ("12. Part:\n", "    "), ("-   Part:\n", "    "),
                               ("- Part:\n\n", "    "), ("- Part:\n  - Deeper:\n", "      "),
                               ("- Part:\n    - Deeper:\n", "       ")):
            with self.subTest(parent=parent, indent=indent):
                record = self.after_heading(parent + indent + "- " + plain)
                self.assertEqual(self.field_text(record, "Comparator"), indent + "- " + plain)
        nowhere = "behind a list mark that is indented by four or more characters and does not plainly stand in a list item"
        # Not so where the item above is too wide for it or stands behind a tab, in a comment or in another
        # quotation, where a line between the two is indented with a tab, and where the item above is itself
        # not plainly one: indented by four or more characters without an item of its own above it, behind a
        # list number other than 1 in the middle of a paragraph, or after a line that may open a block of HTML.
        # Nor where the list mark above has only white space after it on its line: Markdown then reads an item
        # without text, or the underline of a heading, and the indented line as code.
        for parent, indent in (("", "    "), ("- Part:\n", "      "), ("Some text\n", "    "), ("12. Part:\n", "        "),
                               ("-     code\n", "      "), ("\t- Part:\n", "    "), ("- - -\n", "    "),
                               ("- Part:\n  more of it\n", "    "), ("- Part:\n```\ncode\n```\n", "    "),
                               ("12345678. Part:\n", "    "), ("-\tPart:\n", "    "),
                               ("<!--\n- Part:\n    -->\n", "    "), ("- Part:\n", ">     "),
                               ("- Part:\n  \t  under a tab\n", "    "), ("    - Part:\n", "        "),
                               ("Some text\n12. Part:\n", "    "), ("<div>\n- Part:\n\n", "    "),
                               ("- \n\n", "    "), ("1. \n\n", "    "), ("Some text\n- \n", "    "),
                               ("-   \n", "      "), ("- \t\n\n", "    ")):
            with self.subTest(parent=parent, indent=indent):
                with self.assertRaisesRegex(
                    ListError, f"begins with the field name 'Comparator' {nowhere}; {self.UNTOLD}$"
                ):
                    labelling_copies.field_regions(self.after_heading(parent + indent + "- " + plain))
        with self.assertRaisesRegex(ListError, f"begins with the field name 'Comparator' behind a tab; {self.UNTOLD}$"):
            labelling_copies.field_regions(self.after_heading("- Part:\n\t- " + plain))

        # The list items that hold it are followed up through twenty levels, and no further.
        def nest(levels: int) -> str:
            return "".join(" " * 4 * level + "- Part:\n" for level in range(levels)) + " " * 4 * levels + "- " + plain

        self.assertEqual(self.field_text(self.after_heading(nest(20)), "Comparator"), " " * 80 + "- " + plain)
        with self.assertRaisesRegex(ListError, f"begins with the field name 'Comparator' {nowhere}; {self.UNTOLD}$"):
            labelling_copies.field_regions(self.after_heading(nest(21)))

    def test_a_table_row_begins_a_field_only_in_a_table_that_plainly_is_one(self) -> None:
        listed = record_list(self.SIBLING, self.POST_HOC)
        row = "| Comparator | the same handoff before. |\n"
        head = "| Field | Value |\n| --- | --- |\n"

        def indented(text: str, by: int) -> str:
            return "".join(" " * by + line for line in text.splitlines(keepends=True))

        # A header row that begins a block, under it a row of dashes with as many cells, and rows with bars.
        for table in (head + row, head + "| Note | x |\n| y |\n" + row, row + "| --- | --- |\n",
                      "| Field \\\\| name | Value |\n| --- | --- |\n" + row,
                      "| Field | Value |\n|:--|--:|\n" + row, indented(head + row, 2), indented(head + row, 3),
                      "> " + head.replace("\n|", "\n> |") + "> " + row):
            with self.subTest(table=table):
                self.assertEqual(self.field_text(self.after_heading(table), "Comparator").lstrip(" >"), row)
        # A row is a field by itself: the rows after it are not part of it, and neither is a line of text.
        for after in ("| Later | `Weakens` |\n", "A line after the table, `Weakens`.\n"):
            with self.subTest(after=after):
                record = RECORD.replace(self.COMPARATOR, "\n" + head + row + after + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), row)
                self.assertEqual(lines_of(one(listed, record).unaccounted), [("Weakens", 12)])
        # Two fields in rows of one table.
        record = RECORD.replace(self.COMPARATOR + "- Outcome, unit and horizon;", "\n" + head + row + "| Outcome, unit and horizon;")
        self.assertEqual(
            [region.name for region in labelling_copies.field_regions(record)][3:5], ["Comparator", "Outcome, unit and horizon"]
        )
        # The header and the row of dashes are read at the indentation of the row with the name.
        for lines, margin, opens in ((["| a |\n", "| - |\n"], 0, True), (["  | a |\n", "  | - |\n"], 2, True),
                                     (["  | a |\n", "| - |\n"], 0, False), (["| a |\n", "  | - |\n"], 0, False),
                                     (["  | a |\n", "  | - |\n"], 0, False)):
            with self.subTest(lines=lines, margin=margin):
                self.assertEqual(labelling_copies._opens_table(lines, 0, [], margin), opens)
        # A second row with a field is read like the first: it must be indented like the rows above it, and
        # rows after a blank line are no rows of the table that ended there.
        why = "begins with the field name 'Sibling measures' in a row that does not plainly stand in a table"
        for after in ("  | Sibling measures | none |\n", "\n| Note | x |\n| Sibling measures | none |\n"):
            with self.subTest(after=after):
                with self.assertRaisesRegex(ListError, why):
                    labelling_copies.field_regions(self.after_heading(head + row + after))
        # Anything else is not plainly a table, and the run stops: a row by itself, a table that follows a line
        # of text, a row of dashes with fewer cells or behind a tab, a row without a cell or a line of text
        # between, rows that are not indented alike (a row that is indented less may stand outside the list
        # item that holds the table), rows that are indented as a code block is, a header with a cell more
        # behind a no-break space, and rows inside a comment.
        # The same for a header without a row of dashes under it, a row of dashes or a row between that is
        # indented otherwise or stands outside the quotation, a table whose first rows lie in a comment, and a
        # header that is indented as a code block is. And for a header with a bar after two backslashes, which
        # is part of its cell as GitHub reads a table, so that the header has a cell fewer than the row of dashes.
        for table in (row, "Some text\n" + head + row, "| Field | Value |\n| --- |\n" + row,
                      "| Field \\\\| Value |\n| --- | --- |\n" + row,
                      "| Field | Value |\n\t| --- | --- |\n" + row, head + "|\n" + row, head + "Some text\n" + row,
                      indented(head, 2) + row, head + "  " + row, indented(head + row, 4),
                      "| Field | Value |\xa0\n| --- | --- |\n" + row, "<!-- note\n" + head + "-->\n" + row,
                      "> " + head + row,
                      "| Field | Value |\n" + row, row + "  | --- | --- |\n", head + "  | Note | x |\n" + row,
                      "> " + row + "| --- | --- |\n", "> | Field | Value |\n> | --- | --- |\n| Note | x |\n> " + row,
                      "<!--\n" + head + "| Note | --> |\n" + row, indented(row + "| --- | --- |\n", 4)):
            with self.subTest(table=table):
                with self.assertRaisesRegex(
                    ListError,
                    r"begins with the field name 'Comparator' in a row that does not plainly stand in a table "
                    rf"\(.*\); {self.UNTOLD}$",
                ):
                    labelling_copies.field_regions(self.after_heading(table))

    def test_a_block_that_cannot_be_read_with_certainty_stops_the_run_at_the_next_field_name(self) -> None:
        note = "- Prediction: an old note.\n"
        # A fenced block or a comment that is regular hides the lines in it, and a field after it is read.
        for block in ("```\n" + note + "```\n", "<!--\n" + note + "-->\n", "> ```\n> " + note + "> ```\n",
                      "> <!--\n> " + note + "> -->\n", "   ~~~\n   " + note + "   ~~~\n"):
            with self.subTest(block=block):
                regions, unread = labelling_copies._scan_fields(RECORD + "\n" + block + "\n" + note)
                self.assertEqual([region.name for region in regions][-1], "Prediction")
                self.assertEqual([item["in"] for item in unread], [COMMENT if "<!--" in block else FENCED])
        # One that Markdown may read otherwise does not: it is indented by four or more characters or by a tab,
        # stands behind a list mark, has a line that is not under its first line in the same quotation, or is
        # closed by a fence that is indented too far to close it. A fence of tildes behind two list marks is
        # one also with a backtick after it, which only makes a code span of backticks.
        for block in ("    ```\n" + note + "    ```\n", "\t<!--\n" + note + "-->\n", "- ```\n  " + note + "  ```\n",
                      "- - <!--\n" + note + "-->\n", "> ```\n" + note + "> ```\n", "  ```\n" + note + "```\n",
                      "```\n" + note + "    ```\n```\n", "<div>\n```\n" + note + "```\n",
                      "    ```\n    " + note + "    ```\n", "\t<!-- a note -->\n", "  ```\n \t " + note + "  ```\n",
                      "```\n" + note + "\t```\n", "```\n" + note + "> ```\n", "    > Some text\n```\n" + note + "```\n",
                      "  > Some text\n> ```\n> " + note + "> ```\n", "- - ~~~ a `b`\n" + note + "~~~\n"):
            with self.subTest(block=block):
                with self.assertRaisesRegex(
                    ListError,
                    r"begins with the field name 'Prediction' after line 2[78], where a fenced code block or an "
                    rf"HTML comment begins that this tool cannot read with certainty \(.*\); {self.UNTOLD}$",
                ):
                    labelling_copies.field_regions(RECORD + "\n" + block + "\n" + note)
        # Without a field name after it, such a block changes nothing.
        self.assertEqual(len(labelling_copies.field_regions(RECORD + "\n    ```\ncode\n    ```\n")), 10)
        # A block that is never closed runs to the end of the record. It hides the lines in it where it is
        # regular, and not where its first line is indented by four characters, also where every line of it is.
        regions, unread = labelling_copies._scan_fields(RECORD + "\n```\n" + note)
        self.assertEqual((len(regions), unread), (10, [{"name": "Prediction", "source_line": 28, "in": FENCED}]))
        with self.assertRaisesRegex(ListError, "line 28 begins with the field name 'Prediction' after line 27, where"):
            labelling_copies.field_regions(RECORD + "\n    ```\n    " + note)
        # A code span behind two list marks is no fence, and neither is what looks like one inside a block, nor
        # what stands directly behind a hyphen or a number without white space between them: that is text.
        for text in ("- - ```a span``` and text\n", "```\n- - ~~~\n- - <!--\n```\n", "-~~~\n", "1.~~~ and text\n",
                     "- -~~~\n", "- 2)<!-- no comment\n"):
            with self.subTest(text=text):
                regions, unread = labelling_copies._scan_fields(RECORD + "\n" + text + "\n" + note)
                self.assertEqual(([region.name for region in regions][-1], unread), ("Prediction", []))
        # A block of HTML that Markdown carries across blank lines hides a field name in it the same way.
        for block in ("<pre>\n\n" + note + "</pre>\n", "<script>\n\n" + note + "\n</script>\n", "<?php\n\n" + note + "?>\n",
                      "<pre>\n\n" + note, "<PRE>\n\n" + note + "</PRE>\n", "<![CDATA[\n\n" + note + "]]>\n",
                      "<!DOCTYPE html\n\n" + note + ">\n", "- <pre>\n\n  " + note + "  </pre>\n",
                      # In a quotation: the mark of the quotation before the declaration does not end it.
                      "> <!DOCTYPE html\n> " + note):
            with self.subTest(block=block):
                with self.assertRaisesRegex(
                    ListError, f"begins with the field name 'Prediction' inside a block of HTML; {self.UNTOLD}$"
                ):
                    labelling_copies.field_regions(RECORD + "\n" + block)
        # After its end and a blank line the fields are read again. It ends in the line that holds its end,
        # in any letter case, which may be its first line.
        for block in ("<pre>\n\ncode\n</pre>\n", "<pre>\n\ncode\n</PRE>\n", "<pre>code</pre>\n", "<?php echo 1 ?>\n"):
            with self.subTest(block=block):
                regions, unread = labelling_copies._scan_fields(RECORD + "\n" + block + "\n" + note)
                self.assertEqual(([region.name for region in regions][-1], unread), ("Prediction", []))
        # A fence inside such a block is one for this tool and none for Markdown: the run stops at the next
        # field name, and names the line of the fence.
        with self.assertRaisesRegex(ListError, "line 32 begins with the field name 'Prediction' after line 29, where"):
            labelling_copies.field_regions(RECORD + "\n<pre>\n\n```\n</pre>\n\n" + note + "```\n")

    def test_a_record_with_characters_that_markdown_counts_otherwise_is_not_read(self) -> None:
        for text, what in (("a form\x0cfeed", "the control character U\\+000C"), ("a null\x00", "the control character U\\+0000"),
                           ("a lone\rreturn", "a carriage return without a line feed"),
                           ("an escape\x1b[0m", "the control character U\\+001B"),
                           ("a delete\x7fcharacter", "the control character U\\+007F")):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ListError, f"the record: line 27 holds {what}; .* its fields are not read"):
                    labelling_copies.field_regions(RECORD + "\n" + text + "\n")
        with self.assertRaisesRegex(ListError, "line 1 holds a byte order mark"):
            labelling_copies.field_regions("\ufeff" + RECORD)
        # Elsewhere than at the start it is a character of the text, and the record is read.
        self.assertEqual(len(labelling_copies.field_regions(RECORD + "\nA mark\ufeff in the middle.\n")), 10)
        # Lines that end with a carriage return and a line feed are read as they are, and so are tabs inside a line.
        crlf = RECORD.replace("\n", "\r\n")
        self.assertEqual([region.name for region in labelling_copies.field_regions(crlf)], list(CORE_FIELDS))
        self.assertTrue(self.field_text(crlf, "Outcome, unit and horizon").endswith("A second paragraph of the same field.\r\n"))
        self.assertEqual(len(labelling_copies.field_regions(RECORD + "\nA tab\tin a line.\n")), 10)
        # A brief is not held to this: it has no fields.
        result = one(brief_list(HEADER, CELLS, KEEP), BRIEF + "\nA form\x0cfeed.\n")
        self.assertEqual(result.unaccounted, [])

    def test_a_long_record_is_read_in_a_time_that_grows_with_its_length(self) -> None:
        # Each line is read once for all the lines under it. Were every line read again for each line that
        # begins with a field name, records of this size would take minutes.
        count = 6000
        cases = (
            ("Some text\n" + "Falsifier: a wrapped line.\n" * count, 0, count),
            ("> Some text\n" + ">     Falsifier: a wrapped line.\n" * count, 0, count),
            ("| Field | Value |\n| --- | --- |\n" + "| Note | x |\n| Falsifier | x |\n" * count, count, 0),
            ("- Part:\n" + "\n    - Falsifier: x\n      more of it\n" * count, count, 0),
        )
        started = time.monotonic()
        for text, fields, others in cases:
            regions, unread = labelling_copies._scan_fields(text)
            self.assertEqual((len(regions), len(unread)), (fields, others))
        self.assertLess(time.monotonic() - started, 5)
        # A line of list marks with two or more spaces after each, and a list mark with a long run of spaces
        # after it, are tried once as the beginning of a block behind such marks. Were the spaces after a mark
        # read in more ways than one, the first two lines would take twice and three times as long with each
        # mark, and the third a time that grows with the square of its length. The counts are small enough
        # that such a reading fails this test in seconds, where a few marks more would take hours.
        started = time.monotonic()
        for line in ("*  " * 25, "-   " * 14, "- " + " " * 16000 + "x"):
            regions, unread = labelling_copies._scan_fields(RECORD + "\n" + line + "\n")
            self.assertEqual((len(regions), unread), (10, []))
        self.assertLess(time.monotonic() - started, 3)
        # A line of thousands of list marks, read for the field under it: the text behind the marks is looked
        # for behind twenty of them at most. Were it looked for behind every mark, each of these lines would
        # take seconds (the time would grow with the square of the number of marks), and the two together
        # more than this test allows.
        started = time.monotonic()
        for line in ("- " * 8000 + "x", "*  " * 8000 + "x"):
            regions, unread = labelling_copies._scan_fields(RECORD.replace(self.COMPARATOR, line + "\n" + self.COMPARATOR))
            self.assertEqual((len(regions), unread), (10, []))
        self.assertLess(time.monotonic() - started, 3)

    def test_what_stands_above_a_line_does_not_depend_on_which_lines_were_asked_before(self) -> None:
        # What a line finds above it is kept for the lines under it. The answers must be the same whether the
        # lines are asked from the top down, from the bottom up, or each by a reading of its own.
        def answers(text: str, asked: list[int], what: str) -> list[list[object]]:
            lines = labelling_copies._lines(text)
            lies = labelling_copies._blocks(lines)

            def reading() -> object:
                return labelling_copies._Reading(lines, lies)

            down, up = reading(), reading()
            return [
                [getattr(reading(), what)(index) for index in asked],
                [getattr(down, what)(index) for index in asked],
                [getattr(up, what)(index) for index in reversed(asked)][::-1],
            ]

        # A quotation with one mark in another place, in its fourth line: the lines above that line have a line
        # of text above them, the line itself and the lines under it a mark that cannot be placed; a second
        # quotation, after a blank line, has none.
        quoted = (
            "> Some quoted text\n> that goes on\n> and on\n  > with a mark in another place\n> and on\n> to its end\n"
            "\n> A second quotation\n> that goes on\n> to its end\n"
        )
        expected = ["nothing", "text", "text", "mark", "mark", "mark", "nothing", "text", "text"]
        self.assertEqual(answers(quoted, [0, 1, 2, 3, 4, 5, 7, 8, 9], "open_before"), [expected] * 3)
        # List items indented by four: the first three stand in the item above them, also after a blank line;
        # the last stands under a line that begins with the number 12 in the middle of a list item's text,
        # which is not plainly a list item.
        items = "- Part:\n    - one\n    - two\n\n    - three\n12. Other\n    - four\n"
        self.assertEqual(answers(items, [1, 2, 4, 6], "plain_item"), [[True, True, True, False]] * 3)

    def test_every_field_of_the_template_is_read(self) -> None:
        template = (REPOSITORY / "governance" / "templates.md").read_text(encoding="utf-8")
        block = template[template.index("# Pre-registration — <hypothesis ID>"):]
        block = block[:block.index("```")]
        regions = labelling_copies.field_regions(block)
        self.assertEqual([region.name for region in regions], list(CORE_FIELDS + OCCURRENCE_FIELDS))
        # Each field of the template is one line, and the comment between them belongs to none.
        for region in regions:
            self.assertEqual(block[region.start:region.end].count("\n"), 1)
            self.assertTrue(block[region.start:region.end].startswith(f"- {region.name}"))
        self.assertIn("<!-- For an occurrence part", block)

    def test_a_named_section_that_holds_a_field_is_no_field(self) -> None:
        with self.assertRaisesRegex(
            ListError,
            r"field_sections names 'HUM-3 premise', which holds the field 'Written before assessing' \(line 5\)",
        ):
            one(record_list(sections='field_sections = ["HUM-3 premise"]\n'), RECORD)
        # The title of a record holds every field, so the whole record cannot be named.
        with self.assertRaisesRegex(ListError, "which holds the field 'Written before assessing'"):
            one(record_list(sections='field_sections = ["Pre-registration — HUM-3 (premise) — 2026-01-01"]\n'), RECORD)
        # No heading of the first level is a field, also where it holds no field of the template.
        with self.assertRaisesRegex(
            ListError, "field_sections names 'Appendix', a heading of the first level; a title is not a field"
        ):
            one(record_list(sections='field_sections = ["Appendix"]\n'), RECORD + "\n# Appendix\n\nIt read `Weakens`.\n")
        # Named sections do not lie in one another, and none is named twice.
        nested = RECORD + "\n### Detail\n\nMore.\n"
        for names in ('"Post hoc changes", "Detail"', '"Detail", "Post hoc changes"', '"Detail", "Detail"'):
            with self.subTest(names=names):
                with self.assertRaisesRegex(ListError, "which lies in, or holds, another named section"):
                    one(record_list(sections=f"field_sections = [{names}]\n"), nested)
        result = one(record_list(self.POST_HOC, sections='field_sections = ["Sibling measures", "Detail"]\n'), nested)
        self.assertEqual(result.unaccounted, [])
        spaced = one(record_list(self.POST_HOC, sections='field_sections = [" Sibling measures  ", "Detail"]\n'), nested)
        self.assertEqual(spaced.report["fields"], result.report["fields"])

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

    def test_a_label_that_reaches_out_of_a_field_is_not_left(self) -> None:
        record = RECORD.replace(self.FALSIFIER, "- Falsifier: the row is Cannot\n> distinguish, as they say.\n")
        self.assertEqual(self.field_text(record, "Falsifier"), "- Falsifier: the row is Cannot\n")
        result = one(record_list(self.SIBLING, self.POST_HOC), record)
        self.assertEqual(lines_of(result.unaccounted), [("Cannot distinguish", 14)])
        # The one label that is left in a field is the code in the Outcome field of the fixture.
        self.assertEqual([item["field"] for item in result.report["in_fields"]], ["Outcome, unit and horizon"])

    def test_a_passage_that_reaches_into_a_field_is_refused(self) -> None:
        for text in ("`no-measure`", "weakens it", "A second paragraph of the same field.",
                     "P-2026-01.\n\n## Sibling measures"):
            with self.subTest(text=text):
                with self.assertRaisesRegex(ListError, "the fields are not removed"):
                    one(record_list(f"\n[[file.remove]]\ntext = '''{text}'''\n", self.SIBLING, self.POST_HOC), RECORD)
        # The message names the line of the field, also where the passage begins above it.
        with self.assertRaisesRegex(ListError, r"remove 1: line 5 lies in a field .*\(Written before assessing\)"):
            one(record_list("\n[[file.remove]]\ntext = '''## HUM-3 premise\n\n- Written before'''\n"), RECORD)

    def test_a_refusal_names_the_first_line_of_the_field_that_is_touched(self) -> None:
        def refusal(*parts: str, sections: str = "") -> str:
            with self.assertRaises(ListError) as caught:
                one(record_list(*parts, self.SIBLING, self.POST_HOC, sections=sections), RECORD)
            return str(caught.exception)

        # A passage inside a field: the line where the passage begins.
        self.assertEqual(
            refusal("\n[[file.remove]]\ntext = 'A second paragraph of the same field.'\n"),
            f"{RECORD_PATH}, remove 1: line 12 lies in a field of the pre-registration record (Outcome, unit and "
            "horizon); the fields are not removed",
        )
        # A passage that begins above the fields and reaches into the first of them, and a section that holds
        # them: the line where that field begins.
        self.assertIn(
            "remove 1: line 5 lies in a field of the pre-registration record (Written before assessing)",
            refusal("\n[[file.remove]]\ntext = 'HUM-3 premise - Written before'\n"),
        )
        self.assertIn(
            "section 'HUM-3 premise': line 5 lies in a field of the pre-registration record (Written before assessing)",
            refusal(sections='remove_sections = ["HUM-3 premise"]\n'),
        )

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
        with self.assertRaisesRegex(
            ListError,
            rf"^{re.escape(RECORD_PATH)}: the fields of the copy differ from those of the record "
            r"\(first at the field 'section Sibling measures' in line 19 of the record\)",
        ):
            one(record_list("\n[[file.remove]]\ntext = '## Post hoc changes'\n", self.POST_HOC, sections=sections), RECORD)
        # A section that ends where the named section begins does not reach into it, and is removed.
        early = RECORD.replace("## Sibling measures", "## Old rows\n\nThe row read `Weakens`.\n\n## Sibling measures")
        result = one(record_list(self.POST_HOC, sections=sections + 'remove_sections = ["Old rows"]\n'), early)
        self.assertIn(f"P-2026-01.\n\n{MARKER}\n\n## Sibling measures\n\n1. P-2026-01 reports", result.copy)
        self.assertEqual(result.unaccounted, [])
        # A removal that takes a whole list item directly under a field leaves the marker there without a list
        # mark, where it cannot be told whether it continues the field. The message says what to do.
        known = "- Registered sources already known (IDs): P-2026-01.\n"
        record = RECORD.replace(known, known + "- Old note: the row read Weakens.\n")
        with self.assertRaisesRegex(
            ListError,
            rf"^{re.escape(RECORD_PATH)}: after the removals the fields cannot be read \(the copy: line 18 stands "
            r"directly after the bulleted field 'Registered sources already known' and is not indented under it; .*\); "
            r"a listed section or passage touches a line that bounds a field, or leaves the marker directly under one "
            r"\(where a whole list item is removed there, list its text without its list mark\)$",
        ):
            one(record_list("\n[[file.remove]]\ntext = '- Old note: the row read Weakens.'\n", self.SIBLING, self.POST_HOC), record)
        result = one(record_list("\n[[file.remove]]\ntext = 'Old note: the row read Weakens.'\n", self.SIBLING, self.POST_HOC), record)
        self.assertIn(known + f"- {MARKER}\n\n## Sibling measures", result.copy)
        self.assertEqual(result.unaccounted, [])
        # A removal that takes the opening of a comment would make a field of a line in it.
        record = RECORD + "\n<!-- an old entry\n- Prediction: the volume rises by a fifth.\n\n-->\n"
        self.assertEqual(
            one(record_list(self.SIBLING, self.POST_HOC), record).report["not_fields"],
            [{"name": "Prediction", "source_line": 28, "in": COMMENT}],
        )
        with self.assertRaisesRegex(
            ListError,
            r"the fields of the copy differ from those of the record \(the copy has one field more, 'Prediction' in "
            r"its line 28\); a listed section or passage touches a line that bounds a field",
        ):
            one(record_list(self.SIBLING, self.POST_HOC, "\n[[file.remove]]\ntext = '<!-- an old entry'\n"), record)

    def test_without_the_section_named_its_label_must_be_accounted_for(self) -> None:
        result = one(record_list(self.POST_HOC), RECORD)
        self.assertEqual([(item["term"], item["copy_line"]) for item in result.unaccounted], [("Supports", 21)])

    def test_a_record_without_a_template_field_is_refused(self) -> None:
        lines = RECORD.splitlines(keepends=True)
        for name in CORE_FIELDS:
            with self.subTest(name=name):
                (line,) = [line for line in lines if line.startswith(f"- {name}")]
                with self.assertRaisesRegex(ListError, f"no field '{re.escape(name)}'"):
                    one(record_list(self.SIBLING, self.POST_HOC), RECORD.replace(line, ""))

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
        self.assertEqual(len(base), 10)
        head = "\n| Field | Value |\n| --- | --- |\n"
        # A numbered item, a quoted item, a paragraph and a table row, also with words that go on from the name;
        # every bullet mark; emphasis and code marks around the name; any letter case.
        for old, new in (
            (self.COMPARATOR, "4. Comparator: the same handoff before.\n"),
            (self.COMPARATOR, "> - Comparator: the same handoff before.\n"),
            (self.COMPARATOR, "\nComparator: the same handoff before.\n\n"),
            (self.COMPARATOR, head + "| Comparator | the same handoff before. |\n\n"),
            (self.COMPARATOR, head + "| Comparator, as registered | the same handoff before. |\n\n"),
            (self.COMPARATOR, head + "| **Comparator** (earlier period) | the same handoff before. |\n\n"),
            ("- Comparator:", "- *Comparator*:"),
            ("- Comparator:", "- _Comparator_:"),
            ("- Comparator:", "- **Comparator**:"),
            ("- Comparator:", "- `Comparator`:"),
            ("- Comparator:", "* Comparator:"),
            ("- Comparator:", "+ Comparator:"),
            ("- Comparator:", "4) Comparator:"),
            ("- Comparator:", "1234. Comparator:"),
            ("- Comparator:", "- COMPARATOR:"),
            ("- Comparator:", "- Comparator (the earlier period):"),
            ("- Comparator:", "- Comparator; the earlier period:"),
        ):
            with self.subTest(form=new):
                texts = field_texts(RECORD.replace(old, new))
                self.assertEqual(len(texts), len(base))
                self.assertEqual(texts[:3] + texts[4:], base[:3] + base[4:])
                self.assertIn("the same handoff before.", texts[3])
                self.assertEqual(len(texts[3].splitlines()), 1)
        # A field nested under another item ends at an item of its own depth.
        nested = RECORD.replace(
            self.COMPARATOR,
            "- Part:\n  - Comparator: the same handoff before,\n    wrapped.\n  - Note: no field, `Weakens`.\n",
        )
        self.assertEqual(field_texts(nested)[3], "  - Comparator: the same handoff before,\n    wrapped.\n")
        # Words that only begin like a field name are not a field, and neither is a name without a colon or
        # a bar in one of these forms: behind a dash, a check box or a link. Such a line is not listed either,
        # what it says can be removed, and a label in it must be accounted for.
        for line in ("- Prediction 2 says: the volume rises.", "- Comparator groups differ: see above.",
                     "- Falsifiers: none.", "- Prediction without a colon", "- **Falsifier** — the volume falls by a fifth.",
                     "- Falsifier – stable: the volume.", "- [ ] Falsifier: stable volume.",
                     "- [Falsifier](#falsifier): stable volume.", "- The Falsifier: stable volume."):
            with self.subTest(line=line):
                regions, unread = labelling_copies._scan_fields(RECORD + line + "\n")
                self.assertEqual((len(regions), unread), (len(base), []))
        dash = RECORD + "- **Falsifier** — a fall by a fifth reads `Weakens`.\n"
        listed = record_list(self.SIBLING, self.POST_HOC)
        result = one(listed, dash)
        self.assertEqual((lines_of(result.unaccounted), result.report["not_fields"]), ([("Weakens", 26)], []))
        removed = one(listed + "\n[[file.remove]]\ntext = 'a fall by a fifth reads `Weakens`'\n", dash)
        self.assertEqual(removed.unaccounted, [])
        self.assertEqual(removed.copy.splitlines()[25], f"- **Falsifier** — {MARKER}.")

    def test_the_report_counts_the_fields(self) -> None:
        result = one(record_list(self.SIBLING, self.POST_HOC), RECORD)
        self.assertEqual(result.report["fields"], {name: 1 for name in labelling_copies.CORE_FIELDS})
        # The report gives the lines of each field, in the order of the record.
        self.assertEqual(len(result.report["field_lines"]), 10)
        self.assertEqual(
            result.report["field_lines"][4],
            {"field": "Outcome, unit and horizon", "source_line": 9, "source_end_line": 12},
        )
        self.assertEqual(result.report["not_fields"], [])
        above = RECORD.replace("## HUM-3 premise\n", "## Summary\n\nA rise is `Supports`.\nMore.\n\n## HUM-3 premise\n")
        removed = one(record_list(self.SIBLING, self.POST_HOC, sections='remove_sections = ["Summary"]\n'), above)
        # The lines are those of the record, also where a removal above the fields makes the copy shorter.
        self.assertEqual(
            removed.report["field_lines"][0],
            {"field": "Written before assessing", "source_line": 10, "source_end_line": 10},
        )
        self.assertEqual(removed.copy.splitlines()[6], "- Written before assessing: retrospective: results already seen.")
        # A label in a field is reported at its line of the copy: the section's four lines gave way to one.
        self.assertEqual(
            removed.report["in_fields"], [{"term": "no-measure", "copy_line": 12, "field": "Outcome, unit and horizon"}]
        )
        self.assertIn("(`no-measure`)", removed.copy.splitlines()[11])
        early = RECORD.replace("## HUM-3 premise\n", "## Summary\n\nA rise is `Supports`.\n\n## HUM-3 premise\n")
        named = one(record_list(self.SIBLING, self.POST_HOC, sections='field_sections = ["Summary"]\n'), early)
        self.assertEqual(list(named.report["fields"])[:2], ["section Summary", "Written before assessing"])
        self.assertEqual(named.report["field_lines"][0], {"field": "section Summary", "source_line": 3, "source_end_line": 6})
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

    FIELDS_FOUND = {
        "issue-147-2026-12-16-c2-preregistration.md": 60,
        "issue-177-2026-12-17-hum3-preregistration.md": 30,
        "issue-236-2026-12-26-hum3-occurrence-preregistration.md": 15,
    }

    def test_the_records_of_this_repository_have_the_template_fields(self) -> None:
        records = sorted((REPOSITORY / "governance" / "reviews").glob("*preregistration*.md"))
        self.assertGreaterEqual(len(records), 3)
        for record in records:
            with self.subTest(record=record.name):
                # Read as the tool reads a file, with its line ends as they are. A record on which the tool
                # stops fails here, in the change that adds it and before it is merged.
                regions = labelling_copies.field_regions(record.read_bytes().decode("utf-8"), where=record.name)
                names = [region.name for region in regions]
                for name in CORE_FIELDS:
                    self.assertIn(name, names)
                # Entries are only ever added to a record, so the fields found in one do not get fewer. A dated
                # entry may restate some fields only, so the ten need not be found the same number of times.
                self.assertGreaterEqual(len(names), self.FIELDS_FOUND.get(record.name, 10))


class ListFormatTest(unittest.TestCase):
    def test_what_the_format_does_not_have_is_refused(self) -> None:
        cases = {
            "not TOML": ("version = ", "not valid TOML"),
            "arrays nested thousands deep": ("version = 1\nfile = " + "[" * 5000 + "]" * 5000 + "\n", "not valid TOML"),
            "no version": (f'[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "another version": (f'version = 2\n[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "version as a fraction": (f'version = 1.0\n[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "version as a truth value": (f'version = true\n[[file]]\npath = "{BRIEF_PATH}"\n', "version must be 1"),
            "no file": ("version = 1\n", "names no file"),
            "an empty array of files": ("version = 1\nfile = []\n", "names no file"),
            "file not a table": ("version = 1\nfile = [1]\n", "file 1: not a table"),
            "unknown key at the top": (brief_list() + "\n[extra]\na = 1\n", "the list: unknown key extra"),
            "misspelt key": (brief_list('\n[[file.remove]]\ntext = "x"\noccurences = 2\n'), "unknown key occurences"),
            "reason on a removal": (brief_list('\n[[file.remove]]\ntext = "x"\nreason = "y"\n'), "unknown key reason"),
            "no path": ("version = 1\n[[file]]\nremove = []\n", "path is missing"),
            "path not a text": ("version = 1\n[[file]]\npath = 1\n", "path is missing"),
            "unknown key of a file": (brief_list("removed = []\n"), "file 1: unknown key removed"),
            "text not a text": (brief_list("\n[[file.remove]]\ntext = 5\n"), "remove 1: text is missing or empty"),
            "kept text not a text": (brief_list('\n[[file.keep]]\ntext = 5\nreason = "r"\n'),
                                     "keep 1: text is missing or empty"),
            "path outside": ('version = 1\n[[file]]\npath = "report/01_the_illusion.md"\n', "not under evidence/"),
            "path in governance, not a review": ('version = 1\n[[file]]\npath = "governance/memory.md"\n',
                                                 "not under evidence/ or governance/reviews/"),
            "path upward": ('version = 1\n[[file]]\npath = "evidence/../AGENTS.md"\n', "not a plain path"),
            "absolute path": ('version = 1\n[[file]]\npath = "/etc/evidence/x.md"\n', "not a plain path"),
            "path with a backslash": ("version = 1\n[[file]]\npath = 'evidence\\primary\\x.md'\n", "not a plain path"),
            "path from here": ('version = 1\n[[file]]\npath = "./evidence/x.md"\n', "not a plain path"),
            "path with a doubled slash": ('version = 1\n[[file]]\npath = "evidence//x.md"\n', "not a plain path"),
            "path with a slash at its end": ('version = 1\n[[file]]\npath = "evidence/x.md/"\n', "not a plain path"),
            "path with a line break": ('version = 1\n[[file]]\npath = "evidence/a\\nb.md"\n', "not a plain path"),
            "path with a null character": ('version = 1\n[[file]]\npath = "evidence/a\\u0000b.md"\n', "not a plain path"),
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
        # In the brief: "supports" and "weaken" in its last sentence, and the cell "Not applicable" in line 17,
        # which is line 16 of the copy (the header's two lines gave way to one marker).
        self.assertEqual(out.splitlines()[2], "Words of direction left in running text (not checked): 3")
        self.assertIn("1 kept, 0 in fields, 3 in running text", out)
        self.assertEqual(BRIEF.splitlines()[16], "| Remedy | Not applicable | Not tested. |")
        self.assertIn("running text, line 16: not applicable: ", out)
        self.assertIn("running text, line 18: supports, weakens: ", out)
        self.assertIn(
            "kept, line 7: Consistent (the authors' own words about earlier work, not a row): …", out
        )
        self.assertIn("running text, line 18:", out)
        self.assertIn("fields found: 10, and 1 named section(s)", out)
        self.assertIn("field section named by the list: Sibling measures (lines 19 to 22)", out)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])

    def test_copies_are_written_at_the_paths_of_their_sources(self) -> None:
        out_dir = self.tmp / "copies"
        status, out, err = self.run_tool(self.FULL, "--out", str(out_dir), "--json")
        self.assertEqual((status, err), (0, ""))
        report = json.loads(out)
        self.assertEqual(report["unaccounted"], [])
        self.assertEqual(report["marker"], MARKER)
        # The report is written as it reads: a character outside ASCII is not turned into an escape.
        self.assertIn("…", out)
        self.assertNotIn("\\u2026", out)
        self.assertEqual(report["list_sha256"], hashlib.sha256(self.listed.read_bytes()).hexdigest())
        self.assertEqual(
            report["tool_sha256"], hashlib.sha256(Path(labelling_copies.__file__).read_bytes()).hexdigest()
        )
        # Nothing is left of the directory in which the copies were first written.
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["copies", "passages.toml", "repository"])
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

    def test_a_file_that_is_not_utf_8_gives_status_2(self) -> None:
        (self.root / BRIEF_PATH).write_bytes(b"# Brief \xff\n")
        status, out, err = self.run_tool(brief_list(), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertIn(f"error: {BRIEF_PATH}: cannot be read", err)
        self.listed.write_bytes(b"version = 1 # \xff\n")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", str(self.root), "--check"])
        self.assertEqual((status, out.getvalue()), (2, ""))
        self.assertIn("passages.toml: cannot be read", err.getvalue())

    def test_a_path_that_cannot_be_used_gives_status_2_not_a_trace(self) -> None:
        # A null character in a path, a link that leads to itself, and a name too long for a directory.
        status, out, err = self.run_tool(brief_list().replace("2026-example", "2026-ex\\u0000ample"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertIn("not a plain path", err)
        first, second = (self.root / "evidence" / "primary" / name for name in ("2026-loop.md", "2026-loop-b.md"))
        first.symlink_to(second)
        second.symlink_to(first)
        status, out, err = self.run_tool(brief_list().replace("2026-example", "2026-loop"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertTrue(err.startswith("error: evidence/primary/2026-loop.md: "), err)
        status, out, err = self.run_tool(self.FULL, "--out", str(self.tmp / ("x" * 300)))
        self.assertEqual((status, out), (2, ""))
        self.assertTrue(err.startswith("error: "), err)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # A root that cannot be used at all.
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", "a\x00b", "--check"])
        self.assertEqual((status, out.getvalue()), (2, ""))
        self.assertIn("cannot be used as the repository root", err.getvalue())

    def test_a_fault_of_the_tool_is_not_reported_as_a_label_left(self) -> None:
        with mock.patch.object(labelling_copies, "build", side_effect=RuntimeError("a fault")):
            status, out, err = self.run_tool(self.FULL, "--check")
        self.assertEqual((status, out), (3, ""))
        self.assertIn("RuntimeError: a fault", err)
        self.assertIn("Traceback", err)

    def test_a_note_names_a_line_that_begins_with_a_field_name_and_is_no_field(self) -> None:
        entry = "- 2026-01-03: the labels changed as follows, see the\n  Falsifier: P-2026-01 `Weakens` / `Strong`.\n"
        (self.root / RECORD_PATH).write_text(RECORD + entry, encoding="utf-8")
        status, out, _ = self.run_tool(record_list(PreRegistrationTest.SIBLING, PreRegistrationTest.POST_HOC), "--check")
        self.assertEqual(status, 1)
        self.assertIn(
            "note: line 27 of the record begins with the field name 'Falsifier' and is not read as a field "
            "(it lies in the middle of a paragraph or of a list item)",
            out,
        )
        self.assertIn(f"not accounted for: {RECORD_PATH}, line 27 of the copy: Weakens, Strong:", out)

    def test_a_path_that_leaves_the_repository_is_refused(self) -> None:
        outside = self.tmp / "outside.md"
        outside.write_text("# Outside\n", encoding="utf-8")
        (self.root / "evidence" / "primary" / "2026-link.md").symlink_to(outside)
        status, out, err = self.run_tool(brief_list().replace("2026-example", "2026-link"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertEqual(err, "error: evidence/primary/2026-link.md: leads out of the repository\n")

    def test_a_path_through_a_link_inside_the_repository_is_refused(self) -> None:
        # A link under evidence/ to a record would be read as a brief, whose fields are not protected.
        (self.root / "evidence" / "primary" / "2026-link.md").symlink_to(self.root / RECORD_PATH)
        status, out, err = self.run_tool(brief_list().replace("2026-example", "2026-link"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertIn("evidence/primary/2026-link.md: is, or lies under, a symbolic link", err)
        # A linked directory would let one file be listed twice.
        (self.root / "evidence" / "linked").symlink_to(self.root / "evidence" / "primary", target_is_directory=True)
        status, out, err = self.run_tool(brief_list().replace("primary/2026-example", "linked/2026-example"), "--check")
        self.assertEqual((status, out), (2, ""))
        self.assertIn("evidence/linked/2026-example.md: is, or lies under, a symbolic link", err)

    def test_the_output_directory_is_outside_the_repository_and_empty(self) -> None:
        status, _, err = self.run_tool(self.FULL, "--out", str(self.root / "copies"))
        self.assertEqual(status, 2)
        self.assertIn("outside the repository", err)
        self.assertFalse((self.root / "copies").exists())
        status, _, err = self.run_tool(self.FULL, "--out", str(self.root))
        self.assertEqual(status, 2)
        self.assertIn("outside the repository", err)
        # A link or an upward step that leads back into the repository does not help.
        (self.tmp / "link").symlink_to(self.root, target_is_directory=True)
        for inside in (self.tmp / "link" / "copies", self.tmp / "elsewhere" / ".." / "repository" / "copies"):
            with self.subTest(out=inside):
                status, _, err = self.run_tool(self.FULL, "--out", str(inside))
                self.assertEqual(status, 2)
                self.assertIn("outside the repository", err)
                self.assertFalse((self.root / "copies").exists())
        (self.tmp / "link").unlink()
        a_file = self.tmp / "a-file"
        a_file.write_text("x", encoding="utf-8")
        status, _, err = self.run_tool(self.FULL, "--out", str(a_file))
        self.assertEqual(status, 2)
        self.assertIn("not an empty directory", err)
        self.assertEqual(a_file.read_text(encoding="utf-8"), "x")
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
        # A directory several levels down is made with its parents.
        deep = self.tmp / "new" / "deeper" / "copies"
        self.assertEqual(self.run_tool(self.FULL, "--out", str(deep))[0], 0)
        self.assertTrue((deep / RECORD_PATH).is_file())

    def test_a_failed_write_leaves_no_copies(self) -> None:
        out_dir = self.tmp / "copies"
        write = Path.write_bytes

        def failing(path: Path, data: bytes) -> int:
            if path.name == Path(RECORD_PATH).name:
                raise OSError(28, "No space left on device")
            return write(path, data)

        # The first copy is written and the second fails.
        with mock.patch.object(Path, "write_bytes", failing):
            status, out, err = self.run_tool(self.FULL, "--out", str(out_dir))
        self.assertEqual((status, out), (2, ""))
        self.assertIn("cannot be written", err)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])

        # An interrupt between the two copies is passed on, and leaves none of them either.
        def interrupted(path: Path, data: bytes) -> int:
            if path.name == Path(RECORD_PATH).name:
                raise KeyboardInterrupt
            return write(path, data)

        with mock.patch.object(Path, "write_bytes", interrupted), self.assertRaises(KeyboardInterrupt):
            self.run_tool(self.FULL, "--out", str(out_dir))
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # A directory left in the way by something else is not written into, and not removed.
        (self.tmp / "copies.partial").mkdir()
        status, _, err = self.run_tool(self.FULL, "--out", str(out_dir))
        self.assertEqual(status, 2)
        self.assertIn("copies.partial: is in the way", err)
        self.assertFalse(out_dir.exists())
        self.assertTrue((self.tmp / "copies.partial").is_dir())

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
        for arguments in ([], ["--check", "--out", str(self.tmp / "copies")], ["--check", "--unknown"]):
            with self.subTest(arguments=arguments):
                with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
                    labelling_copies.main([str(self.listed), "--root", str(self.root), *arguments])
                # A call that cannot be read ends with status 2 as well.
                self.assertEqual(raised.exception.code, 2)
        self.assertFalse((self.tmp / "copies").exists())

    def test_a_record_whose_fields_cannot_be_told_gives_status_2_and_no_copies(self) -> None:
        out_dir = self.tmp / "copies"
        record = RECORD.replace(
            PreRegistrationTest.FALSIFIER, "- Falsifier: as computed:\nThe row of P-2026-01 reads `Weakens`.\n"
        )
        (self.root / RECORD_PATH).write_text(record, encoding="utf-8")
        status, out, err = self.run_tool(self.FULL, "--out", str(out_dir))
        self.assertEqual((status, out), (2, ""))
        self.assertEqual(
            err,
            f"error: {RECORD_PATH}: line 15 stands directly after the bulleted field 'Falsifier' and is not indented "
            "under it; this tool cannot tell whether it continues the field (put a blank line before it, or, where "
            "it belongs to the field, indent it under the field)\n",
        )
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # A list that cannot be read at all.
        status, out, err = self.run_tool("version = 1\nfile = " + "[" * 5000 + "]" * 5000 + "\n", "--out", str(out_dir))
        self.assertEqual((status, out), (2, ""))
        self.assertTrue(err.startswith("error: the list is not valid TOML: "), err[:200])
        self.assertFalse(out_dir.exists())

    def run_with_stdout(self, stdout: io.TextIOBase, *arguments: str) -> tuple[int, str]:
        self.listed.write_text(self.FULL, encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", str(self.root), *arguments])
        return status, err.getvalue()

    def test_copies_do_not_stay_where_the_report_cannot_be_printed(self) -> None:
        class Failing(io.StringIO):
            def __init__(self, error: BaseException) -> None:
                super().__init__()
                self.error = error

            def write(self, text: str) -> int:
                raise self.error

        out_dir = self.tmp / "copies"
        gone = "error: the report could not be printed, so the copies were removed again\n"
        # A reader that has gone away, a character that the output cannot hold, a full device.
        for error in (BrokenPipeError(32, "Broken pipe"), UnicodeEncodeError("ascii", "…", 0, 1, "ordinal not in range"),
                      OSError(28, "No space left on device")):
            with self.subTest(error=error):
                status, err = self.run_with_stdout(Failing(error), "--out", str(out_dir), "--json")
                self.assertEqual(status, 3)
                self.assertTrue(err.startswith(gone), err[:200])
                self.assertIn("Traceback", err)
                self.assertIn(type(error).__name__, err)
                self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # A directory that was there before, empty, is left as it was.
        out_dir.mkdir()
        status, err = self.run_with_stdout(Failing(BrokenPipeError(32, "Broken pipe")), "--out", str(out_dir))
        self.assertEqual(status, 3)
        self.assertTrue(err.startswith(gone), err[:200])
        self.assertEqual(list(out_dir.iterdir()), [])
        out_dir.rmdir()
        # With --check there is nothing to remove, and the status is the same.
        status, err = self.run_with_stdout(Failing(BrokenPipeError(32, "Broken pipe")), "--check")
        self.assertEqual(status, 3)
        self.assertNotIn("copies", err.splitlines()[0])
        # An interrupt while the report is printed takes the copies away too, and is passed on.
        with self.assertRaises(KeyboardInterrupt):
            self.run_with_stdout(Failing(KeyboardInterrupt()), "--out", str(out_dir))
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # Where the copies cannot be removed again, the message says where they are.
        with mock.patch.object(labelling_copies, "withdraw_copies", side_effect=OSError(13, "Permission denied")):
            status, err = self.run_with_stdout(Failing(BrokenPipeError(32, "Broken pipe")), "--out", str(out_dir))
        self.assertEqual(status, 3)
        self.assertTrue(
            err.startswith(
                f"error: the report could not be printed, and the copies in {out_dir.resolve()} could not be removed "
                "again ([Errno 13] Permission denied); remove them by hand\n"
            ),
            err[:300],
        )
        self.assertTrue((out_dir / BRIEF_PATH).is_file())

    def test_a_closed_output_gives_status_3_and_nothing_is_written(self) -> None:
        # An interpreter that is started with its standard output closed has none, and printing does nothing
        # then: the copies would stand without their report, and the status would be 0.
        out_dir = self.tmp / "copies"
        for arguments in (["--out", str(out_dir), "--json"], ["--out", str(out_dir)], ["--check"]):
            with self.subTest(arguments=arguments):
                status, err = self.run_with_stdout(None, *arguments)
                self.assertEqual(status, 3)
                self.assertTrue(err.startswith("Traceback"), err[:200])
                self.assertTrue(
                    err.endswith("OSError: the standard output is closed, so the report cannot be printed\n"), err[-200:]
                )
                self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])

    def test_a_closed_output_and_another_ground_to_stop(self) -> None:
        def run(listed: str, *arguments: str) -> tuple[int, str]:
            self.listed.write_text(listed, encoding="utf-8")
            err = io.StringIO()
            with contextlib.redirect_stdout(None), contextlib.redirect_stderr(err):
                status = labelling_copies.main([str(self.listed), "--root", str(self.root), *arguments])
            return status, err.getvalue()

        closed = "OSError: the standard output is closed, so the report cannot be printed\n"
        out_dir = self.tmp / "copies"
        # A label that the list does not account for: the report that would name it cannot be printed.
        for arguments in (["--out", str(out_dir)], ["--check"]):
            with self.subTest(arguments=arguments):
                status, err = run(brief_list(HEADER, CELLS), *arguments)
                self.assertEqual(status, 3)
                self.assertTrue(err.endswith(closed), err[-200:])
                self.assertFalse(out_dir.exists())
        # A list or a file that cannot be used is refused first, as with an output.
        for listed, message in (
            ("version = 1\n", "error: the list names no file\n"),
            (brief_list("\n[[file.remove]]\ntext = 'words that the brief does not have'\n"),
             f"error: {BRIEF_PATH}, remove 1: "),
            (brief_list().replace(BRIEF_PATH, "evidence/primary/no-such-brief.md"),
             "error: evidence/primary/no-such-brief.md: "),
        ):
            with self.subTest(listed=listed):
                status, err = run(listed, "--out", str(out_dir))
                self.assertEqual(status, 2)
                self.assertTrue(err.startswith(message), err)
                self.assertFalse(out_dir.exists())
        # An output directory that cannot be used is not looked at: it is as it was, and the status is 3.
        out_dir.mkdir()
        (out_dir / "kept.txt").write_text("as it was\n", encoding="utf-8")
        status, err = run(self.FULL, "--out", str(out_dir))
        self.assertEqual(status, 3)
        self.assertTrue(err.endswith(closed), err[-200:])
        self.assertEqual([path.name for path in out_dir.iterdir()], ["kept.txt"])
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["copies", "passages.toml", "repository"])
        # With an output, that directory is refused.
        self.assertEqual(self.run_tool(self.FULL, "--out", str(out_dir))[0], 2)

    def test_messages_go_to_the_standard_error_only_and_the_status_is_the_same_without_it(self) -> None:
        class Failing(io.StringIO):
            def write(self, text: str) -> int:
                raise OSError(28, "No space left on device")

        def run(listed: str, stdout: object, stderr: object, *arguments: str) -> int:
            self.listed.write_text(listed, encoding="utf-8")
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                return labelling_copies.main([str(self.listed), "--root", str(self.root), *arguments])

        out_dir = self.tmp / "copies"
        unfound = brief_list("\n[[file.remove]]\ntext = 'words that the brief does not have'\n")
        # Without a standard error (it was closed before the start), with one that cannot be written to, and
        # with one that was closed since: an error of the list ends with status 2, and its message is not sent
        # to the standard output in its place.
        shut = io.StringIO()
        shut.close()
        shut_file = open(os.devnull, "w", encoding="utf-8")
        shut_file.close()
        for stderr in (None, Failing(), shut, shut_file):
            with self.subTest(stderr=stderr):
                out = io.StringIO()
                self.assertEqual(run(unfound, out, stderr, "--check"), 2)
                self.assertEqual(out.getvalue(), "")
                # A report that cannot be printed ends with status 3 and takes the copies away, also where the
                # message about it cannot be given.
                self.assertEqual(run(self.FULL, Failing(), stderr, "--out", str(out_dir)), 3)
                self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # Neither stream: nothing is written, and the status is 3.
        self.assertEqual(run(self.FULL, None, None, "--out", str(out_dir)), 3)
        self.assertFalse(out_dir.exists())
        # With both, the message of an error of the list is on the standard error.
        out, err = io.StringIO(), io.StringIO()
        self.assertEqual(run(unfound, out, err, "--check"), 2)
        self.assertEqual(out.getvalue(), "")
        self.assertTrue(err.getvalue().startswith(f"error: {BRIEF_PATH}, remove 1: "), err.getvalue())

    def test_the_removal_message_does_not_go_to_the_standard_output(self) -> None:
        # Where there is no standard error, ``print`` would send the message to the standard output, which can work
        # again after it failed once (at a character that it cannot hold).
        class FailsOnce(io.StringIO):
            failed = False

            def write(self, text: str) -> int:
                if not self.failed:
                    self.failed = True
                    raise OSError(28, "No space left on device")
                return super().write(text)

        out_dir = self.tmp / "copies"
        self.listed.write_text(self.FULL, encoding="utf-8")
        arguments = [str(self.listed), "--root", str(self.root), "--out", str(out_dir)]
        out = FailsOnce()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(None):
            status = labelling_copies.main(arguments)
        self.assertEqual((status, out.getvalue(), out_dir.exists()), (3, "", False))
        # The same for the message that the copies could not be removed.
        out = FailsOnce()
        with mock.patch.object(labelling_copies, "withdraw_copies", side_effect=OSError("not removed")) as withdraw:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(None):
                status = labelling_copies.main(arguments)
        withdraw.assert_called_once()
        self.assertEqual((status, out.getvalue()), (3, ""))

    def test_a_standard_error_that_cannot_be_written_to_does_not_change_the_status(self) -> None:
        # The tool as it is run, with a pipe whose reading end is closed as its standard error, and with what it
        # writes there held back as it is unless the environment says otherwise. What could not be sent on would
        # be tried again when the interpreter ends: that would fail once more, and the status would be 120.
        out_dir = self.tmp / "copies"
        env = {name: value for name, value in os.environ.items() if name != "PYTHONUNBUFFERED"}
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        # A list that cannot be used, and a report that cannot be printed because its reader has gone away too.
        for listed, both, expected in (("version = 1\n", False, 2), (self.FULL, True, 3)):
            with self.subTest(expected=expected):
                self.listed.write_text(listed, encoding="utf-8")
                reading, writing = os.pipe()
                os.close(reading)
                try:
                    done = subprocess.run(
                        [sys.executable, labelling_copies.__file__, str(self.listed), "--root", str(self.root),
                         "--out", str(out_dir)],
                        stdout=writing if both else subprocess.PIPE, stderr=writing, timeout=120, check=False, env=env,
                    )
                finally:
                    os.close(writing)
                self.assertEqual(done.returncode, expected)
                self.assertIn(done.stdout, (None, b""))
                self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])

    def test_the_streams_of_a_caller_are_left_as_they_are(self) -> None:
        # Code that calls ``main`` keeps its streams: what it had written there before the message or the report
        # that cannot be written, and what it writes there later, arrives.
        self.listed.write_text(self.FULL, encoding="utf-8")
        no_list, kept = str(self.tmp / "\u03bb.toml"), self.tmp / "kept.txt"
        failing = mock.patch.object(labelling_copies, "render", return_value="\u03bb")
        for name, first, expected in (("stderr", no_list, 2), ("stdout", str(self.listed), 3)):
            with self.subTest(name=name):
                with open(kept, "w", encoding="ascii", errors="strict") as stream:
                    stream.write("before\n")
                    with failing, contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                        with mock.patch.object(sys, name, stream):
                            status = labelling_copies.main([first, "--root", str(self.root), "--check"])
                    stream.write("after\n")
                self.assertEqual((status, kept.read_text(encoding="ascii")), (expected, "before\nafter\n"))

    def test_the_tool_run_from_a_shell_with_its_output_closed_gives_status_3_and_no_copies(self) -> None:
        shell = shutil.which("sh")
        if shell is None:
            self.skipTest("no shell with which to close the standard output of the tool")
        out_dir = self.tmp / "copies"
        self.listed.write_text(self.FULL, encoding="utf-8")
        env = {name: value for name, value in os.environ.items() if name != "PYTHONUNBUFFERED"}
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        call = [sys.executable, labelling_copies.__file__, str(self.listed), "--root", str(self.root),
                "--out", str(out_dir), "--json"]
        # The standard output closed, as a shell closes it with ">&-".
        done = subprocess.run(
            [shell, "-c", 'exec "$0" "$@" >&-', *call], stderr=subprocess.PIPE, timeout=120, check=False, env=env
        )
        err = done.stderr.decode("utf-8", "replace")
        self.assertEqual(done.returncode, 3, err)
        self.assertIn("OSError: the standard output is closed, so the report cannot be printed", err)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # The standard error closed as well: the same status, and no copies.
        done = subprocess.run([shell, "-c", 'exec "$0" "$@" >&- 2>&-', *call], timeout=120, check=False, env=env)
        self.assertEqual(done.returncode, 3)
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # The standard error closed and a list that cannot be used: status 2, and nothing on the standard output.
        self.listed.write_text("version = 1\n", encoding="utf-8")
        done = subprocess.run(
            [shell, "-c", 'exec "$0" "$@" 2>&-', *call], stdout=subprocess.PIPE, timeout=120, check=False, env=env
        )
        self.assertEqual((done.returncode, done.stdout), (2, b""))

    def test_a_reader_that_has_gone_away_gives_status_3_and_no_copies(self) -> None:
        # The tool as it is run, with a pipe whose reading end is closed as its output, and with the output
        # held back as it is unless the environment says otherwise. The tool sends the report on at once, so
        # that the failure shows while the copies can still be removed. What could not be sent on may still be
        # held (the short summary is). The interpreter would try it again when it ends: that would fail once
        # more, and the status would be 120. An encoding that the environment sets could be the ground instead.
        out_dir = self.tmp / "copies"
        self.listed.write_text(self.FULL, encoding="utf-8")
        env = {name: value for name, value in os.environ.items() if name not in ("PYTHONUNBUFFERED", "PYTHONIOENCODING")}
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        for form in (["--json"], []):
            with self.subTest(form=form):
                reading, writing = os.pipe()
                os.close(reading)
                try:
                    done = subprocess.run(
                        [sys.executable, labelling_copies.__file__, str(self.listed), "--root", str(self.root),
                         "--out", str(out_dir), *form],
                        stdout=writing, stderr=subprocess.PIPE, timeout=120, check=False, env=env,
                    )
                finally:
                    os.close(writing)
                err = done.stderr.decode("utf-8", "replace")
                self.assertEqual(done.returncode, 3, err)
                self.assertTrue(
                    err.startswith("error: the report could not be printed, so the copies were removed again\n"), err
                )
                self.assertIn("BrokenPipeError", err)
                self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["passages.toml", "repository"])
        # The same call with an output that can be written ends with status 0 and the copies.
        done = subprocess.run(
            [sys.executable, labelling_copies.__file__, str(self.listed), "--root", str(self.root),
             "--out", str(out_dir), "--json"],
            capture_output=True, timeout=120, check=False, env=env,
        )
        self.assertEqual((done.returncode, done.stderr), (0, b""))
        self.assertEqual(json.loads(done.stdout.decode("utf-8"))["totals"]["files"], 2)
        self.assertTrue((out_dir / RECORD_PATH).is_file())

    def test_the_directory_in_which_the_copies_are_first_written_is_outside_the_repository_too(self) -> None:
        # A repository whose own directory has the name of that directory.
        root = self.tmp / "copies.partial"
        self.root.rename(root)
        self.listed.write_text(self.FULL, encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = labelling_copies.main([str(self.listed), "--root", str(root), "--out", str(self.tmp / "copies")])
        self.assertEqual((status, out.getvalue()), (2, ""))
        self.assertEqual(
            err.getvalue(),
            f"error: {self.tmp / 'copies'}: the copies go to a directory outside the repository, and so does the "
            "directory beside it in which they are written first (copies.partial)\n",
        )
        self.assertEqual(sorted(path.name for path in self.tmp.iterdir()), ["copies.partial", "passages.toml"])
        self.assertEqual(sorted(path.name for path in root.iterdir()), ["evidence", "governance"])


if __name__ == "__main__":
    unittest.main()
