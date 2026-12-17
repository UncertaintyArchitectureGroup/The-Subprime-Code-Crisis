# Issue #208 AC-6 (C2 checklists aligned with the rule): independent review, part A

- **Reviewer model:** claude-sonnet-5-5 (Sonnet 5.5). It is neither claude-opus-5-5, which drafted the checklist changes, nor claude-fable-5-2, which wrote the records. I have not seen the author's notes.
- **Date:** 2026-12-17
- **Reviewed head:** 64a1d30 (branch `issue-208-c2-checklists`, worktree `/tmp/rvac6a`)
- **Base:** 46e6dde (main)
- **Scope:** the 10 briefs of part A only. The other reviewer takes the other 10.
- **Unverified authority:** statements about the maintainer's decisions come from the author's text (the work record `human_decision` and the implementation record). I cannot see the project thread and have not verified them.

## Start-of-work declaration

- **Role:** independent-reviewer, working under the role-scoped reading rule of `AGENTS.md`.
- **Issue:** #208 AC-6. The master plan is #143. Scope approval is the author's unverified statement.
- **Primary flow:** none of Flow A–E. This is the alignment of existing source strength checklists with a changed rubric rule, under `governance/status-model.md` ("Source strength checklist").
- **Source IDs in scope:** P-2024-06, P-2024-07, P-2024-04, P-2024-05, P-2025-19, P-2025-20, P-2025-16, P-2025-17, P-2025-21, P-2026-20.
- **Evidence review and integration audit:** neither is required of this change. The status-model paragraph says no Flow D is triggered when no finding, quote, number, locator, interpretation or state changes. I check that condition below.
- **Content synchronization assessment:** I did not run one. I only review.
- **Independent reviewer:** I am it.
- **Substantive-change discussion:** I trigger none. I flag questions for the maintainer in findings 2 and 3.

## Read in full, first line to last

- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric* (lines 454–599, up to the next `## `)
- `governance/templates.md`, *Source strength checklist*
- `governance/status-model.md`, the paragraph "**Source strength checklist.**"
- The implementation record `governance/reviews/issue-208-2026-12-17-c2-checklists-alignment-implementation.md`
- The work record `governance/work-records/2026-12-17-issue-208-c2-checklists-alignment.toml`
- The 10 rows of `evidence/SOURCES.md`, as the brief instructs. I did not read the rest of the file.
- Each of the 10 briefs, every line, and its diff against 46e6dde.
- The CHANGELOG entry and the memory line, as diffs.

I did not read `CONTRIBUTING.md` (no PR is opened by me) or `report/` beyond a `grep` of the register rows that cite the 10 sources. The matrix rows were not changed by this PR and I did not re-rate them. I did not run the unit test suite.

## Commands run

- `python3 -m tools.repository_validator` → "Repository contract passed."
- `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` → "context is fresh."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 46e6dde --head HEAD` → "Repository Gate passed."
- `/tmp/chk.py`, run with `python3 -I`. For each brief it compares the file at 46e6dde and 64a1d30 outside the `## Source strength` section (lines before it and after the next `## `) and checks the section's 10 bullets and labels.
- A second `python3 -I` script computes the marks before and after, and the count of `Major concern` against the last bullet.
- `python3 tools/claim_check.py <brief> --source <text>`, for the briefs whose original I opened. Results are below.
- `curl` and `pdftotext` on the arXiv PDFs and on Ye's author-site PDF. SSRN returned HTTP 403 through the proxy for the two SSRN papers. I did not retry or work around the refusal.

## Check 1: the diff stays inside `## Source strength`

For all 10 briefs, the text before the heading and after the next `## ` is byte-identical between 46e6dde and 64a1d30.

Each section has exactly one occurrence of the heading and 10 bullets, in the template's order: Source kind, Design, Selection, Confounding, Measurement validity, Precision and reported uncertainty, Conflict of interest, Transparency, Grey literature only, Design class and number.

Every mark is an allowed value.

Only one mark moves in my 10: P-2024-04, `Conflict of interest` from `No concern` to `Minor concern`. No count of major concerns changes in any of them.

## Table of the 10 briefs

| Source ID (brief) | Original opened | Conflict of interest re-derived | Precision re-derived | Count and class check | Verdict |
| --- | --- | --- | --- | --- | --- |
| P-2024-06 (Asam–Heller) | Not opened. SSRN returned 403. | `No concern` (agree). Funding statement (NextGenerationEU) and no conflict statement. The data vendors are named only as data suppliers; no link of the kind is visible. | `Minor concern` (agree). Standard errors are reported and narrow; the brief's reasons for a concern are clustering level, event-study intervals reaching zero, and untested subgroup differences. | 4 major (selection, confounding, measurement, transparency), quasi-experimental. Equal to the marks. | Accept. The original is unresolved. The diff adds no original-derived fact. |
| P-2024-07 (Hoffmann) | Not opened. SSRN returned 403. | `Major concern` (agree). Authors listed with Microsoft and GitHub, GitHub financial support and data, and the tool studied is sold by GitHub. The "$10 a month" appears in the brief's own §2.2 account (line 116). The paper itself is unconfirmed. | `Major concern`. See finding 5 (observation). | 5 major (confounding, measurement, precision, conflict of interest, transparency), quasi-experimental. Equal. | Accept. The original is unresolved. |
| P-2024-04 (Krishna) | Yes. arXiv v1 PDF, 9 pages, text SHA-256 `e19ad8465eaac143422c822f7114fe621d76e9fc8850d74068578f0a96fe53fe` (raw mode). | `Minor concern` (agree). No funding, acknowledgement or conflict statement in the v1 PDF (searched with `grep -a`); affiliations are IIIT Delhi and, for one author, Wadhwani AI. | `Major concern` (agree). No interval, variance or test is given. | 3 major (selection, confounding, precision), descriptive. Equal. | Accept. Facts confirmed. |
| P-2024-05 (Yeverechyahu) | Yes. arXiv v4 PDF, 53 pages, text SHA-256 `34f59a939086f6c6555d9ebc2855081af10917ecc42b0564c281356dfdad552e`. | `No concern` (agree). The title-page footnote reads: Oestreicher-Singer acknowledges Horizon 2020 funding (#759540), and Mayya acknowledges the Center for Global Economy and Business at NYU Stern. No conflict statement is in the text, and no link of the kind is visible. | `Minor concern` (agree). Clustered standard errors and significance marks, with intervals only in the figures. | 4 major (selection, confounding, measurement, transparency), quasi-experimental. Equal. | Accept. Facts confirmed. |
| P-2025-19 (Borg) | Yes. arXiv v3 PDF, 82 pages, text SHA-256 `79c3e9b7f5dd509a718eed904b80321aedf34001fb0705f2efc1c0d7d40bef8f` (raw mode). | `Major concern` (agree). Equal Experts is described as "a company offering AI-accelerated software delivery services among other offerings"; Borg is employed by CodeScene. | `Major concern` (agree). Intervals are wide, 75 of a planned 128 participants. | 4 major (selection, confounding, precision, conflict of interest), randomised. Equal. See finding 3 on per-result marks. | Accept. Facts confirmed. |
| P-2025-20 (Cao–Bhatia) | Yes. arXiv v3 PDF, 56 pages, text SHA-256 `7007350e2078f1915fb508386ec812074bfd56aac5b38dc5e909ca15860b0e16` (raw mode). | `No concern` (agree). The title-page footnote reads "We acknowledge Bright Data's Bright Initiative for partially funding the data collection." The brief makes no claim about what Bright Data sells, and I found none in the paper. | `Minor concern` (agree). Clustered standard errors and p-values. | 4 major (selection, confounding, measurement, transparency), quasi-experimental. Equal. | Accept. Facts confirmed. |
| P-2025-16 (Pasquale) | Yes. arXiv v1 PDF, 11 pages, text SHA-256 `40394505ca09b9df6ddbf47c3831d7a031a43dea32c68b53a9aa84ef2d05096e` (raw mode). | `Minor concern`, not rule-derivable either way. See finding 2. Not `Major`, because no sale of a service of the kind is established by the paper. | `Major concern` (agree). No measure of uncertainty. | 3 major (selection, confounding, precision), descriptive. Equal. | Accept. Wording fix, finding 2. |
| P-2025-17 (Ulloa) | Yes. arXiv v1 PDF, 12 pages, text SHA-256 `ce0a4c48087c343e3ff6dd121a96249c795601207af8abd56a72ee40152f7e86` (raw mode). | `Major concern` (agree). All authors are listed with Microsoft. The paper says "Microsoft also designs GenAI tools" and describes the company as "customer zero", "building cutting-edge tools for customers" (§4.2.3). No funding, acknowledgement or conflict statement was found. | `Major concern` (agree). Percentages carry no measure of uncertainty. | 5 major (selection, confounding, precision, conflict of interest, transparency), descriptive. Equal. | Accept. Facts confirmed. |
| P-2025-21 (Ye) | Yes. Author-site PDF, 78 pages, file SHA-256 prefix `bf8b55b4221818675eaa`, which matches the registry; text SHA-256 `a1ba28a55b9e7c89e504b46a2aa071b43f49fa62e53b1e601c0b77f5f505bf5f` (raw mode). | `No concern` (agree). The title-page footnote reads "financial support from the Erasmus Trustfonds". There is no conflict statement and no link of the kind. | `Minor concern` (agree). Table coefficients carry t-statistics only; the event-study figures show 95% intervals. | 4 major (selection, confounding, measurement, transparency), quasi-experimental. Equal. | Accept. Facts confirmed. |
| P-2026-20 (Agarwal) | Yes. arXiv v5 PDF, 31 pages, file SHA-256 prefix `39b2f4d75267d0e69e1c` (matches the brief's recorded prefix); text SHA-256 `b68625abc7a0ecef351eca3aa2b98797fd5c3d21d9e4aeca912047c57641c91c` (raw mode). | `Minor concern`, not rule-derivable either way. See finding 2. Google link visible: one author at Google, "Google research gift" in §IX. The paper does not say that Conductor or Gemini CLI is Google's. | `Major concern` (agree). Shares carry no intervals, standard errors or tests. | 3 major (selection, confounding, precision), descriptive. Equal. | Accept. Wording fix, finding 2. |

For P-2024-06 and P-2024-07 the accessible original could not be opened. Their unchanged-mark rows and the facts the diff relies on rest on the brief's own earlier account. This is unresolved, not validated.

## Quotes and numbers check (E7)

`tools/claim_check.py` was run on the whole brief and on `--sections "Source strength"`. Counts, with text hashes as in the table:

| Brief | Whole brief | `Source strength` section only |
| --- | --- | --- |
| P-2024-04 | 11 quotes found, 1 not found; 45 numbers found, 0 not found | 0 quotes; 2 numbers found |
| P-2024-05 | 21 quotes found, 0 not found; 186 numbers found, 6 not found | 13 numbers found, 6 not found |
| P-2025-19 | 49 quotes found; 159 numbers found, 1 not found | 7 quotes found; 26 numbers found, 1 not found |
| P-2025-20 | 16 quotes found; 94 numbers found, 1 not found | 3 quotes found; 7 numbers found |
| P-2025-16 | 12 quotes found; 71 numbers found | 2 quotes found; 8 numbers found |
| P-2025-17 | 40 quotes found; 54 numbers found | 2 quotes found; 6 numbers found |
| P-2025-21 | 15 quotes found; 199 numbers found, 4 not found | 16 numbers found, 1 not found |
| P-2026-20 | 39 quotes found, 1 not found; 55 numbers found, 1 not found | 5 numbers found |

None of the not-found items lies in text the diff added or changed.

- **Derived or computed numbers the brief itself marks as derived:** P-2024-05 1,652 and 400; P-2025-21 49.4% (12,858 of 26,026), also in the Ye `Source strength` section; P-2025-19 "150".
- **Read off a figure:** −3.5 in P-2024-05.
- **Rounded:** 95%, and 79.5% against the printed 79.50%.
- **Line breaks and hyphenation:** the P-2024-04 and P-2026-20 quote misses (cross-column breaks, "end-toend"), plus "02" in P-2026-20.

## Findings

1. **Non-material. The implementation record miscounts the briefs whose mark did not change.**
   - **File and line:** `governance/reviews/issue-208-2026-12-17-c2-checklists-alignment-implementation.md`, line 19.
   - **Text:** `... removed): the other eight.`
   - **Problem:** nine of my ten briefs keep every mark, and with P-2026-27 that makes ten. The count looks like 20 − 9 − 3, which counts P-2026-21 and P-2026-23 twice. By script, ten briefs have no mark change (P-2024-05, P-2024-06, P-2024-07, P-2025-16, P-2025-17, P-2025-19, P-2025-20, P-2025-21, P-2026-20, P-2026-27); P-2026-30 changes only through the split by result.
   - **Exact fix:** replace "the other eight." with: "the other ten (P-2024-05, P-2024-06, P-2024-07, P-2025-16, P-2025-17, P-2025-19, P-2025-20, P-2025-21, P-2026-20 and P-2026-27); P-2026-30 changes only through the split by result."
   - The CHANGELOG ("nine briefs move from `No concern`") and the memory line are accurate for my briefs: only P-2024-04 moves.

2. **Non-material. The reasoning sentence for P-2025-16 and P-2026-20 does not follow the rule text, and neither mark is derivable from the rule.**
   - **Files and lines:** `evidence/primary/2025-pasquale-llm-requirements-specification-consulting.md`, lines 196–199. `evidence/primary/2026-agarwal-spec-driven-development-practice.md`, lines 291–295.
   - **Problem:** both items say "the more cautious of the marks left open is kept". The rule says `Major concern` only where the product of the kind is established by the paper or a registered source. Otherwise it gives `No concern` for a funding statement without a conflict statement when no such link is visible. It gives `Minor concern` only when there is no statement at all. `Minor concern` is a defensible cautious mark, and the author flagged the open question (record, open point 2). The explanation should say so instead of citing a "more cautious" mark. I agree with `Minor concern`; it does not change any count.
   - **Exact fix, Pasquale line 196:** replace "Whether its consulting counts as a service of the kind the study evaluates is not settled by the paper, so the item is not marked major, and the more cautious of the marks left open is kept." with: "Neither the paper nor a registered source says that Fincons sells a service of the kind the study evaluates (LLM-assisted requirements specification), so the item is not marked major. An author's internship at the company studied and a funding statement without a conflict statement are visible; the mark stays `Minor concern` as on 2026-12-16, and a registered source on Fincons could change it."
   - **Exact fix, Agarwal line 291:** replace "Product and judgment: a sponsor link (Google) is visible, but whether Google sells tools or a service of the kind the study examines (spec-driven development tools and the coding agents they drive) is not stated in the paper or in a registered source, so the item is not marked major, and the more cautious of the marks left open is kept." with: "Product and judgment: a sponsor link (Google) is visible, but neither the paper nor a registered source says that Google sells tools or a service of the kind the study examines (spec-driven development tools and the coding agents they drive), so the item is not marked major. The mark stays `Minor concern` as on 2026-12-16, and a registered source on Google's products could change it."

3. **Non-material, flagged for the maintainer. P-2025-19 reports results of different designs under one class.**
   - **File and lines:** `evidence/primary/2025-borg-echoes-of-ai-maintainability.md`, the `Design` bullet (line 364) and the last bullet (line 418).
   - **Problem:** the *Several results* rule applies where a source "reports several results whose design ... differ". The brief reports the randomised Task 2 results and the non-randomised Phase 1 results (findings, "Phase 1, observational"). The matrix row relies on Task 2 only, so the Task 2 class and count of four are right. No per-result marks were given for this brief in this PR, so the trigger question for per-result marks does not arise for my ten; this is an omission of a split, not an error in a split. If the maintainer wants the rule applied here, the following replacement works. The Phase 1 count is the drafter's to confirm.
   - **Exact fix (optional):** `Design (studies): randomised for Task 2 (participants randomly assigned to a Task 1 solution written with or without AI; the result the C2 matrix relies on); observational, not randomised, for Phase 1 (use of AI by stated habit and preference).` And for the last bullet: `Task 2: randomised; four major concerns (selection, confounding, precision, conflict of interest). Phase 1: observational; major concerns to be counted by the drafter for selection, confounding, precision, conflict of interest.`
   - P-2026-20 has a similar but weaker pattern: its confounding mark is written "for any benefit or cost statement". The count of three holds on either reading. I do not ask for a change.

4. **Non-material. Two wording points.**
   - `evidence/primary/2025-ulloa-product-manager-genai-delegation.md`, lines 258–259: "Microsoft 365 Copilot (§3.2.1)". The paper prints "M365 Copilot" (§3.2.1). Fix: replace with `"M365 Copilot" (§3.2.1)`.
   - `evidence/primary/2025-ye-genai-effort-reallocation-firm-value.md`, line 375: "financial support from a university trust fund". The paper says "the Erasmus Trustfonds". Fix: replace "a university trust fund" with "the Erasmus Trustfonds".

5. **Non-material observation, no change asked. P-2024-07 precision stays `Major concern` although standard errors are reported.**
   - The rule says width "decides between `No concern` and a concern" and does not say which concern. The brief's reasons are no clustering stated, the F statistic inconsistent with the coefficient and standard error, and estimates varying by more than a factor of two across specifications. I agree with `Major concern`, and the author already lists the point (record, open point 3). The mark does not change in this PR.
   - The same holds for P-2024-06, where I agree with `Minor concern`.

6. **Non-material observation.** The originals of P-2024-06 and P-2024-07 were not opened (SSRN refused). Their changed lines add no fact read from the original on 2026-12-17.

## Points checked and found correct

- No finding, quote, number, locator, interpretation, front matter or state changed in any of the 10 briefs. Flow D is not triggered.
- Every new "not stated" says where the drafter looked. None writes "no funding" or "no conflict" about the source, and none writes "no effect" or "no difference" for a non-significant result.
- Every fact marked "read in the original on 2026-12-17" is in the PDF at the stated place: P-2024-04 (no statement in front or end matter), P-2024-05 (title-page footnote), P-2025-19 ("CodeScene is a commercial tool", Data Availability Statement), P-2025-20 (Bright Data footnote), P-2025-16 (footnote 1 and §VIII), P-2025-17 (§3.1 and §4.2.3), P-2025-21 (title-page footnote), P-2026-20 (§IX, no conflict statement).
- Every product claim about a company rests on the paper: GitHub Copilot at $10 a month, Equal Experts, CodeScene, Microsoft, Fincons. No product claim about a company rests on neither the paper nor a registered source. The registered vendor pages D-2026-08, D-2026-09 and D-2026-10 are not cited in my 10 briefs and are not needed.
- The CHANGELOG entry at the top and the memory line are accurate about my 10 briefs (only P-2024-04 moves; none carries per-result marks). The work record `independent_review` value is not a finding.
- The register rows for these sources are all `Weak`, `Cannot distinguish`. The one changed mark (P-2024-04, `No concern` to `Minor concern`) does not change a count, so no row strength is affected.

## Outcome

**Confirmed**

No material discrepancy was found in my 10 briefs. Findings 1 to 4 are non-material and should be applied by the author. Finding 1 corrects an inaccurate count in a record. The originals of P-2024-06 and P-2024-07 were not opened, so those two are unresolved on that point only.
