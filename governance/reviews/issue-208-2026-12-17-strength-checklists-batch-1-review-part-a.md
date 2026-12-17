# Issue #208 (strength checklists, batch 1): independent review, part A

- Reviewer model: claude-sonnet-5-5. Author models as named in the task: claude-fable-5-2 (rule text and records) and claude-opus-5-5 (checklist drafts). I am neither.
- Date: 2026-12-17. Reviewed head: 7f79422 (worktree /tmp/rv208, base 95895fb).
- Part A: P-2026-04, P-2024-03, P-2026-11, P-2025-11, P-2026-16, plus the rule change.
- No independent confirmation of the maintainer decision of 2026-12-17. I could not see the decision card. I checked the rule text only against the quotation in the author's record and the work record.

## Outcome: Corrections required

Two findings are material (1 and 2). Finding 1 also needs a maintainer reading before it can be closed. The other findings are non-material.

## What I read
In full, from disk:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `AGENTS.md` (all 511 lines)
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/hypothesis-evaluation.md`, section *Source strength rubric* (lines 454–557) and on into *Derived verdicts* to line 663
- `governance/templates.md`, section *Source strength checklist* (lines 86–112)
- the author's record `governance/reviews/issue-208-2026-12-17-strength-checklists-batch-1-implementation.md`
- the five briefs, first line to last: Cihan (251 lines), Singh (212), Faros (269), Linux Foundation (320), Chen–Stratton (1216, read in four pages)
- the full diffs of the five rule and entry-point files, `CHANGELOG.md`, and the five brief diffs

Only in part:
- Rest of `hypothesis-evaluation.md` and `templates.md` (not mandated)
- `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (not required by this task's list)

## Commands and originals used
- `git diff 95895fb 7f79422 --stat`
- `git diff ... -- <brief>` for each brief. `--numstat` shows 0 deletions in all five briefs, and the `-U0` hunk list shows one contiguous insertion in each.
- Validator, state check and unit tests, run in the worktree:
  - `python3 -m tools.repository_validator`: passed.
  - `python3 -m tools.evidence_state_check`: passed.
  - `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
  - Repository Intelligence `verify`: fresh.
  - `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed. A brief edit that leaves the state unchanged is not treated as a verification event.
- Originals opened by me:
  - P-2024-03: arXiv 2412.18531v2 PDF via curl, then `pdftotext`.
  - P-2026-11: arXiv 2604.19931v1 PDF and HTML via curl.
- Originals reached only through WebFetch, as stored copies read by a helper model (not a byte-level original):
  - Faros report page (copy retrieved 2026-12-16).
  - Linux Foundation report page (retrieved 2026-10-26) and PDF (retrieved 2026-12-16).
  - `fion.ac/jellyfish.pdf`, characters 0–100000 of 121092 only (retrieved 2026-12-16).
  - These hosts are blocked for curl. Nothing below is validated from these three beyond what is stated.
- `claim_check.py` (E7):
  - P-2024-03, `pdftotext` raw text, SHA-256 d98202533fcdb6685fcd3a5d301696b227b3c88a663a07598ac97e81f464a619: quotes 4 found / 3 not found, numbers 36 found / 0 not found. The 3 misses are abstract-page quotes at brief lines 102, 103 and 106, outside the checklist.
  - P-2024-03, layout text, SHA-256 ce72bc7b205cb535b770f39efc88deea0d1a6df924b497774b3a219a91187e7a: 1 / 6 quotes. This reflects the two-column interleave. The checklist quote at line 179 is found in the raw text.
  - P-2026-11, HTML text, SHA-256 d706674b430b101fa79877eb160b99529910aee6ec14ccd882b7bf2f6943d6fa: quotes 7 found / 1 not found, numbers 81 found / 0 not found. The miss is the β̂ glyph quote at line 67, outside the checklist.
  - P-2025-11, P-2026-16, P-2026-04: not checked, because no plain-text original could be obtained.

## Per-brief checks (items 1–3 of the task)
- **Diff:** each brief diff is exactly one inserted `## Source strength` section and nothing else.
- **Labels:** all ten template labels are present and in order in every brief. The marks are allowed ones.
- **Count bullet:** the last bullet's count equals the number of `Major concern` marks:
  - P-2024-03: 2.
  - P-2026-11: 1.
  - P-2025-11: 2 (grey items).
  - P-2026-16: 4.
  - P-2026-04: 5.
- **Facts against the brief:** every fact in the five checklists is in the brief with the same scope, except the one item in finding 4.
- **Item 4 (originals read on 2026-12-17):**
  - P-2024-03: confirmed in the PDF.
    - Beko chosen because it had used the tool "for a considerable time" (§III-A).
    - The three projects chosen for their early start (7 Nov 2023, 13 Nov 2023, 3 Apr 2024). The other seven adopted around June 2024 "did not accumulate considerable data".
    - Scripts, survey questions and results are in the Zenodo package (§III-E, footnote 6).
    - Four authors have a Beko address, and one is in a managerial position (§VI-B).
  - P-2026-11: confirmed in the HTML.
    - The hint-quality model is a linear mixed-effects model on the final hints, with week and condition as fixed effects and student ID as a random effect.
    - Footnote 2 links a hints dataset, rubric details, task instructions and GPT-4 prompts. The footnote text shows a tinyurl, and the anchor href is an OSF view-only link.
    - There is no acknowledgement, funding or ethics statement in the paper text.
  - P-2025-11 and P-2026-04: the checklists make no "read in the original" claim. The stored-copy readings I made are consistent with them (finding 4 and the notes below).
  - P-2026-16: also no "read in the original" claim. The stored-copy readings are consistent with the checklist.
    - The PDF has no separate conflict-of-interest statement.
    - The acknowledgements thank the sponsoring organisations, and a Red Hat employee wrote the foreword.
    - The methodology gives ±6.41% at 95% confidence for n = 234 and a Zenodo data location.
    - The text gives 64% / 55% / 46% by project size, and the Figure 1 note says n = 174.

## Findings

**1. Material. The rule's conflict-of-interest bullet says more than the maintainer decided, and two marks depend on the difference.**
- Location: `governance/hypothesis-evaluation.md`, *Concerns*, bullet "Conflict of interest" (lines 501–507).
- The decision quoted in the work record and the author's record is: "No statement is a minor concern; major only if a vendor or sponsor link is visible."
- The rule text makes it Major only where the link is to a vendor or sponsor "whose product or service the result could promote". That qualifier is not in the quoted decision, and it is not marked as an author proposal.
- Consequences:
  - P-2026-16: a sponsor link is visible (the report page credits Red Hat as sponsor, and a Red Hat author wrote the foreword). The checklist marks it Minor only because "the brief records no product of a sponsor that the result could promote". On the decision's own words I would mark it Major. That changes the count from 4 to 5 (design class stays descriptive).
  - P-2026-11: Learning Data Insights, an author affiliation (ld-insights.com), is a visible company link. The checklist calls it Minor for the same reason. With Major, this randomised source would have 2 major concerns and derive to Weak instead of Moderate (derivation rule 3).
  - Both are exactly the "least sure" judgments in the author's record. The qualifier decides them.
  - Neither case is "no statement" in the plain sense. The decision does not say how to treat a disclosed sponsor that has no separate COI statement.
- Fix (a), if the maintainer meant the plain wording. Replace the bullet with:

  "- **Conflict of interest.** A source with no funding or conflict-of-interest statement is `Minor concern`. It is `Major concern` only where a vendor or sponsor link is visible, for example in the author affiliations, the data source or the acknowledged support (maintainer decision of 2026-12-17). The brief writes "not stated" and names where it looked; it does not write that there is no funding or no conflict."

  Then, in `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, change the conflict-of-interest item to "Major concern. A sponsor link is visible: the report page credits Red Hat as sponsor and the foreword is by a Red Hat author (Citation section). No separate conflict-of-interest statement is recorded." Change the last bullet to "descriptive; five major concerns (selection, confounding, measurement validity, precision, conflict of interest)". Do the same for P-2026-11, then re-derive.
- Fix (b), if the narrower reading is intended. Keep the qualifier, but record the maintainer's confirmation of it in the work record, and mark the qualifier in the rule as an author's proposal until then. In both cases the maintainer decides which reading applies.

**2. Material. The precision rule and derivation rule 1 disagree on whether a p-value alone is "reported uncertainty".**
- Location: `governance/hypothesis-evaluation.md`, *Concerns*, bullet "Precision" (lines 508–515) against *Derivation* rule 1 ("reported uncertainty", line 526).
- The bullet says a p-value alone is `Minor concern` and only an interval or standard error "is reported uncertainty". A randomised or quasi-experimental source with a p-value only, and no major concern, is therefore both "Minor, not Major" and arguably lacking "reported uncertainty". It could derive to `Moderate` or `Strong`.
- Fix: add to the Precision bullet, before "This sub-rule":

  "For derivation rule 1, a result with an interval or standard error has reported uncertainty; a result with a test statistic or p-value alone does not, and such a source derives at most `Moderate`."

  If the intent is the opposite, write the opposite.
- Also reconcile the per-result clause with the template. The rule says a matrix row takes the mark of the result it relies on, but `governance/templates.md` keeps one "Precision" bullet and one count of major concerns. Add to the template line "Precision and reported uncertainty:" the words "(a mark per named result where the source reports uncertainty differently)".

**3. Non-material. The per-result precision mark is not applied in three of my five checklists.**
- The rule says "the item gives a mark for each named result". These checklists give one mark:
  - `evidence/primary/2024-cihan-automated-code-review.md`: p < 0.001 for the overall result only; the original reports t-test p-values per project (§IV-C.3).
  - `evidence/primary/2026-singh-deferred-ai-hints.md`: SE for hint quality; p only for the learning null, time and Level 1.
  - `evidence/primary/2026-linux-foundation-oss-genai-survey.md`: ±6.41% applies to n = 234 only; none for n = 174 or n = 96.
- No major count changes, so this is non-material. For consistency with the rule as proposed:
  - Singh Precision text: "Hint-quality result: reported SE (Deferred β̂ = 1.096, SE 0.37, p = 0.003), `Minor concern` (wide). Learning null (Table 2) and time and Level 1 results: p-values only, `Minor concern`. No effect sizes are reported."
  - Cihan Precision text: add "per-project results have t-test p-values in the original (read in the original on 2026-12-17, §IV-C.3), no interval".
  - LF Precision text: add "per result: margin of error for n = 234 items; none for the review-time (n = 174) and time-savings (n = 96) results".

**4. Non-material. One P-2025-11 statement is an unlabelled assertion of absence.**
- Location: `evidence/primary/2025-faros-ai-productivity-paradox.md`, "Method stated" item: "no uncertainty is given beyond the p < 0.05 reporting filter".
- The brief does not record that the page gives no uncertainty. The rule asks for "not stated" rather than an asserted absence. The status-model paragraph requires a fact taken from an original and not in the brief to be named with its location and date.
- My stored-copy WebFetch reading of the page agrees. It found no confidence interval or standard error, no company count, and the aggregation across teams not stated.
- Fix: replace with "no uncertainty measure is recorded in this brief beyond the p < 0.05 reporting filter (page not reopened on 2026-12-17; host not reachable)".

**5. Non-material. Items lack a source location.** The template asks for a short reason and a source location.
- Cihan: Confounding; Measurement validity (only the GPT-4 inconsistency is located).
- Singh: Measurement validity; Conflict of interest.
- LF: Confounding.
- Faros: every grey item (web page, no pages). Suggested fix: "(report page, section *Method as stated on the page*)" where applicable.
- Suggested locators: Cihan Confounding "(§IV-C.3; §VI-B)"; Singh Measurement "(§3, §4)".

**6. Non-material. Rule gaps and wording in the rubric.**
- "Other items" covers only selection, confounding and inspectability. Measurement validity, producer authority, currency and the grey items are no longer covered by an unstated rule. The record says unstated items "stay Major, as before", but the text is narrower than the old "missing or unstated item counts as Major".
- The COI bullet does not say whether it also governs the grey item "Objectivity and conflict of interest". Faros is Major anyway through a visible vendor link.
- The new text does not say that E3 caps apply whatever the COI mark.
- Suggested fix: add "Items not named here follow the first rule of this paragraph: unstated by the source and not recorded in the brief is `Major concern`", and one sentence "The E3 cap applies whatever the mark."

**7. Non-material. Status-model paragraph, Flow D.**
- Compatible with the Flow D text and the automated checks. The state gate and Repository Gate passed, and neither treats a brief edit that leaves the state unchanged as a verification event. I found no conflict with `AGENTS.md`, which lists as reset triggers only identity change and a changed integration surface.
- It is marked as the author's proposal. The same PR edits 16 `Verified` briefs on the strength of it. If the maintainer rejects it, those briefs would need Flow D. The review record should say so.
- The premise "no report, README or protocol text relies on" the checklist is incomplete. `.claude/agents/strength-rater.md` and E6 now take marks from the brief's checklist. A changed checklist can change derived row strength.
- Suggested added sentence: "A checklist change that changes a derived row strength is checked by the owning cluster's review of that row (E6)."
- `AGENTS.md` (Constitution 7 and 12; Governance change procedure) asks for explicit maintainer approval before a workflow change. "Decided by the merge" is the author's design, not an approval I can see. Please record whether the maintainer has seen the exact text.

**8. Non-material. Residual wording in unchanged brief text.**
- `evidence/primary/2026-singh-deferred-ai-hints.md` line 174 says "No conflict is evident." The new rule asks for "not stated". The checklist itself is correct.
- The same applies to the other 40 briefs under AC-5.

## Judgments the author was least sure of (my part)
- **P-2026-16, COI Minor with a disclosed sponsor:** disagree on the plain wording of the decision; see finding 1 (material).
- **P-2026-11, selection Major:**
  - I agree. The 35 of 97 missing post-tests, reduced to 55 by propensity matching, concern the learning outcome.
  - The hint-quality model is a mixed model on both weeks' final hints, so attrition affects it less.
  - COI is flagged under finding 1.
- **P-2025-11 as grey literature:**
  - I agree. The team comparison is before/after vendor telemetry without a stated design, and the rubric keeps that grey.
  - Producer authority Minor is acceptable.
  - "Method stated" Minor is lenient. The same features (no control, no uncertainty) are Major confounding and precision concerns for a study such as P-2024-03.
  - "Cites own sources" Major actually rests on data inspectability. Strength is Weak either way (two or more majors, plus the E3 cap), so non-material.
- **P-2026-04, all five Majors:** I agree. Precision Minor is correct under the proposed rule (SEs and wide intervals).
- **P-2024-03:**
  - Selection and confounding Major agree.
  - Measurement Minor is a judgment. P-2026-04 gets Major for a partly similar elapsed-time proxy, but also for endogenous denominators and unclear outcome definitions.
  - COI Minor agrees: the authors are at the adopting firm, not at the tool vendor.
  - Design class descriptive (case study) agrees. With two majors it is Weak whether or not the before/after counts as a comparison.

## Rule change review (part-specific task)
- **Maintainer decision stated exactly?** Only partly. The COI bullet adds a qualifier; finding 1.
- **Proposals marked?** Yes. The precision sub-rule and the status-model paragraph both say they are the author's proposal and stand once the maintainer merges.
- **Consistent with the rest of the rubric?** Not fully: finding 2 (derivation) and finding 6 (gaps).
- **Entry points:** `.claude/agents/strength-rater.md` and `.claude/skills/flow-a-intake/SKILL.md` match the rubric.
  - The rater instruction "Take each mark from the brief's source strength checklist" is consistent with "A mark is taken from what the brief records".
  - The wording "when the brief records that the source itself does not state something" is a little narrower than the rubric.
- **Status-model and Flow D:** finding 7.

## Unresolved (not validated)
Original not fully opened by me:
- P-2026-04: the PDF text beyond character 100000 was not read, and I saw no data-availability statement in the part read.
- P-2025-11 and P-2026-16: stored copies via a helper model only.

I could not open the maintainer's decision card.

The independent review stays open on those points.
