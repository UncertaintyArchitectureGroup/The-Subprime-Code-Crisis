"""Consistency of the agent harness (#181): roles, models, skills and workflow."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS_DIR = ROOT / ".claude" / "agents"
SKILLS_DIR = ROOT / ".claude" / "skills"
MODELS = ROOT / "research" / "models.yaml"
WORKFLOW = ROOT / "research" / "workflow.yaml"
ALLOWED_MODELS = {"opus", "sonnet", "haiku", "fable"}


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise AssertionError(f"{path} has no front matter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep and not line.startswith(" "):
            fields[key.strip()] = value.strip()
    return fields


def bracket_list(value: str) -> list[str]:
    value = value.strip()
    if not (value.startswith("[") and value.endswith("]")):
        return []
    return [item.strip() for item in value[1:-1].split(",") if item.strip()]


def model_roles() -> dict[str, dict[str, str]]:
    roles: dict[str, dict[str, str]] = {}
    for line in MODELS.read_text(encoding="utf-8").splitlines():
        match = re.match(r"^  ([a-z-]+):\s*\{(.*)\}\s*$", line)
        if not match:
            continue
        fields = {}
        for part in re.findall(r'([a-z_]+):\s*("[^"]*"|[^,]+)', match.group(2)):
            fields[part[0]] = part[1].strip().strip('"')
        roles[match.group(1)] = fields
    return roles


def workflow_roles_and_skills() -> tuple[set[str], set[str]]:
    roles: set[str] = set()
    skills: set[str] = set()
    for line in WORKFLOW.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("role:"):
            roles.add(stripped.split(":", 1)[1].strip())
        elif stripped.startswith("roles:"):
            roles.update(bracket_list(stripped.split(":", 1)[1]))
        elif stripped.startswith("skills:"):
            skills.update(bracket_list(stripped.split(":", 1)[1]))
    return roles, skills


class AgentHarnessTest(unittest.TestCase):
    def setUp(self) -> None:
        self.agents = {p.stem: frontmatter(p) for p in sorted(AGENTS_DIR.glob("*.md"))}
        self.models = model_roles()

    def test_agent_files_name_themselves(self) -> None:
        self.assertTrue(self.agents)
        for stem, fields in self.agents.items():
            self.assertEqual(fields.get("name"), stem)
            self.assertTrue(fields.get("description"), stem)

    def test_models_match_agent_files(self) -> None:
        self.assertEqual(set(self.models), set(self.agents))
        for role, fields in self.models.items():
            self.assertIn(fields.get("model"), ALLOWED_MODELS, role)
            self.assertEqual(self.agents[role].get("model"), fields.get("model"), role)
            if fields.get("checks_author") == "true":
                alternate = fields.get("alternate")
                self.assertIn(alternate, ALLOWED_MODELS, role)
                self.assertNotEqual(alternate, fields.get("model"), role)

    def test_checking_roles(self) -> None:
        checking = {r for r, f in self.models.items() if f.get("checks_author") == "true"}
        self.assertEqual(checking, {"red-team", "independent-reviewer", "strength-rater"})

    def test_role_files_carry_reading_minimum(self) -> None:
        for path in AGENTS_DIR.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertIn("## Read first", text, path.name)
            for required in ("DOCTRINE.md", "GLOSSARY.md", "evidence/SOURCES.md", "CONTRIBUTING.md"):
                self.assertIn(required, text, f"{path.name}: {required}")

    def test_workflow_roles_and_skills_exist(self) -> None:
        roles, skills = workflow_roles_and_skills()
        self.assertTrue(roles)
        self.assertEqual(roles - set(self.agents), set())
        for skill in skills:
            self.assertTrue((SKILLS_DIR / skill / "SKILL.md").is_file(), skill)

    def test_every_role_has_a_place_in_the_workflow(self) -> None:
        roles, _ = workflow_roles_and_skills()
        self.assertEqual(set(self.agents) - roles, set())

    def test_agent_skills_exist_and_are_listed(self) -> None:
        listed = (SKILLS_DIR / "SOURCES.md").read_text(encoding="utf-8")
        for stem, fields in self.agents.items():
            for skill in bracket_list(fields.get("skills", "")):
                self.assertTrue((SKILLS_DIR / skill / "SKILL.md").is_file(), f"{stem}: {skill}")
        for skill_file in SKILLS_DIR.glob("*/SKILL.md"):
            name = skill_file.parent.name
            fields = frontmatter(skill_file)
            self.assertEqual(fields.get("name"), name)
            self.assertIn(f"| {name} |", listed, name)
            if fields.get("adapted") == "true":
                self.assertRegex(fields.get("source", ""), r"/blob/[0-9a-f]{40}/")
                self.assertIn("## Adaptation for Subprime", skill_file.read_text(encoding="utf-8"))

    def test_overview_names_every_role_and_skill(self) -> None:
        """.claude/README.md lists each role with its model and skills, and each skill."""
        overview = (ROOT / ".claude" / "README.md").read_text(encoding="utf-8")
        rows = {
            match.group(1): line
            for line in overview.splitlines()
            if (match := re.match(r"^\| \[([a-z-]+)\]\(agents/", line))
        }
        self.assertEqual(set(rows), set(self.agents))
        for role, fields in self.agents.items():
            cells = [cell.strip() for cell in rows[role].split("|")]
            model = fields.get("model", "")
            self.assertTrue(model, role)
            self.assertEqual(cells[2].split(" ")[0], model, role)
            alternate = self.models[role].get("alternate")
            if alternate:
                self.assertIn(f"({alternate})", cells[2], role)
            listed = set() if cells[4] == "none" else {s.strip() for s in cells[4].split(",")}
            self.assertEqual(listed, set(bracket_list(fields.get("skills", ""))), role)
        for skill_file in SKILLS_DIR.glob("*/SKILL.md"):
            name = skill_file.parent.name
            self.assertIn(f"[{name}](skills/{name}/SKILL.md)", overview, name)


if __name__ == "__main__":
    unittest.main()
