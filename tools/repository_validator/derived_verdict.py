"""Derived verdicts for evidence matrices (#181, E1-E5 and E8).

A matrix opts in with ``derived: yes`` in its assessment line. For such a
matrix the verdict is computed from its rows and its assessment line, and the
label must carry the computed verdict unless a verdict override line records a
maintainer decision. The rules are defined in
governance/hypothesis-evaluation.md#derived-verdicts.

Matrices without ``derived: yes`` keep the earlier checks only; they are
pending re-derivation by their owning cluster. Whether a matrix that should
carry the marker carries it is a base-versus-head question for the author and
independent review.

The checks here read only the matrix, its assessment line, the record lines
that follow it and the card text. Whether a strength, a design label or a
record is sound remains a review judgment.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date
import re
from typing import Callable

TRIANGULATED = "Plausible — triangulated"
SUPPORTED = "Supported within scope"
PROVISIONAL = "Provisional support"
MIXED = "Mixed / context-dependent"
WEAKENED = "Weakened / rejected within scope"
OPEN = "Open"

AGAINST_DIRECTIONS = ("Weakens", "Contradicts")
MATERIAL_STRENGTHS = ("Strong", "Moderate")
CERTAINTIES = ("High", "Moderate", "Low", "Very low")

PREREGISTRATION_PREFIX = "**Pre-registration —**"
DISCONFIRMATION_PREFIX = "**Disconfirmation —**"
TRIANGULATION_PREFIX = "**Triangulation —**"
OVERRIDE_PREFIX = "**Verdict override —**"
RECORD_PREFIXES = (
    PREREGISTRATION_PREFIX,
    DISCONFIRMATION_PREFIX,
    TRIANGULATION_PREFIX,
    OVERRIDE_PREFIX,
)
MINIMUM_DISCONFIRMATION_QUERIES = 6
_RECORD_PATH_RE = re.compile(r"^governance/reviews/[A-Za-z0-9._/-]+\.md$")
_DATE_RE = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")
_DESIGN_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
# The field of the pre-registration template in which a record says whether it
# was written before its evidence was assessed (governance/templates.md). The
# field may stand in a bulleted or numbered list item, a block quote, a table
# row or plain text, and its name may carry emphasis. A colon, or the bar that
# closes a table cell, follows the name: the words alone, inside a sentence
# that happens to wrap there, are not the field.
_WRITTEN_BEFORE_RE = re.compile(
    r"^[ \t>]*(?:(?:[-*+]|[0-9]+[.)])[ \t]+)?(?:\|[ \t]*)?[*_`]*"
    r"Written before assessing(?P<rest>[*_`?]*[ \t]*[:|].*)$",
    re.IGNORECASE,
)
# A line that ends the paragraph or list item of the field: a heading or a
# table row. A blank line ends it too, and so does the next list item: one
# indented no deeper than the field's own item or, where the field is not a
# list item, one that is not indented. A deeper item is taken as part of the
# field's item and is read.
_NEXT_UNIT_RE = re.compile(r"^[ \t>]*(?:#{1,6}(?:[ \t]|$)|\|)")
_ITEM_RE = re.compile(r"^(?P<indent>[ \t]*)(?:[-*+]|[0-9]{1,3}[.)])[ \t]+")
_QUOTE_RE = re.compile(r"^(?:[ \t]*>[ \t]?)*")
# Punctuation and marks that may stand between the field's name and its answer.
_ANSWER_LEAD = "*_`:|?\"'\u201c\u201d( \t"
# Verbs that state an established result. Under E8 they are reserved for
# certainty High, in present and past forms; "not", "no", "never" or "n't"
# directly before them is a negation.
_STRONG_VERB_RE = re.compile(
    r"(?<![A-Za-z])(?<!not )(?<!no )(?<!never )(?<!cannot )(?<!n't )(?<!n\u2019t )"
    r"(show(?:s|ed|n)?|demonstrat(?:es?|ed)|establish(?:es|ed)?|prov(?:es?|ed|en)"
    r"|confirm(?:s|ed)?)(?![A-Za-z])",
    re.IGNORECASE,
)


def _valid_date(value: str) -> bool:
    if not _DATE_RE.fullmatch(value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


@dataclass(frozen=True)
class Row:
    source: str
    direction: str
    strength: str
    family: str


@dataclass(frozen=True)
class DerivedIssue:
    code: str
    message: str
    line: int


def parse_record_line(text: str, prefix: str) -> dict[str, str] | None:
    """Parse ``<prefix> key: value · key: value``; ``None`` if malformed."""
    stripped = text.strip()
    if not stripped.startswith(prefix):
        return None
    fields: dict[str, str] = {}
    for part in stripped[len(prefix):].split(" · "):
        key, separator, value = part.partition(":")
        key, value = key.strip(), value.strip()
        if not separator or not key or not value or key in fields:
            return None
        fields[key] = value
    return fields


def _unquoted(line: str) -> str:
    """``line`` without its block-quote marks and with tabs written as spaces,
    so that the indentation of a list item is counted in columns. Tabs are
    expanded before the marks are dropped, because a tab ends at a tab stop
    (every four columns) of the whole line, its quote marks included.
    """
    return _QUOTE_RE.sub("", line.expandtabs(4))


def record_says_results_seen(text: str) -> bool:
    """Whether a pre-registration record file says of itself that its results
    were already seen: a ``Written before assessing:`` field whose answer
    begins with "retrospective" or contains "results already seen", the two
    forms of the template's own answer (#236).

    The answer is read to the end of the paragraph or list item of the
    field, with the items nested under it, so it may begin on the next
    line, wrap, or stand in a sub-item. A wrapped line that begins like the
    next list item ends the answer as that item would. Because indentation
    is counted in columns, a tab can make such a line end the answer where
    a count of characters read on, for instance under a field line that
    Markdown shows as running text (indented far past the item above it, or
    numbered other than 1 under a paragraph). A file that holds several
    parts answers the field once for each; one such answer is enough, so
    the check fails closed for a file that mixes a retrospective part with
    one written in advance. It also fails closed for an answer that uses
    the words "results already seen" to deny them, and for a record that
    still holds the template's placeholder for the field. An answer in
    another paragraph than the field, and a record without the field, are
    not seen.
    """
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = _WRITTEN_BEFORE_RE.match(line)
        if not match:
            continue
        parts = [match.group("rest")]
        own = _ITEM_RE.match(_unquoted(line))
        depth = len(own.group("indent")) if own else 0
        for following in lines[index + 1:]:
            body = _unquoted(following)
            if not body.strip() or _NEXT_UNIT_RE.match(following):
                break
            item = _ITEM_RE.match(body)
            if item:
                if len(item.group("indent")) <= depth:
                    break
                body = body[item.end():]
            parts.append(body.strip())
        value = " ".join(" ".join(parts).split()).lstrip(_ANSWER_LEAD).lower()
        if value.startswith("retrospective") or "results already seen" in value:
            return True
    return False


def material_against(rows: list[Row]) -> list[Row]:
    return [
        row
        for row in rows
        if row.direction in AGAINST_DIRECTIONS and row.strength in MATERIAL_STRENGTHS
    ]


def material_support_families(rows: list[Row]) -> set[str]:
    """Families with at least one Supports row of strength Strong or Moderate."""
    return {
        row.family
        for row in rows
        if row.direction == "Supports" and row.strength in MATERIAL_STRENGTHS
    }


def at_least(certainty: str, floor: str) -> bool:
    return (
        certainty in CERTAINTIES
        and CERTAINTIES.index(certainty) <= CERTAINTIES.index(floor)
    )


def derive_verdict(
    rows: list[Row], certainty: str, triangulated: bool, occurrence: bool = False
) -> str:
    """The E1 table. ``triangulated`` is whether E2 is met.

    Rows whose direction is ``Consistent``, ``Not informative`` or ``Cannot
    distinguish`` count for nothing (#236). For an occurrence part,
    ``Supported within scope`` also needs a ``Supports`` row of strength
    ``Moderate`` or ``Strong``, and the part is never triangulated.
    """
    supports = [row for row in rows if row.direction == "Supports"]
    against = material_against(rows)
    if supports and against:
        return MIXED
    if against:
        return WEAKENED if at_least(certainty, "Low") else OPEN
    if not supports:
        return OPEN
    if occurrence:
        if at_least(certainty, "Moderate") and material_support_families(rows):
            return SUPPORTED
        return PROVISIONAL
    if triangulated and at_least(certainty, "Moderate"):
        return TRIANGULATED
    if at_least(certainty, "Moderate"):
        return SUPPORTED
    return PROVISIONAL


def validate_derived(
    *,
    hypothesis_id: str,
    verdict: str,
    rows: list[Row],
    certainty: str,
    downgrades: tuple[str, ...],
    flag: bool | None,
    label_line: int,
    record_lines: list[tuple[int, str]],
    card_lines: list[tuple[int, str]],
    path_exists: Callable[[str], bool] | None,
    occurrence: bool = False,
    relabelled: bool = False,
    read_text: Callable[[str], str | None] | None = None,
) -> list[DerivedIssue]:
    issues: list[DerivedIssue] = []

    def issue(code: str, message: str, line: int = label_line) -> None:
        issues.append(DerivedIssue(code, f"{hypothesis_id}: {message}", line))

    records: dict[str, tuple[int, dict[str, str]]] = {}
    for line, text in record_lines:
        prefix = next(p for p in RECORD_PREFIXES if text.strip().startswith(p))
        fields = parse_record_line(text, prefix)
        if fields is None or prefix in records:
            issue(
                "derived-verdict-record-invalid",
                f"{prefix} line must appear once as 'key: value' parts separated by ' · '",
                line,
            )
            continue
        records[prefix] = (line, fields)

    def check_path(value: str, line: int, what: str) -> None:
        if not _RECORD_PATH_RE.fullmatch(value):
            issue(
                "derived-verdict-record-invalid",
                f"{what} must be a governance/reviews/*.md path, not {value!r}",
                line,
            )
        elif path_exists is not None and not path_exists(value):
            issue("derived-verdict-record-missing", f"{what} {value} does not exist", line)

    # E5: pre-registration for every assessed (non-Open) derived matrix, and
    # for every matrix that uses Consistent / Not informative (#236), even
    # when it is Open.
    pre = records.get(PREREGISTRATION_PREFIX)
    graded = certainty in CERTAINTIES
    if graded or relabelled:
        if pre is None:
            issue(
                "derived-verdict-preregistration",
                f"a derived assessment needs a '{PREREGISTRATION_PREFIX} record: … · "
                "date: YYYY-MM-DD · post hoc: none' line"
                + ("" if graded else " (a matrix that uses Consistent or Not "
                   "informative carries it even when Open)"),
            )
        else:
            line, fields = pre
            if set(fields) != {"record", "date", "post hoc"}:
                issue(
                    "derived-verdict-record-invalid",
                    "pre-registration has exactly the keys record, date and post hoc",
                    line,
                )
            else:
                if fields["record"] != "retrospective":
                    check_path(fields["record"], line, "pre-registration record")
                    # Rule 4 of *Occurrence parts* (#236): the record of an
                    # occurrence part is read. A path that is malformed or
                    # missing is reported above and not read.
                    if (
                        occurrence
                        and read_text is not None
                        and _RECORD_PATH_RE.fullmatch(fields["record"])
                        and (path_exists is None or path_exists(fields["record"]))
                    ):
                        record_text = read_text(fields["record"])
                        if record_text is None:
                            issue(
                                "derived-verdict-record-invalid",
                                f"the pre-registration record {fields['record']} "
                                "cannot be read inside the repository",
                                line,
                            )
                        elif record_says_results_seen(record_text):
                            issue(
                                "derived-verdict-preregistration",
                                f"the record {fields['record']} says that its results "
                                "were already seen; an occurrence part then writes "
                                "'record: retrospective' on this line",
                                line,
                            )
                if not _valid_date(fields["date"]):
                    issue("derived-verdict-record-invalid", "date must be YYYY-MM-DD", line)
                if graded and fields["post hoc"] != "none" and "risk of bias" not in downgrades:
                    issue(
                        "derived-verdict-preregistration",
                        "a post hoc change to the pre-registered criteria adds the "
                        "downgrade 'risk of bias'",
                        line,
                    )
                if (
                    graded
                    and occurrence
                    and fields["record"] == "retrospective"
                    and "risk of bias" not in downgrades
                ):
                    issue(
                        "derived-verdict-preregistration",
                        "a retrospective occurrence part names the downgrade "
                        "'risk of bias'",
                        line,
                    )

    # E4: disconfirmation search, required above Provisional support.
    disconfirmation_done = False
    dis = records.get(DISCONFIRMATION_PREFIX)
    if dis is not None:
        line, fields = dis
        if set(fields) != {"record", "queries", "contrary found"}:
            issue(
                "derived-verdict-record-invalid",
                "disconfirmation has exactly the keys record, queries and contrary found",
                line,
            )
        else:
            check_path(fields["record"], line, "disconfirmation record")
            numbers = [fields["queries"], fields["contrary found"]]
            if not all(value.isdigit() for value in numbers):
                issue(
                    "derived-verdict-record-invalid",
                    "queries and contrary found are whole numbers",
                    line,
                )
            elif int(fields["queries"]) < MINIMUM_DISCONFIRMATION_QUERIES:
                issue(
                    "derived-verdict-disconfirmation",
                    f"a disconfirmation search records at least "
                    f"{MINIMUM_DISCONFIRMATION_QUERIES} queries",
                    line,
                )
            else:
                disconfirmation_done = True

    # E2: triangulation.
    families = material_support_families(rows)
    tri = records.get(TRIANGULATION_PREFIX)
    designs: dict[str, str] = {}
    if tri is not None:
        line, fields = tri
        raw = fields.get("designs", "")
        ok = set(fields) == {"designs"}
        for part in raw.split(";") if ok else []:
            family, separator, design = part.partition("=")
            family, design = family.strip(), design.strip()
            if not separator or family in designs or not _DESIGN_RE.fullmatch(design):
                ok = False
                break
            designs[family] = design
        if not ok:
            issue(
                "derived-verdict-record-invalid",
                f"'{TRIANGULATION_PREFIX} designs: <family> = <design>; <family> = "
                "<design>' with lowercase hyphenated design labels",
                line,
            )
            designs = {}
    listed = {family: design for family, design in designs.items() if family in families}
    unknown = sorted(set(designs) - families)
    if unknown:
        issue(
            "derived-verdict-triangulation",
            "triangulation lists families without a Supports row of strength "
            "Moderate or Strong: " + ", ".join(unknown),
            tri[0] if tri else label_line,
        )
    triangulation_met = (
        not occurrence
        and at_least(certainty, "Moderate")
        and len(listed) >= 2
        and len(set(listed.values())) >= 2
        and not material_against(rows)
        and disconfirmation_done
    )
    if occurrence and (flag or tri is not None):
        issue(
            "occurrence-triangulated",
            "an occurrence part never carries triangulated: yes or a "
            f"'{TRIANGULATION_PREFIX}' line",
        )
    elif flag is not None and flag != triangulation_met:
        reasons = []
        if len(families) < 2:
            reasons.append("Supports rows of strength Moderate or Strong from two families")
        if len(set(listed.values())) < 2:
            reasons.append(f"a '{TRIANGULATION_PREFIX}' line with two different designs")
        if material_against(rows):
            reasons.append("no Weakens or Contradicts row of strength Moderate or Strong")
        if not disconfirmation_done:
            reasons.append(f"a valid '{DISCONFIRMATION_PREFIX}' line")
        if not at_least(certainty, "Moderate"):
            reasons.append("certainty at least Moderate")
        expected = "yes" if triangulation_met else "no"
        detail = "; needs " + ", ".join(reasons) if reasons and flag else ""
        issue(
            "derived-verdict-triangulation",
            f"triangulated must be {expected} under E2{detail}",
        )

    computed = derive_verdict(rows, certainty, triangulation_met, occurrence)
    if computed == OPEN and certainty not in (None, "Not assessed") and not material_against(rows):
        issue(
            "derived-verdict-mismatch",
            "a graded Open needs material Weakens or Contradicts rows; any other "
            "Open uses 'direction: Open · certainty: Not assessed'",
        )
    # The other half of the same rule (E1): a material contrary row is graded.
    # Without a Supports row the verdict depends on the certainty, and without
    # this check such a matrix would pass as an ungraded Open; with a Supports
    # row it derives Mixed, which has an assessed form only.
    if not graded and material_against(rows):
        issue(
            "derived-verdict-mismatch",
            "a Weakens or Contradicts row of strength Moderate or Strong needs a "
            "graded assessment (certainty, start, downgrades, triangulated): "
            "without a Supports row it derives Open at certainty Very low and "
            "Weakened / rejected within scope above that; 'certainty: Not "
            "assessed' is for a matrix without such a row",
        )
    if computed in (TRIANGULATED, SUPPORTED) and not disconfirmation_done:
        issue(
            "derived-verdict-disconfirmation",
            f"{computed} needs a valid '{DISCONFIRMATION_PREFIX} record: … · "
            "queries: N · contrary found: M' line (E4)",
        )
        computed = PROVISIONAL

    override = records.get(OVERRIDE_PREFIX)
    if override is not None:
        line, fields = override
        if set(fields) != {"derived", "reason", "decision"}:
            issue(
                "derived-verdict-record-invalid",
                "a verdict override has exactly the keys derived, reason and decision",
                line,
            )
        elif fields["derived"] != computed:
            issue(
                "derived-verdict-override",
                f"the override names derived verdict {fields['derived']!r}; the rows "
                f"derive {computed!r}",
                line,
            )
        elif occurrence and verdict == SUPPORTED and computed != SUPPORTED:
            issue(
                "derived-verdict-override",
                "a verdict override does not give an occurrence part "
                f"{SUPPORTED!r}; it is given only when the rows and the assessment derive it",
                line,
            )
    elif verdict != computed:
        issue(
            "derived-verdict-mismatch",
            f"label verdict {verdict!r} differs from the derived verdict "
            f"{computed!r}; change the label or record a maintainer override",
        )

    # E8: calibrated language in the card.
    if certainty != "High":
        id_re = re.compile(
            r"(?<![A-Za-z0-9-])" + re.escape(hypothesis_id) + r"(?![A-Za-z0-9-])"
        )
        for line, sentence in card_lines:
            if id_re.search(sentence) and _STRONG_VERB_RE.search(sentence):
                word = _STRONG_VERB_RE.search(sentence).group(1)
                issue(
                    "derived-verdict-language",
                    f"'{word}' states an established result; certainty "
                    f"{certainty or 'Not assessed'} calls for calibrated wording "
                    "(E8)",
                    line,
                )
    return issues
