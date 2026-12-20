+++
source_ids = ["P-2024-01"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["README.md", "report/01_the_illusion.md", "REFERENCES.md"]
+++

# Stack Overflow: reported AI attitudes in 2024

**P-2024-01.** Stack Overflow, *2024 Developer Survey*,
[AI results](https://survey.stackoverflow.co/2024/ai) and
[methodology](https://survey.stackoverflow.co/2024/methodology).
Fixed annual edition 2024; no exact publication day is asserted from these pages.
Original online questionnaire, not a productivity experiment or peer-reviewed
causal study. Both complete pages read 20 Oct 2026 UTC / 21 Oct Europe/Warsaw.

## Design and question-level findings

Methods:65,437 qualified responses from 185 countries; fielded 19 May–20 June 2024;
recruitment mainly through Stack Overflow's own channels. Engaged/self-selected
users are overrepresented; questions have different response subsets.

AI§3.3 asks **“Do you believe AI is a threat to your current job?”** The
professional-developer tab has **28,142** responses: **69.6% No**, 18.7% unsure,
11.7% Yes (sum 100%). The publisher's prose rounds No to 70%. The all-respondent
tab is a different denominator, 36,328, with 68.3% No. Neither subgroup is the
whole 65,437 survey sample.

Positive attitudes remain visible: AI§3.1 favorability has 45,873 answers;
23.6% very favorable plus 48.3% favorable =71.9% (publisher rounds 72%). Reported
use, anticipated benefits and confidence questions do not measure task time or
realized productivity. The page also reports doubts about accuracy and complex
tasks. No overtime or causal fear-to-output measure is present in these reviewed
questions. No longitudinal respondent panel or rising job-fear estimate is
established by this annual result.

## Source strength

- Source kind: study (original online questionnaire; not peer reviewed;
  opening paragraph).
- Design (studies): descriptive, survey or case study. 65,437 qualified
  responses from 185 countries, fielded 19 May–20 June 2024 (Design and
  question-level findings).
- Selection: Major concern. Recruitment mainly through Stack Overflow's own
  channels; engaged/self-selected users are overrepresented; questions have
  different response subsets, for example 28,142 professional developers and
  36,328 respondents in all for AI§3.3 (Design and question-level findings).
  Nonresponse is not stated in the brief; original not opened on 2026-12-20
  (the survey host was refused by the proxy).
- Confounding: Not applicable. The results relied on are question-level
  shares at one time (AI§3.3, AI§3.1); no comparison, trend or effect is
  estimated, and the brief records no causal estimate (Design and
  question-level findings; Interpretation and placement).
- Measurement validity: Minor concern. The questions measure stated attitudes
  directly, for example "Do you believe AI is a threat to your current job?";
  they do not measure task time, realized productivity or overtime (Design and
  question-level findings).
- Precision and reported uncertainty: Major concern. The shares are recorded
  without an interval, standard error or margin of error; whether the source
  reports any is not stated in the brief; original not opened on 2026-12-20.
- Conflict of interest: Minor concern. The brief records that "Stack Overflow
  has commercial AI/community products" (Interpretation and placement) but
  does not name them, and no registered source states what they are, so
  whether Stack Overflow sells tools of the kind the AI questions ask about
  is open. A funding or conflict-of-interest statement is not stated in the
  brief; original not opened on 2026-12-20.
- Transparency of data, method or code: Minor concern. The methodology page
  is published and was read in full (opening paragraph); the brief mentions
  "The survey dataset" without saying whether it can be obtained
  (Interpretation and placement); data availability is not stated in the
  brief; original not opened on 2026-12-20.
- Grey literature only: Not applicable (the source reports a survey design).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (survey); two
  major concerns (selection, precision).

## Interpretation and placement

**Publisher:** largely favorable attitudes coexist with trust/context concerns.
**Repository:** this limits a general fear-driven adoption story; it does not show
that no developer is anxious. Keep the short balanced context beside the
work-intensity hypothesis in R1 Ch 1, outside the experimental-results table.

No raw-data reanalysis, population inference, causal estimate or CI is claimed.
Stack Overflow has commercial AI/community products; disclose that context
without alleging distortion. The survey dataset is not ingested, redistributed
or independently analyzed, so no separate DS record is created.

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
