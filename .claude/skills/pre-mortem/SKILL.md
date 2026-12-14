---
name: pre-mortem
description: Assume a verdict or plan already failed, reason backward through concrete causes, and turn the top ones into changes to the card, the search or the plan.
source: https://github.com/tjboudreaux/cc-thinking-skills/blob/7b8fece345dfaa11773be7152ccd194589cb5437/skills/thinking-pre-mortem/SKILL.md
license: MIT (c) 2025 TJ Boudreaux
adapted: true
---

# Pre-mortem

## Adaptation for Subprime
Adapted from the upstream pre-mortem for plans and launches. "The plan" is a hypothesis verdict, a search strategy or an issue plan. Default frame for a verdict: "A year from now an external reviewer showed this verdict was wrong."

**Core rule:** prospective hindsight beats "what could go wrong?". Assume it already failed (past tense), name concrete causes, reverse them into checks.

## Procedure
1. **Failure frame, past tense.** Date and failed outcome.
2. **Failure reasons, breadth first.** Sweep evidence (a contrary study missed, a row's strength overstated, a number out of scope, two rows sharing data), argument (a proxy taken for the outcome, a single-cause story), method (criteria set after seeing results) and process (an unread original, a stale brief). Second pass: "What did the verdict most need to be true that was not?"
3. **Prioritise.** Group, score likelihood × impact, keep the few causes that bind to this card (guidance).
4. **Reverse each top cause.** Conditions that had to hold → an inverted, checkable requirement with an owner.
5. **Change the plan.** Each top cause ends in a concrete change. A pre-mortem with no change is incomplete.

## Output
```
Failure scenario: ...
Top causes (likelihood × impact):
  1. <cause> — conditions — check — change
Changes: ...
```

## Guardrail
If no cause specific to this card can be stated in past tense, stop: generic risks are theatre.
