+++
source_ids = ["P-2025-13"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-29"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# Chen et al.: a coding agent versus a copilot in a 20-person study

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D20, routed "Accept for Flow A" in the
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

Valerie Chen, Ameet Talwalkar, Robert Brennan and Graham Neubig. *Code with Me or
for Me? How Increasing AI Automation Transforms Developer Workflows*.
[arXiv:2507.08149v2](https://arxiv.org/abs/2507.08149v2), 13 September 2025 (first
submitted 10 July 2025). No comment, journal reference or venue; preprint.

**P-2025-13; primary empirical research; within-participant user study.** Reviewed
object: arXiv **v2** (the version #111 screened). Read on 2026-11-29 through
WebFetch (abstract page and v2 HTML, two passes; quotes confirmed by exact-string
prompts; figures not inspected).

## Research question, design and population

RQ1: do agents help users complete more tasks than a widely used copilot? RQ2:
how do they compare in perceived experience? RQ3 (exploratory): how do developers
interact with each? Participants: **20** students recruited through university
mailing lists, all regular GitHub Copilot users; 60% reported 3–5 years of
professional experience, 25% 0–2 and 15% 6–10; none had used coding agents.
Within-participant, randomized order; 40 minutes per condition; April–May 2025.
Copilot condition: GitHub Copilot with a participant-chosen chat model (GPT-4o,
Claude Sonnet 3.7, Gemini 2.5 Pro or o3-mini). Agent condition: OpenHands web app
with Claude Sonnet 3.7. Six tasks in three types (GAIA-derived data analysis,
SWE-Bench bug fixes, matplotlib features), chosen where OpenHands could not fully
solve them alone; each participant did one task type in both conditions. Effort:
Copilot = total time; agent = time spent writing instructions (an asymmetric
measure the paper acknowledges).

## Directly observed findings

Every summary result of §4–§5:

- **Correctness (favourable to the agent).** §4.1 (verbatim): "we observe a 35%
  increase in task correctness when users have access to agents as compared to
  copilots" followed by "( $\mu = 25\%$ , SE = 10% compared to $\mu = 60\%$ , SE =
  11% respectively)." As printed, "respectively" would assign 25% to agents; the
  claimed increase, the 35-point gap and the rest of the paper imply copilots 25%
  and agents 60%. Reported p = 0.02 (as extracted).
- **User effort (favourable, with a caveat).** "We find a significant difference in
  user effort between the time spent using copilots and agents (p=0.01)": 25.1 min
  (SE 6.22) for copilots versus 12.5 min (SE 2.8) for agents. Including the agent's
  own action time, "the total amount would be comparable—on average 27.9 minutes."
  §5.2: this "did not necessarily translate into reduced total completion
  time—only reduced user effort" (partial quote).
- **Experience (mixed, Table 2).** Agents preferred for accomplishing new tasks
  (p = 0.0013) and lower cognitive load (p = 0.0006); no clear difference for speed
  (p = 0.09), flow (p = 0.39) and satisfaction (p = 0.26); understanding of outputs
  leaned toward the copilot, not significant (p = 0.07). "Agents were
  significantly preferred over copilots in only 2 out of 6 comparisons" (partial
  quote). A participant: "OpenHands felt a little hard to control".
- **Interaction (RQ3).** "Agentic workflows are more AI-driven than copilot
  workflows" (partial quote), with human effort largely spent overseeing agent
  actions in debugging; agents also handled environment setup.

## Derived calculations

60% − 25% = **35 percentage points**; as a relative change this is +140%, so the
paper's "35% increase" is a percentage-point difference. Counts per condition are
not reported. User-effort and total-time comparisons use different measures and
are not combined.

## Source-author interpretation

Agents raised correctness and lowered user effort, but transparency, control and
understanding of agent output limit adoption; agents call for new multitasking
workflows and more transparent, appropriately proactive designs.

## Repository interpretation

A small, short study on selected tasks: an agent let novice agent users complete
more tasks correctly than a copilot and took less of their own time, while total
elapsed time was similar and understanding of outputs leaned the other way. It is
a favourable bounded result for automation of implementation work; it does not
measure review, verification effort by others, retained understanding or later
maintenance. Three of four authors are affiliated with All Hands AI, which develops
OpenHands.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| COD-1 | Context (favourable local result) | Correct completion 25% → 60% with the agent (35 points) on six selected tasks; correctness here is the task outcome, not a delivery endpoint, so the card's activity-versus-useful-change gap is not tested. |
| ALT-1 | Supports (weak, bounded) | The agent supplied implementation, setup and some debugging functions with less user effort; verification by others and retained understanding were not observed. |
| HUM-1 | Context | Only perceived understanding of outputs (leaning to the copilot, p = 0.07); no learning or retention test. |
| ALT-6a | Context | No cost or value outcome beyond user minutes; total elapsed time comparable. |
| ALT-5 | Context | 20 students, novice agent users, tasks selected to be unsolvable by the agent alone, tool-developer affiliation. |

**Source hypothesis comparison.** ALT-1 predicts that a tool can supply a function
adequately; the thesis warns that local gains need not preserve understanding or
downstream outcomes. The source shows a local correctness gain and lower user
effort, which fits ALT-1 for the measured function, and gives only a
non-significant hint on understanding. Strength if used: weak.

## What the source does not establish

Effects on review or integration burden; retained developer understanding;
production or long-horizon outcomes; generalization to experienced agent users or
other agents and copilots; lifecycle cost.

## Limitations, conflicts and external validity

§5.3: one copilot and one agent; uncontrolled model choice on the copilot side;
20 students new to agents; six short tasks; tools of April–May 2025; asymmetric
effort metric. Affiliations: Carnegie Mellon University and All Hands AI (Chen,
Brennan and Neubig list All Hands AI). No funding or conflict-of-interest statement
appears; the acknowledgements thank participants and colleagues. The tool-developer
affiliation is a disclosed relationship, not alleged influence.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No report, README,
  map, protocol or attribution use.

## Repository integration audit

- Source ID and exact version: P-2025-13, arXiv v2 (2025-09-13), read 2026-11-29.
- Search on 2026-11-29: ID, "2507.08149", "Neubig", "OpenHands", "All Hands", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Dependence: Valerie Chen is also a co-author of [P-2026-14](2026-balepur-agent-comprehension.md).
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
