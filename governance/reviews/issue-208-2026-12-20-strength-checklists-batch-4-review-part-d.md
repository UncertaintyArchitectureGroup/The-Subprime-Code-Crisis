# Issue #208 AC-5 (strength checklists, batch 4): independent review, part D

- Reviewer model ID: claude-sonnet-5-5. I am not claude-opus-5-5 (drafter) or claude-fable-5-2 (record writer).
- Date: 2026-12-20
- Reviewed head: 556848b. Base: d6ff278 (main). Branch: issue-208-checklists-batch-4.
- Worktree: /tmp/rvb4, read-only. My scripts are in /tmp/rvD_work and my download attempts in /tmp/rvD_dl.
- Author's statements about the maintainer's decisions (approval of #208/AC-5, the merge of PR #219) come from the work record. I could not check them and treat them as unverified.

## Start-of-work declaration
- Role: independent-reviewer, working under the role-scoped reading rule in `AGENTS.md`.
- Active issue: #208, AC-5, batch 4. The scope approval is the author's unverified statement in the work record. The live master plan is #143. I could not check either, because I have no GitHub access and GitHub is out of bounds for this role.
- Primary flow: governance/status-model.md, paragraph "Source strength checklist" (adding a checklist to `Verified` briefs; not Flow D).
- Files in scope: the 4 briefs below, plus the implementation record, work record, CHANGELOG and memory entries about them.
- Source IDs in scope: S-2025-05, S-2026-01, S-2026-02, S-2025-03.
- Evidence review and integration audit are not required (no state change). The content synchronization assessment is the author's, and I checked it against the diff.
- Independent reviewer: I am the reviewer.
- Substantive-change discussion: not triggered for my part.

## What I read in full, from disk
- AGENTS.md: 511 lines, read in full.
- DOCTRINE.md, GLOSSARY.md and evidence/README.md.
- .claude/agents/independent-reviewer.md, .claude/skills/independent-review/SKILL.md and .claude/skills/validator-pitfalls/SKILL.md.
- governance/independent-review.md and governance/status-model.md.
- governance/hypothesis-evaluation.md: the whole *Source strength rubric* section, lines 454–599.
- governance/templates.md: the *Source strength checklist* section.
- The implementation record and the work record.
- The 4 briefs, every line including the historical blocks.
- The `evidence/SOURCES.md` rows of the 4 sources and of D-2025-05, S-2025-01, M-1984-01 and P-2024-02. For these I used grep with line cut-off, not a full read of the registry.
- The diff of `governance/memory.md` and the top of `CHANGELOG.md`.

## Commands run
- `git diff d6ff278 556848b`, with the file list and stat.
- `/tmp/rvD_work/chk.py`: a difflib opcode check of each brief against `git show d6ff278:<path>`.
- A script that checks every quoted string in the new sections against the rest of the brief.
- A script that confirms every `Verified` brief under evidence/ now has a `## Source strength` section (none is missing).
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- `curl -sL` once per original URL, with the default User-Agent. The proxy returned 403 for all four hosts. I did not retry or work around any refusal.
  - technodiaries.medium.com
  - www.linkedin.com (two URLs)
  - www.arturmarkus.com
- `tools/claim_check.py` (E7): **not checked**. I have no original text for any of the four, and the section adds no new quote or number from an original.
- I did not run the unit tests, RI verify or the Repository Gate. They were not asked for in my brief.

## Result table

Marks use the five grey-literature items, in this order: producer authority, method stated, objectivity and conflict of interest, date and currency, cites own sources. N = No concern, m = Minor, M = Major.

| Source ID | Original opened | My design class | My marks | Major count (mine / section / record) | Verdict |
|---|---|---|---|---|---|
| S-2025-05 | No (403 from technodiaries.medium.com) | Grey literature, no stated method | M, M, m, m, M | 3 / 3 / 3 | Agrees. Two non-material wording points (findings 1 and 2). |
| S-2026-01 | No (403 from linkedin.com) | Grey literature, no stated method | m, M, m, m, m | 1 / 1 / 1 | Agrees. One non-material point (finding 3). |
| S-2026-02 | No (403 from linkedin.com) | Grey literature, no stated method | m, M, m, m, M | 2 / 2 / 2 | Agrees. No finding. The Major on "cites own sources" rests on brief silence and is not confirmed against the original. |
| S-2025-03 | No (403 from arturmarkus.com) | Grey literature, no stated method | m, M, m, m, M | 2 / 2 / 2 | Agrees. One non-material point (finding 3). |

Since no original opened, I confirmed no fact against an original. Every marked fact was checked against the brief only. Where the brief is silent, the mark follows the rubric's "unstated = Major" and stays unresolved against the original.

## Checks per brief

1. **Diff.** Each of the 4 files differs from its base only by one pure insertion of a `## Source strength` block. The block has the template's ten items in order.
   - There are no deletions or changes elsewhere.
   - All marks are allowed values.
   - In three briefs the section sits before `## Repository integration audit`, which is the most common neighbour (7 comparable briefs). In S-2025-03 it sits between "Retelling checked against originals" and "Author interpretation...". Section positions vary widely across the 91 briefs, so this is not a defect.
   - The new section is outside the historical blocks.

2. **Quotes and numbers.**
   - Every quoted phrase in the 4 sections occurs verbatim in the rest of its brief.
   - These numbers match the brief: +221.7%, 320%, $11.5B→$37B, $18B, the dates and the JSON-LD timestamps.

3. **Re-derived marks.**
   - Conflict of interest is `Minor concern` in all four. No vendor link of the kind the source evaluates is visible in the brief or in a registered source.
     - S-2025-05: the brief says other funding and affiliations are "unknown".
     - S-2026-01 and S-2026-02: the only visible link is a newsletter, which is not a tool of the kind studied. The IBM employer link is not pinned in the brief, and no registered source says what IBM sells. My grep of `evidence/SOURCES.md` found IBM only in the S-2026-01 row.
     - S-2025-03: the brief says the author "promotes practitioner/consulting expertise". The brief does not record that the consulting is AI-budget consulting.
   - Producer authority follows the convention used in earlier batches (checked in gitclear and faros): a named producer is Minor, and an unverified author identity is Major.
   - I differ from the drafters on no count and no class.

4. **Several results.** The per-result bullet does not apply to any of the four, and none of the sections claims it.

5. **Product claims about a company.** None rests on an unregistered source. The sections name only P-2025-02 (S-2026-01), P-2025-06 and P-2025-07 (S-2025-03). The briefs already name all three, so no use is added to those sources' `Current use` (point d).

6. **No strength or E3 cap.** None of the four sections states `Strong`, `Moderate` or `Weak`, or decides an E3 cap.

## Additional points
- **(a)** Treating all four as grey literature is right, because none reports a research design (rubric "Source kind follows design"). The six study items are correctly `Not applicable`. I re-derived the five marks and the counts above.
- **(b)** None of my four briefs uses "Method stated: Not applicable". All mark it Major, which is correct for opinion pieces and anecdotes.
- **(c)** Registry rows confirmed:
  - D-2025-05, S-2025-01 and M-1984-01 are `Needs re-review` / `Needs re-verification` / `—`.
  - P-2024-02 is `Brief in progress` / `Not started` / `—`.
  - None of their files is in the diff, and `evidence/SOURCES.md` is unchanged.
- **(d)** No section adds a Source ID that its brief does not already rely on.
- **(e)** `project-provenance.md` is not in my part.

## Implementation record, CHANGELOG and memory
- The table rows for S-2025-05, S-2026-01, S-2026-02 and S-2025-03 equal the section marks and counts.
- "Original opened: No (host refused)" is confirmed by my own 403s.
- The top CHANGELOG entry is accurate on "every `Verified` brief now carries a checklist", checked by script, and on the four non-`Verified` briefs.
- The memory line is accurate for my part.

## Findings (all non-material)

1. **Non-material.** `evidence/secondary/2025-technodiaries-review-anecdote.md`, Design (studies) bullet.
   - Problem: "unsystematic" is the drafter's characterisation. The brief does not use it.
   - Fix: replace `Not applicable. The author's own unsystematic\n  observation; see the grey-literature items.` with `Not applicable. The author's own first-person account; see the grey-literature items.`

2. **Non-material.** The same brief, Objectivity bullet, and the implementation record, open point 6.
   - Problem: the section writes "not stated in the brief" but does not say where the reader looked in the source. The brief says the accessible introduction was read.
   - Problem: the record says "no author can be identified", but the brief says only "unverified author identity".
   - Fix: append `; the accessible introduction read on 20 Oct 2026 UTC records none`. In open point 6, replace "where no author can be identified" with "where the brief records the author's identity as unverified or absent".

3. **Non-material.** `evidence/secondary/2026-horn-capability-commentary.md` and `evidence/secondary/2026-inference-cost-commentary.md`, Objectivity bullets.
   - Problem: neither writes the rubric's phrase "not stated", although both name where the brief looked.
   - Fix for S-2026-01: add `A funding or conflict-of-interest statement is not stated in the post or its metadata, which the brief inspected on 20 Oct 2026 UTC.`
   - Fix for S-2025-03: add `A funding or conflict-of-interest statement is not stated in the post or PDF the brief inspected on 2026-10-20.`

Observations that need no fix:
- S-2025-03 "cites own sources = Major" mixes citation absence (the 1,000× claim and the anonymous cases) with retelling inaccuracy. I accept Major, as the drafters flagged in their open point 7. Minor would change the count from 2 to 1 but not the class.
- The record's open point 2 says "an employer association with IBM". The briefs name IBM only in the negative ("no IBM endorsement") and pin no employer role.

## Outcome
**Confirmed.**

No material discrepancy found in the four briefs. The limits are these:
- No original could be opened (403 on all four hosts).
- The marks for S-2026-02 "cites own sources" and for S-2025-05 (anecdote logs) rest on brief silence and are not confirmed against the original.
- The three non-material findings above are optional wording fixes.
- The `independent_review` value in the work record is not a finding.
