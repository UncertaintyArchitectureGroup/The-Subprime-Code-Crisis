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
        unknown = MODEL.replace("COD-1 (activity), Provisional support", "COD-9 (activity), Provisional support")
        self.assertEqual(codes(unknown), ["system-model-unknown-hypothesis"])
        is_form = MODEL.replace("REV-1 (process) is Open", "REV-1 (process) is Provisional support")
        self.assertEqual(codes(is_form), ["system-model-verdict-mismatch"])

    def test_support_cell_needs_id_or_inferred(self) -> None:
        empty = MODEL.replace("| Rework | Not measured | inferred |", "| Rework | Not measured | not known |")
        self.assertEqual(codes(empty), ["system-model-support-missing"])

    def test_unreadable_diagram_line(self) -> None:
        bad = MODEL.replace("    RQ --> REV[Review]\n", "    RQ --> REV[Review]\n    RQ <--> COD\n")
        self.assertIn("system-model-diagram-line", codes(bad))

    def test_repository_model_passes(self) -> None:
        text = (ROOT / "report/appendices/mechanism-hypotheses.md").read_text(encoding="utf-8")
        self.assertEqual(validate_system_model(text), ())


if __name__ == "__main__":
    unittest.main()
