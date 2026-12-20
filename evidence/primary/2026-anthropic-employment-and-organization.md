+++
source_ids = ["P-2026-06"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-24"
independent_review = "Confirmed"
current_use = ["report/01_the_illusion.md", "report/appendices/mechanism-hypotheses.md", "REFERENCES.md"]
+++

# Anthropic: hiring and work during rapid growth

**P-2026-06** — Nathan Wilmers, Regina Catipon, Maxim Massenkoff and Peter McCrory / Anthropic, How employment is changing at Anthropic. [Original](https://www.anthropic.com/research/employment-at-anthropic). Discovery candidate M11 in issue #100.

## Identity and access

Original institutional article dated 16 October 2026; HTML, methods and limitations inspected 24 October 2026. Linked PDF and raw data were not separately inspected or replicated. No peer-review claim.

Reading locations: Hiring/movement sections; developer-adoption methods; coordination/reading discussion; limitations and acknowledgements. The coordinating source reviewer read the accessible original HTML, not a search snippet. No immutable source-byte fingerprint, unseen image or PDF reading is claimed.

## Method and reported observations

Internal hiring/employment records, usage and production data, interviews and communication measures. Adoption is observational; earlier adopter trajectories and rapid company growth complicate attribution.

Hiring priorities and work organization change while absolute technical hiring continues growing and employees are redeployed. Favorable and mixed observations stay together; human coordination and supervisory work are not simply eliminated.

## Source strength

- Source kind: study (institutional article; no peer-review claim; Identity
  and access). Named results: (a) the hiring, employment-share, redeployment
  and work-organization observations that the brief uses; (b) the output
  estimates for engineers who adopt coding agents (Figure 4); (c) the
  code-quality comparison of agent-written and person-written code (Figure 4,
  quality panel).
- Design (studies): (a) descriptive, survey or case study. Internal
  hiring/employment records, usage and production data, interviews and
  communication measures; adoption is observational (Method and reported
  observations). (b) quasi-experimental. Staggered adoption: "We follow 192
  engineers over time as they adopt coding agents, compared to 74 engineers
  who do not adopt agents during the period studied", with "person and
  calendar-month two-way fixed effects" and treatment timing "based on the
  person’s first month with at least five agentic sessions" (read in the
  original on 2026-12-20, section "Is AI driving productivity increases at
  Anthropic?" and Figure 4 note; not recorded elsewhere in this brief).
  (c) observational with controls. Code "committed by the same employee, in
  the same month, in the same coding directory, but written by coding agents
  rather than written directly by the human employee" (read in the original
  on 2026-12-20, same section; not recorded elsewhere in this brief).
- Selection: Major concern. One company; adoption is observational (Method
  and reported observations), and the source states that "tool adoption is
  not random" (read in the original on 2026-12-20, section "Is AI driving
  productivity increases at Anthropic?"; not recorded elsewhere in this
  brief). The report draws on "comprehensive internal Anthropic data" and
  "17 employee interviews" (read in the original on 2026-12-20, section
  "Introduction"; not recorded elsewhere in this brief); how the interviewees
  and the internal-survey respondents were chosen, and the survey response,
  are not stated.
- Confounding: (a) Major concern. Earlier adopter trajectories and rapid
  company growth complicate attribution (Method and reported observations);
  the hiring and employment-share series are reported descriptively, and the
  source names "the natural expansion of business functions as the company
  scales" as part of the shift (read in the original on 2026-12-20, section
  "Labor demand at the frontier"; not recorded elsewhere in this brief); how
  growth and other changes were handled for these series is not stated.
  (b) Minor concern. Person and calendar-month fixed effects compare
  employees "working in the same month at the company"; the source warns
  that non-random adoption "would bias our estimates" and that engineers who
  adopt fully autonomous agents "were already on a steeply upward trajectory
  compared to non-adopters" (read in the original on 2026-12-20, section "Is
  AI driving productivity increases at Anthropic?"; not recorded elsewhere in
  this brief). Whether coding-agent adopters' trend before adoption differs
  is not stated in the text read; the Figure 4 image was not inspected.
  (c) Minor concern. Person, month and directory are held fixed; how the
  choice of which code is given to agents was handled is not stated (read in
  the original on 2026-12-20, same section; not recorded elsewhere in this
  brief).
- Measurement validity: Minor concern. Hiring and employment records measure
  hiring composition directly; reading demand is modeled, not observed review
  labor, and code-quality proxies do not establish comprehensive equivalence
  (Limits, interests and dependence). In (b) the outcome is the amount of code
  engineers add, and the source states that "More code does not necessarily
  mean better code or business impact"; the quality proxies in (c) are lines
  deleted within 90 days, deletions by a bug-fix, explicit reverts,
  lint-suppression comments, fix notes and skipped or retried tests (read in
  the original on 2026-12-20, section "Is AI driving productivity increases at
  Anthropic?" and Figure 4 note; not recorded elsewhere in this brief).
- Precision and reported uncertainty: (a) Major concern. The employment and
  hiring shares, for example the junior share of technical departments "from
  21% to 14%" and junior technical hires "from 27% to 9%", carry no interval
  or standard error in the text (read in the original on 2026-12-20, section
  "Labor demand at the frontier"; not recorded elsewhere in this brief); the
  Figure 1 image was not inspected. (b) and (c)
  Minor concern. "Bars are 95% confidence intervals from standard errors
  clustered on person" (read in the original on 2026-12-20, Figure 4 note;
  not recorded elsewhere in this brief); the intervals are in a figure that
  was not inspected, so their width is not recorded; the linked PDF was not
  opened (its host was refused by the proxy on 2026-12-20).
- Conflict of interest: Major concern. Anthropic controls the internal data
  and supplies the technology (Limits, interests and dependence); the
  suggested citation names the institution as "The Anthropic Institute"
  (read in the original on 2026-12-20, section "Suggested citation"; not
  recorded elsewhere in this brief). Product and judgment: the report studies
  Anthropic employees' use of Anthropic's own Claude agents and coding agents,
  and says of the company "It is easier to close deals when you sell a strong
  model" (read in the original on 2026-12-20, section "Is AI driving
  productivity increases at Anthropic?"; not recorded elsewhere in this
  brief). The producer sells the models behind the tools it evaluates, so the
  author judges this a major concern whatever the direction of the results.
  Funding and conflict of interest are not stated: the acknowledgments in the
  HTML read thank employees and commenters only and contain no funding or
  conflict-of-interest statement (read in the original on 2026-12-20, section
  "Acknowledgments"; not recorded elsewhere in this brief). Facts relevant to
  an E3 cap: the producer sells the models used; the data are its internal
  records of its own employees' use of its own tools.
- Transparency of data, method or code: Major concern. The data are internal
  to Anthropic (Limits, interests and dependence). Whether data or code can
  be inspected is not stated: no data or code availability statement and no
  data link were found in the HTML read, which links only a PDF version
  (read in the original on 2026-12-20, whole HTML; not recorded elsewhere in
  this brief); the PDF was not opened.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): (a) descriptive; five major
  concerns (selection, confounding, precision, conflict of interest,
  transparency). (b) quasi-experimental; three major concerns (selection,
  conflict of interest, transparency). (c) observational with controls; three
  major concerns (selection, conflict of interest, transparency).

## Limits, interests and dependence

Anthropic controls internal data and supplies the technology. Related publications are not independent corroboration. Reading demand is modeled, not observed review labor; code-quality proxies do not establish comprehensive equivalence. Initial report use is qualitative; numerical reuse needs its own methods and denominator review.

## Repository interpretation

This record informs H0-C/MKT-1 at the bounded link described above. It does not follow a named supplier claim through buyer extrapolation, inadequate complementary capacity and adverse delivery outcomes. Genuine gains, adequate capability, adaptation, different work mix, other business causes and positive net value (ALT-1/2/3/5/6a) remain possible, not empirically adjudicated by this record. No specified remedy comparison tests ALT-6b. Missing review-quality, shared-understanding, operating, user-value and lifecycle-cost endpoints are neither preserved nor harmed by default. Later decision-linked demand/capacity and outcome data are needed; existing source/node owners retain that work.

## Integration and review

The [all-use trace](../../governance/reviews/issue-100-2026-10-24-integration.md) covers Chapter 3, H0-C/MKT-1, bibliography and navigation/metadata. No new derived calculation or protocol claim is adopted. Primary evidence review is complete for the stated use. Integration is **Verified**, **Last verified = 2026-10-24** for the unchanged uses on accepted main `7e40c0b7930d4a014483b51eda68dbed802c73e7`. [Independent actual-main acceptance](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/119#issuecomment-6382855174) confirmed preservation and the applicable checks after the source/implementation review. The [final-verification record](../../governance/reviews/issue-120-2026-10-24-final-verification.md) records the eligibility and status synchronization. This verifies repository use within the stated scope, not the full causal hypothesis or a new reading of the original.
