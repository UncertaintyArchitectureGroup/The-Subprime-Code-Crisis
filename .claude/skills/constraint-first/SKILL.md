---
name: constraint-first
description: Theory-of-constraints lens for a delivery hypothesis - name the goal and throughput, locate the constraint, and check whether a local speed-up moves it or only builds a queue.
source: https://github.com/glebis/claude-skills/blob/ea4ef38c40bb5e1541624e2f333d4c736378ef20/the-goal/SKILL.md
license: MIT (c) 2025-2026 Gleb Kalinin
adapted: true
---

# Constraint first

## Adaptation for Subprime
Adapted from upstream "The Goal - constraint-first automation", which decides what to automate. Kept: goal and throughput, the Five Focusing Steps, local optima, guardrails. Used to state and test the project's thesis that uneven capacity change moves or hides the delivery constraint. It is an analysis lens; claims still need registered sources.

## Core distinction
A local improvement at a non-constraint does not raise system throughput; it raises inventory (work waiting) in front of the constraint. Say which outcome a hypothesis predicts: throughput of useful change, or a local rate.

## Five Focusing Steps applied to a hypothesis
1. **Identify** the constraint the card claims, with the evidence that locates it (queue growth, wait time, utilisation), or mark it `inferred`.
2. **Exploit**: what would make the constraint fully used without new capacity.
3. **Subordinate**: what upstream rate must follow the constraint's pace; which source shows upstream outrunning it.
4. **Elevate**: the proposed remedy, and its cost.
5. **Repeat**: where the constraint moves next, and which node card owns that.

## Guardrails
- A faster local step is not a system gain until the constraint's throughput is shown to move.
- Work moved to another node is not work eliminated.
- Do not name a constraint from activity counts alone; activity can rise for other reasons (see the comparison method).

## Output
```
Goal and throughput unit: ...
Constraint claimed: ... (evidence | inferred)
Local change studied: ... at node ...
Predicted effect on throughput vs queue: ...
Evidence for / against: ...
Where the constraint moves next: ...
```
