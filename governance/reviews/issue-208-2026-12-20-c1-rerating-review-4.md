# Issue #208 AC-7: fourth independent review (short check) of the C1 re-rating: third rater

- **Reviewer model ID:** claude-sonnet-5-5. I run on the same model as rater A and as reviews 1 to 3, in a separate session. I did not rate and had no access to the author's notes or the raters' prompts.
- **Author:** claude-fable-5-2. Rater B is claude-opus-5-5. Rater C is claude-haiku-5-5.
- **Date:** 2026-12-20
- **Reviewed head:** 8e63236. **Previous reviewed head:** d7828b9 (record-only f16d4cd after it). **Base:** 52fde9c.
- **Worktree:** `/tmp/rvc1d`, read-only. Everything that writes ran in a copy at `/tmp/rvc4-scratch/wt`.
- **Authority:** this report carries no user authority.
- **Unverified author statements:** I could not verify two things. One is the automated review of PR #218 and its finding. The other is the maintainer decisions the records cite, including the decision card "Fix, then one short check".
- **Reliance on earlier reviews:** I rely on reviews 1 to 3 for everything `git diff f16d4cd 8e63236` does not touch (matrices, cards, briefs, the 69 derivations).

## Outcome: Corrections required

- **Finding 1 is material.** The cards still tell readers that the two raters of the E6 pair "agreed on every row". The third rating shows that is no longer true for the pair that meets E6's non-author condition.
- **Findings 2 to 6 are non-material.** Finding 3 is a maintainer decision on haiku, and it does not block.
- **What holds:** every matrix value holds. I chose the same values as review 1 for both differing pairs, so no matrix value changes.
- **Commands:** all commands pass.
- **Round limit:** this would be the third `Corrections required` on this change. Under `AGENTS.md` and `governance/independent-review.md` (M9), the maintainer decides how to proceed (correct, or accept with a recorded limit). I do not claim `Confirmed`.

## Start-of-work declaration (role: independent-reviewer)

- **Issue and plan:** active issue #208, AC-7. Live master plan #143. Scope approval is the author's unverified statement.
- **Flow:** independent review of a hypothesis-assessment change (E1 derived verdicts, E6 blind double rating). This is a short check of the last diff, under the round-limit rule.
- **In scope:**
  - The rating record, the implementation record and the work record.
  - `CHANGELOG.md`, `governance/memory.md` and the regenerated Repository Intelligence (RI) context.
  - Source IDs: none changed. I read the briefs of P-2026-13 and P-2026-14 whole.
- **Evidence review and integration audit:** not required.
- **Content synchronization assessment:** required of the author. I checked the surfaces the last diff touches, and the reader-facing cards it did not touch.
- **Independent reviewer:** I am the reviewer.
- **Substantive-change discussion:** may be triggered by the haiku question (finding 3). It is left to the maintainer.

## What I read in full (Read tool, first line to last, paged where long)

Nothing mandatory was read in part.

- `AGENTS.md` (1–511, two reads), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `governance/independent-review.md`, `research/models.yaml`.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections.
- Reviews 1, 2 and 3 (219, 223 and 145 lines).
- The rating record (560 lines, three reads: the rater A, B and C tables, the six reading statements for each of the three raters, the discarded sessions, the scopes text and Limits).
- The implementation record (225 lines) and the work record (46 lines).
- The whole `git diff f16d4cd 8e63236`:
  - The tool output truncated at 50 KB.
  - I read the rest from the rating record itself, saved the rating-record diff to my scratch directory and read its tail.
  - I checked that the numstat matches: 144 added lines and 1 removed line in the rating record.
  - I read all 12 changed lines of `agent-context.json`.
- Both briefs: `evidence/primary/2026-kaufman-llm-assertion-judgment.md` (P-2026-13, 301 lines) and `evidence/primary/2026-balepur-agent-comprehension.md` (P-2026-14, 348 lines).
- `research/hypotheses/COD-1/matrix-correct-accepted-useful-change.md` and `research/hypotheses/REV-2/matrix-tested-ai-review-aids.md`.

I also read or sampled these, not in full:

- `.claude/agents/strength-rater.md` (read, 28 lines).
- `evidence/SOURCES.md` at 52fde9c (searched).
- The "Design class and number of major concerns" line of all 26 briefs.
- The card paragraphs in `COD.md`, `REV.md` and `register.md` that name the raters.

## Originals and E7

I opened no original and used no network. E7 `claim_check`: **not checked**, because I have no original text and no SHA-256. The last diff adds no quote or number to any brief.

## Commands and scripts

All ran in `/tmp/rvc4-scratch/wt` (a copy at 8e63236). Nothing was written into `/tmp/rvc1d`.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 52fde9c --head 8e63236` | Repository Gate passed |
| `python3 -I /tmp/rvc4-scratch/scr/cmp.py` (my script; parses the A, B and C tables and the nine matrices) | see item 2 |
| `python3 -I tools/rating_compare.py` on A.md, B.md and C.md extracted into `/tmp/rvc4-scratch` | see item 2 |
| `git log --format=%b f16d4cd \| grep -ic co-authored-by`, a Python pass over `git log` trailers, and a trailer pass limited to the register and hypothesis paths | see item 2 |
| `git diff --stat f16d4cd 8e63236`, `git diff --stat 52fde9c 8e63236`, `git diff --numstat`, and greps of the cards, records and the base-commit `SOURCES.md` and `hypothesis-evaluation.md` | see items 4 to 6 |

## 1. Rule question

### (a) Is the author's statement correct that rater B's model authored C1 rows? Yes.

- **E6 text** (`governance/hypothesis-evaluation.md` line 671): "…so the two ratings come from two different models, neither of which authored the rows; when the author used one of them, another model takes its place."
- **`AGENTS.md`, *Reviewer model***: "runs on a model that did not author the work it checks, as `research/models.yaml` assigns".
- **Repository evidence:** I checked every non-merge commit that touches `report/appendices/mechanism-hypotheses.md` or `research/hypotheses` at f16d4cd. There are 52 such commits. 33 carry a Claude Opus 5.5 trailer and 19 carry a Claude Fable 5.2 trailer. None carries any other name.
- **The C1 matrix files:** their commits are 13864f7 (2026-12-15 split and re-derivation) and da8cc7e (2026-12-16 E3 cap), both Opus 5.5, plus the #208 commits, which are Fable 5.2.
- **Conclusion:** rater B's model (opus) authored C1 rows, so its rating does not meet the non-author condition. The rating record's own limits bullet says the same.
- **Whole-history figures:** `git log --format=%b f16d4cd | grep -ic co-authored-by` gives 322. The history holds 380 commits (381 at 8e63236, with 323 trailers). 185 trailers name Fable 5.2 and 137 name Opus 5.5. No trailer names Sonnet or Haiku. 58 commits carry none, and those are merges and similar. All 52 non-merge commits touching the register and hypothesis paths carry a trailer.
- **Wording:** the record writes "of the 380 commits on this branch". The correct description is the 380 commits reachable from the head, not this branch's own five. This is non-material (finding 6).

### (b) Does the pair A (sonnet) and C (haiku) meet E6's conditions? Yes, on the record and on my path-limited check.

- **Two blind raters:**
  - Each of the six rater C sessions states that it saw no prior strength value, matrix value or card rationale.
  - They read more than instructed: the whole scopes file, the whole of `governance/hypothesis-evaluation.md` and all of `evidence/SOURCES.md`. Some rater A sessions did the same (group 3: whole scopes; group 4: all of `SOURCES.md`; groups 3 to 6: whole scopes).
  - I checked what that extra reading could expose, at 52fde9c:
    - `evidence/SOURCES.md` has no capitalised Weak, Moderate or Strong. A case-insensitive search finds two lower-case hits that are not ratings: "moderate ones" in the P-2025-19 row (line 93) and "strong claims" (line 170).
    - `hypothesis-evaluation.md` at 52fde9c is identical to the head. It names no row strength. It names P-2026-04 and P-2024-07 only in the E3 cap, as "at most `Weak`", and every rater applied that cap.
    - The 95-line scopes text names no source, row, direction or strength. The only hit is the word "weaken" in card text.
- **Different models:** sonnet and haiku differ.
- **Neither authored the rows:** see (a). The record's own check is hedged correctly ("not proof that no sonnet or haiku session ever wrote a C1 row"). My path-limited trailer check is stronger evidence than the record's whole-history figure, but it also cannot prove the absence of authorship by an unnamed session.
- **One process caveat:** the calling session (fable, the author) knew the values of A and B and the matrices when it ran rater C. The rater sessions were given none of them. This is disclosed in the record.

### (c) Haiku is not named in `research/models.yaml`. Is that acceptable without prior approval?

**My judgment:**
- The rules as written do not require prior maintainer approval for a replacement model.
- Final acceptance of the departure is the maintainer's, because the rules are silent on this case.
- It does not block the matrix values.

**Rule text I rely on:**

- **E6** (line 671): "when the author used one of them, another model takes its place". This is generic. It does not limit the replacement to models named in the file.
- **`research/models.yaml` strength-rater note:** "neither may be the model that authored the rows (if it is, use opus in its place)". This is the file's only fallback. Opus is also an author here, so the file's fallback fails. It has no further fallback.
- **File header:** "when the author ran on the role's default model, use `alternate` instead and name both models in the record". It does not forbid a model outside the list.
- **`AGENTS.md`:** the clause "as `research/models.yaml` assigns" is the one that can be read strictly. On that reading haiku, which the file names only for `decision-digest`, is a departure. The same `AGENTS.md` says to escalate unresolved ambiguity, to preserve the stricter interpretation, and that governance changes need the maintainer. Adding a fallback to `models.yaml` is therefore a maintainer decision and was rightly not done here.

**Why it does not block:**

- Haiku satisfies the substance of every rule: non-author, a different model from A, blind, and a named model ID.
- The departure is disclosed in the rating record (*Limits*), the implementation record, `governance/memory.md`, and `CHANGELOG.md` (partly; see finding 6).
- Every matrix value is either agreed by A and C (67 rows) or resolved by the reviewer (2 rows). If the maintainer rejects haiku, rater A's values still equal the matrix on 68 of 69 rows, and the two reviewer-resolved rows stay as resolved. No matrix value changes.

## 2. Transcription and counts (my script; nothing written into the worktree)

I extracted the rater A, B and C tables from a copy of the rating record.

| Check | Result |
| --- | --- |
| Rows per rater | 69 each |
| Duplicates | none |
| Key sets | A, B and C cover the same 69 (Source ID, Hypothesis) pairs. The one exception is rater C's cell `TST-1 (Table 2 and §4.1.1 DiD estimates)` for P-2025-12. The record names it and says the tables are "as returned". |
| A against B | 69 of 69 agree (100%), kappa 1.000 (`tools/rating_compare.py`) |
| A against C, with the cell normalised | 69 rated by both, 67 agreed (97.1%), kappa 0.818 |
| B against C | the same figures and the same two pairs |
| The two differing pairs | P-2026-13 in REV-2 (tested AI review aids) and P-2026-14 in COD-1 (correct accepted useful change) |
| Moderate and Weak counts | A: 7 and 62. B: 7 and 62. C: 5 and 64. Matrices: 6 and 63. |
| Rater C against the matrices | equal on 68 of 69 rows; the exception is P-2026-14 in COD-1 (correct accepted useful change) (C `Weak`, matrix `Moderate`) |
| Rater A against the matrices | one difference, P-2026-13 in REV-2 (tested AI review aids) (A `Moderate`, matrix `Weak`) |
| `tools/rating_compare.py` on the tables exactly as printed | 68 rated by both and 66 agreed, plus two "only rater" lines, because of the changed cell. The record's 69 and 67 figures hold only after the cell is normalised. The record says so in its rater C paragraph. Observation only. |

**Quoted fragments of rater C's reasons:**

- "judgment of single generated assertions outside review, no review time": present in group 6, P-2026-13, tested AI review aids.
- "If the row instead relied on the extension result (SE reported, Minor) it would derive Moderate": present in group 2, P-2026-14.
- The record's description of rater C's P-2026-14 reading ("rely on the initial-task result, for which the brief records no uncertainty") matches the table.
- Raters A and B state the same condition from the other side: A "matches only if the row relies on a result with a standard error", and B gives the same caveat.

**Reading statements:** rater C's six sessions each end with "claude-haiku-5-5". The group sizes are 9, 9, 15, 13, 8 and 15, which sum to 69. Each states it read the whole scopes file, the whole `hypothesis-evaluation.md` and all of `evidence/SOURCES.md`. The statements give "174 lines" for `SOURCES.md`. The base file has 173 lines. This is as returned, and I treat it as an observation only.

**Brief counts:** the "Design class and number of major concerns" line of all 26 briefs matches the counts the raters state. For P-2026-14 the brief says "randomised; no major concerns".

## 3. The two differing pairs (E6: the reviewer chooses)

### P-2026-13 in REV-2 (tested AI review aids): I choose `Weak`. This is the matrix value, and I agree with review 1.

- **Brief checklist:**
  - Design: quasi-experimental. Count: no major concerns.
  - Precision: Minor concern ("a p-value and odds ratio … but no interval in the brief").
  - Measurement validity: Minor concern. It reads: "a direct measure of judgment accuracy in this task, but not of production review".
- **Rubric text:**
  - A result with a test statistic or p-value alone "does not" have reported uncertainty.
  - "A design that would be `Strong` but with indirect fit" "does not match that clause and derives `Weak` unless another clause of rule 2 applies".
  - So the result derives `Moderate` only if fit is direct (rule 2, first clause). With indirect fit it derives `Weak` under rule 3.
- **Fit:**
  - The scopes text lists "judgment of single generated assertions outside review" among the neighbours for this part.
  - Kaufman's task is exactly that: judging one `assert` postcondition. The brief says it is "not production review".
  - The card classes assertion judgment as a neighbour in three places, which reviews 1 and 2 verified.
  - The part statement's words "judgment accuracy" can be read as direct, which is why raters A and B did so. The specific neighbour entry governs over the general phrase.
  - Rater C read it as a neighbour and gave `Weak`. E6 says the more cautious value applies while a reading is in doubt.
- **Consequence:** I choose `Weak`. No contrary row stays material, so the ungraded `Open` form stands. No change to the matrix.

### P-2026-14 in COD-1 (correct accepted useful change): I choose `Moderate`, with lower confidence. This is the matrix value and equals review 1's.

The value depends on which result the row relies on. All four conditional ratings agree that it is `Moderate` if the row relies on the extension result and `Weak` otherwise. Rater C and the discarded first rater A session read it the cautious way. Rater A, rater B and review 1 read it the other way.

- **Brief checklist:**
  - Design: randomised. Count: "no major concerns".
  - Precision: Minor concern for the comprehension result (a p-bound and a d-bound), and Minor concern for the extension result (total effect 0.038, SE 0.103).
  - The initial-task group means are figure-only and not read. The brief says "A magnitude for any Figure 4 outcome must not be used in the repository until the figure is read".
- **Why the extension result:**
  - The only task-correctness result with a recorded uncertainty is the extension result.
  - The brief's COD-1 entry names it with its statistic.
  - A row cannot rest on the initial-task magnitude, because the brief bars its use.
- **The cautious reading's weak point:** rater C's "1 major concern … blank precision mark" departs from the brief's count (the precision item carries a mark, Minor, with a note on Figure 4). That is a rater departure from the checklist and does not change C's value.
- **Derivation on the extension result:** randomised, no major concern, an SE reported (Minor: wide against the estimate), neighbouring fit. Rule 2, second clause: it would be `Strong` with direct fit, so `Moderate`.
- **Why this is not firm:**
  - The brief's COD-1 entry also names the initial gain, which has no recorded uncertainty.
  - Taken alone, that reading gives `Weak` (the record's *Limits* bullet says so, and it is correct).
  - Sessions split 3 to 2 on which result the row relies on.
- **Consequence:** the row is `Cannot distinguish`, so it counts for no verdict, whichever value stands. `Weak` would also be a valid E6 resolution if the maintainer prefers the cautious reading. The brief's own open Flow C note may change the inputs.
- **Independence limit:** I am the same model as rater A and as reviews 1 to 3. My agreement with review 1 is not a diversity check.

**No fix list is required for either pair.** Had I chosen `Weak` for P-2026-14, the exact files to change would have been:
- The matrix row, the `COD.md` paragraph ("Six rows change", "Five `Cannot distinguish` rows"), `CHANGELOG.md`, `governance/memory.md`.
- The rating record (Outcome counts, the rows-that-rise table, the Resolutions section, the derived-verdict table).
- The work record `[changelog].reason`, the `register.md` status sentence ("ten rows change"), and the rebuilt register and RI.

## 4. Rater C's process (from the record)

- **What the record says, and what I verified:**
  - Six sessions, one per group, with the same prompts, sanitized copies and scopes (unverifiable by me).
  - The record states that the calling message added that reading is mandatory, and that a session on opus or sonnet must stop.
  - The tables are "as returned", the model ID is claude-haiku-5-5 in each session, and every statement says no prior strength value was seen.
- **Extra reading, checked:** I checked its content at 52fde9c (item 1b). Exposure to a strength label is nil. The one residual is the E3 cap naming P-2026-04, "at most `Weak`". Every rater applied that cap.
- **Scopes:** the scopes include one gloss that is not a card sentence ("a source is direct only if it measures both sides"). Review 1 recorded it as non-material, and I agree. The retrospective pre-registration limit also carries over.
- **The group 2 limit** about "a missing precision mark" for P-2026-14: it is correct in both parts.
  - The checklist's count is no major concern.
  - With that count, the initial-task reading also gives `Weak`: no reported uncertainty means the rule-2 indirect-fit clause fails, so rule 3 applies.
  - So the value does not depend on rater C's major-concern reading.
- **Limit wording on rater B** ("kept as a third rating only") is consistent with the rest of the record, apart from the headings and phrases in finding 2.

## 5. Every other sentence added or changed in the last diff

All of these are supported by the tables and the repository, except where a finding says otherwise.

- **Rating record:**
  - The paragraph *Third rater, added after the automated review of PR #218*. The model facts and the authorship figures are true (item 1). The existence and content of the automated review is the author's unverified statement.
  - The *With rater C* paragraph and its two bullets. The counts, kappa and quoted fragments are verified (item 2).
  - The *After rater C* paragraph. It correctly says A and C differ on the two pairs already resolved. It correctly says the more cautious value for P-2026-14 is `Weak`, and that the row counts for no verdict under either value.
  - The changed *One model family* bullet and the four added *Limits* bullets. They are supported, apart from the SOURCES.md search wording and the "380 commits" wording (finding 6).
  - The new rater C section: six tables, six reading statements, six model IDs. It matches the diff.
- **Implementation record:** the new section *Automated review finding on rater B, and a third rater* is supported by the rating record and the diff. One pointer is wrong: "the rating record (second paragraph, …)". The new text is the third paragraph (finding 5).
- **Work record:** the added comment block matches the diff. `independent_review = "Review unavailable"` is a non-confirming placeholder.
- **`CHANGELOG.md`:** "Three blind raters on different models … The two on models that are not recorded as having written any of the rows agreed on 67 of 69; the independent reviewer resolved the two rows on which they differ. Ten rows change strength …" Every statement is supported.
- **`governance/memory.md`:** the line is supported ("three raters", "sonnet, haiku … 67 of 69", "haiku is not named for the role", "ten rows change").

**Stale or contradictory statements caused by rater C:** see findings 1 and 2.

## 6. Scope

- `git diff --stat f16d4cd 8e63236` lists six files:
  - `CHANGELOG.md` (1 line)
  - `governance/memory.md` (1 line)
  - `governance/repository-intelligence/agent-context.json` (regenerated)
  - the implementation record (28 added lines)
  - the rating record (144 added lines, 1 removed)
  - the work record
- Not in the last diff: any matrix file, card, `register.md`, generated register, brief, registry row, rule, tool or review file. Reviews 1 to 3 are unchanged.
- `git diff --stat 52fde9c 8e63236` lists 18 files (15 in review 3's count plus these). All are within the stated scope. None is under `evidence/` or `protocols/`.
- The work record's `independent_review = "Review unavailable"` is a non-confirming placeholder. The comments name the third rater and the request for a fourth review.

## Findings

**1. MATERIAL (model and count fact). The cards still say that the E6 pair of raters "agreed on every row".** The files are `research/hypotheses/nodes/COD.md` and `research/hypotheses/nodes/REV.md`, and the generated `report/appendices/mechanism-hypotheses.md`.

- **The problem:**
  - After rater C, the pair that meets E6's non-author condition is A and C. They differ on exactly the two rows the cards discuss.
  - The cards describe the 2026-12-20 rating as "two blind raters on different models (E6)", say they "agreed on every row", and say "Both blind raters judged Kaufman et al.'s fit direct".
  - Those statements describe A and B only. A reader of the register would take them as the E6 pair, which the record now says is a different pair.
  - The last diff did not change any card, so these statements are now incomplete without being marked as the earlier state.
- **Locations** (the register is generated, so edit the node files and run `python3 tools/hypothesis_register.py build`):
  - `COD.md` lines 203–206 (generated register lines 1942–1945)
  - `REV.md` lines 310–313 and 327–328 (generated register lines 2438–2440 and 2454)
  - `COD.md` lines 299–301 is true for A and C as well, and needs only the optional change below.
- **Exact fix:**
  - In `COD.md`, in the paragraph starting "**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** Every row of", replace "was rated again by two blind raters on different models (E6)," with "was rated again by blind raters on different models (E6),". Replace "The two raters agreed on every row." with:

    "The first two raters (claude-sonnet-5-5 and claude-opus-5-5) agreed on every row. Rater B's model authored C1 rows, so a third rater on claude-haiku-5-5 rated every row too, and the pair that meets E6's non-author condition (the first and the third) agrees on every row of this matrix except Balepur et al. (P-2026-14), which the third rater gave `Weak` on the initial-task reading; the independent reviewer's resolution below stands."
  - In `REV.md`, in the paragraph starting "**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** Every row of", replace "was rated again by two blind raters on different models (E6)," with "was rated again by blind raters on different models (E6),". Replace "The raters agreed on every row." with:

    "The first two raters (claude-sonnet-5-5 and claude-opus-5-5) agreed on every row. Rater B's model authored C1 rows, so a third rater on claude-haiku-5-5 rated every row too, and the pair that meets E6's non-author condition (the first and the third) agrees on every row of these four matrices except Kaufman et al. (P-2026-13) in REV-2 (tested AI review aids), which the third rater gave `Weak`, the value chosen below."

    Replace "Both blind raters judged Kaufman et al.'s fit direct and gave `Moderate`, each noting that an indirect reading gives `Weak`;" with "The first two blind raters judged Kaufman et al.'s fit direct and gave `Moderate`, each noting that an indirect reading gives `Weak`, and the third rater gave `Weak` on the indirect reading;".
  - Optional, in `COD.md` lines 299–301: replace "two blind raters on different models rated every row of the matrix below" with "blind raters on different models rated every row of the matrix below". The following sentence "They agreed on every row." stays true for all three raters.
  - Rebuild: `python3 tools/hypothesis_register.py build`, then RI `build` and `verify`.
- **Consequence:** no matrix value, verdict, summary row or assessment changes. These are card text edits only.
- **If the maintainer prefers not to edit cards:** they can accept this as a recorded limit. That is not `Confirmed`.

**2. NON-MATERIAL. The rating and implementation records keep unmarked present-tense statements that describe raters A and B as "the two raters".**

- **Locations:**
  - Rating record line 5: "the two raters are the two the rule names for an author on fable". The next paragraph corrects it, but the sentence is not marked.
  - Rating record line 20: "each group was rated once by each model".
  - Rating record line 43: "Agreement rate for cluster C1 in this record: 69 of 69" (true for A against B). E6 asks for the rate per cluster, and there are now two figures. The next paragraph gives the non-author pair (67 of 69).
  - Rating record line 54: "Reason (both raters, …)".
  - Rating record lines 212 and 297: the headings "tables of record" for rater B, where line 108 says B's ratings are "a third rating only".
  - Implementation record lines 19–20: "twelve sessions of record". It is now 18, and the declaration lies before the "Current state" paragraph's covered span.
  - Implementation record lines 49–55: "rated twice, blind, on two models … 69 of 69 agree".
- **Exact fix:** add this paragraph to the rating record directly after the *Third rater* paragraph:

  "**Reading this record after rater C.** Statements in this record that speak of 'the two raters', 'both raters', 'the tables of record' or '69 of 69' describe raters A and B as first recorded. With rater C, the pair that meets the non-author condition of E6 is rater A and rater C (67 of 69). Rater B's tables are a third rating only."

  And append to the *Current state* paragraph of the implementation record (line 10): "The section *Automated review finding on rater B, and a third rater* below is also current: there are three raters of record (18 sessions); the declaration's 'twelve sessions of record' and the 'rated twice, blind, on two models … 69 of 69' statement in *What was done* describe raters A and B as first submitted."
- **Why non-material:** each statement is true as history, and the corrections already sit in adjacent text. An edit to either record would need a further check.

**3. NON-MATERIAL (maintainer decision; does not block). Rater C's model is outside `research/models.yaml` for `strength-rater`.**

- I judged in item 1(c) that E6's text ("another model takes its place") permits it without prior approval.
- `AGENTS.md`'s "as `research/models.yaml` assigns" leaves a strict reading, and the file has no fallback when the default's alternate and its stated replacement both authored rows. Only the maintainer can accept the departure or add a fallback.
- It does not change any matrix value (item 1(c)), and the departure is recorded (rating record *Limits*, memory).
- **Optional fix:** add to the `CHANGELOG.md` entry, after "agreed on 67 of 69;" the clause "(the third rater's model, haiku, is not named for the role in `research/models.yaml`; the maintainer may reject it);". Not required.

**4. NON-MATERIAL. The wording of the SOURCES.md search statement.**

- **Location:** rating record, *Limits*, bullet "Rater C read more than instructed".
- **Text now:** "A search of `evidence/SOURCES.md` at 52fde9c for the words Weak, Moderate and Strong finds nothing."
- **Problem:** this is true for the capitalised labels. A case-insensitive search finds two hits that are not ratings: "moderate ones" (P-2025-19 row, line 93) and "strong claims" (line 170). The same bullet says `hypothesis-evaluation.md` "gives no row strength for any C1 pair". That is true, but its E3 cap sentence sets a ceiling ("at most `Weak`") for P-2026-04, which every rater applied.
- **Exact fix:** replace "finds nothing" with "finds no capitalised strength label (two lower-case hits, 'moderate ones' in the P-2025-19 row and 'strong claims' in note 8, are not ratings)", and replace "gives no row strength for any C1 pair" with "gives no row strength for any C1 pair; its E3 cap sets 'at most `Weak`' for P-2026-04, which every rater was told to apply".

**5. NON-MATERIAL. Two pointers to "the second paragraph".**

- **Location 1:** rating record, "Rater C" section intro: "(see the second paragraph of this record)".
- **Location 2:** implementation record, new section: "the rating record (second paragraph, *Outcome*, …)".
- **Problem:** the text they point to is the paragraph *Third rater, added after the automated review of PR #218*, which is the third paragraph.
- **Exact fix:** in both places, replace "the second paragraph" with "the paragraph *Third rater* at the top".

**6. NON-MATERIAL. "Of the 380 commits on this branch".**

- **Location:** rating record, *Third rater* paragraph.
- **Problem:** 380 is the number of commits reachable from f16d4cd (the whole history). The branch's own commits since `main` number five.
- **Exact fix:** replace "of the 380 commits on this branch" with "of the 380 commits reachable from the branch head before this change (the whole history)". My own path-limited figure may be added: "all 52 non-merge commits that touch the register or the hypothesis files carry an Opus 5.5 or Fable 5.2 trailer".

## Limits that carry over

- **No originals opened, no network.** E7 `claim_check` was not run.
- **Blindness is assessed from the record.** I did not open `/tmp/rate5`, the sanitized copies or the prompts. Statements about the calling message and the six prompt files rest on the record.
- **One model family.** I am the same model as rater A and as reviews 1 to 3. This is not the model-diversity check of `governance/independent-review.md`. All three raters are Claude models.
- **Rater C's model is outside `research/models.yaml`.** The departure is left to the maintainer (finding 3).
- **The reading questions left with PR #216 and PR #217** are left to the maintainer. I re-marked no checklist item.
- **The two reviewer-resolved rows** (P-2026-13 and P-2026-14) stay open to maintainer overrule. P-2026-14's value depends on a reading (item 3).
- **The P-2025-13 caveat** (the All Hands AI conflict-of-interest default) carries over. It affects only a `Cannot distinguish` row.
- **The author's statements** about the automated review of PR #218, the maintainer decisions and the PR's state are unverified.
- **This review is not a verification.** It promotes no source and changes no state.

## Outcome

**Corrections required.**

- **Required:** finding 1, as card text edits plus the register and RI rebuild, followed by a further short check.
- **Recommended, non-material:** findings 2 and 4 to 6.
- **Maintainer's decision:** finding 3 (haiku), and the round limit.
- **If the maintainer instead accepts finding 1 as a recorded limit:** that acceptance is not a review outcome.
- **Not held back:** every matrix value, verdict and count that depends on the ratings is correct. I choose the same two values as the matrix.
- **If the author corrects finding 1:** I expect `Confirmed` for the corrected head. I would check only the three card paragraphs, the rebuilt register and RI, and the unchanged matrices.
