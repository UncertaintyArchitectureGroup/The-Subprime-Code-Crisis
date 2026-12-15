# Issue #147, C2 intake batch 4 — independent review 1

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts. **Date:** 2026-12-15.
- **Head reviewed:** `cf32e1c` on `issue-147-c2-intake-batch-4`, base
  `0c19007` (batch 3 head).
- **Flow reviewed:** Flow A — Add source, for P-2026-21.
- **Rules read:** `AGENTS.md` (evidence rules, competing explanations, state
  model), the hypothesis-evaluation playbook with the strength rubric, the
  checklist template, cards REQ-1, REQ-2 and ALT-6, register entry K39 and the
  P-2026-20 brief.
- **Originals opened by the reviewer:** the DOI landing page and the
  proceedings PDF (20 pages; sha256 prefix matches), converted with
  `pdftotext` in both modes and read in full with Tables 1 to 8; arXiv
  2608.25202v5 to check how it cites this study.
- **Not opened:** the Zenodo full version, the replication package, the SSRN
  working paper, the cited works.
- **Recomputed:** every quotation and locator; all numbers and derived
  calculations; approximate intervals for the matched estimates; the search
  claim at `7ef572e` and `0c19007`.

## Outcome

**Corrections required**

## Material findings

- **M1. Repository interpretation.** "It detects no protective association
  under any of its models" is false as written: Table 6 reports less rework
  in repositories with no detected AI use (−3.3pp, nominal p = 0.014), which
  the brief itself lists.
- **M2. REQ-2 row and decision 4.** "The result weighs against the looser
  claim that any upfront artifact reduces defects" rests, for defects, on a
  nonsignificant estimate in the claimed direction (−0.6pp, p = 0.133) whose
  implied interval does not exclude a reduction of about one point. For
  rework the estimates do bear on the claim.

## Non-material observations

- **N1.** The matched estimates do roughly bound the effect once an interval
  is derived from estimate and p-value.
- **N2.** Only the size-controlled within-author models carry intervals.
- **N3.** Omitted robustness results: rework for the high-quality tiers;
  issue-linked specifications; recent months; the size-only quality trend and
  near-significant dimensions; repository level; escaped defects; author
  experience.
- **N4.** Index and changelog say "no protective association" without scope.
- **N5.** The analysis bullet calls all three levels linear probability
  models.
- **N6.** The AI-tagged defect coefficient uses 5,324 pull requests.
- **N7.** P-2026-20 cites an SSRN working-paper version, not this paper.
- **N8.** The search was run at a commit older than the base.
- **N9.** The register's "May weaken REQ-2" is not listed as a difference.
- **N10.** Conflict of interest Minor is weakly reasoned; precedent is No
  concern.

## Confirmed by the reviewer

Author, venue, track, DOI, date, licence, page count and hash; every
quotation verbatim with the right locator; all numbers and derived
calculations; design class and the three major concerns; the three card
directions, which the card texts allow; the fairness of the title-against-body
remark; registry and bibliography entries; the search claim.

## Checks on `cf32e1c`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.

## Human decision required

None for this round.
