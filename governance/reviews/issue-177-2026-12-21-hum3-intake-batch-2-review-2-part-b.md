# Issue #177 AC-6, HUM-3 intake batch 2: independent review 2, part B (P-2026-37, P-2026-38)

- **Reviewer model:** `claude-sonnet-5-6`, clean session, no access to the author's notes. I wrote none of the work.
- **Authors, as stated:** `claude-opus-5-6` source-reviewer sessions (briefs) and `claude-fable-5-2` (shared files, implementation record, corrections).
- **Date:** 2026-12-21. **Reviewed head:** `76812b6` (`76812b6cb0482ca20af2ca1a0308a95e3be46b09`). **Base:** `c0d361b`. Review round 2.
- **Authority:** this report carries no user authority. I cannot see the project thread. Statements about the maintainer's decisions are the author's unverified statements.

## Outcome: `Corrections required`

All four material findings of review 1 are resolved. One new material defect exists: both briefs still say that no independent review has taken place. I found no error in a corrected number, mark, count or direction. I assign no verdict on the hypothesis.

This is the second `Corrections required` on this change for part B. Under `governance/independent-review.md` (*Round limit*), the author does not start a third round alone; the finding goes to the maintainer.

## Start-of-work declaration

- Active issue and plan: #177 (HUM-3), AC-6; #143. Scope approval is taken from the author's record.
- Role: `independent-reviewer`. Flow: A.
- Files in scope: the two briefs; their rows and entries in `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md` and `CHANGELOG.md`; the statements about them in the implementation record.
- Source IDs: P-2026-37, P-2026-38.
- Evidence review and integration audit: both under review. Content synchronization assessment: required.
- Independent reviewer available: yes. Substantive-change discussion: not triggered.
- Playbooks: status model, evidence review, integration audit, independent review, templates, content synchronization.

## Read first line to last

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file, and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `content-synchronization.md`, `templates.md` (whole).
- `hypothesis-evaluation.md`: the source strength rubric with *Concerns* and *Caps* (the named section, not the whole file).
- The HUM-3 card, the implementation record, the review 1 part B report, both briefs.
- `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md`, `CHANGELOG.md`.
- In the originals: the passages, tables and figures behind corrected sentences, not every page.

## Originals opened (own copies, one `curl -sL` each)

| Object | SHA-256 | Match with record |
| --- | --- | --- |
| `arxiv.org/pdf/2508.11034v2` | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | yes |
| `arxiv.org/abs/2508.11034` | not hashed | not applicable |
| `sscalabrino.github.io/files/2026/TSE2026MoreCodeLess.pdf` | `2e228e9af3b2c04e78b1aea325c3e7efb24bd28424bb0cee8d7198f58207c85f` | yes |

Figures rendered: Collante Figure 3 (page 16); Martin-Lopez Figure 1 (page 3, also at 300 dpi) and page 10 (Figure 3, Table VII).

## Commands and results

- `claim_check.py`, P-2026-37 (`pdftotext -layout`, text `20e9e6ed7c6375978912b4442e147fe1f92e6663d680781beb0fc33543146b91`): quotes 41 found, 0 not found; numbers 141 found, 0 not found. Same as the record.
- `claim_check.py`, P-2026-38 (`pdftotext`, text `5bbba024f17c1ac41d2b5e520839d093c343cbdeb4c43712ed57e419df06b4e4`): quotes 50 found, 0 not found; numbers 252 found, 7 not found. Same as the record. The seven are figure readings (7.5, 94%, 86%, 97%), derivations (68%, 23.3%) and an issue number (181).
- In a copy of the worktree: `repository_validator` passed; `evidence_state_check` passed; RI `verify` fresh; unit tests 298, OK. The gate was not run, as instructed. The worktree stayed clean.
- N2 recomputed by inline `python3 -I` script (s = SE / sqrt(1/1367 + 1/n2), middle half = median ± 0.6745 s in log1p hours). Equal groups give s = 1.95 and about 1.7 to 36 hours. n2 = 1,600 gives 2.02. n2 = 100, 30 and 10 give middle halves of about 5 to 15, 6.5 to 12 and 7.5 to 11 hours. The boxes are about 8 to 10.
- Review 1's quoted replacement blocks were compared with the current files by script after whitespace normalisation. All are present verbatim except the one the record lists as placed in brackets.

## Review 1 findings and their state

| Finding | State | Judgment |
| --- | --- | --- |
| M1, conflict of interest | applied | Text and the five counts are the reviewer's. The record line was added. `No concern` fits the rubric: funding is stated and no link to a seller of the kind of tool is established. Counts match the marks: (a) none, (b) none, (c) one (precision), (d) none, (e) two (confounding, precision). |
| M2, changelog sentence | applied | The reason for preferring the part B text to part A's is true: it names all four sources, calls P-2026-36 human-written code with a label and P-2026-35 reviewer behaviour. Accepted. |
| M3, lines of code (a, b, c) | applied | Table VII (page 10) gives OR 1.00 [1.00, 1.01], p = 0.529, as a main effect. The paper does not define the count. No stale "Amount of code" or "all the code" wording remains. Direction unchanged. |
| M4, screening record H16 (a, b) | applied | Checked against the Candidate Register. H16 carries the professionals subgroup and the non-robust answering time. It omits BSc students, closed questions, the interaction model, the LOC coefficient, session 1, open questions and D4. |
| N1, author statements | applied with a difference (second point) | The reason is true: the ceiling limit is the first item of a semicolon list. "Conservative rather than inflated" is on page 11 and "human oversight, accountability, and collaboration" on page 13. Accepted. |
| N2, residual spread | applied | Arithmetic holds. See observation O1. |
| N3, arXiv DOI | applied | The abstract page shows only the arXiv-issued DOI. |
| N4, stale "to be added" | applied | Both briefs. |
| N5, BSc experience | applied | Figure 1: the BSc median line sits on the lower box edge, at 2. MSc 3, all 3. |
| N6, author model ID | applied | All four briefs name `claude-opus-5-6`. What the sessions' final messages said cannot be checked. |

No corrected direction for HUM-3 or a rival changed in part B. The registry, index and bibliography rows for P-2026-37 and P-2026-38 contain nothing that contradicts the corrections.

## Material finding

### M1. Both briefs state that no independent review has taken place

The front matter value `Corrections required` is now the real outcome of review 1. The state paragraphs and *Independent review* sections were not updated: they still call it a placeholder that reports no outcome. These statements are false at head `76812b6`. They also contradict the implementation record's *Corrections after independent review 1*. `evidence/README.md` requires the *Independent review* section to match the outcome. The batch 1 briefs record each review round there.

The record name `...-review-2-part-b.md` below is my assumption; use the name under which this report is filed.

**(a) `evidence/primary/2025-collante-llms-code-review-process.md`, lines 19-22.**

Present: "No independent review of this brief has taken place. The front-matter value `independent_review = "Corrections required"` is the placeholder used in these intakes before review, because the validator accepts only the four review outcomes; it reports no outcome."

Replacement:

> The front-matter value `independent_review = "Corrections required"` was the pre-review placeholder used in these intakes. Independent review 1 (2026-12-21) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-21) returned `Corrections required` for this state wording; that is the recorded outcome.

**(b) `evidence/primary/2026-martin-lopez-more-code-less-understanding.md`, lines 19-22.**

Present: "The front-matter value `independent_review = "Corrections required"` is a schema placeholder used before review (the validator accepts only the four review outcomes). No independent review of this brief has taken place, and none is claimed."

Replacement: the same three sentences as in (a).

**(c) Collante, line 456.** Present: "- Outcome: none yet. The front-matter value is a placeholder."

**Martin-Lopez, lines 479-480.** Present: "- Outcome: none yet. The front-matter value is a placeholder (see *Current state*)."

Replacement in both:

> - Review 1 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `fe6133f`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-b.md). Its findings are applied in this text; where one was applied with a difference, the batch 2 implementation record says so.
> - Review 2 (Claude Sonnet 5.6, `claude-sonnet-5-6`, head `76812b6`): **Corrections required** (state wording); [record](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-b.md).

If the text is corrected after this review, add "Applied in this text." to the review 2 line. Do not write `Confirmed` without a review that returns it.

**(d) `governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-implementation.md`, lines 133-135.**

Present: "1. **States.** As in batch 1: `Reviewed brief`, integration audit `In progress`, and `independent_review = "Corrections required"` as a schema placeholder until the review of this batch reports; each brief says so."

Replacement:

> 1. **States.** As in batch 1: `Reviewed brief`, integration audit `In progress`, and `independent_review = "Corrections required"`, which was a schema placeholder before review 1. Review 1 returned `Corrections required`, so the value now records an outcome; each brief's state paragraph and *Independent review* section say so.

**Outside my part, for the caller:** the same stale wording is in `2026-yu-habituation-at-the-gate.md` (state paragraph near lines 19-23; lines 534-535) and `2026-khojah-same-scrutiny-more-time.md` (near lines 21-23; line 433). Fix (d) depends on fixing all four.

## Non-material observations

**O1.** Collante brief, line 207. The paper does not give the number of merged non-assisted PRs, so the premise should read as a condition.
- Present: "With 1,367 observations in each of two groups, a standard error of 0.0745 implies a residual standard deviation"
- Replacement: "If there were 1,367 observations in each of two groups, a standard error of 0.0745 would imply a residual standard deviation"

The conclusion holds.

**O2.** Martin-Lopez brief, line 356. The correction removed the blog URL, so "Re-judge this item if such a page is opened and registered" has no locator.
- Present: "(a company blog page about a PLC code copilot was seen only as web-fetch extracts, and a direct request was refused)"
- Replacement: "(a company blog page about a PLC code copilot, https://blog.se.com/digital-transformation/artificial-intelligence/2025/11/14/engineering-at-scale-how-ai-is-transforming-plc-coding/, was seen only as web-fetch extracts, and a direct request was refused)"

The mark does not rest on this page. I did not request it.

**O3.** Implementation record, line 136. The heading of decision 2 still states the old mark.
- Present: "2. **P-2026-38, conflict of interest `Major concern`.**"
- Replacement: "2. **P-2026-38, conflict of interest: `Major concern` before review 1, now `No concern`.**"

**O4.** Implementation record, lines 79-81. The table gives the counts from before the corrections but calls them final.
- Present: "final runs by the source-reviewer sessions and repeated by the calling session with the same result."
- Replacement: "runs before review 1 by the source-reviewer sessions, repeated by the calling session with the same result; the counts after the corrections are given under *Corrections after independent review 1*."

## Limits

- I did not open the publisher's version of P-2026-38, either replication package, the Schneider blog, or the Collante v1 PDF (no corrected sentence of my part rests on it).
- Part A sources were not reviewed, apart from the changelog sentence, the model ID lines and the stale state wording noted above.
- I did not read the GitHub issue or project thread.

## Outcome: `Corrections required`

Files: `/tmp/rv177j2/evidence/primary/2025-collante-llms-code-review-process.md`, `/tmp/rv177j2/evidence/primary/2026-martin-lopez-more-code-less-understanding.md`, `/tmp/rv177j2/governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-implementation.md`.
