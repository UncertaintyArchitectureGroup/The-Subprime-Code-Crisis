# Issue #208: strength rule for unstated items and checklists for 16 briefs (batch 1), author's record

- Date: 2026-12-17. Author: claude-fable-5-2 (rule text, records, the split precision mark in P-2026-12). The 16 checklists were drafted by four source-reviewer sessions on claude-opus-5-5 and read by the author. Base: `main` `95895fb`.
- Scope: [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208) AC-1 and AC-2. No source changes state or date. No finding, quote, number, locator or interpretation in any brief changes. No matrix row, strength or verdict changes.

## Why

The blind strength ratings for the HUM-3 matrices (#177) were run twice and differed on 3 of 18 source and hypothesis pairs. Twelve of the thirteen rated briefs had no source strength checklist, so each rater derived the concern marks from prose, and the rule "a missing or unstated item counts as `Major concern`" was read in more than one way.

## Rule changes (AC-1)

1. `governance/hypothesis-evaluation.md`, *Concerns*: a blank checklist item, or a brief without the checklist, is `Major concern` for that item. What the source itself leaves unstated is marked by three rules:
   - **Conflict of interest**: no funding or conflict statement is `Minor concern`; `Major concern` only where a vendor or sponsor link is visible. This is the maintainer's decision of 2026-12-17 (decision card in the project thread: "No statement is a minor concern; major only if a vendor or sponsor link is visible.").
   - **Precision**: an interval or standard error is reported uncertainty; a test statistic or p-value alone is `Minor concern`; no measure is `Major concern`; a source with several results is marked per named result. This is the author's proposal. The maintainer has not decided it; merging the PR decides it.
   - **Other items** the source does not state stay `Major concern`, as before.
2. `governance/status-model.md`, Flow D: a new paragraph says that adding the checklist to a `Verified` brief, with nothing else changed, does not by itself trigger Flow D; the owning issue's independent review checks each item. This is the author's proposal. The other reading, a full Flow D with a re-audit of every use of each of the 56 sources, was not taken because the checklist changes no claim that repository text relies on. Merging the PR decides it.
3. `governance/templates.md`, `.claude/skills/flow-a-intake/SKILL.md` and `.claude/agents/strength-rater.md` point to the rule.

## Checklists (AC-2)

Each of the 16 briefs gains one `## Source strength` section in the template's form. Marks, in the order selection, confounding, measurement validity, precision, conflict of interest, transparency:

| Source | Design | Sel. | Conf. | Meas. | Prec. | COI | Transp. | Major concerns |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P-2023-03 | randomised | Minor | Minor | Minor | Minor | Minor | Minor | 0 |
| P-2024-03 | descriptive (case study) | Major | Major | Minor | Minor | Minor | Minor | 2 |
| P-2025-02 | descriptive | Major | Minor | Minor | Major | Minor | Minor | 2 |
| P-2025-03 | quasi-experimental | Minor | Minor | Major | Minor | Minor | Major | 2 |
| P-2025-11 | grey or vendor literature | n/a | n/a | n/a | n/a | n/a | n/a | 2 (grey items: objectivity, cites own sources) |
| P-2026-04 | quasi-experimental | Major | Major | Major | Minor | Major | Major | 5 |
| P-2026-05 | randomised | Minor | No | Minor | Minor | Major | Minor | 1 |
| P-2026-07 | descriptive | Major | Minor | Minor | Major | Major | Minor | 3 |
| P-2026-08 | observational with controls | Minor | Minor | Minor | Major | No | No | 1 |
| P-2026-10 | quasi-experimental | Minor | Minor | Minor | Minor | No | Minor | 0 |
| P-2026-11 | randomised | Major | Minor | Minor | Minor | Minor | Minor | 1 |
| P-2026-12 | quasi-experimental (throughput); descriptive (review series) | Minor | Minor | Minor | Minor for Tables I and IV; Major for the review series | Minor | Minor | 0 or 1 by result |
| P-2026-13 | quasi-experimental | Minor | No | Minor | Minor | No | No | 0 |
| P-2026-14 | randomised | Major | Minor | Minor | Minor | No | No | 1 |
| P-2026-15 | randomised | Minor | Minor | Minor | Minor | Minor | Major | 1 |
| P-2026-16 | descriptive (survey) | Major | Major | Major | Major | Minor | Minor | 4 |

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
- P-2026-16: conflict of interest `Minor` with a disclosed sponsor.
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

## Not done here

- AC-3 result is in the review record. AC-4 (re-run of the HUM-3 blind rating), AC-5 (the other 40 briefs) and AC-6 (aligning the 26 existing checklists with the new rule) follow.
- The model-diversity check is not provided: drafting, authoring and review all ran on Claude-family models.

## Checks

`python3 -m tools.repository_validator`, `python3 -m tools.evidence_state_check`, Repository Intelligence `build` and `verify`, the Repository Gate against `95895fb` and the unit tests were run on the head; results are in the PR.
