# Issue #177 AC-6, HUM-3 intake batch 2: independent review 1, part A (P-2026-35, P-2026-36)

- **Reviewer:** `claude-sonnet-5-6` (Sonnet 5.6), independent-reviewer role, clean session.
- **Authors:** opus-model `source-reviewer` sessions (briefs) and `claude-fable-5-2` (registry, indexes, changelog, record). I am neither. I did not write the work and saw no author notes.
- **Date:** 2026-12-21. **Head:** fe6133f. **Base:** c0d361b.
- **Authority:** this report carries no user authority. Statements about the maintainer's decisions are the author's and I have not verified them.

## Start-of-work declaration
- **Issue and plan:** #177 (AC-6); #143. Scope approval is the author's unverified statement.
- **Role:** `independent-reviewer`, role-scoped reading under `AGENTS.md`.
- **Flow:** A. Read-only review.
- **Source IDs:** P-2026-35 and P-2026-36.
- **Files in scope:** the two briefs; their rows and entries in `SOURCES.md`, the primary index, `REFERENCES.md` and `CHANGELOG.md`; the statements about them in the implementation record.
- **Reviews needed:** evidence-review check and integration-audit check. Content synchronization is checked, not performed.
- **Reviewer available:** yes. **Substantive-change discussion:** no.

## Read in full
- **Repository rules:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- **Role and skills:** the independent-reviewer role file and the `independent-review`, `flow-a-intake` and `validator-pitfalls` skills.
- **Playbooks:** `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- **Sections:** the *Source strength checklist* and the shapes before and after it in `templates.md` (lines 1 to 220; the brief standard is in `evidence/README.md` and `evidence-review.md`), and the *Source strength rubric* with *Concerns* and *Caps*.
- **Files in scope:** the HUM-3 card, the implementation record, both briefs, `evidence/SOURCES.md`, the primary index, `REFERENCES.md`, `CHANGELOG.md`.
- **Originals:** both, whole: the text, every page as an image, all tables and figures.
- **Read only in part, not on the mandatory list:** the Candidate Register (the relevant entries), the P-2026-32 brief (its H03 note).

## Originals
Each was fetched once with `curl -sL` into a new directory outside the worktree.

| Source | PDF SHA-256 | Against the record |
| --- | --- | --- |
| P-2026-35, arXiv 2606.22721v1, 5 pages | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches |
| P-2026-36, arXiv 2606.26505v2, 13 pages | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | matches |

Both abstract pages were opened. Authors, dates, versions, arXiv comments and the version history agree with the briefs.

## Commands and results
These ran in a copy of the worktree under `/tmp`, except the two claim checks, which read the worktree.

| Check | Result |
| --- | --- |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| Repository Intelligence `verify` | fresh |
| Unit tests | 298, OK |
| Repository Gate | not run, as instructed |
| `claim_check`, P-2026-35 (raw text, SHA-256 `2c4e8490...`) | quotes 36/0, numbers 192 found, 24 not found |
| `claim_check`, P-2026-36 (default-mode text, SHA-256 `1d1d1fd0...`) | quotes 39/0, numbers 124 found, 23 not found |

The counts match the record.

**Not-found numbers checked by hand**
- P-2026-35: all 21 Figure 2 readings agree with the rendered figure; 2,094 = 2,494 − 400.
- P-2026-36: all 22 readings from Figures 5 and 6 agree.

**Found numbers checked against the original (more than fifteen per brief)**
- P-2026-35: the cohort counts, approval rates, Table 1, Table 2, latency, comment and word figures, p-values, ρ, the §3.4 shifts, the §3.5 counts and the §4.1 coefficients.
- P-2026-36: sample and experience, file and segment sizes, both intervals and estimates, 33% and 60%, the pixel ranges, the 20/12 and 14/5/7/2 counts, the grant number.

**Derived values** were recomputed by script (`/tmp/rvA_scripts/d.py`) and agree: the shift differences and interval, the decile means, the shares, the exponentials, the Figure 5 ratios, their geometric mean (1.103) and the sums (155.0, 183.7).

**Duplicate check:** no other version or second registration was found. The shared author with P-2026-17 and the shared AIDev data are disclosed.

**Screening differences sampled:** P-2026-35 items 1, 2, 4, 8, 9, 11; P-2026-36 items 1, 4, 6, 7, 8. All hold except P-2026-35 item 1 (finding 6).

## Judgment calls I confirm
- **Directions:** no `Supports` or `Weakens` mark is warranted for either source. P-2026-35 varies experience, not volume against time. P-2026-36 fixes volume.
- **Other marks:** the `Not applicable` marks on predictions, part 3 and ALT-6b are sound.
- **Strength, P-2026-35:** the per-result design classes, major-concern counts and conflict mark `Minor concern` follow the rubric.
- **Strength, P-2026-36:** quasi-experimental design, measurement `Major concern`, per-result precision and conflict mark `No concern` follow the rubric.
- **States:** `Reviewed brief` with integration `In progress`, `Last verified` `—` and `current_use` `REFERENCES.md` are allowed. The `Corrections required` placeholder is stated openly, follows earlier intake practice and permits no `Verified` transition.

## Material findings (ranked)

### 1. P-2026-35: ALT-5 "Against it" is stronger than the paper's numbers carry
**Where:** `evidence/primary/2026-yu-habituation-at-the-gate.md`, ALT-5 row (line 311) and the finding heading at line 186.

**Problem**
- The mean coefficients +0.11 and −0.007 are compared as sizes. One predictor is a review index and the other is days since 1 January, and the paper does not say either is standardised. If neither is, −0.007 per day over 207 days (about −1.4) is of the same order as +0.11 over 16 reviews (about +1.8).
- Flat human approval counts against a general rise in leniency. It does not count against improving agents, which is the concurrent change the same cell names.
- The brief omits the paper's statement that a per-reviewer calendar split leaves only 26 agent-side reviewers with data in both periods.

**Fix, ALT-5 "Why" cell, present text:** from "Against it: the shift goes with experience rather than date" to "recorded under *Source strength*."

**Replacement:**
> The authors report that the shift goes with experience rather than date in per-reviewer models (mean coefficients +0.11 and −0.007, without uncertainty; §4.1, page 4). The paper does not say that either predictor is standardised; as one counts reviews and the other days, the two sizes may not be comparable. Human approval did not rise in parallel (Figure 2, page 3), which speaks against a general rise in leniency, not against improving agents. For ALT-5: agents were updated during the window (§1, page 1); the interval excludes zero for Copilot only (Table 2, page 3); the human comparison is population-level and the agent rate fell to the human level again in May; and, of the within-reviewer test against human pull requests, the authors say that "the per-reviewer calendar split yields only 26 agent-side reviewers with sufficient data in both periods" (page 4). The cohort is those who went on to review at least ten agent pull requests. No comparison tests the association between volume per receiver and the responses, which is what ALT-5 addresses in part 2. The design limits are recorded under *Source strength*.

**Fix, line 186, present:** "**The shift goes with experience more than with date.**"

**Replacement:** "**In the authors' per-reviewer models the shift goes with experience more than with date; the two coefficients are not shown to be on a common scale.**"

The direction `Cannot distinguish` does not change.

### 2. P-2026-35: a wrong figure reading in the part 1 row
**Where:** same brief, line 301.

**Present:** "while human reviews stayed near 2 thousand until June"

**Problem:** in Figure 2, January is about 1.3 thousand (the brief's own finding at line 184 says so). Human reviews rose by more than half from January to June.

**Replacement:** "while human reviews went from about 1.3 to about 2.1 thousand between January and June"

### 3. CHANGELOG states two things the originals do not show
**Where:** `CHANGELOG.md`, line 6.

**Problem:** P-2026-36 studied human-written code only, so it shows nothing about checking of AI-produced code. P-2026-35 measured approval rates and comment counts, not review depth.

**Present:** "All four bear on how checking responds to AI-produced code: review depth over reviewer experience, gaze time on labelled code, elapsed review times, and understanding of one's own code."

**Replacement:** "All four bear on how work is checked or understood where AI is involved or said to be: approval rates and comment counts over reviewers' experience with agent pull requests, gaze time on human-written code labelled as LLM-generated, elapsed review times, and understanding of one's own code."

The phrases for P-2026-37 and P-2026-38 are kept as written; they belong to part B.

### 4. P-2026-36: a quote is presented as a report of lighter review, which the paper does not do
**Where:** `evidence/primary/2026-khojah-same-scrutiny-more-time.md`, lines 167 to 169.

**Problem:** the paper gives the "glance" quote for participants who reported no change of approach, as an example of extra attention to labelled segments: "a quick, instinctive check for obvious issues" (§VI-A, page 8). The test manager's statement still supports the bullet's heading.

**Present:** "Locator: §VI-A, page 8, one engineer: "I would take a glance to see if it is doing something absolutely stupid, or else, I would depend on the test cases"."

**Replacement:**
> Locator: §VI-A, page 8: the authors say that participants who reported no change still tended to pay brief attention to the prompt or the labelled segments, as "a quick, instinctive check for obvious issues", and quote one engineer: "I would take a glance to see if it is doing something absolutely stupid, or else, I would depend on the test cases".

### 5. P-2026-36: the opposite saccade gaps are carried without their qualification
**Where:** same brief, line 148 (heading and bullet) and line 260 (part 2 row).

**Problem:** the plotted intervals overlap for AOI 5 and for AOI 6, and no interval for a difference is printed. The brief says this for fixation but not for saccades. It also leaves out that the authors argue the gap is not significant in practice.

**Fix, heading, present:** "**Two segments differ, in opposite directions.**"

**Replacement:** "**The plotted centres of two segments differ, in opposite directions.**"

**Add at the end of the bullet:**
> The plotted intervals of the two conditions overlap for both segments and no interval for a difference is printed; the authors say there is "no clear rationale" for the gap and argue that it "is not significant in practice" (page 7).

**Fix, line 260, present:** "with two segments moving in opposite directions (Figure 6)"

**Replacement:** "with the plotted centres of two segments moving in opposite directions inside overlapping intervals (Figure 6)"

### 6. P-2026-35: the screening record is quoted with half of its sentence removed
**Where:** `2026-yu-habituation-at-the-gate.md`, lines 467 to 468.

**Problem:** the primary arm wrote "contradicts ALT-2 as adaptation that preserves scrutiny, but fits ALT-2 read as learning to trust." Dropping the second clause makes the record look one-sided.

**Present:** "The primary arm says the paper "contradicts ALT-2 as adaptation that preserves scrutiny", and F02 calls it"

**Replacement:** "The primary arm says the paper "contradicts ALT-2 as adaptation that preserves scrutiny, but fits ALT-2 read as learning to trust", and F02 calls it"

### 7. Implementation record: wrong count
**Where:** `governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-implementation.md`, line 111.

**Problem:** the brief lists seven internal inconsistencies, not eight. All seven hold against the original.

**Present:** "eight inconsistencies inside the"

**Replacement:** "seven inconsistencies inside the"

## Non-material observations

**8. Who wrote the briefs.** Both briefs say `claude-opus-5-6` (P-2026-35 lines 532 to 533, P-2026-36 lines 434 to 435). The record (lines 16 to 18) says only the P-2026-38 session reported a model ID. Reconcile them. If the briefs are wrong, use "source-reviewer (an opus model; the session did not report a model ID)".

**9. Text mode mislabelled.** `1d1d1fd0...` is the hash of default-mode `pdftotext` output, not raw. My raw-mode copy hashes `9e442af1...`.
- P-2026-36 brief, lines 48 to 49, replacement: "converted with `pdftotext` (default-mode copy SHA-256 prefix `1d1d1fd0c4a04414`; layout and raw modes also used)".
- Record line 88: replace "(raw copy as left by the session)" with "(default)".

**10. Stale future tense.** P-2026-35 lines 507 to 508 and P-2026-36 lines 414 to 415 say "bibliography entry to be added in this PR by the calling session". Replacement: "bibliography entry added in this PR by the calling session".

**11. File sizes.** P-2026-36 line 262, present: "Change size is constant. The seven segments differ in size but are different code inside equal files, and no volume contrast exists." Replacement: "No contrast in change size was designed (files of 77 ± 10 lines). The seven segments differ in size but are different code inside files of similar size, and no volume contrast exists."

**12. Two contrasts side by side.** P-2026-35 part 2 row (line 302), present: "across deciles, paired p = 0.0014 and 0.0029". Replacement: "across deciles (the paired early-late tests, a different contrast, give p = 0.0014 and 0.0029)".

**13. Section number.** P-2026-35 line 491: replace "(§3.2 to §3.3, page 3)" with "(§3.3, page 3)".

**14. Bibliography wording.** `REFERENCES.md` line 351: replace "approve more and comment less in their later reviews" with "on average approve more and comment less in their later reviews".

## Limits
- I did not open the replication scripts or packages, the workshop page, the ASE proceedings or the Chalmers record. The DOI and page numbers there stay unconfirmed, as the brief says.
- The briefs' statements about hosts the proxy refused are not verified.
- A proxy notice about `blog.se.com` appeared during one of my commands. I made no request to that host and found no reference to it in `tests/` or `tools/`; it is probably another session's.
- P-2026-37 and P-2026-38 are outside part A. I assign no verdict on the hypothesis.
- I edited, committed and pushed nothing; the worktree is clean.

## Outcome
**Corrections required.**

Findings 1 to 7 are material. None changes a direction or a strength mark. A repeat check can be limited to those corrections and the text they touch.
