from __future__ import annotations

from contextlib import redirect_stdout
from dataclasses import replace
import io
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from tests.registry_fixture import TARGET_ID, registry_text
from tools.merge_tree_check import check, introduced_verifications, main
from tools.repository_validator.registry import SourceRecord


REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "evidence/SOURCES.md"
CONTRACT = "governance/repository-contract.toml"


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
    (repo / REGISTRY).write_text(
        registry_text({TARGET_ID: ("Verified", "2026-11-28")}), encoding="utf-8"
    )


class MergeTreeCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = TemporaryDirectory()
        self.repo = Path(self._tmp.name)
        git(self.repo, "init", "-q", "-b", "main")
        # A synthetic registry keeps the fixture independent of live states.
        (self.repo / REGISTRY).parent.mkdir(parents=True, exist_ok=True)
        (self.repo / REGISTRY).write_text(registry_text(), encoding="utf-8")
        (self.repo / CONTRACT).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(REPO_ROOT / CONTRACT, self.repo / CONTRACT)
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
        self.assertIn("does not stand", result.warnings[0])
        self.assertTrue(result.warnings[0].startswith("Single-parent commit"))

    def test_single_parent_without_verification_is_quiet(self) -> None:
        self._advance_main()
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(result.warnings, ())

    def test_root_commit_has_nothing_to_compare(self) -> None:
        result = self._run()
        self.assertEqual(result.errors, ())

    def test_octopus_merge_is_not_called_single_parent(self) -> None:
        git(self.repo, "checkout", "-q", "-b", "one")
        verify_target(self.repo)
        self._commit_all("verify")
        git(self.repo, "checkout", "-q", "main")
        git(self.repo, "checkout", "-q", "-b", "two")
        (self.repo / "two.md").write_text("two\n", encoding="utf-8")
        self._commit_all("two")
        git(self.repo, "checkout", "-q", "main")
        (self.repo / "three.md").write_text("three\n", encoding="utf-8")
        self._commit_all("three")
        git(self.repo, "merge", "-q", "--no-ff", "-m", "Octopus", "one", "two")
        result = self._run()
        self.assertEqual(result.errors, ())
        self.assertEqual(len(result.warnings), 1)
        self.assertTrue(result.warnings[0].startswith("Merge commit with 3 parents"))
        self.assertNotIn("Single-parent", result.warnings[0])

    def _main(self, *args: str) -> tuple[int, str]:
        output = io.StringIO()
        with redirect_stdout(output):
            code = main(["--repo", str(self.repo), *args])
        return code, output.getvalue()

    def test_main_returns_zero_on_pass(self) -> None:
        self._feature(verify=True)
        self._merge()
        code, output = self._main()
        self.assertEqual(code, 0)
        self.assertIn("Merge tree check passed.", output)

    def test_main_returns_one_on_failure(self) -> None:
        self._feature(verify=True)
        self._advance_main()
        self._merge()
        code, output = self._main()
        self.assertEqual(code, 1)
        self.assertIn("::error::", output)
        self.assertIn(TARGET_ID, output)

    def test_main_returns_zero_with_warning_for_single_parent(self) -> None:
        verify_target(self.repo)
        self._commit_all("squash-merged content PR")
        code, output = self._main()
        self.assertEqual(code, 0)
        self.assertIn("::warning::", output)

    def test_main_returns_two_for_unknown_commit(self) -> None:
        code, output = self._main("--commit", "0" * 40)
        self.assertEqual(code, 2)
        self.assertIn("::error::merge tree check could not run", output)

    def test_main_returns_two_for_unparseable_registry(self) -> None:
        (self.repo / REGISTRY).write_text("# Source Registry\n", encoding="utf-8")
        self._commit_all("broken registry")
        code, output = self._main()
        self.assertEqual(code, 2)
        self.assertIn("could not run", output)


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

    def test_same_date_surface_change_counts_as_introduced(self) -> None:
        new = record(current_use="`README.md`; `CHANGELOG.md`")
        self.assertEqual(introduced_verifications((record(),), (new,)), ("P-2026-01",))

    def test_exempt_register_path_is_not_introduced(self) -> None:
        register = "report/appendices/mechanism-hypotheses.md"
        new = record(current_use=f"`README.md`; `{register}`")
        self.assertEqual(
            introduced_verifications((record(),), (new,), frozenset({register})), ()
        )
        self.assertEqual(introduced_verifications((record(),), (new,)), ("P-2026-01",))


if __name__ == "__main__":
    unittest.main()
