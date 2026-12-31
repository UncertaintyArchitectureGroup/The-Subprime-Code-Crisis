### HUM-3 — Comprehension asymmetry at nodes and handoffs

**Origin and status.** Proposed by the maintainer on 2026-12-12 and owned by
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177).
It names a candidate for the capability that H0-B and REV-1 leave unidentified:
the rate at which a person can take in and verify output that someone else, or
an AI tool, produced. It is a decomposition of a publicly discussed idea, not a
first observation: that coding gains leave the constraint elsewhere in
delivery is public since at least 2023, and the review-specific form ("AI that
codes faster than humans can review") is located from 2025
([R0](../../governance/reviews/issue-145-2026-11-28-discovery-report.md));
P-2026-12 states the review case directly. The card has a premise, a mechanism and
remedy parts that can receive different answers; until 2026-12-28 it had one remedy
part, and since then it has six (see *Part 3*, below). **Starting verdicts, 2026-12-12: Open** for each
part. The parts were assessed on 2026-12-17 from sources registered by then
(see *Assessment after #177*, below): the premise was given **Provisional support**
at `Very low` certainty, for the code-to-review handoff in one firm; the
mechanism and the remedy remained **Open**. On 2026-12-26, after a check by a
model outside the Claude family, the premise was lowered to **Open** (see
*Outside check and change of the premise verdict*, below), so all three parts
are now **Open**. On 2026-12-25 the matrices gained
29 rows from the sources found by the #177 search and from four earlier
sources (see *Matrix update*, below); every new row is `Cannot distinguish`,
and no verdict changed. Later on 2026-12-25 two more `Cannot distinguish` rows
were added for P-2026-40 after its final verification (see *Rows for
P-2026-40*, below). Later on 2026-12-26 the three matrices were re-labelled
under the method of #236 (see *Re-labelling*, below): `Cannot distinguish` is
replaced by `Consistent` or `Not informative`, nine rows became `Weakens`, all
of them `Weak` (one in the premise and eight in the remedy, five of the eight
on one labeller's reading), and all three parts stayed **Open**. An occurrence
part was added the same day for pull requests per available reviewer in one
firm (see *Occurrence part*, below). It claims no cause, it is **Open** as
well, and it changes no verdict of the causal parts. On 2026-12-28 every row of
every matrix was labelled again under the current rules, and the remedy part
was divided (see *Labelled again under the current rules*, below). Eleven rows
are now `Weakens`, all of them `Weak`: two in the premise, seven in the remedy
part on AI tools and two in the remedy part on prose. No row is `Supports`. All
causal parts, the six remedy parts included, and the occurrence part are
**Open**. On 2026-12-30 four of the five matrices, all but the occurrence matrix,
were labelled again under two new rules on the exposure (see *Labelled again under
the rules on the exposure*, below). Two rows that were `Consistent`, one in the
premise and one in the mechanism, are now `Not informative`. The eleven `Weakens`
rows stand, and no verdict changed.

**Part 1 — premise (volume per receiver).** *Prediction:* at a node or handoff
where AI assistance is used upstream, the volume of new content that one
accountable person must take in per unit of time rises. Measure it as new
content per receiving person and period (for example changed lines, requirement
items or test cases to check), independently of any queue or delay. Compare
the same handoff before and after the measured AI use, or with a comparable
handoff without it, over a period the owning task sets before testing. *What
would weaken it:* stable or lower volume per receiver under measured AI use,
for example because changes get smaller or fewer are admitted. *Other
explanations:* changed task mix, scope or counting, not AI-assisted production,
explains the higher volume (ALT-3); who adopts AI, or a concurrent change in
staffing or review policy, explains the association (ALT-5).

**Part 2 — mechanism and consequences (comprehension is the binding limit).**
*Prediction:* where part 1 holds and, before the volume rose, no substitute
had been shown to supply the checking function (judged from the workflow, not
from the later outcome), the receiver's comprehension rate limits the node, and
the team shows at least one of four observable responses: it waits longer, it
checks less deeply per unit of content, it hands checking to automation, or the
receiver spends more active checking time taken from other work or hours
(displaced work; the link to HUM-2). A hand-off to automation counts as a
response here; whether that automation supplies the checking function is
tested under part 3 and ALT-1, not assumed. A fifth outcome is not expected:
higher volume absorbed without longer waiting, without a lower human-covered
share and without lower active checking time per unit of content, with the
added checking time found within the checking time available to the receiver
beforehand rather than taken from other work or hours. That outcome fits ALT-1
(spare capacity) and weakens this part in that setting. Shallower checking is then predicted to lower later independent
understanding (the link to HUM-1) and detection (the links to REV-1 and TST-1).
Follow later understanding and detection over a follow-up period set before
testing. Define exposure as volume per receiver against the checking time
available to that receiver, recorded from duties and schedules before the
outcomes are measured. Active checking time per unit of content is an outcome
(the "checks less deeply" response), not part of the exposure. Do not infer
overload from a queue, or from shallower checking, and then use it as
confirmation.

*Predictions that separate this card from REV-1, and where stated from ALT-1
and HUM-1,* written before any matrix row is assessed:

1. The part 2 responses scale with the volume of new content per receiver,
   not with the number of changes: at an equal count of changes, more content
   gives more waiting or shallower checking. A per-change service model, in
   which each change costs about the same to check, predicts that the count
   matters at equal content. REV-1 does not state whether its service
   requirements follow count or content, so this prediction separates the two
   cards only once REV-1's owning task specifies that before testing.
2. Active checking time per unit of content falls as the size of a change
   rises, more steeply under higher volume per receiver than in the same
   teams' baseline before the measured AI use, and changes checked at the
   lower rate show lower later detection or understanding. The same slope in
   the baseline without that later loss fits ALT-1 (full reading was never the
   baseline) and does not separate this card from it.
3. The effect appears without a handoff, when a person checks their own
   AI-assisted work. This separates the card from REV-1, not from HUM-1: to
   separate it from HUM-1, the loss of understanding should rise with the
   volume of generated content accepted per unit of time, at equal delegation
   of practice.
4. The effect is stronger where machine checking (compiler, types, tests) is
   thinner. Requirements and design handoffs should show it more than code
   that arrives with passing tests. An equal effect regardless of machine
   checking weakens the mechanism.

*Other explanations and what would weaken it:* full reading was never the
actual baseline and existing practice, spare capacity or a working substitute
absorbs the volume (ALT-1); teams adapt within a defined period (ALT-2);
selection of adopters or concurrent changes explains the association between
volume and the observed response (ALT-5). Preserved later understanding and
detection under higher measured volume per receiver, at unchanged waiting and
unchanged active checking time per receiver, weakens this part in that
setting. If active checking time rose beyond the checking time available
beforehand, taken from other work or hours, the volume was absorbed by
displaced work, which is a cost and does not weaken it; a rise within the
available checking time is spare capacity (ALT-1) and does.

**Part 3 — remedies (verifiable compression), six parts.** A remedy is a
specified way of reducing what the receiver must read. *Prediction for each
part but one:* intake time improves without lower later understanding or
detection, compared with the unchanged AI-assisted workflow and counting every
displaced cost. Each remedy needs its own comparison (ALT-6b), so each is a
part with its own verdict. Until 2026-12-28 the card had one part for five
remedies. The maintainer approved the division on 2026-12-27; its text is the
dated entry of 2026-12-28 in the
[record](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md),
which gives the fields of the parts and says what the entry adds after the
results were known.

| Part | What it changes | Known risk to test | Registered rows |
| --- | --- | --- | --- |
| `remedy: AI tools for the receiving role` | The receiver's rate | Automation replaces human coverage without a check on ownership | 10 |
| `remedy: AI-written prose that cannot be checked against the artifact, no benefit predicted` | What the receiver reads | The receiver verifies the prose, not the artifact | 3 |
| `remedy: AI-written representation that can be checked against the artifact` | What the receiver reads | The receiver verifies the representation, not the artifact | None |
| `remedy: smaller batches` | Volume per handoff | More handoffs and coordination | None |
| `remedy: automated tests or checks before handoff` | Replaces reading with executable evidence | Tests generated with the code can share its assumptions (TST-1) | None |
| `remedy: verification returned to the author` | Who checks | The work is displaced, not removed; the same asymmetry moves inside one role | None |

*The part on prose is the one that predicts no benefit:* verification moves
onto the prose. A demonstrated benefit from the prose counts against it. So
does the move of verification where a source measures it and finds it reversed,
or finds it absent with a precision that excludes a meaningful move. A cost or
no gain from prose, without a measure of the move, gives this part no
direction, because it predicts no gain; the card reports such a result as one
against the remedy as a practice. *What would weaken each of the other parts:*
no durable gain sufficient to justify total effort, or a loss in understanding
or detection.

*Which representation can be checked against the artifact* is settled by the
test in 3.4 of the entry, from what the brief records of what the receiver was
given. In short: an operation other than the receiver reading the artifact
decides whether what the representation states holds for the artifact, either
running it or comparing a stated behaviour change, whose expected observable
result is given, with what the artifact does; and the operation was run before
the handoff or was available to the receiver. Prose that describes or explains
the artifact without such a statement does not pass, also where it stands
beside the code. The test is a convention and is not derived from evidence. It
is narrower than the examples that this card gave before the division ("tests,
invariants, a stated behaviour change").

The four parts without a registered row are `Open` and have no matrix. The
briefs of P-2026-42, P-2026-31 and P-2026-41 also give an indirect judgment
for a second remedy (verification returned to the author, smaller batches, and
an AI-written summary or explanation); by the entry no row is added for them.

**Functions and outcomes.** Quality and ownership gates at every handoff
(see [Review has two gates](../../governance/hypothesis-evaluation.md#review-has-two-gates)),
knowledge transfer and the receiver's capacity. Actual baseline checking depth
is unmeasured. Observe volume per receiver, active checking time, elapsed
waiting, share of content covered by human and by automated checks, a delayed
held-out explanation or diagnosis task, and escaped defects. Elapsed time is
not active effort, and an approval is not an ownership result.

**Handoffs to assess.** One line per handoff; each owning cluster fills its
lines. `U` means unmeasured in registered sources.

| Handoff (receiver) | Volume measure | Intake measure | Machine checking available | Registered observations | Owner |
| --- | --- | --- | --- | --- | --- |
| Self-check of AI-assisted work (author) | Generated content accepted per session | Delayed unassisted explanation or quiz | Varies | P-2026-05: lower immediate unassisted quiz performance with AI assistance than without; P-2026-15: lower cued recall about the tasks and one's own solutions with AI assistance than without, immediately and at 48 hours (learning tasks); P-2026-14: lower comprehension of one's own code with an editing agent than with a restricted chatbot, with no detected difference on questions about changing the code; P-2026-38: fewer correct answers about one's own program with AI over all participants, with none detected for professionals and researchers alone; P-2023-03, P-2026-10 and P-2026-11: no clear difference on a later or post-test measure, or an imprecise one. HUM-1 predicts the losses without a volume mechanism, so they cannot separate the two cards | C1 [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146), HUM-1 |
| Intent and requirements (product owner, analyst) | Requirement items or pages per reviewer | Self-recorded inspection time for a fixed document (P-2026-17, students); not measured against volume per receiver | Little | For volume per receiver, none identified. One registered experiment tests an AI tool for the receiver at this handoff: P-2026-17 (with ChatGPT, lower detection of seeded requirements smells with overlapping intervals and no credible time difference; the volume was fixed by the task), a `Weakens` row of the remedy part on AI tools (on one labeller's reading on 2026-12-26 and on both labellers' reading since 2026-12-28). The other C2 sources taken in under #147 have not been screened systematically for a measure of volume per receiver; two of them (P-2026-24 and P-2026-25) were considered for the premise on 2026-12-17 and have none | C2 [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147) |
| Design (architect, lead) | Design decisions or documents per reviewer | U | Little | None registered | C2 #147 |
| Code to review (reviewer) | Changed lines and PRs per reviewer | Active review time per line; elapsed time is a proxy only | Compiler, types, tests | P-2026-12: PRs per reviewer about 2× (3.1× PR volume against a 1.5× reviewer pool; a descriptive organisation-level series of total PR volume, not volume attributed to AI, and a count of changes, not content) and median PR size 35 → 61 lines; P-2025-11: average PR size +154% with adoption (vendor telemetry); P-2026-04: longer elapsed merge time relative to not-yet-adopters, with upward pre-adoption drift (waiting, not volume); P-2026-16: self-reported higher contribution volume and longer review time, with solo maintainers reporting reduced review time approaching or exceeding an increase. Other results show no rise in size, on measures that are not content per receiver: P-2026-31, smaller human pull requests (additions −14.1%) after maintainers adopt an AI reviewer, which is not upstream AI use; P-2026-32, no difference detected in the median size of developers' own pull requests within developers after agent adoption (adjusted p 0.805); P-2026-35, a flat monthly median size of agent pull requests (ρ = +0.02), with no comparison | C1 #146 |
| Review to test (tester) | Changes and test cases to assess per tester | U | Test suite | None registered | C1 #146 |
| Integration, deployment, operation (operator) | Changes per release; alerts and diagnoses per operator | U | Pipelines, monitoring | None registered | C3 [#148](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/148) |
| User outcomes and economics (owner) | Shipped changes to evaluate per decision | U | Product telemetry | None registered | C4 [#149](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/149) |

**Assessment after #177 (AC-3 and AC-5), 2026-12-17.** The verdicts are derived
from the three matrices below under the #181 rules. Only sources that were
`Verified` on this date are used; each linked brief owns the figures. The
[pre-registration record](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md)
is retrospective, the strengths come from the
[blind double rating](../../governance/reviews/issue-177-2026-12-17-hum3-strength-rating.md),
and the
[implementation record](../../governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md)
says how rows were chosen. No search for new sources was made for these
matrices; the bounded search is a later step of #177.

*Premise.* One source reports two quantities near volume per receiver at one
handoff: a count of pull requests per available reviewer, and the size of pull
requests in general. In He et al.'s one-firm panel (P-2026-12), pull-request volume grew
3.1 times while the reviewer pool grew 1.5 times, which the authors give as a
load per reviewer of about 2.0 times, and median pull-request size rose from 35
to 61 lines; the baseline developer-level model has average pull-request size higher with adoption (+0.317 log points, p < 0.001), but with calendar-month fixed effects no difference is detected at the 5% level in lines per pull request (+0.11, p < 0.10) or in lines per developer (+0.06). This is consistent with more new content per reviewer where AI
use rose, but it does not show it (see *Outside check and change of the premise verdict*, below). The observation is narrow: the per-reviewer ratio is a descriptive
firm-level series of pull-request counts, not attributed to AI use; content
per reviewer is not computed as one measure; adoption was not randomised; it
is one AI-forward firm; and in June 2025 that firm set a goal of doubling
merged pull requests per engineer, a concurrent change (ALT-5) aimed at the
very count in this ratio (ALT-3), which the per-reviewer series does not
separate from AI use. These figures are the same in arXiv v3 and v4 of He et al.; the brief was rewritten from v4 (1 December 2026) on 2026-12-25. In v4 the authors add that part of the firm's growth in pull requests per developer arrived for all developers at once in early 2026, and that their data cannot say how much of it is due to AI. On 2026-12-17 three rows could not distinguish. Faros's vendor
telemetry (P-2025-11) reports average pull-request size up 154% and 98% more
merged pull requests per developer with adoption, which are measures per
author with no count of receivers. Chen and Stratton (P-2026-04) find more
pull requests per worker after agent adoption and no significant change in
lines added per pull request (agents: −221.8, standard error 239.0, at month
12; about −57% to +20% of the baseline mean, so imprecise), again without a
measure per receiver. In the Linux Foundation survey
(P-2026-16) 59% of maintainers report increased contribution volume, which is
a self-report. No registered source measures volume per receiver at any
handoff other than code to review, so "at every node" stays an extrapolation.

The He et al. row was entered as `Supports` on 2026-12-17 (it was `Cannot distinguish` from 2026-12-26; since the re-labelling, below, it is consistent with the premise but on a neighbour and also predicted by ALT-3 and ALT-5) because it is the one of these four sources
that gives a count on the receiving side (pull requests per reviewer); the
other three report output per author or a self-report. One further registered
source, Xu et al. (P-2025-03), has receiving-side counts from a
language-availability difference-in-differences: formal pull-request reviews
per core contributor rose 6.5% with an interval that includes zero (−0.9% to
+14.4%), and the number of repositories each core contributor reviewed rose
(β = .0530, p = .006). They count reviews, not content. It was not entered as
a row on 2026-12-17; it is a row since the matrix update of 2026-12-25 (below). The difference between He et al. and the other three is small: the brief recorded no definition of how the
reviewer pool was counted (since 2026-12-27 it records the paper's rule on which review events are automated and, from the authors' code, two computations of the pool, which differ, and no counts; see the occurrence part, below), so this row adds little to the per-author rows.

Strength was rated blind in three runs on 2026-12-17 (E6); the reports of the first were lost, so two runs are filed. In the rating of record, made after each of the 13 briefs rated had a source strength checklist (#208), both
raters gave the He et al. row `Weak` for this part: the series behind the 2.0
times is descriptive, with two major concerns (confounding and precision), and
fits the outcome only indirectly. An earlier run, made from briefs without
checklists, had `Moderate` and `Weak` for this row. The verdict is the same
with either value.

<!-- include: HUM-3/matrix-premise.md -->

*Mechanism and consequences.* No registered brief records a measure of comprehension rate
or active checking time against volume per receiver, so every row cannot
distinguish.

- Waiting and coverage at code review. He et al. report the share of pull
  requests with any human review falling from 89% to 68%, substantive human
  review from about 39% to about 21% and automated review rising from about
  19% to about 84%, with longer review lead time for AI-labelled pull requests
  and no increase in the developer-level revert rate. Chen and Stratton find
  longer elapsed merge time relative to not-yet-adopters, with an upward
  drift before adoption. Faros reports review time up 91%, and maintainers in
  the Linux Foundation survey report longer review (64% of large-project
  maintainers, 46% of small; the shares reporting reduced review time are
  chart-only, and for solo maintainers they approach or exceed the increase). These are three of the
  card's four responses observed as elapsed time and coverage shares. None is
  scaled to content per receiver, none measures active checking time, and none
  follows later understanding or detection. Reading the first as "hand
  checking to automation" and the second as "wait longer" was done after the
  results were known. He et al.'s short-horizon quality proxies that are not
  worse fit ALT-1 as well.
- Self-check. Two randomised studies and one pseudo-randomised classroom
  experiment find lower understanding after AI-assisted work, in short
  sessions with students, novices or online participants: lower immediate
  unassisted quiz performance on the newly used library (P-2026-05), lower comprehension of one's own
  code with an editing agent than with a restricted chatbot (P-2026-14), on three of four question types, with no detected
  difference on questions about changing the code (0.741 against 0.750) and no
  detected total difference in a later extension task (0.038, p = .712;
  everyone used the chatbot there), and
  lower cued recall immediately and at 48 hours (P-2026-15, the
  pseudo-randomised one; no difference in the loss between the two tests was
  detected, p = .391, which is not an equivalence test). None varies the volume of generated content accepted
  per unit of time. P-2026-14 reports about 1.5 times as many lines in the
  agent arm's final code, which is confounded with who wrote it, and an
  exploratory comprehension difference between users who auto-accepted edits
  and users who accepted file by file (0.615, n = 6; 0.777, n = 7). HUM-1
  predicts the same results without a volume mechanism.
- Three registered studies of learning with AI assistance found no clear
  difference on a later or post-test measure, or an imprecise one, and none varies volume. In
  Kazemitabaar et al. (P-2023-03) young novices' unaided tests were not
  significantly different with a code generator: the one-week point estimates
  favour it on all three tests (authoring 59.1% against 49.8%), the immediate
  ones are mixed (authoring 61.3% against 62.9%, multiple choice 49.3%
  against 42.0%), and errors per authoring task at one week were higher with
  it (1.58 against 0.99, p = .042). In Gardella et al. (P-2026-10; 22
  novice or intermediate participants, the same tasks retested, a human-pair comparator) the one-week
  retest change was worse with Copilot (marginally significant after
  adjustment, p = .054), mostly because the first-session score was higher
  with it, and the absolute retest difference was imprecise (adjusted
  p = .529). In Singh et al. (P-2026-11; one graduate course, hints written
  with deferred or on-demand AI) the post-test difference was not significant
  (p = .18; the on-demand AI group's mean was lowest, 4.75 against 5.70
  without AI), with 35 of 97 post-tests missing and 55 students analysed after matching. None of the three was a
  matrix row on 2026-12-17; they are rows since the matrix update of
  2026-12-25 (below).
- Against a simple reading: in METR's internal exercise (P-2025-02), five
  issues in one repository, scored by hand and compared with human completion
  time, scoring a
  pull request was faster than implementing it. The asymmetry claimed here is
  between generation time and comprehension time, which that exercise does not
  measure. REV-1 counts the same exercise as `Weakens`, because its claim
  concerns checking time against task time; this card's claim does not.

In the rating of record the two blind raters differed on one row of this part,
Balepur et al. (P-2026-14): `Moderate` and `Weak`. They agree that the design
is randomised, that the checklist has no major concern and that the fit is
indirect. They differ on whether a result reported with p-values and an
effect-size bound, without an interval or standard error, is "a design that
would be `Strong`" in the rubric's second derivation rule. The independent review of 2026-12-17 (fourth review, repeated as the fifth) resolved the difference at `Weak` (E6): the comprehension result is reported with p-values and an effect-size bound, without an interval or standard error, so it does not meet the reported-uncertainty condition of the first derivation rule, and the second clause of the second rule does not apply; with indirect fit the third rule gives `Weak`. The row is `Cannot distinguish`, so the verdict is the same with either value.

<!-- include: HUM-3/matrix-mechanism.md -->

*Remedy.* No registered source compares any of the five remedies with the
unchanged AI-assisted workflow on intake time together with later
understanding or detection. On 2026-12-17 six rows came near with a different outcome.

- AI-written explanation. In Kaufman et al. (P-2026-13) no overall accuracy benefit of generated comments was detected (not significant; no equivalence margin), and estimated mean responses were longer with
  a comment (94.3 s with no comment against 105.3–114.5 s with one; p = 0.022
  for the comment condition overall, with no pairwise tests or intervals
  printed) in one controlled online task. This is what the
  card predicts for verification of a representation that cannot be checked
  against the artifact; the falsifier also says that no gain weakens the
  remedy tested. The re-labelling of 2026-12-26 records the row as `Weakens`.
  It is one task with no later outcome.
- AI tools for the receiving role. Crupi et al. (P-2026-08) find that ChatGPT's
  review matched 10% of 447 human recommendations (23% with partial matches).
  Broccia et al. (P-2026-17) find novices with ChatGPT detecting seeded
  requirement smells about 8% less accurately in F1, with overlapping
  intervals, and no credible time difference. Cihan et al. (P-2024-03) report,
  for one firm's LLM review tool, 73.8% of automated comments resolved and
  average pull-request closure rising from 5 hours 52 minutes to 8 hours 20
  minutes, unadjusted, with projects moving in different directions. Du et
  al. (P-2026-07) report hybrid LLM filtering that removed 94–98% of false
  static-analysis alarms with recall of 0.75 to 0.88 in one firm (the
  authors' own technique; the other hybrid removed 84–96%), with recall below
  the firm's 90% threshold and time savings taken from interviews. In Crupi et
  al. about 43% of 269 sampled additional comments from the tool were
  meaningful, and the authors treat the tool as an addition to human review,
  not a replacement. He et al. observe automated review replacing
  human coverage, without a comparison. The first two point against this
  remedy on a neighbouring outcome, the next two are mixed, and none measures
  later understanding, detection or ownership; Broccia et al. measure
  inspection time and same-session detection. Neither Crupi et al. nor
  Broccia et al. compares the receiver with and without the tool against the
  unchanged AI-assisted workflow on intake time with later detection: the
  first measures the tool's agreement with human comments, with no receiver
  and no time, and the second is inspection of documents that the paper does not describe as produced with AI,
  with overlapping intervals. Crupi et al., Broccia et al., Cihan et al. and Du et al. do not review
  output known to be produced with AI assistance by a receiver using the
  tool, which is the remedy's own context; He et al. observe AI-labelled
  pull requests under automated and human review, without comparing
  receivers with and without a tool. The
  rows are therefore `Cannot distinguish`.
  The list of neighbouring outcomes in the retrospective record was written
  after these results were known. A `Weakens` entry at `Weak` would not
  change the verdict.
- Smaller batches, automated tests before handoff and verification returned to
  the author had no registered test in this framing on 2026-12-17.

In the rating of record both blind raters gave the Kaufman et al. row `Weak`,
because the paper reports the comment contrast and the response times without
intervals or standard errors and the fit is indirect. An earlier run, made
from briefs without checklists, had `Weak` and `Moderate` for this row. A
`Cannot distinguish` row does not enter the derivation.

<!-- include: HUM-3/matrix-remedy-tools.md -->

<!-- include: HUM-3/matrix-remedy-prose.md -->

**Matrix update after the search and intake (#177 AC-6), 2026-12-25.** The
three matrices gain 29 rows from 15 sources: the eleven sources of the #177
search that were `Verified` on this date (P-2026-31 to P-2026-39, P-2026-41
and P-2026-42) and four earlier sources that the assessment of 2026-12-17
named and left for this update (P-2025-03, P-2023-03, P-2026-10 and
P-2026-11). Every new row is `Cannot distinguish`, so no verdict, direction or
certainty changes. Each linked brief owns the figures. The strengths come from
a second
[blind double rating](../../governance/reviews/issue-177-2026-12-25-hum3-matrix-update-strength-rating.md),
in which the two raters agreed on all 29 rows; the
[implementation record](../../governance/reviews/issue-177-2026-12-25-hum3-matrix-update-implementation.md)
says how the rows were chosen. The criteria are those of the retrospective
record of 2026-12-17; the eleven new sources were found after it was written.

*Premise, nine rows.* None reports new content per receiving person against a
comparator under measured upstream AI use.

- Two have counts on the receiving side without content. Xu et al.
  (P-2025-03) is described above. In the study of maintainers who adopt an AI
  reviewer (P-2026-31), pull requests reviewed per maintainer rise (+0.099,
  standard error 0.036), but the exposure is a tool given to the receiver, not
  measured AI use upstream, and human pull requests became smaller (additions
  −14.1%), so the direction of content per maintainer is not established.
- Three report author-side or repository-level volume. Meta's telemetry
  (P-2026-33) has significant lines of code per human landed diff up 105.9%
  and diffs per developer per month up 51%, with no count of receivers. Fang
  et al. (P-2026-34) find pull-request openings per repository rising from 5.1
  to 6.3 and commits per repository-month falling from 19.2 to 7.7 (both
  means) after the first logged AI chat; there is no comparison group, the
  pull-request rise is not reliable in the time-series models, and the negative
  commit trend in those models is not significant in the main cohort (it is in
  the validation cohort). In the study of agent adoption on the AIDev dataset
  (P-2026-32) no difference is detected in the median size of developers' own
  pull requests within developers (adjusted p 0.805).
- Yu et al. (P-2026-35), on the same dataset, show agent reviews per month
  growing from about 0.4 to about 5.9 thousand (read off a figure) while the
  monthly median pull-request size is flat (ρ = +0.02); reviewers are not
  counted.
- Three are experiments that do not measure new content per receiver at a
  handoff.
  Martin-Lopez et al. (P-2026-38) measure a completeness score 42.99 points
  higher with AI in the same time limit (95% CI 36.26 to 49.72), which is
  output per author at a self-check and not content. Tufano et al.
  (P-2026-41) find longer written reviews when reviewers start from a ChatGPT
  review (11.862 sentences, standard error 2.836), which concerns the next
  handoff. In Maddila et al. (P-2026-42) AI-written patches shown to the
  reviewer are the treatment, and no count per reviewer is reported.

On this date the verdict stayed `Provisional support` at `Very low` certainty from the one
He et al. row (it is `Open` since 2026-12-26, below). P-2026-31 and P-2025-03 are not entered as `Supports`: each
has a count of reviews per receiver, neither has content, the P-2025-03
estimate for reviews has an interval that includes zero, and in P-2026-31 the
exposure is not upstream AI use.

*Mechanism, fourteen rows.* None scales a response to volume per receiver or
follows shallower checking to later understanding or detection.

- Six field studies report elapsed time or review proxies (P-2026-31,
  P-2026-32, P-2026-33, P-2026-34, P-2026-35 and P-2026-37). They point in
  different directions. Among repeat reviewers of agent pull requests, Yu et
  al. report median time from opening to review rising from 3.9 to 13.5 hours,
  approval from 30.1% to 36.8% with experience, and inline comments per review
  falling from 1.01 to 0.79 across experience deciles. In P-2026-32 the four
  review metrics change within reviewers, and against controls no difference
  is detected for any of them (adjusted p 0.090 to 0.877). In Collante et
  al. (P-2026-37) pull requests with disclosed GPT use in the conversation merged
  sooner than matched ones (medians about 9 against 23 hours), the opposite of
  "waits longer". Elapsed time is not active checking time, and ALT-1 and
  ALT-5 predict the same observations. Xu et al. (P-2025-03), not a row of this
  matrix, have core contributors making fewer commits (−19.3%, derived) while
  no change is detected in their formal reviews (point estimate +6.5%, interval includes zero): counts that
  neighbour the displaced-work response, without active time or content.
- Three experiments do not vary the amount of code under study (P-2026-36,
  P-2026-39 and P-2026-41), so they cannot show a response to volume. Khojah et al.
  (P-2026-36) find more fixation time per segment for code labelled as
  AI-generated (0.33 on the model's log scale, 95% interval 0.09 to 0.56) and no difference detected
  in saccade length. In a fourth experiment, Maddila et al.'s first trial
  (P-2026-42), AI-written patches added content to what the reviewer saw,
  with no measure of its amount, and reviewers' page time rose by 6.7%
  (Table 4; the paper's text says 5.5%), in the direction of "more active
  checking time"; whether it was taken from other work is not recorded.
- Four studies measure understanding after AI-assisted work without a volume
  measure (P-2026-38 and the three described above, P-2023-03, P-2026-10 and
  P-2026-11). In Martin-Lopez et al. correct answers about one's own program
  were lower with AI on average over all participants, with almost no
  difference for BSc students and none detected for professionals and
  researchers. HUM-1 predicts the same average loss without a volume
  mechanism.

Both raters gave `Moderate` to the P-2026-38 and P-2026-10 rows (a randomised
or counterbalanced design without a major concern, with a neighbouring
outcome). A `Cannot distinguish` row does not enter the derivation, so the
part stays `Open`.

*Remedy, six rows.* Four concern AI tools for the receiving role, one an
AI-written explanation and one a combination of automated checks and an AI
reviewer; none compares a remedy with the unchanged AI-assisted workflow on
intake time together with later understanding or detection.

- With an AI reviewer (P-2026-31), human pull requests it reviewed merge sooner
  (hazard ratio 1.042) and bot pull requests it reviewed later (0.785) than
  pull requests it did not review, and maintainers review more pull requests
  after adoption.
- Meta's RADAR (P-2026-33) reviews and lands diffs selected as low-risk; the
  diffs it reviewed have lower revert and production-incident rates than other
  diffs; eligibility selects lower-risk diffs by construction, so selection
  predicts the same result.
- In Collante et al. (P-2026-37) time to merge, time to first response and back-and-forth time are shorter with GPT in the conversation (no difference detected from last review to acceptance), without separating use by reviewers from use by contributors.
- Yan et al. (P-2026-39) find a higher quiz score and lower reported task load
  with explanations anchored to the code than with a chat explainer, with no
  comparison without an explainer and no later outcome.
- Tufano et al. (P-2026-41) detect no time saving and no gain on injected
  issues when reviewers start from a ChatGPT review; more issues are reported
  with it (means 11.8 against 7.7; the count includes the comments the tool
  supplied).
- Maddila et al. (P-2026-42) find reviewers' page time higher with patches
  shown in the first trial (6.7%, Table 4; the paper's text says 5.5%),
  and time in review higher (5.5%, p = .029), and detect no shorter time to
  close in either trial (3.0%, p = .095; 0.26%,
  p = .67). With the patches collapsed for reviewers (second trial) no
  difference was detected in page time (1.24%, p = .66) or time in review
  (0.42%, p = .86).

A non-significant difference is not evidence of no effect. No row is entered
as `Supports` or `Weakens`: none compares a remedy with the unchanged
AI-assisted workflow on intake time together with later understanding or
detection. Tufano et al. measure same-session detection of injected issues
and RADAR reports reverts and production incidents on selected diffs; none of
the six measures later understanding or total effort.

*Caps and limits.* The E3 cap applies to P-2026-33 and P-2026-42 (maintainer
decision of 2026-12-25); their rows are `Weak` by derivation as well.
P-2026-32 and P-2026-35 use the same public dataset and share one
independence family; the two Meta studies share another. P-2026-40 was not a row of that update: it
was not `Verified` when those rows were added; its two rows were added later the same day (next paragraph). Two readings of originals named on 2026-12-17 (P-2025-01
and P-2026-14, §5.3) are still to do.

**Rows for P-2026-40 (#177 AC-6), 2026-12-25.** After its final verification
on this date, Grandel et al. (P-2026-40) enters the mechanism and the remedy
matrices by the rule used for the other sources of the search: one row for
every part where the brief's direction is `Cannot distinguish`. Both rows are
`Cannot distinguish` and `Weak`; the strengths come from a
[blind double rating](../../governance/reviews/issue-177-2026-12-25-hum3-p-2026-40-rows-strength-rating.md)
in which the two raters agreed. No verdict, direction or certainty changes.
The matrices now have 13, 23 and 13 rows. The brief owns the figures.

- *Mechanism.* The amount of code per participant was fixed, so no response
  to volume can be seen. Between kinds of comments no difference in time was
  detected (p = 0.15 against human-written comments, p = 0.83 against plain
  ChatGPT comments), which is not evidence of equal time; no later
  understanding or detection is measured.
- *Remedy.* Immediate correct answers were higher with the comments of the
  authors' AI pipeline than with human-written ones (84.7% against 71.4%,
  p < 0.001). For time no difference was detected (p = 0.15), which is not
  evidence of equal time. The comparators are other comments: there is no arm without
  comments and no unchanged AI-assisted workflow, nothing later is measured,
  and the paper does not say that AI was used to produce the code.

**Outside check and change of the premise verdict, 2026-12-26.** A reviewer
outside the Claude family answered five claims about the premise verdict; the
answer names its model as GPT-6, and the maintainer ran it
([record](../../governance/reviews/issue-177-2026-12-26-hum3-model-diversity-form.md)).
It agreed that `Weak` is the right strength for the He et al. row and that
`Provisional support` followed from the rows as they stood. It disagreed on
three points: the premise paragraph's opening sentence claimed more than the
brief supports; the He et al. row should be `Cannot distinguish`; and one
explanation was not carried into the direction, namely that production rose
while part of the review went to automated review, which gives the same series
without requiring people to take in more. Under the comparison method the series does not favour the premise over the rivals the card names: the brief says ALT-3 and ALT-5 predict it too, and a shared compatible result alone does not establish relative support. The brief records the facts behind this: the
ratio is pull requests per available reviewer, its numerator includes pull
requests that got no human review, and the share of pull requests with any
human review fell from 89% to 68% while automated review rose from about 19%
to about 84%. The same brief also records that the median reviewer's commented
reviews stayed flat at about 3 a month while silent approvals rose (read off
Figure 7: about 10 to 12 a month in January to May 2025 and 16 in April 2026),
so the median reviewer's reviews rose, mostly as approvals without comment; no
measure in the source says how much content those approvals involved taking
in. On 2026-12-26 the maintainer decided to follow the check. The P-2026-12
row is now `Cannot distinguish`, its strength `Weak` is unchanged, and with
thirteen `Cannot distinguish` rows the derived verdict is `Open`. The figures
in the premise paragraph above stay as observations and no longer carry a
verdict. The brief's own table for this card reads `Supports`, indirect
and narrow, for the premise (dated 2026-12-25). It is kept as the judgment made
on that date; a dated note under that table, added in a later change of the same
day (#236), gives the row's current label, and the brief stays `Verified`. Whether an observed
rise can be graded separately from its cause is the question of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236).

**Re-labelling under #236, 2026-12-26.** The three matrices now use the
directions `Consistent` and `Not informative` in place of `Cannot distinguish`
([method](../../governance/hypothesis-evaluation.md#consistent-and-not-informative)),
with a `Reason` column and a coherence line of counts. Two labellers on
different models (`claude-sonnet-5-6` and `claude-opus-5-6`) each labelled all
49 rows from the briefs and the pre-registration record
([record](../../governance/reviews/issue-236-2026-12-26-hum3-relabelling.md)).
They gave the same direction to 11 of the 13 premise rows and to all 23
mechanism rows, and the independent review resolved the two premise rows. The
remedy rows were labelled twice. In the first round the task text that the
author gave the labellers defined the exposure as a remedy given to receivers
of AI-assisted output and compared with the unchanged AI-assisted workflow,
which adds the record's population and comparator to its exposure field; the
labellers agreed on all 13 rows and called 11 of them `Not informative`. The
independent review pointed to the difference, and that round is not used. In
the second round the labellers were given the record's own exposure field
("one specified remedy, each needing its own comparison") and gave the same
direction to 8 of the 13 rows. On the other five the contrary label stands, as
the method prescribes, until the independent reviewer or the maintainer
resolves each. Over the labellings used, the two agree on 42 of 49 rows. The
labellers were not blind to earlier labels: several of the briefs they read
state the earlier `Cannot distinguish` or `Supports` for this card. No
original was read again and no strength changed: each of the nine rows that
became `Weakens` was rated for strength by two raters, and all are `Weak`
([rating record](../../governance/reviews/issue-236-2026-12-26-hum3-relabelling-strength-rating.md)).
The lines of earlier dates in this card that say every row is
`Cannot distinguish` describe the matrices as they stood then.

- *Premise.* The premise is `Open`. Of 13 sources, 5 report results consistent
  with it, each on a neighbour of the outcome and each also predicted by ALT-3
  and ALT-5 (P-2026-12, P-2025-11, P-2026-04, P-2026-33, P-2026-35); 1 is
  against it, none is null and 7 are not informative. The row against it is
  P-2026-32 (`Weakens`, `Weak`, rated twice): after a repository's first
  agent-authored pull request, median review turnaround, a named neighbour,
  fell within reviewers from 20.43 to 16.75 hours, and against control
  repositories the difference (−1.54 hours) did not survive correction for
  multiple testing. The brief says it is not stated whether the reviews
  analysed include reviews of agent pull requests. Elapsed review time is on
  the record's list of neighbours, which was written after the results of the
  sources known on 2026-12-17; P-2026-32 was registered after that list. One
  labeller read this row as `Not informative` (`null-imprecise`); the contrary
  label prevailed, and the independent review kept it. Six rows are not
  informative because the source does not measure AI use upstream of the
  handoff (P-2026-16, P-2025-03, P-2026-31, P-2026-38, P-2026-41, P-2026-42).
  One is not informative because its results point in different directions: in
  P-2026-34 pull requests opened per repository rose while commits and merged
  pull requests fell. P-2026-35 reports a longer time to review, consistent
  with the premise but on a neighbour and also predicted by ALT-3 and ALT-5;
  its compared episodes differ in reviewer experience, not in whether AI was
  used. One labeller read P-2026-35 as `Not informative` (`mixed-results`),
  and the independent review resolved it as `Consistent`. A single `Weak` row
  against does not grade the part, so the assessment line is unchanged.
- *Mechanism.* The mechanism is `Open`. No source measures the pre-registered
  exposure, volume per receiver against the checking time available to that
  receiver, so all 23 rows are not informative; none is consistent, against or
  null. By both labellers' notes, 11 of the 23 report a named neighbour moving
  in the predicted direction and the other 12 were not read that way: among
  them, P-2025-02 and P-2026-37 report one moving against it and P-2023-03
  detects no difference; the rest report no detected difference, mixed
  directions or a comparison that does not test the direction. None of these
  counts either way, because the exposure test is applied alike to every row.
  The labellers gave different reason codes to four rows (P-2026-39,
  P-2026-40, P-2026-41, P-2026-42: `other-part` against `no-exposure` or
  `no-measure`); the matrix carries the second labeller's codes, as the
  independent review confirmed.
- *Remedy.* The remedy is `Open`. Of 13 sources, 1 reports a result consistent
  with it, on a neighbour and also predicted by ALT-6b (P-2026-33); 8 are
  against it, 1 is null and 3 are not informative. All eight rows against it
  are `Weak`, so none grades the part and the assessment line is unchanged.
  Three of the eight are `Weakens` for both labellers and five for one of
  them.
- *Remedy, the three rows both labellers read as against.* In P-2026-13
  generated comments on LLM-generated assertions brought no detected gain in
  accuracy and longer response times (94.3 s with no comment, 105.3 to 114.5 s
  with one). The reading is not settled: the record also predicts that with a
  prose representation verification moves onto it, which this result fits;
  both labellers named `Consistent` as an alternative. `Weakens` stands on the
  falsifier for the remedy tested, and the maintainer is asked. In P-2026-08
  ChatGPT's review matched 10% of the human recommendations on the same pull
  requests (23% with partial matches); the comparison was made afterwards, and
  no receiver was given the tool. About 43% of sampled additional comments
  were meaningful, which is not a named neighbour. In P-2026-42, with AI-written patches shown
  to reviewers, their time on the review page rose by 6.7% (Table 4; the
  paper's text says 5.5%) and time in review by 5.5%. With the patches
  collapsed for reviewers, no difference was detected.
- *Remedy, the five rows one labeller read as against.* The contrary label
  stands for each until it is resolved. In P-2024-03 average pull-request
  closure time rose from 5 hours 52 minutes to 8 hours 20 minutes after an LLM
  review tool was introduced; the other labeller read the row as
  `Not informative` (`mixed-results`), because closure time fell in one of the
  three projects and 73.8% of the tool's comments were resolved. In P-2026-17
  detection of seeded requirement smells was about 8% lower in F1 with
  ChatGPT, with overlapping intervals; the other labeller read this as no
  difference detected (`null-imprecise`). In P-2026-07 the authors' own hybrid LLM-filtering technique removed 94–98% of false alarms with recall of 0.75 to 0.88 (the other hybrid removed 84–96%, recall 0.65 to 0.86), below the firm's 90%
  threshold; the other labeller read the removal and the recall as results in
  different directions (`mixed-results`). P-2026-39 and P-2026-40 report more correct
  answers with AI-written explanations: 90.2% against 65.0% with explanations
  anchored to the code against a chat explainer, and 84.7% against 71.4% with
  the comments of the authors' AI pipeline against human-written ones. One
  labeller read both as against the record's prediction for a representation
  that cannot be checked against the artifact, for which the record predicts
  no benefit; the other read P-2026-39 as `Consistent` (`neighbour, ALT-6b`)
  and P-2026-40 as `Not informative`, because its code is not said to be
  produced with AI.
- *Remedy, the other rows.* The null row is P-2026-41 (`null-imprecise`): when
  reviewers started from a ChatGPT review, no difference was detected in
  injected issues found (odds ratio 1.00, 95% interval 0.50 to 1.98, derived
  in the brief) or in time, and the record registers no meaningful size. Three
  rows are not informative. In P-2026-12 automated review was adopted and not
  compared, and in P-2026-37 GPT use by contributors and by reviewers is
  pooled, so neither measures one specified remedy against a comparison
  (`no-exposure`). In P-2026-31 the results point in different directions
  (`mixed-results`): human pull requests that the AI reviewer reviewed merge
  sooner (hazard ratio 1.042) and bot pull requests later (0.785). P-2026-33
  reports a median review wall time 35% lower for diffs that RADAR handled
  than for human-reviewed diffs, consistent with the remedy but on a neighbour
  (elapsed time) and also predicted by ALT-6b, because review deferred until
  after landing and the cost of running the tool are not counted. The compared
  diffs also differ by construction: eligibility selects lower-risk diffs,
  which the brief sets under ALT-5; ALT-5 is not a rival the record lists for
  this part, so the `Reason` cell does not name it.
- *Remedy, what the count covers.* The eight rows are not against one claim.
  Six are read as reporting a result against the remedy tested, on a neighbouring measure (three of them, P-2024-03, P-2026-17 and P-2026-07, by one labeller only): an
  AI-written explanation in P-2026-13 and an AI tool for the receiving role in
  the other five. Two report a benefit that, on one labeller's reading, the
  record does not predict. The method requires a setting inside the
  hypothesis's population for `Consistent` and sets no such condition on a
  contrary result. Two of the eight rows are from settings where the brief
  says the material received was produced with AI (P-2026-13, where it is the
  assertion that participants judged, and P-2026-39);
  in P-2026-42 the patches shown were AI-written, and whether the reviewed
  changes were is not stated; for the other five the briefs do not say that it
  was. Whether the part should be split by remedy, and whether a result from
  outside the population should count in either direction, is put to the
  maintainer.

The briefs were not edited in the re-labelling itself. They were aligned in
the next change of #236, the same day, with the occurrence part below: where
it lists the repository's uses of the source, the brief of each of the 29
sources with a row in these matrices now gives the direction, reason and
strength of each of its HUM-3 rows on 2026-12-26 and says that the matrices
hold the current labels. The judgments on this card that a brief made at
intake are kept as written, with their dates. The briefs of the twelve
sources registered from the #177 search (P-2026-31 to P-2026-42) now say that
their rows were each `Cannot distinguish` when added; a row is now `Weakens`
for four of them (P-2026-32 in the premise; P-2026-39, P-2026-40 and P-2026-42
in the remedy) and `Consistent` for two (P-2026-33 and P-2026-35). The brief
of P-2026-12 keeps `Supports` for the premise in its table of 2026-12-25, with
a dated note under it. The briefs of the other five sources whose remedy rows
are now `Weakens` (P-2026-13, P-2024-03, P-2026-08, P-2026-17 and P-2026-07)
stated no direction for this card and now give the row's label. No finding,
quotation, number, locator, interpretation or state of a brief was changed,
and no original was read for it.

**Occurrence part for load per reviewer (#236), 2026-12-26.** Beside its three
causal parts the card now carries one occurrence part
([rules](../../governance/hypothesis-evaluation.md#occurrence-parts)). It
grades a description and claims no cause. The proposition is that, in one
mid-sized business-to-business software company (the firm of P-2026-12), pull
requests per available reviewer rose between January–April 2025 and April
2026, and that the share of pull requests carrying the company's
`created-by-ai` label rose there over the same period. The brief records the share at the end (about 90%) and over the whole window (30.2%); the climb from near zero is in the original (caption of Figure 2, p. 4), quoted in the pre-registration record. Since 2026-12-27 the brief quotes that caption too, and records that by the authors' code the plotted share counts any AI-attribution label, on the estimation sample, so that the paper's about 90% cannot be confirmed as the share of pull requests with the `created-by-ai` label, although the paper's text uses it so (see the paragraph on the authors' code, below). The
[pre-registration record](../../governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md)
is retrospective. It was written after the results of all thirteen sources were
known and after the three causal matrices had been re-labelled, and before any
row of this matrix was labelled or rated. The rows are the thirteen sources of
the premise matrix. Two labellers on different models (`claude-sonnet-5-6` and
`claude-opus-5-6`) each labelled all 13 rows from the briefs and that record
([labelling record](../../governance/reviews/issue-236-2026-12-26-hum3-occurrence-labelling.md)),
and two raters on the same two models rated the strength of all 13 under the
rule for occurrence rows
([rating record](../../governance/reviews/issue-236-2026-12-26-hum3-occurrence-strength-rating.md)).
The labellers gave the same direction to all 13 rows, and the raters gave
`Weak` to all 13. They were not blind to earlier judgments: the briefs state
directions for the causal parts, the record lists the figures, and the rule
text gives this very part as its example of a label, with the verdict
`Provisional support`. The verdict derived here is `Open`, as it is for the
three causal parts. No original was read for the labelling or the rating; the
pre-registration record takes two quotations on the label share from a text copy of the original of P-2026-12, and says so.

<!-- include: HUM-3/matrix-occurrence.md -->

This does not say that AI use caused the change. The part is `Open`, and the
card's causal parts (the premise, the mechanism and the six remedy parts) are
`Open` as well. Of 13 sources, 1 reports a result consistent with the
proposition, and that row is blocked by `denominator-undefined`,
`definition-change`, `sample-change` and `selective-reporting`; none is against
it, none is null and 12 are not informative. On 2026-12-26 both labellers named
the first of the four reasons, one named all four, and independent review 1
resolved the row as blocked by all four. On 2026-12-28, when every row was
labelled again, both labellers named all four, and no direction or reason in
this matrix changed.

- *How the indicator of AI use was measured.* The indicator is the share of
  pull requests with the company's `created-by-ai` label. The brief records
  these limits. The authors say that they "do not observe or control how the
  label is attached" and that it "may miss or misattribute AI assistance". By
  the authors' code the monthly series in Figure 2, about 90% at the end,
  counts any AI-attribution label, on the estimation sample; if the figure was
  drawn as the code draws it, it is an upper limit on the share with this
  label. For the label alone the paper gives only the share over the whole
  window (30.2%) and the words that it "is sparse before the mandate" "and
  marks most PRs by the end of our window (Figure 2)." No test of the rise is
  printed. The ratio, by contrast, is company-wide. Both labellers read the
  rise of the indicator as shown, on the paper's words about the label.

- *The one row with the measure.* P-2026-12 states: "PR volume grew 3.1× over
  the early-2025 baseline (Figure 4), while the pool of developers acting as
  reviewers grew only 1.5×, so the load per reviewer roughly doubled (2.0×)."
  This is consistent with the proposition and is blocked by
  `denominator-undefined`: the brief found no rule for counting reviewers
  beyond the words "developers acting as reviewers", and no pool size is
  printed, so a count made differently in the two periods would give the
  reported ratio. Both labellers named this reason. One also named
  `definition-change`, `sample-change` and `selective-reporting`, reading the
  record to say that a measurement rival blocks until the brief records
  evidence that removes it; the other read it to say that a rival blocks only
  when the brief gives a ground for it. Independent review 1 resolved the row as blocked by all four
  ([review](../../governance/reviews/issue-236-2026-12-26-hum3-occurrence-review-1.md)): the rule text says that a blocking reason is removed only by evidence the brief records, and the brief records none that removes any of the four. The comparison is
  April 2026 against January–April 2025, with no interval and no model. The
  numerator includes pull requests that got no human review and pull requests
  written without AI. Read off Figure 4 by the brief, most of the growth in
  volume comes after January 2026. Since 2026-12-27 the brief records more on each of the four reasons, from the authors' code, and it quotes the paper's rule on which review events are automated, which it had left out when the row was first labelled. The labelling of 2026-12-28 was made with these additions, and the row keeps its label and its four reasons: the code holds two computations of the pool, which differ, no number of reviewers is given for any month, and the ratio is given for one pair of periods only (see *Labelled again under the current rules* and the paragraph on the authors' code, below).
- *Other measures in the same firm.* The median reviewer's reviews with
  comments stayed flat at about 3 a month, while approvals without comment
  rose: read off Figure 7 by the brief, about 10 to 12 a month in January to
  May 2025, 8 in December 2025 and 16 in April 2026. Until 2026-12-28 the
  brief recorded no figure for reviews of every kind taken together. It records one
  now, from the inset of Figure 7 of the paper, which it had left out. By months since a
  developer's own first use of an AI tool, reviews of every kind stand at about +0.66
  nine months or more after it and reviews with comments at about +0.4, on a log(1 + x) scale
  against the month before, both read off the figure. The inset covers only developers
  who adopted AI and follows the reviewer's own use of it; a rise that all developers
  shared, beyond one step at the mandate, stays in it. It does not compare the two
  periods of this part. As the repository's own
  illustration, and not a finding of the source: if the coverage shares apply
  to the same pull requests and months as the volume series, pull requests with
  any human review per reviewer rose about 1.6 times, and pull requests with
  substantive review per reviewer about 1.1 times. Since 2026-12-27 the brief notes that the condition does not hold as stated: by the authors' code the coverage shares are computed on the estimation sample, and the volume and the reviewer pool on the whole company. Three figures are not
  neighbours of the measure and are listed for the reader: mean pull requests
  per active developer went from 21.2 to 44.3, the share of pull requests with
  any human review fell from 89% to 68%, and substantive review fell from about
  39% to about 21%.
- *Other settings, a named neighbour.* Three sources report one, and each is
  not informative here (`no-exposure`), because the record's indicator of AI
  use is not measured in its setting: a measure of AI tools in use by the
  authors of the changes, which rose over the period. In P-2026-31 pull
  requests reviewed per maintainer rose (0.099, standard error 0.036, on a
  log(1 + x) outcome) after the maintainer adopted an AI reviewer; the tool is
  the reviewer's, and contributors' AI use is not observed. In P-2025-03 the
  estimate for formal reviews per contributor-month, in the top quartile by
  commit activity, is +6.5% with an interval that includes zero (−0.9% to
  +14.4%); the comparison is by Copilot's language support, and individual use
  is not observed. In P-2026-16, a survey, 59% of maintainers report increased
  contribution volume and 4% decreased (n = 111); its one item on AI use in incoming
  work is an estimate that 25% of incoming pull requests are low-quality
  and/or AI-generated, which joins two things and gives no change over time.
- *Other settings, no count per reviewer.* Nine sources are not informative
  because they have no measure of the symptom or of a named neighbour
  (`no-measure`). In P-2025-11 developers on teams with high AI adoption merge
  98% more pull requests and touch 47% more pull requests per day, and average
  pull-request size is up 154%. P-2026-04 has pull requests opened per active
  worker-month up 1.73 (standard error 0.58) on 4.83, at month 12 after agent
  adoption; its earlier edition of 4 August 2026 also gave the share of
  workers reviewing at least one pull request a month, up 4.14 percentage
  points on 29.42% (a pooled coefficient, not a month-12 one), which the current edition does not report. P-2026-33 has
  diffs per developer up 51% year over year. P-2026-34 has pull-request
  openings per repository from 5.1 to 6.3 after the first logged AI chat, with
  reviewers described as "low and stable" and no number. P-2026-35 has agent reviews per month from about
  0.4 to about 5.9 thousand, with reviewers per month not given. P-2026-32 has
  89.2 reviews per reviewer over both periods together, by the brief's own
  division, if all analysed reviews are by those reviewers, which the paper does not state, with no split by period. P-2026-38, P-2026-41 and P-2026-42 are
  experiments with no count of changes per reviewer.
- *What does not rise.* No listed measure of the symptom or of a named neighbour moves the other way. Two listed measures give little or no change, the first of them not a neighbour by the record: the median reviewer's reviews with comments in P-2026-12, and
  reviews per top-quartile contributor in P-2025-03, where the interval
  includes zero.
- *What the part leaves open.* A rise in pull requests per available reviewer
  would not say why it rose. The causal premise names two rivals, and both stay
  open: changed task mix, scope or counting (ALT-3), and who adopts AI or a
  concurrent change in staffing or review policy (ALT-5). In June 2025 the firm
  set a goal of doubling merged pull requests per engineer, a concurrent change
  aimed at the very count in this ratio. A rise would also not say that reviewers
  took in more: the numerator includes pull requests that no human reviewed,
  and the share with any human review fell while automated review rose from
  about 19% to about 84%.
- *What would change it.* The row leaves `Consistent` only when the brief
  records evidence that removes each blocking reason: for
  `denominator-undefined`, the source's rule for counting available reviewers
  and its window; for `definition-change` and `sample-change`, the counting
  rules and the counts in both periods; for `selective-reporting`, the measure
  for the other baselines and months. The authors link their statistical code;
  it was read on 2026-12-27, and the brief records what it gives and does not give (see the paragraph on the authors' code, below). A
  second setting with the direct measure would add a row, and its setting would
  enter the label whatever its result. Pull requests per available reviewer
  stable or lower, in a setting where the indicator rose, would count against
  the proposition.
- *Strength.* All 13 rows are `Weak` under the rule for occurrence rows. For
  P-2026-12 the reason is that the source does not define the denominator of
  its ratio (as rated on 2026-12-26, before the code was read); both raters named `Moderate` as the alternative. That rule gives
  `Weak` to any row with neither the symptom nor a named neighbour, so a
  source can be rated differently here and in a causal matrix: P-2026-38 is
  `Moderate` in the premise and mechanism matrices and `Weak` here. No
  strength enters the verdict, because `Consistent` and `Not informative` rows
  count for nothing.
- *What this half of the pilot found.* The labelling record lists it. Two
  findings decide this part, and both go to the maintainer. The rules treat an
  undefined denominator in three places: one lets it block a row, one lowers the strength of any row that has it, and one sets where certainty starts for a `Supports` row that has it. And the rule text, which says that a blocking reason is removed only by evidence the brief records, does not spell out whether a measurement rival blocks when the brief gives no specific ground for it. Nothing in the rule text is changed here.

**The authors' code for P-2026-12 (#236, step 2), 2026-12-27.** The statistical code that the authors link was read in full at one commit. Nothing was run: the code comes without data, and its README calls it a simplified rendering of the analysis that takes the flags for automated accounts as given. The [brief](../../evidence/primary/2026-he-enterprise-2x-mandate.md#the-statistical-code-linked-by-the-authors) records what the code gives and does not give; the [report to the maintainer](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8119750270) came before the change. No label, reason, strength or verdict was changed. The row of P-2026-12 stays as labelled on 2026-12-26: consistent with the proposition, and blocked by `denominator-undefined`, `definition-change`, `sample-change` and `selective-reporting`. This part is `Open`, and the card's three causal parts (premise, mechanism and remedy) are `Open` as well. Whether what the brief now records removes any of the four reasons is not judged here: every row is labelled again in step 4 of #236, by two labellers on models that did not write the rows. The brief now records the following.

- *The rule for counting reviewers.* The code computes the reviewer pool and the load ratio twice. The two computations differ in the account field that is counted, in the events that are left out and in the month an event is counted in, and for the load ratio in how the baseline is averaged. In the first, a reviewer of a month is an account with at least one review or comment event on a pull request created in that month; events from automated accounts, templated events and the author's own events do not count. The code's README maps the section of the paper that prints the ratio to both. The paper says that it marks a review event as automated when its account is a flagged bot or its body is templated; the first computation leaves out both kinds and the second only the first kind, and the paper does not say that the pool was counted by that rule. Only a check file in the first commit of the code repository, which the authors removed in the second commit, sets the printed 3.1, 1.5 and 2.0 beside the names of the first computation; the file holds the paper's values, and on another row (pull requests per developer) its name does not fit the code and Figure 4, so it is not proof of which computation gave a printed value.
- *Rules in the two periods.* In each computation the same statements compute every month. The flags that say which accounts and events are automated are inputs to them; how they were made is described in the paper and is not in the code, so the code does not show that they treat the two periods alike.
- *Counts and units.* No number of reviewers is given for any month, in the paper or in the code. The pull requests counted are all those of the company that are not flagged automated. The brief of 2026-12-25 said that they were those of the estimation sample; that was wrong and is corrected. Neither computation is limited to developers, reviewers or repositories present in both periods.
- *Periods, baselines and other measures.* No dated plan was found in the paper or in the code repository. The paper gives the ratio for one pair of periods. The code computes the monthly numbers from January 2024 and records only the ratios, and the value of its second computation is printed nowhere.
- *The indicator of AI use.* The record's indicator is the share of pull requests with the `created-by-ai` label. By the code, the series in Figure 2 of the paper counts a pull request that has any AI-attribution label, on the estimation sample; the paper's text names only the one label. The paper's text gives about 90% at the end for pull requests with this label; by the published code that is the broader series. For the label alone, the paper prints the whole-window share (30.2%).

Three statements of the pre-registration record wait for the dated entries of step 4 and are not changed here: it repeats the brief's wrong sentence on the numerator, it repeats the brief's earlier sentence that no rule for counting reviewers was found in the paper beyond the words "developers acting as reviewers", and it says that the code was not opened. The labelling and rating records of 2026-12-26 took the numerator from the first of these sentences (one labeller among the grounds for `sample-change`, both raters for the question of a complete count); the brief says why the reasons and the strength of the row do not rest on it. They give the second as the ground for `denominator-undefined` (both labellers) and for rating the row `Weak` (both raters). One labeller, the resolution of the reason cell and the two reviews of that part also give the absence of a counting rule as a ground for `definition-change`. The corrected sentence still says that the paper gives no rule for the pool, and adds the paper's rule on which review events are automated; what that means for the reason and for the strength is not judged here and is for the labellers and raters of step 4. The monthly numbers of pull requests and of reviewers behind the ratio, counted by a stated rule, would bear on all four reasons; they are not public.

**Before the matrices are labelled again (#236, step 4), 2026-12-28.** The dated entries that the paragraph above waits for are made, and two briefs are completed. No label, reason, strength or verdict is changed: the premise, the mechanism and the remedy are `Open`, and so is the occurrence part.

- *The remedy part.* On 2026-12-27 the maintainer approved its division into six parts, by remedy, with AI-written summaries, explanations and comments divided by whether they can be checked against the artifact. The approved text is a dated entry in the [record of the causal parts](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md), with two more entries: on what "laboratory" means among its neighbours, and on the sizes, thresholds and levels that the rules let a record name (it names none). Part 3 of this card, its matrix and its lines in the summary of findings and in the gap map follow when the rows are labelled again.
- *The occurrence part.* Its [record](../../governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md) corrects the three statements named above. It now names a size of the change, one tenth, which the rules ask for before a row is labelled; being named late, it can count only against the proposition. The maintainer approved it on 2026-12-28, before any row is labelled again. It also lists the inset of Figure 7 among the measures of the same symptom.
- *P-2026-12.* The [brief](../../evidence/primary/2026-he-enterprise-2x-mandate.md#source-strength) gives a measurement mark for each named result. For the load per reviewer and the growth of the reviewer pool it is `Major concern`; a strict mark can only lower a strength, and the row is `Weak` already.
- *P-2026-13.* The [brief](../../evidence/primary/2026-kaufman-llm-assertion-judgment.md#what-the-participants-were-given) was completed from the original by a session that did not write the rows. It now says what each comment condition was. The paper does not report how accurate participants were with incorrect comments, or with exact or over-specified ones. It gives the accuracy with no comment (62.7%) and with under-specified comments (54.3%), with no test between the two.

**Labelled again under the current rules (#236, step 4), 2026-12-28.** The rules
for `Consistent`, `Not informative` and occurrence parts changed after the
re-labelling of 2026-12-26, so every row of every HUM-3 matrix was labelled
again, under the rules as they stand at `6a3cace`. Two labellers on two models
(`claude-sonnet-5-6` and `claude-opus-5-6`), neither of which wrote the rows,
worked from copies of the briefs and of the two pre-registration records from
which a script had removed the statements of earlier labels
([record](../../governance/reviews/issue-236-2026-12-28-hum3-labelling.md)).
They gave the same direction to 59 of 62 rows: 12 of 13 in the premise, 21 of 23
in the mechanism, 10 of 10 and 3 of 3 in the two remedy parts, and 13 of 13 in
the occurrence part. Where they differ, the rule's tie-break gives the label,
until the independent reviewer or the maintainer resolves it; the record names
each such row, the label each labeller gave and, where it was resolved, how. The
thirteen remedy rows, which stand in new matrices, and the three premise and
mechanism rows whose direction changed were rated for strength by two raters,
blind, and every rating is `Weak` ([rating
record](../../governance/reviews/issue-236-2026-12-28-hum3-strength-rating.md)).
No verdict changed, and no original was read. The labels in the dated paragraphs
above and below are those of their dates; the matrices hold the current ones. Two
of the labels given here changed on 2026-12-30 (next section).

- *Premise.* The premise is `Open`. Of 13 sources, 4 report results consistent
  with it, each on a neighbour of the outcome and each also predicted by ALT-3
  and ALT-5 (P-2026-12, P-2025-11, P-2026-33, P-2026-35); 2 are against it
  (P-2026-32 and P-2026-34, both `Weak`), none is null and 7 are not
  informative.
- *Premise, what changed.* P-2026-34 was mixed and is now against, for both
  labellers. After the first logged AI chat, commits per repository-month fell
  from 19.2 to 7.7 and merged pull requests from 4.1 to 3.9, while pull requests
  opened rose from 5.1 to 6.3. The time-series models of the source detect none
  of the three in its main cohort. By the rules a fall that any tested analysis
  detects counts, and a rise counts only if all of them detect it. Commits per
  repository stand here for output per author, because the median repository has
  one committing contributor. P-2026-04 was consistent and is now mixed
  (`mixed-results`), by the tie-break and by the independent reviewer's
  resolution. After firms adopted agents, the time from submission to merge rose
  by 1.99 days relative to firms that had not yet adopted them (the adopters'
  own mean did not rise: 2.49 to 2.36 days, untested), and pull requests opened
  per worker rose by 1.73 a month in the same comparison. After firms adopted
  assistants, that time fell, again relative to firms that had not yet adopted
  them, in four of the subgroups the source shows: by 30.0% in the least active
  tercile of workers, by 24.3% in the software area "other technical", and by
  22.5% and 25.4% in the middle terciles of firms by repositories and by
  branches. The plotted intervals of these four exclude zero; the estimate over
  all assistant adopters (−0.44 days, standard error 0.35) does not. The
  labeller who gave `Consistent` did not name these subgroups. P-2026-41 is
  still not informative, now because it has no measure of the outcome
  (`no-measure`), which comes first in the order of the codes.
- *Mechanism.* The mechanism is `Open`. Of 23 sources, 1 reports a result
  consistent with it (P-2026-12), which ALT-1, ALT-5 and REV-1 also predict;
  none is against it, none is null and 22 are not informative. In all 22 the
  exposure, volume per receiver against the checking time available to that
  receiver, is not measured (`no-exposure`).
- *Mechanism, what changed.* In P-2026-12 the share of pull requests with any
  human review fell from 89% to 68% and the share with automated review rose
  from about 19% to about 84%, while pull requests per available reviewer rose
  about 2.0 times. Both labellers took that load as a rough measure of the
  exposure. The source gives neither the content per reviewer nor the checking
  time, and both labellers say that on a strict reading, which asks for both
  terms of the exposure, this row is `no-exposure` too; then no row of the
  matrix would be consistent with the mechanism. The result does not separate
  the mechanism from its rivals: automated review replaced part of human review
  (ALT-1), the mandate, the tools and the review bots came together (ALT-5), and
  the load is a count of changes and not their content (REV-1). For P-2026-14
  and P-2026-38 one labeller gave `Consistent` (`neighbour, HUM-1`) and the
  other `Not informative` (`no-exposure`). The second label stands: for
  P-2026-38 the independent reviewer resolved it so, because no volume by
  condition is printed; for P-2026-14 the reviewer found that the rule text does
  not decide, so the tie-break stands. The question went to the maintainer, who
  approved on 2026-12-29 that a time limit on a whole task is not checking time
  ([record](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md), entry of 2026-12-29).
  P-2026-40 is still not informative, now with the code `no-exposure`.
- *Rows set aside because the exposure is not measured, whose result goes
  against the prediction.* In the mechanism: P-2025-02 (every issue was faster
  to score than to complete), P-2026-37 (pull requests with GPT in the
  conversation merged sooner and got a first response sooner) and P-2026-32
  (review turnaround fell within reviewers; against controls no fall is
  detected). In part, beside results in the predicted direction: P-2026-04
  (after firms adopted assistants, merge time fell in the four subgroups named
  under the premise, above), P-2026-16, P-2026-31, P-2026-33. Both labellers
  also read a subgroup of P-2023-03 as against (learners with more prior
  knowledge did better with the code generator). By one labeller's reading the
  same holds for P-2026-36 (more fixation time on code labelled as AI-written)
  and P-2026-40 (more correct answers with the AI pipeline's comments). In the
  premise, in part: P-2025-03 (fewer commits by the most active contributors)
  and P-2026-31 (smaller human pull requests). In the remedy parts, none: the
  one such row, P-2026-37, has a favourable result. No brief says that the
  exposure was looked for and found absent; in P-2026-36 and P-2026-41 the
  volume per reviewer was fixed by design.
- *Remedy: AI tools for the receiving role.* This part is `Open`. Of 10 sources,
  1 reports a result consistent with it, on a neighbour and also predicted by
  ALT-6b (P-2026-33); 7 are against it, all `Weak` (P-2026-12, P-2024-03,
  P-2026-08, P-2026-17, P-2026-07, P-2026-31, P-2026-42), 1 is null (P-2026-41)
  and 1 is not informative (P-2026-37). Both labellers gave these ten
  directions. Because the seven are `Weak`, they do not grade the part. Three of
  them (P-2024-03, P-2026-17, P-2026-07) stood on one labeller's reading until
  now.
- *Remedy: AI tools, what changed.* P-2026-31 was mixed and is now against. Bot
  pull requests that the AI reviewer reviewed merged later than those it did not
  (hazard ratio 0.785); human ones merged sooner (1.042), but contributors' use
  of AI is not observed, so by the rules that result would not be informative on
  its own and does not make the row mixed. P-2026-12 was set aside for its
  exposure and is now against, and both labellers call this the least certain
  row. As automated review spread, the 90th-percentile cycle time of pull
  requests with substantive human review stood at about 73 hours in 2026, above
  a level of about 63 before. No test is printed, the source does not separate
  the review tool from the other changes of that period, and the brief lists
  "anything about a remedy" among what the source does not establish.
- *Remedy: AI tools, what the seven rows do and do not say.* They report slower
  closure (P-2024-03, P-2026-12, P-2026-31), more time on the review page
  (P-2026-42), a lower F1 score in finding requirement smells, with overlapping
  intervals (P-2026-17), recall of the hybrid techniques below the level the
  firm asks for (P-2026-07) and little agreement with human reviewers
  (P-2026-08). None measures intake time together with later understanding or
  detection. The rules ask for a setting inside the hypothesis's population for
  a favourable result and not for a contrary one, and of the seven only
  P-2026-12 has output that the brief places as AI-assisted. In P-2026-33 the
  source does not separate the automated checks from the AI reviewer, and the
  diffs it handled were selected as low-risk. P-2026-37 pools use of GPT by
  reviewers and by contributors; for this row the labellers gave two codes
  (`no-exposure`, `outside-population`), and the first in the order stands; the
  independent reviewer found that the rule text does not decide between them.
  The maintainer approved on 2026-12-29 that use which the source does not
  separate from the use by another role does not measure the exposure, so
  `no-exposure` stands.
- *Remedy: AI-written prose that cannot be checked against the artifact.* This
  part is `Open`, and it predicts no benefit. Of 3 sources, none reports a
  result consistent with it; 2 are against it, both `Weak` (P-2026-39,
  P-2026-40), 1 is null (P-2026-13) and none is not informative in another way.
  No blocking reason is named, because no row is consistent.
  - The two rows against are benefits. In P-2026-39 explanations placed beside
    the code brought 90.2% correct answers against 65.0% with a chat explainer.
    Both conditions had AI-written prose, so this does not show a benefit over
    having none. In P-2026-40 comments of an AI pipeline brought 84.7% correct
    answers against 71.4% with the original human comments, and the code is not
    said to be AI-written. Its difference from plain ChatGPT comments (68.4%) is
    one between two AI-written representations and is not read as a benefit.
  - P-2026-13 counts against the remedy as a practice. No gain in accuracy was
    detected with comments against none (p > 0.1, no estimate printed), and
    estimated mean responses were longer with a comment (105.3 to 114.5 seconds
    against 94.3; p = 0.022 for the comment condition as a whole). Accuracy with
    under-specified comments was 54.3%, against 62.7% with none, without a test
    of that pair; it was lower than with exact comments (p = 0.037), again two
    AI-written representations. A cost gives this part no direction, because the
    part predicts no gain.
  - No registered source measures whether verification moves onto the prose, so
    today the part can be weakened and cannot be supported. Its coherence line
    is not the balance of the evidence on AI-written explanations.
- *The one row that left `Weakens`, P-2026-13.* On 2026-12-26 both labellers of
  both rounds gave it `Weakens`, and independent review 2 found that the rule
  text decided so; it wrote: "`Consistent` would need a measure of verification
  moving onto the summary, and the study records none." The row is now
  `Not informative` (`null-imprecise`) for both labellers. The study is the
  same: what changed is the division of the part, by which a cost or no gain
  from prose gives no direction. That is a move toward the hypothesis. The
  maintainer approved the division with this cost named.
- *What is `post hoc` in the two remedy parts.* The entry was written after the
  results of all thirteen sources were known and after two rounds of labelling.
  It adds the division, the words "or comment", the test of what can be checked
  against the artifact, "no benefit is predicted", the measure of the move and
  its half of the falsifier, the reading rules, and that authorship of the
  artifact is a matter of the population (3.7 of the entry). The two rounds were
  those of 2026-12-26: in the first, run with a narrowed exposure, the labellers
  agreed on 13 of 13 rows and it was not used; in the second they agreed on 8 of
  13. The first text of this card (2026-12-12, commit `85ff598`) said: "A
  compressed representation counts as a remedy here only if it can be checked
  against the artifact". The same day commit `bae63ea`, after a finding of the
  first independent review, replaced that sentence by the prediction that
  verification moves onto a summary that cannot be checked, and commit `2747daf`
  limited it to remedies that change what the receiver reads. All three texts
  were written when the result of P-2026-13 was known, so that row cannot test
  the prediction about prose.
- *Occurrence part.* Every direction and reason stands: this part is `Open`, and
  so are the causal parts. Of 13 sources, 1 reports a result consistent with the
  proposition, blocked by `denominator-undefined`, `definition-change`,
  `sample-change` and `selective-reporting`; none is against it, none is null
  and 12 are not informative. The labelling record says for each of the four
  what the brief now records and why that does not remove it. The size of the
  change named on 2026-12-28 (one tenth) changed no label.

**Labelled again under the rules on the exposure (#236), 2026-12-30.** On
2026-12-29 the maintainer approved two rules on the exposure, a duty to disclose
subgroups, and for each part of this card a list of the elements of its exposure
([record](../../governance/reviews/issue-177-2026-12-17-hum3-preregistration.md),
entry of 2026-12-29). All 49 rows of the premise, the mechanism and the two
remedy matrices were labelled again under them. The occurrence matrix was not:
the rules do not apply to it, and the maintainer agreed that none of its labels
can change. Two labellers on two models (`claude-sonnet-5-6` and
`claude-opus-5-6`), neither of which wrote the rows, worked from copies of the
briefs and of the record from which a script had removed the statements of
earlier labels
([record](../../governance/reviews/issue-236-2026-12-30-hum3-exposure-labelling.md)).
They gave the same direction to all 49 rows and the same reason to 48. Two rows
changed, and both labellers changed both: P-2026-35 in the premise and P-2026-12
in the mechanism were `Consistent` and are now `Not informative`
(`no-exposure`). Two raters, blind, gave each of the two `Weak` ([rating
record](../../governance/reviews/issue-236-2026-12-30-hum3-exposure-strength-rating.md)).
No verdict changed, no row is `Supports`, and no original was read for the
labels. The matrices hold these labels.

- *Premise.* The premise is `Open`. Of 13 sources, 3 report results consistent
  with it, each on a neighbour of the outcome and each also predicted by ALT-3
  and ALT-5 (P-2026-12, P-2025-11, P-2026-33); 2 are against it (P-2026-32 and
  P-2026-34, both `Weak`), none is null and 8 are not informative.
- *Premise, what changed.* In P-2026-35 the median time from opening to review
  rose from 3.9 to 13.5 hours between the early and the late reviews of the same
  reviewers. All of these reviews are of pull requests by AI agents, so by the
  source's own measure the two periods do not differ in AI use upstream, and a
  difference between them gives the premise no direction. What the source
  observed stands.
- *Premise, one reason on which the labellers differ.* For P-2026-41 one
  labeller gave `no-measure` and the other `no-exposure`. The first in the order
  of the codes stands, which is also the code of the row until now.
- *Mechanism.* The mechanism is `Open`. Of 23 sources, none reports a result that
  counts as consistent with it, none is against it, none is null and all 23 are
  not informative (`no-exposure`). The exposure has two elements, both needed:
  the volume per receiver, and the checking time available to that receiver. None
  of the 23 sources records the second, so these sources can neither support the
  mechanism nor weaken it. This does not say that the mechanism is absent.
- *Mechanism, what changed.* In P-2026-12 the share of pull requests with any
  human review fell from 89% to 68%, and the share with automated review rose
  from about 19% to about 84%, while pull requests per available reviewer rose
  about 2.0 times. On 2026-12-28 that load stood for the exposure. Under the
  list it is the first element only, as a count of pull requests and not as
  content, and the brief records no checking time available to a reviewer.
- *Mechanism, the missing element.* It is the same in every row whose source
  measures something of the exposure: the checking time available to the
  receiver. P-2026-12 and P-2026-31 measure the first element as a count of pull
  requests per reviewer or maintainer. In P-2026-14 the size of the file that a
  person wrote with the tool would be at most a rough measure of it. In
  P-2026-36 and P-2026-41 the design fixes the volume, alike in all conditions.
  The gap map names the missing observation.
- *Results set aside because the exposure is not measured, although they go
  against the prediction.* This list takes the place of that of 2026-12-28. In
  the mechanism: P-2025-02 (issues were faster to score than to complete),
  P-2026-37 (pull requests with GPT in the conversation merged sooner),
  P-2026-32 (review turnaround fell within reviewers; against controls no fall
  is detected), P-2026-36 (more fixation time on code labelled as AI-written)
  and P-2026-40 (more correct answers with the AI pipeline's comments). In part,
  beside other results: P-2026-12 (pull requests with the AI label were less
  often reverts themselves; it is not measured whether they were reverted
  later), P-2026-04 (after firms adopted assistants, merge time fell in four
  subgroups, below), P-2026-16, P-2026-31, P-2026-33 and P-2023-03 (learners
  with more prior knowledge did better with the code generator, an exploratory
  subgroup). By the sign alone, on contrasts that are not about volume, one
  labeller also names P-2026-39 and P-2026-41. In the premise, in part:
  P-2025-03 (fewer commits by the most active contributors) and P-2026-31
  (smaller human pull requests). In the remedy parts, none: the one such row,
  P-2026-37, has a favourable result. No brief says that the exposure was looked
  for and found absent.
- *Remedy: AI tools for the receiving role.* This part is `Open`, and no label
  changed. Of 10 sources, 1 reports a result consistent with it, on a neighbour
  and also predicted by ALT-6b (P-2026-33); 7 are against it, all `Weak`, 1 is
  null (P-2026-41) and 1 is not informative (P-2026-37). Both labellers call
  P-2026-12 a hard row: the rules do not say whether the exposure must be
  reported for the very subset that is compared. The source gives the share of
  automated review for all pull requests by month, and the cycle time, on which
  the row rests, for those with substantive human review.
- *Remedy: AI-written prose that cannot be checked against the artifact.* This
  part is `Open`, it predicts no benefit, and no label changed. Of 3 sources,
  none reports a result consistent with it, 2 are against it, both `Weak`
  (P-2026-39 and P-2026-40), 1 is null (P-2026-13) and none is not informative
  in another way.
- *Subgroups.* The rules ask how many subgroups were examined where a direction
  or a code rests on one.
  - P-2026-04 in the premise (`mixed-results`). Beside the longer merge time
    after firms adopted agents, one labeller rests the code on the four
    subgroups of assistant adopters in which merge time fell (−30.0% and −24.3%,
    App. Fig. A21; −22.5% and −25.4%, App. Fig. A27). The brief lists about 24
    groups for this comparison, by activity, software area, take-up, firm size,
    industry, product or input, repositories and branches, and further ones by
    seniority. It records no correction for their number, and says that tests of
    equality between the groups are mentioned in the paper and not reported. The
    other labeller rests the code on the agent adopters' own mean merge time,
    which did not rise (2.49 to 2.36 days, untested).
  - P-2026-12 in the part on AI tools (`Weakens`). The row rests on pull requests
    with substantive human review, one of two series that the brief records for
    this measure; the other is all merged pull requests. No test is reported, and
    the brief records no correction.
  - P-2026-31 in the part on AI tools (`Weakens`). The row rests on bot pull
    requests, one of two author types. The brief does not record a correction.

**Method fields, #177, 2026-12-17.**

*Premise.*

- Context: a handoff where one accountable person receives output produced
  upstream with AI assistance. Not expected where changes get smaller or fewer
  changes are admitted.
- Mechanism: AI assistance raises the amount produced per author, and the
  number of receivers grows more slowly.
- Outcome: new content per receiving person and period.
- Test type: none available since 2026-12-26 (straw in the wind on 2026-12-17). One firm's series has pull requests per
  available reviewer and pull-request size both rising; content per reviewer is not
  measured as such, the count includes pull requests that no human reviewed, and the series is not attributed to AI use. Since
  2026-12-26 no row is `Supports`. The premise is `Open`; of 13 sources, 3 report results consistent with it, each on a neighbour and also predicted by ALT-3 and ALT-5; 2 are against it, none is null and 8 are not informative (labels of 2026-12-30).
- System links: Code to Review, the one handoff with registered observations
  (inferred for every other handoff).

*Mechanism and consequences.*

- Context: handoffs and self-checks where the premise holds and no substitute
  was shown to supply the checking function beforehand.
- Mechanism: the receiver's comprehension rate limits the node; the team waits,
  checks less deeply, hands checking to automation or displaces other work.
- Outcome: the four responses scaled to volume per receiver, then later
  understanding and detection.
- Test type: none available. Waiting, coverage and understanding are observed
  separately; none is measured against content per receiver and checking time.
  The mechanism is `Open`; of 23 sources, none reports a result that counts as
  consistent with it, none is against it, none is null and all 23 are not
  informative, because none records the checking time available to the receiver
  (labels of 2026-12-30).
- System links: shallower checking would lower later understanding (HUM-1) and
  detection (REV-1, TST-1), and displaced work links to HUM-2 (inferred).

*Remedies (six parts since 2026-12-28).*

- Context: receivers of AI-assisted output who are given one specified way of
  reducing what they must read; each part names its own.
- Mechanism: the remedy lowers what the receiver must read, or raises the
  receiver's rate, without moving the verification elsewhere. For prose that
  cannot be checked against the artifact the card expects the reverse: the
  verification moves onto the prose.
- Outcome: intake time with later understanding or detection, and total effort;
  for the part on prose also where verification goes.
- Test type: none available for any of the six parts, and each is `Open`. AI
  tools: of 10 sources, 1 reports a result consistent with this part, on a
  neighbour and also predicted by ALT-6b; 7 are against it, 1 is null and 1 is
  not informative. Prose that cannot be checked: of 3 sources, none is
  consistent with this part, 2 are against it, 1 is null and none is not
  informative in another way (labels of 2026-12-30). The other four have no
  registered row.
- System links: each remedy displaces work to another role or node (ALT-6b)
  (inferred).

*Occurrence part (2026-12-26).*

- Context: one mid-sized business-to-business software company, April 2026
  against January–April 2025. The label names every setting in which a
  registered source reports the measure, whatever the result.
- Mechanism: none is claimed. The part says what was observed, and its
  proposition names an indicator of AI use that rose over the same period.
- Outcome: pull requests per available reviewer, as the source defines both.
- Test type: not applicable to an occurrence part; its summary row carries
  `—`. The part is `Open`, and so are the causal parts. Of 13 sources, 1
  reports a result consistent with the proposition, blocked by
  `denominator-undefined`, `definition-change`, `sample-change` and
  `selective-reporting`; none is against it, none is null and 12 are not
  informative.
- System links: none. An occurrence part does not support a link of the system
  model.

**Next.** [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
has completed the bounded Flow E search, the Flow A intake of the accepted
sources, the matrix update of 2026-12-25, the per-node lines in the
cluster issues (#147, #148, #149) and the #143 update (all by 2026-12-25).
P-2026-12, on which the premise's only `Supports` row rested until 2026-12-26, was re-read from arXiv v4 and verified again on 2026-12-25.
On 2026-12-26 the repository's Codex review, a model outside the Claude family, was asked about the premise verdict and its matrix and answered that it found no "major issues"; it gave no reasons ([record](../../governance/reviews/issue-177-2026-12-26-hum3-model-diversity-check.md)).
Later that day a second reviewer outside the Claude family answered five claims with reasons and disagreed with the verdict, and the premise was lowered to `Open` (see *Outside check and change of the premise verdict*, above).
The maintainer accepted #177 on 2026-12-26 and it is closed. The matrices were re-labelled the same day under [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), and an occurrence part for pull requests per available reviewer in one firm was added and labelled (see *Occurrence part*, above); it is `Open`, as the three causal parts are.
On 2026-12-27 the maintainer accepted the pilot with its recorded limits and approved version 3 of the labelling rules, the authors' code for P-2026-12 was read (above), and the maintainer approved the split of the remedy part and five small rule fixes. On 2026-12-28 the dated entries were made in both pre-registration records and the briefs of P-2026-12 and P-2026-13 were completed (above). On the same day the maintainer approved the size of the change for the occurrence part (one tenth). Phase A of #242 (the system analyst's role), which the maintainer put before the labelling, was merged on that day too. The maintainer then approved four repairs of the rule wording ([record](../../governance/reviews/issue-236-2026-12-28-rule-wording-implementation.md)); they changed no label, strength or verdict that stood then. Every row of the five matrices was then labelled again under the current rules, with the remedy part divided into six parts, two of which have rows (*Labelled again under the current rules*, above); no verdict changed. On 2026-12-29 the method was tried on the hypothesis REQ-1. On the same day the maintainer approved two rules on the exposure and a duty to state how many subgroups were examined and whether the source corrected for it, which answer the questions on the method in both labelling records ([record](../../governance/reviews/issue-236-2026-12-29-exposure-rules-implementation.md)). On 2026-12-30 the premise, the mechanism and the two remedy matrices were labelled again under them (above); two rows changed and no verdict did. Next under #236: the order in which the matrices of the other cards are labelled. What would move HUM-3 is a source that measures new content per reviewer and the time available for checking it, or a remedy compared with the unchanged AI-assisted workflow with later understanding or detection measured. Parts with no public test are routed
to primary data or a new published study in the gap map; no pilot or data
collection is planned.
