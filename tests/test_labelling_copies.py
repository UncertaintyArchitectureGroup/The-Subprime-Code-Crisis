"""Labellers' copies (#236, *After a rule change*): passages removed by
script from a filed list, the fields of the pre-registration record kept."""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import re
import tempfile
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

    def test_the_reason_code_neighbour_is_found_however_the_marks_pair(self) -> None:
        def count(text: str) -> int:
            return len(labelling_copies.neighbour_hits(text))

        # In running text the word is no label; in a code span it is.
        self.assertEqual(count("A named neighbour of it, and `neighbour, ALT-3`."), 1)
        self.assertEqual(count("The cell reads `ALT-3, neighbour` there."), 1)
        # A stray mark in an earlier paragraph, or in the same one, does not hide it; two marks a side do not either.
        self.assertEqual(count("A stray ` mark.\n\nIt stays `neighbour, ALT-3` as before."), 1)
        self.assertEqual(count("A stray ` mark and `neighbour, ALT-3` here."), 1)
        self.assertEqual(count("It reads ``neighbour, ALT-3`` there."), 1)
        # A code span does not reach across a blank line, also where the blank line is quoted.
        self.assertEqual(count("One ` mark, then a neighbour.\n\nA second ` mark."), 0)
        self.assertEqual(count("> One ` mark, then a neighbour.\n>\n> A second ` mark."), 0)
        self.assertEqual(count("One `code that goes on\nwith the neighbour` in it."), 1)
        # In a fenced block the word is code, with or without a blank line in the block.
        self.assertEqual(count("```\nfirst\n\nneighbour, ALT-3\n```\n\nA neighbour.\n"), 1)
        # Beside a letter, a digit or an underscore it is another word.
        self.assertEqual(count("`neighbours`, `neighbourhood`, `a_neighbour` and `neighbour2`"), 0)
        # A run of marks is closed only by a run of the same length.
        self.assertEqual(count("A `` double mark, then a neighbour, then ` a single one."), 0)
        self.assertEqual(count("It reads ``a ` neighbour`` there."), 1)
        # An HTML comment is not code.
        self.assertEqual(count("<!--\na neighbour of it\n-->\n"), 0)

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
        # Two backslashes are a backslash that escapes nothing, so the bar after them ends the cell; three escape it.
        table = "| Source | Direction |\n|---|---|\n| a \\\\| Context |\n| a \\\\\\| b | Mixed |\n"
        self.assertEqual(
            [(table[start:end], column) for start, end, column in labelling_copies.column_cells(table)],
            [("Context", "Direction"), ("Mixed", "Direction")],
        )
        # Rows with bars and no row of dashes under the first are not a table.
        rows = "| Card | Direction |\n| REV-1 | Context |\n| REV-2 | Mixed |\n"
        self.assertEqual(labelling_copies.column_cells(rows), [])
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
        # A heading without the indentation ends the field too.
        headed = RECORD.replace(self.COMPARATOR, self.COMPARATOR + "## Next part\n\n")
        self.assertEqual(self.field_text(headed, "Comparator"), self.COMPARATOR)
        # A field that is a paragraph ends at a blank line, whatever follows it, and at an item that is not
        # indented; an indented item directly under it is read with it.
        plain = "Falsifier: as computed.\n"
        for after, whole in (("\n  More that is indented.\n\n", plain), ("- An item.\n\n", plain),
                             ("  - An indented item.\n\n", plain + "  - An indented item.\n")):
            with self.subTest(after=after):
                record = RECORD.replace(self.FALSIFIER, "\n" + plain + after)
                self.assertEqual(self.field_text(record, "Falsifier"), whole)
        # Indentation is counted in characters, a limit the documentation names: under an item indented by two
        # spaces, an item indented by four spaces is nested in it and one indented by a tab is not.
        item = "  - Comparator: the same handoff before.\n"
        for indent, nested in (("    ", True), ("\t", False)):
            with self.subTest(indent=indent):
                record = RECORD.replace(self.COMPARATOR, f"\nA note.\n\n{item}{indent}- a nested note\n\n")
                rest = f"{indent}- a nested note\n" if nested else ""
                self.assertEqual(self.field_text(record, "Comparator"), item + rest)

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
        # A line of text without the mark is a wrapped line of the field; a list item without it is not.
        lazy = quoted.replace(falsifier, "> - Falsifier: stable or lower\nvolume, which reads `Weakens`.\n")
        result = one(listed, lazy)
        self.assertEqual(result.unaccounted, [])
        self.assertIn({"term": "Weakens", "copy_line": 15, "field": "Falsifier"}, result.report["in_fields"])
        outside = quoted.replace(falsifier, "> - Falsifier: as computed.\n  - The row reads `Weakens`.\n")
        self.assertEqual(self.field_text(outside, "Falsifier"), "> - Falsifier: as computed.\n")
        self.assertEqual(lines_of(one(listed, outside).unaccounted), [("Weakens", 15)])
        # There a numbered line begins a list only with the number 1, also after a numbered field.
        for number, lines in (("12", 2), ("1", 1)):
            with self.subTest(number=number):
                numbered = quoted.replace(
                    falsifier, f"> 7. Falsifier: stable or lower volume over month\n{number}. The size is a fifth.\n"
                )
                self.assertEqual(self.field_text(numbered, "Falsifier").count("\n"), lines)

    def test_a_line_that_begins_like_a_list_number_is_read_as_markdown_reads_it(self) -> None:
        # After a bulleted field such a line is a wrapped line of the field.
        wrapped = RECORD.replace(self.PREDICTION, "- Prediction: the volume rises over month\n12. The size is a fifth.\n")
        self.assertTrue(self.field_text(wrapped, "Prediction").endswith("12. The size is a fifth.\n"))
        self.refused(wrapped, "The size is a fifth.", "Prediction")
        # The same after a field that is a paragraph.
        paragraph = RECORD.replace(
            self.PREDICTION, "\nPrediction: the volume rises over month\n12. The size is a fifth.\n\n"
        )
        self.assertTrue(self.field_text(paragraph, "Prediction").endswith("12. The size is a fifth.\n"))
        # The number 1 begins a list, and so does any number after a numbered field.
        for text in ("- Prediction: the volume rises.\n1. A list of its own, `Weakens`.\n",
                     "- Prediction: the volume rises.\n01) A list of its own, `Weakens`.\n",
                     "6. Prediction: the volume rises.\n12. The next item, `Weakens`.\n"):
            with self.subTest(text=text):
                record = RECORD.replace(self.PREDICTION, text)
                self.assertEqual(self.field_text(record, "Prediction"), text.splitlines(keepends=True)[0])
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

    def test_a_field_begins_a_list_item_a_table_row_or_a_paragraph(self) -> None:
        plain = "Comparator: the same handoff before.\n"
        for before in ("\n", "\n## Part two\n", "\n| a | b |\n", "\n```\ncode\n```\n", "\n<!-- a note -->\n"):
            with self.subTest(before=before):
                record = RECORD.replace(self.COMPARATOR, before + plain + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), plain)
        # The first line of the file begins one too.
        self.assertEqual(self.field_text(plain + "\n" + RECORD.replace(self.COMPARATOR, ""), "Comparator"), plain)
        # After a line of text it is the next line of that text.
        with self.assertRaisesRegex(ListError, "no field 'Comparator'"):
            labelling_copies.field_regions(RECORD.replace(self.COMPARATOR, "\nSome text that goes on\n" + plain + "\n"))
        # A table row is a field wherever it stands, and so is a line with a list mark or number before the name.
        for row in ("| Comparator | the same handoff before. |\n", "- " + plain, "12. " + plain):
            with self.subTest(row=row):
                record = RECORD.replace(self.COMPARATOR, "\nSome text that goes on\n" + row + "\n")
                self.assertEqual(self.field_text(record, "Comparator"), row)
        # A quotation that opens with the line begins a paragraph; a line that follows a quoted line continues it.
        opened = RECORD.replace(self.COMPARATOR, "\nSome text that goes on\n> " + plain + "\n")
        self.assertEqual(self.field_text(opened, "Comparator"), "> " + plain)
        with self.assertRaisesRegex(ListError, "no field 'Comparator'"):
            labelling_copies.field_regions(RECORD.replace(self.COMPARATOR, "\n> Some text that goes on\n" + plain + "\n"))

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
            r"the fields of the copy differ from those of the record \(first at the field 'section Sibling measures' "
            r"in line 19 of the record\)",
        ):
            one(record_list("\n[[file.remove]]\ntext = '## Post hoc changes'\n", self.POST_HOC, sections=sections), RECORD)
        # A removal directly under a field, with no blank line between, would make the marker a line of that field.
        known = "- Registered sources already known (IDs): P-2026-01.\n"
        record = RECORD.replace(known, known + "- Old note: the row read Weakens.\n")
        with self.assertRaisesRegex(
            ListError, r"first at the field 'Registered sources already known' in line 17 of the record"
        ):
            one(record_list("\n[[file.remove]]\ntext = '- Old note: the row read Weakens.'\n", self.SIBLING, self.POST_HOC), record)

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
        # A numbered item, a quoted item, a paragraph and a table row.
        for old, new in (
            ("- Comparator: the same handoff before.\n", "4. Comparator: the same handoff before.\n"),
            ("- Comparator: the same handoff before.\n", "> - Comparator: the same handoff before.\n"),
            ("- Comparator: the same handoff before.\n", "\nComparator: the same handoff before.\n\n"),
            ("- Comparator: the same handoff before.\n", "\n| Comparator | the same handoff before. |\n\n"),
            ("- Comparator:", "- *Comparator*:"),
            ("- Comparator:", "4) Comparator:"),
            ("- Comparator:", "1234. Comparator:"),
            ("- Comparator:", "- COMPARATOR:"),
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
                regions = labelling_copies.field_regions(record.read_text(encoding="utf-8"), where=record.name)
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
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            labelling_copies.main([str(self.listed), "--root", str(self.root)])


if __name__ == "__main__":
    unittest.main()
