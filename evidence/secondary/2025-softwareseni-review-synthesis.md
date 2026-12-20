+++
source_ids = ["S-2025-04"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["README.md", "REFERENCES.md"]
+++

# SoftwareSeni: review-cost synthesis without an adopted multiplier

**S-2025-04.** James A. Wondrasek / SoftwareSeni,
[*Why AI Coding Speed Gains Disappear in Code Reviews*](https://www.softwareseni.com/why-ai-coding-speed-gains-disappear-in-code-reviews/),
11 August 2025. Unversioned commercial practitioner synthesis, read in full
20 Oct 2026 UTC / 21 Oct Europe/Warsaw. Visible publication/JSON-LD date is 2025-08-11;
Yoast metadata reports a 2026-09-22 modification while another embedded schema
still says 2025-08-11. These dates do not establish what the article said in 2025.
No historical snapshot or original dataset is claimed.

## Source content versus adopted evidence

The article discusses downstream review/debugging costs, also recommends review
automation/training and argues senior developers can obtain useful gains. It
summarizes different studies and commercial reports. Its review-time examples
include 91% and 26%, not an original 2–3× estimate. These are **the article's
secondary claims**, not newly verified Faros/Harness results or one pooled
population. Following its linked reporting is not equivalent to reviewing each
underlying questionnaire/telemetry design. No such quantitative result is
adopted by this repository through this source.

**Repository disposition:** remove the unsupported 2–3× assertion in R1 Ch 4.
Retain this discovery/correction brief, bibliography and evidence navigation;
the reference-only Ch4 citation is removed after Astra's placement review because
it adds no distinct analysis. No live report or protocol use remains. Investigate
local review effort rather than substituting a different secondary number. Faros, Harness
and DORA originals are held outside retained empirical evidence here, with an
explicit orphan disposition in the trace; they are not Xu and do not add a
replication count. No source-specific multiplier calibrates the scenario.

**Limitations/interests:** SoftwareSeni sells development-team capacity and the
current article promotes that service. Mixed source designs and an unversioned
promotional page limit inference. This documents commercial context, not alleged
misconduct. Proposed practices are author recommendations, not validated
thresholds or universally necessary staffing interventions.

## Source strength

- Source kind: grey or vendor literature. A commercial practitioner
  synthesis that summarizes different studies and commercial reports; its
  review-time examples, which include 91% and 26%, are the article's
  secondary claims, and
  the brief names the Faros, Harness and DORA originals in this connection
  (Source content versus adopted evidence). It has no design of its own, and
  the underlying studies are not rated here.
- Design (studies): Not applicable. A summary of other people's studies; see
  the grey-literature items.
- Selection: Not applicable (grey literature; see "method stated" below).
- Confounding: Not applicable (grey literature; see "method stated" below).
- Measurement validity: Not applicable (grey literature; see "method stated"
  below).
- Precision and reported uncertainty: Not applicable (grey literature; see
  "method stated" below).
- Conflict of interest: Not applicable (grey literature; see "objectivity"
  below).
- Transparency of data, method or code: Not applicable (grey literature; see
  "cites own sources" below).
- Grey literature only:
  - Producer authority and track record: Minor concern. James A. Wondrasek /
    SoftwareSeni, an unversioned commercial practitioner synthesis (opening
    paragraph). Track record is not stated in the brief.
  - Method stated: Major concern. The article combines results of mixed
    source designs that are not one pooled population (Source content versus
    adopted evidence; Limitations/interests); how it selected or analysed
    them is not stated in the brief; original not opened on 2026-12-20 (the
    publisher host was refused by the proxy).
  - Objectivity and conflict of interest: Minor concern. "SoftwareSeni sells
    development-team capacity and the current article promotes that service"
    (Limitations/interests). A funding or conflict-of-interest statement is
    not stated in the brief; original not opened on 2026-12-20. Product:
    SoftwareSeni's development-team capacity; judgment: a vendor link is
    visible, but the service sold is development-team capacity, not tools or
    a service of the kind the article evaluates (the effect of AI coding
    speed gains on review cost), so `Minor concern`, not `Major concern`.
  - Date and currency: Minor concern. Visible publication and JSON-LD date
    11 August 2025; Yoast metadata reports a 2026-09-22 modification; these
    dates do not establish what the article said in 2025, and no historical
    snapshot is claimed (opening paragraph).
  - Cites own sources: Minor concern. The article follows linked reporting
    on other studies and commercial reports, but following that reporting is
    not equivalent to reviewing each underlying questionnaire or telemetry
    design, and no quantitative result is adopted through this source; its
    examples include 91% and 26%, not an original 2–3× estimate (Source content
    versus adopted evidence).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature
  without a stated method; one major concern (method stated).

## Repository integration audit

Primary /root (Sol), 2026-10-21, Europe/Warsaw. Primary Flow B for legacy
citations; Flow A for distinct originals/posts. Flow C reset requirements apply
to clarified legacy identities. The [issue61 occurrence/numeric/placement trace](../../governance/reviews/issue-61-2026-10-21-survey-audit.md)
records all uses and source boundaries. Overall protocol outcome: **Protocol
clarification**, with indirect demand/scenario uses distinguished from empirical
control validation; no new threshold or gate. Machine-readable Current use in the front matter
matches the registry and does not assert support for entire listed files.

Sol checkpoint state: **Needs re-review / Needs re-verification / —**. The Source
label is clarified relative to the trusted base; the existing transition rule
requires this reset in the identity-changing PR. The original was actually read
within the stated access limits and bounded independent review was performed.
That work does not bypass reset eligibility or Astra's acceptance. A later checked
state pass, after accepted identity integration, must complete the lifecycle.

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
