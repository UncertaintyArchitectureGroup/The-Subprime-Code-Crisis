"""Checks for evidence matrices in hypothesis cards.

The format is defined in governance/hypothesis-evaluation.md#evidence-matrix.
Every card carries a matrix; cards that existed at adoption receive theirs
through their owning cluster issue, so a card without a matrix is not by
itself an error here. This module checks every matrix that is present, and
rejects a card in which any paragraph, list item or table row names
``Plausible — triangulated`` for a hypothesis ID that has no triangulated
matrix in that card.

A card is a section whose heading names at least one hypothesis ID in one of
the forms the register uses (see ``hypothesis_ids``). Matrix labels and the
triangulated check use the same ID forms and the same card-membership rule.

Each matrix is followed by an assessment line that splits the verdict into a
direction and a certainty with named downgrade reasons, and carries the
triangulated flag (#163, M5). Every matrix also has one row in a summary of
findings table, which must repeat the matrix's verdict and assessment.

Whether a verdict other than ``Open`` was assigned or changed, or a verdict
was changed to ``Open``, in a given change is a base-versus-head question that
the author and independent review check; see the playbook.
"""

from __future__ import annotations

from dataclasses import dataclass
import re

from typing import Callable

from .derived_verdict import (
    OVERRIDE_PREFIX,
    RECORD_PREFIXES,
    Row,
    parse_record_line,
    validate_derived,
)
from .markdown import parse_markdown_tables, scan_markdown_lines, visible_text


HYPOTHESIS_REGISTER = "report/appendices/mechanism-hypotheses.md"
MATRIX_HEADERS = ("Source", "Direction", "Strength", "Independence family")
VERDICTS = (
    "Open",
    "Provisional support",
    "Plausible — triangulated",
    "Supported within scope",
    "Mixed / context-dependent",
    "Weakened / rejected within scope",
)
DIRECTIONS = ("Supports", "Weakens", "Contradicts", "Cannot distinguish")
STRENGTHS = ("Strong", "Moderate", "Weak")
TRIANGULATED = "Plausible — triangulated"
# M5: the direction each canonical verdict carries.
VERDICT_DIRECTION = {
    "Open": "Open",
    "Provisional support": "Supports",
    "Plausible — triangulated": "Supports",
    "Supported within scope": "Supports",
    "Mixed / context-dependent": "Mixed",
    "Weakened / rejected within scope": "Against",
}
ASSESSMENT_DIRECTIONS = ("Supports", "Mixed", "Against", "Open")
# Certainty levels, highest first.
CERTAINTIES = ("High", "Moderate", "Low", "Very low")
NOT_ASSESSED = "Not assessed"
DOWNGRADE_REASONS = (
    "risk of bias",
    "inconsistency",
    "indirectness",
    "imprecision",
    "publication bias",
)
ASSESSMENT_PREFIX = "**Assessment —**"
SUMMARY_HEADERS = (
    "Hypothesis",
    "Outcome",
    "Verdict",
    "Direction",
    "Certainty",
    "Downgrades",
    "Triangulated",
    "Supporting families",
    "Test type",
    "What would change it",
)
_SUMMARY_ID_RE = re.compile(r"^(?P<id>[A-Za-z0-9-]+)(?: \((?P<part>[^()]+)\))?$")
FAMILY_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LABEL_RE = re.compile(
    r"^\*\*Evidence matrix — (?P<id>[A-Za-z0-9-]+)"
    r"(?: \((?P<part>[^()]+)\))? — verdict: (?P<verdict>.+?)\*\*$"
)
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
# The hypothesis ID forms of the register:
#   H0 and H1 to H5         the thesis and the earlier tests;
#   H0-A to H0-R            the parts of H0;
#   COD-1, INTG-2, ALT-6    node, cross-cutting and competing-explanation cards
#                           (a prefix of two or more capitals, a hyphen, digits);
#   ALT-6a, ALT-6b          a lower-case suffix names a sub-hypothesis that
#                           belongs to the card of its base ID (ALT-6).
# Evidence entries (E-NBER, E-METR-Horizon), Source IDs (P-2026-01),
# comparisons (C1) and questions (Q1) are not hypothesis IDs.
_HYPOTHESIS_ID_RE = re.compile(
    r"(?<![A-Za-z0-9-])(?:H\d+(?:-[A-Z])?|[A-Z]{2,}-\d+[a-z]?)(?![A-Za-z0-9-])"
)
# An en-dash range of IDs with one prefix, such as "H1–H5".
_ID_RANGE_RE = re.compile(
    r"(?<![A-Za-z0-9-])(?P<prefix>H|[A-Z]{2,}-)(?P<first>\d+)\u2013"
    r"(?P=prefix)(?P<last>\d+)(?![A-Za-z0-9-])"
)
# Any spelling of the triangulated verdict with an em dash, en dash or hyphen,
# with or without spaces, in any letter case.
_TRIANGULATED_RE = re.compile(r"plausible\s*[\u2014\u2013-]\s*triangulated", re.IGNORECASE)
# A list item starts a new text unit: "- ", "* ", "+ " or "1. ".
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
# Sentence boundary used to find the hypothesis ID that a mention refers to.
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.;:!?])\s+")


@dataclass(frozen=True)
class Assessment:
    direction: str
    certainty: str
    start: str | None
    downgrades: tuple[str, ...]
    triangulated: bool | None
    derived: bool = False
    line: int = 0


@dataclass(frozen=True)
class MatrixIssue:
    code: str
    message: str
    line: int


def validate_evidence_matrices(
    text: str,
    source_ids: set[str] | None,
    path_exists: Callable[[str], bool] | None = None,
) -> tuple[MatrixIssue, ...]:
    """Validate every evidence matrix in ``text``.

    ``source_ids`` is the set of registered Source IDs; ``None`` skips the
    registry check (used when the registry itself cannot be parsed).
    """
    lines = scan_markdown_lines(text)
    labels: dict[int, re.Match[str]] = {}
    headings: list[tuple[int, str]] = []
    for source_line in lines:
        if not source_line.active:
            continue
        stripped = source_line.text.strip()
        heading = _HEADING_RE.match(stripped)
        if heading:
            headings.append((source_line.line, visible_text(heading.group(1))))
            continue
        match = LABEL_RE.match(stripped)
        if match:
            labels[source_line.line] = match
        elif stripped.startswith("**Evidence matrix"):
            labels[source_line.line] = None  # type: ignore[assignment]

    active_lines = [source_line for source_line in lines if source_line.active]
    issues: list[MatrixIssue] = []
    used_labels: set[int] = set()
    # hypothesis ID -> [(part or None, label line)]
    seen_matrices: dict[str, list[tuple[str | None, int]]] = {}
    # (label line, IDs it counts for) of every matrix labelled triangulated
    triangulated_matrices: list[tuple[int, set[str]]] = []
    # (ID, part) -> (verdict, assessment or None, supporting families, label line)
    matrix_summaries: dict[
        tuple[str, str | None], tuple[str, Assessment | None, int, int]
    ] = {}
    summary_tables = []

    for table in parse_markdown_tables(text):
        if table.headers == SUMMARY_HEADERS:
            summary_tables.append(table)
            continue
        if table.headers != MATRIX_HEADERS:
            continue
        previous = [line for line in active_lines if line.line < table.start_line]
        label_line = previous[-1].line if previous else None
        if label_line is None or label_line not in labels:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-label-missing",
                    "evidence matrix must follow a label line "
                    "'**Evidence matrix — <ID> — verdict: <verdict>**'",
                    table.start_line,
                )
            )
            continue
        used_labels.add(label_line)
        label = labels[label_line]
        if label is None:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-label-invalid",
                    "evidence matrix label must be "
                    "'**Evidence matrix — <ID> — verdict: <verdict>**'",
                    label_line,
                )
            )
            continue
        matrix_issues, families = _validate_matrix(
            table, label, label_line, headings, source_ids
        )
        issues.extend(matrix_issues)
        assessment, assessment_issues = _validate_assessment(
            table, active_lines, label, label_line, families
        )
        issues.extend(assessment_issues)
        if assessment is not None and assessment.derived:
            issues.extend(
                _derived_issues(
                    table, label, label_line, assessment, active_lines, headings,
                    set(labels), path_exists,
                )
            )
        part = label.group("part")
        matrix_summaries.setdefault(
            (label.group("id"), part.strip() if part else None),
            (label.group("verdict").strip(), assessment, families, label_line),
        )
        seen_matrices.setdefault(label.group("id"), []).append(
            (part.strip() if part else None, label_line)
        )
        if label.group("verdict").strip() == TRIANGULATED:
            matrix_ids = {label.group("id")}
            if part and _HYPOTHESIS_ID_RE.fullmatch(part.strip()) and (
                _base_id(part.strip()) == label.group("id")
            ):
                matrix_ids.add(part.strip())
            triangulated_matrices.append((label_line, matrix_ids))

    for line, label in sorted(labels.items()):
        if line not in used_labels:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-table-missing",
                    "evidence matrix label is not followed by a table with columns "
                    + " | ".join(MATRIX_HEADERS),
                    line,
                )
            )
    issues.extend(_duplicate_matrix_issues(seen_matrices))
    issues.extend(_summary_issues(summary_tables, matrix_summaries))
    issues.extend(
        _triangulated_without_matrix(
            active_lines, headings, triangulated_matrices, set(labels)
        )
    )
    return tuple(issues)


def _duplicate_matrix_issues(
    seen: dict[str, list[tuple[str | None, int]]],
) -> list[MatrixIssue]:
    issues: list[MatrixIssue] = []
    for hypothesis_id, entries in seen.items():
        parts = [part for part, _ in entries]
        has_unscoped = None in parts
        seen_parts: set[str | None] = set()
        for part, line in entries:
            if part in seen_parts:
                issues.append(
                    MatrixIssue(
                        "evidence-matrix-duplicate",
                        f"{hypothesis_id} already has an evidence matrix"
                        + (f" for part ({part})" if part else "")
                        + "; give each hypothesis ID one matrix, or one per "
                        "distinct part of a split verdict",
                        line,
                    )
                )
            elif has_unscoped and len(entries) > 1 and part is not None:
                issues.append(
                    MatrixIssue(
                        "evidence-matrix-duplicate",
                        f"{hypothesis_id} has a matrix without a part and a matrix "
                        f"for part ({part}); a split verdict labels every part",
                        line,
                    )
                )
            seen_parts.add(part)
    return issues


def hypothesis_ids(text: str) -> list[str]:
    """Return the hypothesis IDs named in ``text``, in order and without repeats.

    An en-dash range such as ``H1–H5`` names every ID in it.
    """
    found: list[tuple[int, int, str]] = []
    for match in _ID_RANGE_RE.finditer(text):
        first, last = int(match.group("first")), int(match.group("last"))
        if first < last <= first + 50:
            for offset, number in enumerate(range(first, last + 1)):
                found.append((match.start(), offset, f"{match.group('prefix')}{number}"))
    for match in _HYPOTHESIS_ID_RE.finditer(text):
        found.append((match.start(), 0, match.group()))
    ids: list[str] = []
    for _, _, hypothesis_id in sorted(found):
        if hypothesis_id not in ids:
            ids.append(hypothesis_id)
    return ids


def _base_id(hypothesis_id: str) -> str:
    """``ALT-6a`` -> ``ALT-6``; any other ID is its own base."""
    if hypothesis_id[-1:].islower():
        return hypothesis_id[:-1]
    return hypothesis_id


def belongs_to_card(hypothesis_id: str, card_ids: list[str]) -> bool:
    """Whether ``hypothesis_id`` is one of the card's IDs or a lower-case-suffix
    sub-hypothesis of one (``ALT-6a`` in the ``ALT-6`` card)."""
    return hypothesis_id in card_ids or _base_id(hypothesis_id) in card_ids


def _text_units(active_lines, label_lines: set[int]) -> list[tuple[int, str]]:
    """Split active lines into paragraphs, list items and table rows.

    Headings, blank lines and matrix label lines end a unit. A list item or a
    table row starts a new unit; indented lines after a list item continue it.
    """
    units: list[tuple[int, str]] = []
    current: list[str] = []
    start_line = 0
    previous_line = None

    def flush() -> None:
        if current:
            units.append((start_line, " ".join(current)))
        current.clear()

    for source_line in active_lines:
        stripped = source_line.text.strip()
        contiguous = previous_line is not None and source_line.line == previous_line + 1
        previous_line = source_line.line
        if (
            not stripped
            or _HEADING_RE.match(stripped)
            or source_line.line in label_lines
        ):
            flush()
            continue
        if not contiguous or _LIST_ITEM_RE.match(stripped) or stripped.startswith("|"):
            flush()
        if not current:
            start_line = source_line.line
        current.append(stripped)
        if stripped.startswith("|"):
            flush()
    flush()
    return units


def _mentioned_ids(unit: str, card_ids: list[str]) -> list[str]:
    """Return the card's hypothesis IDs that a triangulated mention refers to.

    For every sentence in the unit that carries a mention: the card's IDs (or
    their lower-case-suffix sub-hypotheses) named in that sentence; if it
    names none, those named anywhere in the unit; if the unit names none,
    every ID in the card heading. The IDs from all such sentences are
    combined.
    """
    plain = visible_text(unit)

    def named_in(text: str) -> list[str]:
        return [i for i in hypothesis_ids(text) if belongs_to_card(i, card_ids)]

    fallback = named_in(plain) or list(card_ids)
    result: list[str] = []
    for sentence in _SENTENCE_SPLIT_RE.split(plain):
        if not _TRIANGULATED_RE.search(sentence):
            continue
        for hypothesis_id in named_in(sentence) or fallback:
            if hypothesis_id not in result:
                result.append(hypothesis_id)
    return result or fallback


def _triangulated_without_matrix(active_lines, headings, matrices, label_lines):
    """Reject a triangulated mention in a card for a hypothesis ID that has no
    matrix labelled with that verdict in the same card.

    A card is a section whose heading names at least one hypothesis ID (see
    ``hypothesis_ids``); it ends at the next heading of any level. Any
    paragraph, list item or table row counts, including a negated mention
    ("no Plausible — triangulated verdict"): the check fails closed. Text
    outside a card is not checked. A triangulated matrix counts for its label
    ID and, when its part is a sub-hypothesis ID such as ``ALT-6 (ALT-6a)``,
    for that ID too.
    """
    issues: list[MatrixIssue] = []
    card_bounds: list[tuple[int, int | None, list[str]]] = []
    for index, (line, title) in enumerate(headings):
        end = headings[index + 1][0] if index + 1 < len(headings) else None
        card_bounds.append((line, end, hypothesis_ids(title)))

    def card_for(line: int):
        for start, end, ids in card_bounds:
            if start < line and (end is None or line < end):
                return start, end, ids
        return None

    for line, unit in _text_units(active_lines, label_lines):
        if not _TRIANGULATED_RE.search(visible_text(unit)):
            continue
        card = card_for(line)
        if card is None or not card[2]:
            continue
        start, end, card_ids = card
        covered = {
            hypothesis_id
            for matrix_line, matrix_ids in matrices
            if start < matrix_line and (end is None or matrix_line < end)
            for hypothesis_id in matrix_ids
        }
        for hypothesis_id in _mentioned_ids(unit, card_ids):
            if hypothesis_id in covered:
                continue
            issues.append(
                MatrixIssue(
                    "evidence-matrix-triangulated-missing",
                    f"{hypothesis_id}: text in this card names {TRIANGULATED}; "
                    "it needs an evidence matrix for that ID with that verdict "
                    "in the same card",
                    line,
                )
            )
    return issues


def _validate_matrix(table, label, label_line, headings, source_ids):
    issues: list[MatrixIssue] = []
    hypothesis_id = label.group("id")
    verdict = label.group("verdict").strip()

    card = [title for line, title in headings if line < label_line]
    if not _HYPOTHESIS_ID_RE.fullmatch(hypothesis_id):
        issues.append(
            MatrixIssue(
                "evidence-matrix-card-mismatch",
                f"{hypothesis_id} is not a hypothesis ID (forms: H0, H1, H0-A, "
                "COD-1, ALT-6a)",
                label_line,
            )
        )
    elif not card or not belongs_to_card(hypothesis_id, hypothesis_ids(card[-1])):
        issues.append(
            MatrixIssue(
                "evidence-matrix-card-mismatch",
                f"hypothesis ID {hypothesis_id} does not appear in the enclosing "
                "card heading",
                label_line,
            )
        )
    if verdict not in VERDICTS:
        issues.append(
            MatrixIssue(
                "evidence-matrix-verdict-invalid",
                f"unsupported verdict {verdict!r}; allowed: " + ", ".join(VERDICTS),
                label_line,
            )
        )
    if not table.rows:
        issues.append(
            MatrixIssue(
                "evidence-matrix-empty",
                "evidence matrix must contain at least one row",
                table.start_line,
            )
        )

    supporting_families: set[str] = set()
    seen_sources: set[str] = set()
    for offset, row in enumerate(table.rows, start=2):
        line = table.start_line + offset
        source, direction, strength, family = (visible_text(cell) for cell in row)
        repeated = source in seen_sources
        if repeated:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-source-repeated",
                    f"Source ID {source!r} appears more than once in this matrix; "
                    "write one row per source",
                    line,
                )
            )
        seen_sources.add(source)
        if source_ids is not None and source not in source_ids:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-source-unknown",
                    f"Source ID {source!r} is not registered in evidence/SOURCES.md",
                    line,
                )
            )
        if direction not in DIRECTIONS:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-direction-invalid",
                    f"unsupported direction {direction!r}; allowed: "
                    + ", ".join(DIRECTIONS),
                    line,
                )
            )
        if strength not in STRENGTHS:
            issues.append(
                MatrixIssue(
                    "evidence-matrix-strength-invalid",
                    f"unsupported strength {strength!r}; allowed: "
                    + ", ".join(STRENGTHS),
                    line,
                )
            )
        if not FAMILY_RE.fullmatch(family):
            issues.append(
                MatrixIssue(
                    "evidence-matrix-family-invalid",
                    f"independence family {family!r} must be a lowercase "
                    "hyphenated label",
                    line,
                )
            )
        elif direction == "Supports" and not repeated:
            supporting_families.add(family)

    if verdict == TRIANGULATED and len(supporting_families) < 2:
        issues.append(
            MatrixIssue(
                "evidence-matrix-triangulation",
                f"{hypothesis_id} verdict {TRIANGULATED} needs Supports rows from at "
                "least two distinct independence families",
                label_line,
            )
        )
    return issues, len(supporting_families)


def parse_assessment(line: str) -> dict[str, str] | None:
    """Parse ``**Assessment —** key: value · key: value`` into a dict.

    Returns ``None`` when the line does not start with the prefix or a part is
    not ``key: value``; a repeated key also returns ``None``.
    """
    stripped = line.strip()
    if not stripped.startswith(ASSESSMENT_PREFIX):
        return None
    fields: dict[str, str] = {}
    for part in stripped[len(ASSESSMENT_PREFIX):].split(" · "):
        key, separator, value = part.partition(":")
        key, value = key.strip(), value.strip()
        if not separator or not key or not value or key in fields:
            return None
        fields[key] = value
    return fields


def _validate_assessment(table, active_lines, label, label_line, families):
    """Check the assessment line that follows a matrix table (#163, M5).

    For a derived matrix (#181) with a verdict override, the assessment grades
    the derived verdict that the override names, so the verdict-dependent
    checks use that verdict; the label carries the maintainer's verdict.
    """
    issues: list[MatrixIssue] = []
    hypothesis_id = label.group("id")
    verdict = label.group("verdict").strip()
    table_end = table.start_line + 1 + len(table.rows)
    following = [
        line
        for line in active_lines
        if line.line > table_end and line.text.strip()
    ]
    line_no = following[0].line if following else table_end

    def issue(code: str, message: str) -> None:
        issues.append(MatrixIssue(code, f"{hypothesis_id}: {message}", line_no))

    if not following or not following[0].text.strip().startswith(ASSESSMENT_PREFIX):
        issue(
            "evidence-matrix-assessment-missing",
            "the matrix table must be followed by an assessment line "
            f"'{ASSESSMENT_PREFIX} direction: … · certainty: …'",
        )
        return None, issues
    fields = parse_assessment(following[0].text)
    if fields is None:
        issue(
            "evidence-matrix-assessment-invalid",
            "assessment line must be 'key: value' parts separated by ' · ', "
            "each key once",
        )
        return None, issues

    derived = False
    if "derived" in fields:
        if fields.pop("derived") != "yes":
            issue("evidence-matrix-assessment-invalid", "derived must be 'yes' when present")
            return None, issues
        derived = True
        overridden = _override_verdict(following[1:])
        if overridden is not None:
            verdict = overridden

    expected_direction = VERDICT_DIRECTION.get(verdict)
    direction = fields.get("direction", "")
    certainty = fields.get("certainty", "")
    if direction not in ASSESSMENT_DIRECTIONS:
        issue(
            "evidence-matrix-assessment-invalid",
            f"direction {direction!r} must be one of "
            + ", ".join(ASSESSMENT_DIRECTIONS),
        )
        return None, issues
    if expected_direction is not None and direction != expected_direction:
        issue(
            "evidence-matrix-assessment-direction",
            f"verdict {verdict!r} carries direction {expected_direction!r}, "
            f"not {direction!r}",
        )

    required = {"direction", "certainty", "start", "downgrades", "triangulated"}
    # A derived Open verdict may be graded: material contrary rows at certainty
    # Very low derive Open (E1) and keep their start and downgrades.
    graded_open = (
        derived
        and direction == "Open"
        and set(fields) == required
        and certainty == "Very low"
    )
    if direction == "Open" and not graded_open:
        allowed = {"direction", "certainty"}
        if certainty != NOT_ASSESSED or set(fields) != allowed:
            issue(
                "evidence-matrix-assessment-invalid",
                "an Open assessment is exactly "
                f"'{ASSESSMENT_PREFIX} direction: Open · certainty: {NOT_ASSESSED}'",
            )
            return None, issues
        return Assessment(direction, certainty, None, (), None, derived, line_no), issues

    if set(fields) != required:
        issue(
            "evidence-matrix-assessment-invalid",
            "an assessment other than Open has exactly the keys "
            "direction, certainty, start, downgrades and triangulated",
        )
        return None, issues
    start = fields["start"]
    bad = [
        name
        for name, value in (("certainty", certainty), ("start", start))
        if value not in CERTAINTIES
    ]
    if bad:
        issue(
            "evidence-matrix-assessment-invalid",
            " and ".join(bad) + " must be one of " + ", ".join(CERTAINTIES),
        )
        return None, issues
    raw_downgrades = fields["downgrades"]
    downgrades: tuple[str, ...] = ()
    if raw_downgrades != "none":
        downgrades = tuple(item.strip() for item in raw_downgrades.split(","))
        unknown = [item for item in downgrades if item not in DOWNGRADE_REASONS]
        if unknown or len(set(downgrades)) != len(downgrades):
            issue(
                "evidence-matrix-assessment-invalid",
                "downgrades must be 'none' or distinct reasons from: "
                + ", ".join(DOWNGRADE_REASONS),
            )
            return None, issues
    flag = fields["triangulated"]
    if flag not in ("yes", "no"):
        issue("evidence-matrix-assessment-invalid", "triangulated must be 'yes' or 'no'")
        return None, issues
    triangulated = flag == "yes"

    lowered = CERTAINTIES.index(certainty) - CERTAINTIES.index(start)
    available = len(CERTAINTIES) - 1 - CERTAINTIES.index(start)
    if lowered < 0:
        issue(
            "evidence-matrix-assessment-certainty",
            f"certainty {certainty} is above its start {start}; this repository "
            "does not upgrade certainty",
        )
    elif not downgrades and lowered:
        issue(
            "evidence-matrix-assessment-certainty",
            f"certainty {certainty} is below its start {start}; name at least "
            "one downgrade reason",
        )
    elif downgrades and not min(len(downgrades), available) <= lowered <= 2 * len(downgrades):
        # Each reason lowers one or two levels; certainty stops at Very low, and
        # reasons beyond the floor stay listed.
        issue(
            "evidence-matrix-assessment-certainty",
            f"{len(downgrades)} downgrade reason(s) lower certainty by "
            f"{min(len(downgrades), available)} to {2 * len(downgrades)} levels "
            f"(certainty stops at Very low); {start} to {certainty} is {lowered}",
        )
    if verdict == "Supported within scope" and certainty not in ("High", "Moderate"):
        issue(
            "evidence-matrix-assessment-certainty",
            "Supported within scope needs certainty High or Moderate",
        )
    if verdict == TRIANGULATED and not triangulated:
        issue(
            "evidence-matrix-assessment-triangulated",
            f"verdict {TRIANGULATED} needs triangulated: yes",
        )
    if triangulated and verdict not in (TRIANGULATED, "Supported within scope"):
        issue(
            "evidence-matrix-assessment-triangulated",
            f"triangulated: yes is only for {TRIANGULATED} or Supported within scope",
        )
    if triangulated and (direction != "Supports" or families < 2):
        issue(
            "evidence-matrix-assessment-triangulated",
            "triangulated: yes needs direction Supports and Supports rows from "
            "at least two distinct independence families",
        )
    return (
        Assessment(direction, certainty, start, downgrades, triangulated, derived, line_no),
        issues,
    )


def _override_verdict(lines) -> str | None:
    """Return the derived verdict named by a record-line override, if any."""
    for source_line in lines:
        stripped = source_line.text.strip()
        if not stripped.startswith(RECORD_PREFIXES):
            break
        if stripped.startswith(OVERRIDE_PREFIX):
            fields = parse_record_line(stripped, OVERRIDE_PREFIX)
            if fields and fields.get("derived") in VERDICT_DIRECTION:
                return fields["derived"]
    return None


def _summary_issues(tables, matrices) -> list[MatrixIssue]:
    """Check summary of findings rows against the matrices (#163, M5).

    Every matrix needs exactly one row; every row names an existing matrix and
    repeats its verdict, direction, certainty, downgrades, triangulated flag
    and number of supporting families.
    """
    issues: list[MatrixIssue] = []
    seen: dict[tuple[str, str | None], int] = {}
    for table in tables:
        for offset, row in enumerate(table.rows, start=2):
            line = table.start_line + offset
            cells = dict(zip(SUMMARY_HEADERS, (visible_text(cell) for cell in row)))
            match = _SUMMARY_ID_RE.match(cells["Hypothesis"])
            key = (
                (match.group("id"), match.group("part").strip() if match.group("part") else None)
                if match
                else None
            )
            if key is None or key not in matrices:
                issues.append(
                    MatrixIssue(
                        "evidence-matrix-summary-unknown",
                        f"summary row {cells['Hypothesis']!r} names no evidence "
                        "matrix; write '<ID>' or '<ID> (<part>)' as in the label",
                        line,
                    )
                )
                continue
            if key in seen:
                issues.append(
                    MatrixIssue(
                        "evidence-matrix-summary-duplicate",
                        f"summary row {cells['Hypothesis']!r} repeats line {seen[key]}",
                        line,
                    )
                )
                continue
            seen[key] = line
            verdict, assessment, families, _ = matrices[key]
            if assessment is None:
                continue
            if assessment.start is None:
                expected = {
                    "Verdict": verdict,
                    "Direction": "Open",
                    "Certainty": NOT_ASSESSED,
                    "Downgrades": "—",
                    "Triangulated": "—",
                }
            else:
                expected = {
                    "Verdict": verdict,
                    "Direction": assessment.direction,
                    "Certainty": assessment.certainty,
                    "Downgrades": ", ".join(assessment.downgrades) or "none",
                    "Triangulated": "yes" if assessment.triangulated else "no",
                }
            expected["Supporting families"] = str(families)
            for column, value in expected.items():
                if cells[column] != value:
                    issues.append(
                        MatrixIssue(
                            "evidence-matrix-summary-mismatch",
                            f"summary row {cells['Hypothesis']!r}: {column} is "
                            f"{cells[column]!r}; the matrix gives {value!r}",
                            line,
                        )
                    )
    for key, (_, _, _, label_line) in sorted(matrices.items(), key=lambda kv: kv[1][3]):
        if key not in seen:
            name = key[0] + (f" ({key[1]})" if key[1] else "")
            issues.append(
                MatrixIssue(
                    "evidence-matrix-summary-missing",
                    f"{name} has an evidence matrix but no row in a summary of "
                    "findings table",
                    label_line,
                )
            )
    return issues


def _derived_issues(
    table, label, label_line, assessment, active_lines, headings, label_lines, path_exists
) -> list[MatrixIssue]:
    """Run the derived-verdict checks (#181) for a matrix marked ``derived: yes``."""
    rows = [
        Row(*(visible_text(cell) for cell in row))
        for row in table.rows
        if len(row) == len(MATRIX_HEADERS)
    ]
    after = [line for line in active_lines if line.line > assessment.line]
    record_lines: list[tuple[int, str]] = []
    for source_line in after:
        stripped = source_line.text.strip()
        if not stripped:
            continue
        if not stripped.startswith(RECORD_PREFIXES):
            break
        record_lines.append((source_line.line, stripped))

    card_start = max((line for line, _ in headings if line < label_line), default=0)
    card_end = min((line for line, _ in headings if line > label_line), default=10**9)
    skipped = set(label_lines) | {assessment.line} | {line for line, _ in record_lines}
    card_lines: list[tuple[int, str]] = []
    for source_line in active_lines:
        stripped = source_line.text.strip()
        if not (card_start < source_line.line < card_end) or not stripped:
            continue
        if source_line.line in skipped or stripped.startswith(("|", ASSESSMENT_PREFIX)):
            continue
        if stripped.startswith(RECORD_PREFIXES):
            continue
        for sentence in _SENTENCE_SPLIT_RE.split(stripped):
            card_lines.append((source_line.line, sentence))

    return [
        MatrixIssue(item.code, item.message, item.line)
        for item in validate_derived(
            hypothesis_id=label.group("id"),
            verdict=label.group("verdict").strip(),
            rows=rows,
            certainty=assessment.certainty,
            downgrades=assessment.downgrades,
            flag=assessment.triangulated,
            label_line=label_line,
            record_lines=record_lines,
            card_lines=card_lines,
            path_exists=path_exists,
        )
    ]
