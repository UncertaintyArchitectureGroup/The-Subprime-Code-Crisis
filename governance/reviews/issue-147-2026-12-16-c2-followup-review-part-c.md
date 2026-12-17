# Issue #147 (C2 follow-up): independent review, part C

- **Part:** C (Design), `research/hypotheses/nodes/DES.md`. Source IDs: P-2026-30, P-2025-04, P-2026-02, P-2025-19, plus the P-2026-12 and P-2025-03 statements in the author's record.
- **Reviewer model:** claude-sonnet-5-5 (exact ID `claude-sonnet-5-5`). The author is claude-fable-5-2, so I am not the author.
- **Date:** 2026-12-16. **Reviewed head:** 98a9fc2 (branch issue-147-c2-review-followups; base main 22f3148), in the read-only worktree `/tmp/rvfu`. I did not use the author's notes beyond the committed record I was asked to check.
- **Outcome: Confirmed.** I found no material finding in part C. Five non-material findings follow. This report carries no user authority.

## What I read

**In full:**
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `governance/independent-review.md`, `governance/status-model.md`.
- `evidence/SOURCES.md`, all 164 lines (two reads).
- `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md` from disk.
- `.claude/skills/validator-pitfalls/SKILL.md` and `CLAUDE.md` as supplied in my session prompt, not re-read from disk.
- `research/hypotheses/nodes/DES.md` (178 lines).
- Six briefs, first line to last: P-2026-30, P-2025-04, P-2026-02, P-2025-19, P-2025-03 (Xu) and P-2026-12 (He et al.).
- The author's record `governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md`.
- The earlier second review, part C (`...-c2-matrices-second-review-part-c.md`).

**In `governance/hypothesis-evaluation.md`:**
- Read lines 325–454 (*Evidence matrix*) and 533–746 (*Derived verdicts*, including E8 *Calibrated wording*, *Mechanism, test type and system links*, *Node output*).
- Only the heading list of the rest. I did not read the source strength rubric (454–533) in this session.

**In part:**
- `git diff 22f3148 98a9fc2` for all files: stat, and full diff for `DES.md`, CHANGELOG, the four briefs, the report sentence and the register.
- The work record in full.
- Other parts' review files only by grep (P-2026-12 and P-2025-03 lines).

## Commands and originals

- **Matrix rows unchanged.** `git diff 22f3148 98a9fc2 -- research/hypotheses/*/matrix-main.md` is empty (0 lines). Nothing under `research/hypotheses/DES-1` or `DES-2` changed.
- **`python3 tools/hypothesis_register.py check`:** the register matches `research/hypotheses/`. The register diff for Design is the same text as the `DES.md` diff.
- **`python3 -m tools.repository_validator`:** passed.
- **`python3 -m tools.evidence_state_check`:** passed.
- **Repository Intelligence `verify`:** fresh.
- **`python3 tools/repository_gate.py ... --base 22f3148 --head HEAD`:** passed.
- **Unit tests:** `python3 -m unittest discover -s tests -p 'test_*.py'` ran 298 tests, OK.
- **Stray proxy line.** One unrelated line in the output of the last command chain said `www.nber.org` was refused by the agent proxy (403). None of these commands needed it, and all the checks above passed.
- **E7, `claim_check.py` against the text copies:**

| Source | Text copy | SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- | --- |
| P-2026-30 | `/tmp/rev10/k68/k68.flow.txt` | `ac6dd80e0708bc24e3e39f105a844d72e91b43ad2e57c3a191434ab39d45035b` | 29 / 0 | 74 / 0 |
| P-2025-19 | `/tmp/rev11/k01/k01.flow.txt` | `79c3e9b7f5dd509a718eed904b80321aedf34001fb0705f2efc1c0d7d40bef8f` | 47 / 0 | 157 / 1 |

  The one P-2025-19 number not found is the derived "150" (225 − 75), not used in the node text.
- **P-2026-02, original.** I downloaded arXiv 2601.13597v2 into `/tmp/rvC_dl/agarwal`. Its SHA-256 `b6a59f6989710c6ed67e4b0bf8c69eac1bed600aa481d246789a426d00c9819a` equals the brief's. I read the text of page 4 and viewed Figure 2.
- **P-2025-04, original.** I downloaded the GitClear PDF into `/tmp/rvC_dl/gitclear`. Its SHA-256 `5c5291d96a25dbba88b6c14993261c969406ee5ac459846f62b82687baf992a5` equals the brief's.
- **`claim_check.py` on P-2026-02 and P-2025-04:** not run. I checked the changed figures by hand and by script instead.

## Check (1): changed sentences against brief and original

- **Ghimire and Damian ("Boundaries" bullet), accurate.**
  - The abstract and §4.3 of the original say "In an exploratory comparison", "with only 14 breaks this is not significant: an early signal, not evidence of a difference or of its absence". They also give "the odds ratio is 2.6, with a wide 95% interval from 0.7 to 10.2 (p = 0.21)" and "Human review confirmed 14".
  - "Report" is the right verb. "Exploratory within-project comparison", "14 confirmed breaks" and the "early signal" attribution all match.
  - A matching `P-2026-30` row in `evidence/SOURCES.md` (registry) and the brief use the same wording.
- **P-2025-19 sentence, accurate.**
  - The text is "DES-1 stays untested for the mechanism it names (coupling outrunning assessment, then later effort at architectural scale)".
  - The brief says the source "does not reach the mechanism DES-1 names, growth of coupling in a real architecture over time", that coupling and architecture are not measured, and that the authors say studying "architectural considerations requires larger systems".
  - It fits with the unchanged bullets "measured once" and "The one experiment on the endpoint". The change removes the earlier contradiction with them.
  - E8: "untested" is the permitted word at `Open`. No banned verb was added.
- **GitClear, accurate.**
  - I recomputed the shares: 100 × 9,275,559 / 37,635,351 = 24.646%; 100 × 5,564,610 / 58,755,703 = 9.471%; 100 × 139 / 19,805 = 0.702%; 100 × 3,764 / 56,495 = 6.663%.
  - The PDF text has these counts in appendix A1 and the clone table. The main table (page 7) prints 24.8% for 2021 and 9.5% for 2024 Actual. So "derived from the report's appendix counts; its main table prints 24.8% and 9.5%" is exact.
- **Agarwal, accurate but imprecise.**
  - +34.85% and +42.87% are Table 2 values. The paper says "IF repositories become significantly elevated as early as t=−2" for complexity, and Figure 2 (cognitive/code complexity panel) is consistent with this.
  - "In one" is correct, since it is the IDE-first panel. See finding 1.
- **Other changed lines.** No other `DES.md` lines changed.

## Check (2): calibrated wording

- Every change lowers or sharpens a claim. None raises one.
- Nothing in the card states a verdict stronger than `Open`. The validator's E8 check passes.

## Check (3): rows, assessment lines, verdicts

- No row, strength, assessment line or verdict changed in part C. Both DES matrices stay `Open`.
- The register matches the node files.

## Check (4): dated brief notes and Flow D

- **Placement.**
  - The diff for the four briefs (P-2024-07, P-2026-23, P-2026-19, P-2026-18) is one added line each.
  - Each sits in *Repository locations using the source*, directly before *Repository integration audit*. There are no front-matter changes, no state or date changes and no `Current use` changes.
  - `evidence/SOURCES.md`, `REFERENCES.md` and `evidence/primary/README.md` are untouched.
- **Part C briefs.** None of the four briefs in my part (P-2026-30, P-2025-04, P-2026-02, P-2025-19) received a note.
- **Accuracy of the four notes.** Their accuracy is not part C and I did not check them. I checked placement only.
- **Flow D.**
  - Under `governance/status-model.md` (*Hypothesis register uses*), the register is a non-resetting path. Qualifier-only edits to node text do not trigger Flow D for the part C sources, which stay `Verified`.
  - A note under *Repository locations using the source* that changes no finding, version or use set is not a changed repository use.
  - I find nothing in part C that needs Flow D.

## Check (5): CHANGELOG and author's record

- **CHANGELOG.**
  - The Design items match: "early signal" for Ghimire and Damian, the GitClear derivation, the Agarwal pre-adoption coefficient, and the rewording of the DES-1 untested sentence.
  - The four brief names match the diff, and "No source changes state" is true.
  - I did not verify the Intent and Requirements items (parts A and B).
- **Author's record, "What changed", Design items 1, 2, 4, 5.** Accurate against the diff.
- **P-2026-12 statement ("not entered … its outcome is authored and merged pull requests, not admitted initiatives").**
  - The brief gives the dependent variable as "the number of PRs authored by developer i in month t" and says the mandate metric is merged PRs.
  - The record's wording also follows the part A review's suggested sentence.
  - The brief has no INT-1 line, so the screening decision rests only on this record. Finding 3.
- **P-2025-03 statement ("its outcome is follow-up commits on pull requests, review-stage rework that the C1 matrices carry").**
  - The brief defines rework as "follow-up commits after initial PR submission".
  - The brief's matrix rows are COD-1 and REV-1 (`xu-oss-did`), as the record says.
  - "Review-stage" is the record's reading and is a little narrower than the brief; see finding 2. Not wrong.
- **P-2025-12, P-2026-02 and P-2025-04 strengths.** The statement that they are derived from prose, with no checklist and no DES-1 line, is accurate. P-2025-12's brief carries no checklist, and the brief tables for P-2026-02 and P-2025-04 have no DES-1 line.
- **Remaining items.** The P-2025-16 "One or two stories" item and the model-diversity statement (part B 7) are outside my part. The model-diversity check is still absent: all author, raters and reviewers are Claude-family models.

## Findings (all non-material)

1. **`research/hypotheses/nodes/DES.md`, lines 41–44 (Agarwal clause).**
   - Text: "(+34.85% and +42.87% in two matched panels; in one, the complexity coefficient is already raised two months before adoption)".
   - Problem: it does not say which panel, or that the paper says "significantly elevated as early as t=−2". It is the IDE-first panel, the +42.87% one. A reader may assume it is the first-named one.
   - Fix: "…+34.85% (agent-first) and +42.87% (IDE-first) in two matched panels; in the IDE-first panel the complexity coefficient is already significantly raised two months before adoption".
   - This also needs the matching change in `research/hypotheses/nodes/DES.md` only, then `python3 tools/hypothesis_register.py build`.
2. **Author's record, "Recorded here" bullet "Part C, 6a" (P-2025-03).**
   - Problem: "review-stage rework" is not the brief's wording, and the brief says the rework count is "not a per-PR defect rate". The source's authors read its results as technical debt and maintenance burden.
   - The reason for not entering it in DES-1 is stronger as: no later change effort by others, no structure or coupling measure, only follow-up commits within pull requests and activity counts.
   - Fix: reword to "its outcomes are activity counts and follow-up commits within pull requests, with no later change effort by other developers and no structure measure; the rework count sits with the C1 matrices (COD-1, REV-1)".
3. **P-2025-03 and P-2026-12 briefs, *Hypothesis cards this source bears on* tables.**
   - Problem: neither carries a DES-1 or INT-1 line, so the "screened and not entered" decisions are recorded only in the follow-up record.
   - Fix (optional, at the next Flow C or D of those briefs): add a `Cannot distinguish` or `Context` line for DES-1 and INT-1.
4. **`DES.md` line 53–54 (GitClear clone figure, unchanged by this diff).**
   - Problem: "commits that contain a cloned block rising (0.70% in 2020 to 6.66% in 2024)" omits what the brief records: scanned-commit sets, with the largest 1,000 commits per repository backfilled for 2020–23, "descriptive in those scanned sets". The sentence already says "descriptive series … with no measure of AI exposure", so this is a small gap.
   - Fix (optional): after "6.66% in 2024" add "in scanned commit sets".
5. **`DES.md` lines 52–53, formatting.** The new GitClear text breaks lines unevenly (one short line, one long line). This is cosmetic and has no content effect.

## Sample of other uses (about one in five)

I listed these and checked them against the briefs.
- **P-2025-19, three figures:** median difference −37 minutes with interval −90 to +38 and p = 0.56; "151 valid submissions" and "2 KLoC" — all consistent.
- **P-2026-30:** "33 of 184" and "about one rule in five" — consistent (33/184 = 17.9%).
- **P-2025-04:** the DES-1 row `Cannot distinguish` / `Weak`, and the report row at `report/01_the_illusion.md` line 354, which carries the derivation. No defect found, so the check did not extend.

## Not checked

- Published versions of P-2025-19 and replication packages, which no one opened.
- The four brief notes' accuracy (not part C).
- The Intent and Requirements node edits (parts A and B).
- The model-diversity check (cluster level).

**Outcome: Confirmed** (part C, head 98a9fc2).

`/tmp/rvfu/research/hypotheses/nodes/DES.md`, `/tmp/rvfu/governance/reviews/issue-147-2026-12-16-c2-followup-implementation.md`
