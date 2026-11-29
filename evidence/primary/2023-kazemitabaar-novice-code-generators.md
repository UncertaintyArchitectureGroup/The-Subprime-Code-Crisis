+++
source_ids = ["P-2023-03"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# Kazemitabaar et al.: Codex for young novices, with a one-week retention test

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

**P-2023-03; primary empirical research; between-subjects controlled study.**
Reviewed object: arXiv **v2**. Read on 2026-11-29 through WebFetch (abstract page
and the whole v2 HTML text in two parts; quotes confirmed by exact-string prompts).
Figures 10 and 11, which carry the prior-competency subgroup statistics and
perception distributions, are images and were not read.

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
  t(67) = 6.92, p < .001, d = 1.67; time 210 s versus 361 s; completion 90.9% versus
  79.0% (p = .006); fewer errors (1.28 versus 2.17 per task).
- **Training, modification without the generator (null).** 66.2% versus 58.4%,
  p = .202, not significant; arrays 50% versus 29.2% (p = .022, not significant
  after Bonferroni).
- **How the generator was used.** Unmodified generated code was submitted for 49%
  of tasks (503 of 1,015); 32% of prompts copied the task description; no use on
  26.5% of authoring tasks.
- **Immediate post-test (null).** Authoring 61.3% versus 62.9% (p = .838);
  modification 59.7% versus 59.3% (p = .953); multiple-choice 49.3% versus 42.0%
  (p = .228; arrays subtopic p = .007).
- **Retention post-test (favourable direction, not significant).** Authoring:
  "scored 9.0% higher on authoring tasks (Codex: M=59.1%, SD=34.8%; Baseline:
  M=49.8%, SD=32.4%" (partial quote), t(67) = 1.13, p = .262; modification 47.5%
  versus 34.8%, p = .092; multiple-choice 44.1% versus 34.6%, p = .129. Adverse
  detail: more errors per authoring task with Codex (1.58 versus 0.99, p = .042),
  alongside fewer skipped tasks (14% versus 33%, p < .001).
- **Prior competency.** Abstract (verbatim): "learners with higher Scratch pre-test
  scores performed significantly better on retention post-tests" (partial quote);
  subgroup statistics are in Figure 10 only.
- **Perceptions.** Less stress (p = .056, not significant); more eagerness to
  continue (p = .025).
- Abstract (verbatim, partial): learners "performed slightly better on the
  evaluation post-tests conducted one week later". §6 (verbatim): "having access to
  an AI code generator does not impede learning gains" (partial quote).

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
| ALT-5 | Context | Matched random assignment, but 21 of 90 dropped out, remote sessions, experimenter assistance and grading by the first authors. |

**Source hypothesis comparison.** HUM-1 predicts lower later independent
performance after assisted practice; ALT-1 predicts adequate retained capability
where practice is supplied. The source's pattern fits ALT-1 in this setting more
specifically than HUM-1, but imprecisely. Strength if used: weak to moderate
within young novices; no transfer to professionals. Dependence: the #111 register
notes this study is included in a meta-analysis lead (D04, not registered), which
is therefore not independent corroboration.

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

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No report, README,
  map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2023-03, arXiv v2 (2023-02-21), read 2026-11-29.
- Search on 2026-11-29: ID, "2302.07427", "Kazemitabaar", "Grossman", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  "Codex" occurs only for OpenAI's 2025 product (D-2025-08), not this study.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-batch-b-independent-review.md`.
- Review date: — (pending).
