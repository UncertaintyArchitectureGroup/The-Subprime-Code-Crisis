# Issue #208 (strength checklists, batch 1): seventh independent review (fixed sentences)

- **Reviewer model ID:** claude-sonnet-5-5. I am neither claude-fable-5-2 (author of the rule text, records and corrections) nor claude-opus-5-5 (drafter of the checklists). I have not seen the author's notes.
- **Date:** 2026-12-17
- **Reviewed head:** 6ab7e5b (base main 95895fb), worktree `/tmp/rv208g`.
- **Delta:** `git -C /tmp/rv208g diff d4e22d7 6ab7e5b`. I left out the filed sixth-review report and `governance/repository-intelligence/`. The in-scope files are `governance/hypothesis-evaluation.md`, `governance/status-model.md`, the implementation record and the work record.
- **Card texts:** I cannot see the project thread. Cards E and F as the author stated them are the author's unverified statement of the maintainer's decisions, and I used them only as that. The same applies to Cards A to D as the sixth-review report restates them.

## Read in full, first line to last
- `.claude/agents/independent-reviewer.md` (24 lines)
- `.claude/skills/independent-review/SKILL.md` (28 lines)
- `governance/independent-review.md` (97 lines)
- The sixth-review report (121 lines)
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–593, from the heading to just before `## Derived verdicts` at line 594
- `governance/status-model.md`, the Flow D section containing the "Source strength checklist" paragraph, lines 68–76, up to the next `## ` heading at line 78
- The whole delta, as `git diff` output for the four in-scope files
- The implementation record (169 lines)
- The work record (46 lines)

Nothing mandatory was read only in part.

## Commands run
- `git rev-parse --short HEAD` returned 6ab7e5b.
- `git diff d4e22d7 6ab7e5b --stat`.
- `grep -n '^## '` on the two governance files, to find the section bounds.
- `git diff d4e22d7 6ab7e5b` on the four in-scope files.
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- `python3 -I -c "import tomllib; …"` parsed the work record. Its keys are `record_version`, `title`, `primary_flow`, `human_decision`, `independent_review`, `changelog` and `synchronization`.
- `grep -n "author's proposal\|author's reading"` on the three governance files.
- I did not run the unit tests, RI `verify` or the Repository Gate. They are outside this delta's stated scope.

## Answers to the four checks

**1. Rule content.** The delta changes no obligation, mark, threshold or condition. It changes only who decided what.
- In `governance/status-model.md`, only the final sentence of the paragraph changed. The rule sentences before it are byte-identical.
- In `governance/hypothesis-evaluation.md`, the edits are:
  - the added Card E approval sentence;
  - a re-wrap of the Card D sentence;
  - the re-attributed glosses;
  - the extra sentence in the *Precision* bullet, which says one clause restates base item 5 and is not part of the approval;
  - the *Several results* parenthesis.
  
  The rule sentences are unchanged.
- The edits to the implementation record and the work record are statements about decisions and reviews.

**2. Sixth-review fixes.** Each is applied with the reviewer's text.
- **Finding 1.** The `status-model.md` sentence now reads "the paragraph on a further decision card on 2026-12-17, shown with two explanatory sentences left out". The implementation record now says "left out under one "[...]" on the card". It also adds "and the cross-reference "(E6)" after "review of that row"". This matches the reviewer's text.
- **Finding 2.** The sentence now reads "approved the rule that adding a strength checklist to a `Verified` brief, with nothing else changed, does not reset its verified status", as asked.
- **Finding 3.** `human_decision` now says "and the rule that adding a strength checklist to a Verified brief, with nothing else changed, does not reset its verified status", as asked.
- **Finding 4 (a).** The *Several results* parenthesis matches the reviewer's text word for word.
- **Finding 4 (b).** The *Precision* bullet now has the Card D attribution for "test statistic" and the sentence that "its width decides…" restates base item 5 and is not part of the approval.
- **Finding 4 (c).** The bullet reads "(the maintainer's words); the product need not be the one studied, and a service counts when it is of that kind (approved on "Approve all four details")". It is re-wrapped, so the broken wrap is gone.
- **Finding 5.** Line 16 now reads "This was the author's proposal." Lines 12, 14 and 16 each add "and *Fifth independent review*". No "This is the author's proposal" remains, and the section's "applied" statement is now true.

**3. Finding 4 (d), the new approval sentence.** It says the maintainer approved "the two duties for the brief in this bullet". The first is that the brief "writes "not stated" and names where it looked and does not write that there is no funding or no conflict". The second is that it "records the product and the judgment for each source". These are exactly the two sentences Card E quoted, and the card offered only these two. The sentence claims nothing more.
- Card E's covering the second duty is consistent with its own note that it follows from "Needs a judgment per source".
- The bullet has no other contributor duty, so "the two duties in this bullet" is complete.
- The grey-literature sentence and the E3 cap are not attributed to the maintainer.

**4. Remaining attribution and record accuracy.**
- No rule obligation in the changed sentences is attributed to the maintainer without a covering card.
  - The *Precision* approval now excludes the base-item restatement.
  - The *Several results* approval is split across Cards A and D.
  - The *Conflict of interest* approvals are split across the second card, Card A, Card D and Card E.
  - The unattributed *Other items* bullet and grey-literature sentence are not claimed as approved.
- The work record parses.
  - `human_decision` matches the cards as the sixth-review report and the author state them: Cards A to F, with the Card A clause fixed.
  - The comment lines 12–27 are accurate. The sixth review's delta, outcome and "five non-material wording findings" are correct, and the new "fixes applied and not reviewed" line is true.
  - `independent_review` was not checked, as instructed.
- The implementation record's new "Sixth independent review" section is accurate about reviewer, scope `31824b8..d4e22d7`, outcome, no material finding, the applied findings, the Card E approval and the Card F choice.
- One imprecision remains (finding 1 below).

## Findings

1. **Non-material.** `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`, line 157 (new "Sixth independent review" section, second bullet): "…two duties for brief writers in the rubric that are on no decision card…".
   - The sixth-review report says the second duty is "partly covered by the second card's 'needs a judgment per source'". Card E says it "follows from your earlier choice". "On no decision card" is therefore too absolute for the second duty. The reader is not misled about what was decided, because Card E's approval is recorded in the same bullet.
   - Fix: replace "that are on no decision card" with "that no decision card showed in these words (the second follows from the card choice "Needs a judgment per source")".

## Outcome

**Confirmed**

This follows from the rule in `governance/independent-review.md`, *Allowed outcomes*: `Confirmed` is "no material discrepancy found". I found one non-material wording point (finding 1) and no material discrepancy. It is a record-wording point that does not affect any rule obligation or attribution. The author may apply finding 1 without a further review round.

Neither this review nor any maintainer card permits a `Verified` transition on its own. The work record's `independent_review` value is set after this review.
