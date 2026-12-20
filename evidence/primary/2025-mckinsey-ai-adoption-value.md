+++
source_ids = ["P-2025-08"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "report/03_the_aftermath.md", "protocols/README.md", "protocols/04_systemic_cure.md", "REFERENCES.md"]
+++

# McKinsey: AI use, enterprise EBIT and high performers

**P-2025-08.** Alex Singla, Alexander Sukharevsky, Bryce Hall, Lareina Yee,
Michael Chui and Tara Balakrishnan / QuantumBlack, AI by McKinsey.
[*The state of AI in 2025: Agents, innovation, and transformation*](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025),
5 November 2025; original commercial survey/report, not a peer-reviewed experiment.
[Fixed November PDF](https://www.mckinsey.com/~/media/mckinsey/business%20functions/quantumblack/our%20insights/the%20state%20of%20ai/november%202025/the-state-of-ai-2025-agents-innovation_cmyk-v1.pdf).

## Version, design and scope

The entire 32-page PDF was read; printed page numbers are two below PDF page
numbers after the front matter. Inspected 20 Oct 2026 UTC / 21 Oct Europe/Warsaw;
SHA-256 `97ebf33acdf7ef7f9066d3c9e0b47120af966c79ffd381e9ab8a6be40ee58ff4`.
A fingerprint identifies inspected bytes; the publisher URL is not an immutable
archive. Printed p 28: online fieldwork 25 June–29 July 2025; 1,993 respondents in 105
countries, varied functions/seniority/company sizes, weighted by national GDP.
The unit is a respondent's account of an organization, not an audited census
of unique companies. No randomized intervention or coding-tool-only comparator.

## Reported results and numeric checks

| Result | Exact locator and meaning |
| --- | --- |
| 88% | p 3 / Exhibit 1: respondents reporting regular AI use in at least one business function; not purchased coding licenses |
| 39% | p 10 narrative: respondents attributing any enterprise EBIT impact to AI; most of these report less than 5% of EBIT attributable to AI |
| About 6% | p 13 narrative: joint high-performer category requiring AI-attributed EBIT of at least 5% **and** significant value; not everyone with benefit |
| Positive context | pp 10–12 / Exhibits 6–8: innovation and function-specific cost/revenue benefits coexist with incomplete scaling; Exhibit 6 innovation improvement 64%, asked of AI users, n 1,753 |

**Source-internal boundary:** p 13 body says 5% or more; Exhibit 9's note says
more than 5%. Preserve the joint definition and disclose this threshold wording
difference; do not silently adjudicate equality at 5%. Exhibit 9 has 109 high
performers and 1,884 others. `109/1993=5.469…%` is an unweighted count fraction,
not a reproduction of the published weighted approximately 6%. Respondent-level
weights were not reanalyzed. The narrative 39% has no full EBIT-question response
table/CI in this PDF; do not borrow Exhibit 6's denominator as if it were stated
for that separate result. `88−6=82` is arithmetic on different constructs, not
an estimated failure rate, ROI loss or explained infrastructure deficit.

## Source strength

- Source kind: study (original commercial survey/report, not a peer-reviewed
  experiment; opening paragraph). Named results: (a1) the share reporting
  regular AI use, 88% (p 3 / Exhibit 1); (a2) the shares attributing EBIT
  impact to AI, 39% (p 10), and the joint high-performer category, about 6%
  (p 13) (Reported results and numeric checks); (b) the authors'
  relative-weights analysis of 31 predictors of high performance (p 15;
  Interpretation and limits).
- Design (studies): (a1), (a2) and (b) descriptive, survey or case study.
  Online fieldwork 25 June–29 July 2025; 1,993 respondents in 105 countries,
  weighted by national GDP; no randomized intervention (printed p 28;
  Version, design and scope).
- Selection: Major concern. Respondents of varied functions, seniority and
  company sizes report on their organizations (Version, design and scope);
  recruitment, sampling frame and response rate are not stated in the brief;
  original not opened on 2026-12-20 (the publisher host was refused by the
  proxy). The brief notes that selection limits remain (Interpretation and
  limits).
- Confounding: (a1) Not applicable. A share of respondents at one time; no
  effect is estimated (Reported results and numeric checks). (a2) Major
  concern. The shares are respondents' own attribution of EBIT impact to AI
  (Reported results and numeric checks); how other influences on EBIT were
  separated is not stated in the brief; original not opened on 2026-12-20.
  (b) Major concern. Management practices "correlate with high performance"
  in cross-sectional responses (Interpretation and limits); beyond the 31
  predictors analysed together, how other differences between high
  performers and others were handled is not stated in the brief; original not
  opened on 2026-12-20.
- Measurement validity: Minor concern. The unit is a respondent's account of
  an organization, not an audited census (Version, design and scope); the
  39% is respondents attributing EBIT impact to AI, not audited EBIT, and the
  high-performer threshold is worded "5% or more" on p 13 but "more than 5%"
  in the Exhibit 9 note (Reported results and numeric checks).
- Precision and reported uncertainty: (a1), (a2) and (b) Major concern. The 39% has
  no full response table or interval in the PDF (Reported results and
  numeric checks); no interval, standard error, test statistic or p-value is
  recorded for the other shares or for the relative weights; original not
  opened on 2026-12-20.
- Conflict of interest: Minor concern. The authors are with QuantumBlack, AI
  by McKinsey (opening paragraph), and the brief records "Commercial
  consulting affiliations and recommendations" (Interpretation and limits)
  but names no product or service. Product and judgment: this brief records
  no product or service that McKinsey sells, so whether McKinsey sells AI
  tools or a service of the kind the survey evaluates is open for the
  maintainer, and the mark is the one for an unstated conflict statement. A
  funding or conflict-of-interest statement is not stated in the brief;
  original not opened on 2026-12-20.
- Transparency of data, method or code: Minor concern. The method is
  published on printed p 28 and was read; respondent-level weights were not
  reanalyzed (Reported results and numeric checks), and whether
  respondent-level data or analysis code can be inspected is not stated in
  the brief; original not opened on 2026-12-20.
- Grey literature only: Not applicable (the source reports a survey design).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): (a1) descriptive (survey); two major concerns (selection, precision). (a2)
  descriptive (survey); three major concerns (selection, confounding,
  precision). (b) descriptive (survey); three major concerns (selection,
  confounding, precision).

## Interpretation and limits

**Authors:** ambitious agendas, workflow redesign, validation and other management
practices correlate with high performance; their relative-weights analysis uses 31
predictors (p 15). Commercial consulting affiliations and recommendations matter
for interpretation; they do not establish misconduct.

**Repository:** adoption, reported benefits and delivery economics are different
outcomes. This supports balanced enterprise context in R1 Ch 3, not a causal
execution-mandate explanation, individual productivity estimate, universal
transformation budget or proof of vendor intent. Self-report, selection,
weighting and attribution limits remain; no uncertainty interval or raw-data
causal ROI reproduction is claimed. This original is distinct from the retired
Banandre derivative S-2025-02.

## Repository integration audit

Primary /root (Sol), 2026-10-21, Europe/Warsaw. Primary Flow B for legacy
citations; Flow A for distinct originals/posts. Flow C reset requirements apply
to clarified legacy identities. The [issue61 occurrence/numeric/placement trace](../../governance/reviews/issue-61-2026-10-21-survey-audit.md)
records all uses and source boundaries. Overall protocol outcome: **Protocol
clarification**, with indirect demand/scenario uses distinguished from empirical
control validation; no new threshold or gate. Machine-readable Current use in the front matter
matches the registry and does not assert support for entire listed files.

Sol checkpoint state: **Reviewed brief / In progress / —**. The original-source
brief is complete, but integration remains pending Astra's analytical acceptance,
accepted corrections and checked default-branch state. The actual independent
outcome below is not replaced by an assumed future confirmation.

## Independent review

Primary /root (Sol); independent /root/review_issue61_sol, 2026-10-21:
**Corrections required**, for initial candidate
`dcf905bbeb19fe9a2e3ffb7513ed1d985bb028a3`, tree
`a9c9a5afd2431db406d4ec7718b4333b87f9fecb`.

The reviewer independently reopened originals, matched both PDF fingerprints,
checked publication metadata, numbers, mixed findings, placement and all dependent
surfaces. R61-01 found the five changed legacy identity states incompatible with
the trusted transition gate; R61-02 found an omitted categorical capacity
inference in Protocol4 §5. Nonblocking R61-03 corrects the Horn reference to
“Neither post”. Actual source findings otherwise matched the inspected originals.

The [correction history](../../governance/reviews/issue-61-2026-10-21-survey-audit.md)
records implementation, checks and repeat review. At the first correction checkpoint, the reset
and dependent-protocol corrections had been implemented but not independently
reconfirmed; the subsequent actual result follows below. No final Confirmed outcome, Astra acceptance, merge or Verified
state is inferred from implementation.

## Repeated correction review — Confirmed

Primary /root (Sol); independent /root/review_issue61_sol, 2026-10-21:
**Confirmed** for `0464b4aaa4780d5f3c129419d8ee63ebb47a921e`, tree
`a2af9a10d9838fb05a2b45259c042555996a61ea`, against trusted baseline
`2b0f6528f86fc28eaf6d759d283dcd3e098c9127`.

R61-01/02/03 are resolved. The reviewer checked the actual reset/new-object split,
complete dependent protocol correction, source-finding preservation, Current use,
placement and recording. All ten source-finding bodies match the first original-
source review; this repeat did not claim fresh downloads. Trusted repository,
state/transition gates, contract/RI/whitespace and 126 tests passed independently;
356 local file targets and 27 Markdown fragments resolve. All 15 prior Verified
rows/brief bytes and protected report/model surfaces are unchanged.

This is bounded Sol correction confirmation. Canonical legacy identity resets
remain required; new-source integration remains In progress. Astra's final
analytical/placement acceptance, accepted merge and checked default-branch/source
verification remain outstanding. The [audit](../../governance/reviews/issue-61-2026-10-21-survey-audit.md)
preserves the actual first Corrections required result and remaining decisions.
Exact publication/tree/CI evidence belongs in the live PR/issue after it exists.

## First Astra analytical correction checkpoint

The [Astra review record](../../governance/reviews/issue-61-2026-10-21-astra-review.md)
records the actual **Corrections required** outcome at local `1a51ecb`, the
R61-A01/A02 dependent corrections, chosen SoftwareSeni relocation and R61-A04
metadata correction. Implementation awaits repeated independent review. Prior
Sol review history remains above; no final integration verification is inferred.

## Astra repeated analytical review — Confirmed

Independent `/root/astra_review_issue61` confirmed the correction at
`32f41effe16f15951336fee66d676dce9448b306` and separately confirmed the residual-
reference cleanup at `0c7a81345a89aad7861e61a9dae1091435a4f4cf`, tree
`66713e3f1adbc64806b02dc0393e7fb3c92267b0`, on 2026-10-21. R61-A01–A04 and
placement/synchronization are resolved. The [Astra record](../../governance/reviews/issue-61-2026-10-21-astra-review.md)
preserves exact checks, actual prior source access and eligibility limits.
This confirmation precedes accepted integration and exact-main verification;
canonical identity-reset/In progress states remain, with no verification date.

## Final integration verification — 2026-10-21

Canonical state: **Reviewed brief / Verified / 2026-10-21**; actual substantive
independent outcome **Confirmed**. Accepted corrections merged in PR76 at
`3f9d24993c18d3f25e43e3f4baf6cb1fccb43541`, tree
`1725d28e747efa57d6efad19ddbe5ffc8067473c`, identical to the independently checked
candidate. Exact-main CI, contract/state/RI and the complete occurrence/placement
and source-scope gates were checked. The [final verification record](../../governance/reviews/issue-61-2026-10-21-final-verification.md)
records eligibility, actual final-state review and publication evidence. Earlier
pending states above are historical checkpoints, not the current canonical state.
