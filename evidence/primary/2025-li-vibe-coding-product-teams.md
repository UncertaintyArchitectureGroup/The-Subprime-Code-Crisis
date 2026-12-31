+++
source_ids = ["P-2025-18"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Li et al.: interviews with 22 product team members about vibe coding

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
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

- Version check on 2026-12-16: arXiv 2509.10652 lists v3 (1 May 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-15, #147 C2 intake batch 6

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K24, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Confirmed"` records the outcome of
[independent review 2](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-2.md),
which followed the corrections from review 1. See the
[batch 6 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Jie Li (Cake Researcher, Netherlands, and MIT Media Lab), Youyang Hou (Notion
Labs), Laura Lin (Collov AI), Ruihao Zhu (Cornell University), Hancheng Cao
(Goizueta Business School, Emory University) and Abdallah El Ali (Centrum
Wiskunde & Informatica and Utrecht University). *Vibe Coding in Product Teams:
Reconfiguring AI-Assisted Workflows, Prototyping, and Collaboration*.
[arXiv:2509.10652v3](https://arxiv.org/abs/2509.10652v3), 1 May 2026 (v1: 12
September 2025; v2: 6 February 2026). The PDF header names CHIWORK '26 (22 to
25 June 2026, Linz) with the line "Manuscript submitted to ACM" and a
placeholder DOI, so publication there is not confirmed. A published version
was not searched for.

**P-2025-18; primary empirical research; interview study.** Reviewed object: arXiv
**v3**, the latest version on 2026-12-15; the C2 Candidate Register screened v2, and the
two were not compared. Read on 2026-12-15: the abstract page and the v3 PDF (25 pages),
downloaded with `curl` and converted with `pdftotext` in both modes. Read in full: the
abstract, sections 1 and 3 to 6 and the positionality and AI-usage statement. Section 2
(background and related work) and the reference list were read on 2026-12-31. Not read:
Supplementary Materials A and B (interview guide and code manual), which are not in the
arXiv PDF. Figure 1 and Tables 1 to 5 were read from the text layer.

## Research question, design and population

Research questions (§1): how product team members integrate vibe and
AI-assisted coding into design workflows (RQ1), and "RQ2: What opportunities
and risks do product teams envision for human–human and human–AI collaboration
in the age of vibe coding?"

- **Recruitment (§3.1).** A screening questionnaire distributed "across
  online communities and networks frequented by these professionals,
  including LinkedIn, Twitter/X, Discord servers for AI-assisted development,
  and mailing lists for AI design tool communities." "Eligibility required hands-on experience
  with at least one such tool for professional work or substantial side
  projects." Quote: "We received 50 responses and selected 22 participants to
  ensure diversity across roles, organizational sizes, regions, and use
  cases."
- **Participants (§3.1, Tables 1 and 2).** Nine UX/UI designers, four software
  engineers, two product managers, three UX researchers and four founders or
  hybrid designer-developers; 12 from North America, 8 from Europe, 2 from
  Asia; nine at enterprises of more than 10,000 employees, four at small
  startups, three at universities.
- **Interviews.** 60 minutes each, online, May to June 2025.
- **Analysis (§3.2).** Hybrid deductive and inductive thematic analysis by
  five researchers; coded data became "617 digital statement cards"; quote:
  "Instead of calculating inter-rater reliability, we reached consensus
  through daily meetings and workshops". Five themes.
- **Scope the authors state (§1).** They define vibe coding broadly, to
  include human debugging and review, "even though many participants currently
  use it mainly for personal projects or early-stage prototyping rather than
  production."
- **What is measured.** What participants say. No artifact, decision,
  product outcome or time is measured, and no team without these tools is
  compared.

## Directly observed findings

All findings are participants' reports as summarised by the authors. Where
the paper gives participant identifiers, they are counted; otherwise the
paper gives no frequency.

- **Intent made explicit before generation (favourable).** Locator: §4.1.1,
  Stage 1, and Figure 1. Quote: "Before generating anything, participants
  described spending time constructing the problem in a form that AI could
  act on." Quote: "Participants noted that the process forced them to become
  more explicit about assumptions, constraints, and desired outcomes." Quote
  (P22): "I always set aside time to brainstorm on my own." Figure 1 lists
  five participants under articulating intent, scope and constraints clearly
  and six under using language models to develop design strategies and
  structure requirements.
- **Faster movement from idea to working prototype (favourable).** Locator:
  §4.2. Quote: "Participants described faster transitions from abstract ideas
  to working prototypes, enabling early testing without producing
  pixel-perfect mockups."
- **Faster handoff between roles (favourable; one participant quoted).**
  Locator: §4.5.1. Quote (P3): "It speeds up handoff and iteration across
  different roles. What used to take weeks can now be done in just a few
  days."
- **Prototypes used to test an idea early (favourable to useful
  experimentation).** Locator: §4.1.2. Quote (P8): "at this stage you just
  want to test the idea and see if the flow works."
- **Rarely used for production.** Locator: §4.3.1. Quote: "Participants
  emphasized that vibe coding was rarely used for production-level tasks,
  particularly when projects involved complex back-end systems,
  security-sensitive operations, or large-scale deployments."
- **More work taken on (adverse; attributed to "Some participants", one
  quoted).** Locator: §4.3.3; §5.3 calls it "A recurrent finding". The
  authors report that some participants warned of a productivity paradox,
  "where speed gains encouraged taking on more work, increasing pressure
  without necessarily improving outcomes." Quote (P19): "I get more projects,
  they try to beat me more, although it gives me pleasure to see my
  potential."
- **Settling for the first acceptable output (adverse; attributed to
  "Others", one quoted).** Locator: §4.3.3. Quote: "Others noted that AI's
  convenience could lead to shallow creativity, with teams settling for
  first-draft outputs rather than exploring deeper, more original solutions."
  Quote (P21): "It's easy to stop at the easy
  answer instead of pushing for depth."
- **Iteration without satisfaction (adverse; one participant quoted).**
  Locator: §4.3.3. Quote (P7): "It's easy to spend a whole day just vibe
  coding, trying small changes over and over, but still not feel happy with
  the result at the end."
- **Loss of project context and unrequested output (adverse).** Locator:
  §4.3.4 and §4.3.2. Quote (P6): "It also doesn't really know our
  product-specific rules." Quote (P17): "Sometimes it just spits out way too
  much, giving random components I never asked for, and then I have to clean
  it all up."
- **Growing, hard-to-maintain code (adverse; one participant quoted).**
  Locator: §4.3.1. Quote (P13): "It can balloon into something unmanageable."
- **Responsibility described as staying human; ownership tied to framing.**
  Locator: §4.4.4. Quote: "final responsibility consistently remained human."
  Quote (P7): "The work is still mine. I provide the ideas, guide AI step by
  step, and AI realizes them."
- **Weaker felt ownership and shared drafts (adverse; two participants
  quoted).** Locator: §4.4.4 and §4.5.1. Quote (P21): "it feels like someone
  else's work." Quote (P7): "just something we all poke at."
- **No safeguard before production (one participant quoted).** Locator:
  §4.5.4. Quote (P17): "There's no firewall, nothing to stop bad AI code
  before it hits the system."
- **Concern about skills and junior roles (stated concern, not a measured
  change).** Locator: §4.3.3 and §4.5.2. Quote: "Concerns about over-reliance
  were also widespread." Quote (P14): "they might skip
  learning the basics and just trust whatever the AI gives them." Quote (P7):
  "The demand for entry-level positions is decreasing, while senior roles are
  shifting toward decision-making." Against this, the discussion (§5.2) says
  "we find that fears of job replacement, especially among junior product
  designers (cf., [52]), are reduced, at least current United States data
  suggests otherwise"; the brief's author could locate no basis for the first
  part of that sentence in the findings sections, where §4.5.2 reports
  worries about junior roles.
- **Stigma around using AI (attributed to "Some participants", one
  quoted).** Locator: §4.5.2. Quote: "Some participants reported feeling
  judged when using AI tools". Quote (P20): "I feel a bit ashamed using AI in front of skeptical senior
  engineers."
- **Best practices by number of participants named (Figure 1).** Thirteen of
  22 are listed under balancing AI patterns with human creativity; seven
  under iterating in small increments; seven under manual review and editing
  for production readiness; one (P15) under assessing production readiness
  critically.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-10.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Correcting AI output | Stage 3: "AI-assisted outputs required substantial human intervention. Participants frequently corrected callbacks, adjusted backend logic", particularly where solutions "failed in edge cases". P17: "Sometimes Cursor gives you lines of code that don't do anything at all" | p. 9, §4.1.1 |
| Rework | Rework described: P1, database connections "almost always" break "with wrong queries. I end up fixing it manually"; small changes "could cause cascading breakages"; agents enter "repetitive correction loops"; P15: "It forgets what the outcome was supposed to be and my earlier instructions" | p. 11, §4.3.1-4.3.2 |
| Speed after the first version | AI tools "could slow down iteration after reaching the Minimum Viable Product (MVP) stage, especially for experienced practitioners" | p. 11, §4.3.1 |
| Size and detail of requests | Stage 2 practice: avoid "broad or under-specified requests"; P11: "If I change it too much at once, it might hallucinate or just forget part of the request" | p. 8, §4.1.1 |
| Difficulty of checking, by role | Table 5 (authors' synthesis): product managers have "difficulty assessing correctness; reliance on others for validation" and "high risk in misinformed decisions if outputs are incorrect"; UX researchers "difficulty validating AI-generated outputs" | p. 16, Table 5 |
| Reports of better recall and of pauses | P18, "AI can keep track of all the details and recall them instantly"; P14, the pause while tools generate "gives me a moment to breathe and reset" (some participants: supports reflection) | p. 10, §4.2 |
| Checks that participants named | Further Figure 1 counts for checking: hands-on testing of correctness, usability and visual quality, 5 (P2, P3, P10, P11, P14); expert removal of harmful code, 3 (P2, P17, P19); AI-assisted debugging with verification, 2 (P7, P8). Text, P3: "I check whether the component behaves as expected, not just whether it looks right" | p. 7, Figure 1; p. 9, §4.1.1 Stage 4 |

## Derived calculations

Counted from the tables. Table 1 roles: 9 + 4 + 2 + 3 + 4 = 22. Table 2
experience: 10 + 7 + 5 = 22; organisation size: 9 + 4 + 2 + 4 + 3 = 22.
Regions: 12 + 8 + 2 = 22. 22 of 50 screening respondents were interviewed
(44%). 617 statement cards over 22 interviews is about 28 per interview. The
paper reports no count of participants or cards per theme.

## Source-author interpretation

Abstract (verbatim, without its inner quotation marks): the authors "find
tensions between efficiency-driven prototyping" and "reflection", which they
label intending the right design and designing the right intention. §5.1:
"the acceleration of prototype creation risks privileging speed". They state
that without a reflective layer "product and UX design cycles risk premature
convergence and homogenization (Sec. 4.3.3)". §5.4: ownership moves "from
implementation and code authorship toward intention-setting, decision-making,
and oversight."

## Repository interpretation

An interview study of people who already use these tools, recruited through
professional networks and AI-tool communities, in mid-2025. It documents how they describe their
practice: quick functional prototypes for early testing, little production
use, substantial manual debugging, and a stated norm that the person who sets
the intent remains responsible.

The contrast the abstract leads with, speed of prototyping against reflection
on which intention to pursue, is the authors' synthesis in the discussion. In
the findings it rests on §4.3.3, where taking on more work is attributed to
"Some participants" and settling for first drafts to "Others", each
illustrated by one quotation; §5.3 calls the first "A recurrent finding".
The paper gives no count for either. The same interviews report the opposite
too: prototypes made to test an idea before investing in it, and a first
stage in which participants say they make assumptions and constraints
explicit before generating anything. The study therefore shows that
both patterns are described by practitioners, and does not show how common
either is, or what either does to what teams choose to build.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| INT-1 | Context | The card concerns admission of weakly justified initiatives and value per invested effort. Participants describe cheaper, faster prototypes; the paper reports, for "Some participants" and "Others" without counts and with one quotation each, taking on more work and settling for first-draft output. It also reports that participants spend time framing the problem before generating. No admission decision, selection incentive or outcome is observed, and production use is reported as rare. The register's "May support the INT-1 mechanism qualitatively" is recorded as context, not as a direction. |
| ALT-3 | Context | Participants describe using prototypes to test ideas and flows early, which is the useful-experimentation account in their own words. Whether the experiments changed decisions is not observed. |
| INT-2 | Context | Participants say responsibility stays human and tie ownership to setting intent, and describe articulating intent, scope and constraints as a first step (five participants named in Figure 1); some report weaker felt ownership of AI-drafted work and shared drafts that no one owns. No explicit ownership practice is defined or compared. |
| HUM-1 | Context | Concerns about over-reliance, called widespread by the authors, and about juniors skipping fundamentals are stated worries; no capability is measured. Some participants report feeling judged when using AI; one (P20) reports feeling ashamed to use it in front of senior engineers. One participant (P18) says the team's coding knowledge let it catch AI mistakes. |
| REQ-1 | Context | Two sides are reported. Favourable to clearer requirements: participants say preparing a problem for the tool "forced them to become more explicit about assumptions, constraints, and desired outcomes", and six are named as using language models to develop design strategies and structure requirements. Adverse: participants report that tools lose project context, do not know product-specific rules and add components nobody asked for, which they correct by hand. Neither the quality of the resulting requirements nor propagation into later work is observed. |

**Source hypothesis comparison.** INT-1 predicts that cheap implementation
lets weakly justified work through; ALT-3 predicts that cheap prototypes are
experiments that improve decisions. The source contains statements that fit
each: prototypes used to test ideas before commitment, and acceptance of
first-draft output with more work taken on. It has no outcome on which the two
differ, and its sample of tool users cannot show which pattern prevails. It
describes the practices both cards are about and does not decide between
them.

## Source strength

- Source kind: study (preprint of a manuscript submitted to a symposium).
- Design (studies): descriptive, survey or case study. Semi-structured
  interviews; no comparison.
- Selection: Major concern. Volunteers from professional networks and
  AI-tool communities, required to be hands-on users; 22 chosen by the researchers from 50 respondents; nine of
  22 are designers.
- Confounding: Major concern. No comparison; reports cannot be separated from
  enthusiasm for or investment in the tools, role, or employer; how such
  influences were handled is not stated in §3 (method) or §5.5 (study
  limitations) of the v3 PDF (read in the original on 2026-12-20).
- Measurement validity: Minor concern. Interviews fit the stated questions
  about perceptions and practice; coding by five researchers with consensus
  and no agreement statistic; themes are illustrated mostly by single quotes.
- Precision and reported uncertainty: Major concern. No counts per theme;
  "some", "many" and "participants" are not quantified, apart from the
  identifiers in Figure 1 and Table 4; no measure of uncertainty is reported.
- Conflict of interest: Minor concern. Funding and conflicts of interest are
  not stated: the v3 PDF has no funding, acknowledgement or
  conflict-of-interest statement, and its closing "Positionality and AI
  usage disclosure statement" describes the team and its use of tools and
  language models (read in the original on 2026-12-20, v3 PDF, end matter;
  the brief records that statement's disclosure of language-model use and
  "No funding statement"). Two authors list company affiliations, Notion
  Labs (Hou) and Collov AI (Lin), and the first author's first affiliation
  ("Cake Researcher") is not explained, so a company link is visible in the
  author affiliations. The tools the study evaluates are vibe coding tools
  that generate code and prototypes; the paper names Cursor, Replit, Bolt,
  V0, Lovable and Figma Make (§4.1.1, Stage 2, and Table 3; read in the
  original on 2026-12-20, v3 PDF; not recorded elsewhere in this brief), not
  a Notion or Collov product. Product and judgment, Notion Labs: Notion
  offers Notion AI, in a Free trial and in Business and Enterprise plans with
  monthly credits (the page shows no price), a generative-AI product "working
  directly in your pages, docs, tasks, and databases", whose agents "create
  and edit pages and databases"; the page does not say that Notion AI writes
  software code or builds applications or prototypes (it says the Notion
  Agent "can build, edit, and take action" and a banner reads "New: Agent can
  build forms"; the author reads these as building pages and forms inside
  Notion, not software applications) (Notion product page,
  [D-2026-11](../documentary/2026-notion-ai-product-page.md),
  https://www.notion.com/product/ai, opened on 2026-12-20). The author judges
  that this is not a tool of the kind the study evaluates, so the Notion
  link does not make the item major. Collov AI: what it sells is not stated
  in the paper and is not recorded in a registered source; its site could
  not be opened from this environment on 2026-12-20, so that question is
  open. On the paper and the registered sources the mark is the rule's
  default for a missing statement, `Minor concern`; it was `Major concern`
  under the earlier reading that counted the unstated item as major. If a
  registered page shows that Collov AI sells tools of the kind studied, the
  mark becomes `Major concern` and the count of major concerns rises from
  four to five.
- Transparency of data, method or code: Major concern. The interview guide
  and code manual are said to be in supplementary material, which is not in
  the arXiv PDF and not among ancillary files on the abstract page, so it
  could not be inspected; transcripts are not shared, and a data-availability
  statement is not stated (none in the v3 PDF; read in the original on
  2026-12-20).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; four major
  concerns (selection, confounding, precision, transparency).

## What the source does not establish

How often any reported practice occurs; that vibe coding changes which
initiatives teams admit, or the value of what they build; that reflection on
intent declines; that ownership or accountability is kept or lost in
practice; any effect on juniors' skills or employment; anything about teams
that do not use these tools; anything after mid-2025.

## Limitations, conflicts and external validity

Authors (§5.5): the study is "only a snapshot in time of vibe coding
practices"; a breadth-first approach "at the expense of digging deeper into
the nuances of vibe coding workflows"; roles are fluid and hard to define.
Not discussed by the authors: recruitment of tool users through online
networks and the
selection of 22 from 50. The closing statement discloses that language
models were used for writing structure and readability and that analysis was
done by people. No funding statement.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 6. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of INT-1, INT-2 and REQ-1 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-measure`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2025-18, arXiv v3 (2026-05-01; v1
  2025-09-12), read 2026-12-15.
- Search on 2026-12-15: "2509.10652", "Vibe Coding in Product Teams",
  "designing the right intention" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` at the base
  `5df87e7`. No use before this PR; the #147 discovery records mention the
  candidate.
- Trace and script: [batch 6 implementation record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 6 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `86673e5`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `d9c5ca1`): **Confirmed**;
  [record](../../governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-2.md).
  Its non-material observations were applied afterwards without a further
  review.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
