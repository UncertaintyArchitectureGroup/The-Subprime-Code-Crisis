# Issue #177 AC-6, HUM-3 intake batch 1: independent review 2, part B (P-2026-32, P-2026-33)

- Reviewer model ID: `claude-sonnet-5-5` (Sonnet 5.5). I am neither claude-opus-5-5 (brief authors) nor claude-fable-5-2 (registration and corrections).
- Date: 2026-12-21. Reviewed head: `101505d`. Base: `80db487`. Worktree: `/tmp/rv177i2`, read-only. Commands ran in a copy at `/tmp/rv2B_copy`.
- Author's notes: I had none. I read review 1 part B only as a filed report. Statements about the maintainer's decisions come from the author's record, and I cannot verify them.

## Outcome: Corrections required

I found one material defect and four non-material ones. All review 1 findings for part B were applied. The material defect is in text the review 1 fix left behind in the P-2026-33 brief.

## Start-of-work declaration (role-scoped)

- Role: `independent-reviewer`. Active issue and plan: #177 (HUM-3), AC-6; #143. Maintainer approval of scope: not verified by me.
- Flow: Flow A, intake batch 1, repeat review (delta), part B only.
- Files in scope: the two briefs, their rows and entries in `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md` and `CHANGELOG.md`, and the statements about them in the implementation record.
- Source IDs: P-2026-32 and P-2026-33. Both evidence review and integration audit apply. I am the independent reviewer. I assign no verdict on the hypothesis.

## What I read in full

I read these from the first line to the last:
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md` and `integration-audit.md`.
- `research/hypotheses/HUM-3/card.md`.
- The implementation record and the review 1 part B report.
- Both briefs, whole.
- `git diff 0a29fb6 101505d` for every part B file: both briefs, SOURCES, the primary README, REFERENCES, CHANGELOG and the implementation record.

I read only the named parts of two files, as the task allowed:
- `governance/templates.md`: the *Source strength checklist* (lines 88 to 112).
- `governance/hypothesis-evaluation.md`: the *Source strength rubric*, with *Concerns*, derivation and *Caps* (lines 454 to 599).

The `templates.md` selection was not the "evidence brief standard". That standard lives in `evidence/README.md`, which I read whole.

From the originals I read around each passage a correction rests on:
- P-2026-32: Figure 1 page rendered at 200 dpi, plus Table 1, Table 4 and Table 5 and the control and review counts via text search.
- P-2026-33: the author list, affiliation line and the absence of any funding or conflict statement (text search for fund, conflict and acknowledg).

I did not re-read the full body of either original. This is a delta review, and the number, quote and locator checks are covered by `claim_check`.

## Originals opened

| Original | Result |
| --- | --- |
| P-2026-32 PDF (DROPS URL, `curl -sL`, one try) | sha256 `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f`, matches the record. `pdftotext -layout` text sha256 `b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926`, matches. |
| P-2026-32 landing page (doi.org) | Fetched. I did not re-read it, because review 1 confirmed the date and licence. |
| P-2026-33 PDF (`arxiv.org/pdf/2605.30208v2`) | sha256 `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153`, matches. Plain `pdftotext` text sha256 `9f335d21690360384bff90435dd2e6bafb64adef34b3e4bc11f6e3f58844e244`, matches. |
| P-2026-33 abstract page | Fetched. Not re-read. |
| Channel Insider press report (P-2026-33) | **Refused by the proxy (HTTP 403). Not worked around. Unopened, so unresolved.** |
| Tampere MAISA page, Zenodo package, Meta product page | Not opened, because review 1 had the same refusals and I did not probe other hosts. Unresolved. |

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -I tools/claim_check.py <P-2026-32 brief> --source p32.txt` | Sections read: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity. Text SHA-256 `b9b37a15…3926`. **Quotes 49 found, 0 not found. Numbers 234 found, 10 not found.** This equals the author's counts. The 10 are all Figure 1 readings (95%, 0.8, −4, 1.3, −2, 1.2, −3, 0.7, 0.85, 1.2). |
| Same, P-2026-33 brief, `p33.txt` | Same sections. Text SHA-256 `9f335d21…e244`. **Quotes 71 found, 0 not found. Numbers 127 found, 6 not found.** This equals the author's post-correction counts. The 6 are 151 and 121 (Figure 1b), 85% and 68% (Figure 1d), 300 (rendering resolution) and 62% (derived). |
| `python3 -m tools.repository_validator` (copy) | passed |
| `python3 -m tools.evidence_state_check` (copy) | passed |
| RI `verify` (copy) | "context is fresh" |
| `python3 -m unittest discover -s tests -p 'test_*.py'` (copy) | 298 tests, OK |
| Repository Gate | not run, as instructed |
| Script (`python3 -c`): 7168/47468 = 0.1510; 6/10 = 0.6 | 15% is correct and so is the Table 5 count of six |

Figure check for N3: the PR Size panel of Figure 1 (p. 67:5, rendered) shows the treatment series from about 0.85 to about 1.2, with about 1.15 to 1.2 at months −4 and −3. The corrected "0.85 and 1.2" is supported.

## Review 1 findings (part B) and their state

| # | Review 1 finding | State | Judgment |
| --- | --- | --- | --- |
| F1 (material) | P-2026-32, ALT-5 `Supports` is stronger than the original supports | Applied, with a stated difference in the table row | The Direction cell and the finding text match the reviewer's text. The comparison paragraph matches the reviewer's replacement, and I confirmed it by diff. The record's difference (the row's old first sentence was dropped because the new text restates it) is true and acceptable. The rest of the paragraph was only reflowed. Decision 5 of the record was aligned. See observation O1. |
| F2 (material) | P-2026-33, conflict of interest `Major concern` rests on an unopened press report | Applied with the reviewer's text. A remainder is not resolved (see M1). | The mark is now `Minor concern`, with the reviewer's paragraph word for word. The major-concern counts are 5 / 4 (precision minor) / 5 / 5, and they equal the marks in the checklist. I recounted them: selection, confounding, measurement, precision (motivation, Table 5 and Table 6 only) and transparency. All results stay `Weak` under either mark. I accept `Minor concern` as consistent with the rubric. The paper has no funding or conflict statement and names no product sold. The press report is unopened by both reviewers, and by me, because the host is refused. |
| N1 | P-2026-33, prediction 1 label | Applied | Now `Not applicable (not measured)`. |
| N2 | P-2026-32, conflict-of-interest mark | Not changed, with a reason | The reviewer allowed either mark. `Minor concern` is kept, and no count changes. I accept this. The Tampere page remains unopened by either reviewer, so the company-partner statement is unresolved. |
| N3 | Figure 1 range | Applied | "0.85 and 1.2", confirmed against the rendered figure. |
| N4 | "a seventh" | Applied | "about 15% of the treatment's", confirmed (15.1%). |
| N5 | "all authors are Meta employees" | Applied in the registry row, the primary index entry and `REFERENCES.md`, plus the E3 paragraph | All say "all 31 authors list only Meta as their affiliation". I confirmed 31 authors and the sole affiliation "Meta" in the original. The CHANGELOG entry never carried the old wording, so nothing was needed there. |
| N6 | Registry row P-2026-32, publication status | Applied | "; the review process of this track is not stated". |
| N7 | Implementation record, AIDev registered sources | Applied | The sentence is added. |
| N8 | CHANGELOG, "each finding carries a locator and a verbatim quote" | Applied | Now "and, where the text allows, a verbatim quote". |

## Findings

### Material

**M1. P-2026-33 brief, *Facts for the E3 cap*, line 436: the press-report claim is no longer supported by the brief text and has no locator.**

The F2 replacement removed the press report's URL, the product name and the price from the conflict paragraph (lines 395 to 410). That paragraph now says only that Meta "released a terminal-based coding agent in beta". The E3 paragraph still says "Meta is reported (press report above) to sell a coding agent from August 2026". "Sell" is not supported by the text that is left, and a reader cannot find the report. Neither independent reviewer could open it.

This is a factual claim in the paragraph put to the maintainer for the E3 decision. A claim without a locator is material under the task rules. The reviewer-proposed text is not exempt.

Exact fix:
- In line 403, replace "(Channel Insider, dated 6 August 2026)" with "(Channel Insider, dated 6 August 2026, https://www.channelinsider.com/ai/news-meta-muse-code/)".
- In line 436, replace "Meta is reported (press report above) to sell a coding agent from August 2026." with "A press report (above; not opened by either independent reviewer) says that Meta released a terminal-based coding agent in beta in August 2026; whether it is sold, and on what terms, is not established here."

### Non-material

**O1. P-2026-32 brief, line 396, ALT-5 row: "Against this reading:" has no antecedent.**

The new first sentences no longer state a reading. The sentence also repeats two points already made: the control split that is not calendar-aligned, and the absence of intervals. Replace "Against this reading: the control split is not calendar-aligned, the control reviewer count is not given, no intervals are printed, the control medians in Table 4 are zero for three metrics, and turnaround is near the threshold (adjusted p 0.090)." with "Further limits of the control comparison: the control reviewer count is not given, the control medians in Table 4 are zero for three metrics, and turnaround is near the threshold (adjusted p 0.090)."

**O2. Implementation record, lines 85 to 100, *Quotes and numbers check*.**

The table and the list of numbers not found still give the pre-correction P-2026-33 figures (72 / 0 quotes; 128 / 7 numbers; "$1.25 comes from a press report"). The *Corrections* section gives the new counts (71 / 0; 127 / 6), but the earlier table is not marked. Add under the table: "Counts before the review 1 corrections; the counts after them are in *Corrections after independent review 1*."

**O3. Review 1 N5 asked for the wording in "all three places", but the CHANGELOG had none.**

No fix is needed. Note it only so that the record is not read as a missed place.

**O4. Brief state paragraphs.**

Each brief's state paragraph and *Independent review* section now say that review 1 returned `Corrections required` and that its findings are applied. The front matter still carries `independent_review = "Corrections required"`, which is now the real outcome of review 1. This is accurate and allowed under `status-model.md`. No `Verified` is claimed. Integration is `In progress` and `Last verified` is `—`, in both the registry and the briefs. The sentence "The repeat review is recorded in the work record of this change" is a forward statement. It must be true once the work record exists.

## Consistency after the corrections

I searched the repository for stale wording. The terms were "Meta employees", "Muse Code", "$1.25", "a seventh", "favours ALT-5", "six major", "Supports (indirect" and "0.85 and 1.1".
- Remaining hits are in historical review records and the candidate register. The only live items are O2 and the M1 wording.
- I found no remaining old direction, count or number in the briefs, the registry rows, the index entries, `REFERENCES.md` or the CHANGELOG.
- The registry, index and bibliography entries for P-2026-32 and P-2026-33 match the briefs. Every number in them traces to the briefs.

## Limits

- Unopened, so unresolved: the Channel Insider article (refused), the Tampere MAISA page, the Zenodo package of P-2026-32, Meta's product page and P-2026-33 v1.
- I did not re-read the full body of either original. The corrections touched only the passages listed above, and `claim_check` covers quotes and numbers.
- I did not repeat review 1's page-by-page locator check. I rendered only Figure 1 of P-2026-32.
- Same-family review. The model-diversity check for the cluster is not done by this review.
- This is round 2 for part B. Another `Corrections required` outcome on this change sends the remaining findings to the maintainer under the round limit.

## Outcome

**Corrections required.** Apply M1. O1 and O2 can go with it, and the delta check is then limited to lines 395 to 410 and 436 of the P-2026-33 brief, line 396 of the P-2026-32 brief, and the record table. Part A is separate.
