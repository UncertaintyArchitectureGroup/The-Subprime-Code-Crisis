# Issue #177 (HUM-3): final verification of the intake sources, independent review, part C (P-2026-39, P-2026-41, P-2026-42)

**Outcome: `Corrections required`.** There is one material finding, M1. Each of the three briefs says "No `Verified` state is proposed." on a head that proposes `Verified`. I found no defect in versions, numbers, quotes, repository uses, registry, index or bibliography text.

- **Reviewer:** `claude-sonnet-5-6`, clean session. No session ID is exposed to me. I wrote none of this work and saw no author's notes.
- **Authors:** briefs by `claude-opus-5-6` (batch 3). Registration and this change by `claude-fable-5-2`.
- **Review date:** 2026-12-25, the same as the proposed `Last verified`.
- **Reviewed head:** `b6c99ef1446aa6f888a4cefbed8aad20b049e6e0`. **Base:** `98fd8dc`.
- **`verification_id`:** `issue-177-2026-12-25-hum3-final-verification-review`.
- This report carries no user authority. I cannot see the project thread. The author's statements about the maintainer's decisions (order of intake, "злив", "One short check, then PR") are unverified. A background note copied into my session repeats some of them, but its author is not established.

## Start-of-work declaration

- **Role:** `independent-reviewer`, role-scoped reading.
- **Issue and plan:** #177 AC-6, plan #143. I read the #177 body through the REST API (AC-6 is unchecked). I did not open #143 or the issue comments.
- **Flow:** A, final step, by the separate final verification PR path.
- **Sources:** P-2026-39, P-2026-41, P-2026-42.
- **Evidence review:** done at intake. **Integration audit:** in scope.
- **Content synchronization assessment:** required by the change.
- **Substantive-change discussion:** not triggered.
- **Edits:** none in `/tmp/rv177v1`. It is clean at `b6c99ef`.

## Findings

### Material

**M1. The briefs' *Independent review* sections contradict the proposed state.**

Each section says "No `Verified` state is proposed." after review 1 and again after review 3. The last of these is the final line of the brief. The new first section supersedes only "the state sentences of the dated section below". That is *Current state — 2026-12-24*, not *Independent review*. No section records the review on which `Verified` would rest. The C2 final verification briefs added such a bullet (for example `evidence/primary/2026-tufano-spec-driven-test-generation.md`, lines 298 to 300). The record-only commit cannot edit briefs, so the text would merge as it stands.

The sentences can be read as historical, about the reviewed head. I still rate this material, because it is a present-tense state statement that the head does not support.

| File | Lines |
| --- | --- |
| `evidence/primary/2024-yan-ivie-anchored-explanations.md` | 446, 448 |
| `evidence/primary/2024-tufano-deep-learning-code-reviews.md` | 479, 481 |
| `evidence/primary/2025-maddila-ai-assisted-fixes-review-comments.md` | 520, 522 |

In all six places:
- Present: ``No `Verified` state is proposed.``
- Replace with: ``No `Verified` state was proposed at that head.``

After the Review 3 bullet in each of the three briefs, add:

```
- Final verification (2026-12-25): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
```

The same sentence also appears in the P-2026-35 (`2026-yu-habituation-at-the-gate.md`) and P-2026-36 (`2026-khojah-same-scrutiny-more-time.md`) briefs. Those are outside my part, and I saw them only by search. In the P-2026-40 brief the sentence stays true. Please check the other eleven-source briefs for the same pattern.

### Non-material

**N1. "This PR" now points to the wrong PR.** The new head is the verification PR, which does not change `REFERENCES.md`.
- Files and lines: P-2026-39 brief, line 424; P-2026-41 brief, line 456; P-2026-42 brief, line 498.
- Present: `bibliography entry added in this PR by the calling session.`
- Replace with: `bibliography entry added in the batch 3 intake PR (#225) by the calling session.`

**N2. The record understates what batch 1 review 3 listed.** It listed seven observations (N1 to N7), of which four were left for this step.
- File: `governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md`, lines 127 to 128.
- Present: ``Review 3 of batch 1 was `Confirmed` and listed four non-material observations with replacement text that were left for this step.``
- Replace with: ``Review 3 of batch 1 was `Confirmed`; four of its non-material observations, each with replacement text, were left for this step.``

## Per-source results

| Source | Version and metadata | Uses and `current_use` | Registry, index, bibliography | `claim_check` | Result |
| --- | --- | --- | --- | --- | --- |
| P-2026-39 | arXiv 2403.02491 has v1 only. Title, four authors, date and CHI '24 statement match. | Registry, index, `REFERENCES.md`, own brief. `REFERENCES.md` is right. | Match the brief and original. | quotes 33/0; numbers 161 found, 4 not | M1, N1 |
| P-2026-41 | arXiv 2411.11401 has v1 to v3; v3 is current (29 November 2024). Title and six authors match. | Same pattern. Right. | Match. | quotes 35/0; numbers 179 found, 6 not | M1, N1 |
| P-2026-42 | arXiv 2507.13499 has v1 only (17 July 2025). Title and ten authors match. | Same pattern. Right. | Match. | quotes 35/0; numbers 151 found, 1 not | M1, N1 |

**Numbers not found by the tool, checked by hand.**
- P-2026-39: 77%, 95% and 89% are Figure 6 readings, and the brief labels them so. 181 is the issue number.
- P-2026-41: 640, 680, 2,110, 2,030 and 2,600 seconds fit the Figure 6 medians as rendered. 86% is a Figure 5 reading that I did not render.
- P-2026-42: 181 is the issue number.

**Hand checks against the originals (more than ten per brief).**
- **P-2026-39:**
  - Comprehension: 90.2% and 65.0% (σ 26.7%); F = 23.6 and 9.82; 2.8 s and 3.6 s.
  - Gaze: 3.36 and 4.13 minutes; F = 4.25; p = 0.14.
  - Other: 83.3% and 88.9%; 97%; all Appendix C means, deviations and p-values.
  - Population and ratings: the participant percentages; the task-load medians; 22 of 32 on follow-up questions.
  - Rendered figures: Figure 8 gives 30 and 22 of 32. Figure 9 gives 26, 4 and 2.
- **P-2026-41:**
  - Flow and design: 82, 40, 32 and 29; 120, 96 and 72; 48 issues; 75 to 528 lines.
  - Results: 11.8, 9.6 and 7.7; the Table III, IV and V estimates and errors I used; 484, 407, 371, 263, 186 and 181 lines.
  - Other: 42% and 50%; severity 2.2, 1.8, 1.6 and 0.315; total times 42, 56 and 57 minutes; 13 of 72 excluded.
- **P-2026-42:**
  - All Table 4 values; the 5.5% against 6.7% conflict.
  - All Table 5 rates; 18.90% against 19.90%.
  - 59.22% and 97.09% on the pages of Table 3, 99.51%, and the 206 items.
  - Trial dates, including 18 against 20 December; 6.6 pp against 9.22 pp.

**Derived values** reproduced by script:
- P-2026-39: 25.2 points; 22% and 19%; 16 of 20; uncorrected p 0.048 and 0.144; maximum deviations 5.64 and 33.76.
- P-2026-41: odds ratios 1.00 (0.50 to 1.98) and 111 (24 to 524); all printed intervals and ratios.
- P-2026-42: all back-calculated intervals; z = 1.47 and 1.57; floor about 0.05; exact-match counts 122, 130 and 140.

## Repository uses and the record's claims

- I searched for the Source IDs, author surnames, tool name, title fragments, identifiers and distinctive numbers.
- Outside `governance/` and `CHANGELOG.md`, the only uses of the three are the registry row, the bibliography entry, the index entry and the own brief. RI's `agent-context.json` is generated.
- Nothing under `report/`, `protocols/`, `research/` or the root README uses them. Surname and number hits elsewhere belong to other works.
- The record's statement is true for my three sources. The P-2026-33 mention in the P-2026-42 brief and the P-2026-38 mention in the P-2026-41 brief carry no finding of the named source.
- `No protocol change` is consistent with this.

## The four corrections, states and shared files

- **Corrections.** N2, N3, N4 and N7 concern only P-2026-31 and P-2026-34, not my sources. In the shared files and diffs, the texts match what batch 1 review 3 wrote. I did not check them against those two originals.
- **Byte-identity claim.** In the registry, only state cells and N2 changed. In the index, only N7 changed. `REFERENCES.md` is unchanged. This is as the record says.
- **Agreement.** Front matter, integration-status bullet and registry rows agree on `Verified`, 2026-12-25 and the `verification_id`. The first section of each of my briefs says only true things.
- **Older dated section.** Its `In progress` statements are covered by the supersession sentence. The problem outside it is M1.
- **Transition.** `status-model.md` allows the separate final verification PR. `independent_review = "Corrections required"` in the work record is the expected placeholder.
- **P-2026-40.** The record, changelog and memory line consistently say it stays `In progress`. Its registry row is unchanged.
- **Changelog and memory.** Both are true as far as the repository shows.

## Commands and results

- `git diff --stat 98fd8dc b6c99ef` and the hunks for my sources and the shared files. The base is an ancestor of the head.
- `tools/claim_check.py <brief> --source <text>` (default `pdftotext`): exit 0 for all three.
- In a clone, `/tmp/rvC_copy.lYPaTf/repo`, at `b6c99ef`:
  - `python3 -m tools.repository_validator`: Repository contract passed.
  - `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
  - RI `verify`: context is fresh.
  - Unit tests: 298 run, OK.
  - Repository Gate against `98fd8dc`: exit 1 with one issue, the eleven `Verified` transitions need `independent_review = "Confirmed"`. This is expected.
- Recomputation script: `/tmp/rvC_derive.py`. Page locator script: `/tmp/rvC_pages.py`.

## Originals opened

One `curl -sL` try each, all HTTP 200, into `/tmp/rvC_orig.F3GHy4`. I also opened the three arXiv abstract pages. All PDF and text hashes match the briefs.

| Original | PDF SHA-256 | Text SHA-256 |
| --- | --- | --- |
| https://arxiv.org/pdf/2403.02491v1 | `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` | `5f4b7fc64d4909ba1300141f94512fff38e5d633d49aa78f78d504133bbd4bc5` |
| https://arxiv.org/pdf/2411.11401v3 | `893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4` | `bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2` |
| https://arxiv.org/pdf/2507.13499v1 | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | `f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9` |

## What I read

**Every mandatory item, in full:**
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- The role file and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- The *Source strength checklist* in `templates.md`, and the *Source strength rubric* with *Concerns* and *Caps* in `hypothesis-evaluation.md`.
- This change's implementation record and work record.
- The three briefs.
- Batch 3 review 3.

**Also read in full:** `evidence/SOURCES.md`, `REFERENCES.md`, `evidence/primary/README.md`, `governance/memory.md` and the batch 3 implementation record.

**Read in part (not mandatory):** `CHANGELOG.md` top entries, batch 1 review 3 findings, batch 3 review 1 part B optional observations, and passages of the originals.

## Limits

- I did not reread the originals page by page.
- Publisher and venue versions (dl.acm.org and the venue listings), replication packages and the P-2026-40 later version were not opened, and I did not request them.
- I did not repeat the web search for P-2026-40.
- I did not re-check the Figure 5 reading in P-2026-41 or the Figure 10 point readings in P-2026-39.
- Every author and reviewer of this intake is a Claude model. This is not the model-diversity check.
- I assign no hypothesis verdict.

## Note for the person recording the review

The briefs, the record and the work record comment all name one file, `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`. When the three parts are filed, that file must exist. The C2 verification has such a file beside its part files.

## Outcome

`Corrections required`. The `Verified` state for P-2026-39, P-2026-41 and P-2026-42 is not confirmed on head `b6c99ef`. After M1 is fixed in a new commit, a repeat review needs to check only the corrections and what they touch. If it runs on a later date, `Last verified` must change to that date.
