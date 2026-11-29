"""Checks for optional evidence matrices in hypothesis cards.

The format is defined in governance/hypothesis-evaluation.md#evidence-matrix.
A card need not carry a matrix. Every matrix that is present is checked.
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
    r"^\*\*Evidence matrix — (?P<id>[A-Za-z0-9-]+) — verdict: (?P<verdict>.+?)\*\*$"
)
_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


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
    return tuple(issues)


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
    for offset, row in enumerate(table.rows, start=2):
        line = table.start_line + offset
        source, direction, strength, family = (visible_text(cell) for cell in row)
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
        elif direction == "Supports":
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
