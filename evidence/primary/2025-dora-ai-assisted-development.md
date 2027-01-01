+++
source_ids = ["P-2025-10"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md", "evidence/primary/2024-dora-accelerate-state-of-devops.md"]
+++

# DORA 2025: AI adoption, throughput, instability and capabilities

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a session compared this brief with the original for REV-1. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-31, #236 (step 6): the intervals of Figure 28 and two case quotations

This section supersedes the state sentences of the dated sections below.

- **Trigger.** The source is unchanged (report v. 2025.2; the PDF was opened again on
  2026-12-31). What changed is this brief: it recorded no interval, and it left out
  two case quotations of the foreword. Independent review 5 of the COD-1 labelling
  found both
  ([record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling-review-5.md),
  N4 and N5). A change to a brief that repository text relies on, with the source
  unchanged, is Flow D.
- **Added.** The 89% credible intervals of Figure 28, among them that of delivery
  throughput, which includes zero, also where this brief itself uses higher throughput;
  two second-hand quotations from p. 10.
- **Not changed.** Every association as the report's text states it, the direction of
  every card row, every other finding and locator, and every mark of the strength
  checklist. Pages 52 to 142
  stay unread for this brief; the reviewer searched them as text.
- **Uses.** The Code card, this brief's repository interpretation, its H0-A, H0-B
  and ALT-2 rows and its source hypothesis comparison, the registry row and the ALT-2 row of the 2024 DORA brief name higher
  throughput as the report's text gives it. The Code card, this brief and the registry
  row now add what Figure 28 shows; the 2024 row only says what the 2025 report states.
  No report, README or protocol text uses an estimate.
- **States.** Evidence review stays **Reviewed brief**. Integration audit is
  proposed as **Verified** with `Last verified` 2026-12-31, in the same pull
  request as the change
  ([same-PR final verification](../../governance/status-model.md#same-pr-final-verification);
  [implementation record](../../governance/reviews/issue-236-2026-12-31-brief-corrections-implementation.md), which has the claim-to-source
  trace and the protocol outcome, **No protocol change**). It stands only if an
  independent review confirms the head that carries it.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`dora-survey`); COD-2 `Cannot distinguish` / `Weak` (`dora-survey`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`dora-survey`); REV-2 `Cannot distinguish` / `Weak` (`dora-survey`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the report PDF still carries the stamp v. 2025.2; DORA's errata page (last updated 24 November 2025) names v. 2025.2 as the latest version (with a printed v. 2025.2.p); its one erratum to v. 2025.2 within the pages read is a corrected caption for Figure 32 on p. 51 ("A clear and communicated AI stance determines AI's impact on organizational performance"), which agrees with this brief's p. 51 AI-stance moderation statement, and no use rests on it; the announcement and companion posts keep `datePublished` 2025-09-23 and 2025-12-10.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidates C03 and C04 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145),
registered as **one object**). Evidence review is **Reviewed brief** for the
pages read (access boundary below); the value stream management (VSM) chapter
remains **held**, as #153 records. Integration audit is proposed as **Verified / 2026-11-29** in this
verification-proposal commit (implementation record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new commit
and the review is repeated. The work record keeps a non-`Confirmed` value until
the record-only commit (F-4). See the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

DORA / Google Cloud,
[*State of AI-assisted Software Development 2025*](https://services.google.com/fh/files/misc/2025_state_of_ai_assisted_software_development.pdf),
PDF stamped **v. 2025.2**; the PDF carries no date. Announced by Nathen Harvey and
Derek DeBellis in
[*Announcing the 2025 DORA report*](https://cloud.google.com/blog/products/ai-machine-learning/announcing-the-2025-dora-report),
Google Cloud Blog, **23 September 2025**. Companion post: Nathen Harvey and
Allison Park,
[*From adoption to impact: Putting the DORA AI Capabilities Model to work*](https://cloud.google.com/blog/products/ai-machine-learning/from-adoption-to-impact-putting-the-dora-ai-capabilities-model-to-work),
displayed date and `datePublished` **10 December 2025** (R0 recorded 2025-12-09;
the page read here shows 10 December).

**P-2025-10; primary empirical research (survey) with first-party companion
posts.** Not peer reviewed. **One object, not two:** the companion post reports
the capabilities model estimated "From the same set of respondents" as the
report, carries no new data, and summarizes the report's own capabilities-model
chapter. The registry precedent registers a study with its first-party author
report as one object ([P-2025-01](2025-metr-experienced-developer-productivity.md))
and registers a separate object only for a new study or dataset
([P-2026-03](2026-metr-productivity-design-update.md)). R0 routed them as one
object. The separate "DORA AI Capabilities Model report" that the companion post
links was not read and is not part of this registration.

**Access boundary.** Both blog posts were retrieved as raw HTML through the proxy and
parsed by script; quotes from them are byte-checked. The report PDF could not be
downloaded on 2026-11-29 (egress proxy refused the host). Through WebFetch its text
conversion is 117,615 characters and ends inside **p. 51** (first capability of the
capabilities-model chapter); quotes from it were confirmed by exact-string prompts
against that conversion (helper model; no byte-level copy). **Unread:** everything after
p. 51, including the rest of the capabilities chapter, the VSM chapter (about p. 73),
the methodology chapter and the appendix (from p. 138). On 2026-12-31 a second session
went through all 142 pages of the PDF for results on the outcome, the neighbours and the
exposure of the second part of REV-1 only; what it found is under *Further results of
the original*. For everything else the pages after p. 51 are still unread.

## Research question, design and population (pages read)

A global survey of "nearly 5,000" technology professionals fielded 13 June to 21 July
2025, with more than 100 hours of qualitative data. AI adoption is measured by a factor
built with exploratory factor analysis; seven team profiles come from cluster analysis;
estimates are reported with 89% credible intervals. Ten outcomes (p. 37): organizational
performance, delivery throughput, friction, team performance, delivery instability,
product performance, individual effectiveness, valuable work, burnout and code quality.
Throughput is "how many changes can move through the system over a period of time";
instability "how well the software deployments go", with change fail rate and rework
rate named (p. 13; the factors of each are under *Further results of the original*).
Full estimation details are in the unread methodology chapter.

## Directly observed findings (survey associations)

- "Ninety percent of this year's survey respondents report using AI at work"
  (p. 24); more than 80% perceive higher productivity (p. 30); 30% report little or
  no trust in the code generated by AI (p. 4; p. 31 frames it as AI-generated output).
- Associations with AI adoption (pp. 38–42): higher organizational performance,
  throughput, team performance, product performance, individual effectiveness,
  valuable work and code quality; **increased delivery instability**; no
  relationship with friction or burnout. Throughput's relationship "has turned
  from negative to positive" relative to 2024 (p. 42).
- p. 45: no detected impact of AI on developers' sense of meaningful work.
- Effect sizes and intervals are in figures; none is adopted. Figure 28 (p. 38) was
  read on 2026-12-31 from the vector drawing of the page. The 89% credible interval
  for delivery throughput runs from about −0.001 to 0.059 in standardized units, so
  it includes zero although the text says that throughput is higher. The others, in
  the same units: individual effectiveness 0.146 to 0.198, instability 0.067 to
  0.129, organizational performance 0.066 to 0.123, valuable work 0.059 to 0.113,
  code quality 0.039 to 0.102, product performance 0.028 to 0.083, team performance
  0.002 to 0.055, burnout −0.017 to 0.036, friction −0.046 to 0.011.
- p. 10 (foreword), second-hand case quotations, not DORA measurements (added
  2026-12-31): Adidas, "productivity gains of 20% to 30%, as measured by increases in
  commits, pull requests, and overall feature-delivery velocity", for teams with
  loosely coupled architectures and fast feedback loops, and "little or no AI
  benefits at all" for teams with slower feedback loops; Booking.com, "up to 30%
  increases in merge requests". Neither compares a growth in activity with a growth
  in delivery; none is adopted.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-07.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Sense of ownership of code | "with 78% certainty" AI adoption is not associated with a diminished sense of personal ownership of code; a "21%" probability that AI decreases it. Figure 30 shows lower mean agreement with AI than without on the four positive items, with intervals that overlap (read by eye). | p.46, Figure 30 |
| Importance of reading code and knowing the codebase | AI adoption did not change the perceived importance of "Reading and reviewing code" or "Understanding your team's codebase" (only prompt engineering and syntax memorization rose). | p.47 |
| Whether AI adoption softens the harm of instability | Checked whether AI adoption weakens the harm of instability: "no evidence of such a moderating effect". | p.41 |
| Reliance on rollback | More frequent rollback use amplifies AI's association with team performance; "rollback reliance does not directly reduce instability". | pp.56-57, Figure 39 |
| Perceived code quality | 59% say AI improved their code quality (31% only "slightly"), 30% no impact, 10% worsened. | p.30, Figure 25 |
| Internal data and a clear AI stance as moderators | AI-accessible internal data amplifies AI's association with code quality ("high degree of certainty"); a clear AI stance amplifies the one with throughput ("lesser degree of certainty"). | pp.55-56, Figure 37; p.52, Figure 34 |
| Use of AI in code review | 56% of those who perform code review use AI for it (53% of respondents perform it). | p.27, Figure 21 |
| The authors on deciding and verifying | Friction "shifts from manual grind to deciding and verifying", including "assessing code that looks remarkably similar to correct code". | p.40 |
| The authors on review queues | Code written faster "still needs to go through testing and review queues"; delivery pace is unlikely to change unless the surrounding workflows change. | p.81 |
| Rework rate, change failure rate and lead time, all respondents | Rework rate (share of deployments unplanned to fix a user-facing bug), shares of respondents: 6.9, 5.8, 13.7, 26.1, 24.7, 15.4, 7.3% over the bands 0-2% to >64%. Change failure rate: 8.5, 8.1, 19.6, 26, 19.5, 12.5, 5.9%. Lead time commit to production: from under one hour 9.4% to over six months 2%. | pp.20-21, Figures 11, 14, 15 |
| The authors on instability and large batches | On instability: "We have hypothesized that this is likely, in part, because it is harder to review larger batches of code." p.64: AI "can increase the volume and velocity of changes, which can also lead to more instability". A hypothesis of the authors, not a result. | p.57; p.64 |
| What throughput and instability are made of | Throughput has three factors: lead time for changes (commit to production), deployment frequency, failed deployment recovery time. Instability has two: change fail rate, rework rate. The survey items are listed in the appendix. None counts changes admitted to review, and lead time from commit is not a review time. | p.13; pp.138-139 |

## Source-author interpretation (verbatim checks)

- p. 3: "AI's primary role in software development is that of an amplifier."
- p. 3: "Without this foundation, AI creates localized pockets of productivity
  that are often lost to downstream chaos."
- p. 35: "Widespread adoption doesn't automatically equal widespread value."
- p. 40, Friction subsection (part of a longer sentence): as one possible reason why
  AI adoption shows no relationship with friction, the authors suggest that "an
  increase in change volume without a corresponding set of evolved guardrails,
  roles, and "golden paths"" could increase verification and coordination costs,
  which may cancel individual gains; the next sentence is "However, we don't
  believe the story of friction is purely systemic." This is DORA's conjecture
  about friction, not a finding about instability; it is context for REV-1
  (verification cost) only.
- p. 42: the throughput reversal suggests "people, teams, and tools have adapted";
  the authors say the survey cannot explain why instability did not reverse.
- p. 5: "VSM acts as a force multiplier for AI investments."
- Announcement blog: "AI accelerates software development, but that acceleration
  can expose weaknesses downstream."
- Announcement blog (not the report): "Without robust control systems, like
  strong automated testing, mature version control practices, and fast feedback
  loops, an increase in change volume leads to instability." The report's own
  instability discussion (pp. 41–42) does not use this sentence.
- Companion blog: seven capabilities, "Clear and communicated AI stance",
  "Healthy data ecosystems", "AI-accessible internal data", "Strong version control
  practices", "Working in small batches", "User-centric focus" and "Quality
  internal platforms", described as "proven to amplify the positive impact of AI
  on organizational performance". On platforms: "It prevents individual
  productivity gains from being lost to downstream bottlenecks." On VSM: AI gains
  should not create "local optimizations that pile up work downstream".

The report text read uses "associated with", "relationship" and "estimate", and
calls the survey "a snapshot, not a video of a dynamic process" (p. 36). "Proven
to amplify" in the companion post is stronger than the cross-sectional design
supports; this brief records it as source-author interpretation.

## Derived findings

None. The interval ends of Figure 28 were read from the drawing on 2026-12-31 (top
section); nothing was recomputed from data.

## Repository interpretation

Large-sample cross-sectional survey associations: in 2025, higher AI adoption goes with
higher self-reported product performance and higher delivery instability; the report's
text also gives higher throughput, whose 89% interval in Figure 28 includes zero. DORA's
own interpretation is the whole-system argument (amplifier, downstream loss) and a set
of capabilities said to moderate AI's association (small batches, platforms, VSM); the
report gives a moderation result for each of its seven capabilities (Figures 31 to 44,
pp. 51 to 62), some of them adverse: small batches slightly reduce the benefit for
individual effectiveness (p. 58), without a user focus AI goes with lower team
performance (p. 60), and with quality internal platforms it goes with more friction (p.
62). The change-volume account of instability is stated in the announcement post. The
report gives a like one as the authors' hypothesis and not as a result: "We have
hypothesized that this is likely, in part, because it is harder to review larger batches
of code" (p. 57); p. 64 says, as advice, that AI "can increase the volume and velocity
of changes, which can also lead to more instability". The throughput estimate is
positive but its interval includes zero, so it weakens a strong claim that AI gains do
not reach delivery only slightly; the instability association fits a downstream-cost
claim. Neither is causal, and the moderation results are not intervention tests.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Mixed | Positive associations with throughput (89% interval includes zero) and product performance alongside higher instability; whole-system capacity ratio not measured. |
| H0-B | Mixed | Throughput, positive in the report's text with an 89% interval that includes zero (Figure 28), weakens strong attenuation only slightly; the instability association (pp. 38–42) and the authors' "downstream chaos" reading (p. 3) support a partial loss. Associations only. |
| DEP-1 / OPS-1 | Supports (weak) | Instability (change fail and rework rates) rises with adoption (pp. 38–42); self-reported, cross-sectional. The change-volume explanation is the announcement post's and, in the report, a hypothesis of the authors (p. 57) and advice (p. 64), not a finding. |
| ALT-2 | Supports (weak) | The authors read the 2024→2025 throughput reversal (the 2025 interval includes zero) as adaptation; separate annual samples cannot show within-team adaptation. |
| ALT-1 | Context | The report gives a moderation result for each of its seven capabilities (Figures 31 to 44, pp. 51 to 62), some of them adverse. No direction is assigned until the chapter is read for this card. |
| REV-2 / INTG-2 / DEP-2 / BAL-1 | Context | Small batches, platforms and VSM are proposed remedies, as moderators in the posts and in the report's chapter on capabilities (not yet read for these cards); any moderation estimates would not be tests of a specified intervention against a comparator. |
| VAL-1 | Context | User-centric focus is said to amplify AI's benefit to team performance; user-task outcomes not measured. |
| HUM-2 | Weakens (weak) | No relationship with burnout in this survey; one cross-sectional self-report measure. |
| ALT-5 | Cannot distinguish | Self-selected respondents and adoption; no assignment. |

**Source hypothesis comparison.** The same pattern (higher instability beside a
throughput that the report's text gives as higher, with an 89% interval in Figure 28
that includes zero; no outcome that measures coding activity) is predicted by H0-B and by
ALT-2 (early instability while teams adapt); a cross-sectional survey cannot tell
them apart. Same entity as P-2024-02: the two
DORA reports share a programme and method and form **one independence family**.

## Source strength

- Source kind: study (survey report, v. 2025.2, with first-party companion
  posts; not peer reviewed). Pages 1–51 read; the methodology chapter and the
  appendix are unread (Citation, version and access). On 2026-12-31 a second session
  read all 142 pages, for the second part of REV-1 only.
- Design (studies): descriptive, survey or case study. A cross-sectional
  global survey of "nearly 5,000" technology professionals fielded 13 June to
  21 July 2025; AI adoption is a factor from exploratory factor analysis and
  team profiles come from cluster analysis (Research question, design and
  population; p. 36: "a snapshot, not a video of a dynamic process").
- Selection: Major concern. Respondents and adoption are self-selected
  (Limitations, conflicts and external validity). How respondents were
  recruited and who did not respond is not stated in the brief; original not
  opened on 2026-12-17 (the report host was refused by the proxy, and the
  methodology chapter lies in the unread pages).
- Confounding: Major concern. Cross-sectional associations from separate
  annual samples (p. 36; ALT-2 row). How other differences between higher and
  lower adopters were handled is not stated in the brief (estimation details
  are in the unread methodology chapter); original not opened on 2026-12-17.
- Measurement validity: Major concern. The outcomes are self-reported survey
  constructs (Limitations, conflicts and external validity): throughput is
  "how many changes can move through the system over a period of time" and
  instability names change fail rate and rework rate (p. 13), measured by
  survey items, not by delivery records; the extracted layout of the third
  factors is unclear (p. 13).
- Precision and reported uncertainty: Minor concern. Estimates are reported
  with 89% credible intervals (Research question, design and population), and
  Figure 28 (p. 38) draws them; read on 2026-12-31 (Directly observed
  findings). They are about 0.05 to 0.06 wide in standardized units, and that of
  delivery throughput includes zero.
- Conflict of interest: Major concern. DORA is a Google Cloud research
  programme and the report lists platinum and gold sponsors, names not in the
  extract; no funding statement was found in the pages read, and a
  conflict-of-interest statement is not stated in them (Limitations, conflicts
  and external validity). A producer link to Google is visible. Product and
  judgment: Google sells, in paid Google Cloud plans, Google Antigravity,
  "our agentic development platform built for software engineers", offered
  as "enterprise AI coding", and access to Gemini models through an API
  (Google Cloud page,
  [D-2026-16](../documentary/2026-google-cloud-gemini-for-business-page.md),
  https://cloud.google.com/gemini, opened on 2026-12-20). The report studies
  AI-assisted software development, so the author judges the producer a
  seller of tools of the kind studied, which makes this a major concern
  whatever the direction of the results. The sponsors' products are not
  recorded. The mark rises from `Minor concern` (2026-12-17) and the count
  of major concerns from four to five.
- Transparency of data, method or code: Major concern. The methodology chapter
  and the appendix (from p. 138) are unread; whether data, method details or
  code can be inspected is not stated in the brief; original not opened on
  2026-12-17.
- Grey literature only: Not applicable (the source reports a survey design).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (survey); five
  major concerns (selection, confounding, measurement, conflict of interest,
  transparency).

## What the source does not establish

Causal effects of AI adoption; magnitudes adopted in this repository; that the
capabilities cause better outcomes; review load; ownership beyond a self-reported sense
of it (p. 46: with 78% certainty AI adoption is not associated with a diminished sense
of personal ownership, with a 21% probability that it decreases it; Figure 30 shows
weaker agreement with AI on the four positive items, with intervals that overlap);
anything in the unread chapters, including VSM.

## Limitations, conflicts and external validity

DORA is a Google Cloud research programme; Google sells AI coding tools, and the
report lists platinum and gold sponsors (names not in the extract). No funding
statement was found in the pages read. Self-selected respondents, self-reported
outcomes, cross-sectional associations, 2025 tools. Partial read (pp. 1–51; on 2026-12-31
all pages, for the second part of REV-1 only).

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153.
- `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior statements of the thesis and
  mechanism": names DORA among organizations whose statements the R0 search
  located, citing the R0 record. Organization-level mention only; matches the source.
  Since F-3 (as corrected in correction round 1) the same sentence also names
  P-2025-10 among the five sources with reviewed evidence briefs, with a link to the
  Source Registry; the path and the `Current use` set are unchanged.
- Mention without use (inspected, no change): the SoftwareSeni brief and its
  `REFERENCES.md` note say no DORA result is adopted through that source.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`dora-survey`); COD-2 `Cannot distinguish` / `Weak` (`dora-survey`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`dora-survey`); REV-2 `Cannot distinguish` / `Weak` (`dora-survey`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

- `evidence/primary/2024-dora-accelerate-state-of-devops.md` (added to `Current use`
  2026-11-30, PR #164 correction round 1, after a Codex finding): the DORA 2024 brief's
  ALT-2 row says DORA 2025 "reports the throughput sign reversed". This matches this
  brief's p. 42 statement that throughput's relationship "has turned from negative to
  positive" relative to 2024. Same programme, separate samples, one independence family.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Weak`; activity
versus delivery output, `Not informative` (`no-measure`) / `Weak`. The matrices hold the
current labels, and what this brief says elsewhere of its COD-1 rows is history. The
register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2025-10, report v. 2025.2 (pp. 1–51 read;
  on 2026-12-31 all pages, for the second part of REV-1 only),
  blogs of 2025-09-23 and 2025-12-10, read 2026-11-29.
- Search on 2026-11-29: ID, "DORA", "State of AI-assisted", "amplifier",
  "Capabilities Model", "value stream", "instability" across `report/`,
  `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`. No report, README, map or
  protocol use of this report.
- Trace: [implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-independent-review.md`.
- Review date: — (pending).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
