"""Post-merge check for same-PR final verification.

On a push to ``main``, inspect one commit. For a merge commit with two
parents, compare the merge tree with the tree of the merged PR head
(``HEAD^{tree}`` versus ``HEAD^2^{tree}``). When they differ, every
``Verified`` transition that the merge introduced relative to its first
parent fails the check. The next PR must revert those states.

A commit with one parent (squash, rebase, fast-forward or direct push) does
not show the reviewed PR head. The check cannot compare; it prints a warning
for any ``Verified`` transition. A same-PR transition carried by such a
commit does not stand, and the next PR reverts it (status-model.md).
A commit with three or more parents is reported the same way.

A passing check does not establish review, verification or completion.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
import subprocess
import sys

from tools.repository_validator.contract import load_contract
from tools.repository_validator.evidence_state import is_verification_event
from tools.repository_validator.registry import (
    RegistryParseError,
    SourceRecord,
    parse_source_registry,
)


VERIFIED = "Verified"


class MergeTreeError(ValueError):
    pass


@dataclass(frozen=True)
class Result:
    errors: tuple[str, ...]
    warnings: tuple[str, ...]
    notes: tuple[str, ...]


def _git(repo: Path, *args: str) -> str:
    result = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if result.returncode:
        raise MergeTreeError(result.stderr.strip() or "git command failed")
    return result.stdout


def parents(repo: Path, commit: str) -> tuple[str, ...]:
    line = _git(repo, "rev-list", "--parents", "-n", "1", commit).split()
    return tuple(line[1:])


def tree(repo: Path, commit: str) -> str:
    return _git(repo, "rev-parse", f"{commit}^{{tree}}").strip()


def introduced_verifications(
    old_records: tuple[SourceRecord, ...] | None,
    new_records: tuple[SourceRecord, ...],
    exempt_current_use: frozenset[str] = frozenset(),
) -> tuple[str, ...]:
    """Return Source IDs that carry a verification event in ``new_records``:
    a new Verified state or date, or a changed integration surface on a source
    that stays Verified (see ``is_verification_event``)."""
    old = {record.source_id: record for record in old_records or ()}
    return tuple(
        sorted(
            record.source_id
            for record in new_records
            if is_verification_event(
                old.get(record.source_id), record, VERIFIED, exempt_current_use
            )
        )
    )


def _records_at(repo: Path, commit: str, contract) -> tuple[SourceRecord, ...] | None:
    try:
        text = _git(repo, "show", f"{commit}:{contract.source_registry}")
    except MergeTreeError:
        return None
    return parse_source_registry(
        text,
        contract.registry.required_columns,
        contract.registry.sections,
        contract.registry.source_id_pattern,
    )


def check(repo: Path, commit: str, contract_path: Path) -> Result:
    contract = load_contract(contract_path)
    commit_parents = parents(repo, commit)
    if not commit_parents:
        return Result((), (), (f"{commit} has no parent; nothing to compare.",))

    try:
        new_records = _records_at(repo, commit, contract)
        old_records = _records_at(repo, commit_parents[0], contract)
    except RegistryParseError as exc:
        raise MergeTreeError(f"cannot parse {contract.source_registry}: {exc}") from exc
    if new_records is None:
        raise MergeTreeError(f"{contract.source_registry} is missing at {commit}")

    introduced = introduced_verifications(
        old_records,
        new_records,
        frozenset(contract.registry.non_resetting_current_use),
    )
    listed = ", ".join(introduced)

    if len(commit_parents) != 2:
        if len(commit_parents) == 1:
            kind = "Single-parent commit (squash, rebase, fast-forward or direct push)"
        else:
            kind = f"Merge commit with {len(commit_parents)} parents"
        if not introduced:
            return Result((), (), (f"{kind}; no Verified transition.",))
        return Result(
            (),
            (
                kind
                + ": the reviewed PR head tree cannot be compared for: "
                + listed
                + ". A same-PR Verified transition carried by this commit does not "
                "stand; the next PR reverts it to Integration audit = "
                "Needs re-verification and Last verified = —. A transition from a "
                "separate final verification PR is not compared either.",
            ),
            (),
        )

    merge_tree = tree(repo, commit)
    head_tree = tree(repo, commit_parents[1])
    if merge_tree == head_tree:
        note = "Merge tree equals the merged PR head tree."
        if introduced:
            note += " Verified transitions kept: " + listed + "."
        return Result((), (), (note,))

    if not introduced:
        return Result(
            (),
            (),
            ("Merge tree differs from the PR head tree; no Verified transition.",),
        )
    return Result(
        (
            "Merge tree differs from the merged PR head tree, so these Verified "
            "transitions were not made on the reviewed tree: "
            + listed
            + ". The next PR must revert each to Integration audit = "
            "Needs re-verification and Last verified = — in the registry and brief.",
        ),
        (),
        (),
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check same-PR Verified transitions against the merge tree"
    )
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument(
        "--contract",
        type=Path,
        default=None,
        help="contract path (default: <repo>/governance/repository-contract.toml)",
    )
    args = parser.parse_args(argv)
    repo = args.repo.resolve()
    contract_path = args.contract or repo / "governance/repository-contract.toml"
    try:
        result = check(repo, args.commit, contract_path)
    except (MergeTreeError, OSError, UnicodeError, ValueError) as exc:
        print(f"::error::merge tree check could not run: {exc}")
        return 2
    for note in result.notes:
        print(note)
    for warning in result.warnings:
        print(f"::warning::{warning}")
    for error in result.errors:
        print(f"::error::{error}")
    if result.errors:
        print(f"Merge tree check failed with {len(result.errors)} issue(s).")
        return 1
    print("Merge tree check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
