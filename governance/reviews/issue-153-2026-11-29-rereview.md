# Issue #153 phase 1, Batch A — repeat independent review after correction round 1

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-flow-a`, head `bf92f4d785942ec38cdc406eb5c49d1a0a977e0d`,
base `origin/main` `1aa652ec77f146437f72c77790d8a02897fbda4b` (the live `main` on GitHub at review time; the head contains it).
Scope: the delta `git diff 8e48c5c bf92f4d` (one commit, 13 files), tested against the
five corrections in the [first review](issue-153-2026-11-29-independent-review.md) of head `8e48c5c`.

This is a pre-merge candidate review. It does not state that anything is merged or
canonical. The review was made before this record existed in the tree. Adding this
record makes Repository Intelligence stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `41ba694`, `8e48c5c` and `bf92f4d`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change or the corrections.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, the same one named in the author's commit trailers and in the first review. The model is the same as the first reviewer's and differs from the author's. This context did not carry over anything from the first review other than its committed record.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs disclosed: (1) the first review record, read to learn the five corrections; (2) the "Correction round 1" section of the implementation record, read to learn what the author says was changed; (3) the launching brief, which listed what to check and said the F-3 maintainer confirmation is being requested separately; (4) the status model and the independent-review playbook. Every finding below rests on originals opened and commands run by this reviewer.
- **Flow reviewed:** Flow A — Add source, correction round 1 for P-2025-10, P-2025-11, P-2024-03 and the F-3 attribution clause with its aligned sentences.
- **Materials independently checked:** the full delta, hunk by hunk; the current text of the three changed evidence sections; `TERMINOLOGY_AND_ATTRIBUTION.md`, prior-statements paragraph; the `CHANGELOG.md` F-3 bullet; the implementation record's F-3 text and correction round; the F-3 sentence in the briefs for S-2023-01, P-2025-11, S-2025-06, S-2025-07, P-2025-10 and P-2024-02; the `governance/memory.md` #153 line; the work record; the brief front matter and registry rows for state and date.
- **Originals opened by the reviewer (exact version and location; unopened originals):** see [Originals opened](#originals-opened). Opened in this review: DORA 2025 report PDF (v. 2025.2) pp. 38–42 and pp. 50–52 as far as the conversion goes; the DORA 2025 announcement post; the Faros report page; Cihan et al. arXiv v2 PDF, §IV-B and abstract. Not reopened in this review: the originals for D-2025-11, P-2025-12, S-2023-01, S-2025-06, S-2025-07, the DORA companion post, and every part of the four reopened sources that the delta does not touch. Those rest on the first review.
- **Numbers recomputed (script or method; where not possible, why):** The delta adds no derived number. It restates source figures (21%, 98%, 91%, 9%, 47%, 154%; 23 and 22), each checked as an exact string against the original. Nothing was recomputable, and nothing needed to be.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for the changed card rows of P-2025-10 (H0-B, DEP-1 / OPS-1, ALT-1, the remedy row) and the changed repository-interpretation paragraph. No other card row changed.
- **Outcome:** `Confirmed`
- **Discrepancies found:** No material discrepancy. Five non-material observations are listed under [Observations](#observations); the first is a page locator.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** (1) The maintainer's confirmation of the F-3 edit to `TERMINOLOGY_AND_ATTRIBUTION.md`, an attribution surface, is still not recorded in the tree. The launching brief says it is being asked of the maintainer separately. It is a pending human decision, not a correction: the text itself is accurate. (2) Judgment call 3 from the first review (P-2025-10 as `Reviewed brief` with the methodology chapter unread) remains the maintainer's scope decision.
- **Review date:** 2026-11-29.

## What the outcome covers

`Confirmed` in this record applies to the delta `8e48c5c..bf92f4d`: the five
corrections are made as required, the changed text matches the originals, and
nothing else changed.

Together with the first review, the coverage of the full change from `origin/main`
(`1aa652e`) to `bf92f4d` is as follows.

- The first review examined the whole change at `8e48c5c`, opened the originals for all nine sources and found five defects and nothing else material. It said the repeat review could be limited to the delta if the delta was limited to the corrections.
- This review finds the delta limited to those corrections, plus the committed first-review record, the implementation-record round, the `governance/memory.md` line and regenerated Repository Intelligence.
- The two reviews together therefore cover every line of `git diff origin/main bf92f4d`, and no correction from either remains open. On that basis independent review is `Confirmed` for head `bf92f4d`, including the proposed state `Integration audit = Verified` and `Last verified` 2026-11-29 for the eight sources D-2025-11, P-2024-03, P-2025-10, P-2025-11, P-2025-12, S-2023-01, S-2025-06 and S-2025-07.
- `Last verified` 2026-11-29 stands: the confirming review is dated 2026-11-29, the date in the head.
- P-2024-02 is not covered by any verification. Its state `Brief in progress` / `Not started` / `—` is correct and unchanged.

Limits of this coverage, stated so that it is not read as more than it is:

1. It is a two-part confirmation, not one review of the whole change by one context. For the five sources the delta does not touch in substance (D-2025-11, P-2025-12, S-2023-01, S-2025-06, S-2025-07) and for the untouched parts of the other three, this reviewer did not reopen the originals and relies on the first review's record.
2. Both reviews share the first review's access limits: seven of the nine originals were read through a text conversion answered by a helper model, not byte-compared; figures were not inspected; the DORA 2025 report is read only to the top of p. 52; the Faros full report and the published versions of the two papers were not opened.
3. The state stands only under the remaining [same-PR conditions](../status-model.md#same-pr-final-verification): the only later commit is the record-only commit (this record, the work record's `independent_review` value, regenerated Repository Intelligence), `main` is still `1aa652e` at merge, and the PR is merged with a merge commit. Any other change needs a repeated review.
4. `Confirmed` is the independent-review outcome only. `AGENTS.md` ("Completion and verification gates") also requires that no unresolved human decision remains before a source is marked `Verified`. The maintainer's confirmation of the F-3 edit is such a decision and is open at this head. The F-3 text is accurate, and the first review found its classification as synchronization of approved wording defensible, but the author asked for the maintainer's confirmation and `AGENTS.md` says an uncertain classification is treated as substantive. The `Verified` state for the five proposed sources that list `TERMINOLOGY_AND_ATTRIBUTION.md` under `Current use` (S-2023-01, P-2025-10, P-2025-11, S-2025-06, S-2025-07) should therefore not be merged until that confirmation is recorded (on #153 or the PR, which needs no tree change). If the maintainer declines or changes the clause, the tree changes and the review is repeated.

## Originals opened

Direct `curl` reached only `cloud.google.com`. The other originals were read through
WebFetch (text conversion answered by a helper model that quotes at most about 125
characters). For those, "confirmed" means an exact-string or positional question
against the conversion, not a byte comparison.

| Item | Version and location opened | How | Result |
| --- | --- | --- | --- |
| 1 | DORA 2025 report PDF, v. 2025.2, pp. 38–42 | WebFetch, three passes at offsets 0, 70,000 and 80,000 | The sentence with "an increase in change volume without a corresponding set of evolved guardrails, roles, and "golden paths"" sits in the **Friction** subsection, before the page-40 footer. It ends "could increase verification and coordination costs", is introduced by "For example," as a systemic explanation of AI adoption's lack of relationship with friction, and does not mention instability. The same passage says inefficient processes "could negate that benefit". The next sentence is "However, we don't believe the story of friction is purely systemic." "Change volume" occurs once in the text read, here. The heading "Software delivery instability" follows the page-40 footer. The instability association is stated on pp. 38, 39 and 41, and the passage before the page-42 footer says the survey data cannot explain why instability did not change. |
| 1 | DORA 2025 announcement post, `cloud.google.com`, fetched 2026-11-29 | Raw HTML, reviewer script (tags stripped, entities decoded, whitespace normalized) | "Without robust control systems, like strong automated testing, mature version control practices, and fast feedback loops, an increase in change volume leads to instability." found byte-level, directly after "AI accelerates software development, but that acceleration can expose weaknesses downstream.", also found byte-level. |
| 2 | Same PDF, pp. 50–52 (conversion ends in a chart on p. 52) | WebFetch, three passes at offsets 85,000, 90,000 and 100,000 | p. 50: "The seven AI capabilities in this inaugural model are shown to amplify the benefits of AI adoption." p. 51: the "Clear and communicated AI stance" section and Figures 31 and 32, captioned as that stance moderating AI's impact on individual effectiveness and determining its impact on organizational performance. After the page-51 footer: "With a high degree of certainty, we found that AI adoption's positive benefits depend on …" and a three-item list (individual effectiveness, organizational performance, friction). No moderation result for platforms, small batches or version control appears in the text read; they occur only in the list of seven and the model graphic. |
| 3 | faros.ai report page, 23 July 2025 | WebFetch, two passes | "Developers on teams with high AI adoption complete 21% more tasks and merge 98% more pull requests" and "PR review time increases 91%" confirmed; on the page they are two clauses of one sentence joined by ", but". Under "#2 Engineers juggle more workstreams per day": "Developers on teams with high AI adoption touch 9% more tasks and 47% more pull requests per day." "AI adoption is consistently associated with a 9% increase in bugs per developer and a 154% increase in average PR size" and "we observed no significant correlation between AI adoption and improvements at the company level" confirmed. Neither "per team" nor "per developer" is attached to the 21%, 98%, 91%, 9% or 47% figures. Method summary: "For each team, we calculated the percent change in metric values between the two quarters with the lowest AI adoption and the two quarters with the highest". |
| 4 | Cihan et al., arXiv:2412.18531v2 PDF | WebFetch | §IV-B: "We received 23 responses, with 22 respondents consenting to be involved in published results." Abstract: a survey of 22 practitioners. |

## Per-correction findings

| # | Correction | Delta | Verdict |
| --- | --- | --- | --- |
| 1 | P-2025-10, p. 40 bullet | The bullet now places the phrase in the Friction subsection, gives its ending ("could increase verification and coordination costs"), the following sentence, and labels it DORA's conjecture about friction and context for REV-1 only. A separate bullet quotes the change-volume-to-instability sentence from the announcement post and says the report's instability discussion does not use it. The repository-interpretation paragraph and the H0-B and DEP-1 / OPS-1 rows now cite pp. 38–42 and p. 3 and attribute the change-volume explanation to the post. Directions unchanged. | Made as required. Matches the originals. "Which may cancel individual gains" is a fair paraphrase of "could negate that benefit". |
| 2 | P-2025-10, ALT-1 and remedy rows | ALT-1 is `Context`; it says only the AI-stance capability has a moderation result in the pages read, that platforms, small batches and version control rest on the two posts and the p. 50 summary sentence, and that no direction is assigned until the chapter is read. The remedy row is reworded the same way. | Made as required. The p. 50 quote is exact. See observation 1 on the "(p. 51)" locator. |
| 3 | P-2025-11, directly observed findings | "(per team)" and "(per developer)" are gone. The page's own sentences are quoted; the 47% is stated as pull requests touched, a measure of context switching, not produced; the comparison rule is attributed to the method summary. Card rows unchanged. | Made as required. Every quoted string is on the page. See observation 2. |
| 4 | P-2024-03, survey count | "22 respondents used: 23 responses received, one without consent to inclusion in published results, §IV-B; the abstract says 22". | Made as required. Matches §IV-B and the abstract. |
| 5 | F-3 sentence and aligned text | `TERMINOLOGY_AND_ATTRIBUTION.md` now reads: "These are search results, not empirical evidence for the thesis. They are cited from the R0 record; five were registered in #153 with reviewed evidence briefs in the [Source Registry](evidence/SOURCES.md) (S-2023-01, P-2025-11, S-2025-06, S-2025-07, P-2025-10), and the DORA 2024 report (P-2024-02) is registered with its brief in progress." | Accurate and grammatical. The five IDs are `Reviewed brief` in the registry; P-2024-02 is `Brief in progress`; the link resolves from the repository root. The sentence no longer reads as a complete list that omits P-2024-02. It adds no term, claim, number or organization. The `CHANGELOG.md` bullet, the implementation record's F-3 text and the sentence in the five briefs and in the P-2024-02 brief say the same thing. `Current use` sets are unchanged. |

**`governance/memory.md`.** The #153 line now says the eight are `Reviewed brief`
with proposed `Verified / 2026-11-29` on the verification-proposal head, that the
first review returned `Corrections required`, that corrections were applied in
round 1 and that the repeat review is pending. That is accurate at `bf92f4d`. It
answers the first review's observation 7. See observation 4.

## Nothing else changed

`git diff --name-only 8e48c5c bf92f4d` lists 13 files:

- five-item corrections: `evidence/primary/2025-dora-ai-assisted-development.md`, `evidence/primary/2025-faros-ai-productivity-paradox.md`, `evidence/primary/2024-cihan-automated-code-review.md`, `TERMINOLOGY_AND_ATTRIBUTION.md`;
- alignment for correction 5: `CHANGELOG.md` (one bullet), and one sentence each in the briefs for P-2024-02, S-2023-01, S-2025-06 and S-2025-07 (P-2025-10 and P-2025-11 carry theirs in the files above);
- records: the first-review record (added, 274 lines), the implementation record (F-3 note and "Correction round 1"), `governance/memory.md` (one line), `governance/repository-intelligence/agent-context.json` (digests for the changed files and one new entry for the first-review record).

Every hunk was read. No hunk falls outside the five corrections and the named
records. `git diff 8e48c5c bf92f4d -- evidence/SOURCES.md REFERENCES.md
governance/work-records report protocols README.md` is empty. No brief front
matter, registry row, state, date, card direction other than ALT-1, `Current use`
set, bibliography entry or work-record value changed. The briefs for D-2025-11
and P-2025-12 are byte-identical to `8e48c5c`. The first review's observations
1–6 and 8 are not applied, as the implementation record says; they were not
required.

This reviewer cannot compare the committed first-review record with the copy the
first reviewer wrote, since that copy was never committed separately. The
implementation record says it is committed unchanged; its content is consistent
with the corrections applied.

## Checks run

All commands ran at head `bf92f4d` with `PYTHONDONTWRITEBYTECODE=1`. The working
tree was clean before the review and holds only this record after it. Tracked
bytecode: 0.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `bf92f4d`; stale once this record is added |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, the expected one: Verified transition for the eight IDs requires work record `independent_review = "Confirmed"` |
| Main-policy gate: `git archive origin/main` unpacked in a scratch directory, its `tools.repository_gate` run with the candidate as `--candidate-root` and `--repo` | Same single expected failure |
| `gh api …/branches/main` | `main` is `1aa652e`; the head contains it |

## Corrections required

None.

## Observations

These are not required corrections. None changes a finding, a direction or a
state.

1. **P-2025-10, "(p. 51)" and "ends inside p. 51".** In the conversion, the page-51 footer is followed by the sentence "With a high degree of certainty, we found that AI adoption's positive benefits depend on …" and the three-item list. Footers close their page in this conversion (the Friction text precedes the page-40 footer and the instability heading follows it), so that verbal statement of the AI-stance result is at the top of p. 52, and the conversion ends inside p. 52, not p. 51. Page 51 itself carries Figures 31 and 32, whose captions state the moderation, so "(p. 51)" is not wrong, but "pp. 51–52 (Figures 31–32 on p. 51; text at the top of p. 52)" would be the exact locator, and the access boundary would read "ends at the top of p. 52". The substance, that only the AI-stance capability has a moderation result in the text read, is confirmed. This reviewer could not check the position against the PDF itself.
2. **P-2025-11, 91%.** On the page, "PR review time increases 91%" is the second clause of the sentence that begins "Developers on teams with high AI adoption complete 21% more tasks …", joined by ", but". The brief quotes the two clauses separately and says the page gives no unit or subject for the 91% beyond this. Both quotes are exact; the brief could say they are one sentence.
3. **P-2024-03, layout.** The corrected paragraph has one long unwrapped line ("Comparison: closure time …"). Cosmetic.
4. **Text that goes out of date with this record.** (a) `governance/memory.md` says "repeat review pending". (b) The eight briefs' status paragraph says "No independent review has taken place yet" and describes the state as a proposal; that paragraph was accepted by the first review as the same-PR rule's required form, and it understates the review state, it does not overstate it. The record-only commit may change only the review record, the work record's `independent_review` value and Repository Intelligence, so neither (a) nor (b) can be updated in this PR without a repeated review. Update both at the next handoff or the next change to those files, under whatever reset rule then applies.
5. **F-3 maintainer confirmation.** Still not recorded in the tree; listed above as a pending human decision. If the maintainer declines the clause, reverting it is a change to an attribution surface that six briefs list under `Current use`, and it needs a new commit and a repeated review.

## After this record

This reviewer did not change the work record; it still says
`independent_review = "Corrections required"`. Under the same-PR rule the next
commit is the record-only commit: add this record, set the work record's
`independent_review` to `Confirmed`, regenerate Repository Intelligence, and
nothing else. Then rerun every required check on the final head, confirm with
`git diff --name-only bf92f4d HEAD` that the diff holds only those three items,
confirm `main` is still `1aa652e`, and merge with a merge commit. This record does
not state that any of that has happened. This reviewer did not commit, push or
post.
