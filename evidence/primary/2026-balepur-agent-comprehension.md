+++
source_ids = ["P-2026-14"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# Balepur et al.: a code-editing agent versus a restricted chatbot, and code comprehension

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D27, routed "Accept for Flow A" in the
[#111 Candidate Register continuation](../../governance/reviews/issue-111-2026-10-23-candidates-continuation.json)).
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

Nishant Balepur, Connor Baumler, Valerie Chen, Eunsol Choi, Rachel Rudinger and
Jordan Lee Boyd-Graber. *(Im)Paired Programming: Coding Agents Improve
Productivity but Harm Understanding*. [arXiv:2607.26375v1](https://arxiv.org/abs/2607.26375v1),
29 July 2026, the only version listed. No comment, journal reference or venue;
preprint.

**P-2026-14; primary empirical research; randomized between-subjects user study.**
Reviewed object: arXiv **v1**. Read on 2026-11-29 through WebFetch (abstract page
and v1 HTML, three passes covering characters 0–100,000 of 101,892; quotes
confirmed by exact-string prompts). **Group means, intervals and most test
statistics are plotted in figures that were not read**; only those stated in text,
captions and tables are recorded here.

## Research question, design and population

Question: whether an agent that writes code for users, compared with a chatbot
that ensures users write the code, changes task success and code comprehension.
§3: "We recruit 59 CS students in two U.S. colleges" (partial quote); five who
failed attention checks were dropped, leaving 54; "we randomly assign users one of
two prompt-based ai using GPT-4.1" (partial quote). Agent: an editing agent that
changes the user's code (Aider-based, as extracted); chatbot: gives short snippets
only (as extracted). Stages: a background quiz; an initial website task (50
minutes, rubric-scored with an LLM, as extracted); twelve comprehension questions
about the user's own code; an extension task in which "All users finish this task
with the chatbot." Per-condition counts are not stated in the text read.

## Directly observed findings

Every summary result available in text, captions and tables:

- **Initial task (favourable to the agent).** §4.1 (verbatim): "Agents users finish
  the initial task more accurately/quickly than chatbot users" (no statistics in
  the text).
- **Comprehension (adverse).** Abstract (verbatim): "While agents aid initial task
  completion, they harm users’ code comprehension". Figure 1 caption (verbatim,
  in parts): "Relative to chatbots, agents initially help users complete the task
  but largely harm comprehension" "(Cohen, 2013, p<0.002, Cohen's d>0.80)." §4.3
  (verbatim): "The regression also reveals that agent users still have
  significantly lower comprehension" (partial quote), after controlling for
  initial accuracy.
- **Extension (null after adjustment).** §4.1 (verbatim): "these gains do not
  largely transfer to the extension task." Figure 1 caption (verbatim, in parts):
  "Agent users can better extend their code without agents, but this reverses when
  controlling for initial task accuracy," "suggesting gains are driven by initial
  success over improved understanding."
- **Interaction patterns (exploratory, Tables 1–2, as extracted).** Mean
  comprehension 0.654 for users who copied the criteria into the prompt (n = 25)
  versus 0.743 for users who turned criteria into code-level instructions (n = 9);
  0.615 for users who auto-accepted edits (n = 6) versus 0.777 for those accepting
  file by file (n = 7). §5 (verbatim): "so all analyses are exploratory." (partial
  quote).
- **Perceptions (Table 3, as extracted).** "I understand how my code works": agent
  3.3 ± 0.3 versus chatbot 4.2 ± 0.2; agent users still rated the agent more useful
  and easier.

## Derived calculations

59 − 5 = 54. No group means are available in the text, so no effect size can be
recomputed; the caption's "d > 0.80" is a bound, not a value. The regression R²
values for the extension model differ between §4.3 and the Figure 7 caption (as
extracted; not re-checked verbatim) and are not adopted.

## Source-author interpretation

Task completion alone neglects understanding; agents should discourage low-effort
prompting, encourage active review of edits and produce readable code.

## Repository interpretation

A randomized, short, single-task study with CS students: the editing agent raised
initial task success and lowered comprehension of the resulting code by a large
margin, and the apparent extension advantage disappears once initial success is
controlled. The comparator is a restricted chatbot, not unassisted work, and the
extension stage gave everyone the chatbot, so it is not an unaided capability test.
Users who reviewed edits file by file comprehended more, an exploratory association
that suggests, but does not test, a review-based remedy.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| HUM-1 | Supports (immediate individual component, bounded) | Randomized agent use lowered comprehension of one's own code (caption: p < 0.002, d > 0.80) while raising initial completion; no delayed, unaided or team measure. |
| COD-1 | Supports (weak, bounded) | Initial task gains did not largely carry into extending the same code once initial accuracy is controlled (§4.1, Figure 1 caption): a local gap between produced and maintainable change. |
| ALT-1 | Weakens (within scope) | The agent supplied task completion but not the understanding needed to explain and extend the code. |
| REV-2 | Context | File-by-file acceptance of agent edits is associated with higher comprehension (n = 7 versus 6), exploratory and not randomized. |
| ALT-5 | Context | CS students at two US colleges, LLM-scored rubrics and LLM-generated questions (checked by the authors, as extracted), one agent setup. |

**Source hypothesis comparison.** HUM-1 predicts lower understanding when the
agent does the implementation; ALT-1 predicts adequate understanding through
generated output. The source favours HUM-1's immediate component in this setting.
It cannot test persistence or team ownership. Strength if used: moderate for the
immediate comprehension result; weak for everything else.

**Dependence.** Valerie Chen is also first author of
[P-2025-13](2025-chen-agent-vs-copilot.md), which found a correctness gain for an
agent over a copilot; the two share an author but not data, and their results
concern different outcomes (task correctness versus comprehension).

## What the source does not establish

Durable learning loss; effects versus unassisted work; effects for experienced
developers or in production; that file-by-file review causes better
comprehension.

## Limitations, conflicts and external validity

As stated by the authors (as extracted): one population (CS students), website-style
tasks, LLM-based scoring and LLM-generated questions checked by the authors, one
agent setup rather than users' own tools, moderate samples and exploratory
analyses. Funding: "This material is based upon work supported by the National
Science Foundation" (partial quote; grant numbers IIS-2339746, IIS-2403436 and
DGE-2236417 as extracted, not re-checked verbatim). Affiliations: University of Maryland, New York University and
Carnegie Mellon University. No conflict statement was seen.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No report, README,
  map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2026-14, arXiv v1 (2026-07-29), read 2026-11-29.
- Search on 2026-11-29: ID, "2607.26375", "Balepur", "Boyd-Graber", "Aider",
  "(Im)Paired" across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Integration status: proposed **Verified**, Last verified
  2026-11-29, pending the independent review below; not yet confirmed.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the
  verification-proposal head, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review record: to be added at
  `governance/reviews/issue-153-2026-11-29-batch-b-independent-review.md`.
- Review date: — (pending).
