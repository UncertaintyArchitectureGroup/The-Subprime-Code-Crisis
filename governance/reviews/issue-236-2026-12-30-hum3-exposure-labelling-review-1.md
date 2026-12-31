# Issue #236, HUM-3 and P-2025-16 labelled again under the rules on the exposure: independent review 1

**Outcome: Confirmed.** I found no material defect and three non-material points (N1 to N3). Base pull request #254 is not merged, and this change depends on it.

- **Reviewer:** `claude-sonnet-5-6`, `independent-reviewer` role, a subagent of the calling session. I have no separate session ID. I had no access to the author's notes. I am a Claude-family model.
- **Author:** the change and its records are by `claude-opus-5-6`. The rows were first written by `claude-fable-5-2`. Other sessions of my model were labeller A and strength rater A, and reviewed several briefs and the rule change. Other sessions of `claude-opus-5-6` were labeller B and rater B.
- **Date:** 2026-12-30, 13:27 UTC at the last clock reading before this hand-back.
- **Head:** `152eb287cabf00ad25c17c1c3c0ddb28d3900751`. **Base:** `41849f86ba8022d98480b9ca7a71a1ce65dd2e51` (head of #254).
- **Worktree:** `/tmp/rv255-1`, clean before and after the commands. Scratch is in `/tmp/rv255-1-scratch`. I edited, committed and posted nothing.

## Start-of-work declaration

Role: `independent-reviewer`. Read:

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`.
- The role file and the skills `independent-review` and `validator-pitfalls`.
- `governance/independent-review.md`, and the sections of `governance/hypothesis-evaluation.md` that the task names.
- The relevant parts of `governance/templates.md`.
- The HUM-3 pre-registration record in full. From the C2 record: its opening, REQ-1 and the post hoc changes.
- The labelling, rating and implementation records of this change. From the four labeller reports, the results, subgroup, hard-pair and blindness sections and samples of the task texts.
- `evidence/README.md` (its first 80 lines), `SOURCES.md` rows and briefs for the sources in scope.

I did not read `CONTRIBUTING.md`, as no PR is opened.

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Passed |
| `python3 -m tools.evidence_state_check` | Passed |
| `python3 tools/hypothesis_register.py check` | The register matches `research/hypotheses/` |
| `repository_intelligence.py ... verify` | Fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |
| `repository_gate.py ... --base 41849f8... --head HEAD` | Passed |
| Own script `/tmp/rv255-1-scratch/tools/rows.py` | 49 rows and P-2025-16 compared with both labellers, base against head |
| `tools/labelling_copies.py` on a `git archive` of the base | All 32 brief and record copies match `copies.txt` by hash; the hashes of `passages.toml` and the tool match the record |

The copy tool refuses the head briefs, because of the new 2026-12-30 sentence in the Yu brief. That is expected, as the copies were made from the base.

## 1. My own labels, written before opening the matrices and cards

Saved in `/tmp/rv255-1-scratch/step1.md`. Before this I had seen only the registry rows, the diff's file list and the required reading. The briefs' interpretation sections were visible.

| # | Source / matrix | Elements of the exposure | Do the compared conditions differ? | My label | Deciding rule sentence | Other label considered |
|---|---|---|---|---|---|---|
| 1 | P-2026-04 premise | 1, measured AI use upstream: met (firm adoption telemetry) | Yes (adopted or not yet) | Consistent (neighbour, ALT-3, ALT-5) | Consistent: a result "on the pre-registered outcome or on a neighbour named" | Supports, if added lines per active worker were content per receiver; original not opened |
| 2 | P-2026-32 premise | 1: met at repository level (first agent PR) | Yes | Weakens (Weak): turnaround and files changed fall within developers; description length not counted as size of a change | "an unfavourable one counts if any does" | Not informative (mixed-results), if description length is a size of a change |
| 3 | P-2026-34 premise | 1: met (first logged chat) | Yes | Weakens (Weak): commits and merged PRs fall; the PR-opening rise is not counted | "a favourable result counts only if all of them detect it and an unfavourable one counts if any does" | Not informative (mixed-results) |
| 4 | P-2026-35 premise | 1: AI use present in both episodes (all reviewed PRs are agent PRs) | No; no measure of AI use per reviewer per episode | Not informative (no-exposure) | "Where the measure shows both alike, or is reported for neither, the difference gives no direction" | Consistent (neighbour), from longer latency and more agent reviews per month |
| 5 | P-2026-38 premise | 1: AI allowed or not, randomised; use not logged | Yes (permission with Copilot installed) | Consistent (neighbour): completeness as output per author | "use that the measure does not observe is a matter of strength" | Not informative (no-measure), low confidence |
| 6 | P-2026-12 mechanism | 1 volume per receiver: measured; 2 checking time available: not measured | Not reached | Not informative (no-exposure) | "A source measures the exposure when it measures every element" | none |
| 7 | P-2026-14 mechanism | neither (a time limit on the whole task is not checking time) | No | Not informative (no-exposure) | same | none |
| 8 | P-2026-31 mechanism | 1 partly; 2 not measured | No | Not informative (no-exposure) | same | none |
| 9 | P-2026-36 mechanism | 1 fixed by design; 2 not measured | No | Not informative (no-exposure) | same | none |
| 10 | P-2026-12 remedy (AI tools) | 1, AI tool for the receiving role: automated review share measured (19% to 84%) | Yes, over time | Weakens (Weak): substantive-review p90 cycle time 73 h against 63 h (low confidence) | "That something else changed at the same time is a matter of strength" | Not informative |
| 11 | P-2026-42 remedy | 1: AI patches shown or not, randomised | Yes | Weakens (Weak): reviewer time up | "a result in the direction against the prediction ... is Weakens or Contradicts" | Not informative (mixed-results) from experiment 2: rejected, a non-detection has no direction |
| 12 | P-2025-16 REQ-1 | 1 LLM drafts: met; 2 gaps left unresolved: met; 3 identified before downstream scoring: met | Yes | Not informative (mixed-results): more semantic rejection, fewer syntactic defects for two of three models | "mixed-results needs two results, each with its own comparison, that point in different directions" | Consistent (neighbour, ALT-1), if syntactic defects are not rated quality of a draft |

**Comparison.** Ten rows match the matrices. Two differ:

- **Row 1 (P-2026-04).** The matrix and both labellers have mixed-results, and they are right. The brief records four assistant subgroups with detected falls in merge time (-30.0%, -24.3%, -22.5%, -25.4%). The subgroup rule makes these results count, and my first label overlooked them.
- **Row 5 (P-2026-38).** The matrix and both labellers have no-exposure. This is defensible, because the element says "measured AI use" and the study did not log use. The labelling record, finding 3, already states the gap.

## 2. Originals

One `curl -sL` try each, under `/tmp/rv255-1-scratch/orig/`.

- **Opened:** P-2026-35, -12, -32, -34, -38, -42, -14, -31, -36 and P-2025-16.
- **Not opened:** P-2026-04 (`https://fion.ac/jellyfish.pdf`, refused by the proxy with 403). I did not look for another route.

| Source | PDF SHA-256 (prefix) | `claim_check` quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| P-2026-35 | `2c6176f628a7` | 36 / 0 | 192 / 24 |
| P-2026-12 | `3a72cd9584da` | 105 / 50 | 653 / 15 |
| P-2025-16 | `c82525d41d1a` | 12 / 2 | 75 / 0 |
| P-2026-32 | `342b776c023a` | 49 / 0 | 234 / 10 |
| P-2026-34 | `fc6aaa86c4db` | 65 / 0 | 221 / 14 |
| P-2026-38 | `2e228e9af3b2` | 50 / 0 | 254 / 7 |
| P-2026-42 | `bdab0a656142` | 35 / 0 | 153 / 2 |
| P-2026-14 | `774a57551053` | 30 / 2 | 139 / 0 |
| P-2026-31 | `868ce9cb2e7c` | 50 / 0 | 225 / 20 |
| P-2026-36 | `120a66874e51` | 41 / 0 | 125 / 23 |

I did not check each tool miss by hand. The change alters no finding in any brief. Many P-2026-12 quote misses appear to come from replication-package text, which I did not open.

Checked by hand:

- **P-2026-35.** The data are PRs submitted by AI coding agents, so the early and the late episodes are both reviews of agent PRs. The medians of 3.9 h and 13.5 h (§3.1) are correct.
- **P-2026-12.** Correct: human review 89% to 68%; automated review about 19% to 84%; load 2.0x; PR volume 3.1x; reviewers 1.5x (§IV-C); p90 cycle time about 73 h against 63 h. Neither the paper text nor the supplement I read records checking or review time available to a reviewer. It reports only developers' active days and off-hours.
- **P-2025-16.** Table I (7/19, 7/13, 2/20, 1/14) and Table II match. No test is reported. The 10 to 15% drafting saving is an analyst's estimate.

## 3. All rows

- The matrices hold 13 + 23 + 10 + 3 = 49 rows.
- From base to head only P-2026-35 (premise) and P-2026-12 (mechanism) changed, as the record says, with the right old and new labels.
- The labellers differ only on the premise reason for P-2026-41 (no-measure against no-exposure). The matrix has no-measure, the first in code order. I accept it: lab session time is not elapsed queue time.
- Premise: 3 Consistent, 2 Weakens, 8 Not informative. Mechanism: 23 no-exposure. AI tools: 1 Consistent, 7 Weakens, 2 Not informative. Prose: 2 Weakens, 1 Not informative.
- All 11 Weakens rows are Weak. REQ-1 has 11 Not informative rows.
- The coherence lines and assessments follow from the rows, and every verdict `Open` follows from the derived-verdict rules.

## 4. Strength

- The only rows whose direction changed are P-2026-35 (premise) and P-2026-12 (mechanism).
- The rating record has both raters at Weak for each, and the matrices carry Weak.
- I judge both Weak correct. P-2026-35 is descriptive, with several major concerns including latency precision, and its fit is indirect. P-2026-12 is descriptive, with at least two major concerns.
- The task texts name each result by measure, comparison and location, with no direction or value.

## 5. Labelling record

- **Agreement table.** The direction and reason counts are correct (50/50 and 49/50). The favouring-row columns recompute from the reports' section 4: 7 premise, 9 mechanism, 2 tools, 18 in all.
- **Other statements.** The changed-rows table and the accounts of P-2026-04 and P-2026-41 are correct.
- **Task texts.** They give no expected labels, and the mechanism text's additions match what the record says.
- **Passage removal.** I sampled the Yu, Martin-Lopez, Khojah, Kaufman and He briefs and ran a lost-number script. No label remained unnamed in the sample. One source fact was lost and is not named (N1).

## 6. HUM-3 card

- Counts and the P-2026-35 and P-2026-12 sentences are correct.
- The list of no-exposure results against the prediction is complete against both labellers' section 4. I found no row that should not be there.
- The subgroup disclosures are present, and I found no row missing.
- The mixed-results row names both kinds of result.
- The missing element is stated: checking time available to the receiver.

The P-2026-04 numbers match its brief only. "None of the 23 sources records the second element" rests on the briefs for the originals I did not open.

## 7. REQ-1 and register

- The new REQ-1 sentences and the register and `next_action` edits are consistent with the briefs and reports.
- The gap maps name the missing element for P-2025-15, P-2023-04, P-2026-22, P-2024-04 and P-2026-19.
- For P-2026-17 and P-2026-21 the node says the exposure is absent. See N2 and matter 1.
- I found no stale current statement of old labels or counts in cards, report or protocols. Dated history remains, as intended.

## 8. Briefs

Only location sentences and dated notes changed. No finding, quotation, locator, mark, state or date of a brief's verification changed. Both new sentences are true, and no source state reset is needed.

## 9 and 10. Records and flow

- I found no false statement in the implementation record, work record, CHANGELOG or `memory.md`. The CHANGELOG is readable for someone who does not know the codes. See N3 for one broad phrase.
- The rules' implementation record shows the approval this change cites: draft 5, naming the 49 rows and P-2025-16, with no new labelling for the occurrence matrix or the other ten REQ-1 rows.
- I could not verify issue #236, the proposal or PR #254 on GitHub.
- The work record's "Review unavailable" is expected until this review is recorded.

## Material findings

None.

## Non-material findings

**N1. A source fact lost in the copies is not named.**
- **Location:** `/tmp/rv255-1/governance/reviews/issue-236-2026-12-30-hum3-exposure-labelling.md`, *Limits*, after item 7 (line 76).
- **Evidence:** the P-2026-40 run time stands only in the removed table row of `evidence/primary/2024-grandel-comcat-documentation-comprehension.md` (line 532). It is absent from the copies. The 2026-12-28 record named this kind of loss.
- **Fix:** add this item: "8. **What the removal cost.** One fact of a source stood only in a removed passage and was not before the labellers: in P-2026-40 that the authors' pipeline runs in less than a minute for each 100 lines of code (§6.2). It is not a result on the outcome or a named neighbour."

**N2. The node does not say why P-2026-17 and P-2026-21 have nothing missing to name.**
- **Location:** `/tmp/rv255-1/research/hypotheses/nodes/REQ.md`, lines 196 to 197.
- **Present text:** "For P-2026-17 and P-2026-21 both labellers of 2026-12-29 found the exposure absent."
- **Fix:** "For P-2026-17 and P-2026-21 both labellers of 2026-12-29 found the exposure absent: in P-2026-17 nothing is drafted, and the smells that students look for were seeded by the authors in the given documents; in P-2026-21 drafting with AI is not measured." Then run `python3 tools/hypothesis_register.py build`.

**N3. "Each source without the exposure" is broader than what the node covers.**
- **Location:** `/tmp/rv255-1/CHANGELOG.md`, line 8, and `REQ.md`, line 192.
- **Evidence:** the node covers the `no-exposure` rows. It says nothing on the three `no-measure` rows (P-2026-20, P-2025-18, P-2025-17).
- **Fix in the CHANGELOG:** replace "what each source of REQ-1 without the exposure lacks" with "what each source of REQ-1 whose row is set aside for lack of the exposure lacks".
- **Fix in the node:** replace "*What the other rows lack.*" with "*What the other `no-exposure` rows lack.*", then rebuild.

## Matters for the maintainer

1. **Seeded smells in P-2026-17.** The node counts ambiguities that the P-2026-19 authors built into their tasks as element 2 of REQ-1. It does not count the smells seeded in P-2026-17. I read a seeded wording smell as not being an unresolved assumption about intent, but the approved list does not settle it. If it did count, the card and gap map would have to name element 1 as missing for P-2026-17. No label would change.
2. **Permission and "measured AI use" (P-2026-38).** This is already finding 3 of the labelling record.
3. **Copies for strength rating.** Rater B noted that the rules describe script-made copies for direction labelling, not for strength rating.
4. **Dependency on #254.** The rules' implementation record leaves the reading of the maintainer's approval message to be confirmed at that merge. This change should not merge before it.

## Limits

- Claude-family review, with the same model as labeller A and rater A and as earlier reviews of briefs and rules. This is not a model-diversity check.
- P-2026-04's original was not opened.
- Originals of sources outside the list in item 2 were not opened.
- Subgroup counts and most card statements about other sources were checked against briefs.
- GitHub items were not checked.
- Passage removal was sampled, not read in full.

## Independent review record

- **Primary agent:** `claude-opus-5-6` (session of #236, `hypothesis-steward`).
- **Independent reviewer and model:** `independent-reviewer`, `claude-sonnet-5-6`; subagent session.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** re-labelling of existing matrices after a rule change (#236).
- **Materials independently checked:** as listed in items 1 to 11.
- **Originals opened / unopened:** see item 2.
- **Numbers recomputed:** row and coherence counts and the agreement table by script and from the report lists; source numbers as in item 2.
- **Rival selection, predictions and diagnostic conclusions:** the Consistent rows' rivals and the verdicts were checked; no change.
- **Full-check scope:** both changed rows, all 49 + 1 labels and all verdicts. **Sampled:** five briefs for passage removal.
- **Review round:** 1.
- **`verification_id` confirmed:** not applicable.
- **Model-diversity check:** unavailable.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N3.
- **Maintainer decisions still required:** matters 1 and 4.
- **Post-merge master-plan checkpoint:** Pending.
- **Proposed next issue and approval state:** step 6 of #236 (COD-1 proposed first); not approved by anything seen here.

**Outcome: Confirmed**
