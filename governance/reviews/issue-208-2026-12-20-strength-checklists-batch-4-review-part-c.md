# Issue #208 AC-5 (strength checklists, batch 4): independent review, part C

- Reviewer model: claude-sonnet-5-5 (Sonnet 5.5). Neither claude-opus-5-5 (drafter) nor claude-fable-5-2 (records author). I had no access to author notes.
- Date: 2026-12-20.
- Reviewed head: 556848b (branch issue-208-checklists-batch-4). Base: main d6ff278.
- Authority: this report carries no user authority. The maintainer-decision statements in the record are the author's unverified statements.

## Start-of-work declaration
- Role: independent-reviewer (role-scoped reading under `AGENTS.md`, *Agent roles and harness*).
- Issue and scope: #208 AC-5, batch 4, part C. The author states that the maintainer approved it. I could not verify that from the repository alone. The approval is cited only in the work record's `human_decision`.
- Master plan: #143 (not re-read, outside a read-only review of five briefs).
- Flow: the status-model paragraph "Source strength checklist". No Flow D, because no finding, quote, number, locator, interpretation or state changes.
- Source IDs in scope: S-2023-01, S-2025-06, S-2025-02, S-2025-07, S-2025-04.
- Evidence review and integration audit: neither is required. Independent review is what this is.
- Content synchronization: the author declares it done. I checked the work record's non-applicable reasons only against the diff.
- Independent reviewer available: yes (me).
- Substantive-change discussion: not triggered by the diff. One mark disagreement is raised below for the maintainer.

## Read in full, from disk
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md` and `evidence/README.md`, each read line by line.
- `.claude/agents/independent-reviewer.md`.
- `governance/independent-review.md` and `governance/status-model.md`.
- `governance/hypothesis-evaluation.md`: the whole *Source strength rubric* section, lines 454–599.
- `governance/templates.md`: the *Source strength checklist* section, lines 88–113.
- The implementation record and the work record.
- All 5 briefs, every line including historical blocks.
- `evidence/SOURCES.md`: the 5 rows, plus the rows of D-2025-05, S-2025-01, M-1984-01 and P-2024-02.

**Gap on two files.** The mandatory list includes `.claude/skills/independent-review/SKILL.md` and `.claude/skills/validator-pitfalls/SKILL.md`. Both were given to me in full in the task prompt, which carries their complete text. My bash call opened them only with their output discarded to /dev/null, so I have no on-disk read of either file. If the brief requires an on-disk read of these two, the strict outcome is `Review unavailable`. I judge the prompt copies sufficient and state the gap openly.

## Commands and scripts run
- `/tmp/rvc_diffcheck.py`: compares each file with `git show d6ff278:<path>` and confirms one contiguous inserted block.
- `python3 -m tools.repository_validator` → "Repository contract passed."
- `python3 -m tools.evidence_state_check` → "Evidence-state integrity passed."
- A script listing every evidence brief without `## Source strength`, and a section-position tally across all briefs.
- grep of the inserted text for Source IDs, `Strong`/`Moderate`/`Weak`, E3 and the banned phrases.
- One `curl -sL` per original URL, in `/tmp/rvc_dl`. All five hosts were refused by the proxy with HTTP 403. I did not try to get around that.
- Not run: the unit test suite, RI verify and the Repository Gate. They are outside the checks I was asked for.
- `tools/claim_check.py` (E7): **not checked**. No original text was available.

## Table of the 5 briefs
Marks are the five grey-literature items in order: producer authority, method stated, objectivity and conflict of interest, date and currency, cites own sources. M = Major concern, m = Minor concern.

| Source ID | Original opened | My design class | My marks | Count (drafter / mine) | Verdict |
|---|---|---|---|---|---|
| S-2023-01 | No (www.thoughtworks.com, 403) | grey literature, no stated method | m, M, M, m, m | 2 / 2 | Agree |
| S-2025-06 | No (www.bain.com, 403) | grey literature, no stated method | m, M, M, m, M | 3 / 3 | Agree |
| S-2025-02 | No (www.banandre.com, 403) | grey literature, no stated method | M, M, m, m, m | 2 / 2 | Agree |
| S-2025-07 | No (aws.amazon.com, 403) | grey literature, no stated method | m, M, M, m, m | 2 / 2 | Agree |
| S-2025-04 | No (www.softwareseni.com, 403) | grey literature, no stated method | m, M, **m**, m, m | 2 / **1** | **Differ (Finding 1, material)** |

Because no original was opened, I confirmed no fact against an original. Every fact below was checked only against the brief. "Original not opened" is recorded for all five.

## Checks by number

**1. Diff and shape.**
- Each file differs from base only by one contiguous inserted `## Source strength` section. Sizes: 52, 52, 51, 48 and 51 lines.
- Each has the template's ten items in order. Every mark is an allowed value.
- Position matches 47 existing briefs: after the AC-2 hypothesis-cards section and before "What the source does not establish" (S-2023-01, S-2025-06, S-2025-07). S-2025-02 and S-2025-04 sit before "Repository integration audit", which matches the other briefs that lack such a section.
- The four non-`Verified` files are untouched. `evidence/SOURCES.md` is unchanged.

**2. Sentence-by-sentence against the brief.** I found no unsupported fact, with one wording nit (Finding 2). All quoted phrases appear in the brief:
- "No funding statement is given" (S-2023-01).
- "No funding or method statement" (S-2025-06).
- "Publisher incentives/funding are not disclosed in the inspected article" (S-2025-02).
- "No funding statement beyond authorship by an AWS employee" (S-2025-07).
- "SoftwareSeni sells development-team capacity and the current article promotes that service" (S-2025-04).

Each "original not opened … refused by the proxy" statement is true. My own attempts were also refused.

The "not stated" phrases name where the reader looked, but only inside the brief. None of them says there is no funding or no conflict. The funding and conflict phrases are quotations of the brief. No non-significant result is mentioned in these five briefs.

**3. Re-derived marks.**
- Producer authority follows the convention of batches 1–3: a named author or organisation gets Minor (for example the GitClear, Faros and Horn briefs), and no identifiable author gets Major. S-2025-02 is therefore Major.
  - Under a literal reading of "unstated = Major", the named-author Minor marks would also be Major. That would change counts, but it would also change batches 1–3, so I treat it as convention, not a finding.
- Method stated is Major for all five. That is correct: no stated method, and the brief records nothing more.
- Objectivity, including the product and judgment:
  - S-2023-01: Thoughtworks "software-delivery and AI services"; the essay is on GenAI-assisted delivery; Major is defensible.
  - S-2025-06: Bain AI-transformation consulting; the report evaluates lifecycle GenAI adoption; Major.
  - S-2025-07: AWS and Kiro, an AI coding tool, which is of the kind evaluated; Major.
  - S-2025-02: the brief records no product, so Minor is right.
  - S-2025-04: Minor (Finding 1).
- Date and currency is Minor for all five. Cites own sources:
  - S-2025-06: Major (unsourced 10–15%, "two in three", "three in four" and 25–30%).
  - The other four: Minor.
  - S-2025-02 is the closest call. The brief records that the article names its subject and attributes quotations, but not whether it links them. I accept Minor.

**4. Per-result marks.** The trigger is not met in any of the five, since no brief reports several results with differing design or uncertainty. No per-result bullets are used. Every last bullet states the class and a count equal to the marks.

**5. Company product claims.** No registered source covers any of them. I grep'd `SOURCES.md`: the only hits are the five sources themselves, and there is no Kiro entry. All five claims rest on the brief's record of the paper:
- Thoughtworks services;
- Bain AI-transformation consulting;
- AWS tools and Kiro;
- SoftwareSeni team capacity;
- Banandre (none recorded).

I could not confirm any of them against an original (see non-material Finding 3).

**6. Strength and caps.** No `Strong`, `Moderate`, `Weak` or E3 text appears in the added lines.

**(a) Grey-literature treatment.** Right for all five. None reports a research design of its own, and "source kind follows design, not publisher". The six study items are correctly `Not applicable` with pointers.

**(b) "Method stated: Not applicable."** None of my five uses it. All are Major, which is correct because the sources are essays or commentary with no stated method.

**(c) Unverified briefs.** Confirmed from the registry rows:
- D-2025-05: `Needs re-review`, `Needs re-verification`.
- S-2025-01: `Needs re-review`, `Needs re-verification`.
- M-1984-01: `Needs re-review`, `Needs re-verification`.
- P-2024-02: `Brief in progress`, `Not started`.

None of the four files changed. My script finds exactly four evidence briefs without a checklist, and all four are not `Verified`.

**(d) Source ID citations.** Only S-2025-02's section names a Source ID: P-2025-08, which the brief already relies on at line 29. No new use is added.

**(e)** Not in my part.

## Other statements checked
- Implementation record table rows for my five sources match the briefs and the marks. Open points 2, 3, 6, 7 and 8 are accurate for my five. Point 9 on position is accurate.
- The record's open point 3 itself lists S-2025-04's `Major concern` as a judgment call, which is what Finding 1 disputes.
- The CHANGELOG entry ("Every `Verified` brief now carries a checklist; the four briefs still without one are not `Verified`") is accurate.
- The memory line is accurate for my five.
- The work record's `independent_review` value is not a finding.

## Findings

**1. Material. S-2025-04, objectivity mark and count.**
- File: `/tmp/rvb4/evidence/secondary/2025-softwareseni-review-synthesis.md`, lines 75–82 and 93–95.
- Problem: the bullet marks `Major concern` by "counting" development-team capacity as "a service of the kind the article evaluates". The article evaluates the review cost of AI coding speed gains, per the brief's own text. The rubric makes a link `Major` only where the vendor sells tools, or a service of the kind, that the work evaluates (the maintainer's words: "Major only if the company sells tools of the kind studied"). Team capacity is not AI tooling and not an AI service, and the brief records nothing that makes it one. The justification is circular ("counted here as…"), so I do not accept it. With `Minor concern` the count falls from 2 to 1.
- Fix (replace the objectivity bullet):

```
  - Objectivity and conflict of interest: Minor concern. "SoftwareSeni sells
    development-team capacity and the current article promotes that service"
    (Limitations/interests). A funding or conflict-of-interest statement is
    not stated in the brief; original not opened on 2026-12-20. Product:
    SoftwareSeni's development-team capacity; judgment: a vendor link is
    visible, but the service sold is development-team capacity, not tools or
    a service of the kind the article evaluates (the effect of AI coding
    speed gains on review cost), so `Minor concern`, not `Major concern`.
```

and the last bullet becomes:

```
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; one major concern (method stated).
```

- Companion fix: in `governance/reviews/issue-208-2026-12-20-strength-checklists-batch-4-implementation.md`, change the S-2025-04 row of the Secondary table to `m | M | m | m | m | 1` and reword open point 3. If the maintainer rules that team capacity is "of that kind", the section stands as written and this finding falls.

**2. Non-material. S-2025-04, "examples" wording.**
- File: `/tmp/rvb4/evidence/secondary/2025-softwareseni-review-synthesis.md`, lines 49–50 and 91–92.
- Problem: the brief says the review-time examples "include 91% and 26%", but the section reads "examples, 91% and 26%" and "its examples are 91% and 26%". That implies a complete list.
- Fix: line 49–50 becomes "its review-time examples, which include 91% and 26%, are the article's secondary claims"; line 91 becomes "its examples include 91% and 26%, not an original 2–3× estimate".

**3. Non-material. Unconfirmed product claims.**
- Files: all five sections' objectivity bullets.
- Problem: every company-sells-X statement rests on the brief and no original was opened. No registered source covers any of them. This is recorded as unresolved, not validated.
- Fix: no text change. Once an original can be opened, confirm that the brief's product statements are on the page.

## Outcome
**Corrections required.** One material finding: S-2025-04's objectivity mark and count. The other four briefs are consistent with my re-derivation. Findings 2 and 3 are non-material.

This outcome does not rest on the two on-disk reads noted above. If the maintainer needs them on disk, the strict outcome is `Review unavailable`.

**Where my reading differs.** For three briefs (S-2023-01, S-2025-06, S-2025-07) I agree with the author's `Major concern`. They were closer calls, and the maintainer already has them as open point 3. Under a literal reading of the rubric's "unstated = Major" rule, the Minor marks for producer authority and for S-2023-01's and S-2025-07's cites-own-sources could be argued up. That reading would apply repository-wide, so I leave it to the maintainer.
