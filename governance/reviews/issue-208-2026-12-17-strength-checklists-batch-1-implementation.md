# Issue #208: strength rule for unstated items and checklists for 16 briefs (batch 1), author's record

- Date: 2026-12-17. Author: claude-fable-5-2 (rule text, records, the split precision mark in P-2026-12). The 16 checklists were drafted by four source-reviewer sessions on claude-opus-5-5 and read by the author. Base: `main` `95895fb`.
- Scope: [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208) AC-1 and AC-2. No source changes state or date. No finding, quote, number, locator or interpretation in any brief changes. No matrix row, strength or verdict changes.

## Why

The blind strength ratings for the HUM-3 matrices (#177) were run twice and differed on 3 of 18 source and hypothesis pairs. Twelve of the thirteen rated briefs had no source strength checklist, so each rater derived the concern marks from prose, and the rule "a missing or unstated item counts as `Major concern`" was read in more than one way.

## Rule changes (AC-1)

1. `governance/hypothesis-evaluation.md`, *Concerns*: a blank checklist item, or a brief without the checklist, is `Major concern` for that item. What the source itself leaves unstated is marked by four rules (conflict of interest, precision, several results, other items; the second decision card and the readings approved on 2026-12-17 are listed under *Automated review and maintainer approvals* and *Fifth independent review* below):
   - **Conflict of interest**: no funding or conflict statement is `Minor concern`; `Major concern` only where a vendor or sponsor link is visible. This is the maintainer's decision of 2026-12-17 (decision card in the project thread: "No statement is a minor concern; major only if a vendor or sponsor link is visible.").
   - **Precision**: an interval or standard error is reported uncertainty; a test statistic or p-value alone is `Minor concern`; no measure is `Major concern`; a source with several results is marked per named result. This was the author's proposal; the maintainer approved it on a decision card on 2026-12-17 (see *Automated review and maintainer approvals* and *Fifth independent review* below).
   - **Other items** the source does not state stay `Major concern`, as before.
2. `governance/status-model.md`, Flow D: a new paragraph says that adding the checklist to a `Verified` brief, with nothing else changed, does not by itself trigger Flow D; the owning issue's independent review checks each item. This was the author's proposal. The other reading, a full Flow D with a re-audit of every use of each of the 56 sources, was not taken because the checklist changes no claim that repository text relies on. The maintainer approved the paragraph on a decision card on 2026-12-17 (see *Automated review and maintainer approvals* and *Fifth independent review* below).
3. `governance/templates.md`, `.claude/skills/flow-a-intake/SKILL.md` and `.claude/agents/strength-rater.md` point to the rule.

## Checklists (AC-2)

The table shows the marks after the corrections of both reviews (see below).

Each of the 16 briefs gains one `## Source strength` section in the template's form. Marks, in the order selection, confounding, measurement validity, precision, conflict of interest, transparency:

| Source | Design | Sel. | Conf. | Meas. | Prec. | COI | Transp. | Major concerns |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-2023-03 | randomised | Minor | Minor | Minor | Minor | Minor | Minor | 0 |
| P-2024-03 | descriptive (case study) | Major | Major | Minor | Minor | Minor | Minor | 2 |
| P-2025-02 | descriptive | Major | Minor | Minor | Minor for the doubling time; Major for the internal-PR scoring times | Minor | Minor | 1 or 2 by result |
| P-2025-03 | quasi-experimental | Minor | Minor | Major | Minor | Minor | Major | 2 |
| P-2025-11 | grey or vendor literature | n/a | n/a | n/a | n/a | n/a | n/a | 2 (grey items: objectivity, cites own sources) |
| P-2026-04 | quasi-experimental | Major | Major | Major | Minor | Major | Major | 5 |
| P-2026-05 | randomised | Minor | No | Minor | Minor | Major | Minor | 1 |
| P-2026-07 | descriptive | Major | Minor | Minor | Major | Major | Minor | 3 |
| P-2026-08 | descriptive (retrospective paired comparison) | Minor | Minor | Minor | Major | No | No | 1 |
| P-2026-10 | quasi-experimental | Minor | Minor | Minor | Minor | No | Minor | 0 |
| P-2026-11 | randomised | Major | Minor | Minor | Minor | Minor | Minor | 1 |
| P-2026-12 | quasi-experimental (Table I); observational with controls (Table IV); descriptive (review series) | Minor | Minor for Tables I and IV; Major for the review series | Minor | Minor for Tables I and IV; Major for the review series | Minor | Minor | 0 or 2 by result |
| P-2026-13 | quasi-experimental | Minor | No | Minor | Minor | No | No | 0 |
| P-2026-14 | randomised | Minor | Minor | Minor | Minor | No | No | 0 |
| P-2026-15 | randomised | Minor | Minor | Minor | Minor | Major | Major | 2 |
| P-2026-16 | descriptive (survey) | Major | Major | Major | Major | Major | Minor | 5 |

Placement: before `## What the source does not establish`, or the nearest equivalent where a brief has no such second-level heading (P-2025-02 after the v4 re-review; P-2025-03 before *Interpretations, limitations and conflicts*; P-2026-04 at the end of the current edition's section; P-2026-05 before *Limitations and what is not established*).

Facts taken from the original, not from the brief. Where a brief was silent on an item, the drafting session opened the original version that the brief names and marked the fact in the item with "read in the original on 2026-12-17" and its location. This applies to items in P-2023-03, P-2024-03, P-2025-02, P-2025-03, P-2026-07, P-2026-08, P-2026-10, P-2026-11, P-2026-12, P-2026-13, P-2026-14 and P-2026-15. Two originals could not be reopened (P-2026-04 and P-2026-16, hosts not reachable); the affected items say so. The author did not reopen these originals; the independent review is asked to check them.

Judgments the drafting sessions were least sure of, for the reviewer:

- P-2025-02: conflict of interest `Minor` although one contributor is affiliated with an AI company.
- P-2026-05: conflict of interest `Major` (authors and program at an AI company; the tested assistant was another company's).
- P-2026-07: design class descriptive rather than observational with controls.
- P-2026-08: design class observational with controls rather than descriptive.
- P-2026-10, P-2026-13: quasi-experimental because random allocation is not stated.
- P-2026-11: selection `Major` rests on the learning outcome; the hint-quality result is less affected.
- P-2026-12: confounding `Minor` although the review series are not modelled.
- P-2026-15, P-2023-03: transparency between `Minor` and `Major`.
- P-2026-16: conflict of interest with a disclosed sponsor (first `Minor`; `Major` after the second review).
- P-2025-11: classed as grey literature; producer authority `Minor` although the track record is not recorded.

## Gaps in the briefs noticed while drafting (not fixed here)

These are facts the briefs do not record. Each is a possible Flow D correction for the brief's next review; none changes a finding the register uses.

- P-2024-03: the original also gives "103 developers" as the team size beside the brief's "about 238 practitioners".
- P-2025-02: the brief does not say that the scoring times carry no uncertainty.
- P-2025-03: no data or code availability note; page numbers are PDF pages, one lower than printed.
- P-2026-07: no note that no uncertainty is reported, that a replication package exists, or that the number of excluded alarms is not stated.
- P-2026-08: no note of the public replication package or of the absence of uncertainty measures.
- P-2023-03: the Repository interpretation says "wide intervals" but the brief records no interval; per-group dropout and tool-code availability are not recorded.
- P-2026-10: rotation rather than stated randomisation of order is not recorded.
- P-2026-11: the hint-quality sample and the OSF data link are not recorded.
- P-2026-12: unprinted standard errors are not recorded.
- P-2026-15: the 95% intervals in Figures 2 and 9 and the inter-rater check are not recorded.
- P-2026-14: the brief says the paper does not state how many users were assigned to each condition; the figure legends give n=27 per group (Figure 1 and Figure 4 legends).

## First independent review (2026-12-17, head `7f79422`)

Reviewer: claude-sonnet-5-5, three part reviews in a clean read-only worktree. Reports, filed verbatim: [part A](issue-208-2026-12-17-strength-checklists-batch-1-review-part-a.md), [part B](issue-208-2026-12-17-strength-checklists-batch-1-review-part-b.md), [part C](issue-208-2026-12-17-strength-checklists-batch-1-review-part-c.md). Outcome of each part: `Corrections required`. The reviewers opened 13 of the 16 originals; the Chen–Stratton, Faros and Linux Foundation originals were reached only as stored copies through a helper model, and the Chen–Stratton text only in part.

Material findings and what was done:

- **A1. The conflict-of-interest rule said more than the maintainer decided.** The author had added "whose product or service the result could promote" to the decided wording. The rule now gives the decision in its own words and lists three readings as the author's proposals. The first (a link counts when the company sells a product or service of the kind the study evaluates) was put to the maintainer on a decision card on 2026-12-17. The maintainer chose it (option "Only links that could gain": "Major only if the company sells tools of the kind studied. Needs a judgment per source."), against "Any vendor or sponsor link". The rule text records this. Two marks depended on it: P-2026-11 stays `Minor` (one author at a company; no product of the kind studied is recorded), and P-2026-16 was first kept `Minor` and became `Major` after the second review (below).
- **A2. The precision rule and derivation rule 1 disagreed.** The reviewer's sentence is added: a p-value alone is not reported uncertainty for rule 1, and such a source derives at most `Moderate`. The template names the per-result mark.
- **B1. P-2026-08 design class.** Changed to descriptive (retrospective paired comparison), with the reviewer's text, consistent with P-2026-07.
- **B2. P-2026-12 confounding and design class by result.** The reviewer's three texts are applied: Table IV is observational with controls; confounding is `Major` for the review-load and review-share series, which now have two major concerns. The rubric gains a general "several results" rule for this.
- **B3. P-2025-02 precision by result.** Applied with the reviewer's text.
- **B4. P-2026-05 transparency.** "no raw outcome replication is possible" replaced with the reviewer's text.
- **C-F1. P-2026-15 conflict of interest.** Changed to `Major` with the reviewer's text (a grant from a company that sells AI tools); the source now has two major concerns. This follows the reading on the decision card; under the plain reading it is `Major` too.

Non-material findings applied, with the reviewers' texts: A3 (per-result precision wording in P-2024-03, P-2026-11, P-2026-16), A4 (P-2025-11), A5 (two locators), A6 (rule gaps: other items, grey objectivity item, E3 cap), A7 (one sentence in the status model), B N-1 (P-2026-12), B N-3 (P-2025-03 addition), B N-5 (one locator), B N-7 (post-work affiliation, as a proposed reading in the rule), C-F2 to C-F6 (P-2026-15, P-2026-14, P-2026-13, P-2023-03 and locators), C-F7 (`governance/memory.md`), C-F8 (funding stated without a conflict statement, as a proposed reading in the rule).

Not applied:

- A5: locators for P-2024-03 measurement validity, P-2026-11 conflict of interest, P-2026-16 confounding and the P-2025-11 grey items, for which the reviewer gave no checked location.
- A8: "No conflict is evident." in unchanged text of the P-2026-11 brief; brief text outside the checklist is not changed here.
- B N-4: additions to P-2026-05 selection and precision; B N-8: "the paper reports no …" wording in P-2026-07 and P-2026-08.
- A7: the reviewer notes that `AGENTS.md` asks for explicit maintainer approval of a workflow change. The status-model paragraph and the precision and several-results rules were proposals at that head. The maintainer approved them explicitly on 2026-12-17 (see *Automated review and maintainer approvals* and *Fifth independent review* below).

Further gaps in the briefs that the reviewers noticed (not fixed here): P-2025-02 says the internal-PR runs were "scored by maintainers", while the original has contractors and maintainers scoring, with different agreement; P-2026-05 does not record the recruitment route or that the Figure 6 bars are 95% intervals; P-2026-13 does not record the exclusion of 18 of 737 stimuli or snowball sampling; P-2026-14 does not record course extra credit or the degree mix; P-2026-15 does not record that Hedges' g is reported with 95% intervals; P-2026-10 does not record "convenience sampling".


## Second independent review (2026-12-17, head `1823e64`)

Reviewer: claude-sonnet-5-5, three part reviews in new sessions in a clean read-only worktree. Reports, filed verbatim: [part A](issue-208-2026-12-17-strength-checklists-batch-1-second-review-part-a.md), [part B](issue-208-2026-12-17-strength-checklists-batch-1-second-review-part-b.md), [part C](issue-208-2026-12-17-strength-checklists-batch-1-second-review-part-c.md). Outcome of each part: `Corrections required`. Every material finding of the first review is reported resolved. Each part has one new material finding, and each is one mark:

- **P-2026-16, conflict of interest** (part A): `Minor` → `Major`, because the sponsor sells a generative-AI coding assistant. Applied with the reviewer's text; the count is now five. After the maintainer allowed the host, the author opened the sponsor's product page on 2026-12-17 and put the page and its sentence into the item in place of the helper-model reading.
- **P-2026-07, conflict of interest** (part B): the recorded reasons for `Major` did not meet the rule, because neither the brief nor the paper records that the authors' employer sells static-analysis or LLM tools. The reviewer gave two texts: keep `Major` if a page showing such a sale is opened and cited, otherwise `Minor`. After the maintainer allowed the host, the author opened the company's product page for an LLM-based code assistant on 2026-12-17, so the first text is applied with that page filled in: the mark stays `Major` and the count stays three. Whether an LLM code assistant is "of the kind studied" for a study of LLM-based false-positive reduction is the author's judgment, for the third review.
- **P-2026-14, selection** (part C): `Major` → `Minor`, because the dropped participants are identified and are 5 of 59. Applied with the reviewer's text; the count is now zero.

Non-material findings applied, with the reviewers' texts: part A 2 to 7 (the decided reading in the maintainer's words, the "other items" reference, the two entry-point files, the template, the P-2026-04 and P-2026-11 conflict items, this record's rule summary); part B 2 to 5 (P-2026-05, P-2025-03 locator, P-2026-12 addition, `governance/memory.md`); part C 2 to 4 (`governance/memory.md`, `CHANGELOG.md`, this record). For P-2026-05 the author opened the company's pricing page on 2026-12-17 and recorded it in the item, in place of the reviewer's placeholder.

Round limit: this is the second `Corrections required` on this change, so `governance/independent-review.md` gives the next step to the maintainer. On a decision card on 2026-12-17 the maintainer chose "Short third review" ("A reviewer checks only the changed items."), against accepting without review and a full third review.

## Third independent review, delta only (2026-12-17, head `27e4b2f`)

Ordered by the maintainer on a decision card ("Short third review"). Reviewer: claude-sonnet-5-5, a new session, clean read-only worktree, scope `1823e64..27e4b2f`. Report, filed verbatim: [third review](issue-208-2026-12-17-strength-checklists-batch-1-third-review-delta.md). Outcome: `Corrections required`.

- Every second-review finding is reported resolved. The three disputed marks hold: P-2026-16 conflict of interest `Major`, P-2026-07 conflict of interest `Major`, P-2026-14 selection `Minor`. The reviewer checked the saved copies of the three product pages against the items.
- One material finding: the P-2026-14 selection text that the second reviewer supplied said that "n=27" is not stated per condition. The figure legends state n=27 for each group. The mark and count do not change. The third reviewer's replacement text is applied; the author checked the two legends and the §5 sentence in the PDF text of arXiv 2607.26375v1 on 2026-12-17.
- One non-material finding (a sentence outside the checklist in the same brief) is added to the gap list above.
- The reviewer notes that it read the rubric section and the template section in part, not to their ends, and that a strict reading of its task would make its outcome `Review unavailable`. The author records this as a limit of the third review.

The one replaced bullet is **not reviewed** by an independent reviewer. The next step is the maintainer's.

## Automated review and maintainer approvals (2026-12-17, after head `547ef8e`)

An automated review by the Codex bot on PR #209 raised two findings. The author checked both against `AGENTS.md` and found both correct.

1. **Rule changes need the maintainer's explicit approval before merge.** `AGENTS.md` asks for prior discussion and explicit maintainer approval of a playbook change that alters an obligation, gate, status or transition. The PR had said that merging decides the author's proposals. The four proposed rule texts were put to the maintainer on a decision card on 2026-12-17:
   1. Precision: an interval or standard error counts as reported uncertainty; a p-value alone is a minor concern and the source is at most Moderate; no measure at all is a major concern.
   2. Several results: when one paper has results of different quality, the checklist marks each result, and a matrix row uses the marks of the result it relies on.
   3. Conflict of interest: a job taken at a company after the work does not count; funding stated without a separate conflict statement is no concern when no such company link is visible.
   4. Status: adding a strength checklist to a verified source summary, with nothing else changed, does not reset its verified status.

   The maintainer chose "Approve all four". The rule texts in `governance/hypothesis-evaluation.md` and `governance/status-model.md`, the `CHANGELOG.md` entry and the work record now cite this approval in place of "the author's proposal". No rule content changes. Two glosses on the maintainer's words "sells tools of the kind studied" stay marked in the rule as the author's readings (the product need not be the one studied; a service counts when it is of that kind); they were not on the card.
2. **Company product pages used in three conflict-of-interest items are not registered sources.** The items for P-2026-05 (`https://claude.com/pricing`), P-2026-07 (`https://cloud.tencent.com/product/acc`) and P-2026-16 (`https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant`) each cite a page the author opened on 2026-12-17. None of the three pages has a Source ID, a registry row or a brief, so the fact that each company sells a tool of the kind studied does not yet trace to a registered source (`AGENTS.md`, *Every material factual claim must trace to a registered source*). On a decision card on 2026-12-17 the maintainer chose "Register before re-rating" ("PR 209 merges with the gap noted. Pages are registered in the next PR, before ratings are re-run."), against registering the pages inside this PR and against dropping the pages. **Recorded gap:** until that PR merges, the `Major concern` marks for conflict of interest in P-2026-05, P-2026-07 and P-2026-16 rest on unregistered pages. No blind rating and no matrix row uses these three marks before the pages are registered through Flow A and the items cite their Source IDs.

These edits change only who decided the rules and the record of the gap. They were made after the fourth review's head, so a fifth, short review of this delta follows before the work record claims `Confirmed` again.

## Fifth independent review, approval records (2026-12-17, head `31824b8`)

Reviewer: claude-sonnet-5-5, a new session, clean read-only worktree, scope `547ef8e..31824b8`. Report, filed verbatim: [fifth review](issue-208-2026-12-17-strength-checklists-batch-1-fifth-review-approval-records.md). Outcome: `Corrections required`.

- The delta changes no rule content, and the gap statement is accurate.
- One material finding: the status-model paragraph is attributed to the maintainer in full, while the approved card item covers only its first rule (adding a checklist to a `Verified` brief, with nothing else changed, does not reset it). The paragraph's other sentences (aligning an existing checklist, the proviso, the derived-row check, the review duties, the recording duty) were not on the card. The statements in the section above that the maintainer approved "the paragraph" are therefore too wide at this head.
- Non-material findings 3, 4 and 5 are applied (this record's rule summary, the gap named in the work record, the card ordinals). Finding 2 (details of the rubric rules that were not on the card) and finding 1 were put to the maintainer on two decision cards on 2026-12-17.
- **Rubric details (finding 2).** The card listed four details: "test statistic" beside "p-value" in the precision rule; for several results, the trigger ("design, confounding or uncertainty reporting differ") and a study type and a count of major concerns for each result; a job taken after the work does not count only "where the source says where the work was done"; "the product need not be the one studied, and a service counts when it is of that kind". The maintainer chose "Approve all four details", against removing them. `governance/hypothesis-evaluation.md` records this approval, and the two glosses are no longer marked as the author's readings. No rule content changes.
- **Status-model paragraph (finding 1).** The card quoted the paragraph in full except two explanatory sentences, left out under one "[...]" on the card ("The checklist appraises the source; no report, README or protocol text relies on it." and the clause "Blind strength rating (E6) takes its marks from the checklist, and matrix strength is derived per hypothesis in the register"), and the links and issue reference and the cross-reference "(E6)" after "review of that row". The maintainer chose "Approve the full paragraph", against keeping only the short rule. `governance/status-model.md` records both approvals. No rule content changes.
- These edits are checked by a sixth, short review of the delta from `a0edfb9`.

## Sixth independent review, approval records, second delta (2026-12-17, head `d4e22d7`)

Reviewer: claude-sonnet-5-5, a new session, clean read-only worktree, scope `31824b8..d4e22d7`. Report, filed verbatim: [sixth review](issue-208-2026-12-17-strength-checklists-batch-1-sixth-review-approval-records.md). Outcome: `Corrections required`, with no material finding: the delta changes no rule content, the fifth review's material finding is resolved in substance, and the reviewer holds the outcome on five non-material wording findings about how the approvals are attributed.

- Findings 1, 2, 3, 4 (a) to (c) and 5 are applied with the reviewer's texts (the two approval sentences in `governance/status-model.md`, the work record's `human_decision`, three attribution sentences in the rubric, this record's cross-references).
- Finding 4 (d) names two duties for brief writers in the rubric that are on no decision card ("The brief writes "not stated" and names where it looked; it does not write that there is no funding or no conflict." and "The brief records the product and the judgment for each source"). They were put to the maintainer on a decision card on 2026-12-17, which quoted both sentences; the maintainer chose "Approve both duties", against removing both sentences. The *Conflict of interest* bullet records this approval. No rule content changes.
- Round limit: on a decision card on 2026-12-17 the maintainer chose "One more short check" ("A reviewer checks the fixed sentences."), against accepting with a noted limit. A seventh, short review of the delta from `d4e22d7` follows.

## Not done here

- AC-3 result is in the review record. AC-4 (re-run of the HUM-3 blind rating), AC-5 (the other 40 briefs) and AC-6 (aligning the 26 existing checklists with the new rule) follow.
- The three company product pages are not registered here. They are registered through Flow A in the next PR, before the HUM-3 blind rating is re-run (maintainer decision of 2026-12-17).
- The model-diversity check is not provided: drafting, authoring and review all ran on Claude-family models.

## Checks

`python3 -m tools.repository_validator`, `python3 -m tools.evidence_state_check`, Repository Intelligence `build` and `verify`, the Repository Gate against `95895fb` and the unit tests were run on the head; results are in the PR.
