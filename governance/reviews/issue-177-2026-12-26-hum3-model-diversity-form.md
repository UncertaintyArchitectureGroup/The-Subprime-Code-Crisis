# Issue #177 (HUM-3): model-diversity check — answer form for a reviewer outside the Claude family

Date: 2026-12-26. Owning issue: #177 (AC-8). Earlier record:
[issue-177-2026-12-26-hum3-model-diversity-check.md](issue-177-2026-12-26-hum3-model-diversity-check.md).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review. On 2026-12-26 the maintainer asked that Codex be given a
clear request to return the results of its analysis in a required form.

## How to answer (for the reviewer)

**This file is incomplete until every line marked `ANSWER REQUIRED` has an
answer.** Reviewer: for each of the five lines marked `ANSWER REQUIRED` below,
post one review comment on that line, in exactly this form:

```
Verdict: AGREE | DISAGREE | CANNOT JUDGE
Reasons: two to four sentences, naming the sentence, row or rule you rely on
Files read: the paths you opened for this answer
```

Then post one comment on the line marked `OVERALL ANSWER REQUIRED`:

```
Overall: the recorded verdict stands | the verdict should be <verdict> | cannot judge
Why: one or two sentences
```

An unanswered line is a defect of this pull request. A bare statement that no
issues were found does not answer the form. Disagreement is as welcome as
agreement; the aim is a judgment that does not share the authors' blind spots.

## The material under review, copied from `main` at `9ad43ce`

**The hypothesis part.** HUM-3 premise: where AI is used upstream, the volume
of new content that one person must take in per unit of time rises.

**The premise paragraph** (`research/hypotheses/HUM-3/card.md`, *Assessment
after #177*):

> *Premise.* One source observes both components of volume per receiver at one
> handoff. In He et al.'s one-firm panel (P-2026-12), pull-request volume grew
> 3.1 times while the reviewer pool grew 1.5 times, which the authors give as a
> load per reviewer of about 2.0 times, and median pull-request size rose from 35
> to 61 lines; the baseline developer-level model has average pull-request size higher with adoption (+0.317 log points, p < 0.001), but with calendar-month fixed effects no difference is detected at the 5% level in lines per pull request (+0.11, p < 0.10) or in lines per developer (+0.06). This is consistent with more new content per reviewer where AI
> use rose. The support is narrow: the per-reviewer ratio is a descriptive
> firm-level series of pull-request counts, not attributed to AI use; content
> per reviewer is not computed as one measure; adoption was not randomised; it
> is one AI-forward firm; and in June 2025 that firm set a goal of doubling
> merged pull requests per engineer, a concurrent change (ALT-5) aimed at the
> very count in this ratio (ALT-3), which the per-reviewer series does not
> separate from AI use. These figures are the same in arXiv v3 and v4 of He et al.; the brief was rewritten from v4 (1 December 2026) on 2026-12-25. In v4 the authors add that part of the firm's growth in pull requests per developer arrived for all developers at once in early 2026, and that their data cannot say how much of it is due to AI. On 2026-12-17 three rows could not distinguish. Faros's vendor
> telemetry (P-2025-11) reports average pull-request size up 154% and 98% more
> merged pull requests per developer with adoption, which are measures per
> author with no count of receivers. Chen and Stratton (P-2026-04) find more
> pull requests per worker after agent adoption and no significant change in
> lines added per pull request (agents: −221.8, standard error 239.0, at month
> 12; about −57% to +20% of the baseline mean, so imprecise), again without a
> measure per receiver. In the Linux Foundation survey
> (P-2026-16) 59% of maintainers report increased contribution volume, which is
> a self-report. No registered source measures volume per receiver at any
> handoff other than code to review, so "at every node" stays an extrapolation.

**The verdict sentence** (same file, *Matrix update*):

> The verdict stays `Provisional support` at `Very low` certainty from the one
> He et al. row. P-2026-31 and P-2025-03 are not entered as `Supports`: each
> has a count of reviews per receiver, neither has content, the P-2025-03
> estimate for reviews has an interval that includes zero, and in P-2026-31 the
> exposure is not upstream AI use.

**The premise matrix** (`research/hypotheses/HUM-3/matrix-premise.md`):

**Evidence matrix — HUM-3 (premise: volume per receiver) — verdict: Provisional support**

| Source | Direction | Strength | Independence family |
| --- | --- | --- | --- |
| P-2026-12 | Supports | Weak | cmu-vasilescu-group |
| P-2025-11 | Cannot distinguish | Weak | faros-vendor-telemetry |
| P-2026-04 | Cannot distinguish | Weak | jellyfish-firm-telemetry |
| P-2026-16 | Cannot distinguish | Weak | linux-foundation-survey |
| P-2025-03 | Cannot distinguish | Weak | xu-oss-did |
| P-2026-31 | Cannot distinguish | Weak | copilot-review-maintainer-panel |
| P-2026-32 | Cannot distinguish | Weak | aidev-agent-prs |
| P-2026-33 | Cannot distinguish | Weak | meta-internal-telemetry |
| P-2026-34 | Cannot distinguish | Weak | fang-chat-log-repositories |
| P-2026-35 | Cannot distinguish | Weak | aidev-agent-prs |
| P-2026-38 | Cannot distinguish | Moderate | martin-lopez-comprehension-crossover |
| P-2026-41 | Cannot distinguish | Weak | tufano-automated-review-experiment |
| P-2026-42 | Cannot distinguish | Weak | meta-internal-telemetry |

**Assessment —** direction: Supports · certainty: Very low · start: Moderate · downgrades: indirectness, risk of bias · triangulated: no · derived: yes

**Pre-registration —** record: retrospective · date: 2026-12-17 · post hoc: lists of neighbouring measures and the expected test type written after the results were known

**The one supporting source.** P-2026-12, He et al., *AI Writes Faster Than
Humans Can Review* ([arXiv 2607.01904v4](https://arxiv.org/abs/2607.01904v4));
brief: `evidence/primary/2026-he-enterprise-2x-mandate.md`. One AI-forward
firm, observational panel of 564 developers, January 2024 to April 2026. The
per-reviewer ratio is a descriptive firm-level series and includes pull
requests that received no human review. In June 2025 the firm set a goal of
doubling merged pull requests per engineer. In v4 the authors say AI's effect
on company throughput lies between about 1.5× and 2.09× and that their data
cannot place it within that range.

**The rules.** `governance/hypothesis-evaluation.md`: *Hypothesis verdict
vocabulary*, *Direction and certainty*, *Source strength rubric*, *Derived
verdicts* (E1: `Supports` rows count at any strength; a `Supports` row without
certainty of at least `Moderate` derives `Provisional support`; no `Supports`
row derives `Open`).

## The form

1. **Claim: the premise paragraph says only what the brief of P-2026-12 supports; no sentence claims more than the source shows.** — `ANSWER REQUIRED`
2. **Claim: `Supports` is the right direction for the P-2026-12 row; `Cannot distinguish` would not follow the rules better, although the rivals (the firm's own goal of doubling pull requests; a general rise that reached all developers at once) predict the same series.** — `ANSWER REQUIRED`
3. **Claim: `Weak` is the right strength for the P-2026-12 row under the source strength rubric.** — `ANSWER REQUIRED`
4. **Claim: `Provisional support` at `Very low` certainty follows from one `Supports` / `Weak` row and twelve `Cannot distinguish` rows; `Open` would not follow the rules better.** — `ANSWER REQUIRED`
5. **Claim: no rival explanation is handled wrongly or missing for this verdict.** — `ANSWER REQUIRED`

**Overall: the recorded verdict of the HUM-3 premise stands.** — `OVERALL ANSWER REQUIRED`

## Result

Recorded 2026-12-26. The form was answered outside GitHub.

**Who checked.** The maintainer ran the same five claims as a prompt outside
GitHub and pasted the answer into the project thread on 2026-12-26 at 08:36
UTC. The answer names its model as "GPT-6", a model outside the Claude family.
The model's name, date and commit are the answer's own statements; the author
of this record did not see the session and cannot confirm them. The prompt
asked for the same files on `main` that this form copies, and named the same
five claims.

**On GitHub.** The Codex review on pull request #237 did not fill in the form.
Its one text answer, to a manual `@codex review` request (08:28:34 UTC,
commit `ab1b263`), was "Didn't find any major issues", with no inline
comment. No separate result of the automatic run on opening is shown. In the
author's session, at about 08:26 UTC, the Codex summary comment showed the
automatic run as completed with no findings; the later run replaced that
state, so it is no longer visible on GitHub. Two requests that carried instructions in the comment were answered
with "Starting coding tasks from PR comments is currently unavailable."

**The answer, verbatim.**

> Model: GPT-6
> Date: 2026-12-26
> Commit read: 9ad43ce5fd36cb0ece506bf68229582d97875906
>
> Claim 1
> Verdict: DISAGREE
> Reasons: The opening sentence says “One source observes both components of volume per receiver at one handoff.” The brief explicitly says “It is PRs per available reviewer, not PRs reviewed, and not lines.” The numerator includes PRs receiving no human review, whose share increased, and the median size is for PRs generally. The paragraph acknowledges that content per reviewer was never computed but overstates how closely the two observed quantities correspond to content a person must take in.
> Files read: research/hypotheses/HUM-3/card.md, evidence/primary/2026-he-enterprise-2x-mandate.md
>
> Claim 2
> Verdict: DISAGREE
> Reasons: The comparison rule says “Fitting the same result is not enough” and permits favoring an explanation when it predicts the pattern more specifically. The brief acknowledges “ALT-3 predicts the same series” and “ALT-5 predicts it too.” Those rivals alone would not defeat a purely descriptive premise, but increased production alongside diversion to automated review also predicts the observed series without requiring increased human content intake. The evidence does not distinguish those possibilities, so I would assign Cannot distinguish.
> Files read: research/hypotheses/HUM-3/card.md, research/hypotheses/HUM-3/matrix-premise.md, evidence/primary/2026-he-enterprise-2x-mandate.md, governance/hypothesis-evaluation.md
>
> Claim 3
> Verdict: AGREE
> Reasons: The brief classifies the relevant results as “descriptive; two (confounding, precision).” Rubric rule 3 explicitly assigns Weak to “descriptive, survey or case-study designs with indirect fit or two or more major concerns.” Both conditions apply, and the separate quasi-experimental developer-level estimates do not establish reviewer-level exposure.
> Files read: research/hypotheses/HUM-3/matrix-premise.md, evidence/primary/2026-he-enterprise-2x-mandate.md, governance/hypothesis-evaluation.md
>
> Claim 4
> Verdict: AGREE
> Reasons: Conditional on the recorded directions, E1 explicitly says “Supports rows count at any strength” and assigns “Supports otherwise” to Provisional support. The matrix’s Moderate start and two downgrades yield Very low, although the descriptive reviewer-level series independently warrants a Very low start and the unreported uncertainty warrants listing imprecision. Open does not follow from the recorded rows, but it follows if the sole supporting row is reclassified as in Claim 2.
> Files read: research/hypotheses/HUM-3/matrix-premise.md, evidence/primary/2026-he-enterprise-2x-mandate.md, governance/hypothesis-evaluation.md
>
> Claim 5
> Verdict: DISAGREE
> Reasons: The brief recognizes that automated review “replaced human coverage,” but the premise assessment does not adequately carry that alternative into its direction judgment. Human review coverage fell from 89% to 68%, while “the median reviewer’s commented reviews stayed flat.” The additional PRs could disproportionately bypass humans or receive silent approvals, and the size distribution of the PRs requiring human attention could differ from the overall distribution. These possibilities directly challenge the inference about human intake, independently of what caused production to rise.
> Files read: research/hypotheses/HUM-3/card.md, evidence/primary/2026-he-enterprise-2x-mandate.md, governance/hypothesis-evaluation.md
>
> Overall: the verdict should be Open
> Why: Reclassifying P-2026-12 leaves thirteen Cannot distinguish rows, which E1 maps to Open with certainty Not assessed. The decisive gap is whether the increased production translated into more content requiring human attention.
> What I did not check: The original arXiv papers, underlying proprietary data, the other twelve source briefs, independent rating records, or validator execution.

**Outcome of the check.** The reviewer agrees with claims 3 and 4 and disagrees
with claims 1, 2 and 5. Its overall answer is that the premise verdict should
be `Open`, not `Provisional support`.

**The quotes, checked by the author of this record (Claude, the model that
wrote the material under review; not an independent check).** Each passage the
answer puts in quotation marks was looked up in the files on `main` at
`9ad43ce`:

- "One source observes both components of volume per receiver at one handoff":
  `research/hypotheses/HUM-3/card.md`, the premise paragraph. Found.
- "It is PRs per available reviewer, not PRs reviewed, and not lines": the
  brief, *Review load per reviewer*. Found (the brief sets "per available
  reviewer" in italics). The same bullet says the numerator includes pull
  requests that got no human review, a share that grew.
- "Fitting the same result is not enough": `governance/hypothesis-evaluation.md`,
  *Compare explanations*, step 3. Found, next to "A result that fits several
  explanations may favor one if that explanation predicts its pattern more
  specifically."
- "ALT-3 predicts the same series" and "ALT-5 predicts it too": the brief,
  under *HUM-3*. Found.
- "descriptive; two (confounding, precision)": the brief, *Source strength*.
  Found, for review load, coverage, reviews per reviewer, median PR size and
  cycle time.
- "descriptive, survey or case-study designs with indirect fit or two or more
  major concerns": the rubric. The words "with indirect fit or two or more major
  concerns" were found in rule 3; the whole sentence was not compared word for
  word.
- "Supports rows count at any strength" and "Supports otherwise": E1. Found.
- "replaced human coverage": the brief, the ALT-1 row of the rivals table.
  Found. The brief's own quotation from the paper is that automated review
  "replaced part of human review rather than only adding to it" (p. 9).
- "the median reviewer's commented reviews stayed flat": the brief, quoting
  §IV-C, p. 9. Found. Human review "fell from 89% to 68%": found.
- "Moderate start and two downgrades": the assessment line of
  `matrix-premise.md` reads "start: Moderate · downgrades: indirectness, risk
  of bias". Found.

No quoted passage was found to be wrong. Whether the reviewer's judgments are
right is not decided here.

**What this record does not do.** It changes no card, matrix, row, verdict or
rule. The premise verdict on `main` is still `Provisional support` at `Very
low` certainty. A reviewer outside the Claude family has disagreed with it, so
the model-diversity rule's check has been made and its result is a
disagreement; what to do with the verdict is the maintainer's decision, and a
change of the row or the verdict would be a separate change with its own
independent review.

**Updates after independent review 1 (2026-12-26).** The rubric quotation
under claim 3 is found word for word in rule 3, according to
[independent review 1](issue-177-2026-12-26-hum3-premise-open-review-1.md)
(N3). The maintainer decided the same day, and the change was made on this
branch (see the
[implementation record](issue-177-2026-12-26-hum3-premise-open-implementation.md)).
