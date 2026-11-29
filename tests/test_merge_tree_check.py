from __future__ import annotations

from dataclasses import replace
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from tools.merge_tree_check import check, introduced_verifications
from tools.repository_validator.registry import SourceRecord


REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "evidence/SOURCES.md"
CONTRACT = "governance/repository-contract.toml"
OLD_ROW = "| Needs re-verification | — |"
TARGET_ID = "S-2025-01"


def record(**changes) -> SourceRecord:
    base = SourceRecord(
        source_id="P-2026-01",
        source="Example",
        evidence_review="Reviewed brief",
        integration_audit="Verified",
        last_verified="2026-10-24",
        can_support="Example",
        current_use="`README.md`",
        brief_link="primary/example.md",
        section="Primary empirical research",
        expected_prefix="P-",
        expected_brief_directory="primary",
        line=1,
    )
    return replace(base, **changes)


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.name=Test",
            "-c",
            "user.email=test@example.invalid",
            *args,
        ],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    ).stdout


def verify_target(repo: Path) -> None:
    path = repo / REGISTRY
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    for index, line in enumerate(lines):
        if f"**{TARGET_ID}**" in line:
            assert OLD_ROW in line
            lines[index] = line.replace(OLD_ROW, "| Verified | 2026-11-28 |", 1)
            break
    else:  # pragma: no cover - fixture guard
        raise AssertionError(f"{TARGET_ID} row not found")
    path.write_text("".join(lines), encoding="utf-8")


class MergeTreeCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        git(self.repo, "init", "-q", "-b", "main")
        for relative in (REGISTRY, CONTRACT):
            target = self.repo / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(REPO_ROOT / relative, target)
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-q", "-m", "base")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _commit_all(self, message: str) -> None:
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-q", "-m", message)

    def _run(self):
        return check(self.repo, "HEAD", self.repo / CONTRACT)

    def _feature(self, *, verify: bool) -> None:
        git(self.repo, "checkout", "-q", "-b", "feature")
        (self.repo / "report.md").write_text("content\n", encoding="utf-8")
        if verify:
            verify_target(self.repo)
        self._commit_all("content PR")
        git(self.repo, "checkout", "-q", "main")

    def _advance_main(self) -> None:
        (self.repo / "other.md").write_text("other\n", encoding="utf-8")
        self._commit_all("other PR")

    def _merge(self) -> None:
        git(self.repo, "merge", "-q", "--no-ff", "-m", "Merge feature", "feature")

    def test_matching_merge_tree_keeps_same_pr_verification(self) -> None:
        self._feature(verify=True)
        self._merge()
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(result.warnings, ())
        self.assertIn(TARGET_ID, result.notes[0])

    def test_differing_merge_tree_fails_introduced_verification(self) -> None:
        self._feature(verify=True)
        self._advance_main()
        self._merge()
        result = self._run()
        self.assertEqual(len(result.errors), 1)
        self.assertIn(TARGET_ID, result.errors[0])
        self.assertIn("Needs re-verification", result.errors[0])

    def test_differing_merge_tree_without_verification_passes(self) -> None:
        self._feature(verify=False)
        self._advance_main()
        self._merge()
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(result.warnings, ())

    def test_single_parent_verification_only_warns(self) -> None:
        verify_target(self.repo)
        self._commit_all("squash-merged content PR")
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(len(result.warnings), 1)
        self.assertIn(TARGET_ID, result.warnings[0])
        self.assertIn("two-PR path", result.warnings[0])

    def test_single_parent_without_verification_is_quiet(self) -> None:
        self._advance_main()
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(result.warnings, ())

    def test_root_commit_has_nothing_to_compare(self) -> None:
        result = self._run()
        self.assertEqual(result.errors, ())


class IntroducedVerificationTests(unittest.TestCase):
    def test_unchanged_verified_state_is_not_introduced(self) -> None:
        self.assertEqual(introduced_verifications((record(),), (record(),)), ())

    def test_new_date_counts_as_introduced(self) -> None:
        new = record(last_verified="2026-11-28")
        self.assertEqual(introduced_verifications((record(),), (new,)), ("P-2026-01",))

    def test_transition_from_reset_counts_as_introduced(self) -> None:
        old = record(integration_audit="Needs re-verification", last_verified="—")
        self.assertEqual(introduced_verifications((old,), (record(),)), ("P-2026-01",))

    def test_new_verified_source_counts_as_introduced(self) -> None:
        self.assertEqual(introduced_verifications((), (record(),)), ("P-2026-01",))

    def test_reset_is_not_introduced(self) -> None:
        new = record(integration_audit="Needs re-verification", last_verified="—")
        self.assertEqual(introduced_verifications((record(),), (new,)), ())


if __name__ == "__main__":
    unittest.main()
