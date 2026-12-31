+++
source_ids = ["P-2026-42"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Maddila et al. (Meta): reviewers' time on diffs with and without AI-generated fixes for their review comments, in two randomised trials at Meta (October to December 2024)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 3 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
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

- Version check on 2026-12-25: arXiv 2507.13499 lists v1 (the only version) as current, which is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-24, #177 AC-6, intake batch 3

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H49, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**: the original was read in full and this
brief is written; the calling session registers and indexes it. Integration
audit is **In progress**: this change does not propose `Verified`. Independent review 1, part B (2026-12-24, `claude-sonnet-5-6`, head `d5d9268`) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-24, `claude-sonnet-5-6`, head `0d8357a`), a check of those corrections, found them all applied and returned `Corrections required` for one sentence of the batch 3 implementation record, since corrected. Independent review 3 (2026-12-25, `claude-sonnet-5-6`, head `b9e2fbd`), a short check of the corrections after review 2, returned `Confirmed`. The front-matter value `independent_review = "Confirmed"`, a schema placeholder before review 1 and `Corrections required` after reviews 1 and 2, records this latest outcome; it does not set `Verified`.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are those printed in the paper, which equal the PDF pages.

## Citation, version and access

Chandra Maddila, Negar Ghorbani, James Saindon, Parth Thakkar, Vijayaraghavan
Murali, Rui Abreu, Jingyue Shen, Brian Zhou, Nachiappan Nagappan and Peter C.
Rigby. *AI-Assisted Fixes to Code Review Comments at Scale*.
[arXiv:2507.13499v1](https://arxiv.org/abs/2507.13499v1) [cs.SE], 17 July 2025,
the only version listed on 2026-12-24. Affiliations (page 1): "All the authors
are with Meta Platform Inc, Menlo Park, California, USA." Rigby is also listed
with Concordia University, Montréal.

Publication status: preprint. The running header reads "TRANSACTIONS ON
SOFTWARE ENGINEERING, VOL. X, NO. Y, JULY 2025", with placeholders for volume
and number; no acceptance or journal reference is stated in the PDF or on the
abstract page. A web search on 2026-12-24 returned a page of the FSE 2026
industry papers track with nearly the same title (conf.researchr.org); the
session's proxy refused that host (one try), so the venue, its peer review and
any later version of the text are not confirmed.

**P-2026-42; primary empirical research; two randomised controlled trials of a
review tool inside one firm, followed by two full rollouts without a control
group and an offline comparison of three models.** Read on 2026-12-24: the
abstract page (https://arxiv.org/abs/2507.13499) and the v1 PDF
(https://arxiv.org/pdf/2507.13499v1; 14 pages by `pdfinfo`; SHA-256
`bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7`, which
matches the prefix recorded at screening), each fetched once with `curl -sL`.
Read in full: every page in `pdftotext -layout` text, with Tables 1 to 5 and
the reference list. The quotes check ran against the default-mode `pdftotext`
copy (SHA-256
`f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9`). Rendered
and looked at: Table 4 and pages 3, 6, 10 and 11 (Figures 1, 2, 4 to 7, Tables 1
and 5). Figure 3 (system architecture) was not rendered. No number below is
read off a figure.

Dependence notes. James Saindon, Nachiappan Nagappan and Peter Rigby are also
authors of P-2026-33 (RADAR, Meta), a different Meta tool with different
reported data; both studies use Meta's Phabricator telemetry. Two further
candidates of the same search, H44 and H46, share authors and the firm. The paper cites P-2024-03 (Cihan et
al., reference [4]) and P-2023-01 (Peng et al., reference [38]) as related
work; no shared data is stated.

## Research question, design and population

The paper states aims, not numbered questions: to build a system that turns
reviewers' comments into suggested patches, and (abstract, page 1) "To ensure
that our AI-assisted fixes do not negatively impact the time it takes to do code
reviews".

- **Setting (§2, pages 2 to 4).** Meta's changes ("diffs") are reviewed in
  Phabricator, after linters, tests and build checks. Quote (page 2):
  "software engineers submit tens of thousands of pull requests (known as
  “diffs”) every day."
- **Tool: MetaMateCR (§4.2.1, pages 6 to 7; §6.2, page 9; Figure 2).** A person
  writes a review comment. A classifier (GPT-4o) decides whether it is
  actionable; a model writes a patch. Quote (page 6): "We do not show all
  actionable AI-generated patches." A patch is shown when it passes build, lint
  and test checks, "Or, if the reviewer explicitly approves the AI patch." The
  patch appears under the reviewer's comment, and the diff's author may accept
  or discard it. So the AI content is a proposed fix to a reviewer's comment. It
  is not the change under review, and whether the reviewed changes were
  themselves written with AI is not stated.
- **Trials (§4.2, page 6; §7.1, pages 9 to 10; Tables 1 and 4).** Both compare,
  quote (page 6), "a “No AI patches control” condition with a “GPT-4o AI
  suggestions” test condition".
  - *Experiment 1*, 17 October to 21 November 2024: patches visible to reviewers
    and authors.
  - *Experiment 2*, from 22 November 2024: patches shown to authors and
    collapsed for reviewers. Quote (page 10): "reviewers could still see the
    generated change if they were interested". Its end is 18 December in the
    text (page 10) and 20 December in Table 1 (page 6).
- **Rollouts (§7.2, pages 10 to 11).** *Experiment 3*, 18 December 2024 to 14
  January 2025 (model SmallLSFT), and *Experiment 4*, 1 February to 2 March 2025
  (LargeLSFT), went to everyone. Quote (page 10): "we do not conduct a
  controlled trial because we want all engineers to experience the improvement".
  Both models are fine-tuned from Llama models on Meta's review data.
- **Time outcomes (§4.2.2, page 7; Table 2, page 8).**
  - TimeSpent: "The amount of time reviewers spend examining each diff. This is time
    spent on the review page for a diff (AKA eyeball time)" (Table 2), and "the amount
    of time that the reviewers spend actively looking at the review in Phabricator, i.e.
    eyeball time" (§4.2.2). How idle time on the page is left out is not stated.
  - TimeInReview: time "when a diff is waiting for review or is being actively
    reviewed", without the author's rework time. It mixes waiting and work.
  - WallClock: from publishing the diff until it is accepted or abandoned.
- **Acceptance outcomes (Table 2, page 8).** ActionableToApplied is patches
  applied by authors over actionable comments; ShownToApplied is patches applied
  over patches shown. Part of the applied patches is detected by heuristics
  (page 6).
- **Tests.** t-test for times, Fisher test for acceptance (page 7).
- **Offline comparison (§4.1, page 5; Table 3, page 8).** Three models on 206
  human-annotated pairs of reviewer comment and human patch. Exact match
  means that the file after the AI patch equals what people pushed.
- **Not reported about the trials.** What was randomised (diffs, authors or
  reviewers); how many diffs, reviewers or comments were in each arm; who was
  eligible or excluded; balance between arms; group means, standard errors or
  intervals; whether a reviewer could meet both conditions.
- **Not measured, or not reported.** Lines or patches per reviewer; time per
  unit of content; reviewers' other work or available time; authors' time on its
  own; depth or quality of review; defects or reverts; later understanding or
  ownership; cost.

## Directly observed findings

### Trials: review time (No AI patches against GPT-4o patches)

- **With patches visible to reviewers, reviewers spent more time on the review
  page.** Locator: Table 4, page 9. TimeSpent, Experiment 1: 6.7%, p ≪ .001. The
  text of §7.1 on the same page gives another value for the same measure, quote:
  "the time that reviewers looked at the diff (5.5%, p = .029)". Those are the
  TimeInReview figures of Table 4. The paper does not explain the difference;
  both values are positive and significant.
- **Diffs were longer in review.** Locator: Table 4 and §7.1, page 9.
  TimeInReview, Experiment 1: 5.5%, p = .029. The abstract and §1.4 say "over
  5%".
- **Total time to close: higher, not significant.** Locator: Table 4 and §7.1,
  page 9. WallClock, Experiment 1: 3.0%, p = .095. Quote: "was not statistically
  significant but was trending upwards". No reduction in time to close was
  detected in either trial.
- **With patches collapsed for reviewers, no difference detected.** Locator:
  Table 4, page 9; §7.1, page 10. Experiment 2: TimeInReview 0.42%, p = .86;
  TimeSpent 1.24%, p = .66; WallClock 0.26%, p = .67 (the text prints the second
  p-value as 0.67). All three point estimates are above zero. No interval and no
  margin for equivalence is given, so this is not a finding of no effect.
- **The two trials are not compared with each other.** Table 4 tests each trial
  against its own control. The paper reports no test of whether the effect in
  Experiment 2 is smaller than in Experiment 1 (see *Derived calculations*).
- **More suggestions went with longer reviews (stated, no numbers).** Locator:
  §7.1, pages 9 to 10. Quote (page 9): "The analysis shows longer review times when
  more AI code suggestions are displayed"; this held (page 10) even when the
  suggestions "are only viewed without being accepted or rejected". No size,
  test, sample or time measure is given, and the number of suggestions was not assigned.
- **Reviewers' reports (from "qualitative feedback groups"; no count).** Locator: §7.1,
  page 10. Quote: "Qualitative feedback from engineers suggests the current experience
  compels reviewers to read and vet any AI patches prior to accepting a diff, thus
  increasing review times."

### Acceptance by authors (all four experiments)

- **Trials: no difference detected in acceptance.** Locator: §7.1, page 10;
  Table 5, page 11. ActionableToApplied 10.71% in Experiment 1 and 10.53% in
  Experiment 2, p = .75. ShownToApplied: the text gives "18.90% vs 21.27%",
  Table 5 gives 19.90% and 21.27%, p = .56. The two experiments ran one after the
  other, so this is not a randomised comparison.
- **Rollouts: higher acceptance with the fine-tuned models.** Locator: Table 5
  and §7.2, page 11. ActionableToApplied 16.13% with SmallLSFT and 19.75% with
  LargeLSFT, each p ≪ .001 against the model before it. ShownToApplied 27.55% (p
  ≪ .001) and 28.74% (p = .054). Quote on the last: "we did not see any
  statistically significant change in ShownToApplied (28.74%, p = .054) compared
  to SmallLSFT."
- **Rollouts: "no regression" in review time, without numbers.** Locator: §7.2,
  pages 10 to 11. Quote (page 11): "We find no regression in our safety metrics."
  There was no control group, and no values, tests or comparison period are
  given.

### Offline model comparison

- **Fine-tuned models matched the human patch more often.** Locator: Table 3,
  page 8. Exact match on 206 items: GPT-4o 59.22%, SmallLSFT 63.11%, LargeLSFT
  67.96%. Successful patch generation: 97.57%, 97.09% and 99.51%, so SmallLSFT is
  slightly below GPT-4o there. No test or interval is given.

### Inconsistencies inside the paper

1. TimeSpent in Experiment 1: 6.7%, p ≪ .001 (Table 4) and 5.5%, p = .029
   (§7.1), both page 9.
2. End of Experiment 2: 20 December (Table 1, page 6) and 18 December (§7.1,
   page 10), the day Experiment 3 begins.
3. ShownToApplied in Experiment 1: 18.90% (page 10) and 19.90% (Table 5, page
   11).
4. TimeSpent in Experiment 2: p = .66 in Table 4; page 10 lists three p-values without naming their measures, and the second is p = 0.67.
5. The conclusion (page 13) claims "statistically significant regressions on how
   long reviewers looked at a diff and how long it took to close a diff". Time
   to close is WallClock, which was not significant (p = .095).
6. LargeLSFT over GPT-4o in ActionableToApplied: "6.6 pp" (§1.3, page 2) and
   "9.22 pp" (page 11). The first goes with a GPT-4o rate of "13% of the time"
   (§1.1, page 2), the second with 10.53%.
7. The abstract says the redesign was "to only show authors the AI patches" (page
   1). Reviewers could still expand them (page 10).
8. Successful patch generation is defined as compiling and passing checks (§1.1,
   page 1) and as a patch that could be generated and applied (§4.1, page 5).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-05.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What followed the trial | "Given these regressions MetaMateCR was rolled back and a detailed investigation ... was conducted." | p. 9, 7.1 |
| How the suggestion is shown to the reviewer | "Minor edits are visible in their entirety, while more significant changes are abbreviated and can be expanded into a modal dialog." | p. 9, 6.2 |
| Whether review can be skipped | "At Meta, code review cannot be skipped and engineers still must review and comment on diffs". | p. 12, 9 |
| Usual review times at the company | Cited from the authors' earlier work [9], not measured here: reviews often finish a few hours after publishing (median 2.5 hours), about 75% in under 24 hours. | p. 12, 9 |
| Definition of TimeSpent | "TimeSpent is the amount of time that the reviewers spend actively looking at the review in Phabricator, i.e. eyeball time." Also "reviewers did not spend more time actively examining diffs". Table 2 has the looser "time spent on the review page". | p. 7, 4.2.2; p. 2, 1.4; p. 8, Table 2 |
| Source of the reviewers' reports | "a detailed investigation of the data and qualitative feedback groups was conducted"; then "Qualitative feedback from engineers suggests ..." | pp. 9 and 10, 7.1 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-05.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What WallClock includes | WallClock "includes both the TimeInReview and the time the authors spend making the fixes". | p. 7, 4.2.2 (also p. 9, 7.1: "total time in review that includes both reviewing and author fixes") |
| Acceptance of the fixes by the smaller model | SmallLSFT's production acceptance of 16.13% is "a 4 pp and 1.25 pp improvement over GPT-4o" (offline and production). Elsewhere the production gain is 5.6 pp (16.13 against 10.53). | p. 2, 1.2; against p. 2, 1.5 and p. 11 |

## Derived calculations (repository computations)

Computed by script. The intervals are not in the paper. They hold only if each
p-value is two-sided and the estimate is about normally distributed, so that the
standard error is the estimate divided by the z value of its p-value.

- Experiment 1: TimeInReview 5.5%, about 0.6% to 10.4%; WallClock 3.0%, about
  −0.5% to 6.5%. TimeSpent has no exact p-value: at p = .001, taken as an upper
  bound, 6.7% would have an interval of about 2.7% to 10.7%, and a smaller
  p-value would narrow it.
- Experiment 2: TimeInReview 0.42%, about −4.2% to 5.1%; TimeSpent 1.24%, about
  −4.3% to 6.8%; WallClock 0.26%, about −0.9% to 1.5%. On this premise the
  TimeSpent interval just includes the 6.7% of Experiment 1, so Experiment 2
  does not exclude an effect of that size. It leaves TimeInReview room for
  nearly the 5.5% of Experiment 1.
- Difference between the trials, if they are also independent: TimeInReview 5.1
  points, z = 1.47, p of about 0.14; TimeSpent 5.5 points, z = 1.57, p of about
  0.12 at p = .001 for Experiment 1. A smaller p-value there would lower this to
  about 0.05 at the least, where all the error comes from Experiment 2. On these
  premises the fall between trials is not significant at the 5% level.
- The implied standard error of WallClock is about 1.8 points in Experiment 1
  and 0.6 in Experiment 2, while that of TimeInReview is about 2.5 and 2.4. The
  paper gives nothing to explain this, a further reason to treat these intervals
  as indicative.
- Acceptance: 16.13 − 10.53 = 5.60; 19.75 − 16.13 = 3.62; 19.75 − 10.53 = 9.22;
  27.55 − 21.27 = 6.28 points, as printed (6.3).
- Exact match on 206 items: 122, 130 and 140 matches reproduce the three printed
  percentages. The gains are 8 and 10 items, or 3.9 and 4.9 points.

## Source-author interpretation

The summary box on page 10 says: "reviewers were not only reviewing authors’ code, but also
reviewing and feeling a responsibility to check the AI patch that was generated
based on their comments. This leads to longer review processing times." The
conclusion (page 13) adds that reviewers "were taking on the additional role of
checking the fix to the code".

On the redesign, the authors say it "led to a safe user experience that did not
have any regressions in the time it takes for code review" (page 10), and that
collapsing the patch "solved the regression in time in review, and
appropriately, put the burden of fixing the code back on authors" (page 13).
These statements are stronger than non-significant differences in one trial. In
Table 4 they say it more narrowly: "reviews do not take statistically longer"
(page 9).

They read the WallClock trend of Experiment 1 as follows: "This trend likely
indicates that while we are slowing reviewers down authors are not impacted"
(page 9). Authors' time was not reported separately.

They ask "should reviewers take on the responsibility of fixing authors’ code?"
and answer: "Our findings suggest that perhaps not." (page 13). They say that
showing patches to reviewers "adds to the already significant workload of
experienced reviewers" (page 13), citing other work for that workload; workload
was not measured. They compare their acceptance rates with Google's and claim
only "a similarly high level" (page 12).

## Repository interpretation

The study randomised whether AI patches appeared in review, and measured time on
the review page, which is closer to active checking time than the elapsed times
most registered sources report. With the patches in the reviewer's view, page
time was higher.

What was added matters. It was a machine-written answer to the reviewer's own
comment, sitting beside the change under review. The amount of code per reviewer
is not reported and need not have changed. The result therefore shows that a
further AI artifact in the reviewer's view costs reviewer time in this setting.
It does not show what happens when AI-assisted authors send reviewers more code.

Two readings of the extra time stay open. Reviewers may have checked the
patches, as the authors say and as some engineers reported. The page also had
more to display, expand, approve or disapprove, and time on it would rise with
any of these. The paper has no measure that separates them.

The second trial supports less than its summary. The differences are smaller and
not significant, but the trial does not exclude a slowdown of a similar size
(under the stated premises), and the two trials are not compared with each other.
They ran one after the other. The tool's stated goal is "to help authors address
reviewer comments more quickly" (page 9); neither trial detected a shorter time
to close a diff.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments against [the HUM-3 card](../../research/hypotheses/HUM-3/card.md) are
this brief's. They are provisional until the independent review and the matrix
update of AC-6, and are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Cannot distinguish (indirect) | Experiment 1 adds AI-written patches to what a reviewer sees (§7.1, page 9). That is the treatment, not an observed rise: no count of patches, lines or diffs per reviewer is reported. The patches answer reviewers' own comments; whether authors used AI upstream is not stated. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | *More active checking time:* page time rose by 6.7%, p ≪ .001 (Table 4; the text says 5.5%, p = .029; page 9), in the direction the card predicts. Whether it was taken from other work, or fitted in time that was available, is not recorded, and the card needs that to tell this response from ALT-1. *Waits longer:* TimeInReview rose by 5.5%, p = .029, but it mixes waiting with active review; WallClock 3.0%, p = .095, was not significant. *Checks less deeply:* no depth and no time per unit of content is reported. *Hands checking to automation:* patches were filtered by automated checks in both trials; no change in coverage by people is reported. With patches collapsed no difference was detected in any time measure (0.42%, 1.24%, 0.26%), which is not equivalence. Volume per receiver against available time, the card's exposure, is not measured. |
| Prediction 1 (responses scale with content, not count) | Cannot distinguish (indirect) | Toward it: reviewers' time per diff rose when content was added to the view of a diff, and the authors state that review times were longer "when more AI code suggestions are displayed" (page 9). Limits: the added content is a second artifact, so a model with a fixed cost per item checked predicts the same; amounts of content are not given; the second statement has no numbers and concerns a count of suggestions that was not assigned. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable (not measured) | Neither change size nor time per unit of content is reported. |
| Prediction 3 (effect also without a handoff) | Not applicable (not measured) | Authors handled the patches too, but their time and understanding are not reported. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable (not measured) | Reviewer time rose although displayed patches had normally passed build, lint and test checks (§6.2, page 9). There is no contrast between levels of machine checking, so the gradient is not tested. |
| Part 2, later understanding and detection | Not applicable (not measured) | No defects, reverts or understanding are reported. |
| Remedy 1: smaller batches | Not applicable | Not tested. |
| Remedy 2: automated tests or checks before handoff | Not applicable | Validation is part of the tool in both trials and is never compared with its absence. |
| Remedy 3: AI-written summary or explanation | Not applicable | The artifact is a proposed code fix, not a summary of the change, and it does not replace anything the reviewer must read. The report that reviewers felt compelled "to read and vet any AI patches" (page 10) resembles what the card predicts for a representation that itself needs checking, but only by analogy. |
| Remedy 4: AI tools for the receiving role | Cannot distinguish (indirect) | Both results: in the reviewer's view the tool went with more reviewer time (Table 4, Experiment 1); collapsed, no difference was detected (Experiment 2). Neither shows a time saving for the reviewer. The tool's stated aim is to help authors, not to raise the reviewer's rate; the comparator is no AI patches, not an unchanged AI-assisted workflow; detection and later understanding are not measured. |
| Remedy 5: verification returned to the author | Cannot distinguish (indirect) | Experiment 2 leaves the patch to the author and collapses it for the reviewer; no difference in reviewer time from "no AI" was detected, and authors' acceptance showed no detected difference from Experiment 1 (10.71% and 10.53%, p = .75; page 10). Only the checking of the AI patch moves, not the checking of the change. The two designs are not tested against each other, authors' time is not reported, and the authors themselves say the burden went "back on authors" (page 13), which is the displacement the card asks to count. |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | A rise of 6.7% in page time could fit inside time reviewers had, as ALT-1 allows, or displace other work. Neither available time nor quality is reported. Experiment 2 fits ALT-1 too, but nothing shows that a demand was absorbed. |
| ALT-2 (transitional adaptation) | Cannot distinguish (indirect) | The first trial ran about five weeks and no time course is given, so whether reviewers got used to the patches is unknown. The change after it was a specified redesign, not shown to be routine adaptation, and recovery across the two trials is not tested. |
| ALT-3 (task mix, scope or counting) | Not applicable | No rise in volume or activity count is reported that a change of mix or counting could explain. The doubt about what page time captures is a measurement limit (*Source strength*). |
| ALT-5 (selection, setting or concurrent change) | Cannot distinguish (indirect) | Within a trial, assignment was randomised, so selection into AI use is not the obvious explanation of the time difference. The unit, the numbers and the balance of the arms are not reported, so that cannot be checked. The contrast between trials is open to concurrent change (different weeks, changed design). No association between volume per receiver and a response is tested, which is what ALT-5 addresses here. One firm. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | Neither trial detected a shorter time to close (WallClock 3.0%, p = .095; 0.26%, p = .67), and reviewers' time rose in the first. These are non-significant or partial costs without intervals; authors' effort saved, quality and total cost are not reported, and the comparison is not with the workflow HUM-3's remedies start from. |

**Source hypothesis comparison.** HUM-3 part 2 predicts that content beyond what
a receiver can take in brings waiting, shallower checking, automation or
displaced work. ALT-1 predicts that available capacity absorbs it. In the first
trial reviewers' page time rose when AI patches were put in front of them. Both
accounts allow that, and they part over whether the time came from other work or
from spare capacity, which was not recorded. The source is informative on a
narrower point: an AI artifact added to the receiver's view was not free for the
receiver in this setting. The second trial is compatible with hiding the
artifact removing that cost and also, on the derived intervals, with a cost of
similar size remaining. The observations that would separate the accounts are
time per unit of content, each reviewer's load and available time, and defects
found.

## Source strength

- Source kind: study (preprint; peer review not confirmed).
- Design (studies), a class per named result:
  - (a) review time within each trial (Table 4): randomised;
  - (b) the change in review time between the two trials: descriptive (two
    successive trials, difference not tested);
  - (c) acceptance rates across the four experiments (Table 5): observational
    comparison of successive periods, without controls;
  - (d) "no regression" in the rollouts: descriptive statement;
  - (e) offline model comparison (Table 3): descriptive comparison of three
    models on one fixed set;
  - (f) longer reviews with more suggestions, and reviewers' feedback:
    descriptive statements.
- Selection: Major concern. Who or what was randomised, how many entered each
  arm, eligibility, exclusions and losses are not stated. The paper says only
  that the tool covers two large codebases and four languages "As of writing
  this paper" (page 6) and that the rollouts covered everyone.
- Confounding, a mark per named result:
  - (a) Minor concern: assignment was randomised, but balance is not reported,
    and whether one reviewer could meet both conditions is not stated;
  - (b) Major concern: different weeks and a changed design;
  - (c) Major concern: successive periods, with model and user experience changing
    and no adjustment;
  - (d) Major concern: no control group;
  - (e) Minor concern: same items for all models, but training-set size and
    context size changed together (128K against 16K; page 5);
  - (f) Major concern: the number of suggestions was not assigned.
- Measurement validity: Minor concern. TimeSpent is logged time on the review
  page, a direct but imperfect measure of active review: the handling of idle
  time is not stated, and the page itself held more content in the treated arm.
  TimeInReview mixes waiting and work. The heuristics for applied patches miss
  some, as the authors say (page 6). Table 4 and the text disagree on the key
  value.
- Precision and reported uncertainty, a mark per named result:
  - (a) Minor concern (p-values from t-tests; no interval, standard error or
    sample size);
  - (b) Major concern (no test);
  - (c) Minor concern (p-values from Fisher tests; no interval or counts);
  - (d) Major concern (no values);
  - (e) Major concern (no uncertainty);
  - (f) Major concern (no values).
- Conflict of interest: Minor concern. Funding and conflicts of interest are not
  stated: none was found on the title page, in the footnotes, in sections 1 to
  10, in the acknowledgements (page 13, which thank named people for "their help
  and support") or after the references of the v1 PDF (read 2026-12-24).
  Product and judgment: all ten authors are listed with Meta, which built and
  runs the tool studied. The paper describes MetaMateCR as enabled "for engineers
  at Meta" (page 13) and names no product sold to customers; it calls the Llama
  base model an "open source public model" (page 2). No page showing that Meta
  sells tools of this kind was opened for this brief, so a link of the rubric's
  kind is not established. Self-evaluation is recorded under *Facts for the E3
  cap*. This follows the treatment of P-2026-33.
- Transparency of data, method or code: Major concern. Quote (page 2): "we cannot
  release the benchmark and data set". Whether the trial data or code can be
  inspected is not stated, and the trials lack the unit of randomisation, sample
  sizes and group values.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is
  derived per hypothesis, with fit, beside each matrix row):
  - (a) randomised; two (selection, transparency);
  - (b) descriptive; four (selection, confounding, precision, transparency);
  - (c) observational without controls; three (selection, confounding,
    transparency);
  - (d) descriptive; four (selection, confounding, precision, transparency);
  - (e) descriptive; three (selection, precision, transparency);
  - (f) descriptive; four (selection, confounding, precision, transparency).

**Facts for the E3 cap (decision for the maintainer).** The rubric caps at `Weak`
a study that a vendor runs on its own customers' or users' data, for any
hypothesis the result could promote (`governance/hypothesis-evaluation.md`,
*Caps (#181, E3)*). The facts here: the study was run and written by ten authors
all listed with Meta (one also with a university); it evaluates a tool Meta
built, on Meta's own engineers and telemetry; trial data are not offered. The
people studied are employees, not external customers. The model in both trials
was GPT-4o, a public model that is not described as Meta's; the later models are
fine-tuned by Meta. The first trial's result is unfavourable to the tool as first
designed. The second trial and the rollouts are favourable to the redesign and to
Meta's own models. Whether the cap covers a firm studying its internal tool on
its own employees is not decided here; the same question is open in the
P-2026-33 brief. Decided by the maintainer on 2026-12-25 (#177): the cap applies
to both sources (rubric, *Caps*).

## What the source does not establish

That AI-assisted authoring raised the volume of code each reviewer had to take
in; that reviewers were overloaded, or that comprehension limits review; that the
extra page time was all spent checking patches; that it displaced other work;
that review became better, worse or shallower; that collapsing the patches
removed the slowdown, or that reviews with collapsed patches take the same time;
that authors were not slowed; that the tool shortens the time to close a diff;
that rollouts caused no slowdown; that acceptance rose because of the model and
not the period; defects, understanding, ownership or net value; results outside
Meta.

## Limitations, conflicts and external validity

Authors (§8, pages 11 to 12): "It is unclear if our results could be generalized
to other industrial settings beyond Meta." They name "unmeasured
confounding variables" as a possible threat (page 11), such as code quality or
team dynamics (page 12). They studied only comments that a code change can
address, not questions, knowledge transfer or general discussion, so the approach
"may not fully capture the complexity of the process" (page 12).

Repository additions: the missing trial details listed under *Research question,
design and population*; the internal inconsistencies above; short trials of about
four to five weeks, the second running into late December; a model of 2024 in the
trials; a review page and validation pipeline particular to one firm; and
several outcomes tested without a stated correction for multiple comparisons.
Funding and conflicts: see *Source strength*.

## Screening record H49 compared with the original (repository review)

The record was written from the layout text of the same PDF (matching SHA-256
prefix). Differences and omissions:

1. *Relationship.* The field reads in full: "Bears on part 3 remedies 3 and 4 and
   on the card's prediction that a receiver verifies an AI artifact rather than
   being relieved of reading: in a randomised trial, showing AI-generated patches
   to reviewers raised reviewers' active review time; collapsing them in the
   reviewer's view (authors saw them; reviewers could still expand them) removed
   the regression. It also bears on remedy 5 in reverse: with the AI output
   collapsed in the reviewer's view and shown to the author, no significant
   change in reviewer time was detected." "Removed the regression" repeats the
   authors' claim; the paper does not test one trial against the other, and
   Experiment 2 is a non-significant result without an interval.
2. *Direction.* The record expects "Supports the part 3 prediction that a
   receiver verifies an added AI artifact". That prediction concerns
   representations that replace reading, such as summaries. This brief marks
   remedy 3 `Not applicable` and remedies 4 and 5 `Cannot distinguish`.
3. *"Shown only to authors".* The hypothesis comparison describes Experiment 2 so,
   while the relationship field says correctly that reviewers could expand the
   patches.
4. *Omitted: suggestions and time.* The statement that review times were longer
   when more suggestions were displayed (pages 9 to 10), which bears on
   prediction 1.
5. *Omitted: time to close.* The record gives the WallClock values but not that
   neither trial detected the gain the tool is meant to bring.
6. *Omitted inconsistencies.* It notes the 6.7% and 5.5% conflict. It does not
   note the two end dates of Experiment 2 (it gives 18 December only), 18.90%
   against 19.90%, the conclusion's claim about time to close, or 6.6 against
   9.22 points.
7. *Omitted results.* The ShownToApplied rates, the acceptance rates of the two
   rollouts, the untested "no regression" statements for them, and the offline
   comparison.
8. *Conflicts and data.* "Vendor evaluating its own tool" goes further than the
   paper, which names no product sold. "Data not released" is stated only for the
   benchmark; for the trial data nothing is stated.
9. *Affiliation.* "All with Meta" omits that one author is also listed with
   Concordia University.
10. *Active time.* The record reads page time as "active checking time". The paper
    defines it both as time on the review page (Table 2) and as time "actively looking
    at the review" (§4.2.2), and does not say how idle time is left out.

The title, authors, version, date, Table 4 values, ActionableToApplied rates,
Experiment 1 dates, the engineers' feedback quote and the missing sample sizes,
unit and intervals agree with the original.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (premise, mechanism and remedy), each `Cannot distinguish`
  when added, and a sentence in the card's matrix update. State on 2026-12-28,
  after every row was labelled again and the remedy part was divided (#236):
  premise: `Not informative` (`no-exposure`) / `Weak`; mechanism:
  `Not informative` (`no-exposure`) / `Weak`; remedy, AI tools for the receiving
  role: `Weakens` / `Weak`; occurrence part (pull requests per available
  reviewer; one firm): `Not informative` (`no-measure`) / `Weak`. The matrices
  hold the current labels; the judgments on this card elsewhere in this brief
  are those made at intake and are not changed here. The register is a
  non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 3 intake PR (#225) by the calling session. No
  report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` mention the candidate; they
  are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-42, arXiv 2507.13499 v1 (17 July 2025), PDF
  SHA-256 prefix `bdab0a6561429b61`, read 2026-12-24.
- Search on 2026-12-24 (this session, read-only, at `8b861aa`) for "2507.13499",
  "Maddila", "MetaMate" and "AI-Assisted Fixes" across the working tree: see the
  hits named above; no registered duplicate in `evidence/SOURCES.md`. The calling
  session repeats the search on the final tree and records the trace.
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
