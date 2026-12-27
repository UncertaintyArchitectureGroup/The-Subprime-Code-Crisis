#!/usr/bin/env python3
"""Compare two blind strength ratings of matrix rows (#181, E6).

Each input is a Markdown file with a table whose header names at least the
columns ``Source ID``, ``Hypothesis`` and ``Strength`` (other columns, such as
``Reason``, are ignored). A row is identified by its Source ID and Hypothesis.
The tool reports the agreement rate, Cohen's kappa, every disagreement, and the
rows that only one rater rated; those count as unresolved, not as agreement.

With ``--direction`` it compares two blind labellings of row direction
instead (#236): the column is ``Direction`` and the values are ``Supports``,
``Consistent``, ``Not informative``, ``Weakens`` and ``Contradicts``. Until a
disagreement is resolved the label that prevails is the later one in that
order: ``Consistent`` over ``Supports``, ``Not informative`` over
``Consistent``, and a contrary label over all of them. The tables then also
need a ``Reason`` column: where both labellers gave the same direction and
different reasons, the row is reported as "reason differs" and stays
unresolved. No rule picks one of the two reason lists. An item of a ``Reason``
cell that is not a known code is reported as "unknown reason" and also leaves
the row unresolved; the known codes are ``—``, the ``Not informative`` codes,
``neighbour``, the measurement rivals and a hypothesis ID in one of the
register's forms. Whether a known code fits the row's direction is checked by
the repository validator on the matrix, not here.

Usage:
    python3 tools/rating_compare.py rater-a.md rater-b.md
    python3 tools/rating_compare.py rater-a.md rater-b.md --json
    python3 tools/rating_compare.py rater-a.md rater-b.md --direction

Exit status: 0 when every row agrees, 1 when any row disagrees, was rated by
only one rater or (with ``--direction``) differs in its reason or carries an
unknown reason item, 2 when a table cannot be read.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.repository_validator.evidence_matrix import (  # noqa: E402
    MEASUREMENT_CODES,
    NEIGHBOUR,
    NO_REASON,
    NOT_INFORMATIVE_CODES,
    hypothesis_ids,
)

LEVELS = ("Weak", "Moderate", "Strong")
REQUIRED = ("Source ID", "Hypothesis", "Strength")
# #236: direction labels, least cautious first; the later label prevails
# until a disagreement is resolved.
DIRECTION_LEVELS = ("Supports", "Consistent", "Not informative", "Weakens", "Contradicts")


class TableError(ValueError):
    pass


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def read_ratings(
    text: str, column: str = "Strength", levels: tuple[str, ...] | None = LEVELS
) -> dict[tuple[str, str], str]:
    """Ratings keyed by (Source ID, Hypothesis) from the first table with the
    required columns. With ``levels`` of ``None`` the cell is read as it is."""
    required = ("Source ID", "Hypothesis", column)
    lines = text.splitlines()
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|"):
            continue
        header = _cells(line)
        if not all(name in header for name in required):
            continue
        cols = {name: header.index(name) for name in required}
        ratings: dict[tuple[str, str], str] = {}
        for row in lines[index + 2:]:
            if not row.lstrip().startswith("|"):
                break
            cells = _cells(row)
            if len(cells) < len(header):
                raise TableError(f"short row: {row.strip()}")
            key = (cells[cols["Source ID"]].strip("`"), cells[cols["Hypothesis"]].strip("`"))
            value = cells[cols[column]].strip("`")
            if levels is not None and value not in levels:
                raise TableError(
                    f"{column.lower()} must be one of {', '.join(levels)}: {row.strip()}"
                )
            if key in ratings:
                raise TableError(f"duplicate row for {key[0]} / {key[1]}")
            ratings[key] = value
        if not ratings:
            raise TableError("rating table has no rows")
        return ratings
    raise TableError("no table with columns " + ", ".join(required))


def cohen_kappa(
    pairs: list[tuple[str, str]], levels: tuple[str, ...] = LEVELS
) -> float | None:
    """Unweighted Cohen's kappa; None when it is undefined (no pairs, or both
    raters used one and the same level throughout)."""
    n = len(pairs)
    if n == 0:
        return None
    observed = sum(1 for a, b in pairs if a == b) / n
    expected = sum(
        (sum(1 for a, _ in pairs if a == level) / n) * (sum(1 for _, b in pairs if b == level) / n)
        for level in levels
    )
    if expected == 1:
        return None
    return (observed - expected) / (1 - expected)


def compare(
    a: dict[tuple[str, str], str],
    b: dict[tuple[str, str], str],
    levels: tuple[str, ...] = LEVELS,
) -> dict:
    """For strengths the more cautious value is the lower level; for direction
    labels it is the later one in ``DIRECTION_LEVELS``."""
    pick = max if levels == DIRECTION_LEVELS else min
    both = sorted(set(a) & set(b))
    pairs = [(a[key], b[key]) for key in both]
    agreed = [key for key in both if a[key] == b[key]]
    disagreements = [
        {"source": key[0], "hypothesis": key[1], "rater_a": a[key], "rater_b": b[key],
         "cautious": pick(a[key], b[key], key=levels.index)}
        for key in both if a[key] != b[key]
    ]
    kappa = cohen_kappa(pairs, levels)
    return {
        "rated_by_both": len(both),
        "agreed": len(agreed),
        "agreement_rate": round(len(agreed) / len(both), 3) if both else None,
        "kappa": None if kappa is None else round(kappa, 3),
        "disagreements": disagreements,
        "only_rater_a": [list(key) for key in sorted(set(a) - set(b))],
        "only_rater_b": [list(key) for key in sorted(set(b) - set(a))],
    }


def reason_items(cell: str) -> list[str]:
    """The items of a ``Reason`` cell: split at commas, each without the white
    space and the code marks (backticks) around it."""
    return [item.strip().strip("`").strip() for item in cell.split(",")]


def reason_differences(
    a: dict[tuple[str, str], str],
    b: dict[tuple[str, str], str],
    reasons_a: dict[tuple[str, str], str],
    reasons_b: dict[tuple[str, str], str],
) -> list[dict]:
    """Rows on which both labellers gave the same direction and different
    ``Reason`` cells (#236). A cell is compared as a set of comma-separated
    items. No rule picks one of them: the difference is reported as open."""

    def items(cell: str) -> list[str]:
        return sorted({item for item in reason_items(cell) if item})

    out = []
    for key in sorted(set(a) & set(b)):
        if a[key] != b[key] or key not in reasons_a or key not in reasons_b:
            continue
        left, right = items(reasons_a[key]), items(reasons_b[key])
        if left != right:
            out.append(
                {"source": key[0], "hypothesis": key[1], "direction": a[key],
                 "rater_a": ", ".join(left), "rater_b": ", ".join(right)}
            )
    return out


def is_known_reason(item: str) -> bool:
    """Whether one item of a ``Reason`` cell is a code the rules define (#236):
    ``—``, a ``Not informative`` code, ``neighbour``, a measurement rival or a
    hypothesis ID in one of the register's forms. The lists are the
    validator's own, so the two cannot drift apart."""
    return (
        item == NO_REASON
        or item == NEIGHBOUR
        or item in NOT_INFORMATIVE_CODES
        or item in MEASUREMENT_CODES
        or hypothesis_ids(item) == [item]
    )


def unknown_reasons(
    reasons_a: dict[tuple[str, str], str],
    reasons_b: dict[tuple[str, str], str],
) -> list[dict]:
    """Items of either labeller's ``Reason`` cells that are not a known code
    (#236). An empty cell is reported as an empty item. Whether a known code
    fits the direction of its row is not checked here."""
    out = []
    for rater, reasons in (("A", reasons_a), ("B", reasons_b)):
        for key in sorted(reasons):
            cell = reasons[key].strip()
            items = reason_items(cell) if cell else [""]
            unknown = [item for item in items if not is_known_reason(item)]
            if unknown:
                out.append(
                    {"source": key[0], "hypothesis": key[1], "rater": rater,
                     "items": unknown}
                )
    return out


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
    for item in result.get("reason_differences", []):
        out.append(
            f"  reason differs: {item['source']} / {item['hypothesis']} ({item['direction']}): "
            f"A {item['rater_a']}, B {item['rater_b']} (unresolved)"
        )
    for item in result.get("unknown_reasons", []):
        shown = ", ".join(repr(value) for value in item["items"])
        out.append(
            f"  unknown reason: {item['source']} / {item['hypothesis']} "
            f"(rater {item['rater']}): {shown} is not a known code (unresolved)"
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
    parser.add_argument(
        "--direction", action="store_true",
        help="compare the Direction column of two blind labellings (#236)",
    )
    args = parser.parse_args(argv)
    column, levels = ("Direction", DIRECTION_LEVELS) if args.direction else ("Strength", LEVELS)
    try:
        a = read_ratings(args.rater_a.read_text(encoding="utf-8"), column, levels)
        b = read_ratings(args.rater_b.read_text(encoding="utf-8"), column, levels)
    except (OSError, TableError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    result = compare(a, b, levels)
    if args.direction:
        try:
            reasons_a = read_ratings(args.rater_a.read_text(encoding="utf-8"), "Reason", None)
            reasons_b = read_ratings(args.rater_b.read_text(encoding="utf-8"), "Reason", None)
        except TableError as error:
            print(f"error: {error}", file=sys.stderr)
            return 2
        result["reason_differences"] = reason_differences(a, b, reasons_a, reasons_b)
        result["unknown_reasons"] = unknown_reasons(reasons_a, reasons_b)
    print(json.dumps(result, indent=2) if args.json else render(result))
    if (
        result["disagreements"] or result["only_rater_a"] or result["only_rater_b"]
        or result.get("reason_differences") or result.get("unknown_reasons")
    ):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
