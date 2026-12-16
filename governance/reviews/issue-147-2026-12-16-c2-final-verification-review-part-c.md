# Independent review, part C: final verification of P-2026-25 to P-2026-29 (issue #147, C2)

- Part: C of a partitioned review. Source IDs: P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-29.
- Head: `daede27` (detached `/tmp/rvfv`). Base: `9d5e4d1`. Date: 2026-12-16.
- Reviewer: `claude-sonnet-5-5` (Sonnet 5.5), independent-reviewer role, clean session, no author notes. The author of the change is `claude-fable-5-2`. The briefs were written by `claude-fable-5-2` and reviewed at intake by `claude-opus-5-5`. I wrote none of it.
- Mode: read-only. Scripts are in `/tmp/rvC/` (`ctx.py`, `cc_*.txt`). I opened only `/tmp/rvfv`, `/tmp/rvfvsrc`, `/tmp/rvC` and the text paths of my five Source IDs. No network.

## Outcome: Confirmed
This covers P-2026-25, P-2026-26, P-2026-27, P-2026-28 and P-2026-29 on this exact head. The mandatory reading is complete. I found no material finding. There are three non-material observations (N1 to N3).

## Reading (each read in full, every line)
Line counts via `wc -l`.
- `AGENTS.md` (511), `DOCTRINE.md` (210), `GLOSSARY.md` (379)
- `.claude/agents/independent-reviewer.md` (23), `.claude/skills/independent-review/SKILL.md` (27), `.claude/skills/validator-pitfalls/SKILL.md` (39)
- `governance/independent-review.md` (96), `governance/status-model.md` (78), `governance/integration-audit.md` (206), `governance/evidence-review.md` (149)
- `evidence/README.md` (150), `evidence/SOURCES.md` (164)
- Implementation record `governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md` (196)
- Briefs under `evidence/primary/`:
  - `2026-rahman-survival-measurement-choices.md` (444)
  - `2026-xia-post-merge-fate-of-agentic-code.md` (379)
  - `2026-sawada-maintenance-of-agent-generated-files.md` (297)
  - `2026-larsen-architectural-smells-agentic-adoption.md` (348)
  - `2026-eun-boundary-contracts-pilot.md` (304)

## Per-source table
| | P-2026-25 | P-2026-26 | P-2026-27 | P-2026-28 | P-2026-29 |
| --- | --- | --- | --- | --- | --- |
| claim_check quotes found / not found | 51 / 1 | 31 / 1 | 14 / 3 | 29 / 1 | 21 / 0 |
| claim_check numbers found / not found | 230 / 0 | 121 / 1 | 32 / 0 | 77 / 0 | 35 / 0 |
| Text SHA-256 (prefix) | 245eb55b | 1c9880dc | 81fce174 | d85e0550 | 1901472d |
| Misses, located in the original | Line-break hyphen: "humansupervised" (brief l.208) | "crossproject" (l.338). 21.3% = 46,320 / 217,437 = 21.30% (recomputed) | "humangenerated" ×2, "AIgenerated" (l.86, 115, 151). All three located | "shortterm" (l.307) | none |

The counts match the implementation record. Every miss is a line-break hyphen lost in extraction, or a computed value. I found no brief text that needs a change.

**Hand-checked items (locators in the original; derived numbers recomputed):**
- **P-2026-25:**
  - §5.2: repository-clustered 95% CIs [0.612, 1.289] and [0.425, 1.889].
  - §4.5/Table 5: 98.7% (99 of 100) and 35.9% (69 of 150).
  - §5.2 step 2: 0.376 and 0.389 with vendored files.
  - Table 11: Copilot 0.653 [0.459, 0.954]; Codex, Cursor, Claude Code and Devin rows.
  - §7.2/Table 10: 15, 9 and 3 of 22; detectable only below 0.32 or above 3.13.
  - §6.2: 0.717 [0.477, 0.921]. §8.2: kappa 0.38 [0.33, 0.42], LLMs 0.69 to 0.71.
  - §9.2: 88.6% / 85.7% human share; Devin median 2.8 days against Copilot 42.0.
  - §5.2 step 5 and §10.1: 1.704 [1.00, 2.90], 1.717 [1.010, 2.916], p = 0.052 and 0.046.
  - Source-strength items: 142 of 215 repositories in the earlier mining; Devin repositories have more contributors (median 9 against 4); "positively selected subset".
  - Hypothesis-card row DES-1 ("Cannot distinguish (indirect; weak)"): Devin hunk 1.56 [1.07, 2.28] and the 1.70 to 1.72 window figures match.
  - Registry row: 15 of 22 and 3 of 22, "no more than permuted labels", 87.7%, and kappa all agree with the original.
- **P-2026-26:**
  - §IV-B: HR 1.11 [0.85, 1.45], p = 0.45; 75.8% against 65.6%.
  - Tables IV and V: 1.49, 1.51, 1.46 and 1.45. Table IV holds exactly 18 estimates (counted).
  - Semgrep 1.14 and 1.51.
  - §V-B: OR 1.08 and 1.09.
  - Table VI: 1.75 [1.01, 3.04]; I² 100%, R² 6.0%; 1.75^0.1 = 1.058.
  - Funnel 2,860 − 29 − 2,631 − 1 − 17 = 182.
  - Table I means: 169.8, 1,860.7 and 2,273.5; 169.8 / 2,030.5 = 8.4%.
  - kappa 0.94 on 100 commits.
  - Figure 2 "TODO" note.
  - DES-1 row: 1.51 [1.06, 2.16], 1.45 [1.02, 2.07] and 1.08 [1.05, 1.12] match. The 0.68 / 1.37 re-run reported in P-2026-25 §10.2 matches that paper (p = 0.22, 0.14).
- **P-2026-27:**
  - §3: 2,807 repositories; Codex excluded because it is not a commit owner; 508 + 508 files; 1,543 and 1,695 commits; collection to 31 January 2026.
  - Table 1: both columns sum to 1,691 and 1,532. Fix plus refactor is 400 of 1,543 and 540 of 1,695.
  - Table 2: 83.21%, 16.79% and 92.98%. 1,543 / 508 = 3.04 and 1,695 / 508 = 3.34, about 9% lower.
  - 77.95% classifier precision. "early adopters" and "may avoid AI for critical files". JSPS and JST funding.
  - DES-1 row: fix share 11.73% against 16.76%, no test.
- **P-2026-28:**
  - §4.2: β −0.070 [−0.117, −0.023], 6.7%.
  - Table 2: 0.0108 [−0.0845, 0.1061] gives −8.1% to +11.2%; 0.1201 [0.0415, 0.1986] gives +4.2% to +22.0% (exp transform recomputed).
  - §4.5: UD +5.8%, Holm 0.128; package count +9.7%.
  - §6: 16 of 90 and 13 of 90 lost; 24 lost in the Arcan analysis (16 and 8); Lee bounds −9.9% to −2.3%, "cannot be distinguished from null".
  - 19.3% stale month-pairs; 8 of 90 contaminated controls, −7.4% = −6.7 / (1 − 0.089).
  - Treatment identification (§3.2) and "neither signal arises from inline autocomplete".
  - "Pre-registered" robustness checks. Arcan trial edition. Zenodo package.
  - DES-1 row figures match.
- **P-2026-29:**
  - §4.2: more than 2,900 Java and XML artifacts; 34 expected maintenance units; 40 tasks.
  - §5.1: 0.440 to 0.682 and 0.438 to 0.726; omitted edits 62 to 34, extra edits 56 to 22; 9 to 18 of 40; test evidence 11 to 26 of 40.
  - Table 2: 21 tasks; "Acceptable" 7 and 13 of 21 against strict 7 and 11 of 21.
  - Derived: Fisher p = 0.0576 and 0.350 (recomputed); 9 − 7 = 2 and 18 − 11 = 7 outside the shared-file subset.
  - §4.4 measure list; §6.4 "primarily communicated through the agent's task context"; §7 "does not include independent double coding"; all six authors at KPMG Korea.
  - DES-2 row: 9 to 18 of 40 and 22 of 40 failing match.

**State, index and references:**
- Each brief's front matter says `Reviewed brief` / `Verified` / `2026-12-16` / `verification_id = issue-147-2026-12-16-c2-final-verification-review` / `Confirmed`.
- `current_use = ["REFERENCES.md"]` in all five.
- The registry diff changes only cells 4 and 5 of each row. The remaining cells and the cell count are unchanged.
- The `evidence/primary/README.md` entries (lines 63 to 67) and the `REFERENCES.md` entries (lines 268 to 292) are unchanged by the diff. Both agree with the briefs and the rows.
- Brief diffs: only the front matter, the new first section, the integration-status bullet, the repeated-search bullet and the final-verification bullet change.

**Version check:** the saved arXiv abstract pages agree with the version each brief records and with the "Version check" bullet.
- 2611.21784: v1 (16 Nov) and v2 (19 Nov 2026), no v3.
- 2607.09902: v1 only (10 Jul 2026).
- 2605.06464: v1 (7 May) and v2 (9 May 2026). Its comment names EASE 2026.
- 2606.13298: v1 only (11 Jun 2026). Its comment names SEAA 2026.
- 2611.01265: v1 only (31 Oct 2026). Its comment names JAWS 2.

**Use search:** scripted over tracked files outside `governance/` and `CHANGELOG.md`, for the Source ID, first-author surname (whole word), title fragment and arXiv id.
- Hits are only `REFERENCES.md`, `evidence/SOURCES.md`, `evidence/primary/README.md` and the source's own brief. No hit in `report/`, `README.md`, `protocols/`, `research/` or `TERMINOLOGY_AND_ATTRIBUTION.md`. So `Current use = REFERENCES.md` is right.
- Other briefs that name these sources:
  - P-2026-24 (`2026-rahman-fate-of-agent-authored-code.md`, l.59, 225, 256, 298) quotes P-2026-25 figures: kappa 0.38; 93.3% and 26,963 lines (§4.5, §5.2); 88.6% of 1,000 = 56.3 + 20.5 + 11.8. I checked these in the P-2026-25 text and they are right.
  - P-2026-26 (l.59 to 63, 238 to 241, 264) says P-2026-25 re-runs its design and gives 0.68 and 1.37, neither significant. It also says P-2026-25 groups it with work "that uses AIDev attribution". Both are in the P-2026-25 text.
  - P-2026-27 (l.57 to 61) says P-2026-25 re-runs its design (Sawada [89] appears in P-2026-25).
  - P-2026-30 (`2026-ghimire-agent-context-files-architecture.md`, l.56 to 57) cites P-2026-28 as related work with no shared data and carries no P-2026-28 finding beyond the quoted phrase.
  - None of these carries an unverified finding.

**Sample of other uses (about 1 in 5, chosen by me):**
- The REFERENCES.md "records that" sentences for P-2026-25, P-2026-26 and P-2026-29.
- The registry "Can support" cells for P-2026-25 to P-2026-29, checked against the original.
- Index lines for P-2026-26 and P-2026-28.
- The three P-2026-24 figures quoted from P-2026-25.
- The implementation record's E7 table rows and version-table rows for these five.
- No defect was found in the sample.

## Doctrine, glossary and evidence/README.md check: pass
- Observed findings, source-author interpretation and repository interpretation are separated in each brief.
- Nulls are worded as nulls and not as no effect or equivalence (HR 1.11; +1.1%; Devin within repositories; fewer commits; no test).
- Activity is not called productivity. Commits, lines changed and survival are labelled proxies, not effort or cost.
- Conflicts are stated. P-2026-29: all authors at KPMG Korea evaluating their own method. The other papers have a stated absence of funding or conflict statements. P-2026-27: public grants stated.
- Dependence is stated: P-2026-24 and P-2026-25 are one family; P-2026-27 draws on the same AIDev dataset.
- Both brief sections `Repository integration audit` and `Independent review` are present and match the registry.
- The hypothesis-card direction rows use the register's "Cannot distinguish" / "Context" vocabulary. No verdict is changed.

## Commands (run once, from `/tmp/rvfv`, `PYTHONDONTWRITEBYTECODE=1`)
- `python3 tools/claim_check.py <brief> --source <text>` for each of the five. Results are in the table.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 9d5e4d1 --head HEAD`: exactly one issue, "Verified transition introduced for [26 IDs] requires work record independent_review = "Confirmed"". This is the expected pre-review placeholder (`independent_review = "Corrections required"` in the work record).
- Python scripts, run with `-I`, for the numbers: exp transforms, Fisher exact, sums, funnel, ratios and the use search.
- I did not run the unit-test suite or the Repository Intelligence `verify`; they are outside this part's checks.
- Originals used: the text copies named in `/tmp/rvfvsrc/texts/text-paths.txt` for my five IDs, and the saved abstract pages `/tmp/rvfvsrc/vercheck/{2611.21784,2607.09902,2605.06464,2606.13298,2611.01265}.html`.

## Findings (all non-material; no fix is required for `Confirmed`)
- **N1.** `evidence/primary/2026-rahman-survival-measurement-choices.md` l.58 to 60 says Xia and Miller (K43) and Sawada et al. (K44) are "accepted C2 candidates not yet registered". They are now P-2026-26 and P-2026-27. It sits in the dated 2026-12-15 section, kept as history, and the new first section supersedes only the "state sentences". Optional wording at the next edit: "now registered as P-2026-26 and P-2026-27". Do not edit it in this PR, since this head is the reviewed head.
- **N2.** Each brief says "Verified proposed … stands only if" review is `Confirmed`. After merge that wording is stale, but the same-PR rule forbids another content commit, and the same wording sits in earlier verified briefs such as `2025-he-cursor-velocity-quality.md` l.257. No action.
- **N3.** The strict reading of the conflict-of-interest rubric is flagged only in the P-2026-28 brief (l.281 to 286). P-2026-25, P-2026-26 and P-2026-29 rate "no funding or conflict statement" as "No concern" or as a stated major concern, and do not flag the question. This is already open item 2 for the maintainer in the implementation record. No action here.

## Metadata
- Every author and reviewer of this intake is a Claude-family model. No human or non-Claude model-diversity check exists in this part. The human decisions the implementation record lists remain open: the E3 cap for P-2024-07, the unstated-conflict rubric reading, routing of the coding-node results, and the model-diversity check.
- This record covers only P-2026-25 to P-2026-29 on `daede27`. It says nothing about the other 21 sources, the merge, the record-only commit, or the post-merge tree check.
- Reviewer session: this subagent run (Sonnet 5.5, `claude-sonnet-5-5`), started 2026-12-16.
