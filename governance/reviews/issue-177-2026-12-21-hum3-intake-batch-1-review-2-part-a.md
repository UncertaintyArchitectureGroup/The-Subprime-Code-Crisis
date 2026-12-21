# Issue #177 AC-6, HUM-3 intake batch 1: independent review 2, part A (P-2026-31, P-2026-34)

- Reviewer model ID: `claude-sonnet-5-5` (Sonnet 5.5), role `independent-reviewer`. I am not `claude-opus-5-5` (wrote the briefs) or `claude-fable-5-2` (registry, index, bibliography, changelog, implementation record, corrections).
- Date: 2026-12-21. Reviewed head: `101505d`. Base: `80db487`. Corrections reviewed: `git diff 0a29fb6 101505d`.
- I have not seen the author's notes, only the filed review 1 report. Statements about the maintainer's decisions, such as the "Сам відсорту…" approval and the AC-4 acceptance, are the author's unverified statements. I could not verify them, and no finding depends on them.
- This report carries no user authority and assigns no verdict on HUM-3.

## Outcome: Confirmed

Every material finding of review 1, part A (M1 to M5) is resolved, and I found no new material defect. I list non-material observations with exact replacement text. They need not hold back confirmation.

## Start-of-work declaration (role-scoped reading, `AGENTS.md` *Agent roles and harness*)

- Active issue and plan: #177 (HUM-3), AC-6; live plan #143. Scope approval is as stated in the implementation record and is not verified by me.
- Role: `independent-reviewer`.
- Selected flow under review: Flow A (add source). Evidence review and integration audit apply. Review 2 is a delta review.
- Files in scope:
  - `evidence/primary/2026-ai-reviewer-maintenance-burden.md` and `evidence/primary/2026-fang-conversation-to-contribution.md`;
  - their rows in `evidence/SOURCES.md`, entries in `evidence/primary/README.md` and `REFERENCES.md`, and the `CHANGELOG.md` entry;
  - the statements about them in the implementation record.
- Source IDs: P-2026-31 and P-2026-34.
- Content synchronization assessment: required, and not mine to waive. The gate was not run, as instructed.
- Independent reviewer available: yes (me, a different model, a clean session).
- Substantive-change discussion potentially required: not by part A.

## What I read in full, from disk

All mandatory items were read from the first line to the last, except the two items named below that the brief scopes to sections.

- `AGENTS.md` (511 lines, first), `DOCTRINE.md`, `GLOSSARY.md` (379 lines), `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, and the three skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- `governance/templates.md` lines 1–135. This covers the start-of-work declaration, the claim-to-source trace and the whole *Source strength checklist*.
  - The "evidence brief standard" is in `evidence/README.md`, which I read in full. `templates.md` has no separate section of that name.
- `governance/hypothesis-evaluation.md` lines 454–603: the whole *Source strength rubric* with its *Concerns* and *Caps* paragraphs, and the derivation rules. I did not read the rest of the file, as the brief limits it.
- `research/hypotheses/HUM-3/card.md` (359 lines).
- The implementation record (242 lines) and the review 1 part A report (292 lines).
- Both briefs, whole (576 and 609 lines).
- The correction diffs (`--stat`, then the hunks of my part).
- In the originals, every passage, table and figure that a corrected or added sentence rests on, read around each:
  - P-2026-34: §III-B (adoption-month exclusion), §IV-A1 (page 6), §IV-B1 to B4 (pages 7 and 8), §V (page 9), §VI, the conclusion (pages 10 and 11). I rendered Figure 3 (page 7) and Table II (page 9).
  - P-2026-31: §4.1, §4.2, Table 1, Tables 2 to 5 and the surrounding text. I rendered page 16 (Figure 5 and Table 4).
- Not read: the full text of the originals beyond those passages, the reference lists, the P-2026-31 Figures 1 and 2, the P-2026-34 Figures 1 and 2, and the ICIS proceedings page and replication packages for either source.

## Originals opened

Fetched by me with `curl -sL`, one try each, into new empty directories `/tmp/rv2A_o31` and `/tmp/rv2A_o34`. No proxy refusal occurred.

| Source | URL | Result |
| --- | --- | --- |
| P-2026-31 PDF | https://arxiv.org/pdf/2611.22793v1 | sha256 `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d`, 650,037 bytes. Same as the implementation record. |
| P-2026-34 PDF | https://arxiv.org/pdf/2607.05677v1 | sha256 `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943`. Same as the implementation record. |
| Abstract pages | https://arxiv.org/abs/2611.22793 and https://arxiv.org/abs/2607.05677 | Titles, authors ("Tunc, Murat M."), dates (2026/11/17 and 2026/07/06) and comments agree with the briefs. Only [v1] is listed on each page. |

Text copies are in `/tmp/rv2A_s`, outside the repository:

- `p31.txt` (`pdftotext -layout`): sha256 `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536`, equal to the record.
- `p34def.txt` (`pdftotext`, default mode): sha256 `ebcd0de2da83aeeedca16ebdd1240b5eec0ce72c16249c037b5b506ec39db743`, equal to the record. Poppler 24.02.0.
- `-raw` mode of P-2026-34 gives sha256 `3e0fc474…`, a different text with the same counts. Use the default mode to reproduce the record's hash.

## Commands and results

| Command (copy of the worktree at `/tmp/rv2A_copy`) | Result |
| --- | --- |
| `python3 tools/claim_check.py evidence/primary/2026-ai-reviewer-maintenance-burden.md --source /tmp/rv2A_s/p31.txt` | Quotes 50 found, 0 not found. Numbers 225 found, 20 not found. This equals the author's post-correction count. The 20 are the Figure 5 and 6 readings. |
| `python3 tools/claim_check.py evidence/primary/2026-fang-conversation-to-contribution.md --source /tmp/rv2A_s/p34def.txt` | Quotes 65 found, 0 not found. Numbers 222 found, 14 not found. This equals the author's count. The 14 are 12 Figure 3 readings, −13.2% (the paper's "decreased by 13.2%" with a sign) and 181 (the issue number #181). |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "context is fresh" |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests OK |
| Repository Gate | not run, as instructed |

Recomputations, by inline Python (no file kept):

- All five derived intervals of P-2026-31, from b ± 1.96·SE then e^x − 1:

| Result | Interval |
| --- | --- |
| Pull requests reviewed | 2.88% to 18.48% |
| Review comments | 5.61% to 23.05% (23.1%) |
| Human pull requests reviewed | 0.65% to 16.36% |
| Bot-authored | 2.39% to 8.59% (2.4% to 8.6%) |
| Human additions | −23.78% to −3.19% |

  All five match the corrected brief.
- Also correct: 689 + 1,902 = 2,591; 2,591 × 24 = 62,184; 0.089 × 62,184 = 5,534; −0.073 and 0.090; the z-ratios and p-values (0.92 and 0.36; 2.28 and 0.022; 3.10 and 0.002; 6.0); the Figure 4 sum of 714.
- Every numeric token of the P-2026-34 registry row occurs in the original. For P-2026-31, the only one not found is 2,591, which is derived.
- The registry text for P-2026-31 agrees with the rendered Figure 5a. Month 11 is clearly below zero, month 10 reaches about zero, and months 7 to 9 include zero.

## 1. Review 1 findings, one by one

| ID | Fix applied? | My judgment |
| --- | --- | --- |
| M1 (ALT-3 and ALT-5 `Supports`) | Applied with the reviewer's text. It is in the two table rows (lines 396–397), the comparison paragraph (lines 407–411) and item 10 (lines 575–576), all identical to the proposal. | Resolved. The numbers in the new rows are right: 5.1 to 6.3; 29.6% to 19.2%; medians 0; the ITS statement; the unit not stated (§III-B5 and Table II). Decision 5 of the implementation record was updated. |
| M2 (churn trend listed as "Against"; 7.1% omitted) | Applied with a difference, in the part 1 cell (line 387) and *Repository interpretation* (lines 359–363). The rest of the reviewer's text is used as given. | Resolved. I accept the difference; see below. |
| M3 (selection mark) | Applied with the reviewer's text. Selection is now `Major concern` (lines 432–440) and the counts follow (lines 489–497). | Resolved. Recount against the marks: before/after 3 (selection, confounding, measurement; precision is Minor); ITS 4; reviewers and commenters 4; churn 3; survey 2. Each equals the number of Major marks in the same checklist. |
| M4 (three intervals) | Applied. | Resolved; recomputed above. |
| M5 (conclusion locator) | Applied ("pages 10 and 11"). | Resolved. The conclusion begins on PDF page 10, and "projects generally gained contributors" is on page 10. "code quality/merge rates held steady" is on page 11. |
| N1 (registry, human series) | Applied with the reviewer's text. | Resolved. Consistent with Figure 5a (rendered by me). |
| N2 (bibliography heading) | Applied with the reviewer's text. | Resolved. |
| N3 ("Tunc") | Applied in the brief title, registry, index, bibliography and changelog. | Resolved. The arXiv metadata reads "Tunc, Murat M.". The remaining "Tunç" occurrences are in the pre-existing Flow E candidate JSON records, not in uses. |
| N4 (Table II, validation cohort) | Applied with the reviewer's text (lines 249–251). | Resolved. I rendered Table II: contributor concentration is ↘* in the main cohort and ✗ in the validation cohort. |
| N5 (throughput qualifier) | Applied with the reviewer's text (lines 375–377). | Resolved. Table 1 reads "Number of PRs reviewed". See observation O4. |
| N6 (state wording) | Not changed. The record says the placeholder is replaced by the repeat review's outcome. | Accepted. See section 4. |
| N7 (transparency) | Not changed. The record says the brief already states that the package "could not be inspected". | Accepted. The mark text at lines 481–485 contains "so it could not be inspected". |

### Reason stated for the one fix applied with a difference (M2)

- The reviewer wrote that "the adoption-month peak of Figure 3 lies in the period before". The implementation record replaces this with "the adoption month, where Figure 3 peaks, is excluded from that comparison".
- The record's reason is true. The paper says the adoption month is "coded as relative month 0 and excluded from pre/post comparisons to avoid transition-period effects" (§III-B, RQ1-1). It says the commit comparison used repository-month rates "excluding the adoption month to avoid transition-period effects" (§IV-B1, page 7).
- I rendered Figure 3. Its main-cohort peak is about 37 at relative month 0.
- The resulting text is supported by the original, and it is more exact than the reviewer's text.
- The other statements in the same cell also match the original: churn +7.1% per relative month (p = .007) and −13.2% per month (p = .002), both within the post-adoption period; the 19.2 to 7.7 commit comparison.
- Accepted.

## 2. Added or changed sentences, numbers, marks and locators

I checked each of the following against the original:

- the part 1 cell: all numbers and page locators;
- the ALT-3 and ALT-5 rows;
- the comparison paragraph;
- the *Repository interpretation* paragraph;
- the Selection mark text and the counts of major concerns;
- the added Table II sentence;
- the conclusion locator;
- the three derived intervals and the N5 insertion in P-2026-31;
- the registry row, bibliography heading and index entries.

No direction, mark, number or locator is unsupported. I found no material defect in the reviewer-proposed texts. Directions after the corrections:

- ALT-3: `Cannot distinguish (indirect)`.
- ALT-5: `Cannot distinguish (indirect)`.
- Part 1: `Cannot distinguish (indirect)`.
- Both briefs' other directions are unchanged.

The rubric's *Concerns* paragraph and *Several results* bullet are followed. Selection is now one mark. Design, confounding and precision are per result. The conflict-of-interest marks are `Minor concern` with "not stated", where looked and the product and judgment all recorded.

## 3. Consistency after the corrections

- I searched for old wording across the briefs, registry, index, bibliography, changelog and implementation record. These strings are gone: "Tunç" (outside the discovery records), "23.0%", "2.2% to 8.7%", "−24.0%", "opposite direction for content", "more specifically than the premise" and "support is kept".
- The only remaining "Supports (indirect…" text is in the implementation record, decision 5 (line 153). It correctly describes the first draft ("As first written…").
- The registry row for P-2026-34 now says the churn fall is "within the period after adoption". This agrees with the brief.
- The counts of major concerns equal the marks, as shown for M3.
- Residual non-material inconsistencies are O1 to O3, O7 and O8 below.

## 4. States

- Both briefs: `evidence_review = "Reviewed brief"`, `integration_audit = "In progress"`, `last_verified = "—"`, no `verification_id`. The registry rows agree.
- This is the allowed Flow A state under `governance/status-model.md`, and `Verified` is not proposed.
- Front matter says `independent_review = "Corrections required"`. This is now the real outcome of review 1.
- The state paragraph and the *Independent review* section of each brief record review 1 accurately: reviewer model, head `0a29fb6`, outcome, record link.
- The status model governs only the evidence-review and integration-audit states, and the validator accepts the four outcomes. The wording is allowed. See O7 for one imprecision.
- After this review, the author should set the front-matter value from the final outcome of the repeat review once part B has also returned. The briefs now say "The repeat review is recorded in the work record of this change", and no work record exists yet.

## Findings

### Material findings: none.

### Non-material observations, with exact replacements

**O1. P-2026-34 brief, line 394 (ALT-1 row): "bug/fix counts did not rise" is one-sided.** The paper gives a mean fall (17.3 to 16.1) and a median rise (0.0 to 2.0, p < .001). The brief's own line 255 records both. The direction is unaffected.
- Present text: `and bug/fix counts did not rise (§IV-B2 to B4)`
- Replace with: `and mean bug/fix commit counts did not rise (17.3 to 16.1; the median rose from 0.0 to 2.0; §IV-B2 to B4)`

**O2. P-2026-34 brief, lines 405–406 (comparison paragraph): the churn finding is listed with no within-period qualifier and without the companion result.** This is the same issue that M2 corrected in the part 1 cell and in *Repository interpretation*.
- Present text: `falling source-code churn in AI-related commits, no detected change`
- Replace with: `source-code churn of AI-related commits falling month by month within the post-adoption period (total churn rising), no detected change`

**O3. `evidence/SOURCES.md`, row P-2026-34, same issue.**
- Present text: `source-code churn of AI-related commits fell 13.2% per month within the period after adoption.`
- Replace with: `source-code churn of AI-related commits fell 13.2% per month and their total churn rose 7.1% per month, both within the period after adoption.`
- Rebuild RI after the edit.

**O4. P-2026-31 brief, lines 293–295 (*Repository interpretation*).** The N5 qualifier was added only in the HUM-3 section. "Counts per receiver therefore rise" still treats the reviewed count as load.
- Present text: `Counts per receiver therefore rise, but content per receiver is not computed,`
- Replace with: `Counts of pull requests reviewed and of comments per pull request per maintainer therefore rise (throughput counts, not arrivals), but content per receiver is not computed,`

**O5. P-2026-34 brief, line 396 (ALT-3 row).** The authors' "reallocation of effort" sentence (§IV-B3) is about issues and pull requests. It does not mention commits.
- Present text: `and in commits, which the authors read as "a reallocation`
- Replace with: `and in commits; for issues and pull requests the authors read this as "a reallocation`

**O6. P-2026-34 brief, lines 433–435 (Selection).** The checklist is the input to the blind rating (E6), and a mark is "taken from what the brief records". A cross-reference to another brief makes this checklist depend on a second document.
- Present text: `the sample is a narrow group (the ground on which self-selected adoption is marked Major in P-2026-31);`
- Replace with: `the sample is a narrow group;`

**O7. Both briefs' state paragraph and *Independent review* section: "its findings are applied in this text".** N6 and N7 were not changed, and M2 was applied with a difference. The record lists these.
- Replace with: `its findings are applied in this text, except those that the batch 1 implementation record lists as not changed;`

**O8. Implementation record.**
- Lines 87 and 90: the E7 table still shows the pre-correction counts (224 for P-2026-31, 221 for P-2026-34). The corrected counts (225 and 222) are given at lines 222–227. Add "(before the corrections of review 1; see below)" to the table heading line 85.
- Lines 135–137, decision 1: "each brief says so" is now stale. Replace with `each brief said so before review 1`.

**O9. Hash note.** The record's text-copy hash for P-2026-34 (`ebcd0de2…`) is the default `pdftotext` mode, not `-raw`. Neither affects any result. Name the mode in the record if desired.

## Sample of other uses that I checked (about one in five)

- P-2026-31:
  - Tables 2, 3, 4 and 5 values and marks.
  - §4.1 and §4.2 sample and treatment statements.
  - Footnote 6.
  - The Figure 5a and 5b readings, including the month −1 lead, months 7 to 11 and the bot-series range.
  - The Table 5 and Table 6 standard errors and hazard ratios.
  - The Table 1 definitions.
  - Registry row numbers (3,937; 689/1,902 via 2,591; 10%; 14%; −14.1%; 1.042; 0.785).
  - The bibliography and index entries.
- P-2026-34:
  - The funnel (1,356 / 1,287 / 47 / 1,240 / 632 / 608).
  - §IV-B1 to B4 numbers and locators, including 19.2 to 7.7, 5.1 to 6.3, 4.1 to 3.9, 70.4% to 80.8%, 10.5 to 29.4 days and 1.7 to 2.1.
  - The 17.3, 16.1, 0.0 and 2.0 bug/fix counts.
  - §V-1 (90% created in 2025 or later).
  - Table II marks.
  - Registry, bibliography and index numbers.
  - The independence of the brief's rival and ALT judgments in unchanged rows (ALT-1, ALT-2, ALT-6b), which are not contradicted by the original, apart from the wording in O1.
- No defect that extends the check.

## Limits

- I did not open the ICIS proceedings page for P-2026-31 or any replication package. Neither did the brief, so the peer-review status stays "not established".
- I did not read the whole text of both originals again. I read the passages that the corrected or added text rests on, plus the sampled uses.
- I did not run the Repository Gate or review part B (P-2026-32, P-2026-33) or the CHANGELOG sentences about them.
- I did not verify the maintainer approvals quoted in the implementation record.
- The review is a delta review. The strength marks that the corrections did not touch (for example the P-2026-31 checklist) were not re-derived, beyond what the sample covered.

## Outcome: Confirmed

For part A (P-2026-31, P-2026-34), at head `101505d`, the corrections of review 1 are in place and I found no new material defect. This does not verify, merge or confirm anything beyond part A. It sets no `Verified` state. Part B's outcome is separate.

Files reviewed (absolute paths):
- `/tmp/rv177i2/evidence/primary/2026-ai-reviewer-maintenance-burden.md`
- `/tmp/rv177i2/evidence/primary/2026-fang-conversation-to-contribution.md`
- `/tmp/rv177i2/evidence/SOURCES.md`
- `/tmp/rv177i2/evidence/primary/README.md`
- `/tmp/rv177i2/REFERENCES.md`
- `/tmp/rv177i2/CHANGELOG.md`
- `/tmp/rv177i2/governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-implementation.md`
- `/tmp/rv177i2/governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-1-part-a.md`
