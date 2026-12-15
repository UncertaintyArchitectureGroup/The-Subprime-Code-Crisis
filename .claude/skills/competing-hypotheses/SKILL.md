---
name: competing-hypotheses
description: Hypothesis differential for a Subprime claim - name the competing explanations (the register's ALT questions first), state what would falsify each before looking, weigh evidence against all of them, keep the least-assumptive survivor only after fit.
source: https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-scientific-method/SKILL.md
license: MIT (c) 2025 TJ Boudreaux
adapted: true
---

# Competing hypotheses

## Adaptation for Subprime
Adapted from the upstream "Scientific Method (Hypothesis Differential)" skill, written for debugging, to the comparison method of `governance/hypothesis-evaluation.md#compare-explanations`. That playbook wins on any conflict. Observations here are registered sources and their briefs, not logs or tests; do not invent probabilities or likelihood ratios.

## Procedure
1. **State the observation precisely.** Population, exposure, comparator, outcome and unit, period. Separate observation from interpretation.
2. **List the competing explanations the evidence and the register support** (usually a few). Start from the register's ALT questions; include the single-cause story the field already tells and the project's systemic account. Say which compete for the same result and which can coexist. Never invent a rival to knock it down.
3. **Name falsifiers before judging.** For each: what observation would weaken it, and which registered source, if any, bears on it.
4. **Weigh against all explanations.** A result that fits every explanation does not discriminate. Look for the pattern one explanation predicts more specifically, and say why.
5. **Update.** Drop what the evidence contradicts within scope. Among survivors prefer the one with fewest unsupported assumptions; parsimony never rescues a contradicted account.
6. **Route the gap.** Name the observation that would separate the survivors and its owner (search, primary data, or rewrite into an observable form).

## Output
```
Observation: ...
Explanations:
  E1: <account> | predicts | weakened if | sources for / against
  E2: ...
Discriminating observation: ...
Survivors and working account: ... (what would change it)
Ruled out within scope: ... and why
Owner of the remaining gap: ...
```

## Guardrails
If only one serious explanation remains after a deliberate check, say so rather than inventing a rival. "Fewest assumptions" is not proof. A working account resting on reasoning is labelled as reasoning.
