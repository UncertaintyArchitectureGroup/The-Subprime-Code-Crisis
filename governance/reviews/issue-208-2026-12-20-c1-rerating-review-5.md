# Issue #208 AC-7: fifth independent review (short check) of the C1 re-rating

- **Reviewer model ID:** claude-sonnet-5-5. I run on the same model as rater A and as reviews 1 to 4, in a separate session. I did not rate and had no access to the author's notes or the raters' prompts.
- **Author:** claude-fable-5-2. Rater B is claude-opus-5-5. Rater C is claude-haiku-5-5.
- **Date:** 2026-12-20
- **Reviewed head:** a67a526. **Previous reviewed head:** 8e63236. **Base:** 52fde9c.
- **Worktree:** `/tmp/rvc1e`, read-only. Every command that could write ran in a copy at `/tmp/rvc5-scratch/wt`. My script is `/tmp/rvc5-scratch/scr/cmp.py`.
- **Authority:** this report carries no user authority.
- **Unverified author statements:** I cannot verify the two decision cards "Fix, then one short check" of 2026-12-20. I cannot verify what the second card said about haiku. I cannot verify the automated review of PR #218. Nothing in the repository state can confirm them.
- **Reliance on earlier reviews:** I rely on reviews 1 to 4 for everything that `git diff 8e63236 a67a526` does not touch. That covers the matrices, briefs, the 69 derivations and the rater tables.

## Outcome: Confirmed

This holds for head a67a526 exactly. There is one non-material finding (finding 1 below).

- Review 4's material finding 1 is applied with the reviewer's exact texts in all four places, plus the optional one. Each resulting sentence is true.
- Findings 2, 4, 5 and 6 and the optional fix of finding 3 are applied with the exact texts.
- Only a record-only commit may follow. That means this review's record, the work record's `independent_review` value and comments, and the regenerated Repository Intelligence context. Any card edit, including the fix suggested in finding 1, is a new head and needs its own check.

## Start-of-work declaration (role: independent-reviewer)

- **Issue and plan:** active issue #208, AC-7. Live master plan #143. The scope approval is the author's unverified statement.
- **Flow:** independent review of a hypothesis-assessment change (E1, E6). This is a short check of the last diff, `git diff 8e63236 a67a526`.
- **In scope:** `COD.md`, `REV.md` and the generated register; the rating record; the implementation record; the work record; `CHANGELOG.md`; the regenerated RI context. No Source ID or brief is in scope.
- **Evidence review and integration audit:** not required.
- **Content synchronization assessment:** required of the author. I checked the surfaces the last diff touches.
- **Independent reviewer:** I am the reviewer.
- **Substantive-change discussion:** the haiku question stays with the maintainer. The author reports that the maintainer's card accepted it.

## What I read in full

Everything was read from disk, first line to last. Nothing mandatory was read in part.

- `AGENTS.md` (1–511), `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`, `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 454–710: the whole *Source strength rubric* and *Derived verdicts* sections.
- Review 4 (335 lines).
- The implementation record (246 lines) and the work record (54 lines).
- The whole `git diff 8e63236 a67a526`. I read the text diffs per file for `CHANGELOG.md`, the implementation record, the rating record, the work record, the generated register, `COD.md` and `REV.md`. The `agent-context.json` change is regenerated output and I checked it only through RI `verify`.
- The rating record from line 1 to the end of *Limits* (line 115) and the intro of *Rater C* (lines 380–387). I also read the first rows of the rater A and rater C tables, for the table format.
- `COD.md` lines 170–341 and `REV.md` lines 285–364. These cover each touched paragraph plus the paragraph before and after.

I also read the `governance/memory.md` entry for #208 and ran searches over `CHANGELOG.md`, `governance/memory.md`, `research/hypotheses/` and `register.md`.

## Commands run and results

All ran in `/tmp/rvc5-scratch/wt`, a copy of a67a526.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 tools/hypothesis_register.py check` | register matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 52fde9c --head a67a526` | Repository Gate passed |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 -I /tmp/rvc5-scratch/scr/cmp.py` on the rating record | A, B and C each have 69 rows. The only pairs on which any rater differs are P-2026-13 in REV-2 (tested AI review aids), with A and B `Moderate` and C `Weak`, and P-2026-14 in COD-1 (correct accepted useful change), with A and B `Moderate` and C `Weak`. |
| `git diff dbf2fcb a67a526 --stat -- <review 4 file>` | empty, so review 4 is unchanged since dbf2fcb |
| `git diff --stat 8e63236 a67a526 -- 'research/hypotheses/*/matrix-*.md' research/hypotheses/register.md evidence tools tests governance/hypothesis-evaluation.md AGENTS.md research/models.yaml` | empty |

I opened no original and used no network. E7 `claim_check` was not checked: I have no original text, and the last diff adds no quote or number to any brief.

## Check 1: review 4, finding 1 (material)

The three replacements and the optional one match the reviewer's texts character for character. I compared them in the `COD.md` and `REV.md` diffs.

| Place | Result |
| --- | --- |
| `COD.md` lines 203–206 (intro "by blind raters on different models (E6),"; the "first two raters … except Balepur et al. (P-2026-14) … resolution below stands" sentence) | exact |
| `COD.md` lines 297–301 (optional "blind raters on different models rated every row of the matrix below") | exact |
| `REV.md` lines 310–313 (intro and the "four matrices except Kaufman et al. (P-2026-13) in REV-2 (tested AI review aids) … the value chosen below" sentence) | exact |
| `REV.md` line 327 ("The first two blind raters judged … the third rater gave `Weak` on the indirect reading;") | exact |

Each sentence is true, checked against the rating tables with my script.

- **COD-1 (correct accepted useful change):** the first two raters agree on every row. The pair A and C agrees on every row except P-2026-14, where C gave `Weak`. The rating record states that C took the initial-task reading.
- **The four Review matrices:** the pair A and C agrees on every row except P-2026-13 in REV-2 (tested AI review aids). C gave `Weak`, which is the matrix value.
- **COD-1 (activity versus delivery output), `COD.md` line 301:** "They agreed on every row" is true for all three raters, because neither differing pair is in that matrix. Review 4 said so too.
- **Coherence:** the paragraphs still read coherently. The new sentences sit inside the old paragraph without breaking the following "Six rows change" and "Three rows change" sentences.
- **Generated register:** `python3 tools/hypothesis_register.py check` passes. The register diff carries the same texts at lines 1942–1945, 2062–2064 and 2437–2456, and the same line counts as the node files.

## Check 2: review 4, findings 2, 4, 5, 6 and optional 3

Each fix is applied with the reviewer's exact text, in every place named.

- **Finding 2:**
  - The new paragraph *Reading this record after rater C* sits directly after the *Third rater* paragraph. It is exact.
  - The appended sentence in the implementation record's *Current state* paragraph (line 10) is exact.
  - The unmarked older statements are left in place and covered by that paragraph, as the fix intended.
- **Finding 4:** both replacements are in the rating record *Limits* bullet "Rater C read more than instructed", and both are exact. The second says "its E3 cap sets 'at most `Weak`' for P-2026-04, which every rater was told to apply". The sentence is slightly repetitive with the one before it, but it is the reviewer's text.
- **Finding 5:**
  - Rating record, *Rater C* intro: "see the paragraph *Third rater* at the top of this record".
  - Implementation record, new section: "the rating record (the paragraph *Third rater* at the top, *Outcome*, …".
  - Both are exact.
- **Finding 6:** "of the 380 commits reachable from the branch head before this change (the whole history)" is exact.
- **Optional fix of finding 3:** the `CHANGELOG.md` clause "(the third rater's model, haiku, is not named for the role in `research/models.yaml`; the maintainer may reject it)" is exact and sits after "agreed on 67 of 69;".
- **The optional 52-commit sentence of finding 6 was not applied.** This is acceptable. Review 4 marked it optional and said the figure "may be added". The rating record still says the check is not proof that no sonnet or haiku session wrote a row. The 380/322/58 figures are unchanged and hedged.
- **Review 4 file:** it is unchanged since dbf2fcb (empty diff above).

## Check 3: every other added or changed sentence

- **New section *Fourth independent review and the maintainer's decision*:**
  - Review 4's head, model, outcome, the two chosen values, the one material finding, the five non-material findings and "leaves the use of haiku to the maintainer" all match review 4.
  - "This was the third `Corrections required`" is correct. Reviews 1, 2 and 4 returned it, and review 3 returned `Confirmed`.
  - "Findings 1, 2, 4, 5 and 6 and the optional parts of findings 1 and 3 are applied … (commit `88d875f`)" matches `git show --stat 88d875f`. That commit changed `CHANGELOG.md`, the implementation record, the rating record, the generated register, `COD.md`, `REV.md` and the RI context.
  - Its list "the paragraphs in `COD.md` and `REV.md`, the rebuilt register, the rating record, this record and the change log entry" is accurate.
  - "The optional sentence of finding 6 on 52 commits is not applied" is accurate. "No matrix value changes" is accurate.
  - The maintainer's choice of "Fix, then one short check" and what the card said about haiku are the author's unverified statements, and I state that here. They are written as the maintainer's decision, not as repository facts, and I found no overstatement.
- **Work record:**
  - The added comment block matches review 4. It gives head 8e63236, one material finding, five non-material findings, haiku left to the maintainer, and the third `Corrections required`.
  - "The fixes are applied (commit 88d875f); a fifth, short review is requested" is accurate.
  - The `human_decision` addition repeats the card statement, which is unverified.
  - `independent_review = "Review unavailable"` is a non-confirming placeholder.
  - The `[changelog]` and `[synchronization]` blocks are unchanged.
- **Implementation record, *Checks run on this head*:** it still says "Recorded in the work record and the PR after the final commit". That is consistent and makes no claim.

## Check 4: scope

- **`git diff --stat 8e63236 a67a526`:** 9 files.
  - `CHANGELOG.md` (one line)
  - the RI context
  - the implementation record
  - review 4 (new)
  - the rating record
  - the work record
  - the generated register
  - `COD.md`
  - `REV.md`
- **No matrix file, `register.md`, brief, rule, tool or test changed.** The scoped diff is empty.
- **`git diff --stat 52fde9c a67a526`:** 19 files, all within the stated scope. None is under `evidence/` or `protocols/`. The matrix and `register.md` changes in this wider diff come from earlier, reviewed commits, not the last diff.
- **Work record:** `independent_review = "Review unavailable"` is a non-confirming placeholder.

## Check 5: remaining unmarked statements that exactly two raters rated the C1 rows

- **`CHANGELOG.md` line 5** says "Three blind raters" and "The two on models that are not recorded as having written any of the rows agreed on 67 of 69". That is correct.
- **`governance/memory.md` line 29** says "three raters; the two on models not recorded as authors … (sonnet, haiku) agree on 67 of 69". That is correct.
- **Cards:** the other "two blind raters … both" hits are the 2026-12-16 E3 cap rating (COD line 195, REV line 302, rating record of #181) and the HUM-3 and DES cards. They concern other ratings, not the C1 re-rating.
- **One residual in the cards.** See finding 1.
- **Older statements in the rating and implementation records** ("the two raters", "69 of 69", "twelve sessions of record") are covered by the two marker paragraphs, as review 4 recommended.

## Findings

**1. NON-MATERIAL. `COD.md` line 214 still says "For Balepur et al. both raters gave `Moderate`".**

- **Location:** `research/hypotheses/nodes/COD.md` lines 214–217, and the generated `report/appendices/mechanism-hypotheses.md` at the matching lines. The paragraph is the one starting "**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** Every row of".
- **Problem:** this sentence was outside review 4's named locations. After the new sentence in the same paragraph introduces three raters, a reader can take "both raters" as the E6 pair, A and C. C gave `Weak`. As written it is true only for the first two raters, so it reads as ambiguous rather than false.
- **Exact fix (optional, not required for this confirmation):** replace "For Balepur et al. both raters gave `Moderate` on the condition that the row relies on the extension result, the only one with a recorded standard error (total effect 0.038, SE 0.103);" with "For Balepur et al. the first two raters gave `Moderate` on the condition that the row relies on the extension result, the only one with a recorded standard error (total effect 0.038, SE 0.103), and the third rater gave `Weak` on the initial-task reading while stating that the extension reading would derive `Moderate`;". Then run `python3 tools/hypothesis_register.py build` and the RI `build` and `verify`.
- **Why non-material:** no strength, verdict or count is wrong. The sentence is true for the first two raters, and the paragraph's own earlier sentence and the rating record state C's value. I did not read it as a defect that blocks.
- **Consequence for the confirmation:** the Confirmed outcome for a67a526 does not depend on the fix. If the author makes it, that card edit is a new head and needs its own short check. It is not record-only.

No other finding.

## Limits that carry over

- **No originals opened, no network.** E7 `claim_check` was not run.
- **Blindness is assessed from the record.** I did not open `/tmp/rate5`, the sanitized copies or the prompts.
- **One model family.** I am the same model as rater A and as reviews 1 to 4. This is not the model-diversity check of `governance/independent-review.md`. All three raters are Claude models.
- **Rater C's model is outside `research/models.yaml`.** The departure is recorded in the rating record, `CHANGELOG.md` and `governance/memory.md`. The author says the maintainer's card accepted it. I cannot verify that card.
- **The two reviewer-resolved rows** (P-2026-13 and P-2026-14) stay open to maintainer overrule. P-2026-14's value depends on a reading. All A, B and C agree it is `Moderate` if the row relies on the extension result and `Weak` otherwise.
- **The reading questions** left with PR #216 and PR #217 are left to the maintainer.
- **The P-2025-13 conflict-of-interest caveat** carries over. It affects only a `Cannot distinguish` row.
- **The authorship check** (380 commits, 322 with a trailer) is the author's whole-history figure. It is not proof that no sonnet or haiku session wrote a C1 row. Review 4's path-limited check is stronger and is unchanged.
- **This review is not a verification.** It promotes no source and changes no state.
- **The author's statements** about the maintainer's decision cards and the automated review of PR #218 are unverified.

## Outcome

**Confirmed**, for head a67a526 exactly. It relies on reviews 1 to 4 for content the last diff did not touch. Only a record-only commit may follow: this review's record, the work record's `independent_review` value and comments, and the regenerated RI context. Any other change, including the card edit in finding 1, needs a new check.
