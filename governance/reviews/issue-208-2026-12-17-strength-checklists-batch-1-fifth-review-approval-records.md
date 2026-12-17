# Issue #208 (strength checklists, batch 1): fifth independent review (approval records)

- **Reviewer model ID:** claude-sonnet-5-5. I am not claude-fable-5-2 (author of the rule text, records and corrections) or claude-opus-5-5 (drafter of the checklists). I have not seen the author's notes.
- **Date:** 2026-12-17
- **Reviewed head:** 31824b8, branch issue-208-strength-checklists, base main 95895fb.
- **Delta:** `git -C /tmp/rv208e diff 547ef8e 31824b8`, outside `governance/repository-intelligence/`. The delta touches five files: `CHANGELOG.md`, `governance/hypothesis-evaluation.md`, `governance/status-model.md`, the implementation record and the work record.
- **Card texts:** I cannot see the project thread. Card A and Card B (the maintainer's choices "Approve all four" and "Register before re-rating") are the author's unverified statement of the maintainer's decisions, and I treated them only as that. I also cannot tell whether the maintainer saw only the four short item texts or the full rule text.

## Read in full, first line to last
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–579, up to the `## Derived verdicts` heading at line 580.
- `governance/status-model.md`, whole file, including the Flow D section and its "Source strength checklist" paragraph.
- `AGENTS.md`:
  - *Human approval and substantive-change gate*, lines 110–124.
  - *Evidence and claim-type rules*, lines 125–254, which contain "Every material factual claim must trace to a registered source".
  - *Governance change procedure*, lines 495–511, which contain "Any playbook change that would alter an obligation".
- The whole delta, using the `git diff` output.
- The whole implementation record (149 lines).
- The whole work record (34 lines).
- The #208 entry of `CHANGELOG.md`, lines 3–7.

Nothing mandatory was read only in part. I did not read `AGENTS.md` outside the two required sections.

## Commands run
- `git -C /tmp/rv208e diff --stat 547ef8e 31824b8`, and the diff itself.
- `git diff 95895fb 547ef8e -- governance/hypothesis-evaluation.md`, to compare the previous rule sentences.
- `grep -rniE` over the branch for "author's proposal", "stands once", "merging decides" and "decided by the merge", excluding `governance/reviews/` and `governance/repository-intelligence/`.
- `grep` for the three page URLs, and `grep` of `evidence/SOURCES.md` for P-2026-05, P-2026-07 and P-2026-16.
- Reading the three briefs' conflict-of-interest items:
  - `evidence/primary/2026-ai-impacts-skill-formation.md`, lines 310–325
  - `evidence/primary/2026-du-llm-static-false-positives.md`, lines 198–218
  - `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, lines 236–256
- `python3 -m tools.repository_validator` returned "Repository contract passed."
- `python3 -m tools.evidence_state_check` returned "Evidence-state integrity passed."
- A TOML parse of the work record with `tomllib` succeeded (keys `record_version`, `title`, `primary_flow`, `human_decision`, `independent_review`, `changelog`, `synchronization`).
- I did not run the unit tests, RI `verify` or the Repository Gate; they were outside the delta's scope.

## Answers to the five checks

**1. Rule content.**
- The delta changes no obligation, mark, threshold or condition. In `governance/hypothesis-evaluation.md`, only the attribution sentences changed. The rule sentences are the same as at 547ef8e, as the diff shows.
- In `governance/status-model.md`, only the final sentence changed.
- In `CHANGELOG.md`, only the two parentheses changed.
- This holds.

**2. Does each approval statement claim exactly what Card A covers?**
- **Conflict of interest bullet: attribution accurate.**
  - "Funding statement without a separate conflict statement is No concern when no such link is visible" matches card item 3 word for word.
  - The "job taken after the work" reading is covered.
  - The two glosses (the product need not be the one studied; a service counts) are still marked as the author's readings.
- **Precision bullet: covered in substance.**
  - Covered: "interval or standard error is reported uncertainty", "a p-value alone is minor", "no measure is major", and "at most `Moderate`" for derivation rule 1.
  - Not on the card: "its width decides between `No concern` and a concern". This sentence is not the delta's own; it comes from the base rubric item 5, "how wide it is".
  - Not on the card: "test statistic" beside "p-value".
  - Placement: "The maintainer approved this rule" now closes the bullet. Before, "This sub-rule" meant only the derivation-rule-1 sentence. It can now be read as covering the whole bullet.
- **Several results bullet: covered in substance.**
  - The card says "marks each result, and a matrix row uses the marks of the result it relies on".
  - The rule also fixes "a class … for each named result" for the design bullet and "a count for each" for the last bullet.
  - These are the author's mechanical reading of "marks".
  - The trigger text ("design, confounding or uncertainty reporting differ") is narrower than "results of different quality".
- **Status-model paragraph: goes beyond the card (finding 1, material).** Card item 4 covers one rule: adding a checklist to a verified brief, with nothing else changed, does not reset it. The paragraph attributed to the maintainer in full also says:
  - It applies to "aligning an existing checklist with a changed rubric rule". That is a different case (AC-6) and widens a Flow D non-trigger, so it changes a status transition.
  - It applies only "provided that no finding, quote, number, locator, interpretation or state in the brief changes".
  - "A checklist change that changes a derived row strength is checked by the owning cluster's review of that row (E6)". This is a new review duty.
  - "The owning issue's independent review checks every checklist item against the brief and, where the brief is silent, the original". This is a new review duty.
  - "A fact that the checklist takes from the original … is named as such in the item, with its location and the date it was read". This is a new recording duty.
  - "A checklist change that shows a finding in the brief to be wrong or incomplete is a correction and follows Flow D".
  - The CHANGELOG's wording of this item is accurate: it says only "does not reset the source".
- **"Where the source says where the work was done" (finding 2, non-material).** The card says a post-work job "does not count" without that condition. The clause narrows the exemption to what the brief can record. It is not marked as a reading of the author's, and the implementation record's list of "two glosses … not on the card" omits it.
- **Anything not on the card still marked as the author's reading?** Only the two glosses in the conflict-of-interest bullet are. Everything else is now attributed to the maintainer, including the excess above.

**3. Leftover "proposal decided by merging" text.** No place in the changed files, or in other files outside `governance/reviews/`, still says the rules are proposals decided by merging. The grep found nothing, and `AGENTS.md` and the other playbooks are unaffected. Two places are stale or internally inconsistent, as a non-material issue (finding 3):
- Implementation record, line 12: "the author's proposed readings are listed under A1 below". This is in the undated "Rule changes (AC-1)" section, which describes the current rules.
- Implementation record, line 16: "This is the author's proposal. … The maintainer approved the paragraph …".

Lines 83, 91 and 98 describe an earlier head (7f79422) and are acceptable.

**4. The recorded gap.**
- The three pages and the three source IDs match the three briefs exactly:
  - P-2026-05 → `https://claude.com/pricing` (`evidence/primary/2026-ai-impacts-skill-formation.md`).
  - P-2026-07 → `https://cloud.tencent.com/product/acc` (`evidence/primary/2026-du-llm-static-false-positives.md`).
  - P-2026-16 → `https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant` (`evidence/primary/2026-linux-foundation-oss-genai-survey.md`).
- None of the three URLs appears in `evidence/SOURCES.md`, so the statement that they have no Source ID or registry row is accurate.
- The gap statement says which three marks are affected and for how long, and it cites the `AGENTS.md` rule correctly. Given Card B (unverified), it is sufficient.
- The commitment is consistent with "Not done here" and the title list: no blind rating and no matrix row uses the three marks before registration. This is consistent as far as the delta shows.
- The gap appears only in the implementation record. The work record's `human_decision` carries the decision but not the gap, and the CHANGELOG does not mention it. That is a non-material finding (finding 4).

**5. The work record.**
- The TOML parses.
- The comment lines at 15–16 are accurate for this head.
- `human_decision` is inaccurate in two places, finding 1 and finding 5 (non-material):
  - It says the maintainer approved "the status-model paragraph". Card item 4 covers only the non-reset rule.
  - It calls Card A the "third" and Card B the "fourth" decision card on 2026-12-17. By the author's own records, two other cards in between ("Short third review" and "Check that one sentence") were also decision cards.

## Findings

1. **MATERIAL.** `governance/status-model.md` line 74, last sentence: "The maintainer approved this paragraph on a decision card on 2026-12-17 ("Approve all four", #208)." Card item 4 approved one rule: adding a checklist to a verified brief, with nothing else changed, does not reset its verified status. The paragraph's other obligations are listed under check 2 above. They are a changed status transition (non-reset for aligning an existing checklist) and new review and recording duties. They are attributed to the maintainer without the card covering them, and `AGENTS.md` (line 511) requires prior explicit approval for such a change. The same overstatement appears in:
   - the implementation record, line 16 ("The maintainer approved the paragraph …")
   - the implementation record, line 136, which says the rule texts "now cite this approval … No rule content changes"
   - the work record's `human_decision` ("and the status-model paragraph")

   **Fix, either of:**
   - **(a)** Put the full paragraph text to the maintainer on a decision card and record that approval.
   - **(b)** Replace the last sentence of `status-model.md` line 74 with: "The maintainer approved on 2026-12-17 ("Approve all four", #208, item 4) only the rule that adding a strength checklist to a `Verified` brief, with nothing else changed, does not reset its verified status. The rest of this paragraph (aligning an existing checklist with a changed rubric rule, the proviso, the derived-row check, the review duties and the recording duty) is the author's proposal and is not approved until the maintainer approves it."

   Under (b), also edit the implementation record lines 16 and 136, and the work record `human_decision`, to say the same. Under (b) the PR still needs that approval before merge.

2. **Non-material.** `governance/hypothesis-evaluation.md` lines 515–517, "where the source says where the work was done". Add this clause to the author's readings. Fix: in the first sub-bullet (lines 510–514) and in the implementation record's sentence on glosses (line 136), name "a post-work affiliation counts as excluded only where the source says where the work was done" as a third reading that was not on the card. Optionally mark in the Precision bullet that "test statistic" and "width decides" are not on the card. In the Several results bullet, add "(the per-result class and count are the author's reading of 'marks')". Also make the sentence on line 528 unambiguous: replace "The maintainer approved this rule" with "The maintainer approved the precision rule (items above, p-value alone minor, at most `Moderate`) …".

3. **Non-material.** Implementation record line 12 and line 16. Replace "the author's proposed readings are listed under A1 below" with "the readings approved on 2026-12-17 are listed under *Automated review and maintainer approvals* below". On line 16, replace "This is the author's proposal." with "This was the author's proposal; see finding 1 on its approval."

4. **Non-material.** The gap is recorded only in the implementation record. Add one sentence to the `CHANGELOG.md` #208 entry, or a comment line in the work record, naming P-2026-05, P-2026-07 and P-2026-16 and saying that their conflict-of-interest `Major concern` marks rest on pages that are not yet registered sources (maintainer decision of 2026-12-17).

5. **Non-material.** Work record `human_decision`: "On a third decision card" and "On a fourth decision card". Remove the ordinals ("On a further decision card on 2026-12-17"). The same ordinal-free wording would also fit the work record's comment at line 12, which names the "Check that one sentence" card.

## Outcome

**Corrections required**

Finding 1 is material. The delta attributes to the maintainer, under Card A item 4, a status-model paragraph whose obligations and extension go beyond that card item. The rule content of the delta itself is unchanged, and the gap statement and the work record are otherwise accurate. After finding 1 is resolved, a short repeat review of the touched sentences is enough.
