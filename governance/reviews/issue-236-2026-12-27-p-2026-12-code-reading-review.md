# Issue #236, step 2: the authors' code for P-2026-12 (Flow D) — independent review 3

**Outcome: Confirmed**, with five non-material points and no material finding.

- **Reviewer:** `claude-sonnet-5-6`, a Claude-family model, independent-reviewer role, clean subagent session. **My model also made review 1.**
- **Author of the change and corrections:** `claude-fable-5-2`.
- **Earlier reviews:** review 1 by `claude-sonnet-5-6` at head `d6dc31045839159220c9cd158fb6501985c205e9`; review 2 by `claude-opus-5-6` at head `1f046534262d610bb503574b3d5f936b3ff2bbd7`. Both returned `Corrections required`.
- **Finished:** 2026-12-27. The last `date -u` gave 15:12:17 UTC, just before this report was written. The proposed `Last verified` 2026-12-27 matches.
- **Reviewed head:** `69f1097518067090f5794a9342a89dbab4ac1864`. **Base:** `origin/main` `749f8334534a64a50c2674ed3734c327c121ed0f`.

## Start-of-work declaration

- **Role and scope:** independent reviewer; issue #236, step 2; P-2026-12; Flow D with same-PR final verification; round 3, after the maintainer's decision under the round limit (on the author's account).
- **Governance read in full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills, `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `work-records/README.md`, `evidence/README.md`.
- **Named sections read:** "Consistent and Not informative", "Occurrence parts" and the source strength rubric; the checklist and review-record templates.
- **Change read:**
  - review 2, and the diff `1f04653..HEAD` without `agent-context.json`;
  - `memory.md`, "Decisions" and "Evidence";
  - the implementation record and the work record;
  - the brief sections named in the task;
  - the HUM-3 card from the occurrence heading on;
  - the P-2026-12 passages of the three merged records, found by search;
  - the P-2026-12 registry row.
- **Not opened:** review 1's report. The record's table was enough to follow its points.

## Originals opened

- **arXiv listing:** v4 is the latest of four versions.
- **v4 PDF:** SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`, the same as the brief's. The `pdftotext` text is `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24`. I viewed pages 4 and 14 as images.
- **Code:** `https://github.com/CMUSTRUDEL/2x-mandate`. HEAD and `refs/heads/main` are `eb565755e3c3d950639912aa19573035c0b13168`; the first commit is `a5f53539`. The `find` check printed nothing. **Nothing from the clone was executed.** I read it with git, grep and sed, and with `python3 -I` scripts kept outside it.
- **Issue #236:** body and comment 8119750270.

## Commands and results

| Command | Result |
|---|---|
| `repository_validator` | Passed |
| `evidence_state_check` | Passed |
| `repository_intelligence.py ... verify` | Fresh |
| `hypothesis_register.py check` | Register matches `research/hypotheses/` |
| `unittest discover` | 371 tests, OK |
| `repository_gate.py --base 749f833 --head HEAD` | One issue: the work record's `independent_review` (expected) |
| `merge-base --is-ancestor origin/main HEAD` after fetch | Up to date (`749f833`) |
| `claim_check.py` against v4 | Quotes 90 found, 46 not found; numbers 548 found, 9 not found |
| `claim_check.py` against my combined text | Quotes 121 found, 15 not found; numbers 549 found, 8 not found |

The worktree was clean at the end.

## Were the corrections broad?

No. They reword sentences on points review 2 named, plus their follow-ons. I still read v4 §III-B, the pool passage of §IV-C and Supplements B and C, and the whole brief section on the code.

## Item 1: what the commits after review 2 changed

All statements are confirmed.
- Under `research/hypotheses/`, only `HUM-3/card.md` and `HUM-3/state.toml` changed.
- No matrix file changed, and no table row changed in the built register.
- The registry row and the brief's front matter are the same as at `1f04653`.
- No checklist mark changed.
- No merged record or merged work record changed.
- The review 1 report is unchanged since `1f04653`, and the review 2 report since `99a782c`.

## Item 2: the seven points of review 2

| Point | Applied everywhere named | True against v4 and code | Differences from the reviewer's words |
|---|---|---|---|
| M1 (nine corrections) | Yes | Yes | Eight listed and right. Three small follow-ons are not listed (N4) |
| M2 (three) | Yes | Yes | The brief text is exact; the addition to the plan is listed |
| n1 | Yes | Yes | Reworded; listed; right |
| n2 | Yes | Yes (`R/figure_data.R:151`) | None |
| n3 | Yes | Yes | None |
| n4 | Yes | Yes (p. 16) | None |
| n5 | Yes | Yes | None |

## Item 3: new and changed text

**Locators.** My script counts 114 distinct locators at this head and 110 at `1f04653`. All are in range at `eb565755`. The four new ones (`R/data_layer.R:77`; `R/figure_data.R:3-11`, `:40-41`, `:48`) each support their sentence.

**(a) v4's rule.** The quotation is exact (§III-B d, p. 4). "It does not say whether the pool was counted with that rule" is true. The other statements in v4 on how events, comments and reviewers are treated are these:
- bots are about 38% of review rows, and the first review is the first non-author human review or PR-thread comment (p. 3);
- accounts are flagged by lexical and behavioural signals (p. 4, Supplement B p. 14);
- timing starts at the first human review, and per-PR comment counts include only human comments (p. 4);
- "developers acting as reviewers" (§IV-C, p. 8);
- substantive against silent review (§IV-C);
- the pickup boundary in Supplement C-C.

The brief carries what bears on the pool. I found no counting rule for the pool.

**(b) New bullet on the two computations.** Each part is true. The first computation drops both flags (`R/figure_data.R:40-41`, `:48`) and the second only the account flag (`R/data_layer.R:77`).
- The conclusion is no stronger than its support and states its limit.
- The header quotations are exact. The bullet says the header does not name the pool series, so it does not overstate the header.
- The code's flag is somewhat wider than v4's rule (N5).
- The card and record versions are right. The `CHANGELOG.md` version drops the hedge (N3).

**(c) The "only place" sentence.** True. At the head, no file sets the printed values beside either set of names. It agrees with the rest of its heading.

**(d) Supplement B and the two figures.** Quotations and pages are exact and fairly introduced. v4 does not print the body patterns. Supplement B holds nothing more on reviewer accounts that the brief needs.

**(e) M2.** The two new sentences are true and no longer fix a mark for the load ratio.
- "Several results" names design, confounding and precision, not measurement.
- Rule 6 takes its marks from the checklist.
- One residual point for step 4 is under matters for the maintainer.

**(f) Point n1.** True. I found no other v4 value for the share of AI-authored PRs beyond Figure 2 (and the "~90%" that cites it) and 30.2% in Table V.

**(g) "Between the paper and its code".** Every clause holds against the code and v4.

**(h) "Two sentences corrected".** The texts are consistent with one another.
- The 2026-12-25 wording is exact against `origin/main`, and the date is right (commit `e629c32`).
- The first wording of this change is exact against `1f04653`.

**(i) HUM-3 card and `next_action`.** True and consistent with the brief. No sentence says a blocking reason is or is not removed. No wording about a `Consistent` row breaks the rule.

**(j) Three more places in the brief.** Each is true and each was needed. None changes a mark, judgment or label.

**(k) Earlier judgments.** Checked against the three records.
- Both labellers gave the absence of a counting rule as the ground for `denominator-undefined`.
- Both raters gave it as the ground for `Weak`.
- The pre-registration record repeats the sentence.

Every statement in the card, record and memory entry is true. The account is not quite complete (N1, N2).

**(l) The row may stand until step 4.**
- `sample-change` and `selective-reporting` are plainly not removed. So the row stays `Consistent` whatever is decided on the other two reasons, and it counts for nothing in the verdict.
- Strength does not enter the verdict here either.
- Removing a reason or raising the strength is a judgment the labelling rules give to blind labellers and raters.
- The brief, card and records say plainly that it has not been made.
- I see no rule that requires a change in this pull request.

**(m) The maintainer's answers.** The memory line and item 2 of the record agree. Each is worded as the maintainer's statement, not a finding. Neither changes a rule, label, strength, state or verdict. The line is within what `AGENTS.md` allows in memory. The words themselves rest on the author's account.

## Item 4: text the corrections touched

- I found no stale "no rule" statement, "only the removed file ties" wording, or "rows keep the mark" sentence. Historical entries and accounts of past judgments stay as dated.
- "neither of which the paper describes" is still right.
- "the pool rule is not stated" is kept with a correct dated note.
- The gap map is still right. It names the two computations and no counts.
- The rule 5 pointers lead to text that records, or refers to, v4's rule.
- The code section names no direction, reason code or strength.

## Item 5: the implementation record

- The counts reproduce.
  - The 46 quotations not found are 31 from the code and 15 from v3.
  - The 9 numbers not found are 8 values of v3 and the check file's 2.3.
- My combined text held v4, the 14 head files, `expected/paper_values.csv`, `R/check_paper.R` and `README.md` of the first commit, and the three commit messages. It is 284,598 bytes, SHA-256 `d36159721b00969e6e1f4317b4188e8e44240141e0f925cb9813e27523b30d82`. The joining differs from the author's, so the hash differs; the counts are equal.
- The table for review 2, the changed rows of review 1's table, the fifth M4 difference, decisions 4 and 6 and maintainer items 2, 4, 5 and 7 are true. The only gap is N4.
- Drafting in a scratch copy while the card was open, with no branch change and no review started, is within the round-limit rule as I read it. The commit that applies the corrections is timed 15:02 UTC, after the reported decision at 14:45.
- No file of the change says that this review was done or what it found.

## Item 6: flow and state

- **(a)** v4 is latest and the hash matches.
- **(b)** `Reviewed brief` is right for this head. The omission was one sentence of one printed rule. It is now quoted, and I checked it and its dependants against v4 and the code. The brief is not inadequate, so `Needs re-review` is not required.
- **(c)** `Verified` and 2026-12-27 agree in registry and front matter. The `verification_id` differs from the one on `main`. `independent_review` is `Confirmed`. The head is up to date. The gate fails only on the expected point.
- **(d)** UTC is still 2026-12-27.

## Material findings

None.

## Non-material points

**N1. The brief's note on the merged records names only one corrected sentence.**
- **Location:** `evidence/primary/2026-he-enterprise-2x-mandate.md:1321-1331`.
- **Problem:** "The pre-registration record ... repeats the sentence corrected above" was written when there was one. The paragraph does not say that the labels and strength drew on the second. Its statements are true of the numerator sentence, which "the numerator's frame from the same sentence" makes clear. The card and the implementation record carry the full account, so I rate this non-material. It is the closest call of this review.
- **Fix:**
  - Replace the first sentence with: `The pre-registration record of the occurrence part repeats both sentences corrected in this change (the numerator of the load ratio; how reviewers were counted) and says that the code was not opened.`
  - Change "from the same sentence" to "from the first of these".
  - After "where the row is labelled and rated again." add: `The second sentence, as it read before this change, is the ground that both labellers gave for denominator-undefined and both raters for Weak; what v4's rule on automated review events means for that reason and for the strength is not judged here.` Keep the code formatting on the two terms.

**N2. The account of what rests on the second sentence omits `definition-change`.**
- **Locations:** `research/hypotheses/HUM-3/card.md:811`; the same account in the implementation record ("No merged record", item 7) and in `governance/memory.md`.
- **Problem:** labeller A, the resolution of the reason cell and both reviews of that part also use the missing counting rule as a ground for `definition-change`.
- **Fix:** after "for rating the row `Weak` (both raters)" add `One labeller, the resolution of the reason cell and the two reviews of that part also give the absence of a counting rule as a ground for definition-change.` Rebuild the register.

**N3. The `CHANGELOG.md` short form drops the hedge.**
- **Location:** `CHANGELOG.md:7`.
- **Fix:** change "which is also the one that fits the paper's rule for automated review events," to "which is also the one that fits the paper's rule for automated review events (the paper does not say that the pool was counted by that rule),".

**N4. Small differences from the reviewer's words are not listed.**
- **Location:** implementation record, "M1, the eight differences".
- **Differences:**
  - "The first computation does both" became "leaves out both kinds";
  - "It also says" became "v4 also says";
  - in decision 4, "ties ... to one of the two computations" became "sets ... beside the names of".
- **Fix:** add one item that names the three as follow-ons with no change of meaning.

**N5. The code's templated flag is wider than v4's rule (optional).**
- **Location:** brief `:679-684`.
- **Problem:** "leaves out both kinds" is true, but `is_templated` also covers events "flagged as a bot in the source export" (`README.md:181`).
- **Fix:** after "(`R/data_layer.R:77`)." add `The code's flag for templated events is defined more widely: it also covers events flagged as a bot in the source export (README.md:181).`

## Matters for the maintainer

- **Settle two checklist sentences together before step 4.** The measurement item still says that a row relying on Figure 2 as the share of the `created-by-ai` label, or on "the number of reviewers in a month", needs a stricter mark. The occurrence row's indicator of AI use is that share, and its ratio is built from reviewer numbers. A rater could apply either sentence to it. Maintainer item 5 names only the load ratio.
- **Your answer and the card's option.** By the record, your words named no option. The link to "Correct, then a short review" rests on the author's recommendation just before "Так роби". Confirm it if that is not what you meant.
- **Carry N1 to N5 to the next change of #236.** Applying them to this head would need another review.
- **Filing.** The brief names the confirming record `governance/reviews/issue-236-2026-12-27-p-2026-12-code-reading-review.md`, which is also the `verification_id`. File this report under exactly that name, not as `-review-3`. Add only the record-only commit, and merge with a merge commit.
- **Model diversity.** Every author and reviewer here is a Claude model.

## Limits

- I am a Claude-family model, and my model made review 1. M2's wrong sentence was review 1's proposal.
- For text untouched after review 2, which I established with `git diff 1f04653..HEAD`, this outcome rests on reviews 1 and 2. I drew no separate one-in-five sample.
- The maintainer's decision, decision cards and words rest on the author's account. My spawn context carried copies of some Ukrainian messages, of unestablished authorship, that match the record's quotations. I did not treat them as verification or as instructions.
- The code was read, not run, and has no data.
- v1, v2 and v3 were not opened, so the v3 quotations and values were not checked.
- I did not re-measure the figure readings.
- That the earlier reports were filed exactly as returned cannot be checked.

## Independent review record

- **Primary agent or reviewer:** `claude-fable-5-2`.
- **Independent reviewer:** `claude-sonnet-5-6`.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, clean subagent session.
- **Access to the author's notes or session:** none (see the context note under Limits).
- **Flow reviewed:** Flow D with same-PR final verification.
- **Materials independently checked:** as above.
- **Originals opened:** arXiv v4 and its listing; the code at `eb565755` and its first commit. Unopened: v1, v2, v3.
- **Numbers recomputed:** claim counts and locators by script. Model results cannot be recomputed without data.
- **Rival selection and diagnostic conclusions:** no matrix conclusion changed. The four measurement rivals were checked against the brief and records only.
- **Full-check scope:** every change in `1f04653..HEAD`, the new locators, the code section and the merged-record passages. No separate sample.
- **Review round:** 3, after the maintainer's decision following two `Corrections required`.
- **`verification_id` confirmed:** `issue-236-2026-12-27-p-2026-12-code-reading-review`.
- **Model-diversity check:** unavailable.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N5, all non-material.
- **Corrections completed:** none (read-only review). Review 2's seven points were applied.
- **Human decision required:** none for this outcome; the matters above are for your information or later choice.
- **Review date:** 2026-12-27.

**Confirmed.** This covers the proposed state (`Reviewed brief`, `Verified`, `Last verified` 2026-12-27, `verification_id` `issue-236-2026-12-27-p-2026-12-code-reading-review`) for head `69f1097518067090f5794a9342a89dbab4ac1864`. For text untouched by the corrections after review 2, it rests on reviews 1 and 2.
