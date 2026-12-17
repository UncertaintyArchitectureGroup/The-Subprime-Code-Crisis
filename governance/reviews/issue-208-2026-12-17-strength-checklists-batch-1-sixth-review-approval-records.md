# Issue #208 (strength checklists, batch 1): sixth independent review (approval records, second delta)

- **Reviewer model ID:** claude-sonnet-5-5. I am not claude-fable-5-2 (author of the rule text, records and corrections) or claude-opus-5-5 (drafter of the checklists). I have not seen the author's notes.
- **Date:** 2026-12-17
- **Reviewed head:** d4e22d7 (branch issue-208-strength-checklists-batch-1 worktree `/tmp/rv208f`, base main 95895fb).
- **Delta:** `git -C /tmp/rv208f diff 31824b8 d4e22d7`. I left out the filed fifth-review report and `governance/repository-intelligence/`. The in-scope files are `governance/hypothesis-evaluation.md`, `governance/status-model.md`, the implementation record and the work record.
- **Card texts:** I cannot see the project thread. Card C ("Approve the full paragraph") and Card D ("Approve all four details") are the author's unverified statement of the maintainer's decisions, and I used them only as that. The same applies to Card A as reported in the fifth-review report.

## Read in full, first line to last
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`
- `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-fifth-review-approval-records.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–584. That runs from the heading to just before `## Derived verdicts` at line 585.
- `governance/status-model.md`, whole file (80 lines), including the Flow D section and the "Source strength checklist" paragraph.
- `AGENTS.md`, *Governance change procedure*, lines 495–511. It holds the sentence "Any playbook change that would alter an obligation…". I also read lines 489–494 before it. I did not read the rest of `AGENTS.md`, and the section the task names is the one I read in full.
- The whole delta, as `git diff` output.
- `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`, whole file (160 lines).
- `governance/work-records/2026-12-17-issue-208-strength-checklists-batch-1.toml`, whole file (41 lines).

Nothing mandatory was read only in part.

## Commands run
- `git rev-parse HEAD`, `git diff --stat 31824b8 d4e22d7`, and `git diff 31824b8 d4e22d7` on the four in-scope files.
- `git diff 95895fb d4e22d7 -- governance/hypothesis-evaluation.md`, to separate the base rubric text from the text this change added.
- `git diff --stat a0edfb9 d4e22d7`, because the new implementation section names a delta "from `a0edfb9`".
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- `tomllib` parse of the work record succeeded (keys `record_version`, `title`, `primary_flow`, `human_decision`, `independent_review`, `changelog`, `synchronization`).
- I did not run the unit tests, RI `verify` or the Repository Gate. They are outside this delta's stated scope.

## Answers to the five checks

**1. Rule content.** The delta changes no obligation, mark, threshold or condition.
- In `governance/hypothesis-evaluation.md`, the only changes are the approval sentence in the *Conflict of interest* bullet and removal of the clause "which are the author's readings in #208".
- In `governance/status-model.md`, only the last sentence changed.
- The record and work-record edits are statements of who decided what.
- The `git diff 95895fb d4e22d7` of the rubric shows the rule sentences are unchanged by this delta.

**2. Fifth-review finding 1 (status-model paragraph).** It is resolved in substance, with wording defects that are not material.
- The first sentence of the paragraph matches the Card C quote word for word, apart from the dropped link and "(#208)".
- The omitted part is "The checklist appraises the source; no report, README or protocol text relies on it. Blind strength rating (E6) takes its marks from the checklist, and matrix strength is derived per hypothesis in the register:".
  - I find no obligation, gate, status or transition in it. The first sentence is a rationale. The second is a description of the E6 process that is already in the rubric.
  - The "provided that…" condition, which is the only condition on the exemption, is on the card.
- The card's third sentence drops the trailing "(E6)" after "review of that row". This omission is silent: it is neither marked "[...]" nor listed in the implementation record. It is a cross-reference to an existing duty and adds none.
- The card's remaining sentences match the paragraph. These are the derived-row check, the issue-review duty, the "named as such" recording duty, and the Flow D correction rule.
- The approval sentence says "the paragraph in full". The card showed the paragraph with the omission and described it as explanation. The wording is a little wider than what was shown (finding 1).
- The sentence also says the maintainer approved "the first rule of this paragraph" on Card A. The paragraph's first sentence also contains "or aligning an existing checklist with a changed rubric rule" and the proviso. The fifth review found both beyond Card A. Card C covers them, so the net attribution is correct. The Card A attribution is loose (finding 2).
- The work record's `human_decision` still says Card A was approved for "… and the status-model paragraph". The fifth review named this exact wording in its finding 1. The delta did not change it. Card C's sentence follows, so the full record is true, but the Card A clause is not (finding 3).

**3. Fifth-review finding 2 (Card D).** Card D's four items cover the four details the fifth review named as not on Card A:
- "test statistic" beside "p-value";
- the several-results trigger and the per-result class and count;
- the "where the source says where the work was done" condition;
- the product need not be the one studied, and a service counts when it is of that kind.

The approval sentence in the *Conflict of interest* bullet lists exactly these four, and no more than Card D covers.

Residual points in the *Concerns* bullets:
- **Still attributed without Card A or Card D, non-material.**
  - Precision: "its width decides between `No concern` and a concern". It is a restatement of base item 5 ("how wide it is"). It sits in the bullet closed by "The maintainer approved this rule" (finding 4).
  - Several results: "(approved by the maintainer on the same decision card, 2026-12-17)". The trigger, class and count details were on Card D, not on "Approve all four". The earlier approval sentence has the right attribution (finding 4).
  - Conflict of interest: the examples "in the author affiliations, the data source or the acknowledged support" sit inside the sentence marked "(maintainer decision of 2026-12-17)". The first card, as quoted, says only "if a vendor or sponsor link is visible". The examples are illustrative, not an obligation (finding 4).
- **Not attributed to the maintainer, but on no card.** These are contributor duties, and none changed in this delta.
  - "The brief writes 'not stated' and names where it looked; it does not write that there is no funding or no conflict."
  - "The brief records the product and the judgment for each source (study item 6)". This is partly supported by the second card's "needs a judgment per source".
  - "The same rules mark the grey-literature item…"
  - The *Other items* bullet.

  These are the author's and are unattributed. `AGENTS.md` line 511 covers duties, so the author should mark them as the author's or put them on a card. I do not count this as a finding against this delta (finding 4, last point).

No rule obligation that no card covered is attributed to the maintainer. I found no material item.

**4. Fifth-review findings 3, 4 and 5.**
- **Finding 3.** Partly applied. Line 12 now reads "the readings approved on 2026-12-17 are listed under *Automated review and maintainer approvals* below", as asked. Line 16 still says "This is the author's proposal." The requested "This was the author's proposal; …" was not applied, although the new section says finding 3 is "applied" (finding 5).
- **Finding 4.** Applied. The work record has the gap as comment lines 21–23, naming P-2026-05, P-2026-07 and P-2026-16 and the maintainer decision. It is accurate.
- **Finding 5.** Applied. The ordinals are replaced by "On a further decision card" throughout.

**5. Implementation record and work record.**
- The new section "Fifth independent review" is accurate against the fifth-review report on the reviewer, scope, outcome, finding 1, findings 3–5 and finding 2.
  - It lists the paragraph's other duties but omits "a correction … follows Flow D", which the report also listed. This is harmless.
  - It says "two explanatory sentences", but the second omitted item is a clause. It is a wording slip.
- The section also says the card marked the omissions. The card has one "[...]". The unlisted omission is the trailing "(E6)" (finding 1).
- The final bullet, "a sixth, short review of the delta from `a0edfb9`", is consistent. `git diff --stat a0edfb9 d4e22d7` shows the same four in-scope files, so the scope is the delta without the filed report.
- The section "Automated review and maintainer approvals" is dated to the earlier head, so I do not count its "approved the paragraph" lines as defects.
- The undated "Rule changes (AC-1)" lines 12, 14 and 16 point only to *Automated review and maintainer approvals*. The Card C and Card D approvals are described in *Fifth independent review* (finding 5).
- The work record parses, and its comment lines at 12–23 match the fifth-review report and this delta. `human_decision` has the Card D sentence and the Card C sentence, and both match the cards as stated. The Card A clause is finding 3. I did not check `independent_review`, as instructed.

## Findings

1. **Non-material.** `governance/status-model.md` line 74, last sentence: "…and the paragraph in full on a further decision card on 2026-12-17 ("Approve the full paragraph", #208)."
   - "In full" overstates what was shown. The card omitted two items and silently dropped "(E6)".
   - Fix: replace "and the paragraph in full on a further decision card on 2026-12-17" with "and the paragraph on a further decision card on 2026-12-17, shown with two explanatory sentences left out".
   - In the implementation record "Fifth independent review", status-model bullet, replace "marked as omitted on the card" with "left out under one "[...]" on the card". After "the links and issue reference", add "and the cross-reference "(E6)" after "review of that row"".

2. **Non-material.** `governance/status-model.md` line 74: "The maintainer approved the first rule of this paragraph on a decision card on 2026-12-17 ("Approve all four", #208)…".
   - The paragraph's first sentence includes the aligning clause and the proviso, which Card A did not cover per the fifth review.
   - Fix: replace "approved the first rule of this paragraph" with "approved the rule that adding a strength checklist to a `Verified` brief, with nothing else changed, does not reset its verified status,".

3. **Non-material.** `governance/work-records/2026-12-17-issue-208-strength-checklists-batch-1.toml`, `human_decision`: "…, two further readings of the funding rule (…) and the status-model paragraph." This is the Card A sentence, and Card A item 4 covers only the non-reset rule.
   - The fifth review named this wording and the delta did not change it.
   - Fix: replace "and the status-model paragraph" with "and the rule that adding a strength checklist to a Verified brief, with nothing else changed, does not reset its verified status".
   - The following Card C sentence already covers the full paragraph.

4. **Non-material.** `governance/hypothesis-evaluation.md`, *Concerns*.
   - (a) *Several results* bullet, line 538–539: "(approved by the maintainer on the same decision card, 2026-12-17)". Fix: replace with "(approved by the maintainer on the decision card "Approve all four" and, for the trigger, class and count, on the card "Approve all four details", both 2026-12-17)".
   - (b) *Precision* bullet, lines 533–534: "The maintainer approved this rule on a decision card…". Add the following after it: "The sentence 'its width decides between `No concern` and a concern' restates the base rubric item 5 and is not part of that approval." The fifth review's optional point also asked to say "test statistic" is covered by "Approve all four details".
   - (c) *Conflict of interest* bullet, lines 516–518: the parenthesis "(the maintainer's words; the product need not be the one studied, and a service counts when it is of that kind)" reads as if the glosses are the maintainer's words. Fix: "(the maintainer's words); the product need not be the one studied, and a service counts when it is of that kind (approved on "Approve all four details")". The same lines also have a broken line wrap ("…kind). The brief records the product and the judgment") that should be re-wrapped.
   - (d) Fix, to mark as the author's or put on a card: in lines 505–506, "The brief writes "not stated"…" and, at line 518–519, "The brief records the product and the judgment for each source". Their wording does not attribute them to the maintainer, but `AGENTS.md` line 511 requires approval for a contributor duty. No card covers the first. The second is partly covered by "needs a judgment per source". This is not a change in this delta, so I do not hold the outcome on it.

5. **Non-material.** `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`.
   - Line 16, "This is the author's proposal." Replace with "This was the author's proposal." (fifth-review finding 3, not fully applied).
   - Lines 12, 14 and 16: each says "see *Automated review and maintainer approvals* below" for approvals. Add "and *Fifth independent review*" after it on lines 12, 14 and 16, because the Card C and Card D approvals are recorded in that later section.
   - In the new section, replace "Non-material findings 3, 4 and 5 are applied (this record's rule summary, …)" with the same text after the line 16 fix, so "applied" is then true.

## Outcome

**Corrections required**

I found no material finding. The delta changes no rule content, and Card D's four items match the fifth review's finding 2 and the approval sentence in the rubric. The reasons for `Corrections required` are the five non-material findings above. Findings 1 to 3 are overstated approval wording that the fifth review had already named (the status-model sentences and the Card A clause in `human_decision`). That is the same class of defect as the fifth review's material finding 1, so I do not call it `Confirmed`. If the maintainer decides to accept non-material wording findings with a recorded limit, the round-limit text in `governance/independent-review.md` applies. A repeat check of the touched sentences is enough. This outcome is not `Confirmed`, and it allows no `Verified` transition.
