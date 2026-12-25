# Issue #177 (HUM-3): matrix update, independent review against the originals, part B

**Outcome for part B: `Confirmed`.** For P-2026-35, P-2026-36, P-2026-37, P-2026-38 and P-2023-03, the 8 matrix rows and the card sentences are confirmed against the originals on head `aadf050`. All five originals were opened. I found no material finding and three non-material ones. This says nothing about the sources in the other parts.

- **Reviewer:** `claude-sonnet-5-6`, role independent-reviewer. Date 2026-12-25.
- **Author of the change:** `claude-fable-5-2` (as stated in the task). The briefs were written by opus-model sessions (as stated in the task).
- **Limit:** I am the same model as reviews 1 to 3 and blind rater A.
- **Head and base:** `aadf050c7610b694a55d996d9c82f55a45a1d539`, base `5253ad9` (`5253ad904eb7fc44108fa47d6ff1ba15a181815b`).
- **Authority:** this report carries no user authority.

## Start-of-work declaration

- **Active issue:** #177, AC-6. Live plan #143. I did not see the project thread, so scope approval and maintainer decisions are the author's unverified statements.
- **Role:** independent-reviewer, with role-scoped reading (`AGENTS.md`, *Agent roles and harness*).
- **Flow under review:** hypothesis assessment (matrix update).
- **Source IDs:** P-2026-35, P-2026-36, P-2026-37, P-2026-38, P-2023-03.
- **Evidence review of new sources:** no.
- **Integration audit:** the register-row check only.
- **Content sync:** nothing changed by me; this review is read-only.
- **Independent review:** available, and this is it.

## Read in full, first line to last

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`.
- The *Hypothesis register rows* paragraph of `governance/integration-audit.md`.
- `governance/hypothesis-evaluation.md`, lines 255 to 714, which cover the required sections.
- The pre-registration record, the HUM-3 `card.md` and its three matrix files, the implementation record and the review 1 report. All records are under `governance/reviews/issue-177-*hum3*`.
- The five briefs.
- The five originals.

`CONTRIBUTING.md` was not needed because I opened no PR. No mandatory item was read only in part.

## Originals opened

Each was fetched with `curl -sL`, one try per URL, all HTTP 200. No host refused.

| Source | URL | SHA-256 of the PDF | Against the brief |
| --- | --- | --- | --- |
| P-2026-35 | https://arxiv.org/pdf/2606.22721v1 | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches |
| P-2026-36 | https://arxiv.org/pdf/2606.26505v2 | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | matches |
| P-2026-37 | https://arxiv.org/pdf/2508.11034v2 | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | matches |
| P-2026-38 | https://sscalabrino.github.io/files/2026/TSE2026MoreCodeLess.pdf | `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | matches |
| P-2023-03 | https://arxiv.org/pdf/2302.07427v2 | `eb6d2ca1794d709f5c3fe6b1133211bbe6f4ac309e801106e73fd5e4b968456a` | brief records no hash |

## Commands and results

These ran in a fresh `git clone` of the worktree at `aadf050` (`/tmp/rvB4_clone.hBkHzW/repo`).

- `python3 -m tools.repository_validator`: "Repository contract passed.", exit 0.
- `python3 tools/claim_check.py <brief> --source <text copy>`:

| Brief | Text copy | Quotes found / not found | Numbers found / not found | Exit |
| --- | --- | --- | --- | --- |
| Yu | raw and default modes, same result | 36 / 0 | 192 / 24 | 0 |
| Khojah | default mode (`1d1d1fd0…`, the brief's hash) | 41 / 0 | 125 / 23 | 0 |
| Khojah | layout mode | 13 / 28 (two-column line breaks) | 125 / 23 | 1 |
| Collante | layout mode (`20e9e6ed…`, the brief's hash) | 41 / 0 | 141 / 0 | 0 |
| Martin-Lopez | default and raw modes, same result | 50 / 0 | 254 / 7 | 0 |
| Kazemitabaar | default and raw modes, same result | 13 / 0 | 90 / 0 | 0 |

The numbers not found were checked by hand. They are figure readings (checked against rendered pages of Yu Figure 2, Khojah Figures 5 and 6, and Martin-Lopez Figures 1 and 3), derived values (for example 2,494 − 400 = 2,094, 47/69 = 68% and 21/90 = 23.3%), or repository identifiers and date fragments. I found no error.

## Per source

| Source (rows) | Card sentences against the original | Row direction | Deciding strength marks |
| --- | --- | --- | --- |
| **P-2026-35** (premise and mechanism, `Weak`) | Confirmed. Agent reviews go from about 0.4 to about 5.9 thousand (Figure 2, p.3). Monthly median PR size "does not decline … (Spearman ρ = +0.02" (§4.1, p.4). Reviewers per month are not given. Median latency goes from 3.9 to 13.5 h and approval from 30.1% to 36.8% (§3.1, p.2). The AIDev dataset is shared with P-2026-32. | `Cannot distinguish` is right. There is no count per reviewer. "Growing workload" is the authors' inference, not a measurement. | Agree. Descriptive, no comparison for volume, several major concerns: `Weak`. |
| **P-2026-36** (mechanism, `Weak`) | Confirmed. For fixation, "95% CI = [0.09, 0.56], µ = 0.33" (§V, p.6). For saccade length, "[-0.07, 0.10], µ = 0.01" (p.7), correctly worded as no difference detected. Four files, so volume is fixed. | Right. The volume does not vary and detection was not evaluated. | Agree. See the sensitivity note below. |
| **P-2026-37** (mechanism and remedy, `Weak`) | Confirmed. Medians are about 9 against 23 h (§4.1, p.15, Figure 3), against matched PRs (§3.3.1). Use by contributors and reviewers is pooled. See N2. | Right for both. Volume is not shown, use is not split by role, and neither later understanding nor detection is measured. | Agree. Observational with several major concerns: `Weak`. |
| **P-2026-38** (premise and mechanism, `Moderate`) | Confirmed. Random assignment (§II-B). Completeness +42.99, "95% CI [36.26, 49.72]" (p.8 text; Table V prints [36.12, 49.86], which the brief records), in a 75-minute limit. Correct answers OR 0.58 [0.38, 0.91] (Table VII). BSc medians 87 against 88. No difference detected for professionals and researchers. | Right. Output per author at a self-check is not content per receiver, and no measured higher volume per receiver is linked to understanding. | Agree. Randomised crossover, intervals reported, no major concern, neighbouring outcome: `Moderate`. |
| **P-2023-03** (mechanism, `Weak`) | Confirmed. Retention authoring 59.1 against 49.8, modifying 47.5 against 34.8 and multiple choice 44.1 against 34.6, all favouring Codex. Immediate authoring 61.3 against 62.9 and multiple choice 49.3 against 42.0. Errors 1.58 against 0.99, p = .042 (§5.2). Ages 10 to 17, unaided tests. See N3. | Right. It is a neighbouring later-understanding measure without volume per receiver. | Agree. Randomised within matched pairs, no interval for the relied difference, indirect fit: `Weak`. |

I found nothing in any of the five originals that would make a row `Supports`, `Weakens` or `Contradicts`.

**Sensitivity notes (not disagreements):**
- **P-2026-36:** `Weak` with indirect fit depends on the one `Major` measurement-validity mark. If it were `Minor`, the rubric would give `Moderate`. The original's facts are consistent with the mark: the label bundles prompt, timestamp and highlight, thoroughness rests on saccade length alone, and detection was not evaluated.
- **P-2023-03:** §5 says 95-percentile intervals are given per condition, not for the differences. The brief records this, and I accept `Weak`.

## Findings

No material findings. Three non-material ones, all optional. None changes a row, a strength or a verdict.

**N1. The card omits Yu's "checks less deeply" proxy.** The brief records it, so it is not an omission under the task's test.
- File: `research/hypotheses/HUM-3/card.md`, lines 376–377.
- Present: `al. report median time from opening to review rising from 3.9 to 13.5 hours` / `  and approval from 30.1% to 36.8% with experience.`
- Replacement: `al. report median time from opening to review rising from 3.9 to 13.5 hours,` / `  approval from 30.1% to 36.8% with experience, and inline comments per review` / `  falling from 1.01 to 0.79 across experience deciles.`
- Original: §3.2, p.3.

**N2. "Elapsed times are shorter" is wider than the result.** The change phase shows no difference (1 h against 1 h). The original says "no significant differences are observed in the change phase". Card line 380 ("merged sooner") is accurate.
- File: `research/hypotheses/HUM-3/card.md`, line 417.
- Present: `- In Collante et al. (P-2026-37) elapsed times are shorter with GPT in the conversation, without separating use by reviewers from use by contributors.`
- Replacement: `- In Collante et al. (P-2026-37) time to merge, time to first response and back-and-forth time are shorter with GPT in the conversation (no difference detected from last review to acceptance), without separating use by reviewers from use by contributors.`

**N3. The Kazemitabaar brief does not record an exclusion rule for the post-tests.** This is relevant to later understanding. I rate it non-material: the row is `Weak` on precision and fit either way, and no card sentence becomes false. A caller who treats any unrecorded condition on the post-test comparison as material should weigh it.
- File: `evidence/primary/2023-kazemitabaar-novice-code-generators.md`, insert before line 114.
- Present: `- **Immediate post-test (null).** Authoring 61.3% versus 62.9% (p = .838);`
- Replacement: the new bullet below, followed by the present line unchanged.
  `- **Evaluation exclusion rule.** §5.2 (verbatim): "For our analysis of the evaluation phase, we excluded tasks related to topics for which the learner progressed less than 50% during the training phase." I found no count of excluded tasks by group. Inference: training completion differed by group (90.9% versus 79.0%), so the post-test comparisons are conditioned on a post-assignment outcome.`
- "I found" in that text means this reviewer's reading. Reword it to the repository's voice when applying it. Changing a `Verified` brief follows the repository's own process.

## Limits

- Same model as reviews 1 to 3 and rater A.
- I did not open the replication packages, the publisher versions of P-2026-38 or P-2023-03, or anything on GitHub.
- I did not run the unit tests, the evidence-state check or the repository-intelligence verification, which the task did not ask for.
- My first download directory (`/tmp/rvb_orig`) turned out not to be empty, as it held files from elsewhere. I moved only my own five sources' files into a new directory (`/tmp/rvB4_orig.kPUTpj`) and left the rest untouched. The PDF hashes that the briefs record match.
- I did not edit the worktree (`git status` is clean), and I committed, pushed and commented nothing.
- I assign no verdict of my own.

**Outcome: `Confirmed`** (part B only: P-2026-35, P-2026-36, P-2026-37, P-2026-38, P-2023-03; head `aadf050`).
