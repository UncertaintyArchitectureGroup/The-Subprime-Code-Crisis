# Issue #236, step 2: the authors' code for P-2026-12 (Flow D) — independent review 2

**Outcome: Corrections required.** There are two material points.
- **M1.** The brief leaves out a rule that v4 prints on page 4 for which review events are automated. Several statements about the reviewer pool are therefore false or too strong.
- **M2.** A sentence added after review 1 fixes the measurement mark for the load ratio. It gives no reason, conflicts with the sentence before it, and can decide a rating that belongs to step 4.

All sixteen corrections of review 1 were applied. No matrix row, label, strength, mark, state or date changed. Both points can be fixed by rewording.

- **Reviewer:** `claude-opus-5-6`, a Claude-family model, independent-reviewer role, clean session.
- **Author of the change and corrections:** `claude-fable-5-2`.
- **Review 1:** `claude-sonnet-5-6`, at head `d6dc31045839159220c9cd158fb6501985c205e9`, `Corrections required`.
- **Finished:** 2026-12-27. The last `date -u` gave 13:36:50 UTC, just before this report was written.
- **Reviewed head:** `1f046534262d610bb503574b3d5f936b3ff2bbd7`. **Base:** `origin/main` `749f8334534a64a50c2674ed3734c327c121ed0f`.

## Start-of-work declaration

- **Scope:** issue #236, step 2; Flow D with same-PR final verification; round 2.
- **Governance files read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file and the two skills
  - `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `work-records/README.md`
  - `evidence/README.md`
- **Sections read:** the named sections of `hypothesis-evaluation.md` and `templates.md`.
- **Change files read:** review 1, the implementation record, the work record, the diff `d6dc310..1f04653` without `agent-context.json`, and the named parts of the brief, the HUM-3 card, `nodes/REV.md` and `register.md`.
- **Read only in part:** `evidence/SOURCES.md` (the P-2026-12 row).
- **Not read:** the author's notes and the first reviewer's worktree.

## Originals opened

- **arXiv listing:** v4 (Tue, 1 Dec 2026 01:06:45 UTC) is the latest of four versions.
- **v4 PDF:** SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`, equal to the brief's. The `pdftotext` output is `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`. I viewed page 15 as an image and read Figure 4 (p. 6) from the PDF's vector coordinates.
- **Code:** cloned from `https://github.com/CMUSTRUDEL/2x-mandate`. Head and only remote branch: `eb565755e3c3d950639912aa19573035c0b13168`. `find . -maxdepth 1 -name '*:*'` printed nothing. **Nothing from the clone was executed.** I read it with git, `cat` and `sed`, and with a `python3 -I` script kept outside it.
- **Issue #236:** body and comment 8119750270, through `gh api`.

## Commands and results

| Command | Result |
|---|---|
| `repository_validator` | Passed |
| `evidence_state_check` | Passed |
| `repository_intelligence.py … verify` | Fresh |
| `hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `unittest discover` | 371 tests, OK |
| `repository_gate.py --base 749f833 --head HEAD` | One issue: the work record's `independent_review` (expected, not a finding) |
| `git merge-base --is-ancestor origin/main HEAD` after fetch | Up to date |
| `claim_check.py` against v4 | Quotes 82 found, 44 not; numbers 531 found, 9 not |
| `claim_check.py` against my combined text | Quotes 111 found, 15 not; numbers 532 found, 8 not |

## Were the corrections broad?

No. They touch many sentences, but all are on points that review 1 named. I widened the check in two ways:
- I read v4 §III-B in full, because the corrections concern the flags for automated events. That is how M1 was found.
- I read the whole brief section on the code, not only the changed sentences.

## Findings by item

### 1. What the two commits changed

Every statement in the task is confirmed.
- Under `research/hypotheses/` only `HUM-3/card.md`, `HUM-3/state.toml`, `nodes/REV.md` and `register.md` changed.
- No matrix file changed, and the diff of the built register contains no changed table row.
- The brief's front matter and the registry row are the same as at `d6dc310`.
- No checklist mark changed. M2 concerns a sentence that fixes a mark for certain rows.
- No merged record changed.

### 2. The sixteen points of review 1

| Point | Applied | True against v4 and the code | Differences listed |
|---|---|---|---|
| M1 | Yes, everywhere | Yes. The templated flag is used only by the first computation (`R/figure_data.R:40-41`; `R/data_layer.R:76-77`). What v4 says about that flag is missing (finding M1) | Yes |
| M2 | Yes | Yes | None needed |
| M3 | Yes, everywhere | Yes. One neighbouring sentence still conflicts (n1) | Yes |
| M4 | Yes, everywhere | Yes, with "three computations" slightly too narrow (n3) | Four listed; one follow-on change not listed (n5) |
| 1 | Yes | Yes | Yes |
| 2 | Yes | Yes | Yes |
| 3 | Yes | Yes | None needed |
| 4 | Yes | Yes (`R/04_figures.R:448-449`, `:500-502`) | Yes |
| 5 | Yes | Yes | Yes |
| 6 | Yes | Partly: the wording on Figure 11 is not exact (n2) | Yes |
| 7 | Yes, in the reviewer's words | **No: finding M2** | None needed |
| 8 | Yes | Yes | None needed |
| 9 | Yes | Yes, matches issue #236 | None needed |
| 10 | Yes | Yes | None needed |
| 11 | Yes | Yes | None needed |
| 12 | Yes | Yes | Yes |

### 3. New and changed sentences

**Locators.** My script counts 110 distinct locators at this head and 91 at `d6dc310`. All are in range. I read each of the 20 new ones beside its sentence; all support it. One old locator, `R/05_supplement.R:21-26`, became `:20-26`.

**(a) 44.3 against 43.4.** The account is right.
- For April 2026 the PR filters, author field and month are the same in (a) and (c). The mean over de-duplicated rows equals PRs divided by distinct authors.
- The two edge cases are the only ways I found in which (a) and (c) can differ for April 2026. Table X is affected only by the inclusion rule; Table XII by both.
- The relevant lines are the same at the first commit.
- The check file gives 44.3 for `ov.prs_per_author_end` and 43.4 for `split.prs.end` and `work.prs.end`. It has no row for `rq1.prs_per_active_end`.
- `README.md:78` maps §IV-A to both scripts.
- From the vector coordinates of Figure 4, the baseline mean is 21.16 and the last point is 43.42.

**(b) The new bullet on names in the file.** Each part is true, and the conclusion is no stronger than its support. The short forms in the card and `CHANGELOG.md` are acceptable.

**(c) The second computation.** All statements are true. Limiting the late-April reading to the first computation is right: the second counts April events by their own date, so its April count is not cut short in that way.

**(d) M3 of review 1.**
- Pages and wording are exact: p. 3 for the definition, p. 4 for the caption, p. 8 for "∼90% of the total".
- The new sentence is true and fair in the brief, card, `CHANGELOG.md` and memory entry.
- The conditional *Repository reading* is valid and clearly marked as the repository's.

**(e) Figures 12 and 13.**
- Both bullets are right. The Figure 12 caption quotation and the heading "Organization-Level Latency" are on p. 15.
- Figure 13 is on p. 16, which the brief does not say (n4).

**(f) Table IV and Figure 11.**
- By the code, both additions hold in substance. See n2 for the wording.
- They miss v4's own rule for automated events, which is what makes them discrepancies (finding M1).

**(g) The measurement item.**
- The added sentence is not sound (finding M2).
- I would keep `Minor concern` as the mark for the source as a whole.

**(h) Point 12.**
- The changed sentence in `nodes/REV.md` is true.
- I found the same five phrases: `nodes/REV.md:77`, `:260`, `:316`, `:363` and `register.md:883`. Leaving them is right. Four follow v4's own heading, and `:316` is a dated account.
- The HUM-3 handoff table (`card.md:148`) uses the phrase for the volume series, which is correct.

**(i) The HUM-3 card.**
- The changed sentences are true and consistent with the brief, apart from the omission in M1.
- None says that a blocking reason is or is not removed.
- Sentences about the `Consistent` row say "consistent with" and name the blocking reasons in the same sentence.

### 4. Text around the corrections

- The table of the two computations is right.
- The rule 5 pointers still lead to the right headings, but those headings lack v4's event rule (M1).
- "Corrected", "Added" and "States" are right.
- The section on the code names no direction, reason code or strength.
- The gap map, memory entry and table of uses are right. `CHANGELOG.md` needs the M1 edit.

### 5. Implementation record

- The counts reproduce.
  - The 44 quotations not found are 29 from the code and 15 from v3.
  - The 9 numbers not found are 8 values of v3 and the check file's 2.3.
- My combined text held v4, the 14 head files, the three first-commit files and the commit messages. It has 284,578 bytes and SHA-256 `4c67a9eede676a9df604db685e8e026003f26d7ac965aec4a490ae7271838256`. It is joined differently from the author's, so the hash differs, but the counts are the same.
- Decision 6 is true, and I found no omission in it.
- "For the maintainer to weigh", item 5, does not say that the measurement mark can also decide the rating (M2).
- No file claims that this review was done or what it found.

### 6. Flow and state

- **Version:** v4 is the latest and the hash matches.
- **State fields:** the proposed `Verified` and 2026-12-27 agree in the registry and brief. The `verification_id` differs from the one on `main`, and the front matter says `Confirmed`, as the rule requires.
- **Date:** it is still 2026-12-27 UTC.
- **Effect of this outcome:** the proposal cannot stand on this head.

## Material findings

### M1. v4's rule for automated review events is missing from the brief

**Evidence.** v4 §III-B, p. 4: "We also mark a review event as automated when its author is a flagged bot or its body matches a templated-tool pattern. Review timing therefore starts at the first human review, and per-PR comment counts include only human comments". A search of `evidence/`, `research/`, `governance/` and `report/` finds the first sentence nowhere.

**Why it matters.**
- *It is v4's own rule for which review events are not human.* It is not a full rule for the reviewer pool: v4 does not say that the pool uses it.
- *It matches one computation and not the other.* The first drops flagged accounts and templated events (`R/figure_data.R:40-41`). The second drops only flagged accounts (`R/data_layer.R:77`).
- *Two statements are therefore wrong or too strong.* "v4 gives no rule beyond the words…" is false. That the first computation is tied to the printed numbers "only" by the removed file is too strong.
- *It shows where the code departs from the paper.* Table IV's comment counts apply only the account flag, and Figure 11's timing applies only the event flag.
- *The labellers of step 4 need it.* It bears on the evidence for `denominator-undefined` and `definition-change`.

Part of this text predates the corrections, and review 1 did not report it. The new sentences on templated events rest on the same gap.

**Corrections**

1. **Brief `:468-469`**
   - Present: `v4 gives no rule beyond the words "developers acting as reviewers", and prints no pool size.`
   - Replace: `v4 gives no rule for the pool beyond the words "developers acting as reviewers", and prints no pool size. It does say which review events it treats as automated: "We also mark a review event as automated when its author is a flagged bot or its body matches a templated-tool pattern." (§III-B, p. 4). It does not say whether the pool was counted with that rule.`
2. **Brief `:643-644`**
   - Present: `So the first computation is tied to the printed 3.1×, 1.5× and 2.0× only by a file that the authors removed, and that file is older than v2 of the paper`
   - Replace: `So the only place that sets the printed 3.1×, 1.5× and 2.0× beside the names of one computation, the first, is a file that the authors removed, and that file is older than v2 of the paper`
3. **Brief, new bullet before "The value of the second computation is not given anywhere."**
   - Add: `v4's own rule for automated review events (§III-B, p. 4; quoted under *Review load per reviewer*) leaves out events of flagged accounts and events with a templated body. The first computation does both (`R/figure_data.R:40-41`); the second leaves out only the first kind (`R/data_layer.R:77`). This fits the first computation better, but v4 does not say that the reviewer pool was counted by that rule.`
4. **Brief `:669-672`**, after `(§III-B, p. 4).`
   - Add: `It also says that an event is marked automated when "its body matches a templated-tool pattern" (p. 4), and does not print the patterns.`
5. **Brief `:1166-1168`**
   - Present: `The rule by which reviewers were counted is not in v4; the code has two, and only a file that the authors removed says which gives the printed numbers.`
   - Replace: `The rule by which the pool was counted is not in v4, which says only which review events it treats as automated (p. 4); the code has two rules, and only a file that the authors removed sets the printed numbers beside one of them.`
6. **Brief `:1195-1203`** (*Between the paper and its code*)
   - Before `Figure 11 is not a picture`, add: `v4 marks a review event as automated when its account is a flagged bot or its body is templated (p. 4), and Table IV's counts apply only the first test;`
   - For the Figure 11 clause, use the text in n2.
7. **HUM-3 card `:805`**
   - Present: `Only a check file in the first commit of the code repository, which the authors removed in the second commit, ties the printed 3.1, 1.5 and 2.0 to the first computation;`
   - Replace: `The paper says that it marks a review event as automated when its account is a flagged bot or its body is templated; the first computation leaves out both kinds and the second only the first kind, and the paper does not say that the pool was counted by that rule. Only a check file in the first commit of the code repository, which the authors removed in the second commit, sets the printed 3.1, 1.5 and 2.0 beside the names of the first computation;`
   - Rebuild the register.
8. **`CHANGELOG.md:7`**
   - Present: `Only a check file that the authors removed ties the printed 3.1×, 1.5× and 2.0× to one of them,`
   - Replace: `Only a check file that the authors removed sets the printed 3.1×, 1.5× and 2.0× beside the names of one of them, which is also the one that fits the paper's rule for automated review events,`
9. **Implementation record**, finding 2 and decision 4
   - Add one sentence to each saying that v4's event rule (p. 4) fits the first computation and is not stated for the pool.

### M2. The added sentence on the load ratio fixes a mark without a reason

**Location.** Brief `:1131`, *Source strength*, measurement item. Present text: `Rows that use the load ratio rest on the pool's growth and keep this mark.`

**Why it is wrong**
- **No reason is given, and the point applies to the ratio too.** The pool's growth is one month's number of reviewers divided by another's. The two computations count reviewers differently, and the second's result is printed nowhere. The item's own reason for keeping the mark covers "PR counts, sizes and total cycle time", not this ratio.
- **It conflicts with the sentence before it.** That sentence says a row relying on Figure 2 as the share of the `created-by-ai` label would need a stricter mark. The HUM-3 occurrence row uses the load ratio, and its registered indicator is exactly that share. The brief gives this row two opposite instructions.
- **It can decide a rating in step 4.**
  - Rule 6 allows `Moderate` with at most one major concern. The load series already has one (precision), and confounding does not apply to an occurrence row.
  - If the denominator then counts as defined, `Minor` on measurement allows `Moderate`, and `Major` gives `Weak`.
  - Both raters of 2026-12-26 named `Moderate` as the alternative, and raters take their marks from the brief.

The wording came from review 1. No current strength changes either way.

**Corrections**
- **Brief `:1131`.** Replace with: `The load ratio also depends on how the pool was counted, for which the code has two computations. The mark above is for the source as a whole; whether a row that rests on the load ratio needs a stricter one is not settled by this change and is decided before that row is rated again.`
- **Implementation record,** *For the maintainer to weigh*, item 5. Add: `The measurement mark matters there too: the load series already has one major concern (precision), and rule 6 allows at most one for `Moderate`. The mark for the load ratio is therefore to be settled before the rating.`
- **Implementation record,** table row for point 7. Change "None" to say that the reviewer's second sentence was replaced after review 2.

**Alternative.** The maintainer may decide now that the load ratio keeps `Minor concern`. The brief should then give the reason and say how the sentence on Figure 2 applies to the occurrence row.

## Non-material points

1. **Brief `:444`:** "No monthly value is printed for it." v4 prints 91% for April 2026 in Figure 2, and its text uses that series as the share with the label. The next bullet gives the right account, so a reader is not misled.
   - Fix: `No other value is printed that is certain to be for this label alone (see the next bullet).`
2. **Brief `:1200-1201`:** "its timing leaves out only events flagged templated". The code also leaves out events by the PR's own author (`R/figure_data.R:151`). The brief says so correctly at `:788`.
   - Fix: `its timing leaves out events by the PR's author and events flagged templated, but not events of accounts flagged automated, so one of those can start it`.
3. **Brief `:820-821`:** "has three computations". The code also computes the mean over all developers with a PR (`R/01_rq1.R:39-40`, used for the 1.7×; `R/figure_data.R:103`).
   - Fix: `has three computations on the estimation sample`. Apply the same in the limitations bullet and in the implementation record's finding 6.
4. **Brief, bullet on Figure 13:** no page is given.
   - Fix: `(Figure 13, p. 16)`.
5. **Implementation record, list of differences:** the changed phrase "what the code shows about three discrepancies" (brief, "Added" bullet; `CHANGELOG.md:8`) is not listed.
   - Fix: add it as a follow-on of M4.

## Matters for the maintainer

- This is the second `Corrections required` on this change. Under the round limit you decide whether to correct, accept with a recorded limit, or stop. Accepting is not `Confirmed` and does not allow `Verified`.
- I recommend correcting. The edits are short and change no label, row or state. A new head then needs a repeat review.
- If that review finishes after 2026-12-27 UTC, `Last verified` must change to its date in the registry, the brief and every place that repeats it.
- M2 needs your judgment on one question: does the load ratio keep `Minor concern` on measurement, or is that settled just before step 4?
- Every author, labeller, rater and reviewer here is a Claude model.

## Limits

- I am a Claude-family model. `claude-opus-5-6` wrote the brief's findings as they stood before this change, and was one of the two labellers and raters of the occurrence row. The false "no rule" statement in M1 goes back to that text. I am not asked to confirm it.
- For text that the corrections did not touch, my outcome rests on review 1, except where I report a defect.
- The code was read, not run, and it has no data. Statements describe the published code only.
- v1, v2 and v3 were not opened, so the v3 quotations and values were not checked.
- I did not measure Figure 2 again; review 1 did.
- The maintainer's decision cards are not visible to me. The approvals rest on the author's account and on what the issue shows.

## Independent review record

- **Primary agent or reviewer:** `claude-fable-5-2`.
- **Independent reviewer:** `claude-opus-5-6`.
- **Reviewer model ID and session:** `claude-opus-5-6`, clean subagent session.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** Flow D with same-PR final verification.
- **Materials independently checked:** as listed above.
- **Originals opened:** arXiv v4 and its listing; the code at `eb565755` and its two earlier commits. Unopened: v1, v2, v3.
- **Numbers recomputed:** locators, claim counts and the Figure 4 line, by script. Model results cannot be recomputed without data.
- **Rival selection and diagnostic conclusions:** no matrix conclusion changed. The four measurement rivals were checked as brief content only.
- **Full-check scope:** every sentence changed in `d6dc310..1f04653`, all new locators, the section on the code, and every "organization-level" phrase. No separate sample was drawn.
- **Review round:** 2.
- **`verification_id` confirmed:** none. `issue-236-2026-12-27-p-2026-12-code-reading-review` is not confirmed at this head.
- **Model-diversity check:** unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1, M2 and non-material points 1 to 5.
- **Corrections completed:** none (read-only review). The sixteen corrections of review 1 were applied.
- **Human decision required:** yes, under the round limit.
- **Review date:** 2026-12-27.

**Corrections required**
