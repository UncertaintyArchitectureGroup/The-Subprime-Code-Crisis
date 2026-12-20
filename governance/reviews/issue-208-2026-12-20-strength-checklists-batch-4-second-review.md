# Issue #208 AC-5 (strength checklists, batch 4): second independent review (short check)

- Reviewer model ID: claude-sonnet-5-5. This is the first reviewers' model, so I run on it in a separate session. I am not claude-opus-5-5 (checklists) or claude-fable-5-2 (records and corrections), so I may continue.
- Date: 2026-12-20.
- Reviewed head: 9550371 (branch issue-208-checklists-batch-4). Previous reviewed head: 556848b. Base: main d6ff278.
- Worktree: /tmp/rvb4b, read-only. I ran commands in my own copy, /tmp/rvb4b_copy, and kept my scripts in /tmp/rvb4b_scripts.
- This report carries no user authority. I had no access to the author's notes or the project thread. Every statement about the maintainer's decisions comes from the author's records and the repository's rule text, and I did not verify any of them.
- I did not fetch any original and used no network, as instructed.

## Outcome

**Confirmed.** It holds for head 9550371 exactly. See "Confirmation scope and limits" below for what it relies on and what may follow.

I found no material discrepancy. I found five non-material, optional wording points (N1 to N5).

## Start-of-work declaration

- Role: independent-reviewer, read-only, role-scoped reading (`AGENTS.md`, *Agent roles and harness*).
- Issue: #208, AC-5, batch 4, second review (short check). The scope approval and the master plan (#143) are the author's unverified statements, not checked by me.
- Primary flow: adding the source strength checklist to `Verified` briefs under `governance/status-model.md` ("Source strength checklist"). It is not Flow D.
- Files in scope: `git diff 556848b 9550371`, plus the 20 briefs against `d6ff278`.
- Source IDs in scope: D-2019-01, D-2024-01, D-2024-02, D-2024-03, D-2024-04, D-2025-07, D-2025-08, D-2025-09, S-2025-04, S-2025-05, S-2026-01, S-2025-03.
- Evidence review and integration audit: not required, as no state changes. Independent review: this session.
- Content synchronization assessment: the author's. I checked it against the diff.
- Substantive-change discussion: not triggered by this diff. The D-2026-16 question is already with the maintainer.

## What I read in full, from disk

- `AGENTS.md`, all 511 lines, first (two reads, lines 1–260 and 261–511).
- `DOCTRINE.md` (210), `GLOSSARY.md` (379), `evidence/README.md` (150).
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md` (96).
- `governance/hypothesis-evaluation.md`, the whole *Source strength rubric* (lines 454–600).
- `governance/templates.md`, lines 85–144, which contain the whole *Source strength checklist* (88–112).
- `governance/status-model.md`, the whole "**Source strength checklist.**" paragraph (line 74, read with the Read tool).
- All four parts of the first review, the implementation record and the work record.
- The whole `git diff 556848b 9550371`:
  - the evidence diff, the memory diff and the implementation-record diff, each printed in full;
  - the RI `agent-context.json` diff, in full;
  - the four review files, added, read in full as files.
- All twelve touched briefs, every line.
- Also `evidence/SOURCES.md` line 129, the D-2026-16 row, and the top of `CHANGELOG.md`.
- Nothing mandatory was read in part.

## Commands and results (copy at /tmp/rvb4b_copy)

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base d6ff278 --head 9550371` | "Repository Gate passed." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `python3 tools/hypothesis_register.py check` | The register matches `research/hypotheses/` |

My scripts, in /tmp/rvb4b_scripts:

- `chk.py` compares each of the 20 evidence files with `git show d6ff278:<path>` using difflib.
- `cnt.py` counts, in each of the 12 touched briefs, the five grey-literature marks and the major concerns, and prints the last bullet.
- `fix.py` checks that each fix text of the first review occurs in the brief after whitespace is collapsed. It also checks that no old phrase is left in the 20 briefs.

`tools/claim_check.py` (E7): **not checked**. I have no original text, and I fetched none. The new sentences add no new quote or number from an original.

## 1. Each fix of the first review

"Exact" means my script found the reviewer's text in the brief with whitespace collapsed (`fix.py`). Line wrapping differs only in the Alphabet, Meta and Microsoft bullets, which now carry one long line each.

| Fix | Place | Status |
| --- | --- | --- |
| A-1 | D-2024-04 | Applied differently on purpose. See section 2. |
| A-2 | D-2019-01 source kind | Applied exactly. The names Titus Winters, Tom Manshreck and Hyrum Wright are in the brief's Citation section. |
| A-5 | D-2024-01 and D-2024-02, "original not opened on 2026-12-20" | Applied exactly. |
| A-5 | D-2024-03, "a reviewer's search of the annual report page on 2026-12-20 for 'conflict of interest' found none" | Applied exactly. |
| A-6 | `governance/memory.md` | Applied with a difference. It reads "only one original opened by the drafter (other hosts refused, the three financial filings not tried)". The words "by the drafter" are part B finding 4's fix, merged with A-6. This is compatible and accurate. |
| B-1 | D-2025-09 objectivity bullet, last bullet | Applied exactly. |
| B-1 | Implementation record open point 2 | Applied as asked: D-2025-09 is removed from the Minor list and described as `Major concern` with the unnamed product noted. |
| B-2 | D-2025-08 | Applied exactly. See N2 on the locator. |
| B-3 | D-2025-07 and D-2025-08 | Applied exactly. |
| B-4 | Implementation record, provenance row | Applied exactly. |
| B-4 | `memory.md` | Applied, merged with A-6 as above. |
| C-1 | S-2025-04 objectivity bullet and last bullet | Applied exactly. |
| C-1 | Record table row | `m \| M \| m \| m \| m \| 1`. Correct. |
| C-1 | Record open point 3 | Reworded as asked, with the maintainer alternative kept. |
| C-2 | S-2025-04, both places | Applied exactly. |
| D-1 | S-2025-05 design bullet | Applied exactly. |
| D-2 | S-2025-05 objectivity bullet | Applied exactly. The text is appended after the closing parenthesis, before the full stop. |
| D-2 | Record open point 6 | "records the author's identity as unverified or absent". Applied exactly. |
| D-3 | S-2026-01 and S-2025-03 | Applied exactly. |

No fix is missing. None of the old phrases "not applicable to an issuer's own filing", "are promotion", "edited by Google engineers", "unsystematic", "examples, 91%" or "counted here as" remain in the 20 briefs. Other briefs outside this batch use similar phrases, and they are out of scope.

Part A findings 3 and 4, part B finding 5 and part C finding 3 asked for no change, and none was made.

## 2. D-2024-04, the deliberately different fix

**Is the mark `Major concern` and the count of three supported by the rubric and the brief?**

Yes. I judge the mark defensible and conservative.

- The rubric makes the mark `Major concern` where a vendor link is visible and the vendor sells tools, or a service of that kind. The product need not be the one studied.
- The brief says "Google is an AI user and supplier; this is its own statement" and "The remarks describe AI generating more than one quarter of new code". The link is visible, and the remark's subject is AI that generates code.
- Part B finding 1 gave this form for Amazon, with the product unnamed. Reviewer A also marked `Major concern` on a different basis, so the mark and count of three equal the first reviewer's.
- My re-count of the five marks is No, Major, Major, Minor, Major, which gives three. The last bullet says "three major concerns (method stated, objectivity, cites own sources)", and `cnt.py` confirms it.

**Is every sentence of the new bullet supported by the brief?**

Yes, with one soft spot (N1).

- The quotation is exact, and "not stated in the brief; original not opened on 2026-12-20" is true.
- "The AI products that Google supplies, which the brief records without naming them" rests on "supplier" in the brief.
- "An AI supplier's own statement of the share of its new code that AI generates" matches the brief's line 24.
- The phrase "a vendor link to tools of the kind the remark describes" reads "kind" as AI that generates code. The brief records only an AI supplier. The old bullet had said the brief does not record whether Google sells code-generation tools. The new sentence does end with "the product is not named in the brief, a gap to be filled from the original", which discloses the gap. I rate this non-material (N1).

**Is the author's account accurate?**

Yes, in the record table row A-1, open point 2 and the memory line.

- The reviewer's text does cite D-2026-16.
- The registry row `evidence/SOURCES.md:129` lists briefs as "(conflict-of-interest item)" uses of D-2026-16, so a citation would add a `Current use` path to a `Verified` source.
- That row confirms D-2026-16 names Google Antigravity and Gemini via an API, "on the read date".
- The statement "each brief says the company is an AI supplier and the statement is about AI of that kind" is accurate for D-2024-04 and D-2025-09.

**Against part A's condition: meets, exceeds or falls short?**

- Part A said that if D-2026-16 is not cited, the brief must say the `Minor concern` mark withholds a registered source's evidence, and the disagreement goes to the maintainer.
- That condition was about a `Minor` mark. The mark is now the reviewer's own, so no withheld-evidence statement is needed and the mark disagreement is gone.
- The handling therefore **meets part A's requirement and exceeds it on the mark**: the count equals the reviewer's.
- It **falls short only in that the product stays unnamed**, in this brief and in D-2025-09's.
- The unnamed product, and whether to cite D-2026-16 to name it, are recorded for the maintainer (open point 2 and the memory line).
- Nothing must change for a `Confirmed` outcome.
- There is a residual maintainer question. If the rule is read to need a named product for `Major concern`, then D-2024-04 and D-2025-09 fall back to `Minor`. That is for the maintainer, not an error.

## 3. Sentences added or changed in the twelve briefs

I checked every fact, number, name, date and quote against the rest of each brief. I compared the changed lines with the first review's report where they rest on a reviewer's own search.

- **D-2019-01.** The names and the publisher are in the brief. Supported.
- **D-2024-01 and D-2024-02.** "Original not opened on 2026-12-20" is true and says where the reader looked. The product sentence is unchanged and still correct: the brief does not record what the issuer sells.
- **D-2024-03.**
  - I rely on part A for this sentence.
  - Part A reports that it opened the annual report page (`.../reports/ar24/index.html`) and "No conflict-of-interest statement found by phrase search".
  - The sentence says exactly that, for the phrase 'conflict of interest' on that page.
  - It does not say there is no conflict. Supported.
- **D-2024-04.** Discussed above.
- **D-2025-09.**
  - Both quotes are exact: "Amazon is both an AI user and supplier", and "Favorable operational/product examples accompany the forecast", with the locators the brief gives.
  - The count line "one major concern (objectivity)" is right.
  - The product is generic and unnamed, which the bullet says.
- **D-2025-07.**
  - I rely on part B for this sentence.
  - Part B reports it opened the release page, saved the text, and found no "conflict", "funding" or "sponsor" statement.
  - The sentence says "none found on the release page (full page text read 2026-12-20, searched for 'conflict', 'funding', 'sponsor')". That equals the report and says no more.
- **D-2025-08.** The sentence now says only "are not adopted". Its locator is imprecise (N2).
- **S-2025-04.**
  - "Include 91% and 26%" matches the brief's "Its review-time examples include 91% and 26%".
  - The Minor bullet is supported by the brief ("sells development-team capacity"; the article is about AI coding speed gains and review cost).
  - The judgment that the service is not "of the kind the article evaluates" is a recorded judgment, flagged in open point 3.
  - The count line "one major concern (method stated)" is right.
- **S-2025-05.** "First-person account" matches the brief's "one first-person account". "The accessible introduction read on 20 Oct 2026 UTC records none" is a mild inference (N3).
- **S-2026-01.** "The post or its metadata, which the brief inspected on 20 Oct 2026 UTC" matches "Complete public post and its metadata inspected 20 Oct 2026 UTC".
- **S-2025-03.** The sentence ties a date to both the post and the PDF (N4).

No claim about a company's product is added that the brief does not record. The only new product wording is "Google/Amazon supplies AI", which the briefs state, and the Microsoft "AI business", which the release names.

## 4. Last bullet equals the marks

`cnt.py` result (five marks counted, then the last bullet read):

| Brief | Major concerns | Last bullet |
| --- | --- | --- |
| D-2019-01 | 2 | two (method stated, cites own sources) |
| Alphabet 10-K | 0 | none |
| D-2024-04 | 3 | three (method stated, objectivity, cites own sources) |
| Meta 10-K | 0 | none |
| Microsoft FY2024 | 0 | none |
| D-2025-09 | 1 | one (objectivity) |
| D-2025-07 | 3 | three |
| D-2025-08 | 1 | one (objectivity) |
| S-2025-04 | 1 | one (method stated) |
| S-2025-05 | 3 | three |
| S-2026-01 | 1 | one |
| S-2025-03 | 2 | two |

Every design class and count equals the marks.

## 5. Scope

- By script, all 20 evidence files differ from `git show d6ff278:<path>` by exactly one pure insertion. Each insertion holds the single heading `## Source strength`, and each file has exactly one such heading.
- `git diff --name-status d6ff278 9550371` shows only these changes:
  - the 20 briefs;
  - `CHANGELOG.md`;
  - `governance/memory.md`;
  - the RI `agent-context.json`;
  - the implementation record and the four review files;
  - the work record.
- No other evidence file, registry row, matrix, rule or tool changed.
- `git diff --name-status 556848b 9550371` outside `evidence/` shows:
  - `memory.md` and the RI file modified;
  - the implementation record modified;
  - the four review files added.
- Nothing else under `governance/reviews/` changed.
- The record's statement that the reports are filed "verbatim" is not something I can check, because I do not have the originals of the four reports. They are filed.

## 6. Records

- **Implementation record.**
  - The table rows equal the marks and counts: D-2024-04 is `N | M | M | m | M | 3`, D-2025-09 is `N | n/a | M | m | n/a | 1`, S-2025-04 is `m | M | m | m | m | 1`.
  - The provenance row is corrected as part B asked.
  - Open points 2, 3 and 6 are accurate.
  - The new section *First independent review and corrections* is accurate. It names the right outcomes, says D-2024-04 was applied differently and why, and records part C's skill-file statement as the maintainer's to weigh.
  - Its header sentence says the tables and open points 2, 3 and 6 were corrected. That is true.
  - One inconsistency: open point 1 (N5).
- **CHANGELOG.** The newest #208 entry is unchanged in this diff and is still accurate. It makes no claim about marks or counts.
- **`governance/memory.md`.** The newest line is accurate: three marks moved, whether to cite D-2026-16 is open, and the refused and not-tried originals are named.
- **Work record.** `independent_review = "Review unavailable"` is a non-confirming placeholder. It is not a finding.

## Findings (all non-material, all optional)

If any of these is applied, it changes the head and needs a further short check. I recommend leaving N1 to N4 to the maintainer's call.

**N1. Non-material.** `evidence/documentary/2024-google-ai-code-share-human-review.md`, lines 61–65. "A vendor link to tools of the kind the remark describes" reads the brief's "AI supplier" as code-generation tools. Exact replacement of the Product and Judgment sentences:

```
Product: the AI products that Google supplies, which the brief records without
naming them. Judgment: an AI supplier's own statement of the share of its new
code that AI generates is a vendor link to AI of the kind the remark describes;
the brief records that Google supplies AI but does not name the products or say
whether they generate code, a gap to be filled from the original.
```

The mark stays `Major concern`. Whether "AI of the kind" suffices is the maintainer's question, as for D-2025-09.

**N2. Non-material.** `evidence/documentary/2025-openai-codex-launch-review-boundary.md`, lines 66–67. The cited sentence in the brief ("No current product, pricing or benchmark claim is adopted") does not mention early-use claims. The reviewer's own text carried this. Exact replacement of "early-use, product and benchmark claims are not adopted (Limits, interests and dependence)":

```
early-use claims are not used (the brief adopts only the manual-review
requirement, Method and reported observations), and no current product,
pricing or benchmark claim is adopted (Limits, interests and dependence).
```

**N3. Non-material.** `evidence/secondary/2025-technodiaries-review-anecdote.md`, lines 73–74. "Records none" could be read as the introduction stating that there is no conflict. The brief says only that other funding or affiliations are "unknown, not assumed absent". Exact replacement of "the accessible introduction read on 20 Oct 2026 UTC records none":

```
the brief records the accessible introduction as read on 20 Oct 2026 UTC and
records no funding or conflict-of-interest statement from it.
```

**N4. Non-material.** `evidence/secondary/2026-inference-cost-commentary.md`, lines 106–108. The brief dates only the PDF to 2026-10-20. The post HTML is "retrieved through browsing", and was reopened on 2026-10-22. Exact replacement of "A funding or conflict-of-interest statement is not stated in the post or PDF the brief inspected on 2026-10-20.":

```
A funding or conflict-of-interest statement is not stated in the brief; the
brief records the PDF as inspected on 2026-10-20 and the post HTML as
retrieved through browsing and reopened on 2026-10-22.
```

**N5. Non-material.** `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-4-implementation.md`, open point 1. It says "Every other original's host was refused by the proxy on one try". The corrected provenance row now says the D-2026-06 original (api.github.com) was not tried by the drafter. Exact replacement of that sentence:

```
Every other original's host was refused by the proxy on one try, except the
D-2026-06 original (api.github.com), which the drafter did not try.
```

## Confirmation scope and limits

- **What this rests on.** `Confirmed` holds for head 9550371 exactly. For content the last diff did not touch, it relies on the first review (parts A to D). That includes marks, counts and facts that diff did not change, and the originals the first reviewers opened (the Microsoft annual report page, the Microsoft release page and the GitHub API page for D-2026-06).
- **What may follow.** Only a record-only commit may follow, without a new review of the briefs. That means:
  - this review's record;
  - the work record's `independent_review` value and comments;
  - the regenerated Repository Intelligence context.
- **What would reopen it.** Any change to a brief, the implementation record, `CHANGELOG.md` or `memory.md` after this head, including the optional fixes above.
- **Limits that carry over:**
  - No original was opened by me. The originals opened by the first reviewers are all that stands for any original-dependent fact.
  - The marks that rest on brief silence stay unresolved against the originals. These include S-2026-02 and S-2025-05 "cites own sources", and every "original not opened" item.
  - One model family: the author models and both reviews are Claude models. The cluster-level model-diversity check is not part of this review.
  - Part C's statement that it did not read two skill files from disk. If the maintainer needs those reads on disk, the strict outcome for part C would be `Review unavailable`.
  - Questions left to the maintainer: whether to cite D-2026-16 for Google, which would add a use to a `Verified` source; whether an unnamed product suffices for `Major concern` (D-2024-04, D-2025-09); whether S-2025-04's team capacity is "of that kind"; D-2022-01's source kind; "Method stated: Not applicable for the fact used"; and the Possible Flow D questions in open point 8.
- This `Confirmed` is not a source verification and changes no state. Maintainer statements quoted in the work record and the rubric text are the author's unverified statements.
