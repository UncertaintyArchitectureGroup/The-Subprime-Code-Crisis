# Issue #158 — independent re-review of correction round 1: Chen–Stratton (P-2026-04) plots, figure inventory and proposed final verification

Date: 2026-11-30. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158).
Candidate: branch `issue-158-chen-stratton-final`, head
`4b153a7e6d8c93fffa2028341b7695b860784ec9`, base `main` at `64f5096`.
Reviewed object: exactly `git diff 5a36cf1 4b153a7` (6 files). The
[first review](issue-158-2026-11-30-chen-stratton-final-review.md) covered
`git diff 64f5096 5a36cf1` and returned `Corrections required`; it is not
repeated here. Author's response: "Correction round 1 (2026-11-30)" in the
[implementation record](issue-158-2026-11-30-chen-stratton-final-implementation.md).

This is a pre-merge candidate review. It does not state that anything is merged
or ready for merge, and it sets no state. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of the commits up to `4b153a7` on `issue-158-chen-stratton-final` and of the implementation record, including its correction section.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the corrections or the first review.
- **Reviewer model ID and session:** `claude-fable-5-2`. Separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** none. Inputs: the committed tree, the first review record, the implementation record with its correction section, the work record, and the launching brief (scope, the three corrections to check, the checks to run).
- **Flow reviewed:** Flow C, correction delta only, for P-2026-04; the same-PR final verification conditions on the new head.
- **Materials independently checked:** every file in the delta; the first review's three findings; the brief's pre-period paragraph and Table 5 inventory row at head; chapter 1 l.408; the register Code card paragraph ("Assessment after #158 (part 2)", l.1295–1305); the work record.
- **Originals opened by the reviewer:** `jellyfish.pdf`, the maintainer-supplied copy, SHA256 `56cdeb6df4f0da8777bdbd13cbdc1489ff0c3143fb3926b89c0afb1bed3c6bb9` (recomputed by the reviewer; same file as in the first review). Read only with `pdftotext` (pp.37, 42, 50, 52, 73–74); the existing render of p.50 was viewed. Nothing from the upload directory was executed. **Not opened:** the 4 August 2026 edition; the remote URL.
- **Numbers recomputed:** none needed. The delta changes two locators and adds one attribution label; no estimate changed. The linear-extension magnitudes were recomputed in the first review and were not recomputed here.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** not affected by the delta; no verdict, row, direction or strength changed.
- **Outcome:** `Confirmed`
- **Discrepancies found:** none.
- **Corrections completed:** none by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** none new.
- **Review date:** 2026-11-30.

## Checks

### 1. Scope of the delta

`git diff --name-status 5a36cf1 4b153a7` lists six files. A word-level diff of
the content files shows exactly three changes and nothing else:

| File | Change |
| --- | --- |
| `report/01_the_illusion.md` l.408 | "App. Figures A6 and 2B" → "App. Figure A6 and Figure 2B" (pages unchanged) |
| `evidence/primary/2026-chen-stratton-firm-production.md`, Table 5 row | "(p.37)" → "(p.42)" |
| `report/appendices/mechanism-hypotheses.md`, Code card | "so a continued drift" → "so, in the brief's linear-extension illustration (not a test or an authors' result), a continued drift" |

The other three files are records: the implementation record gains the
"Correction round 1" section (10 lines); the first review record is added; and
`governance/repository-intelligence/agent-context.json` changes only in
digests for the four changed files and in the two entries for the new review
record (24 changed lines). No registry, matrix, work-record, README, changelog
or tool file changed.

### 2. The three corrections against the PDF

1. **Figure 2B.** p.50 is headed "figure 2. AI adoption", with panel "B. Firm
   adoption of AI agents" (printed page number 50). It is a main-text figure.
   p.74 is headed "figure A6. Descriptives: code review" and prints 2.49 → 2.36
   days and 1.48 → 2.16 comments per PR, the values the sentence cites. The link
   text "App. Figure A6 and Figure 2B, pp74 and 50" is accurate. Finding 1
   resolved.
2. **Table 5 locator.** p.42 reads: "a reallocation away from coding labor of
   −22.7% (−14.9 percentage points from a baseline share of 0.657) and towards
   review labor of 43.4% (14.9 percentage points from a baseline share of
   0.343)". The string "0.657" does not occur on p.37. The row now cites p.42.
   Finding 2 resolved.
3. **Code card label.** The sentence now reads: "resolved issues drift upward
   from about −0.15 to near zero with every interval including zero, so, in the
   brief's linear-extension illustration (not a test or an authors' result), a
   continued drift would account for much of the month-12 issue estimate". The
   label attributes the figure to the brief and excludes both a test and an
   authors' result. It agrees with the brief ("a linear continuation of the
   drift would reach about +0.26 to +0.30 by month 12, close to the +0.35
   estimate") and with Figure 4B's printed β12 = 0.35 (s.e. 0.22) on p.52.
   "Much of" is supported by 0.26–0.30 against 0.35 and is conditional
   ("would"). Finding 3 resolved.

### 3. Implementation record

The "Correction round 1" section describes the three changes as made and says
that no number, state or verdict changed. Both statements match the diff.

### 4. State and same-PR conditions

- After `git fetch origin main`, `origin/main` is
  `64f509692f973c8e60a5da8398dc5f97d712d352`, and it is the merge base of
  `4b153a7`. The head is up to date with `main`.
- Commit date of `4b153a7`: 2026-11-30. Review date: 2026-11-30. The proposed
  verification date equals the review date. No date after 2026-11-30 appears in
  the files changed since `main`.
- The work record still has `independent_review = "Corrections required"`
  (placeholder; to be changed in the record-only commit).
- Commands, all with `PYTHONDONTWRITEBYTECODE=1`, on `4b153a7` with a clean
  working tree, before this record was written:
  - `python3 -m unittest discover -s tests -p 'test_*.py'` — 190 tests, OK.
  - `python3 -m tools.repository_validator` — "Repository contract passed."
  - `python3 -m tools.evidence_state_check` — "Evidence-state integrity passed."
  - `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` — "Evidence-state transitions passed."
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` — "Repository Intelligence context is fresh."
  - The trusted Repository Gate was not run; it is expected to fail until the
    work record says `Confirmed` and this record is committed.

## Findings

None.

## Observations (no correction required)

- Observations O-1 to O-5 of the first review are unchanged by the delta and
  remain observations.
- After this record is added, Repository Intelligence must be rebuilt, and the
  work record's `independent_review` value updated, in the record-only commit.
  That commit changes the head; it should contain records only.

## Outcome

`Confirmed`. The three corrections asked for by the first review are made
exactly and agree with the original PDF; nothing else of substance changed in
the delta; the head is up to date with `origin/main` at `64f5096`; and the
proposed date equals the review date.
