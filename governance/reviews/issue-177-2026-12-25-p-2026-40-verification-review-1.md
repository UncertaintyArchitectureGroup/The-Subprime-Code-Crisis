# Issue #177 (HUM-3): P-2026-40, final verification review

- **Reviewer:** `claude-sonnet-5-6`, independent-reviewer role, clean session without the authors' notes.
- **Authors (as stated):** `claude-opus-5-6` (brief findings) and `claude-fable-5-2` (this change and later corrections).
- **Date:** 2026-12-25. **Reviewed head:** `52ac346`. **Base:** `9a33dff`.
- **Outcome: `Corrections required`.**

The brief's findings, numbers, tables, bibliographic facts, hypothesis judgments and strength marks hold against the originals, and the text left unchecked after Flow C review 2 is applied exactly. The defects are about state. The HUM-3 card, the generated register and `state.toml` say something false about P-2026-40 at this head. The brief says those files mention it only as "not a matrix row". One count in the implementation record is also wrong.

## Start-of-work declaration

- **Active issue and plan:** #177 (AC-6); #143. I did not open either on GitHub.
- **Approval:** taken from the records and not verified. Statements about maintainer decisions, uploads and merges are the author's.
- **Role:** `independent-reviewer`, with role-scoped reading.
- **Flow:** review of the final steps of Flow C by a separate final verification PR, for P-2026-40.
- **Files in scope:** `git diff 9a33dff..52ac346`, without generated Repository Intelligence.
- **Evidence review and integration audit:** both checked.
- **Content synchronization:** required, because a source state changes.
- **Independent reviewer:** available.
- **Substantive-change discussion:** not triggered.

## Read in full

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the role file and the `independent-review` skill.
- `independent-review.md`, `status-model.md`, `evidence-review.md` and `integration-audit.md`.
- The *Source strength rubric* in `hypothesis-evaluation.md`.
- The brief at head, the three Flow C records, the verification implementation record, the work record and the rest of the diff (generated Repository Intelligence excluded).
- The whole journal text and the whole preprint text.
- Also: the HUM-3 card, `evidence/SOURCES.md`, `REFERENCES.md` and `evidence/primary/README.md`.

## Originals opened

| Original | SHA-256 |
| --- | --- |
| Journal print, `/tmp/comcat_j/j.pdf` | `bb0a231a149162158c8de9774527c986c35d495082d946368603b8272c18bb58` (matches) |
| My default-mode text, `/tmp/rvf_j.1YjvW8/j.txt` | `ebc85cecc110a7ebd46be34a988c2b215e018a0ed7063ecab26c928093848cc6` (identical to `j.txt`) |
| arXiv v1 PDF, my own fetch, `/tmp/rvf_p.cJybLP/p.pdf`, 12 pages | `4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718` (matches) |
| My v1 text | `fbebc4b919ae83a195c15be89f7a53b12dcd41c520c9861656e5da7b9d5b5eb1` (matches) |

I also rendered journal Tables 5 and 6, the area of Figure 3 and v1 page 9. I fetched the arXiv abstract page once: it lists v1 only, with no journal reference or related DOI. I made no request to dl.acm.org or doi.org.

## Commands and results

Run in a fresh clone at `52ac346`, `/tmp/rvf_clone.KjqlOk/r`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `repository_gate.py ... --base 9a33dff --head HEAD` | exactly the one expected issue (work record not yet `Confirmed`) |
| `claim_check.py`, journal text | quotes 61 found, 3 not found; numbers 283 found, 29 not found |
| `claim_check.py`, v1 text | quotes 30 found, 34 not found; numbers 218 found, 94 not found |

**Misses explained:**
- **Journal run, quotes:** the three (brief lines 411, 419, 420) are v1 quotes in the differences section. The v1 run finds them.
- **Journal run, numbers:** all are v1 values in that section, except `229` (line 55, PR #229) and `181` (line 628, issue #181).
- **v1 run:** the misses are journal quotes and numbers, as expected, plus `229` and `181`.

I recomputed the derived values with `/tmp/rvf_s.EAuhqS/calc.py` (`python3 -I`).

## What was checked

**1. Text changed after Flow C review 2.**
- Review 2's replacement text is exact in both places (brief and Flow C implementation record).
- Wording points a to c are applied.
- The added sentences agree with the review 2 record.
- "At most 24" and "45 + 24 = 69" follow from §5.1's balanced assignment with three debugging questions per person: 30 × 3 / 2 = 45, and 24 × 3 / 3 = 24. The sentence says the paper does not print the "three".

**2. The brief against the originals. All of this I re-checked myself.**
- The correctness table, Table 5 and Table 6 (from rendered images), Table 3 and footnote 4.
- Time (0.15, 0.83), experience (0.21), BLEU values, shares of participants, quotes and section locators.
- The unclear COMCAT side of the plain ChatGPT comparison.
- The differences table against both versions, including v1 page locators and Figure 3's 21.76 and 3.43.
- Derived values: differences, relative rises, 10:3:3 weighting, share fractions, debugging p approximations, 236 per source, effect sizes and BLEU 69.5%.
- Non-significance is worded as "no difference detected", and findings, authors' interpretation and repository inference are kept apart.
- The HUM-3 judgments hold under the card: all arms had comments, there is no unchanged AI-assisted comparator, and nothing later is measured.
- The strength checklist marks follow the rubric.

**Taken from review 1:** only that Figures 2, A1 and A2 render blank.

**3. State transition.**
- Front matter, the proposal section, the retitled Flow C section, the integration status line, the *Independent review* section and the registry row agree with each other.
- The statement about the front-matter value `Confirmed` is accurate.
- The brief and registry go straight from `Needs re-review` to `Reviewed brief`, without the intermediate `Brief in progress` and `In progress` values. This follows from how the Flow C change was gated, and I ask for no change.

**4. Integration audit.** My search finds the same files as the record. The registry row, index line and `REFERENCES.md` entry agree with the brief. The card question is finding 1: it must be fixed in this PR.

**5. Counts.** All twelve sources P-2026-31 to P-2026-42 are `Verified` in the registry at this head. The eleven others are consistent. "Eight findings in sentences" is correct. Findings 2 and 3 cover the exceptions.

## Material findings

`BRIEF` = `evidence/primary/2024-grandel-comcat-documentation-comprehension.md`. `IMPL` = `governance/reviews/issue-177-2026-12-25-p-2026-40-verification-implementation.md`.

### 1. The card, register and `state.toml` state something false about P-2026-40

The statements occur in:
- `research/hypotheses/HUM-3/card.md`, lines 451-452 and 498;
- `report/appendices/mechanism-hypotheses.md`, lines 3721-3722 and 3768 (generated);
- `research/hypotheses/HUM-3/state.toml`, line 9.

**The problem:**
- "It is not `Verified`" becomes false with this change.
- "P-2026-40 stays `In progress`" and "until its later version is read" were already false at base. PR #229 read the later version and set `Needs re-verification`.
- `Verified` should not be set while a report appendix contradicts it (integration-audit checklist; *Synchronization requirements*).
- This is a status sync with no verdict or row change, and the register path does not reset any source. Leaving it for later is not acceptable.

**Fix (card):**
- Lines 451-452, present: `P-2026-40 is not a row: it` / `is not `Verified`.`
  Replace with: `P-2026-40 is not a row: it` / `was not `Verified` when the rows were added.`
- Line 498, present: `the final review and the #143 update remain, and P-2026-40 stays `In progress`.`
  Replace with: `the final review and the #143 update remain, as does the decision on a row for P-2026-40, `Verified` since 2026-12-25.`

**Fix (`state.toml` line 9):**
- Present: `P-2026-40 stays In progress until its later version is read`
- Replace with: `decide on a remedy-matrix row for P-2026-40`

**Then, in the same commit:**
- Run `python3 tools/hypothesis_register.py build` and rebuild Repository Intelligence.
- Work record: delete the `report = "..."` line under `[synchronization.non_applicable]`.
- Work record line 3: replace `no finding, matrix, strength, verdict, report or protocol change` with `no finding, matrix, strength, verdict or protocol change; two status statements about P-2026-40 in the HUM-3 card and the built register are updated`.
- `CHANGELOG.md` line 6: append `The HUM-3 card's two status statements about P-2026-40 are updated.`
- `governance/memory.md` line 29: replace `correct the HUM-3 card sentence on why P-2026-40 is not a row, decide on a remedy-matrix row (blind rating)` with `decide on a remedy-matrix row for P-2026-40 (blind rating)`.
- IMPL lines 30-33 and the files-in-scope list: add the card, `state.toml` and the built register.
- IMPL line 80 (Result cell): replace with `updated in this change: the card's reason is now dated, and its *Next* paragraph and `state.toml` no longer say that P-2026-40 stays `In progress` (those two statements were already out of date after PR #229)`.
- IMPL lines 97-98: replace with `2. The decision on a remedy-matrix row for P-2026-40.`

I tried the card, `state.toml` and work-record edits in my scratch clone. After the build, the validator and evidence-state check passed, and the gate still showed only the expected issue.

### 2. The brief misdescribes what those files say

- **BRIEF lines 33-34**, present: `The HUM-3 card names the source only to say that it is not a matrix row. No report, README, protocol or matrix uses it.`
  Replace with: `The HUM-3 card, the register built from it and `state.toml` name the source only to say that it has no matrix row yet and that this decision is open. No report, README, protocol or matrix uses it as evidence.`
- **BRIEF lines 691-693**, present: `name P-2026-40 only to say that it is not a matrix row. No report, README, map or protocol use.`
  Replace with: `and `state.toml` name P-2026-40 only to say that it has no matrix row yet and that this decision is open. No report, README, map or protocol uses it as evidence.` Adjust the start of the bullet to read "`research/hypotheses/HUM-3/card.md`, the register built from it".

The present sentences are false at this head, because the card also says the source stays `In progress`. The replacements are true only together with finding 1.

- The same bullet list and the audit trace at BRIEF lines 702-704 omit `state.toml`, so "only the locations above" is complete only after this fix.

### 3. IMPL lines 57-58 undercount the unchecked text (low severity)

`git diff 2f34502..d22be96` shows that the brief also gained new sentences after review 2: the "Independent review 2 ..." sentences in the state section and the whole "Review 2 of this rewrite" bullet.

- Present: `(one note and three wording points in the brief)`
- Replace with: `(in the brief, one replaced note, three wording points and the added sentences that report review 2)`

I checked those sentences and found them consistent with the review 2 record.

## Non-material (optional)

- **N1. BRIEF lines 457-460.** The authors offer this as a possible reason ("This could be because") for the smaller debugging effect, and about both tools' comments. A closer wording is: `and, as a possible reason for the smaller effects, say that COMCAT's and ChatGPT's comments describe "what the code is actually doing, not what it is intended to do", so a mistake may look intentional`.
- **N2. BRIEF lines 664-665.** §5.3.1 states "held-out" for the single-comment task. For whole files it says they were drawn from the expert-labelled dataset, with snippets selected "in the same way". A safer wording is: `Study 3's single-comment task used snippets held out from training (§5.3.1); whether its whole files were held out is less clear.`
- **N3. BRIEF, *Hypothesis cards* intro.** "Provisional until an independent review of this text and any later matrix update" can drop the first condition once a review is `Confirmed`.

## Limits

- I read the generated register, `CHANGELOG.md`, older records and `governance/memory.md` mainly where they bear on this source (diff and search, plus most of the memory file), not as whole files. The register's sentences on this source come from the card.
- The journal copy is an HTML print and was not compared with the server's page. A later correction notice would not be seen.
- The replication package, the ASE 2025 listing, the proxy refusals, the maintainer's decisions and which session wrote what are not verified.
- All authors and reviewers are Claude models.

## Outcome

**`Corrections required`** (findings 1 to 3). Head `52ac346` may not yet carry `Verified` / 2026-12-25 for P-2026-40. A repeat review needs to check only these corrections and what they touch. This is the first such outcome on this change. I assign no hypothesis verdict.
