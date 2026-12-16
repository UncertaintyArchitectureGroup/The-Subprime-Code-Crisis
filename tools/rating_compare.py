#!/usr/bin/env python3
"""Compare two blind strength ratings of matrix rows (#181, E6).

Each input is a Markdown file with a table whose header names at least the
columns ``Source ID``, ``Hypothesis`` and ``Strength`` (other columns, such as
``Reason``, are ignored). A row is identified by its Source ID and Hypothesis.
The tool reports the agreement rate, Cohen's kappa, every disagreement, and the
rows that only one rater rated; those count as unresolved, not as agreement.

Usage:
    python3 tools/rating_compare.py rater-a.md rater-b.md
    python3 tools/rating_compare.py rater-a.md rater-b.md --json

Exit status: 0 when every row agrees, 1 when any row disagrees or was rated by
only one rater, 2 when a table cannot be read.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

LEVELS = ("Weak", "Moderate", "Strong")
REQUIRED = ("Source ID", "Hypothesis", "Strength")


class TableError(ValueError):
    pass


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def read_ratings(text: str) -> dict[tuple[str, str], str]:
    """Ratings keyed by (Source ID, Hypothesis) from the first table with the
    required columns."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        header = _cells(line)
        if not all(name in header for name in REQUIRED):
            continue
        cols = {name: header.index(name) for name in REQUIRED}
        ratings: dict[tuple[str, str], str] = {}
        for row in lines[index + 2:]:
            if not row.lstrip().startswith("|"):
                break
            cells = _cells(row)
            if len(cells) < len(header):
                raise TableError(f"short row: {row.strip()}")
            key = (cells[cols["Source ID"]].strip("`"), cells[cols["Hypothesis"]].strip("`"))
            value = cells[cols["Strength"]].strip("`")
            if value not in LEVELS:
                raise TableError(f"strength must be one of {', '.join(LEVELS)}: {row.strip()}")
            if key in ratings:
                raise TableError(f"duplicate row for {key[0]} / {key[1]}")
            ratings[key] = value
        if not ratings:
            raise TableError("rating table has no rows")
        return ratings
    raise TableError("no table with columns " + ", ".join(REQUIRED))


def cohen_kappa(pairs: list[tuple[str, str]]) -> float | None:
    """Unweighted Cohen's kappa; None when it is undefined (no pairs, or both
    raters used one and the same level throughout)."""
    n = len(pairs)
    if n == 0:
        return None
    observed = sum(1 for a, b in pairs if a == b) / n
    expected = sum(
        (sum(1 for a, _ in pairs if a == level) / n) * (sum(1 for _, b in pairs if b == level) / n)
        for level in LEVELS
    )
    if expected == 1:
        return None
    return (observed - expected) / (1 - expected)


def compare(a: dict[tuple[str, str], str], b: dict[tuple[str, str], str]) -> dict:
    both = sorted(set(a) & set(b))
    pairs = [(a[key], b[key]) for key in both]
    agreed = [key for key in both if a[key] == b[key]]
    disagreements = [
        {"source": key[0], "hypothesis": key[1], "rater_a": a[key], "rater_b": b[key],
         "cautious": min(a[key], b[key], key=LEVELS.index)}
        for key in both if a[key] != b[key]
    ]
    kappa = cohen_kappa(pairs)
    return {
        "rated_by_both": len(both),
        "agreed": len(agreed),
        "agreement_rate": round(len(agreed) / len(both), 3) if both else None,
        "kappa": None if kappa is None else round(kappa, 3),
        "disagreements": disagreements,
        "only_rater_a": [list(key) for key in sorted(set(a) - set(b))],
        "only_rater_b": [list(key) for key in sorted(set(b) - set(a))],
    }


def render(result: dict) -> str:
    rate = result["agreement_rate"]
    out = [
        f"Rated by both: {result['rated_by_both']}; agreed: {result['agreed']}"
        + (f" ({rate:.1%})" if rate is not None else ""),
        "Cohen's kappa: " + ("undefined" if result["kappa"] is None else f"{result['kappa']:.3f}"),
    ]
    for item in result["disagreements"]:
        out.append(
            f"  disagree: {item['source']} / {item['hypothesis']}: A {item['rater_a']}, "
            f"B {item['rater_b']} (more cautious: {item['cautious']}, applies until resolved)"
        )
    for side in ("a", "b"):
        for source, hypothesis in result[f"only_rater_{side}"]:
            out.append(f"  only rater {side.upper()}: {source} / {hypothesis} (unresolved)")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("rater_a", type=Path)
    parser.add_argument("rater_b", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        a = read_ratings(args.rater_a.read_text(encoding="utf-8"))
        b = read_ratings(args.rater_b.read_text(encoding="utf-8"))
    except (OSError, TableError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    result = compare(a, b)
    print(json.dumps(result, indent=2) if args.json else render(result))
    if result["disagreements"] or result["only_rater_a"] or result["only_rater_b"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
