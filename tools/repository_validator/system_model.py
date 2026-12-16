"""System-model graph check (#181, phase 3; #163 M12).

The register keeps one system model under the heading `### System model`: a
Mermaid flowchart and a link table whose columns are `Link (from → to)`, what
flows, the effect, and `Supporting hypothesis ID and verdict, or inferred`.
This module checks that the diagram and the table describe the same graph and
that every verdict the table cites matches the evidence matrix it names:

- every diagram edge has exactly one table row with the same node labels, and
  every table row has a diagram edge (`system-model-edge-missing`,
  `system-model-row-missing`, `system-model-row-duplicate`);
- every diagram node takes part in at least one edge (`system-model-orphan-node`);
- every support cell either cites a hypothesis ID or contains `inferred`
  (`system-model-support-missing`);
- a cited `<ID> (<part>), <verdict>` or `<ID> (<part>) is <verdict>` names an
  existing matrix and its current verdict (`system-model-unknown-hypothesis`,
  `system-model-verdict-mismatch`). An ID without a part is checked only when
  all of its matrices carry the same verdict.

It cannot check that a link is causally right or that a hypothesis supports it;
review checks those.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

VERDICTS = (
    "Plausible — triangulated",
    "Supported within scope",
    "Provisional support",
    "Mixed / context-dependent",
    "Weakened / rejected within scope",
    "Open",
)
_SECTION_RE = re.compile(r"^### System model\s*$", re.M)
_NEXT_HEADING_RE = re.compile(r"^#{1,3} ", re.M)
_NODE_RE = re.compile(r"\b([A-Za-z][A-Za-z0-9_]*)\s*(?:\[\(([^)\]]+)\)\]|\[\"?([^\]\"]+)\"?\]|\(\"?([^)\"]+)\"?\))")
_EDGE_RE = re.compile(
    r"^\s*([A-Za-z][A-Za-z0-9_]*)(?:\s*(?:\[\([^)\]]*\)\]|\[[^\]]*\]|\([^)]*\)))?\s*"
    r"(-->|-\.->|==>)\s*(?:\|[^|]*\|\s*)?"
    r"([A-Za-z][A-Za-z0-9_]*)(?:\s*(?:\[\([^)\]]*\)\]|\[[^\]]*\]|\([^)]*\)))?\s*$"
)
_MATRIX_RE = re.compile(r"^\*\*Evidence matrix — (.+?) — verdict: (.+?)\*\*\s*$", re.M)
_VERDICT_ALT = "|".join(re.escape(v) for v in VERDICTS)
_CITE_RE = re.compile(
    r"\b([A-Z]{2,5}-\d+)(?: \(([^)]*)\))?(?:, | is )(" + _VERDICT_ALT + r")\b"
)
_ID_RE = re.compile(r"\b(?:[A-Z]{2,5}|H0)-(?:\d+|[A-Z])\b")


@dataclass(frozen=True)
class ModelIssue:
    code: str
    message: str
    line: int | None = None


def _section(text: str) -> tuple[str, int] | None:
    match = _SECTION_RE.search(text)
    if not match:
        return None
    start = match.end()
    following = _NEXT_HEADING_RE.search(text, start)
    end = following.start() if following else len(text)
    return text[start:end], text.count("\n", 0, start) + 1


def matrix_verdicts(text: str) -> dict[str, str]:
    """Matrix label ("COD-1 (activity versus delivery output)") -> verdict."""
    return {label.strip(): verdict.strip() for label, verdict in _MATRIX_RE.findall(text)}


def _norm(label: str) -> str:
    return " ".join(label.split()).lower()


def validate_system_model(text: str) -> tuple[ModelIssue, ...]:
    found = _section(text)
    if found is None:
        return ()
    body, first_line = found
    issues: list[ModelIssue] = []
    lines = body.split("\n")

    # Diagram: the first mermaid block in the section.
    labels: dict[str, str] = {}
    edges: list[tuple[str, str, int]] = []
    in_block = False
    for offset, line in enumerate(lines):
        number = first_line + offset
        stripped = line.strip()
        if stripped.startswith("```mermaid"):
            in_block = True
            continue
        if in_block and stripped.startswith("```"):
            break
        if not in_block or not stripped or stripped.startswith(("flowchart", "graph", "%%")):
            continue
        for node in _NODE_RE.finditer(stripped):
            label = next(group for group in node.groups()[1:] if group)
            labels.setdefault(node.group(1), label.strip())
        edge = _EDGE_RE.match(stripped)
        if edge:
            edges.append((edge.group(1), edge.group(3), number))
        elif _NODE_RE.fullmatch(stripped):
            continue  # a node declared on its own line
        else:
            issues.append(ModelIssue("system-model-diagram-line", f"diagram line not understood: {stripped}", number))

    used = {node for a, b, _ in edges for node in (a, b)}
    for node, label in labels.items():
        if node not in used:
            issues.append(ModelIssue("system-model-orphan-node", f"node {node} ({label}) has no link"))
    diagram = {}
    for a, b, number in edges:
        key = (_norm(labels.get(a, a)), _norm(labels.get(b, b)))
        diagram.setdefault(key, number)

    # Link table.
    verdicts = matrix_verdicts(text)
    by_id: dict[str, set[str]] = {}
    for label, verdict in verdicts.items():
        by_id.setdefault(label.split(" ", 1)[0], set()).add(verdict)
    rows: dict[tuple[str, str], int] = {}
    header_seen = False
    for offset, line in enumerate(lines):
        number = first_line + offset
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and cells[0].startswith("Link (from"):
            header_seen = True
            continue
        if not header_seen or set(cells[0]) <= {"-", " ", ":"}:
            continue
        link = re.split(r"\s*(?:→|->)\s*", cells[0])
        if len(link) != 2:
            issues.append(ModelIssue("system-model-row-link", f"link cell must read 'From → To': {cells[0]}", number))
            continue
        key = (_norm(link[0]), _norm(link[1]))
        if key in rows:
            issues.append(ModelIssue("system-model-row-duplicate", f"link listed twice: {cells[0]}", number))
        rows[key] = number
        support = cells[-1]
        if "inferred" not in support.lower() and not _ID_RE.search(support):
            issues.append(ModelIssue("system-model-support-missing", f"{cells[0]}: name a hypothesis ID and verdict, or mark it inferred", number))
        for cite in _CITE_RE.finditer(support):
            hyp, part, verdict = cite.group(1), cite.group(2), cite.group(3)
            if part is not None:
                label = f"{hyp} ({part})"
                if label in verdicts:
                    if verdicts[label] != verdict:
                        issues.append(ModelIssue("system-model-verdict-mismatch", f"{cells[0]}: {label} is {verdicts[label]}, not {verdict}", number))
                    continue
                if hyp not in by_id:
                    issues.append(ModelIssue("system-model-unknown-hypothesis", f"{cells[0]}: no matrix for {label}", number))
                    continue
                # A parenthesis that is not a matrix part: fall through to the ID check.
            if hyp not in by_id:
                issues.append(ModelIssue("system-model-unknown-hypothesis", f"{cells[0]}: no matrix for {hyp}", number))
            elif len(by_id[hyp]) == 1 and verdict not in by_id[hyp]:
                issues.append(ModelIssue("system-model-verdict-mismatch", f"{cells[0]}: {hyp} is {next(iter(by_id[hyp]))}, not {verdict}", number))

    if labels and not header_seen:
        issues.append(ModelIssue("system-model-table-missing", "the system model has a diagram but no link table"))
    for key, number in diagram.items():
        if header_seen and key not in rows:
            issues.append(ModelIssue("system-model-row-missing", f"diagram link {key[0]} → {key[1]} has no table row", number))
    for key, number in rows.items():
        if labels and key not in diagram:
            issues.append(ModelIssue("system-model-edge-missing", f"table link {key[0]} → {key[1]} is not in the diagram", number))
    return tuple(issues)
