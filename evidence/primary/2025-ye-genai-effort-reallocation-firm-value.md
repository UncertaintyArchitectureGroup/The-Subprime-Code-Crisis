+++
source_ids = ["P-2025-21"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-12-16"
verification_id = "issue-147-2026-12-16-c2-final-verification-review"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Ye: coding activity, new firm-owned projects and their market value for developers at US public firms around the general release of GitHub Copilot (2021 to 2023)

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: the file at the author's address has the same SHA-256 prefix `bf8b55b422181867` as the copy read; the later version the page links to was not opened, as the registry row says.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 13

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K61, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-13-review-2.md),
which followed the corrections from review 1.
See the
[batch 13 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-13-implementation.md).

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).

## Citation, version and access

Shiwei Ye (Rotterdam School of Management, Erasmus University). *Task
Efficiency and Signaling in the Age of GenAI: Effort Reallocation and Firm
Value Effects*. Working paper, "This Version: September 3, 2025", from the
author's site,
[shiwei-ye.github.io/files/aivalue.pdf](https://shiwei-ye.github.io/files/aivalue.pdf).
No journal, working-paper series or peer review is stated.

Version note. The file was downloaded on 2026-12-15 (78 pages, sha256 prefix
`bf8b55b422181867`); the server reported it as last modified on 13 December
2026, and its title page carries the September 2025 date. The title page carries a link labelled "Link to the Latest Version", which
was not opened. An address on a personal
site can change without notice; the hash identifies the reviewed object.

Dependence note. The paper shares no data with a registered source. It uses
the same kind of exposure as P-2025-03 (Xu et al.) and P-2024-05
(Yeverechyahu et al.), both registered here: how well GitHub Copilot serves
a programming language, with a before-and-after comparison around a Copilot
release. This paper dates the event to general availability in June 2022,
those two to 2021; it cites the second and not the first. A change specific
to Python-like languages in the same years would bias all three alike. The
value measure comes from another paper by the same author (Emery, Lim and
Ye, 2024), which is not registered and was not read.

**P-2025-21; primary empirical research; difference-in-differences between
developers with high and lower language-based exposure to generative AI.**
Read on 2026-12-15: the PDF, converted with `pdftotext` in both modes. Read
in full: sections 1 and 3 to 6, Tables 1 to 9, Internet Appendix Tables IA1
to IA7 and the prompt in Internet Appendix A.3. Section 2 and Appendix A
(the model) were read for their statements only, not checked. Figures 4 and IA1 were rendered and read (Figure IA1 after independent
review 1); the other figures were read for captions only. Internet
Appendix B (a second model) was not read.

## Research question, design and population

The paper asks how generative AI changes developers' effort between coding
and starting new projects, and what follows for firm value (§1).

- **Sample (§4.1.1, §4.1.2).** Quote: "I match 1,281 firms with 3,314
  organization accounts and 168,085 public repositories up to the year
  2023." Developers are accounts that push commits to those firm-owned
  public repositories: 26,026 accounts after removing bots, of which 12,858
  are matched to LinkedIn profiles. Period: January 2021 to December 2023.
- **Exposure (§4.2, Internet Appendix A.3).** Quote: "For each language, I
  assign an exposure score (0-1) to Generative AI coding tools based on
  ChatGPT’s suggestions." A developer's score is the average over the
  languages of the firm repositories they pushed to between June 2019 and
  June 2021, weighted by bytes. The treated group is the top quartile; the
  other three quartiles are the control. The mean score is 0.81 with a
  standard deviation of 0.13 (Table 2); Python scores 1.0 and the lowest
  listed languages 0.4 (Table 1).
- **Event (§4.3).** General availability of GitHub Copilot on 21 June 2022;
  "Post" starts in July 2022 or the third quarter. ChatGPT was released five
  months later, inside the post period.
- **Outcomes.** Whether and how much a developer pushes code to firm-owned
  repositories; whether and how many new firm-owned repositories a
  developer starts in a quarter (the paper's "innovation": contributing
  code to a repository within two weeks of its creation); for new
  repositories, GitHub stars as of February 2024 and a value estimated from
  the firm's stock return; exits, job changes and promotions.
- **Models (§4.3).** Developer and time fixed effects with standard errors
  clustered by developer; a triple difference by seniority (account age
  above the median); for repositories, repeated cross-sections with firm
  and month fixed effects and firm controls, clustered by firm.
- **Not measured.** Use of Copilot or any AI tool by any developer; work in
  private repositories; why a project was started, what it cost or whether
  it was used; the content or quality of code beyond stars and issues.

## Directly observed findings

- **No significant change in starting new firm-owned projects (not
  significant; point estimates below zero).** Locator: §5.3 and Table 6, columns 1 and 3.
  Quote: "Overall, the introduction of GenAI does not affect either the
  probability of innovation or the number of new projects." The coefficients
  are −0.0021 (t = −1.42) for starting any project in a quarter and −0.0012
  (t = −0.39) for the number started; 194,973 developer-quarters.
- **Junior developers with high exposure start fewer projects
  (significant); for senior ones the total is not significant.** Locator: §5.3 and Table 6,
  column 2. Quote: "If anything, junior developers at firms with high AI
  exposure appear to be 0.6 percentage points less likely to create
  firm-owned new projects post-treatment." The coefficient is −0.0065
  (t = −2.66); the total for senior developers is 0.0006 (t = 0.32). For
  the number of projects neither group's coefficient is significant
  (0.0002 and −0.0019). The author's summary: "I find no evidence that GenAI
  encourages developers to become innovators."
- **More developers with high exposure leave the sample afterwards
  (limits the comparisons above and below).** Locator: §5.3 and Internet
  Appendix Table IA3. Exit, meaning no further activity in any firm-owned
  repository, rises by 0.0167 (t = 4.60) for high-exposure developers and by
  0.0263 (t = 3.03) among those who had started projects.
- **New projects started by high-exposure developers receive more stars
  (favourable; 5% level).** Locator: §5.3 and Table 7, panel (a). The
  coefficient on the log of one plus stars is 0.4382 (t = 2.21), and 0.5481
  (t = 2.18) with repository exposure added; 1,995 repositories. Before the event, projects by high-exposure innovators do not
  differ significantly in stars (0.0636, t = 0.24). The repository's own
  language exposure has no significant coefficient (0.0357 and −0.0028). In
  the seniority column the coefficient for a team with no senior members is
  0.7181 (t = 1.09), not significant. The interaction with team seniority is −0.3603 (t = −0.39);
  the paper says the effect is driven by junior teams, "though the
  difference is not statistically significant."
- **Those projects have a higher market-based value (favourable; 10% level
  in one of two specifications).** Locator: §5.3 and Table 7, panel (b).
  Quote: "those contributed by innovators with high AI exposure are valued
  8% higher." The coefficient on log value is 0.0796 (t = 1.68); with
  repository exposure added it is 0.0747 (t = 1.64), which carries no
  significance mark. Before the event, projects by high-exposure innovators
  already have a higher value (0.0523, t = 2.06); with repository exposure
  added the pre-event difference is 0.0557 (t = 1.40), not significant.
- **The value result differs by team seniority (significant).** Locator:
  Table 7, panel (b), column 4. For a team with no senior members the
  coefficient is 0.3012 (t = 2.30); the interaction with the share of
  senior members is −0.4256 (t = −2.27); 1,666 repositories.
- **More coding activity in firm-owned repositories for high-exposure
  developers (favourable for activity; significant; prior trend in
  doubt).** Locator: §5.2, Table 3 and Figure 4. The probability of any
  coding event in a month rises by 0.0116 (t = 2.39) and the log of one plus
  quarterly coding events by 0.0574 (t = 2.63). By seniority, junior
  developers show 0.0028 (t = 0.35) and −0.0018 (t = −0.05); the totals for
  senior developers are 0.0167 (t = 2.71) and 0.0924 (t = 3.35). The
  difference between senior and junior developers is significant for
  quantity (0.0942, t = 2.09) but not for the probability of coding (0.0139,
  t = 1.39). The paper
  states: "The pre-launch coefficients confirm that the parallel trend
  assumption is not violated." In the rendered Figure 4, three of five pre-launch
  estimates in the quarterly panel (quarters −5, −3 and −2) are about 0.05
  to 0.07 with 95% intervals above zero, against about 0.06 to 0.10 for
  quarters 0 to 4 after the launch (the interval for quarter 4 includes
  zero) and about 0.19 for the binned quarter 5 and later. In the monthly
  panel the binned earliest estimate (month −7 and before) is about 0.03
  with an interval above zero and month −6 about 0.02 with an interval
  touching zero; months −5 to −2 lie between about −0.01 and +0.01 with
  intervals including zero, against about 0.01 to 0.05 after the launch.
  These values are read off the figure and are approximate.
- **Quality proxies per unit of activity: no significant change in stars
  per push; fewer issues opened per star, with a decline that begins before
  the launch.** Locator: §5.2, Table 4, panel (b), and Figure IA1. Stars per
  push: 0.0141 (t = 1.46). Issues opened per star: −0.0287 (t = −2.81).
  Counts of both stars and issues rise (0.0473 and 0.0211; Table 4, panel
  (a)), and in Figure IA1 their pre-launch estimates are close to zero. For
  issues opened per star, Figure IA1 shows pre-launch estimates of about
  +0.01 to +0.02, several with intervals above zero, falling to zero at the
  reference month, slightly positive in months 0 and 1, and below zero and
  falling from month 2; for stars per push,
  pre-launch estimates of about −0.01 rise to zero before the launch. These
  values are read off the figure and are approximate. By seniority (Table
  4, columns 2 and 4): for junior developers the counts and issues per star
  are not significant (0.0164, t = 1.14; −0.0080, t = −0.70; −0.0112,
  t = −0.65); the totals for senior developers are 0.0652 (t = 5.08), 0.0381
  (t = 4.02) and −0.0381 (t = −2.98).
- **No significant change in the share of work outside usual hours or at
  weekends; more events per hour.** Locator: §5.2 and Table 5. 0.0041 (t = 1.58), 0.0012 (t = 1.06) and 0.0109 (t = 2.02). For events per
  hour the junior coefficient is −0.0015 (t = −0.17) and the senior total
  0.0176 (t = 2.55).
- **More moves to other employers, mainly by junior developers.** Locator:
  §5.4 and Table 8, panel (a). Job changes of any kind, within or across
  firms, show no significant change (0.0025, t = 0.74). Across-firm job
  changes rise by 0.0064 (t = 2.45) per quarter; for junior developers
  0.0122 (t = 2.79). In panel
  (b) the promotion results are at the 10% level or not significant, apart
  from a lower promotion probability for senior project initiators
  (−0.0090, t = −2.04).
- **Over 10 to 30 days after the Copilot launch, abnormal returns are lower
  for exposed firms without the paper's "alignment", and the interaction of
  exposure and alignment is positive (5% or 1% level at 20 days; 10% level
  for exposure at 10 and 30 days).** Locator: §5.4 and Table 9, panel (a);
  191 information-technology firms. The 20-day cumulative abnormal return
  is −8.9922 (t = −2.98) for exposed firms, −9.0036 (t = −2.28) for aligned
  firms and +16.3546 (t = 2.50) for their interaction; the implied 20-day sum
  for exposed, aligned firms relative to firms with neither is −1.64, which
  the paper does not test; for exposure the 10-day
  and 30-day figures are −4.9531 (t = −1.94) and −8.5442 (t = −1.94), and
  the day-0 interaction is −2.6533 (t = −1.67). In panel (b) the 20-day
  interaction is 21.9545 (t = 2.17) among non-innovative firms (N = 96) and
  7.8709 (t = 0.94), not significant, among innovative firms (N = 95). Quote: "On the day of
  Copilot’s launch, there is little market reaction".

## Derived calculations

Recomputed by script. exp(0.0796) − 1 = 8.3% and exp(0.0747) − 1 = 7.8%;
exp(0.4382) − 1 = 55.0%; exp(0.3012) − 1 = 35.1%. For a team made up only
of senior members the point estimate in Table 7, panel (b), column 4 is
0.3012 − 0.4256 = −0.1244; the paper reports no test of that sum. 0.4256 /
5 = 0.085, the paper's "8.5 percentage points" for replacing one of five
senior members. 12,858 / 26,026 = 49.4% of developers matched to LinkedIn.

Standard errors implied by the printed t-statistics: for starting any
project, 0.0021 / 1.42 = 0.0015, so an approximate 95% interval of −0.0050
to +0.0008; for the number of projects, 0.0012 / 0.39 = 0.0031, an interval
of −0.0072 to +0.0048. The paper does not give the average rate at which
developers start projects, so these intervals cannot be expressed as a
share of the baseline here.

## Source-author interpretation

Abstract (verbatim): "junior developers, whose contributions are less
visible in an AI-assisted environment, create more-valuable projects as a
more effective signal of ability."

The author reads the pattern as two channels (§2, §5.4). Generative AI makes
coding cheaper, which senior developers use to code more. It also makes
code a weaker signal of ability for developers without a track record, who
therefore turn to starting projects, a signal AI affects less. The paper
presents developers' choice of team and popular projects, of new languages,
and their later job moves as support for the signalling reading.

The author uses causal language ("GenAI increases productivity") for
estimates from a comparison of developers by the languages they used
before.

## Repository interpretation

For the question this cluster asks of it, the paper's first relevant
result is not significant: developers more exposed to AI coding tools did
not start significantly more firm-owned public projects after Copilot
became generally available.
The point estimates are below zero, the interval for the probability runs
from about half a percentage point lower to about a tenth higher, and the
baseline rate is not reported. Among junior developers the probability
falls significantly. This is not evidence that starts were unchanged; it is
evidence against a large rise in this population on this measure.

Two things qualify this result. First, more high-exposure developers left the
sample after the launch, and more still among those who had started
projects, so the developers observed afterwards are a selected group; the
author offers this as a possible reason for the junior result. Second, a
start is counted only when a developer pushes code to a public repository
within two weeks of its creation. Quote: "This definition is conservative
as some projects are made public several months after creation". Projects
kept private, or published later, are not counted.

The second relevant result is on value. Projects started by high-exposure
developers after the launch received more stars and, at the 10% level in
one specification, a higher value. The value is not revenue or use. Quote:
"the value is calculated based on the stock market reaction within three
days after a project is made public." The method is in another paper by the
author, not read here. The abstract's statement that junior developers
create more valuable projects rests on the seniority interaction in one
column; the same column implies a negative point estimate for all-senior
teams, which the paper does not test or discuss.

The coding-activity result concerns the coding node (cluster C1). The
paper's claim of no prior trend does not match its own Figure 4 as
rendered, where pre-launch estimates for the quantity of coding in three of the
four quarters from −5 to −2 are of similar size to those in the first five
quarters after the launch; the monthly panel is flat in the four months
before the launch but not earlier. Routing to C1 is left to the final
verification of this intake; C1 matrices are not changed in this PR.

Exposure is a score that a language model gave to each programming language
in answer to one prompt, averaged over a developer's earlier repositories.
It ranks languages; it does not show that anyone used a tool. The treated
developers are those who worked mostly in the highest-scored languages,
such as Python, during years in which work in those languages changed for
other reasons too; the author notes a possible "increase in AI-related,
Python-based projects" and adds a repository-level control for it in the
project models only.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Cannot distinguish (indirect; weak) | The card concerns admission of weakly justified initiatives where selection rewards activity, and predicts lower realised value per invested effort. The source's nearest observations are starts of firm-owned public projects by developers, which do not rise significantly (point estimates below zero; significantly lower for junior developers), and stars and a market-based value of new projects, which are higher for projects started by high-exposure developers (value at the 10% level in one of two specifications). On these proxies the direction is against the card's prediction. Justification, the selection practice, effort and realised value are not measured; the sample is public repositories only; exits differ by exposure; and use of AI is not observed. |
| ALT-3 | Cannot distinguish (indirect; weak) | The card says changed work scope, useful experiments or counting differences explain a gap between activity and output. The source finds more coding activity without more project starts, and a shift in which developers start projects. It does not measure output or what any project was for. |
| ALT-1 | Context | The stars and value results are compatible with successful use of the tools by the developers who start projects. Use is not observed, and value is a short-window stock reaction. |
| ALT-5 | Context | Effects differ by seniority; high-exposure developers and project initiators leave the sample at higher rates; exposure follows the languages developers already used. |
| HUM-1 | Context | The author's account is about what observers can infer about a developer's ability from AI-assisted code. Ability, understanding and learning are not measured. |

**Source hypothesis comparison.** INT-1 predicts that cheaper building
brings more starts of weakly justified work and less value per unit of
effort; ALT-3 predicts that the kind of work changes, so that counts
mislead; ALT-1 predicts that useful delivery improves while
quality, understanding and recovery capability stay adequate at acceptable
total cost. The source finds no
significant rise in starts of firm-owned public projects, an interval that excludes a
rise of more than about a tenth of a percentage point per quarter, and
higher stars and (weakly) higher market value for projects started by
high-exposure developers. On its proxies that runs against INT-1's
admission prediction; the stars and value results are compatible with ALT-1
but do not test it, since capacity, quality of delivered changes and cost
are not measured. It does not measure justification,
effort or realised value, the starts it counts are public ones by
developers who stayed in the sample, and exposure is not use, so it cannot
separate the accounts.

## Source strength

- Source kind: study (working paper on the author's site; no peer review
  stated).
- Design (studies): quasi-experimental. Difference-in-differences between
  developers in the top quartile of a language-based exposure score and the
  rest, before and after June 2022, with developer and time fixed effects;
  repeated cross-sections for repositories.
- Selection: Major concern. Developers are accounts that push to firm-owned
  public repositories. Exit from the sample rises with exposure after the
  event (Table IA3), which the author states. The project models use 1,995
  repositories (1,666 with team seniority) out of 168,085 matched
  repositories; how that set was reached is not stated beyond the
  definition of an initiator. Job outcomes cover the 49.4% of developers
  matched to LinkedIn.
- Confounding: Major concern. Exposure follows the languages a developer
  used, and the comparison is top quartile against the rest. ChatGPT's
  release falls inside the post period. For coding quantity, three of five
  pre-launch quarterly estimates in the rendered event study are of similar
  size to post-launch ones. Before the launch high-exposure developers coded
  less (Table 2, panel (b): a mean of 24.81 against 35.37 coding events per
  month), so a later catch-up is a rival reading. No event study or prior-trend check is shown for project starts or
  for the stars and value of new projects; Figure IA1, for stars and issues
  attributed to developers' work, shows flat pre-launch estimates for the
  counts and pre-launch movement in issues opened per star and stars per
  push; the repository models are repeated cross-sections in
  which high-exposure innovators' projects already have a higher value
  before the event in one specification (0.0523, t = 2.06; 0.0557, t = 1.40
  with repository exposure).
- Measurement validity: Major concern. The exposure score is a language
  model's answer to one prompt, obtained from GPT-4 in April 2024 (Internet
  Appendix A.3), after the sample period; no validation against tool
  performance or use is reported, and the support the author offers (§4.2, Table
  IA4) is that a higher share of exposed languages predicts greater coding
  activity, which is the study's own outcome. Value is a
  three-day stock reaction estimated by a method in another paper by the
  author. A project start requires a public push within two weeks of
  creation. Seniority is the age of the GitHub account, defined as above
  the median in the text and as the fourth quartile in Internet Appendix
  Table IA1.
- Precision and reported uncertainty: Minor concern. Table coefficients carry t-statistics and significance marks without
  intervals; the event-study figures (Figures 4 and IA1) show 95%
  intervals. The value result
  is at the 10% level in one specification and unmarked in the other.
- Conflict of interest: No concern. University author; the acknowledgement
  names a visit to another university and financial support from a
  university trust fund (title-page footnote; read in the original on
  2026-12-17, the PDF with sha256 prefix `bf8b55b422181867`; not recorded
  elsewhere in this brief). A conflict-of-interest statement is not stated:
  none was found in the title page or the text read. No vendor or sponsor
  link is visible, so a funding statement without a conflict statement is
  no concern.
- Transparency of data, method or code: Major concern. Data or code
  availability is not stated: no data or code availability statement was
  found. The value method is in an unregistered
  companion paper; one robustness analysis is described as unreported.
  Table IA1 defines a repository novelty score from GPT-4o that no reported
  table uses. The
  exposure prompt and the list of selected language scores are printed.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): quasi-experimental; four
  major concerns (selection, confounding, measurement, transparency).

## What the source does not establish

That any developer used Copilot or another AI tool; that project starts
inside firms were unchanged, as opposed to not rising much in public
repositories among developers who stayed; that the projects started were
well or poorly justified; revenue, use or cost of any project; that the
higher stars or market value were caused by AI tools, as opposed to which
developers and languages were involved; that junior developers' projects
are more valuable in general; anything about coding agents, which postdate
the sample.

## Limitations, conflicts and external validity

The paper has no limitations section. Limits the author states in passing:
junior project initiators may leave the sample (§5.3); the definition of an
initiator misses projects published later (footnote 22); the promotion
result for junior innovators at less innovative firms "lacks statistical
significance due to a smaller sample size" (§5.4).

Internal inconsistencies: seniority is "above median" in the text and
tables and "in the fourth quartile" in Table IA1; the exposure scores come
from "ChatGPT’s suggestions" in §4.2 and from GPT-4 in Table IA1 and the
appendix heading; the text sometimes describes exposure as a property of
firms ("developers at firms with high AI exposure") where the models use a
developer-level score; footnote 26 infers, from contributions excluded
from its measures, that junior developers "reallocate effort toward new
projects launched after GenAI’s introduction, consistent with their
increased investment in innovative activities", while Table 6,
column 2 shows junior high-exposure developers less likely to start
firm-owned projects (−0.0065, t = −2.66).

The population is developers at US public firms who work in public
repositories. Funding: the author thanks the London
School of Economics for a visit and acknowledges "the financial support
from the Erasmus Trustfonds". No conflict statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 13. No report,
  README, map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.

## Repository integration audit

- Source ID and exact version: P-2025-21, working paper dated 3 September
  2025, file sha256 prefix `bf8b55b422181867`, read 2026-12-15.
- Search on 2026-12-15: "aivalue", "Shiwei", "Effort Reallocation", "Task
  Efficiency and Signaling" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
  `GLOSSARY.md` and `DOCTRINE.md` at the base `b25cb86`: no hit. The #147
  discovery records mention the candidate.
- Trace and script: [batch 13 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-13-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 13 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `52b2079`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-13-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `7052242`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-13-review-2.md).
  Its non-material observations O1 to O6 were applied afterwards without a
  further review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
