# Issue #177 (HUM-3): final review, part B

**Outcome: Corrections required** (two material findings). No row direction, row strength or verdict in part B needs to change.

- **Reviewer:** claude-sonnet-5-6, clean session, no access to the author's notes.
- **Authors:** claude-fable-5-2 (HUM-3 card, matrices and records; earlier parts claude-opus-5-6 sessions); briefs mostly claude-opus-5-6.
- **Independence limit:** claude-sonnet-5-6 was also a blind rater and the reviewer of earlier changes of this issue, so this review is not independent of those at the model level.
- **Date:** 2026-12-25.
- **Reviewed head:** `main` at 9c6801965a93168190436a299c3c3c7eee4f2729, worktree `/tmp/rv177f2`. Nothing there was edited, committed, pushed or commented on.

## Start-of-work declaration
- **Issue:** #177. The live issue and master plan #143 were not opened; scope comes from the task. `governance/memory.md` was not read.
- **Role and flow:** independent-reviewer; independent review of completed work.
- **Scope:** the 2026-12-17 rows for P-2026-12, P-2025-11, P-2026-04 and P-2026-16, and the card text about them.
- **Evidence review or integration audit:** neither is performed or changed.
- **Content synchronization:** not required, because this is read-only.
- **Substantive-change discussion:** may be triggered by finding 1.

## What was read
- **Rules:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the `independent-review` skill, `governance/independent-review.md`, `status-model.md`, `integration-audit.md`, and the named sections of `hypothesis-evaluation.md` (including direction and certainty).
- **HUM-3:** `card.md`, the three matrices, `state.toml`.
- **Records:** the pre-registration; the part-B pairs and runs in the strength-rating record; *Directions*, caps and assessment lines in the implementation record. Earlier matrix reviews were searched, not read whole.
- **Sources:** the four registry rows and the four briefs.

## Originals

| Source | URL | Result | SHA-256 |
|---|---|---|---|
| P-2026-12 v3 HTML | https://arxiv.org/html/2607.01904v3 | opened | `372174c983a460c04dc41a0b1c46b416c69458e70a6785f01a7b9a2d9c412a8a` |
| P-2026-12 v3 PDF | https://arxiv.org/pdf/2607.01904v3 | opened | `93ce175ade29f909fffb0985f8c3647b75fc5bb8b3fab8f9a313c8df101a0076` |
| P-2026-12 abstract page | https://arxiv.org/abs/2607.01904 | opened, shows **v4** | `90e7e70a591db13413fbde302a3b8536efc6c13df4d132bacc7c30c4d70f6495` |
| P-2026-12 v4 HTML | https://arxiv.org/html/2607.01904v4 | opened | `3bde33c1b0430e6f4aa9f35aa3ec06c9b7550962efc4d92a78ee51dc592b639a` |
| P-2025-11 | https://www.faros.ai/blog/ai-productivity-paradox-report-2025 | **not opened** (proxy 403) | — |
| P-2026-04 | https://fion.ac/jellyfish.pdf | **not opened** (proxy 403) | — |
| P-2026-16 | the linuxfoundation.org PDF named in the brief | **not opened** (proxy 403) | — |

No workaround was tried for the three refused hosts, and no WebFetch retry. The briefs name no alternate copy of these three. **Their rows are reviewed against the briefs only.**

## Commands and results
- `repository_validator`: passed.
- `evidence_state_check`: passed. It does not detect finding 1.
- `hypothesis_register.py check`: the register matches the cards.
- RI `verify`: fresh.
- `unittest discover`: 298 tests, OK.
- **Repository Gate:** not run, because the head is `main` and there is no candidate diff.
- **E7, P-2026-12** (`claim_check.py`):
  - Against v3 HTML converted to text (SHA-256 `27d1d488e2421109b3b651ecc030d3f0a32c8c4e8b5896fccee2816651493fed`): numbers 129 found, 0 not found; quotes 19 found, 13 not found. I checked the 13 by hand and all are in the text; the misses come from LaTeX and markup.
  - Against v4 text: numbers 129/0; quotes 16 found, 16 not found. Some of the extra misses are sentences v4 removed or rewrote.
- **E7, other three briefs:** not checked (no original).
- **Recomputed by script:**
  - 3.1 / 1.5 = 2.07.
  - Chen lines per PR: −221.76 / 1,208.23 = −18.4%, interval −57.1% to +20.4%.

## Checks per source

| Source | Card statements against brief | Against original | Direction | Strength (my derivation) | E3 cap | Brief state and `current_use` |
|---|---|---|---|---|---|---|
| P-2026-12 | match | v3 figures confirmed: 3.1×, 1.5×, 2.0×, 35→61, 89→68%, ~39→~21%, ~19→~84%, lead time, revert rate | premise `Supports`, mechanism and remedy `Cannot distinguish`: agree | `Weak` ×3: descriptive series, two major concerns (confounding, precision), indirect fit | does not apply: academic authors, company only shared data, no funding statement in v3 | `Verified` / 2026-11-30, lists the register; **superseded version, finding 1** |
| P-2025-11 | match (+154%, +98% per developer, review time +91%) | not opened | `Cannot distinguish` ×2: agree | `Weak`: grey literature, two major concerns | applies (vendor's own customers) | `Verified`, lists the register |
| P-2026-04 | match (more PRs per worker, −221.8 (239.0), relative merge-time increase, upward drift) | not opened | `Cannot distinguish` ×2: agree | `Weak`: quasi-experimental, five major concerns | applies (named in the rubric) | `Verified`, lists the register |
| P-2026-16 | match (59%, 64% large, 46% small, solo maintainers) | not opened | `Cannot distinguish` ×2: agree | `Weak`: self-selected descriptive survey | does not apply (not a vendor's own users) | `Verified`, lists the register |

The matrix values match the third rating run. The non-significant Chen lines-per-PR result is worded correctly, with its range.

**Is `Supports` right for P-2026-12?** Yes, narrowly.
- The source reports both components at one handoff: PR count per reviewer, and PR size. The comparator is the January–April 2025 baseline, under measured AI use.
- The falsifier (stable or lower volume per receiver) is not met.
- It does not attribute the per-reviewer ratio to AI use. ALT-5 (the mandate and other organisation-wide changes) and ALT-3 (the target counts PRs) predict the same rise in count (finding 2).
- On ALT-3, the authors' checks argue against PR splitting. They also note that longer PRs may reflect more verbose AI code, which a receiver still has to read.

## Material findings

### 1. P-2026-12 has a newer version (v4), and the repository still says v3 is current and `Verified`
**Location:** `evidence/SOURCES.md` line 68; `evidence/primary/2026-he-enterprise-2x-mandate.md` (front matter; "arXiv **v3**, the current version"); `research/hypotheses/HUM-3/card.md`, whose only `Supports` row rests on it.

**Problem:** arXiv lists v4, submitted 1 December 2026, the day after the last version check (30 November). This is a changed source, so `AGENTS.md` requires an immediate Flow C reset of both states and `Last verified`.

**What I compared (not a full re-review):**
- The RQ3 review figures, Table I, Table IV, median PR size and the reviewer-pool sentence are unchanged.
- v4 changes the interpretation:
  - The shift of review onto automation "reached all developers at once" and is not part of the adoption effect.
  - The company-level effect of AI lies somewhere between about 1.5× and 2.09×, and the authors' data cannot place it.
  - The model-release analysis was replaced.
  - Some text the brief quotes is gone, for example "the gain cannot be attributed to particular model releases".

**Fix:**
- In the registry row for P-2026-12, replace `| Reviewed brief | Verified | 2026-11-30 |` with `| Needs re-review | Needs re-verification | — |`.
- In the brief front matter, set:
  - `evidence_review = "Needs re-review"`
  - `integration_audit = "Needs re-verification"`
  - `last_verified = "—"`
- Add a dated note at the top of the brief: "2026-12-25: arXiv v4 (submitted 1 December 2026) supersedes v3. This brief and every use describe v3 until the Flow C re-review."
- In `card.md`, after "it is one AI-forward firm." add: "These figures are from arXiv v3 of He et al.; a v4 of 1 December 2026 is awaiting re-review (Flow C)."
- Rebuild the register with `python3 tools/hypothesis_register.py build`, and rebuild RI.
- Then route the Flow C re-review.

**Outside part B:** P-2026-12 also has rows in other cards (COD, REV, ALT), so those uses are affected too. The maintainer should decide whether the re-review happens inside #177 or in its own issue. The reset itself is not optional.

### 2. The premise text omits the concurrent mandate behind the only supporting row
**Location:** `research/hypotheses/HUM-3/card.md`, *Premise* paragraph (about lines 160–163), and the built `report/appendices/mechanism-hypotheses.md`.

**Problem:** the text lists why the support is narrow, but never says that in June 2025 the firm set a goal of doubling merged PRs per engineer. This is the pre-registered ALT-5 rival (a concurrent policy change) inside the source itself, and it targets the very count in the ratio (ALT-3). The brief records the mandate, and that the source does not say how it was handled for the review series. An earlier E6 resolution noted that the mandate aimed at PR counts, but the card does not say so.

**Present text:**
> per reviewer is not computed as one measure; adoption was not randomised; and
> it is one AI-forward firm.

**Replacement:**
> per reviewer is not computed as one measure; adoption was not randomised; it
> is one AI-forward firm; and in June 2025 that firm set a goal of doubling
> merged pull requests per engineer, a concurrent change (ALT-5) aimed at the
> very count in this ratio (ALT-3), which the per-reviewer series does not
> separate from AI use.

**Apply in:** `card.md`, then rebuild the register and RI. The matrix, assessment line and verdict stay as they are. Make this edit together with the card sentence in finding 1.

## Non-material points
1. **PR size in the model.** "The developer-level model has average pull-request size higher with adoption" is true of Table I. In the authors' month-fixed-effects variant, lines per PR is only +0.11 (p < 0.10; Table VIII in v3), and lines per developer is +0.06 with no marker of significance. The brief records neither. Add both at the Flow C re-review, and soften the card clause to "the developer-level baseline model".
2. **`start: Moderate`.** The row was rated on the descriptive series, which by itself would start at `Very low`. Earlier reviews accepted the Table I design as the start. Certainty is `Very low` either way.
3. **What the 2.0× counts.** It divides all PRs by the reviewer pool, including PRs with no human review (human coverage ended at 68%). So it measures offered volume more than volume actually read.
4. **A per-reviewer observation is missing.** The median reviewer's commented reviews stayed flat while silent approvals roughly doubled (Figure 7). The brief does not record this. It fits both a larger count per receiver and shallower checking.
5. **Reviewer pool.** The card correctly says the brief records no definition. The original calls it "the pool of developers acting as reviewers" and gives no further counting rule.
6. **Comments point the other way on depth of checking.** The *Waiting and coverage* bullet omits that comments rose: He et al. AI-labelled PRs at equal size (+0.083 log points), and Chen and Stratton (+0.629 comments per PR). Neither is scaled to volume, so no row changes. One sentence would keep the contrary observation visible.
7. **Version date.** The registry and brief date v3 as 11 November 2026; arXiv's history and HTML header say 10 November (UTC). Fix this during Flow C.
8. **Dated history.** The four briefs' "cards this source bears on" and "locations" sections do not mention the HUM-3 rows. The register path is non-resetting and is listed in `Current use`.

## Other uses sampled
The *Origin* paragraph, the code-to-review handoff line, the premise *Method fields*, and the P-2026-12 sentences in the remedy and mechanism prose. No material defect beyond findings 1 and 2.

## Limits
- Three of the four originals were not opened, so their figures were not checked against the sources.
- P-2026-12 figures were not inspected as images, and v4 was compared only where the card relies on it. That comparison is not a Flow C re-review.
- Other parts of the final review (parts A, C and D) are not covered.
- This outcome confirms nothing for verification purposes.

Scratch copies are in `/tmp/s177f-b-orig`, `/tmp/s177f-b-orig4` and `/tmp/s177f-b-work`.
