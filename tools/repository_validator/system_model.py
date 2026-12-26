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
- two diagram nodes do not share a label (`system-model-label-duplicate`);
- a citation `<ID> (<part>)<sep><verdict>`, where `<sep>` is `, `, ` is `,
  ` has ` or `: ` and the verdict is written as in the register (capitalised;
  any dash in "Plausible — triangulated"), matches that matrix's current verdict
  (`system-model-verdict-mismatch`), and a part names an existing matrix part
  (`system-model-part-unknown`). An ID without a part is checked only when all
  its matrices have the same verdict. An ID that has no matrix yet is not checked.

Other wordings ("COD-1 (a) and (b), …", "not Open") are not checked. Diagram
lines may use `-->`, `-.->`, `==>`, `---`, `<-->` (and `<==>`, `<-.->`, each
read as two links, one per direction), `--x`, `--o`, `~~~`, edge
labels (`|text|` or `-- text -->`), chains, `&`, node shapes `[ ]`, `[( )]`,
`([ ])`, `(( ))`, `( )`, `{ }`, quoted labels, `subgraph`/`end`, `style`,
`class`, `classDef`, `direction` and `%%` comments; anything else fails as
`system-model-diagram-line`. Labels must not contain `&`, `--`, `==` or `-.`,
and edge text in `-- text -->` must not contain `-`. A label may be given at a
node's first or a later use. Only the first Mermaid block in the section is
read; rows and diagram links are matched by label, ignoring case; only the
table's first and last columns are checked. Other codes:
`system-model-table-missing`, `system-model-diagram-missing` (a link table
with no readable Mermaid block), `system-model-row-link`.

It cannot check that a link is causally right or that a hypothesis supports it;
review checks those.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .evidence_matrix import hypothesis_ids, names_occurrence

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
_SHAPE = (
    r"\(\[(?P<a>[^\]]*)\]\)|\[\((?P<b>[^)]*)\)\]|\(\((?P<c>[^)]*)\)\)|\{(?P<d>[^}]*)\}"
    r"|\[\"(?P<e>[^\"]*)\"\]|\[(?P<f>[^\]]*)\]|\(\"(?P<g>[^\"]*)\"\)|\((?P<h>[^)]*)\)"
)
_NODE_RE = re.compile(r"^\s*(?P<id>[A-Za-z][A-Za-z0-9_]*)\s*(?:" + _SHAPE + r")?\s*$")
_ARROW_RE = re.compile(
    r"\s*(<-->|<==>|<-\.+->|-{2,}>|-\.+->|={2,}>|-{3,}|-\.+-|={3,}|--x|--o|~~~)\s*(?:\|[^|]*\|)?\s*"
)
_TEXT_ARROW_RE = re.compile(r"--\s+[^->|]+?\s+-->|-\.\s+[^.|]+?\s+\.->|==\s+[^=|]+?\s+==>")
_SKIP_LINE_RE = re.compile(r"^(?:flowchart|graph|subgraph|end|direction|style|class|classDef|linkStyle|click)\b")
_MATRIX_RE = re.compile(r"^\*\*Evidence matrix — (.+?) — verdict: (.+?)\*\*\s*$", re.M)
_VERDICT_ALT = "|".join(re.escape(v) for v in VERDICTS)
_CITE_RE = re.compile(
    r"\b([A-Z]{2,5}-\d+)(?: \(([^)]*)\))?(?:, | is | has |: )("
    + _VERDICT_ALT.replace("—", "[-–—]").replace("\\ ", " ")
    + r")\b",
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

    def node(token: str, number: int) -> str | None:
        match = _NODE_RE.match(token)
        if not match:
            issues.append(ModelIssue("system-model-diagram-line", f"node not understood: {token.strip()}", number))
            return None
        label = next((v for k, v in match.groupdict().items() if k != "id" and v is not None), None)
        if label is not None:
            label = " ".join(label.replace("<br/>", " ").split())
            previous = labels.get(match.group("id"))
            if previous is None or previous == match.group("id"):
                labels[match.group("id")] = label
        else:
            labels.setdefault(match.group("id"), match.group("id"))
        return match.group("id")

    for offset, line in enumerate(lines):
        number = first_line + offset
        stripped = line.strip()
        if stripped.startswith("```mermaid"):
            in_block = True
            continue
        if in_block and stripped.startswith("```"):
            break
        if not in_block:
            continue
        stripped = re.sub(r"%%.*$", "", stripped).strip().rstrip(";").strip()
        if not stripped or _SKIP_LINE_RE.match(stripped):
            continue
        stripped = _TEXT_ARROW_RE.sub(" --> ", stripped)
        parts = _ARROW_RE.split(stripped)
        groups, arrows = parts[0::2], parts[1::2]
        chain: list[list[str]] = []
        for group in groups:
            ids = [node(token, number) for token in group.split("&")]
            chain.append([i for i in ids if i])
        for left, right, arrow in zip(chain, chain[1:], arrows):
            for a in left:
                for b in right:
                    edges.append((a, b, number))
                    if arrow.startswith("<"):  # bidirectional: both directions need a row
                        edges.append((b, a, number))

    seen_labels: dict[str, str] = {}
    for node_id, label in labels.items():
        key = _norm(label)
        if key in seen_labels:
            issues.append(ModelIssue("system-model-label-duplicate", f"nodes {seen_labels[key]} and {node_id} share the label {label}"))
        seen_labels.setdefault(key, node_id)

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
    occurrence_ids: set[str] = set()
    for label, verdict in verdicts.items():
        # #236: an occurrence part grades what is observed, not a cause; it is
        # not a verdict of the hypothesis and supports no link.
        if names_occurrence(label):
            occurrence_ids.add(label.split(" ", 1)[0])
            continue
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
        # Every hypothesis ID in the cell counts, with or without a verdict
        # beside it: a bare ID would otherwise pass as support.
        cites_occurrence = names_occurrence(support) or any(
            cited in occurrence_ids and cited not in by_id
            for cited in hypothesis_ids(support)
        )
        if cites_occurrence:
            issues.append(ModelIssue("system-model-occurrence", f"{cells[0]}: an occurrence part does not support a link of the system model; cite a causal part or mark the link inferred", number))
        for cite in _CITE_RE.finditer(support):
            hyp, part = cite.group(1), cite.group(2)
            verdict = next(v for v in VERDICTS if v.replace("—", "-") == re.sub("[–—]", "-", cite.group(3)))
            if hyp not in by_id:
                continue  # no matrix yet: the citation cannot be checked here
            if part is not None:
                label = f"{hyp} ({part})"
                if label in verdicts:
                    if verdicts[label] != verdict:
                        issues.append(ModelIssue("system-model-verdict-mismatch", f"{cells[0]}: {label} is {verdicts[label]}, not {verdict}", number))
                    continue
                issues.append(ModelIssue("system-model-part-unknown", f"{cells[0]}: {hyp} has no matrix part ({part})", number))
                continue
            if len(by_id[hyp]) == 1 and verdict not in by_id[hyp]:
                issues.append(ModelIssue("system-model-verdict-mismatch", f"{cells[0]}: {hyp} is {next(iter(by_id[hyp]))}, not {verdict}", number))

    if header_seen and not labels:
        issues.append(ModelIssue("system-model-diagram-missing", "the system model has a link table but no readable Mermaid diagram"))
    if labels and not header_seen:
        issues.append(ModelIssue("system-model-table-missing", "the system model has a diagram but no link table"))
    for key, number in diagram.items():
        if header_seen and key not in rows:
            issues.append(ModelIssue("system-model-row-missing", f"diagram link {key[0]} → {key[1]} has no table row", number))
    for key, number in rows.items():
        if labels and key not in diagram:
            issues.append(ModelIssue("system-model-edge-missing", f"table link {key[0]} → {key[1]} is not in the diagram", number))
    return tuple(issues)
