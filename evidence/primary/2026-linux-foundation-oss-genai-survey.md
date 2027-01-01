+++
source_ids = ["P-2026-16"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Linux Foundation Research: open source maintainers and contributors in the generative AI era

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 11 passages that were wrong,
imprecise or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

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

**P-2026-16; primary empirical research; self-selected web survey.** Reviewed object:
the October 2026 PDF linked from the report page (no version number printed). Read on
2026-11-29 through WebFetch (report page and PDF text, two passes; quotes and
denominators confirmed by exact-string prompts; chart images and sponsor logos not seen
then). The PDF (37 pages, SHA-256
`053eb0f4b4e1e6e42a95a9775485563d2a07065c0865bd56f70988a55f70a2d1`) was read in full on
2026-12-31, with all figures as images. The 2026-10-20 announcement recorded by #111 was
not opened.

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

The findings that the text states, with their denominators, as first recorded; what the
figures and other passages add is under *Further results of the original*:

- **Low-quality / AI-generated PRs (adverse).** p. 9 (verbatim): "On average, 25% of
  incoming PRs are estimated to be AI-generated low-quality contributions"; the Figure 2
  label (p. 10, n = 111) is "Average estimated percentage of incoming PRs that are
  low-quality and/or AI-generated", so the item combines the two. Means by project size:
  large 31%, medium 20%, small 23%. Infographic (p. 2): "1 in 4 incoming contributions
  are AI slop".
- **Review time (mixed; adverse on larger projects).** Figure 1 (p. 9, n = 174) has two
  categories, "Increased review time" and "Reduced review time", and rows for all
  maintainers, project sizes and roles. The text states the increased-review share by
  project size (verbatim): "large projects see a markedly higher increased-review share
  (64%) than small (46%) or medium (55%) projects"; p. 6 (verbatim): "64% of maintainers
  on these projects report extended review periods" (partial quote, large projects). Of
  all maintainers 52% report increased and 17% reduced review time; the other segments
  are under *Further results of the original*. Roles (verbatim): "Solo maintainers stand
  out as the only role where reduced review time approaches or exceeds the share
  reporting an increase" (32% reduced, 23% increased); "Lead and co-maintainers bear the
  heaviest burden, reporting the highest rates of increased review time (Figure 1)."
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
  respondents = 96."): estimated time reductions of 52% for code authoring, 44% for code
  review and feedback, 20% for technical discussion and 19% for discussion on proposals;
  for high-complexity tasks 64% save time and 21% need more (n = 136); low- and
  moderate-complexity tasks (verbatim): "Generative AI saves time most reliably for low
  [79% save time] and moderate [83% save time] complexity tasks"; 66% reinvest saved
  time in technical debt (n = 139). Executive summary (p. 6, verbatim, in parts):
  "Maintainers specifically benefit from highly efficient technical discussions and
  proposal reviews," "saving between 25% and 40% of their time". By role (p. 24, Figure
  20, n = 96, verbatim, in parts): maintainers versus contributors "discussion on
  proposals (−26% vs. −7%)" and "technical discussion (−25% vs. −12%)"; contributors
  versus maintainers "code authoring (−58% vs. −49%)", "meaning the pooled −52% figure
  is largely contributor-driven". The upper end of the executive summary's range is not
  traced: Figure 20 prints 25% and 26% for maintainers on technical discussion and
  proposals, 42% on proposing changes and 46% on code review and feedback, and 40% only
  for contributors, on code review and feedback.
- **Perceived effects (Figure 8).** Figure 8 also has rows for lower maintenance burden,
  improved security and improved code quality (values under *Further results of the
  original*), and for increased sustainability (40% disagree, 31% agree) and increased
  innovation (36% disagree, 40% agree); sums of the printed cells. The barrier-to-entry
  and community-trust rows are stated in text (above).
- **AI use in preparing the report (p. 29).** LF Research uses generative AI for
  tasks including synthesizing data and supporting drafting; "All AI-generated
  content is reviewed and revised as needed."

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-11.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Review time, all segments of Figure 1 | "impact of AI-assisted contributions on average review time", increased / reduced: All maintainers 52% / 17%; Large 64 / 7; Small 46 / 21; Medium 55 / 20; Co 57 / 13; Solo 23 / 32; Lead 61 / 29. n = 174. The figure does not show the rest (31% for all maintainers, repository calculation) | p. 9, Figure 1 |
| Maintainers' own use of AI to vet contributions | Maintainers' use of AI "to vet AI-generated contributions": LLMs to explain/summarize complex logic 58%; check logic bugs or edge cases via AI chat/IDE 48%; automated vulnerability scanning 39%; generate test cases 38%; no AI tools 23%. n = 92, 193 responses. Text: "a partial counterweight against the added review burden". No effect is measured. | pp. 11-12, Figure 4 |
| How AI-assisted contributions are verified, by project size | By project size, large / medium / small: trust-based 53/38/48; manual vetting ("maintainer inspects personally") 56/50/38; attestation requirements 41/31/20; no current verification 15/19/33; automated scanning tools 9/8/20. These are shares of projects, not of content. n = 131. | p. 14, Figure 7 and text |
| Change in contribution volume, by project size | By size, increased / no change / decreased: Large 69/27/4; Small 57/40/3; Medium 52/43/5. n = 111. The question is framed as change "in contribution volume due to generative AI use"; the text says "since the rise of genAI". No dated baseline period or per-maintainer count is given. | p. 11, Figure 3 and text; p. 2 |
| Size of the change in small projects | Small projects: "40% report no change at all alongside 21% seeing growth of more than 50%". No other size of a change is printed. | p. 11, text |
| Vulnerability reports to one project (curl), cited by the report | The curl lead reported being "overwhelmed by AI slop in vulnerability reports" (2025), and by April 2026 had "stopped getting AI slop security reports" and was getting "an ever-increasing amount of really good security reports, almost all done with the help of AI". These are vulnerability reports, not pull requests, and not a survey result. | p. 10, text, footnotes 2-3 |
| Time for code review with generative AI, by role | Reduction in "Code review & feedback" task time with genAI: maintainers 46%, contributors 40%. Authoring code: maintainers 49%, contributors 58%. n = 96, no n per role. | p. 24, Figure 20 |
| Time per task before and after generative AI | Estimated time per task, before / after genAI: authoring code 4 h 18 min / 2 h 6 min; code review & feedback 2 h 30 min / 1 h 24 min. The times are what users of genAI recall, not time per change received. n = 96. | p. 23, Figure 19 |
| Use of generative AI, all respondents | Use of genAI at all: OSS development 59%, other software 49%, other tasks 58%, none 20% (n = 234). Frequency: daily 52%, nearly every day 23%, weekly 20%, monthly 3%, less 2% (n = 187). These are respondents' own levels at one time, not the authors of the changes a given maintainer receives. | p. 34, Figures 31-32 |
| How long respondents have used generative AI | How long respondents have used genAI: under 6 months 16%, 6-12 months 27%, 1-2 years 29%, over 2 years 28% (n = 187). 43% had used it for a year or less (repository calculation). This is not a measured rise in any project. | p. 34, Figure 33 |
| What contributors use generative AI for, and with which tools | Contributors' use for OSS: new features 83%, debugging/testing 78%, refactoring 71%, documentation 69%, "Project management (e.g., code review, issue tagging)" 41% (n = 139). Tools: chatbots 76%, IDE 59%, autonomous agents 52% (n = 139). Daily or nearly daily: chat 76%, completion 65%, agentic 53% (n = 139) | pp. 17, 19-20, Figures 10, 13, 14 |
| Willingness to contribute to unfamiliar projects | Willingness to contribute to unfamiliar projects with genAI: significant increase 43%, slight increase 28%, no change 26%, slight decrease 2%, significant decrease 1% (n = 136). This is willingness, not volume. | pp. 18-19, Figure 12 |
| How AI-assisted work is checked before it is submitted | The other answers beside 61%: "High-level functional testing only" 34%, minimal review 4%, no review 1% (n = 137) | p. 21, Figure 16 |
| Top concerns, full Table 1 | Full Table 1. Small: quality 51%, security 40%, contribution volume 35%. Medium: quality 50%, technical debt 35%, burnout 35%. Large: burnout 63%, quality 60%, contribution volume 43%. n = 133. | p. 8, Table 1 |
| Maintenance burden, code quality and security (Figure 8) | Disagree / neutral / agree (sums of the printed cells, repository calculation): "Lower maintenance burden" 45/15/39; "Improved code quality" 43/23/33; "Improved security" 36/30/34. Printed cells for burden: 29, 16, 15, 20, 19. n = 118. | p. 15, Figure 8 |
| Hours per week on open source | Hours per week on OSS: under 2: 7%; 2-5: 21%; 5-10: 17%; 10-15: 11%; 15-20: 11%; 20-30: 10%; 30-40: 15%; over 40: 8% (n = 138). All activity, not by role, not checking time. | p. 33, Figure 29 |
| What saved time is used for | Reinvestment of saved time also includes quality assurance 53% and "Reducing time spent working on open source overall" 16% (n = 139) | p. 26, Figure 22 |
| Project practices, among them automated checks | Practices used: CI/CD 73%, "Automated testing with strong coverage" 68%, peer review by other collaborators 56% (n = 139). Self-report, not tied to AI-assisted changes. | p. 33, Figure 30 |
| What policies on AI ask for | Among projects with policies: contributor responsibility to review 76%, disclosure 76%, explicit ban 19% (n = 54). Text asserts, without a measure, that formal policies "reduce some review overhead for maintainers" | pp. 12-13, Figures 5-6 and text |
| Share of low-quality or AI-generated pull requests, by role | Mean share "low-quality and/or AI-generated" by role: co 29%, solo 24%, lead 23%. | pp. 9-10, Figure 2 and text |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-03.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Backlog and review queues, in the authors' words | "review the mounting backlog of contribution proposals as they grow in both volume and complexity". No backlog, queue or complexity is measured. p. 27 cites "mounting review queues" as part of anecdotal public discussion; what it then says the study confirms does not name queues. | p. 11 text; p. 27 |
| Reviewer pool and time, in the authors' words | "scale amplifies exposure to low-effort AI submissions rather than diluting it across a larger reviewer pool"; "amplifies the burden rather than disbursing it across more hands"; "even more work for already time-constrained maintainers". The number of reviewers and their time for review are not measured by segment. | p. 9; p. 5 (foreword); p. 20 |
| The authors on easing of the coordination burden | Maintainers' larger savings on discussion are "consistent with their heavier review and communication workload and suggesting genAI is easing exactly the coordination burden that scales with project size". Also: "genAI is not shrinking the overall OSS workload so much as reallocating it". Author interpretation, not measured. | p. 24; p. 26 |
| Length of review times | Foreword: "The largest projects report the longest review times". The survey measures no length of review time, only the share reporting an increase or reduction. p. 8 also calls the lengthening "measurably" so, on the same perception item. | p. 5; p. 8 |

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
| REV-1 | Supports (weak, self-reported) | Increased review time is reported by 64% of maintainers on large, 55% on medium and 46% on small projects (text, n = 174), with lead and co-maintainers reporting the highest rates, 59% reporting higher volume and about a quarter of incoming PRs estimated low-quality and/or AI-generated. Against: 17% of all maintainers report reduced review time (52% report an increase), and of solo maintainers more report a reduction (32%) than an increase (23%) (Figure 1); maintainers who use generative AI report 46% less time for code review and feedback and 25–26% less for technical discussion and proposals (Figure 20). No observed waiting, quality or capacity measures. |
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
- Measurement validity: Major concern. All quantities are respondent estimates, not
  observed project data; the 25% headline item combines "low-quality and/or
  AI-generated" PRs (Figure 2 label, p. 10), while the infographic (p. 2) and the title
  of Figure 2 call it "AI slop"; time savings are retrospective self-estimates.
- Precision and reported uncertainty: Major concern. The only stated uncertainty is a
  margin of error of ±6.41% at 95% confidence for n = 234 (p. 29), which does not apply
  to items with smaller n; the relied-on items (for example review time, n = 174; time
  savings, n = 96) have no interval, and several values stand only in figures. Per
  result: margin of error for n = 234 items; none for the review-time (n = 174) and
  time-savings (n = 96) results.
- Conflict of interest: Major concern. Sponsorship is disclosed: the report page credits
  Red Hat as sponsor and lists LF Research, Futurewei, OpenSSF and LF AI & Data as
  participating organizations; the foreword is by a Red Hat author. In the PDF (p. 36)
  the logos of Red Hat, Futurewei, OpenSSF and LF AI & Data stand under "organizations
  who sponsored this study", and one of the two authors "leads the Open Source
  Operations at Futurewei". The report has no separate conflict-of-interest statement
  (read on 2026-12-31). Red Hat sells a generative-AI coding assistant, included in its
  Ansible Automation Platform subscription (Red Hat product page "Automation coding
  assistant", formerly Red Hat Ansible Lightspeed,
  [D-2026-10](../documentary/2026-red-hat-automation-coding-assistant-page.md),
  https://www.redhat.com/en/technologies/management/ansible/automation-coding-assistant,
  opened on 2026-12-17: "The coding assistant service is included with your Ansible
  Automation Platform subscription"), which is a tool of the kind the survey asks about,
  so the link counts under the decided reading (maintainer decision card of 2026-12-17).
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

Convenience distribution, no stated screening or weighting, varying item denominators,
retrospective self-estimates. Sponsorship: the report page credits Red Hat as sponsor
and lists LF Research, Futurewei, OpenSSF and LF AI & Data as participating
organizations; the PDF shows the sponsors as logos (p. 36: Red Hat, Futurewei, OpenSSF,
LF AI & Data), with Red Hat described in text (p. 37). AI-assisted drafting and
synthesis disclosed. The underlying dataset is pointed to a Zenodo community (not
opened). Minor source-internal differences: attribution of AI assistance is 52% in text
and 51% in Figure 17 (as extracted).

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
