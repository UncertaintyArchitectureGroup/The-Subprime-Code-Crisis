#!/usr/bin/env python3
"""Make the labellers' copies of briefs and pre-registration records (#236).

*After a rule change* (governance/hypothesis-evaluation.md, *Consistent and
Not informative*) has the labellers of a re-labelled matrix work from copies
of the briefs and of the pre-registration record "from which every statement
of the direction, reason code or strength that a source's row has, had or was
expected to have has been removed by script, from a list of passages filed
with the labelling record; the fields of the pre-registration record are not
removed". This tool is that script. It removes the listed sections and
passages, refuses to remove any part of a field, and writes nothing while a
label is left that the list does not account for.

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
listed without passages, and is still checked.

``remove_sections`` names whole sections by the text of their headings. A
heading is a line that begins with one to six ``#`` marks and is not inside a
fenced code block; a name must be the text of exactly one heading of the
file. The heading and all that stands under it, to the next heading of the
same or a higher level, give way to one marker. Sections are removed before
passages, and a section that lies in another listed section is refused.

``remove`` passages are taken in the order of the list. A passage is found
wherever its words follow one another, with any white space between them, so
line breaks and indentation need not be copied; letter case and every other
character must match, and a passage that begins or ends with a letter, a
digit or an underscore is found at word edges only. It must be found exactly
``occurrences`` times (1 unless stated) in what is left of the file when its
turn comes; each place is replaced by the marker ``[passage removed]``.

In a pre-registration record a field is a list item, a paragraph or a table
row that begins with a field name of the template in governance/templates.md
and has a colon, or the bar of a table cell, after it; these are the forms in
which the validator reads the field ``Written before assessing``. A field
runs to the end of its list item or paragraph, with the items nested under it
and, after a blank line, whatever is indented under its list item; a table
row is a field by itself. Every section whose heading ``field_sections``
names is a field too. A passage or a section that reaches into a field is
refused. A record in which one of the ten fields that every part has is not
found at all is refused as well. The report counts the fields found under
each name, and the summary says so when the ten are not found the same number
of times: a dated entry may restate some fields only, and a field written in
a form this tool does not read would show in the same way.

After the removal the copy is searched for labels: the direction values of
both matrix formats, the six ``Not informative`` codes and the four
measurement rivals, written exactly as the rules write them; a code span that
contains the word ``neighbour``; and the strength words ``weak``,
``moderate`` and ``strong`` in any letter case. A letter, a digit or an
underscore beside such a word makes it another word; a hyphen does not.

What is left of a table cell under a column headed ``Direction``,
``Reason``, ``Strength``, ``Verdict`` or ``Certainty`` is a label too,
whatever its words: a brief's table of the cards it bears on has a
``Direction`` column with values such as ``Context`` and ``Mixed``, which are
not labels of a matrix. A table is a row that begins with a bar and has a row
of dashes under it, with the rows that follow. The columns are read in the
file of the repository, so a removed header row does not hide the rows under
it.

A label inside a field is reported and left. Any other label must lie inside
a ``keep`` passage, which is found in the copy in the same way as a
``remove`` passage and gives the reason why the label is not a statement
about a row. A ``keep`` passage that covers no label is refused.

The report also lists, as ``prose``, every place outside the fields where a
word of direction is left in running text (forms of ``supports``,
``weakens`` and ``contradicts``, with ``support`` after a helping word such
as ``not``, ``may`` or ``to``; ``consistent with``, ``cannot distinguish``
and ``not informative``; in any letter case), where a verdict is named, or
where a table cell or a code span begins with ``Not applicable``. These are
not checked. They are listed so that the labelling record can say what the
labellers could nevertheless see.

The tool cannot tell whether a sentence without these words states a
direction. The author of the list and the independent reviewer read for that.

Usage:
    python3 tools/labelling_copies.py passages.toml --check
    python3 tools/labelling_copies.py passages.toml --check --json
    python3 tools/labelling_copies.py passages.toml --out /tmp/copies --json

``--out`` names a directory outside the repository that does not exist or is
empty; each copy is written under it at the path of its source. ``--json``
prints the report as JSON in place of the summary; it is the same in both
modes, and it gives the SHA-256 of the list, of each file and of each copy,
and for each file how many of its characters were removed.
In the report a ``source_line`` counts lines of the file in the repository
and a ``copy_line`` counts lines of the copy.

Exit status: 0 when the copies are, or with ``--check`` would be, written; 1
when a label is left that the list does not account for; 2 when the list or a
file cannot be read, a section is not found once or a passage is not found
the stated number of times, either reaches into a field, or the output
directory cannot be used. No copy is written unless every check has passed.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tomllib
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
)

FORMAT_VERSION = 1
MARKER = "[passage removed]"
EVIDENCE = "evidence"
PREREGISTRATION = "pre-registration"
ROOTS = {"evidence/": EVIDENCE, "governance/reviews/": PREREGISTRATION}
STRENGTHS = ("Weak", "Moderate", "Strong")
# The lists are the validator's own, so the two cannot drift apart.
LABEL_TERMS = tuple(dict.fromkeys(DIRECTIONS_V2 + DIRECTIONS + NOT_INFORMATIVE_CODES + MEASUREMENT_CODES))
# The columns of a matrix and of the summary of findings that hold labels. A
# brief's table of the cards it bears on has the first of them, with values
# such as "Context" and "Mixed" that are not labels of a matrix.
LABEL_COLUMNS = ("Direction", "Reason", "Strength", "Verdict", "Certainty")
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

_EDGE = r"A-Za-z0-9_"
_LABEL = re.compile(
    "|".join(
        rf"(?<![{_EDGE}])" + r"\s+".join(re.escape(word) for word in term.split()) + rf"(?![{_EDGE}])"
        for term in sorted(LABEL_TERMS, key=len, reverse=True)
    )
)
_STRENGTH = re.compile(rf"(?<![{_EDGE}])(?:{'|'.join(STRENGTHS)})(?![{_EDGE}])", re.IGNORECASE)
_CODE_SPAN = re.compile(r"`([^`]*)`")
_NEIGHBOUR = re.compile(rf"(?<![{_EDGE}]){re.escape(NEIGHBOUR)}(?![{_EDGE}])")
# A field of the record: its name at the start of a list item, a paragraph, a
# block quote or a table row, with emphasis marks allowed around it. The name
# is followed by a colon or a table bar, or by the rest of the template's
# label (which begins with a comma, a semicolon or a bracket, or is one of the
# three tails below) and then a colon or a bar on the same line. Words that
# only begin like a field name ("Prediction 2 says: ...") are not a field.
# The forms are those in which the validator reads ``Written before
# assessing`` (tools/repository_validator/derived_verdict.py).
_FIELD_START = re.compile(
    r"[ \t>]*(?:(?:[-*+]|[0-9]{1,3}[.)])[ \t]+)?(?:\|[ \t]*)?[*_`]*("
    + "|".join(re.escape(name) for name in CORE_FIELDS + OCCURRENCE_FIELDS)
    + r")(?: and what each predicts| in those settings| of the same symptom at this handoff)?"
    + r"[*_`?]*[ \t]*(?:[:|]|[,;(][^\n]*?[:|])"
)
_ITEM = re.compile(r"(?P<indent>[ \t]*)(?:[-*+]|[0-9]{1,3}[.)])[ \t]+")
_QUOTE = re.compile(r"(?:[ \t]*>[ \t]?)*")
_NEXT_UNIT = re.compile(r"[ \t>]*(?:#{1,6}(?:[ \t]|$)|\|)")
_HEADING = re.compile(r"(#{1,6})[ \t]+(.*?)[ \t]*$")
_FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
_ROW = re.compile(r"[ \t>]*\|")
_DELIMITER = re.compile(r"[ \t>]*\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
_BAR = re.compile(r"(?<!\\)\|")
_VERDICT = (
    r"Provisional\s+support|Plausible\s*[—–-]\s*triangulated|Supported\s+within\s+scope"
    r"|Mixed\s*/\s*context-dependent|Weakened\s*/\s*rejected\s+within\s+scope|`Open`"
)
PROSE_TERMS = (
    (
        "supports",
        re.compile(
            r"\bsupport(?:s|ed|ing|ive)\b|\bin\s+support\s+of\b|\bsupport\s+for\b"
            r"|\b(?:not|to|may|might|would|could|can|cannot|does|do|did|will|should)\s+support\b",
            re.I,
        ),
    ),
    ("weakens", re.compile(r"\bweaken(?:s|ed|ing)?\b", re.I)),
    ("contradicts", re.compile(r"\bcontradict(?:s|ed|ing|ion|ions|ory)?\b", re.I)),
    ("consistent with", re.compile(r"\b(?:in)?consistent\s+with\b", re.I)),
    ("cannot distinguish", re.compile(r"\bcannot\s+distinguish\b", re.I)),
    ("not informative", re.compile(r"\bnot\s+informative\b", re.I)),
    ("verdict", re.compile(_VERDICT, re.I)),
    ("not applicable", re.compile(r"(?<=[|`])[ \t]*Not\s+applicable\b")),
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
    if isinstance(occurrences, bool) or not isinstance(occurrences, int) or occurrences < 1:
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
    if "\\" in path or pure.is_absolute() or ".." in pure.parts or str(pure) != path:
        raise ListError(f"{path}: not a plain path relative to the repository root")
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
    if isinstance(version, bool) or version != FORMAT_VERSION:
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
    """The words of the passage with any white space between them, at word
    edges where the passage begins or ends with a letter, digit or
    underscore."""
    words = text.split()
    body = r"\s+".join(re.escape(word) for word in words)
    before = r"(?<!\w)" if re.match(r"\w", words[0]) else ""
    after = r"(?!\w)" if re.match(r"\w", words[-1][-1]) else ""
    return re.compile(before + body + after)


def _line(text: str, position: int) -> int:
    return text.count("\n", 0, position) + 1


def _excerpt(text: str, start: int, end: int, width: int = 70) -> str:
    left, right = max(0, start - width), min(len(text), end + width)
    return ("…" if left else "") + " ".join(text[left:right].split()) + ("…" if right < len(text) else "")


def _line_starts(text: str) -> list[int]:
    starts, position = [], 0
    for line in text.splitlines(keepends=True):
        starts.append(position)
        position += len(line)
    return starts


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" \t"))


def _field_end(lines: list[str], index: int) -> int:
    """The line after the field that begins in ``lines[index]``."""
    body = _QUOTE.sub("", lines[index], count=1)
    if body.lstrip().startswith("|"):
        return index + 1  # a table row is a field of its own
    own = _ITEM.match(body)
    depth = len(own.group("indent")) if own else 0
    end = index + 1
    while end < len(lines):
        body = _QUOTE.sub("", lines[end], count=1)
        if not body.strip():
            # A blank line ends a paragraph. It ends a list item too, unless
            # what follows is indented under the item.
            following = end
            while following < len(lines) and not _QUOTE.sub("", lines[following], count=1).strip():
                following += 1
            if (
                own
                and following < len(lines)
                and _indent(_QUOTE.sub("", lines[following], count=1)) > depth
                and not _NEXT_UNIT.match(lines[following])
            ):
                end = following
                continue
            break
        if _NEXT_UNIT.match(lines[end]):
            break
        item = _ITEM.match(body)
        if item and len(item.group("indent")) <= depth:
            break
        end += 1
    return end


def headings(text: str) -> list[tuple[int, int, str]]:
    """The headings of the text as (index of the line, level, text). A line
    inside a fenced code block is not a heading."""
    found: list[tuple[int, int, str]] = []
    fence = ""
    for number, line in enumerate(text.splitlines()):
        mark = _FENCE.match(line)
        if mark and not fence:
            # Code marks that are closed on their own line open no block.
            if "`" not in line[mark.end():]:
                fence = mark.group(1)
        elif mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence) and not line[mark.end():].strip():
            fence = ""
        elif not fence and (match := _HEADING.match(line)):
            found.append((number, len(match.group(1)), match.group(2)))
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


def field_regions(text: str, sections: tuple[str, ...] = (), where: str = "the record") -> list[Region]:
    """The fields of a pre-registration record: each list item, paragraph or
    table row that begins with a field name of the template, to its end, and
    each section whose heading is named in ``sections``."""
    lines = text.splitlines(keepends=True)
    starts = _line_starts(text) + [len(text)]
    regions: list[Region] = []
    index = 0
    while index < len(lines):
        match = _FIELD_START.match(lines[index])
        if not match:
            index += 1
            continue
        end = _field_end(lines, index)
        regions.append(Region(starts[index], starts[end], match.group(1)))
        index = end
    found = {region.name for region in regions}
    for name in CORE_FIELDS:
        if name not in found:
            raise ListError(
                f"{where}: no field '{name}', so this is not a pre-registration record in the template's form"
            )
    for name in sections:
        start, end = section_span(text, name, "field_sections", where)
        regions.append(Region(start, end, f"section {name}"))
    return sorted(regions, key=lambda region: region.start)


def _cells(line: str) -> list[tuple[int, int]]:
    """The cells of a table row as (start, end) in the line, without the white
    space around them. A bar after a backslash does not end a cell."""
    body = line.rstrip("\r\n")
    edges = [match.start() for match in _BAR.finditer(body)]
    if body[edges[-1] + 1:].strip():
        edges.append(len(body))  # a last cell without a closing bar
    cells = []
    for left, right in zip(edges, edges[1:]):
        inner = body[left + 1:right]
        start = left + 1 + len(inner) - len(inner.lstrip())
        cells.append((start, start + len(inner.strip())))
    return cells


def column_cells(text: str) -> list[tuple[int, int, str]]:
    """Every cell under a label column, as (start, end, column): in each table
    whose header has a cell that reads ``Direction``, ``Reason``,
    ``Strength``, ``Verdict`` or ``Certainty`` (in any letter case, with or
    without emphasis marks), the cells of that column in the rows below the
    header. Empty cells are left out."""
    lines = text.splitlines(keepends=True)
    starts = _line_starts(text)
    names = {name.casefold(): name for name in LABEL_COLUMNS}
    cells: list[tuple[int, int, str]] = []
    index = 0
    while index + 1 < len(lines):
        if not (_ROW.match(lines[index]) and _DELIMITER.match(lines[index + 1].rstrip("\r\n"))):
            index += 1
            continue
        header = lines[index]
        columns = {
            number: names[key]
            for number, (start, end) in enumerate(_cells(header))
            if (key := header[start:end].strip("*_` \t").casefold()) in names
        }
        index += 2
        while index < len(lines) and _ROW.match(lines[index]):
            for number, (start, end) in enumerate(_cells(lines[index])):
                if number in columns and start < end:
                    cells.append((starts[index] + start, starts[index] + end, columns[number]))
            index += 1
    return cells


def label_hits(text: str) -> list[tuple[int, int, str]]:
    """Every label in the text as (start, end, label): a direction value or a
    reason code written as the rules write it, a strength word in any letter
    case, and the word ``neighbour`` inside a code span."""
    hits = [
        (match.start(), match.end(), " ".join(match.group(0).split()))
        for pattern in (_LABEL, _STRENGTH)
        for match in pattern.finditer(text)
    ]
    for span in _CODE_SPAN.finditer(text):
        for match in _NEIGHBOUR.finditer(span.group(1)):
            start = span.start(1) + match.start()
            hits.append((start, start + len(NEIGHBOUR), NEIGHBOUR))
    return sorted(hits)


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
    regions = field_regions(source, entry.field_sections, entry.path) if entry.kind == PREREGISTRATION else []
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

    copy_regions = field_regions(copy, entry.field_sections, entry.path) if entry.kind == PREREGISTRATION else []
    if [source[region.start:region.end] for region in regions] != [
        copy[region.start:region.end] for region in copy_regions
    ]:
        raise ListError(f"{entry.path}: the fields of the copy differ from those of the record")

    kept_spans: list[tuple[int, int, int, str]] = []
    for number, passage in enumerate(entry.keep, 1):
        spans = [(match.start(), match.end()) for match in passage_pattern(passage.text).finditer(copy)]
        if len(spans) != passage.occurrences:
            raise ListError(
                f"{entry.path}, keep {number}: found {len(spans)} time(s) in the copy, "
                f"the list says {passage.occurrences}: {_shorten(passage.text)}"
            )
        kept_spans.extend((start, end, number, passage.reason) for start, end in spans)

    def moved(position: int) -> int:
        """Where a place of the source that was not removed lies in the copy."""
        return position + sum(len(MARKER) - (end - start) for start, end, _ in removed if end <= position)

    # The cells are found in the source, so that a removed header row, or a
    # removed row in the middle of a table, does not hide the rows after it.
    cells = []
    for cell_start, cell_end, column in column_cells(source):
        for start, end in _left(cell_start, cell_end, removed):
            rest = source[start:end]
            start += len(rest) - len(rest.lstrip())
            end = start + len(rest.strip())
            if start < end:
                cells.append((moved(start), moved(end), f"cell under {column}"))
    labels = sorted(label_hits(copy) + cells)
    in_fields, kept, unaccounted = [], [], []
    used: set[tuple[int, int]] = set()
    for start, end, term in labels:
        region = next((item for item in copy_regions if item.start <= start and end <= item.end), None)
        if region is not None:
            in_fields.append({"term": term, "copy_line": _line(copy, start), "field": region.name})
            continue
        cover = next((item for item in kept_spans if item[0] <= start and end <= item[1]), None)
        if cover is not None:
            used.add(cover[:2])
            kept.append({"term": term, "copy_line": _line(copy, start), "keep": cover[2], "reason": cover[3]})
            continue
        unaccounted.append(
            {"path": entry.path, "term": term, "copy_line": _line(copy, start),
             "excerpt": _excerpt(copy, start, end)}
        )
    for start, end, number, _ in kept_spans:
        if (start, end) not in used:
            raise ListError(
                f"{entry.path}, keep {number}: line {_line(copy, start)} of the copy holds no label "
                "outside a field; drop the entry"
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
             "characters": end - start, "heading": _heading_before(source, start)}
            for start, end, what in removed
        ],
        "kept": kept,
        "in_fields": in_fields,
        "prose": prose,
    }
    if entry.kind == PREREGISTRATION:
        names = [region.name for region in copy_regions]
        report["fields"] = {name: names.count(name) for name in dict.fromkeys(names)}
    return FileResult(entry.path, copy, report, unaccounted)


def build(entries: list[FileEntry], root: Path) -> tuple[dict, dict[str, str]]:
    """The report for the whole list and the text of each copy by path."""
    files, copies, unaccounted = [], {}, []
    repository = root.resolve()
    for entry in entries:
        try:
            target = (root / entry.path).resolve()
            if repository not in target.parents:
                raise ListError(f"{entry.path}: leads out of the repository")
            source = target.read_bytes().decode("utf-8")
        except (OSError, UnicodeError) as error:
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
    """Write each copy under ``out`` at the path of its source."""
    target, repository = out.resolve(), root.resolve()
    if target == repository or repository in target.parents:
        raise ListError(f"{out}: the copies go to a directory outside the repository")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise ListError(f"{out}: exists and is not an empty directory")
    try:
        for path, text in copies.items():
            destination = out / path
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(text.encode("utf-8"))
    except OSError as error:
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
            sections = sum(count for name, count in item["fields"].items() if name.startswith("section "))
            out.append(
                f"    fields found: {sum(item['fields'].values()) - sections}"
                + (f", and {sections} named section(s)" if sections else "")
            )
            if len(set(core)) != 1:
                counts = ", ".join(f"{name} {count}" for name, count in zip(CORE_FIELDS, core))
                out.append(f"    note: the ten fields are not found the same number of times ({counts})")
        for kept in item["kept"]:
            out.append(f"    kept, line {kept['copy_line']}: {kept['term']} ({kept['reason']})")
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
        except (OSError, UnicodeError) as error:
            raise ListError(f"{args.passages}: cannot be read: {error}") from error
        report, copies = build(read_list(listed), args.root)
        report = {"list_sha256": hashlib.sha256(raw).hexdigest(), **report}
        if args.out is not None and not report["unaccounted"]:
            write_copies(copies, args.out, args.root)
    except ListError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False) if args.json else render(report))
    return 1 if report["unaccounted"] else 0


if __name__ == "__main__":
    sys.exit(main())
