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
label is left outside the fields that the list does not account for. Where
the text of a record does not show where a field begins or ends, the tool
does not guess: it names the line and stops.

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

Lines are counted as the report counts them: only a line feed ends a line.
Where this text speaks of the structure of a file (a blank line, an
indentation, what may follow a closing fence), white space is what it is in
Markdown: spaces, tabs and the characters that end a line. Any other
character is text, a no-break space for one. Indentation is counted in
characters.

A fenced code block begins with a line of three or more backticks or tildes,
which may stand behind indentation, marks of a block quote and one list mark;
a line of backticks with a further backtick after them is a code span and
opens no block. The block ends with a line of the same mark, at least as many
of them, behind indentation and marks of a block quote and with nothing but
white space after them, or with the file. An HTML comment that begins a line,
behind indentation and marks of a block quote, ends in the line that holds
``-->``, or with the file. A line inside either is neither a heading nor the
beginning of a field.

``remove_sections`` names whole sections by the text of their headings. A
heading is a line that begins with one to six ``#`` marks and then a space, a
tab or the end of the line; a run of ``#`` marks that closes the line, with
white space before it, is not part of its text. A name must be the text of
exactly one heading of the file. The heading and all that stands under it, to
the next heading of the same or a higher level, give way to one marker.
Sections are removed before passages, and a section that lies in another
listed section is refused. A section also takes whatever findings stand under
its heading, so it is named only where all of it states the direction, code
or strength of rows; elsewhere the statements are listed as passages.

``remove`` passages are taken in the order of the list. A passage is found
wherever its words follow one another with white space between them (here any
character that Python counts as white space), so line breaks and indentation
need not be copied, and neither need the ``>`` marks that begin the lines of
a block quote; letter case and every other character must match, and a
passage that begins or ends with a letter, a digit or an underscore is found
at word edges only. It must be found exactly ``occurrences`` times (1 unless
stated) in what is left of the file when its turn comes; each place is
replaced by the marker ``[passage removed]``. A section or a passage that
takes part of a label (see below) and would leave the rest of it is refused,
because the rest would not be found as a label: the list names the whole
label.

In a pre-registration record a field is a list item, a table row or a
paragraph that begins with a field name of the template in
governance/templates.md and has a colon, or the bar of a table cell, after it
on the same line: directly after the name, or after words that go on from it
as the template's labels do (``and what each predicts``, ``in those
settings``, ``of the same symptom at this handoff``, or any words that begin
with a comma, a semicolon or an opening bracket). The name may be in any
letter case, in a block quote, behind a list mark or number, behind the bar
of a table row, and in emphasis or code marks: these are the forms in which
the validator reads the field ``Written before assessing``. A line that
begins with a field name in another form (a dash in place of the colon, no
colon on the line (also where the label wraps before it), a check box, a
second list mark or a quotation behind the list mark, a heading, a tag, the
name as a link) is neither a field nor listed in the report; what it says can
be removed, and a label in it must be accounted for like any other.

Unlike the validator, this tool reads the name only where its line begins a
list item, a paragraph or a table row as Markdown reads the lines directly
above it, which are those back to a blank line, a fenced code block or an
HTML comment:

- Behind a bullet (``-``, ``*``, ``+``) or the list number 1 the line begins
  a list item also in the middle of a paragraph, so it is a field whatever
  the line before it is, short of the stops below. Behind another list number
  (of up to nine digits) it is a field only where no paragraph can be open
  before it: where a paragraph would plainly begin a block (next point), and
  directly after a field that is a list item. A list mark that is indented by
  four or more characters is read only where it plainly stands in another
  list item: the nearest line above it that is indented less, in the same
  quotation, begins a list item whose text begins on that line at the mark's
  indentation or up to three characters to the left of it, and that item is
  plainly one in the same way, through no more than twenty such levels.
- Behind no list mark and no bar the line is a field where a paragraph
  plainly begins a block: on the first line of the file; after a blank line,
  also one that is blank inside its quotation; after a fenced code block or
  an HTML comment; after a heading or a rule; and where the line opens a
  quotation. Elsewhere it is no field where the line before it plainly is a
  line of text, of a paragraph or of a list item, or hangs on such a line by
  an indentation of four or more characters: then it is the next line of that
  text. What such a line says can be removed and its labels are checked; the
  report lists it under ``not_fields``, as it lists a line that begins with a
  field name inside a fenced block or a comment.
- Behind the bar of a table row the line is a field only in a table that
  plainly is one: a header row that begins a block as a paragraph does, under
  it a row of dashes that begins with a bar and has as many cells, and from
  the header down to the line only rows that stand in the same quotation,
  begin with a bar after the same indentation of no more than three spaces,
  and have a cell.

Where the lines above do not plainly show one of these, the tool stops and
names the line. In particular it stops at a field name

- where one of the lines directly above it begins with ``<`` as a tag, a
  declaration or a processing instruction does (a block of HTML runs to the
  next blank line), or lies in a block of HTML that Markdown carries across
  blank lines (see below);
- where one of those lines has a mark of a block quote that is indented by
  four or more characters, or that stands in another place than the marks of
  the line with the name; and where the name itself stands behind such a mark
  or behind a tab;
- as a paragraph or behind a list number other than 1, and in a table row for
  the header row of its table, where the line opens no quotation and the line
  before it is neither blank, nor a heading or a rule that is indented by
  three characters or less, nor (for a paragraph, which then is no field)
  plainly a line of text: so after a table row, after a list item without
  text, with a heading, a quotation or code behind its mark, or with its text
  behind more than twenty list marks, and after a line of two hyphens or of
  equal signs; and where one of the lines directly above it is indented with
  a tab, also before a line that is blank only in its quotation, or is a link
  definition, a footnote or a row of dashes with a bar or a colon;
- as a paragraph that is indented by four or more characters, as a code block
  is, and as a list item that is indented so far without plainly standing in
  another list item.

The lines of a field that is a list item and ends directly before the name
are not looked at again, because such a field leaves nothing open.

A field that is a table row is that row. A field that is a list item holds
its line and whatever follows it indented at least as far as the item's text
begins, across blank lines: text, nested items, a table, a quotation, a
fenced block. It ends at a blank line that no such line follows in the same
quotation, and before a line that plainly begins another block at the item's
own indentation, or indented by three characters or less: a list item, a list
mark without text, a heading, a rule, a quotation that opens, a fenced block
or a comment. After a bulleted field a line that begins like a list number
other than 1 ends it only where that line begins a field. A field that is a
paragraph ends at a blank line; before a list item behind a bullet or the
number 1, a heading, a rule, a quotation that opens, a fenced block or a
comment, each at the paragraph's own indentation or indented by three
characters or less; before a line of hyphens or of equal signs, which makes a
heading of it, where two hyphens and equal signs are read so only at the
paragraph's own indentation; and, at that indentation, before a table (a row
with bars and under it a row of dashes that begins with a bar and has as many
cells). A line of text is a wrapped line of a paragraph, also without the
marks of the field's quotation; so are a link definition, a line that begins
like a list number other than 1, and any line that is indented four or more
characters further than the paragraph and does not begin with a fence or with
the beginning of a comment. A fence behind a list mark is read by its list
mark here.

Any other line directly after a field stops the tool, which names it. After a
list item that is every line that is not indented under the item and does not
plainly begin another block (a line of text, a row with bars, a line of HTML,
a link definition, two hyphens, equal signs, and after a bulleted field a
list number other than 1 that begins no field): Markdown makes it a wrapped
line of the item or a new paragraph by what the item holds, and the tool does
not guess; the line is indented under the field, or a blank line is put
before it. The same holds for a line of a fenced block or comment that begins
under the item and is not indented under it. After a paragraph it is a row
with bars that begins no table, a list mark without text other than one
hyphen, the list number 1 without text, a list number written with zeros
before the 1, a line that begins like another list number and stands outside
the field's quotation or to the left of the paragraph, a row of dashes with a
bar or a colon, a line of HTML, a footnote, and the line after a wrapped line
that has a fence behind a list mark, which the tool would read as a line of a
fenced block. After either it is a line that would end the field but is
indented otherwise than said above, a line that is indented with a tab, and a
line with a mark of a block quote in another place than the field's line has
it. A field whose name stands behind a tab, or behind a list mark with more
than four spaces after it, is not read either.

Where the field stands in a block quote, each line after it is read as it
stands in that quotation: a blank line without the quotation's marks ends the
quotation and the field; a line of text without them is a wrapped line of a
paragraph, and after a list item it stops the tool like any line that is not
indented under the item; a list item, a heading or a rule without them ends
the field.

A fenced block or a comment hides the field names in it only where it plainly
is one as Markdown reads it, with the same last line: its first line stands
behind no list mark and no tab and is indented by no more than three
characters behind its marks of a block quote; none of the lines directly
above it may open a block of HTML, or has a mark of a block quote that is
indented by four or more characters or stands in another place; every line of
it has those marks in the same places and, where the first line is indented,
is indented at least as far and without a tab; and the fence that closes it
stands behind no tab and no further mark and is indented by no more than
three characters. A block of HTML that Markdown carries across
blank lines (``<pre>``, ``<script>``, ``<style>``, ``<textarea>``, a
processing instruction, a declaration, ``<![CDATA[``) hides nothing: the tool
stops at a field name inside it. It also stops at the next line that begins
with a field name, however far below, after the first fenced block or comment
that is not plainly one, which every fence and every beginning of a comment
behind a list mark is, and after such a block of HTML with a fence or the
beginning of a comment inside it. What is indented under a field that is a
list item belongs to the field whatever it is, and is not looked at for this.
A record that holds a control character other than a tab and the characters
that end a line, a carriage return without a line feed, or a byte order mark
at its start is refused: Markdown and this tool would not count its lines
alike.

The report gives the lines of every field under ``field_lines``. After the
removals the fields are read once more, in the copy. Where they cannot be
read there, or are not the same fields with the same text as in the record,
the list is refused: a removal has touched a line that bounds a field. (A
whole list item that is removed directly under a field leaves the marker
there without a list mark; the list names the item's text without its mark.)

Every section whose heading ``field_sections`` names is a field too; the
sections may not lie in one another, and a section that holds a field of the
template, or whose heading is of the first level, is refused. A passage or a
section that reaches into a field is refused. A record in which one of the
ten fields that every part has is not found at all is refused as well. The
report counts the fields found under each name, and the summary says so when
the ten are not found the same number of times: a dated entry may restate
some fields only, and a field written in a form this tool does not read shows
only where one of the ten names is then found fewer times than another. The
summary does not say which of the five further names of an occurrence part
are not found.

After the removal the copy is searched for labels: the direction values of
both matrix formats, the six ``Not informative`` codes and the four
measurement rivals, written exactly as the rules write them, also where a
line break parts their words or follows the hyphen of a code, in a block
quote too; and the strength words ``weak``, ``moderate`` and ``strong`` in
any letter case. A letter from a to z, in either case, or a digit beside such
a word makes it another word; a hyphen does not, and neither do underscores,
which are read as emphasis marks (``_Weakens_``, ``__Strong__``) unless such
a letter or a digit stands beyond them. The word ``neighbour`` is a label
where it may read as the reason code: wherever a run of backticks stands
before it and a run of the same length after it with no blank line between
the two, directly after a backtick, and in a fenced code block. That takes in
every code span, however its marks pair, and also the word in ordinary text
between two code spans of one paragraph, which a list then keeps with a
reason. It is looked for in the file of the repository as well as in the
copy, so that a removal which takes one mark of a code span does not hide it.

What is left of a table cell under a column whose heading begins with the
word ``Direction``, ``Reason``, ``Strength``, ``Verdict``, ``Certainty`` or
``Judgment`` is a label too, whatever its words: a brief's table of the cards
it bears on has a ``Direction`` column with values such as ``Context`` and
``Mixed``, which are not labels of a matrix. Here a table is a row that
begins with a bar and has a row of dashes under it, with the rows that begin
with a bar below it, down to the next blank line. Such a row among the rows
of a table begins a table too, as it does on GitHub where a quotation begins
or ends, or a list item ends, directly before it: the rows under it are read
under its label columns and under those of the tables above it, and the row
itself and its row of dashes as rows of those. A bar with a backslash
directly before it does not end a cell, also after two backslashes, as GitHub
reads a table. The columns are read in the file of the repository, so a
removed header row does not hide the rows under it.

A label inside a field is reported and left. Any other label must lie inside
a ``keep`` passage, which is found in the copy in the same way as a
``remove`` passage, the same number of times as it states, and gives the
reason why the label is not a statement about a row. A ``keep`` passage that
covers no label, or only labels that an earlier one covers, is refused.

The report also lists, as ``prose``, every place outside the fields where a
word of direction is left in running text (forms of ``supports``, ``weakens``
and ``contradicts``; ``support`` after a helping word such as ``not``,
``may`` or ``to``, after ``some`` or ``the``, and before ``for`` or ``to``;
``in support of``; ``consistent with`` and ``inconsistent with``, ``cannot
distinguish`` and ``not informative``; in any letter case), where a verdict
of the validator's list is named (``Open`` only in code or emphasis marks, or
after ``remains``, ``stays`` or ``still``), or where a table cell or a code
span begins with ``Not applicable``, also in emphasis marks. These are not
checked. They are listed so that the labelling record can say what the
labellers could nevertheless see.

What the tool cannot do. It cannot tell whether a sentence without these
words states a direction; the author of the list and the independent reviewer
read for that. It does not search for a hypothesis ID given as a blocking
reason, for the certainty levels ``Very low``, ``Low`` and ``High`` outside a
``Certainty`` column, or for a direction word in lower case outside the forms
listed as ``prose``. It does not read a label that markup splits or that is
spelt with other characters than the rules' own (a character reference, a
soft hyphen or a space of no width inside a word, another kind of hyphen),
the code ``neighbour`` in other marks than backticks
(``<code>neighbour</code>``, ``**neighbour**``), a row of a table that does
not begin with a bar, a table whose header row does not (one that begins on
the line of a list mark among them), a label column under another heading
than the six or with a tag or a number before the word (``<b>Direction</b>``,
``1. Direction``), an HTML table, or a table whose header row lacks the mark
of the quotation, or the indentation of the list item, that holds it (such a
table can be read one column off).

The headings and sections of a file are read by simpler rules than the fields
of a record, and without stopping. A heading that is underlined with ``=`` or
``-``, indented, or in a block quote is not read as a heading, so it does not
end a named section, which then runs further; a line that begins with ``#``
inside a block of HTML other than a comment is read as a heading and ends a
named section early. The report gives the lines of every removal. A line of
three or more backticks or tildes opens a fenced block however far it is
indented. A fenced block or an HTML comment that is never closed runs to the
end of the file, also where the quotation or the list item that holds it has
ended, and a code block that is marked by indentation alone is read as
ordinary text. A tab counts as one character of indentation. A byte order
mark at the start of a brief is read as part of its first line, a carriage
return without a line feed does not end a line of a brief, and a row of
dashes with a vertical tab or a form feed in it is not read as one (a record
with such a character is refused, see above). A line under an alert mark of
GitHub such as ``[!NOTE]`` is read as the next line of that mark's text, so a
field name there, without a list mark before it, begins no field, although
GitHub's site shows the line as a paragraph of its own. Whether every source
of a matrix has its file in the list is not checked here: the list names
files, not rows.

Usage:
    python3 tools/labelling_copies.py passages.toml --check
    python3 tools/labelling_copies.py passages.toml --check --json
    python3 tools/labelling_copies.py passages.toml --out /tmp/copies --json

``--out`` names a directory outside the repository that does not exist or is
empty; each copy is written under it at the path of its source. The copies
are written to a directory beside it first (its name with ``.partial``, which
must not exist and must lie outside the repository too) and moved into place
when all are written, so a failure to write leaves none behind; a run that is
killed while it writes can leave that directory. The report is printed when
the copies are written. Where it cannot be printed (the reader of a pipe has
gone away, the output cannot hold one of its characters, the device is full),
the copies are removed again, because copies without their report are of no
use to a labelling record, and the status is 3; should the copies not let
themselves be removed, the message says where they are. Where the standard
output is closed, the output directory is not looked at and nothing is
written: the status is 3, also where a label is left that the list does not
account for, or 2 where the call, the list or a file is refused first. The
tool's messages and the trace of an error go to the standard error where
there is one that can be written to, and never to the standard output; the
status is the same without it. Only Python's argument parser, which answers a
call that is not one of the forms above, prints its lines of usage on the
standard output where there is no standard error. Where that parser cannot
write its message, the status can be 120.

``--json`` prints the report as JSON in place of the summary; it is the same
with ``--check`` and with ``--out``. It gives the SHA-256 of this tool, of
the list, of each file and of each copy; for each file how many of its
characters were removed; for each removal its lines, its text (the middle
left out where it is long) and what stands before and after it; and for each
kept label the text of its ``keep`` passage and the words around the label. A
``source_line`` counts lines of the file in the repository and a
``copy_line`` counts lines of the copy.

Exit status: 0 when the copies are, or with ``--check`` would be, written; 1
when a label is left that the list does not account for, and for nothing
else; 2 when the call, the list, a file or the output directory cannot be
used as given: the call is not one of the forms above, the list is not in the
format above, a listed path is a symbolic link or leads out of the
repository, a file cannot be read or already holds the marker, a section is
not found once or lies in another listed section, a passage to remove or to
keep is not found the stated number of times, a section or passage reaches
into a field or takes part of a label, a removal would change where a field
begins or ends, a ``keep`` passage covers no label of its own, a record lacks
one of the ten fields, holds a character it may not hold or has a line of
which the tool cannot tell whether it begins, continues or ends a field, a
named field section holds a field, is a title or lies in another, or the
output directory cannot be used; 3 when the tool itself fails or the report
cannot be printed, with the trace of the error. A run that ends with status
1, 2 or 3 leaves no copy, except copies that could not be removed again after
the report failed to print. A run that is killed or interrupted from outside
ends with none of these and can leave the copies or the directory beside
them.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
import tomllib
import traceback
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import NamedTuple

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
HTML = "a block of HTML"
WRAPPED = "the middle of a paragraph or of a list item"

_EDGE = r"A-Za-z0-9_"
# White space as the block structure of Markdown reads it: spaces and tabs,
# and the characters that end a line. Any other character, a no-break space
# for one, is text. The cells of a table are trimmed of ASCII white space.
_WS = " \t\r\n"
_CELL_WS = " \t\r\n\x0b\x0c"
# What a pre-registration record may not hold, because Markdown and this tool
# would count its lines differently: a control character other than a tab and
# a line end, a carriage return without a line feed, a byte order mark.
_UNREADABLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]|\r(?!\n)|\A\ufeff")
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


# A label with the underscores that stand directly before and after it (as
# emphasis marks do): the whole must not stand beside a letter, a digit or a
# further underscore.
_LABEL = re.compile(
    "|".join(
        rf"(?<![{_EDGE}])_*{_term(term)}_*(?![{_EDGE}])" for term in sorted(LABEL_TERMS, key=len, reverse=True)
    )
)
_STRENGTH = re.compile(rf"(?<![{_EDGE}])_*(?:{'|'.join(STRENGTHS)})_*(?![{_EDGE}])", re.IGNORECASE)
_TICKS = re.compile(r"`+")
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
# A list item: its mark and the white space after it. Markdown reads a number
# of up to nine digits as a list number.
_ITEM = re.compile(r"(?P<indent>[ \t]*)(?P<mark>[-*+]|[0-9]{1,9}[.)])(?P<space>[ \t]+)")
_QUOTE = re.compile(r"(?:[ \t]*>[ \t]?)*")
_QUOTE_GAP = re.compile(r"([ \t]*)>")
_LEAD = re.compile(r"[ \t>]*")
# What the text of a line can begin, read without its indentation and without
# the white space at its end (see ``_begins``).
_RULE = re.compile(r"(?:-[ \t]*){3,}$|(?:\*[ \t]*){3,}$|(?:_[ \t]*){3,}$")
_DASHES = re.compile(r"[-:|][-:| \t]*$")
_BULLET = re.compile(r"[-*+](?:[ \t]+|$)")
_NUMBER = re.compile(r"([0-9]{1,9})[.)](?:[ \t]+|$)")
_HEADING_MARK = re.compile(r"(#{1,6})(?:[ \t]|$)")
# How a link definition begins: a label in square brackets and a colon, or
# a bracket that is not closed on its line (the label may go on in the next).
_DEFINITION = re.compile(r"\[[^\]\n]+\]:|\[(?:[^\]\\\n]|\\.)*$")
# A line that may open a block of HTML: a tag, a declaration or a processing
# instruction. An address in angle brackets is not one.
_HTML_LINE = re.compile(r"<(?:[?!]|/?[A-Za-z][A-Za-z0-9-]*(?:[ \t>]|/>|$))")
# The blocks of HTML that Markdown carries across blank lines, to the line
# that holds their end.
_HTML_LONG = (
    (re.compile(r"<(?:pre|script|style|textarea)(?:[ \t>]|$)", re.IGNORECASE),
     re.compile(r"</(?:pre|script|style|textarea)>", re.IGNORECASE)),
    (re.compile(r"<\?"), re.compile(r"\?>")),
    (re.compile(r"<!\[CDATA\["), re.compile(r"\]\]>")),
    (re.compile(r"<![A-Za-z]"), re.compile(r">")),
)
# The marks of block quotes and of list items that may stand before the text
# of a line, in any order.
_INNER = re.compile(r"(?:[ \t>]|(?:[-*+]|[0-9]{1,9}[.)])(?:[ \t]+|$))*")
# A fence or the start of a comment behind marks that ``_block_lines`` does
# not read: a list mark and then a further list mark or a mark of a block
# quote. The white space after each list mark can be read in one way only,
# so a line of many list marks is not searched many times over.
_DEEP_OPEN = re.compile(r"[ \t>]*(?:(?:[-*+]|[0-9]{1,9}[.)])[ \t][ \t>]*)+(`{3,}|~{3,}|<!--)")
_FENCE = re.compile(r"[ \t>]*(`{3,}|~{3,})")
_FENCE_OPEN = re.compile(r"[ \t>]*(?:(?:[-*+]|[0-9]{1,9}[.)])[ \t]+)?(`{3,}|~{3,})")
_COMMENT_START = re.compile(r"[ \t>]*<!--")
_LINE = re.compile(r"[^\n]*\n|[^\n]+")
_ROW = re.compile(r"[ \t>]*\|")
_DELIMITER = re.compile(r"[ \t>]*(?:\|[ \t]*)?:?-+:?(?:[ \t]*\|[ \t]*:?-+:?)*[ \t]*(?:\|[ \t]*)?$")
# A bar ends a cell unless a backslash stands directly before it, as GitHub
# reads a table: also after two backslashes.
_BAR = re.compile(r"(?<!\\)(\|)")
_HEADER_WORD = re.compile(r"[\W_]*([^\W\d_]+)")
_COLUMN_NAMES = {name.casefold(): name for name in LABEL_COLUMNS}


# The edges of a word of running text: no letter and no digit beside it. An
# underscore beside it, as an emphasis mark, does not hide it.
_B = r"(?<![^\W_])"
_E = r"(?![^\W_])"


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
    names.append(rf"{_B}(?:remains?|stays?|still){_GAP}[`*_]*(?-i:Open){_E}")
    return "|".join(names)


PROSE_TERMS = (
    (
        "supports",
        re.compile(
            rf"{_B}support(?:s|ed|ing|ive){_E}"
            rf"|{_B}in{_GAP}support{_GAP}of{_E}|{_B}support{_GAP}(?:for|to){_E}|{_B}(?:some|the){_GAP}support{_E}"
            rf"|{_B}(?:not|to|may|might|would|could|can|cannot|does|do|did|will|should){_GAP}support{_E}",
            re.I,
        ),
    ),
    ("weakens", re.compile(rf"{_B}weaken(?:s|ed|ing)?{_E}", re.I)),
    ("contradicts", re.compile(rf"{_B}contradict(?:s|ed|ing|ion|ions|ory)?{_E}", re.I)),
    ("consistent with", re.compile(rf"{_B}(?:in)?consistent{_GAP}with{_E}", re.I)),
    ("cannot distinguish", re.compile(rf"{_B}cannot{_GAP}distinguish{_E}", re.I)),
    ("not informative", re.compile(rf"{_B}not{_GAP}informative{_E}", re.I)),
    ("verdict", re.compile(_verdict_pattern(), re.I)),
    ("not applicable", re.compile(rf"(?<=[|`])[ \t]*[*_]*(?P<words>Not{_GAP}applicable){_E}")),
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
    except RecursionError:
        raise ListError("the list is not valid TOML: its arrays or tables are nested too deeply to be read") from None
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


def _quote_layout(line: str) -> list[int]:
    """The white space before each mark of a block quote that begins the
    line: how many characters stand before the first mark, and between each
    further mark and the mark before it."""
    layout, position = [], 0
    while mark := _QUOTE_GAP.match(line, position):
        layout.append(len(mark.group(1)))
        position = mark.end()
    return layout


def _in_quotation(line: str, layout: list[int]) -> tuple[int, str] | None:
    """The line as it stands in the quotation whose marks have ``layout``:
    how many of those marks begin it, and what follows them and the one space
    that may follow a mark. ``None`` where a mark of the line stands in
    another place than in the layout, so that it cannot be told whether it
    is a mark of the same quotation. Between two marks, no space and one
    space are the same place."""
    position = taken = 0
    for expected in layout:
        mark = _QUOTE_GAP.match(line, position)
        if not mark:
            break
        gap = len(mark.group(1))
        if gap != expected and not (taken and gap <= 1 and expected <= 1):
            return None
        position = mark.end()
        taken += 1
    if taken and line.startswith(" ", position):
        position += 1
    return taken, line[position:]


def _block_lines(lines: list[str]) -> tuple[list[str], list[bool]]:
    """For each line what it lies in, and whether the line opens it:
    ``FENCED`` for a fenced code block, its two fences included, ``COMMENT``
    for an HTML comment that begins a line, and the empty string for an
    ordinary line.

    A fence is three or more backticks or tildes, which may stand behind a
    list mark where they open the block; a line of backticks that has
    another backtick after them is a code span and opens no block. The block
    is closed by a line of the same mark, at least as long, with nothing
    after it. A comment is closed in the line that holds ``-->``."""
    kinds: list[str] = []
    opens: list[bool] = []
    fence = ""
    comment = False
    for line in lines:
        mark = _FENCE.match(line) if fence else _FENCE_OPEN.match(line)
        opens.append(False)
        if comment:
            kinds.append(COMMENT)
            comment = "-->" not in line
        elif fence:
            kinds.append(FENCED)
            closing = mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= len(fence)
            if closing and not line[mark.end():].strip(_WS):
                fence = ""
        elif mark and (mark.group(1)[0] == "~" or "`" not in line[mark.end():]):
            kinds.append(FENCED)
            opens[-1] = True
            fence = mark.group(1)
        elif _COMMENT_START.match(line):
            kinds.append(COMMENT)
            opens[-1] = True
            comment = "-->" not in line
        else:
            kinds.append("")
    return kinds, opens


def _blocks(lines: list[str]) -> list[str]:
    """For each line what it lies in (see ``_block_lines``)."""
    return _block_lines(lines)[0]


def _heading(line: str) -> tuple[int, str] | None:
    """The level and the text of the heading that the line is, or ``None``:
    one to six ``#`` marks at its start, then white space or the end of the
    line. A run of marks that closes the line, with white space before it,
    is not part of the text."""
    line = line.rstrip("\r\n")
    match = _HEADING_MARK.match(line)
    if not match:
        return None
    text = line[match.end(1):].strip(" \t")
    bare = text.rstrip("#")
    if bare != text and (not bare or bare[-1] in " \t"):
        text = bare.rstrip(" \t")
    return len(match.group(1)), text


def headings(text: str) -> list[tuple[int, int, str]]:
    """The headings of the text as (index of the line, level, text). A line
    inside a fenced code block or an HTML comment is not a heading."""
    lines = _lines(text)
    found: list[tuple[int, int, str]] = []
    for number, kind in enumerate(_blocks(lines)):
        if not kind and (heading := _heading(lines[number])):
            found.append((number, *heading))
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


def _real_marks(line: str) -> tuple[int, str]:
    """How many marks of a block quote begin the line as Markdown reads
    them, the first after no more than three characters of white space and
    each further one after no more than four, and what follows them and the
    one space that may follow a mark."""
    position = count = 0
    while (mark := _QUOTE_GAP.match(line, position)) and len(mark.group(1)) <= (4 if count else 3):
        position = mark.end()
        count += 1
    if count and line.startswith(" ", position):
        position += 1
    return count, line[position:]


def _form(line: str) -> str:
    """The form of a line that begins with a field name: ``row`` behind the
    bar of a table, ``item`` behind a list mark or number, else
    ``paragraph``."""
    body = _unquoted(line)
    if _ITEM.match(body):
        return "item"
    return "row" if body.lstrip(" \t").startswith("|") else "paragraph"


def _behind_marks(rest: str) -> str:
    """What a line that begins with a list mark and has text after it is:
    ``item text`` where that text plainly is the text of a paragraph, also
    behind further list marks, and ``item other`` where it is, or may be,
    something else (a heading, a quotation, a row, a code block, which the
    text is after more than four spaces or a tab, a link definition): a
    line under it then is no wrapped line of it. No more than twenty list
    marks are read, so that a line of many marks is not searched once for
    each of them; behind more it is ``item other``."""
    for _ in range(20):
        item = _ITEM.match(rest)
        if not item or len(item.group("space")) > 4 or "\t" in item.group(0):
            return "item other"
        rest = rest[item.end():]
        begins = _begins(rest.strip(_WS)) if rest.strip(_WS) else "blank"
        if begins == "text":
            return "item text"
        if not begins.startswith(("bullet", "number")):
            return "item other"
    return "item other"


class _Fact(NamedTuple):
    """What one line adds to its run of lines: the lines that stand together
    without a blank line, a fenced block or a comment between them. The
    fields that tell of the run tell of its lines down to this one."""

    count: int  # the marks of a block quote that begin the line
    indent: int  # its indentation behind them
    begins: str  # what it begins (see ``_begins`` and ``_behind_marks``), ``blank`` or ``html``
    top: int  # the first line of the run
    html: bool  # a line of the run begins with ``<`` and may open a block of HTML, or lies in one
    quote: bool  # a line of the run has a mark of a block quote that is indented too far to be one
    tab: bool  # a line of the run is indented with a tab
    loose: bool  # a line of the run is a link definition, a footnote or a row of dashes
    most: int  # the most marks of a block quote that a line of the run has
    hangs: str  # ``text`` where the line is a line of text that hangs on one indented by three or less


class _Reading:
    """The lines of a record while its fields are read from the top down,
    with what each line lies in. A line is read once, when a line under it
    first asks what stands above it, and what it adds to the lines above it
    is kept; so the time that a record takes grows with its length and not
    with the square of it. ``lies`` is final for the lines above the one
    that is being read, and only those are asked about."""

    def __init__(self, lines: list[str], lies: list[str]) -> None:
        self.lines = lines
        self.lies = lies
        self._facts: list[_Fact | None] = []
        # For the marks of a quotation: the run and the line down to which
        # it was searched for a mark in another place, and what was found.
        self._shifted: dict[tuple[int, ...], tuple[int, int, bool]] = {}
        # For a quotation and an indentation: the last line whose list item
        # above was looked for, and the line where that search ended.
        self._parents: dict[tuple[tuple[int, ...], int], tuple[int, int]] = {}
        self._items: dict[tuple[int, int], bool] = {}
        # The last table whose rows were found plain: its quotation and
        # margin, its header row and the last row that was read.
        self.table: tuple[tuple[tuple[int, ...], int], int, int] | None = None

    def _fact(self, at: int) -> _Fact | None:
        """What ``lines[at]`` adds to its run, or ``None`` where it ends
        one: a blank line, or a line of a fenced block or a comment."""
        while len(self._facts) <= at:
            self._facts.append(self._read(len(self._facts)))
        return self._facts[at]

    def _read(self, at: int) -> _Fact | None:
        line = self.lines[at]
        if not line.strip(_WS) or self.lies[at] not in ("", HTML):
            return None
        count, rest = _real_marks(line)
        begins = _begins(rest.strip(_WS)) if rest.strip(_WS) else "blank"
        if begins.startswith(("bullet", "number")):
            begins = _behind_marks(rest)
        if self.lies[at] or _HTML_LINE.match(rest, _INNER.match(rest).end()):
            begins = "html"  # also behind the mark of a list item
        indent = _indent(rest)
        above = self._facts[at - 1] if at else None
        # The line that the text of this one hangs on: a line of text that
        # is indented by four or more may be a wrapped line of the line
        # above it, where that line has its marks of a block quote in the
        # same places (and perhaps more of them), and so on upwards.
        worded = begins in ("text", "item text")
        hangs = "text" if worded and indent <= 3 else "unknown"
        if worded and indent >= 4 and above:
            layout = _quote_layout(line)[:count]
            found = _in_quotation(self.lines[at - 1], layout)
            if found is not None and found[0] == len(layout):
                hangs = above.hangs
        return _Fact(
            count=count,
            indent=indent,
            begins=begins,
            top=above.top if above else at,
            html=begins == "html" or bool(above and above.html),
            # A mark of a block quote that is left behind the real ones is indented too far to be one.
            quote=begins == "quote" or bool(above and above.quote),
            # A tab indents by more than one character, so neither the
            # indentation nor the marks of a block quote behind it are known.
            tab="\t" in line[: len(line) - len(rest.lstrip(" \t"))] or bool(above and above.tab),
            # A link definition may take the lines under it as its address
            # or title, and what follows it then begins a paragraph. A row
            # of dashes makes a table of the line above it, also where that
            # line has no bar, and of the lines under it.
            loose=begins in ("definition", "footnote", "dashes") or bool(above and above.loose),
            most=max(count, above.most) if above else count,
            hangs=hangs,
        )

    def _displaced(self, at: int, layout: list[int]) -> bool:
        """Whether a line of the run of ``lines[at]``, down to that line,
        has a mark of a block quote in another place than ``layout``."""
        if not layout:
            return False
        top, key = self._facts[at].top, tuple(layout)
        seen_top, seen_last, found = self._shifted.get(key, (-1, -1, False))
        if seen_top != top or seen_last > at:
            seen_last, found = top - 1, False
        found = found or any(
            _in_quotation(self.lines[number], layout) is None for number in range(seen_last + 1, at + 1)
        )
        self._shifted[key] = (top, at, found)
        return found

    def open_before(self, index: int) -> str:
        """What the lines directly before ``lines[index]`` leave open for
        it: ``nothing`` (it is the first line, or follows a blank line, a
        fenced block, an HTML comment, a heading or a rule, or opens a
        quotation, so it begins a block whatever it is), ``text`` (it
        follows a line of a paragraph or of a list item's text), ``html`` (a
        line before it begins with ``<`` and may open a block of HTML, which
        runs to the next blank line, or lies in a block of HTML that
        Markdown carries across blank lines), ``mark`` (a line before it has
        a mark of a block quote that is indented by four or more characters,
        or that stands in another place than the marks of this line, so that
        it cannot be told whether the two lines stand in the same
        quotation), or ``unknown``. The lines before it are those back to a
        blank line or to the end of a fenced block or comment."""
        near = self._fact(index - 1) if index else None
        if near is None:
            return "nothing"
        if near.html:
            return "html"
        line = self.lines[index]
        if near.quote or self._displaced(index - 1, _quote_layout(line)):
            # It may belong to a quotation inside a list item.
            return "mark"
        if near.tab:
            return "unknown"
        if near.begins == "blank":
            return "nothing"  # the line before is blank in its quotation
        if near.loose:
            return "unknown"
        if _real_marks(line)[0] > near.count:
            # A quotation opens, unless a line further up has its marks: then
            # the line before may be a wrapped line of that quotation.
            return "unknown" if near.most > near.count else "nothing"
        if near.begins in ("heading", "rule") and near.indent <= 3:
            return "nothing"
        return near.hangs

    def nested(self, index: int, depth: int = 0) -> bool:
        """Whether the list mark that begins ``lines[index]``, indented by
        four or more characters, plainly stands in a list item: the nearest
        line above it that is indented less, in the same quotation, begins a
        list item whose text begins on that line, no more than three
        characters to the left of the mark, and that item is plainly one
        itself."""
        lines = self.lines
        layout = _quote_layout(lines[index])
        indent = _indent(_in_quotation(lines[index], layout)[1])
        key = (tuple(layout), indent)
        known = self._parents.get(key)
        at = index - 1
        while at >= 0:
            found = _in_quotation(lines[at], layout)
            if found is None or found[0] != len(layout):
                return False
            body = found[1]
            if "\t" in body[: len(body) - len(body.lstrip(" \t"))] and body.strip(_WS):
                return False
            if body.strip(_WS) and _indent(body) < indent:
                break
            # Above a line from which the same search went up before, the
            # lines are known to lead to the line where that search ended.
            at = known[1] if known and known[0] == at else at - 1
        else:
            return False
        self._parents[key] = (index, at)
        above = _ITEM.match(body)
        if not above or self.lies[at] or "\t" in above.group(0):
            return False  # no list mark, a line of a fenced block or a comment, or a tab
        if not body[above.end():].strip(_WS):
            # A list mark without text on its line: its item may be empty, with code under it, or may be
            # no item (the underline of a heading).
            return False
        if len(above.group("space")) > 4:
            return False  # the item's text is a code block, which begins one character after the mark
        if not len(above.group(0)) <= indent <= len(above.group(0)) + 3:
            return False
        return self.plain_item(at, depth + 1)

    def plain_item(self, index: int, depth: int = 0) -> bool:
        """Whether ``lines[index]``, which begins with a list mark or
        number, plainly begins a list item as Markdown reads it."""
        if (index, depth) not in self._items:
            marks, body = _real_marks(self.lines[index])
            item = _ITEM.match(body)
            plain = False
            if depth <= 20 and item and not _RULE.match(body.strip(_WS)):
                before = self.open_before(index)
                if before not in ("html", "mark") and (_indent(body) <= 3 or self.nested(index, depth)):
                    # A bullet and the number 1 begin a list also in the middle of a
                    # paragraph; another number does so only where no paragraph is open.
                    plain = item.group("mark") in ("-", "*", "+", "1.", "1)") or before == "nothing"
            self._items[index, depth] = plain
        return self._items[index, depth]


def _plain_block(reading: _Reading, first: int, opens: list[bool]) -> bool:
    """Whether the fenced code block or HTML comment that begins in
    ``lines[first]`` is plainly one as Markdown reads it, with the same last
    line: its first line is indented by no more than three characters
    behind its marks of a block quote, without a list mark or a tab; none
    of the lines directly above it may open a block of HTML, or has a mark
    of a block quote that is indented by four or more characters or stands
    in another place; every line of it has those marks in the same places
    and, where the first line is indented, is indented at least as far and
    without a tab; and the fence that closes it stands behind no tab and no
    further mark and is indented by no more than three characters."""
    lines, blocks = reading.lines, reading.lies
    line = lines[first]
    marks, body = _real_marks(line)
    layout = _quote_layout(line)
    column = _indent(body)
    if "\t" in line[: len(line) - len(body.lstrip(" \t"))] or column > 3 or _ITEM.match(body):
        return False  # also where a mark is indented too far to be one: it is left in the body
    if reading.open_before(first) in ("html", "mark"):
        return False
    last = first
    while last + 1 < len(lines) and blocks[last + 1] and not opens[last + 1]:
        last += 1
    for number in range(first + 1, last + 1):
        found = _in_quotation(lines[number], layout)
        if found is None or found[0] != marks:
            return False
        rest = found[1]
        lead = rest[: len(rest) - len(rest.lstrip(" \t"))]
        if rest.strip(_WS) and column and ("\t" in lead or len(lead) < column):
            return False
    fence = _FENCE_OPEN.match(line)
    if fence and last > first:
        rest = _in_quotation(lines[last], layout)[1]
        lead = rest[: len(rest) - len(rest.lstrip(" \t"))]
        closes = _FENCE.match(lines[last])
        closed = bool(
            closes
            and closes.group(1)[0] == fence.group(1)[0]
            and len(closes.group(1)) >= len(fence.group(1))
            and not lines[last][closes.end():].strip(_WS)
        )
        if closed and ("\t" in lead or not rest.strip(_WS).startswith(fence.group(1)[0]) or len(lead) > 3):
            return False
    return True


def _html_end(lines: list[str], index: int) -> int:
    """Where the block of HTML ends that ``lines[index]`` may open and that
    Markdown carries across blank lines (``<pre>``, ``<script>``,
    ``<style>``, ``<textarea>``, a processing instruction, a declaration,
    ``<![CDATA[``): the index of the line that holds its end, the last line
    where it has none, or -1 where the line opens no such block."""
    line = lines[index]
    at = _INNER.match(line).end()
    for opening, closing in _HTML_LONG:
        found = opening.match(line, at)
        if found:
            if closing.search(line, found.end()):
                return index
            later = (number for number in range(index + 1, len(lines)) if closing.search(lines[number]))
            return next(later, len(lines) - 1)
    return -1


def _field_begins(reading: _Reading, index: int, name: str, after: str) -> bool:
    """Whether ``lines[index]``, which begins with the field name ``name``
    outside a fenced block and a comment, begins a field: a list item, a
    table row or a paragraph. ``False`` where it is a line in the middle of
    a paragraph or of a list item's text. Raises ``ListError`` where that
    cannot be told from the lines before it. ``after`` is the form of the
    field that ends directly before the line, or the empty string."""
    lines, blocks = reading.lines, reading.lies
    line = lines[index]
    marks, body = _real_marks(line)
    form = _form(line)

    def untold(why: str) -> ListError:
        return ListError(
            f"line {index + 1} begins with the field name '{name}' {why}; "
            "this tool cannot tell whether it begins a field"
        )

    if "\t" in line[: len(line) - len(body.lstrip(" \t"))]:
        raise untold("behind a tab")
    if body.lstrip(" \t").startswith(">"):
        raise untold("behind a mark of a block quote that is indented by four or more characters")
    # A table row: the rows above it lead up to a header row that begins a
    # block and has a row of dashes under it. Each of them plainly is a row
    # of the same table: it stands in the same quotation, begins with a bar
    # after as many spaces as this line, which are no more than three (a
    # row that is indented less may stand outside the list item that holds
    # the table), and has a cell (a row without one ends a table).
    layout = _quote_layout(line)
    margin = len(body) - len(body.lstrip(" "))

    def row(at: int) -> bool:
        found = _in_quotation(lines[at], layout)
        if found is None or found[0] != len(layout) or blocks[at]:
            return False
        return found[1].startswith(" " * margin + "|") and bool(_cells(found[1].strip(_WS)))

    plain = form == "row" and margin <= 3 and row(index)
    if plain and after == "row" and row(index - 1):
        # The row under a field that is a row of the same table: what
        # stands above the two was read for that field.
        return True
    # A field that is a list item and ends directly before the line leaves
    # nothing open: all that follows such a field and is not indented under
    # it ends it or is refused.
    before = "nothing" if after == "item" else reading.open_before(index)
    if before == "html":
        raise untold("after a line that begins with '<' and may open a block of HTML, or that lies in one")
    if before == "mark":
        raise untold(
            "after a line with a mark of a block quote that is indented by four or more characters or stands in "
            "another place than the marks of this line"
        )
    if form == "paragraph":
        if before == "text":
            return False
        if before == "unknown":
            raise untold(
                "directly after a line that is neither blank, nor a heading or a rule, nor plainly a line of text"
            )
        if _indent(body) > 3:
            raise untold("indented by four or more characters, as a code block is")
        return True
    if form == "item":
        if _indent(body) > 3 and not reading.nested(index):
            raise untold(
                "behind a list mark that is indented by four or more characters and does not plainly stand in a "
                "list item"
            )
        if _ITEM.match(body).group("mark") in ("-", "*", "+", "1.", "1)") or before == "nothing":
            return True
        raise untold(
            "behind a list number other than 1 that follows neither a blank line nor a field that is a list item"
        )
    # The rows above it, up to the header or to a row of a table that was
    # found plain for an earlier field, in the same quotation and with the
    # same margin.
    key = (tuple(layout), margin)
    known = reading.table if reading.table and reading.table[0] == key else None
    top, proven = index, False
    while plain and not proven and top > 0 and row(top - 1):
        top -= 1
        proven = bool(known) and known[1] <= top <= known[2]
    if proven:
        top = known[1]
    elif not plain or not _opens_table(lines, top, layout, margin) or reading.open_before(top) != "nothing":
        raise untold(
            "in a row that does not plainly stand in a table (a header row after a blank line or a heading, a row of "
            "dashes with as many cells under it, and rows that begin with a bar)"
        )
    reading.table = (key, top, index)
    return True


def _begins(text: str) -> str:
    """What a line begins, from its text without indentation and without the
    white space at its end: ``rule`` (three or more hyphens, asterisks or
    underscores), ``hyphens`` (two hyphens), ``equals`` (equal signs only),
    ``dashes`` (hyphens with a bar or a colon among them, as in the row under
    the header of a table), ``row`` (it begins with a bar), ``quote``,
    ``heading``, ``bullet`` or ``bare bullet`` (a bullet mark with or without
    text after it), ``number`` or ``bare number`` (a list number), with
    `` one`` added where the number is written ``1`` and `` padded one``
    where it is written with zeros before the 1, ``html`` (it begins as a
    tag, a declaration or a processing instruction of HTML does),
    ``footnote`` (it begins with ``[^``), ``definition`` (a label in
    square brackets and a colon, as a link definition has them, or a square
    bracket that is not closed on the line), and otherwise ``text``."""
    if _RULE.match(text):
        return "rule"
    if text == "--":
        return "hyphens"
    if text and not text.strip("="):
        return "equals"
    if _DASHES.match(text) and "-" in text and ("|" in text or ":" in text):
        return "dashes"
    if text.startswith("|"):
        return "row"
    if text.startswith(">"):
        return "quote"
    if _HEADING_MARK.match(text):
        return "heading"
    match = _BULLET.match(text)
    if match:
        return "bullet" if match.end() < len(text) else "bare bullet"
    match = _NUMBER.match(text)
    if match:
        kind = "number" if match.end() < len(text) else "bare number"
        if match.group(1) == "1":
            return kind + " one"
        return kind + (" padded one" if match.group(1).lstrip("0") == "1" else "")
    if _HTML_LINE.match(text):
        return "html"
    if text.startswith("[^"):
        return "footnote"
    if _DEFINITION.match(text):
        return "definition"
    return "text"


# What ends a field where it stands directly after a line of the field: for a
# list item only where the line is not indented under the item.
_ENDS_ITEM = {"rule", "bullet", "bare bullet", "heading", "quote", "block"}
_ENDS_PARAGRAPH = {"rule", "bullet", "heading", "quote", "block", "number one"}


def _opens_table(lines: list[str], index: int, layout: list[int], margin: int) -> bool:
    """Whether the row in ``lines[index]`` is the header of a table: it is
    indented by ``margin`` spaces, and the next line stands in the same
    quotation with the same indentation, begins with a bar, and is a row of
    dashes with as many cells."""
    if index + 1 >= len(lines):
        return False
    row, under = _in_quotation(lines[index], layout), _in_quotation(lines[index + 1], layout)
    if not row or not under or row[0] != len(layout) or under[0] != len(layout):
        return False
    text = under[1].strip(_WS)
    return (
        row[1].startswith(" " * margin + "|")
        and under[1].startswith(" " * margin + "|")
        and text.startswith("|")
        and bool(_DELIMITER.match(text))
        and len(_cells(under[1])) == len(_cells(row[1]))
    )


def _field_end(lines: list[str], index: int, blocks: list[str], opens: list[bool], name: str, at: int) -> int:
    """The line after the field ``name`` that begins in ``lines[index]``,
    where the name stands at the offset ``at`` of that line. Raises
    ``ListError`` where it cannot be told from the text whether a line
    continues the field."""
    layout = _quote_layout(lines[index])
    quote = len(layout)
    body = _in_quotation(lines[index], layout)[1]
    if body.lstrip(" \t").startswith("|"):
        return index + 1  # a table row is a field of its own
    own = _ITEM.match(body)
    numbered = bool(own) and own.group("mark")[0].isdigit()
    margin = _indent(body)  # of the item's mark, or of the paragraph's first line
    width = len(own.group(0)) if own else 0  # where the text of the item begins
    field = f"the {'bulleted ' if own and not numbered else ''}field '{name}'"
    untold = "this tool cannot tell whether it continues the field"
    if "\t" in lines[index][:at] or (own and len(own.group("space")) > 4):
        raise ListError(
            f"line {index + 1}: a tab stands before the name of {field}, or more than four spaces after its list "
            "mark; this tool cannot tell where the field ends"
        )

    def placed(line: int) -> tuple[int, str]:
        """The line as it stands in the field's quotation."""
        found = _in_quotation(lines[line], layout)
        if found is None:
            lead = _LEAD.match(lines[line]).group(0)
        else:
            lead = lines[line][:len(lines[line]) - len(found[1].lstrip(" \t"))]
        if "\t" in lead and lines[line][len(lead):].strip(_WS):
            raise ListError(f"line {line + 1}, after {field}, is indented with a tab; {untold}")
        if found is None:
            raise ListError(
                f"line {line + 1}, after {field}, has a mark of a block quote in another place than the field's "
                f"line has it; {untold}"
            )
        return found

    def in_block(line: int) -> ListError:
        # After a paragraph no line of a block is passed but the wrapped line that this tool reads as its fence.
        where = (
            "lies in a fenced code block or an HTML comment that begins under the field, and is not indented under it"
            if own
            else "follows a wrapped line of the field with a fence behind a list mark, which this tool would read as "
            "the beginning of a fenced code block"
        )
        return ListError(f"line {line + 1}, after {field}, {where}; {untold}")

    end = index + 1
    while end < len(lines):
        # With fewer marks than the field's line the line lies outside the
        # field's quotation; a mark that is left in it opens a quotation of
        # its own.
        marks, body = placed(end)
        indent = _indent(body)
        if not body.strip(_WS):
            # A blank line ends a paragraph, and outside the field's quotation
            # it ends the quotation. It ends a list item too, unless what
            # follows it in the same quotation is indented under the item.
            following = end
            while own and following < len(lines):
                marks, body = placed(following)
                if marks < quote or body.strip(_WS):
                    break
                following += 1
            if not (own and marks == quote and following < len(lines)):
                break
            if _indent(body) >= width:
                end = following
                continue
            if blocks[following] and not opens[following]:
                raise in_block(following)
            break
        if own and marks == quote and indent >= width:
            end += 1  # whatever is indented under the item belongs to it
            continue
        if blocks[end] and not opens[end]:
            raise in_block(end)
        # A fence behind a list mark opens a block only where that mark begins a list item, so such a line
        # is read by its list mark: after a paragraph a list number other than 1 begins none.
        begins = "block" if opens[end] and not _ITEM.match(body) else _begins(body.strip(_WS))
        if not own and marks == quote and indent >= margin + 4 and begins != "block":
            end += 1  # four or more beyond a paragraph's own indentation, any line is a wrapped line
            continue
        if not own and begins in ("text", "definition"):
            end += 1  # a wrapped line, also where it lacks the marks of the field's quotation
            continue
        first = bool(_FIELD_START.match(lines[end]))
        if begins in ("number", "bare number") and not first:
            if not own and marks == quote and indent >= margin:
                end += 1  # after a paragraph such a line is a wrapped line
                continue
            if not (own and numbered and marks == quote):  # where it is not the next item of the numbered list
                raise ListError(f"line {end + 1} begins like a list number directly after {field}; {untold}")
        if own:
            ends = begins in _ENDS_ITEM or begins.startswith(("number", "bare number"))
        elif begins == "row":
            ends = _opens_table(lines, end, layout, margin)
        else:
            ends = (
                begins in _ENDS_PARAGRAPH
                or (begins == "number" and first)
                or (begins == "bare bullet" and body.strip(_WS) == "-")
                or begins in ("hyphens", "equals")
            )
        # An underline belongs to the paragraph's own block, so it is read only at the paragraph's indentation;
        # what begins a block of its own is read there and wherever it is indented by three characters or less.
        clear = (marks == quote and indent == margin) or (indent <= 3 and begins not in ("hyphens", "equals", "row"))
        if ends and clear:
            break
        if own:
            raise ListError(
                f"line {end + 1} stands directly after {field} and is not indented under it; {untold} (put a blank "
                "line before it, or, where it belongs to the field, indent it under the field)"
            )
        raise ListError(
            f"line {end + 1} stands directly after {field}, which is a paragraph, and reads neither as a wrapped "
            f"line nor plainly as the beginning of another block; {untold}"
        )
    if end < len(lines) and blocks[end] and not opens[end]:
        raise in_block(end)  # a block that begins under the field is still open where the field ends
    return end


def _scan_fields(text: str) -> tuple[list[Region], list[dict]]:
    """The fields of the template in the text, and every line that begins
    with a field name without being a field, with the reason."""
    unreadable = _UNREADABLE.search(text)
    if unreadable:
        what = {"\r": "a carriage return without a line feed", "\ufeff": "a byte order mark"}.get(
            unreadable.group(0), f"the control character U+{ord(unreadable.group(0)):04X}"
        )
        raise ListError(
            f"line {_line(text, unreadable.start())} holds {what}; Markdown and this tool would not count the "
            "lines of such a record alike, so its fields are not read"
        )
    lines = _lines(text)
    starts = _line_starts(text) + [len(text)]
    blocks, opens = _block_lines(lines)
    # What each line lies in, with the blocks of HTML that Markdown carries
    # across blank lines; these are found on the way down, outside the fields.
    lies = list(blocks)
    reading = _Reading(lines, lies)
    regions: list[Region] = []
    unread: list[dict] = []
    index = 0
    last = (-1, "")  # where the field before ends, and its form
    doubt = 0  # the line where the first block begins that cannot be read with certainty
    while index < len(lines):
        line = lines[index]
        if not doubt:
            deep = None if blocks[index] else _DEEP_OPEN.match(line)
            if opens[index] and not _plain_block(reading, index, opens):
                doubt = index + 1
            elif deep and not (deep.group(1).startswith("`") and "`" in line[deep.end():]):
                doubt = index + 1
            elif not lies[index] and (end := _html_end(lines, index)) >= 0:
                if any(opens[index: end + 1]):
                    # A fence or a comment inside it is read by this tool, and not by Markdown.
                    doubt = index + 1 + opens[index: end + 1].index(True)
                for number in range(index, end + 1):
                    lies[number] = lies[number] or HTML
        match = _FIELD_START.match(line)
        if not match:
            index += 1
            continue
        name = _FIELD_NAMES[match.group(1).casefold()]
        if doubt or lies[index] == HTML:
            where = (
                f"after line {doubt}, where a fenced code block or an HTML comment begins that this tool cannot "
                "read with certainty (its first line is indented by four or more characters or by a tab, or stands "
                "behind a list mark or inside a block of HTML; a line directly above it may open a block of HTML, "
                "or has a mark of a block quote that is indented by four or more characters or stands in another "
                "place; a line of it has not the first line's marks of a block quote in the same places or, where "
                "the first line is indented, is indented less or with a tab; or the fence that closes it is "
                "indented by four or more characters or stands behind a tab or a further mark)"
                if doubt
                else "inside a block of HTML"
            )
            raise ListError(
                f"line {index + 1} begins with the field name '{name}' {where}; this tool cannot tell whether it "
                "begins a field"
            )
        why = blocks[index]
        if not why and not _field_begins(reading, index, name, last[1] if last[0] == index else ""):
            why = WRAPPED
        if why:
            unread.append({"name": name, "source_line": index + 1, "in": why})
            index += 1
            continue
        end = _field_end(lines, index, blocks, opens, name, match.start(1))
        regions.append(Region(starts[index], starts[end], name))
        last = (end, _form(line))
        index = end
    return regions, unread


def field_regions(text: str, sections: tuple[str, ...] = (), where: str = "the record") -> list[Region]:
    """The fields of a pre-registration record: each list item, paragraph or
    table row that begins with a field name of the template, to its end, and
    each section whose heading is named in ``sections``."""
    try:
        regions, _ = _scan_fields(text)
    except ListError as error:
        raise ListError(f"{where}: {error}") from None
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
    space around them. A bar with a backslash directly before it does not
    end a cell."""
    body = line.rstrip("\r\n")
    edges = [match.start(1) for match in _BAR.finditer(body)]
    if body[edges[-1] + 1:].strip(_CELL_WS):
        edges.append(len(body))  # a last cell without a closing bar
    cells = []
    for left, right in zip(edges, edges[1:]):
        inner = body[left + 1:right]
        start = left + 1 + len(inner) - len(inner.lstrip(_CELL_WS))
        cells.append((start, start + len(inner.strip(_CELL_WS))))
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
    in the rows below the header that begin with a bar, down to the next
    blank line. Empty cells are left out. A row with a row of dashes under it
    is a header also among the rows of a table. GitHub begins a second table
    there where the first has ended (for one, where a quotation begins or
    ends, or a list item ends, directly before it), and else reads on in the
    first: so the rows below it are read under its label columns and under
    those of the headers above it, and the row itself and its row of dashes
    as rows under those above."""
    lines = _lines(text)
    starts = _line_starts(text)
    cells: list[tuple[int, int, str]] = []
    columns: dict[int, str] | None = None  # the label columns above the line, in the rows that it stands in
    index = 0
    while index < len(lines):
        if not _ROW.match(lines[index]):
            # Only a blank line ends the rows: GitHub reads a line without a bar as a row of the table too.
            if not lines[index].strip(_WS + ">"):
                columns = None
            index += 1
            continue
        header = index + 1 < len(lines) and bool(_DELIMITER.match(lines[index + 1].rstrip("\r\n")))
        # The row of dashes under a header need not begin with a bar; it is read as a row where it does.
        rows = (index, index + 1) if header and _ROW.match(lines[index + 1]) else (index,)
        for row in rows if columns else ():
            for number, (start, end) in enumerate(_cells(lines[row])):
                if number in columns and start < end:
                    cells.append((starts[row] + start, starts[row] + end, columns[number]))
        if header:
            columns = columns or {}
            for number, (start, end) in enumerate(_cells(lines[index])):
                if column := _label_column(lines[index][start:end]):
                    columns[number] = column
        index += 2 if header else 1
    return cells


def neighbour_hits(text: str) -> list[tuple[int, int, str]]:
    """The word ``neighbour`` where it may read as the reason code: where a
    run of backticks stands before it and a run of the same length after it
    with no blank line between the two (so in every code span, however its
    marks pair, and also between two code spans of one paragraph), directly
    after a backtick, or in a fenced code block."""
    found = {match.start() for match in _MARKED_NEIGHBOUR.finditer(text)}
    lines = _lines(text)
    starts = _line_starts(text) + [len(text)]
    kinds = _blocks(lines)
    first = 0
    for number in range(len(lines) + 1):
        if number < len(lines):
            if kinds[number] == FENCED:
                found.update(starts[number] + match.start() for match in _NEIGHBOUR.finditer(lines[number]))
            if lines[number].strip(_WS):
                continue
        # The lines since the last blank line: for each length of a run of
        # backticks, where the first such run ends and the last one begins.
        stretch = text[starts[first]:starts[number]]
        earliest: dict[int, int] = {}
        latest: dict[int, int] = {}
        for run in _TICKS.finditer(stretch):
            earliest.setdefault(len(run.group(0)), run.end())
            latest[len(run.group(0))] = run.start()
        for match in _NEIGHBOUR.finditer(stretch):
            if any(end <= match.start() and latest[length] >= match.end() for length, end in earliest.items()):
                found.add(starts[first] + match.start())
        first = number + 1
    return [(start, start + len(NEIGHBOUR), NEIGHBOUR) for start in sorted(found)]


def label_hits(text: str) -> list[tuple[int, int, str]]:
    """Every label in the text as (start, end, label): a direction value or a
    reason code written as the rules write it, a strength word in any letter
    case, and the word ``neighbour`` where it reads as the reason code."""
    hits = []
    for pattern in (_LABEL, _STRENGTH):
        for match in pattern.finditer(text):
            # The underscores are read with the label only to find its edges.
            word = match.group(0)
            start = match.end() - len(word.lstrip("_"))
            end = match.start() + len(word.rstrip("_"))
            hits.append((start, end, _flat(text[start:end])))
    return sorted(hits + neighbour_hits(text))


def prose_hits(text: str) -> list[tuple[int, int, str]]:
    """Words of direction in running text and names of verdicts, as (start,
    end, term). They are reported, not checked."""
    hits = []
    for term, pattern in PROSE_TERMS:
        for match in pattern.finditer(text):
            # Where a pattern takes in what stands before its words, the place is that of the words.
            hits.append((*match.span("words" if "words" in pattern.groupindex else 0), term))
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
    for start, end, term in label_hits(source):
        left = _left(start, end, removed)
        if left and left != [(start, end)]:
            what = next(item for span_start, span_end, item in removed if span_start < end and start < span_end)
            taker = f"remove {what['passage']}" if "passage" in what else f"section '{what['section']}'"
            raise ListError(
                f"{entry.path}, {taker}: takes part of the label '{term}' in line {_line(source, start)} and would "
                "leave the rest of it, which is not found as a label; list the whole label"
            )
    parts, position = [], 0
    for start, end, _ in removed:
        parts += [source[position:start], MARKER]
        position = end
    copy = "".join(parts + [source[position:]])

    try:
        copy_regions = field_regions(copy, entry.field_sections, "the copy") if record else []
    except ListError as error:
        raise ListError(
            f"{entry.path}: after the removals the fields cannot be read ({error}); a listed section or passage "
            "touches a line that bounds a field, or leaves the marker directly under one (where a whole list item "
            "is removed there, list its text without its list mark)"
        ) from None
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


def write_copies(copies: dict[str, str], out: Path, root: Path) -> tuple[Path, bool]:
    """Write each copy under ``out`` at the path of its source. The copies go
    to a directory beside ``out`` first and are moved into place when all are
    written, so that a failure to write leaves no part of them behind.
    Returns the directory as resolved, and whether it existed before."""
    try:
        target, repository = out.resolve(), root.resolve()
        staging = target.with_name(target.name + ".partial")
        if any(path == repository or repository in path.parents for path in (target, staging)):
            raise ListError(
                f"{out}: the copies go to a directory outside the repository, and so does the directory beside it "
                f"in which they are written first ({staging.name})"
            )
        if target.exists() and (not target.is_dir() or any(target.iterdir())):
            raise ListError(f"{out}: exists and is not an empty directory")
        if staging.exists():
            raise ListError(f"{staging}: is in the way (left by an earlier run?); remove it first")
        existed = target.exists()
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
    except BaseException:
        shutil.rmtree(staging, ignore_errors=True)  # an interrupt, for one
        raise
    return target, existed


def withdraw_copies(target: Path, existed: bool) -> None:
    """Remove the copies that ``write_copies`` has written, and leave the
    directory as it was before: empty where it existed, else absent."""
    shutil.rmtree(target)
    if existed:
        target.mkdir()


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


def _say(message: str) -> None:
    """Print a message on the standard error, where there is one and it can
    be written to. Without this, ``print`` would send the message to the
    standard output where the standard error is closed, and a failure to
    write it would end the run with another status than the one it has."""
    if sys.stderr is None:
        return
    try:
        print(message, file=sys.stderr, flush=True)
    except (OSError, ValueError):
        try:
            # What is left in the buffer would be written again, and fail
            # again, when the interpreter ends.
            descriptor = sys.stderr.fileno()
            null = os.open(os.devnull, os.O_WRONLY)
            os.dup2(null, descriptor)
            os.close(null)
        except (AttributeError, OSError, ValueError):
            pass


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
        text = json.dumps(report, indent=2, ensure_ascii=False) if args.json else render(report)
        if sys.stdout is None:
            # ``print`` does nothing then, and the copies would stand without their report.
            raise OSError("the standard output is closed, so the report cannot be printed")
        written = None
        if args.out is not None and not report["unaccounted"]:
            written = write_copies(copies, args.out, args.root)
        try:
            print(text, flush=True)
        except BaseException:
            # Copies without their report are of no use to a labelling record.
            if written is not None:
                try:
                    withdraw_copies(*written)
                    _say("error: the report could not be printed, so the copies were removed again")
                except OSError as error:
                    _say(
                        f"error: the report could not be printed, and the copies in {written[0]} could not be "
                        f"removed again ({error}); remove them by hand"
                    )
            try:
                # What is left in the buffer would be written again, and
                # fail again, when the interpreter ends.
                descriptor = sys.stdout.fileno()
                null = os.open(os.devnull, os.O_WRONLY)
                os.dup2(null, descriptor)
                os.close(null)
            except (AttributeError, OSError, ValueError):
                pass
            raise
    except ListError as error:
        _say(f"error: {error}")
        return 2
    except Exception:  # noqa: BLE001 - a fault of the tool must not read as "a label is left"
        _say(traceback.format_exc().rstrip("\n"))
        return 3
    return 1 if report["unaccounted"] else 0


if __name__ == "__main__":
    sys.exit(main())
