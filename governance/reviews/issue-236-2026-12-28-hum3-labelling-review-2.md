# Issue #236, HUM-3 labelled again: independent review 2, the corrections after review 1

**Outcome: Corrections required** (1 material finding, 6 non-material points).

This is the second `Corrections required` on the same change. Under the round limit (`governance/independent-review.md`, *Correction loop*), the author does not start a third round alone. The finding, the author's position and this position go to the maintainer, who decides.

## Identity
- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a Claude-family model.
- **Author of the change and the corrections:** `claude-opus-5-6`.
- **Date and finish time:** 2026-12-28, about 22:52 UTC (last `date -u`: 22:51:01).
- **Head:** `1ce2a2397ab482c151789e54f21f69f2645b4b59`, the same as `refs/pull/252/head`.
- **Base (`main`):** `6a3cace300be30f365f4cc51dcc3a5706f107001`.
- **Head read by review 1:** `8dde86b18a5bbf7a7181cd21e22db14c92c552f3`.

## Start-of-work declaration
- **Role and scope:** read-only repeat review of `git diff 8dde86b..1ce2a23` for PR #252 (#236 step 4). Source IDs in scope: P-2026-04, -07, -12, -13 and -17. Nothing was edited, committed, pushed or commented, and the worktree stayed clean.
- **Read in full:**
  - `AGENTS.md`, the role file, `governance/independent-review.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
  - Both review 1 reports, the labelling record and the implementation record.
  - In `hypothesis-evaluation.md`, *Consistent and Not informative* and *Coherence line*.
  - The card section *Labelled again under the current rules*.
  - The PR title and body.
- **Provided by the harness:** `CLAUDE.md` and the texts of the `independent-review` and `validator-pitfalls` skills.
- **Read in part:**
  - The mechanism labellers' report.
  - The briefs of P-2026-04, -07, -12, -13 and -17.
  - Their rows in `SOURCES.md`.
  - `status-model.md`.
  - The review 4 report of the briefs.

## Commands and results
`PYTHONDONTWRITEBYTECODE=1`, all exit 0.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | the appendix matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 6a3cace --head HEAD` | Repository Gate passed |

I did not run `claim_check.py` (not checked), because the corrections change no finding or quotation of a brief.

## Originals opened
One `curl -sL` each, read with `pdftotext`. No downloaded code was run.

| Source | Version | SHA-256 of the PDF |
| --- | --- | --- |
| P-2026-07 | arXiv 2601.18844v1 | `5ee37a85fb8cacbae2a553767e6bbe535bcfcf7ef3624775415a0efac295cf02` |
| P-2026-17 | arXiv 2608.21298v1 | `ec69c332939790eedd79ea53692248700d7171436644cbf3fdef5fd4af6d1572` |

## Items checked

**1. Labels: confirmed.** A script (`/tmp/rv252-2-scratch/labels.py`) compared the two heads.
- All 59 matrix and state files are identical.
- There are 62 HUM-3 rows at both heads.
- No coherence line, assessment line or source row in the built register differs.
- The only table line that differs is the intended "What would change it" cell of the prose part.

**2. Findings of review 1.**
- **B-M1 to B-M6, B-N1 to B-N7, A-N2, A-N3 and part A's matter 3:** applied in the places named.
  - #249 replaces #248.
  - The counts in the changelog match the coherence lines.
  - The P-2023-03, P-2026-36 and P-2026-40 attributions match the labellers' report.
  - The review 4 head, model and outcome in the two briefs match its report.
- **B-M7:** applied with a changed wording that is still wrong (M1).
- **A-N1, not applied:** the reason is sound.
  - P-2026-07 is `Verified`.
  - An incomplete finding in a brief is a correction that follows Flow D with its own review (`status-model.md`).
  - What the record says matches Table 2: standalone recall runs from 0.54 to 0.94, and chain of thought gives 0.94 (FPR_R 0.25) and 0.90 (FPR_R 0.24).
  - The source's "below 90%" sentence is about LLM4PFA, so the A-N3 wording "hybrid techniques" is right.
  - See N3 and the matters for the maintainer.
- **The table of differences:** it matches the reviewers' replacement texts, apart from N6 and the reason given for B-M7.

**3. New and changed sentences.**
- The *Resolutions* table agrees with part A row by row.
- The counts in the third-reading paragraph are correct: eleven rows, five agreeing on direction, four given up, one accepted, one undecided.
- The questions for the maintainer, finding 7, limit 4, the rating sentence, the P-2026-04 brief, the register sentences, the memory entry and the work record are true, apart from the points below.
- The counting rule for `Consistent` rows is kept (N4 and N5 are small points).

**4. Whole changelog entry and PR title and body.** I found no false statement. The PR body will need this outcome.

## Material findings

### M1. P-2026-17 is still misstated: the study measures requirement smells, not defects
- **Locations:**
  - `research/hypotheses/HUM-3/card.md` lines 987-989 (built: `report/appendices/mechanism-hypotheses.md` line 4383).
  - `governance/reviews/issue-236-2026-12-28-hum3-labelling-implementation.md` line 60.
- **Present text (card):** "(P-2026-42), a lower F1 score in finding defects in requirements, with overlapping intervals (P-2026-17)".
- **Present text (record):** "\"in finding defects in requirements\" for \"in finding seeded requirement defects\", because the brief speaks of smells against a ground truth".
- **Evidence:**
  - The original measures "smell detection accuracy".
  - It says "Although not all smells correspond to actual defects", and again "Requirements smells do not necessarily correspond to defects themselves".
  - Its ground truth includes innocuous smells.
  - The brief says "seeded smell types" and "detected seeded smells less accurately", and the original says the author "injected additional smells".
  - Card lines 178, 325 and 647 already say "seeded ... smells".
  - The record's reason argues for "smells", but the replacement kept "defects" and dropped "seeded".
  - The "defects" wording came from review 1's proposed replacement, written by a session of my model.
- **Exact replacement:**
  - Card: "(P-2026-42), a lower F1 score in finding seeded requirement smells, with overlapping intervals (P-2026-17)". Then run `python3 tools/hypothesis_register.py build` and rebuild Repository Intelligence.
  - Record, last cell of the B-M7 row: "\"in finding seeded requirement smells\" for \"in finding seeded requirement defects\", because the study measures smells, and its authors say that not all smells are defects".
- **Effect:** no label, strength, count or verdict changes.

## Non-material points

- **N1.** `card.md` line 893 (appendix line 4288). Two of the differing rows were not resolved.
  - Present: "each such row, the label each labeller gave and how it was resolved."
  - Fix: "each such row, the label each labeller gave and, where it was resolved, how."
- **N2.** Labelling record line 80. One reading by one model does not support a claim about careful readers in general, and the rows were not shown to be the hardest.
  - Present: "These are the hardest rows and not a sample; still, a careful reader who works alone does not arrive at these labels at once."
  - Fix: "These rows were chosen because their labels changed or the labellers differed on them; they are not a sample, and one first reading says nothing about the other rows."
- **N3.** Implementation record line 42. One of the two values is exactly 0.90.
  - Present: "two of them pass the 90% the firm asks for"
  - Fix: "two of them reach the 90% the firm asks for (0.94 and 0.90)".
- **N4.** `CHANGELOG.md` line 6. The citing rule asks for the not-informative count, and the zero is not stated.
  - Present: "2 are against it and 1 found no clear difference."
  - Fix: "2 are against it, 1 found no clear difference and none is not informative in another way."
- **N5.** Two new or rewritten sentences name `Consistent` without the blocking reasons.
  - Labelling record line 131. Present: "the row can become `Consistent` after a strength rating". Fix: "the row can become consistent with the mechanism, blocked by `neighbour` and HUM-1, after a strength rating".
  - `governance/memory.md`, the first *Evidence* entry. Present: "P-2026-12 mechanism moves to `Consistent`". Fix: "P-2026-12 becomes consistent with the mechanism, blocked by ALT-1, ALT-5 and REV-1".
- **N6.** Implementation record line 65, the A-N2 row. The table does not mention the edits that followed from the resolutions.
  - Present: "Added, as a table with the reasons"
  - Fix: "Added, as a table with the reasons; the card, the brief of P-2026-04, the rating record, the changelog and the handoff now say the resolutions too".

## Matters for the maintainer
1. **Round limit.** Decide whether to have M1 corrected, accept it with a recorded limit, or stop. An acceptance is not `Confirmed`, and the recorded outcome stays `Corrections required`. This PR makes no `Verified` transition.
2. **The P-2026-07 omission (A-N1).** It waits for "the next change of that brief", and no issue owns that change. I suggest naming it in the #236 checkpoint.
3. The method questions already in the labelling record are questions on the approved rules, not defects of this change.

## Limits
- I am a Claude-family model. Other sessions of `claude-sonnet-5-6` did review 1 (both parts), were labeller A and strength rater A, and reviewed several briefs. Some of the corrected words are theirs.
- The author's model was labeller B and rater B. This is not a model-diversity check.
- This review covers only the corrections and what they touched.
- The originals of P-2026-04, -12 and -13 were not opened. The P-2026-04 sentences were checked against the brief.
- I could not check the maintainer's decision cards or approvals beyond what the records say.
- The briefs were read in part. The generated `agent-context.json` was checked only with `verify`.

## Independent review record
- **Primary agent or reviewer:** `claude-opus-5-6` (calling session, `hypothesis-steward`).
- **Independent reviewer:** independent-reviewer role, review 2.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a separate subagent session (harness session `session_01K7YjB1KYFN27bYPXvtxJa3`).
- **Access to the author's notes or session:** None. Under `/tmp/s177h` I read only the task file, and I read nothing under `/home/user` except what the harness injected.
- **Flow reviewed:** re-labelling of HUM-3 and division of its remedy part; corrections after review 1.
- **Materials independently checked:** items 1 to 5 above.
- **Originals opened by the reviewer:** as in the table above.
- **Numbers recomputed:** row, coherence and assessment line comparison by script; the changelog counts against the coherence lines; the P-2026-07 Table 2 recall values from the original.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** only as the changed sentences state them (blocking rivals of the `Consistent` rows).
- **Full-check scope and sampled uses:** every changed passage in the corrections diff; no one-in-five sample, as this is a delta review.
- **Review round:** 2.
- **verification_id confirmed by this review:** not applicable.
- **Model-diversity check:** Model-diversity check unavailable.
- **Outcome:** Corrections required.
- **Discrepancies found:** M1; N1 to N6.
- **Corrections completed:** none (read-only).
- **Human decision required:** yes, under the round limit.
- **Review date:** 2026-12-28.

Scratch files are in `/tmp/rv252-2-scratch`.
