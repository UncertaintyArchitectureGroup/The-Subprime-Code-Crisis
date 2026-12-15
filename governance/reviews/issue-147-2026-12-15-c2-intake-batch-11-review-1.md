# Issue #147, C2 intake batch 11: independent review 1

- **Reviewer:** Claude Opus 5.5 (model ID `claude-opus-5-5`). I worked in a clean session and did not author this work. I did not see the author's working notes; I read only the committed implementation record, as instructed.
- **Author (per the record):** Claude Fable 5.2.
- **Date:** 2026-12-15. **Reviewed commit:** `a687d1b`. **Base:** `77c1440`.
- **Flow:** Flow A (Add source), P-2025-19 (C2 candidate K01). **Review round:** 1.
- **Originals opened:** arXiv 2507.00788v3. I read `paper.pdf` through `k01.flow.txt` and `k01.txt`, and rendered page 28 (Figure 9) to an image. I also read the abstract page (`k01.abs.txt`). The published EMSE version was not available to me and was not read.

## Outcome

**Corrections required**

There are three material findings. M1 is a one-sided omission about the only non-null result. M2 is a source-strength item marked too low under the rubric. M3 is the Phase 2 participant flow, misstated in the registry row and the index line. Everything else checks out. All 47 distinct quotations are verbatim with correct locators, the derived numbers are right, the four internal inconsistencies the brief lists are real, the version statement is consistent, and the repository checks pass.

## Material findings

### M1. The robustness of the CodeHealth estimate is left out while three reasons to discount it are given

- **Location:** brief, "Directly observed findings", CodeHealth bullet (lines 131–138), and "Repository interpretation", third paragraph (lines 262–266).
- **What the paper says:**
  - §4.3.1: "These estimates are small but stable under the alternative priors considered in our sensitivity analysis."
  - §5.2: "this signal corresponds to half a standard deviation, detected in an average over about 50 files – and the effect is robust across priors."
- **What the repository says:** For the time estimate, the brief records that the result changes with the prior ("not robust", the "failed sensitivity analysis"). For the CodeHealth estimate, the only result whose credible interval excludes zero, it gives three reasons to discount it: model-based and for a subgroup, a metric owned by the first author's employer, and a non-significant preregistered test. It never says that this estimate, unlike the time estimate, held under all three priors.
- **Why it matters:** This is the one result that cuts against the repository's sceptical thesis. Reporting prior sensitivity where it weakens the favourable time result, but not prior stability where it strengthens the favourable CodeHealth result, is one-sided. It talks the CodeHealth signal down beyond what the paper supports. The three caveats themselves are accurate and should stay.
- **Exact fix:**
  1. In the CodeHealth bullet, after `"a mean effect of +0.1 (CrI: [+0.02, +0.19])" on a scale of 1 to 10.`, insert: `The authors add: "These estimates are small but stable under the alternative priors considered in our sensitivity analysis." (§4.3.1)`
  2. In "Repository interpretation", replace `and the preregistered test on the same outcome is not significant.` with: `and the preregistered test on the same outcome is not significant. Unlike the time estimate, it is stable under all three priors (§4.3.1), and the authors put it at about half a standard deviation (§5.2).`

### M2. Selection should be `Major concern`, which makes four major concerns, not three

- **Location:** brief, Source strength, "Selection" (lines 298–302) and "Design class and number of major concerns" (lines 330–332); implementation record, decision 6.
- **What the paper says:**
  - §4.1.2: "In the end, 75 out of 225 (33.3%) assigned participants submitted valid Task 2 solutions." No breakdown by arm is given for invited, started, dropped out or failed the acceptance tests. Figure 9 shows only how Task 1 solutions flowed into Task 2 by group, not participant attrition.
  - §3.3.2: "For both tasks, we excluded participants whose solutions failed to pass the acceptance test suite."
  - §3.3.1: "Every time a Task 1 solution was submitted, three new !AI-dev participants were continuously invited to build on it as part of Task 2". This invitation rule is the only indication of how invitations split between arms, and the realised numbers are not reported.
- **What the repository says:** `Selection: Minor concern`. The brief itself records that the Task 2 flow by group is not reported and that only completers are analysed. Decision 6 leaves the call to the reviewer.
- **Why it matters:** The comparison rests on the Phase 2 randomisation. After randomisation, two-thirds of the participants (150 of 225) were lost, the analysis covers completers only, and attrition by arm is unstated. The rubric says "A missing or unstated item counts as `Major concern`", and attrition by arm is the core of the selection item for a randomised comparison. The derived strength does not change (it is `Weak` with three or four major concerns), but the recorded checklist value and count should be right before any matrix row uses them.
- **Exact fix:**
  1. Replace the Selection item with: `- Selection: Major concern. Volunteers; about a third of those assigned completed each task (32.2% and 35.8% in Task 1, 33.3% in Task 2), with reasons reported for Task 1. Only solutions that pass the acceptance tests are analysed, in both phases. In Task 2, 150 of the 225 randomly assigned participants did not submit a valid solution, and the numbers invited, started and failed are not reported by group (§4.1.2); the paper says three participants were invited for each submitted Task 1 solution (§3.3.1). Attrition by arm after randomisation is unstated, which the rubric counts as a major concern.`
  2. Change the last strength line to `randomised; four major concerns (selection, confounding, precision, conflict of interest).`
  3. Change decision 6 in the implementation record to match: four major concerns, per independent review 1.

### M3. The registry row and the index line misstate the Phase 2 flow

- **Location:** `evidence/SOURCES.md`, P-2025-19 "Can support" text; `evidence/primary/README.md`, P-2025-19 line.
- **What the paper says:**
  - 225 participants were assigned to Task 2 and 75 submitted valid solutions (§4.1.2).
  - 24 of the 76 Task 1 solutions were never evolved (Figure 9 labels "No evolution (24)" and "One evolution (34)").
  - One participant submitted two Task 1 solutions (§3.3.2), so the 76 Task 1 solutions come from 75 people.
- **What the repository says:**
  - Registry: "76 participants added a feature … 75 others were randomly assigned to extend one of those solutions".
  - Index: "Randomised hand-off of 76 first-phase solutions to 75 developers".
- **Why it matters:** Both summary surfaces read as if all 75 randomised developers completed and all 76 solutions were handed on. In fact 225 were randomised, 75 completed, and 24 solutions went unused. The brief itself is correct on this point. This is the same attrition that M2 concerns.
- **Exact fix:**
  - Registry: replace `76 participants added a feature to a small Java application with AI assistants (39, by stated habit and preference, not randomised) or without (37); 75 others were randomly assigned to extend one of those solutions without AI;` with: `76 valid solutions (from 75 participants; one submitted twice) added a feature to a small Java application with AI assistants (39, by stated habit and preference, not randomised) or without (37); of 225 others randomly assigned to extend one of those solutions without AI, 75 submitted valid solutions, by group 40 and 35, and 24 Task 1 solutions were not evolved;`
  - Index: replace `Randomised hand-off of 76 first-phase solutions to 75 developers working without AI;` with: `Randomised hand-off of first-phase solutions to developers working without AI (225 assigned, 75 valid solutions; 24 of 76 solutions not evolved);`

## Non-material findings

- **N1. More internal inconsistencies in the paper.** The four the brief lists are real. For the solution count, Figure 9 gives 24 + 34 + 14 + 3 + 1 = 76 solutions and 52 evolved, so the §4.1.2 figures of 75 and 51 are the ones that are off. The brief's "recorded as found" list is not complete. Add:
  - §4.1.3 says "the median number of added lines for !AI-dev is lower than for AI-dev", but Table 7 gives medians of 123 (AI-dev) and 166 (!AI-dev). The ALT-3 row correctly follows the table.
  - §4.1.1 gives !AI-dev Task 1 as 38 valid of 106 and "the remaining 67 participants" (36 + 23 + 8). 38 + 67 = 105, not 106.
  - The base system is "2 KLoC across 47 files" in Appendix A.3 and "the subpar 2,500 LoC of the base system" in §4.4.1.
  - The Figure 17 caption says "about 4 percentage points"; §4.2.2 says "3 percentage points".
  - The paper's "151 participants" counts the participant who submitted two Task 1 solutions twice: 151 solutions, 150 people.
  - The quotation attributed to anon144 in §4.2.2 carries anon100's metadata ("Treatment … (4.5h, CH=8.61, TC=69%, PP=5.0)"), although the text says anon144 evolved !AI-dev code in 3 hours.
- **N2. Independence wording (repository observation 1).** I verified that the models in Appendix B.2–B.5 have no term for a shared Task 1 solution. But the paper's independence assumption is explicitly about communication. In "Repository interpretation", replace `the paper states that it assumes independent observations.` with `the paper assumes independence of observations in the sense "that the participants did not communicate or influence each other" (§3.4) and does not discuss shared starting solutions.`
- **N3. Blinding (repository observation 3).** I verified that the paper does not state it. For fairness, add what it does say. Replace the last sentence of the third "Repository interpretation" paragraph with: `The paper says Task 2 participants extended code by "an unknown Task 1 developer" (§4.1.2); whether they knew or could tell that their starting code had been written with AI is not stated.`
- **N4. Who the evolving developers were.** Task 2 invitees were drawn from the !AI-dev cohort ("three new !AI-dev participants were continuously invited", §3.3.1). The pilot is an exception: "only two habitual AI users were assigned to Phase 2". In the Phase 2 bullet, after "The remaining 225 volunteers", add `, drawn from those who did not qualify for the AI group (§3.3.1),`.
- **N5. Measurement: "in both groups".** The paper gives the split of self-estimated times only for Task 1 ("19 AI-devs and 20 !AI-devs", §6.1). Replace `67 of the times are participants' later estimates, in both groups,` with `67 of the times are participants' later estimates (19 and 20 by group in Task 1; by subtraction 28 of the 72 Task 2 times, split by group not reported), which the authors believe "generally overestimated" the time,`.
- **N6. Task 2 imbalance in Java skill.** §4.1.2: "The reported levels of Java mastery differed slightly between the treatment and control groups, which we account for later". However, the Appendix B models contain no Task 2 developer skill term (Table 3: Dev2 "Unobserved; assumed balanced by randomization"). Add this to the Confounding item.
- **N7. Phase 1 code-level results that are omitted.** They are observational and untested, but bear on DES-1 and ALT-3. Add one Phase 1 bullet (§4.4.2, Tables 11 and 12):
  - AI-devs added comments more often (79% against 54%).
  - AI-devs had fewer complexity violations but more stylistic outliers in PMD. The authors write: "contemporary use of AI assistants may reduce complexity but add stylistic clutter".
  - !AI-devs did more structural refactorings, and Extract And Move Method "was only recorded by !AI-devs".
- **N8. Bayesian completeness.**
  - Time: add the reported probability "the posterior probability that prior use of AI made Dev2 faster is 76%" (§4.2.1).
  - Perceived productivity: add the posterior mean, −1.26 SD, together with the authors' Figure 17 reading, "The effects are small" (§4.2.2).
- **N9. Dependence note.** He et al. (2026) is registered here as P-2025-12. Replace `The paper cites He et al. (2026), an analysis of Cursor adoption in open-source projects, as related work; it shares no data with a registered source.` with `The paper cites He et al. (2026), registered here as P-2025-12, as related work; the study shares no data with it or with any other registered source.`
- **N10. ALT-5 row.** "Volunteers reached largely through one author's audience" goes slightly beyond the text. Replace it with `The authors say the sample "reflects the reach of the last author's English-language YouTube channel" (§6.3)`.
- **N11. Citation author order.** The brief's citation groups the authors by affiliation. Give the paper's order (Borg, Hewett, Hagatulah, Couderc, Söderberg, Graham, Kini, Farley) as the registry and REFERENCES do, with affiliations after the names.
- **N12. Direction labels (optional).** Plain `Cannot distinguish` has precedent (Broccia HUM-1, Onagh, Tufano). Since every card's strength derives as `Weak`, `Cannot distinguish (within scope; weak)` for DES-1 and ALT-1 would match the Broccia and Pasquale `(within scope; weak)` convention and signal that the card's exposure (coupling) is not measured.

## Assessment of the author's judgment calls

- **Design class `randomised`: defensible.** Phase 2 randomly allocates the evolving developer to a solution (§3.1 Step E; §6.2 "random assignment in Task 2"). The AI exposure was self-selected: AI-dev status required agreement with Q1-7a plus a preference score (§3.1, §3.3.1), and §4.4 states that "Phase 1 was not randomized with respect to AI use". The brief says both plainly. Randomised and quasi-experimental are treated alike in the derivation, and with three or more major concerns the class does not change the strength.
- **Confounding `Major concern`: correct.** The Task 1 groups differed in Java skill (§3.2.2, §4.1.1). The preregistered tests are unadjusted, and the Bayesian models adjust only for two self-reports. Add N6.
- **Directions.**
  - DES-1 `Cannot distinguish`: right. The card's weakening condition is "Under that exposure" (expanded coupling), which is not measured, and the null is underpowered for anything but large effects (§3.4.1, §6.4).
  - Dropping "indirect": acceptable, because later change time by another developer is the card's endpoint, measured directly. The unmeasured exposure is better flagged as "within scope" (N12).
  - ALT-1 `Cannot distinguish`; ALT-3, ALT-5, DEBT-1 and HUM-1 `Context`: all defensible against the card texts.
  - The null is not inflated into reassurance. "It is not evidence that AI-assisted code costs the same to change" and the "does not establish" list are good. It is slightly talked down on CodeHealth (M1).
- **Major-concern count:** four, not three (M2). Measurement `Minor`, precision `Major`, conflict of interest `Major` (disclosed; consistent with earlier batches) and transparency `Minor` are all defensible.
- **Version choice:** sound and consistent. The brief, registry, index, REFERENCES, CHANGELOG and implementation record all say arXiv v3 was read and the published version was not. Nothing is attributed to the published version; REFERENCES says only that it "is recorded". The ID year follows first submission (v1, 1 July 2025), as P-2025-18 does (v3 2026, v1 2025). P-2025-19 is the next free number.

## What I checked and how

- **Quotations:** 48 quoted strings, 47 distinct, all from the paper or abstract page. I checked them by script (`/tmp/rv11a/q.py`, run with `python3 -I`; it normalises whitespace, hyphenation and Unicode punctuation) against `k01.flow.txt`, `k01.txt` and `k01.abs.txt`. All 47 were found. The other 12 quoted strings are repository values or search terms. I checked each locator by reading the surrounding text.
- **Numbers:** I recomputed every derived number in the brief and the implementation record by script (`/tmp/rv11a/n.py`), and all match. That covers 76, 75, 151, 33.6%, 32.2%, 35.8%, 33.3%, 48.3%, 42.1%, −37 and 21.4%, the eight Table 8 shares, 26.28% (printed 26.2%), 2.97 and 225. It also covers the evolved-solution arithmetic: 34 + 2×14 + 3×3 + 4 = 75 and 52 evolved, confirmed against Figure 9. Extra checks found the Task 1 !AI-dev flow sums to 105 (N1) and the Task 2 self-estimates come to 28 of 72 by subtraction.
- **Paper read:** §1–7, Tables 1–12, the Declarations and Appendices A–C in full, plus Figure 9 as an image. Appendix D I skimmed only. I did not read the reference list beyond He et al. and the replication-package entry.
- **Repository observations (decision 9):** all three verified against the full text. On observation 1 the wording needs adjusting (N2).
- **Hypothesis cards:** read DES-1/DES-2, ALT-1, ALT-3, ALT-5, DEBT-1 and HUM-1. I compared direction labels with all C2 briefs changed between `96e3b5b` and `77c1440`.
- **Consistency:** checked the brief, registry row, index line, REFERENCES, CHANGELOG, work record and the K01 candidate record.
- **Repository checks,** run in `/tmp/review147w`:
  - `python3 -m tools.repository_validator` → `Repository contract passed.` (exit 0)
  - `python3 -m tools.evidence_state_check` → `Evidence-state integrity passed.` (exit 0)
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` → `Repository Intelligence context is fresh.` (exit 0)
  - `git diff 77c1440 a687d1b -- report protocols` → empty (0 bytes). The worktree was clean after all runs.
- **Not checked:**
  - the published EMSE article;
  - arXiv v1 and v2;
  - the registered report (arXiv 2408.10758);
  - the replication package or data, so no statistic was re-estimated from data;
  - figures other than Figure 9, which I read only through their captions;
  - the unit tests and the Repository Gate (not requested).
