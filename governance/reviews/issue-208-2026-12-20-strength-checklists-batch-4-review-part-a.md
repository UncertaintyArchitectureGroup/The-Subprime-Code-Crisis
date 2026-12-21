# Issue #208 AC-5 (strength checklists, batch 4): independent review, part A

- Reviewer model: claude-sonnet-5-5 (Sonnet 5.5). Not one of the author models: checklists by claude-opus-5-5, records by claude-fable-5-2.
- Date: 2026-12-20.
- Reviewed head: 556848b (branch issue-208-checklists-batch-4). Base: d6ff278.
- I had no access to the author's notes or the project thread. Statements below about maintainer decisions (the decision cards quoted in `governance/hypothesis-evaluation.md` and `governance/status-model.md`, and the `human_decision` text in the work record) are the author's unverified statements. I did not check them.

## Start-of-work declaration
- Role: independent-reviewer, read-only, role-scoped reading.
- Issue: #208, AC-5, batch 4. The master-plan reference and scope approval are as stated in the work record and are not verified by me.
- Primary flow: adding the source strength checklist to `Verified` briefs (`governance/status-model.md`, "Source strength checklist"; not Flow D).
- In scope: D-2019-01, D-2022-01, D-2024-01, D-2024-04, D-2024-02, D-2024-03.
- Evidence review and integration audit: not required, as no state changes.
- Content synchronization assessment: required and declared by the author.
- Independent reviewer: this session.
- Substantive-change discussion: possible. Finding 1 touches the registered source D-2026-16.

## Read in full, from disk
- `AGENTS.md` (all 511 lines, first), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`.
- `governance/independent-review.md`, `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`, *Source strength rubric*, lines 454–599.
- `governance/templates.md`, *Source strength checklist*, lines 88–113.
- The implementation record and the work record.
- The six briefs, every line including the historical blocks.
- The `evidence/SOURCES.md` rows of D-2019-01, D-2022-01, D-2024-01, D-2024-02, D-2024-03 and D-2024-04.
- I also read the D-2026-16 registry row and the first 110 lines of its brief. I read the other not-`Verified` rows (D-2025-05, S-2025-01, M-1984-01, P-2024-02) for check (c).
- Nothing mandatory was read in part.

## Commands and scripts
All commands ran in a copy at `/tmp/rvA_copy`; scripts are in `/tmp/rvA_work`, downloads in `/tmp/rvA_dl`.

- `git diff --name-only d6ff278 556848b`, and `git diff --quiet` on the four non-`Verified` briefs.
- `/tmp/rvA_work/chk.py`: compares each brief with `git show d6ff278:<path>`. Result: each file differs only by one inserted block, the single heading `## Source strength`. No line is removed or altered.
- `/tmp/rvA_work/q.py`: checks every quoted string in each section against the rest of the brief. All quotes are exact, apart from internal cross-references such as "method stated".
- A script that finds new Source IDs in each section. Only P-2023-01 appears (D-2022-01), and the brief already names it.
- A script that counts the marks and the major concerns per section.
- A script that lists every `Verified` brief under `evidence/` lacking `## Source strength`. None.
- `curl -sL` once per original URL, default User-Agent.
- `python3 tools/claim_check.py` on the Microsoft brief.
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- RI `verify`: "context is fresh."
- `tools/repository_gate.py --base d6ff278 --head 556848b`: "Repository Gate passed."

## Originals
- Opened: D-2024-03, the Microsoft 2024 Annual Report (`https://www.microsoft.com/investor/reports/ar24/index.html`).
  - HTTP 200, 486,883 bytes, SHA-256 of the download `2b49e38b25f3bea8634b603ad5db64ba0803f27e27f93cc406884e6990974065`.
  - Plain text extracted, SHA-256 `e9657b1e9dd8af7245657b06ee7e13761ee0f87d7f2efc53bfeb46d953b724ad`.
- Confirmed in the text for D-2024-03:
  - R&D 29,510 (FY2024; 27,195 prior year).
  - "Additions to property and equipment (44,477)", an outflow.
  - Years ended June 30.
  - Deloitte & Touche LLP engaged as auditor.
  - No conflict-of-interest statement found by phrase search.
  - The text also shows Microsoft sells GitHub Copilot. The brief does not record this, and it does not change the mark, because the filing evaluates no tool.
- `claim_check` on the Microsoft brief:
  - Quotes: 0 found, 6 not found. These are the brief's own wording quoted by the section, not original text, so they are expected.
  - Numbers: 14 found, 2 not found. The two are "1,000" (the unit divisor) and "403" (the retrieval status).
- Refused with HTTP 403 by this session's proxy, so **not opened**, and nothing inferred:
  - abseil.io (D-2019-01).
  - github.blog (D-2022-01).
  - blog.google (D-2024-04).
  - sec.gov, both the Alphabet and the Meta filing (D-2024-01, D-2024-02). I made one try each.
- For those five, the marks rest on what the brief records. Where the section says "original not opened on 2026-12-20", that is true.

## Table of the six briefs
Marks follow the order P (producer authority), M (method stated), O (objectivity and conflict of interest), D (date and currency), C (cites own sources). N = No concern, m = Minor, M = Major, n/a = Not applicable.

| Source ID | Original opened | My design class | My marks P / M / O / D / C | Count check | Verdict |
|---|---|---|---|---|---|
| D-2019-01 | No (403) | Grey; first-party engineering documentation, no stated method for its one number | N / M / m / m / M | Author 2, mine 2. The section's arithmetic equals its marks. | Fix finding 2. The marks stand. |
| D-2022-01 | No (403) | Grey (see finding 3) | m / M / M / m / M | Author 3, mine 3 | Marks confirmed. Finding 3 is a recorded judgment. |
| D-2024-01 | No (403) | Grey; issuer filing | N / N / m / N / n/a | 0 and 0 | Confirmed. See finding 5. |
| D-2024-04 | No (403) | Grey; executive statement without a method | N / M / **M** (author: m) / m / M | Author 2, **mine 3** | Corrections required (finding 1) |
| D-2024-02 | No (403) | Grey; issuer filing | N / N / m / N / n/a | 0 and 0 | Confirmed. See finding 5. |
| D-2024-03 | Yes; figures confirmed | Grey; issuer annual report | N / N / m / N / n/a | 0 and 0 | Confirmed. See finding 5. |

Check by check:

1. **Structure.** Each section has the template's ten items in order. The five grey-literature items are nested under "Grey literature only", an acceptable form. Every mark is an allowed value. Placement is after the limits or interpretation section and before the use or interpretation section, as in comparable briefs.
2. **Points (a) and (b).**
   - Treating all six as grey literature is right under the template. The three filings, the CEO remarks and the Google book report no research design. D-2022-01 is addressed in finding 3.
   - "Method stated: Not applicable" is used in none of my six. The marks for item 2 are No concern or Major.
   - "Cites own sources: Not applicable" is used for the three filings. It is an allowed value, and a primary financial statement has no outside claims to cite.
3. **Point 4.** The *Several results* trigger does not arise. No brief reports results with differing design, confounding or uncertainty, and no per-result marks are given.
4. **Point 5, product claims.**
   - D-2022-01: "GitHub Copilot, the subject of the communication" rests on the brief ("GitHub/Microsoft supply the tool") and the post's title in the brief. Fine.
   - D-2024-04: the section names no product. See finding 1.
   - The filings' sections say "the brief does not record what X sells". That is accurate and cites no source.
5. **Point 6.** The sections state no `Strong`, `Moderate` or `Weak` and decide no E3 cap. A script search found none.
6. **Wording rules.**
   - No "no effect", "no difference", "no funding" or "no conflict" appears.
   - "Not stated" is used with where the reader looked.
7. **Point (d).** No section cites a registered Source ID that its brief does not already use. The only ID is P-2023-01 in D-2022-01, which the brief already names. No `Current use` of another source changes.
8. **Point (c).** I read the registry rows and the files.
   - D-2025-05 is `Needs re-review` / `Needs re-verification`.
   - S-2025-01 is `Needs re-review` / `Needs re-verification`.
   - M-1984-01 is `Needs re-review` / `Needs re-verification`.
   - P-2024-02 is `Brief in progress` / `Not started`.
   - All four have `Last verified = —`. `terminology-provenance.md`, `2025-deloitte-legacy-citation.md`, `1984-the-goal.md` and `2024-dora-accelerate-state-of-devops.md` are unchanged in the diff. They are the only briefs without a checklist, and no other `Verified` brief lacks one.
9. **Point (e).** `project-provenance.md` is not in my part.
10. **Implementation record, CHANGELOG, memory.**
    - For my six the record's table matches the marks and counts: 2, 3, 0, 2, 0, 0.
    - The CHANGELOG sentence about the four non-`Verified` briefs is true. The work-record surfaces look consistent with the diff, and the gate passes.
    - The memory line has an imprecision (finding 6).
    - Finding 1 would change the D-2024-04 row and open point 2.

Sample and full checks: I fully checked every sentence of all six sections, so I drew no separate sample. Every number and quote was checked against the brief. Microsoft was also checked against the original.

## Findings

### 1. MATERIAL. D-2024-04: objectivity should be `Major concern`, three major concerns
- **Location:** `evidence/documentary/2024-google-ai-code-share-human-review.md`, lines 58–66 (objectivity bullet) and lines 74–77 (design class and count).
- **Problem:**
  - The rubric makes the mark `Major concern` where a vendor link is visible and the vendor sells tools or a service of the kind the source evaluates, "on the evidence of the paper or a registered source".
  - The link is visible: the brief says "Google is an AI user and supplier; this is its own statement". The remark reports AI generating more than a quarter of Google's new code.
  - The registered, `Verified` brief of D-2026-16 records that Google sells "an agentic development platform for software engineers (Google Antigravity)" and Gemini models through an API, in priced Google Cloud plans. That is a registered source, and its brief says so (lines 63–95). Its registry row states that its purpose is to let briefs record the product for this judgment. Other briefs cite it in their conflict-of-interest items.
  - The section avoids citing it, leaving the product question "open" and the mark `Minor concern`. The rubric does not support that mark when a registered source settles the question.
  - Open point 2 of the implementation record admits that D-2026-16 "could settle the Google question".
  - My mark is `Major concern`, so the count of major concerns is 3. The rubric says "A rater does not fill a gap from memory", so the mark must rest on a cited source, not on silence.
  - **Cost:** citing D-2026-16 adds the path of this brief as a use to D-2026-16's `Current use`. D-2026-16 is `Verified` (2026-12-20) with a machine-readable `Current use`, so the registry row and brief change and its integration audit resets. That is the added-use consequence the drafters avoided, and it needs the maintainer's decision.
- **Exact fix, if the maintainer approves citing D-2026-16.**
  1. Replace the objectivity bullet with:
     ```
       - Objectivity and conflict of interest: Major concern. "Google is an AI
         user and supplier; this is its own statement" (Limits, interests and
         dependence). A funding or conflict statement: not stated in the brief;
         original not opened on 2026-12-20. Product: Google Antigravity, an
         agentic development platform for software engineers, and access to
         Gemini models through an API, which Google sells in priced Google
         Cloud plans according to the registered source D-2026-16 (a page read
         on 2026-12-20; it shows what Google sold on that date, not earlier
         availability). Judgment: the remark reports the share of Google's new
         code that AI generates, and Google sells AI coding tools of that kind,
         so a vendor link is visible and the product is of the kind the remark
         describes; the rule gives `Major concern`.
     ```
  2. Replace the last bullet with:
     ```
     - Design class and number of major concerns (strength itself is derived per
       hypothesis, with fit, beside each matrix row): grey or vendor literature,
       a first-party executive statement without a stated method; three major
       concerns (method stated, objectivity, cites own sources).
     ```
  3. In `evidence/SOURCES.md`, add this brief's path to the D-2026-16 `Current use` (with "(conflict-of-interest item)"), and to its brief's `current_use`. Handle D-2026-16's re-verification and `verification_id` as `AGENTS.md` and `governance/status-model.md` require.
  4. In the implementation record, change the D-2024-04 row to O = M and a count of 3. Remove D-2024-04 from open point 2.
- **If the maintainer declines to cite D-2026-16:** the brief must instead say that the mark `Minor concern` is a decision to withhold a registered source's evidence, and the reviewer's disagreement goes to the maintainer.

### 2. MATERIAL. D-2019-01: unsupported fact
- **Location:** `evidence/documentary/2020-google-engineering-practices.md`, lines 34–36.
- **Text:** "First-party engineering documentation, a book edited by Google engineers and published by O'Reilly / Google".
- **Problem:** the brief gives the editors' names and the publisher "O’Reilly / Google". It does not say the editors are Google engineers, and I could not open the original to confirm. A fact the brief does not support is material.
- **Exact fix:** replace the text with:
  ```
  - Source kind: grey or vendor literature. First-party engineering
    documentation, a book edited by Titus Winters, Tom Manshreck and Hyrum
    Wright and published by O'Reilly / Google; "No treatment/control sample or
    measured AI effect is supplied by these chapters" (Citation, publication and
    access; Documentary purpose, scope and definitions).
  ```

### 3. NON-MATERIAL. D-2022-01: source kind is a judgment, recorded
- **Location:** `evidence/documentary/2022-github-copilot-productivity-communication.md`, lines 32–40.
- **Problem:**
  - The rubric says "Source kind follows design, not publisher". The brief names "a developer survey and a distinct controlled JavaScript HTTP-server task".
  - It records no design, assignment or analysis, and frames the source as "the vendor message" documented, not as an independent experiment.
  - I accept the grey treatment on what the brief records. With study items, selection, confounding, precision and transparency would be not stated, and conflict of interest `Major concern`. The count would rise to about six and the class would differ. Either way the derived strength is at most `Weak`.
  - This agrees with open point 4 of the implementation record, which is correctly flagged for the maintainer.
- **Fix:** none required. Optionally add to the Source kind bullet: "Treated as grey literature because the brief records no design for the survey or the task; if a reviewer reads the named 'controlled' task as a reported design, study items apply and selection, confounding, precision and transparency are `Major concern` as not stated."

### 4. NON-MATERIAL. Producer authority marks and the "track record" wording are not consistent
- **Location:**
  - `evidence/documentary/2020-google-engineering-practices.md`, lines 52–58.
  - `evidence/documentary/2022-github-copilot-productivity-communication.md`, lines 52–55.
- **Problem:**
  - D-2019-01 is marked `No concern` with "Track record is not stated in the brief".
  - D-2022-01 is marked `Minor concern` with the same sentence, justified by "not a peer-reviewed publication".
  - The rubric item is "producer authority and track record". The counts of major concerns are unaffected either way.
- **Fix:** none required to the counts. For tidiness, either mark D-2019-01 `Minor concern` or state in the D-2019-01 bullet why unstated track record does not lower an editors-and-publisher first-party description.

### 5. NON-MATERIAL. Financial filings: a parenthetical asserts inapplicability
- **Location:**
  - `evidence/documentary/2024-alphabet-financial-context.md`, line 72.
  - `evidence/documentary/2024-meta-financial-context.md`, line 76.
  - `evidence/documentary/2024-microsoft-financial-context.md`, line 75.
- **Problem:** "not stated in the brief (not applicable to an issuer's own filing)" asserts something about the original that no one opened, apart from the Microsoft page I opened. The rubric wants "not stated" with where the reader looked.
- **Exact fix:**
  - Alphabet and Meta: "A funding or conflict statement: not stated in the brief; original not opened on 2026-12-20."
  - Microsoft: "A funding or conflict statement: not stated in the brief; a reviewer's search of the annual report page on 2026-12-20 for 'conflict of interest' found none." Alternatively use the same wording as Alphabet.

### 6. NON-MATERIAL. Memory line wording
- **Location:** `governance/memory.md`, the newest line (2026-12-20, batch 4).
- **Problem:** "only one original opened (hosts refused)" is imprecise. The three financial filings were not tried (the implementation record says so), and the other hosts were refused.
- **Exact fix:** replace "only one original opened (hosts refused)" with "only one original opened (other hosts refused, the three financial filings not tried)".

### Not findings
- The work record's `independent_review` value.
- The six sections' `Date and currency` and `Cites own sources` marks, which I re-derived and accept.

## Outcome

**Corrections required.**

- Finding 1 changes a count of major concerns for D-2024-04. It also needs a maintainer decision about adding a use to D-2026-16.
- Finding 2 is an unsupported fact.
- The repository checks (validator, evidence-state check, 298 unit tests, RI, Gate) pass.
- The five other marks and their counts, and the three financial-filing marks, are confirmed.
- The Microsoft figures are confirmed against the original. The Alphabet and Meta figures are unconfirmed, as sec.gov refused the connection.

After correction, the reviewer needs to re-check only the changed bullets and the D-2026-16 changes.
