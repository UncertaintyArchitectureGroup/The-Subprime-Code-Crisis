# Issue #177 (HUM-3): final review, check of the corrections

- **Reviewer:** `claude-sonnet-5-6`, independent-reviewer role, clean session, no author notes.
- **Author of the change:** `claude-fable-5-2`.
- **Independence limit:** `claude-sonnet-5-6` also wrote the four parts of the final review whose corrections are checked here. It was also a rater and reviewer of earlier changes of this issue. This check is not independent of those at the model level.
- **Date:** 2026-12-25.
- **Reviewed head:** `3f62c87f99242a00f676ab901c80451acc998db0`. **Base:** `9c6801965a93168190436a299c3c3c7eee4f2729`. Worktree `/tmp/rv177g1`.

## Outcome: Corrections required

There is one material finding: the Source Registry does not record the newer version that caused the reset. The corrections to the card are applied and true. No row, direction, strength, count or verdict changed.

**Round limit.** If the maintainer counts the final review and this check as the same change, this is its second `Corrections required`. `AGENTS.md` and `governance/independent-review.md` then say the maintainer decides how to proceed, and the author does not start a third round alone.

## Start-of-work declaration
- **Issue and plan:** #177 (AC-8); #143.
- **Flow:** repeat independent review (corrections and what they touched), including the Flow C state reset of P-2026-12.
- **Scope:** the diff `9c68019..3f62c87`, P-2026-12, and the two edited issue comments.
- **Evidence review or integration audit:** neither is performed.
- **Content synchronization assessment:** not required, because this review is read-only.
- **Substantive-change discussion:** not triggered.
- **Independent reviewer available:** yes, with the limit above.

## What was read
- **In full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, the review skill, `independent-review.md`, `status-model.md`, `integration-audit.md`, the four final-review records, the implementation record, the work record, the HUM-3 card and `state.toml`.
- **In part:**
  - `hypothesis-evaluation.md`: judging evidence by fit, and E3 to E8.
  - The P-2026-12 brief: the top, the audit and review sections, and the lines on the mandate.
  - The other briefs: the lines that carry the facts listed under check 2.
  - `evidence/SOURCES.md`: the P-2026-12 row and searches.
  - `nodes/COD.md` and `nodes/REV.md`.
  - The #146 review records and reset commits, used as precedent.
- **GitHub (read only):** comments 8071236185 and 8071236413, #143, #177 and PR #231.

## Pages opened
| Page | Result | SHA-256 |
| --- | --- | --- |
| https://arxiv.org/abs/2607.01904 (into a new directory under `/tmp`) | HTTP 200. v4 listed, "Tue, 1 Dec 2026 01:06:45 UTC". v3 is "Tue, 10 Nov 2026" | `90e7e70a591db13413fbde302a3b8536efc6c13df4d132bacc7c30c4d70f6495` |
| https://arxiv.org/abs/2607.01904v3 (status code only) | HTTP 200 | not hashed |

No original paper was opened, because this check does not repeat the row checks. `claim_check.py` was not run for the same reason. No host was refused.

## Commands and results (fresh clone, `/tmp/rv2-clone`)
| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 9c68019 --head HEAD` | passed |
| `hypothesis_register.py build`, then `git status --short` | no change, so the register is exactly the build |
| `git diff --stat 9c68019 HEAD -- research/hypotheses/HUM-3/matrix*` | empty |
| `hypothesis_register.py status`, base against head | only the HUM-3 next action differs; verdicts are the same |

The worktree stayed clean at `3f62c87`.

## Checks

**1. Findings applied.** A script compared the replacement texts with the card, the register and the comments, ignoring line wrapping.

| Finding | Result |
| --- | --- |
| Part A M1, both cells | exact |
| Part A M2 | different text, justified (see below) |
| Part B 1 | card sentence and state values exact; the brief note keeps the reviewer's two sentences and extends them |
| Part B 2 | exact |
| Part C 1 | exact |
| Part D M1, M5, M6 | exact |
| Part D M2, M3, M4 (comments) | exact |

- **Part A M2.** Adding the Flow C re-review is necessary and true. Dropping "final review" is true once this change is confirmed and merged, and part A itself allowed for that case. The record's stated reason does not mention that dropping (N3).
- **Part B 1, the note.** The added state and origin sentences are true.

**2. Truth of the new text.** The facts match the briefs:

| Source | Fact checked |
| --- | --- |
| P-2026-31 | human additions −14.1% |
| P-2026-32 | adjusted p 0.805 |
| P-2026-35 | ρ = +0.02 |
| P-2026-38 | none detected for professionals and researchers |
| P-2023-03, P-2026-10, P-2026-11 | wording matches the card's prose |
| P-2026-14 | 0.741 against 0.750 |
| P-2026-17 | self-recorded times, students |
| P-2026-05 | a quiz on the Trio library |
| P-2026-13 | p > 0.1 |
| P-2026-12 | the June 2025 goal in merged pull requests per engineer |

No non-significant result in the new text is worded as no effect. The `state.toml` line is true, and #143 was updated on 2026-12-25.

**3. Reset of P-2026-12.**
- The registry row and the front matter agree: `Needs re-review` / `Needs re-verification` / —. No `verification_id` is present.
- The dated section at the top of the brief is true.
- v4 is confirmed.
- **Matrix rows that cite the source:**

| Matrix | Direction and strength |
| --- | --- |
| HUM-3 premise | Supports, Weak |
| HUM-3 mechanism | Cannot distinguish, Weak |
| HUM-3 remedy | Cannot distinguish, Weak |
| COD-1, activity versus delivery output | Cannot distinguish, Weak |
| COD-1, correct accepted useful change | Weakens, Weak |
| COD-2 | Cannot distinguish, Weak |
| REV-1, demand/capacity mechanism | Cannot distinguish, Weak |
| REV-1, review-process component | Supports, Moderate |
| REV-2, specified combination | Cannot distinguish, Weak |
| REV-2, tested AI review aids | Cannot distinguish, Weak |

- **What the rules require for these rows before the re-review:** no change to any row, direction, strength or verdict. The register is a non-resetting path, and no rule I found requires a matrix row to rest on a `Verified` source. The #146 repeat review read the rule the same way: rows were kept and no verdict was raised.
- **What the rules require for the version:** "record the new version and preserve version history". See M1.
- **Notes in the other cards:** I found no rule that requires them, though earlier practice added them (N1).

**4. Comments.** The three replacement texts are present exactly. The edit notes dated after the final review are true, and both comments show an update at 19:40. The older note on screening in #147 predates this change and I did not re-check its history.

**5. Records.**
- The counts are right: ten originals opened (1 + 4 + 5), three not opened, 49 rows, and eight corrected places in the card (3 cells, 1 premise paragraph, 1 self-check sentence, 2 remedy sentences, *Next*).
- The list of matrices in memory and in the record matches the grep.
- The CHANGELOG entry and the memory line are true.
- The work record is consistent. Its `independent_review` placeholder is expected.

**6. No assessment change.** Confirmed (see commands).

## Material findings

### M1. The Source Registry does not record arXiv v4

**Location:** `evidence/SOURCES.md` line 68, citation cell.

**Problem.**
- The row is reset to `Needs re-review`, but it names only v3 and gives no reason. A reader of the canonical identity registry cannot tell that a newer version exists.
- `governance/status-model.md`, Flow C, says to record the new version and preserve version history.
- In both earlier resets of this kind the registry citation named the unreviewed version: P-2026-04 (commit `a8cd7dd`) and P-2025-02 (commit `1e81a98`). The #146 repeat review required it for P-2025-02 (finding N-1).
- The brief, card and CHANGELOG do record v4, so the fix is small and changes no state.

**Present text:**
> `arXiv v3, 11 November 2026 (submitted 3 July); preprint`

**Replacement:**
> `arXiv v3, 11 November 2026 (submitted 3 July) (reviewed version, still served at its own URL); arXiv v4, 1 December 2026, is not yet reviewed (Flow C); preprint`

**Apply in:** that registry cell only, then rebuild Repository Intelligence. The v3 date is left as it is; part B's point that history shows 10 November belongs to the re-review.

I tried this edit in the scratch clone. The validator, evidence-state check, gate and RI build and verify all passed.

## Non-material points

- **N1. COD and REV cards carry no version note.** Their prose and rows present He et al. figures without saying that v4 awaits review. The implementation record, CHANGELOG and memory do disclose the bearing. A suggested dated paragraph for `research/hypotheses/nodes/COD.md` and `nodes/REV.md`, followed by a register build:
  > **Version note, 2026-12-25 (#177):** every use of He et al. (P-2026-12) in these cards describes arXiv v3. A v4 of 1 December 2026 is not yet reviewed; the source is `Needs re-review` pending a Flow C re-review. No row or verdict changes until then.
- **N2. Old state sentences remain in the brief.**
  - *Repository integration audit* still says "proposed **Verified**", and *Citation, version and access* says v3 is "the current version". Neither is under a dated heading, so "dated sections below are history" does not clearly cover them.
  - Suggested replacement for the note's last sentence: "This section supersedes every state and current-version statement below, including those in *Citation, version and access*, *Repository integration audit* and *Independent review*."
- **N3. Three small gaps in the implementation record.**
  - Item 2 does not say that "final review" was dropped. Add: "The final review is no longer named as remaining, as part A allowed for a change that lands after confirmation."
  - "N1 to N3 would change briefs" is not quite right: part C N1 also offered an optional card wording.
  - "Results are in the PR": no PR for this branch was open when I checked.
- **N4. *Next* leaves out an owed decision.** The model-diversity decision is listed in the record but not in the card. Suggested ending: "…the maintainer's decision on the unavailable model-diversity check, and the maintainer's acceptance (AC-8)."
- **N5. One result without a size rise is still only in the prose.** The code-to-review cell could add: "P-2026-04, no significant change in lines added per pull request (agents, −221.8, standard error 239.0, at month 12; imprecise)".
- **N6. "Aimed at the very count in this ratio" is slightly loose.** The goal counts merged pull requests; the ratio uses total pull-request volume. This is the part B reviewer's own wording.
- **N7. After merge.**
  - #143 says 105 sources are `Verified`; it will be 104.
  - The #147 and #148 comments cite P-2026-12 without mentioning the reset.

## Limits
- This is a check of the corrections only. Rows were not re-checked against originals.
- v4 was confirmed from the listing; its content was not read or compared.
- The other briefs were read only at the lines that carry the facts above.
- The model-level non-independence stated at the top applies. This is not the model-diversity check.
