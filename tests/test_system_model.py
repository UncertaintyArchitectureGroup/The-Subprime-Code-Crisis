"""System-model graph check (#181)."""

from __future__ import annotations

import unittest
from pathlib import Path

from tools.repository_validator.system_model import validate_system_model

ROOT = Path(__file__).resolve().parents[1]

MODEL = """### System model

```mermaid
flowchart LR
    COD[Code] -->|changes| RQ[(Review queue)]
    RQ --> REV[Review]
    REV -.->|rework| COD
```

| Link (from → to) | What flows or waits | Effect | Supporting hypothesis ID and verdict, or inferred |
| --- | --- | --- | --- |
| Code → Review queue | PRs | More PRs | COD-1 (activity), Provisional support |
| Review queue → Review | Waiting | Longer waits | REV-1 (process) is Open |
| Review → Code | Rework | Not measured | inferred |

### Next section

**Evidence matrix — COD-1 (activity) — verdict: Provisional support**

**Evidence matrix — REV-1 (process) — verdict: Open**
"""


def codes(text: str) -> list[str]:
    return sorted(issue.code for issue in validate_system_model(text))


class SystemModelTest(unittest.TestCase):
    def test_consistent_model_passes(self) -> None:
        self.assertEqual(codes(MODEL), [])

    def test_occurrence_part_supports_no_link(self) -> None:
        part = "occurrence: pull requests per available reviewer; one firm"
        text = MODEL.replace(
            "COD-1 (activity), Provisional support", f"COD-1 ({part}), Provisional support"
        ) + f"\n**Evidence matrix — COD-1 ({part}) — verdict: Provisional support**\n"
        self.assertIn("system-model-occurrence", codes(text))

    def test_occurrence_verdict_is_not_the_hypothesis_verdict(self) -> None:
        part = "occurrence: pull requests per available reviewer; one firm"
        text = (
            MODEL.replace("COD-1 (activity), Provisional support", "COD-1, Provisional support")
            .replace("verdict: Provisional support**", "verdict: Open**")
            + f"\n**Evidence matrix — COD-1 ({part}) — verdict: Provisional support**\n"
        )
        self.assertIn("system-model-verdict-mismatch", codes(text))

    def test_occurrence_citation_in_any_spelling_supports_no_link(self) -> None:
        part = "occurrence: pull requests per available reviewer; one firm"
        matrix = f"\n**Evidence matrix — COD-1 ({part}) — verdict: Provisional support**\n"
        for cell in (
            "COD-1 occurrence part, Provisional support",
            "COD-1 (Occurrence: pull requests per reviewer), Provisional support",
            "COD-1 (occurrence), Provisional support",
        ):
            text = MODEL.replace("COD-1 (activity), Provisional support", cell) + matrix
            self.assertIn("system-model-occurrence", codes(text), cell)

    def test_id_with_only_occurrence_matrices_supports_no_link(self) -> None:
        for part, cell in (
            ("occurrence: pull requests per reviewer; one firm", "COD-1, Provisional support"),
            ("Occurrence: x; y", "COD-1, Provisional support"),
            # A bare ID, or an ID with a verdict in another form (PR #238 review).
            ("occurrence: pull requests per reviewer; one firm", "COD-1"),
            ("occurrence: pull requests per reviewer; one firm", "COD-1 is at Provisional support"),
        ):
            text = MODEL.replace(
                "COD-1 (activity), Provisional support", cell
            ).replace(
                "**Evidence matrix — COD-1 (activity) — verdict: Provisional support**",
                f"**Evidence matrix — COD-1 ({part}) — verdict: Provisional support**",
            )
            self.assertIn("system-model-occurrence", codes(text), part)

    def test_no_model_no_check(self) -> None:
        self.assertEqual(codes("# Register\n"), [])

    def test_diagram_and_table_must_match(self) -> None:
        missing_row = MODEL.replace("| Review → Code | Rework | Not measured | inferred |\n", "")
        self.assertEqual(codes(missing_row), ["system-model-row-missing"])
        extra_row = MODEL.replace("| Review → Code |", "| Review → Test | x | y | inferred |\n| Review → Code |")
        self.assertEqual(codes(extra_row), ["system-model-edge-missing"])
        duplicate = MODEL.replace("| Review → Code |", "| Review → Code | x | y | inferred |\n| Review → Code |")
        self.assertEqual(codes(duplicate), ["system-model-row-duplicate"])

    def test_orphan_node(self) -> None:
        orphan = MODEL.replace("    REV -.->|rework| COD\n", "    REV -.->|rework| COD\n    OWN[Shared ownership]\n")
        self.assertEqual(codes(orphan), ["system-model-orphan-node"])

    def test_cited_verdicts_must_match_matrices(self) -> None:
        wrong = MODEL.replace("COD-1 (activity), Provisional support", "COD-1 (activity), Open")
        self.assertEqual(codes(wrong), ["system-model-verdict-mismatch"])
        no_matrix = MODEL.replace("COD-1 (activity), Provisional support", "ALT-2 is Open")
        self.assertEqual(codes(no_matrix), [])
        typo = MODEL.replace("COD-1 (activity), Provisional support", "COD-1 (activty), Provisional support")
        self.assertEqual(codes(typo), ["system-model-part-unknown"])
        has_form = MODEL.replace("COD-1 (activity), Provisional support", "COD-1 (activity) has Open")
        self.assertEqual(codes(has_form), ["system-model-verdict-mismatch"])
        is_form = MODEL.replace("REV-1 (process) is Open", "REV-1 (process) is Provisional support")
        self.assertEqual(codes(is_form), ["system-model-verdict-mismatch"])

    def test_support_cell_needs_id_or_inferred(self) -> None:
        empty = MODEL.replace("| Rework | Not measured | inferred |", "| Rework | Not measured | not known |")
        self.assertEqual(codes(empty), ["system-model-support-missing"])

    def test_unreadable_diagram_line(self) -> None:
        bad = MODEL.replace("    RQ --> REV[Review]\n", "    RQ --> REV[Review]\n    RQ --> [broken\n")
        self.assertIn("system-model-diagram-line", codes(bad))

    def test_mermaid_variants(self) -> None:
        diagram = (
            "    %% comment\n"
            "    subgraph S[Delivery]\n"
            "    COD[\"Code\"] -- changes --> RQ([Review queue]) --> REV{Review}; %% chain\n"
            "    end\n"
            "    REV -.->|rework| COD\n"
            "    style REV fill:#fff\n"
        )
        start = MODEL.index("flowchart LR\n") + len("flowchart LR\n")
        end = MODEL.index("```\n\n|")
        variant = MODEL[:start] + diagram + MODEL[end:]
        self.assertEqual(codes(variant), [])
        fan = MODEL.replace("    REV -.->|rework| COD\n", "    REV -.->|rework| COD & RQ\n")
        self.assertEqual(codes(fan), ["system-model-row-missing"])

    def test_prose_is_not_a_citation(self) -> None:
        prose = MODEL.replace("COD-1 (activity), Provisional support", "COD-1 (activity), Provisional support; COD-1 (activity) has open questions")
        self.assertEqual(codes(prose), [])

    def test_part_on_unlabelled_matrix(self) -> None:
        text = MODEL + "\n**Evidence matrix — COD-2 — verdict: Open**\n"
        text = text.replace("| inferred |", "| COD-2 (x), Open |")
        self.assertEqual(codes(text), ["system-model-part-unknown"])

    def test_label_given_after_bare_use(self) -> None:
        later = MODEL.replace("    RQ --> REV[Review]\n", "    RQ --> REV\n    REV[Review]\n")
        self.assertEqual(codes(later), [])

    def test_duplicate_label(self) -> None:
        dup = MODEL.replace("    REV -.->|rework| COD\n", "    REV -.->|rework| COD\n    REV --> C2[Code]\n")
        self.assertIn("system-model-label-duplicate", codes(dup))

    def test_bidirectional_link_needs_both_rows(self) -> None:
        both = MODEL.replace("    REV -.->|rework| COD\n", "    REV <-->|rework| COD\n")
        self.assertEqual(codes(both), ["system-model-row-missing"])
        with_reverse = both.replace("| Review → Code |", "| Code → Review | x | y | inferred |\n| Review → Code |")
        self.assertEqual(codes(with_reverse), [])

    def test_table_without_diagram(self) -> None:
        start, end = MODEL.index("```mermaid"), MODEL.index("```\n\n|") + 4
        self.assertEqual(codes(MODEL[:start] + MODEL[end:]), ["system-model-diagram-missing"])
        unfenced = MODEL.replace("```mermaid", "```")
        self.assertEqual(codes(unfenced), ["system-model-diagram-missing"])

    def test_template_columns_are_accepted(self) -> None:
        """The link table of governance/templates.md: extra columns between the link and its support."""
        template = (ROOT / "governance/templates.md").read_text(encoding="utf-8")
        header = next(line for line in template.splitlines() if line.startswith("| Link (from"))
        columns = [cell.strip() for cell in header.strip("|").split("|")]
        self.assertEqual(columns[-1], "Supporting hypothesis ID and verdict, or inferred")
        for column in ("Sign", "What accumulates", "Delay", "Brief and location"):
            self.assertIn(column, columns)

        def widen(line: str) -> str:
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            filler = ["not measured"] * (len(columns) - 2)
            return "| " + " | ".join([cells[0], *filler, cells[-1]]) + " |"

        rows = [line for line in MODEL.splitlines() if line.startswith("|")]
        wide = MODEL.replace(rows[0], header).replace(rows[1], "| --- " * len(columns) + "|")
        for row in rows[2:]:
            wide = wide.replace(row, widen(row))
        self.assertEqual(codes(wide), [])
        self.assertEqual(
            codes(wide.replace("REV-1 (process) is Open", "REV-1 (process) is Provisional support")),
            ["system-model-verdict-mismatch"],
        )

    def test_repository_model_passes(self) -> None:
        text = (ROOT / "report/appendices/mechanism-hypotheses.md").read_text(encoding="utf-8")
        self.assertEqual(validate_system_model(text), ())


if __name__ == "__main__":
    unittest.main()
