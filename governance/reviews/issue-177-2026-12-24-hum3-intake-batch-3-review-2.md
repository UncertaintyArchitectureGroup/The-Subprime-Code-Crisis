# Issue #177 AC-6, HUM-3 intake batch 3: independent review 2 (repeat review after review 1)

**Outcome: `Corrections required`.** One material finding (F1): a sentence about what review 1 agreed with, in the implementation record. All material and non-material findings of review 1 are applied and resolved. I found no new defect in any brief's numbers, quotes, directions, marks or states that I rate material.

- **Reviewer:** `claude-sonnet-5-6`, a new clean session with no access to the authors' notes. Review 1 was done by other sessions of the same model, and I saw only their filed reports.
- **Authors (as stated to me):** `claude-opus-5-6` (four source-reviewer sessions, the briefs) and `claude-fable-5-2` (registry, index, bibliography, changelog, record, application of review 1).
- **Date:** 2026-12-24.
- **Reviewed head:** `0d8357a1c193313ec9cb4722f897c8e4613aebd1`. **Base:** `8b861aa`. **Delta:** `d5d9268..0d8357a`.

## Start-of-work declaration

- **Role:** independent-reviewer, role-scoped reading.
- **Issue and plan:** #177 AC-6, plan #143. I did not open either thread, so scope approval and maintainer decisions are the author's unverified statements.
- **Flow:** A, delta repeat review.
- **Sources:** P-2026-39, P-2026-40, P-2026-41, P-2026-42.
- **In scope:** evidence review and integration audit (started, not complete). Content synchronization assessment required.
- **Independent reviewer:** this session.
- **Substantive-change discussion:** not triggered by this delta.
- **Edits:** none. Nothing was committed, pushed or commented.

## Findings

### F1. Material: false statement about the review history

**Location:** `governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-implementation.md`, section *Corrections after independent review 1*, first paragraph (lines 176-178).

**Present text:**

> Both agreed with the judgment calls listed above (design class, selection marks, conflict-of-interest marks, P-2026-42 part 2 and prediction 1).

**Why it is wrong:**

- Part A reviewed only P-2026-39 and P-2026-40. It gave no view on P-2026-42 part 2 or prediction 1, the P-2026-42 selection or conflict-of-interest marks, or the P-2026-41 design class.
- Part B says that P-2026-39 and P-2026-40 were "not reviewed here".
- The sentence therefore credits two reports with agreement that each gave only for its own two sources. The P-2026-42 judgments would appear to have had two reviews when they had one.

**Replacement text:**

> Each agreed with the judgment calls listed above that concern its own two sources: part A with the design class of P-2026-39, the selection mark of P-2026-40 and the conflict-of-interest marks of P-2026-39 and P-2026-40; part B with the design class of P-2026-41, the selection marks of P-2026-41 and P-2026-42, the conflict-of-interest mark of P-2026-42, and P-2026-42 part 2 and prediction 1.

### Non-material observations

None of these affects the outcome. Each may be applied or left.

**O1.** `evidence/primary/2024-grandel-comcat-documentation-comprehension.md`, *Remedy 3* row (line 256).
- The row treats the comments as prose, while the brief now says elsewhere that this is not clear. The review-1 M3 text was applied in the places it named.
- Present: "Toward a benefit, and so against the card's expectation for prose:"
- Replace with: "Toward a benefit, and so, if the comments count as prose (see *Source hypothesis comparison*), against the card's expectation for prose:"

**O2.** `evidence/primary/2024-yan-ivie-anchored-explanations.md`, *Remedy 3* row (line 272).
- Present: "and nobody was observed checking a label against the code."
- Replace with: "and no observation of anyone checking a label against the code is reported."

**O3.** Same file, the paragraph on the authors' stated limits (lines 364-365).
- The reply added elsewhere for review-1 M4 is not repeated here.
- Present: "On page 8 they name the likeness between quiz answers and explanations."
- Replace with: "On page 8 they name the likeness in length between quiz answers and explanations as a potential threat and note that it held similarly for both conditions."

**O4.** Same file, *Tool under test* (line 67).
- The statement about labels appearing on hover runs from page 4 onto page 5.
- Present: "for longer suggestions the expression labels appear on hover."
- Replace with: "for longer suggestions the expression labels appear on hover (pages 4 and 5)."

## Review-1 findings: state at `0d8357a`

A script confirmed that each replacement text is present, with whitespace normalised, and that each superseded text is absent.

| Finding | Subject | State | Judgment |
| --- | --- | --- | --- |
| A M1 | P-40 ALT-6b row | Applied | Resolved; says what was and was not detected |
| A M2 | P-40 remedy 3 row | Applied | Resolved; see O1 |
| A M3 (brief, record) | Whether inline comments are a checkable representation | Applied in both | Resolved; see O1 |
| A M4 (finding bullet, screening item, record) | Authors' reply to the validity threat | Applied in all three | Resolved; matches p. 8; see O3 |
| A M5 (both sub-items) | P-39 remedy 3 row | Applied | Resolved; matches p. 9 and Appendix C p. 14; see O2 |
| A N1 | Quote "where the text allows" (two briefs) | Applied | Resolved |
| A N2 | Assumption behind the derived p value | Applied | Resolved; recomputed |
| A N3 | Two facts under source strength | Applied | Resolved |
| A N4 | Time wording, P-40 | Applied | Resolved; no times or direction are printed |
| A N5 | Labels on hover | Applied | Resolved; see O4 |
| A N6 (optional) | P-40 part 2 direction | Applied | Resolved |
| B M1 | "Time reviewing defined differently" | Removed | Resolved; marks and counts unchanged |
| B M2 | "Leans towards ALT-6b" | Replaced | Resolved |
| B N1 | P-42 prediction 4 cell | Applied | Resolved |
| B N2 | p values on p. 10 | Applied | Resolved; p. 10 prints .86, 0.67, .67 |
| B N3 | Changelog sentence | Applied | Resolved |
| B N4 | P-2026-08 in the duplicate check | Applied | Resolved |
| B optional (two) | Omitted statement; further P-42 inconsistencies | Not applied | Correctly disclosed in the record |

## Other checks

- **Delta scope.** A whitespace-insensitive word diff over the evidence files and `CHANGELOG.md` shows only the listed corrections and the updates to state paragraphs and *Independent review* sections. The Repository Intelligence file changes only hashes and titles for changed files and the two reports.
- **Direction cells.** Exactly two changed, as the record says: P-40 part 2 (`Not applicable` to `Cannot distinguish (indirect)`) and P-42 prediction 4 (`Cannot distinguish` to `Not applicable (not measured)`).
- **Old wording.** No brief still says "leans towards", "defined differently" or that no review has taken place. "Results point both ways" remains once in the P-41 brief, about that source's own mixed results, and is correct there.
- **Consistency and links.** I found no contradiction with the changed text in the registry rows, index, bibliography or changelog. Both review-1 report links resolve.
- **States.** All four briefs carry `independent_review = "Corrections required"`, `Reviewed brief` and integration audit `In progress`, with no `Last verified` date. The state paragraphs and *Independent review* sections record review 1 accurately, and the rules allow these states.
- **Holm reading of the P-39 p values.** At 30 degrees of freedom, F = 4.25 gives p = 0.048 (times 3 = 0.144). F = 9.82 gives p = 0.0038 (times 3 = 0.0115). This agrees with the printed 0.14 and 0.011 under the assumption the brief states. 90.2 − 65.0 = 25.2.
- **Originals.** The passages behind the changed sentences match:
  - P-39: p. 4 labels (the hover statement continues onto p. 5), p. 8 validity threat, p. 9 error states and footnote 4, Figure 9 (rendered), Appendix C p. 14.
  - P-40: pp. 7, 8 and 10.
  - P-41: Table II p. 5, §III-B and §III-C p. 8.
  - P-42: Table 4 and pp. 9-10.

## Originals opened

My own copies, one try each, all HTTP 200. No host known to be refused was requested. All eight hashes match the implementation record.

| Source | URL | PDF SHA-256 | Text SHA-256 |
| --- | --- | --- | --- |
| P-2026-39 | arxiv.org/pdf/2403.02491v1 | `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` | `5f4b7fc64d4909ba1300141f94512fff38e5d633d49aa78f78d504133bbd4bc5` |
| P-2026-40 | arxiv.org/pdf/2407.13648v1 | `4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718` | `fbebc4b919ae83a195c15be89f7a53b12dcd41c520c9861656e5da7b9d5b5eb1` |
| P-2026-41 | arxiv.org/pdf/2411.11401v3 | `893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4` | `bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2` |
| P-2026-42 | arxiv.org/pdf/2507.13499v1 | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | `f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9` |

## Commands and results

- `git log`, `git status --short` (clean), `git diff --stat d5d9268 0d8357a`, `git diff -w --word-diff=porcelain d5d9268 0d8357a`.
- `curl -sL`, `sha256sum`, `pdftotext`, page rendering, and my own scripts run with `python3 -I`.
- `python3 tools/claim_check.py <brief> --source <text>`, exit 0 for all four. The counts match the record's post-correction counts:

| Source | Quotes found / not found | Numbers found / not found |
| --- | --- | --- |
| P-2026-39 | 33 / 0 | 159 / 4 |
| P-2026-40 | 48 / 0 | 131 / 1 |
| P-2026-41 | 35 / 0 | 179 / 6 |
| P-2026-42 | 35 / 0 | 151 / 1 |

- The unmatched numbers are the figure readings, labelled as such, and the issue number 181.
- In a copy of the worktree:
  - `python3 -m tools.repository_validator`: Repository contract passed.
  - `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
  - Repository Intelligence `verify`: context is fresh.
  - `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
  - The Repository Gate was not run, as instructed.

## What I read in full

- **Governance and orientation:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md` (which holds the evidence brief standard), `evidence/SOURCES.md`, `REFERENCES.md`, `CHANGELOG.md`, `evidence/primary/README.md`.
- **Role and skills:** `.claude/agents/independent-reviewer.md`; skills `independent-review`, `flow-a-intake`, `validator-pitfalls`.
- **Playbooks:** `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `templates.md`, `content-synchronization.md`.
- **Rubric and card:** `hypothesis-evaluation.md`, the source strength rubric with Concerns and Caps (lines 454-599); the HUM-3 card.
- **Change under review:** the implementation record, both review-1 reports, and all four briefs.

I did not read the earlier #177 search records that mention these sources, because this delta changes neither their use nor their status. I did not read the generated Repository Intelligence file line by line.

## Limits

- I could not see the issue thread, so statements about maintainer decisions are unverified.
- I did not open publisher or venue versions, the later P-40 version, or any replication package.
- This was a delta review. I did not re-review unchanged parts of the briefs against the originals.
- Authors and both reviews are Claude models, so this is not a check by a human or a non-Claude model.
- No hypothesis verdict is given.

## Outcome

`Corrections required`, on F1 only.

This is the second `Corrections required` on the same change. Under the round limit in `governance/independent-review.md` (M9), the author does not start a third round alone. The remaining finding, the author's position and this position go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop. A maintainer acceptance is not `Confirmed` and permits no `Verified` transition.

My position: F1 is a one-sentence correction to the record. It changes no brief, direction, mark, number or state.
