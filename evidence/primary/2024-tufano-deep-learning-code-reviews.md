+++
source_ids = ["P-2026-41"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Tufano et al.: issues found, time spent and confidence of 29 developers reviewing small programs with and without a ready-made automated review

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-25, #177 (HUM-3)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-25 in
the final verification PR of the HUM-3 intake
([implementation record](../../governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-25: arXiv 2411.11401 lists v1, v2 and v3; v3 is current and is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-24, #177 AC-6, intake batch 3

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate F07, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this change does not propose `Verified`. Independent review 1, part B (2026-12-24, `claude-sonnet-5-6`, head `d5d9268`) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-24, `claude-sonnet-5-6`, head `0d8357a`), a check of those corrections, found them all applied and returned `Corrections required` for one sentence of the batch 3 implementation record, since corrected. Independent review 3 (2026-12-25, `claude-sonnet-5-6`, head `b9e2fbd`), a short check of the corrections after review 2, returned `Confirmed`. The front-matter value `independent_review = "Confirmed"`, a schema placeholder before review 1 and `Corrections required` after reviews 1 and 2, records this latest outcome; it does not set `Verified`.

Findings carry a locator and, where the text allows, a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are PDF pages of the v3 file (the paper prints none).

## Citation, version and access

Rosalia Tufano, Alberto Martin-Lopez, Ahmad Tayeb, Ozren Dabić, Sonia Haiduc
and Gabriele Bavota (Software Institute, USI Università della Svizzera
italiana; Tayeb and Haiduc at Florida State University). *Deep Learning-based
Code Reviews: A Paradigm Shift or a Double-Edged Sword?*
[arXiv:2411.11401v3](https://arxiv.org/abs/2411.11401v3), 29 November 2024; v1
is dated 18 November 2024 and v2 20 November 2024, and neither was read. The
PDF and the abstract page state no venue, journal reference or publisher DOI. A web search on 2026-12-24
returned a listing under the ICSE 2025 research track at conf.researchr.org;
that host was refused by the session's proxy, so publication and peer review
are not confirmed here, and no proceedings version was read.

**P-2026-41; primary empirical research; controlled experiment with three
review treatments.** Read on 2026-12-24: the abstract page
(https://arxiv.org/abs/2411.11401) and the v3 PDF
(https://arxiv.org/pdf/2411.11401v3; 13 pages; SHA-256
`893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4`), fetched
with `curl -sL` and converted with `pdftotext` in default mode (SHA-256
`bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2`, the copy
used for the quotes and numbers check) and in layout mode. Read in full: every
page, Tables I to VI and the reference list. Figures 2 to 6 were rendered and
read; Figure 1 (code examples) was read as text. The replication package
(reference [25], GitHub) was refused by the proxy (one request) and was not
opened.

Dependence notes. Rosalia Tufano and Gabriele Bavota are also authors of
[P-2026-08](2026-crupi-manual-vs-automated-review.md) (a retrospective comparison
of ChatGPT and human review comments), and Tufano, Martin-Lopez and Bavota of
[P-2026-38](2026-martin-lopez-more-code-less-understanding.md) (a different
experiment). All three acknowledge Swiss National Science Foundation project
219294. No shared data is stated. P-2026-18 is by another Tufano (Michele).

## Research question, design and population

Questions (§II, page 2): whether automated support goes with differences in the
characteristics of reviews (RQ0), in the likelihood of identifying quality
issues (RQ1), in time (RQ2) and in reviewers' confidence (RQ3).

- **Participants (§II-A1, pages 2 to 3).** Quote: "We used convenience
  sampling" to recruit 29 participants: 28 current professional developers and
  one former developer now in a graduate program. 82 were invited, 40 accepted,
  32 "completed at least one of the tasks assigned" and 29 were selected for
  analysis. Programming experience averages 11.4 years (median 10, minimum 3,
  maximum 35). 24 have been both reviewer and reviewed; three have never been
  involved in code review.
- **Programs (§II-A2 and Table I, page 3; page 4).** Six small programs, each
  in Java and Python, of 75 to 528 lines. Existing code from Rosetta Code and
  Apache Commons Lang, two translations by the authors, and one written for the
  study; no program is described as produced with AI. The
  authors injected 48 issues over the 12 programs: "78% (64%) evolvability
  issues and 22% (36%) defects in the object Java (Python) programs". Every
  program came with "test cases exercising its basic functionalities" (page 4).
- **Treatments (§II-B, page 4).** MCR, manual code review: no review provided.
  ACR, automated code review: a review generated by "ChatGPT Plus (i.e.,
  GPT-4)" is provided and can be kept, edited or deleted. CCR, comprehensive
  code review: a review written by the authors that names every injected issue,
  rephrased by ChatGPT Plus and presented as automated. CCR is a hypothetical
  best case, not a tool.
- **Assignment (§II-A1, page 2; §II-C, page 4).** Each participant was asked for
  three reviews of different programs in one language, one per treatment. How
  participants were allocated to programs and treatments, and in what order they
  did the treatments, is not stated; the text mentions no random assignment.
- **Reviews analysed (§II-D, page 5).** Of 120 assigned reviews, "96 of them
  were completed by 32 participants"; 72 were selected, 24 per treatment, so
  that the treatments cover the same programs equally often. Priority went to
  participants with two (7) or three (18) tasks.
- **Outcomes (Table II, page 5).** Number of reported issues, sentences and lines
  commented on in the final review; whether each injected issue is identified;
  total time, time reviewing and time writing, from a logging plugin; confidence
  from 1 to 5. In ACR and CCR the final review includes provided comments that the
  reviewer kept.
- **Analysis (§II-D, pages 5 to 6).** Logistic regression for injected issues and
  linear regressions for the rest, with MCR as reference and experience, review
  involvement, language and program as controls (issue type for the logistic
  model only). No term for the participant is listed, although most
  participants contribute several reviews.
- **Severity (§III-B, page 8).** Two outside developers rated issues from 1
  (low) to 3 (high). The authors use "high-severity" for the issues they
  injected.
- **Not measured.** Volume of work per reviewer (fixed by design), understanding
  of the code, any later outcome, queueing or waiting, code known to be
  AI-produced, the author's side of the review, and the time cost of issues
  missed or of low-severity comments.

## Directly observed findings

"No difference detected" below means a result that is not statistically
significant. It is not a finding of no effect or of equivalence; the authors
set no margin.

### RQ0: the submitted reviews

- **Most provided comments were kept.** Locator: §I, page 2: "On average, 89% of
  the issues automatically identified by the LLM have been kept by the reviewers
  in their final review." Locator: §III-A, page 6: provided ACR and CCR reviews
  had on average 8.8 (median 9) and 4 (median 4) issues, and reviewers kept 7.1
  (median 7.5) and 4.0 (median 4). The authors take keeping a comment as
  considering it valid.
- **More issues reported with the ChatGPT review.** Locator: §III-A, page 6.
  Means 11.8 (ACR, median 10.5), 9.6 (CCR, median 9) and 7.7 (MCR, median 7.5).
  Regression coefficient against MCR (Table III, page 7): ACR 4.269 (standard
  error 1.331, p < 0.01), CCR 1.770 (1.338), not significant. Dunn's test, ACR
  against MCR: p = 0.0106 after correction. The ACR count includes the comments
  the tool supplied.
- **Longer reviews with the ChatGPT review.** Locator: §III-A, page 6; Table III,
  page 7. Means 27.79 sentences (ACR, median 27) and 16.3 (MCR, median 11.5);
  coefficient 11.862 (2.836), p < 0.001. CCR 2.549 (2.850), not significant.
- **No difference detected in the number of lines commented on.** Locator: Table
  III, page 7. ACR 5.297 (11.806), CCR −0.798 (11.867). Quote (page 6): "there is
  no clear difference in the coverage (overall, on code, and on comments)".
- **Manual reviews were spread over more distinct lines; no test is reported.**
  Locator: §III-A, page 6, and Figure 3, page 7. All MCR reviews together
  commented on 484 distinct lines, 263 of them only in MCR; CCR 407 and 186; ACR
  371 and 181. The authors say that reviews "starting from automated reviews
  tended to stay focused on the lines of code highlighted in the provided
  reviews". Beyond the pooled counts they show one program as an example (Figure
  4): three issues at unique locations in ACR against eight in MCR. The share of
  a reviewer's comments that fell on lines the tool had pointed to is not
  reported.

### RQ1: issues found

- **No difference in identifying injected issues detected with the ChatGPT
  review.** Locator: Table IV, page 8. ACR against MCR, coefficient −0.004
  (standard error 0.351) on the logistic scale. Quote (page 8): "the final ACR
  reviews submitted by participants uncovered a median of 50% of the injected
  issues, i.e., the same amount uncovered in the MCR reviews". The provided ACR
  reviews alone "already reported, on average, 42% of the injected issues".
- **Near-complete identification when the provided review names every issue.**
  Locator: Table IV, page 8; §III-B, page 7. CCR 4.710 (0.792), p < 0.001. This
  follows from the design: the issues "were already present in the review
  initially provided to them and kept in the final review". Two CCR reviews lie
  below 100%, at about 50% and 86% (read off Figure 5, page 7).
- **The additional issues were rated less severe on average.** Locator: §III-B,
  page 8. Mean ratings: injected issues 2.2, additional issues found manually
  1.8, additional issues recommended by ChatGPT 1.6; the median is 2.0 for all
  three. Injected against additional: p < 0.01, "medium effect size". The raters
  agreed only modestly: "The weighted k agreement [41] was 0.315", with strong
  disagreement (1 against 3) in 5% of issues. No test of ChatGPT's additional
  issues against the manual ones, and no model of the number of low-severity
  issues, is reported.

### RQ2: time

- **No time saving detected; the averages are higher with a provided review.**
  Locator: §III-C, page 8. Total time: MCR mean 42, median 37 minutes; ACR mean
  56, median 42; CCR mean 57, median 50. Quote: "none of the involved independent
  variables (treatments and cofactors) plays a statistically significant role on
  any of the time-based dependent variables". The estimates, errors and p-values
  are not printed; they are "in our replication package".
- **Reading and writing comments.** Locator: §III-C, page 9. CCR mean 17 minutes
  (median 16) against 12 (median 11) from scratch. The text gives no ACR value;
  read off Figure 6 (page 9), its median is about 640 seconds against about 680
  for MCR, so slightly lower.
- **Time on the code.** Locator: Figure 6, page 9, medians read off the figure:
  MCR about 2,110 seconds, ACR about 2,030, CCR about 2,600. The ACR median is
  slightly below MCR; the text does not mention it. The boxes overlap widely, and
  no test values are printed. The authors note higher variability in ACR and
  CCR.
- **Excluded measurements.** Locator: §IV, page 9. "we excluded 13 data points
  (out of 72)" as measurement errors: 4, 5 and 4 in MCR (printed "NCR"), ACR and
  CCR. The authors say this "did not change the final outcome of our study".

### RQ3: confidence

- **No difference in confidence detected.** Locator: §III-D and Table V, page 9.
  Means 3.5 (MCR), 3.7 (ACR) and 3.8 (CCR), median 4 in each. Coefficients: ACR
  0.099 (0.211), CCR 0.180 (0.212), both not significant.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-05.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Number of injected issues found | Number of injected issues found, medians read off the figure: manual (MCR) about 1.5, ChatGPT review (ACR) 1, complete review (CCR) 4. The percentage boxes span about 23 to 81% (MCR) and 17 to 81% (ACR), both with median 50%. No test on the counts. | p. 7, Figure 5 |
| Share of the program that reviewers commented on | Lines commented on, as a fraction of the program (axis says "(%)" but runs 0 to 1), medians read off: overall about 0.08, 0.10, 0.08 (MCR, ACR, CCR); code about 0.14, 0.14, 0.16; documentation about 0.01, 0.03, 0.03. | p. 7, Figure 2 |
| Definition of reviewing time | "Time reviewing" is time on the code "excluding the time spent writing the review, or running the program". | pp. 5 and 6, Table II and II-D |
| Time limits of participants | Authors list among other possible influences "possible time constraints that participants had while performing the review task". | p. 10, IV |
| Length of the reviews provided | Provided ChatGPT reviews ranged from no issues (stopwatch, Python) to 14 (maze-generator, Java). The authors presume this length and reviewers' trust explain the wider spread of times. | p. 9, III-C |
| Severity of issues in the model | With issue severity added to the logistic model, no "impact of it nor changes in the significant variables". | p. 8, III-B |
| Low-severity issues | The paper says "We only observed a significant difference in the number of low-severity issues in the code (in favor of the treatment adopting the ChatGPT-based review)". No such test is printed. | p. 2, finding 3 |
| Spread between reviewers | Automated reviews "result in a lower variability in the types of issues identified by different reviewers for the same program". No number or test. | p. 7, III-A; p. 9, III-E |
| Differences between programs | Program word-utils: coefficient -2.029 (SE 0.706, p < 0.01) on identifying an injected issue, against the reference program. Program size itself is not modelled. | p. 8, Table IV |
| Agreement of the two inspectors | The two inspectors "disagreed only on three reviews" of 72, on the number of reported and of injected issues. | p. 5, II-D |

## Derived calculations (repository computations)

Computed by script from the printed values. Intervals are estimate ± 1.96 ×
standard error and assume the printed errors are right; the listed models have
no participant term, so with repeated reviews the errors may be too small.

- Odds ratios for identifying an injected issue: ACR 1.00, 95% interval 0.50 to
  1.98; CCR 111, 24 to 524. The ACR interval leaves room for half to twice the
  odds.
- Coefficients: issues, ACR 4.27 (1.66 to 6.88) and CCR 1.77 (−0.85 to 4.39);
  sentences, ACR 11.86 (6.30 to 17.42) and CCR 2.55 (−3.04 to 8.13); lines, ACR
  5.30 (−17.84 to 28.44) and CCR −0.80 (−24.06 to 22.46); confidence, ACR 0.10
  (−0.31 to 0.51) and CCR 0.18 (−0.24 to 0.60).
- Total time against MCR, ratio of means and of medians: ACR +33% and +14%; CCR
  +36% and +35%. Descriptive only.
- Kept comments: 7.1 / 8.8 = 81% for ACR; over ACR and CCR together (7.1 + 4.0) /
  (8.8 + 4) = 87%. Neither is the printed 89%; an average of per-review
  percentages could differ from these ratios.
- Lines commented on in one treatment only, as a share of that treatment's
  lines: MCR 263 / 484 = 54%, ACR 181 / 371 = 49%, CCR 186 / 407 = 46%.
- Reviews: 18 × 3 + 7 × 2 + 4 × 1 = 72 from 29 participants. Table I sums to 48
  issues and 3,008 lines. Time data points left: 59 of 72 (18% excluded).

## Source-author interpretation

The authors conclude (abstract, page 1) that reviewers who started from an
automated review "identified a higher number of low-severity issues" but did not
identify more high-severity ones than in "a completely manual process". The first part combines more reported issues with lower average
severity ratings; the number of low-severity issues is not itself reported.
They say the exposure "seems to have biased their behavior, leading to them
barely identifying any additional injected issues" (page 8), and call this "a
clear warning sign for companies interested in adopting automated support in
code review".

On time, they attribute the result to "the reading, understanding, and
double-checking of the provided comments" (page 9), "This might be due to" being
their wording; no measurement isolates that cause. Elsewhere the wording is
firmer: the finding "debunks one of the motivations for automated code review"
(page 8), and reviewers "do not save time" (page 2). A non-significant difference
does not carry that far. On confidence, they suggest that the provided review
"does not help in understanding the code" (page 9); understanding was not
measured.

They say longer reviews "might be more expensive to process for the contributor"
(page 7), which was not measured. Their recommendation is "to adopt automated
reviews as a further check only after the manual inspection. This will not save
time but it could help in identifying additional quality issues" (page 9). That
order was not tested.

## Repository interpretation

The study gives the receiver of code a ready-made review and compares the
result with reviewing unaided. It is therefore a test near HUM-3's fourth remedy
(AI tools for the receiving role), in a setting where neither volume nor AI
authorship of the code is present.

Results point both ways. Against a benefit: no saving of time detected, with
higher averages, and no more injected issues found detectably. For a benefit:
more issues reported in total, most tool comments kept, and, where the provided
review was complete, almost all injected issues in the final review. The last
result shows what reviewers do with a correct list, not what a current tool
achieves. The detection result is imprecise, and a manual reviewer and an
assisted reviewer both ended at a median of 50%.

The narrowing of attention is the authors' main behavioural claim, and it rests
on pooled line counts and one example. Reviewers of the same program in ACR
started from the same comments and mostly kept them, so their final reviews
would overlap more even if each had searched the rest of the code as thoroughly
as a manual reviewer. The number of lines commented on per review does not
differ detectably. The pattern is consistent with anchoring but does not
establish that less of the code was read.

Time is time in the editor during a session, with interruptions possible and
some data points removed by judgment. It is closer to active checking time than
elapsed merge time is, but it is not a clean measure of effort.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Cannot distinguish (indirect) | The code to review is fixed by design and not AI-produced, so the code-to-review handoff is not tested. A neighbouring observation concerns the next handoff, from reviewer to contributor: reviews were longer with the ChatGPT review (coefficient 11.862 sentences, standard error 2.836, p < 0.001) and not detectably longer with the complete one (2.549, 2.850; Table III, page 7). That is content per review; no contributor received it, and volume per receiver and period is not measured. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | The card predicts responses to higher volume per receiver, and volume did not vary. Waiting: not measured. Checks less deeply: no difference detected in lines commented on (ACR 5.297, standard error 11.806; Table III), while manual reviews together covered more distinct lines (484 against 371 and 407; Figure 3, page 7). Hands checking to automation: most provided comments were kept (page 6), but the tool was given, not chosen in response to load. More checking time: averages higher with a provided review, not significant (§III-C, page 8). Later understanding or detection: not measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | Neither content nor count per reviewer is contrasted. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | Programs differ in size (75 to 528 lines, Table I), but time per line or by program is not reported, and size is confounded with program and issues. No volume contrast exists. |
| Prediction 3 (effect also without a handoff) | Not applicable | Participants reviewed other people's code only. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | Every program came with basic tests (page 4); no comparison across levels of machine checking. |
| Remedy 1: smaller batches | Not applicable | Not tested. |
| Remedy 2: automated tests or checks before handoff | Not applicable | Tests were given to everyone. |
| Remedy 3: AI-written summary or explanation | Cannot distinguish (indirect) | A list of review comments is not a summary of the change, and it was added to the code, not read instead of it. It bears on the card's stated risk that verification moves onto the aid: the authors report that reviewers "mostly focus on the code locations commented on in the provided review" (page 7). In that direction: 263 lines covered only by manual reviews against 181 and 186 (page 6). Against it: no difference detected in lines per review. No test of the focus is reported, and shared starting comments alone would raise the overlap. |
| Remedy 4: AI tools for the receiving role | Cannot distinguish (indirect) | The nearest test. Unfavourable: no time saving detected, with means of 56 and 57 minutes against 42 (page 8), and no difference in injected issues detected with the ChatGPT review (−0.004, standard error 0.351; Table IV, page 8). Favourable: more issues reported (4.269, 1.331, p < 0.01; Table III), and near-complete identification with an ideal review (4.710, 0.792, p < 0.001), which follows largely from its design. The detection interval runs from half to twice the odds, the time estimates are not printed, the comparator is manual review of code not known to be AI-assisted and not an unchanged AI-assisted workflow, and later understanding, ownership and escaped defects are not measured. |
| Remedy 5: verification returned to the author | Not applicable | The contributor's side is left to future work (§II, page 2). |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | No higher demand was imposed. As a possible substitute, the ChatGPT reviews alone named on average 42% of the injected issues, and manual reviewers reached a median of 50% (page 8); neither shows adequate checking or its loss under load. |
| ALT-2 (transitional adaptation) | Not applicable | Up to three tasks per person and no learning period. The authors say longer case studies are needed for opinions about the tool to form (page 9). |
| ALT-3 (task mix, scope or counting) | Not applicable | Tasks were assigned, and treatments are balanced over programs; no activity gap is explained. |
| ALT-5 (selection, setting or concurrent change) | Not applicable | Exposure was assigned, not chosen, and there is no association with volume to explain. The missing allocation rule is recorded under *Source strength*. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | Compatible with ALT-6b: no time saving and no gain on injected issues detected with the ChatGPT review. But these are non-significant differences, the time result without an interval; more issues were reported; total cost and later benefit are not measured; and the comparison is not with unchanged AI-assisted practice. |

**Source hypothesis comparison.** HUM-3 part 3 predicts that a specified remedy
shortens intake without lowering later understanding or detection; ALT-6b
predicts too little added benefit for its cost. The source finds, for one tool given to the receiver, no detected change in time or in injected issues found, and more reported issues; the additional issues ChatGPT recommended were rated less severe on average than the injected ones. This is compatible with ALT-6b for this tool in this setting and does not decide it: the differences in time and injected issues are non-significant, and the interval for detection and the missing time estimates leave room for a useful gain or a loss. A discriminating test would review
AI-assisted changes with and without the tool, at realistic volume, with a time
estimate and its uncertainty, and a later test of understanding and escaped
defects.

## Source strength

- Source kind: study (arXiv preprint v3; peer review not confirmed here).
- Design (studies), a class per named result:
  - (a) injected issues identified, (b) reported issues, sentences and lines per
    review, (c) time, (d) confidence: quasi-experimental (assigned treatments,
    each participant asked for all three, balanced over programs, adjusted;
    random assignment is not stated);
  - (e) distinct lines covered and focus on provided locations: descriptive
    (pooled counts and one example, no test);
  - (f) severity ratings and share of comments kept: descriptive.
- Selection: Minor concern. The flow from 82 invited to 40, 32 and 29 is given,
  and exposure was assigned, not self-selected. It is a convenience sample; 24 of
  96 reviews were set aside to balance the treatments, with a stated aim but not
  which reviews or why each, and reasons for dropping out are not stated.
- Confounding, a mark per named result:
  - (a) to (e): Major concern. The rule that allocated participants to treatments
    and programs and the order of treatments are not stated, so learning, fatigue
    or allocation cannot be excluded; the listed controls have no participant
    term. In mitigation, each treatment covers the same programs equally often
    and the models for (a) to (d) adjust for experience, language and program;
  - (f): Not applicable (no treatment effect is claimed).
- Measurement validity: Major concern. Time comes from editor logs with possible
  interruptions, and 13 of 72 points were removed by judgment. "High-severity" means injected
  by the authors, and rater agreement on severity is 0.315. "Valid" means kept.
  Focus on provided locations is not measured per reviewer. Identification of a
  known injected issue, inspected by two authors, is the soundest measure.
- Precision and reported uncertainty, a mark per named result:
  - (a): Minor concern (standard error reported, wide for ACR; the authors say the
    study "could be statistically underpowered", page 10);
  - (b): Minor concern (standard errors reported; wide for lines);
  - (c): Major concern (called not significant, with no estimate, error or
    p-value printed);
  - (d): Minor concern (standard errors reported);
  - (e): Major concern (no measure of uncertainty);
  - (f): Major concern for the share kept (no measure of uncertainty); Minor
    concern for severity (p-value and a verbal effect size only).
- Conflict of interest: No concern. Funding is stated (acknowledgement, page 11):
  the European Research Council under Horizon 2020 (grant agreement 851720) and
  the Swiss National Science Foundation project "PARSED" (219294). A separate
  conflict-of-interest statement is not stated: none was found on the title page,
  in the footnote, in sections I to VI or in the end matter of the v3 PDF (read
  2026-12-24). Product and judgment: the tool evaluated is ChatGPT Plus; all
  authors are listed at two universities, and no company that sells coding or
  review tools is visible as employer, funder or data source.
- Transparency of data, method or code: Minor concern. Prompts, treatments and
  most models are described, and the authors say "Study material and data are
  publicly available [25]" (page 2); the package could not be opened in this
  review. The time models appear only there.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - (a) quasi-experimental; two (confounding, measurement validity);
  - (b) quasi-experimental; two (confounding, measurement validity);
  - (c) quasi-experimental; three (confounding, measurement validity, precision);
  - (d) quasi-experimental; two (confounding, measurement validity);
  - (e) descriptive; three (confounding, measurement validity, precision);
  - (f) descriptive; two for the share kept (measurement validity, precision),
    one for severity (measurement validity).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here the authors are listed at two universities, the data come from an
experiment they ran with recruited developers, and the stated funders are
public. On these facts the cap does not apply; the decision is not this brief's.

## What the source does not establish

That an automated review has no effect on detection or time, or that assisted
and manual review are equivalent (no margin, wide or missing uncertainty); that
double-checking the comments is what took the time; that reviewers read less of
the code because of the tool; that current tools help or fail on larger changes,
real pull requests or AI-produced code; that a tool able to find every issue
exists, or that reviewers would treat its output in the same way; the value of
giving the automated review after the manual one; understanding, ownership,
knowledge transfer or escaped defects; anything about volume per reviewer.

## Limitations, conflicts and external validity

Authors (§IV, pages 9 to 10): interruptions made time hard to measure; some
participants contributed fewer than three reviews, so the study diverged "from
our initially planned within-subject design"; unmeasured factors include
education, work experience, unfamiliarity with the programs and "no past
experience of participants in using code review automation tools"; with 24 data
points per treatment the study "could be statistically underpowered, thus
leading to biased conclusions"; and the injected issues and small programs may
not represent industrial review. Against triviality of the issues, they report
that outside CCR all injected issues were identified "in only 12 out of the 48
code review tasks" (page 10).

Repository additions: whole small programs, not changes to a known system; no
colleague as author and no consequence for the result; one general chat model
(GPT-4) with one simple prompt; participants in CCR were told that a review
written by the authors was automatically generated. Internal points: "96 of them
were completed by 32 participants" would mean that all 32 finished three tasks,
yet the same section counts participants who completed two, and page 10 speaks
of participants who contributed one or two; the printed 89% kept is not
reproduced by the printed averages. Funding and conflicts: see *Source
strength*.

## Screening record F07 compared with the original (repository review)

The record was written from the abstract, the introduction and a partial read.
Its `relationship` field reads in full: "weaken (part 3: AI tool for the
receiving role, remedy 4; and an LLM-written review as a starting point); may
support the card's anchoring risk". Differences found against the v3 PDF:

1. *Direction.* Its `expected_direction` is "Weakens (remedy 4 value) / Cannot
   distinguish". This brief records `Cannot distinguish`: the detection interval
   is wide, the time estimates are not printed, and the comparator is not an
   AI-assisted workflow.
2. *"Null on time and high-severity detection".* These are non-significant
   differences, not nulls; "high-severity" is the authors' name for the issues
   they injected.
3. *Results left out.* Near-complete identification with the complete review
   (4.710, standard error 0.792), no difference detected in lines covered, higher
   average times with a provided review, and the 42% of injected issues that the
   ChatGPT reviews named alone. "Effect sizes not read" is now filled where the
   paper prints them.
4. *Treatments.* The "idealised automated review" was written by the authors and
   only rephrased by ChatGPT Plus; participants were told it was automated. The
   scope field ("outputs of a specific LLM review tool") omits this; the tool is
   a general chat assistant.
5. *Anchoring.* The record takes the focus on the tool's locations as observed.
   It rests on pooled line counts and one example, without a test.
6. *Scope.* "Several languages" is two (Java and Python). "One session each" is
   not stated; each participant was asked for three reviews with breaks between
   treatments. One of the 29 is a former developer.
7. *Funding.* "Not located in the text read" is now filled (page 11).
8. *Dependence.* The record names P-2026-08 only. P-2026-38 also shares three
   authors and the same Swiss grant number.
9. *Author name.* "Ozren Dabic" is printed "Ozren Dabić".

The title, versions, dates, sample size, hours recorded, absence of a delayed
outcome and routing agree with the original.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise, mechanism and remedy), each `Cannot distinguish`
  when added, and a sentence in the card's matrix update. State on 2026-12-28,
  after every row was labelled again and the remedy part was divided (#236):
  premise: `Not informative` (`no-measure`) / `Weak`; mechanism:
  `Not informative` (`no-exposure`) / `Weak`; remedy, AI tools for the receiving
  role: `Not informative` (`null-imprecise`) / `Weak`; occurrence part (pull
  requests per available reviewer; one firm): `Not informative` (`no-measure`) /
  `Weak`. The matrices hold the current labels; the judgments on this card
  elsewhere in this brief are those made at intake and are not changed here. The
  register is a non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 3 intake PR (#225) by the calling session.
  No report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` mention the candidate; they
  are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-41, arXiv 2411.11401 v3 (29 November 2024),
  PDF SHA-256 prefix `893d91254e035f79`, read 2026-12-24.
- Search on 2026-12-24 (this session, read-only) for "2411.11401" and
  "Double-Edged Sword" across the working tree: hits only in #177 records under
  `governance/reviews/`. No duplicate in `evidence/SOURCES.md` (also searched for
  "Tufano"). The calling session repeats the search on the final tree and records
  the trace.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 3 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes.
- Review 1, part B (head `d5d9268`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-b.md). Its findings are applied in this text; where one was applied with a difference, the batch 3 implementation record says so. No `Verified` state was proposed at that head.
- Review 2 (head `0d8357a`, a check of the corrections after review 1): **Corrections required**, for one sentence of the batch 3 implementation record; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-2.md). The sentence is corrected; this brief was not changed after review 2 apart from this section and the state paragraph.
- Review 3 (head `b9e2fbd`, a short check of the corrections after review 2): **Confirmed**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-3.md). No `Verified` state was proposed at that head.
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
