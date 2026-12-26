"""Hypothesis cards under research/hypotheses/ and the generated register (#181).

See tools/hypothesis_register.py for the layout and the command line."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path

from .evidence_matrix import names_occurrence

SOURCE_DIR = Path("research/hypotheses")
REGISTER = Path("report/appendices/mechanism-hypotheses.md")
SKELETON = "register.md"
_INCLUDE = re.compile(r"^<!-- include: ([A-Za-z0-9_./-]+) -->$")
_MATRIX = re.compile(r"^\*\*Evidence matrix — (.+?) — verdict: (.+?)\*\*$", re.M)
STAGES = (
    "not-recorded", "scope", "preregister", "discover", "intake", "rate", "assess",
    "red-team", "review", "decide", "parked",
)
KINDS = ("premise", "alternative", "node", "cross-cutting")
STATE_KEYS = {
    "id": str, "kind": str, "title": str, "cluster": str, "owning_issue": int,
    "stage": str, "next_action": str, "blocked_on": str, "review_rounds": int,
}
REQUIRED_STATE = ("id", "kind", "title", "stage", "next_action", "blocked_on")


class RegisterError(ValueError):
    pass


def _expand(source: Path, rel: str, used: list[str], stack: tuple[str, ...]) -> str:
    if rel in stack:
        raise RegisterError(f"include cycle: {' -> '.join(stack + (rel,))}")
    path = source / rel
    if not path.is_file():
        raise RegisterError(f"missing include: {rel}" + (f" (in {stack[-1]})" if stack else ""))
    used.append(rel)
    text = path.read_text(encoding="utf-8")
    if rel != SKELETON:
        if not text.endswith("\n"):
            raise RegisterError(f"{rel} must end with a newline")
        text = text[:-1]
    out: list[str] = []
    fenced = False
    for line in text.split("\n"):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        match = None if fenced else _INCLUDE.match(line)
        if match:
            out.append(_expand(source, match.group(1), used, stack + (rel,)))
        elif "<!-- include:" in line and not fenced:
            raise RegisterError(f"malformed include line in {rel}: {line}")
        else:
            out.append(line)
    return "\n".join(out)


def build_text(root: Path) -> str:
    source = root / SOURCE_DIR
    used: list[str] = []
    text = _expand(source, SKELETON, used, ())
    duplicates = sorted({rel for rel in used if used.count(rel) > 1})
    if duplicates:
        raise RegisterError("included more than once: " + ", ".join(duplicates))
    unused = sorted(
        str(path.relative_to(source))
        for path in source.rglob("*.md")
        if path.name != "README.md" and str(path.relative_to(source)) not in used
    )
    if unused:
        raise RegisterError("not included anywhere: " + ", ".join(unused))
    return text


def hypothesis_dirs(root: Path) -> list[Path]:
    source = root / SOURCE_DIR
    return sorted(p for p in source.iterdir() if p.is_dir() and p.name != "nodes")


def read_state(folder: Path) -> dict:
    path = folder / "state.toml"
    if not path.is_file():
        raise RegisterError(f"{folder.name}: state.toml is missing")
    state = tomllib.loads(path.read_text(encoding="utf-8"))
    for key in REQUIRED_STATE:
        if key not in state:
            raise RegisterError(f"{folder.name}/state.toml: missing key {key}")
    for key, value in state.items():
        expected = STATE_KEYS.get(key)
        if expected is None:
            raise RegisterError(f"{folder.name}/state.toml: unknown key {key}")
        if not isinstance(value, expected) or isinstance(value, bool):
            raise RegisterError(f"{folder.name}/state.toml: {key} must be {expected.__name__}")
    if state["id"] != folder.name:
        raise RegisterError(f"{folder.name}/state.toml: id is {state['id']}")
    if state["kind"] not in KINDS:
        raise RegisterError(f"{folder.name}/state.toml: kind must be one of {', '.join(KINDS)}")
    if state["stage"] not in STAGES:
        raise RegisterError(f"{folder.name}/state.toml: stage must be one of {', '.join(STAGES)}")
    if state.get("cluster", "") not in ("", "C1", "C2", "C3", "C4"):
        raise RegisterError(f"{folder.name}/state.toml: cluster must be C1-C4 or empty")
    expected_kind = (
        "premise" if state["id"].startswith("H0-")
        else "alternative" if state["id"].startswith("ALT-")
        else "node" if (folder / "statement.md").is_file()
        else "cross-cutting"
    )
    if state["kind"] != expected_kind:
        raise RegisterError(f"{folder.name}/state.toml: kind must be {expected_kind} for this folder")
    text_files = {p.name for p in folder.glob("*.md")}
    if not ({"statement.md", "card.md"} & text_files):
        raise RegisterError(f"{folder.name}: needs statement.md or card.md")
    return state


def status_rows(root: Path) -> list[str]:
    rows = []
    for folder in hypothesis_dirs(root):
        state = read_state(folder)
        matrices = []
        occurrence = []
        for path in sorted(folder.glob("matrix-*.md")):
            for match in _MATRIX.finditer(path.read_text(encoding="utf-8")):
                entry = f"{match.group(1)}: {match.group(2)}"
                # #236: an occurrence part grades what is observed, not a cause,
                # and is listed apart from the hypothesis verdicts.
                if names_occurrence(match.group(1)):
                    occurrence.append(entry)
                else:
                    matrices.append(entry)
        rounds = state.get("review_rounds")
        rows.append(
            " | ".join(
                [
                    state["id"],
                    state.get("cluster", "") or "-",
                    state["stage"],
                    ("; ".join(matrices) or "no matrix")
                    + (
                        " || occurrence, not cause: " + "; ".join(occurrence)
                        if occurrence
                        else ""
                    ),
                    state["next_action"] or "-",
                    state["blocked_on"] or "-",
                    "-" if rounds is None else str(rounds),
                ]
            )
        )
    return rows


def register_issues(root: Path) -> list[tuple[str, str, str]]:
    """(path, code, message) for a repository whose register is built from cards;
    empty when research/hypotheses/register.md does not exist."""
    if not (root / SOURCE_DIR / SKELETON).is_file():
        return []
    try:
        for folder in hypothesis_dirs(root):
            read_state(folder)
        text = build_text(root)
        for folder in hypothesis_dirs(root):
            if not re.search(rf"(?<![A-Z0-9-]){re.escape(folder.name)}(?![0-9])", text):
                raise RegisterError(f"{folder.name} does not appear in the built register")
    except RegisterError as error:
        return [(str(SOURCE_DIR), "hypothesis-cards", str(error))]
    target = root / REGISTER
    if not target.is_file() or target.read_text(encoding="utf-8") != text:
        return [(str(REGISTER), "hypothesis-register-stale",
                 "the register is generated: edit research/hypotheses/ and run "
                 "python3 tools/hypothesis_register.py build")]
    return []
