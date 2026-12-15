#!/usr/bin/env python3
"""Check a brief's verbatim quotes and numbers against the original's text (#181, E7).

The original's text lives in a local cache outside the repository (copyright);
the repository keeps only the locator and, where recorded, a hash. This tool
reads one brief and one plain-text copy of the original and reports, for every
quoted passage and every number in the checked sections, whether it occurs in
the original after normalisation.

A missing original is reported as ``not checked``, never as a pass. A quote
that is not found is a finding (exit status 1). A number that is not found is
listed for a manual check: briefs legitimately round, convert or read numbers
from figures, so a missing number is not by itself an error unless
``--strict-numbers`` is given.

Usage:
    python3 tools/claim_check.py evidence/primary/<brief>.md --source /path/to/original.txt
    python3 tools/claim_check.py <brief> --source <text> --sections "Directly observed findings"
    python3 tools/claim_check.py <brief> --source <text> --json

Plain text only: extract a PDF or HTML original to text first (for example
``pdftotext -layout``), and keep that file outside the repository.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path

# By default every `##` section of the brief that reports the source is checked,
# whatever its heading (briefs use many variants: "Directly observed findings",
# "Research question, design and observed findings", "Reported results and exact
# locator", ...). Order of the rules, first match wins:
# 1. A heading that names repository work is skipped: repository use, checkpoints,
#    integration, traces, review, audit, citation and access, derived calculations.
# 2. A heading that names findings, results, estimates, design or method is read,
#    even when it is marked "(history)".
# 3. Other history and access headings are skipped; everything else is read.
# The report lists the headings it read; `--sections` replaces this selection.
DEFAULT_SECTIONS: tuple[str, ...] = ()
_REPOSITORY_RE = re.compile(
    r"\buses?\b|checkpoint|integration|trace|adopted|^derived|repository|reconciliation|"
    r"review|audit|verification|proposal|reset|disposition|pending|ledger|citation|"
    r"bibliograph|acquisition|placement|locations|hypothesis cards|^what .*not establish|withdrawal|proposed application|"
    r"current state|calculations and interpretations|^flow [a-e]\b|\bastra\b|\bsol\b",
    re.I,
)
_SOURCE_RE = re.compile(r"finding|result|estimate|published|observ|design|method|question|population|"
                        r"documented|source-author|figures|content|retelling|statement|states", re.I)
_OTHER_SKIP_RE = re.compile(r"history|access", re.I)


def heading_in_scope(heading: str, sections: tuple[str, ...]) -> bool:
    if sections:
        return any(heading.startswith(name) for name in sections)
    if _REPOSITORY_RE.search(heading):
        return False
    if _SOURCE_RE.search(heading):
        return True
    return not _OTHER_SKIP_RE.search(heading)
MIN_QUOTE_WORDS = 4

# Straight or curly double quotes around at least one character, on one line or
# across a soft line break inside a paragraph.
_QUOTE_RE = re.compile(r"[\"“”]([^\"“”]+?)[\"“”]", re.S)
# Numbers: optional sign, digits with optional thousands separators and decimals,
# optional percent sign. Years and section numbers are filtered later.
_NUMBER_RE = re.compile(r"(?<![\w.])[-−–]?\d{1,3}(?:[,   ]\d{3})+(?:\.\d+)?%?|(?<![\w.])[-−–]?\d+(?:[.,]\d+)?%?")
_SECTION_RE = re.compile(r"^(#{2,3})\s+(.*?)\s*$")


@dataclass
class Item:
    kind: str  # "quote" or "number"
    text: str
    line: int
    status: str  # "found", "not found", "not checked", "skipped"
    note: str = ""


def normalise(text: str) -> str:
    """Normalise text for matching: Unicode compatibility forms, quotes, dashes,
    hyphenation at line ends, whitespace, case."""
    text = unicodedata.normalize("NFKC", text)
    text = re.sub("[\u00ad\u200b\u200c\u200d\u2060\ufeff]", "", text)  # soft hyphen, zero-width
    text = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", text)  # hyphenation across lines
    for a, b in (("“", '"'), ("”", '"'), ("„", '"'), ("‘", "'"), ("’", "'"),
                 ("–", "-"), ("—", "-"), ("−", "-"), (" ", " "), (" ", " "), (" ", " ")):
        text = text.replace(a, b)
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"\s*([=<>\u2264\u2265])\s*", r"\1", text)  # "p < 0.001" == "p<0.001"
    text = re.sub(r"(\d) %", r"\1%", text)  # "63.5 %" == "63.5%"
    return text.strip().lower()


def number_variants(token: str) -> set[str]:
    """Spellings under which a number may appear in an original: 281.3% and
    281,3 %; 1,234 and 1 234 and 1234; a leading minus as hyphen or U+2212."""
    raw = token.strip()
    percent = raw.endswith("%")
    core = raw[:-1] if percent else raw
    sign = ""
    if core[:1] in "-−–":
        sign, core = "-", core[1:]
    digits = re.sub(r"[,   ](?=\d{3}\b)", "", core)  # drop thousands separators
    variants = {digits}
    if "." in digits:
        variants.add(digits.replace(".", ","))
    if re.fullmatch(r"\d{4,}", digits):
        groups = f"{int(digits):,}"
        variants.update({groups, groups.replace(",", " ")})
    out: set[str] = set()
    for value in variants:
        for prefix in ({sign} if not sign else {"-", sign}):
            base = prefix + value
            out.add(base)
            if percent:
                out.update({base + "%", base + " %", base + " percent"})
    return {normalise(v) for v in out}


def _is_context_number(token: str, line: str, start: int) -> bool:
    """Numbers that are not findings: years, section and figure numbers, list
    markers, version numbers, Source IDs and dates."""
    plain = token.rstrip("%")
    before = line[max(0, start - 12):start]
    if re.fullmatch(r"(19|20)\d\d", plain):
        return True
    if re.search(r"(§|Section|Table|Figure|Fig\.|Appendix|App\.|RQ|v|version|arXiv:|P-|D-|S-)\s*$", before, re.I):
        return True
    if re.match(r"\d{4}-\d{2}", line[start:start + 7]):
        return True
    return False


def extract(brief_text: str, sections: tuple[str, ...]) -> tuple[list[Item], list[Item], list[str]]:
    """Quotes, numbers and the checked headings of a brief (named sections, or
    by default every section that reports the source)."""
    checked: list[str] = []
    lines = brief_text.splitlines()
    in_scope = False
    chunks: list[tuple[int, str]] = []
    for number, line in enumerate(lines, start=1):
        match = _SECTION_RE.match(line)
        if match:
            # Only `##` headings set the scope; a `###` stays in its parent's.
            if len(match.group(1)) == 2:
                in_scope = heading_in_scope(match.group(2), sections)
                if in_scope:
                    checked.append(match.group(2))
            continue
        if in_scope:
            chunks.append((number, line))

    quotes: list[Item] = []
    numbers: list[Item] = []
    # Quotes may wrap across lines inside a paragraph: scan paragraph text.
    paragraph: list[tuple[int, str]] = []

    def flush() -> None:
        if not paragraph:
            return
        text = "\n".join(part for _, part in paragraph)
        first = paragraph[0][0]
        for match in _QUOTE_RE.finditer(text):
            inner = " ".join(match.group(1).split())
            words = len(inner.split())
            item_line = first + text[: match.start()].count("\n")
            if words < MIN_QUOTE_WORDS:
                continue
            quotes.append(Item("quote", inner, item_line, "pending"))
        paragraph.clear()

    for number, line in chunks:
        if not line.strip():
            flush()
            continue
        if line.lstrip().startswith(("- ", "* ")) and paragraph:
            flush()
        paragraph.append((number, line))
        # Numbers outside quotes (quoted numbers are checked with their quote).
        unquoted = _QUOTE_RE.sub(lambda m: " " * len(m.group(0)), line)
        unquoted = re.sub(r"\[[^\]]*\]\([^)]*\)", lambda m: " " * len(m.group(0)), unquoted)  # links
        unquoted = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), unquoted)  # code spans
        for match in _NUMBER_RE.finditer(unquoted):
            token = match.group(0).strip()
            if _is_context_number(token, unquoted, match.start()):
                continue
            if re.fullmatch(r"\s*(?:[-*]\s+)?", unquoted[: match.start()]) and unquoted[match.end(): match.end() + 1] in ".)":
                continue  # list markers: "1." or "2)" at the start of a line
            numbers.append(Item("number", token, number, "pending"))
    flush()
    return quotes, numbers, checked


def check(brief_path: Path, source_path: Path | None, sections: tuple[str, ...]) -> dict:
    brief_text = brief_path.read_text(encoding="utf-8")
    quotes, numbers, checked = extract(brief_text, sections)
    result: dict = {"brief": str(brief_path), "sections": checked, "source": None, "sha256": None}
    if not checked:
        result["no_sections"] = True
    if not checked or source_path is None or not source_path.is_file():
        note = "original text not available"
        if not checked:
            note = "no section of the brief was in scope"
        elif source_path is not None and not source_path.is_file():
            note = f"source file not found: {source_path}"
            result["source_missing"] = str(source_path)
        for item in quotes + numbers:
            item.status = "not checked"
            item.note = note
        result["items"] = [asdict(item) for item in quotes + numbers]
        result["summary"] = _summary(quotes, numbers)
        return result
    raw = source_path.read_bytes()
    result["source"] = str(source_path)
    result["sha256"] = hashlib.sha256(raw).hexdigest()
    haystack = normalise(raw.decode("utf-8", errors="replace"))
    for item in quotes:
        needle = normalise(item.text).rstrip(".,;:")
        # An ellipsis in a brief quote marks an omission: every part must occur.
        parts = [part.strip() for part in re.split(r"\s*(?:\.\.\.|…)\s*", needle) if part.strip()]
        missing = [part for part in parts if part not in haystack]
        item.status = "found" if not missing else "not found"
        if missing and len(parts) > 1:
            item.note = "missing part: " + missing[0][:80]
    for item in numbers:
        variants = number_variants(item.text)
        found = any(re.search(r"(?<![\d.,])" + re.escape(v) + r"(?!\d|[.,]\d)", haystack) for v in variants)
        item.status = "found" if found else "not found"
        if not found:
            item.note = "check by hand (rounded, converted or read from a figure?)"
    result["items"] = [asdict(item) for item in quotes + numbers]
    result["summary"] = _summary(quotes, numbers)
    return result


def _summary(quotes: list[Item], numbers: list[Item]) -> dict:
    def count(items: list[Item], status: str) -> int:
        return sum(1 for item in items if item.status == status)

    return {
        "quotes": {s: count(quotes, s) for s in ("found", "not found", "not checked")},
        "numbers": {s: count(numbers, s) for s in ("found", "not found", "not checked")},
    }


def render(result: dict) -> str:
    out = [f"Brief: {result['brief']}"]
    out.append("Sections checked: " + ("; ".join(result["sections"]) or "none — nothing was checked (this is not a pass)"))
    if result["source"]:
        out.append(f"Original text: {result['source']} (SHA-256 {result['sha256']})")
    else:
        missing = result.get("source_missing")
        reason = f"source file not found: {missing}" if missing else "not available"
        out.append(f"Original text: {reason} — nothing was checked (this is not a pass)")
    s = result["summary"]
    out.append(
        "Quotes: {found} found, {nf} not found, {nc} not checked".format(
            found=s["quotes"]["found"], nf=s["quotes"]["not found"], nc=s["quotes"]["not checked"]
        )
    )
    out.append(
        "Numbers: {found} found, {nf} not found, {nc} not checked".format(
            found=s["numbers"]["found"], nf=s["numbers"]["not found"], nc=s["numbers"]["not checked"]
        )
    )
    for item in result["items"]:
        if item["status"] == "found":
            continue
        text = item["text"] if len(item["text"]) <= 90 else item["text"][:87] + "..."
        note = f" — {item['note']}" if item["note"] else ""
        out.append(f"  line {item['line']}: {item['kind']} {item['status']}: {text}{note}")
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("brief", type=Path)
    parser.add_argument("--source", type=Path, help="plain-text copy of the original, kept outside the repository")
    parser.add_argument("--sections", action="append", help="brief section heading to check (repeatable)")
    parser.add_argument("--strict-numbers", action="store_true", help="a number not found also fails")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    sections = tuple(args.sections) if args.sections else DEFAULT_SECTIONS
    result = check(args.brief, args.source, sections)
    print(json.dumps(result, ensure_ascii=False, indent=2) if args.json else render(result))
    summary = result["summary"]
    if result["source"] is None:
        return 2
    if summary["quotes"]["not found"]:
        return 1
    if args.strict_numbers and summary["numbers"]["not found"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
