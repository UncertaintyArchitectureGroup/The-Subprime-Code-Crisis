# Issue #177 AC-6, HUM-3 intake batch 2: independent review 2, part A (P-2026-35, P-2026-36)

- **Reviewer:** `claude-sonnet-5-6` (Sonnet 5.6), independent-reviewer role, clean session. I am not an opus model or `claude-fable-5-2`.
- **Authors:** opus `source-reviewer` sessions wrote the briefs (each brief names `claude-opus-5-6`). `claude-fable-5-2` wrote the shared files and the record and applied the corrections. I wrote none of it and saw no author notes, only the filed reports.
- **Date:** 2026-12-21. **Reviewed head:** 76812b6 (`76812b6cb0482ca20af2ca1a0308a95e3be46b09`). **Base:** c0d361b.
- **Authority:** this report carries no user authority. I cannot see the project thread. Statements about the maintainer's decisions are the author's and I have not verified them.

## Outcome: `Corrections required`

All review 1 findings for part A are applied, and the corrected sentences agree with the originals. One material defect remains: both briefs still say that no independent review has taken place.

This is the second `Corrections required` on this change. Under `governance/independent-review.md` (*Round limit*), the author does not start a third round alone. The remaining finding and the positions go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop.

## Start-of-work declaration

- **Active issue and plan:** #177 (AC-6); #143. Scope approval is the author's unverified statement.
- **Role:** `independent-reviewer`, role-scoped reading under `AGENTS.md`.
- **Flow:** A. Read-only repeat review of the corrections and what they touch.
- **Source IDs:** P-2026-35 and P-2026-36.
- **Files in scope:** the two briefs; their rows and entries in `evidence/SOURCES.md`, the primary index, `REFERENCES.md` and `CHANGELOG.md`; the statements about them in the implementation record.
- **Reviews needed:** evidence-review check and integration-audit check. Content synchronization is checked, not performed.
- **Reviewer available:** yes. **Substantive-change discussion:** not triggered. The round limit sends the next step to the maintainer.
- **Playbooks:** status model, evidence review, integration audit, independent review, templates, content synchronization, PR process.

## Read in full (first to last line)

- **Rules:** `AGENTS.md` (no nested file exists), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file and the three skills.
- **Playbooks:** `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `templates.md` (all of it), `content-synchronization.md`, `pr-process-and-synchronization.md`.
- **Named section:** `hypothesis-evaluation.md`, the *Source strength rubric* with *Concerns* and *Caps*, to the start of *Derived verdicts*.
- **Work:** the HUM-3 card, the implementation record, both review 1 reports (A and B), both part A briefs.
- **Files citing the sources:** `evidence/SOURCES.md`, the primary index, `REFERENCES.md`, `CHANGELOG.md`; also `governance/memory.md`.
- **Originals:**
  - P-2026-35: all the text; page 3 also as an image.
  - P-2026-36: pages 6 to 8 as text, pages 6 and 7 as images, and the test-manager passage in §VII. I did not reread the whole paper; this is a delta review.
- **Not read:** the generated Repository Intelligence JSON (searched only; `verify` passed).

## Originals opened

Each was fetched once with `curl -sL` into a new directory outside the worktree.

| Object | HTTP | SHA-256 | Against the record |
| --- | --- | --- | --- |
| `arxiv.org/pdf/2606.22721v1` (5 pages) | 200 | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches |
| `arxiv.org/pdf/2606.26505v2` (13 pages) | 200 | `120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace` | matches |
| the two arXiv abstract pages | 200 | not hashed | |

No host refused a request.

## Commands and results

The repository checks ran in a copy of the worktree under `/tmp`.

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| Repository Gate | not run, as instructed |
| `claim_check`, P-2026-35 (`-raw` text, `2c4e8490...`) | quotes 36 found, 0 not found; numbers 192 found, 24 not found |
| `claim_check`, P-2026-36 (default text, `1d1d1fd0...`) | quotes 41 found, 0 not found; numbers 125 found, 23 not found |

Both sets of counts match the record's figures after the corrections. The unfound numbers are the same classes that review 1 checked by hand (figure readings, 2,094, 181, one untraced 12).

**Changed numbers and readings rechecked**
- **Figure 2 human reviews:** I measured bar heights in pixels at 300 dpi by script. They give about 1.2 (January) and 2.0 (June) thousand. Scaled to the 11,415 total they give 1.25 and 2.16. "About 1.3 to about 2.1" holds.
- **Figure 6:** AOI 5 is about 105 and 124 pixels, AOI 6 about 96 and 86. The plotted intervals overlap for both.
- **26 agent-side reviewers:** in the original text, pages 3 to 4.
- **Major-concern counts:** the corrections changed no mark or count for either source.

**Script check of review 1's texts:** every proposed replacement text for part A is present verbatim in the head, except finding 3, which was applied with a difference.

## Review 1 findings

| # | Subject | State | Judgment |
| --- | --- | --- | --- |
| 1 | ALT-5 cell and finding heading | applied | Supported by §4.1, §3.5 and Figure 2. See O1. |
| 2 | Figure reading in the part 1 row | applied | Correct. |
| 3 | Changelog sentence | applied with a difference | I accept the reason. Part B's text names all four sources, says P-2026-36 used human-written code, and calls P-2026-35 "reviewer behaviour", not review depth. |
| 4 | Context of the "glance" quote | applied | Matches §VI-A, page 8. See O2. |
| 5 | Saccade gaps with qualification (heading, bullet, part 2 row) | applied | Matches page 7 and Figure 6. One further sentence keeps the old form (O3). |
| 6 | Screening record quoted whole | applied | Matches the H03 `relationship` field of the Candidate Register exactly. |
| 7 | "seven inconsistencies" | applied | Correct. |
| 8 | Who wrote the briefs | applied | All four briefs name `claude-opus-5-6`. I cannot check what the sessions' final messages said. |
| 9 | Text mode of the P-2026-36 copy | applied | My default-mode copy gives the same hash. |
| 10 | Stale future tense | applied | |
| 11 | File sizes | applied | |
| 12 | Two contrasts side by side | applied | |
| 13 | Section number §3.3 | applied | |
| 14 | "on average" in `REFERENCES.md` | applied | The index entry was not asked for (O4). |

The record lists no part A finding as not changed.

## Material finding

### M1. Both briefs deny that any independent review has taken place

**Where**
- `evidence/primary/2026-yu-habituation-at-the-gate.md`, lines 19 to 25 and 528 to 535.
- `evidence/primary/2026-khojah-same-scrutiny-more-time.md`, lines 19 to 23 and 427 to 433.
- The implementation record, lines 133 to 135.

**Problem**
- Both briefs say "No independent review of this brief has taken place yet" (the Khojah brief adds "and none is claimed"). Both call the front-matter value a placeholder and give "Outcome: none yet".
- This is false at 76812b6. Review 1 is filed and returned `Corrections required`, and its corrections changed both briefs.
- `evidence/README.md` requires an `Independent review` section that matches the outcome.
- The correction diff does not touch these passages. My task brief said they now record review 1; they do not.

**Fix (a), Yu brief, lines 19 to 25.** Present text, from "No independent review of this brief has" to "synchronisation and trace." Replacement:

> Independent review 1 (2026-12-21, head `fe6133f`) returned `Corrections required`; its corrections are applied in commit `76812b6`. Independent review 2, part A (2026-12-21, head `76812b6`) also returned `Corrections required`. The front-matter value `independent_review = "Corrections required"` records that outcome. The calling session's batch 2 implementation record holds the registration, synchronisation and trace.

**Fix (b), Khojah brief, lines 20 to 23.** Present text:

> The front-matter value `independent_review = "Corrections required"` is a placeholder, because the validator accepts only the four review outcomes. No independent review of this brief has taken place yet, and none is claimed.

Replacement:

> Independent review 1 (2026-12-21, head `fe6133f`) returned `Corrections required`; its corrections are applied in commit `76812b6`. Independent review 2, part A (2026-12-21, head `76812b6`) also returned `Corrections required`. The front-matter value `independent_review = "Corrections required"` records that outcome.

**Fix (c), both `Independent review` sections.** Replace the "Proposed independent reviewer" and "Outcome" bullets with:

> - Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes; review 1, part A, at head `fe6133f`; review 2, part A, at head `76812b6`.
> - Outcome: `Corrections required` (both rounds). Reports: [review 1, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-a.md) and the filed review 2, part A, report. No `Verified` state is proposed.

Add the link to the review 2 report when it is filed.

**Fix (d), implementation record, lines 133 to 135.** After "each brief says so.", add:

> Review 1 has since reported `Corrections required`, so the value now records a real outcome and each brief says which.

If the maintainer's decision changes what follows (for example, a further check or an accepted limit), the text should record that decision and not replace the outcomes above.

## Non-material observations

**O1. ALT-5 cell label.** Yu brief, line 311. "For ALT-5:" introduces items that are mostly limits on ruling ALT-5 out, not evidence for it. Replace "For ALT-5:" with "Leaving ALT-5 open:".

**O2. Which statement shows lighter review.** Khojah brief, line 165. The "glance" quote is now the authors' example of extra attention, under a heading about closer and lighter review. Before "One test manager who trusted AI more said", insert: "That quote is the authors' example of extra attention; the statement of lighter review is the next one."

**O3. Old form left in the screening comparison.** Khojah brief, line 388. Present: "and two segments differ in opposite directions; both facts are missing." Replacement: "and the plotted centres of two segments differ in opposite directions inside overlapping intervals; both facts are missing." I rate this non-material because the finding itself now carries the qualification.

**O4. Index entry.** `evidence/primary/README.md`, line 79. Replace "later reviews approve more and carry fewer inline comments" with "later reviews on average approve more and carry fewer inline comments".

**O5. Superseded counts described as final.** Implementation record, lines 79 to 81. The table gives P-2026-36 as 39/0 and 124/23; the later paragraph gives 41/0 and 125/23. Replace "final runs by the source-reviewer sessions and repeated by the calling session with the same result." with "runs before independent review 1, by the source-reviewer sessions and repeated by the calling session with the same result; the counts after the corrections are given below."

## Other consistency checks

I found no sentence in the registry rows, bibliography entries, changelog entry or record that states the old figure reading, the old count of inconsistencies or the old text mode. No direction for HUM-3 or a rival changed, and no sentence I checked in part A makes one `Supports` or `Weakens`.

The states themselves are allowed: `Reviewed brief`, integration audit `In progress`, `Last verified` `—`, `current_use` `REFERENCES.md`.

## Limits

- I did not open the replication scripts or packages, the ASE proceedings or the workshop page.
- I did not reread the whole of P-2026-36.
- Outside part A, seen only by a text search: the `Independent review` sections of the P-2026-37 and P-2026-38 briefs also still say "Outcome: none yet", and their state paragraphs still call the value a placeholder used before review. Part B should confirm this, and the same fix applies.
- I assign no verdict on the hypothesis.
- I edited, committed and pushed nothing in `/tmp/rv177j2`; its status is clean.

**Outcome: `Corrections required`**
