# Issue #236: five small rule fixes and the script for the labellers' copies — independent review 1, part B (the script and its tests)

- **Reviewer:** independent reviewer (role `.claude/agents/independent-reviewer.md`), model `claude-sonnet-5-6`. I am a Claude-family model.
- **Author:** `claude-fable-5-2`. **Date:** 2026-12-27.
- **Reviewed head:** `ad0fb6af98fd80355f02ff2c9eed71e352f6c9c2`. **Base:** `066d32de83259826c1f8b2527c1e1d9f15c1d9e6`.
- **Scope (part B):** `tools/labelling_copies.py`, `tests/test_labelling_copies.py`, the tool's top-of-file documentation, and the section "The script" of `governance/reviews/issue-236-2026-12-27-rule-fixes-implementation.md`.

**Outcome: Corrections required.**

## Start-of-work declaration

Role: independent-reviewer, read-only.

- **Read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `governance/independent-review.md`, the two named sections of `hypothesis-evaluation.md`, the named `templates.md` sections, the tool, the tests, the implementation record and the three pre-registration records.
- **Read in part:** `derived_verdict.py` and `evidence_matrix.py`, only the parts named in the task.
- **Not read:** `evidence/README.md` and `SOURCES.md` in full. No source's use or status is in scope.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m unittest tests.test_labelling_copies` (3.11, 3.12, 3.13) | 44 tests OK. The JSON report on all evidence files is byte-identical on the three versions |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | head 415 OK; base (from `git archive`) 371 OK |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| Repository Gate against the base | passed |
| RI `verify` | fresh |

A hash of every worktree file is the same before and after (`741881e5…`). One of my runs left an ignored `tools/__pycache__/repository_gate…pyc`; I removed it. All scratch work is in `/tmp/rvB-scratch`.

## Material findings

In the inputs below, "record" means a file under `governance/reviews/` with the ten fields as `- Name: x.` items, and "brief" means a file under `evidence/`.

### M1. Parts of a field can be removed (promise ii; documentation false)

`_field_end`, lines 408-434. Each of these ends with status 0 and removes the listed text:

- **A table nested in a field item.** The record has `- Prediction: per part:`, a blank line, then an indented table with the row `  | premise | the volume rises by a fifth |`. The list removes `the volume rises by a fifth`. The copy reads `  | premise | [passage removed] |`.
- **A wrapped line that starts like a list number.** `- Prediction: the volume rises over month` / `12. The size is a fifth.`, removing `The size is a fifth.`
- **A `#` line inside a fence in a field item.** `- Falsifier: as computed:`, then an indented fence holding `# comment line` and `ratio stays flat`, removing `ratio stays flat`.

This contradicts "with the items nested under it and, after a blank line, whatever is indented under its list item".

**Fix** (prototyped together with M2 and M3: 44 tests pass, field counts of the three real records unchanged at 60, 30, 15):

- Delete `and not _NEXT_UNIT.match(lines[following])` (line 423).
- Replace lines 428-432 with:
```python
        if own and _indent(body) > depth:
            end += 1  # whatever is indented under the item belongs to it
            continue
        if _NEXT_UNIT.match(lines[end]):
            break
        item = _ITEM.match(body)
        if item and len(item.group("indent")) <= depth:
            number = re.match(r"[ \t]*([0-9]+)[.)]", body)
            # A wrapped line such as "12. The ..." does not start a list.
            if _FIELD_START.match(lines[end]) or not number or number.group(1) == "1" or own.group(0).strip()[0].isdigit():
                break
```
- Guard the last condition with `own and` (a paragraph field has `own = None`).
- Add the three inputs as tests.

### M2. A field name in another letter case is not protected (promise ii; documentation false)

`_FIELD_START` (lines 200-205) is case-sensitive and takes 1-3 digits. The validator's `_WRITTEN_BEFORE_RE` is `re.IGNORECASE` and takes `[0-9]+`.

**Input:** a record with all ten fields, plus `- written before assessing: retrospective: results already seen, the row was expected strong.` Removing the text after the colon gives status 0.

This makes two statements false: "these are the forms in which the validator reads the field" (lines 62) and "The forms are those…" (lines 198-199).

**Fix:**
- Pass `re.IGNORECASE`.
- Use `[0-9]+`.
- Name the region by `{n.casefold(): n for n in CORE_FIELDS + OCCURRENCE_FIELDS}[match.group(1).casefold()]`.
- Add a test.
- Apply only together with M3, because it widens M3.

### M3. A wrapped line of ordinary text is taken for a field, and its labels pass (promise iii)

`field_regions` (lines 477-484) applies `_FIELD_START` to every line.

**Input**, under `## Post hoc changes`:
```
- 2026-01-02: the labels changed as follows, see the
  Falsifier: P-2026-01 `Weakens` / `Strong`.
```
The list removes nothing. Status 0, "2 in fields". The same happens with a wrapped `  Prediction, so it was expected to read `Supports` / `Moderate`: see the record.`, and with a `Prediction:` line inside a code fence.

The line is not "a list item, a paragraph or a table row that begins with a field name". The only signs in the report are "in a field, line N" and the note on unequal counts.

**Fix:**
- Accept a match only when the line starts a unit.
- Call it as `if not match or not _starts_unit(lines, index):`.
- Skip lines inside fenced blocks, using the fence state that `headings()` already computes.
- Add tests for both inputs.

```python
def _starts_unit(lines, index):
    body = _QUOTE.sub("", lines[index], count=1)
    if _ITEM.match(body) or body.lstrip().startswith("|") or index == 0:
        return True
    before = _QUOTE.sub("", lines[index - 1], count=1)
    return not before.strip() or bool(_HEADING.match(before.rstrip("\r\n"))) or before.lstrip().startswith("|")
```

A list item that itself begins "Prediction (…): …" is still a field, as the record describes. See the matters for the maintainer.

### M4. Labels outside the fields pass with status 0 (promise iii)

**(a) Code spans are paired across the whole file** (line 190, `_CODE_SPAN`).
- **Removal case.** The brief is `The cell read `Weakens` there.` / blank / `It stays `neighbour, ALT-3` as before.` The list removes ``read `Weakens``, which takes one backtick. Status 0 and a copy is written; the later `neighbour` is not seen.
- **Stray backtick.** `A stray ` mark.` earlier in the file does the same with nothing removed.
- **Double backticks.** ``` ``neighbour, ALT-3`` ``` also passes.

**Fix** (tested on these inputs; it gives the same `neighbour` count as now on every real evidence file and record):
```python
_CODE_SPAN = re.compile(r"(?<!`)(`+)(?!`)((?:(?!\r?\n[ \t>]*\r?\n).)+?)(?<!`)\1(?!`)", re.DOTALL)
```
- Use `group(2)` and `start(2)`.
- Run the `neighbour` search on the **source** and carry the hits into the copy with `_left` and `moved`, as for cells.
- Also count `neighbour` inside fenced blocks that hold blank lines.

**(b) A label broken across quoted lines** is neither stopped on nor listed. `> The row is Cannot` / `> distinguish.` and `and Not` / `> informative.` give status 0.

**Fix:** in `_LABEL`, `PROSE_TERMS` and `passage_pattern`, replace `\s+` with `(?:[ \t]*\r?\n[ \t>]*|\s)+`. No real file has this today.

### M5. A listed section is not removed whole, and the run ends with status 0 (promise i)

Both inputs use `remove_sections = ["Cards"]`.

- **Tilde fence with a backtick in its info string** (valid CommonMark). `## Cards`, then `~~~ `py``, `# comment`, `~~~`, then `REV-1 is expected to gain ground; strength high.` The copy keeps everything from `# comment` on, including that sentence.
- **Heading inside an HTML comment.** `<!--` / `## old` / `-->` ends the section early.

No real file has either today.

**Fix:**
- In `headings()`, apply the "closed on its own line" test to backtick fences only: `if mark.group(1)[0] == "~" or "`" not in line[mark.end():]:`.
- Do not read headings between `<!--` and `-->`.
- Add both tests.

### M6. Some errors end with status 1, which means "a label is left"

Each of these ends in a traceback:

| Input | Where it fails |
| --- | --- |
| `path = "evidence/primary/x\u0000.md"` | `ValueError` |
| `--out` with a 300-character name (3.13) | `OSError` from `out.exists()`, line 781 |
| A symlink loop as a listed file (3.11, the repository's floor) | `RuntimeError` from `resolve()` |

**Fix:**
- In `build`, add `except ListError: raise` before `except (OSError, ValueError, RuntimeError)`.
- In `write_copies`, put `resolve`, `exists` and `iterdir` inside a `try` with the same exceptions, converted to `ListError`.

### M7. Stated behaviours that no test would catch

Each mutation below passes all 44 tests.

| Behaviour | Surviving change | Test to add |
| --- | --- | --- |
| `keep` is matched "in the same way as `remove`", including the count | line 668 → `len(spans) < 1` | a keep found twice with `occurrences` 1 raises |
| `--out` is outside the repository | line 778 `out.resolve()` → `out.absolute()`; a link or `..` into the repository would then be written | `--out` through a symlink into `root` gives 2, nothing written |
| "not informative" is listed in running text | line 231 pattern disabled | assert it in the prose test |
| The template field "AI-use indicator in those settings" is found | line 203 tail removed | assert all 15 field names on the occurrence record |
| Any one of the ten fields missing is refused | line 486 → `CORE_FIELDS[:4]` | loop over all ten |
| A file that cannot be read gives 2 | lines 752 and 865, `UnicodeError` dropped | a non-UTF-8 brief and list |

### M8. A wrong number in the record

"once in each of **13** briefs" should be **15**. There are 13 "Strength if used: …" briefs. Bain and Patzak also have "Strength if used in a matrix: weak context". The version at `ef38614` neither stopped on nor listed any of the 15; I checked by running its `label_hits` and `prose_hits`.

**Replace with:** `Second, the sentence "Strength if used: weak" and its like (in two briefs "Strength if used in a matrix: weak context"), once in each of 15 briefs, …`

### M9. "Where a verdict is named" is false for bold or plain `Open`

`_VERDICT` matches only `` `Open` ``. "remains **Open**" is neither stopped on nor listed (`2026-ai-impacts-skill-formation.md:261`; `2026-chen-stratton-firm-production.md:1167`, twice). The claim is in the docstring (line 96) and the record.

**Fix:** append ``|\*\*Open\*\*|\bremains?\s+Open\b`` to `_VERDICT`, and add a test.

## Non-material points

1. **A "Judgment" column is not a label column.** Two briefs (P-2026-12; `2026-working-with-ai-agents…`) use it for directions. 17 of its cells stop the run; 20 `Not applicable` cells are only listed. **Fix:** add `"Judgment"` to `LABEL_COLUMNS`, the docstring, the record's "five column headings" (becomes six), the CHANGELOG and the test.
2. **"support" as a noun is missed.** "some support to ALT-5" (`2024-asam…:549`) and "the support is for" (`2026-he…:1058`). **Fix:** add `\bsupport\s+to\b|\b(?:some|the)\s+support\b` to the "supports" pattern.
3. **Misleading error for overlapping keeps.** A second keep over a label the first already covers is refused with "holds no label outside a field". **Fix:** mark every covering keep as used, or say "holds no label that an earlier keep does not cover".
4. **The report is thin for reviewing a list.**
   - A kept label gives the term, line, keep number and reason, but not the keep's text or an excerpt. One word with `occurrences = 3` kept real row labels (`HUM-3: Supports / Weak`) with reason "x".
   - Removals carry no excerpt.
   - A named field section with no label inside is not named in the summary.
   - **Fix:** add `text` and `excerpt` to `kept`, an `excerpt` of the source to `removed`, and print `field section named by the list: <name>`.
5. **`field_sections` is unrestricted.** Naming a record's H1 title makes the whole file a field; status 0. **Fix:** refuse a level-1 heading and a section that holds a template field. Neither real section holds one.
6. **Symlinks.** `evidence/primary/link.md` pointing to a record is treated as a brief, so a field can be removed from that copy. One file can also be listed twice through a linked directory. **Fix:** in `build`, refuse when `target != repository / entry.path`. The repository has no links today.
7. **A write failure leaves partial copies.** With a file-size limit, the first copy and a truncated second one remain (status 2). **Fix:** write into a temporary directory beside `--out` and rename, or delete what was written.
8. **The docstring's status-2 list is incomplete.** Add: a record missing a template field, the marker already in a file, a keep not found as stated or covering no label, nested listed sections, and copy fields that differ.
9. **A test contradicts the documentation.** `test_the_records_of_this_repository_have_the_template_fields` requires equal counts, but the docstring says a dated entry may restate some fields only. Step 4 adds entries to these records. **Fix:** replace the equality with `for name in CORE_FIELDS: self.assertIn(name, names)` plus minimum counts.
10. **`version = 1.0` is accepted.** **Fix:** `if type(version) is not int or version != FORMAT_VERSION`.
11. **"no file has one today" (hyphen).** By the tool's own definition, `moderate-complexity` in the Linux Foundation brief is a label. **Fix:** "no file has a hyphen-joined statement of a label today".
12. **`_VERDICT` is hand-written** while the validator has `VERDICTS`. **Fix:** build it from the imported list.
13. **Limits not named** in "What it cannot do". **Add:** "It does not read a label split by markup, a table row that does not begin with a bar, a heading under another name than the listed ones, or an HTML table; a heading underlined with = or -, or indented, does not end a named section, which then runs further."

## Checked, by item

**1. The three promises.**
- (i) fails in M5.
- (ii) fails in M1 and M2 (and by symlink, point 6).
- (iii) fails in M3 and M4.
- **What held:**
  - counts that differ;
  - nested or repeated sections;
  - a passage across a removed place;
  - a passage reaching into a field;
  - removed header, delimiter or body rows;
  - partial cells;
  - keep passages trying to bring back removed text;
  - CRLF, non-breaking spaces and combining marks;
  - no write when the second file fails a check.

**2. Real files** (114 evidence files and 3 records, nothing removed).

The first group, stopped on: 1,186 places outside fields and 14 inside.

The second group, listed only: 238 places.

| Kind | Count | Examples | Judgment |
| --- | --- | --- | --- |
| `Not applicable` under "Judgment" | 20 | `2026-he-enterprise-2x-mandate.md:1066`; `2026-working-with-ai-agents…:399, :402` | stop (point 1) |
| Other direction words and verdicts in running text | the rest | | listing is right |

The third group, neither:

| Kind | Count | Examples | Judgment | Named as a limit? |
| --- | --- | --- | --- | --- |
| "fits / compatible with / predicted by <ID>" | 15 places, 13 files | `2023-kazemitabaar…:179`, `2024-krishna…:176`, `2024-tufano…:313` | reader | yes |
| "runs against / cannot weigh against" | at least 3 | `2025-collante…:300`, `2025-ye…:322`, `2024-krishna…:177` | reader | yes |
| Noun "support" | 2 | `2024-asam…:549`, `2026-he…:1058` | list | broadly |
| Bold `Open` | 3 | M9 | list | no; claimed as listed |
| "context for <ID>" | 1 | `2025-dora…:142` | reader | yes |

- **Sorting method and its limit.** Sorting was by line, so free text on a line that also has a stopped cell is not counted.
- **Forms with no real instance.** I found none with double backticks, unpaired backticks, barless table headers, indented or setext headings, closing-hash headings, HTML comments, footnotes, or labels split across quoted lines.
- **Labels split by markup.** The hits are statistical "not **distinguishable**", not labels.

**3. Fields of the real records.**
- All are found whole: 60, 30, and 10 plus 5. All are single lines except the Outcome field of the occurrence record (lines 17-22, nested items included).
- No non-field text is taken for a field. The other forms are M1-M3.
- A second paragraph of a paragraph-form field, a table continuation row, a field named only in a heading, and a dash in place of the colon are not fields. That matches the documentation.
- `field_sections` lets a list keep any section's labels unchecked (point 5). The report shows "and N named section(s)", `section <name>` in the `fields` data, and in-field lines.
- For the trial, *Measurement rivals* holds 7 of the 14 in-field labels and *Sibling measures* none.

**4. Sections.**

| Input | Result | As documented? |
| --- | --- | --- |
| End of file | removed to the end | yes |
| Sub-sections | removed with the parent | yes |
| Nested listed sections, either order; same section twice | refused | yes |
| Duplicate heading text | refused | yes |
| Closing `#` marks; BOM on line 1 | "found 0 times" | safe |
| Open fence | removes to the end | yes |
| Indented or setext heading inside the section | removed past it | yes by the wording (point 13) |
| Section holding a field, or also named as a field section | refused | yes |
| Tilde-and-backtick fence; HTML comment | M5 | no |

The heading after a section stays a heading.

**5. Label columns.**
- **Header survey.** The only direction-bearing header not read is "Judgment".
- **Handled:** bold, code-span and other-case headers; no closing bar; escaped bar; bar in a code span; tables in quotes and lists; no blank line before; short rows; two label columns; partial removal or keep; a table in a field.
- **Not read:** header without a leading bar, body row without one, `Direction (this card)`, a linked header, HTML tables. A `Context` cell passes there. None occurs in real files.

**6. Passages.** Word edges, white space, letter case, regex characters, counts above and below, the marker, and overlaps behave as stated. Findings are M4b and points 3 and 4.

**7. Paths.**
- Refused with status 2: backslash, absolute, upward, `./`, trailing slash, non-UTF-8, `--out` inside the repository or through a link or `..` into it, a non-empty directory, an existing file, a dangling link.
- With `--root` pointing elsewhere, "the repository" means that root.
- Findings are M6 and points 6 and 7.

**8. Report.**
- **Test.** On the Faros brief, with 2 sections, 3 passages and one keep with a reason, the copy was rebuilt identically by my own script.
- **Numbers that match:** all three hashes, `source_line`, `source_end_line`, `characters`, the headings, both character totals, `copy_line` of the kept labels, and the totals.
- **Modes.** `--check` and `--out` JSON are identical.
- **Missing for a reviewer of a list:** point 4; which sources or rows have no file in the list; and the tool's commit.

**9. Mutations.** I applied 65 single-condition changes: 33 caught, 32 survived. The list is `/tmp/rvB-scratch/mutate.py`; numbers are line numbers in the tool.

- **Survivors that matter:** M7.
- **Other survivors:**
  - 152: any `governance/` path accepted
  - 191: `neighbour` edges
  - 201: `4)` numbering
  - 208: a heading ends a field
  - 216: two verdict names removed
  - 222: "in support of"
  - 223: "cannot support"
  - 232: verdict case
  - 311: backslash, and `str(pure) != path`
  - 330: boolean version
  - 333: empty file list
  - 342: non-string path
  - 364 and 365: stripping of names
  - 377: Unicode word edge
  - 423: next unit after a blank line
  - 494: region sort
  - 693: in-field containment
  - 716: prose excerpt
  - 779: `--out` equal to the root
  - 781: `--out` is a file
  - 788: write `OSError`
  - 828: section count in the summary
- **Caught (line):**
  - 182, 201, 203 (two), 204 (two), 210, 212, 213, 422
  - 446, 448 (three), 465, 502, 531 (two), 614, 625, 632, 660
  - 697, 718 (two), 724, 749, 764, 765, 804, 841
  - the absolute-path check (311) and the duplicate-path check (347)

The test that depends on repository files is point 9. The record says it depends on them. The author's 72 changes cannot be re-run from the record.

**10. Numbers recomputed; all match except M8.**
- **Trial:** 29 briefs, 774 labels, 765 on 431 lines, minimum 7, 89 in P-2026-12, 9 on 3 lines of the occurrence record, 530/204/40, 22 briefs with a Direction column, 14 in fields, none in the 2026-12-17 record, 112 prose places.
- **First version:** 57 of 114 files, 375 cells, 135 stopped, 92 listed (91 `Not applicable`), 148 passed (137/8/3).
- **Other:** 44 / 415 / 371 tests; 60 / 30 / 10+5 fields. The P-2026-42 quotations are correct.
- **False or overstated statements:** M1, M2, M9, points 8 and 11. M3 and M4 also break "writes no copy" while a label is left.

**11. Code.**
- Bugs are M1-M6 and points 3, 6, 7 and 10.
- A section removed directly after a paragraph-form field, with no blank line, is refused with "the fields of the copy differ" without a line number. It is safe but hard to act on.
- Direction and code lists follow the validator automatically; a renamed constant fails at import. Verdict names, strengths, column names and prose words do not follow.
- I found no unreachable code that matters.

**12. The seven choices.**

| Choice | Safe for a blind labelling? | Unstated duty? | Described truly? |
| --- | --- | --- | --- |
| What counts as a field | not until M1-M3 and point 5 | records must use the template's forms | no (M1, M2) |
| Label in a field is left | yes, once fields are right | no | yes |
| A label stops the run unless kept with a reason | yes; keeps need scrutiny (point 4) | yes: the list's author must give reasons | yes |
| Words searched | partly (M4, group three) | no | yes, apart from M9 |
| Cell under five headings | misses "Judgment" | no | yes |
| Whole-section removal | hides statements well, but may remove findings | no | yes |
| Marker | shows where something was removed; beside left `Not applicable` cells the pattern is informative | the task text must explain it | yes |

## Matters for the maintainer

1. **Whole-section removal goes beyond "statements of the direction, reason code or strength".** In P-2026-12 the `##` section "Hypothesis cards this source bears on (HUM-3, #177)" also holds the subsection that records where rule 5's removal evidence is. Removing the whole section in step 4 would take that from the labellers.
2. **Whether a list may name sections as fields.** The rule says "fields".
3. **Whether a list item such as "Prediction (row of …): …" in a post hoc entry should be a field.** It is treated as one, and it cannot be removed.
4. **Fix before step 4.** M1-M3 touch the records that step 4 uses and adds entries to.

## Limits of this review

- I did not read twenty briefs end to end. I read the unflagged lines that name a card ID for about 30 briefs, several whole tables, and ran pattern scans over all files. Item 2's counts for free text are lower bounds.
- The fixes for M1-M3 and M4a were prototyped. The M4b, M5, M6 and non-material fixes were not run.
- Part A (rule text and other records) was not reviewed.
- No original source is in scope.

## Independent review

- Primary agent or reviewer: `claude-fable-5-2` (hypothesis-steward)
- Independent reviewer: this session, independent-reviewer role
- Reviewer model ID and session: `claude-sonnet-5-6`; a subagent session with no ID exposed to me
- Access to the author's notes or session: None
- Flow reviewed: substantive change under #236 (new tool), part B
- Materials independently checked: the tool, tests, documentation, record section "The script", the three pre-registration records, and the evidence files as inputs
- Originals opened by the reviewer: none; no source use changes
- Numbers recomputed: scripts `trial.py`, `first.py`, `verify.py` in `/tmp/rvB-scratch/run`
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not applicable
- Full-check scope and sampled uses by location: the whole of part B
- Review round: 1
- verification_id confirmed by this review: none
- Model-diversity check for the cluster: Model-diversity check unavailable from this review (same model family)
- Outcome: Corrections required
- Discrepancies found: M1-M9, non-material 1-13
- Corrections completed: none
- Human decision required: the four matters above
- Review date: 2026-12-27

## Outcome

**Corrections required.**

Files:
- `/tmp/rv236fix-tool-2/tools/labelling_copies.py`
- `/tmp/rv236fix-tool-2/tests/test_labelling_copies.py`
- `/tmp/rv236fix-tool-2/governance/reviews/issue-236-2026-12-27-rule-fixes-implementation.md`
- Reproduction scripts in `/tmp/rvB-scratch/atk` (`a1.py` to `a5.py`; `h.py` now points at the prototype in `/tmp/rvB-scratch/fix`, so set `TOOL` back to the worktree path to reproduce)
