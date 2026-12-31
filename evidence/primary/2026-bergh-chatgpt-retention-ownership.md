+++
source_ids = ["P-2026-15"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Bergh et al.: ChatGPT, novice coding scores, recall and ownership

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*, and one passage that was
wrong, imprecise or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): what the recall test asks

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (arXiv v1, read again on 2026-12-31). What
  changed is this brief: it described the recall test as narrower than it is and wrote
  one non-detection as equality. Independent review 4 of the COD-1 labelling found both
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-4.md),
  N3 and N4). A change to a brief that repository text relies on, with the source
  unchanged, is Flow D.
- **Changed.** The ten questions "mixed general programming concepts with questions
  about specific edge cases and implementation details of the submitted solutions"
  (§3.5.3), so the test is not of one's own code alone; mental effort at Task 1 shows
  no detected difference.
- **Not changed.** Every number and locator, and every mark of the strength
  checklist.
- **Uses.** One cell of the HUM-3 card repeated "recall of one's own code" and is
  corrected with this brief. The other uses speak of recall, or of cued recall.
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
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`bergh-novice-rct`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`bergh-novice-rct`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (18 September 2026) as the current version; no later version.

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
Batch B (#111 candidate D05, routed "Accept for Flow A" in the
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

Christian Bergh, Benjamin Tag, Alexandra Vassar and Jake Renzella. *Your
Programming Students' Cognition with ChatGPT: Higher Performance, Lower
Retention, and Reduced Ownership*. [arXiv:2609.21194v1](https://arxiv.org/abs/2609.21194v1),
18 September 2026, the only version listed. No comment, journal reference or
publisher DOI; preprint.

**P-2026-15; primary empirical research; controlled classroom experiment.**
Reviewed object: arXiv **v1** (the version #111 screened). Read on 2026-11-29
through WebFetch: abstract page; v1 HTML (the conversion ended inside §5.3); and
the v1 PDF for §6 Limitations, §7 Conclusion, Acknowledgements and the AI
disclosure. Quotes confirmed by exact-string prompts against the PDF conversion;
figures not inspected.

## Research question, design and population

RQ1 (§2.5): how GenAI use shapes learners' task performance, cognitive load,
immediate and delayed retention and psychological ownership in introductory
programming. 59 undergraduate CS students at one university (UNSW Sydney),
mostly first-year, "pseudo-randomly assigned" (§3.3) to balance gender: AI
n = 31, No AI n = 28. Four were excluded (AI: one never used the assistance, one
did not attempt Task 3; No AI: two did not attempt Task 3), leaving **55 analysed
(AI 29, No AI 26)**. AI condition: ChatGPT-4.5 (fixed model, memory off). Control:
Google search with AI Overviews disabled and GenAI sites blocked. Three C tasks of
increasing difficulty in a 30-minute budget, graded by unit tests (15 points).
Cued recall: ten open questions on general programming concepts and on the
submitted solutions, scored 0–2 by
three blind markers, immediately and 48 hours later, without access to the code.
Also Paas mental-effort and difficulty ratings, pupil diameter, heart-rate
variability and three ownership measures (7-point authorship, self-attributed
ownership %, Psychological Ownership Scale). Welch t-tests with Holm correction,
mixed ANOVA and mixed models.

## Directly observed findings

Every summary result of §4 (Table 4 unless noted):

- **Performance (favourable to AI).** Abstract (verbatim): "ChatGPT-assisted
  students achieved higher coding scores (89% vs. 69%)". Proportions 0.89 (SD
  0.12) versus 0.69 (0.19); Welch t(42.0) = −4.57, p < .001, g = −1.24.
- **Time on task (descriptive, no test, Table 3).** Total about 16.4 min (AI,
  n = 28 after one failed recording) versus 24.1 min (No AI).
- **Recall (adverse).** Immediate 0.41 (AI) versus 0.53, t(53.0) = 2.68, p = .010,
  g = 0.71; 48 hours 0.39 versus 0.52, t(52.9) = 2.91, p = .005, g = 0.77 (both
  pHolm = .011). Line-level code recall (descriptive): accurate immediate recall
  48% (14/29) AI versus 85% (22/26) No AI.
- **Decay (null).** Abstract (verbatim): "There was no significant difference in the
  loss of recall information over 48 hours between the groups." Mixed ANOVA group
  F(1,53) = 8.14, p = .006; time p = .169; group × time p = .391. §5.1 (verbatim):
  "This indicates that both groups forgot at the same rate over those 48 hours".
  (Authors' reading of a non-significant interaction; no equivalence test is
  reported.)
- **Cognitive load.** Mental effort: no difference detected at Task 1 (p = .953); effort rose
  more in the No AI group at Tasks 2 and 3 (overall LRT pHolm = .047).
  Difficulty, pupil and heart-rate variability: **not significant** (pHolm .591,
  .308, .853). §5.2: the cardiac result "should be read as inconclusive rather
  than as evidence of no group difference" (partial quote); HRV retained only
  25–36% of intervals.
- **Ownership (adverse).** Abstract (verbatim): "students attributed less of the
  submitted code to themselves (45% vs. 81%)". Self-attributed ownership 44.59
  versus 80.81, t(50.5) = 4.03, g = 1.05; Psychological Ownership Scale 2.92 versus
  4.30, g = 1.11; authorship rating OR 13.4 (95% CI 4.0–44.8); all p < .001.
- **How the AI was used (§6).** Of 29 AI students, "15 generated AI driven
  responses by copying and pasting the instructions or starter code into ChatGPT"
  (partial quote); 14 wrote their own code and used ChatGPT to validate or debug.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-07.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Exact recall of lines | At 48 hours accurate line recall 65% (17/26) without AI, 45% (13/29) with AI; no recall 4% (1) vs 41% (12). Immediately, no recall 4% (1) vs 24% (7). Descriptive. | §4.2.1 and Fig 4, pp8-9 |
| Announcement of the second test | The same instrument was used twice; the advertisement announced a 48-hour follow-up and participants were reminded of it after the first recall test. The delayed test was not a surprise or held-out one. | p4 |
| Time per task | Minutes, mean / median, No AI vs AI: Task 1 3.9/3.8 vs 4.0/3.3; Task 2 8.8/6.4 vs 6.4/4.4; Task 3 11.4/9.2 vs 5.9/5.5. No test reported. | Table 3, p7 |
| Very short completion times | Three AI participants completed Task 3 in under 60 seconds; the authors write of "little deliberation". | p7, §5.2 p12 |
| Copying from ChatGPT | The 15 who pasted instructions or starter code into ChatGPT were also "accepting the solution from ChatGPT". | p13 |
| Self-reported effort | No AI effort rose at Task 2 (β = 1.31 [0.39, 2.22], p = .005) and Task 3 (β = 1.13 [0.22, 2.05], p = .015); group F(1,53) = 5.14, p = .027; group by task F = 4.46, p = .014. | pp8-9, Fig 5 |
| Pupil diameter | An exploratory contrast at Task 3 found smaller pupil diameter with AI (β = 0.04 [0.002, 0.081], p = .039). | p9 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-08.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Who wrote the text, in the participants' words | No AI: 13 (50%) sole author, 10 (38%) Google acknowledged, 3 (12%) Google secondary, none primary or co-author. AI: 2 (7%) sole; 16 (55%) ChatGPT acknowledged or secondary; 11 (38%) ChatGPT primary or co-author. §5.3: "All of the No AI participants would attribute themselves as the primary author". | §4.4, p. 10; Fig 8; §5.3, p. 12 |
| Covariates | Prior programming experience was examined as a covariate on performance and retention, and LLM/ChatGPT experience on ownership: "No covariate was significant so all primary analyses are reported without covariates". No coefficients. | §3.9, p. 6 |
| The excluded participants | The excluded AI participant who did not reach Task 3 had tried to use ChatGPT "as a tutor", asking for questions or hints instead of solutions; the exchange "became circular and self-contradicting". The two excluded No AI participants had tried to use Google search as an AI. | §5.1, pp. 10-11 |
| Reliability of the measures | Recall scoring agreement: Krippendorff's α = .94 overall, .80-.99 per question. Psychological Ownership Scale Cronbach's α = 0.94. | §3.9, p. 6; §4.4, p. 10 |

## Derived calculations

Recomputed by script: 59 − 4 = 55 (29 + 26). Recall decay from the reported
means: No AI 0.53 → 0.52 (−0.01), AI 0.41 → 0.39 (−0.02), consistent with the
null interaction. Holm over the three performance-family tests with the rounded
p-values (< .001, .005, .010) gives about .010 for both recall tests; the reported
.011 is consistent with unrounded p-values and is not treated as a discrepancy.

## Source-author interpretation

Assistance raised task scores but lowered recall and ownership. The authors write that
the two "are unlikely to be independent outcomes therefore the two results should be
taken as convergent evidence of reduced engagement rather than as two separate effects"
(§5.3, p. 12); §7 (verbatim): "We feel this is not a sustainable trade off and is
detrimental to students." They call for assessment and tools that require students to
explain, retrieve and contribute.

## Repository interpretation

A small, single-site experiment with novices and one tool: higher immediate
task performance coexisted with lower immediate and 48-hour recall about the
tasks and one's own solutions and lower self-reported ownership. The group × time interaction was not significant
(p = .391); this is no statistically detected difference in forgetting over 48
hours, not an equivalence test, and it does not rule out a difference in later
loss. The authors read it as both groups forgetting "at the same rate". Because
the deficit is present from the immediate test, reduced encoding during the task
is a plausible interpretation, not an established mechanism. Psychological
ownership is a self-report about authorship, not team ownership or the ability
to diagnose and change a system. Forty-eight hours is short of a durable-retention
horizon.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Supports (immediate individual component, bounded) | Lower immediate and 48-hour recall (g 0.71 and 0.77) with higher coding scores, in novices with ChatGPT-4.5 versus web search. No statistically detected difference in decay over 48 hours (interaction p = .391; not an equivalence test), so the evidence bears on acquisition and does not demonstrate later loss; no unfamiliar diagnosis or team outcome. |
| COD-1 | Context | Higher task scores and shorter time with assistance (favourable local result); useful accepted change is not the endpoint here. |
| ALT-1 | Context | Assistance supplied task completion but not the learning function measured here; the setting is a learning exercise, not a delivery team with substitutes. |
| ALT-5 | Context | Pseudo-random, gender-balanced assignment at one university; 15 of 29 AI users copied the task into ChatGPT; time on task not controlled; low-stakes setting. |

**Source hypothesis comparison.** HUM-1 predicts lower later independent
understanding when practice is displaced; the alternative "better explanations or
less distraction improve learning" predicts equal or better recall. The source
observes lower recall at both points, which fits HUM-1's immediate-acquisition
component and weakens the alternative in this setting. It cannot test persistence
beyond 48 hours, collective ownership or any remedy. Strength if used: moderate
for the immediate individual result (randomized-like assignment, large effect,
n = 55), weak beyond it. It resembles the registered
[Shen–Tamkin study](2026-ai-impacts-skill-formation.md) in outcome type but is an
independent team and population.

## Source strength

- Source kind: study (preprint; no venue).
- Design (studies): randomised. Controlled classroom experiment; students
  "pseudo-randomly assigned" (§3.3) to balance gender, AI n = 31, No AI n = 28.
- Selection: Minor concern. Self-selected participants from one first-year
  cohort at one university (§6). Four excluded after assignment, two per group,
  with reasons stated, leaving 55 analysed (AI 29, No AI 26).
- Confounding: Minor concern. Assignment balances groups, but how students used
  GenAI was not controlled (15 of 29 copied the task into ChatGPT), time on
  task differed (about 16.4 versus 24.1 min, Table 3), and task order was fixed
  (§6). The control is web search, not unaided work.
- Measurement validity: Minor concern. Unit-test grading and cued recall
  about the tasks and one's own solutions scored by three blind markers fit the outcomes; ownership is
  self-report; HRV retained only 25–36% of intervals (§5.2).
- Precision and reported uncertainty: Minor concern for the recall results,
  which carry test statistics, p-values and effect sizes (t(53.0) = 2.68, p =
  .010, g = 0.71; t(52.9) = 2.91, p = .005, g = 0.77; Table 4) without an
  interval in the brief. Minor concern for the authorship rating, whose
  interval is reported and wide (OR 13.4, 95% CI 4.0–44.8). Holm correction
  applied.
- Conflict of interest: Major concern. Support is disclosed: "This project was
  supported by a Google.org GAIR/GARA grant" (partial quote; Acknowledgements;
  the grant contributed to participant compensation). Google sells AI tools, so
  a link to a vendor whose product category the result could promote is visible
  in the acknowledged support, which the rubric's *Concerns* paragraph marks
  `Major concern`. The tool studied is ChatGPT, not a Google product, and the
  control used Google search with AI Overviews disabled; the brief records no
  alleged influence. All authors at UNSW Sydney.
- Transparency of data, method or code: Major concern. Method and analysis are
  described in detail and the survey instrument is appended, but no
  data or code availability statement is given; data were "stored in
  university-managed secure storage and analysed in de-identified form" (read
  in the original on 2026-12-17, v1 HTML §3.2 and Appendix A, and a search of
  the v1 PDF text; not recorded elsewhere in this brief). Data and code: not
  stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; two major concerns
  (transparency, conflict of interest).

## What the source does not establish

Durable retention beyond 48 hours; loss of previously held skill; team or
collective ownership; effects on experienced developers; effects of other tools
or interaction modes; that any specific remedy works.

## Limitations, conflicts and external validity

§6: self-selected participants from one first-year cohort; use of GenAI not
controlled ("this study does not control for how students use GenAI tools",
partial quote); physiological data loss; fixed task order and 30-minute budget;
possibly lower engagement than in graded work. Support: "This project was
supported by a Google.org GAIR/GARA grant" (partial quote; the grant contributed
to participant compensation); Google sells AI tools (disclosed support, not
alleged influence). AI disclosure (§3.1): language editing, a statistics pipeline
built with Claude Code and image anonymisation; the authors state GenAI made no
substantive intellectual contribution. All authors at UNSW Sydney. Ethics approval
and written consent reported (§3.2).

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`bergh-novice-rct`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`bergh-novice-rct`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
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

- Source ID and exact version: P-2026-15, arXiv v1 (2026-09-18), read 2026-11-29.
- Search on 2026-11-29: ID, "2609.21194", "Bergh", "Renzella", title fragments,
  "89% vs. 69%" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`. Only
  the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry; trace in the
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
  head `37153f9`) is recorded in two parts, [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`, the six
  sources P-2026-11 to P-2026-16, which include this one); the other seven sources
  are in [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`). Its outcome was `Corrections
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
