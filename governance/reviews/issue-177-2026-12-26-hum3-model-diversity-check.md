# Issue #177 (HUM-3): model-diversity check — sample and questions for a reviewer outside the Claude family

Date: 2026-12-26. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-8). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-hum3-model-diversity`, from `main` at `617ac44`.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review. The *Result* section was added in a later commit of
this change, from the reviewer's own words.

## Why

`governance/independent-review.md` (*Model diversity*, #163 M9) asks that,
once per research cluster, a human or a model outside the Claude family
checks a sample of the verdicts of at least `Provisional support` and their
matrices. Every author, strength rater and independent reviewer of HUM-3 recorded so
far is a Claude-family model. The automatic Codex review also ran on earlier
HUM-3 pull requests (it raised one finding each on #207 and #227, both about
review procedure), but it was not asked to check the verdict as this rule
asks. On 2026-12-26 the maintainer chose "Wait for Codex" on a decision card
about the missing check, so the check is asked of the repository's Codex
review (a model outside the Claude family) on the pull request that carries
this record.

## The sample

HUM-3 has one verdict of at least `Provisional support`: the **premise**
(volume per receiver rises where AI is used upstream), `Provisional support`
at `Very low` certainty. The sample is that verdict whole:

1. The premise paragraph and the sentence that states the verdict:
   `research/hypotheses/HUM-3/card.md`, *Assessment after #177*, paragraph
   "*Premise.*", and *Matrix update*, the paragraph that begins "The verdict
   stays `Provisional support`".
2. The premise matrix: `research/hypotheses/HUM-3/matrix-premise.md`
   (13 rows: one `Supports` / `Weak`, P-2026-12; twelve `Cannot distinguish`).
3. The brief behind the one `Supports` row:
   `evidence/primary/2026-he-enterprise-2x-mandate.md` (He et al.,
   [arXiv 2607.01904v4](https://arxiv.org/abs/2607.01904v4)), sections
   *Review load per reviewer*, *Hypothesis cards this source bears on* and
   *Source strength*.
4. The rules the verdict is derived by: `governance/hypothesis-evaluation.md`
   (verdict levels, certainty, the strength rubric, E1 to E8).

## Questions for the reviewer

1. Does the premise paragraph say only what the brief of P-2026-12 supports?
   Name any sentence that claims more than the source shows.
2. Is `Supports` the right direction for the P-2026-12 row, given that the
   per-reviewer ratio is a descriptive firm-level series, that the firm set a
   goal of doubling merged pull requests per engineer in June 2025, and that
   in v4 the authors say their data cannot place AI's company-level effect
   between about 1.5× and 2.09×? Would `Cannot distinguish` follow the rules
   better?
3. Is `Weak` the right strength for that row under the rubric?
4. Does `Provisional support` at `Very low` certainty follow from one
   `Supports` / `Weak` row and twelve `Cannot distinguish` rows under the
   verdict rules, or should the verdict be `Open`?
5. Is any rival explanation that the card names (ALT-3, ALT-5) or does not
   name handled wrongly for this verdict?

## Result — 2026-12-26

- **Who checked:** the repository's Codex review (GitHub account
  `chatgpt-codex-connector[bot]`), a model outside the Claude family. Its
  model name and version are not shown on GitHub and are not known here.
- **Where:** pull request
  [#235](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/235),
  which carries this record, at commit `8fd8d62`.
- **What it was asked:** first the automatic review on opening the pull
  request, whose description lists the five questions; then a manual request
  in a comment (07:40 UTC) to answer the five questions in words after
  reading the card paragraph, the premise matrix, the brief and the verdict
  rules, and, if it agrees with the verdict, to say so explicitly and give
  reasons.
- **What it answered:** one text answer, at 07:42:58 UTC, about two minutes
  fifty seconds after the manual request: "Codex Review: Didn't find any major
  issues. Another round soon, please!" for reviewed commit `8fd8d62081`. It
  left no inline comment. At 07:43:02 UTC the bot added a thumbs-up reaction
  to the pull request; its notice says it does so once all reviews finish with
  no findings. No separate result of the automatic run is shown: the bot's
  summary comment lists the latest run only. During the author's session, at
  about 07:40 UTC and before the manual request, the summary comment showed
  the automatic run as completed with no findings and the pull request
  carried a thumbs-up reaction dated 07:39:56 UTC; this was observed in the
  session and is no longer visible on GitHub.
- **Limits.** The reviewer gave no reasons, did not say that it agrees with
  the verdict and did not answer the five questions one by one, so the record cannot show which files it read or how
  it weighed `Supports` against `Cannot distinguish`. Its answer is that of a
  pull-request review; the diff of the reviewed commit holds this record, the
  work record and Repository Intelligence output, and not the card, the
  matrix or the brief, which it would have had to open in the repository. The
  result is therefore: a reviewer outside the Claude family was asked about
  the sample and answered that it found no "major issues". It is not a reasoned
  confirmation of the verdict.
- **Timing.** The rule asks for this check before the cluster's verdicts are
  merged. The premise verdict reached `main` on 2026-12-17 (PR #207) without
  it, so this check comes after merge. HUM-3 is a cross-cutting card whose
  `cluster` field is empty; this record takes the hypothesis as the unit of
  the check.
- **Effect.** No verdict, row, direction or strength changes. Whether this
  result is enough for the rule is the maintainer's decision at the
  acceptance of #177.

## Addendum — 2026-12-26, third request

Added after independent review 2 of this record; this section has not been
independently reviewed.

On 2026-12-26 the maintainer chose "Ask Codex once more" on a decision card
about whether the answer above is enough. Two further comments were posted on
pull request #235:

- 08:08:19 UTC: a request for written answers to the five questions as a
  task without file changes. The bot replied at 08:08:25 UTC: "Starting
  coding tasks from PR comments is currently unavailable. To request a code
  review, comment `@codex review`."
- 08:08:38 UTC: a review request that named the files to read, restated the
  five questions as five statements (the premise paragraph claims something
  the brief does not support; the P-2026-12 row should be `Cannot
  distinguish`; `Weak` is the wrong strength; the verdict should be `Open`; a
  rival explanation is handled wrongly or is missing), asked for a finding
  with reasons for each statement the reviewer judges to be the case, and
  said that no finding would be recorded as: the reviewer read these files
  and judges that none of the five statements is the case.

The bot answered at 08:10:20 UTC, in full: "Codex Review: Didn't find any
major issues. Swish!" for reviewed commit `4ac40005c6`, with no inline
comment, and added a thumbs-up reaction at 08:10:24 UTC.

What this adds: asked in a form where disagreement had to be reported as a
finding, the reviewer outside the Claude family reported none. What it does
not add: reasons, or evidence of which files were read. The limits and the
timing stated under *Result* stand, and whether this is enough for the rule
remains the maintainer's decision at the acceptance of #177.
