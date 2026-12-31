# Issue #236, COD-1 labelled again and two briefs corrected: independent review 2

- **Reviewer:** `independent-reviewer` role, `claude-sonnet-5-6` (a Claude-family model). The session that wrote part A of review 1. No access to the author's notes or session.
- **Author:** `claude-opus-5-6`. Rows first written by `claude-opus-5-5` and `claude-fable-5-2`.
- **Finished:** 2026-12-31 09:31 UTC.
- **Reviewed head:** `da838080d5760a64bcd52c87d584fdf6d5da0955`. **Base of the corrections:** `8138c8d3b32b5b49a6fcd71dd6f6c41bd6375a65`. **Base of the change:** `d21fec3a177834aeddb89648f3c9fd147927eb34`, which is still `main`.
- **Outcome:** Corrections required (M1, M2). No label, strength, coherence line, verdict or added result is in question.

**Round limit.** This is the second `Corrections required` on this change. Under `governance/independent-review.md` (*Round limit*) the author does not start a third round alone. The findings go to the maintainer, who decides whether to correct, accept with a recorded limit, or stop. An acceptance is not `Confirmed` and permits no `Verified` transition. Both material findings can be fixed in text; I recommend correcting them and having only those corrections read once more.

## Scope

The diff `8138c8d..da838080` and what it touches. For everything else this outcome rests on review 1: the labels, strengths, verdicts, coherence lines, both added results, App. Figures A21 to A28 (part A), and the card, register, matrix form, brief notes and records as part B read them.

M1 was already in the head of review 1. I did not catch it in part A. M2 concerns a table that follows my own draft in part A, which left out the same uses.

## Commands and results

| Command (at the reviewed head) | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | built register matches |
| `repository_intelligence.py ... verify` | fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base d21fec3a` | one issue, the two `Verified` transitions without `independent_review = "Confirmed"`; expected |
| `diff` of my report of review 1 and the filed part A | identical |
| `git status --short`; `git ls-remote origin refs/heads/main` | clean; `d21fec3` |
| Search of the working tree for both sources, their authors and object names | see M2 |
| `gh api .../issues/236/comments` (read only) | the checkpoint of 09:27 UTC exists and names head `da83808` |
| `pdftotext` of P-2026-04 (the maintainer copy), of arXiv 2607.26375v1 and 2507.09089v2 | used under items 1 and 3 |

## Findings by item

**1. The points of review 1.**
- Part A: M2, N1, N3 and N4 are applied and true. M1 is applied in substance, with the gaps in M2 below. N2 is applied; see N2 and N5.
- Part B, M1: applied word for word. Every number agrees with the brief and the original: bug reports (p. 34); share with a comment −5.7 points, −9.1 to −2.3; comments per PR −0.18, −0.46 to 0.10; change requests 0.0, −0.9 to 0.9; merge time −0.44, SE 0.35, on 3.95; lines per PR +92.8, SE 173.9 (p. 83 prints 173.85). The two intervals and the change-request values are those the brief reads from the plot in Figure A14D.
- Part B, M2 and N1 to N13: applied at their places. The checkpoint for N12 is posted. N3 as worded needs a small fix (N1).

**2. The trace.** The rows I read are right in claim, relationship and action, and no row names a text that the additions make false. Uses are missing (M2).

**3. New and rewritten sentences.** True, except as in M1 and N2 to N5. The gloss of H0-A and H0-B agrees with the register. The work record's value and comment are right at this head. `review_rounds = 1` is right at this head (N7).

**4. Filed reports.** Part A is byte-identical to my file. I may not read the original of part B, so I cannot compare it; it was added in the one correction commit and is consistent with itself (M1, M2, N1 to N13 and its record).

**5. What no longer fits.** N1. I found nothing else in the changed files or the appendix.

**6. Same-PR final verification: not met on this head.** Registry and briefs carry `Verified`, 2026-12-31 and the new `verification_id`; the front matter says `Confirmed`; the head is level with `main`; the only failing gate is the expected one. But M1 changes a brief that carries the proposed state, and M2 is an open item of the integration-audit checklist. A corrected head needs a new review (condition 2).

## Material findings

### M1. The brief of P-2025-01 says that two briefs name it and use its results; four briefs name it, and two of them use no result

**Present text.** `evidence/primary/2025-metr-experienced-developer-productivity.md`, lines 27 to 29: "**Uses.** `README.md`, Chapters 1 and 3, `REFERENCES.md`, the two briefs that name this source and the register use the task-time and perception results, and nothing in them changes for this addition."

**Evidence.** The briefs of P-2023-01, P-2026-03, P-2025-10 (`2025-dora-ai-assisted-development.md`, line 88) and P-2025-12 (`2025-he-cursor-velocity-quality.md`, line 318) all name P-2025-01. The last two only point to it: a registry precedent, and "Cursor" mentions of METR's tooling. The new trace row M01-6 lists all four, so the change now contradicts itself.

**Fix.**
1. The brief, same lines: "**Uses.** `README.md`, Chapters 1 and 3, `REFERENCES.md`, the briefs of P-2023-01 and P-2026-03 and the register use the task-time and perception results, and nothing in them changes for this addition. The briefs of P-2025-10 and P-2025-12 name this source only in a pointer."
2. Implementation record, line 40: replace "other briefs and the register" with "the briefs of P-2023-01 and P-2026-03 and the register".
3. Trace row M01-6, cell *Source result and locator*: "Task-time result (P-2023-01, P-2026-03); a pointer only (P-2025-10, P-2025-12)".

Rebuild RI.

### M2. The integration audit trace leaves out uses that its own search finds

**Present text.** `governance/reviews/issue-236-2026-12-31-cod1-labelling-implementation.md`, *Integration audit trace*. For P-2026-04, row C04-5 covers only *E-CHEN-STRATTON* and *C2* of the register, and no row covers its other passages.

**Evidence.** The search named above the table also finds, outside dated history:
- `research/hypotheses/register.md`, system model, lines 879 and 889 to 896: three statements that rest on P-2026-04 (activity grows faster than later-stage completion; opened pull requests rise);
- the same file, lines 450 to 455, 508 and 705 (independence, versions, comparison rules), and the COD-1 gap map at line 972;
- `governance/hypothesis-evaluation.md`, about line 1125: the E3 cap names P-2026-04. It is a rule text, not a dated record, so the stated exclusion does not cover it;
- for P-2025-01: the register's version table, line 510, and `research/hypotheses/HUM-3/card.md`, line 506 (a reading of the original still to do).

`integration-audit.md` asks for every material use, including uncited repetitions (step 4), and the checklist says that the trace exists for every one. A register path does not reset a source, but an audit that runs for another reason covers its register uses too (*Hypothesis register rows*). None of these passages is made false by the additions.

**Fix.** Add these rows to the table, then rebuild RI:

```markdown
| C04-9 | `research/hypotheses/register.md`, system model (link Code → Review queue, current constraint, how the constraint moves) | Activity grows faster than later-stage completion; opened pull requests rise after adoption | Figures 3 and 4, pp. 51–52 | Synthesis | Keep: none rests on the growth of merged pull requests |
| C04-10 | `research/hypotheses/register.md`, independence and version notes, comparison rules and the COD-1 gap map | Identity of the study and edition; the row of COD-1 has results in both directions | §4.3, p. 31; identity | Direct | Keep; the gap map changed here |
| C04-11 | `governance/hypothesis-evaluation.md`, *Caps* | A cap on the strength of this source | Data partnership (identity) | Direct | Keep |
| M01-7 | `research/hypotheses/register.md`, version table; `research/hypotheses/HUM-3/card.md` | The accepted version; a reading of §5.3 of the original still to do | Identity; §5.3 | Direct | Keep |
```

Also change "Dated history, work records and review records under `governance/` are not in the table." to "`CHANGELOG.md`, `governance/memory.md`, work records and review records are dated history and are not in the table." The author should check each row against its place.

## Non-material points

- **N1.** `research/hypotheses/nodes/COD.md`, lines 310 to 311: "labelled again on 2026-12-31 (see below)". The dated section of the first part is above (line 228) and that of the narrowed part below (line 392). This is the wording of part B's N3. Write "(see above for the first part and below for the narrowed part)" and rebuild.
- **N2.** Implementation record, first matter for the maintainer: "the row would be `Weakens`" rests on the first task alone, which is my own wording in part A. Add after it: "This is the first task alone. In the extension task, which both groups did with a chatbot, the difference in accuracy is not detected (p = 0.45), while the files still differ in lines (+39.8%, initial code included)."
- **N3.** Implementation record, "For P-2026-01, P-2025-11, P-2026-03 and P-2025-10 the reviewer had the brief only": true, but it reads as the full list. Add: "Part A did not open the originals of P-2026-15, P-2026-10 and P-2023-03 either."
- **N4.** Implementation record, row B, N1 to N3 and N5 to N10, N13: "N8: the words are put in the sentence without the Source ID". The reviewer's words name no Source ID. Write "None" in the last cell.
- **N5.** Labelling record, P-2026-14 paragraph: "read them from the plot in review 1, took `no-exposure` at first". I took `no-exposure` before reading the plot. Write "took `no-exposure` at first, from the brief, then read the group means from the plot and resolved the code as the matrix has it".
- **N6.** Implementation record, row A, M1: the search terms `Chen` and `19%` of the reviewer's draft are not in the filed search, and the difference is not named. Add "two search terms (`Chen`, `19%`) were left out".
- **N7.** `research/hypotheses/COD-1/state.toml`: when the next commit is made, set `review_rounds = 2`. It cannot go in a record-only commit.

## Matters for the maintainer

- The round limit, above.
- The two matters the implementation record already puts to you (the code of P-2026-14, with N2; H0-A and H0-B).

## Limits

- I am a Claude-family model; other sessions of my model were labeller A and rater A. Part of what I check here is the application of my own proposals.
- The search for uses was by the named terms and IDs. A paraphrase with none of them can be missed; `report/03_the_aftermath.md`, line 15, is one that the trace does have.
- I did not compare part B with its original.
- Figure values are read from the brief and the plots.
- I reviewed no later commit and no merge tree.
- Model-diversity check unavailable.

## Independent review

- Primary agent or reviewer: session of #236, `claude-opus-5-6`
- Independent reviewer: `independent-reviewer` role, review 2
- Reviewer model ID and session: `claude-sonnet-5-6`; the subagent session that wrote part A
- Access to the author's notes or session: None
- Flow reviewed: the corrections after review 1; Flow D with same-PR final verification for P-2026-04 and P-2025-01
- Materials independently checked: the diff `8138c8d..da838080`, the two filed reports, the trace against a search of the tree, the checkpoint on #236
- Originals opened by the reviewer (exact version and location; unopened originals): P-2026-04, 19 November 2026 edition, maintainer copy (SHA-256 `56cdeb6d...6bb9`), pp. 34, 82, 83; arXiv 2607.26375v1 (`774a5755...5e30`); arXiv 2507.09089v2 (`e34c776c...d7ac`). Others: not needed for these corrections
- Numbers recomputed (script or method; where not possible, why): the added values of the card compared with brief and original; line ratios from Tables 5 and 6
- Applicable rival selection, predictions/results and diagnostic conclusions checked: not touched by the corrections
- Full-check scope (load-bearing uses, changed rows and verdicts) and sampled uses by location: all changed sentences; the trace rows against the search; no row or verdict changed
- Review round (1, 2, or maintainer decision after two): 2
- verification_id confirmed by this review, when it confirms a Verified state: none
- Model-diversity check for the cluster, when applicable: Model-diversity check unavailable
- Outcome: Corrections required
- Discrepancies found: M1, M2; N1 to N7
- Corrections completed: none (read-only review)
- Human decision required: yes, under the round limit
- Review date: 2026-12-31

## Outcome

**Corrections required.**
