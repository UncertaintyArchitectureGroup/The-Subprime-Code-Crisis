# Issue #177 (HUM-3): matrix update, independent review against the originals, part A

**Outcome: `Confirmed`.** For P-2026-31, P-2026-32, P-2026-33, P-2026-34 and P-2025-03, the matrix rows and card sentences are confirmed against the originals on head `aadf050`. All five originals were opened. There are no material findings and five non-material ones.

- **Reviewer:** `claude-sonnet-5-6`, additional independent review, 2026-12-25.
- **Author of the change:** `claude-fable-5-2`. The briefs were written by opus-model sessions, as stated in the task.
- **Reviewed head:** `aadf050c7610b694a55d996d9c82f55a45a1d539`. **Base:** `5253ad9`.
- **Access to the author's notes or session:** none. The worktree `/tmp/rv177m4` was not edited, and `git status` was clean.
- **Model-diversity limit:** this is the same model as reviews 1 to 3 and blind rater A.

## Start-of-work declaration

- **Active issue and live plan:** #177 (AC-6). The live plan is #143 according to the repository files. GitHub was not opened.
- **Role:** `independent-reviewer`, with role-scoped reading.
- **Maintainer approval:** not verified. The maintainer decisions in the records are the author's statements.
- **Flow:** independent review of hypothesis-register rows. No source state changes under review by me.
- **Files in scope:** the HUM-3 card, its three matrices and the briefs of the five sources.
- **Source IDs:** P-2026-31, P-2026-32, P-2026-33, P-2026-34 and P-2025-03. P-2023-03, P-2026-10 and P-2026-11 only for their card sentences.
- **Evidence review required:** No.
- **Integration audit required:** No new audit. The register rows are checked against brief and original.
- **Content synchronization assessment:** not required for this read-only report, which changes no file.
- **Independent reviewer available:** Yes (this review).
- **Substantive-change discussion:** not triggered.

## Read in full (first line to last)

- **Repository rules:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- **Role and skills:** `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- **Playbooks:** `independent-review.md`, `integration-audit.md`, `hypothesis-evaluation.md`, `status-model.md`, `templates.md`, `content-synchronization.md`, `pr-process-and-synchronization.md`.
- **HUM-3:** the pre-registration record, `card.md`, the three matrix files, the 2026-12-25 implementation record and the review 1 report.
- **Briefs:** P-2026-31, P-2026-32, P-2026-33, P-2026-34, P-2025-03, P-2023-03, P-2026-10, P-2026-11.
- **Originals:** the layout texts of my five sources.

Read only in part, none of them on the mandatory list: `state.toml` and the governance diff, parts of the 2026-12-17 implementation record, and the result passages of the three extra originals.

## Originals opened

Each was fetched with one `curl -sL` into `/tmp/rvA-orig`, returned HTTP 200, and was converted with `pdftotext`. No refused host was requested.

| Source | Address and version | sha256 of PDF | Brief's hash |
| --- | --- | --- | --- |
| P-2026-31 | `https://arxiv.org/pdf/2611.22793v1` | `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d` | matches |
| P-2026-32 | `https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.67/LIPIcs.ESEM.2026.67.pdf` | `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f` | matches |
| P-2026-33 | `https://arxiv.org/pdf/2605.30208v2` | `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153` | matches |
| P-2026-34 | `https://arxiv.org/pdf/2607.05677v1` | `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | matches |
| P-2025-03 | `https://arxiv.org/pdf/2510.10165v3` | `446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e` | matches |
| P-2023-03 | `https://arxiv.org/pdf/2302.07427v2` | `eb6d2ca1794d709f5c3fe6b1133211bbe6f4ac309e801106e73fd5e4b968456a` | none recorded |
| P-2026-10 | `https://arxiv.org/pdf/2604.18538v1` | `8ed0fe3361656d014d953626e3358504bd515bbf456af5d01d722727d7bab2b0` | none recorded |
| P-2026-11 | `https://arxiv.org/pdf/2604.19931v1` | `37173a2a4ba86bd236bc3ede9099ff6eb4872e7f1479e3df36d10cf36f3dbaa0` | none recorded |

## Commands and results

A fresh `git clone` of the worktree was made at `/tmp/rvA-clone`, checked out at `aadf050`.

`python3 -m tools.repository_validator` returned "Repository contract passed."

`python3 tools/claim_check.py <brief> --source <text>` was run with both layout and `-raw` text. Counts are found / not found.

| Source | Text used | Quotes | Numbers | What was not found | Text sha256 |
| --- | --- | --- | --- | --- | --- |
| P-2026-31 | layout; raw gives the same | 50 / 0 | 225 / 20 | figure reads (Figures 5 and 6) | layout `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536` |
| P-2026-32 | layout; raw gives the same | 49 / 0 | 234 / 10 | Figure 1 reads and "95%" bootstrap bands | layout `b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926` |
| P-2026-33 | raw | 71 / 0 | 129 / 7 | figure reads and derived values | `bb02cff8fe0df20a0b1fee7b550a8d984c57f794de99b706a183cf4ea2ccd3d8` |
| P-2026-34 | raw | 65 / 0 | 221 / 14 | Figure 3 reads, a sign form, an issue number | `3e0fc474aa15ab3a51abf9fd96513ed53dfe90ec9ec403b27208758007d3488d` |
| P-2025-03 | layout; raw gives the same | 0 / 0 | 60 / 11 | derived percentages and intervals only | layout `531863211206ed295d31617817417a20ee7c1112e1220920d253bb46156e388a` |

- **Layout runs for the two-column papers:** quotes were 28 found / 43 not found for P-2026-33 and 11 / 54 for P-2026-34. This is a column-order artefact, since the raw runs find all of them.
- **Derived values recomputed (`python3 -I`):** +43.5% [31.5, 56.7]; −19.3% [−27.6, −10.1]; +17.7% [10.6, 25.3]; +6.5% [−0.9, +14.4]; +10.4%, −14.1%, +8.2% and +5.4%. All match.
- **Extra sources:**
  - P-2023-03 (raw): quotes 13/0, numbers 90/0.
  - P-2026-10: quotes 6/1 (split by a page header; present in the text), numbers 61/1 ("0.99" is printed ".99").
  - P-2026-11 (raw): quotes 7/1 (a symbol), numbers 82/0.
- **Not run:** unit tests, `evidence_state_check`, RI `verify` and the Repository Gate.

## Per source

| Source | Rows (all `Cannot distinguish` / `Weak`) | Card sentences against the original | Direction | Strength basis |
| --- | --- | --- | --- | --- |
| P-2026-31 | premise, mechanism, remedy | Confirmed: +0.099 (0.036), Table 2; additions −14.1%, Table 4; hazard ratios 1.042 and 0.785, Table 5. Contributor AI use is not observed (footnote 8). | Right. The exposure is a receiver-side tool, and content per receiver, active time and later understanding are not measured. | Agrees: self-selected difference-in-differences with four major concerns. No mark would change `Weak`. |
| P-2026-32 | premise, mechanism | Confirmed: PR size within developers, adjusted p 0.805 (§4.1); control comparisons, adjusted p 0.090 to 0.877 (Table 4). | Right. Description length +76.8% is more text per PR, not content per receiver, and the brief records it. | Agrees: three major concerns. |
| P-2026-33 | premise, mechanism, remedy | Confirmed: +105.9% per human-landed diff; +51% diffs per developer per month; no reviewer count. See N1. | Right. The revert and incident results compare selected with unselected diffs, which selection predicts. | Agrees: descriptive telemetry, and the E3 cap also applies. |
| P-2026-34 | premise, mechanism | Confirmed: PR openings 5.1 to 6.3 (§IV-B3); commits 19.2 to 7.7 (§IV-B1); no comparison group. See N2. | Right. | Agrees: before/after without controls. |
| P-2025-03 | premise | Confirmed: +6.5% [−0.9, +14.4] (Table 11); repositories reviewed β = .0530, p = .006 (Table 12). Reviews are counts of PRs. See N3 and N5. | Right. The reviews interval includes zero, and content is not measured. | Agrees: quasi-experimental, two major concerns and indirect fit. |

Card sentences on P-2023-03, P-2026-10 and P-2026-11 also match their originals:

- **P-2023-03:** 59.1 against 49.8; one-week results favour Codex on all three measures; error rate 1.58 against 0.99, p = .042.
- **P-2026-10:** 22 participants; decrement −18.88, adjusted p .054; absolute difference p = .529.
- **P-2026-11:** 4.75 against 5.70, p = .18; 62 of 97 completed.

I found no result in any of my five originals that would make a row `Supports` or `Weakens` under the pre-registration.

## Findings

**Material: none.**

All five findings are non-material. Applying any of them would change the head, so this confirmation covers `aadf050` only. They can wait for the next card change. If applied, the register must be rebuilt.

All are in `/tmp/rv177m4/research/hypotheses/HUM-3/card.md`.

**N1. Lines 414-416: which RADAR diffs have the lower rates.** Table 4 and the abstract report the rates for RADAR-*reviewed* diffs (535,290), not landed ones (331,720). Some passages of the paper also read as "reviewed and landed", so this is wording.

Present:
```
- Meta's RADAR (P-2026-33) lands selected low-risk diffs with lower revert and
  production-incident rates than other diffs; eligibility selects lower-risk
  diffs by construction, so selection predicts the same result.
```
Replacement:
```
- Meta's RADAR (P-2026-33) reviews and lands diffs selected as low-risk; the
  diffs it reviewed have lower revert and production-incident rates than other
  diffs; eligibility selects lower-risk diffs by construction, so selection
  predicts the same result.
```

**N2. Lines 345-347: only one of two P-2026-34 changes is qualified.** The pull-request rise is caveated but the commit fall is not. §IV-B1 says the negative commit trend in the time-series models is not significant in the main cohort, and is significant in the validation cohort. The brief records this.

Present:
```
  to 6.3 and commits per repository-month falling from 19.2 to 7.7 after the
  first logged AI chat; there is no comparison group, and the pull-request
  rise is not reliable in the time-series models.
```
Replacement:
```
  to 6.3 and commits per repository-month falling from 19.2 to 7.7 (both
  means) after the first logged AI chat; there is no comparison group, the
  pull-request rise is not reliable in the time-series models, and the negative
  commit trend in those models is not significant in the main cohort (it is in
  the validation cohort).
```

**N3. Line 383: P-2025-03's neighbour of "displaced work" is not named in the mechanism text.**

- The original has core contributors making fewer commits (−19.3%, Table 13) while reviews rise (interval includes zero). The brief records this.
- Leaving it out of the matrix was a recorded decision: the 2026-12-17 implementation record says none of that group "scales a review outcome to content per receiver". That reason would equally apply to some rows that were entered.
- A row would be `Cannot distinguish` / `Weak`, would need E6 rating and would change no verdict. Whether to add one is the maintainer's or author's choice.

Present:
```
  ALT-5 predict the same observations.
```
Replacement:
```
  ALT-5 predict the same observations. Xu et al. (P-2025-03), not a row of this
  matrix, have core contributors making fewer commits (−19.3%, derived) while
  their formal reviews rise by 6.5% (interval includes zero): counts that
  neighbour the displaced-work response, without active time or content.
```

**N4. Lines 411-413: the comparator for the P-2026-31 merge times is missing.** Table 5 compares Copilot-reviewed pull requests with other pull requests. It is not a comparison of adopting with non-adopting maintainers.

Present:
```
- With an AI reviewer (P-2026-31), human pull requests merge sooner (hazard
  ratio 1.042) and bot pull requests later (0.785), and maintainers review
  more pull requests after adoption.
```
Replacement:
```
- With an AI reviewer (P-2026-31), human pull requests it reviewed merge sooner
  (hazard ratio 1.042) and bot pull requests it reviewed later (0.785) than
  pull requests it did not review, and maintainers review more pull requests
  after adoption.
```

**N5. Line 177: a control is missing from the P-2025-03 estimates.** Tables 11 and 12 control for the contributor's own pull-request count. The 2026-12-17 record already lists this as not applied.

Present:
```
language-availability difference-in-differences: formal pull-request reviews
```
Replacement:
```
language-availability difference-in-differences, with the contributor's own
pull-request count controlled: formal pull-request reviews
```

## Limits

- **Same model:** reviews 1 to 3, blind rater A and I are all `claude-sonnet-5-6`, and the author is also a Claude model. Shared blind spots are possible.
- **Coverage:** this is part A only. The other ten sources' rows and marks are not covered. P-2023-03, P-2026-10 and P-2026-11 were checked only for their card sentences.
- **Figure reads:** values read off figures were not re-verified, except that P-2026-31 Figure 5 was viewed and is consistent with the brief.
- **Not verified:** GitHub, the issue scope and the maintainer decisions.
- **No verdict of my own** is assigned.

## Paths

- `/tmp/rv177m4/research/hypotheses/HUM-3/card.md`
- `/tmp/rvA-orig/` (originals, texts and claim-check outputs)
- `/tmp/rvA-clone/` (clone used for the commands)
