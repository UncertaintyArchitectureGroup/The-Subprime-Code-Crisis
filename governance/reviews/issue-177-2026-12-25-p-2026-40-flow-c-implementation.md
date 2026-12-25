# Issue #177 (HUM-3): P-2026-40, Flow C for the journal version — implementation record

Date: 2026-12-25. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-177-p-2026-40-flow-c`, from `main` at `a3e9d49`.
Primary flow: Flow C (changed source) for P-2026-40 under `governance/status-model.md`.

This is the author's record. The brief was rewritten by a `source-reviewer`
session on Claude Opus 5.6 (`claude-opus-5-6`); the registry row, the index
line, the bibliography entry, the state fields and sentences of the brief, the
records and this text are by the calling session (Claude Fable 5.2,
`claude-fable-5-2`). It is not an independent review.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Roles: `source-reviewer` (`claude-opus-5-6`) for the brief; the calling
  session (`claude-fable-5-2`) for the shared files and records. The reviewer
  runs on a model that wrote neither.
- Maintainer approval: the maintainer approved #177 with its plan. On
  2026-12-25, asked on a decision card whether to close the intake step with
  P-2026-40 unverified or to supply the journal version, the maintainer asked
  for the link and uploaded a copy of the journal article in the project
  thread.
- Files in scope: the brief of P-2026-40; its row in `evidence/SOURCES.md`; its
  line in `evidence/primary/README.md`; its entry in `REFERENCES.md`;
  `CHANGELOG.md`; `governance/memory.md`; this record; the review records; the
  work record; RI output.
- Evidence review required: yes, a complete re-review against the journal
  version. Integration audit: yes; see the trace below.
- Substantive-change discussion: not triggered; no rule changes.

## Trigger and versions

The brief of 2026-12-24 was written from arXiv v1 (18 July 2024) and recorded
that a later version, listed in the ASE 2025 Journal-First track, had not been
opened. The journal version is Grandel, Andersen, Huang and Leach, *ComCat:
Expertise-Guided Context Generation to Enhance Code Comprehension*, ACM
Transactions on Software Engineering and Methodology 35(3), Article 82,
published 13 February 2026, https://doi.org/10.1145/3742475.

The copy read is a print to PDF of the article's full-text HTML page, made by
the maintainer on 2026-12-25 (SHA-256
`bb0a231a149162158c8de9774527c986c35d495082d946368603b8272c18bb58`). It is not
the publisher's PDF and is kept outside the repository. `dl.acm.org` and
`doi.org` are refused by the session proxy and were not requested. The copy
has the abstract, sections 1 to 7, Tables 1 to 6, Figure 1, the captions, the
footnotes and both appendices. It does not render Figures 2, 3, A1 and A2, and
does not expand the reference list after the fourth entry, the author
information or the publication history. The brief records the Figure 3 values
as not readable. No funding statement, conflict statement or statement of peer
review is in the copy; the brief calls the source a journal article and claims
no more.

## What changed

- **The brief** is rewritten so that every finding, interpretation, hypothesis
  judgment and strength mark rests on the journal version. The state section of
  2026-12-24 and the record of the reviews of the earlier text are kept as
  history. A new section lists the differences between the versions with both
  locators.
- **Main differences.** The comprehension experiment has 54 participants in two
  trials where v1 had 30; the second trial (24 professionals) adds a plain
  ChatGPT arm. Overall correct answers are 84.7% against 71.4% (v1: 83.88%
  against 71.90%). Two results change in substance: for code writing v1
  detected no difference (p=0.097) and the journal version reports 85.9%
  against 67.2%, p < 0.001; for debugging v1 had equal averages and the journal
  version reports 82.8% against 75.8%, p = 0.041. For students alone no
  difference is detected in either. No difference is detected in time (p =
  0.15). The journal version does not mention the preprint or explain the
  changes.
- **Registry row, index line and bibliography entry** name the journal version;
  the row carries its numbers, and the index line and the entry summarise its
  results. The row and the entry keep the preprint as the earlier version.
- **States.** Because the cited version in the registry changes, the row and
  the brief's front matter are `Needs re-review` / `Needs re-verification` /
  `—` (`AGENTS.md`, *Canonical source state model*; the evidence-state gate
  rejects any other state in a change that alters the source cell). The
  source-reviewer session had written `Reviewed brief` / `In progress`, as the
  calling session had asked, and pointed out that the gate would reject it; the
  calling session set the reset states and rewrote the brief's *States*
  paragraph and three sentences of its location and audit sections.
  `Reviewed brief` and `Verified` are for a following change.

## HUM-3

The brief finds no `Supports` and no `Weakens` for any part of HUM-3. No
matrix row, strength or verdict changes here: the source is not `Verified` and
is cited in no matrix. Whether it becomes a row is decided after verification.

## Integration audit trace (2026-12-25, final tree)

Search for `P-2026-40` and `Grandel` over the tracked text files:

| Location | Kind | Action |
| --- | --- | --- |
| `evidence/SOURCES.md` | registry row | replaced (journal version, reset states) |
| `evidence/primary/README.md` | index line | replaced |
| `REFERENCES.md` | bibliography entry | replaced |
| `research/hypotheses/HUM-3/card.md` and the generated register | says only that P-2026-40 is not a row because it is not `Verified` | still true; unchanged |
| `CHANGELOG.md`, `governance/memory.md` | dated history | earlier entries unchanged; new entries added |
| Records under `governance/reviews/` and `governance/work-records/`, Candidate Register files | merged records | unchanged |

No report chapter, README, map or protocol uses the source. Protocol outcome:
no protocol change.

## Corrections after independent review 1

[Review 1](issue-177-2026-12-25-p-2026-40-flow-c-review-1.md) (2026-12-25,
`claude-sonnet-5-6`, head `167ff1e`, both originals opened) returned
`Corrections required`. It found the headline numbers, the tables, the
bibliographic facts, the hypothesis judgments, the strength marks, the reset
states and the integration trace to hold, and eight material findings: seven
in the brief, covering eight sentences (findings 1 to 7: the titles said to match; "every
result" said to change; time listed as not measured; a statement about shares
by task that was too broad; a conclusion drawn from an untested comparison; the
named test extended to results it does not cover; "no AI produced the code"
stated as fact, in two places) and one sentence of this record (finding 8).
All eight are applied with the reviewer's replacement text, each checked
against the journal text first. Of its five non-material points, N2, N3 and N4
(brief) and N5 (work record) are applied; N1, a non-material addition, is not applied. Its counts
do follow from balanced assignment (§5.1) and three debugging questions per
person (a number the paper does not print): at most 24 answers with plain
ChatGPT comments (trial 2) and at most 69 with the pipeline's (45 in trial 1, 24
in trial 2). No number, hypothesis judgment, strength mark or state changed.

## Corrections after independent review 2

[Review 2](issue-177-2026-12-25-p-2026-40-flow-c-review-2.md) (2026-12-25,
`claude-sonnet-5-6`, head `2f34502`, a check of the corrections after review 1)
returned `Corrections required`. It found findings 1 to 8 and N2 to N5 of
review 1 applied exactly and true against the journal text, and one material
defect: the reason the author had recorded for not applying N1, in the brief
and in this record, was not accurate, because the answer counts can be derived
from the paper's balanced assignment. Both sentences are replaced with the
reviewer's text, and its three wording points for the brief (a to c) are
applied. No number, hypothesis judgment, strength mark or state changed.

This was the second `Corrections required` on this change, so under the round
limit of `governance/independent-review.md` the maintainer decided how to
proceed: on a decision card posted in the project thread, the maintainer chose
"Fix and open the PR" on 2026-12-25. The correction above is therefore applied
without a further independent check, and the recorded review outcome of this
change stays `Corrections required`. That is a recorded limit of this change:
the two replaced sentences and the three wording points applied after review 2
have not been independently checked. The change that later sets
`Reviewed brief` and proposes `Verified` needs its own confirming review.

## Checks

`python3 tools/claim_check.py` on the brief against the journal text (quotes 61
found, 3 not found; the three are preprint quotes in the differences section,
found in the v1 text) and against the v1 text; `python3 -m tools.repository_validator`;
`python3 -m tools.evidence_state_check`; RI `build` and `verify`; the
Repository Gate against `origin/main`; the unit tests. Results are in the PR.

## Open items for the maintainer (none blocks this PR)

1. The publisher's PDF would settle what the HTML print does not show: Figures
   2 and 3, the publication history, any funding or conflict statement.
2. After merge: the change that sets `Reviewed brief` and proposes `Verified`,
   and the decision whether P-2026-40 becomes a row of the HUM-3 remedy matrix.
3. No reviewer is outside the Claude family.
