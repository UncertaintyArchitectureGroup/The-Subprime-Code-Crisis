"""End-to-end checks for #163 Phase 1: verification_id (M1) and the
non-resetting hypothesis register (M2) in the transition gate and contract."""

from __future__ import annotations

from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
import unittest

from tests.registry_fixture import registry_text
from tools.evidence_transition_gate import check
from tools.repository_validator.contract import ContractError, load_contract


REPO_ROOT = Path(__file__).resolve().parents[1]
CONTRACT = REPO_ROOT / "governance/repository-contract.toml"
REGISTER = "report/appendices/mechanism-hypotheses.md"
STATES = {"P-2026-01": ("Verified", "2026-11-29")}


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), "-c", "user.name=Test",
         "-c", "user.email=test@example.invalid", *args],
        check=True, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
    ).stdout


def brief_text(verification_id: str | None) -> str:
    line = f'verification_id = "{verification_id}"\n' if verification_id else ""
    return (
        '+++\nsource_ids = ["P-2026-01"]\nevidence_review = "Reviewed brief"\n'
        'integration_audit = "Verified"\nlast_verified = "2026-11-29"\n'
        'independent_review = "Confirmed"\ncurrent_use = ["README.md"]\n'
        f"{line}+++\n\n# Example\n"
    )


class TransitionGateVerificationIdTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = TemporaryDirectory()
        root = Path(self._tmp.name)
        self.policy = root / "trusted"
        (self.policy / "governance").mkdir(parents=True)
        shutil.copyfile(CONTRACT, self.policy / "governance/repository-contract.toml")
        self.repo = root / "repo"
        (self.repo / "evidence/primary").mkdir(parents=True)
        git(self.repo, "init", "-q")
        self._write(registry_text(STATES), brief_text("issue-146-r3"))
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "base")
        self.base = git(self.repo, "rev-parse", "HEAD").strip()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write(self, registry: str, brief: str) -> None:
        (self.repo / "evidence/SOURCES.md").write_text(registry, encoding="utf-8")
        (self.repo / "evidence/primary/example.md").write_text(brief, encoding="utf-8")

    def _check(self, cell: str, verification_id: str | None) -> tuple[str, ...]:
        self._write(
            registry_text(STATES, {"P-2026-01": cell}), brief_text(verification_id)
        )
        return check(self.policy, self.repo, self.repo, self.base)

    def test_same_day_reverification_with_new_id_passes(self) -> None:
        self.assertEqual(self._check("`README.md`; `CHANGELOG.md`", "issue-163-r1"), ())

    def test_same_day_reverification_reusing_id_fails(self) -> None:
        errors = self._check("`README.md`; `CHANGELOG.md`", "issue-146-r3")
        self.assertEqual(len(errors), 1)
        self.assertIn("P-2026-01: verification event requires a new verification_id", errors[0])

    def test_same_day_reverification_without_id_fails(self) -> None:
        errors = self._check("`README.md`; `CHANGELOG.md`", None)
        self.assertEqual(
            errors,
            ("P-2026-01: verification event requires a new verification_id in the brief front matter",),
        )

    def test_register_path_needs_no_new_id(self) -> None:
        self.assertEqual(self._check(f"`README.md`; `{REGISTER}`", "issue-146-r3"), ())

    def test_unchanged_registry_needs_no_id(self) -> None:
        self.assertEqual(self._check("`README.md`", "issue-146-r3"), ())


class NonResettingContractTests(unittest.TestCase):
    def _load(self, replacement: str | None):
        text = CONTRACT.read_text(encoding="utf-8")
        line = next(l for l in text.splitlines() if l.startswith("non_resetting_current_use"))
        text = text.replace(line + "\n", "" if replacement is None else replacement + "\n")
        with TemporaryDirectory() as directory:
            path = Path(directory) / "contract.toml"
            path.write_text(text, encoding="utf-8")
            return load_contract(path)

    def test_repository_contract_exempts_the_register(self) -> None:
        self.assertEqual(
            load_contract(CONTRACT).registry.non_resetting_current_use, (REGISTER,)
        )

    def test_absent_and_empty_mean_no_exemption(self) -> None:
        self.assertEqual(self._load(None).registry.non_resetting_current_use, ())
        self.assertEqual(
            self._load("non_resetting_current_use = []").registry.non_resetting_current_use, ()
        )

    def test_entries_are_stripped(self) -> None:
        contract = self._load(f'non_resetting_current_use = [" {REGISTER} "]')
        self.assertEqual(contract.registry.non_resetting_current_use, (REGISTER,))

    def test_malformed_values_fail_closed(self) -> None:
        for value in ('"x.md"', "[1]", '[""]', '["../x.md"]', '["/abs.md"]', '["a.md", "a.md"]'):
            with self.subTest(value=value), self.assertRaises(ContractError):
                self._load(f"non_resetting_current_use = {value}")


if __name__ == "__main__":
    unittest.main()
