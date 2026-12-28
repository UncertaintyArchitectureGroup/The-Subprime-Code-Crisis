# Issue #236, step 4 (first part): independent review 1, part B — P-2026-12, the two pre-registration records and the records of the change

**Outcome for part B: Corrections required.** There are three material findings (B-M1 to B-M3) and nine non-material points.

- **Reviewer:** `claude-sonnet-5-6`, a Claude-family model, in a clean subagent session.
- **Author of the change:** `claude-opus-5-6`.
  - The remedy split text is by `claude-fable-5-2` (approved by the maintainer).
  - The rules, the HUM-3 card up to 27 December and the rows are by `claude-fable-5-2`.
  - The P-2026-12 findings are by `claude-opus` (25 December) and `claude-fable` (27 December).
- **Date and time:** 2026-12-28, 14:12 UTC (`date -u`).
- **Reviewed:** head `3418e76f319b4e9fcb5c29b624b9f29d62666000`, base `3a30547836db3f55cc417dfb7dbebe72a233e03c`, in `/tmp/rv236s4-b1`.

## Start-of-work declaration
- **Role:** independent-reviewer. **Issue:** #236 step 4, first part (plan #143). **Flow:** D for P-2026-12, with same-PR final verification.
- **Read in full:**
  - `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file, both skills.
  - `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
  - `evidence/README.md`, `governance/work-records/README.md`, the P-2026-12 brief.
  - The occurrence pre-registration record and the implementation record.
- **Read in part:**
  - `hypothesis-evaluation.md` from line 459 to 1200.
  - The relevant sections of `templates.md`.
  - Diffs and changed passages of the other files.
- Read-only. Nothing was edited, committed or commented.

## Originals opened
- `https://arxiv.org/abs/2607.01904`: four versions; v4 (1 December 2026) is the latest.
- `https://arxiv.org/pdf/2607.01904v4`: SHA-256 `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`, which matches the brief. 19 pages, whole text read. Page 8 was viewed at 300 dpi and the Figure 7 inset at 1200 dpi.
- `https://github.com/CMUSTRUDEL/2x-mandate` at `eb565755e3c3d950639912aa19573035c0b13168`. **Nothing from the clone was executed.** It was read with git, grep, awk, cat and one `python3 -I` quote search from a script outside the clone.
- Issue #236: body and comments 8116896396, 8125325449 and (partly) 8127270138. PR #244 review comments.

## Commands and results
| Command | Result |
|---|---|
| `repository_validator` | "Repository contract passed" |
| `evidence_state_check` | "Evidence-state integrity passed" |
| `hypothesis_register.py check` | register matches |
| RI `verify` | fresh |
| `unittest` | 464 tests, OK |
| `repository_gate.py --base 3a30547` | fails with one issue only: "Verified transition introduced for P-2026-12, P-2026-13 requires work record independent_review = \"Confirmed\"" (expected) |

**claim_check, brief against my v4 text** (text SHA-256 `b344e46e…22d24`). Quotes: 97 found, 49 not found, 0 not checked. Numbers: 612 found, 15 not found, 0 not checked. These match the counts in the implementation record.

The 49 quotes not found in the v4 text:
- 32 are code, README or commit quotes (brief lines about 698–989). All were found in the repository.
- 15 are v3 quotes (lines 1043–1066). **Not checked**, because v3 was not opened.
- 2 are the Figure 7 caption (line 575; hyphenation, verified on the page image) and the p. 8–9 sentence (line 619; verified).

The 15 numbers not found:
- 6 are readings off the inset.
- 1 is the 2.3 of the removed check file.
- 8 are v3 values, **not checked**.

## Items 1 to 11

**1. Labels and marks.**
- (a) Passes. The matrices in the built register are identical at base and head, and so are the summary and gap-map sections. Under `research/` only the HUM-3 `card.md`, `state.toml` and `nodes/REV.md` changed.
- (b) The marks that are given hold, including `Major concern` for confounding on the inset. There is one gap: B-M3.
- (c) "No derived strength changes" holds. All 11 rows that cite P-2026-12 were checked. Ten are `Weak`. The REV-1 review-process row stays `Moderate`: review lead alone gives one major concern, and total cycle time keeps its mark.
- (d) I found no obligation to change a label, reason or strength in this change.

**2. New passages from v4.** The quotations are exact and the pages are right. My own inset readings agree with the brief's:
- "All reviews": .21, .35, .41, .32, .38, .42, .56, .55 and about .65 for months one to nine.
- "Substantive": .13 to .40.

The code statements about the inset are correct (`figure_data.R:22-23, 41, 114-132`; `04_figures.R:433-441, 466-475`). The repository reading is valid and marked as such.

**3. The `is_generated` bullet.** It is correct against the code (`05_supplement.R:210-211, 250, 281, 284`; README:169). One locator is wrong (B-N1).

**4. Carried-over points.** N1, N2, N3 and N5 were applied as the earlier reviewer wrote them, with the listed differences. N4 is recorded. The review comment from PR #244, note 10 and the two measurement sentences were applied.

**5. Occurrence record entries.**
- The facts check out against the original, the brief and the labelling records.
- The calendar figures are right (20 to 23 weekdays, mean 21.74; 8% below, 6% above).
- exp(0.099) = 1.104.
- The size of one tenth is stated as needing approval.
- Points B-N2 to B-N5.

**6. Causal record.** A script comparison of the remedy entry with section 3 of the approved proposal shows 74 identical lines; only the heading level differs. The values entry is consistent with the rules, and its statement that it changes no row's reading holds. Point B-N6. I could not check the time 16:59:57 or the title of the decision card.

**7. HUM-3 card and `state.toml`.** The new sentences are true apart from B-N2, and rule 9 is kept. "Next" and `next_action` are incomplete (B-M1).

**8. Authority and scope.** A needed approval (the size) is missing from "Next" (B-M1). I found no approval claimed that the issue does not show. Items left for later are not all named (B-N7).

**9. State and flow.** The front matter (`Reviewed brief`, `Verified`, 2026-12-28, `verification_id` `issue-236-2026-12-28-hum3-briefs-review`) matches the registry, and the history has its notes. `Reviewed brief` is right for P-2026-12. The same-PR flow condition holds only once a review record under that name covers both parts and both are `Confirmed`.

**10. Records.** The work record says `Review unavailable` with a comment, which is valid. I found nothing that says a review of this change has been done. One false sentence (B-M2) and one omission (B-N8).

**11. Commands.** Reported above.

## Material findings

### B-M1. A needed approval is missing from "Next"
The occurrence record says the size of one tenth needs the maintainer's approval before any row is labelled. The implementation record and `governance/memory.md` say so too. The card and `state.toml` name only the three texts.

- `research/hypotheses/HUM-3/card.md:897`
  - Present: "Next under #236: the maintainer's answer on three replacement texts for the rule fixes; then"
  - Replace with: "Next under #236: the maintainer's answers on the size of the change for the occurrence part (one tenth) and on three replacement texts for the rule fixes; then"
- `research/hypotheses/HUM-3/state.toml:9`
  - Present: "#236, step 4: after the maintainer's answer on the three replacement texts for the rule fixes, the four matrices"
  - Replace with: "#236, step 4: after the maintainer's answers on the size of the change for the occurrence part and on the three replacement texts for the rule fixes, the four matrices"

Then rebuild the register and RI.

### B-M2. A false sentence in the implementation record
`governance/reviews/issue-236-2026-12-28-hum3-step-4-preparation-implementation.md:298-299`

Present: "Other mentions of "He et al." in briefs and cards are of the Cursor study P-2025-12, not of P-2026-12."

This is false. For example, `research/hypotheses/nodes/COD.md:80` ("median PR size in He et al.'s enterprise panel (35 to 61 lines)"), `:167` and `:182` are P-2026-12. So are many places in `nodes/REV.md` (62, 65, 77, 99, 140, 254 and on), the HUM-3 card (about lines 166–499) and the register.

Replace with: ""He et al." without the ID stands for P-2026-12 in several places of the HUM-3 card, the COD and REV cards and the system model, and for the Cursor study P-2025-12 in others (COD, REV and DES cards). The mentions of P-2026-12 are among the uses in the brief's table; nothing in them rests on what changed here, except in the HUM-3 card, changed here."

### B-M3. Some named results lost their measurement mark
Location: `evidence/primary/2026-he-enterprise-2x-mandate.md`, "Source strength" (from line 1236).

The single source-level `Minor concern` for measurement was replaced by marks per result. The following now have none, and the rubric counts a blank as `Major concern`:
- PR types (Table XI)
- the working-time measures (Table XII)
- usage tiers (Figure 5)
- the model-release terms (Table XIII)
- Claude Code spend (Figure 13)

Some of these also lack a design class or a confounding mark. The month-effects column of Table X, which the HUM-3 premise judgment uses (+0.11, +0.06), has no confounding mark. This also makes "a measurement mark for each named result" and CHANGELOG's "The other results keep `Minor concern`" untrue. No current row relies on these results, so no strength changes.

Exact fix:
- **Measurement.** After the bullet that begins at line 1328 ("merge rate, revert rate and follow-up fixes, …"), add:
  "  - PR types by title (Table XI), the working-time measures (Table XII), the usage tiers (Figure 5), the model-release terms (Table XIII) and Claude Code spend (Figure 13): Minor concern, the mark that they had until 2026-12-28. PR types are read from titles, commit prefixes and branch names, 33% match no pattern and no ground truth is available (Suppl. E-B, p. 18); the working-time measures overstate any change in hours (Suppl. E-C, p. 18–19)."
- **Design.**
  - In the first bullet, change "merge and revert rates (Tables I, IX, X; main estimate)" to "merge and revert rates, PR types, the working-time measures and the model-release terms (Tables I, IX–XIII; main estimate)".
  - In the descriptive bullet, add "the usage tiers (Figure 5), Claude Code spend (Figure 13) and the raw before/after growth per developer and per engineer".
- **Confounding.**
  - At line 1268, change "(main estimate; Table IX)" to "(main estimate; Table IX) and the month-effects column of Table X, PR types, the working-time measures and the model-release terms".
  - Add the usage tiers and spend to the descriptive-series bullet (`Major concern`).
- **Design class and major concerns** (from line 1362), add:
  "  - PR types, working-time measures and model-release terms: quasi-experimental; none;
    - usage tiers, Claude Code spend and the raw growth per developer and engineer: descriptive; two (confounding, precision);"

## Non-material points

**B-N1. Wrong locator.** Brief line 997: "(caption of Table X, p. 18)". The words are in the introduction of Supplement E, not in the caption. Change to "(Suppl. E, introduction, p. 18)".

**B-N2. The point at nine holds later months too** (`pmin(rel, 9)`).
- Occurrence record line 114: change "+0.66 at nine;" to "+0.66 at the last point, which holds month nine and all later months;".
- Card line 733: change "nine months after it" to "nine months or more after it".
- CHANGELOG line 6: change "nine months later" to "nine months or more later".
- Rebuild the register.

**B-N3. Size entry, *Limits*** (occurrence record line 103). Only P-2026-12 is named as known. Add: "The result of P-2026-31 (0.099 on a log(1 + x) scale, a ratio of 1.10), which stands at the size, was known too; it is from a setting that the label does not name."

**B-N4. Indicator entry** (line 112). Add: "So the about 90% that the field above quotes cannot be confirmed as the share with that label; by the published code the plotted share is an upper limit on it (brief, *The series behind Figure 2*)."

**B-N5. "What version 3 changes"** (line 116). "Where *What would remove each* asks for more … it still applies" can be read two ways. Add: "So for `denominator-undefined`, `definition-change` and `sample-change` the counts in both periods are asked for in addition to what rule 5 names; `selective-reporting` is read by rule 5." This states a reading, so the author or maintainer should confirm it is the intended one.

**B-N6. Values entry** (causal record, entry at line 135). Add: "The rule under *A benefit* in the entry above, that a gain with a detected loss in later understanding or detection is not a benefit, stays as written."

**B-N7. "What did not change"** (implementation record, lines 206–214). Add: "Also left for that change, or a later one, by section 8 of the proposal: current-state sentences that say "three causal parts", the disclosures of its section 5, and the briefs' lines that state a judgment or label. Step 4 of #236 says "each under its own review"; here one review serves both briefs."

**B-N8. Brief audit bullet** (lines 1576–1578). The "Changed in the same change" list omits the causal record. After "(dated entries)" add ", the pre-registration record of the causal parts (dated entries, which name the source's remedy row)".

**B-N9. Inset paragraph** (brief, about line 593). "in months in which they authored a PR" should be followed by ", and only those with at least three such months" (`04_figures.R:437`).

## Matters for the maintainer
- **The size of 1.10 awaits approval.** Both reasons given are correct as stated. The calendar reason compares a month with an average month; between two single months the calendar alone can differ by 15% (23/20). It remains a convention.
- A source that reports only shares of respondents gives no ratio to hold against this size.
- One review record, `issue-236-2026-12-28-hum3-briefs-review`, has to cover both parts.
- The three replacement texts for the rule fixes are still undecided.
- I saw approval wording in issue #236 ("Approve as proposed", "Approve all five", "Approve, strict reading"). The decision cards and their times rest on the author's account.
- The strength marks are author judgments.

## Limits of this review
- I am a Claude-family model. My model, `claude-sonnet-5-6`, made two of the three reviews of the change of 2026-12-27 to this brief, and one of the two labellings and one of the two strength ratings of the HUM-3 rows on 2026-12-26.
- v1 to v3 were not opened, so the v3 quotes and values are not checked.
- The code was read, not run, and there are no data. Earlier code commits were only searched for quotes, not reviewed as diffs.
- The decision cards are not visible to me. Comment 8127270138 was read only in part.
- **Not checked (part A):** the P-2026-13 brief and row, its sentences in the card, records and CHANGELOG, and the "laboratory" entry.
- Fully checked: the changed passages of the P-2026-12 brief, the record entries in scope, the card changes and the records of the change. The unchanged parts of the brief were read, but not re-verified claim by claim beyond the claim_check run.

## Independent review record (fields of `governance/templates.md`)

| Field | Value |
|---|---|
| Primary agent | `claude-opus-5-6` (split text by `claude-fable-5-2`) |
| Independent reviewer / model | `claude-sonnet-5-6`, clean subagent session |
| Access to author's notes | none |
| Flow | D, same-PR final verification |
| Materials and originals | as listed above |
| Recomputation and checks | claim_check; weekday count; matrix comparison; remedy-text comparison; inset re-read |
| Rival or diagnostic check | no matrix conclusion changes |
| Review round | 1 |
| `verification_id` | `issue-236-2026-12-28-hum3-briefs-review`, not confirmed |
| Model-diversity check | unavailable |
| Outcome (part B) | Corrections required |
| Discrepancies | B-M1 to B-M3, B-N1 to B-N9 |
| Corrections completed | none |
| Human decision required | the size of one tenth, plus the matters above |
| Review date | 2026-12-28 |

**Outcome: Corrections required**
