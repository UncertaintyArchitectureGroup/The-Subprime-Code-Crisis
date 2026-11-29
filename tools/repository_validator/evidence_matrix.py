"""Checks for evidence matrices in hypothesis cards.

The format is defined in governance/hypothesis-evaluation.md#evidence-matrix.
Every card carries a matrix; cards that existed at adoption receive theirs
through their owning cluster issue, so a card without a matrix is not by
itself an error here. This module checks every matrix that is present, and
rejects a card whose verdict text assigns ``Plausible — triangulated``
without a triangulated matrix. Whether a stronger verdict was assigned or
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
# A paragraph that states a verdict opens with a bold span naming it, such as
# "**Starting #86 verdict, 2026-10-22:**" or "**Verdict: Open.**".
_VERDICT_PARAGRAPH_RE = re.compile(r"^\*\*(?P<lead>[^*]+)\*\*")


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
    triangulated_matrix_lines: list[int] = []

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
            triangulated_matrix_lines.append(label_line)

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
        _triangulated_without_matrix(active_lines, headings, triangulated_matrix_lines)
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


def _triangulated_without_matrix(active_lines, headings, matrix_lines):
    """Reject a card verdict paragraph that names a triangulated verdict when
    the card carries no matrix labelled with that verdict."""
    issues: list[MatrixIssue] = []
    card_bounds: list[tuple[int, int | None, str]] = []
    for index, (line, title) in enumerate(headings):
        end = headings[index + 1][0] if index + 1 < len(headings) else None
        card_bounds.append((line, end, title))

    def card_for(line: int):
        for start, end, title in card_bounds:
            if start < line and (end is None or line < end):
                return start, end, title
        return None

    paragraphs: list[tuple[int, str]] = []
    current: list[str] = []
    start_line = 0
    previous_line = None
    for source_line in active_lines:
        stripped = source_line.text.strip()
        contiguous = previous_line is not None and source_line.line == previous_line + 1
        if not stripped or _HEADING_RE.match(stripped):
            if current:
                paragraphs.append((start_line, " ".join(current)))
            current = []
        else:
            if current and not contiguous:
                paragraphs.append((start_line, " ".join(current)))
                current = []
            if not current:
                start_line = source_line.line
            current.append(stripped)
        previous_line = source_line.line
    if current:
        paragraphs.append((start_line, " ".join(current)))

    for line, paragraph in paragraphs:
        lead = _VERDICT_PARAGRAPH_RE.match(paragraph)
        if not lead or "verdict" not in lead.group("lead").lower():
            continue
        if TRIANGULATED not in visible_text(paragraph):
            continue
        card = card_for(line)
        if card is None or not _CARD_ID_RE.search(card[2]):
            continue
        start, end, _ = card
        if any(start < matrix and (end is None or matrix < end) for matrix in matrix_lines):
            continue
        issues.append(
            MatrixIssue(
                "evidence-matrix-triangulated-missing",
                f"verdict {TRIANGULATED} in this card needs an evidence matrix "
                "with that verdict in the same card",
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
