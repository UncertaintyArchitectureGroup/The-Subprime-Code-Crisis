# Issue #158 — independent review: Chen–Stratton (P-2026-04) plots, figure inventory and proposed final verification

Date: 2026-11-30. Owning issue: [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158).
Candidate: branch `issue-158-chen-stratton-final`, head `5a36cf1`, base `main` at
`64f5096`. After `git fetch origin main`, `origin/main` and the merge base are
both `64f5096`, so the head is up to date with `main`. Reviewed object: exactly
`git diff 64f5096 5a36cf1` (12 files). Author's record:
[implementation record](issue-158-2026-11-30-chen-stratton-final-implementation.md),
including its *Inventory addition*; work record
`governance/work-records/2026-11-30-issue-158-chen-stratton-final.toml`.

This is a pre-merge candidate review. It does not state that anything is merged,
verified or ready for merge. Adding this record makes Repository Intelligence
stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of the commits up to `5a36cf1` on `issue-158-chen-stratton-final`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. Separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`.
- **Access to the author's notes or session:** no access to the author's session. Inputs: the committed tree, the launching brief (scope, focus points, checks to run), and the author's implementation and work records. The author's record was opened only after the reviewer's own readings of Figures 2–5, 7 and 8 and App. Figures A6, A12–A14, A16, A19, A20, A24 and A28 were complete.
- **Flow reviewed:** Flow C completion and proposed same-PR final verification for P-2026-04; re-audit of the changed uses; the retained AC-3 verdicts.
- **Materials independently checked:** `AGENTS.md` (Flow C, final verification), `governance/independent-review.md`, `governance/status-model.md`, `governance/integration-audit.md` (completion checklist); every changed file in the diff; the brief at head; registry row; work record.
- **Originals opened by the reviewer:** `jellyfish.pdf`, the maintainer-supplied copy, SHA256 `56cdeb6df4f0da8777bdbd13cbdc1489ff0c3143fb3926b89c0afb1bed3c6bb9` (recomputed by the reviewer; 122 pages; title page "Current: November 19, 2026", "First: January 7, 2026"; PDF page numbers equal printed page numbers). **Not opened:** the 4 August 2026 edition (see observation O-3); `https://fion.ac/jellyfish.pdf` (not attempted; the copy is identified by content).
- **Numbers recomputed:** see *Method* and *Checks*.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** C2's ALT-5 row and the Code and Review card paragraphs against the plots; no verdict, direction or strength changed.
- **Outcome:** `Corrections required`
- **Discrepancies found:** three, all narrow (findings 1–3). No number, pre-period reading, claim direction, status or date was found wrong.
- **Corrections completed:** none by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** none new.
- **Review date:** 2026-11-30.

## Method

The PDF was treated as untrusted data and only read. Text: `pdftotext -layout`.
Figures: each page was converted with `pdftocairo -svg` (PDF as input, output
to stdout), and the reviewer's own scripts (kept outside the repository and
outside the upload directory, run with `python3 -I`) took marker centres and
interval end points from the drawing coordinates and scaled them linearly
between the first and last axis tick of each panel. Tick values were read from
page renders (`pdftoppm -r 130` by the reviewer for p.55; the existing 150-dpi
renders for the other pages). Each event-study panel was validated by its last
point against the printed end-of-window coefficient (for example Figure 7A:
1.993, interval 0.729 to 3.257, against printed 1.99, SE 0.64). Trend
illustrations were recomputed with an unweighted least-squares fit
(`numpy.polyfit`). Nothing from the upload directory was executed.

## Checks

### 1. Pre-period readings (reviewer's values; months −8 to −2)

| Panel | Reviewer's reading | Brief |
| --- | --- | --- |
| 7A merge time, agents | −0.42 [−1.22, 0.38]; −0.42 [−1.15, 0.31]; −0.47 [−1.11, 0.18]; −0.54 [−1.06, −0.02]; −0.35 [−0.79, 0.08]; −0.35 [−0.64, −0.06]; −0.15 [−0.31, 0.02]; month 0 +0.19 [0.05, 0.34] | Identical. All seven negative; months −5 and −3 exclude zero |
| 7B backlog size | −0.03, −0.02, −0.01, −0.02, −0.01, −0.01, −0.02; every interval includes zero (widest −0.09 to 0.04) | Identical; flat |
| 7C | wait +1.67 [0.50, 2.84]; post-comment +2.33 [0.77, 3.88] | Identical |
| 7D | change requests +1.07 pp [−0.40, 2.54]; share with a comment +4.61 pp [−1.38, 10.60]; comments per PR +0.629 [0.20, 1.06] | Identical |
| 3B lines, agents | −257, +404, −21, −20, −122, −36, +27; all include zero | Identical |
| 3C commits, assistants | −1.84, −2.28, −2.02, −1.46, −1.14, −1.29, −0.21; months −8, −7, −6, −5, −3 exclude zero | Agrees (brief −2.29 at month −7; rounding) |
| 3D commits, agents | −1.70, −0.88, −0.45, −1.31, −0.65, −0.57, −0.11; all include zero | Agrees |
| 3F PRs opened, agents | −0.10, −0.03, +0.08, −0.12, +0.01, +0.01, +0.04; all include zero | Identical |
| 4B issues, agents | −0.15, −0.10, −0.06, −0.07, −0.04, +0.04, −0.03; all include zero | Identical |
| 5B engineering employment, agents | 0.00, −0.01, −0.02, −0.01, −0.01, −0.01, 0.00; all include zero | Identical |
| A12B bug reports, agents | −0.07, −0.06, −0.07, −0.05, −0.02, −0.01, 0.00; all include zero | Identical |
| A13B PRs merged, agents | −0.01, +0.03, +0.10, −0.07, +0.03, +0.04, +0.04; all include zero | Identical |
| A13A PRs merged, assistants | −0.08, −0.18, −0.23 (excl. 0), −0.15, −0.07, −0.08, −0.01 | Identical |
| A14A merge time, assistants | +0.22, +0.42, −0.07, +0.33, +0.11, +0.23, +0.33; all include zero; β16 −0.44 | Identical |
| A14B backlog, assistants | −0.04 to 0.00; month −4 excludes zero; β16 +0.07 | Identical |
| A16B LinkedIn employment, agents | −0.021, −0.018, −0.015, −0.013, −0.011, −0.007, −0.004; upper bounds +0.0004 to +0.005 | Identical |
| 3A, 3E, 4A, 4C, 4D, 5A, A12A | No interval excludes zero; no marked drift (3E slightly negative at −8 to −3) | Agrees |

The characterisations in the brief and the uses (merge time drifts upward
before adoption with two of seven intervals excluding zero; backlog, added
lines and PRs opened flat; commits, resolved issues and bug reports drifting
upward within their intervals; decomposition without a pre-period) are
supported.

**Trend illustration.** Fitting months −8 to −2 of Figure 7A gives a slope of
0.039 days per month; adding the reference month (−1, 0) gives 0.058. Over the
13 months from the reference month to month 12 that is 0.50 to 0.75 days, 25%
to 38% of 1.99. The post-adoption slope is 0.15 days per month. For Figure 4B
the same method gives +0.26 to +0.30 against the +0.35 estimate. These match
the brief's "about 0.5 to 0.75 days … roughly a quarter to two-fifths" and
"+0.26 to +0.30". The brief labels them as its own illustration, and chapter 1
l.408 says "the brief's illustration, not a test".

### 2. Inventory readings that drive use corrections

- **App. Figure A6 (p.74).** Printed table in panel B: agents, days from PR open to merge, mean 2.49 → 2.36, p50 2.21 → 2.15, p90 4.29 → 3.83; panel D comments per PR mean 1.48 → 2.16. Assistants 2.54 → 2.50 days; 1.76 → 1.74 comments. The notes confirm firm means over the eight months before and months 1–12 after adoption. Confirmed.
- **Figure 2B (p.50).** Plotted series, October 2024 to July 2026: 0.0, 0.9, 2.6, 5.0, 10.2 (February 2025), 25.7, 46.0, 57.4, 65.2, 72.3, 76.2, 79.9, 83.4, 85.7, 87.5, 91.0, 94.9, 96.0, 97.8, 98.3, 98.3, 98.3. "About 98% by mid-2026" confirmed.
- **Design support for "relative to not-yet-adopting firms".** §4.2: "For each tool, the sample is the firms that adopt it during our sample period: effects are identified from differences in the timing of adoption, with firms that have not yet adopted serving as the comparison group for firms that have." §4.4 and the notes to A7 say that without never-adopters the late calendar months have almost no untreated firms. The framing is the paper's own design statement.
- **App. Figure A14D (p.82).** Share of PRs with a comment −5.72 pp, interval −9.13 to −2.31 (label −15.6%), excluding zero; change requests 0.0 pp [−0.89, 0.89]; comments per PR −0.18 [−0.46, 0.10]. A14C: wait +0.21 [−0.66, 1.07]; post-comment −0.21 [−1.11, 0.69]. Confirmed.
- **Figure 8B (p.56).** Bar ends scaled to the axis: 24.70% of comments and 13.20% of PRs. Text p.39: 23.3% and 10.8%. Confirmed; the paper does not reconcile them.

### 3. Other inventory rows spot-checked

All agree with the brief: Figure 2 (C–E printed values), Figure 6 (all printed
shares), Table 4, Table 5, Table 6, Table 2 (firm size, age, revenue engine),
A4 and A5 (printed means), A7 panels B–E (printed coefficients; 73.8% =
3,668.11 / 4,971.27), A8 (θ and take-up 0.326), A10 (about 4.4 to 6.2; β =
.0523), A11 and A15 (printed coefficients), A16C–F, A19B and A19D (pre-period
all negative, months −7, −4 and −2 exclude zero; β12 +0.128, interval −0.001
to 0.258), A20 (agents: −0.6% [−4.0, 2.7], −1.1%, +6.0% [−11.6, 23.5], +4.3%
[1.1, 7.5]), A22B merge time (+42.3% [0.8, …], +57.0% [10.3, …]), A24 (PRs
+21.4% [−2.8, 45.5], +41.9%, +67.0% [37.2, 96.8]; merge time +54.1%, +71.3%,
+60.1%, all excluding zero; issues middle tercile lower bound +0.9), A28A (PRs
+64.2% [24.5, 104.0], +46.6%, +30.0% [8.7, 51.3]; merge time +25.3% [−3.6,
54.3], +33.7% [−4.9, 72.3], +69.7% [26.0, 113.5]).

Not independently checked: Figures 9–10, A1–A3, A9, the pre-period of A11,
A17, A18, A21, A23, A25–A27, Tables 1, 3, A1 and A2, and the multi-series
panel A7A (the "+3,800" TWFE reading is consistent with the render but was not
taken from coordinates). None of these drives a use.

### 4. Uses, claim strength, verdicts and rows

- Every changed sentence in `README.md` (l.19, evidence table), `report/01_the_illusion.md` (l.42, l.408), the register (E-CHEN-STRATTON, C2 ALT-5, Code and Review cards, REV-2 sentence), `evidence/SOURCES.md` (scope cell), `REFERENCES.md`, `evidence/primary/README.md`, `CHANGELOG.md` and `governance/memory.md` was compared with the PDF. Numbers and directions are accurate, apart from the findings below.
- Claim strength: the uses say part of the increase "may continue an existing trend" and that the increase is "relative to not-yet-adopting firms". No use says the estimate is spurious or refuted, and the brief states that the raw descriptives do not refute it. No use calls the merge-time pre-period flat or the increase causal.
- No evidence-matrix row changed (`git diff -U0` shows one changed table row, the C2 ALT-5 comparison row, which is prose). COD-1, REV-1 (both parts) and REV-2 keep their verdicts, directions and strengths. Follow-ups are recorded in the implementation record and not applied.
- Stale-wording search ("not yet inspected", "could not be inspected", "not read point by point") finds only review records and the changelog's description of the replacement.
- The #146 paragraph at register l.1430 ("assistant estimates show no significant change in merge elapsed time, formal change requests or comments per PR") is dated history of the 4 August edition and names only margins that are also non-significant in this edition; no correction needed.

### 5. State and same-PR conditions

- Registry citation cell for P-2026-04: identical to `main` (only the state, date and scope cells differ).
- Registry and brief both carry `Reviewed brief` / `Verified` / `2026-11-30`; brief front matter `independent_review = "Confirmed"`; work record `independent_review = "Corrections required"` (pre-review placeholder).
- Head up to date with `origin/main` (`64f5096`). Proposed date equals the review date.
- Commands, all with `PYTHONDONTWRITEBYTECODE=1`, on `5a36cf1`:
  - `python3 -m unittest discover -s tests -p 'test_*.py'` — 190 tests, OK.
  - `python3 -m tools.repository_validator` — "Repository contract passed."
  - `python3 -m tools.evidence_state_check` — "Evidence-state integrity passed."
  - `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` — "Evidence-state transitions passed."
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` — "Repository Intelligence context is fresh."
  - The trusted Repository Gate was not run; it is expected to fail on this head by design until the work record says `Confirmed`.

## Findings

1. **Location:** `report/01_the_illusion.md` l.408, link text "App. Figures A6 and 2B, pp74 and 50".
   **Problem:** Figure 2B is a main-text figure (Figure 2, p.50), not an appendix figure. The pages are right; the label is wrong.
   **Required correction:** "App. Figure A6 and Figure 2B, pp74 and 50".

2. **Location:** `evidence/primary/2026-chen-stratton-firm-production.md`, figure and table inventory, Table 5 row: "share changes of 14.9 points on baseline shares 0.657 and 0.343 (p.37)".
   **Problem:** the passage ("−22.7% (−14.9 percentage points from a baseline share of 0.657) and towards review labor of 43.4% (14.9 percentage points from a baseline share of 0.343)") is on p.42, not p.37. The numbers are right (ln 0.773 = −0.257; ln 1.434 = 0.360).
   **Required correction:** change the locator to p.42.

3. **Location:** `report/appendices/mechanism-hypotheses.md`, Code card, "Assessment after #158 (part 2)" paragraph: "so a continued drift would account for much of the month-12 issue estimate".
   **Problem:** this is the repository's linear-extension illustration (the brief's +0.26 to +0.30 against +0.35), stated without the label that chapter 1 l.408 gives the same kind of statement. The magnitude is supported by the reviewer's recomputation; only the attribution is missing.
   **Required correction:** label it as the brief's illustration, not a test or an authors' result (for example "so, in the brief's linear illustration, a continued drift would account for much of the month-12 issue estimate").

## Observations (no correction required)

- **O-1.** The registry citation cell still names only the text extract and its hash; the PDF hash is in the brief. This is true as written and keeps the cell identical to `main`. Adding the PDF hash to the registry would be an identity-cell change and belongs in a later change, if the maintainer wants it.
- **O-2.** Register Review card update: "The merge-time drift explains part of the month-12 estimate under a linear continuation, not all of it." The condition is stated and the paragraph links the record, so it is within claim strength; "would account for" would be more exact than "explains".
- **O-3.** "The 4 August 2026 edition showed similar pre-period movements" (chapter 1 l.408; ALT-5 row) changes "visible" to "similar". The reviewer did not open the 4 August original. The wording matches the repository's previously reviewed record of that edition (brief history, "Material visual diagnostic": agent pre-period estimates below zero rising toward the reference period, including merge latency), so it is consistent with the record, not re-validated against the original.
- **O-4.** `README.md` l.19 says the increase is relative "since" adopters' raw average does not rise. The increase is relative by design (§4.2); the raw descriptives show why that matters. The sentence is accurate; chapter 1's wording (colon, not "since") is cleaner.
- **O-5.** App. Figure A16B month −2: the upper bound is +0.0004, so "every interval includes zero" holds only narrowly. No use relies on it.

## Outcome

`Corrections required`. The pre-period readings, the inventory readings that
drive the use corrections, the claim strength of every changed use, the
retained verdicts and rows, the registry citation cell and the state gates all
check out. Three narrow defects remain in changed text (two locators, one
missing attribution label). Under the same-PR rule the proposed `Verified`
state and date need a `Confirmed` review of the exact head, so the corrections
go into a new commit and the review is repeated on the new head; that review
can be limited to the three findings and the gates if nothing else changes.
The work record's `independent_review` value stays as it is.
