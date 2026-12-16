"""Hypothesis cards (#181): research/hypotheses/ builds the register."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.repository_validator import hypothesis_cards as hc

ROOT = Path(__file__).resolve().parents[1]

STATE = """id = "{id}"
kind = "node"
title = "Code"
cluster = "C1"
stage = "not-recorded"
next_action = ""
blocked_on = ""
"""


class FixtureMixin:
    def make(self, files: dict[str, str]) -> Path:
        if hasattr(self, "tmp"):
            self.tmp.cleanup()
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        for rel, text in files.items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        return root

    def tearDown(self) -> None:
        if hasattr(self, "tmp"):
            self.tmp.cleanup()


BASE = {
    "research/hypotheses/register.md": "# Register\n\n<!-- include: nodes/COD.md -->\n\nEnd.\n",
    "research/hypotheses/nodes/COD.md": "### Code\n\n<!-- include: COD-1/statement.md -->\n\n<!-- include: COD-1/matrix-main.md -->\n",
    "research/hypotheses/COD-1/statement.md": "**COD-1:** A statement.\n",
    "research/hypotheses/COD-1/matrix-main.md": "**Evidence matrix — COD-1 — verdict: Open**\n\n| Source | Direction | Strength | Independence family |\n| --- | --- | --- | --- |\n",
    "research/hypotheses/COD-1/state.toml": STATE.format(id="COD-1"),
    "research/hypotheses/README.md": "Not included.\n",
}

EXPECTED = (
    "# Register\n\n### Code\n\n**COD-1:** A statement.\n\n"
    "**Evidence matrix — COD-1 — verdict: Open**\n\n"
    "| Source | Direction | Strength | Independence family |\n| --- | --- | --- | --- |\n\nEnd.\n"
)


class BuildTest(FixtureMixin, unittest.TestCase):
    def test_nested_includes_build_the_register(self) -> None:
        root = self.make(BASE)
        self.assertEqual(hc.build_text(root), EXPECTED)

    def test_stale_register_is_reported(self) -> None:
        root = self.make({**BASE, "report/appendices/mechanism-hypotheses.md": EXPECTED})
        self.assertEqual(hc.register_issues(root), [])
        (root / "report/appendices/mechanism-hypotheses.md").write_text(EXPECTED + "edited\n", encoding="utf-8")
        issues = hc.register_issues(root)
        self.assertEqual([code for _, code, _ in issues], ["hypothesis-register-stale"])

    def test_no_cards_means_no_check(self) -> None:
        root = self.make({"report/appendices/mechanism-hypotheses.md": "anything\n"})
        self.assertEqual(hc.register_issues(root), [])

    def test_unused_duplicate_missing_and_cyclic_includes_fail(self) -> None:
        cases = {
            "not included anywhere": {"research/hypotheses/COD-1/extra.md": "x\n"},
            "included more than once": {
                "research/hypotheses/register.md": BASE["research/hypotheses/register.md"]
                + "<!-- include: COD-1/statement.md -->\n"
            },
            "missing include": {"research/hypotheses/register.md": "<!-- include: nope.md -->\n"},
            "include cycle": {
                "research/hypotheses/nodes/COD.md": BASE["research/hypotheses/nodes/COD.md"]
                + "<!-- include: nodes/COD.md -->\n"
            },
            "malformed include": {"research/hypotheses/register.md": "x <!-- include: nodes/COD.md -->\n"},
        }
        for expected, change in cases.items():
            with self.subTest(expected):
                root = self.make({**BASE, **change})
                with self.assertRaisesRegex(hc.RegisterError, expected):
                    hc.build_text(root)


class FenceAndPresenceTest(FixtureMixin, unittest.TestCase):
    def test_include_inside_fence_is_text(self) -> None:
        fenced = "```\n<!-- include: COD-1/statement.md -->\n```\n"
        root = self.make({**BASE, "research/hypotheses/register.md": BASE["research/hypotheses/register.md"] + fenced})
        self.assertTrue(hc.build_text(root).endswith(fenced))

    def test_id_must_appear_in_register(self) -> None:
        files = {
            **BASE,
            "research/hypotheses/COD-1/statement.md": "**Something else.**\n",
            "research/hypotheses/COD-1/matrix-main.md": "No label here.\n",
        }
        files["report/appendices/mechanism-hypotheses.md"] = ""
        root = self.make(files)
        (root / "report/appendices/mechanism-hypotheses.md").write_text(hc.build_text(root), encoding="utf-8")
        issues = hc.register_issues(root)
        self.assertEqual([code for _, code, _ in issues], ["hypothesis-cards"])
        self.assertIn("does not appear", issues[0][2])


class StateTest(FixtureMixin, unittest.TestCase):
    def check(self, state: str, expected: str) -> None:
        root = self.make({**BASE, "research/hypotheses/COD-1/state.toml": state})
        with self.assertRaisesRegex(hc.RegisterError, expected):
            hc.read_state(root / "research/hypotheses/COD-1")

    def test_state_schema(self) -> None:
        good = STATE.format(id="COD-1")
        self.check(good.replace('stage = "not-recorded"', 'stage = "done"'), "stage must be one of")
        self.check(good.replace('kind = "node"', 'kind = "other"'), "kind must be one of")
        self.check(good.replace('kind = "node"', 'kind = "premise"'), "kind must be node")
        self.check(good.replace('id = "COD-1"', 'id = "COD-2"'), "id is COD-2")
        self.check(good.replace('blocked_on = ""\n', ""), "missing key blocked_on")
        self.check(good + "verdict = \"Open\"\n", "unknown key verdict")
        self.check(good + "review_rounds = \"two\"\n", "review_rounds must be int")
        self.check(good.replace('cluster = "C1"', 'cluster = "C9"'), "cluster must be")

    def test_status_lists_matrices_and_workflow_fields(self) -> None:
        state = STATE.format(id="COD-1").replace('next_action = ""', 'next_action = "run E4 search"') + "review_rounds = 1\n"
        root = self.make({**BASE, "research/hypotheses/COD-1/state.toml": state})
        self.assertEqual(
            hc.status_rows(root),
            ["COD-1 | C1 | not-recorded | COD-1: Open | run E4 search | - | 1"],
        )


class RepositoryTest(unittest.TestCase):
    def test_repository_register_is_current(self) -> None:
        self.assertEqual(hc.register_issues(ROOT), [])

    def test_every_hypothesis_has_valid_state(self) -> None:
        folders = hc.hypothesis_dirs(ROOT)
        self.assertGreaterEqual(len(folders), 38)
        for folder in folders:
            hc.read_state(folder)

    def test_workflow_stages_are_allowed_stages(self) -> None:
        workflow = (ROOT / "research/workflow.yaml").read_text(encoding="utf-8")
        import re

        stage_ids = re.findall(r"^  - id: ([a-z-]+)$", workflow, re.M)
        self.assertTrue(stage_ids)
        self.assertEqual(set(stage_ids), set(hc.STAGES) - {"not-recorded", "parked"})

    def test_cli_check(self) -> None:
        result = subprocess.run(
            [sys.executable, "tools/hypothesis_register.py", "check"], cwd=ROOT, capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
