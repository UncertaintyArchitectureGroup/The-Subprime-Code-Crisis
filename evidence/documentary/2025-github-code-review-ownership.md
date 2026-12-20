+++
source_ids = ["D-2025-11"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-30"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# GitHub: code review as quality gate and ownership, stated by a vendor

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`github-vendor-commentary`); REV-2 `Cannot distinguish` / `Weak` (`github-vendor-commentary`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the live post still shows Elle Shwer and the displayed date 14 July 2025, page metadata modified 2025-07-14 (no later revision), and the three quoted strings checked ("AI changes none of that; it only moves the bottlenecks", "by roughly a third", "PR threads are team classrooms") are present.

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

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate R11 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
Evidence review is **Reviewed brief**; integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new commit
and the review is repeated. The work record keeps a non-`Confirmed` value until
the record-only commit (F-4). See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

Elle Shwer (Senior Product Manager, GitHub),
[*Code review in the age of AI: Why developers will always own the merge button*](https://github.blog/ai-and-ml/generative-ai/code-review-in-the-age-of-ai-why-developers-will-always-own-the-merge-button/),
GitHub Blog, displayed date **14 July 2025**. R0 recorded publish/modify metadata
of 2025-07-14 and that older 2024-dated slugs serve the same page (aliases, not
earlier versions); those two points were not re-checked here.

**D-2025-11; primary documentary source.** A first-party vendor blog post, like
[D-2022-01](2022-github-copilot-productivity-communication.md). It records what
GitHub publicly states about code review; it is not an independent study. Read on
2026-11-29 through WebFetch (helper-model text conversion; quotes confirmed by
exact-string prompts; direct download refused by the egress proxy; no byte-level copy).

## Documentary purpose and scope

Product-team commentary, informed by GitHub's "in-depth interviews" with
developers about their code review practice, on what human review remains for
when AI reviewers are available. It announces Copilot's code-review agent and
closes with a call to action for it. The interviews' number, selection and
method are not stated.

## Documented content (verbatim checks)

- Section heading "What a code review is (still) for", listing that review
  "Catches defects and security issues", maintains code quality, "Shares
  knowledge across the team and maintains consistency with your codebase's
  patterns and standards", and protects long-term maintainability.
- "PR threads are team classrooms".
- The pull request is described as a social contract that "nothing ships until
  a person is willing to own it".
- "AI changes none of that; it only moves the bottlenecks".
- Developers who ran a Copilot review before opening a PR cut back-and-forth
  "by roughly a third". No count, measure or comparison is given for this figure.
- The interview findings are said to inform how GitHub builds Copilot's code
  review features.

## Derived findings

None. The "roughly a third" figure has no stated denominator and is not adopted.

## Source-author interpretation

AI review can remove trivial review work, but human review keeps its quality,
knowledge-sharing and accountability functions, and the human owns the merge.

## Repository interpretation

A dated 2025 vendor statement that review serves both a quality gate and shared
understanding/ownership, applied to AI-assisted development. It matches the
register's two-function definition of Review and is prior art for that framing
(R0: E5 Yes). It supplies no measurement of either function.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-1 | Context | Restates both review functions and a bottleneck shift; no measure of demand, capacity, quality or ownership. |
| REV-2 | Context | Asserts that AI pre-review reduces back-and-forth (unquantified basis) while human ownership remains; vendor claim, not a test of the remedy. |
| HUM-1 | Context | "Team classrooms": review as knowledge transfer; no learning measure. |

**Source hypothesis comparison.** No rival can be discriminated. The interview
basis is unstated; the one number has no method. Strength, if a cluster uses it:
weak context.

## Source strength

- Source kind: grey or vendor literature. A first-party vendor blog post by a
  GitHub product manager, informed by interviews whose number, selection and
  method are not stated (Documentary purpose and scope).
- Design (studies): Not applicable. Product-team commentary; see the
  grey-literature items.
- Selection: Not applicable (grey literature; see "method stated" below).
- Confounding: Not applicable (grey literature; see "method stated" below).
- Measurement validity: Not applicable (grey literature; see "method stated"
  below).
- Precision and reported uncertainty: Not applicable (grey literature; see
  "method stated" below).
- Conflict of interest: Not applicable (grey literature; see "objectivity"
  below).
- Transparency of data, method or code: Not applicable (grey literature; see
  "cites own sources" below).
- Grey literature only:
  - Producer authority and track record: Minor concern. Elle Shwer, Senior
    Product Manager, GitHub, on the GitHub Blog (Citation, version and
    access); a vendor product team, not a research publication. Track record
    is not stated in the post as recorded in this brief.
  - Method stated: Major concern. The post rests on GitHub's "in-depth
    interviews"; their number, selection and method are not stated, and the
    "roughly a third" figure has no count, measure or comparison (Documentary
    purpose and scope; Documented content).
  - Objectivity and conflict of interest: Major concern. GitHub sells Copilot
    code review and the post promotes it, closing with a call to action for
    it; the interview findings inform the product (Documentary purpose and
    scope; Limitations, conflicts and external validity). Product: Copilot
    code review; the P-2024-07 brief records that developers outside the
    programme pay $10 a month for Copilot after a free trial (§2.2), and the
    post itself was not opened on 2026-12-17 (github.blog refused); judgment: a vendor's own post about its own product, as the
    post itself says.
  - Date and currency: Minor concern. Displayed date 14 July 2025; July 2025
    tools (Citation, version and access; Limitations, conflicts and external
    validity).
  - Cites own sources: Major concern. Neither the interviews nor a source for
    the "roughly a third" figure is given (Documented content; Derived
    findings).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; three major concerns (method stated, objectivity,
  cites own sources).

## What the source does not establish

That human review currently delivers defect detection or shared understanding in
any population; that Copilot review reduces review effort; the size of any
bottleneck shift; prevalence of the practices described.

## Limitations, conflicts and external validity

GitHub sells Copilot code review and the post promotes it; the interview findings
inform the product (documented commercial interest, not alleged misconduct).
Qualitative, unspecified sample; one vendor's user base; July 2025 tools.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`github-vendor-commentary`); REV-2 `Cannot distinguish` / `Weak` (`github-vendor-commentary`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

## Repository integration audit

- Source ID and exact version: D-2025-11, live page dated 2025-07-14, read 2026-11-29.
- Search on 2026-11-29: ID, author, title fragments, "merge button", "team
  classrooms", "roughly a third" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`.
  Only R0 review records mention it.
- Trace: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md). No numeric use.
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

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-independent-review.md`.
- Review date: — (pending).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
