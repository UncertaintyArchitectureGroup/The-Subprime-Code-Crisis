# Issue #177 AC-6, HUM-3 intake batch 1: independent review 3 (short check after review 2)

- Reviewer model ID: `claude-sonnet-5-6` (Sonnet 5.6), role `independent-reviewer`, new clean session. I am neither `claude-opus-5-5` (wrote the briefs) nor `claude-fable-5-2` (registration and corrections). Reviews 1 and 2 were `claude-sonnet-5-5`, so this is the same model family.
- Date: 2026-12-21. Reviewed head: `b707a3e`. Base: `80db487`. Subject: `git diff 101505d b707a3e` without the two review 2 report files.
- Worktree `/tmp/rv177i3`, read-only; still clean at the end. Commands that run repository code ran in the copy `/tmp/rv3_copy`.
- I have not seen the author's notes, only the filed reports. The statement that the maintainer chose "Fix, then one short check" comes from the author and from context copied into my session. I cannot verify it, and it gives no authority.
- This report carries no user authority and assigns no verdict on HUM-3.

## Outcome: Confirmed

The one material finding of review 2 (part B, M1) is resolved. I found no new material defect. The non-material observations below have exact replacement text.

## Start-of-work declaration (role-scoped reading)

- Active issue and plan: #177 (HUM-3), AC-6; live plan #143. I did not verify the maintainer's scope approval.
- Role: `independent-reviewer`. Flow under review: Flow A, short delta check.
- Source IDs: P-2026-31, P-2026-32, P-2026-33, P-2026-34.
- Files in scope: the four briefs, `evidence/SOURCES.md`, the implementation record and Repository Intelligence output. I also read the other files that cite these IDs.
- Evidence review and integration audit both apply. Content synchronization is the author's to record.
- Independent reviewer available: yes. Substantive-change discussion: not triggered by these corrections.

## What I read in full

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- The role file and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `templates.md`, `content-synchronization.md`, `pr-process-and-synchronization.md`.
- `governance/hypothesis-evaluation.md`: only the *Source strength rubric* with *Concerns* and *Caps* (lines 454 to 600), as the task scopes it.
- `research/hypotheses/HUM-3/card.md`.
- The implementation record, all four review reports and all four briefs.
- `evidence/primary/README.md`, `REFERENCES.md`, `CHANGELOG.md`.
- `governance/repository-intelligence/agent-context.json` is generated; I read only its diff and ran RI `verify`.
- In the originals: P-2026-34 §IV-A1 to §IV-C and §V (PDF pages 6 to 9); P-2026-31 Table 1 and the text around Tables 2 to 4; P-2026-32 §4.3 with Table 4; P-2026-33 its passages on RACER, DRS, ACR and author eligibility, and word searches for product, sale, funding and conflict terms.
- No corrected sentence reads a mark or number from a figure, so I rendered none.

## Originals opened (my own copies, one try each)

| Source | PDF sha256 | Text copy sha256 | Matches the record |
| --- | --- | --- | --- |
| P-2026-31, arXiv 2611.22793v1 | `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d` | `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536` (`-layout`) | yes |
| P-2026-32, DROPS PDF | `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f` | `b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926` (`-layout`) | yes |
| P-2026-33, arXiv 2605.30208v2 | `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153` | `9f335d21690360384bff90435dd2e6bafb64adef34b3e4bc11f6e3f58844e244` (default) | yes |
| P-2026-34, arXiv 2607.05677v1 | `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | `ebcd0de2da83aeeedca16ebdd1240b5eec0ce72c16249c037b5b506ec39db743` (default) | yes |

The press report at `www.channelinsider.com` was **refused by the proxy (HTTP 403)**. I did not work around it. It stays unopened and unresolved. `pdftotext` is version 24.02.0.

## Commands and results

| Command | Result |
| --- | --- |
| `claim_check.py`, P-2026-31 | quotes 50 found, 0 not found; numbers 225 found, 20 not found |
| `claim_check.py`, P-2026-32 | quotes 49 and 0; numbers 234 and 10 |
| `claim_check.py`, P-2026-33 | quotes 71 and 0; numbers 127 and 6 |
| `claim_check.py`, P-2026-34 | quotes 65 and 0; numbers 221 and 14 |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `git diff -w --word-diff 101505d b707a3e` | only the listed changes; the other hunks are re-wrapping |
| Repository Gate | not run, as instructed |

- The four count rows equal the implementation record's *Corrections after independent review 2*.
- The numbers not found are the same kinds as before: figure readings and derived values.
- Recomputed by script: 7,168 / 47,468 = 15.1% and 331,720 / 535,290 = 62.0%.

## Review 2 findings and their state

| Finding | Applied in every place, with the reviewer's text | Judgment |
| --- | --- | --- |
| B M1 (material): press-report claim and locator, P-2026-33 | Yes, both places (lines 406 and 439 to 441) | **Resolved.** The claim now has an address and no longer says Meta sells the product. The report itself stays unopened. |
| B O1: "Against this reading" | Yes | Resolved. Table 4 control medians are zero for three metrics. |
| B O2: note under the counts table | Yes, verbatim | Resolved; see N6. |
| B O3, O4 | No change asked | Correct. |
| A O1: bug/fix counts | Yes | Resolved. §IV-B2: mean 17.3 to 16.1, median 0.0 to 2.0. |
| A O2: churn in the comparison paragraph | Yes | Resolved; see N3. |
| A O3: registry row P-2026-34 | Yes; RI rebuilt | Resolved. §IV-A1 gives +7.1% (p = .007) and −13.2% (p = .002); see N2. |
| A O4: throughput counts, P-2026-31 | Yes | Resolved. Table 1 supports it; see N4. |
| A O5: "reallocation" sentence | Yes | Resolved. The §IV-B3 sentence is about issues and pull requests. |
| A O6: cross-reference in the selection mark | Yes | Resolved. The mark is unchanged. |
| A O7: state wording | Yes, all four briefs, both places | Resolved. |
| A O8: decision 1 and the table note | Decision 1 verbatim; the table point is covered by the B O2 note instead of the suggested heading words | Resolved in substance. |
| A O9: text-copy mode | Yes | Resolved. I reproduced the hash with the default mode. |

**P-2026-33, what the paper says about products.** It calls RACER "Meta's GenAI-powered tool", says ACR is integrated into Meta's code review workflow, and says DRS powers features across Meta. I found no sale of any of them to customers, and no funding or conflict statement. The brief's statement that the paper names no product sold is consistent with this.

## States

- All four briefs: `Reviewed brief`, integration audit `In progress`, `last_verified = "—"`, no `verification_id`, `current_use = ["REFERENCES.md"]`. The registry rows agree. No `Verified` is proposed. This is allowed by `status-model.md`.
- `independent_review = "Corrections required"` is an allowed value. With this outcome, line 6 of each brief becomes `independent_review = "Confirmed"` (see N5).

## Findings

**Material: none.**

### Non-material

**N1. The round-limit decision is not yet recorded.** `governance/independent-review.md` requires it to be recorded with the review records, so it should be in place before merge.
- File: `governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-implementation.md`, lines 259 to 261.
- Present: `These edits follow part A's `Confirmed` outcome and are not record-only, so they are covered by the check that the maintainer chooses, not by review 2.`
- Replace with (only if it is what the maintainer decided): `These edits follow part A's `Confirmed` outcome and are not record-only, so review 2 does not cover them. Under the round limit the maintainer chose "Fix, then one short check"; review 3 is that check.`

**N2. The registry row does not say that the churn trends come from a different population.** The row's numbers follow "In 608 … repositories". The churn trends are §IV-A1 (RQ1), across all 1,240 repositories.
- File: `evidence/SOURCES.md`, line 102, row P-2026-34.
- Present: `both within the period after adoption.`
- Replace with: `both within the period after adoption and measured across all 1,240 repositories, not only the 608.`
- Rebuild RI after the edit.

**N3. "Month by month" reads as a steady fall.** The −13.2% is a model trend. The raw means are 2,211, then 1,456, then 1,911, and the brief itself says "not monotonic".
- File: `evidence/primary/2026-fang-conversation-to-contribution.md`, lines 406 to 408.
- Present: `source-code churn of AI-related commits falling month by month within the post-adoption period (total churn rising)`
- Replace with: `a falling modelled trend in the source-code churn of AI-related commits within the post-adoption period (total churn rising)`

**N4. "Throughput counts" also covers comments per pull request, which is not a throughput count.**
- File: `evidence/primary/2026-ai-reviewer-maintenance-burden.md`, lines 294 to 295.
- Present: `Counts of pull requests reviewed and of comments per pull request per maintainer therefore rise (throughput counts, not arrivals),`
- Replace with: `Counts of pull requests reviewed (a throughput count, not arrivals) and of comments per pull request per maintainer therefore rise,`

**N5. The briefs record review 1 only.** Apply this together with the front-matter change.
- Files: the *Independent review* section of each brief.
- Present, in each: `The repeat review is recorded in the work record of this change.`
- Replace in P-2026-31 and P-2026-34 with: `Review 2 (Claude Sonnet 5.5, head `101505d`): **Confirmed** for this source. Review 3 (short check, Claude Sonnet 5.6, `claude-sonnet-5-6`, head `b707a3e`): **Confirmed**. Both records are filed under `governance/reviews/`.`
- Replace in P-2026-32 and P-2026-33 with: `Review 2 (Claude Sonnet 5.5, head `101505d`): **Corrections required**; its findings are applied. Review 3 (short check, Claude Sonnet 5.6, `claude-sonnet-5-6`, head `b707a3e`): **Confirmed**. Both records are filed under `governance/reviews/`.`
- Also, in `evidence/primary/2026-meta-radar-low-risk-code-review.md`, line 439, replace `not opened by either independent reviewer` with `not opened by any independent reviewer`, since a third reviewer was also refused.

**N6. The record's note covers the counts but not the list below it.** That list still mentions "$1.25 comes from a press report", which the brief no longer contains.
- File: the implementation record, lines 92 to 93.
- Present: `Counts before the review 1 corrections; the counts after them are in *Corrections after independent review 1*.`
- Replace with: `The counts above and the list of numbers not found below are from before the review 1 corrections; the counts after them are in *Corrections after independent review 1*.`

**N7. Optional, in text these corrections did not change.** The index sentence "neither reliable in the time-series models for pull requests" is garbled.
- File: `evidence/primary/README.md`, line 78.
- Present: `neither reliable in the time-series models for pull requests;`
- Replace with: `neither change reliable in the main-cohort time-series models;`

## Consistency

- I searched for the old wording: "falling source-code churn", "Against this reading", "Counts per receiver", "bug/fix counts did not rise", "marked Major in", "Meta is reported", "each brief says so" and the old state wording. None remains in live text for these four sources.
- The remaining mentions of "sells a coding agent" and "$1.25" are in the implementation record, where they describe the first version and what was changed.
- The registry, index, bibliography and changelog entries do not contradict the changed passages, apart from the scope point in N2.
- *Corrections after independent review 2* is accurate as to outcomes, numbers of findings, applied items and check counts. The two qualifications are the O8 form noted in the table and the unrecorded decision (N1).

## Limits

- The press report is unopened. So the statement that Meta released a coding agent in beta in August 2026 is unverified by any reviewer. The brief says it does not rely on it for the conflict mark. It bears on the maintainer's E3 cap decision.
- This was a delta check. I did not re-review unchanged brief text against the originals. `claim_check` covers quotes and numbers across each brief's source sections.
- I did not open replication packages, the ICIS proceedings page, the Tampere University page or Meta's product page.
- I did not verify that the earlier review reports were filed exactly as returned, or the maintainer statements.
- This review does not provide the cluster's model-diversity check outside the Claude family.
- The work record does not exist yet, so the Repository Gate was not run.

## Outcome

**Confirmed**, for the corrections between `101505d` and `b707a3e` and their effect on P-2026-31 to P-2026-34. This sets no `Verified` state and does not authorize a merge.
