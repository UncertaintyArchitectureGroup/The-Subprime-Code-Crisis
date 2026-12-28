---
name: systems-thinking
description: Explain a delivery outcome through the structure that produces it - stocks, flows, delays, feedback loops, archetypes and leverage points - for the register's system model and each card's system links.
source: https://github.com/ironyjk/strategy-frameworks/blob/146aa1c4dfe0eccc51a77c25a32f3e1958773f6c/systems-thinking/SKILL.md
license: MIT (c) 2026 ironyjk
adapted: true
---

# Systems thinking

## Adaptation for Subprime
Adapted from upstream; sub-commands, simulations, tool lists and references removed. Output feeds the system model and the system links defined in `governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links`. Every link names its supporting hypothesis ID and verdict or is marked `inferred`. No numbers without a registered source; an illustrative number is labelled as a thought experiment.

Added in #242: delays, the overshoot check, the refuting test and an archetype only for a problem that returns, adapted from [`thinking-systems`](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-systems/SKILL.md) (MIT (c) 2025 TJ Boudreaux). Left out: its ranking of interventions, which stays with the node cards. "No closed loop" as a valid result was added for this repository.

## Concepts
- **Feedback loops.** Reinforcing (R) and balancing (B). Every persistent problem has a structure maintaining it.
- **Stocks and flows.** A stock accumulates (review queue, unreviewed changes, shared understanding, technical debt) and changes only through flows (changes opened per week, changes reviewed per week, knowledge transfer). Stocks create delays and decouple inflow from outflow.
- **Delays.** Time between a cause and its visible effect (waiting for review, defects found after release, lost understanding noticed at the next change). A long delay with a strong correction can overshoot. Without a time series write "possible, not observed".
- **Archetypes.** Limits to growth; shifting the burden (automation substitutes for understanding, then capability erodes); fixes that fail; eroding goals ("good enough" review); growth and underinvestment.
- **Leverage points.** Rules, information flows and goals outrank parameters.

## Process
1. Tell the story: what keeps happening despite efforts to fix it.
2. Name variables with units.
3. Causal links as `A --(+)--> B` or `(-)`; a loop with an even number of `-` is reinforcing, with an odd number balancing. A chain that does not return to its start is not a loop: leave it open. "No closed loop in this evidence" is a valid result.
4. Stocks and flows: which queue builds, where, and what drains it.
5. Name the delay on each link that has one, with its brief and location, or "not measured".
6. Match an archetype only when the problem is shown to return, or say none fits.
7. For each link: supporting hypothesis ID and verdict, or `inferred`.
8. What happens to the constraint if only this node changes.
9. What would show the structure is wrong: for example, one local cause that explains the outcome with no effect on other nodes.

## Output
Plain-text causal diagram, stock/flow list, loops with type, archetype, and a link table `link | sign | what accumulates | delay | hypothesis ID | verdict or inferred`. The register's system model uses the columns in `governance/templates.md`, *System model*.
