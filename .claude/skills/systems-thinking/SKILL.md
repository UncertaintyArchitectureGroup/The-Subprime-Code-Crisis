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

## Concepts
- **Feedback loops.** Reinforcing (R) and balancing (B). Every persistent problem has a structure maintaining it.
- **Stocks and flows.** A stock accumulates (review queue, unreviewed changes, shared understanding, technical debt) and changes only through flows (changes opened per week, changes reviewed per week, knowledge transfer). Stocks create delays and decouple inflow from outflow.
- **Archetypes.** Limits to growth; shifting the burden (automation substitutes for understanding, then capability erodes); fixes that fail; eroding goals ("good enough" review); growth and underinvestment.
- **Leverage points.** Rules, information flows and goals outrank parameters.

## Process
1. Tell the story: what keeps happening despite efforts to fix it.
2. Name variables with units.
3. Causal links as `A --(+)--> B` or `(-)`; a loop with an even number of `-` is reinforcing.
4. Stocks and flows: which queue builds, where, and what drains it.
5. Match an archetype, or say none fits.
6. For each link: supporting hypothesis ID and verdict, or `inferred`.
7. What happens to the constraint if only this node changes.

## Output
Plain-text causal diagram, stock/flow list, loops with type, archetype, and a link table `link | hypothesis ID | verdict or inferred`.
