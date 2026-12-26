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
matrices. Every author, rater and reviewer of HUM-3 so far is a Claude-family
model. On 2026-12-26 the maintainer chose "Wait for Codex" on a decision card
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
  rules, and to say explicitly whether it agrees with the verdict.
- **What it answered:** the first run ended with a thumbs-up reaction and no
  text (the review's own notice says this means no findings). The second run
  took about two minutes forty seconds and answered, in full: "Codex Review:
  Didn't find any major issues. Another round soon, please!" for reviewed
  commit `8fd8d62081`. It left no inline comment.
- **Limits.** The reviewer gave no reasons and did not answer the five
  questions one by one, so the record cannot show which files it read or how
  it weighed `Supports` against `Cannot distinguish`. Its answer is that of a
  pull-request review; the diff of the reviewed commit holds this record and
  not the card, the matrix or the brief, which it had to open in the
  repository. The result is therefore: a reviewer outside the Claude family
  was asked about the sample and raised no objection. It is not a reasoned
  confirmation of the verdict.
- **Effect.** No verdict, row, direction or strength changes. Whether this
  result is enough for the rule is the maintainer's decision at the
  acceptance of #177.
