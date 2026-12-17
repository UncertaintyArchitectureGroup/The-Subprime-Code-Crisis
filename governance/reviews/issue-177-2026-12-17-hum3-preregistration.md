# Issue #177 (HUM-3): retrospective pre-registration for the three parts of the comprehension-asymmetry card (2026-12-17)

Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177). Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E5 and E6. Author: claude-fable-5-2 (hypothesis-steward role; the role's assigned model is `opus`, and the session that ran the C2 work continued as steward).

**This record is retrospective.** The card's predictions were written on 2026-12-12 (PR #178) before any matrix row, but every source below was registered and its results were known to the author before that date or before this record. Each assessed HUM-3 matrix therefore carries `record: retrospective` on its `Pre-registration` line. The criteria below restate the card (`research/hypotheses/HUM-3/card.md`) in the template's fields. They were written before any matrix row, strength or verdict for HUM-3, and they are the scope given to the two blind strength raters (E6).

Sources already known when this was written: P-2024-03, P-2025-02, P-2025-11, P-2026-04, P-2026-05, P-2026-07, P-2026-08, P-2026-12, P-2026-13, P-2026-14, P-2026-15, P-2026-16 and P-2026-17. The card's own text names several of them as adjacent observations and records that reading P-2026-04 as "wait longer" and P-2026-12 as "hand checking to automation" was done after the results were known.

## HUM-3 premise (part 1: volume per receiver)

- Written before assessing: retrospective: results already seen.
- Population and setting: a node or handoff where one accountable person must take in output produced upstream with AI assistance; in registered sources, the code-to-review handoff.
- Exposure or intervention (defined independently of the outcome): measured AI use upstream of the handoff.
- Comparator: the same handoff before the measured AI use, or a comparable handoff without it, over a period set before testing.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, new content per receiving person and period (for example changed lines, requirement items or test cases to check), measured independently of any queue or delay. Neighbours: the number of changes per receiver without their size; the size of a change without the number of receivers; total output per author; elapsed review or merge time; self-reported volume.
- Prediction: direction and meaningful size: the volume per receiver rises. The card states no size.
- Falsifier: stable or lower volume per receiver under measured AI use, for example because changes get smaller or fewer are admitted.
- Competing explanations and what each predicts: ALT-3 (changed task mix, scope or counting explains the higher volume); ALT-5 (who adopts, or a concurrent change in staffing or review policy, explains the association).
- Expected strongest test type: straw in the wind from one firm's observational series and vendor telemetry at one handoff; a hoop or better needs content per receiver measured against a comparator at more than one handoff.
- Registered sources already known (IDs): P-2025-11, P-2026-04, P-2026-12, P-2026-16.

## HUM-3 mechanism (part 2: comprehension is the binding limit, and its consequences)

- Written before assessing: retrospective: results already seen.
- Population and setting: handoffs and self-checks where the premise holds and where, before the volume rose, no substitute had been shown to supply the checking function.
- Exposure or intervention (defined independently of the outcome): volume per receiver against the checking time available to that receiver, recorded from duties and schedules before outcomes are measured.
- Comparator: the same receivers at their baseline volume, or comparable receivers at lower volume.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, the four responses scaled to volume (elapsed waiting; active checking time per unit of content; the share of content covered by human and by automated checks; active checking time taken from other work or hours), followed by later independent understanding (a delayed held-out explanation or diagnosis task) and detection (escaped defects), over a follow-up period set before testing. Neighbours: elapsed merge or review time without active time; understanding after AI-assisted work without a volume measure; approval or merge rates; short-horizon revert rates; time to score or review a change against time to write it; self-reported review burden.
- Prediction: direction and meaningful size: at least one of the four responses, scaling with the volume of new content per receiver and not with the count of changes; shallower checking is followed by lower later understanding and detection; the effect appears at self-check and is stronger where machine checking is thinner. The card states no size.
- Falsifier: preserved later understanding and detection under higher measured volume per receiver, at unchanged waiting and unchanged active checking time per receiver; added checking time found within the checking time available beforehand (spare capacity).
- Competing explanations and what each predicts: ALT-1 (full reading was never the baseline, or spare capacity or a working substitute absorbs the volume); ALT-2 (teams adapt within a defined period); ALT-5 (selection of adopters or concurrent change); HUM-1 (lower understanding follows delegated practice, without a volume mechanism); REV-1 (a per-change service model, where count and not content drives the response).
- Expected strongest test type: none available; no registered source measures comprehension rate or active checking time against volume. Straws in the wind are possible from waiting, coverage and understanding measured separately.
- Registered sources already known (IDs): P-2025-02, P-2025-11, P-2026-04, P-2026-05, P-2026-12, P-2026-14, P-2026-15, P-2026-16.

## HUM-3 remedy (part 3: verifiable compression)

- Written before assessing: retrospective: results already seen.
- Population and setting: receivers of AI-assisted output who are given a specified way of reducing what they must read: smaller batches, automated tests or checks before handoff, an AI-written summary or explanation, AI tools for the receiving role, or verification returned to the author.
- Exposure or intervention (defined independently of the outcome): one specified remedy, each needing its own comparison.
- Comparator: the unchanged AI-assisted workflow, counting every displaced cost.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, intake time together with later understanding or detection, and total effort. Neighbours: accuracy or time in a laboratory judgement task; agreement of an automated reviewer with human recommendations; comment resolution; closure time; alarm volume removed with recall; detection of seeded defects in a document.
- Prediction: direction and meaningful size: intake time improves without lower later understanding or detection. Among remedies that change what the receiver reads, a benefit is predicted only for representations that can be checked against the artifact; for a prose summary the prediction is that verification moves onto the summary. The card states no size.
- Falsifier: no durable gain sufficient to justify total effort, or a loss in understanding or detection, weakens the remedy tested; a demonstrated benefit from a representation that cannot be checked against the artifact weakens the prediction about such representations.
- Competing explanations and what each predicts: ALT-6b (the remedy's cost exceeds its benefit, or the work is displaced); ALT-1 (the unchanged workflow is already adequate); tool or model improvement over time.
- Expected strongest test type: none available for any of the five remedies against the unchanged AI-assisted workflow with later understanding or detection; straws in the wind from laboratory tasks and single-firm observations.
- Registered sources already known (IDs): P-2024-03, P-2026-07, P-2026-08, P-2026-12, P-2026-13, P-2026-17.

## Post hoc changes

The "Neighbours" lists and the "Expected strongest test type" in the three parts were written after the results of the sources named above were known; they are not in the card. They are a post hoc judgement, not a pre-registered condition (found by the independent reviews of 2026-12-17: part C in the first round, part A in the second). The premise matrix therefore names this under `post hoc` on its pre-registration line, and its assessment names `risk of bias` among its downgrades.
