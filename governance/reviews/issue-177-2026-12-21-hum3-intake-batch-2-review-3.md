# Issue #177 AC-6, HUM-3 intake batch 2: independent review 3 (short check after review 2)

- **Reviewer:** `claude-sonnet-5-6` (Sonnet 5.6), independent-reviewer role, new clean session. I am not `claude-opus-5-6` or `claude-fable-5-2`.
- **Authors, as stated:** four `claude-opus-5-6` source-reviewer sessions wrote the briefs; `claude-fable-5-2` wrote the shared files and the record and applied the corrections. I wrote none of it. I saw no author or reviewer notes, only the filed reports.
- **Date:** 2026-12-22. **Reviewed head:** `ba3efd1` (`ba3efd1ee4e9e4b74bf5b9cdab5075ab311be489`). **Base:** `c0d361b`. **Corrections checked:** `76812b6..ba3efd1`.
- **Authority:** this report carries no user authority. I cannot see the project thread. The maintainer's "Fix, then one short check" decision is the author's statement, which I have not verified.

## Outcome: `Confirmed`

Every material finding of review 2 is resolved, and I found no new material defect. Five non-material observations follow, with replacement text. I assign no verdict on the hypothesis.

## Start-of-work declaration

- **Active issue and plan:** #177 (AC-6); #143. Scope approval is taken from the author's record.
- **Role:** `independent-reviewer`, role-scoped reading under `AGENTS.md`.
- **Flow:** A. Read-only check of the corrections made after review 2.
- **Source IDs:** P-2026-35 to P-2026-38.
- **Files in scope:** the four briefs, the primary index, the implementation record and the regenerated Repository Intelligence file. I searched the registry, `REFERENCES.md`, `CHANGELOG.md` and `governance/memory.md` for consistency.
- **Reviews needed:** evidence-review and integration-audit check. Content synchronization is checked, not performed.
- **Reviewer available:** yes. **Substantive-change discussion:** not triggered.
- **Playbooks:** status model, evidence review, integration audit, independent review, templates.

## What I read

**In full:**
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`
- the role file and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`
- `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`
- the HUM-3 card, the implementation record and both review 2 reports

**Named sections:**
- `templates.md`: lines 1 to 135, which include the *Source strength checklist*, and the audit and review record shapes. It has no section headed "evidence brief standard"; I read that standard in `evidence/README.md` and `evidence-review.md`.
- `hypothesis-evaluation.md`: *Source strength rubric* with *Concerns* and *Caps* (lines 454 to 598).

**Changed text:**
- Every hunk of the diff without the two review 2 report files.
- A `git diff -w --word-diff` comparison of the briefs, index and record. It shows nothing beyond the listed changes; the other differences are re-wrapping.
- The changed passages in the four briefs with the sections around them.

**Originals (passages behind changed sentences):**
- P-2026-35: the whole raw text; page 3 rendered.
- P-2026-36: pages 7, 8 and 10; page 7 rendered.
- P-2026-37: §3.2.3, the method and Table 2 passages.
- P-2026-38: no corrected sentence rests on new paper content. I ran the text check only.

## Originals opened

Each was fetched once with `curl -sL` into a new directory outside the worktree. No host refused. I did not request blog.se.com.

| Source | PDF SHA-256 | Against the record |
| --- | --- | --- |
| P-2026-35, `arxiv.org/pdf/2606.22721v1` | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches |
| P-2026-36, `arxiv.org/pdf/2606.26505v2` | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | matches |
| P-2026-37, `arxiv.org/pdf/2508.11034v2` | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | matches |
| P-2026-38, `sscalabrino.github.io/.../TSE2026MoreCodeLess.pdf` | `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | matches |

## Commands and results

The repository checks ran in a copy of the worktree under `/tmp`.

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| Repository Gate | not run, as instructed |
| Validator and state check with the four front-matter values set to `Confirmed` (my copy only) | both passed |

`tools/claim_check.py` with the text modes you named:

| Source | Text SHA-256 (matches the record) | Quotes found / not found | Numbers found / not found | Record |
| --- | --- | --- | --- | --- |
| P-2026-35 | `2c4e8490...` | 36 / 0 | 192 / 24 | same |
| P-2026-36 | `1d1d1fd0...` | 41 / 0 | 125 / 23 | same |
| P-2026-37 | `20e9e6ed...` | 41 / 0 | 141 / 0 | same |
| P-2026-38 | `5bbba024...` | 50 / 0 | 254 / 7 | record says 252 / 7 (see N5) |

- At `76812b6` the P-2026-38 brief gives 252 / 7, so the record was right for that head. The restored blog URL adds two matched numbers.
- A script confirmed that the review 2 replacement texts are present in the current files. The exceptions are the old "Present" text and the differences that the record lists.
- Residual spread, recomputed: 0.0745 / sqrt(2/1367) = 1.948. The middle half around a 9-hour median is 1.7 to 36.2 hours.
- All relative links to `.md` and `.json` files in the four briefs and the record resolve.
- One command of mine stalled on a stray `cat`. I stopped that process and removed the empty `/tmp` file it had just created. The worktree stayed clean.

## Review 2 findings

| Finding | State | Judgment |
| --- | --- | --- |
| A M1(a), Yu state paragraph | applied as written | True. Commit `76812b6` holds the review 1 corrections. |
| A M1(b), Khojah state paragraph | applied as written | True. |
| A M1(c), both review sections | applied with a difference | The review 2 link and one sentence are added. The reason is true and the result acceptable. |
| A M1(d), record decision 1 | replaced by B's text | The reason is true. B's text replaces the stale wording, while A's only added a sentence. |
| A O1, ALT-5 label | applied | Items agree with §1, §3.5, §4.1, Table 2 and Figure 2. |
| A O2, which statement shows lighter review | applied | §VI-A, page 8: the "glance" quote illustrates extra attention. The test manager "did not pay much attention to the LLM-labelled code unless they had extra time". |
| A O3, saccade wording | applied | Figure 6, page 7: the AOI 5 and AOI 6 centres move in opposite directions, and both pairs of intervals overlap. |
| A O4, index "on average" | applied | Fits the paper: 30.1% to 36.8%, with 28% of reviewers less approving. |
| A O5, E7 sentence | applied with B's text | Acceptable, because it names the section that holds the later counts. |
| B M1(a), Collante state paragraph | applied as written | True. |
| B M1(b), Martin-Lopez state paragraph | applied as written | True. |
| B M1(c), both review sections | applied, plus "Applied in this text." | The reviewer provided for that addition. See N1. |
| B M1(d), record decision 1 | applied as written | True. |
| B O1, conditional premise | applied | The paper gives 1,367 merged assisted PRs and no number of merged controls. |
| B O2, blog URL | applied | Identical to the URL at `fe6133f`. |
| B O3, decision 2 heading | applied | See N3 for the body text. |
| B O4, E7 sentence | applied as written | True. |

## Consistency and states

- No brief, registry row, index entry, bibliography entry or changelog entry says that no review has taken place. None calls the value a placeholder in the present tense.
- One older sentence in the record still says it was written before review (N2).
- The section *Corrections after independent review 2* agrees with the two reports, commit `197b186` and the diff.
- The states are allowed: `Reviewed brief`, integration audit `In progress`, `Last verified` `—`, `current_use` `REFERENCES.md`. `Corrections required` correctly records reviews 1 and 2.

## Findings

No material findings. All five below are non-material. Record path: `governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-implementation.md`.

**N1. "Proposed independent reviewer" is stale.** `evidence/primary/2025-collante-llms-code-review-process.md` lines 451-452 and `evidence/primary/2026-martin-lopez-more-code-less-understanding.md` lines 474-475.
- Present: "- Proposed independent reviewer: a model that did not write this brief, in a clean session without the author's notes, opening the original."
- Replacement: "- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes."

**N2. Record, lines 10-11.**
- Present: "This is the author's record, written before independent review. It does not state that anything is reviewed, verified, merged or ready for merge."
- Replacement: "This is the author's record. It was first written before independent review; the sections on corrections were added after each review. It does not state that anything is verified, merged or ready for merge."

**N3. Record, decision 2 body (lines 134-139).** The heading now says the mark changed, but the body still speaks in the present tense.
- Present: "The mark rests on a company blog page about"
- Replacement: "The earlier mark rested on a company blog page about"
- Present: "Under the other reading the mark is `No concern` and every count of major concerns falls by one. The reviewer is asked to judge."
- Replacement: "Under the other reading the mark was `No concern` and every count of major concerns was lower by one. Review 1 was asked to judge."

**N4. Record, lines 220-221.** The repeat reviews checked corrected text, not every number.
- Present: "no error in a number, mark, count or direction."
- Replacement: "no error in a corrected number, mark, count or direction."

**N5. Record, after line 221 (the paragraph ending "No direction for HUM-3 or a rival changed.").**
- Insert: "With the restored URL, `tools/claim_check.py` at head `ba3efd1` gives P-2026-38 quotes 50 and 0, numbers 254 and 7; the counts for the other three sources are unchanged."

## Text for recording this outcome

This is not a present defect. If the front matter changes to `Confirmed`, the sentences that say the value records `Corrections required` become false. Use the texts below in the same commit. I assume this report is filed as `issue-177-2026-12-21-hum3-intake-batch-2-review-3.md`; use the real name. These texts and N1 to N5 are the only changes this review covers.

**Front matter, all four briefs:** `independent_review = "Confirmed"`. Leave `integration_audit = "In progress"` and `last_verified = "—"`.

**P-2026-35 (lines 20-21) and P-2026-36 (line 20).**
- Present: "The front-matter value `independent_review = "Corrections required"` records that outcome."
- Replacement: "Independent review 3 (2026-12-22, head `ba3efd1`), a check of the corrections after review 2, returned `Confirmed`; the front-matter value records that outcome. It does not set `Verified`."

**P-2026-37 and P-2026-38 (line 19 in each).**
- Present: "Independent review 2 (2026-12-21) returned `Corrections required` for this state wording; that is the recorded outcome."
- Replacement: "Independent review 2 (2026-12-21) returned `Corrections required` for this state wording. Independent review 3 (2026-12-22, head `ba3efd1`), a check of those corrections, returned `Confirmed`; that is the recorded outcome. It does not set `Verified`."

**P-2026-35 (line 529) and P-2026-36 (line 429), the "Outcome" bullet.** Replace with:

"- Outcome: `Corrections required` in reviews 1 and 2; `Confirmed` in review 3 (`claude-sonnet-5-6`, head `ba3efd1`, a check of the corrections after review 2). Reports: [review 1, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-a.md), [review 2, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-a.md) and [review 3](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md). No `Verified` state is proposed."

**P-2026-37 and P-2026-38, review sections.** Add after the "Review 2" bullet:

"- Review 3 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `ba3efd1`): **Confirmed** (check of the corrections after review 2); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md)."

**Record, after line 254.** Add:

"Review 3 (`claude-sonnet-5-6`, head `ba3efd1`) returned `Confirmed`: [report](issue-177-2026-12-21-hum3-intake-batch-2-review-3.md)."

Then rebuild and verify Repository Intelligence.

## Limits

- This was a check of the corrections only. I did not re-review unchanged text or recheck unchanged strength marks.
- I did not open the publisher's version of P-2026-38, any replication package, the company blog page or any proceedings version.
- I did not read the GitHub issue, the project thread or the decision card.
- `Confirmed` here does not verify any source or establish readiness for merge. The work record and the gate are still to come.

Worktree reviewed: `/tmp/rv177j3` (unchanged; nothing edited, committed or pushed there).
