# Issue #144 — fourth independent review, delta after correction round 3

Date: 2026-11-29. Owning issue: [#144](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/144).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-144-verification-v1-v6`, head `a4a043f036847e4d8ba1f41cd8976ec081abf703`,
base `main` `d9fafd3518b6901fa48853664477872330539a39`.
Scope: the delta `git diff 56dec4f..a4a043f` only. Earlier reviews:
[first review](issue-144-2026-11-29-independent-review.md) (head `fd31055`),
[repeat review](issue-144-2026-11-29-independent-rereview.md) (head `8ea68b0`) and
[third review](issue-144-2026-11-29-independent-review-3.md) (head `56dec4f`).

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of all four commits `56dec4f..a4a043f`.
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, corrections or earlier reviews.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, and the three earlier reviews were made by the same model ID in other contexts. The model differs from the author's.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Three inputs are disclosed: (1) the third review record, whose one correction defines this review's scope; (2) the in-repo "Correction round 3" log in `issue-144-2026-11-28-implementation.md`, read only to compare its claims with the diff; (3) the launching brief, which listed four items to check. Every finding below rests on the diff and on commands run by the reviewer.
- **Flow reviewed:** Governance change procedure for V1–V6, correction round 3. No Flow A–E.
- **Materials independently checked:** `AGENTS.md` on `main`; `governance/independent-review.md` and the review-record template in `governance/templates.md` at head; `git diff 56dec4f..a4a043f` for every file except the generated `agent-context.json`, which was checked with `verify`; `tools/repository_validator/evidence_matrix.py` at head in full; the changed tests; the changed text in `governance/hypothesis-evaluation.md`, `governance/README.md` and `CHANGELOG.md`; all 73 headings of the live hypothesis register and the text under the H0, ALT-6 and H1–H5 headings.
- **Originals opened by the reviewer (exact version and location; unopened originals):** None needed. The delta changes validator code, its tests, three governance texts, one review record and one generated file. No source claim, brief, registry row, verdict or report text changed. The live issue records (#144, #143) were not reopened; the third review opened #144 and this delta changes nothing that rests on them.
- **Numbers recomputed (script or method; where not possible, why):** Unit tests: 189 run, 189 pass (183 at the third review). Tracked bytecode: 0 (`git ls-files`). Live register: 73 headings, 29 with a hypothesis ID, no matrix issue, one mention of the triangulated verdict (line 131, outside a card). Validator behaviour was probed by a reviewer-written script in a scratch directory outside the repository: `hypothesis_ids()` on 53 strings, `belongs_to_card()` on 12 pairs, one injected mention under each of the 73 live headings, and about 75 targeted cases on scratch copies of the register and on synthetic cards. Results are in the tables below.
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable. No hypothesis, verdict or source comparison changed.
- **Outcome:** `Confirmed`
- **Discrepancies found:** None that requires a correction. The one correction of the third review is resolved in code, tests and documentation. Six observations are listed below; none is a defect on the live register.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None from this delta. The repeat review's request to confirm the #149 default owner still stands.
- **Review date:** 2026-11-29.

## What the outcome covers

`Confirmed` applies to the full change at head `a4a043f`, on this basis: the first review covered the whole change at `fd31055`; the repeat review covered the delta to `8ea68b0`; the third review covered `8ea68b0..56dec4f`; this review covers `56dec4f..a4a043f`. Every correction those reviews required is recorded as done by the next review, and this review found the last one done.

This reviewer did not re-review V1–V3, V5 or V6, or the parts of V4 outside the delta. For those the outcome relies on the earlier records. The outcome does not cover any commit after `a4a043f` other than this record, the work-record update to `Confirmed` and the Repository Intelligence rebuild that those two need. It is not a statement that the change is merged or verified.

## Checks run

All commands ran at head `a4a043f` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before the review and holds only this record after it.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 189 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base main --head HEAD` | Repository Gate passed |
| Main-policy gate: temporary worktree of `main` (`d9fafd3`), its `tools.repository_gate` run from the worktree with `--policy-root <main worktree> --candidate-root <clone> --repo <clone> --base main --head HEAD` | Repository Gate passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `a4a043f`; stale once this record is added |

The temporary worktree was removed after the run; `git worktree list` shows only the clone. One note: despite the environment variable, one ignored cache file (`tools/__pycache__/repository_gate.cpython-313.pyc`) was rewritten during the run. It is git-ignored and untracked, and ignored cache files from earlier runs were already there.

## Correction 1 of the third review

| Part | Verdict | Basis |
| --- | --- | --- |
| H0 heading is a card | Done | A whole-thesis verdict injected under the live `## H0: …` heading fails for `H0`. It passes with a matrix labelled `H0` and still fails with a matrix labelled `H0-A` (which is also a card mismatch there). |
| H1–H5 headings are cards | Done | `### H<n> — …` fails without a matrix for n = 1 to 5. Under the live `## H1–H5 continuity` heading a mention of `H3` fails for `H3` only, and an edit of the H4 table row fails for `H4` only. |
| Lower-case-suffix IDs | Done | Under the live `### ALT-6 — …` heading, a mention of `ALT-6a` fails for `ALT-6a`. A matrix labelled `ALT-6a` or `ALT-6 (ALT-6a)` satisfies it. A matrix labelled `ALT-6b`, `ALT-6 (ALT-6b)` or unscoped `ALT-6` does not. A label `ALT-6a` under the `ALT-5` heading is a card mismatch. |
| `E-` sections are not cards | Done | A negated mention under each of the nine live `### E-…` headings returns no issue. A matrix labelled `E-NBER` is a card mismatch. |
| One rule for both checks | Done | Label validation and the triangulated check both call `hypothesis_ids()` and `belongs_to_card()`. The third review's inconsistency (H0 accepted as a label, not as a card) is gone. |
| Module docstring | Done | "a stronger verdict" is replaced by the six-verdict rule. The test with "stronger" in its name is renamed. |
| Documentation | Done | `governance/hypothesis-evaluation.md`, `governance/README.md` and the CHANGELOG V4 entry state the ID forms, card membership for suffixed IDs, the exclusion of evidence entries, Source IDs, comparisons and questions, and the limits. |
| Correction log | Accurate | Each claim in "Correction round 3" matches the diff and the probes. |

## Probes of `hypothesis_ids()` and `belongs_to_card()`

**Every live heading.** All 73 headings were classified. The 29 with an ID are exactly the hypothesis cards: `H0`; `H0-A`, `H0-B`, `H0-C`, `H0-D`, `H0-R`; `ALT-1` to `ALT-6`; the eleven node cards with two IDs each (`INT`, `REQ`, `DES`, `COD`, `REV`, `TST`, `INTG`, `DEP`, `OPS`, `VAL`, `ECO`); `MKT-1`, `HUM-1`, `HUM-2`, `DEBT-1`, `BAL-1`; and `H1–H5 continuity` (five IDs). The 44 without an ID include all nine `E-` entries, `C1`–`C9` (each with a Source ID in the heading), `Q1`–`Q3` and every section heading. A bare triangulated mention injected under each heading in turn failed for exactly that heading's IDs and for nothing under the 44 others.

**False negatives looked for.**

| Probe | Result | Documented? |
| --- | --- | --- |
| Mention under `## H0:` in en-dash or lower-case spelling | Fails for `H0` | Yes |
| Sentence under `## H0:` that names only `H0-B` | Fails for `H0` (fails closed) | Yes: falls back to the card heading |
| `#### ` sub-heading inside a card; *Competing explanations* lead (line 335); *Cross-cutting mechanisms* lead; *Common assessment contract*; the H1–H5 table under *Hypotheses and distinguishing observations* | No issue | Yes: each is named as outside a card |
| Contrast sentence in a two-ID card | No issue | Yes, pinned |
| `ALT-6 is …` with only an `ALT-6 (ALT-6a)` matrix | No issue | Yes: a matrix for one part counts for its ID |
| Slash shorthand: `ALT-6a/b are …` with only an `ALT-6a` matrix; `COD-1/2 are …` with only a `COD-1` matrix | No issue | No (observation 1) |
| Heading with a hyphen range `## H1-H5 …` | Not a card | Partly (observation 2) |

**False positives looked for.**

| Probe | Result |
| --- | --- |
| Live register, unchanged | No issue |
| Negated mention under each `E-` heading, with `P-2026-01`, `H0-A` and `COD-1` in the sentence | No issue |
| Mention under `### C1 — P-2026-01: …` and under `### Q1. …` | No issue |
| Source ID in the verdict sentence inside the COD card | Attributed to `COD-1` and `COD-2` only; the Source ID is never an ID |
| Another card's ID (`REV-1`) in the verdict sentence inside the COD card | Attributed to `COD-1` and `COD-2`; fails closed |
| `P-2026-01`, `DS-2026-01`, `C1`, `Q1`, `E-METR-Horizon`, `E-CHEN-STRATTON`, `E-SHEN-TAMKIN`, `non-H0`, `H0-level` | Not IDs |
| Colon case in a two-ID card | Fails for the other ID; documented and pinned as failing closed |

`belongs_to_card()`: `ALT-6a` belongs to `ALT-6`; `ALT-6` does not belong to a card headed `ALT-6a`; `ALT-6b` does not belong to `ALT-6a`; `H0-A` does not belong to `H0` and `H0` does not belong to `H0-A`; `H3` belongs to the range card. All as documented.

## The en-dash range rule

The third review did not ask for it. It is correct and it is needed.

- **Needed.** The live heading `## H1–H5 continuity` is the only place where H1–H5 are headed. With the range rule switched off in a scratch run, that heading names only `H1` and `H5`. A mention of `H3` is then reported against `H1` and `H5`, and a matrix labelled `H3` under the heading is a card mismatch. So H2, H3 and H4 could not carry a matrix anywhere, and option (a) of the third review would have covered `H1` and `H5` only. The third review named "`H1`–`H5`" as not covered, so the rule is inside the correction's intent.
- **Correct.** `H1–H5` gives `H1` to `H5` in order. `COD-1–COD-3` gives three IDs. A range with different prefixes, a reversed range, a spaced en dash, an em dash or "H1 to H5" is not expanded and gives only the endpoints. Expansion is capped at 50 IDs. The rule also applies in sentences ("H2–H4 are …" is attributed to H2, H3 and H4), which is the reading a person would make.
- **Bounded.** No other live heading contains an en-dash range of IDs. `C2 — P-2026-04: Chen–Stratton` and the like are unaffected.
- **Pinned.** `test_register_id_forms_are_recognised` and `test_h1_to_h5_headings_are_cards` cover it, the second against the live heading. If the heading were retyped with a hyphen, `test_live_register_headings_cover_every_card` and the live injection would fail, so the fail-open case in observation 2 cannot arrive silently.

## Documented limits against behaviour and tests

| Limit as documented | Behaviour | Pinned by `test_documented_limits` |
| --- | --- | --- |
| A negated mention in a card fails | Confirmed | Yes (unchanged from round 2) |
| Text under a heading without a hypothesis ID is not checked, including evidence entries, comparisons, questions and a sub-heading inside a card | Confirmed | Yes: `E-NBER`, `E-PENG`, `E-Xu`, a `C1` heading, a `Q1` heading and a `####` sub-heading |
| The H1–H5 table under *Hypotheses and distinguishing observations* is not checked | Confirmed by live injection | Covered by the general case; no test names this section |
| A verdict not written as those words is not detected | Not re-probed; unchanged from round 2 and confirmed by the third review | Yes (unchanged) |
| A colon ends a sentence; the mention goes to every ID in the paragraph | Confirmed; fails for `COD-1` | Yes |
| A contrast ID takes the mention | Confirmed; no issue | Yes |
| No comparison with the base | Confirmed by reading; the module takes one text | Not testable as a limit |

`test_evidence_entries_are_not_cards`, `test_h0_heading_is_a_card` and `test_h1_to_h5_headings_are_cards` each include a case on the live register, so a heading rename there breaks a test.

## Constitution and consistency

- **Principles 6, 7 and 12.** `AGENTS.md` is not changed in the delta. The three governance texts change only the description of the validator. No flow, status, gate or contributor obligation changes.
- **Principle 11.** Not weakened. The texts still state that the validator does not compare with the base and that review checks the rule.
- **Principles 1–5, 8, 9.** No source, claim, verdict, brief, protocol or report text changed. The third review record is in the tree unedited, as the log states.
- **Label validation.** Two behaviour changes, both disclosed in the log: a label `ALT-6a` under `ALT-6` is now accepted, and a label that is not a hypothesis ID form is now a card mismatch. Neither affects the live register, which has no matrix yet.

## Corrections required

None.

## Observations

These are not required corrections. Items 1 to 4 would each be met by one clause in the playbook or one test line, in #144 or in the first cluster issue that writes a matrix.

1. **Slash shorthand.** "ALT-6a/b" names only `ALT-6a`, and "COD-1/2" names only `COD-1`. A verdict sentence written that way, in a card that has a triangulated matrix for the first ID only, passes for the second. With no matrix in the card it still fails. The `COD-1/2` case predates this delta; the `ALT-6a/b` case arrives with suffix support. The register uses this shorthand in its own prose ("ALT-6a/b", "HUM-1/2", "H0-A/B"), though not in a verdict sentence. It is the same kind of limit as the contrast sentence, and it is not in the documented list.
2. **Ranges other than a tight en dash.** A heading "H1-H5" (hyphen) names no ID and is not a card. "H1 to H5", "H1 — H5" and "H1 – H5" name only the endpoints. A letter range such as "H0-A–H0-R" also names only its endpoints. The playbook says "an en-dash range … such as `H1–H5`", which is accurate but does not say that the other spellings are not ranges. The live tests would catch a change to the live heading.
3. **The code accepts more than the documented H forms.** The playbook lists `H0`, `H1` to `H5` and `H0-A` to `H0-R`. The pattern accepts any `H` with digits and any capital part letter (`H6`, `H12`, `H3-Z`). This fails closed and has no effect today.
4. **Other tokens of the same shape.** Any token of two or more capitals, a hyphen and digits is an ID: `GPT-4`, `GPT-4o`, `SHA-256`, `ISO-27001`, `DORA-2024`. A future heading that contains one, for example an evidence entry "E-Xu (GPT-4 users)", becomes a card, and any mention of the verdict under it fails. The documentation states the form exactly, so the behaviour matches it. No live heading has such a token.
5. **Two matrices for one sub-hypothesis.** `ALT-6a` and `ALT-6 (ALT-6a)` in the same card are not reported as duplicates, because duplicates are keyed by the label ID. #149 should pick one form for ALT-6a and ALT-6b.
6. **Earlier open observations stand:** sub-headings end a card; empty matrices; the pointer from condition 1 of *Same-PR final verification*; future and earlier `Last verified` dates; the file-names-only recheck; the maintainer confirmation of the #149 default owner; no branch protection on `main`; the V6 label; glossary terms for "research cluster" and "edition".

## After this record

The work record still says `independent_review = "Corrections required"`. This reviewer did not change it. Updating it to `Confirmed` and rebuilding Repository Intelligence (this record makes it stale) are record-only steps for the primary agent, followed by the required checks on the final head.
