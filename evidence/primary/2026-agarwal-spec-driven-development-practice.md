+++
source_ids = ["P-2026-20"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Agarwal, Singhal et al.: spec-driven development as prescribed and as practised

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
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

- Version check on 2026-12-16: arXiv 2608.25202 lists v5 (16 November 2026) as the current version, which is the version read.
- Uses found on 2026-12-16: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.
- The intake reviews of this brief returned `Corrections required` three times and the maintainer accepted the corrected text with that limit on 2026-12-15; the final verification review therefore reviews this brief in full against the original.

## Current state — 2026-12-14, #147 C2 intake batch 3

Registered and briefed under Flow A in [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(C2 candidate K19, routed "Accept for Flow A" in the
[C2 Candidate Register](../../governance/reviews/issue-147-2026-12-01-c2-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`; final verification is left to a separate
PR at the end of the C2 intake. The front-matter value
`independent_review = "Corrections required"` records the outcome of
[independent review 1](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-review-1.md);
reviews 2 and 3 also returned `Corrections required`, review 3 (run at the
maintainer's choice) with one material finding on one phrase. All three sets
of findings are applied in this text; the corrections after review 3 have not
been reviewed. See the
[batch 3 implementation record](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-implementation.md).

Each finding below carries a locator and a verbatim quote, as the method
change approved in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
(E7) will require.

## Citation, version and access

Shyam Agarwal and Anmol Singhal (equal contribution), Bogdan Vasilescu and
Travis Breaux (Carnegie Mellon University) and Andrew Macvean (Google).
*Spec-Driven Development as Prescribed and as Practiced*.
[arXiv:2608.25202v5](https://arxiv.org/abs/2608.25202v5). Submission history on
2026-12-14: v1 25 August 2026, v2 27 August, v3 1 September, v4 15 October,
v5 16 November 2026 (current). No venue is stated on the abstract page or in
the manuscript as read. Preprint; peer review not confirmed.

**P-2026-20; primary empirical research; mixed-methods field study
(interviews, online discussions, repository mining).** Reviewed object: arXiv
**v5**. Read on 2026-12-12 and 2026-12-14: the abstract page and the v5 PDF
(31 pages, sha256 prefix `39b2f4d75267d0e6`), downloaded with `curl` and
converted with `pdftotext` in both modes. Sections I to IX were read in full;
of the appendices, the passages of Appendix B on sample construction and LLM
judging, Table VII of Appendix C, the passages of Appendix D on authorship and
revision, Appendix H and the Finding 3 rows of Table X in Appendix J. Figures were read
through their text layer. Earlier versions, the replication package and the
SpecMine dataset were not opened.

## Research question, design and population

RQ (verbatim): "How do practitioners practice SDD, and how does their practice
differ from what SDD tools and their makers prescribe?" Sub-questions: spec
content (RQ1), workflows (RQ2), observed benefits (RQ3), challenges (RQ4).

- **Design (§III).** Concurrent triangulation of three sources. Two record what
  practitioners say; one records what repositories contain.
- **Reddit (§III-A).** Manual search of 23 communities with 70 terms; 1,497
  records kept after filtering; 154 coded, 99 of them relevant to SDD practice.
- **Interviews (§III-B).** 21 practitioners (8 tool makers, 13 tool users),
  recruited through LinkedIn, Reddit and GitHub; May to September 2026; 39 to
  106 minutes.
- **Coding.** Each source was first coded by one author (§VI-A); the Reddit
  records were coded in two batches by two coders, with 47 records in both.
  §III, Trustworthiness: "we did not compute inter-rater agreement".
- **Repositories (§III-C).** SpecMine: 470,795 spec files in 73,030 public
  GitHub repositories found by file name in July 2026. The analysed sample is
  266 repositories and 36,890 files after five filters (named tool, at least
  ten stars, public and not a fork, recognised licence, at least ten spec
  commits). OpenSpec supplies 78.4% of the sample's files.
- **Content labels.** An LLM (gemini-2.5-pro) labelled a stratified sample of
  1,000 documents for requirements, implementation detail and kind of work.
  The paper reports no comparison of these labels with human labels; its only
  check is that the model's supporting quotes occur in the documents (Appendix
  B: "the cited quotes match the source text for 98.3% of content labels and
  99.4% of work labels").
- **Scope the authors set (§III).** The repository sample does not measure
  effort, perceptions or reasons, so "the remaining findings on benefits and
  all findings on challenges (RQ3 and RQ4) rest on the qualitative sources
  alone"; only Finding 6 on benefits has repository context.

## Directly observed findings

Repository measurements:

- **Most specs include implementation detail (LLM-judged).** Locator: §IV-A, Finding 1.
  Quote: "files (77.6%) contain implementation detail, including 58.2% wherein
  that material occupies a section or more".
- **Specs are written mainly for new features.** Locator: §IV-B, Finding 2.
  Quote: "We estimate that 82.0% of specs describe new features".
- **Recorded review by people is thin.** Locator: §IV-B, Finding 3. Quote:
  "98.3% of spec files with a recorded history have a single author, and 68.5%
  of inline comments on specs were written by bots". The authors add that this
  does not show how closely people read specs or whether review happens
  elsewhere.
- **Most spec files are never revised in the record.** Locator: §IV-B,
  Finding 4. Quote: "81.5% of spec files have a single recorded commit".
  Limit stated by the authors, §VI-B: "Commit counts therefore cannot show
  spec decay".

Practitioner reports (interviews and Reddit; no measurement):

- **Selective use.** Locator: §IV-B, Finding 2. Quote: "Most practitioners
  used SDD selectively, and only a few used it for every task."
- **Specs are read partially or by other agents.** Locator: §IV-B, Finding 3.
  Quote: "Most tool users read specs only partially or delegated their review
  to other agents".
- **Code is verified mainly by tests the agent wrote.** Locator: §IV-B,
  Finding 3. Quote: "Nearly all participants verified code through
  agent-written tests, mostly end-to-end or acceptance tests. Only some
  participants also reviewed the resulting code by hand".
- **Reliability benefit reported, not attributable (favourable, qualified).**
  Locator: §IV-C, Finding 7. Quotes: "Most participants described specs making
  agent work more reliable." and "Participants could not separate the benefit
  from concurrent improvements in models". One Reddit team after months of
  use: "We couldn't prove it improved the code" (R41). Also: "A few did not
  report the benefit", and "other posts found no clear gain over direct
  prompting".
- **Clarified intent for some (favourable).** Locator: §IV-C, Finding 8.
  Quote: "Some participants found that this process made their intent
  clearer".
- **Cross-role understanding in few organisations.** Locator: §IV-C,
  Finding 6. Quote: "Collaboration benefits came from the few organizations
  where specs pass between developers and team members employed in roles
  besides software development."
- **Cost moves to planning (adverse; reported as a trade-off against
  rework).** Locator: §IV-D, Finding 9. Quotes:
  "SDD spends more on planning in exchange for less rework and review later";
  one team's comparison (R41): "the spec-driven runs typically consume two to
  three times as many tokens and take about twice as long"; on reading load:
  "long agent-written specs were hard to read and human attention was the
  bottleneck (P3)". Some tool makers reported less load. On savings and
  speed: "Reported savings were rework avoided, not a smaller bill (P13)."
  and "Participants credited faster delivery to AI rather than SDD".
- **Code and spec diverge (adverse).** Locator: §IV-D, Finding 10. Quotes:
  "Most participants reported that code and spec diverged, in two ways." and
  "Checks such as scheduled agent reviews or end-to-end tests in continuous
  integration can show that code and spec disagree, but not which is wrong."
- **Human-anchored verification in about half of interviewees
  (associative).** Locator: Appendix J, Table X: the code "human-anchored
  verification (acceptance criteria or human-defined tests)" is assigned to 11
  of 21 participants, of whom 2 are also coded "verification is hard or
  unsolved"; 6 of the other 10 carry that code. The caption notes that codes
  are assigned independently and that a participant absent from every code of
  a finding "did not raise that topic in a way we coded"; absence from the
  single code means only that the participant was not coded with it. Locator:
  §V-C. Quote: "Most participants who set or
  checked acceptance criteria, or reviewed the agent's tests, did not raise
  verification as a challenge. We cannot show these practices prevented
  defects, but the association suggests that human effort may be better spent
  on setting acceptance criteria that define correct behavior than on
  inspecting code line by line." Locator: Appendix H. Quote: "Humans defined
  the behavior-level tests that agents implemented" (five participants named;
  a sixth had a separate team test). Some participants built
  specs from requirements produced by others in the organisation (Appendix
  H).
- **Self-built decay checks reported as costly and, when agents ran them,
  unreliable (adverse; one example).** Locator: §V-C. Quote: "when one verify
  command worked about half the time (P20)".
- **Evaluation outgrows human review (adverse).** Locator: §IV-D, Finding 11.
  Quotes: "The volume of all three outgrew human ability to review." and, from
  one participant, "a thousand lines of changes in one operation, I'm not
  reading it" (P11).
- **Team adoption meets inertia.** Locator: §IV-D, Finding 12. Quote:
  "Participants who introduced SDD to their teams as individuals often met
  inertia."

### Further results of the original (2026-12-31, #236)

Before the rows of this source for REQ-1 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-09.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What tool users reported | Tool users described "better code with less debugging and rework, and larger or longer tasks completed with less supervision"; 18 of 21 carry "more reliable agent work" | Finding 7 and Table X, pp. 10, 30 |
| Coded benefits and costs | Coded participants: reduced tokens and rework 7, faster delivery 7, reduced review and cognitive effort 5; token and model costs 14, time overhead 10; spec-code drift 14 (agent deviates 8, spec goes stale 7) | Table X, p. 30 |
| Shared understanding in developer-only teams | In developer-only teams "the benefit was modest"; "some saw little change". Coded: shared understanding 3, modest 4, little or no change 3, only a goal 7. | Finding 6 and Table X, pp. 10, 30 |
| Gaps that drafting showed | The agent's draft showed "what they had not yet decided" (coded: exposes gaps 5, clarity 4). "Intent did not become fully clear before implementation"; specs were refined as implementation showed what was needed; "A few found articulating intent a burden" | Finding 8 and Table X, pp. 10, 30 |
| Drift during implementation | Implementation drift: "the agent departs from the spec while implementing it". Reddit posters blamed instructions or model and made "implicit conventions explicit". Those who saw decay blamed "incomplete or unlinked specs" | Finding 10, p. 11 |
| Judging a specification and combining several | "correctness participants found hard to judge" (the spec; P8, P10). Features spanning several specs "encountered bugs during implementation" unless order and dependencies were managed. | Finding 11 and Table X, pp. 11, 30 |
| Where the specifications came from and who reviewed them | Specs came from upstream artifacts (6 named), conversation or research with the agent (13), or existing code (5). "Humans wrote specs themselves mainly for the most uncertain work (P3, P10, P14)". Review: full 7, partial 7, delegated to agents 5. P5, P6, P12 reviewed agent-written tests. | Appendix H and Table X, pp. 29-30 |
| Review comments on specifications in repositories | 210 of 266 repositories have no inline spec comment; 545 human comments, 112 of them starting a thread, in 31 repositories; in 63% of repositories only one person ever touched a spec. | Appendix D, p. 25 |
| Token cost, one more participant | Besides R41's figures, P3 reports "80% of tokens are being used to make a plan" | Finding 9, p. 10 |

## Derived calculations

Recomputed by script from figures in the paper: 8 + 13 = 21 participants; Table X, Finding 3: 11 participants coded
human-anchored verification, 8 coded verification hard or unsolved, 2 in both,
so 9 of 11 and 4 of 10 were not coded with it;
99 / 154 = 64.3% of coded Reddit records relevant; OpenSpec files 6,644 +
3,089 + 135 + 19,067 = 28,935, and 28,935 / 36,890 = 78.4%, matching the
stated share; archived changes to capability specs 19,067 / 6,644 = 2.87
("about three to one"); OpenSpec and Spec Kit adoptions (165 + 71) / 279 =
84.6% ("85%"); 266 / 85,300 = 0.31% of repositories with specs are in the
analysed sample.

## Source-author interpretation

Locator: §VII. Quote: "Participants reported more reliable agent work but
could not separate this benefit from model improvements (Finding 7), agents
still departed from specs (Finding 10), and SDD shifted cost to planning
rather than removing it (Finding 9)." The authors limit their own claims
(§VI-A): "We identify associations, not causal effects." In discussion (§V-C)
they argue that "when one agent writes the spec, the code, and the tests, one
misunderstanding can propagate to all three" and that "Delegating spec review
to an agent removes the one point where a person decides what the system
should do." These two sentences are the authors' reasoning, not measured
results. They also offer a rival account of the reported benefit (§V-D): it
may come less from the agent having a spec than from the developer having
stated goals first, in which case "the same benefit should appear with any
practice that leads a developer to plan before acting".

## Repository interpretation

A descriptive account of how a specification remedy is used once agents write most of
the specification. It measures no defect, rework or delivery outcome, and it has no
comparison group, so it cannot show that the remedy works or fails. What it does
describe, within a self-selected and OpenSpec-heavy sample, is the form the remedy takes
in practice: specs drafted by agents, read partially, rarely revised in the public
record, with code checked mainly by agent-written tests (the first, second and last of
these are practitioner reports). The paper does not say whether the tests come from the
same agent that wrote the code; some participants used other agents or models for
review. Much of that is not the remedy REQ-2 describes, which needs independently
grounded examples and oracles. About half of the interviewees (11 of 21, Appendix J)
were coded as anchoring verification in acceptance criteria or human-defined tests, and
most of them did not raise verification as a challenge (§V-C), an association the
authors do not present as prevention of defects. Whether human-set acceptance criteria
meet the card's independent grounding is not reported. The reported costs (planning
tokens, reading load, drift and decay) are the costs ALT-6b asks about, but they are
reports from 21 interviewees and selected Reddit posts, without amounts apart from two
unverified statements, one team's and one interviewee's; the authors' own suggestion
that any planning-before-acting practice might give the same benefit is the comparison
with another investment that ALT-6b names, and it is untested. The repository shares are
counts of files, not of practitioners or projects, and the content shares depend on an
LLM judge whose accuracy against human labels is not reported.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| REQ-2 | Cannot distinguish (indirect; weak) | No outcome is compared with and without the remedy. Reported benefit ("more reliable") is not separable from model improvement by the participants' own account. Much reported practice lacks the independent grounding the card specifies, and whether human-set acceptance criteria meet it is not reported. About half of the interviewees (11 of 21, Appendix J) anchored verification in acceptance criteria or human-defined tests and mostly did not raise verification as a challenge (§V-C), a qualitative association that the authors say does not show defects were prevented. |
| ALT-6b | Cannot distinguish (indirect; weak) | Practitioners report higher planning cost, reading load, drift and decay, and one team could not show a code-quality gain; savings were described as rework avoided, not a smaller bill, and faster delivery was credited to AI, not to the practice. These are the costs the card names, but none is measured against a benefit, and the reports come from self-selected sources. The authors' untested suggestion that any plan-first practice may give the same benefit is the card's comparison with another investment. |
| TST-1 | Context (indirect; weak) | Describes the exposure: nearly all participants verified code through agent-written tests and most tool users did not read specs in full; a minority defined behaviour-level tests themselves or had a separate team test. No violation rate and no independently grounded baseline. |
| REQ-1 | Context (indirect; weak) | Some participants said drafting a spec with an agent clarified their intent; intent kept changing during implementation. No measure of unresolved assumptions or rework. |

**Source hypothesis comparison.** REQ-2 predicts fewer propagated errors at
acceptable effort where requirements are grounded independently and checked;
ALT-6b predicts that the extra step costs more than it returns. The source
observes neither outcome. It reports perceived reliability gains that
participants could not attribute, and perceived cost shifts that are not
quantified, so it does not favour either. The one association in REQ-2's
direction (fewer reports of verification as a challenge among those who set
or checked acceptance criteria or reviewed the agent's tests) and the reports in ALT-6b's direction (no provable gain over direct
prompting for some) are both qualitative. Its diagnostic contribution is
narrower: where the practice is observed, the checks are mostly not
independent of the agent, which means evidence about spec-driven development
as practised should not be read as evidence about REQ-2's remedy as
specified.

## Source strength

- Source kind: study (preprint).
- Design (studies): descriptive, survey or case study. Interviews, coded
  discussions and repository counts; no comparison group and no outcome.
- Selection: Major concern. Volunteers engaged with the practice; a purposive
  Reddit sample ranked by engagement; repositories filtered by stars, licence
  and activity, 78.4% of files from one tool (§VI-C).
- Confounding: Major concern for any benefit or cost statement. Reported
  improvements coincided with model improvements; associations only (§VI-A).
- Measurement validity: Minor concern. Counts of commits, authors and comments
  are direct but are proxies for revision and review, as the authors say;
  content labels come from an LLM without reported agreement with human
  labels; one coder per qualitative source, no agreement statistic.
- Precision and reported uncertainty: Major concern. Shares are reported
  without intervals, standard errors or tests; the judged sample is 1,000 documents; several document
  types draw most files from one repository.
- Conflict of interest: Major concern. One Google author and a Google research
  gift alongside NSF and university funding (§IX). A conflict-of-interest
  statement is not stated (none in the v5 PDF beside the §IX
  acknowledgments; read in the original on 2026-12-17, v5 PDF; not recorded
  elsewhere in this brief). The paper does not say
  whether any studied tool is Google's; Appendix C lists Gemini CLI as the
  agent Conductor supports, and the judge model is gemini-2.5-pro. Product
  and judgment: a sponsor link (Google) is visible. Google sells, in paid
  Google Cloud plans, Google Antigravity, "our agentic development platform
  built for software engineers"; in the same Engineering tab, a list headed
  "Gemini helps your team:" names "Turn requirements into technical specs"
  and "Run background agents across repositories" (Google Cloud page,
  [D-2026-16](../documentary/2026-google-cloud-gemini-for-business-page.md),
  https://cloud.google.com/gemini, opened on 2026-12-20). The study examines
  spec-driven development tools and the coding agents they drive, so the
  author judges this a tool of the kind studied, which makes this a major
  concern whatever the direction of the results. The mark rises from
  `Minor concern` (2026-12-16 and 2026-12-17) and the count of major
  concerns from three to four.
- Transparency of data, method or code: Minor concern. Replication package and
  dataset released (not opened); transcripts withheld to protect participants.
- Grey literature only: Not applicable (research preprint).
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; four major
  concerns (selection, confounding, precision, conflict of interest).

## What the source does not establish

Any effect of spec-driven development on defects, rework, delivery time or
cost; how common each reported practice is among practitioners; whether specs
decay (commit counts cannot show it); how closely people read specs outside
the public record; anything about private or enterprise repositories; the
value of independently grounded specifications.

## Limitations, conflicts and external validity

Authors (§VI): associations only; one coder per source; reports may differ
from practice; LLM labels may be wrong; review visible only as inline GitHub
comments; histories do not follow renames, so revision is understated; public,
popular, OpenSpec-heavy repositories; an early period of adoption (histories
under a year). Funding: NSF Award #2217572, a CMU fellowship and a Google
research gift.

Independence note for later matrix work: Shyam Agarwal and Bogdan Vasilescu
are co-authors of registered sources P-2026-02, P-2025-12 and P-2026-12 (the
same Carnegie Mellon group, as those briefs record). This source belongs to
that author family and is not an independent family alongside them.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #147 batch 3. No report, README,
  map, protocol, hypothesis-register or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #147 C2 matrices, 2026-12-16): rows in the
  evidence matrices of REQ-1 and REQ-2 and the dated assessment in the node text. The
  register is a non-resetting `Current use` path; any earlier sentence in this
  brief that says it has no hypothesis-register use describes the state before
  that date.
  State on 2026-12-29, after every row of REQ-1 was labelled again (#236,
  step 5): REQ-1: `Not informative` (`no-measure`) / `Weak`. The matrices hold
  the current labels.

## Repository integration audit

- Source ID and exact version: P-2026-20, arXiv v5 (2026-11-16), read
  2026-12-12 and 2026-12-14.
- Search on 2026-12-14: "2608.25202", "Singhal", "SpecMine",
  "as Prescribed and as Practiced" across `report/`, `README.md`,
  `protocols/`, `REFERENCES.md`, `evidence/`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. No use
  before this PR; the #147 discovery records mention the candidate. Shyam
  Agarwal and Bogdan Vasilescu are authors of registered sources P-2026-02,
  P-2025-12 and P-2026-12 (see the note on independence above).
- Trace and script: [batch 3 implementation record](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-implementation.md).
- Protocol outcome: **No protocol change**.
- Search repeated on 2026-12-16 for the Source ID, the first author's name, the
  title and the version identifier across the tracked files: the uses are
  `REFERENCES.md`, the registry row and the primary index entry.
- Integration status: **Verified** proposed, `Last verified` 2026-12-16 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #147 batch 3 implementer (Claude Fable 5.2, this session).
- Proposed independent reviewer: a different model (Claude Opus 5.5) in a clean
  session without the author's notes, opening the originals.
- Review 1 (Claude Opus 5.5, head `4a1dfc4`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-review-1.md).
  The findings are applied in this text.
- Review 2 (Claude Opus 5.5, head `468984f`): **Corrections required**;
  [record](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-review-2.md).
  Its findings are applied in this text.
- Review 3 (Claude Opus 5.5, head `6cdb34a`, run at the maintainer's choice of
  2026-12-15): **Corrections required**, one material finding;
  [record](../../governance/reviews/issue-147-2026-12-14-c2-intake-batch-3-review-3.md).
  Its findings are applied in this text and have not been reviewed again.
- Final verification (2026-12-16): independent review of the head that carries
  `Verified`, by a model that wrote neither this brief nor the change;
  record `governance/reviews/issue-147-2026-12-16-c2-final-verification-review.md`.
