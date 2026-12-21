# Issue #177 AC-4 (HUM-3 Flow E search): Independent Search Review 3, part B (short check of the fixes after review 2)

**Outcome: `Corrections required`.** I checked 11 findings from review 2 part B. Nine were applied exactly. R2-5 was applied with a difference that does not change the meaning. R2-N5 was not applied, and section 8 gives the reason. I opened H54 (Ivie) myself, and every number in its record matches the original. All counts match the files. The four checks pass. One material defect remains, R3-1: the report does not record that the round limit has been reached, and it does not record that part A's `Review unavailable` must be escalated. Its "Left for the maintainer" paragraph is therefore incomplete. I also found three non-material issues. Flow E gives no verdict on HUM-3, and neither does this review.

- **Reviewer model ID:** claude-opus-5-5, in a subagent session separate from every search, merging and earlier review session. The session ID is not exposed to me.
- **Independence:** I am not claude-sonnet-5-5 or claude-fable-5-2, so I continue. Earlier work ran on my model, each in a separate session:
  - the primary arm (Q01–Q51, H01–H42);
  - the correction round (Q52–Q79, H43–H53);
  - review 1 part B;
  - review 2 part B. That review wrote the fix texts I check here, and it named H54. So this is partly a check of my own model's texts.
- **Authors of the diff checked here:** claude-fable-5-2 wrote the corrections, the H54 record, the strategy change and the discovery report.
- **Date:** 2026-12-21. Reviewed head `d1036fd` (branch `issue-177-flow-e-search`), base `b6f728d`. The scope is `git diff 0c946ff d1036fd`, which holds two commits: `8cea976` files the review 2 records, and `d1036fd` holds the corrections.
- **Worktree:** `/tmp/rv177c`, detached and clean. I edited, committed and posted nothing.
- **What I could not verify:** this check was run on the author's recommendation, and the maintainer has not yet said whether it is wanted. Statements about the maintainer's decisions are the author's and I have not verified them. This report carries no user authority.

## Start-of-work declaration

- **Active issue and live master plan:** #177, AC-4; #143.
- **Role:** `independent-reviewer`, with role-scoped reading under `AGENTS.md`.
- **Maintainer approval of scope:** the brief only; not verified (see the note above).
- **Selected primary flow:** E, repeat Independent Search Review (`governance/evidence-discovery.md` §14), part B, short check of the corrections only.
- **Files in scope:** the `governance/reviews/issue-177-2026-12-21-hum3-*` files changed by `0c946ff..d1036fd`, and `governance/repository-intelligence/agent-context.json`.
- **Source IDs in scope:** no source's use or status changes, so `evidence/SOURCES.md` was not needed.
- **Evidence review:** No. **Integration audit:** No.
- **Content synchronization assessment:** No. This is a read-only review that changes no file.
- **Independent reviewer available:** Yes, this session, with the same-model limit above.
- **Substantive-change discussion potentially required:** Yes. The round limit (R3-1) and the maintainer items in the report remain open.
- **Mandatory playbooks read:** `governance/evidence-discovery.md`, `governance/independent-review.md`, and the two named sections of `governance/templates.md`.

## What I read in full (from disk, first line to last)

- `AGENTS.md` (511 lines, read first), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `evidence-scout` and `validator-pitfalls`.
- `governance/independent-review.md`, `governance/evidence-discovery.md`.
- `governance/templates.md`: lines 1–25 (start-of-work template), *Search Strategy comparison fields* and *Candidate Register* (lines 325–361).
- `research/hypotheses/HUM-3/card.md`.
- In `governance/reviews/`, all read whole: `issue-177-2026-12-21-hum3-strategy.md`, `issue-177-2026-12-21-hum3-discovery-report.md` and `issue-177-2026-12-21-hum3-search-review-2-part-b.md`.
- The full records F11, F16, H11, H34, H35 and H54, printed by script to `/tmp/rv3B_rec1.txt` and `/tmp/rv3B_rec2.txt` and read whole. I also read H48 whole for R2-4.
- The `review_found` block of the query log, whole.
- The whole diff `0c946ff..d1036fd`, including the review 2 part A record that it adds.
- The whole Ivie PDF text (972 lines from `pdftotext -layout`) and the arXiv abstract page.

I read no mandatory item only in part.

## Originals opened

Each was fetched with `curl -sL` from arxiv.org, one try each, into the new directory `/tmp/rv3B_dl_ivie/`. Nothing was refused.

| Work | Copy | Result |
| --- | --- | --- |
| H54, Ivie (arXiv 2403.02491) | Abstract page | "Submitted on 4 Mar 2024", v1 only. Comment: "15 pages, 10 figures, to be published in the CHI Conference on Human Factors in Computing Systems (CHI 24)". DOI 10.1145/3613904.3642239. Authors Yan, Hwang, Wu, Head. |
| H54, PDF | `ivie.pdf`, SHA-256 `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` | `pdfinfo` reports 15 pages. `file` reports "3 page(s)", which probably explains the review's wrong "3 pp.". The prefix `1e1da9d4c8e03c15` matches review 2 and the record. |

## Commands and results

All were run in a copy made with `git archive d1036fd` into `/tmp/rv3B_wt`.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." (exit 0) |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." (exit 0) |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | "Repository Intelligence context is fresh." (exit 0) |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |

- The Repository Gate was not run, as the brief says.
- `tools/claim_check.py` (E7) was not run, because no evidence brief is in scope.
- My scripts are `/tmp/rv3B_scripts/check.py` (character checks of the fix texts) and `/tmp/rv3B_scripts/counts.py` (counts, routing and mandatory fields). Both were run with `python3 -I`.
- As the brief says, I reran no queries.

## Item 1: Review 2 part B findings

The texts were compared by script after collapsing whitespace, so line wrapping is allowed.

| Finding | Status | Check |
| --- | --- | --- |
| R2-1 | Applied exactly | The reviewer's sentence is in §4 part 2, directly after "They measure different contrasts." |
| R2-2 | Applied exactly | The §1 E4 cell equals the fix text character for character. The new F11 clause in §4 part 3 is present, and the old clause is gone. |
| R2-3 | Applied exactly in the places named | The §4 part 3 clause matches the fix text. H54 is in §3 (Tier A Accept), in §1 (cap row) and in the query log (`review_found.part_b_review_2`). The record is checked in item 2. It is also added to §6 Channels and to the strategy, which section 8 and the strategy describe. |
| R2-4 | Applied exactly | F16 `decision_reason`, `routing_note` and `replication` each equal the fix text. The §2 F16 cell equals the fix text. A `corrections` entry was added. "derivative of H48" and "its original is H48" no longer appear in the report or in F16. One related sentence in H48, a place R2-4 did not name, still says this (R3-N2). |
| R2-5 | Applied with a difference | `publication_date` is "2026-11-13 (arXiv v1)", exactly. The fix said to extend the M12 `corrections` entry; a new entry was added instead. The meaning is unchanged. |
| R2-N1 | Applied exactly | H34 `second_arm.external_validity` now reads "…AI use not measured, collection period not stated…". A correction entry was added. |
| R2-N2 | Applied exactly | Covered by the R2-4 `replication` text. |
| R2-N3 | Applied exactly | H11 `second_arm` diagnostic contains "against 50,695 without, in open-source projects;". |
| R2-N4 | Applied exactly | H35 `canonical_url` equals the fix text. |
| R2-N5 | Not applied | Section 8 gives the reason: the reviewer called the omission acceptable. That is accurate. |
| R2-N6 | Applied | Nam et al. (2307.08177) and five other leads are listed in `review_found.part_b_review_2`. |

**What else the diff changed.** `d1036fd` changes only these places:

- the five fields named above, in H11, H34, H35, F11 and F16, plus their `corrections` entries;
- the new H54 record;
- the query-log block;
- the strategy bullet "After Independent Search Review 2";
- in the report: the Data bullet (59 works), the Status paragraph, the §1 E4 and cap rows, the §2 F16 cell, the §3 Accept row, "Forty-three", the two §4 insertions, the §6 Channels bullet and section 8;
- the RI regeneration.

`8cea976` only adds the two review 2 records and RI. They were not edited in `d1036fd`. Nothing changed beyond what section 8 and the strategy's change section describe, plus the edits that follow from them, which match the files (item 3).

## Item 2: H54 against the original

| Field | Check against the original |
| --- | --- |
| Citation, entity | Title, the four authors and University of Pennsylvania match. |
| Canonical URL, version, date | The DOI, the v1 date (4 Mar 2024, the only version) and the arXiv comment text match. The PDF also says "The definitive Version of Record was published in Proceedings of the CHI Conference … (CHI '24)". The record says only "to be published" (R3-N3). |
| Page count, and section 8's note | The PDF has 15 pages (`pdfinfo`) and the same hash. Section 8's note is accurate. |
| Sample | 32 programmers from academic mailing lists of one computer science department; 31% doctoral, 63% master's, 3% bachelor's (§5.1); 31% had used Copilot. All match. |
| Design | Within-subjects; two 5-minute OpenCV tasks; counterbalanced (§5.3.2). Baseline: VS Code with the EasyCode chatbot (§5.2). Both tools used GPT-3.5 (§5.2). All match. |
| Comprehension | 90.2% against 65.0% (F = 23.6, p < 0.001); 2.8 s against 3.6 s (F = 9.82, p = 0.011) (§6.1). Match. |
| Attention | 3.36 against 4.13 min, "did not identify this difference as statistically significant" (F = 4.25, p = 0.14) (§6.2). Match, and "as printed" is apt. |
| Task load | Five NASA-TLX dimensions, each p < 0.001 (§6.3). Match. |
| Error states | Four with the baseline, none with Ivie (§6.1). Match. |
| Limits | Sample, coarse attention measure, narrow tasks (§7.1). Match. |
| Funding | No funding statement; the acknowledgments thank Penn HCI colleagues and Sorin Lerner. Match. |
| Conflicts | The authors built the tool. They hid their role from participants with pseudonyms (§5.3). Match. |
| Scope, external validity | Supported. |
| Tier | A (2024, AI-assisted). Correct. |
| Routing | Accept for Flow A. It follows the Tier A rule in report §2 ("tests a remedy against an outcome"). |
| `decision_reason` | Reads "with and without one form of AI-written explanation". Both arms of the study had an AI explainer, so this can be read as having a no-explanation control. The record's own diagnostic says there is none (R3-N1). |
| Report §3 | H54 is listed in Tier A Accept. Correct. |
| Report §4 | "32 programmers, Copilot-generated code, … chat-explainer baseline … 90.2% against 65.0% … authors' own tool". Supported. |
| Section 12 fields | All 18 are present and non-empty in H54. Scripted over all 59 records, including `search_provenance` queries, channel and date: none is missing. |

## Item 3: Counts and changed text

Computed by `counts.py`:

| Item | Result |
| --- | --- |
| Works | 59 (H01–H54 plus F07, F11, F12, F13, F16; IDs unique) |
| Screenings | 72 (59 works plus 13 `second_arm` records; equally 42 + 18 + 11 + 1) |
| Tier B | 17 (Tier A 42) |
| Accept for Flow A | Tier A 33, Tier B 10: 43 in total. The ID lists equal the report's §3 row exactly. |
| Context only | 7 and 5 |
| Hold | 1 and 2 |
| Reject | 1 and 0 |

- **Status paragraph:** it is accurate against the files. Review 2 part A's record says it read none of the mandatory files, and nothing after `d1036fd` has been reviewed. It omits the round limit (R3-1).
- **Channels bullet:** it is accurate against review 2 part B (10 general-index queries, 4 `site:arxiv.org` queries, H54 found; part A reruns not done). Strictly, W6 and S4 search remedy 2, which family 5 also covers. That is wording, not a finding.

## Findings

### Material

**R3-1. The report does not record the round limit or the escalation of part A's `Review unavailable`.**

- **Files:** `governance/reviews/issue-177-2026-12-21-hum3-discovery-report.md`, the Status paragraph and the "Left for the maintainer" paragraph.
- **The rules:** review 2 part B was the second `Corrections required` on this change. Under `governance/independent-review.md` (round limit, M9) and `AGENTS.md`, the author "does not start a third round alone": the maintainer decides whether to correct, accept with a recorded limit, or stop, and that decision is "recorded with the review records". `AGENTS.md` also says `Review unavailable` "require[s] human escalation".
- **What the files show:** `d1036fd` applies the corrections, but no file records a maintainer decision. The brief says the maintainer has not yet answered whether this check is wanted. The "Left for the maintainer" list names neither decision, so it describes the maintainer's open items inaccurately.
- **Fix, Status paragraph:** after "…have not been reviewed again." insert:
  > "This was the second `Corrections required` on this change. Under the round limit of `governance/independent-review.md` (M9) the maintainer decides whether to correct, accept with a recorded limit or stop; the corrections in section 8 were made before that decision, which is not yet recorded. Part A's `Review unavailable` requires escalation to the maintainer under `AGENTS.md`."
- **Fix, "Left for the maintainer":** replace the paragraph with:
  > "Left for the maintainer: the decision required by the round limit after two `Corrections required` outcomes (correct, accept with a recorded limit, or stop), including whether the corrections of section 8 and their short check stand; how part A's scope is reviewed after its `Review unavailable`; whether the falsifier's reading deviation is accepted; whether family 5 or the tier definition governs Tier B remedy works; the split review and the absence of a reviewer outside the Claude family; and the size and order of the Flow A intake."

### Non-material

**R3-N1. H54 `decision_reason` can be read as having a no-explanation control.**
- **Problem:** the field says "with and without one form of AI-written explanation". The baseline had another AI explainer.
- **Fix:** replace the field with:
  > "Controlled human experiment on understanding of AI-generated code with one form of AI-written explanation (anchored, Ivie) against another (a GPT-3.5 chat explainer); there is no condition without explanations. An outcome on the checking side at the self-check handoff. Tier A routing rule applied: it tests a remedy against a measured understanding outcome, so Accept. Named as an omitted work by Independent Search Review 2, part B (R2-3)."

**R3-N2. H48 `decision_reason` still states the relationship that R2-4 removed from F16.**
- **Problem:** the field begins "The original MSR study whose usefulness and file-count findings the two-page talk abstract F16 restates". F16 does not cite H48 (R2-4), and H48's own `replication` field says so. This text predates the diff, was written by the correction round on my model, and lies outside the places R2-4 named.
- **Fix:** replace that opening clause with:
  > "A full MSR study of the same Microsoft research programme as the talk abstract F16 (shared author Greiler; F16 reports similar figures without citing it); opened in full."
- Keep the rest of the field unchanged.

**R3-N3. H54 `canonical_version` gives the publication state only as "to be published".**
- **Problem:** the author's version of the PDF states that the Version of Record was published in the CHI '24 proceedings.
- **Fix:** append:
  > "The PDF's front matter states that the definitive Version of Record was published in Proceedings of CHI '24 (ACM, doi 10.1145/3613904.3642239): a peer-reviewed conference paper per the author's version."

## Limits

- **Same model:** both review 2 part B and this check ran on claude-opus-5-5. The fix texts and H54's selection came from my model, and only the H54 record was written by another model (claude-fable-5-2).
- **No searches:** I ran no queries, as the brief says, so this check cannot find any further omitted works.
- **Model diversity:** the check by a human or a model outside the Claude family has not been done.
- **Unverified decisions:** the maintainer's decisions are unverified, including whether this check was wanted.
- **Working files:** `/tmp/rv3B_wt/`, `/tmp/rv3B_dl_ivie/`, `/tmp/rv3B_scripts/`, `/tmp/rv3B_rec1.txt`, `/tmp/rv3B_rec2.txt`.

## Outcome

**`Corrections required`**, because of one material finding, R3-1. All 11 fixes from review 2 part B were applied, or not applied with an accurate reason, and none changes the meaning. H54 is supported by its original in every number. All counts are correct. R3-N1 to R3-N3 are wording fixes.

This would be a third `Corrections required` on the change. Under M9 the remaining findings go to the maintainer, who decides how to proceed. This review does not endorse any merge or next step.
