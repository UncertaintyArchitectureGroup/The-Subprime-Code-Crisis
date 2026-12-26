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

Not yet recorded. The reviewer's comments are copied here verbatim in a later
commit of this change. If the form is not answered, this section will say so.
