# Issue #177 (HUM-3): final verification of the intake sources, independent review, part B (P-2026-35, P-2026-36, P-2026-37, P-2026-38)

- **Outcome:** `Corrections required`. There is one material finding, on P-2026-35 and P-2026-36. There are no material findings on P-2026-37 or P-2026-38.
- **Reviewer model:** `claude-sonnet-5-6`, clean session without the author's notes. I wrote none of the reviewed work.
- **Authors, as stated to me:** opus `source-reviewer` sessions (`claude-opus-5-6` for these four briefs) and `claude-fable-5-2` (registration, intake corrections, this change).
- **Review date:** 2026-12-25, which matches the proposed `Last verified`.
- **Head:** `b6c99ef` (`b6c99ef1446aa6f888a4cefbed8aad20b049e6e0`). **Base:** `98fd8dc`.
- **`verification_id` under review:** `issue-177-2026-12-25-hum3-final-verification-review`.
- **Authority:** this report carries no user authority. I cannot see the project thread. Statements about the maintainer's decisions and approvals are the author's unverified statements.

## Start-of-work declaration (role-scoped reading)

- **Issue and plan:** #177 AC-6; live plan #143. Neither thread was opened.
- **Role:** `independent-reviewer`.
- **Flow:** the final verification step of the Flow A intake.
- **Source IDs:** P-2026-35, P-2026-36, P-2026-37, P-2026-38.
- **Files in scope:** the four briefs, their registry rows, index and bibliography entries, the implementation record, work record, changelog, memory and Repository Intelligence.
- **Reviews needed:** evidence review was done at intake and checked here; integration audit is checked here; content synchronization is checked, not performed.
- **Reviewer available:** yes. **Substantive-change discussion:** not triggered.

## Read in full (first line to last)

- **Rules:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file and the three skills.
- **Playbooks:** `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `content-synchronization.md`, `pr-process-and-synchronization.md`, `templates.md`.
- **Named section:** `hypothesis-evaluation.md`, the *Source strength rubric* with *Concerns* and *Caps*.
- **Records:** the implementation record; the final verification work record; batch 2 intake review 3, implementation record, both parts of reviews 1 and 2, and work record; batch 3 implementation record and both parts of review 1.
- **Briefs:** the four in my part, plus the P-2026-32 and P-2026-41 briefs, which cite them.
- **Shared files:** `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md`, `CHANGELOG.md`, `governance/memory.md`.
- **Not read:** the generated `governance/repository-intelligence/agent-context.json`. I checked it only with RI `verify`. It is not on the mandatory list.

## Originals

I fetched my own copies, one `curl -sL` each, all HTTP 200, into a new directory outside the worktree.

| Source | URL | PDF SHA-256 | Against the brief |
| --- | --- | --- | --- |
| P-2026-35 | `arxiv.org/pdf/2606.22721v1` | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches |
| P-2026-36 | `arxiv.org/pdf/2606.26505v2` | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | matches |
| P-2026-37 | `arxiv.org/pdf/2508.11034v2` | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | matches |
| P-2026-38 | `sscalabrino.github.io/files/2026/TSE2026MoreCodeLess.pdf` | `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | matches |

Text copies for `claim_check`:

| Source | `pdftotext` mode | Text SHA-256 |
| --- | --- | --- |
| P-2026-35 | `-raw` | `2c4e8490f55c525c989fdadd8dfb7f8e4a6d2c449a5539c4a56690106e4cde75` |
| P-2026-36 | default | `1d1d1fd0c4a0441447716143f00146b8631ce1d34a1df687f2eb500045a32f89` |
| P-2026-37 | `-layout` | `20e9e6ed7c6375978912b4442e147fe1f92e6663d680781beb0fc33543146b91` |
| P-2026-38 | default | `5bbba024f17c1ac41d2b5e520839d093c343cbdeb4c43712ed57e419df06b4e4` |

The three arXiv abstract pages were opened:

- **2606.22721:** v1 only, accepted at the KDD 2026 workshop according to the comment.
- **2606.26505:** v2 is current, accepted at ASE 2026 according to the comment.
- **2508.11034:** v2 is current, with no comment or journal reference.

The DOI for P-2026-38 resolves to `ieeexplore.ieee.org`, a known refused host, so I did not request it. Its version check is the unchanged hash of the author's copy. No host refused a request of mine.

## Commands and results

These ran in a copy of the worktree. The worktree and the copy were both clean afterwards.

| Check | Result |
| --- | --- |
| `repository_validator` | "Repository contract passed." |
| `evidence_state_check` | "Evidence-state integrity passed." |
| Repository Intelligence `verify` | fresh |
| Unit tests | 298, OK |
| `repository_gate --base 98fd8dc --head HEAD` | exit 1, one issue only: the `Verified` transition needs a work record with `independent_review = "Confirmed"`. Expected by design. |

`claim_check`:

| Source | Quotes found / not found | Numbers found / not found | Unfound numbers, checked by hand |
| --- | --- | --- | --- |
| P-2026-35 | 36 / 0 | 192 / 24 | Figure 2 readings (page rendered); 2,094 = 2,494 − 400; "12" and "181" are date or issue-number artifacts |
| P-2026-36 | 41 / 0 | 125 / 23 | Figure 5 and 6 readings (pages rendered); 181 is the issue number |
| P-2026-37 | 41 / 0 | 141 / 0 | none |
| P-2026-38 | 50 / 0 | 254 / 7 | 7.5 (Figure 1); 94%, 86%, 97% (Figure 3); 68% and 23.3% derived; 181 |

- **Hand checks:** I checked more than ten found numbers per brief against the originals. All are correct.
- **Derived values:** I recomputed them by script (`/tmp/rv177b_scripts/derived.py`, run with `python3 -I`); all reproduce. The MSc E4 range of about −7 to +26 for P-2026-38 I checked by hand algebra.
- **Uses:** I searched the worktree by Source ID, surnames, tool or dataset name, title fragments, identifiers and distinctive numbers. For each of the four, the only uses outside `governance/` and `CHANGELOG.md` are the registry row, the `REFERENCES.md` entry, the primary index entry and its own brief. The P-2026-32 brief names Yu as candidate H03, and the P-2026-41 brief names P-2026-38 for shared authors; the record states both. These are not uses. Other hits were unrelated surnames or numbers.

## Per-source result

| Source | Identity, version, bibliography | Uses and `current_use` | Registry, index, bibliography trace | State, date, `verification_id` | Result |
| --- | --- | --- | --- | --- | --- |
| P-2026-35 | agree | correct | supported | agree across brief and row | **M1** |
| P-2026-36 | agree | correct | supported | agree across brief and row | **M1** |
| P-2026-37 | agree | correct | supported | agree across brief and row | no material finding |
| P-2026-38 | agree | correct | supported | agree across brief and row | no material finding |

- **Claims:** non-significant results stay "no difference detected". I found nothing causal beyond the designs.
- **Registry rows:** for these four, only the state and date cells changed.
- **Corrections made in this PR (N2, N3, N4, N7):** none concerns these four sources.

## Findings

### M1 (material): two briefs still say that no `Verified` state is proposed

**Where:**
- `/tmp/rv177v1/evidence/primary/2026-yu-habituation-at-the-gate.md`, line 545, the Outcome bullet of `## Independent review`.
- `/tmp/rv177v1/evidence/primary/2026-khojah-same-scrutiny-more-time.md`, line 445, the same bullet.

**Present text (end of each bullet):**

> No `Verified` state is proposed.

**Why it is a defect:**
- At this head the front matter, the registry row and the first section of each brief all propose `Verified`.
- The new first section supersedes only "the state sentences of the dated section below". This sentence is in a later, undated `Independent review` section, so it is not superseded.
- The sentence was accurate at intake (the intake review supplied it). A reader can infer that it refers to the intake, but it does not say so.

**Exact fix, in both files:** replace that sentence with

> No `Verified` state was proposed at intake.

and add this bullet after the Outcome bullet, following the form in `2026-xia-post-merge-fate-of-agentic-code.md`:

> - Final verification (2026-12-25): independent review of the head that carries `Verified`, by a model that wrote neither this brief nor the change; record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.

Then rebuild Repository Intelligence. The new head needs a repeat check, limited to the changed text, and its date must still agree with `Last verified`.

**Outside my part (flag only, no outcome):** the same sentence appears in these briefs, for the owners of the other parts to check:
- `2024-yan-ivie-anchored-explanations.md`, lines 446 and 448 (P-2026-39).
- `2024-tufano-deep-learning-code-reviews.md`, lines 479 and 481 (P-2026-41).
- `2025-maddila-ai-assisted-fixes-review-comments.md`, lines 520 and 522 (P-2026-42).

It also appears in the P-2026-40 brief (`2024-grandel-comcat-documentation-comprehension.md`), where it is still true because that source stays `In progress`.

### Non-material observations

- **O1.** The `Independent review` sections of the P-2026-37 and P-2026-38 briefs (`2025-collante-llms-code-review-process.md`, `2026-martin-lopez-more-code-less-understanding.md`) have no entry pointing to the final verification review. The same bullet as above would make all four consistent. This is optional.
- **O2.** The integration audit of these four is recorded as a list of uses, not as a claim-to-source table; the texts themselves were checked at intake. I traced them again here and found no unsupported claim.

## States and shared records

- The transition to `Verified` by a separate final verification PR is allowed by the status model.
- The front matter already reads `Confirmed`, and the work record holds the `Corrections required` placeholder. The gate therefore fails until a `Confirmed` outcome is recorded.
- P-2026-40 stays `In progress`, and the record, changelog and memory line say so.
- I found no other false statement about my four sources in the record, changelog or memory line.

## Limits

- The publisher's version of P-2026-38 and the ASE proceedings version of P-2026-36 were not opened.
- No replication package or script repository was opened.
- I did not reread every page of every original; this was a final verification after three intake review rounds.
- I did not read the GitHub issue, PR or project thread.
- All authors and reviewers are Claude-family models, so no human or non-Claude model has checked this.
- I assign no verdict on the hypothesis.
- I edited, committed, pushed and commented on nothing.

## Outcome

**`Corrections required`.** The proposed `Verified` state is not confirmed on `b6c99ef` for P-2026-35 and P-2026-36 until M1 is fixed. I found no material defect for P-2026-37 or P-2026-38, but this outcome is not `Confirmed` for this head.
