# Issue #236, HUM-3 labelled again: independent review 3, the corrections after review 2

**Outcome: Confirmed.** No material finding; three non-material points.

## Identity
- **Reviewer:** independent-reviewer role, `claude-sonnet-5-6`, a Claude-family model, in a separate session.
- **Author of the change and the corrections:** `claude-opus-5-6`.
- **Finished:** 2026-12-29, about 08:46 UTC (last `date -u`: 08:45:37).
- **Reviewed head:** `7a2a5296c3412509281498f296975810f879133a`, also the head of PR #252. Review 2 read `1ce2a2397ab482c151789e54f21f69f2645b4b59`.
- **Base (`main`):** `6a3cace300be30f365f4cc51dcc3a5706f107001`, also the live `main` ref.
- **Maintainer's request:** I cannot see the request of 2026-12-29 08:40 UTC. What I know of it comes from my task and the records.

## Start-of-work declaration
- **Active issue and scope:** #236 step 4, PR #252. Live plan #143. Read-only repeat review of `git diff 1ce2a23..7a2a529`.
- **Flow:** re-labelling of an existing card, corrections after review 2.
- **Source IDs touched by the corrections:** P-2026-17 (card), P-2026-07 (implementation record); P-2026-12, -13 and -14 are named in records.
- **Required:** no evidence review or integration audit of my own. Content synchronization was checked through the work record and the gate. No substantive-change discussion is triggered.
- **Read in full:**
  - `AGENTS.md`, the role file, the `independent-review` skill and playbook.
  - `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the P-2026-17 brief.
  - In `hypothesis-evaluation.md`, *Consistent and Not informative* and *Coherence line*.
  - The review 2 report, review 1 part B, the labelling record, the implementation record.
  - The card section *Labelled again under the current rules*.
- **Read in part:** `evidence/SOURCES.md` (rows of P-2026-04, -07, -12, -13 and -17, truncated), one passage search in the P-2026-07 brief, `governance/templates.md` (review record).
- **Provided by the harness:** `CLAUDE.md` and the `validator-pitfalls` skill text.

## Commands and results
All run at the same time with `PYTHONDONTWRITEBYTECODE=1`; all exit 0. The worktree stayed clean.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | the appendix matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 6a3cace --head HEAD` | Repository Gate passed |

`claim_check.py`: not checked, because no finding or quotation of a brief changes.

## Originals opened
One `curl -sL` each into its own new directory under `/tmp/rv252-3-scratch`, read with `pdftotext`. No downloaded code was run.

| Source | Version | SHA-256 of the PDF |
| --- | --- | --- |
| P-2026-17 | arXiv 2608.21298v1 | `ec69c332939790eedd79ea53692248700d7171436644cbf3fdef5fd4af6d1572` |
| P-2026-07 | arXiv 2601.18844v1 | `5ee37a85fb8cacbae2a553767e6bbe535bcfcf7ef3624775415a0efac295cf02` |

## What I checked

**1. Labels: confirmed unchanged.** I compared the two heads by inline Python (`git show` of both).
- All 225 files under `research/hypotheses/` and `evidence/` are listed at both heads. Only `HUM-3/card.md` differs.
- All HUM-3 matrices and `state.toml` are identical, 62 rows.
- The 677 table, coherence, assessment and verdict lines of the built register are identical.
- A word-level diff of the card and of the register shows only the M1 and N1 words.

**2. Findings of review 2: all corrected.**
- **M1:** corrected in the card (line 988; register line 4383). "Defects" stands only in the history cell of the implementation record (line 60), which says it was wrong.
  - The new wording, "a lower F1 score in finding requirement smells, with overlapping intervals", agrees with the original. Its outcome is macro-averaged F1 for smell detection. §4.2 reports "about 8% higher" F1 without ChatGPT, and the intervals still overlap. It says "Although not all smells correspond to actual defects".
  - The reason for dropping "seeded" holds. The original says the documents "were extended versions of two documents previously used in [58]" and that one author "injected additional smells". It does not say every smell was injected, and a text search found no "seeded".
  - The difference from the reviewer's words is recorded.
- **N1:** applied word for word in the card and built register. The new sentence is true: P-2026-14 and the P-2026-37 code are not resolved.
- **N2:** applied word for word. The eleven rows are the eight changed rows and three that differ.
- **N3:** applied. Table 2 of the original gives Chain-of-Thought recall of 0.94 (FPR_R 0.25) and 0.90 (FPR_R 0.24).
- **N4:** applied word for word. The prose coherence line has against 2, null 1, not informative 0.
- **N5:** applied in both places, labelling record and handoff. The blocking reasons are as the card gives them.
- **N6:** applied word for word.
- I searched for each old phrase in the changelog, handoff, work record, card folder, register, the step 4 records and `evidence/`. No other current place of this change carries one.

**3. New and changed sentences.** The memory entry, the review 2 table and the round-limit paragraph agree with the review 2 report and the commit history, as far as they can be checked. The wording rules for `Consistent` rows and counts are kept. The only defects are N1 and N3 below.

**4. PR title and body.** I found no false statement at this head. See N3 for one sentence on originals.

**5. Commands:** above.

## Material findings
None.

## Non-material points

**N1.** `governance/reviews/issue-236-2026-12-28-hum3-labelling-implementation.md`, line 74. The cell suggests an adaptation, but the handoff carries review 2's words exactly ("P-2026-12 becomes consistent with the mechanism, blocked by ALT-1, ALT-5 and REV-1").
- Present: `| N1 to N6 | Applied | In N5 for the handoff the words fit the sentence in brackets |`
- Replacement: `| N1 to N6 | Applied | None |`

**N2.** `governance/work-records/2026-12-28-issue-236-hum3-labelling.toml`, `human_decision`. It does not record the round-limit decision. The decision is in the implementation record, which satisfies the playbook. Earlier work records also carry it in this field.
- Present (end of the value): `No new approval is used. The labelling record puts five questions on the method to the maintainer; none is decided here."`
- Replacement: `No new approval is used. The labelling record puts five questions on the method to the maintainer; none is decided here. After review 2 the maintainer decided under the round limit on 2026-12-29 (08:40 UTC, 'Виправити й звірити', 'correct and check') to have its points corrected and only the corrections read once more; recorded in governance/reviews/issue-236-2026-12-28-hum3-labelling-implementation.md."`
- Then rebuild Repository Intelligence.

**N3.** "No original was read" was written about the labelling. The reason now given for M1 cites the P-2026-17 original, including wording ("extended two earlier documents") that neither the brief nor review 2 has.
- Work record, `primary_flow`. Present: `no original read, no rule, checklist mark or source state changed`. Replacement: `no original read for the labelling, no rule, checklist mark or source state changed`.
- PR body, start-of-work declaration. Present: `Evidence review required: No — no original was read and no finding of a brief changes.` Replacement: `Evidence review required: No — no original was read for the labelling and no finding of a brief changes.`
- The card's "no original was read" sits inside the labelling section and can stay.

## Matters for the maintainer
These are not defects of the corrections.
1. **The trusted Repository Gate does not run in CI.**
   - Its run on this head ended `startup_failure` (run 52483917598).
   - The last 100 runs of that workflow are all `startup_failure`. The last successful runs listed are from 2026-12-01.
   - Merged PRs such as #249 to #251 came after that date.
   - `Repository contract` and `Main health` passed on this head, and the local gate passes.
   - The PR body says truthfully that the gate was run locally.
   - `AGENTS.md` expects branch rules to require this check. It needs its own issue or fix before it is relied on.
2. **Review 2's exact words.** Review 2 proposed "seeded requirement smells". The card has "requirement smells", and the record says why. The record does not say whether your request showed review 2's version. I find the shorter wording correct against the original.
3. **Earlier "seeded" passages.** The card (lines 178, 325, 647) and the P-2026-17 brief keep "seeded". These predate the corrections and change no label. Align them, if wished, at the next change of that brief.
4. **The P-2026-07 omission** still waits for "the next change of that brief". Review 2 noted that no issue owns it.

## Limits
- I am a Claude-family model. Other sessions of `claude-sonnet-5-6` did reviews 1 and 2, were labeller A and strength rater A, and reviewed several briefs. Some corrected words are theirs, including the N1 to N6 replacements. The author's model was labeller B and rater B. This is no model-diversity check.
- I could not see the request, the answer, its time, or the other option offered. My task describes the choice as having "another model" read only the corrections, and describes the two wordings shown. I did not check this beyond the records.
- I did not check whether `review-preparer` prepared that request.
- Only the corrections and what they touched were reviewed. The labels, strengths and other findings of briefs were not re-examined.
- I read nothing under `/tmp/s177h` except the task file, and nothing under `/home/user` beyond what the harness injected. `/home/user/the-subprime-code-crisis` appears only as injected context paths. I opened no file there.
- `agent-context.json` was checked only with `verify`.
- The filed review 2 report was read but not compared with what that session returned.

## Independent review record
- **Primary agent or reviewer:** `claude-opus-5-6` (calling session, `hypothesis-steward`).
- **Independent reviewer:** independent-reviewer role, review 3.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, a separate subagent session.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** re-labelling of HUM-3 and division of its remedy part; corrections after review 2.
- **Materials independently checked:** items 1 to 5 above.
- **Originals opened by the reviewer:** as in the table above.
- **Numbers recomputed:** file, matrix, table and coherence comparison by inline script; P-2026-07 Table 2 values and the P-2026-17 §4.2 statement read from the originals.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** only as the changed sentences state them (blocking reasons of the `Consistent` rows).
- **Full-check scope and sampled uses:** every changed passage in the corrections diff, except the filed review 2 report and the generated `agent-context.json`. No one-in-five sample, as this is a delta review.
- **Review round:** maintainer decision after two.
- **verification_id confirmed by this review:** not applicable.
- **Model-diversity check:** Model-diversity check unavailable.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N3, all non-material.
- **Corrections completed:** none (read-only).
- **Human decision required:** none for this outcome; see the matters for the maintainer.
- **Review date:** 2026-12-29.

Scratch files are in `/tmp/rv252-3-scratch`.

**Outcome: Confirmed**
