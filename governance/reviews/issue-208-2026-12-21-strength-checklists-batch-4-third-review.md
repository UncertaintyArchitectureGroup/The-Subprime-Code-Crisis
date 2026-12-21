# Issue #208 AC-5 (strength checklists, batch 4): third independent review (short check of the D-2022-01 re-marking)

- Reviewer model ID: claude-sonnet-5-5. I am not claude-opus-5-5 (checklists) or claude-fable-5-2 (records and the change under review), so I may continue. I run on the earlier reviewers' model in a separate session. I cannot see my session ID.
- Date: 2026-12-21.
- Reviewed head: fa3ae3a (branch issue-208-checklists-batch-4). Previous reviewed head: 9550371 (the second review confirmed it; head 408b002 added only records). Base: d6ff278.
- Worktree: /tmp/rvb4c, read-only. I ran every command in my own copy, /tmp/rvb4c3/copy. My scripts are in /tmp/rvb4c3_scripts.
- This report carries no user authority. I had no access to the author's notes or the project thread. Everything said about the bot comments, the decision card and the maintainer's choice ("Fix Copilot, accept the limit") is the author's unverified statement. I cannot see the card.
- I fetched nothing. github.blog is refused by the proxy and I did not try it. No original was opened by me.

## Outcome

**Confirmed.** It holds for head fa3ae3a exactly. See "Confirmation scope and limits".

I found no material discrepancy. I found four non-material points (N1 to N4), all in records, none in the brief. Two of them (N1, N2) are statements that this change made inaccurate or that the earlier records do not support.

## Start-of-work declaration

- Role: independent-reviewer, read-only, role-scoped reading (`AGENTS.md`, *Agent roles and harness*).
- Issue: #208, AC-5, batch 4, third review (short check). Scope approval and master plan #143 are the author's statements and not verified by me.
- Primary flow: adding or aligning a source strength checklist in a `Verified` brief under `governance/status-model.md` ("Source strength checklist"). It is not Flow D, provided no finding, quote, number, locator, interpretation or state changes.
- Files in scope: `git diff 408b002 fa3ae3a` (5 files). Source ID in scope: D-2022-01, plus P-2023-01 for its registry row.
- Evidence review and integration audit: not required. Independent review: this session.
- Content synchronization assessment: the author's. I checked it against the diff.
- Substantive-change discussion: not triggered by this diff. The source-kind question was put to the maintainer by the author.

## What I read in full, from disk

I read nothing mandatory in part.

- `AGENTS.md`, all 511 lines, first.
- `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md` (96) and `governance/status-model.md` (80, which holds the "**Source strength checklist.**" paragraph at line 74).
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric*, lines 454–599.
- `governance/templates.md`, the whole *Source strength checklist*, lines 88–112.
- The second review record (277 lines) and part A of the first review (212 lines).
- The implementation record (95 lines) and the work record (37 lines).
- The whole `git diff 408b002 fa3ae3a`, with each hunk printed in full, including the RI `agent-context.json` hunks.
- The whole brief `evidence/documentary/2022-github-copilot-productivity-communication.md` (92 lines).
- The `evidence/SOURCES.md` rows for D-2022-01 (line 104) and P-2023-01 (line 47).
- The `## Source strength` section of `evidence/primary/2025-mckinsey-ai-adoption-value.md`, whole, for form.
- Also: the newest #208 CHANGELOG entry, the newest line of `governance/memory.md`, and the batch 1–3 implementation records (grep only, for the "three merged batches" statement).

## Commands and results (copy at /tmp/rvb4c3/copy)

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base d6ff278 --head fa3ae3a` | "Repository Gate passed." (the placeholder `Review unavailable` does not trip it) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 tools/hypothesis_register.py check` | The register matches `research/hypotheses/` |
| `python3 -I /tmp/rvb4c3_scripts/chk.py` | 20 evidence files differ from `git show d6ff278:<path>` by exactly one pure insertion containing the single heading `## Source strength`. Bad: 0. |
| `git diff --stat 408b002 fa3ae3a` | 5 files: the D-2022-01 brief, `governance/memory.md`, the RI `agent-context.json`, the implementation record, the work record. |
| `git diff --name-status d6ff278 fa3ae3a` | Only the 20 briefs, `CHANGELOG.md`, `memory.md`, the RI file, the implementation record, the four part files and the second review, and the work record. No other evidence file, registry row, matrix, rule or tool changed. |
| quote script on the new section | All 12 quoted strings occur in the rest of the brief (whitespace collapsed). The section contains none of "95", "random" or "confidence". The words "interval", "participants" and "developers" occur only in "not stated" or "records no ..." sentences. |

`tools/claim_check.py` (E7): **not checked**. I have no original text. The new section adds no quote or number from an original.

## 1. Source kind and design (check 1)

My own re-derivation, from the brief and the rubric alone:

- The brief reports "a developer survey and a distinct controlled JavaScript HTTP-server task" (Method and reported observations). The rubric says "Source kind follows design, not publisher" and "A source that reports a research design (study item 1) is assessed with the study items".
- A survey is a design. A "controlled" task names a comparison. So `study` is the better reading, and the grey reading is the other defensible one. Part A finding 3 accepted either, and the maintainer chose `study`.
- The last rubric sentence ("A comparison reported without a stated design ... stays grey literature") cuts the other way for (b), because the brief records no assignment or analysis. The section discloses this in its design bullet. I do not call it an error.
- Result (a), the survey: descriptive, survey or case study. Correct.
- Result (b), the controlled task: "quasi-experimental comparison, as the nearest class the brief supports" is defensible but generous. "Quasi-experimental" suggests non-random assignment, and the brief records no assignment procedure. The section says so and names the alternative. This is not a finding: the class does not change the count (5) or the derived strength.
- Derivation: with COI and transparency `Major concern` in either class, rule 1 (no major concern) and rule 2 (at most one) both fail. The derivation is `Weak` by rule 3 whether (b) is quasi-experimental or randomised. It is also `Weak` under the old grey reading (grey without a stated method, rule 3). The class is therefore not load-bearing for any derived strength.

## 2. Each mark, re-derived (check 2)

| Item | (a) survey | (b) controlled task | My view |
| --- | --- | --- | --- |
| Selection | Major | Major | Agree. The brief is silent on who was invited, who responded and who dropped out, and the rubric's *Other items* rule gives `Major concern` with "not stated". |
| Confounding | Major | Major | Agree. The brief is silent on what else changed and how it was handled. |
| Measurement validity | Minor | Minor | Agree. The brief gives a basis: perception, one task, "Completion and task time are different endpoints", and "bounded task and perception claims". McKinsey's form uses `Minor` on a similar basis. |
| Precision | Major | Major | Agree. The brief records no number, interval, standard error or test, so the rule for "no measure of uncertainty" applies. |
| Conflict of interest | Major | Major | Agree. "GitHub/Microsoft supply the tool and produced the communication", and the product is Copilot, a tool of the kind reported. The product and judgment are recorded. The wording does not claim "no funding" or "no conflict". |
| Transparency | Major | Major | Agree. The brief is silent, with "not stated" and where I looked. |

- Count: five major concerns for each result. I re-derived five for each, and the last bullet says five for each. Part A's "about six" is not contradicted: it was approximate, and measurement validity is `Minor` here on a recorded basis.
- One judgment to flag, not a finding. For (a), confounding could be argued `Not applicable` on the McKinsey precedent (a share of respondents, no effect estimated), which would make (a) four. The brief does not say that no effect is estimated, and the survey reports "favorable developer experience" about the tool. So `Major concern` by the default for a blank item is the safer reading, and I accept it. The McKinsey brief states "no effect is estimated" in so many words, and this brief does not.
- `Not applicable` for the five grey-literature items of a study: correct. The rubric allows the value, and McKinsey's form does the same.
- The "for the record" date sentence is supported by *Identity and access* ("Published 7 September 2022; publisher displays an update on 21 May 2024. Live HTML inspected 24 October 2026, not an immutable archive").

## 3. Every sentence of the new section (check 3)

- All 12 quotes are exact (script above). All facts, dates and names agree with the brief.
- Soft points, none needing change:
  - "on the GitHub Blog" rests on the URL host github.blog in the brief's first line. The earlier confirmed text had it.
  - Mapping "faster task completion" to (b) and "favorable developer experience" to (a) is an inference from the endpoint sentence. The brief does not say which result carries which phrase.
  - "Self-reported perception" is inferred from "survey" and "perception claims".
  - "original not opened on 2026-12-21 (github.blog refused by the proxy)" is true of this environment as the author states it. It is not a fact from the original.
- The section uses no fact from the original and none of the bot's statements (95 developers, random assignment, a confidence interval).

## 4. Last bullet equals the marks (check 4)

- (a): selection, confounding, precision, conflict of interest, transparency are `Major concern` = 5. The bullet says five and names these five.
- (b): the same five = 5. The bullet says five and names the same five.
- Measurement validity is `Minor concern` for both and is correctly left out.
- The implementation record's table row ("5 for each result (study items)") equals the marks.

## 5. Scope (check 5)

- All 20 briefs differ from `d6ff278` by exactly one inserted `## Source strength` section (script; 0 bad).
- `git diff --stat 408b002 fa3ae3a` shows five files, with only the D-2022-01 brief changed under `evidence/`.
- No registry row, matrix, rule or state changed. The brief's front matter is unchanged: `Verified`, 2026-10-24, `Confirmed`. No Flow D trigger arises, because no finding, quote, number, locator or state moved. The one residual question is the one the earlier reviews already flagged: the brief is silent on the survey and task design, and the maintainer chose to mark that silence rather than correct the brief.

## 6. Derived matrix strength (check 6)

- No matrix row cites D-2022-01. I searched `research/hypotheses/` and `report/appendices/mechanism-hypotheses.md` for "D-2022-01", "Kalliamvakou", "github.blog" and "quantifying". The register is only named as a `Current use` path of D-2022-01 in `evidence/SOURCES.md`, and no row uses the source.
- Before the change: grey literature without a stated method, derived `Weak` by rule 3.
- After the change: a study with five major concerns for each result, derived `Weak` by rule 3.
- No derived strength changes, and the PR changes no matrix.

## 7. Records (check 7)

Accurate and consistent with the brief and each other:

- The D-2022-01 table row, the scope sentence ("Nineteen are treated ..."), open point 4 and the new section *Bot review and the maintainer's decision (2026-12-21)* match the brief's marks and counts.
- The new section attributes the bot's 95-developers and confidence-interval statement to the bot and says it is unverified and unused.
- The work record's `human_decision` and the comment lines agree with the implementation record and with each other (decision card put 2026-12-20, choice 2026-12-21). The `independent_review = "Review unavailable"` value is a non-confirming placeholder and is not a finding.
- The newest #208 CHANGELOG entry is unchanged and still accurate. It says only that nothing else in the briefs changes.

Non-material inaccuracies the change left or caused:

**N1. Non-material.** `governance/memory.md`, the newest line (2026-12-20, batch 4). It still says "20 documentary and secondary briefs, all as grey literature", but D-2022-01 is now a study. The new sentence added after it says so, but the earlier phrase now contradicts it. Exact replacement of "20 documentary and secondary briefs, all as grey literature.":

```
20 documentary and secondary briefs, 19 as grey literature and D-2022-01 as a study.
```

**N2. Non-material.** `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-4-implementation.md`, section *Bot review and the maintainer's decision*, item 2: "as in the three merged batches". Batch 1 did not accept the limit: its record says that where a brief was silent the drafting sessions opened the original and marked the fact with "read in the original on 2026-12-17". Batches 2 and 3 list originals not opened (batch 2 names four, batch 3 seven). Exact replacement of that clause:

```
as in batches 2 and 3 (batch 1's drafters opened the originals where a brief was silent)
```

**N3. Non-material.** The same record points to "(last section)" three times: the scope paragraph, the D-2022-01 table row ("see the last section") and open point 4. The last section is "Checks run on this head"; the bot section is the one before it. Exact replacement of each "(last section)" or "see the last section":

```
(section "Bot review and the maintainer's decision (2026-12-21)")
```

**N4. Non-material.** The same record, line 4: "The sections up to 'Open points' were written before independent review; the tables and open points 2, 3 and 6 were corrected after the first review, as the last section records." It omits the 2026-12-21 changes (the D-2022-01 table row, the scope sentence, open point 4 and the new section). Exact replacement:

```
The sections up to "Open points" were written before independent review; the tables and open points 2, 3 and 6 were corrected after the first review, as the section "First independent review and corrections" records, and the D-2022-01 table row, the scope sentence, open point 4 and the section "Bot review and the maintainer's decision (2026-12-21)" were changed on 2026-12-21.
```

One more point that is not a finding: the work record's older comment ("Only this record, the review report and the regenerated index follow the confirmed head") is now superseded by the 2026-12-21 comment below it. The later comment states the change, so I do not treat it as an error.

If any of N1 to N4 is applied, it changes the head (N1 also changes the RI digest and needs a rebuild). Each would need a further short check. I recommend leaving them as recorded limits unless the maintainer wants them fixed; the second review took the same course for its optional points.

## Samples and full checks

I fully checked every sentence of the new section and every changed record line. I drew no sample from other uses, because this diff touches no other use. I did run a rough script over the other 19 sections to test the new sentence "every item that needed the original says 'original not opened' with the date". It found no counterexample (the items it flagged are track-record items that need no original, or rest on an original the brief says was read). I did not check each of the 19 individually; I rely on the earlier reviews for those.

## Confirmation scope and limits

- **What this rests on.** `Confirmed` holds for head fa3ae3a exactly. It relies on the second review (head 9550371) and the first review for everything this diff did not touch: the other 19 briefs, their marks and counts, and the originals the first reviewers opened (the Microsoft annual report page, the Microsoft release page and the GitHub API page).
- **What may follow.** Only a record-only commit: this review's record, the work record's `independent_review` value and comments, and the regenerated Repository Intelligence context.
- **What would reopen it.** Any change to a brief, the implementation record, `CHANGELOG.md` or `memory.md` after this head, including the optional fixes N1 to N4.
- **Limits that carry over:**
  - No original was opened, including by this review. The D-2022-01 marks rest on what the brief records. The bot's statement about the original (95 developers, random assignment, a confidence interval) is unverified; if the original confirms it, (b)'s class and its selection, confounding and precision marks would change. The derived strength would stay `Weak`.
  - The originals that earlier reviewers could not open stay unresolved, not validated.
  - One model family: the author models and all three reviews are Claude models. The cluster-level model-diversity check is not part of this review.
  - Part C's statement that it did not read two skill files from disk still stands for part C.
  - Questions left to the maintainer: the class of (b) (quasi-experimental versus randomised versus a lower class); whether to re-take D-2022-01's marks from the original once github.blog can be opened; whether to cite D-2026-16 for Google; whether an unnamed product suffices for `Major concern` (D-2024-04, D-2025-09); whether S-2025-04's team capacity is "of that kind"; and the Possible Flow D questions in open point 8.
- This `Confirmed` is not a source verification and changes no state. The maintainer's decision card and every maintainer statement quoted in the records are the author's unverified statements.
