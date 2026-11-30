# Issue #146 (C1) final verification — third independent review (correction round 2)

Date: 2026-11-30. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-146-c1-final-verification`, head `04d963b` ("Align the
P-2026-09 REFERENCES note with the V1/V2 wording (#164)"), base `main` `84d32ed`.

**Scope.** Exactly the `df087c3..04d963b` delta (correction round 2 and its
addendum, commits `a524d7b` and `04d963b`): the resolution of F-1 (P-2025-13,
Chen et al.) and F-2 (P-2026-09, Armesto and Kolb) from the
[repeat review](issue-146-2026-11-30-final-verification-rereview.md); whether
any figure, matrix direction or strength, registry citation cell or front-matter
state changed; and whether the seventeen proposed `Verified` / 2026-11-30 states
still meet the [same-PR final verification rule](../status-model.md#same-pr-final-verification).
The other fifteen sources were checked against their originals by the repeat
review and are not re-read here; nothing that names them changed in this delta.

This is a pre-merge candidate review. It does not state that anything is merged
or ready for merge. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commits `a524d7b` and `04d963b` and of the [implementation record](issue-146-2026-11-30-final-verification-implementation.md) ("Correction round 2" and its addendum).
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change or either earlier review.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. The two earlier reviews of this PR were written by the same model in other contexts; this reviewer read the repeat review's committed record for its findings and format and did not reuse its source checks.
- **Access to the author's notes or session:** None beyond committed files. Inputs: the launching brief (head, base, the two findings, the checks to run) and the committed implementation record.
- **Flow reviewed:** Flow D final verification, separate final verification PR path, correction round 2.
- **Materials independently checked:** `governance/independent-review.md`; `governance/status-model.md` (same-PR final verification); the full `df087c3..04d963b` diff; the P-2025-13 and P-2026-09 registry rows and briefs on this head; the Balepur et al. brief's Dependence paragraph; the three changed register sentences in context; `REFERENCES.md` line 161; `CHANGELOG.md`; the work record; a repository-wide search for "tool-centric" and for every mention of P-2025-13.
- **Originals opened by the reviewer:** Armesto and Kolb, `https://arxiv.org/html/2603.20028v1` (two passes) and its abstract page; Chen et al., `https://arxiv.org/html/2507.08149v2` and its abstract page. Both reachable.
- **Numbers recomputed:** direct download is refused by the session proxy (`curl`: CONNECT 403 for `arxiv.org`), so the originals were read through WebFetch, which returns a helper model's reading of the page, not the raw text. Table cells were requested per project and per version, and the portfolio figures were then recomputed by script from those cells (`python3`, inline): tasks 400 + 2,500 + 300 = 3,200 and 800 + 4,500 + 550 = 5,850; validation issues 257, 505, 478, 245, 122; issues per 100 tasks 8.03, 8.63, 8.17, 4.19, 2.09; 5,850 / 3,200 − 1 = 82.8%; Chen et al. 60 − 25 = 35 points. All match the repository's figures.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not changed by this delta; no matrix row changed (see below).
- **Outcome:** **Corrections required**.
- **Discrepancies found:** N-1 below. F-1 and F-2 are resolved.
- **Corrections completed:** none by this reviewer (this record is the only file written).
- **Human decision required:** none for the correction; the maintainer decides on merge after a further review.
- **Review date:** 2026-11-30.

## Resolution of the repeat review's findings

### F-1 (P-2025-13, Chen et al.) — resolved

- `Current use` now lists `evidence/primary/2026-balepur-agent-comprehension.md`
  in the registry row and in the brief's front matter; the two lists are equal.
  A search for the Source ID, the brief's file name and the title finds no other
  claim-bearing use outside `Current use` (the remaining hits are the index
  entry, `CHANGELOG.md`, `governance/` records and the shared review-record
  pointers in six sibling briefs, which state no finding).
- The Balepur brief's Dependence paragraph (lines 232–235) reads as the trace
  quotes it.
- The trace line is accurate against the original. Author order: Valerie Chen,
  Ameet Talwalkar, Robert Brennan, Graham Neubig (abstract page). §4.1: "we
  observe a 35% increase in task correctness when users have access to agents as
  compared to copilots", "μ = 25%, SE = 10% compared to μ = 60%, SE = 11%
  respectively", "significant (p = 0.02)"; the RQ1 box says agents improve the
  task correctness rate.
- O-4 wording: the registry's "the paper's printed order is ambiguous, read as
  the stated increase requires" is accurate. As printed, "respectively" attaches
  25% to agents, which were named first, and 60% to copilots; the stated
  increase for agents requires the opposite assignment. The registry citation
  cell is unchanged. The abstract page still gives v2 (13 September 2025) as the
  latest version.

### F-2 (P-2026-09, Armesto and Kolb) — resolved

Original, as read on 2026-11-30 (page stamp `arXiv:2603.20028v1 [cs.SE] 20 Mar
2026`; submission history lists v1 only):

- Labels. §1: "tool-centric agent use (V1)"; §2.2: V1 "approximates a
  tool-centric mode of AI use"; Table 1, V1: "Tool-centric agent usage for
  repository analysis, migration documentation, backlog generation"; Table 1,
  V2: "CLI-orchestrated delivery pipelines for context preparation,
  implementation, and validation."; V3 shared workspace and task board; V4
  repository, PR and code-review workflows; §8: "the early tool-centric agentic
  configuration V1". "Tool-centric" is never applied to V2.
- Tables 6–8, per project (Bank / ACAS / Mortgage). Tasks: traditional 400 /
  2,500 / 300; each of V1–V4 800 / 4,500 / 550. Validation weeks: traditional
  2.0 / 4.0 / 1.5; V1 and V2 3.0 / 7.0 / 2.0; V3 1.5 / 2.0 / 1.0; V4 1.0 / 1.5 /
  0.8. Implementation weeks: traditional 4.0 / 8.0 / 2.0; V1 3.0 / 6.0 / 1.5; V2
  2.5 / 5.2 / 1.3. Issues: traditional 35 / 200 / 22; V1 80 / 380 / 45; V2 76 /
  360 / 42; V3 40 / 180 / 25; V4 20 / 90 / 12. Coverage: traditional 80 / 75 /
  90%; V1 55 / 50 / 70%; V2 60 / 55 / 75%.
- Portfolio issue load (Table 3, recomputed): 8.03, 8.63, 8.17, 4.19, 2.09.

Each changed sentence against this:

| Location | New wording | Result |
| --- | --- | --- |
| Register COD-2 (line 1262–1266) | all agentic configurations 5,850 versus 3,200 tasks; V3, V4 lower validation issue load; "V1 (tool-centric agent use) and V2 (CLI-orchestrated pipelines) had higher load" | Accurate (portfolio load) |
| Register REV-1 (line 1441) | "longer validation in V1 and V2, the tool-centric and CLI-orchestrated configurations" | Accurate in all three projects |
| Register TST-1 (lines 1611–1612) | "higher validation-stage issue load in V1 (tool-centric agent use) and V2 (CLI-orchestrated pipelines)" | Accurate (portfolio load) |
| Registry support limit | "V1 (tool-centric) and V2 (CLI-orchestrated) lengthened validation with higher issue load; V3 and V4 shorter with fewer issues" | Accurate |
| Brief title | "four successive agentic delivery configurations in three modernization programs" | Accurate |
| Brief "Adverse results" heading | "V1 (tool-centric) and V2 (CLI-orchestrated)" | Accurate; the unchanged body (8.63, 8.17 versus 8.03; lower coverage and longer validation in every project) also matches |
| Brief interpretation | first two agentic configurations shortened implementation, lengthened validation, raised issue load | Accurate |
| Brief H0-R row | "than both V1/V2 and the baseline" | Accurate |
| Brief correction note | only V1 is called "tool-centric"; V2 is CLI-orchestrated pipelines | Accurate |
| `REFERENCES.md` line 161 | "the longer validation in V1 (tool-centric) and V2 (CLI-orchestrated)" | Accurate |
| `CHANGELOG.md` | round 2 entry; "No verdict, matrix row, citation or protocol changed" | Accurate (it does not name the `REFERENCES.md` note; see O-2) |
| Implementation record, round 2 and addendum | quoted before/after wording | Matches the diff |

Search for remaining wording: `grep -rniE "tool-centric"` over the working tree
(excluding `.git` and the generated context). No current text applies
"tool-centric" to V2 or to "V1/V2" together. The only remaining instance is in
the dated record `governance/reviews/issue-146-2026-11-29-c1-implementation.md`
line 320 ("longer validation under tool-centric use"), which quotes the register
as it stood in PR #159; other hits are the repeat review's and the
implementation record's quotations of the old wording.

### Nothing else changed

- **States.** No `evidence_review`, `integration_audit`, `last_verified` or
  `independent_review` line changed in any brief. The only front-matter change
  is `current_use` for P-2025-13.
- **Registry.** A cell-by-cell script comparison of `evidence/SOURCES.md` at
  `df087c3` and `04d963b` shows three changed cells: P-2025-13 "Can support" and
  `Current use`, P-2026-09 "Can support". No citation, brief, state or date cell
  changed. All seventeen rows read `Verified` / 2026-11-30.
- **Matrices and figures.** No table row of the register changed; no direction,
  strength or number changed. The three changed register lines are prose.
- **Rereview record.** Added in this delta; this reviewer has no other copy to
  compare it with, so "unchanged" is not independently established. Its content
  is consistent with the findings as the launching brief states them.
- **Generated context.** The `agent-context.json` delta consists of the digests
  of the changed and added files, the two changed "Can support" cells, the
  P-2025-13 `Current use`, the new brief title and the new record entry;
  `verify` reports it fresh.

### Same-PR rule

`origin/main` was fetched and is `84d32ed`; it is an ancestor of `04d963b`, so
the head is up to date with `main`. The head carries the proposed state and date
in registry and briefs, and the briefs' front matter says `Confirmed`. Condition
2 of the rule is not met by this review, because its outcome is not `Confirmed`
(N-1).

## New findings

### N-1 (correction required). The work record still states that no `REFERENCES.md` line and no report text changes

`governance/work-records/2026-11-30-issue-146-c1-final-verification.toml` on
`04d963b`:

- `[synchronization.non_applicable]` keeps `references = "No bibliography entry
  changes; the REFERENCES.md lines for the seventeen are unchanged since PR
  #159."` Commit `04d963b` changes `REFERENCES.md` line 161, the P-2026-09 note
  (`git diff origin/main 04d963b -- REFERENCES.md` shows that one line). The
  second clause is therefore false on this head, and the surface is declared
  non-applicable although the PR edits it. Round 2 removed `report` from the
  same table for exactly this reason ("because three register sentences
  change"); the addendum did not do the same for `references`.
- `human_decision` still ends "This PR changes only source states and dates; no
  report, protocol or verdict change awaits approval." Since round 2 the PR also
  changes three sentences of `report/appendices/mechanism-hypotheses.md`, two
  registry support-limit cells, one `Current use`, a brief title and a
  `REFERENCES.md` note. The first clause is false on this head.

Why it blocks: the work record is the machine-readable synchronization
declaration, and the same-PR rule lets the record-only commit change only its
`independent_review` value, so these sentences would merge as they stand. The
Repository Gate checks the shape of the table, not whether a reason is true.

Correction: remove `references` from `non_applicable` (or replace the reason
with what changed: the P-2026-09 note, citation unchanged), and reword the last
sentence of `human_decision` to say what the PR now changes (source states and
dates, and the round 1 and round 2 wording and `Current use` corrections; no
verdict, matrix row, citation or protocol change). Whether the round 2 wording
corrections need a maintainer decision of their own is for the author to state
in that field; this reviewer reads them as corrections required by review that
change no verdict, direction or strength.

### Observations (not blocking)

- **O-1 Issue load by project.** "Higher issue load" for V2 holds at portfolio
  level (8.17 versus 8.03) and for Bank and Mortgage. For ACAS, V2 equals the
  baseline (360 / 4,500 = 200 / 2,500 = 8.00 per 100 tasks). The brief says "at
  portfolio level"; the register and registry sentences do not, and are read
  here as portfolio statements. Likewise "V3 ... fewer issues" holds per 100
  tasks in every project and in absolute terms at portfolio level (245 versus
  257), not in absolute terms for Bank (40 versus 35) or Mortgage (25 versus 22).
- **O-2 Changelog and brief note.** The round 2 changelog entry and the Armesto
  brief's correction note list the register sentences, the registry cell and the
  brief, but not the `REFERENCES.md` note that the addendum changed. If the work
  record is corrected, one clause in each would complete them.
- **O-3 Chen brief, first section.** It still says "every use, this brief, the
  registry row and `Current use` are unchanged since #159", while `Current use`
  gained a path in this PR. The dated bullet under "Repository locations"
  records the addition, as the DORA 2025 brief did in round 1, which the repeat
  review accepted; the Armesto brief carries a dated note in its first section,
  the Chen brief does not.
- **O-4 Index entry.** `evidence/primary/README.md` line 41 titles the brief
  "Armesto and Kolb: orchestrated agentic delivery"; it does not use
  "tool-centric" and is not wrong.
- **O-5 Helper-model reading.** As in the repeat review, arXiv files could not
  be downloaded directly, so the cells were read through a helper model. The two
  passes over the Armesto and Kolb page agree with each other, and the
  recomputed portfolio figures agree with the paper's Table 3 values as the
  repository records them.

## Checks run on this head

All with `PYTHONDONTWRITEBYTECODE=1`, before this record was written:

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh (stale once this record is added) |

The working tree was clean before this record was written.

## Outcome

**Corrections required.**

- F-1 and F-2 are resolved: every changed sentence about Chen et al. and Armesto
  and Kolb is accurate against the original, and no figure, matrix row, citation
  cell or state changed apart from P-2025-13's `Current use`.
- N-1 remains: two sentences of the work record are false on this head.
- No source is confirmed as `Verified` by this record. After the correction, a
  further independent review of the new head is needed; if only the work record
  (and, optionally, the O-2 and O-3 notes) changes, it may be limited to that
  delta, the same-PR conditions and the checks.
