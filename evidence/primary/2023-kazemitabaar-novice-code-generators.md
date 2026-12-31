+++
source_ids = ["P-2023-03"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Kazemitabaar et al.: Codex for young novices, with a one-week retention test

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): what the completion rate counts

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (arXiv v2, read again on 2026-12-31). What
  changed is this brief: it did not say what "completion" counts. Independent review 4
  of the COD-1 labelling found it
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-4.md),
  N2). A change to a brief that repository text relies on, with the source unchanged,
  is Flow D.
- **Added.** The definition of Table 2: "number of seen tasks divided by total tasks
  count", "regardless of correctness of tasks or skips". The text of §5.1.1 calls the
  same measure finished tasks.
- **Not changed.** Every number, quotation and locator, and every mark of the strength
  checklist.
- **Uses.** No card, chapter or other brief gives the completion rate. The Code card
  names completion once, in a list of measures of several sources.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`kazemitabaar-novice-rct`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v2 (21 February 2023) as the current version, submitted 15 February 2023; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D21, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Majeed Kazemitabaar, Justin Chow, Carl Ka To Ma, Barbara J. Ericson, David
Weintrop and Tovi Grossman. *Studying the effect of AI Code Generators on
Supporting Novice Learners in Introductory Programming*.
[arXiv:2302.07427v2](https://arxiv.org/abs/2302.07427v2), 21 February 2023 (v1 15
February 2023). Published at CHI '23 (Hamburg), DOI 10.1145/3544548.3580919, per
the arXiv record and the manuscript; the ACM version was not opened and
equivalence is not confirmed.

**P-2023-03; primary empirical research; between-subjects controlled study.** Reviewed
object: arXiv **v2**. Read on 2026-11-29 through WebFetch (abstract page and the whole
v2 HTML text in two parts; quotes confirmed by exact-string prompts). Figures 10 and 11,
which carry the prior-competency subgroup statistics and perception distributions, are
images; they were read on 2026-12-31.

## Research question, design and population

Five RQs (§1): whether novices can use AI code generators for introductory tasks;
how correctness, time and errors differ with and without them; how manual code
modification differs; effects on learning and retention; and how prior
competency moderates effects. Participants (§4.2): 90 learners aged 10–17 with no
text-based programming experience started; 21 dropped out; **69 completed (Codex
33, Baseline 36)**, assigned by matched groups on a Scratch pre-test with random
assignment within pairs (pre-test 62.7% versus 60%, p = .67). Ten remote sessions
over three weeks. Training: 45 two-part tasks, first code authoring (Codex group
could use OpenAI code-davinci-002 in a purpose-built environment), then
modification of that code **without** the generator for both groups. Evaluation
without any generator: an immediate post-test one day after training and a
retention post-test one week later with new tasks.

## Directly observed findings

Every summary result of §5 (Codex versus Baseline):

- **Training, authoring (favourable).** Correctness 80.1% versus 44.4%,
  t(67) = 6.92, p < .001, d = 1.67; time 210 s versus 361 s; completion rate (tasks
  seen, solved or skipped, over all training tasks; Table 2) 90.9% versus
  79.0% (p = .006); fewer errors (1.28 versus 2.17 per task).
- **Training, modification without the generator (null).** 66.2% versus 58.4%,
  p = .202, not significant; arrays 50% versus 29.2% (p = .022, not significant
  after Bonferroni).
- **How the generator was used.** Unmodified generated code was submitted for 49%
  of tasks (503 of 1,015); 32% of prompts copied the task description; no use on
  26.5% of authoring tasks.
- **Immediate post-test (null).** Authoring 61.3% versus 62.9% (p = .838);
  modification 59.7% versus 59.3% (p = .953); multiple-choice 49.3% versus 42.0%
  (p = .228; arrays subtopic p = .007; loops subtopic 50.2% versus 33.8%,
  t(58) = 2.08, p = .041, which the paper says "did not reach statistical
  significance", consistent with its Bonferroni-adjusted topic-level α of .01).
- **Retention post-test (favourable direction, not significant).** Authoring:
  "scored 9.0% higher on authoring tasks (Codex: M=59.1%, SD=34.8%; Baseline:
  M=49.8%, SD=32.4%" (partial quote), t(67) = 1.13, p = .262; modification 47.5%
  versus 34.8%, p = .092; multiple-choice 44.1% versus 34.6%, p = .129, with
  subtopics loops 40.6% versus 24.7% (t(58) = 2.09, p = .04) and arrays 30.9% versus
  16.7% (t(39) = 2.02, p = .047), both favouring Codex, which the paper says
  "neither of these differences reached statistical significance" (topic-level
  α .01). Modification errors: 0.81 versus 0.57 per task, p = .229, "slightly
  higher" with Codex, not significant. Adverse
  detail: more errors per authoring task with Codex (1.58 versus 0.99, p = .042),
  alongside fewer skipped tasks (14% versus 33%, p < .001).
- **Prior competency (Codex-by-competency, exploratory).** Abstract (verbatim, in
  parts): "learners with higher Scratch pre-test scores performed significantly better
  on retention post-tests," "if they had prior access to Codex." §5.3: the Codex-High
  group (n = 16) "performed significantly better than the Baseline-High group on
  multiple measures during the retention post-tests" (Baseline-High n = 18); the
  low-pre-test groups (Codex-Low n = 17, Baseline-Low n = 18) "had nearly similar
  performance levels" except on training-phase authoring. The subgroup statistics of
  Figure 10 are under *Further results of the original*.
- **Perceptions.** Less stress (p = .056, not significant); more eagerness to
  continue (p = .025).
- Abstract (verbatim, partial): learners "performed slightly better on the
  evaluation post-tests conducted one week later". §6 (verbatim): "having access to
  an AI code generator does not impede learning gains" (partial quote).

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-07.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Subgroup with higher pre-test scores, tests without the tool | Codex (n=16) vs Baseline (n=18), retention test: authoring 86 vs 63 (p=.011, d=0.95); modifying 71 vs 49 (p=.015, d=0.90); multiple-choice 65 vs 44 (p=.014, d=0.93). Immediate: 81 vs 76 (p=.566); 82 vs 76 (p=.418); 71 vs 53 (p=.011). Exploratory subgroup, many tests. | Fig 10, p12 |
| Subgroup with lower pre-test scores, tests without the tool | Codex (n=17) vs Baseline (n=18), retention: 34 vs 36 (p=.805); 26 vs 21 (p=.569); 24 vs 25 (p=.856). Immediate: 43 vs 50 (p=.505); 38 vs 42 (p=.758); 28 vs 31 (p=.706). | Fig 10, p12 |
| Both subgroups, pre-test and training | High: pre-test 86 vs 83 (p=.332); training authoring 90 vs 59 (p<.001), modifying 81 vs 73 (p=.179), multiple-choice 66 vs 55 (p=.110). Low: training authoring 71 vs 29 (p<.001), modifying 52 vs 44 (p=.311), multiple-choice 33 vs 36 (p=.617). | Fig 10, p12 |
| Feedback of the researchers during training | Researchers graded each training submission live, returned or accepted it with personalised feedback, and the learner fixed it before going on. Feedback per task 0.33 vs 0.31 (p=.805); direct hints 2.9 vs 3.7 (p=.25); length 65.8 vs 67.5 characters (p=.60). | §4.1.2, pp6-7; §5.1, p8 |
| Testing of generated code by learners | Apart from the 32% of tasks where the prompt was written with almost no effort, learners "almost always actively tested the AI generated code before submission". No count given. | §6, RQ1, p12 |
| Use of the generator | Share of tasks with generator use by topic 48 / 61 / 75 / 84 / 85%; fully generated 36 / 34 / 38 / 60 / 52%; 1.21 uses per task (SD .66); final solution 63% similar to generated code (SD 42); 10 of 33 used the copy-the-whole-task pattern on fewer than 4 of 45 tasks, 14 of 33 on more than half; 12.9% broke the task into subgoals. Lines of generated code are not measured. | Fig 8 and text, p10 |
| Time and errors on the later tests | No meaningful difference in completion time or error rate on the immediate post-test; similar completion times at retention. | §5.2, p11 |
| Tasks left out of the evaluation | Evaluation tasks were excluded for topics where the learner progressed less than 50% in training. | §5.2, p11 |
| Other measures during training | Training multiple-choice 48.8 vs 45.2% (p=.510), arrays 37.6 vs 10.5% (p=.001). Documentation access on authoring 22.1 vs 54.3% (p<.001), on modifying 13.4 vs 17.7% (p=.129). Syntax errors 0.87 vs 1.67 (p=.001). | §5.1, pp8-10 |
| Definition of the training times | The training times (210 vs 361 s) are active time: gaps of inactivity over one minute are removed. | §4.4, Table 2 |
| Remarks of participants on understanding | Perception items include feeling confident without Codex and learning after using it; P18 reports never getting an explanation of why the generated code was what it was. | Fig 11 and §5.4, p12 onward |

## Derived calculations

Recomputed by script: 90 − 21 = 69 = 33 + 36; 503 / 1,015 = 49.6%. Retention
authoring difference 59.1 − 49.8 = **9.3** percentage points, while the text says
"9.0% higher" (minor source-internal difference; not resolved).

## Source-author interpretation

AI code generators let novices "perform better and faster with less frustration
when writing code" (§8, partial quote) without reducing manual modification or
later unaided performance; the authors caution (§7) that "The lack of statistical
findings for such metrics does not necessarily mean there is no effect present".

## Repository interpretation

With young novices, structured practice and a 2022 model, generator access
improved assisted authoring strongly, and unaided modification, immediate and
one-week tests showed no significant difference, with point estimates favouring
the Codex group. This counters a universal "AI use harms novice learning" claim in
this structured setting. It does not establish equivalence (wide intervals, n = 69),
isolate the modification-practice component, or say anything about experienced
developers, durable skill or team ownership.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Weakens (within scope, imprecise) | Unaided immediate and one-week retention scores were not lower with generator access (point estimates higher, none significant), in a design where learners also modified code without the generator; nonsignificance is not equivalence, and higher retention errors per authoring task (p = .042) are a counter-detail. |
| COD-1 | Context | Large assisted authoring gains; no delivery endpoint. |
| ALT-1 | Partly consistent | A structured practice design plus generator access appears to supply the learning function measured here; the structure is part of the treatment. |
| ALT-6b | Context | No remedy is compared with unchanged assisted practice. |
| ALT-5 | Context | Matched random assignment, but 21 of 90 dropped out, remote sessions and experimenter assistance (the first three authors, §4.1). §4.4: "two independent researchers graded each submitted solution", fully agreeing on 79% of submissions; the graders are not named and §4.4 does not state that correctness grading was blind to condition. |

**Source hypothesis comparison.** HUM-1 predicts lower later independent
performance after assisted practice; ALT-1 predicts adequate retained capability
where practice is supplied. The source's pattern fits ALT-1 in this setting more
specifically than HUM-1, but imprecisely. Strength if used: weak to moderate
within young novices; no transfer to professionals. Dependence: the #111 register
notes this study is included in a meta-analysis lead (D04, not registered), which
is therefore not independent corroboration.

## Source strength

- Source kind: study.
- Design (studies): randomised. Matched groups on a Scratch pre-test, with
  random assignment within pairs (§4.2); between-subjects.
- Selection: Minor concern. 90 learners aged 10–17 started, 21 dropped out, 69
  completed (Codex 33, Baseline 36); pre-test balance among completers 62.7%
  versus 60%, p = .67 (§4.2). Recruitment was through coding camps, only
  completers are analysed, and the paper reports no common factors among the
  21 who dropped out (read in the original on 2026-12-17, §4.2; not recorded
  elsewhere in this brief).
- Confounding: Minor concern. Random assignment; remote sessions with
  experimenter assistance by the first three authors (§4.1); fixed topic order
  for both groups (§7).
- Measurement validity: Minor concern. Simple correctness rubric (§7); "two
  independent researchers graded each submitted solution", fully agreeing on 79%
  of submissions; §4.4 does not state that grading was blind to condition.
- Precision and reported uncertainty: Minor concern. Relied-on results are
  given as means, SDs, t and p (§5), e.g. retention authoring t(67) = 1.13, p =
  .262; no interval for the difference is recorded. §5 says that means, SDs and
  95-percentile confidence intervals are reported for each condition; an
  interval for the difference is not stated (read in the original on
  2026-12-17, §5 opening paragraph; not recorded elsewhere in this brief).
- Conflict of interest: Minor concern. Funding not stated: no funding
  statement appears in the arXiv text; acknowledgements thank the coding camps.
  Affiliations are universities; no vendor link is visible.
- Transparency of data, method or code: Minor concern. Method described in
  detail (§4). The source code of the study environment, Coding Steps, is
  public on GitHub (read in the original on 2026-12-17, §3 opening paragraph;
  not recorded elsewhere in this brief); availability of participant data is
  not stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; no major concerns.

## What the source does not establish

Equivalence of learning; durable retention beyond one week; effects for adults,
professionals or current models; which design element produced the result;
transfer to new topics.

## Limitations, conflicts and external validity

§7: simple correctness rubric; fixed topic order ("Using a fixed order of topics
was needed to provide a scaffolded learning experience."); small sample; no
qualitative analysis of how learners used the tool; novices only; transfer and
algorithmic thinking untested; only code generation studied. Affiliations:
University of Toronto, University of Michigan and University of Maryland.
Acknowledgements thank the coding camps; no funding statement appears in the
arXiv text. No conflict is evident.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`kazemitabaar-novice-rct`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-25, under
  #177). State on 2026-12-26, after the re-labelling under #236: mechanism
  `Not informative` (`no-exposure`) / `Weak`. The matrices hold the current
  labels. The register is a non-resetting `Current use` path, so no state or
  date changes.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`. The matrices
hold the current labels, and what this brief says elsewhere of its COD-1 rows is
history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2023-03, arXiv v2 (2023-02-21), read 2026-11-29.
- Search on 2026-11-29: ID, "2302.07427", "Kazemitabaar", "Grossman", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  "Codex" occurs only for OpenAI's 2025 product (D-2025-08), not this study.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`, the seven
  sources P-2023-03, P-2025-13, P-2025-14 and P-2026-07 to P-2026-10, which include
  this one); the other six sources are in [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
