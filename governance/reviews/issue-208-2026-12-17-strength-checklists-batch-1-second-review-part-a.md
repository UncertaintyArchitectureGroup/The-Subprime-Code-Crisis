# Issue #208 (strength checklists, batch 1): second independent review, part A

- Reviewer model ID: claude-sonnet-5-5. I am neither author model: the rule text, records and corrections are claude-fable-5-2, and the checklists were drafted by claude-opus-5-5. I am the same model as the first reviewer, in a new session.
- Date: 2026-12-17
- Reviewed head: 1823e64 (worktree /tmp/rv208b, base main 95895fb, first-review head 7f79422)
- Part A: P-2026-04 (Chen–Stratton), P-2024-03 (Cihan), P-2026-11 (Singh), P-2025-11 (Faros), P-2026-16 (Linux Foundation), plus the rule text and the two entry-point files.
- I could not see the maintainer's second decision card. I checked only that the rule text, the author's record and the work record quote it the same way. They do: "Major only if the company sells tools of the kind studied." (the work record adds "Needs a judgment per source."; the rule text does not).

## Outcome: Corrections required

One material finding (1) and six non-material findings (2 to 7). Two `Corrections required` outcomes now exist on this change. Under `governance/independent-review.md` (Round limit), the remaining findings, the author's position and mine go to the maintainer, not to a third author-only round.

## What I read

In full, from disk:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- `AGENTS.md` (511 lines)
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/hypothesis-evaluation.md`, *Source strength rubric* (lines 454–576, to its end)
- `governance/templates.md`, *Source strength checklist* (lines 88–112)
- the author's record `...batch-1-implementation.md` (111 lines)
- my first-review report, part A (181 lines)
- the complete `## Source strength` section of all five briefs
- `.claude/skills/flow-a-intake/SKILL.md` and `.claude/agents/strength-rater.md`
- the diffs `7f79422..1823e64` for the rule files, the entry points, the work record and `governance/memory.md`
- the five brief diffs `95895fb..1823e64` and `7f79422..1823e64`

In part only:
- The rest of each brief. I read the lines needed for the delta (Cihan §III–VI, Singh §4, LF citation and design, Chen–Stratton nothing outside the checklist, since its text did not change after 7f79422).
- `governance/hypothesis-evaluation.md` and `governance/templates.md` outside the named sections.
- `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md` and `evidence/SOURCES.md`, which this task did not require.

## Commands and originals

- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- RI `verify`: fresh.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- Structure script (Python, run in the worktree) over the five briefs:
  - Each has 10 labels in template order.
  - The count of `Major concern` marks equals the last bullet: Cihan 2, Singh 1, Faros 2, LF 4, Chen–Stratton 5.
  - No `##` heading inside any section.
  - `git diff 95895fb 1823e64 --numstat` gives 0 deletions in each brief and one hunk, all added lines starting at `## Source strength`.
- Originals opened by me:
  - Cihan, arXiv 2412.18531v2 PDF, `pdftotext -raw`, SHA-256 13b10e8d73247839c1ab3a5aa261134e4c19e0a19879571f3081f8e8f19edfa7. `claim_check.py`: quotes 4 found / 3 not found, numbers 38 found / 0 not found. The three misses are abstract-page quotes at brief lines 102, 103 and 106, outside the checklist.
  - Singh, arXiv 2604.19931v1 PDF, `pdftotext -raw`, SHA-256 1f98fe9b7a94fd6d9db86f460eb558ef78d10e396f8b491f3009223562bb66bf. `claim_check.py`: quotes 7 found / 1 not found (the β̂ glyph quote at line 67, outside the checklist), numbers 80 found / 0 not found.
- Not opened by me:
  - Chen–Stratton original: not checked (`claim_check` not run).
  - Faros page: not checked.
  - LF PDF: the host refused the connection (HTTP 403 through the proxy). The LF report page was read only through WebFetch as a stored copy (retrieved 2026-10-25): Red Hat listed as sponsor, foreword by Brian Proffitt of Red Hat, no funding or conflict statement. This is not a byte-level original. `claim_check` not run for LF.
  - The Red Hat product page and the Learning Data Insights site were read through WebFetch as helper-model readings, not originals.

## Status of each first-review finding

| First review | Status |
| --- | --- |
| 1 (material): COI rule said more than the decision | Resolved in form. The rule now gives the decided wording, quotes the second decision card, and marks the other two readings as the author's proposals. Two points remain: finding 2 (the gloss goes beyond the quoted words) and finding 1 (the P-2026-16 mark under the decided reading). P-2026-11 stays `Minor`; I agree (see re-derivation). |
| 2 (material): precision rule against derivation rule 1 | Resolved. My sentence appears verbatim in the rule. The template per-result note is applied verbatim. |
| 3: per-result precision in Cihan, Singh, LF | Applied with my texts. I re-read Cihan §IV-C.3: per-project t-test p-values, no interval anywhere in the paper. Singh β̂ = 1.096, SE = 0.37, p = 0.003 and p = 0.18 are in the original. |
| 4: Faros "no uncertainty" | Applied verbatim. |
| 5: locators | Applied for Cihan confounding and Singh measurement. The rest are listed as not applied in the record, which is acceptable. |
| 6: rule gaps | Applied: the "Items not named here" sentence, the grey-item sentence and the E3 sentence. The first of these is now ambiguous (finding 3). |
| 7: status-model paragraph | The E6 sentence is applied. The maintainer-approval point is listed as not applied, with the author's reason (a proposal, decided by merge). Acceptable as a disclosed position. |
| 8: "No conflict is evident." in unchanged brief text | Listed as not applied. Acceptable. |

## Findings

**1. Material. P-2026-16 (LF survey), conflict of interest: I differ under the decided reading, and the count changes from 4 to 5.**
- Location: `evidence/primary/2026-linux-foundation-oss-genai-survey.md`, `## Source strength`, items "Conflict of interest" and "Design class and number of major concerns".
- A sponsor link is visible: Red Hat is the credited sponsor, a Red Hat author wrote the foreword, and Red Hat is a distribution partner (brief lines 84, 104, 237).
- The decided reading counts a link when the company "sells tools of the kind studied", and the maintainer added "Needs a judgment per source."
- The brief marks `Minor` only because it "records no product of a sponsor that the result could promote". That is a gap in the brief, not a judgment. I did not find any record that anyone checked what Red Hat sells.
- Red Hat's own page describes a generative-AI coding assistant, "included with your Ansible Automation Platform subscription" (https://www.redhat.com/en/technologies/management/ansible/ansible-lightspeed, helper-model reading, 2026-12-17). The survey asks about generative AI in open-source contribution (AI-generated PRs, review time, time savings). That is a tool of the kind studied.
- By the decided reading I would mark `Major`. Design class stays descriptive and strength stays `Weak`, but the count changes.
- The author's record names this judgment as "least sure". If the maintainer reads "kind studied" more narrowly, the brief must still record the basis for `Minor`.
- Fix, replace the conflict-of-interest item with:

  "- Conflict of interest: Major concern. Sponsorship is disclosed: the report page credits Red Hat as sponsor and lists LF Research, Futurewei, OpenSSF and LF AI & Data as participating organizations; the foreword is by a Red Hat author. Whether the report has a separate conflict-of-interest statement is not recorded in this brief; original not reopened on 2026-12-17 (host not reachable). Red Hat sells a generative-AI coding assistant, included in its Ansible Automation Platform subscription (Red Hat product page, read through a helper model on 2026-12-17), which is a tool of the kind the survey asks about, so the link counts under the decided reading (maintainer decision card of 2026-12-17)."

- And replace the last bullet's tail with: "descriptive; five major concerns (selection, confounding, measurement validity, precision, conflict of interest)."
- Update the author's record row for P-2026-16 (`Major`, 5) and its "least sure" line accordingly.
- Alternative if the maintainer rules Red Hat's product is not of the kind studied: keep `Minor`, delete "The brief records no product of a sponsor that the result could promote." and write "Red Hat sells ...; the maintainer judged this not of the kind studied (date)". Either way the judgment is recorded.

**2. Non-material. The first reading is presented as decided but says more than the quoted words.**
- Location: `governance/hypothesis-evaluation.md`, *Concerns*, Conflict of interest, first sub-bullet.
- The decision is "Major only if the company sells tools of the kind studied. Needs a judgment per source." The bullet says "product or service", adds "so that the result could promote it" and adds "the product need not be the one studied". It drops the per-source judgment. These are the same kind of additions that made first-review finding 1 material.
- Fix: replace the sub-bullet with:

  "- a link counts when the vendor or sponsor sells tools of the kind the study evaluates (the maintainer's words; the product need not be the one studied, and a service counts when it is of that kind, which are the author's readings in #208). The brief records the product and the judgment for each source (study item 6);"

**3. Non-material. "Other items" refers to "the first rule of this paragraph", which now reads as the conflict-of-interest bullet.**
- Location: same section, bullet "Other items", last sentence.
- Since the list was inserted, the first rule of the paragraph "What the source itself leaves unstated is marked by these rules" is the conflict-of-interest rule, under which "no statement" is `Minor`. The author's record and the intended rule say unstated items stay `Major`.
- Fix, replace the last sentence with: "Items not named here follow the rule in the first paragraph above: an item that the source does not state and the brief does not record is `Major concern`."
- In the same section, "Several results": replace "the design bullet and the item give a class or mark" with "the design bullet and the confounding and precision items give a class or mark".

**4. Non-material. The two entry-point files omit the decided qualifier.**
- Locations: `.claude/skills/flow-a-intake/SKILL.md` (item 4, last bullet) and `.claude/agents/strength-rater.md` (item 3).
- Both say "(no funding or conflict statement is `Minor concern` unless a vendor or sponsor link is visible)". The rubric's decided reading now counts only a link to a company that sells tools of the kind studied. A rater following the shorthand would mark Singh's Learning Data Insights affiliation `Major`. Learning Data Insights' site lists no products or services; helper-model reading, stored copy of 2026-10-22.
- Fix, in both files replace that parenthesis with: "(no funding or conflict statement is `Minor concern`; `Major concern` only where a vendor or sponsor link is visible and the company sells tools of the kind the study evaluates)".

**5. Non-material. The template does not carry the per-result rule beyond the precision line.**
- Location: `governance/templates.md`, *Source strength checklist*, the `Design (studies)` line and the last line of the template block.
- The rule says the design bullet and the last bullet also give a class and a count for each named result. The template names this for precision only.
- Fix: change the design line to `- Design (studies): randomised / quasi-experimental / observational with controls / descriptive, survey or case study (a class per named result where designs differ)`. Change the last line to `- Design class and number of major concerns (a count per named result where marks differ; strength itself is derived per hypothesis, with fit, beside each matrix row):`.

**6. Non-material. Chen–Stratton and Singh conflict-of-interest items do not record the "kind" judgment.**
- Location: `evidence/primary/2026-chen-stratton-firm-production.md`, `## Source strength`, "Conflict of interest".
- The item rests on the E3 cap but does not say what Jellyfish sells. I agree with `Major`: Jellyfish sells engineering analytics, including AI-impact measurement (maintainer decision of 2026-12-16), and the data partnership is stated on the title page. The count of 5 is unchanged.
- Fix: append to the item: "Jellyfish sells engineering-analytics products, which the rubric's E3 cap treats as the vendor link of this study (maintainer decision of 2026-12-16); the link counts under the decided reading."
- Location: Singh brief, "Conflict of interest". The phrase "no link to a product the result could promote is visible in this brief" predates the rule wording. Suggested: "no link to a company that sells tools of the kind studied is visible in this brief (the Learning Data Insights site lists no product or service)". Cihan has no problem: Beko is the adopter, not the tool seller.

**7. Non-material (record only). The author's record summary of the rule changes is stale.**
- Location: `governance/reviews/issue-208-...-implementation.md`, "Rule changes (AC-1)" item 1.
- Item 1 still lists the three original rules and does not mention the second decision card, the "several results" rule or the derivation sentence. The corrections section does cover them. Fix: add one line to item 1 pointing to "First independent review" for these. The record is the author's, so I leave the wording to the author.

## Item 3 (briefs' diffs)
Each brief's diff against base is one inserted `## Source strength` section and nothing else. All ten labels are present in order, and every mark is an allowed one. The last bullet's count equals the number of `Major concern` marks: Cihan 2, Singh 1, Faros 2, LF 4 and Chen–Stratton 5.

## Item 4: conflict-of-interest re-derivation under the rule as it stands
- P-2026-04 (Chen–Stratton): `Major`. Agree; the E3 cap applies whatever the mark. See finding 6.
- P-2024-03 (Cihan): `Minor`. Agree. Beko authors are at the adopter, not the tool seller. Funding and a conflict-type statement are in the paper (§VI-B, §VIII).
- P-2026-11 (Singh): `Minor`. Agree. No statement, so `Minor`. Learning Data Insights is not shown to sell tools of the kind studied.
- P-2025-11 (Faros): `Major`. Agree. Faros sells AI-ROI analytics and the data are its customers'.
- P-2026-16 (LF): I differ, `Major` (finding 1).

## Item 2: sentences changed by the delta
- Cihan: the confounding locators (§IV-C.3 and §VI-B) are confirmed. The new per-project sentence is confirmed in §IV-C.3.
- Singh: the precision item and "(§3, §4)" are confirmed (SE, p-values, table 2).
- Faros: the sentence is now a "not recorded in this brief" statement, with no asserted absence. I did not reopen the original.
- LF: the new per-result sentence restates the brief and the page cannot be checked against the PDF. "None" is the brief's own earlier claim (`have no interval`), and I did not verify it in the original.

## Item 5: entry points and rule text
- Decision and proposals are told apart in the COI bullet, and the precision, several-results and status-model texts each say "author's proposal".
- The E3 cap sentence matches the *Caps* paragraph.
- Defects are findings 2 to 5.

## Sample check
I sampled Cihan's Selection and Transparency items, Singh's Selection and Transparency items, and Chen–Stratton's Measurement validity item against the briefs. No discrepancy.

## Unresolved (not validated)
The Chen–Stratton, Faros and LF originals were not opened by me. The maintainer's decision card is not visible to me.

Outcome: **Corrections required**
