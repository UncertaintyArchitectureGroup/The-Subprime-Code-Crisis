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

Added in #242: *Is there a stable constraint?*, *Resource or policy* and the evidence and refuting test, adapted from [`thinking-theory-of-constraints`](https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-theory-of-constraints/SKILL.md) (MIT (c) 2025 TJ Boudreaux) and [`constraint-finder`](https://github.com/BayramAnnakov/systems-thinking-skills/blob/a6d11dafd7f45a6ad299d319abc80990e172e2da/skills/constraint-finder/SKILL.md) (MIT (c) 2026 Bayram Annakov). Left out: the second skill's default that a constraint is usually a policy, and its rule that a flow system has one constraint that must be named; here both need evidence.

## Core distinction
A local improvement at a non-constraint does not raise system throughput; it raises inventory (work waiting) in front of the constraint. Say which outcome a hypothesis predicts: throughput of useful change, or a local rate.

## Is there a stable constraint?
Ask this before looking for one. Four answers are possible, and each needs its evidence or the mark `inferred`:
- **A stable constraint**: one node caps the output over the period studied.
- **Demand or intake limits the output**: the nodes could deliver more than arrives.
- **No stable constraint**: load is spread, or the constraint moves between nodes or weeks.
- **Cannot tell from this evidence.** This is a result, not a failure. Do not force a single node.

## Evidence that names a constraint
- For: work waits in front of the node, the node is close to its capacity, its rate is the lowest, or more input does not raise the output of the whole system. One sign alone is weak; say which were measured, in which source, and which were not looked for.
- Longer waiting alone shows a delay. Calling the node the constraint also needs demand compared with competent capacity.
- **Refuting test:** if more capacity at the named node would not raise the system's output, because another node already caps it, the node is not the constraint. If an improvement at another node does raise the output, look again.

## Resource or policy
A **resource** constraint is a limit of people, time or machines that no rule change would lift. A **policy** constraint is a rule, metric or assumption that creates the limit (who may approve, batch size, what people are measured on). Name which one the evidence shows; without evidence write "resource or policy: not known".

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
Stable constraint: yes | demand or intake | no | cannot tell
Constraint claimed: ... (evidence | inferred); resource | policy | not known
What would refute it: ...
Local change studied: ... at node ...
Predicted effect on throughput vs queue: ...
Evidence for / against: ...
Where the constraint moves next: ...
```
