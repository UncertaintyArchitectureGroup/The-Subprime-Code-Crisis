# Issue #146 (C1) — repeat independent review of the correction-round-1 head

Date: 2026-11-29. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)
(sub-issues #92, #93, #94). Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-146-c1-matrices`, head `a8cd7dd8a84be34088e9b5472a049944dfd1048f`,
base `origin/main` `abd9428b9b80c52cb8077c7ac8f01e394a493ee2` (`git fetch origin` and
`git ls-remote origin refs/heads/main` returned this commit at review time; the head
contains it and is 0 commits behind). The branch is not on the remote and no PR
exists yet; the review was made on the local head.

**Scope of this record.** The delta `git diff 7b45e1e a8cd7dd` (12 files), checked
against the eight numbered findings of the
[first review](issue-146-2026-11-29-c1-independent-review.md); the state of the
eight sources that still carry a proposed `Verified` / 2026-11-29; and a brief scan
of `git diff abd9428 a8cd7dd` (34 files) for anything the first review missed.
Matrix rows and sentences that did not change between `7b45e1e` and `a8cd7dd` were
reviewed in the first record and are not reviewed again here, except where stated.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. Adding this record makes Repository
Intelligence stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `671a70f`, `7b45e1e` and `a8cd7dd`.
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change or the corrections.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, which is also named in the author's commit trailers. The model differs from the author's. The first review was written by the same model as this reviewer in another context; this reviewer did not see that context.
- **Access to the author's notes or session:** None. Inputs: (1) the launching brief, which named the head, the delta, the points to examine and the checks to run; (2) the committed first review record; (3) the committed implementation record, including "Correction round 1"; (4) the #153 Batch B repeat-review record, read for the record shape.
- **Flow reviewed:** Flow D (changed repository use, per-cluster rule, same-PR final verification proposed for eight sources, reset for seventeen); Flow C for P-2026-04; hypothesis evaluation method for the verdicts. Delta review of the corrections.
- **Materials independently checked:** `AGENTS.md` (constitution, source state model, flow table, completion gates, escalation); `governance/status-model.md`; the integration-audit completion checklist; the evidence-matrix rule in `governance/hypothesis-evaluation.md`; every hunk of the delta outside the regenerated Repository Intelligence context; the implementation record at the head in full; registry rows and brief front matter of the nine register sources; every Chen–Stratton mention in the register, `README.md`, `report/01`, `report/02` and `REFERENCES.md`; existing `Needs re-review` sources as precedent.
- **Originals opened by the reviewer:** see [Originals opened](#originals-opened). Not reached: the 4 August 2026 edition of P-2026-04 (no longer served); the review-process section of its 19 November edition; versions 2 and 3 of arXiv 2503.14499; the last 19,578 characters of the v4 HTML conversion.
- **Numbers recomputed:** the matrices were parsed by script (7 labels, 60 rows, 26 distinct Source IDs; 18 / 4 / 6 / 15 / 11 / 3 / 3). The interval +0.31 to +6.59 days was checked against the brief (it is printed there) and against the first review's recomputation. No other number changed in the delta.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for the one changed part (REV-1 review-process component) and the one changed row (P-2026-13 in REV-2).
- **Outcome:** `Corrections required`
- **Discrepancies found:** All eight findings of the first review are resolved. One new finding decides the outcome (N-1): P-2025-02, one of the eight sources proposed `Verified`, has three later arXiv versions that the registry and brief do not record. Two minor new findings (N-2, N-3) can be fixed in the same commit.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** Yes, one. How to treat P-2025-02 given arXiv v2 to v4 (Flow C re-review, or a dated decision that the pinned v1 object stands with the later versions recorded). `AGENTS.md` makes escalation mandatory for a superseded source. The escalation of P-2026-04 should also be visible on #146 (observation 1).
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the head `a8cd7dd` as a whole. Under the
[same-PR rule](../status-model.md#same-pr-final-verification), condition 2, a
proposed `Verified` state that the review does not confirm is changed in a new
commit and the review is repeated on the new head. This is not a partial
confirmation; no source is `Confirmed` by this record.

| Item | Result on this head |
| --- | --- |
| First-review findings 1 to 8 | All resolved |
| REV-1 (review-process component) `Provisional support` | Consistent everywhere; rationale matches the evidence |
| P-2026-04 under Flow C | Correct in registry and brief; register marks the August figures; no new-edition figure used |
| P-2025-02 proposed `Verified` | Cannot stand on this head (N-1) |
| P-2023-01, P-2025-01, P-2025-03, P-2026-01, P-2026-02, P-2026-03, P-2026-05 proposed `Verified` | No discrepancy found; versions current; confirmable on a corrected head |
| Seventeen `Needs re-verification` / — | Unchanged and correct |

## Originals opened

Read through WebFetch (page or PDF converted to text, answered by a helper model
that quotes only short strings). "Confirmed" means an exact-string or
exact-field question against that conversion.

| Source | Opened | Result |
| --- | --- | --- |
| P-2026-04 Chen–Stratton | `https://fion.ac/jellyfish.pdf` | Confirmed again: "Current: November 19, 2026", "First: January 7, 2026"; "445 million work events of 720,542 workers across 655 firms, from January 2021 to August 2026"; "35.7% for pull requests opened"; "13.7% on issues and 18.0% on epics"; submission-to-merge time "increases by 56.1%". These match the brief's dated note. None of them appears in a matrix row, sentence or verdict. |
| P-2026-12 He et al. | arXiv HTML v3 | Confirmed: "Trends in review supply across the organization form a single time series, so we report them descriptively rather than model them"; "PR volume grew 3.1× over the early-2025 baseline (Figure 4), while the pool of developers acting as reviewers grew only 1.5×, so the load per reviewer roughly doubled (2.0×)"; Figure 4 baseline January–April 2025. The helper located the "descriptively" sentence in §III-C (analysis approach), not §IV-C (N-3). |
| P-2026-16 Linux Foundation | report PDF | Confirmed: "of the 234 contributors and/or maintainers surveyed, 206 identify as contributors and 134 as maintainers"; "Q39 x Q28 x Q29. Number of respondents = 174."; "64% of maintainers on these projects report extended review periods". |
| P-2023-01 Peng et al. | arXiv abstract page, no version suffix | Only v1 (13 February 2023) exists: the reviewed version. |
| P-2025-01 METR 2025 | arXiv abstract page, no version suffix | v1 12 July 2025, v2 25 July 2025; latest is v2: the reviewed version. "increases completion time by 19%". |
| P-2026-03 METR update | `metr.org/blog/2026-02-24-uplift-update/` | Dated February 24, 2026; no revision note; −18% (−38% to +9%) and −4% (−15% to +9%), as the brief and register (comparison C5) have them. |
| P-2025-02 METR horizon | arXiv abstract pages without suffix and `v4`; HTML v4, first 100,000 characters | **Later versions exist:** v1 18 March 2025, v2 30 March 2025, v3 25 February 2026 (file size 27,258 KB to 6,625 KB), v4 10 July 2026 (Chris Painter added as author). In v4 the "Time to score" paragraph is in Appendix C.2 (the brief cites v1 Appendix B2): contractors 8 minutes and maintainers 3.5 minutes per run, "all issues being faster to score than to complete". See N-1. |

Not opened in this repeat review: P-2025-03, P-2026-01, P-2026-02 and P-2026-05,
whose current versions the first review checked today; P-2025-11, P-2026-08 and
P-2024-03, whose sentences did not change.

## Per-finding resolution

| # | Finding | Result | Basis |
| --- | --- | --- | --- |
| 1 | Chen–Stratton has a newer edition | **Resolved** | Registry row: citation names the 4 August edition as reviewed and the 19 November edition as not yet reviewed; `Needs re-review` / `Needs re-verification` / —. Brief front matter the same; `evidence_state_check` and the transition gate pass. The brief's proposal section is replaced by a dated Flow C note that withdraws the `Verified` proposal and the "unchanged" statement. Register: E-CHEN-STRATTON has an edition note; the COD-1, REV-1 process and REV-2 sentences each name the 4 August edition as superseded pending re-review. The four P-2026-04 matrix rows are kept; the matrix rule requires a registered Source ID, not a `Verified` one. No verdict is raised on the source. The follow-up (re-review, then re-audit of `README.md`, `report/01`, `report/02`, E-CHEN-STRATTON, comparison C2, the #146 rows and `REFERENCES.md`) is recorded in the brief and the implementation record. |
| 2 | REV-1 upgrade scoped beyond two families | **Resolved** | `Provisional support` in the assessment opening, the process paragraph, the matrix label, *Assessment history*, `CHANGELOG.md`, `governance/memory.md`, the implementation record (verdict table, verdicts considered) and the work record. No `Plausible — triangulated` remains for any COD, REV or TST part. The paragraph says: elapsed time is the only measure both moderate families share; per-reviewer load is He et al. alone; Chen–Stratton's share of workers reviewing "measures participation, not load per reviewer"; pre-period estimates below zero on the merge-latency, change-request and participation plots, no pretrend test reported (brief, "Material visual diagnostic"); +3.45 days with "approximate 95% interval +0.31 to +6.59 days, as the brief records it" (brief, derived-interval line); "an association, not a volume-linked or causal relation". The weakening condition no longer names per-reviewer load. |
| 3 | He et al. load and coverage figures attributed to the wrong design | **Resolved** | Register: "staggered difference-in-differences" removed; Table IV described as a per-PR regression on a non-randomized label; the 3.1× / 1.5× / 2.0× and 39% → 21% figures labelled descriptive organization-level series over a January–April 2025 baseline, with the authors' words; PR volume stated as total volume. The brief gains a dated design note with the same content, and reads its "moderate" strength note as resting on Table IV. Quote and figures confirmed against v3 by this reviewer. Locator: N-3. |
| 4 | Open maintainer decision | **Resolved** | Every verdict in the three cards is the one held before #146, so no verdict change awaits approval. The implementation record no longer leaves the REV-1 upgrade, the REV-2 split or the 2026-11-30 date to the maintainer; the checklist says no human decision is pending for REV-1 or REV-2; the register says a split REV-2 verdict "is a possible future refinement, not a pending decision". The work record states the same. See observation 1 on the term "PR owner". |
| 5 | P-2026-13 strength in REV-2 | **Resolved** | `Weakens` / `Weak` in the register matrix, in both row lists of the brief and in the trace row; the prose says "a controlled single-function task, so weak for production review". |
| 6 | "GitHub's unquantified claim" | **Resolved** | Now `GitHub's "roughly a third" claim, which has no stated basis`; trace row updated. |
| 7 | R-3 denominator | **Resolved** | R-3 and the P-2026-16 trace row give 134 maintainers and 206 contributors among 234 and say 174 is a cross-tabulation count above 134, unexplained. The brief gains a dated denominator note. Counts and note text confirmed against the report. The register sentence is unchanged, as allowed. |
| 8 | "What changed" contradicts the head | **Resolved** | Opening lines and "What changed" describe the head after round 1 and list the registry, the 26 briefs, the changelog, the handoff line, the work record, the first review record and the regenerated context. Compared with `git diff --stat abd9428 a8cd7dd`: 34 files, all accounted for. One stale count remains elsewhere in the record (N-2). |

## P-2026-04: are the untouched uses acceptable?

Yes, in this PR. Reasons:

- Flow C requires an immediate reset of both states and `Last verified`, the new
  version recorded, version history preserved, and then a complete re-review and
  re-audit. It does not require removing or rewriting existing uses before the
  re-review. Rewriting them now, from an unread edition, would itself be an
  unsupported change.
- The registry is the canonical state record, and it now shows the non-`Verified`
  state for all five `Current use` paths.
- Precedent on `main`: M-1984-01, D-2025-05, D-2025-06, D-2026-04 and S-2025-01
  are `Needs re-review` / `Needs re-verification` with live uses in `README.md`
  and other files.
- The other uses name the edition: `report/01` ("4 August 2026", "August 2026
  working paper"), `report/02` ("August 2026"), `README.md` Evidence Map
  ("August 2026"), `REFERENCES.md` ("4 August 2026"). They describe the reviewed
  edition accurately. One sentence carries no date: `README.md` line 19 ("about
  49% longer elapsed time from PR submission to merge"). It links to the brief,
  whose first section now states the Flow C state. That sentence should be first
  in the re-audit.
- The follow-up is recorded, but only in the brief and the implementation
  record. It needs an owner in the issue tracker before #146 closes (observation 1).

## New findings

1. **N-1 — P-2025-02 (METR task horizon) has later arXiv versions that the repository does not record; its `Verified` proposal cannot be confirmed.**
   *Location:* `evidence/SOURCES.md` row P-2025-02 ("arXiv v1 (18 March 2025)"); `evidence/primary/2025-metr-task-horizon.md`, "Cluster-end Flow D proposal" ("Source, version and findings are unchanged") and "Identity, original and publication status"; implementation record checklist ("source versions unchanged from the reviewed briefs").
   *Problem:* arXiv lists v2 (30 March 2025), v3 (25 February 2026, a much smaller file) and v4 (10 July 2026, an added author). The brief pins v1, calls it "a historical v1 assessment", and mentions no later version; its section on v1's "unresolved internal count differences" may describe text that later versions corrected. The first review did not open this original, and the author reopened none. A superseded source is a Flow C trigger and an `AGENTS.md` escalation case, the same grounds as first-review finding 1. The checklist item "Correct source version and source-ground-truth fields were checked" is not met. Differences from the Chen–Stratton case, for the maintainer: the pinned v1 object is still served at its own URL; the later versions predate the October 2026 verifications, so this is an unrecorded earlier supersession, not a change during #146; and the one finding the #146 rows use (scoring 3.5 and 8 minutes per run, faster than implementation) is still in v4, in Appendix C.2. Versions 2 and 3 and the end of v4 were not read.
   *Required correction:* withdraw the `Verified` / 2026-11-29 proposal for P-2025-02 on a new head. Record v2 to v4 in the registry citation and the brief. Then either reset under Flow C (`Needs re-review` / `Needs re-verification` / —) with a recorded follow-up, as for P-2026-04, or record the maintainer's dated decision that the pinned v1 object stands, and escalate. The two matrix rows (`Weakens` / `Weak`, `Cannot distinguish` / `Weak`) and the sentence "METR's scoring counterexample bounds effort claims" need no change of content; no verdict rests on them.

2. **N-2 — one stale count in the implementation record.**
   *Location:* implementation record, "Expected checks on this head": "while the nine register sources carry a new `Last verified` date".
   *Problem:* eight on this head (seven after N-1). The earlier "nine" mentions are dated history with a round-1 note; this sentence describes the current head.
   *Required correction:* correct the count.

3. **N-3 — section locator of the He et al. quote.**
   *Location:* `evidence/primary/2026-he-enterprise-2x-mandate.md`, design note ("The paper (v3, §IV-C; …) states that").
   *Problem:* in this reviewer's reading of v3 the quoted sentence is in §III-C (analysis approach); the 3.1× / 1.5× / 2.0× figures are in §IV-C. The first review listed the sections it opened without placing the sentence. Helper-model reading; the author should check.
   *Required correction:* correct the locator, in this round or before P-2026-12's final verification.

## Nothing else changed

`git diff --name-only 7b45e1e a8cd7dd` lists 12 files: the register, the registry,
four briefs (P-2026-04, P-2026-12, P-2026-13, P-2026-16), `CHANGELOG.md`,
`governance/memory.md`, the work record, the implementation record, the first
review record (added, 248 lines, no other change) and the regenerated Repository
Intelligence context. Every hunk outside the context file maps to one of the
eight findings or to the reviewer's REV-2 caution ("The tested aids did not
deliver as tested"). No matrix row changed except P-2026-13 in REV-2 and the
REV-1 process label. No brief of the eight proposed sources changed; their
register rows and sentences are those reviewed at `7b45e1e` (the Xu et al. and
METR sentences in the rewritten REV-1 paragraph are word-for-word the same).

## State and the same-PR rule

- Registry and brief front matter agree for the nine register sources (read
  directly) and for all sources (`evidence_state_check`). Eight carry
  `Reviewed brief` / `Verified` / 2026-11-29 with brief `independent_review =
  "Confirmed"` and an unchanged `Current use`; the work record says
  `Corrections required`, as the rule expects of a head under review.
- P-2026-04's brief keeps `independent_review = "Confirmed"` with a non-`Verified`
  state. This matches M-1984-01 and the brief says what the value does and does
  not cover.
- Head up to date with `main`; no PR or remote branch yet, so the merge-commit
  condition cannot be checked here.
- Completion checklist for the seven sources other than P-2025-02: versions
  checked (this review and the first), briefs exist, changed uses traced,
  numbers checked, protocol outcome recorded (`No protocol change`), `Current
  use` actual, brief and registry match, no human decision pending for their
  uses. Open: independent review `Confirmed`, which this record does not give.

## Scan of the whole change

`git diff abd9428 a8cd7dd` was read at the level of file list, register hunks and
record text. Nothing further was found beyond N-1, which the first review left
open by listing P-2025-02's original as not opened. Favourable, null and contrary
rows remain visible. No chapter, README or protocol text changed.

## Checks run

With `PYTHONDONTWRITEBYTECODE=1`, on head `a8cd7dd`, clean working tree before
this record was added:

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh |
| Repository Gate | Not run; expected to fail until a record-only commit sets the work record |

Passing checks do not establish review, verification or completion.

## Corrections required

1. P-2025-02: withdraw the `Verified` proposal, record arXiv v2 to v4, and reset under Flow C or record a dated maintainer decision (N-1).
2. Implementation record: "nine" to the current count in "Expected checks on this head" (N-2).
3. P-2026-12 brief: check and correct the section locator of the quoted sentence (N-3).

The next review can be limited to that delta if the delta is limited to these
corrections. On such a head the other seven proposals are confirmable.

## Observations

No correction required.

1. The implementation and work records attribute the round-1 decisions to "the PR owner". `AGENTS.md` names only the repository maintainer. All three decisions keep the earlier or stricter position (no upgrade, no split, mandatory Flow C reset), so none needs approval as a substantive change. The escalation of the superseded P-2026-04, and now P-2025-02, should still reach the maintainer on #146 or #143, with an owning issue for the Flow C re-review. #146 has no comments at review time.
2. The eight briefs' "Cluster-end Flow D proposal" sections still say "No independent review of the #146 change has taken place yet". One has, with `Corrections required`. The #153 Batch B briefs merged with the same kind of stale wording; it does not change the state.
3. `CHANGELOG.md` says the matrices are "from 26 `Verified` sources". They were `Verified` when the matrices were written; one is now `Needs re-review` and seventeen `Needs re-verification`. The same entry states those resets, so the entry is not misleading as a whole.
4. The implementation record's "Flow D state (not done in this commit)" section describes commit `671a70f`. The later audit section says it replaces it; the heading could say so.
5. The first review's observation on the receding P90 cycle time (the source attributes the recovery to routing around review) was not taken up. It stays optional.
6. The REV-1 process matrix keeps two `Supports` / `Moderate` rows while one is from a superseded edition. That is acceptable for a retained `Provisional support`; any later upgrade must wait for the Flow C re-review, as the register says.

## After this record

Because the outcome is not `Confirmed`, no record-only commit follows. The next
commit carries the three corrections, this record and the regenerated Repository
Intelligence context; the review is then repeated on that head.
