# Issue #177 (HUM-3): final review, part C

- Reviewer: claude-sonnet-5-6 (independent-reviewer role), clean session, no access to the author's notes.
- Authors: the HUM-3 card, matrices and records, claude-fable-5-2 (earlier parts by claude-opus-5-6 sessions); briefs mostly claude-opus-5-6.
- Independence limit: claude-sonnet-5-6 was also a blind rater and the reviewer of earlier changes of this issue. This review is not independent of those at the model level.
- Date: 2026-12-25. Reviewed head: `9c6801965a93168190436a299c3c3c7eee4f2729`, detached worktree `/tmp/rv177f3`. Nothing was edited, committed, pushed or posted, and `git status --short` was empty at the end.

**Outcome: Corrections required** (one material wording point; no row, direction, strength or verdict changes).

## Start-of-work declaration
- Active issue #177 (AC-8); cross-issue plan #143. Neither was read live on GitHub; the scope approval is the task from the calling session.
- Flow: independent review only (part C of four).
- Scope: the 2026-12-17 mechanism rows of P-2025-02, P-2026-05, P-2026-14 and P-2026-15.
- No evidence review, integration audit or content synchronization of my own (read-only). Substantive-change discussion not triggered.

## What was read
- Instructions: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file and skill, `governance/independent-review.md`, `status-model.md`, `integration-audit.md`, and `hypothesis-evaluation.md` from *Judge evidence by fit* through E8.
- HUM-3: `card.md`, the three matrices and `state.toml`.
- Records: the pre-registration record; the strength-rating record (the rows and resolution for these four pairs); the *Directions* and families part of the matrices implementation record.
- Sources: the four registry rows and the four briefs, whole.
- Not read: `README.md`, the templates and other playbooks, and the rest of the register (searched only). The handoff was searched for HUM-3 lines only.

## Originals opened
One `curl -sL` per URL, all HTTP 200, stored in `/tmp/s177C/orig/`.

| Source | URL | PDF SHA-256 | Pages |
| --- | --- | --- | --- |
| P-2025-02 | https://arxiv.org/pdf/2503.14499v4 | `29216eb3af4daa417666757a462ab7c7b5f8c18c188ee5a56e258b04116211f7` (same as the brief's copy) | 45 |
| P-2026-05 | https://arxiv.org/pdf/2601.20245v2 | `769399c218d2471cea9b348aa6d9b16c052652fa1e832d32a32e5825fc03b535` | 31 |
| P-2026-14 | https://arxiv.org/pdf/2607.26375v1 | `774a575510539b7ca3b7b3e91927eccb67fae537e86a23ea455841c3f5ae5e30` | 39 |
| P-2026-15 | https://arxiv.org/pdf/2609.21194v1 | `fedfae3936ad7c097a370a130460fff174e5dc46addcd1f3e0f0c50982a03bb6` | 17 |

Read by text extraction, with the relevant sections rather than every page. Balepur pages 5, 6, 7, 20 and 21 were also read as images.

## Commands and results
**`tools/claim_check.py` (E7), briefs against `pdftotext` output**

| Brief | Text SHA-256 | Quotes found / not found | Numbers found / not found | Hand check of misses |
| --- | --- | --- | --- | --- |
| P-2025-02 (`-layout`) | `1340ee69337c95f035e8844454d3fcef9871fac94422d168a89748a7f492b63b` | 2 / 0 | 41 / 6 | 158 is the issue number, 5.2 a model version; 149, 133, 212 and 171 are v1 values the brief marks as such |
| P-2026-05 (`-layout`) | `a4b586d48788d7d6c673837d995bc7c1e48ee76202e4a69877d631b951a47535` | 0 / 0 | 50 / 2 | 48 is derived from Table 1 (10+9+14+15); 403 is an HTTP status |
| P-2026-14 (raw) | `7e8e0876cef81014a31e1b79bc1be373dcf4225fc4d140f38e2af89ea9b0ed11` | 30 / 2 | 139 / 0 | Both are figure captions with math typography; seen on page 6 |
| P-2026-15 (raw) | `8e855a9c4c715396949af5babc94abcd6c3ae141fea5ea65eadaa48f9b2cb6f7` | 12 / 0 | 91 / 1 | "1,53" is F(1, 53), present |

The `-layout` runs for P-2026-14 and P-2026-15 missed many quotes because of the two columns, so the raw runs are the ones reported.

**Recomputed by one-line Python**
- Line ratio 124.89 / 83.08 = 1.50.
- Path model: 0.065 + 0.177 − 0.204 = 0.038.
- Table 7 differences match within rounding.
- 4.15 / 27 = 15.37%.
- 59 − 4 = 55.

**Repository checks**
- Repository validator, evidence-state check, `hypothesis_register.py check` and RI `verify` passed.
- Unit tests: 298, OK.
- Repository Gate not run: the reviewed head is `main`, with no candidate diff.

## Per source
All four rows rightly read `Cannot distinguish`. None varies volume per receiver against checking time, or follows shallower checking to later understanding or detection. No E3 cap applies to any of them: none is a vendor study of its own customers' or users' data that the result would promote.

**P-2025-02 (METR)**
- Card statement confirmed (App. C.2): five issues from one internal repository, manual scoring "as if they were reviewing PRs", 3.5 and 8 minutes per run, "all issues being faster to score than to complete".
- Direction: not `Weakens` for HUM-3. The exercise compares scoring with human implementation time, not with generation time, has no content measure and no later outcome. REV-1's `Weakens` concerns a different claim, and the card says so.
- It should stay a row: time to score against time to write is a pre-registered neighbour, and it keeps the unfavourable observation visible.
- Strength derived `Weak` (descriptive; two major concerns for this result, selection and precision; neighbouring outcome). Matches.

**P-2026-05 (Shen–Tamkin)**
- Confirmed: randomised, 26 per arm, immediate unassisted quiz lower with AI (d = 0.738, p = .010).
- `Cannot distinguish`: HUM-1 predicts the same without a volume mechanism.
- Strength `Weak` (randomised; one major concern, conflict of interest; neighbouring outcome, so rule 2 does not apply). Matches.
- See finding 1.

**P-2026-14 (Balepur)**
- Confirmed: 54 students, 27 per arm; lower comprehension on three of four question types; change questions 0.741 against 0.750; extension total effect 0.038 (SE 0.103, p = .712); initial-task lines 124.89 against 83.08; auto-accept 0.615 (n = 6) against file-by-file 0.777 (n = 7).
- The 1.5 times more lines is between-arm and confounded with who wrote them, as the card says. So it is not a test of volume per receiver.
- Strength `Weak`, with the E6 record matching (Moderate / Weak, resolved at the cautious value). I agree for the aggregate result; see note N1.

**P-2026-15 (Bergh)**
- Confirmed: 55 analysed (29 and 26); recall 0.41 against 0.53 immediately and 0.39 against 0.52 at 48 hours; interaction p = .391; "pseudo-randomly assigned".
- The paper has no data or code availability statement. The Google.org grant is acknowledged.
- Strength `Weak` (two major concerns; neighbouring outcome). Matches.

**States and independence**
- All four briefs are `Reviewed brief` / `Verified`, and their `current_use` includes the register and agrees with the registry rows.
- The four families are separate studies with separate data.
- The E6 values for these pairs match the matrix.

## Material findings

### 1. "Understanding of one's own AI-assisted work" is not what P-2026-05 measured
- **Severity:** material as a statement of fact, low impact. No row, strength or verdict depends on it.
- **Location:** `research/hypotheses/HUM-3/card.md` lines 215–219 (the *Self-check* bullet), generated into `report/appendices/mechanism-hypotheses.md` lines 3442–3446.
- **Problem:** the lead sentence says all three studies find lower understanding of one's own work.
  - The P-2026-05 quiz has 14 questions on concepts of the Trio library (§4.2), not on the participant's own code. The questions were identical across groups (§6.4).
  - P-2026-14 and P-2026-15 did ask about the participant's own code.
- **Present text:**
  > `experiment find lower understanding of one's own AI-assisted work, in short`
  > `sessions with students, novices or online participants: lower immediate`
  > `unassisted quiz performance (P-2026-05), lower comprehension of one's own`
- **Replacement:**
  > `experiment find lower understanding after AI-assisted work, in short`
  > `sessions with students, novices or online participants: lower immediate`
  > `unassisted quiz performance on the newly used library (P-2026-05), lower comprehension of one's own`
- **Apply in:** `card.md`, then `python3 tools/hypothesis_register.py build`, then the usual records and RI rebuild. A search found no other current copy. The similar phrase in the 2026-12-17 implementation record is dated history.

## Non-material points

**N1. Balepur Table 7 uncertainty.**
- Table 7 (Appendix, page 20) prints "±" beside each group mean per question type, for example 0.701 ± 0.022 against 0.793 ± 0.037. The paper does not say what "±" is. The brief does not record these values.
- The card's "without an interval or standard error" holds for the difference and for the aggregate comprehension result.
- If per-type "±" were taken as standard errors, a rater could argue `Moderate`. I keep `Weak`: the term is undefined and attaches to group means, not to the contrast.
- Optional wording: "without a stated interval or standard error for the difference". Recording the values in the brief would be a brief change under its own flow.

**N2. Balepur figures the brief does not carry.**
- Figure 4(d) labels the aggregate code-reasoning difference p = 0.08, d = 0.5, while code recall is p = 0.00, d = 1.3. The card's "three of four question types" is correct.
- Figure 6 shows the group coefficient's interval crossing zero, although §4.3 says agent users are "still" significantly lower. That model has a group-by-background interaction, so the coefficient is not the average group effect. The path model (Figure 9) gives −0.19, p < .001.

**N3. Shen–Tamkin active time.** §§6.1 and 6.3 and Figure 16 report AI interaction time and much less active coding time with AI. The brief does not record this. It is coding time, not checking time against volume, so no row or card statement changes.

**N4. For the maintainer: P-2026-14 §5.3 and Figure 8 (the reading the card lists as still to do).**
- *What they contain:* among agent users only, four separate regressions predict comprehension from z-scored measures of the final JavaScript file: lines of code, volume, entropy and share of comment lines.
- *Estimates:* no numbers are printed. Read approximately from the figure, lines, volume and comments are slightly negative and entropy slightly positive. **All four 95% intervals include zero.**
- *Authors' wording:* "fewer lines, comments, and volume had higher comprehension". They do not say the intervals include zero, and §5 calls these analyses exploratory.
- *Bearing on HUM-3:* this is the nearest thing in these four sources to a link between content size and comprehension. It is within one arm, one task per person, not randomised and imprecise. It could be mentioned in the mechanism row's text, but cannot make the row `Supports` or `Weakens`. Any mention should say the intervals include zero, which is not evidence of no relation.

## Limits
- Part C only: other rows, the premise and remedy matrices and the register's system model were not judged.
- Originals were read in the sections relevant to these rows, not cover to cover. Figure values in N4 are read by eye.
- The reading of P-2025-01 that the card lists as still to do is outside this part.
- Dated review and implementation records were not audited for defects beyond the points above.
- The model-level non-independence stated at the top applies.

## Outcome
**Corrections required**: apply finding 1. A repeat review needs only the changed sentence, the rebuilt register and the records.
