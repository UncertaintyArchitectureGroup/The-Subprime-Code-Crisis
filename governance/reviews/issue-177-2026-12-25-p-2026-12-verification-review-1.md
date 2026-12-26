# Issue #177 (HUM-3): final verification of P-2026-12 - independent review

**Outcome: Corrections required.** There is one material finding, a false sentence in the implementation record about what Flow C review 2 checked. I found no error in the source facts, the proposed state, or any matrix row, direction, strength or verdict.

- **Reviewer:** `claude-sonnet-5-6`, clean session, no access to the author's notes beyond the committed records.
- **Authors:** `claude-opus-5-6` (the brief's findings); `claude-fable-5-2` (this change).
- **Independence limits:** `claude-sonnet-5-6` also wrote Flow C reviews 1 and 2 of this source and part B of the #177 final review. Some text in this head is wording this model proposed in those reviews, including N1 to N4. No review here provides the model-diversity check, because all of these models are in the Claude family.
- **Date:** 2026-12-25.
- **Reviewed head:** `002181e5baf635431d200446e266a6daef8fd862`. **Base:** `65a91f8f3035cc8face18cdf4b4d3668cbd2b19d` (local `origin/main`; I did not fetch).

## Start-of-work declaration

- **Issue and role:** #177 AC-8; independent-reviewer. I did not open the live issues #177 and #143, so scope comes from the task.
- **Flow:** review of the final steps of Flow C for one source, P-2026-12, by the separate final verification PR path.
- **Evidence review and integration audit:** both checked. I changed neither state.
- **Content synchronization:** not required, because this review is read-only.
- **Substantive-change discussion:** not triggered.

## What was read

- **Rules:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the skills, `independent-review.md`, `status-model.md`, `evidence-review.md` and `integration-audit.md`. Some long outputs were truncated on screen, so parts of `AGENTS.md` and `GLOSSARY.md` were displayed in pieces and not necessarily every line.
- **Change:** the `65a91f8..002181e` diff (without `agent-context.json`), the implementation record, the work record and both Flow C review reports.
- **Source and uses:** the brief, the registry row (not all of `evidence/SOURCES.md`), the index line, the `REFERENCES.md` entry, the ten matrix rows, the HUM-3 card up to its matrix update section plus its changed lines, and the relevant passages of `nodes/COD.md`, `nodes/REV.md` and `register.md`.

## Originals

Fetched once each with `curl -sL` into `/tmp/rv3s_sonnet/orig`, both HTTP 200.

| File | SHA-256 |
|---|---|
| `https://arxiv.org/abs/2607.01904` | `90e7e70a591db13413fbde302a3b8536efc6c13df4d132bacc7c30c4d70f6495` |
| `https://arxiv.org/pdf/2607.01904v4` | `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91` |
| `pdftotext` output of the PDF | `b344e46e26f849d005fc88bdcde2390549654e8151ba43a66bce535752b22d24` |

The listing shows v1 to v4, "this version, v4" dated 1 December 2026, and no journal reference or comment field. v3 was not fetched.

## Commands and results

| Command | Result |
|---|---|
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 65a91f8 --head HEAD` | failed with exactly one issue, the expected one (work record `independent_review` is not `Confirmed`) |
| `hypothesis_register.py status` | HUM-3 premise `Provisional support`, mechanism and remedy `Open`; next action as in `state.toml` |
| `hypothesis_register.py check` | built register matches `research/hypotheses/` |
| `claim_check.py <brief> --source v4.txt` | quotes 65 found, 15 not found; numbers 412 found, 8 not found |

**Residue of `claim_check.py`.** All misses are on lines 465 to 488, in *Differences between v3 and v4*. They are v3 quotes and v3 values. That section has not changed since head `e629c32`, where review 1 resolved those items against v3. I did not re-open v3.

The test run left an ignored `tools/__pycache__/` in the worktree. I removed it, and `git status --ignored` is now empty. I edited, committed, pushed and commented on nothing.

## What was checked

### 1. Evidence review against v4

**The four changed sentences are correct.**

| Point | Text | v4 |
|---|---|---|
| N1 | "no increase in revert rates or follow-up fixes detected" (`REFERENCES.md`) | p. 2: "Revert rates and post-merge fixes stayed flat"; p. 9; Suppl. E-D, p. 19 |
| N2 | "no increase in the revert share is detected" | Table I (p. 7): -0.004+ and +0.003; p. 9 |
| N3 | brief's review note | heads `e629c32` and `7fbe9db` and both outcomes match the filed reports |
| N4 | "+0.410 in the baseline model, against +0.354" | Suppl. D-B, p. 16: a re-estimate of Eq. 1 |

**Sample of numbers and quotes, all agreeing with v4.**

| No. | Item | Locator |
|---|---|---|
| 1 | 802 developers; 196,212 PRs | abstract p. 1; Table V, p. 14 |
| 2 | 564 developers; 451 adopters and 113 never-adopters; 30.2%; 364 repositories | p. 4; Table V |
| 3 | 21.2 to 44.3, 2.09×; 246 developers, 22.9 to 49.3, 2.15× | §IV-A, p. 6 |
| 4 | merged PRs 2.31×; +0.354 to +0.347; merge rate 91% to 85% | footnote 6, p. 6 |
| 5 | +0.354, +0.093, +0.317, +0.286; merge +0.006 and -0.013 | Table I, p. 7 |
| 6 | +0.143, +0.041, -0.05; total +0.54 | Table II, p. 7 |
| 7 | +0.11, +0.025; +0.38 (1.46×); Poisson +0.24 | p. 7 |
| 8 | 1.32×, 1.27×, 1.41× | p. 7 |
| 9 | Claude Code spend $42 to $856; PRs about 1.7× | p. 6-7 |
| 10 | median size 35 to 61 lines | p. 7 |
| 11 | PR volume 3.1×, reviewer pool 1.5×, load 2.0× | §IV-C, p. 8 |
| 12 | human review 89% to 68%; automated about 19% to 84%; substantive about 39% to 21% | p. 9 |
| 13 | +0.181, +0.202, +0.083, +0.139 | Tables IV (p. 9) and VI (p. 15) |
| 14 | 5.3 points (base 45.5%), 4.8 (58.0%), 0.3 (p = 0.78), 0.6 (p = 0.63) | Suppl. E-D, p. 19 |
| 15 | 66, 114, 73 and 63 hours | Suppl. C-D, p. 15 |
| 16 | +0.201, +0.369, +0.132, +0.162; range "+0.13 to +0.35" | Table IX, p. 17; §V-C, p. 10 |
| 17 | lines per PR +0.28 and +0.11 (p < 0.10); 5,246 to 12,505 | Table X, p. 18 |
| 18 | quote "explicit goal to double engineering productivity through AI adoption over twelve months, naming merged pull requests per engineer per month as the metric" | §III-A, p. 3 |

### 2. Brief sections and states

- The *Final verification proposal*, the retitled Flow C section, the integration status line and *Independent review* are true for head `002181e`. See C1 below for what changes once this outcome is filed.
- The history sections are marked as history, and I found no current sentence that contradicts them.
- The front matter agrees with the registry row. Only the row's three state cells differ from the base.

### 3. Integration audit

- **Matrices.** No matrix file changed since `e629c32`, so the ten rows are the ones review 1 checked.
- **HUM-3 premise, `Supports` / `Weak`.** Spot-checked against v4 (items 10 and 11, Table I, Table X). It holds.
- **REV-1 review process, `Supports` / `Moderate`.** Spot-checked against v4 (item 13). It holds.
- **Registry summary.** Agrees with the brief and v4.
- **Audit trace.** Each listed row is accurate. One file that names the source is missing from it (N2).
- **Protocols.** No protocol, README or map names the source. "No protocol change" is right.
- **Other "He et al." hits.** Those in `DES.md`, `TST.md` and the other briefs I checked refer to P-2025-12, not this source.

### 4. HUM-3 card and `state.toml`

Both card statements and `next_action` will be true once this change merges with a confirmed review. I found no other sentence in the card, `state.toml` or `register.md` saying that this source still awaits re-review or verification. Such sentences in `COD.md` and `REV.md` concern Chen–Stratton. The built register matches.

### 5. Records

The work record, `CHANGELOG.md` entry and `governance/memory.md` line are consistent with the diff. The implementation record has M1 and N1. The `independent_review` placeholder is declared as such.

## Material finding

### M1. The implementation record says Flow C review 2 saw the version check; its report does not show that

**Location:** `governance/reviews/issue-177-2026-12-25-p-2026-12-verification-implementation.md`, *Why the states can move*, second bullet (lines 62-65).

**Problem:** Review 2 records one original, the v4 PDF, "fetched once". Its report mentions no arXiv listing, latest-version check or journal reference. Only review 1 records fetching `abs/2607.01904`. The record therefore credits an independent review with a check it does not report, as support for moving to `Verified`. The fact itself is true: review 1 and this review saw it. The record cannot be corrected after confirmation without another review.

**Present text:**
```
- **Version check (2026-12-25).** The arXiv listing gives v4 (1 December
  2026) as the latest version and no journal reference (seen by both Flow C
  reviews).
```
**Replacement:**
```
- **Version check (2026-12-25).** The arXiv listing gives v4 (1 December
  2026) as the latest version and no journal reference. Flow C review 1
  fetched the listing; Flow C review 2 fetched only the v4 PDF. The first
  final verification review fetched the listing again.
```
**Apply in:** the implementation record only. The phrase "seen by both" appears nowhere else.

## Consequential correction (needed because of this outcome)

### C1. The review record name and `verification_id`

The brief says the proposal stands only if the review is `Confirmed`, in the record `...-p-2026-12-verification-review.md`. If this report is filed under that name, that record will hold `Corrections required`. Point the new head at the repeat review's record instead.

Replace `issue-177-2026-12-25-p-2026-12-verification-review` with `issue-177-2026-12-25-p-2026-12-verification-review-2` in:
1. the brief's front matter, `verification_id`;
2. the brief's *Final verification proposal*, the record path;
3. the `governance/memory.md` line;
4. the implementation record, *What changed*, first bullet.

Also add a short paragraph on this review to the implementation record, then rebuild and verify Repository Intelligence.

## Non-material points

These can go into the same correction commit.

**N1. The integration status line does not report the reviews.** Implementation record, *What changed*, second bullet.
- Present: `the integration status line and the *Independent review* section now report` / `Flow C reviews 1 and 2.`
- Replacement: `the integration status line now reports the proposed state, and the` / `*Independent review* section reports Flow C reviews 1 and 2.`

**N2. One mention is missing from the audit trace.** `evidence/primary/2026-agarwal-spec-driven-development-practice.md` (the P-2026-20 brief) names P-2026-12 twice, in its independence note and in its search note (about lines 328 and 352). The statement that Agarwal and Vasilescu are co-authors is true of v4, so no use is wrong.
- Add this row to the implementation record's trace table: ``| `evidence/primary/2026-agarwal-spec-driven-development-practice.md` | dependence note (two mentions) | shared authorship, true of v4; unchanged |``
- In the brief's *Uses found on 2026-12-25* bullet, replace `` `REFERENCES.md`, and the hypothesis register built from `` with `` `REFERENCES.md`, the independence note in the P-2026-20 brief, and the hypothesis register built from ``.

**N3. Optional.** The work record's `changelog.reason` ends "pending independent review". That wording will stay in the merged record after the review is done.

## Limits

- I relied on Flow C reviews 1 and 2 for the rest of the brief, the v3 comparison, the figure readings, the recomputations and the full basis of the ten rows.
- v1, v2, v3, the arXiv HTML and the authors' code repository were not opened.
- The maintainer's approvals and decision-card choices cited in the records were not verified.
- The repeat review needs only M1, C1, any non-material edits and the rebuilt Repository Intelligence.

**Outcome: Corrections required**

Relevant files:
- `/tmp/rv177p12v/governance/reviews/issue-177-2026-12-25-p-2026-12-verification-implementation.md`
- `/tmp/rv177p12v/evidence/primary/2026-he-enterprise-2x-mandate.md`
- `/tmp/rv177p12v/evidence/primary/2026-agarwal-spec-driven-development-practice.md`
- `/tmp/rv177p12v/governance/memory.md`
- `/tmp/rv3s_sonnet/orig/` (originals and extracted text)
- `/tmp/rv3s_sonnet/scripts/cc.txt` (`claim_check.py` output)
