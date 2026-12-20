# Issue #208 (company pages): second independent review

**Outcome: `Corrections required`.** One finding is material (R1, a leftover "paid" in the author's trace row T208C-1). Five are non-material (R2 to R6). The first review's material findings (A-F1, A-F2) are corrected in every place it named, except that one trace cell. The fixes are small text edits. They touch no mark, count, design class, state or date.

- Reviewer: `claude-sonnet-5-5` (independent-reviewer role), 2026-12-20. I am the same model as the first reviewer. I am not the author.
- Authors: `claude-opus-5-5` (briefs and checklist changes). `claude-fable-5-2` (corrections, work record, changelog, memory line).
- Reviewed head `63dd9a8`. Previous reviewed head `ab4284a`. Base of the PR `f69fc2a`. Worktree `/tmp/rvcpc`, read-only, `git status` clean.
- I had no access to the author's notes. I read the implementation record, which is written text. Statements about the maintainer's decisions are the author's unverified statements.
- This report carries no user authority.
- Scope: the diff `git diff ab4284a 63dd9a8`, ignoring the two filed review reports and the regenerated repository-intelligence context. For everything else I rely on the first review (part A for D-2026-12 and D-2026-13, and for the unchanged content of the other four; part B for the nine briefs).

## Start-of-work declaration
- Active issue #208, live plan #143. Scope approval is the author's unverified statement.
- Role: independent-reviewer, working read-only under role-scoped reading.
- Flow: Flow A, six objects (D-2026-11 to D-2026-16). Also checklist-only changes to nine `Verified` briefs.
- Evidence review and integration audit are in scope. I did not perform the content synchronisation assessment.
- No substantive-change discussion was triggered by me.
- Reviewer independence: a different model, in a clean session.

## Read in full
- `/tmp/co/common.txt`.
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, and the independent-review and validator-pitfalls skills (supplied in the task text; I used the on-disk independent-review skill).
- `governance/independent-review.md`, `governance/status-model.md`, `governance/evidence-review.md`, `governance/integration-audit.md`.
- The whole *Source strength rubric* section of `governance/hypothesis-evaluation.md`.
- The *Source strength checklist* section of `governance/templates.md` (lines 88 to 112, with its template block).
- Both first-review reports, part A and part B.
- `evidence/documentary/` D-2026-11, D-2026-14, D-2026-15 and D-2026-16, each whole. I did not read D-2026-12 and D-2026-13 in full: the diff does not touch them and I rely on part A for them.
- The whole `## Source strength` section of P-2025-18, P-2026-18, P-2026-20, P-2026-22, P-2026-26 and P-2025-16.
- The `evidence/SOURCES.md` rows of D-2026-11 to D-2026-16 and of those six primary sources.
- The implementation record (whole, including the new last section) and the work record.
- The full diff, including `REFERENCES.md` and the registry.
- I read the `REFERENCES.md` and CHANGELOG/memory passages that cite the six pages. I did not read `REFERENCES.md`, `CHANGELOG.md` or `governance/memory.md` end to end.

## Commands and scripts
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "fresh."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- I did not run the Repository Gate. It is expected to fail only on `independent_review` (`Review unavailable`) until this review is recorded.
- `/tmp/rv2s/fix.py` (`python3 -I`) checks check 1. It normalises whitespace and tests each first-review exact fix as a substring in the new file. All 20 text checks returned OK.
- `/tmp/rv2s/scope.py` (`python3 -I`) checks check 3.
  - It splits each changed primary brief at `## Source strength` and compares the text before and after the section: identical in all six changed primary briefs.
  - Front matter is identical in all six.
  - The sequence of marks (`No concern`, `Minor concern`, `Major concern`, `Not applicable`) inside the section is identical.
  - The "Design class and number of major concerns" bullet is identical after whitespace normalisation.
  - Marks are unchanged in the four documentary briefs, and their front matter is unchanged.
- The registry diff is one row (D-2026-11) removed and one added. No other file changed except as listed below.
- Files changed in the diff: `REFERENCES.md`, `evidence/SOURCES.md`, four documentary briefs, six primary briefs, the implementation record, the work record (`reason` text only), the two review reports and the RI context.
- `python3 -I tools/claim_check.py` (E7) on the two documentary briefs whose quotes changed:
  - D-2026-11 against my text copy `/tmp/rv2/notion/text.txt` (SHA-256 `1c5f22790e36…c1d2a`): 15 quotes found, 0 not found; numbers 0 found, 3 not found (18, 12, 20 = Source ID P-2025-18 and the read date).
  - D-2026-16 against `/tmp/rv2/google/text.txt` (SHA-256 `374b48860cdc…c68e175`): 21 quotes found, 0 not found; numbers 7 found, 1 not found (12 = read date).
  - On the edited primary items (`--sections "Source strength"`, against the page text) every new quote is found. The one quote not found (Li, "Positionality and AI usage disclosure statement") is a paper quote that is not in the Notion page text.
  - I did not re-run E7 on D-2026-14 and D-2026-15: each changed by one sentence without quotes.

## Pages and originals opened (2026-12-20, `curl -sL`, each in its own new directory under `/tmp/rv2/`)
- Notion `https://www.notion.com/product/ai`: HTTP 200, 199,618 bytes, SHA-256 `a6944038…a645b`. This equals the author's size and hash (part A saw different bytes on its fetch; the visible text matches).
- Google `https://cloud.google.com/gemini`: HTTP 200, 360,459 bytes, the author's size. My SHA-256 is `e152201a…ce8a`, not the author's `a1756475…8d56`. Served bytes vary between fetches (part A saw the same). The text and every quote are present.
- arXiv PDFs, text with `pdftotext`:
  - 2509.10652v3: 895,051 bytes, SHA-256 `833ad21d…`.
  - 2608.17177v2: 950,411 bytes, SHA-256 `26462b01…`.
  - 2606.24060v1: 1,950,344 bytes, SHA-256 `ab9c35e2…`.
  - All three equal the author's sizes and hash prefixes.
- Not re-opened: KPMG, Strateegia, Fincons, LogicStar, DORA (`services.google.com`), Collov, Crowdbotics. The Fincons and LogicStar changes are wording only. D-2026-12 and D-2026-13 are untouched, and I rely on part A for them.

## Check 1: first-review exact fixes, compared after whitespace normalisation
Every fix I listed is present as the reviewer wrote it, except where noted.

| Finding | Result |
| --- | --- |
| A-F1, brief "Repository interpretation" paragraph | Identical to the reviewer's text. |
| A-F1, registry D-2026-11 cell | Identical to the reviewer's text. The rest of the cell is unchanged. |
| A-F1, `REFERENCES.md` | Identical. |
| A-F1, P-2025-18 item and checklist wording | See deviation (i). |
| A-F2 | Identical. |
| A-F3, D-2026-16 sentence | Identical up to "…writing and fixing tests", then continues "; and that it sells access to Gemini models through an API". This is acceptable. |
| A-F3, P-2026-20 and P-2026-18 items | The reviewer gave no exact text ("same inference"). The author's wording is accurate. See deviation (ii). |
| A-F4 bullet and "writing code" | Identical. |
| A-F6 | Identical. |
| A-F7, Fincons and LogicStar | Identical. |
| B-1, B-2, B-3 | Identical. |
| B-4 (three places) | Identical. The Xia fix uses single quotes around `No funding statement`, as the reviewer did. |
| B-5, P-2025-18 item | Identical, with straight double quotes. |
| B-5, D-2026-11 bullet | Not applied as the reviewer wrote it. See deviation (iii). |
| B-6, Xia and Pasquale | Identical. |
| B-7 | Identical. |

Judgment of the known deviations:
- **(i) A-F1 extras. Acceptable.** The brief's purpose paragraph, "Method stated", "Objectivity", "Repository locations" and the P-2025-18 item now say "offers" and "plans that include it". This follows the reviewer's instruction to replace "sells" and "paid plans" in the P-2025-18 item and the checklist wording likewise. The P-2025-18 item wording ("offers Notion AI, in a Free trial and in Business and Enterprise plans with monthly credits (the page shows no price), a generative-AI product …") matches the page and the registry cell. Both quotes in it are on the page. The Major objectivity mark does not depend on sale and is unchanged.
- **(ii) A-F3 on the two items. Acceptable.** The page has "Gemini helps your team:" followed by the four labels. "Turn requirements into technical specs", "Run background agents across repositories" and "Write and fix tests before release" are verbatim. "Engineering" is a tab. I opened the page myself.
- **(iii) A-F4 and B-5. Acceptable, non-material.** D-2026-11 carries part A's bullet: "Your Notion Agent can build, edit, and take action" and the banner "Agent can build forms". Both are on the page. The brief omits part B's extra facts: Free plan "Basic forms" and "Basic sites" ("Publish a Notion page to the web"). I see these on the page. They are not about software. The P-2025-18 item carries part B's parenthesis.
- **(iv) Müller sentence not added. Acceptable.** The reviewer marked it optional.
- **(v) T208C-1 reworded to match A-F1. Partly.** See R1.

## Check 2: corrected and added sentences against the page, the briefs and the papers
- **Notion page** (opened). It shows a Free plan with "Trial of Notion AI". It shows a Business plan with 1,500 Standard and 500 Select credits per member per month. FAQ: "Business and Enterprise plans give each workspace member a set amount of Notion AI credits each month." It has "Pricing", "Contact sales" and "Request a demo" links and no price. A footnote reads "your plan and purchase arrangement". The corrected D-2026-11 brief, registry cell, `REFERENCES.md` entry and P-2025-18 item all match this.
- **Sale or price, after the corrections.** No text in the Notion brief, the registry row, `REFERENCES.md` or the P-2025-18 item says "sells", "sold", "paid" or a price for Notion AI. The remaining "sold/sells" words in the brief's "does not establish" list are limits (see R4). The one leftover "paid" is in the record (R1).
- **P-2025-18 judgment is consistent.**
  - The item records that Notion AI is not a tool of the kind studied, so the Notion link does not make the item major.
  - The rule needs the company to sell tools of the kind. The judgment rests on "kind", not on the sale, so correcting "sells" to "offers" does not weaken it.
  - The item no longer states a sale. It is open about Collov AI and gives the condition under which the mark becomes Major.
  - The added "can build, edit, and take action" and "Agent can build forms" are quoted. The author's reading ("pages and forms inside Notion, not software applications") is stated as the author's.
  - The judgment remains a judgment. The page also shows Workers (Beta): "Extend Notion with custom code to build agent tools". The brief records it.
- **D-2026-16 against the page.** The list under "Gemini helps your team:" in the Engineering tab, the plans with prices ($20, $100, $30, $0 seat fee), "Buy Team Premium" and the footnote about online purchase are present. "Google sells … through Google Cloud plans with listed prices" is supported.
- **Papers.**
  - 2509.10652v3 §3 (method) and §5.5 (study limitations): neither addresses how enthusiasm, role or employer influences were handled. B-1 is confirmed. §3 does name Cursor, Replit, Bolt, V0 and Lovable, and the Table 1 and §3.1 text names Figma Make. 22 selected from 50 responses is as stated.
  - 2608.17177v2 §5.3.1: "78.9% [70.0%, 86.7%]", "Fisher's exact test p = 3.62 × 10^−14, Phi coefficient φ = 0.35", 54.9% (151/275) and 19.4% (34/175) are present. §6 (Threats to Validity): construct, internal and external validity, with no discussion of bug difficulty against contract coverage. B-2 and the changed B-4 text are confirmed.
  - 2606.24060v1: I found no data-availability, funding or conflict statement. The B-3 text is confirmed.
- **Check 3 (by script, against `ab4284a`).** Outside `## Source strength`, no primary brief changed. No mark, count, design class, state or date changed. The documentary briefs changed only where the findings point:
  - Notion: purpose, content bullet, repository interpretation, checklist wording, locations.
  - Google: interpretation sentence and integration-audit sentence.
  - Fincons and LogicStar: one sentence each in the checklist.
  - The registry changed one row. `REFERENCES.md` changed one line. The work record changed its `reason` text.

## Check 4: the implementation record's new section, and CHANGELOG / memory
- **New section "First independent review and corrections (2026-12-20)": mostly accurate.**
  - The outcomes and counts are right: part A `Corrections required` with two material findings; part B `Confirmed` with seven non-material findings.
  - "No mark, count or design class changed" is true (script).
  - The row "A-F1 … trace T208C-1" overstates: the "Exact source result" cell of T208C-1 still says "paid" (R1).
  - The sentence "applied … with the reviewers' texts" overstates slightly. The row for B-5 does not say that part B's D-2026-11 bullet was replaced by part A's, and the A-F3 row does not say that the item wording is the author's (R5).
- **Reworded paragraph "No matrix row strength changes": accurate.** It matches part B's table: all rows `Weak`.
  - It lists P-2026-18 under "the five raised sources", but P-2026-18's mark did not change (Major to Major). That is harmless, because the list is the reviewer's own text and the claim stays true.
- **`CHANGELOG.md` and `governance/memory.md`, unchanged in this diff: still accurate.**
  - "Each supports only what the company offers or sells" is true. The checklist marks, "No finding, state, matrix row or verdict changes", and the memory line (up to Major for five briefs, down to Minor for three) all hold.
  - The work record's `primary_flow` and changelog `reason` ("nine") are accurate.

## Check 5: same-PR final verification (`governance/status-model.md`) for D-2026-11 to D-2026-16
- The conditions that depend on review, with A-F1 and A-F2 corrected:
  - Condition 1 (every correction in the head). Not met: R1 is open in the record.
  - Condition 2 (the head carries `Verified`, 2026-12-20, a new `verification_id` and front matter `Confirmed`; review confirms that head on 2026-12-20). Not met: my outcome is `Corrections required`.
- Conditions 3 and 4 (the head up to date with `main` when confirmed, only a record-only commit afterwards, and a merge commit) are the caller's. I cannot see `main` or PR #213 and PR #215 from here.
- **My outcome does not cover the proposed `Verified` / 2026-12-20 state for any of the six sources.**
- Once R1 is applied, no other substantive defect remains in my scope. The six sources' text is then consistent with the pages and with the validators. I could then confirm all six, relying on part A for D-2026-12, D-2026-13 and the unchanged content of D-2026-14 to D-2026-16.
- Applying any fix changes the reviewed head. Either a delta-only repeat review is needed, or all fixes must be confined to the record-only commit.
- This is the second `Corrections required` on this change. Under `governance/independent-review.md` (round limit, #163 M9), the author does not start a third round alone: the maintainer decides how to proceed.
- Limits: `main` and the PRs unseen; the DORA report and the KPMG AI pages unopened; the nine briefs' matrix rows not re-rated (E6 is for the owning cluster); every statement about the maintainer's decisions is unverified.

## Findings

**R1 (material). The trace row T208C-1 still says Notion AI is "offered in paid plans".**
- File: `governance/reviews/issue-208-2026-12-20-company-pages-implementation.md`, line 174, last-but-two cell ("Exact source result").
- Problem: "paid" is not on the page. First-review finding F1 listed this trace row. The author's record says the row was reworded to match A-F1, but only the first cell changed. The trace is the audit record on which `Verified` rests.
- Fix: replace "D-2026-11: both quotes on the page; Notion AI offered in paid plans; no mention of writing software code, apps or prototypes" with "D-2026-11: both quotes on the page; Notion AI offered in a Free trial and in Business and Enterprise plans with monthly credits, no price on the page; no mention of Notion AI writing software code, apps or prototypes".

**R2 (non-material). The trace rows T208C-8 and T208C-9, and the table row for P-2026-20, repeat the old A-F3 inference.**
- File: the same record, line 181 (T208C-8) and line 182 (T208C-9), and line 237 (the P-2026-20 row).
- Problem: the items now attribute the list to the heading "Gemini helps your team:", not to Antigravity. The trace still says "Antigravity uses include …". T208C-9 does not say the quote is from that list.
- Fix, T208C-8: "In the Engineering tab, a list headed "Gemini helps your team:" names "Turn requirements into technical specs" and "Run background agents across repositories"".
- Fix, T208C-9: "Google sells Gemini API access and Antigravity; in the same tab the list headed "Gemini helps your team:" names "Write and fix tests before release"; the page names Gemini 4 models, not Gemini 3 Flash".
- Fix, line 237: replace "Antigravity "Turn requirements into technical specs" (D-2026-16)" with "Antigravity; the Engineering-tab list names "Turn requirements into technical specs" (D-2026-16)".

**R3 (non-material). The record still says "sells" for all six pages.**
- File: the same record, lines 221 to 227 ("Source strength marks of the new briefs"): "objectivity and conflict of interest `Major concern` (the producer sells the product the page promotes)".
- Problem: after A-F1 and A-F7 only the Google and KPMG briefs say "sells". The briefs for Notion, Fincons and LogicStar say "offers". The KPMG brief (`2026-kpmg-korea-consulting-services-page.md` line 155, "The producer sells the services…") has the same issue as A-F7 (no price on the page). Part A did not raise it. It is untouched by this diff.
- Fix, record: "the producer offers or sells the product, service or platform the page promotes".
- Optional fix, KPMG brief line 155: "The producer offers the services the page promotes."

**R4 (non-material). The Notion brief's "does not establish" bullet still presupposes a sale.**
- File: `evidence/documentary/2026-notion-ai-product-page.md` lines 107 to 109: "What Notion Labs sold when the P-2025-18 interviews were held (May to June 2025) or when the paper was written".
- Fix: "What Notion Labs offered when the P-2025-18 interviews were held (May to June 2025) or when the paper was written: the page is undated and read only on 2026-12-20."
- Leave the next bullet ("sells, or does not sell"): it is a hedged limit.

**R5 (non-material). The new record section says the findings were applied "with the reviewers' texts".**
- File: the same record, the new section.
- Problem: deviations (i) to (iii) above are partly not stated. The B-5 row says nothing about part B's D-2026-11 bullet (not applied). The A-F3 row does not say the items' wording is the author's. The A-F1 row does list the extras.
- Fix: add after the table: "Deviations from the reviewers' texts: for B-5 the D-2026-11 bullet is part A's, without the Free-plan "Basic forms" and "Basic sites"; the A-F3 wording in the P-2026-20 and P-2026-18 items is the author's; the A-F1 extras are listed above."
- Related: the E7 table of this record, line 134, says D-2026-11 has 13 quotes found. After the corrections my run gives 15 found, 0 not found. Fix: "15 found, 0 not found (re-run on the corrected brief)".

**R6 (non-material). The bibliography and documentary index say "no coding or prototyping product on the page" for Notion.**
- File: `REFERENCES.md` line 412 and `evidence/documentary/README.md` line 54. The `evidence/SOURCES.md` D-2026-11 cell says "does not say it writes software code or builds applications or prototypes", which is accurate.
- Problem: the phrase is broader than the brief. The page lists Workers (Beta), "custom code to build agent tools", and the Agent can "build forms".
- Fix: replace "no coding or prototyping product on the page" with "the page does not say that Notion AI writes software code or builds applications or prototypes" in both files.

**Observation, not a finding (for the caller).** The six briefs name `governance/reviews/issue-208-2026-12-20-company-pages-review.md` as the planned review record, and their `verification_id` is `issue-208-2026-12-20-company-pages-review`. The filed first-review records are `…-review-part-a.md` and `…-review-part-b.md`. A confirming record must be filed under the stem the `verification_id` names. Otherwise the front matter would need a new commit and a repeat review.

## Per-source table
Marks and counts are unchanged. All six have one major concern, in objectivity.

| Source | Check against the page and brief | Changed text | Result |
| --- | --- | --- | --- |
| D-2026-11 Notion | Opened; 15/0 quotes (E7); text equals the author's fetch | Purpose, content, interpretation, checklist, locations, registry cell, `REFERENCES.md` | A-F1 and A-F4 applied. R1, R4 and R6 open. The page matches. |
| D-2026-12 KPMG | Not touched by the diff | None | Rely on part A. R3 optional. |
| D-2026-13 Strateegia | Not touched by the diff | None | Rely on part A. |
| D-2026-14 Fincons | Wording only; not re-opened | One checklist sentence | A-F7 applied. |
| D-2026-15 LogicStar | Wording only; not re-opened | One checklist sentence | A-F7 applied. |
| D-2026-16 Google | Opened; 21/0 quotes (E7) | Interpretation, integration-audit search statement | A-F2 and A-F3 applied. Page matches. The F2 list is complete: my `git grep` found no further unsourced "Google sells" in `evidence/` or `research/` beyond the five places named. |

**Primary briefs changed.** I checked each changed sentence against the page and the paper, as set out in checks 1 to 3.

| Brief | Changed text | Result |
| --- | --- | --- |
| P-2025-18 | B-1, B-5, A-F1 wording | Applied; page and §3 and §5.5 confirm. |
| P-2026-18 | B-2, B-4, A-F3 wording | Applied; §5.3.1 and §6 confirm. |
| P-2026-20 | A-F3 wording | Applied; page confirms. |
| P-2026-22 | B-3 | Applied; paper confirms. |
| P-2026-26 | B-4, B-6 | Applied. |
| P-2025-16 | B-4, B-6 | Applied. |

## Outcome
**`Corrections required`.** The one material defect (R1) is a single replacement in the implementation record. R2 to R6 are non-material. The caller chose "fix, then one short check". After R1 is applied, a delta-only repeat check of the changed lines would suffice. It would also need to cover R2 to R6 if they are applied, and the new head must still satisfy conditions 2 and 3 of the same-PR rule. As above, the maintainer decides the next step after this second `Corrections required`.

Key paths: `/tmp/rvcpc` (worktree), `/tmp/rv2/` (my downloads and text copies), `/tmp/rv2s/fix.py`, `/tmp/rv2s/scope.py`, `/tmp/rv2s/txt.py` (my scripts).
