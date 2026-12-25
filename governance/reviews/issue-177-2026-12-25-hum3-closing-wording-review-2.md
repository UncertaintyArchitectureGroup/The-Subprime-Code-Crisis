# Issue #177 (HUM-3): closing wording, independent review 2 (check of the corrections)

**Outcome: `Corrections required`.** All five of review 1's points are applied with its exact text in every place it named. The replaced statements are true, and nothing else in the card, the CHANGELOG entry or the work record changed. One sentence of the implementation record was not updated with N2 and is now false (M1). It is a one-sentence fix.

| Item | Value |
| --- | --- |
| Reviewer | `claude-opus-5-6`, independent-reviewer role, 2026-12-25 |
| Author | `claude-fable-5-2` (as stated in the task and the record) |
| Reviewed head | `ac1c3e3` (`ac1c3e34c42af6bbd030fcf7b9875e9d0d33de1b`) |
| Base | `a3e9d49` |
| Scope | `git diff 4176bef..ac1c3e3` |

I am not `claude-fable-5-2`. Review 1 names the same model ID as mine; I have only its filed report. This report carries no user authority.

## Start-of-work declaration

- **Issue and plan:** #177, AC-8; live plan #143. I did not open GitHub. Scope approval and the maintainer's decisions are the author's unverified statements.
- **Role and reading rule:** independent-reviewer, with role-scoped reading (`AGENTS.md`, *Agent roles and harness*).
- **Work under review:** corrections to hypothesis card wording and its records. No source flow is run.
- **Source IDs:** P-2025-03, P-2026-17, P-2026-24, P-2026-25.
- **Evidence review / integration audit:** neither is required. No source, brief, registry row or source use changes.
- **Content synchronization assessment:** not required for this review, because it changes no file.
- **Independent reviewer available:** yes, this review.
- **Substantive-change discussion:** not triggered.

## Read in full, first line to last

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`, `governance/status-model.md`.
- The review 1 report, and the diff `4176bef..ac1c3e3`, including the Repository Intelligence part.
- The implementation record of this change, its work record, `research/hypotheses/HUM-3/state.toml` and `governance/memory.md`.
- The implementation record of 2026-12-17.
- The briefs of P-2025-03, P-2026-17, P-2026-24 and P-2026-25.

Named passages, each read whole:

- The top entry of `CHANGELOG.md`.
- In `research/hypotheses/HUM-3/card.md`: the table *Handoffs to assess*, the mechanism bullet that names Xu et al., and the *Next* paragraph.

No mandatory item was read only in part.

## Commands and results

Run in a fresh clone, `/tmp/rvX2_clone.Bbg8/repo`, at `ac1c3e3`.

| Command | Result |
| --- | --- |
| `python3 tools/hypothesis_register.py build`, then `git status --short` | No difference |
| `python3 tools/hypothesis_register.py check` | Matches |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| Repository Intelligence `verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `tools/repository_gate.py`, base `a3e9d49` | "Repository Gate passed." |

Run on the worktree, which stayed clean:

| Command | Result |
| --- | --- |
| `git diff --stat 4176bef..ac1c3e3` | 7 files; no matrix file, registry row or brief |
| `python3 -I /tmp/rvX2_clone.Bbg8/cmp.py` (compares review 1's 14 text blocks with the files, ignoring line breaks) | See check 1 |
| `git rev-parse 170dd08:<review 1 file> HEAD:<review 1 file>` | Same blob, `89653f337d7fbec03ea0e5043fe3ab261027bc99` |

## Check 1: replacements applied exactly

In every row the present text occurred once at `4176bef` and is absent at the head, and the replacement occurs once at the head.

| Point | File | Result |
| --- | --- | --- |
| M1, fix 1 | `card.md`, table cell | Exact; also in the built register |
| M1, fix 2 | Implementation record | Exact |
| M1, fix 3 | `CHANGELOG.md` | Exact |
| M2 | Implementation record | Exact |
| N1 | `card.md`, mechanism bullet | Exact; also in the built register |
| N2 | `card.md`, *Next* | Exact; also in the built register |
| N3 | Work record, `human_decision` | Exact |

The review 1 report is unchanged since its filing commit `170dd08`.

## Check 2: the replaced statements are true

- **P-2026-24 and P-2026-25, considered on 2026-12-17:** true. The 2026-12-17 record, *Considered and not entered*, lists them "for the premise: none has a measure per receiver". Both briefs list review effort as not measured; their outcome is the first change to a line.
- **Both taken in under #147:** true. Both briefs say "Registered and briefed under Flow A in #147", batch 7.
- **"not … screened systematically":** consistent with that record, which says the screen was made "by reading, not by an exhaustive script".
- **P-2026-17 cell:** agrees with its brief (lower detection, overlapping intervals, no credible time difference, seeded smells, fixed documents).
- **Flow D for B-N3:** true. The status model says a finding shown "to be wrong or incomplete is a correction and follows Flow D". It also lists brief text among the changes that trigger Flow D. Flow C is for a changed source.
- **N1:** true. The P-2025-03 brief gives top-quartile reviews .0628, p = .086, +6.5%, −0.9 to +14.4%, "includes zero". Commits are −19.3%, derived.
- **N2:** agrees with `state.toml` and with the registry row of P-2026-40 (`In progress`).
- **N3:** consistent with the implementation record, which says the matrix update's record carried the points.

## Check 3: the new section and the other record statements

*Corrections after independent review 1*:

- **Correct:** the head, model, date and outcome; two material and three non-material points; the places where each was applied; the description of M1 and M2; the statement that both defects lay outside review 4's text; the three-experiments sentence checked against briefs only; the note that A-N3 no longer has review 4's exact wording; no row, strength or verdict changed.
- **Not correct:** "The paragraphs above describe the change as corrected." This fails for one bullet (M1 below).

Other statements:

- **Table row for A-N3:** updated and consistent with the card.
- **"Nine are applied to the card with the reviewers' replacement text":** no longer literally true for A-N3, but the new section says so openly. See N1 below.
- **CHANGELOG entry:** consistent.
- **`governance/memory.md`, line for this change:** consistent (nine applied, three open, the #143 update and P-2026-40 still to do).
- **Work record:** consistent, apart from a stale comment (N2 below).

## Check 4: nothing else changed

- `card.md`, `CHANGELOG.md` and the work record equal their `4176bef` text plus review 1's replacements and nothing more (by script, ignoring line breaks).
- The implementation record also changes the A-N3 table row and adds the new section. Both follow from the corrections.
- The built register equals a fresh build.
- The Repository Intelligence changes are hashes and the entry for the review 1 report.

## Findings

### Material

**M1. The implementation record misdescribes the card's *Next* paragraph after N2.**

- File: `governance/reviews/issue-177-2026-12-25-hum3-closing-wording-implementation.md`, lines 73-74.
- The card now says "the final review and the #143 update remain, and P-2026-40 stays `In progress`". `state.toml` names the same three things. The record still says both name only the final review.
- The new section then says that the paragraphs above describe the change as corrected, which this bullet contradicts.
- It is material under this review's rule that a false statement in a record is material. No claim, row or verdict depends on it.

Present:
```
- The card's *Next* paragraph and `state.toml` name the final review as the
  remaining step.
```
Replacement:
```
- The card's *Next* paragraph and `state.toml` name the final review and the
  #143 update as the remaining steps, and say that P-2026-40 stays
  `In progress`.
```

After this edit, rebuild Repository Intelligence.

### Non-material (optional)

**N1. Same file, lines 35-37.** The exception for A-N3 is stated only in the later section.

Present:
```
Nine are applied to the card with the reviewers'
replacement text, each checked against the source's brief before it was
applied:
```
Replacement:
```
Nine are applied to the card with the reviewers'
replacement text (A-N3 was reworded after independent review 1, see below),
each checked against the source's brief before it was applied:
```

**N2. `governance/work-records/2026-12-25-issue-177-hum3-closing-wording.toml`, line 5.** Review 1 is now filed, so the comment is out of date. I rate it non-material because the value below it, `Corrections required`, is the actual latest recorded outcome, and the record-only step replaces both.

Present:
```
# Pre-review placeholder: the independent review of this change is not yet recorded.
```
Replacement:
```
# Outcome of the latest filed independent review; it is updated when a later review is filed.
```

## Limits

- The author and both reviewers are Claude models.
- I did not open GitHub. The #147, #148 and #149 lines, PR #227 and the maintainer's decisions are not verified.
- I opened no original. The corrected sentences were checked against the briefs and records. `tools/claim_check.py`: not checked, because no brief changed.
- I did not re-review the other eight applied sentences; review 1 covers them.
- I did not screen the other C2 sources for volume per receiver.
- This is the second `Corrections required` on this change. Under the round limit in `governance/independent-review.md` (#163, M9), the maintainer decides how to proceed.

## Outcome

`Corrections required` (M1). Any further check can be limited to that sentence, any optional points applied, and the rebuilt Repository Intelligence file.
