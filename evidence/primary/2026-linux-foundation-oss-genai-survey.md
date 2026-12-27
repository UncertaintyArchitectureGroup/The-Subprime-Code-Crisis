+++
source_ids = ["P-2026-16"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-30"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Linux Foundation Research: open source maintainers and contributors in the generative AI era

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-1 (review-process component) `Supports` / `Weak` (`linux-foundation-survey`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`linux-foundation-survey`); REV-2 `Cannot distinguish` / `Weak` (`linux-foundation-survey`);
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
Version check on 2026-11-30 (WebFetch, helper-model reading): the report page still gives the same title, authors, DOI 10.70828/BUHS3754 and PDF link, with no version or revision note.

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

**Denominator note, 2026-11-29 (#146 independent review, finding 7).** The report
states: "of the 234 contributors and/or maintainers surveyed, 206 identify as
contributors and 134 as maintainers (Figure 23)"; the roles overlap. Figure 1's
note reads "Q39 x Q28 x Q29. Number of respondents = 174." for a cross-tabulation.
174 therefore exceeds the 134 respondents who identify as maintainers and is not a
count of maintainers; the report does not explain the difference. The source
words the review-time result as maintainers' reports ("64% of maintainers on
these projects report extended review periods"), and the register follows that
wording. Where this brief writes "n = 174" for the review-time item, it means the
Figure 1 respondent count, not a maintainer subset.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D23, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Sam Boysel (The Linux Foundation) and Anni Lai (Generative AI Commons), foreword by
Brian Proffitt (Red Hat). *Navigating Open Source Software Development in the
Generative AI Era: Challenges and Opportunities for Project Communities*. Linux
Foundation Research, October 2026 (cover date). DOI 10.70828/BUHS3754 (given on the
[report page](https://www.linuxfoundation.org/research/oss-development-gen-ai-era-2026?hsLang=en);
not printed in the PDF text). [PDF](https://www.linuxfoundation.org/hubfs/Research%20Reports/Navigating-Open-Source-Software-Development-in-the-Generative-AI-Era.pdf?hsLang=en),
CC BY-ND 4.0. Institutional research report; not peer reviewed.

**P-2026-16; primary empirical research; self-selected web survey.** Reviewed
object: the October 2026 PDF linked from the report page (no version number
printed). Read on 2026-11-29 through WebFetch (report page and PDF text, two
passes; quotes and denominators confirmed by exact-string prompts; chart images
and sponsor logos not seen). The 2026-10-20 announcement recorded by #111 was not
opened.

## Research question, design and population

Purpose: describe how generative AI is changing OSS contribution and maintenance,
from maintainers' and contributors' reports. Method (p. 29): 45-question web
survey; instrument developed February–April 2026, fielded April–June 2026;
distributed through "Linux Foundation newsletter subscribers, Linux Foundation
social media channels, research partner email/social channels" (partners Red Hat,
OpenSSF, Kaiyuanshe, GOSIM, LF AI & Data); "234 qualified respondents" (screening
criteria not described); margin of error ±6.41% at 95% confidence; no weighting
described. Each item has its own denominator (n = 96 to 234). All quantities are
respondent estimates, not observed project data.

## Directly observed findings

Every key finding stated in text, with its denominator; chart-only values are
named and not recorded:

- **Low-quality / AI-generated PRs (adverse).** p. 9 (verbatim): "On average, 25%
  of incoming PRs are estimated to be AI-generated low-quality contributions";
  the Figure 2 label (p. 10, n = 111) is "Average estimated percentage of incoming
  PRs that are low-quality and/or AI-generated", so the item combines the two.
  Means by project size: large 31%, medium 20%, small 23%. Cover: "1 in 4
  incoming contributions are AI slop".
- **Review time (mixed; adverse on larger projects).** Figure 1 (p. 9, n = 174) has
  two categories, "Increased review time" and "Reduced review time", and rows for
  all maintainers, project sizes and roles. The text states the increased-review
  share by project size (verbatim): "large projects see a markedly higher
  increased-review share (64%) than small (46%) or medium (55%) projects"; p. 6
  (verbatim): "64% of maintainers on these projects report extended review
  periods" (partial quote, large projects). The all-maintainers share and every
  reduced-review-time share are **chart-only** (14 unaligned chart numbers in the
  conversion; row assignment not confirmed) and are not recorded. Roles
  (verbatim): "Solo maintainers stand out as the only role where reduced review
  time approaches or exceeds the share reporting an increase"; "Lead and
  co-maintainers bear the heaviest burden, reporting the highest rates of
  increased review time (Figure 1)."
- **Top concerns (Table 1, p. 8, n = 133).** Large projects: maintainer burnout
  first (63%); small and medium: contribution quality first (51%, 50%).
- **Volume (Figure 3, n = 111).** 59% of maintainers report increased contribution
  volume, 4% decreased.
- **Policies and verification.** Formal policy permitting AI 35%, no policy and
  none planned 32%, planning 23%, prohibition 10% (n = 119); verification mostly
  trust-based (47%) or manual vetting (44%), none 26% (n = 131).
- **Community effects (mixed).** p. 15 (n = 118): "71% of maintainers agree that
  genAI reduces the barrier to entry for OSS"; 53% disagree that community trust
  has improved, 13% agree; 46% say mentorship need increases, 32% decreases (n =
  114).
- **Contributor practice.** 61% report detailed line-by-line review and full
  functional testing before submitting AI-assisted work (n = 137).
- **Time savings (favourable, self-reported).** Figure 19 (p. 23, "Q23. Number of
  respondents = 96."): estimated time reductions of 52% for code authoring, 44%
  for code review and feedback, 20% for technical discussion and 19% for
  discussion on proposals; for high-complexity tasks 64% save time and 21% need
  more (n = 136); low- and moderate-complexity tasks (verbatim): "Generative AI
  saves time most reliably for low [79% save time] and moderate [83% save time]
  complexity tasks"; 66% reinvest saved time in technical debt (n = 139).
  Executive summary (p. 6, verbatim, in parts): "Maintainers specifically benefit
  from highly efficient technical discussions and proposal reviews," "saving
  between 25% and 40% of their time". By role (p. 24, Figure 20, n = 96,
  verbatim, in parts): maintainers versus contributors "discussion on proposals
  (−26% vs. −7%)" and "technical discussion (−25% vs. −12%)"; contributors versus
  maintainers "code authoring (−58% vs. −49%)", "meaning the pooled −52% figure is
  largely contributor-driven". The text read gives no maintainer value of 40%, so
  the upper end of the executive summary's range is not traced to a printed
  figure.
- **Perceived effects (Figure 8, chart-only rows).** Figure 8 also has rows for
  lower maintenance burden, improved security, improved code quality, increased
  sustainability and increased innovation; their values are chart-only and were
  not read. Only the barrier-to-entry and community-trust rows are stated in text
  (above).
- **AI use in preparing the report (p. 29).** LF Research uses generative AI for
  tasks including synthesizing data and supporting drafting; "All AI-generated
  content is reviewed and revised as needed."

## Derived calculations

Recomputed by script: margin of error for n = 234 at p = 0.5 is 1.96 × √(0.25 /
234) = **6.41%**, matching p. 29; it does not apply to items with smaller n. No
other figure can be recomputed: item counts are reported as percentages without
raw counts. The executive summary's "up to 31%" for low-quality PRs is the
large-project mean, not a maximum. The 96 printed for Figure 19 is also printed
for the non-adopter item (Figure 18); whether both are correct could not be
checked.

## Source-author interpretation

Generative AI lowers barriers and saves contributors and maintainers time, while
low-quality submissions, review load and burnout rise for maintainers of large
projects; projects need structured AI policies and verification.

## Repository interpretation

A self-selected survey of OSS participants where reported time savings, including
in code review, coexist with maintainers' reports of more low-quality and/or
AI-generated submissions, longer review periods and burnout concerns. It records
perceptions and estimates, not observed review times or PR counts, and the 25%
headline does not separate "low-quality" from "AI-generated". Both the favourable
and adverse reports can be true for different respondents and tasks.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REV-1 | Supports (weak, self-reported) | Increased review time is reported by 64% of maintainers on large, 55% on medium and 46% on small projects (text, n = 174), with lead and co-maintainers reporting the highest rates, 59% reporting higher volume and about a quarter of incoming PRs estimated low-quality and/or AI-generated. Against: Figure 1 also has a "Reduced review time" category (shares chart-only, not read), and for solo maintainers reduced review time "approaches or exceeds" an increase; maintainers report 25–26% savings on technical discussion and proposals. No observed waiting, quality or capacity measures. |
| ALT-6a | Context | Contributors and maintainers report large time savings (19–52%, n = 96), including 44% in code review and feedback; self-estimated, not netted against maintainer burden. |
| HUM-2 | Context | Burnout is the top concern for large-project maintainers (63%, n = 133); a concern ranking, not measured exhaustion. |
| REV-2 | Context | Policies and verification practices are described, not evaluated. |
| ALT-5 | Context | Self-selected respondents through LF channels; item non-response; sponsor- and community-distributed. |

**Source hypothesis comparison.** REV-1 predicts reports of rising review demand
and burden; ALT-1 and ALT-6a predict net savings absorbed by the community. The
survey reports both, on different items and denominators (time savings from
genAI users, n = 96, maintainers included; review-time increases from
maintainers, n = 174), so it cannot net one against the other or discriminate
between the accounts, and mostly shows where to measure. Strength if used: weak.

## Source strength

- Source kind: study (institutional research report, not peer reviewed; it
  reports a survey design, so the study items apply).
- Design (studies): descriptive, survey or case study. Self-selected
  45-question web survey, fielded April–June 2026; no comparison group.
- Selection: Major concern. Convenience distribution through Linux Foundation
  and partner channels (p. 29); "234 qualified respondents" with screening
  criteria not described; no weighting described; item non-response, with
  denominators from n = 96 to 234.
- Confounding: Major concern. No comparison is attempted; reports cannot be
  separated from respondents' role, project size or views of the tools.
- Measurement validity: Major concern. All quantities are respondent estimates,
  not observed project data; the 25% headline item combines "low-quality and/or
  AI-generated" PRs (Figure 2 label, p. 10), while the cover calls it "AI
  slop"; time savings are retrospective self-estimates.
- Precision and reported uncertainty: Major concern. The only stated
  uncertainty is a margin of error of ±6.41% at 95% confidence for n = 234 (p.
  29), which does not apply to items with smaller n; the relied-on items (for
  example review time, n = 174; time savings, n = 96) have no interval, and
  several values are chart-only. Per result: margin of error for n = 234 items;
  none for the review-time (n = 174) and time-savings (n = 96) results.
- Conflict of interest: Major concern. Sponsorship is disclosed: the report
  page credits Red Hat as sponsor and lists LF Research, Futurewei, OpenSSF and
  LF AI & Data as participating organizations; the foreword is by a Red Hat
  author. Whether the report has a separate conflict-of-interest statement is
  not recorded in this brief; original not reopened on 2026-12-17 (host not
  reachable). Red Hat sells a generative-AI coding assistant, included in its
  Ansible Automation Platform subscription (Red Hat product page "Automation
  coding assistant", formerly Red Hat Ansible Lightspeed,
  [D-2026-10](../documentary/2026-red-hat-automation-coding-assistant-page.md),
  https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant,
  opened on 2026-12-17: "The coding assistant service is included with your
  Ansible Automation Platform subscription"), which is a tool of the kind the
  survey asks about, so the link counts under the decided reading (maintainer
  decision card of 2026-12-17).
- Transparency of data, method or code: Minor concern. Method summary on p. 29
  (instrument period, channels, respondent count, margin of error); the
  underlying dataset is pointed to a Zenodo community (not opened); screening
  criteria are not described.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; five major
  concerns (selection, confounding, measurement validity, precision, conflict
  of interest).

## What the source does not establish

Observed review times or PR quality; representativeness of OSS maintainers; the
share of PRs that are AI-generated (as distinct from low-quality); causal effects;
net value for projects.

## Limitations, conflicts and external validity

Convenience distribution, no stated screening or weighting, varying item
denominators, retrospective self-estimates. Sponsorship: the report page credits
Red Hat as sponsor and lists LF Research, Futurewei, OpenSSF and LF AI & Data as
participating organizations; the PDF names sponsors only as logos (not seen),
with Red Hat described in text. AI-assisted drafting and synthesis disclosed. The
underlying dataset is pointed to a Zenodo community (not opened). Minor
source-internal differences: attribution of AI assistance is 52% in text and 51%
in Figure 17 (as extracted).

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-1 (review-process component) `Supports` / `Weak` (`linux-foundation-survey`); REV-1 (mechanism and consequences) `Cannot distinguish` / `Weak` (`linux-foundation-survey`); REV-2 `Cannot distinguish` / `Weak` (`linux-foundation-survey`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had rows there since 2026-12-17, under
  #177). State on 2026-12-26, after the re-labelling under #236 and the addition
  of an occurrence part: premise `Not informative` (`no-exposure`) / `Weak`;
  mechanism `Not informative` (`no-exposure`) / `Weak`; occurrence part (pull
  requests per available reviewer; one firm) `Not informative` (`no-exposure`) /
  `Weak`. The matrices hold the current labels. The register is a non-resetting
  `Current use` path, so no state or date changes.

## Repository integration audit

- Source ID and exact version: P-2026-16, October 2026 PDF, read 2026-11-29.
- Search on 2026-11-29: ID, "Linux Foundation", "Boysel", "BUHS3754", "AI slop",
  "Generative AI Commons" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`,
  `DOCTRINE.md`. Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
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

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`, the six
  sources P-2026-11 to P-2026-16, which include this one); the other seven sources
  are in [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
