# Issue #208 AC-7: third independent review (short check) of the C1 re-rating

- **Reviewer model ID:** claude-sonnet-5-5. I run on the same model as rater A and as the first and second reviewers, in a separate session. The author is claude-fable-5-2. Rater B is claude-opus-5-5.
- **Date:** 2026-12-20
- **Reviewed head:** d7828b9. **Previous reviewed head:** d54a83a. **Base:** 52fde9c.
- **Worktree:** `/tmp/rvc1c`, read-only. Commands that write ran in a copy at `/tmp/rvc3-scratch/wt` (same HEAD d7828b9).
- **Maintainer decisions:** statements about them, including the decision card "Fix, then one short check" of 2026-12-20, are the author's unverified statements. I could not verify them.
- **No authority:** this report carries no user authority.

## Outcome: Confirmed

This holds for head d7828b9 exactly. It relies on the first and second reviews for everything `git diff d54a83a d7828b9` does not touch. I found no material discrepancy. I found one non-material wording point (finding 1), which I recommend the maintainer accept rather than fix.

Only a record-only commit may follow. That means this review's record, the work record's `independent_review` value and comments, and the regenerated Repository Intelligence (RI) context. Any other change, or any edit to the implementation record, needs a further check.

## Start-of-work declaration (role: independent-reviewer)

- **Issue and plan:** active issue #208, AC-7. Live master plan #143. Scope approval is the author's unverified statement.
- **Flow:** independent review of a hypothesis-assessment change (E1 derived verdicts, E6 blind double rating). This is a short repeat check of the last diff, as `governance/independent-review.md` (round limit M9) allows.
- **In scope:**
  - `research/hypotheses/nodes/REV.md` and the generated register.
  - The implementation record and the work record.
  - The regenerated RI context.
  - Source IDs: none changed.
- **Evidence review and integration audit:** not required.
- **Content synchronization assessment:** required of the author. I checked the surfaces the last diff touches.
- **Independent reviewer:** I am the reviewer.
- **Substantive-change discussion:** not triggered.

## What I read in full

I read each item with the Read tool, first line to last, paging where needed. Nothing was read in part.

- `AGENTS.md` (1–511), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections.
- The first review (219 lines) and the second review (223 lines).
- The implementation record (197 lines) and the work record (33 lines).
- `research/hypotheses/nodes/REV.md` (480 lines).
- Both REV-2 matrices.
- The whole diff `git diff d54a83a d7828b9`. `agent-context.json` is a regenerated file. I checked it only through RI `verify`, and I did not read its 10 changed lines line by line.

I did not re-read the nine matrix files, the briefs or `COD.md` in full. The first and second reviews cover them, and the last diff does not touch them. I used greps on `COD.md`, the generated register, `CHANGELOG.md` and `governance/memory.md` for item 5.

## Originals and E7

- I opened no original and used no network.
- E7 `claim_check`: **not checked**. I have no original text and no SHA-256.
- The last diff adds no quote or number to any brief.

## Check-by-check results

### 1. Second review, finding 1: the REV.md parenthetical

- **Exact text:** `REV.md` line 132 and generated register line 2259 both read: "(Dated 2026-11-29; since 2026-12-15 REV-2 (tested AI review aids) is `Open`. Its assessment has been ungraded (`Not assessed`) since 2026-12-20, because no contrary row is `Moderate`.)". It is word for word the reviewer's fix text.
- **Match with the register:** the two copies are identical. `hypothesis_register.py check` passes.
- **Truth against the matrix:** `matrix-tested-ai-review-aids.md` has `Open`, `certainty: Not assessed`, and all four rows `Weak`. No contrary row is `Moderate`. The sentence is true.
- **Related cell:** the verdicts-by-function cell (`REV.md` line 456) is consistent with it.

### 2. Second review, finding 2: the "Current state" paragraph

- **Placement:** it is inserted after the intro paragraph (implementation record line 10, after line 8).
- **Exact text:** it is word for word the reviewer's text.
- **Each statement at this head:**
  - Ten rows change against base: true. Review 2 counted ten against 52fde9c by reading the matrices at base, and the last diff changes no matrix file.
  - P-2026-13 is `Weak` in REV-2 (tested AI review aids): true. The matrix shows `Weak`.
  - P-2026-14 is `Moderate` in COD-1 (correct accepted useful change): true. The `COD.md` paragraph says so and the generated register line 1982 shows `Moderate`.
  - Eight briefs: matches the work record `evidence` text and review 2's table.
  - Both REV-2 matrices are `Not assessed`: true. Both matrix files show `certainty: Not assessed`.
  - Open points 1 and 2 are resolved by the reviewer: true.
- **The optional Evidence-bullet rewrite was not applied.** I find that acceptable. Review 2 itself called the fix optional. The bullet (lines 98–104) says "Three briefs", but the new paragraph and item 3 of *First independent review and corrections* both mark it as superseded. No matrix, register or brief text depends on it.

### 3. Every other sentence in the last diff

- **Work record `human_decision`:** the added sentence matches the author's statement of the decision. It is unverified by me.
- **Work record comments:**
  - "Second review ... d54a83a ... Corrections required" matches review 2.
  - "one material finding: one stale sentence in the Review card; one non-material finding on the implementation record" matches review 2.
  - "confirms every matrix value and agrees with both resolutions" matches review 2.
  - "Round limit reached" matches review 2.
  - The comment that the value is set by a record-only commit is a process statement.
  - `independent_review = "Review unavailable"` is unchanged and still a non-confirming placeholder.
- **New section *Second independent review and the maintainer's decision*:**
  - The head, the outcome, the confirmation of matrix values, the agreement with both resolutions, the two findings and their severities all match review 2.
  - The statement that both fixes are applied with the reviewer's texts is true (items 1 and 2 above).
  - The statement that the Evidence bullet is not rewritten but is marked superseded is true.
- **Review 2 file:** `git diff aba9bfc d7828b9 --stat` does not list it. It is unchanged since aba9bfc.
- **Generated register:** the last diff changes one line there, the same as `REV.md`.
- **RI context:** `agent-context.json` changes only through the regeneration. `verify` reports it fresh.

### 4. Scope

`git diff --stat d54a83a d7828b9` lists five files:

- `agent-context.json` (regenerated RI context)
- the implementation record
- the work record
- `report/appendices/mechanism-hypotheses.md` (one line)
- `research/hypotheses/nodes/REV.md` (one line)

There is no matrix file, no brief, no `register.md`, no registry row and no rule. `git diff --stat 52fde9c d7828b9` lists 17 files, all within the stated scope. None is under `evidence/`, `protocols/` or `governance/*.md` rules.

### 5. Leftover unmarked statements

I grepped these files for REV-2 aids at `Very low`, Kaufman or Crupi at `Moderate`, and P-2026-14 at `Weak` in COD-1: `REV.md`, `COD.md`, `register.md`, the generated register, `CHANGELOG.md` and `governance/memory.md`. I found none that is unmarked and present tense.

The remaining hits are dated history:

- `REV.md` lines 343–351 and 397–437 (the 2026-12-12 and 2026-12-15 paragraphs). The new 2026-12-20 paragraph marks the 2026-12-15 ones as history.
- Older `CHANGELOG.md` entries.
- `memory.md` lines 33–34 (dated 2026-12-17).
- `register.md` line 142 and the generated register line 142. That sentence is a dated 2026-12-15 narrative and is followed directly by the 2026-12-20 sentence.
- HUM-3 text about Balepur et al. (P-2026-14, mechanism). It is a different hypothesis and is not touched here.

### 6. Commands (scratch copy, HEAD d7828b9)

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 52fde9c --head d7828b9` | Repository Gate passed |

## Findings

**1. NON-MATERIAL.** `governance/reviews/issue-208-2026-12-20-c1-rerating-implementation.md`, new section *Second independent review and the maintainer's decision*, first paragraph: it says review 2 "finds the six findings applied".

- Review 2 says the six first-review findings are applied "with one exception": finding 3 was not applied inline in the implementation record. That exception is the one the section's own second finding concerns, so the sentence slightly overstates.
- It touches no strength, verdict, count or source fact. The current-state paragraph and item 3 already mark the first-submitted statements as superseded.
- **Fix, if applied:** replace "and finds the six findings applied" with "and finds the six findings applied, except that the implementation record was not edited in place". That edit changes a file other than a record-only one, so applying it would need a further short check.
- **My recommendation:** do not apply it. Accept it as a recorded limit. It does not change the outcome.

## Limits that carry over

- No originals opened, no network, and E7 `claim_check` not checked.
- I did not open `/tmp/rate5`, so blindness rests on the rating record, as in reviews 1 and 2.
- One model family. I am the same model as rater A and the first two reviewers. The model-diversity check of `governance/independent-review.md` is not provided by this review.
- The reading questions left with PR #216 and PR #217 are left to the maintainer. I re-marked no checklist item.
- The two reviewer-resolved rows, P-2026-13 (REV-2 aids) and P-2026-14 (COD-1), remain open to maintainer overrule.
- The caveat on P-2025-13 (the All Hands AI conflict-of-interest default) carries over unchanged. It affects only a `Cannot distinguish` row.
- This review is not a verification and promotes no source. The maintainer's round-limit decision is the author's unverified statement. A maintainer acceptance is not a review outcome under M9.

**Outcome: Confirmed** for head d7828b9 exactly.
