#!/usr/bin/env python3
"""Build the hypothesis register from per-hypothesis cards (#181).

The register `report/appendices/mechanism-hypotheses.md` is generated. Its
sources live under `research/hypotheses/`:

- `register.md`: the skeleton (thesis, assessment contract, competing
  explanations, evidence, system model, ...) with include lines;
- `nodes/<NODE>.md`: one SDLC node section (boundary, outcomes table, shared
  assessment history, verdicts by function), with include lines;
- `<ID>/`: one folder per hypothesis ID with `state.toml` and its text:
  `statement.md` (node hypotheses), `card.md` (premise, alternative and
  cross-cutting hypotheses) and `matrix-<part>.md` (each evidence matrix with its
  assessment and record lines).

An include line is exactly `<!-- include: <path relative to research/hypotheses> -->`
on a line of its own; it is replaced by the file's text without its final
newline. Includes nest. Every file under `research/hypotheses/` except
`state.toml` and `README.md` is included exactly once.

Usage:
    python3 tools/hypothesis_register.py build      # write the register
    python3 tools/hypothesis_register.py check      # exit 1 if the register is stale
    python3 tools/hypothesis_register.py status     # one line per hypothesis
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.repository_validator.hypothesis_cards import (  # noqa: E402
    REGISTER,
    RegisterError,
    build_text,
    hypothesis_dirs,
    read_state,
    status_rows,
)

ROOT = Path(__file__).resolve().parents[1]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("command", choices=("build", "check", "status"))
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        for folder in hypothesis_dirs(args.root):
            read_state(folder)
        if args.command == "status":
            print("ID | cluster | stage | matrices and verdicts | next action | blocked on | review rounds")
            print("\n".join(status_rows(args.root)))
            return 0
        text = build_text(args.root)
    except RegisterError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    target = args.root / REGISTER
    if args.command == "build":
        target.write_text(text, encoding="utf-8")
        print(f"wrote {REGISTER}")
        return 0
    if target.read_text(encoding="utf-8") != text:
        print(f"{REGISTER} is stale: edit research/hypotheses/ and run "
              "python3 tools/hypothesis_register.py build", file=sys.stderr)
        return 1
    print(f"{REGISTER} matches research/hypotheses/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
