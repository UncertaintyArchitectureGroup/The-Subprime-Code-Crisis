+++
source_ids = ["P-2025-17"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Ulloa et al.: how product managers at Microsoft decide what to delegate to generative AI

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 3 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-16, #147 (C2)

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-16 in
the final verification PR of the C2 intake
([implementation record](../../governance/reviews/issue-147-2026-12-16-c2-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-16: arXiv 2510.02504 lists v1 (2 October 2025) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 5

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K25, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-2.md),
which followed the corrections from review 1. See the
[batch 5 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Mara Ulloa (Northwestern University and Microsoft), Jenna L. Butler, Sankeerti
Haniyur, Barrett Amos and Advait Sarkar (Microsoft), Courtney Miller (Carnegie
Mellon University and Microsoft) and Margaret-Anne Storey (University of
Victoria and Microsoft). *Product Manager Practices for Delegating Work to
Generative AI: "Accountability must not be delegated to non-human actors"*.
[arXiv:2510.02504v1](https://arxiv.org/abs/2510.02504v1), 2 October 2025, the
only version listed on 2026-12-15. The PDF carries a placeholder conference
header ("Conference'17, July 2017, Washington, DC, USA"), so no venue is
established. A published version was not searched for.

Independence note: Courtney Miller is also a co-author of P-2025-12 (a
different question, with different data). A surname search of the registry on
2026-12-15 found no other author of this paper.

**P-2025-17; primary empirical research; survey, telemetry and interviews in one
company.** Reviewed object: arXiv **v1**. Read on 2026-12-15: the abstract page and the
v1 PDF (12 pages), downloaded with `curl` and converted with `pdftotext` in both modes;
the whole text up to the reference list was read. Figures 2 to 4 were read as images on
2026-12-31; Figure 1 was read through its caption and the text that cites it. The
document linked from footnote 1 (survey, interview guide and a methods diagram) was not
opened.

## Research question, design and population

Research questions (§1): current adoption, use cases, benefits and barriers
(RQ1); "RQ2: What values shape which tasks PMs delegate to GenAI?"; and "RQ3: How
are PM delegation practices and the PM role itself evolving as GenAI becomes
integrated into their workflows?"

- **Setting (§3, §3.1).** Microsoft, April to June 2025. "Microsoft also
  designs GenAI tools, provides licenses for its employees and usage is
  encouraged company-wide."
- **Survey (§3.2.1).** "We emailed the survey to 5,111 PMs in one Microsoft
  division. Over a 21-day period, 885 PMs (17%) took an average of 13 minutes
  to complete it". It was piloted with 44 product managers in the authors'
  own division.
- **Telemetry (§3.2.1, §3.2.3).** 731 respondents consented to the use of
  their Microsoft 365 Copilot usage logs; Table 1 describes these 731 (604
  individual contributors and 127 people managers), not all 885.
- **Interviews (§3.2.2).** 15 semi-structured interviews "with early
  consenting survey respondents", sampled purposively.
- **Analysis (§3.3).** Descriptive percentages; §3.3.2 names "inferential
  tests (ANOVA, Mann–Whitney U)", and the results report one rank correlation
  and one analysis of variance for self-reported against logged use, with no
  Mann–Whitney result. Reflexive thematic analysis: the interviews were coded
  by the author who ran them, with the codebook refined in team meetings; for
  open survey answers, "Three questions were double-coded by two authors; the
  remaining questions were coded by one researcher" (§3.3.1). The authors
  state that
  this method makes "inter-rater reliability metrics incompatible with the
  method".
- **What is measured.** Reported use, beliefs and reasons. No task output,
  specification, decision or product outcome is measured, and no group that
  delegates is compared with one that does not.

## Directly observed findings

- **Use is frequent (self-report, partly checked).** Locator: §4.1.1. Quote:
  "A majority of ICs reported using GenAI daily or almost daily (62%), with
  16% indicating usage 1–3 times per week". Self-report against logged query
  counts: "a positive correlation coefficient of 0.37"; the analysis of
  variance across self-report groups gave "an F-value of 6.58 with a p-value <
  0.00001".
- **What it is used for.** Locator: §4.1.1. Quote: "73% of respondents
  reported using it for drafting or refining documents, 52% use it for
  summarizing documents and 33% use it for writing emails or external
  communications." Prototyping and writing code: 12%.
- **Perceived time saving and quality (favourable).** Locator: §4.1.2 and
  §4.1.4 (body text on page 6, below Figure 4). Quote: "81% of ICs selected
  'Strongly Agree' or 'Agree' in response to the statement Using GenAI often
  saves me time". §4.1.4: "the
  majority of IC PMs (72%) also believe that GenAI improves the quality of
  their work."
- **Effort (mixed for a net saving).** Locator: §4.1.4 (body text, page 6). Quote:
  "However, the effort required to do their work hasn't decreased for most PMs (56%)."
  Figure 4 prints the item, "Since I started using Generative AI, the effort it takes to
  do my work has decreased": 44% agree, 28% are neutral and 28% disagree, so the 56% are
  those who are neutral or disagree.
- **Barriers.** Locator: §4.1.3. Quote: "47% of IC PMs cited concerns about
  output quality or inaccuracies, and 37% reported insufficient time to
  experiment." One quarter selected "none". In the coded open answers, "22
  participants said quality isn't good enough", and the listed issues include
  "high overhead (e.g., validating output) making use impractical". For
  managers (multi-select) the text reads: "The most reported was difficulty
  integrating GenAI tools into existing workflows, cited by 77 managers (51%
  of 150). Next was not enough time to experiment / adopt new processes
  (55%), followed by concern about accuracy or bias (54%)." The paper calls
  51% the most reported although the two items it lists next are higher.
  Seven respondents wrote
  that they could give no example of time saved (§4.1.2).
- **Risk awareness against practice.** Locator: §4.1.4 (body text, page 6).
  Quote: "67% reported being aware of ethical considerations (such as bias,
  misinformation, etc) in these tools, but only 49% said they regularly take
  steps to mitigate these issues." The same paragraph: "almost a third of IC
  PMs (30%)" said they have ethical concerns about using GenAI.
- **Specifications are among the tasks delegated with hesitation (stated
  practice).** Locator: §4.2.1. Quote: "Participants more readily delegated
  low-accountability tasks to GenAI, but hesitated with high-accountability
  work such as writing specifications or journey maps." No count accompanies
  this statement. Specifications are also delegated: one respondent (P84,
  §4.1.2) said GenAI "has helped me [turn] brainstorming notes into product
  spec requirements", and the most common reported use is drafting or
  refining documents (73%). Two respondents refer to drafting specifications
  with GenAI as current practice while arguing against it: P440 (§4.2.1)
  speaks of "our current focus on using GenAI to replace PM thought work
  (using GenAI for specs, strategies)", and P236 (§4.3.4) advises "Stop using
  AI to draft specs or to create messages."
- **Accountability is described as staying with the person.** Locator: §4.2.1.
  Quote (P640): "accountability must not be delegated to non-human actors."
  Quote (P547): "it's posted under my name, any mistakes made by GenAI reflect
  poorly upon me." Quote (P805): "I can't trust the outputs unless I have a
  way to quickly validate that the work done by AI is correct."
- **Unrevised output moves work to colleagues (one respondent's report).**
  Locator: §4.2.2. Quote (P128): "I have worked with colleagues that have very
  clearly used GenAI without revising, and there is a lot of labor (on my
  part) involved in improving the quality of their contributions."
- **Worry about loss of judgment (respondents' concern, not a measured
  loss).** Locator: §4.2.2. Quote (P329): "I worry that we'll get to the point
  of AI talking to each other... and PMs no longer building the product
  judgment and core skills."
- **Organisational pressure.** Locator: §4.2.3. Quote: "ICs reported generally feeling
  supported, while 1 in 4 managers cited leadership pressure to drive adoption." Quote
  (P59): "we are getting more performative posturing than actual innovation." §4.1.1
  says that 47% of individual contributors reported being encouraged by their manager to
  use GenAI; by Figure 2 the 47% are those who strongly agree, and 78% agree or strongly
  agree.
- **Roles.** Locator: §4.3.4. Quote: "In the survey, 91 (12%) ICs reported
  using GenAI for prototyping and coding."

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-10.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Concern about losing expertise | Likert item "I am concerned about deprecation of my PM expertise and skillset" (ICs): agree 14% + strongly 5% = 19%; disagree 39% + 25% = 64%; neutral 18%. | p. 6, Figure 4 |
| Collaboration | "Generative AI has increased how much I collaborate with others": agree 21%, neutral 38%, disagree 42%. | p. 6, Figure 4 |
| Time saved and quality | "saves me time": 36% strongly agree, 45% agree, 12% neutral, about 7% disagree. "improves the quality of my deliverables": 28% + 44%, 19% neutral, about 9% disagree. | p. 6, Figure 4 |
| Barriers, counts | Figure 3 counts for coded barriers: low-quality output 22 (15.7%), overhead reduces efficiency 10 (7.1%), literacy needed 37 (26.4%) | p. 6, Figure 3 |
| Encouragement to use AI | Figure 2 is a five-point scale. ICs encouraged by their manager: 31% agree + 47% strongly agree = 78%. Managers who encouraged: 26% + 68% = 94%. The paper's 47% and 68% are the "strongly agree" segments alone. | p. 5, Figure 2; §4.1.1 |
| Wording of the item on effort | The item is printed: "Since I started using Generative AI, the effort it takes to do my work has decreased" | p. 6, Figure 4 |
| Answers to the item on effort | Same item: agree 33% + 11% = 44%; disagree 20% + 8% = 28%; neutral 28%. The paper's "hasn't decreased for most PMs (56%)" adds neutral to disagree. | p. 6, Figure 4 |

## Derived calculations

Recomputed by script. 885 / 5,111 = 17.3%; 731 / 885 = 82.6% consented to
telemetry. Table 1: role (604 + 127) and experience counts each sum to 731;
gender counts sum to 726 and country counts to 712, and the country
percentages as printed sum to 102%; education counts sum to 1,249 because
respondents could name more than one field. The use-frequency categories for
individual contributors in §4.1.1 (62%, 16%, 3% and two of "less than 1%") sum
to about 82%; the text does not say where the rest are. The paper states no
denominator for the percentages described as "of ICs". If 150, the base of the managers' multi-select item
in §4.1.3, is the number of manager respondents, 735 individual contributors
remain among the 885, and 91 / 735 = 12.4% agrees with the printed "91 (12%)"
(§4.3.4); the base per item is still not stated. Table 1 describes only the
731 who consented to telemetry and is not the base. These are the brief's
observations about the printed figures, not errors the authors acknowledge.

## Source-author interpretation

The authors present a "Selective Delegation Framework" in which identity,
accountability and personal and social dynamics, at individual, team and
organisational level, shape what is delegated (§4.2). §5.1: "This makes it
clear that GenAI is no panacea". §5.2: "in our investigation GenAI was
perceived as a threat to their professional identity". They recommend staged
adoption that starts from workers' values.

## Repository interpretation

A large survey in one division of a company that builds and promotes the tools, with a
17% response. It describes what the people who own intent and requirements say they do:
use GenAI often, mostly for documents, including specifications; report that it saves
time (81%), while 44% agree that the effort of their work has decreased, 28% are neutral
and 28% disagree; and say they keep accountability for the result and hesitate to hand
over specifications. All of this is stated belief and stated practice. The paper does
not show that accountable ownership was in fact kept, that withheld tasks were done
better, or that delegated drafts were worse. The two items ask about different things,
time saved and effort, and the paper does not say how the answers to one go with the
answers to the other, so the gap between them cannot be interpreted beyond noting it.
The statements about colleagues' unrevised output, pressure and skill loss are
individual quotations selected by the authors and carry no frequency.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-2 | Context | The card's remedy is explicit problem and value hypotheses, decision owners and stop criteria, compared with actual selection. The source reports that product managers say decision accountability stays with them; it compares no practice and measures no value or learning. The register's "may support the ownership condition in INT-2/REQ-2" is not adopted as a direction, because nothing is compared. |
| REQ-2 | Context | Some respondents say they validate output before relying on it and hesitate to delegate specifications; the cost of validating appears among the reported barriers ("high overhead (e.g., validating output) making use impractical"). No independent-check practice is defined or compared, and no propagation outcome is measured. |
| REQ-1 | Context | The exposure exists in this setting: drafting and refining documents is the most reported use (73%), one respondent describes turning notes into specification requirements, and two others refer to drafting specifications with GenAI as current practice. One respondent reports extra work from colleagues' unrevised output. Neither unresolved assumptions nor semantic rework is measured. |
| H0-B | Context | 81% agree GenAI often saves time; 44% agree that the effort of their work has decreased, 28% are neutral and 28% disagree. Both are perceptions; the joint distribution is not given. |
| HUM-1 | Context | Respondents voice concern about losing judgment and core skills. This is a stated worry, not an observed change in capability. |

**Source hypothesis comparison.** INT-2 and REQ-2 predict better outcomes
where ownership and independent checks are explicit; ALT-1 predicts that
delegation supplies the function adequately without them. The source observes
that owners in one AI-forward company report keeping accountability and
delegating selectively, which each account can accommodate: it is what a team
would report if ownership mattered, and also what it would report if
delegation were already adequate for the tasks it chose to hand over. The
source has no outcome on which the accounts differ.

## Source strength

- Source kind: study (preprint; no venue established).
- Design (studies): descriptive, survey or case study. Cross-sectional survey
  with usage telemetry and interviews; no comparison group.
- Selection: Major concern. One division of one company that encourages use;
  17% response; telemetry and interviews from those who consented, interviews
  from early consenters.
- Confounding: Major concern. No comparison is attempted; reported practices
  cannot be separated from company culture, role or enthusiasm for the tools.
- Measurement validity: Minor concern. The survey was piloted and self-reported
  frequency was checked against logs (correlation 0.37, a modest agreement);
  the constructs of interest are perceptions, which self-report measures
  directly; interviews were coded by one author and the open survey
  questions by one researcher each except three that were double-coded, with team
  consensus and no agreement statistic.
- Precision and reported uncertainty: Major concern. Percentages without
  intervals; denominators for the individual-contributor percentages are not
  stated per item.
- Conflict of interest: Major concern. Every author lists a Microsoft
  affiliation (three together with a university), the company makes the tools
  studied, and funding and conflicts of interest are not stated: no funding,
  acknowledgement or conflict statement was found in the v1 PDF up to the
  reference list. Product and judgment: the tool whose use is logged is
  "M365 Copilot" (§3.2.1), and the paper states that "Microsoft also
  designs GenAI tools" (§3.1) and reports participants describing their
  organisation as "customer zero" and as building tools "for customers"
  (§4.2.3; read in the
  original on 2026-12-17, v1 PDF; not recorded elsewhere in this brief). An
  employer that makes and offers to customers tools of the kind studied is a
  visible vendor link, which makes this a major concern whatever the
  direction of the results.
- Transparency of data, method or code: Major concern. Footnote 1 (§3.2.1)
  reads "This is a link to the survey, interview guide, and a methods
  diagram"; the link goes to an online document that was not opened (its
  host is not reachable from this environment). No data or codebook is
  offered in the text read, and the instruments are not archived.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; five major
  concerns.

## What the source does not establish

That delegating or withholding specification work changes specification
quality, product outcomes or rework; that accountability is retained in
practice; that time is saved, or how much; that skills are being lost; how
product managers outside this division or company behave; how the picture has
changed since mid-2025.

## Limitations, conflicts and external validity

Authors (§6): "we conducted our investigation in a single company, which may
limit generalizability"; "the culture at the company we recruited from
strongly encourages GenAI usage"; question design, researcher inexperience and
"the possibility of self-reporting bias during interviews". Not discussed by
the authors: the 17% response and who chose to answer; the authors' employer
as maker of the tools. Approved by Microsoft's review board (§3). No funding
statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 5. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-2, REQ-1 and REQ-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-measure`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2025-17, arXiv v1 (2025-10-02), read
  2026-12-15.
- Search on 2026-12-15: "2510.02504", "Ulloa", "Delegating Work to
  Generative", "Selective Delegation" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the base
  `14b889e`. No use before this PR; the #147 discovery records mention the
  candidate.
- Trace and script: [batch 5 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 5 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `1684379`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `db23523`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-5-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
