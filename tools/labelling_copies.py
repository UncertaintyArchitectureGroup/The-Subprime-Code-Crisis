#!/usr/bin/env python3
"""Make the labellers' copies of briefs and pre-registration records (#236).

*After a rule change* (governance/hypothesis-evaluation.md, *Consistent and
Not informative*) has the labellers of a re-labelled matrix work from copies
of the briefs and of the pre-registration record "from which every statement
of the direction, reason code or strength that a source's row has, had or was
expected to have has been removed by script, from a list of passages filed
with the labelling record; the fields of the pre-registration record are not
removed". This tool is such a script. It removes the listed sections and
passages, refuses to remove any part of a field, and writes nothing while a
label is left outside the fields that the list does not account for.

The list is a TOML file:

    version = 1

    [[file]]
    path = "evidence/primary/2026-example.md"
    remove_sections = ["Hypothesis cards this source bears on (AC-2)"]

    [[file.remove]]
    text = '''
    This source appears in these matrix rows: HUM-3 `Weakens` / `Weak`.
    '''

    [[file.remove]]
    text = "Cannot distinguish (indirect)"
    occurrences = 3

    [[file.keep]]
    text = "Consistent with earlier studies, the authors report"
    reason = "the authors' own words about earlier work, not a row"

    [[file]]
    path = "governance/reviews/issue-1-2026-01-01-preregistration.md"
    field_sections = ["Sibling measures"]

``path`` is a Markdown file under ``evidence/`` (a brief, or the registry) or
under ``governance/reviews/`` (a pre-registration record), relative to the
repository root. A file is listed once; a file with nothing to remove is
listed without passages, and is still checked. A path that is a symbolic
link, or lies under one, is refused.

Lines are counted as the report counts them: only a line feed ends a line. A
line inside a fenced code block, or inside an HTML comment that begins a
line, is neither a heading nor the beginning of a field.

``remove_sections`` names whole sections by the text of their headings. A
heading is a line that begins with one to six ``#`` marks and then white
space or the end of the line; a run of marks that closes the line is not part
of its text. A name must be the text of exactly one heading of the file. The
heading and all that stands under it, to the next heading of the same or a
higher level, give way to one marker. Sections are removed before passages,
and a section that lies in another listed section is refused. A section also
takes whatever findings stand under its heading, so it is named only where
all of it states the direction, code or strength of rows; elsewhere the
statements are listed as passages.

``remove`` passages are taken in the order of the list. A passage is found
wherever its words follow one another with white space between them, so line
breaks and indentation need not be copied, and neither need the ``>`` marks
that begin the lines of a block quote; letter case and every other character
must match, and a passage that begins or ends with a letter, a digit or an
underscore is found at word edges only. It must be found exactly
``occurrences`` times (1 unless stated) in what is left of the file when its
turn comes; each place is replaced by the marker ``[passage removed]``.

In a pre-registration record a field is a list item, a paragraph or a table
row that begins with a field name of the template in governance/templates.md
and has a colon, or the bar of a table cell, after it on the same line:
directly after the name, or after words that go on from it as the template's
labels do (``and what each predicts``, ``in those settings``, ``of the same
symptom at this handoff``, or any words that begin with a comma, a semicolon
or an opening bracket). The name may be in any letter case, in a block quote,
behind a list mark or number, and in emphasis marks: these are the forms in
which the validator reads the field ``Written before assessing``. Unlike the
validator, this tool reads the name only where its line begins a list item, a
table row or a paragraph (the first line of the file; a line after a blank
line, a heading, a table row, a fenced code block or an HTML comment; or the
line with which a quotation opens). A line that begins with a list mark or
number, or with the bar of a table row, and then a field name is read as a
list item or a table row wherever it stands. Any other line in the middle of
a paragraph or of a list item's text that begins with a field name is not a
field, so what it says can be removed and its labels are checked; the report
lists every such line under ``not_fields``.

A field that is a list item runs to the end of the item: whatever follows it
with a deeper indentation belongs to it, across blank lines, be it text, a
nested item, a table, a quotation or a fenced block, and so does a wrapped
line without indentation. The next item at the field's own depth or above
ends it. A line that begins like a list number is that next item only after a
numbered field, where the number is 1, or where it begins a field; elsewhere
it is a wrapped line, as Markdown reads it (so a numbered item of an outer
list that follows a bulleted field nested in that list is read as part of the
field). A field that is a paragraph ends at a blank line or at an item that
is not indented. A heading, a table row, a fenced code block, an HTML comment
and a quotation that opens end either kind unless they are indented under the
field's item. A table row is a field by itself. Where the field stands in a
block quote, each line after it is read as it stands in that quotation: a
blank line without the quotation's marks ends the quotation and the field, a
line of text without them is a wrapped line, and a list item without them is
not part of the field. The report gives the lines of every field under
``field_lines``.

Every section whose heading ``field_sections`` names is a field too; the
sections may not lie in one another, and a section that holds a field of the
template, or whose heading is of the first level, is refused. A passage or a
section that reaches into a field is refused. A record in which one of the
ten fields that every part has is not found at all is refused as well. The
report counts the fields found under each name, and the summary says so when
the ten are not found the same number of times: a dated entry may restate
some fields only, and a field written in a form this tool does not read would
show in the same way.

After the removal the copy is searched for labels: the direction values of
both matrix formats, the six ``Not informative`` codes and the four
measurement rivals, written exactly as the rules write them, also where a
line break parts their words or follows the hyphen of a code, in a block
quote too; and the strength words ``weak``, ``moderate`` and ``strong`` in
any letter case. A letter, a digit or an underscore beside such a word makes
it another word; a hyphen does not. The word ``neighbour`` is a label where
it reads as the reason code: inside a code span as Markdown pairs its marks,
directly after a backtick, or in a fenced code block. It is looked for in the
file of the repository as well as in the copy, so that a removal which takes
one mark of a code span does not hide it.

What is left of a table cell under a column whose heading begins with the
word ``Direction``, ``Reason``, ``Strength``, ``Verdict``, ``Certainty`` or
``Judgment`` is a label too, whatever its words: a brief's table of the cards
it bears on has a ``Direction`` column with values such as ``Context`` and
``Mixed``, which are not labels of a matrix. A table is a row that begins
with a bar and has a row of dashes under it, with the rows that follow; a bar
that a backslash escapes does not end a cell. The columns are read in the
file of the repository, so a removed header row does not hide the rows under
it.

A label inside a field is reported and left. Any other label must lie inside
a ``keep`` passage, which is found in the copy in the same way as a
``remove`` passage, the same number of times as it states, and gives the
reason why the label is not a statement about a row. A ``keep`` passage that
covers no label, or only labels that an earlier one covers, is refused.

The report also lists, as ``prose``, every place outside the fields where a
word of direction is left in running text (forms of ``supports``,
``weakens`` and ``contradicts``; ``support`` after a helping word such as
``not``, ``may`` or ``to``, after ``some`` or ``the``, and before ``for`` or
``to``; ``consistent with``, ``cannot distinguish`` and ``not informative``;
in any letter case), where a verdict of the validator's list is named
(``Open`` only in code or emphasis marks, or after ``remains``, ``stays`` or
``still``), or where a table cell or a code span begins with ``Not
applicable``. These are not checked. They are listed so that the labelling
record can say what the labellers could nevertheless see.

What the tool cannot do. It cannot tell whether a sentence without these
words states a direction; the author of the list and the independent reviewer
read for that. It does not read a label that markup splits or that is spelt
with other characters than the rules' own (a character reference, a soft
hyphen or a space of no width inside a word, another kind of hyphen), a table
whose rows do not begin with a bar, a label column under another heading than
the six, or an HTML table. A heading that is underlined with ``=`` or ``-``,
indented, or in a block quote is not read as a heading, so it does not end a
named section, which then runs further; the report gives the lines of every
removal. A line of three or more backticks or tildes opens a fenced block
however far it is indented. A fenced block or an HTML comment that is never
closed runs to the end of the file, also where the quotation or the list item
that holds it has ended, and a code block that is marked by indentation alone
is read as ordinary text. Indentation is counted in characters, so a tab
counts as one space. A byte order mark at the start of a file is read as part
of its first line. Whether every source of a matrix has its file in the list
is not checked here: the list names files, not rows.

Usage:
    python3 tools/labelling_copies.py passages.toml --check
    python3 tools/labelling_copies.py passages.toml --check --json
    python3 tools/labelling_copies.py passages.toml --out /tmp/copies --json

``--out`` names a directory outside the repository that does not exist or is
empty; each copy is written under it at the path of its source. The copies
are written to a directory beside it first (its name with ``.partial``) and
moved into place when all are written, so a failure leaves none behind.
``--json`` prints the report as JSON in place of the summary; it is the same
in both modes. It gives the SHA-256 of this tool, of the list, of each file
and of each copy; for each file how many of its characters were removed; for
each removal its lines, its text (the middle left out where it is long) and
what stands before and after it; and for each kept label the text of its
``keep`` passage and the words around the label. A ``source_line`` counts
lines of the file in the repository and a ``copy_line`` counts lines of the
copy.

Exit status: 0 when the copies are, or with ``--check`` would be, written; 1
when a label is left that the list does not account for, and for nothing
else; 2 when the list, a file or the output directory cannot be used as
given: the list is not in the format above, a listed path is a symbolic
link or leads out of the repository, a file cannot be read or already holds
the marker, a section is not found once or lies in another listed section, a
passage to remove or to keep is not found the stated number of times, a
section or passage reaches into a field, a removal would change where a field
begins or ends, a ``keep`` passage covers no label of its own, a record lacks
one of the ten fields, a named field section holds a field, is a title or
lies in another, or the output directory cannot be used; 3 when the tool
itself fails, with the trace of the error. No copy is written unless the
status is 0.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tomllib
import traceback
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.repository_validator.evidence_matrix import (  # noqa: E402
    DIRECTIONS,
    DIRECTIONS_V2,
    MEASUREMENT_CODES,
    NEIGHBOUR,
    NOT_INFORMATIVE_CODES,
    STRENGTHS,
    VERDICTS,
)

FORMAT_VERSION = 1
MARKER = "[passage removed]"
EVIDENCE = "evidence"
PREREGISTRATION = "pre-registration"
ROOTS = {"evidence/": EVIDENCE, "governance/reviews/": PREREGISTRATION}
# The lists of labels, strengths and verdicts are the validator's own, so the
# two cannot drift apart.
LABEL_TERMS = tuple(dict.fromkeys(DIRECTIONS_V2 + DIRECTIONS + NOT_INFORMATIVE_CODES + MEASUREMENT_CODES))
# The columns of a matrix and of the summary of findings that hold labels, and
# the two headings under which briefs state a direction: a table of the cards
# a brief bears on has "Direction" or "Judgment", with values such as
# "Context" and "Mixed" that are not labels of a matrix.
LABEL_COLUMNS = ("Direction", "Reason", "Strength", "Verdict", "Certainty", "Judgment")
# Field names of the pre-registration template (governance/templates.md). The
# first ten are in every part of every record.
CORE_FIELDS = (
    "Written before assessing",
    "Population and setting",
    "Exposure or intervention",
    "Comparator",
    "Outcome, unit and horizon",
    "Prediction",
    "Falsifier",
    "Competing explanations",
    "Expected strongest test type",
    "Registered sources already known",
)
OCCURRENCE_FIELDS = (
    "Occurrence proposition",
    "Settings and comparison period",
    "AI-use indicator",
    "Sibling measures",
    "Measurement rivals considered",
)
# What a line that is not an ordinary line of the text lies in.
FENCED = "a fenced code block"
COMMENT = "an HTML comment"
WRAPPED = "the middle of a paragraph or of a list item"

_EDGE = r"A-Za-z0-9_"
# White space between two words of a label or a passage. After a line feed the
# marks of a block quote that begin the next line belong to it, so that words
# wrapped inside a quotation are found. Each alternative can match a stretch
# in one way only, so a long run of white space is not searched twice.
_GAP = r"(?:[^\S\n]+(?:\n(?:[^\S\n]|>)*)*|(?:\n(?:[^\S\n]|>)*)+)"
_BREAK = re.compile(r"\n(?:[^\S\n]|>)*")


def _spaced(words: list[str]) -> str:
    return _GAP.join(re.escape(word) for word in words)


def _term(term: str) -> str:
    """The pattern of a label: its words with white space between them, and a
    line break allowed after the hyphen of a code."""
    return _spaced(term.split()).replace(r"\-", r"\-(?:[^\S\n]*\n(?:[^\S\n]|>)*)?")


def _flat(text: str) -> str:
    """The words of the text with one space between them, without the marks of
    a block quote that begin a line and without a break after a hyphen."""
    return " ".join(_BREAK.sub(" ", text).split()).replace("- ", "-")


_LABEL = re.compile(
    "|".join(
        rf"(?<![{_EDGE}]){_term(term)}(?![{_EDGE}])" for term in sorted(LABEL_TERMS, key=len, reverse=True)
    )
)
_STRENGTH = re.compile(rf"(?<![{_EDGE}])(?:{'|'.join(STRENGTHS)})(?![{_EDGE}])", re.IGNORECASE)
# A code span as Markdown pairs its marks: a run of backticks, closed by the
# next run of the same length before the paragraph ends. A run without such a
# partner is ordinary text and pairs with nothing.
_CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)((?:(?!\n(?:[^\S\n]|>)*\n).)+?)(?<!`)\1(?!`)", re.DOTALL)
_NEIGHBOUR = re.compile(rf"(?<![{_EDGE}]){re.escape(NEIGHBOUR)}(?![{_EDGE}])")
_MARKED_NEIGHBOUR = re.compile(rf"(?<=`){re.escape(NEIGHBOUR)}(?![{_EDGE}])")
# A field of the record: its name at the start of a list item, a paragraph, a
# block quote or a table row, in any letter case, with emphasis marks allowed
# around it. The name is followed by a colon or a table bar, or by the rest of
# the template's label (which begins with a comma, a semicolon or a bracket,
# or is one of the three tails below) and then a colon or a bar on the same
# line. Words that only begin like a field name ("Prediction 2 says: ...")
# are not a field. The forms are those in which the validator reads ``Written
# before assessing`` (tools/repository_validator/derived_verdict.py); whether
# the line begins a list item, a table row or a paragraph is decided apart
# from this pattern.
_FIELD_START = re.compile(
    r"[ \t>]*(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(?:\|[ \t]*)?[*_`]*("
    + "|".join(re.escape(name) for name in CORE_FIELDS + OCCURRENCE_FIELDS)
    + r")(?: and what each predicts| in those settings| of the same symptom at this handoff)?"
    + r"[*_`?]*[ \t]*(?:[:|]|[,;(][^\n]*?[:|])",
    re.IGNORECASE,
)
_FIELD_NAMES = {name.casefold(): name for name in CORE_FIELDS + OCCURRENCE_FIELDS}
_ITEM = re.compile(r"(?P<indent>[ \t]*)(?P<mark>[-*+]|[0-9]+[.)])[ \t]+")
_QUOTE = re.compile(r"(?:[ \t]*>[ \t]?)*")
_QUOTE_MARK = re.compile(r"[ \t]*>[ \t]?")
_NEXT_UNIT = re.compile(r"[ \t>]*(?:#{1,6}(?:[ \t]|$)|\|)")
# A heading: one to six marks, then its text, which may be empty; a run of
# marks after a space at the end of the line closes the heading and is not
# part of the text.
_HEADING = re.compile(r"(#{1,6})(?:[ \t]+(.*?))??(?:[ \t]+#+)?[ \t]*$")
_FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
_FENCE_OPEN = re.compile(r"[ \t>]*(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(`{3,}|~{3,})")
_COMMENT_START = re.compile(r"[ \t>]*<!--")
_LINE = re.compile(r"[^\n]*\n|[^\n]+")
_ROW = re.compile(r"[ \t>]*\|")
_DELIMITER = re.compile(r"[ \t>]*\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
# A bar ends a cell unless a backslash escapes it; two backslashes are a
# backslash that escapes nothing.
_BAR = re.compile(r"(?<!\\)(?:\\\\)*(\|)")
_HEADER_WORD = re.compile(r"[\W_]*([^\W\d_]+)")
_COLUMN_NAMES = {name.casefold(): name for name in LABEL_COLUMNS}


def _verdict_pattern() -> str:
    """The verdicts of the validator's list as they stand in running text:
    the words of each with white space between them, any dash for its dash.
    ``Open`` is an everyday word, so it is taken only in code or emphasis
    marks, or after "remains", "stays" or "still", and with its capital."""
    names = []
    for verdict in VERDICTS:
        if verdict == "Open":
            continue
        words = verdict.split()
        pattern = ""
        for number, word in enumerate(words):
            if number:
                pattern += r"\s*" if word in ("—", "/") or words[number - 1] in ("—", "/") else _GAP
            pattern += "[—–-]" if word == "—" else re.escape(word)
        names.append(pattern)
    names.append(r"(?-i:(?<=[`*_])Open(?=[`*_]))")
    names.append(rf"\b(?:remains?|stays?|still){_GAP}[`*_]*(?-i:Open)\b")
    return "|".join(names)


PROSE_TERMS = (
    (
        "supports",
        re.compile(
            r"\bsupport(?:s|ed|ing|ive)\b"
            rf"|\bin{_GAP}support{_GAP}of\b|\bsupport{_GAP}(?:for|to)\b|\b(?:some|the){_GAP}support\b"
            rf"|\b(?:not|to|may|might|would|could|can|cannot|does|do|did|will|should){_GAP}support\b",
            re.I,
        ),
    ),
    ("weakens", re.compile(r"\bweaken(?:s|ed|ing)?\b", re.I)),
    ("contradicts", re.compile(r"\bcontradict(?:s|ed|ing|ion|ions|ory)?\b", re.I)),
    ("consistent with", re.compile(rf"\b(?:in)?consistent{_GAP}with\b", re.I)),
    ("cannot distinguish", re.compile(rf"\bcannot{_GAP}distinguish\b", re.I)),
    ("not informative", re.compile(rf"\bnot{_GAP}informative\b", re.I)),
    ("verdict", re.compile(_verdict_pattern(), re.I)),
    ("not applicable", re.compile(rf"(?<=[|`])[ \t]*Not{_GAP}applicable\b")),
)


class ListError(ValueError):
    """The list, a file or the output directory cannot be used as given."""


@dataclass(frozen=True)
class Passage:
    text: str
    occurrences: int = 1
    reason: str = ""


@dataclass(frozen=True)
class FileEntry:
    path: str
    kind: str
    remove: tuple[Passage, ...] = ()
    keep: tuple[Passage, ...] = ()
    field_sections: tuple[str, ...] = ()
    remove_sections: tuple[str, ...] = ()


@dataclass(frozen=True)
class Region:
    start: int
    end: int
    name: str


@dataclass
class FileResult:
    path: str
    copy: str
    report: dict
    unaccounted: list[dict] = field(default_factory=list)


def _shorten(text: str, limit: int = 70) -> str:
    flat = " ".join(text.split())
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def _only_keys(table: dict, allowed: set[str], where: str) -> None:
    unknown = sorted(set(table) - allowed)
    if unknown:
        raise ListError(f"{where}: unknown key {', '.join(unknown)}")


def _passage(raw: object, where: str, keep: bool) -> Passage:
    if not isinstance(raw, dict):
        raise ListError(f"{where}: not a table")
    _only_keys(raw, {"text", "occurrences", "reason"} if keep else {"text", "occurrences"}, where)
    text = raw.get("text")
    if not isinstance(text, str) or not text.split():
        raise ListError(f"{where}: text is missing or empty")
    if not keep and MARKER in text:
        raise ListError(f"{where}: a passage to remove cannot contain the marker {MARKER}")
    occurrences = raw.get("occurrences", 1)
    if type(occurrences) is not int or occurrences < 1:
        raise ListError(f"{where}: occurrences must be a whole number of 1 or more")
    reason = raw.get("reason", "")
    if keep and (not isinstance(reason, str) or not reason.strip()):
        raise ListError(f"{where}: a passage that is kept needs a reason")
    return Passage(text, occurrences, reason.strip() if keep else "")


def _passages(raw: object, where: str, keep: bool) -> tuple[Passage, ...]:
    if not isinstance(raw, list):
        raise ListError(f"{where}: not an array of tables")
    return tuple(_passage(item, f"{where} {number}", keep) for number, item in enumerate(raw, 1))


def kind_of(path: str) -> str:
    """``evidence`` or ``pre-registration``, from where the file lies."""
    pure = PurePosixPath(path)
    if (
        "\\" in path
        or any(ord(char) < 32 or ord(char) == 127 for char in path)
        or pure.is_absolute()
        or ".." in pure.parts
        or str(pure) != path
    ):
        raise ListError(f"{path!r}: not a plain path relative to the repository root")
    if pure.suffix != ".md":
        raise ListError(f"{path}: not a Markdown file")
    for prefix, kind in ROOTS.items():
        if path.startswith(prefix):
            return kind
    raise ListError(f"{path}: not under {' or '.join(ROOTS)}")


def read_list(text: str) -> list[FileEntry]:
    """The entries of a list of passages. Raises ``ListError`` on any key,
    type or path the format does not have."""
    try:
        data = tomllib.loads(text)
    except tomllib.TOMLDecodeError as error:
        raise ListError(f"the list is not valid TOML: {error}") from error
    _only_keys(data, {"version", "file"}, "the list")
    version = data.get("version")
    if type(version) is not int or version != FORMAT_VERSION:
        raise ListError(f"the list: version must be {FORMAT_VERSION}")
    files = data.get("file")
    if not isinstance(files, list) or not files:
        raise ListError("the list names no file")
    entries: list[FileEntry] = []
    seen: set[str] = set()
    for number, item in enumerate(files, 1):
        if not isinstance(item, dict):
            raise ListError(f"file {number}: not a table")
        _only_keys(item, {"path", "remove", "keep", "field_sections", "remove_sections"}, f"file {number}")
        path = item.get("path")
        if not isinstance(path, str) or not path:
            raise ListError(f"file {number}: path is missing")
        kind = kind_of(path)
        if path in seen:
            raise ListError(f"{path}: listed twice")
        seen.add(path)
        named = {}
        for key in ("field_sections", "remove_sections"):
            named[key] = item.get(key, [])
            if not isinstance(named[key], list) or not all(
                isinstance(name, str) and name.strip() for name in named[key]
            ):
                raise ListError(f"{path}: {key} must be an array of heading texts")
        sections = named["field_sections"]
        if sections and kind != PREREGISTRATION:
            raise ListError(f"{path}: field_sections applies to a pre-registration record only")
        entries.append(
            FileEntry(
                path=path,
                kind=kind,
                remove=_passages(item.get("remove", []), f"{path}, remove", keep=False),
                keep=_passages(item.get("keep", []), f"{path}, keep", keep=True),
                field_sections=tuple(name.strip() for name in sections),
                remove_sections=tuple(name.strip() for name in named["remove_sections"]),
            )
        )
    return entries


def passage_pattern(text: str) -> re.Pattern[str]:
    """The words of the passage with white space between them (and, at a line
    break, the marks of a block quote), at word edges where the passage begins
    or ends with a letter, digit or underscore."""
    words = text.split()
    before = r"(?<!\w)" if re.match(r"\w", words[0]) else ""
    after = r"(?!\w)" if re.match(r"\w", words[-1][-1]) else ""
    return re.compile(before + _spaced(words) + after)


def _lines(text: str) -> list[str]:
    """The lines of the text with their line ends. Only a line feed ends a
    line, which is also how the report counts lines."""
    return _LINE.findall(text)


def _line(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def _excerpt(text: str, start: int, end: int, width: int = 70) -> str:
    left, right = max(0, start - width), min(len(text), end + width)
    return ("…" if left else "") + " ".join(text[left:right].split()) + ("…" if right < len(text) else "")


def _line_starts(text: str) -> list[int]:
    starts, position = [], 0
    for line in _lines(text):
        starts.append(position)
        position += len(line)
    return starts


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" \t"))


def _unquoted(line: str) -> str:
    return _QUOTE.sub("", line, count=1)


def _quote_marks(line: str) -> int:
    """How many marks of a block quote begin the line."""
    return _QUOTE.match(line).group(0).count(">")


def _within(line: str, marks: int) -> tuple[int, str]:
    """The line as it stands inside a quotation of ``marks`` marks: without
    that many marks of a block quote, or without all it begins with where
    those are fewer, and how many were taken off."""
    position = taken = 0
    while taken < marks and (mark := _QUOTE_MARK.match(line, position)):
        position = mark.end()
        taken += 1
    return taken, line[position:]


def _blocks(lines: list[str]) -> list[str]:
    """For each line what it lies in: ``FENCED`` for a fenced code block, its
    two fences included, ``COMMENT`` for an HTML comment that begins a line,
    and the empty string for an ordinary line.

    A fence is three or more backticks or tildes, which may stand behind a
    list mark where they open the block; a line of backticks that has
    another backtick after them is a code span and opens no block. The block
    is closed by a line of the same mark, at least as long, with nothing
    after it. A comment is closed in the line that holds ``-->``."""
    kinds: list[str] = []
    fence = ""
    comment = False
    for line in lines:
        mark = _FENCE.match(line) if fence else _FENCE_OPEN.match(line)
        if comment:
            kinds.append(COMMENT)
            comment = "-->" not in line
        elif fence:
            kinds.append(FENCED)
            closing = mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence)
            if closing and not line[mark.end():].strip():
                fence = ""
        elif mark and (mark.group(1)[0] == "~" or "`" not in line[mark.end():]):
            kinds.append(FENCED)
            fence = mark.group(1)
        elif _COMMENT_START.match(line):
            kinds.append(COMMENT)
            comment = "-->" not in line
        else:
            kinds.append("")
    return kinds


def headings(text: str) -> list[tuple[int, int, str]]:
    """The headings of the text as (index of the line, level, text). A line
    inside a fenced code block or an HTML comment is not a heading."""
    lines = _lines(text)
    found: list[tuple[int, int, str]] = []
    for number, kind in enumerate(_blocks(lines)):
        if not kind and (match := _HEADING.match(lines[number].rstrip("\r\n"))):
            found.append((number, len(match.group(1)), match.group(2) or ""))
    return found


def section_span(text: str, name: str, key: str, where: str) -> tuple[int, int]:
    """The section under the one heading that reads ``name``: from the start
    of the heading's line to the next heading of the same or a higher level,
    or to the end of the text."""
    found = headings(text)
    hits = [item for item in found if item[2] == name]
    if len(hits) != 1:
        raise ListError(f"{where}: {key} names '{name}', found as a heading {len(hits)} time(s)")
    number, level, _ = hits[0]
    starts = _line_starts(text) + [len(text)]
    after = [other for other, other_level, _ in found if other > number and other_level <= level]
    return starts[number], starts[after[0]] if after else len(text)


def _starts_unit(lines: list[str], index: int, blocks: list[str]) -> bool:
    """Whether the line begins a list item, a table row or a paragraph. A line
    of text that follows another line of text continues that line's paragraph
    or list item, unless a quotation opens with it."""
    body = _unquoted(lines[index])
    if index == 0 or _ITEM.match(body) or body.lstrip().startswith("|"):
        return True
    before = lines[index - 1]
    return (
        not _unquoted(before).strip()
        or bool(_NEXT_UNIT.match(before))
        or bool(blocks[index - 1])
        or _quote_marks(lines[index]) > _quote_marks(before)
    )


def _field_end(lines: list[str], index: int, blocks: list[str]) -> int:
    """The line after the field that begins in ``lines[index]``."""
    quote = _quote_marks(lines[index])
    body = _unquoted(lines[index])
    if body.lstrip().startswith("|"):
        return index + 1  # a table row is a field of its own
    own = _ITEM.match(body)
    depth = len(own.group("indent")) if own else 0
    numbered = bool(own) and own.group("mark")[0].isdigit()
    end = index + 1
    while end < len(lines):
        # The line as it stands in the quotation that holds the field. With
        # fewer marks than the field's line it lies outside that quotation; a
        # mark that is left in it opens a quotation of its own.
        marks, body = _within(lines[end], quote)
        if not _unquoted(body).strip():
            # A blank line ends a paragraph, and outside the field's quotation
            # it ends the quotation. It ends a list item too, unless what
            # follows it in the same quotation is indented under the item.
            following = end
            while following < len(lines):
                marks, body = _within(lines[following], quote)
                if marks < quote or _unquoted(body).strip():
                    break
                following += 1
            if own and following < len(lines) and marks == quote and _indent(body) > depth:
                end = following
                continue
            break
        if own and marks == quote and _indent(body) > depth:
            end += 1  # whatever is indented under the item belongs to it
            continue
        if blocks[end] or _NEXT_UNIT.match(lines[end]) or body.lstrip(" \t").startswith(">"):
            break
        item = _ITEM.match(body)
        if item and (marks < quote or len(item.group("indent")) <= depth):
            mark = item.group("mark")
            # "... over month\n12. The size ..." is a wrapped line: a number
            # begins a list only after a numbered item of the same quotation
            # or as the number 1.
            if (
                not mark[0].isdigit()
                or (numbered and marks == quote)
                or int(mark[:-1]) == 1
                or _FIELD_START.match(lines[end])
            ):
                break
        end += 1
    return end


def _scan_fields(text: str) -> tuple[list[Region], list[dict]]:
    """The fields of the template in the text, and every line that begins
    with a field name without being a field, with the reason."""
    lines = _lines(text)
    starts = _line_starts(text) + [len(text)]
    blocks = _blocks(lines)
    regions: list[Region] = []
    unread: list[dict] = []
    index = 0
    while index < len(lines):
        match = _FIELD_START.match(lines[index])
        if not match:
            index += 1
            continue
        name = _FIELD_NAMES[match.group(1).casefold()]
        why = blocks[index] or ("" if _starts_unit(lines, index, blocks) else WRAPPED)
        if why:
            unread.append({"name": name, "source_line": index + 1, "in": why})
            index += 1
            continue
        end = _field_end(lines, index, blocks)
        regions.append(Region(starts[index], starts[end], name))
        index = end
    return regions, unread


def field_regions(text: str, sections: tuple[str, ...] = (), where: str = "the record") -> list[Region]:
    """The fields of a pre-registration record: each list item, paragraph or
    table row that begins with a field name of the template, to its end, and
    each section whose heading is named in ``sections``."""
    regions, _ = _scan_fields(text)
    found = {region.name for region in regions}
    for name in CORE_FIELDS:
        if name not in found:
            raise ListError(
                f"{where}: no field '{name}', so this is not a pre-registration record in the template's form"
            )
    named: list[Region] = []
    for name in sections:
        start, end = section_span(text, name, "field_sections", where)
        inside = next((region for region in regions if start < region.end and region.start < end), None)
        if inside is not None:
            raise ListError(
                f"{where}: field_sections names '{name}', which holds the field '{inside.name}' "
                f"(line {_line(text, inside.start)}); a section that holds a field of the template is not a field"
            )
        if text.startswith("#", start) and not text.startswith("##", start):
            raise ListError(
                f"{where}: field_sections names '{name}', a heading of the first level; a title is not a field"
            )
        if any(start < other.end and other.start < end for other in named):
            raise ListError(f"{where}: field_sections names '{name}', which lies in, or holds, another named section")
        named.append(Region(start, end, f"section {name}"))
    return sorted(regions + named, key=lambda region: region.start)


def _cells(line: str) -> list[tuple[int, int]]:
    """The cells of a table row as (start, end) in the line, without the white
    space around them. A bar that a backslash escapes does not end a cell."""
    body = line.rstrip("\r\n")
    edges = [match.start(1) for match in _BAR.finditer(body)]
    if body[edges[-1] + 1:].strip():
        edges.append(len(body))  # a last cell without a closing bar
    cells = []
    for left, right in zip(edges, edges[1:]):
        inner = body[left + 1:right]
        start = left + 1 + len(inner) - len(inner.lstrip())
        cells.append((start, start + len(inner.strip())))
    return cells


def _label_column(heading: str) -> str | None:
    """The label column that a header cell names: the one its first word
    spells, in any letter case and behind any marks."""
    word = _HEADER_WORD.match(heading)
    return _COLUMN_NAMES.get(word.group(1).casefold()) if word else None


def column_cells(text: str) -> list[tuple[int, int, str]]:
    """Every cell under a label column, as (start, end, column): in each table
    whose header has a cell that begins with the word ``Direction``,
    ``Reason``, ``Strength``, ``Verdict``, ``Certainty`` or ``Judgment`` (in
    any letter case, with or without emphasis marks), the cells of that column
    in the rows below the header. Empty cells are left out."""
    lines = _lines(text)
    starts = _line_starts(text)
    cells: list[tuple[int, int, str]] = []
    index = 0
    while index + 1 < len(lines):
        if not (_ROW.match(lines[index]) and _DELIMITER.match(lines[index + 1].rstrip("\r\n"))):
            index += 1
            continue
        header = lines[index]
        columns = {
            number: column
            for number, (start, end) in enumerate(_cells(header))
            if (column := _label_column(header[start:end]))
        }
        index += 2
        while index < len(lines) and _ROW.match(lines[index]):
            for number, (start, end) in enumerate(_cells(lines[index])):
                if number in columns and start < end:
                    cells.append((starts[index] + start, starts[index] + end, columns[number]))
            index += 1
    return cells


def neighbour_hits(text: str) -> list[tuple[int, int, str]]:
    """The word ``neighbour`` where it reads as the reason code: inside a code
    span, directly after a backtick, or in a fenced code block."""
    found = {match.start() for match in _MARKED_NEIGHBOUR.finditer(text)}
    for span in _CODE_SPAN.finditer(text):
        found.update(span.start(2) + match.start() for match in _NEIGHBOUR.finditer(span.group(2)))
    lines = _lines(text)
    starts = _line_starts(text)
    for number, kind in enumerate(_blocks(lines)):
        if kind == FENCED:
            found.update(starts[number] + match.start() for match in _NEIGHBOUR.finditer(lines[number]))
    return [(start, start + len(NEIGHBOUR), NEIGHBOUR) for start in sorted(found)]


def label_hits(text: str) -> list[tuple[int, int, str]]:
    """Every label in the text as (start, end, label): a direction value or a
    reason code written as the rules write it, a strength word in any letter
    case, and the word ``neighbour`` where it reads as the reason code."""
    hits = [
        (match.start(), match.end(), _flat(match.group(0)))
        for pattern in (_LABEL, _STRENGTH)
        for match in pattern.finditer(text)
    ]
    return sorted(hits + neighbour_hits(text))


def prose_hits(text: str) -> list[tuple[int, int, str]]:
    """Words of direction in running text and names of verdicts, as (start,
    end, term). They are reported, not checked."""
    hits = []
    for term, pattern in PROSE_TERMS:
        for match in pattern.finditer(text):
            start = match.end() - len(match.group(0).lstrip())
            hits.append((start, match.end(), term))
    return sorted(hits)


def _overlaps(start: int, end: int, spans: list[tuple[int, int]]) -> bool:
    return any(start < other_end and other_start < end for other_start, other_end in spans)


def _subtract(live: list[tuple[int, int]], spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """``live`` without ``spans``; both are sorted, and each span lies inside
    one stretch of ``live``."""
    left: list[tuple[int, int]] = []
    index = 0
    for start, end in live:
        position = start
        while index < len(spans) and spans[index][0] < end:
            span_start, span_end = spans[index]
            if span_start > position:
                left.append((position, span_start))
            position = span_end
            index += 1
        if position < end:
            left.append((position, end))
    return left


def _left(start: int, end: int, removed: list[tuple[int, int, dict]]) -> list[tuple[int, int]]:
    """What is left of the stretch from ``start`` to ``end`` after the
    removals, which are sorted and do not overlap."""
    left, position = [], start
    for span_start, span_end, _ in removed:
        if span_end <= position or span_start >= end:
            continue
        if span_start > position:
            left.append((position, span_start))
        position = span_end
    if position < end:
        left.append((position, end))
    return left


def _heading_before(text: str, position: int) -> str:
    found = headings(text[:position])
    return "#" * found[-1][1] + " " + found[-1][2] if found else ""


def _removal(source: str, start: int, end: int, width: int = 60) -> dict:
    """The text of a removal, with the middle left out where it is long, and
    what stands before and after it."""
    text = " ".join(source[start:end].split())
    if len(text) > 2 * width + 5:
        text = f"{text[:width]} […] {text[-width:]}"
    return {
        "text": text,
        "before": " ".join(source[max(0, start - width):start].split()),
        "after": " ".join(source[end:end + width].split()),
    }


def _refuse_fields(spans: list[tuple[int, int]], regions: list[Region], source: str, where: str) -> None:
    for start, end in spans:
        for region in regions:
            if start < region.end and region.start < end:
                raise ListError(
                    f"{where}: line {_line(source, max(start, region.start))} lies in a field of the "
                    f"pre-registration record ({region.name}); the fields are not removed"
                )


def make_copy(entry: FileEntry, source: str) -> FileResult:
    """The copy of one file and its part of the report. Raises ``ListError``
    when a section or a passage is not found as stated or reaches into a
    field."""
    if MARKER in source:
        raise ListError(f"{entry.path}: the file already contains the marker {MARKER}")
    record = entry.kind == PREREGISTRATION
    regions = field_regions(source, entry.field_sections, entry.path) if record else []
    live = [(0, len(source))]
    removed: list[tuple[int, int, dict]] = []
    for name in entry.remove_sections:
        start, end = section_span(source, name, "remove_sections", entry.path)
        end = start + len(source[start:end].rstrip())  # the lines between it and the next heading stay
        where = f"{entry.path}, section '{name}'"
        _refuse_fields([(start, end)], regions, source, where)
        if _overlaps(start, end, [item[:2] for item in removed]):
            raise ListError(f"{where}: lies in, or holds, a section that the list already removes")
        live = _subtract(live, [(start, end)])
        removed.append((start, end, {"section": name}))
    for number, passage in enumerate(entry.remove, 1):
        pattern = passage_pattern(passage.text)
        spans = [
            (match.start(), match.end()) for start, end in live for match in pattern.finditer(source, start, end)
        ]
        where = f"{entry.path}, remove {number}"
        if len(spans) != passage.occurrences:
            raise ListError(
                f"{where}: found {len(spans)} time(s), the list says {passage.occurrences}: {_shorten(passage.text)}"
            )
        _refuse_fields(spans, regions, source, where)
        live = _subtract(live, spans)
        removed.extend((start, end, {"passage": number}) for start, end in spans)
    removed.sort(key=lambda item: item[0])
    parts, position = [], 0
    for start, end, _ in removed:
        parts += [source[position:start], MARKER]
        position = end
    copy = "".join(parts + [source[position:]])

    copy_regions = field_regions(copy, entry.field_sections, entry.path) if record else []
    before = [(region.name, source[region.start:region.end]) for region in regions]
    after = [(region.name, copy[region.start:region.end]) for region in copy_regions]
    if before != after:
        first = next((number for number, pair in enumerate(zip(before, after)) if pair[0] != pair[1]), None)
        if first is None:  # one of them only has more fields at its end
            first = min(len(before), len(after))
        place = (
            f"first at the field '{regions[first].name}' in line {_line(source, regions[first].start)} of the record"
            if first < len(regions)
            else f"the copy has one field more, '{copy_regions[first].name}' in its line "
            f"{_line(copy, copy_regions[first].start)}"
        )
        raise ListError(
            f"{entry.path}: the fields of the copy differ from those of the record ({place}); "
            "a listed section or passage touches a line that bounds a field"
        )

    kept_spans: list[tuple[int, int, int, Passage]] = []
    for number, passage in enumerate(entry.keep, 1):
        spans = [(match.start(), match.end()) for match in passage_pattern(passage.text).finditer(copy)]
        if len(spans) != passage.occurrences:
            raise ListError(
                f"{entry.path}, keep {number}: found {len(spans)} time(s) in the copy, "
                f"the list says {passage.occurrences}: {_shorten(passage.text)}"
            )
        kept_spans.extend((start, end, number, passage) for start, end in spans)

    def moved(position: int) -> int:
        """Where a place of the source that was not removed lies in the copy."""
        return position + sum(len(MARKER) - (end - start) for start, end, _ in removed if end <= position)

    # Cells and the reason code are found in the source, so that a removed
    # header row, a removed row in the middle of a table or a removed mark of
    # a code span does not hide what is left.
    carried = set()
    for cell_start, cell_end, column in column_cells(source):
        for start, end in _left(cell_start, cell_end, removed):
            rest = source[start:end]
            start += len(rest) - len(rest.lstrip())
            end = start + len(rest.strip())
            if start < end:
                carried.add((moved(start), moved(end), f"cell under {column}"))
    for start, end, term in neighbour_hits(source):
        if _left(start, end, removed) == [(start, end)]:
            carried.add((moved(start), moved(end), term))
    labels = sorted(carried | set(label_hits(copy)))
    in_fields, kept, unaccounted = [], [], []
    covering: set[tuple[int, int, int]] = set()
    used: set[tuple[int, int, int]] = set()
    for start, end, term in labels:
        region = next((item for item in copy_regions if item.start <= start and end <= item.end), None)
        if region is not None:
            in_fields.append({"term": term, "copy_line": _line(copy, start), "field": region.name})
            continue
        covers = [item for item in kept_spans if item[0] <= start and end <= item[1]]
        covering.update(item[:3] for item in covers)
        if covers:
            _, _, number, passage = covers[0]
            used.add(covers[0][:3])
            kept.append(
                {"term": term, "copy_line": _line(copy, start), "keep": number, "reason": passage.reason,
                 "text": " ".join(passage.text.split()), "excerpt": _excerpt(copy, start, end)}
            )
            continue
        unaccounted.append(
            {"path": entry.path, "term": term, "copy_line": _line(copy, start),
             "excerpt": _excerpt(copy, start, end)}
        )
    for start, end, number, _ in kept_spans:
        if (start, end, number) not in used:
            what = (
                "no label that an earlier keep passage does not already cover"
                if (start, end, number) in covering
                else "no label outside a field"
            )
            raise ListError(
                f"{entry.path}, keep {number}: line {_line(copy, start)} of the copy holds {what}; drop the entry"
            )

    label_spans = [(start, end) for start, end, _ in labels]
    field_spans = [(region.start, region.end) for region in copy_regions]
    prose = [
        {"term": term, "copy_line": _line(copy, start), "excerpt": _excerpt(copy, start, end)}
        for start, end, term in prose_hits(copy)
        if not _overlaps(start, end, label_spans) and not _overlaps(start, end, field_spans)
    ]
    report = {
        "path": entry.path,
        "kind": entry.kind,
        "source_sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
        "copy_sha256": hashlib.sha256(copy.encode("utf-8")).hexdigest(),
        "source_characters": len(source),
        "removed_characters": sum(end - start for start, end, _ in removed),
        "removed": [
            {**what, "source_line": _line(source, start), "source_end_line": _line(source, end - 1),
             "characters": end - start, "heading": _heading_before(source, start), **_removal(source, start, end)}
            for start, end, what in removed
        ],
        "kept": kept,
        "in_fields": in_fields,
        "prose": prose,
    }
    if record:
        names = [region.name for region in copy_regions]
        report["fields"] = {name: names.count(name) for name in dict.fromkeys(names)}
        report["field_lines"] = [
            {"field": region.name, "source_line": _line(source, region.start),
             "source_end_line": _line(source, region.end - 1)}
            for region in regions
        ]
        report["not_fields"] = _scan_fields(source)[1]
    return FileResult(entry.path, copy, report, unaccounted)


def build(entries: list[FileEntry], root: Path) -> tuple[dict, dict[str, str]]:
    """The report for the whole list and the text of each copy by path."""
    files, copies, unaccounted = [], {}, []
    try:
        repository = root.resolve()
    except (OSError, ValueError, RuntimeError) as error:
        raise ListError(f"{root}: cannot be used as the repository root: {error}") from error
    for entry in entries:
        try:
            plain = repository / entry.path
            target = plain.resolve()
            if repository not in target.parents:
                raise ListError(f"{entry.path}: leads out of the repository")
            if target != plain:
                raise ListError(f"{entry.path}: is, or lies under, a symbolic link; list the file itself")
            source = target.read_bytes().decode("utf-8")
        except ListError:
            raise
        except (OSError, ValueError, RuntimeError) as error:
            raise ListError(f"{entry.path}: cannot be read: {error}") from error
        result = make_copy(entry, source)
        files.append(result.report)
        copies[entry.path] = result.copy
        unaccounted.extend(result.unaccounted)
    report = {
        "format": FORMAT_VERSION,
        "marker": MARKER,
        "files": files,
        "totals": {
            "files": len(files),
            "passages": sum(len(entry.remove) for entry in entries),
            "sections": sum(len(entry.remove_sections) for entry in entries),
            "removed": sum(len(item["removed"]) for item in files),
            "labels_kept": sum(len(item["kept"]) for item in files),
            "labels_in_fields": sum(len(item["in_fields"]) for item in files),
            "prose": sum(len(item["prose"]) for item in files),
        },
        "unaccounted": unaccounted,
    }
    return report, copies


def write_copies(copies: dict[str, str], out: Path, root: Path) -> None:
    """Write each copy under ``out`` at the path of its source. The copies go
    to a directory beside ``out`` first and are moved into place when all are
    written, so that a failure leaves no part of them behind."""
    try:
        target, repository = out.resolve(), root.resolve()
        if target == repository or repository in target.parents:
            raise ListError(f"{out}: the copies go to a directory outside the repository")
        if target.exists() and (not target.is_dir() or any(target.iterdir())):
            raise ListError(f"{out}: exists and is not an empty directory")
        staging = target.with_name(target.name + ".partial")
        if staging.exists():
            raise ListError(f"{staging}: is in the way (left by an earlier run?); remove it first")
        staging.mkdir(parents=True)
    except ListError:
        raise
    except (OSError, ValueError, RuntimeError) as error:
        raise ListError(f"{out}: cannot be used: {error}") from error
    try:
        for path, text in copies.items():
            destination = staging / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(text.encode("utf-8"))
        if target.exists():
            target.rmdir()
        staging.rename(target)
    except OSError as error:
        shutil.rmtree(staging, ignore_errors=True)
        raise ListError(f"{out}: cannot be written: {error}") from error


def _by_line(items: list[dict]) -> list[tuple[int, str, str]]:
    """One entry for each line of a copy: the line, the terms found in it with
    their counts, and the excerpt of the first of them."""
    lines: dict[int, list[dict]] = {}
    for item in items:
        lines.setdefault(item["copy_line"], []).append(item)
    out = []
    for line, found in sorted(lines.items()):
        counts: dict[str, int] = {}
        for item in found:
            counts[item["term"]] = counts.get(item["term"], 0) + 1
        terms = ", ".join(term if count == 1 else f"{term} ({count})" for term, count in counts.items())
        out.append((line, terms, found[0]["excerpt"]))
    return out


def render(report: dict) -> str:
    totals = report["totals"]
    out = [
        f"Files: {totals['files']}; passages listed: {totals['passages']}; sections listed: {totals['sections']}; "
        f"places removed: {totals['removed']}",
        f"Labels left: {totals['labels_kept']} kept with a reason, {totals['labels_in_fields']} in fields, "
        f"{len(report['unaccounted'])} not accounted for",
        f"Words of direction left in running text (not checked): {totals['prose']}",
    ]
    for item in report["files"]:
        out.append(
            f"  {item['path']} ({item['kind']}): {len(item['removed'])} removed "
            f"({item['removed_characters']} of {item['source_characters']} characters), {len(item['kept'])} kept, "
            f"{len(item['in_fields'])} in fields, {len(item['prose'])} in running text"
        )
        if "fields" in item:
            core = [item["fields"].get(name, 0) for name in CORE_FIELDS]
            sections = [line for line in item["field_lines"] if line["field"].startswith("section ")]
            out.append(
                f"    fields found: {len(item['field_lines']) - len(sections)}"
                + (f", and {len(sections)} named section(s)" if sections else "")
            )
            for line in sections:
                out.append(
                    f"    field section named by the list: {line['field'][len('section '):]} "
                    f"(lines {line['source_line']} to {line['source_end_line']})"
                )
            if len(set(core)) != 1:
                counts = ", ".join(f"{name} {count}" for name, count in zip(CORE_FIELDS, core))
                out.append(f"    note: the ten fields are not found the same number of times ({counts})")
            for line in item["not_fields"]:
                out.append(
                    f"    note: line {line['source_line']} of the record begins with the field name "
                    f"'{line['name']}' and is not read as a field (it lies in {line['in']})"
                )
        for kept in item["kept"]:
            out.append(f"    kept, line {kept['copy_line']}: {kept['term']} ({kept['reason']}): {kept['excerpt']}")
        inside: dict[tuple[int, str], list[str]] = {}
        for hit in item["in_fields"]:
            inside.setdefault((hit["copy_line"], hit["field"]), []).append(hit["term"])
        for (line, name), terms in inside.items():
            out.append(f"    in a field, line {line}: {', '.join(terms)} ({name})")
        for line, terms, excerpt in _by_line(item["prose"]):
            out.append(f"    running text, line {line}: {terms}: {excerpt}")
    for item in report["files"]:
        left = [hit for hit in report["unaccounted"] if hit["path"] == item["path"]]
        for line, terms, excerpt in _by_line(left):
            out.append(f"  not accounted for: {item['path']}, line {line} of the copy: {terms}: {excerpt}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("passages", type=Path, help="the list of passages (TOML)")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="check the list and report; write nothing")
    mode.add_argument("--out", type=Path, help="directory for the copies, outside the repository")
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[1],
        help="repository root (default: the one this tool is in)",
    )
    args = parser.parse_args(argv)
    try:
        try:
            raw = args.passages.read_bytes()
            listed = raw.decode("utf-8")
        except (OSError, ValueError) as error:
            raise ListError(f"{args.passages}: cannot be read: {error}") from error
        report, copies = build(read_list(listed), args.root)
        report = {
            "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "list_sha256": hashlib.sha256(raw).hexdigest(),
            **report,
        }
        if args.out is not None and not report["unaccounted"]:
            write_copies(copies, args.out, args.root)
        print(json.dumps(report, indent=2, ensure_ascii=False) if args.json else render(report))
    except ListError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    except Exception:  # noqa: BLE001 - a fault of the tool must not read as "a label is left"
        traceback.print_exc()
        return 3
    return 1 if report["unaccounted"] else 0


if __name__ == "__main__":
    sys.exit(main())
