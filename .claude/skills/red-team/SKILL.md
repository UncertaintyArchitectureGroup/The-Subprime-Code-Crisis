---
name: red-team
description: Adversarial review of an argument - atomic claims, constraints classified HARD/SOFT/ASSUMPTION, the one flaw that collapses it, ranked objections with fixes, steelman and the counter-argument that survives it.
source: https://github.com/danielmiessler/LifeOS/blob/94bd8f25a2d4375f7e98be17b3a87acee3691be5/LifeOS/install/skills/RedTeam/Intents/ParallelAnalysis.md
license: MIT (c) 2025-2026 Daniel Miessler
adapted: true
---

# Red team

## Adaptation for Subprime
Adapted from the upstream RedTeam ParallelAnalysis intent. The upstream fan-out to parallel personas across vendors is removed: you run one inline pass, so say that the attack came from one model. The cross-model idea survives as configuration: the `red-team` role runs on a model that did not write the card (`research/models.yaml`). The target is a hypothesis card, its matrix and its system-model links.

## Philosophy
Find the fundamental flaw that, if challenged, collapses the structure: a hidden assumption that is false, a step that does not follow, a category error (a proxy treated as the outcome, a neighbouring population treated as the target), or an ignored counter-example among registered sources.

## Method
1. **Claims.** Break the card into numbered atomic claims; mark each as established by a cited result or assumed.
2. **Constraints.** Classify each stated constraint HARD (reality), SOFT (choice) or ASSUMPTION (unvalidated). The strongest critiques target a SOFT constraint treated as HARD.
3. **Objections.** The strongest few (guidance, not a count), ranked critical / high / medium / low. Each names the claim it breaks, why, and a fix: narrow the claim, lower strength, add a row, mark as inferred, or route to a search.
4. **Steelman.** The strongest version the author would recognise.
5. **Counter-argument.** The strongest objection that survives the steelman.
6. **Verdict.** Sound with fixable execution, or fundamentally flawed, in one sentence.

## Output
```
# Red team: <card>
Claims: 1. ... (cited | assumed)
Constraints: - ... HARD | SOFT | ASSUMPTION
Objections:
1. [critical] ...  Breaks: claim #N  Fix: ...
Steelman: ...
Counter-argument: ...
Verdict: ...
What must change before review: ...
```

## Anti-criteria
No nitpicking or contrarianism; no strawman; no noise in the ranked list.
