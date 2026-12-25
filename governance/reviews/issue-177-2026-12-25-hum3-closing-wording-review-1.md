# Issue #177 (HUM-3): closing wording, independent review 1

**Outcome: `Corrections required`.** All nine sentences applied from review 4 are supported by their briefs and their originals. No matrix row, strength, family, verdict, registry row or brief changed. Two statements outside those nine sentences are wrong:

- **M1:** the claim about the screening of the C2 sources (card, implementation record, CHANGELOG).
- **M2:** the reason given for not applying B-N3 (implementation record).

| Item | Value |
| --- | --- |
| Reviewer | `claude-opus-5-6`, independent-reviewer role, 2026-12-25 |
| Author | `claude-fable-5-2` (as stated in the task and the record) |
| Reviewed head | `4176bef` (`4176bef7c5381b1cfde74ca5ac068f6d25786452`) |
| Base | `a3e9d49` |

I am neither `claude-fable-5-2` nor `claude-sonnet-5-6`. This report carries no user authority.

## Start-of-work declaration

- **Issue and plan:** #177, AC-8; live plan #143. I did not open GitHub. Scope approval and the maintainer's decisions are the author's unverified statements.
- **Role and reading rule:** independent-reviewer, with role-scoped reading (`AGENTS.md`, *Agent roles and harness*).
- **Work under review:** hypothesis card wording. No source flow is run.
- **Source IDs:** P-2025-03, P-2026-11, P-2026-17, P-2026-31, P-2026-33, P-2026-34, P-2026-35, P-2026-37, P-2026-42. P-2026-36, P-2026-39 and P-2026-41 only for the "three experiments" sentence.
- **Evidence review / integration audit:** neither is required. Card sentences are checked against brief and original.
- **Content synchronization assessment:** not required for this review, because it changes no file.
- **Independent reviewer available:** yes, this review.
- **Substantive-change discussion:** not triggered.

## Read in full, first line to last

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (which holds the nine rows).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`, `governance/status-model.md`.
- The full diff, apart from the generated Repository Intelligence file.
- `research/hypotheses/HUM-3/card.md`, `state.toml` and the three matrix files.
- The implementation record and the work record (both new files, read in the diff).
- The three review 4 reports.
- The nine briefs.

No mandatory item was read only in part. Read in part, and not on the mandatory list:

- The originals (result passages and tables).
- The implementation records of 2026-12-17 and of the 2026-12-25 matrix update.
- The briefs of P-2026-36, P-2026-39 and P-2026-41.
- The Requirements node text.

## Originals

All were fetched once with `curl -sL` from `https://arxiv.org/pdf/<version>` into the new directory `/tmp/rvW1_orig.NmbX`. All returned HTTP 200 and no host refused.

`tools/claim_check.py` was run on default-mode `pdftotext` text. Counts are found / not found.

| Source | Version | PDF SHA-256 | Against the brief | Quotes | Numbers |
| --- | --- | --- | --- | --- | --- |
| P-2025-03 | 2510.10165v3 | `446bd9154be2f77e77b2a316f0681573433515876aef58cdd491a9ec0f81594e` | matches | 0 / 0 | 60 / 11 |
| P-2026-11 | 2604.19931v1 | `37173a2a4ba86bd236bc3ede9099ff6eb4872e7f1479e3df36d10cf36f3dbaa0` | no hash recorded | 7 / 1 | 82 / 0 |
| P-2026-17 | 2608.21298v1 | `ec69c332939790eedd79ea53692248700d7171436644cbf3fdef5fd4af6d1572` | no hash recorded | 11 / 0 | 33 / 0 |
| P-2026-31 | 2611.22793v1 | `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d` | matches | 50 / 0 | 225 / 20 |
| P-2026-33 | 2605.30208v2 | `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153` | matches | 71 / 0 | 129 / 7 |
| P-2026-34 | 2607.05677v1 | `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | matches | 65 / 0 | 221 / 14 |
| P-2026-35 | 2606.22721v1 | `2c6176f628a7ec047f320a4600d49dcc56eafd452318346fca93c4c17ef13471` | matches | 36 / 0 | 192 / 24 |
| P-2026-37 | 2508.11034v2 | `530fa8cda9e2b07ed0e7c8f0d57fa1c3035123d959c123adc8721a4844b2a556` | matches | 41 / 0 | 141 / 0 |
| P-2026-42 | 2507.13499v1 | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | matches | 35 / 0 | 153 / 2 |

- I did not work through every "not found" number. The ones I saw are figure readings, derived values or issue numbers.
- Every number in a changed card sentence was found by hand in the original. The two derived values were recomputed.

## Commands and results

Run in a fresh clone, `/tmp/rvW1_clone.gOf2/repo`, at `4176bef`.

| Command | Result |
| --- | --- |
| `python3 tools/hypothesis_register.py build`, then `git status --short` | No difference: the appendix equals a fresh build |
| `python3 tools/hypothesis_register.py check` | Matches |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| Repository Intelligence `verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `tools/repository_gate.py`, base `a3e9d49` | "Repository Gate passed." |
| `git diff --name-status a3e9d49..4176bef` | 8 files; no matrix file, registry row or brief |
| `python3 -I` comparison of the card with review 4's replacement texts | All nine applied texts are exact, ignoring line breaks. A-N5 is absent from the card, as stated |

The worktree stayed clean.

## Checked sentences

| Point | Card statement | Original | Result |
| --- | --- | --- | --- |
| A-N1, P-2026-33 | RADAR reviews and lands low-risk diffs; reviewed diffs have lower revert and incident rates | Abstract, §4.1, Table 4 ("out of RADAR reviewed diffs") | Confirmed |
| A-N2, P-2026-34 | Means 19.2 to 7.7; negative commit trend not significant in the main cohort, significant in the validation cohort | §IV-B1: "not statistically significant for total commits (−2.00%)"; validation cohort "followed by a significant decline". Pull requests: §IV-B3 | Confirmed |
| A-N3, P-2025-03 | Core contributors' commits −19.3% (derived); reviews +6.5%, interval includes zero | Table 13: −0.2149. Table 11: 0.0628, −0.0089 to 0.1345. Recomputed −19.3% and +6.5% (−0.9 to +14.4) | Confirmed; see N1 |
| A-N4, P-2026-31 | Hazard ratios 1.042 and 0.785 against pull requests it did not review | Table 5 note: "The baseline group is non-Copilot-Reviewed PRs" | Confirmed |
| A-N4, P-2026-31 | Maintainers review more pull requests after adoption | Table 2: 0.099 | Confirmed |
| B-N1, P-2026-35 | Inline comments 1.01 to 0.79 across experience deciles | §3.2: first decile to tenth decile | Confirmed |
| B-N2, P-2026-37 | Three shorter times; no difference detected from last review to acceptance | Tables 2 and 3 (1 against 3 h; 3 against 24 h; 1 against 1 h), §4.2 | Confirmed |
| C-N1, P-2026-36, -39, -41 | "do not vary the amount of code under study" | Originals not in my scope. The briefs give the code as fixed by design for -36 and -41, and generated code as "not varied, not reported" for -39 | Agrees with the briefs only |
| C-N2, P-2026-42 | Second trial, patches collapsed: 1.24%, p = .66; 0.42%, p = .86; no difference detected | Table 4 | Confirmed |
| C-N3, P-2026-11 | 55 students analysed after matching; 35 of 97 post-tests missing | §4 and Table 2: 20 + 20 + 15; 62 of 97 completed | Confirmed |
| Table cell, P-2026-17 | Lower detection, overlapping intervals, no credible time difference | §4.2 ("about 8% higher F1" without ChatGPT; intervals overlap); §4.1 | Confirmed |
| Table cell, P-2026-17 | Volume fixed by the task | §3.3: 40 and 39 requirements | Confirmed |
| Table cell, P-2026-17 | "Seeded" smells | The authors "injected additional smells" into existing documents. This is the brief's own word | Acceptable |
| Table cell, P-2026-17 | A `Cannot distinguish` row of the remedy matrix | `matrix-remedy.md` | Confirmed |
| Table cell, last sentence | The other C2 sources "have not been screened" | HUM-3 implementation record of 2026-12-17 | **Contradicted; see M1** |

## Findings

### Material

**M1. The screening statement is contradicted by HUM-3's own record, and "none" is stated more strongly than that screening allows.**

- `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, *Considered and not entered*, says of P-2025-10, P-2026-24 and P-2026-25 "for the premise: none has a measure per receiver". P-2026-24 and P-2026-25 were both taken in under #147 (batch 7, per their briefs). So at least two other C2 sources were screened for this measure.
- The same record says its screen covered registered `Verified` sources by reading, not by an exhaustive script.
- The CHANGELOG states flatly that "no registered source measures volume per receiver" there and leaves out the screening limit. The implementation record makes the same claim beside its statement that the sources were not screened.
- "The one registered experiment" has the same weakness. P-2026-19 is a registered randomised experiment and a row of the Requirements card REQ-1. The 2026-12-17 record sets it aside because it has no receiver, so the exclusive wording needs that qualifier. On its own I would rate this part non-material; the replacements below cover it.

*Fix 1.* `research/hypotheses/HUM-3/card.md`, line 134, fifth cell. Then rebuild the register.

Present:
```
For volume per receiver, none. One registered experiment sits at this handoff: P-2026-17 (with ChatGPT, lower detection of seeded requirements smells with overlapping intervals and no credible time difference; the volume was fixed by the task), a `Cannot distinguish` row of the remedy matrix. The other C2 sources taken in under #147 have not been screened for a measure of volume per receiver
```
Replacement:
```
For volume per receiver, none identified. One registered experiment tests an AI tool for the receiver at this handoff: P-2026-17 (with ChatGPT, lower detection of seeded requirements smells with overlapping intervals and no credible time difference; the volume was fixed by the task), a `Cannot distinguish` row of the remedy matrix. The other C2 sources taken in under #147 have not been screened systematically for a measure of volume per receiver; two of them (P-2026-24 and P-2026-25) were considered for the premise on 2026-12-17 and have none
```

*Fix 2.* `governance/reviews/issue-177-2026-12-25-hum3-closing-wording-implementation.md`, lines 65-69.

Present:
```
  handoff said the C2 candidates were not yet taken in. It now says that no
  registered source measures volume per receiver there, names P-2026-17 as the
  one registered experiment at that handoff (already a `Cannot distinguish`
  row of the remedy matrix), and says the other C2 sources have not been
  screened for such a measure.
```
Replacement:
```
  handoff said the C2 candidates were not yet taken in. It now says that no
  measure of volume per receiver has been identified there, names P-2026-17 as
  a registered experiment with an AI tool for the receiver at that handoff
  (already a `Cannot distinguish` row of the remedy matrix), and says the other
  C2 sources have not been screened systematically for such a measure
  (P-2026-24 and P-2026-25 were considered for the premise on 2026-12-17 and
  have none).
```

*Fix 3.* `CHANGELOG.md`, line 6.

Present:
```
- The card's handoff table no longer says the C2 candidates are not yet taken in: no registered source measures volume per receiver at the requirements handoff, and P-2026-17 is named as the one registered experiment there.
```
Replacement:
```
- The card's handoff table no longer says the C2 candidates are not yet taken in: no measure of volume per receiver has been identified at the requirements handoff, P-2026-17 is named as a registered experiment with an AI tool for the receiver there, and the other C2 sources have not been screened systematically for such a measure.
```

**M2. The reason for not applying B-N3 names the wrong flow.**

- `AGENTS.md` and `governance/status-model.md` define Flow C as a source that changes, is corrected, retracted or superseded, or becomes peer reviewed. P-2023-03 has not changed.
- Adding a missing fact to its brief falls under Flow D. The status model says a brief found "wrong or incomplete" through its checklist "is a correction and follows Flow D", and lists brief text among the changes that trigger Flow D.
- The decision to leave the point open is still right.

File: the same implementation record, lines 57-58.

Present:
```
- B-N3 (P-2023-03: an exclusion rule for the post-tests, to be added to the
  brief). The brief is `Verified`; changing it is a Flow C step, not wording.
```
Replacement:
```
- B-N3 (P-2023-03: an exclusion rule for the post-tests, to be added to the
  brief). The brief is `Verified` and the source is unchanged; adding a finding
  to it is a correction under Flow D, not card wording.
```

### Non-material (optional)

**N1. `card.md`, A-N3 sentence (mechanism, first bullet).** "their formal reviews rise by 6.5% (interval includes zero)" reads as a rise although none was detected (p = .086). The number and interval are correct, and the text is review 4's own.

Present:
```
their formal reviews rise by 6.5% (interval includes zero)
```
Replacement:
```
no change is detected in their formal reviews (point estimate +6.5%, interval includes zero)
```

**N2. `card.md`, *Next*.** It names only the final review as remaining, while `state.toml` also names the #143 update and P-2026-40.

Present:
```
the final review remains.
```
Replacement:
```
the final review and the #143 update remain, and P-2026-40 stays `In progress`.
```

**N3. Work record, `human_decision`.** Review 4 did not carry the points to the closing step; the matrix update's implementation record did.

Present:
```
after its review 4 had carried twelve non-material points to the closing step (AC-8)
```
Replacement:
```
after its implementation record had carried the twelve non-material points of review 4 to the closing step (AC-8)
```

## Counts and other record statements

- **Twelve points:** correct (A 5, B 3, C 4). Nine applied and three not applied: correct. The table of nine points matches the diff.
- **"Nine statements about eleven sources":** correct. Eight statements cover one source each, and one covers three (P-2026-36, P-2026-39, P-2026-41).
- **A-N5 reason:** accurate. The brief records a pull-request-count control for Table 5 only, not for Tables 11 and 12. The original heads both tables "(PR controlled)". The 2026-12-17 implementation record lists the point as not applied.
- **C-N4 reason:** accurate. It has no replacement text.
- **Current use:** every source named in the changed sentences lists the register path in the registry.
- **Memory line:** its counts and open points are correct.
- **Work record value `independent_review = "Corrections required"`:** marked there as a pre-review placeholder.

## Limits

- The author, the earlier reviewers and I are all Claude models.
- I did not open GitHub. The per-node lines in #147, #148 and #149, PR #227's merge and the maintainer's decisions are not verified.
- I did not open the originals of P-2026-36, P-2026-39 and P-2026-41. The "three experiments" sentence is checked against their briefs only.
- I rendered no figures.
- I did not screen the C2 sources for volume per receiver myself. M1 rests on what the HUM-3 record says.
- I did not read `governance/hypothesis-evaluation.md`, and I assign no verdict.

## Outcome

`Corrections required` (M1 and M2). A repeat review can be limited to these replacements, any optional points applied, and the rebuilt register and Repository Intelligence files.
