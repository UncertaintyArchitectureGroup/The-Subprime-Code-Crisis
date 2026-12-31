+++
source_ids = ["P-2026-10"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Gardella et al.: Copilot versus a human pair partner, and a one-week retest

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

## Final verification proposal — 2026-12-31, #236 (step 6): what the performance score is

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (arXiv v1, read again on 2026-12-31). What
  changed is this brief: it did not say what "team performance" is. Independent review
  4 of the COD-1 labelling found it
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-4.md),
  N1). A change to a brief that repository text relies on, with the source unchanged,
  is Flow D.
- **Added.** The score combines tasks completed with time left, and most teams
  completed all tasks in both conditions, so the gain is largely one of speed.
- **Not changed.** Every number, quotation and locator, and every mark of the strength
  checklist.
- **Uses.** The register's cards use the retest results and call the first-session
  score a score or a performance; nothing in them changes.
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
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`gardella-pairing-study`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv submission history lists v1 (20 April 2026) only.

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
Batch B (#111 candidate D09, routed "Accept for Flow A" in the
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

Nicholas Gardella, James Prather, Juho Leinonen, Paul Denny, Raymond Pettit and
Sara L. Riggs. *Fast and Forgettable: A Controlled Study of Novices' Performance,
Learning, Workload, and Emotion in AI-Assisted and Human Pair Programming
Paradigms*. [arXiv:2604.18538v1](https://arxiv.org/abs/2604.18538v1), 20 April
2026, the only version listed (cs.HC). arXiv comment: online appendices at
Zenodo 10.5281/zenodo.19665253 (not opened). No journal reference; preprint.

**P-2026-10; primary empirical research; within-subjects controlled study.**
Reviewed object: arXiv **v1**. Read on 2026-11-29 through WebFetch: abstract page
and the HTML full text. The versioned HTML URL was repeatedly rate-limited; the
text was read from the unversioned HTML URL, whose header stamp identifies v1.
Two passes plus exact-string checks; figures were not rendered and the weighting
symbol of Eq. 1 was lost in conversion.

## Research question, design and population

Four RQs (§1): actual and perceived performance (RQ1), learning retention (RQ2),
workload (RQ3) and emotion (RQ4), comparing human–human pair programming with
working alone with an AI teammate. §3.1: 62 prospective participants, 25 reached
screening, two were ineligible and one dropped out; "The remaining 22 participants
completed the full study." (11 pairs; novice or intermediate Python; mean age
20.8). Within-subjects, counterbalanced over eight permutations (§3.4). Session 1:
each participant worked 20 minutes with the human partner and 20 minutes alone
with GitHub Copilot and Copilot Chat using GPT-4.1 (the human condition had
standard IntelliSense). Tasks: eight HumanEval problems in two pools; Copilot Chat
solved all eight in one shot when given the text (§3.3). Session 2, about one week
later (0.8–1.29 weeks), each participant retook **the same tasks** solo, without
assistance; participants learned this only at week 2. Incentive: participants
were told to "balance productivity and understanding the code" (§3.5) and that a
top-15% score earned a bonus; under IRB-approved deception no grand score was
computed and everyone received the bonus. Analysis: regressions with wild
cluster bootstrap, Benjamini–Hochberg adjustment within each RQ.

## Directly observed findings

Every summary result of §4 (B = AI-condition coefficient):

- **Performance (favourable to AI, Table 1).** Team performance (a
  100-point score from the number of the four tasks completed and the time left,
  §3.6.3, Eq. 2) B = 14.09, 95% CI
  [6.46, 22.89], p < .001, p_adj < .001, g = 0.99 (human-condition constant
  74.30). §4.1: most teams completed all tasks in both conditions, faster with AI.
  Self-graded performance B = −0.23, p = .435, **not significant**.
- **Retention (Table 2).** Retest change (Session 2 minus Session 1) B = −18.88,
  CI [−32.87, −5.01], p = .015, **p_adj = .054**, g = −1.13; §4.2 (verbatim):
  "Relative retest performance was worse for the AI condition, a marginally
  significant difference". Absolute retest B = −4.79, CI [−16.86, 7.46], p = .397,
  **p_adj = .529**, g = −0.27; §4.2 (verbatim): "absolute retest performance was
  not significantly different". Abstract (verbatim): "there was a nonsignificant
  absolute retest performance reduction in the AI condition". Subgroups: weaker
  teammates B = −6.18, p = .606; stronger teammates B = −3.40, CI [−6.88, −0.40],
  p = .027, p_adj = .054.
- **Workload (favourable to AI, Table 3, NASA-TLX subscales).** Mental demand
  B = −23.41 (p_adj = .003, g = −1.22), temporal demand −29.09 (p_adj = .002),
  effort −22.95 (p_adj = .002); frustration −3.64, p = .470, **not significant**.
- **Emotion (Table 4).** Change in valence B = −1.18 (p_adj = .002, g = −1.61) and
  arousal B = −2.09 (p_adj = .004, g = −1.74): the human-partner condition was
  more positive and more arousing.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-07.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Use of spare time in the first session | Participants "were instructed to use any extra time to study their solutions with their teammate" if the four tasks were finished in under 20 minutes. | §3.5, p8 |
| Time left to study the solutions | Copilot sessions left "plenty of time for passive studying"; human pairs "sometimes finished late or with little time to review and consolidate"; with Copilot "participants rarely needed additional time". No minutes are reported and study time is not measured. | §5.2, p16; §5.5, p17 |
| Tests given with each task | Each task came with a testing file (Pytest) and the IDE was set up to run and test code, in both conditions. | §3.2, p6 |
| Medians of the scores | Score distributions, figure estimates of medians: Session 1 human ~82, AI ~90; solo retest human ~88, AI ~77; the AI-condition retest distribution has a second mode at low scores (about 20-45). The score includes time left. | Fig 3b, p11 |
| Values of the model behind Table 2 | Human-condition constants: retest change -2.65, CI [-15.74, 10.34]; retest score 71.65 [59.40, 83.81]. Weaker-teammate retest difference CI [-30.46, 18.96], g = -0.20; stronger g = -0.28. | Table 2 |
| Participants' remarks on understanding | k12 "didn't even think about the task" when pasting it to the AI; k15 said Copilot often removed the need to think; k7 reported a limited ability to think. k8 spoke of better understanding between the two people. k1 and k15 said it helped them understand code. | §4.1, p10; §4.2, pp11-12 |

## Derived calculations

Per-participant data are not in the text, so no model can be re-estimated.
Checked by script: the absolute-retest coefficient minus the Session 1
performance coefficient, −4.79 − 14.09 = **−18.88**, equals the reported
retest-change coefficient. The large decrement therefore mostly reflects the AI
condition's higher Session 1 score, not a much lower retest level.

## Source-author interpretation

Copilot raised performance and lowered several workload dimensions, while the
human partner produced more positive emotion and possibly better retention of
performance; §7 (verbatim): "We recommend that human-human pair programming be
reconsidered for its power as an educational tool" (partial quote).

## Repository interpretation

The comparator is a human pair partner, not solo unassisted work. With 22
participants, AI assistance clearly raised immediate performance and lowered
mental demand, temporal demand and effort. A week later the AI-condition
advantage did not persist: the absolute retest level was not clearly different
(wide interval), and the larger decrement is marginal after adjustment. Neither
value establishes a retention deficit; neither establishes equivalence. Retesting
the same tasks measures recall of solved problems rather than transfer.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Mixed (imprecise) | A one-week unaided retest shows no clear absolute difference (p_adj = .529) and a marginal larger decrement (p_adj = .054) after a clear initial AI advantage; the comparator is human pairing; same-task retest; n = 22. |
| HUM-2 | Context | Lower mental, temporal and effort workload with AI in a 20-minute session is a favourable short-run result; sustained workload is not measured. |
| COD-1 | Context | Higher task performance with Copilot on HumanEval tasks the tool solves reliably; no delivery endpoint. |
| ALT-1 | Context | The AI supplied task performance; the human-pair functions it replaces (emotion, possibly retention) are only partly measured. |
| ALT-5 | Context | Small volunteer sample at one university, counterbalanced within-subjects design; Type II error acknowledged. |

**Source hypothesis comparison.** HUM-1 predicts weaker later unaided
performance after AI-assisted practice; ALT-1 predicts adequate retained
capability. The source cannot distinguish them: the absolute retest difference is
imprecise and the decrement is marginal. It does show that an initial AI
advantage did not carry into the unaided retest. Strength if used: weak.

## Source strength

- Source kind: study.
- Design (studies): quasi-experimental. A within-subjects controlled study:
  each participant worked with the human partner and alone with Copilot,
  counterbalanced over eight permutations (§3.4). §3.4 says the permutations
  were "counterbalanced (rotated) across participants"; random allocation is
  not stated (read in the original on 2026-12-17, §3.4; not recorded elsewhere
  in this brief).
- Selection: Minor concern. Small volunteer sample at one selective US
  university: 62 prospective participants, 25 screened, two ineligible, one
  dropout, 22 completed (§3.1, §6).
- Confounding: Minor concern. Counterbalanced order handles order and task-pool
  effects in design; possible emotion carry-over (§6); the comparator is a human
  pair partner, not solo unassisted work.
- Measurement validity: Minor concern. Retest of the same tasks measures recall
  of solved problems rather than transfer; HumanEval tasks the tool solves
  reliably; fixed 20-minute tasks (§3.3, §6).
- Precision and reported uncertainty: Minor concern. 95% CIs from wild cluster
  bootstrap are reported (Tables 1–2), but with n = 22 the absolute retest
  interval is wide, CI [−16.86, 7.46]; the retest-change result is p_adj = .054.
- Conflict of interest: No concern. Acknowledged support: a UVA fellowship, NSF
  NRT (1829004), NSF GRFP (1842490) and the Commonwealth Cyber Initiative
  (GR102900); university affiliations; no vendor link is visible
  (Acknowledgements).
- Transparency of data, method or code: Minor concern. Online appendices at
  Zenodo 10.5281/zenodo.19665253 (not opened) hold study materials such as
  screening tasks, task folders and questionnaire items (read in the original
  on 2026-12-17, §3.1, §3.2, §3.5, §3.6.5; not recorded elsewhere in this
  brief). Per-participant data are not in the text, and their availability is
  not stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental (within-
  subjects, counterbalanced); no major concerns.

## What the source does not establish

A retention deficit or equivalence; transfer to new tasks; effects versus solo
unassisted work; durable learning beyond about one week; effects for experienced
developers or team settings.

## Limitations, conflicts and external validity

§6: small sample and clustered dependence; possible emotion carry-over; volunteers
at one selective US university; fixed 20-minute tasks; HumanEval tasks the tool
solves reliably; qualitative quotes selected by one author. Affiliations:
University of Virginia, Abilene Christian University, Aalto University,
University of Auckland. Acknowledged support: a UVA fellowship, NSF NRT
(1829004), NSF GRFP (1842490) and the Commonwealth Cyber Initiative (GR102900).
UVA IRB-SBS #7557; deception approved and debriefed.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`gardella-pairing-study`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-25, under
  #177). State on 2026-12-26, after the re-labelling under #236: mechanism
  `Not informative` (`no-exposure`) / `Moderate`. The matrices hold the current
  labels. The register is a non-resetting `Current use` path, so no state or
  date changes.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Moderate`. The
matrices hold the current labels, and what this brief says elsewhere of its COD-1 rows
is history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-10, arXiv v1 (2026-04-20), read 2026-11-29.
- Search on 2026-11-29: ID, "2604.18538", "Gardella", "Prather", "Fast and
  Forgettable" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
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
