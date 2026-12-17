+++
source_ids = ["P-2025-19"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Borg et al.: a two-phase experiment on how other developers evolve code written with or without AI assistants (151 participants, one Java application)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2507.00788 lists v3 (26 February 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 11

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K01, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 3](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-review-3.md),
which the maintainer decided on under the round limit after two reviews
returned `Corrections required`.
See the
[batch 11 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Markus Borg (CodeScene; Lund University), Dave Hewett (Equal Experts),
Nadim Hagatulah, Noric Couderc and Emma Söderberg (Lund University), Donald
Graham and Uttam Kini (Equal Experts) and Dave Farley (Continuous
Delivery). *Echoes of
AI: Investigating the Downstream Effects of AI Assistants on Software
Maintainability*. [arXiv:2507.00788v3](https://arxiv.org/abs/2507.00788v3),
26 February 2026. The abstract page lists v1 (1 July 2025), v2 and v3, and
carries the comment "Preprint of study preregistered at ICSME 2025 with
In-Principal Acceptance."

Version note. The C2 Candidate Register names a published article as the
canonical version (Empirical Software Engineering, DOI
10.1007/s10664-026-10889-1). The publisher's page did not serve the article
to this session on 2026-12-15 (it returned a browser check instead of the
text), so the published article was **not read** and is not compared with
v3 here. Everything below describes arXiv v3. The publication date that the
register left open is therefore still open. Versions v1 and v2 were not
read.

Dependence note. The study's design was published beforehand as a
registered report by the same team (arXiv 2408.10758; candidate K02 in the
register, not a registered source). The paper cites He et al. (2026),
registered here as P-2025-12, as related work; the study shares no data
with it or with any other registered source.

**P-2025-19; primary empirical research; a two-phase controlled experiment
whose second phase is a randomised trial.** Reviewed object: arXiv **v3**.
Read on 2026-12-15: the abstract page and the v3 PDF (82 pages), downloaded
with `curl` and converted with `pdftotext` in both modes. Read in full:
sections 1 to 7, Tables 1 to 12, the captions of Figures 1 to 24, the
Declarations, and Appendices A, B.1, B.2 and C. Appendices B.3 to B.5 were
read for the model equations only; Appendix D and the reference list were
not read except for the entries named above. The replication package and the
registered report were not opened.

## Research question, design and population

Questions (§3): "RQ1) Do developers manually evolve code that has been
co-developed with AI assistants more efficiently?" and "RQ2) Does code
co-developed with AI assistants result in higher quality upon manual
evolution?"

- **Recruitment (§3.1, §4.1).** Volunteers answered a call for an experiment
  about software development with AI assistants, through social media and
  the authors' networks; the incentive was a signed book by the last author.
  449 people completed the pre-screening questionnaire; 92.2% were
  professional developers.
- **Phase 1, Task 1 (§3.1, §4.1.1).** Participants added a feature to
  RecipeFinder, a Java and Spring Boot web application of "2 KLoC across 47
  files" built for the study with deliberately substandard code. Who worked
  with an AI assistant was **not** randomised: the 118 volunteers who
  reported habitual use of and a preference for AI assistants formed the
  AI group, and 106 of the others were randomly selected to work without AI.
  Valid solutions (passing the acceptance tests): 39 with AI and 37 without,
  after one participant who reported using AI was moved.
- **Phase 2, Task 2 (§3.1, §4.1.2).** The remaining 225 volunteers, drawn
  from those who did not qualify for the AI group (§3.3.1), were each
  assigned to extend one valid Task 1 solution with a second filter, without
  AI assistance. Quote: "In Task 2, which constituted the RCT, new
  participants were randomly assigned to evolve a valid Task 1 solution."
  75 submitted valid solutions: 40 evolved a solution written with AI
  (treatment) and 35 one written without (control).
- **Outcomes (§3.2).** Completion time; CodeHealth, the code-quality score
  of CodeScene's product, as a line-weighted average over all files with a
  rule set made more sensitive for this study; line coverage of the test
  suite; and perceived productivity on ten Likert items.
- **Analysis (§3.4).** Preregistered two-sided tests without correction for
  multiple testing, and Bayesian models that adjust for the Task 1
  developer's self-reported Java skill and habitual AI use, with three sets
  of priors. The Bayesian results are reported for the case where the Task 1
  developer was a "habitual AI user" (strong agreement with one
  questionnaire item); 16 of the 38 originally assigned AI-group
  participants with valid solutions were such users.
- **Not measured.** Coupling or dependency structure; ownership; defects
  after delivery; security; any effect beyond one hand-off; evolution by
  developers who themselves use AI.

## Directly observed findings

- **Time to evolve the code: no significant difference, wide interval
  (null).** Locator: §4.2.1. Quote: "The treatment group had a median of 136
  minutes (95% CI: 105.5–180.0), while the control group had a median of 173
  minutes (95% CI: 118.1–210.0)." The summary box gives "Median difference =
  −37 minutes; 95% CI [−90, +38]" with Wilcoxon p = 0.56. The analysis uses
  72 of the 75 times.
- **Bayesian estimate for time: direction favours AI-assisted code, not
  robust (null; favourable direction).** Locator: §4.2.1. Quote: "The
  posterior mean effect of using AI is −12.59%, but the posterior
  distribution is wide (CrI: [−45.77%, +32.68%]), encompassing both
  substantial speedups and slowdowns." The reported probability of a
  speed-up: "the posterior probability that prior use of AI made Dev2 faster
  is 76%". And: "When using a pessimistic prior,
  the posterior probability that prior AI use decreases Task 2 completion
  time fell to about 38-39%, which shows that we do not have conclusive
  results yet." With the optimistic prior the effect was significant, "which
  we interpret as a failed sensitivity analysis" (§5.1).
- **Perceived productivity of the evolving developer: no significant
  difference; direction against AI-assisted code (null; adverse
  direction).** Locator: §4.2.2. Quote: "The treatment group had a mean of
  3.95 (95% CI: 3.77–4.12), while the control group had a mean of 4.06 (95%
  CI: 3.88–4.24)." Welch's test p = 0.37. Bayesian, for solutions by
  habitual AI users: probability of a negative effect 84%, posterior mean
  −1.26 standard deviations, with a credible interval from −2.46 to +2.31.
  The authors add: "Our sensitivity analysis shows similar results with
  optimistic, pessimistic, and neutral priors."
  On the predicted answers to the questionnaire items the authors say: "The
  effects are small." Quote: "In Bayesian
  terms, this pattern suggests that negative effects are more likely than
  positive ones, but the evidence is too weak for firm conclusions."
- **CodeHealth after evolution: no significant difference in the
  preregistered test; a small positive Bayesian estimate for one subgroup
  (null; favourable direction).** Locator: §4.3.1. Quote: "The treatment
  group had a mean of 8.49 (95% CI: 8.43–8.54), while the control group had
  a mean of 8.44 (95% CI: 8.39–8.49)." Welch's test p = 0.24. The summary box
  gives "Mean difference = +0.05; 95% CI [−0.03, +0.12]" and Cohen's d =
  0.28. Bayesian, for
  solutions by habitual AI users: "a mean effect of +0.1 (CrI: [+0.02,
  +0.19])" on a scale of 1 to 10. The authors add: "These estimates are
  small but stable under the alternative priors considered in our
  sensitivity analysis." For comparison, the Task 1 developer's
  Java skill: "The mean effect was +0.16 points (CrI: [+0.07, +0.26])."
- **Code-smell changes during evolution differ by group in both directions
  (mixed; untested).** Locator: §4.3.1 and Table 8. Quote: "We observe that
  the treatment group degraded the Complex Method code smell significantly
  more often (55%, 22 solutions)"; the control group's figure is 31% (11
  solutions). The treatment group also introduced the Complex Conditional
  smell more often (7 against 1 solutions) and removed more Complex Method
  smells (8 against 3); the control group introduced Primitive Obsession
  more often (9 against 3). The paper uses the word "significantly" for
  these and reports no test for them.
- **Test coverage: no significant difference (null).** Locator: §4.3.2.
  Both medians are 0.70; "Median difference = 0; 95% CI [−0.01, 0.01]";
  Wilcoxon p = 0.49. Bayesian, for habitual AI users with high Java
  proficiency: P(∆ > 0) = 91%, a model-predicted change of +1 percentage
  point.
- **The trial can detect only large effects (limiting).** Locator: §3.4.1
  and §6.4. The preregistered target was 128 Phase 2 participants; 75 were
  reached. Quote: "For a medium effect size (d ≈ 0.5), the power is
  approximately 0.57, and for a small effect (d ≈ 0.2) approximately 0.17."
  And: "We therefore interpret our frequentist findings as evidence against
  large effects, rather than as evidence for the absence of any effect."
- **About half of the completion times are not system measurements
  (limiting).** Locator: §3.3.2. Quote: "About half of the participants (73
  out of 151, 48.3%) self-reported (Q2-1) that they did not complete the
  task in a single uninterrupted session." The authors replaced 67 recorded
  times with participants' own later estimates at 30-minute granularity and
  removed 11 values above 16 hours, three of them in Task 2 (one treatment,
  two control).
- **Phase 1, observational: participants who used AI finished the first
  task sooner (favourable for speed; not randomised).** Locator: §4.4 and
  §4.4.1. Quote: "AI-devs had a 30.7% shorter median completion time"
  (Wilcoxon p = 0.0029). The authors' caution: "Phase 1 was not randomized
  with respect to AI use, i.e., the findings are observational and do not
  support causal claims."
- **Phase 1, observational: code volume with AI was driven by a few
  participants (limiting).** Locator: §4.1.3 and Table 7. Mean added lines
  were 642.74 with AI and 216.41 without; the medians were 123 and 166.
  Quote: "In Task 1, we notice that four AI-devs skew the distribution by
  adding more than 2,000 lines of code – well above the maximum number of
  660 observed in the !AI-dev group."
- **Phase 1, observational: no significant difference in CodeHealth, and
  smell patterns in both directions (mixed).** Locator: §4.4.1 and §4.4.2.
  CodeHealth: Wilcoxon p = 0.52. Quote: "We found that 72% of AI-devs
  resolved the Bumpy Road smell, compared to 46% of !AI-devs." In the other
  direction, 18% of the AI group against 32% of the other group removed at
  least one Complex Method smell, and new Code Duplication smells came from
  23% against 11%. The authors call the differences in introduced smells
  minor, with high variance and identical medians.
- **Phase 1, observational: comments, refactoring and lint results differ
  in both directions (mixed; untested).** Locator: §4.4.2, Tables 11 and 12.
  Participants with AI added comments more often (79% against 54%) and new
  unit tests more often (46% against 31%, which the authors do not read as
  a clear tendency), and had fewer violations of
  complexity and documentation rules, with more variation in style
  violations; the paper says "significantly fewer" for complexity and
  reports no test. Quote: "Overall, it appears that contemporary use of AI
  assistants may reduce complexity but add stylistic clutter." Participants
  with AI did more simplification refactorings and those without AI more
  structural ones; one such operation, Extract
  And Move Method, "was only recorded by !AI-devs". No test is reported for
  these.

## Derived calculations

Recomputed by script. 39 + 37 = 76 Task 1 solutions and 40 + 35 = 75 Task 2
solutions make the paper's 151; 151 / 449 = 33.6%. Completion: 38 / 118 =
32.2% and 38 / 106 = 35.8% in Task 1; 75 / 225 = 33.3% in Task 2. 73 / 151 =
48.3%. 136 − 173 = −37 minutes, which is 21.4% of the control median.
Table 8 shares: 22 / 40 = 55.0% and 11 / 35 = 31.4%; 7 / 40 = 17.5% and
1 / 35 = 2.9%; 8 / 40 = 20.0% and 3 / 35 = 8.6%; 9 / 35 = 25.7% and 3 / 40 =
7.5%.

Figures inside the paper that do not agree with each other, recorded as
found:

- The speed-up for habitual AI users in Task 1 is 55.9% in the abstract,
  the introduction and the conclusion, "approximately 60%" in §4.2.1 and
  "about 59.6%" in §5.1.
- §4.1.2 says "Of the 75 Task 1 solutions, 24 were not evolved further" and
  refers to "the 51 that were evolved"; §4.1.1 gives 39 + 37 = 76 valid
  Task 1 solutions. With 14 solutions evolved twice, 3 three times and 1
  four times, 75 Task 2 submissions need 52 evolved solutions (34 + 28 + 9 +
  4 = 75), not 51 (74). Figure 9 agrees with 76 and 52: its labels give 24
  solutions without evolution and 34 with one.
- The paper's "151 participants" are 151 valid submissions: one participant
  submitted two Task 1 solutions (§3.3.2), so they come from 150 people.
- §4.1.3 says "the median number of added lines for !AI-dev is lower than
  for AI-dev"; Table 7 gives medians of 123 with AI and 166 without. This
  brief follows the table.
- §4.1.1 gives 38 valid solutions of 106 for the group without AI and then
  accounts for "the remaining 67 participants"; 38 + 67 = 105.
- The base system is "2 KLoC across 47 files" in Appendix A.3 and "the
  subpar 2,500 LoC of the base system" in §4.4.1.
- The caption of Figure 17 says "about 4 percentage points" where §4.2.2
  says "3 percentage points".
- In §4.2.2 the quotation attributed to participant anon144 carries the
  group, time and scores printed for anon100 just above it.
- Internal consistency of the productivity scale is 0.82 in §3.3.2 and
  "Cronbach’s α > 0.85" in §6.4.
- 118 / 449 = 26.3%; the paper prints 26.2%.

## Source-author interpretation

Abstract (verbatim): "Overall, we did not detect systematic maintainability
advantages or disadvantages when other developers evolved code co-developed
with AI assistants. Within the scope of our tasks and measures, we observed
no consistent warning signs of degraded code-level maintainability."

§7: "These findings indicate that, in our setting, prior AI use neither
clearly improves nor degrades downstream manual evolution, with at most a
small positive signal for CodeHealth in this specific subgroup."

§5.3 goes further than the results in two places, and the brief records it
as the authors' view. It says that "developers who prefer working with AI
assistants should continue doing so" and that "AI-assisted development does
not appear to introduce code-level technical debt". The same section names
two risks the study did not measure: growth in code volume ("Reckless use
of AI assistants might quickly bloat codebases") and loss of understanding,
which the authors call cognitive debt. In §5.1 they hypothesise that Task 2
participants who received larger solutions felt less productive, and add:
"While we find no clear patterns supporting this in the data".

## Repository interpretation

This is the only source in the C2 intake so far that measures the endpoint
the design hypothesis names, later change effort by a different developer,
under an experimental hand-off. Its result is a null with wide intervals in
both analyses. The median difference in time runs from 90 minutes faster to
38 minutes slower for AI-assisted code, on a task with medians between two
and three hours. The authors read this as evidence against large effects
and as inconclusive for small or moderate ones, and this brief follows that
reading. It is not evidence that AI-assisted code costs the same to change.

What was randomised matters for how far the result reaches. Task 2
participants were randomly assigned to a solution, so the two groups of
evolving developers are comparable in expectation. The code they received
was not produced under randomisation: AI-assisted solutions came from
volunteers who habitually used and preferred AI, and the paper reports
"slightly more Java beginners in the AI-dev group". The preregistered tests
do not adjust for this; the Bayesian models adjust for two self-reported
characteristics of the first developer. The contrast is therefore between
code from two different groups of authors, one of which used AI.

Other limits follow from the design. The system is small and was built for
the study; the authors say that studying "architectural considerations
requires larger systems". There is one hand-off and no later history.
Several Task 2 participants evolved the same Task 1 solution, and the model
equations in Appendix B have no term for the shared solution; the paper
assumes independence of observations in the sense "that the participants
did not communicate or influence each other" (§3.4) and does not discuss
shared starting solutions. The paper does not report,
by group, how many Task 2 participants were invited, started or failed the
acceptance tests, and only valid solutions are analysed. The paper says
Task 2 participants extended code by "an unknown Task 1 developer"
(§4.1.2); whether they knew or could tell that their starting code had been
written with AI is not stated.

The one result with a credible interval that excludes zero, a CodeHealth
gain of about 0.1 points for code first written by habitual AI users, is a
model-based estimate for a subgroup, on a metric owned by the first
author's employer and configured for this study, and the preregistered test
on the same outcome is not significant. Unlike the time estimate, it is
stable under all three priors (§4.3.1), and the authors put it at about
half a standard deviation (§5.2). The Phase 1 speed result is
observational and concerns the implementation step, which C1 cards cover;
it is not used for a C2 card here.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| DES-1 | Cannot distinguish (within scope; weak) | The card predicts higher later change or maintenance effort after faster local implementation expands coupling faster than assessment and ownership adapt; stable or lower later effort weakens it. The source measures later change time by another developer directly, once, on a 2 KLoC application: median difference −37 minutes, 95% interval −90 to +38, p = 0.56, with power for large effects only. The authors read it as evidence against large effects and inconclusive otherwise. Coupling, dependencies, assessment and ownership are not measured, and the system is too small for architectural effects by the authors' own account. |
| ALT-1 | Cannot distinguish (within scope; weak) | The card holds that existing capability or a new tool supplies the needed function. No significant difference in evolution time, CodeHealth or coverage is compatible with it, and so is the small Bayesian CodeHealth gain for code by habitual AI users; none of these is evidence of equivalence, and the perceived-productivity estimate points the other way with a wide interval. |
| ALT-3 | Context | In Task 1 the mean of added lines with AI is about three times the mean without, while the median is lower; four participants account for the difference. Output volume here says little about typical use. |
| ALT-5 | Context | Use of AI in Task 1 followed stated habit and preference. The Bayesian estimates are reported for habitual AI users, and the first developer's Java skill has a larger estimated effect on later CodeHealth than AI use. The authors say the sample "reflects the reach of the last author’s English-language YouTube channel" (§6.3); 95% men. |
| DEBT-1 | Context | The study observes one hand-off. It follows no retained obligation and measures no later cost; the authors name short-term scope as their first limitation. |
| HUM-1 | Context | The authors warn about loss of understanding under heavy AI use and say more research is needed; the study does not measure understanding, retention or diagnosis. |

**Source hypothesis comparison.** DES-1 predicts that code produced faster
with AI is costlier for others to change later; ALT-1 predicts no added
cost. The source tests this at the scale of one feature on a small
application and finds no significant difference in time, quality score or
coverage. The interval for time (−90 to +38 minutes) includes a moderate
advantage and a moderate disadvantage; the interval for the quality score
(mean difference +0.05 points, 95% CI −0.03 to +0.12; Cohen's d 0.28)
includes a moderate advantage but at most a small disadvantage; the interval
for coverage is narrow (median difference 0, 95% CI −0.01 to +0.01) (§4.2.1,
§4.3.1, §4.3.2). It rules out large effects in this setting, by the authors'
reading, and cannot decide between the two cards for smaller ones. It does
not reach the mechanism DES-1 names, growth of coupling in a real
architecture over time, in either direction.

## Source strength

- Source kind: study (preprint of a study with a peer-reviewed registered
  report; the published journal version was not read).
- Design (studies): randomised. Task 2 participants were randomly assigned
  to a Task 1 solution written with or without AI. Use of AI in Task 1 was
  assigned by stated habit and preference, not at random.
- Selection: Major concern. Volunteers; about a third of those assigned
  completed each task (32.2% and 35.8% in Task 1, 33.3% in Task 2), with
  reasons reported for Task 1. Only solutions that pass the acceptance tests
  are analysed, in both phases. In Task 2, 150 of the 225 randomly assigned
  participants did not submit a valid solution, and the numbers invited,
  started and failed are not reported by group (§4.1.2); the paper says
  three participants were invited for each submitted Task 1 solution
  (§3.3.1), and on a few occasions more (§4.1.2, footnote 18). Attrition by arm after randomisation is unstated, which the
  rubric counts as a major concern.
- Confounding: Major concern. The evolving developers are randomised; the
  authors of the code are not. "Phase 1 was not randomized with respect to
  AI use". The preregistered tests are unadjusted; the Bayesian models
  adjust for self-reported Java skill and habitual AI use of the first
  developer. For the evolving developers the paper says: "The reported
  levels of Java mastery differed slightly between the treatment and control
  groups, which we account for later." The models in Appendix B have no term
  for the second developer's skill, and Table 3 lists that developer as
  unobserved and assumed balanced by randomisation. This is a judgment: for a reader who takes the contrast as
  code from AI-preferring authors against code from others, the concern is
  minor.
- Measurement validity: Minor concern. Completion time is the outcome
  closest to the cards; 67 of the times are participants' later estimates
  (19 and 20 by group in Task 1; by subtraction 28 of the 72 Task 2 times,
  split by group not reported), which the authors believe "generally
  overestimated" the time, and interruption is a covariate in the Bayesian
  model.
  CodeHealth is averaged over the whole codebase, most of which no
  participant changed, with a rule set calibrated for this purpose.
- Precision and reported uncertainty: Major concern. Intervals are reported
  and wide; 75 of a planned 128 participants; power 0.57 for a medium
  effect. The time result changes with the prior.
- Conflict of interest: Major concern, disclosed. Quote: "Markus Borg is
  employed by CodeScene, the company behind the CodeScene analysis tool used
  in this study, including the CodeHealth metric." Three authors are
  consultants at Equal Experts, "a company offering AI-accelerated software
  delivery services among other offerings". The paper adds that "no
  commercial interests compromised the scientific rigor of the study design,
  data collection, or analysis". Public and foundation funding is stated.
  Products and judgment: Equal Experts offers "AI-accelerated software
  delivery services", a service of the kind the study evaluates (development
  with AI assistants), which makes this a major concern whatever the
  direction of the results. CodeScene sells the analysis tool used to measure
  the CodeHealth outcome ("CodeScene is a commercial tool", Data Availability
  Statement; read in the original on 2026-12-17, v3 Declarations; not
  recorded elsewhere in this brief); the paper does not say that it sells AI
  coding assistants, so that link alone would not meet the rule.
- Transparency of data, method or code: Minor concern. Preregistered; a
  replication package with anonymised data and analysis scripts is linked;
  it was not opened in this review, and deviations from the registered
  report were not checked against it.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; four major
  concerns (selection, confounding, precision, conflict of interest).

## What the source does not establish

That code written with AI assistants costs the same to change as other
code, or less, or more; anything about coupling, architecture or ownership;
effects after more than one hand-off or in systems larger than a small
study application; effects of coding agents, which the study predates; what
happens when the evolving developer also uses AI; security; that the
CodeHealth difference for habitual AI users would appear with another
quality measure.

## Limitations, conflicts and external validity

Authors (§6): "First, our two-phase study only allows us to observe
short-term maintainability effects." "Studying architectural considerations
requires larger systems that deserve case study research." "In the worst
case, randomization may have failed to distribute these differences evenly
between the two experimental groups." "Hence, the non-significant results in
Section 4 rule out large effects of prior AI assistance on Task 2 outcomes,
but remain inconclusive with respect to small or moderate effects." "In
addition, our study does not provide any insight into what would happen if
also the Task 2 developers used AI assistants." "Our sample is heavily male
(95%), a stronger imbalance than in the general developer population." The
study ran in late 2024, and the authors say its results predate coding
agents. One participant submitted two Task 1 solutions, and both were
evolved. Conflicts and funding: as under Source strength.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 11. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of DES-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2025-19, arXiv v3 (26 February 2026; first
  submitted 2025-07-01), read 2026-12-15. The published journal version was
  not read.
- Search on 2026-12-15: "2507.00788", "Echoes of AI", "Borg" across
  `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the
  base `77c1440`: no hit. The #147 discovery records and earlier discovery
  registers mention the candidate.
- Trace and script: [batch 11 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 11 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Reviews 1 and 2 (Claude Opus 5.5): **Corrections required**;
  [record 1](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-review-1.md),
  [record 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-review-2.md).
  The findings are applied in this text.
- Maintainer's decision under the round limit, 2026-12-15, in the project
  thread: a third review of the corrected text.
- Review 3 (Claude Opus 5.5, head `daedfb6`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-11-review-3.md).
  Its non-material observations 1, 2 and 4 are optional and were not applied.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
