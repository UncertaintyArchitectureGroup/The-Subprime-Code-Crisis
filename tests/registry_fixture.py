"""Synthetic Source Registry for tests that must not depend on live states."""

from __future__ import annotations

HEADER = (
    "| ID | Source | Evidence review | Integration audit | Last verified "
    "| Can support | Current use |\n"
    "| --- | --- | --- | --- | --- | --- | --- |\n"
)
SECTIONS = (
    ("Primary empirical research", "P-2026-01", "primary"),
    ("Primary documentary sources", "D-2026-01", "documentary"),
    ("Secondary evidence and industry context", "S-2026-01", "secondary"),
    ("Theory and methodology", "M-2026-01", "methodology"),
)
TARGET_ID = "S-2026-01"


def registry_text(
    states: dict[str, tuple[str, str]] | None = None,
    current_use: dict[str, str] | None = None,
) -> str:
    """Return a parseable registry with one row per required section.

    ``states`` maps a Source ID to ``(Integration audit, Last verified)``.
    Rows default to ``Verified`` on 2026-10-24, except the target, which
    defaults to ``Needs re-verification`` and ``—``. ``current_use`` maps a
    Source ID to its Current use cell; the default is ```README.md```.
    """
    current_use = dict(current_use or {})
    states = dict(states or {})
    states.setdefault(TARGET_ID, ("Needs re-verification", "—"))
    text = "# Source Registry\n\n"
    for heading, source_id, directory in SECTIONS:
        audit, verified = states.get(source_id, ("Verified", "2026-10-24"))
        text += (
            f"## {heading}\n\n"
            + HEADER
            + f"| **{source_id}** | Example {source_id} | "
            f"[Reviewed brief]({directory}/example.md) | {audit} | {verified} | "
            f"Example claim | {current_use.get(source_id, '`README.md`')} |\n\n"
        )
    return text + "## Datasets\n\n" + HEADER + "\n"
