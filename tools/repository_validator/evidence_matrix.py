"""Checks for evidence matrices in hypothesis cards.

The format is defined in governance/hypothesis-evaluation.md#evidence-matrix.
Every card carries a matrix; cards that existed at adoption receive theirs
through their owning cluster issue, so a card without a matrix is not by
itself an error here. This module checks every matrix that is present, and
rejects a card in which any paragraph, list item or table row names
``Plausible — triangulated`` for a hypothesis ID that has no triangulated
matrix in that card. Whether a stronger verdict was assigned or
changed in a given change is a base-versus-head question that independent
review checks; see the playbook.
"""

from __future__ import annotations

from dataclasses import dataclass
import re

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
FAMILY_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LABEL_RE = re.compile(
    r"^\*\*Evidence matrix — (?P<id>[A-Za-z0-9-]+)"
    r"(?: \((?P<part>[^()]+)\))? — verdict: (?P<verdict>.+?)\*\*$"
)
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
# A hypothesis ID token in a card heading, such as H0-B, COD-1 or ALT-6.
_CARD_ID_RE = re.compile(r"(?<![A-Za-z0-9-])[A-Z][A-Z0-9]*-[A-Z0-9]+(?![A-Za-z0-9-])")
# Any spelling of the triangulated verdict with an em dash, en dash or hyphen,
# with or without spaces, in any letter case.
_TRIANGULATED_RE = re.compile(r"plausible\s*[\u2014\u2013-]\s*triangulated", re.IGNORECASE)
# A list item starts a new text unit: "- ", "* ", "+ " or "1. ".
_LIST_ITEM_RE = re.compile(r"^(?:[-*+]|\d+[.)])\s+")
# Sentence boundary used to find the hypothesis ID that a mention refers to.
_SENTENCE_SPLIT_RE = re.compile(r"(?<=[.;:!?])\s+")


@dataclass(frozen=True)
class MatrixIssue:
    code: str
    message: str
    line: int


def validate_evidence_matrices(
    text: str,
    source_ids: set[str] | None,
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
    # (label line, hypothesis ID) of every matrix labelled triangulated
    triangulated_matrices: list[tuple[int, str]] = []

    for table in parse_markdown_tables(text):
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
        issues.extend(_validate_matrix(table, label, label_line, headings, source_ids))
        part = label.group("part")
        seen_matrices.setdefault(label.group("id"), []).append(
            (part.strip() if part else None, label_line)
        )
        if label.group("verdict").strip() == TRIANGULATED:
            triangulated_matrices.append((label_line, label.group("id")))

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


def _id_pattern(hypothesis_id: str) -> re.Pattern[str]:
    return re.compile(rf"(?<![A-Za-z0-9-]){re.escape(hypothesis_id)}(?![A-Za-z0-9-])")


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

    The IDs named in the sentence that carries the mention; if it names none,
    the IDs named anywhere in the unit; if the unit names none, every ID in
    the card heading.
    """
    plain = visible_text(unit)
    for sentence in _SENTENCE_SPLIT_RE.split(plain):
        if not _TRIANGULATED_RE.search(sentence):
            continue
        named = [i for i in card_ids if _id_pattern(i).search(sentence)]
        if named:
            return named
    named = [i for i in card_ids if _id_pattern(i).search(plain)]
    return named or list(card_ids)


def _triangulated_without_matrix(active_lines, headings, matrices, label_lines):
    """Reject a triangulated mention in a card for a hypothesis ID that has no
    matrix labelled with that verdict in the same card.

    A card is a section whose heading names at least one hypothesis ID. Any
    paragraph, list item or table row counts, including a negated mention
    ("no Plausible — triangulated verdict"): the check fails closed. Text
    outside a card is not checked.
    """
    issues: list[MatrixIssue] = []
    card_bounds: list[tuple[int, int | None, list[str]]] = []
    for index, (line, title) in enumerate(headings):
        end = headings[index + 1][0] if index + 1 < len(headings) else None
        card_bounds.append((line, end, _CARD_ID_RE.findall(title)))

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
            for matrix_line, hypothesis_id in matrices
            if start < matrix_line and (end is None or matrix_line < end)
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
    if not card or not re.search(
        rf"(?<![A-Za-z0-9-]){re.escape(hypothesis_id)}(?![A-Za-z0-9-])", card[-1]
    ):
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
    return issues
