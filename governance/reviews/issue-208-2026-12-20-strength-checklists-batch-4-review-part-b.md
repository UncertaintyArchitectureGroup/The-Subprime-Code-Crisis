# Issue #208 AC-5 (strength checklists, batch 4): independent review, part B

- Reviewer model: claude-sonnet-5-5 (not claude-opus-5-5, which drafted the checklists, and not claude-fable-5-2, which wrote the records).
- Date: 2026-12-20.
- Reviewed head: 556848b. Base: d6ff278. Worktree /tmp/rvb4, read-only.
- Author-notes access: none. I could not see the project thread. Everything below about the maintainer's decisions comes from the rubric and status-model text in the repository, which cite decision cards I could not check.

## Start-of-work declaration
- Role: independent-reviewer, with role-scoped reading.
- Issue: #208, AC-5, batch 4, part B (5 of the 20 briefs). I did not read the issue itself. I took the scope from the diff, the implementation record and the work record.
- Flow: independent review of a checklist-only addition to `Verified` briefs. Under `governance/status-model.md` ("Source strength checklist") this is not a Flow D trigger.
- Source IDs in scope: D-2025-09, D-2025-10, D-2025-07, D-2025-08, D-2026-05, D-2026-06, D-2026-07.
- Evidence review and integration audit are not part of my task. I am read-only, so the content synchronization assessment is not mine to make.
- Independent reviewer: myself, on a model that did not write the work.
- A substantive-change discussion may be triggered by finding 1, a rubric judgment on conflict of interest for the maintainer.

## Read in full from disk
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md`, `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`, the *Source strength rubric* section, lines 454–599 (up to `## Derived verdicts`).
- `governance/templates.md`, lines 80–159, which contain the whole *Source strength checklist* section (88–112).
- The implementation record and the work record.
- All 5 briefs, every line, including the historical block of `project-provenance.md`.
- The `evidence/SOURCES.md` rows of D-2025-07, -08, -09, -10 and D-2026-05, -06, -07, and the rows of D-2025-05, D-2025-06, S-2025-01, M-1984-01 and P-2024-02.
- Not read in full: `evidence/SOURCES.md` beyond those rows. The brief did not require it.
- The CHANGELOG entry and the `governance/memory.md` line were read as diffs.

## Commands, scripts and originals
- `git diff d6ff278 556848b` (names and stat).
- `/tmp/rvb4-scripts-sonnet/chk.py`. For each brief it rebuilds the base file by removing the inserted block and compares it with `git show d6ff278:<path>`. It also finds the heading and the neighbouring headings.
- A second inline script checks the ten labels and their order, searches for `Strong|Moderate|Weak`, E3 or cap text, and lists the Source IDs cited inside and outside each section.
- A loop over `evidence/*/*.md` lists briefs without `## Source strength`.
- `curl -sL` once per original URL, with the default User-Agent. Downloads are in `/tmp/rvb4-dl-sonnet`.
- `python3 tools/claim_check.py evidence/documentary/2025-microsoft-fy25q2-ai-run-rate.md --source /tmp/rvb4-dl-sonnet/ms.txt`.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- I did not run the unit tests, RI verify or the Repository Gate (not requested).

Originals:

| Source ID | Result |
| --- | --- |
| D-2025-09 | aboutamazon.com refused by the proxy (403). Not opened. |
| D-2025-10 | aboutamazon.com refused by the proxy (403). Not opened. |
| D-2025-08 | openai.com refused by the proxy (403). Not opened. |
| D-2026-05 | dou.ua refused by the proxy (403). Not opened. |
| D-2026-07 | dou.ua refused by the proxy (403). Not opened. |
| D-2025-07 | Microsoft release page opened (HTTP 200). Text saved as `ms.txt`, SHA-256 9469a462c92079eec13b70a3f6efbea61c4211db7449c36065d850b82c9fded8. |
| D-2026-06 | api.github.com opened (HTTP 200). |

I did not try to get around any refusal.

## What I confirmed in the opened originals
- **D-2025-07, release page.**
  - Dateline "January 29, 2025", "quarter ended December 31, 2024".
  - Nadella is "chairman and chief executive officer".
  - The quote reads "Already, our AI business has surpassed an annual revenue run rate of $13 billion, up 175% year-over-year."
  - "AI business" and "run rate" each occur once in the page text, inside that quote. I found no definition, product scope or calculation.
  - The notice reads "All information is unaudited unless otherwise noted or accompanied by an audit opinion…".
  - No "conflict", "funding" or "sponsor" statement is in the page text.
- **D-2026-06, GitHub API.** `created_at` = 2026-02-06T17:16:44Z, `private` false, `visibility` public. This matches the brief.
- **claim_check on the D-2025-07 brief.**
  - Quotes: 2 found, 6 not found, 0 not checked.
  - Numbers: 10 found, 0 not found, 0 not checked.
  - The 6 "not found" quotes are all quotations of the brief's own wording (for example "an issuer's statement…"), not of the original. This is expected. The 2 found are the original's quoted phrases.
- Every other quote and number in the five sections matches the brief. I checked by hand against the brief lines.

## Findings, check by check
1. **Only the section is inserted (check 1).**
   - Verified by script for all five. Each file equals its base once the single inserted `## Source strength` block is removed.
   - Each has exactly one such heading.
   - All ten template items are present, in order.
   - Every mark is an allowed value.
   - Placement is correct. The section sits before `## Repository interpretation` (three briefs), before `## Repository integration audit` (Microsoft, provenance), and after the limits section.
   - In `project-provenance.md` it is at lines 69–127, outside the `<details>` historical block that starts at line 163.
2. **No strength and no cap (check 6).** No section states Strong, Moderate or Weak, and none decides an E3 cap.
3. **(c) Briefs without a checklist.**
   - D-2025-05 and D-2025-06 (`terminology-provenance.md`), S-2025-01, M-1984-01 and P-2024-02 are not `Verified`.
   - Registry states: D-2025-05 and D-2025-06 are `Needs re-review` / `Needs re-verification`. S-2025-01 and M-1984-01 are `Needs re-review` / `Needs re-verification`. P-2024-02 is `Brief in progress` / `Not started`.
   - None of those files changed, and `evidence/SOURCES.md` has no diff.
   - The loop over `evidence/*/*.md` shows these four files are the only briefs without a checklist. The CHANGELOG claim about "the four briefs" is accurate. The four files cover five source IDs, because D-2025-06 shares a file with D-2025-05.
4. **(d) No new use of another registered source.** No section cites any Source ID the brief did not already carry. The Microsoft section cites none. The provenance section cites only its own three IDs.
5. **(e) `project-provenance.md`.** All three records are marked on producer authority, method, objectivity, date and cites-own-sources, and counted (0, 0, 0). I agree with each record's mark. The "Several results" trigger is not strictly met, because every mark is the same across the three records. The per-record counts equal the marks and do no harm. Non-material.
6. **(b) "Method stated: Not applicable".**
   - The template and rubric allow `Not applicable` as a value and do not restrict it to any kind of source.
   - Merged earlier briefs use the same device ("for the fact used"; for example the Tencent and Google Cloud page briefs).
   - For D-2025-08, D-2025-09, D-2025-10 and the provenance records the fact used is that a statement or timestamp exists. A method is not meaningful for that fact. I accept the treatment.
   - D-2025-07 is correctly `Major concern`, because there the fact used is a figure whose basis is not stated.
   - Accepting `Not applicable` does keep the counts lower, as the record's open point 5 admits. If the maintainer instead wants "not stated" to count as Major wherever the source gives no method, the counts become D-2025-09: 1, D-2025-10: 1, D-2025-08: 2 and the provenance records: 1 each. This is a maintainer choice, not an error.
7. **(a) Grey-literature treatment.** It is right for all five. No brief reports a research design, and the study items are `Not applicable` with a pointer to the grey items.

### Numbered corrections

**Finding 1. MATERIAL.** `evidence/documentary/2025-amazon-generative-ai-workforce-expectation.md` (D-2025-09), the Source strength section: the objectivity mark and the count.

- **Problem.**
  - The section marks objectivity `Minor concern` because "the brief does not name which AI products Amazon sells… the product question is open". It reports no major concerns.
  - The brief itself says "Amazon is both an AI user and supplier" (Limits, interests and dependence). It also says "Favorable operational/product examples accompany the forecast".
  - The message is about generative AI. A vendor link is visible, on the evidence of the brief that the section already relies on. The vendor sells AI of the kind the message discusses.
  - The same batch accepts "AI business" and "AI offering" as the recorded product for D-2025-07, and marks it `Major concern`. Applying the rubric the same way gives `Major concern` here.
  - Open point 2 of the implementation record says no registered source the brief relies on says what the company sells. That is not true here, because the brief itself says Amazon supplies AI.
- **My mark.** Conflict of interest `Major concern`. Count 1, where the author has 0. The count changes, so this is material.
- **Caveat.** The product is unnamed. I could not name it, because the original is not opened. If the maintainer holds that the rule needs a named product, then `Minor concern` stays and the section must say plainly that the original has to be read. That is a maintainer decision.
- **Exact fix.** Replace the whole objectivity bullet with:

```
  - Objectivity and conflict of interest: Major concern. "Amazon is both an
    AI user and supplier" (Limits, interests and dependence); "Favorable
    operational/product examples accompany the forecast" (Method and
    reported observations). A funding or conflict statement: not stated in
    the brief; original not opened on 2026-12-20. Product: the AI products
    and services that Amazon supplies, which the brief records without
    naming them. Judgment: an AI supplier's own forecast of AI's effect on
    its workforce, with product examples attached, is a vendor link to tools
    of the kind the message discusses; the product is not named in the
    brief, a gap to be filled from the original.
```

Replace the last item with:

```
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature,
  a first-party leadership statement with no stated method; one major
  concern (objectivity).
```

Also change open point 2 of the implementation record: remove D-2025-09 from "Company links where no registered source that the brief relies on says what the company sells". Say instead that D-2025-09 is `Major concern` because the brief says Amazon is an AI supplier, with the unnamed product noted for the maintainer.

**Finding 2. Non-material.** `evidence/documentary/2025-openai-codex-launch-review-boundary.md`, objectivity bullet.

- **Problem.** "early-use, product and benchmark claims are promotion and are not adopted". "are promotion" characterises original text I could not open. The brief says only "No current product, pricing or benchmark claim is adopted".
- **Fix.** Replace "early-use, product and benchmark claims are promotion and are not adopted." with "early-use, product and benchmark claims are not adopted (Limits, interests and dependence)."

**Finding 3. Non-material.** `evidence/documentary/2025-microsoft-fy25q2-ai-run-rate.md` and `evidence/documentary/2025-openai-codex-launch-review-boundary.md`.

- **Problem.** The parentheticals "(not applicable to an earnings release)" and "(not applicable to a product announcement)" assert something instead of saying where the writer looked. The rubric asks for "not stated" and where the writer looked.
- **Microsoft fix.** "A funding or conflict statement: not stated in the brief; none found on the release page (full page text read 2026-12-20, searched for 'conflict', 'funding', 'sponsor')."
- **OpenAI fix.** "A funding or conflict statement: not stated in the brief; original not opened on 2026-12-20."

**Finding 4. Non-material.** Implementation record `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-4-implementation.md`, table row for D-2026-05, D-2026-06 and D-2026-07, and `governance/memory.md`.

- **Problem.** The row says "No (dou.ua refused; the D-2026-07 page not tried)". D-2026-07 is on dou.ua, the refused host. D-2026-06's original (api.github.com) is reachable and was not mentioned. I opened it and it matches the brief.
- **Fix, record row.** "Partly: dou.ua refused by the proxy for D-2026-05 and D-2026-07 (host refused); the D-2026-06 original (api.github.com) was not tried by the drafter; the reviewer opened it on 2026-12-20 and it matches."
- **Fix, memory line.** "only one original opened" becomes "only one original opened by the drafter".

**Finding 5. Non-material note, no fix required.** `project-provenance.md`, D-2026-06, date and currency.

- It is marked `Minor concern` because the visibility field is not a history. The fact used is the fixed creation timestamp, which would be `No concern`. The count is unchanged either way.
- The D-2026-05 and D-2026-07 objectivity bullet says "The project creator wrote them". That identity is stated only in the preserved historical block of the brief. Acceptable, but the current text says only "author".

## Re-derivation table (grey-literature items)
N = No concern, m = Minor concern, M = Major concern, n/a = Not applicable.

| Source ID | Original opened | My design class | Producer authority | Method stated | Objectivity | Date and currency | Cites own sources | Majors (mine) | Majors (author) | Count check | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D-2025-09 | No (refused) | Grey, first-party leadership statement, no stated method | N | n/a | **M** (author: m) | m | n/a | **1** | 0 | Section counts equal its own marks. The marks differ from mine. | Differs, material (finding 1) |
| D-2025-10 | No (refused) | Grey, first-party announcement, no stated method | N | n/a | m | m | n/a | 0 | 0 | Agrees. | Agrees |
| D-2025-07 | Yes, release page | Grey, first-party earnings release, no stated method for the figure | N | M | M | N | M | 3 | 3 | Agrees. | Agrees. Facts confirmed in the original. |
| D-2025-08 | No (refused) | Grey, first-party product announcement, no stated method | N | n/a | M | m | n/a | 1 | 1 | Agrees. | Agrees. Non-material wording (findings 2 and 3). |
| D-2026-05 | No (refused) | Grey, first-party documentary record | N | n/a | m | m | n/a | 0 | 0 | Agrees. | Agrees |
| D-2026-06 | Yes (GitHub API) | Grey, platform documentary record | N | n/a | m | m (arguably N) | n/a | 0 | 0 | Agrees. | Agrees |
| D-2026-07 | No (refused) | Grey, first-party documentary record | N | n/a | m | m | n/a | 0 | 0 | Agrees. | Agrees |

- D-2025-10: I keep `Minor concern`. The announcement does not evaluate AI tools, and its brief records no supplier link. The decision is close, so I name the alternative: if the maintainer rules for D-2025-09, they should confirm D-2025-10 stays at `Minor concern`.
- Product claims about companies rest on the paper or the brief. Microsoft's "AI business" rests on the original I opened. OpenAI's Codex rests on the title in the brief. Amazon "AI user and supplier" rests on the brief. No product claim in these five sections is unsupported.

## Implementation record, CHANGELOG and memory (my 5 briefs)
- The table marks and counts for my five briefs equal the section marks.
- The statement that the files change only by the inserted section is true.
- The CHANGELOG sentence is accurate.
- The memory line is accurate except for "only one original opened" (finding 4).
- Open points 3 and 8 are accurate for D-2025-07. The 175% figure is in the original and not in the brief.
- Open point 2 is wrong for D-2025-09 (finding 1).

## Outcome
**Corrections required.**

One material finding: the D-2025-09 objectivity mark, which changes the major-concern count from 0 to 1 and needs a maintainer-visible judgment (finding 1). Four non-material findings. I confirmed everything else in my five briefs.
