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

### 2026-12-28: the remedy part becomes six parts (#236, step 4)

`post hoc`. The maintainer approved this entry on 2026-12-27 (16:59:57 UTC, "Approve as proposed", on the card "Approve the split of the HUM-3 remedy part?"). From the next paragraph to the end of 3.7 it is section 3 of the approved [proposal, draft 3](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8125325449), word for word. Only the headings are one level lower; their numbers are kept, because the text refers to them. "The record of 2026-12-17" is this record as it stands above. `claude-fable-5-2` wrote the text, and also the card and its rows; `claude-opus-5-6` filed it here, before any row of the new parts is labelled.

For every new part the fields not named below stay as the record of 2026-12-17 has them for the remedy part: the comparator ("the unchanged AI-assisted workflow, counting every displaced cost"), the outcome and its list of neighbours, the rivals (ALT-6b, ALT-1, tool or model improvement over time) and "The card states no size." The entry is `post hoc`: it is written after the results of all thirteen sources were known and after the rows had been labelled in two rounds.

#### 3.1 Part `remedy: AI tools for the receiving role`

- Population and setting: receivers of AI-assisted output who are given an AI tool for their own role.
- Exposure or intervention: an AI tool for the receiving role.
- Prediction: intake time improves without lower later understanding or detection.
- Falsifier: no durable gain sufficient to justify total effort, or a loss in understanding or detection.

#### 3.2 Part `remedy: AI-written prose that cannot be checked against the artifact, no benefit predicted`

- Population and setting: receivers of AI-assisted output who are given an AI-written summary, explanation or comment on it that cannot be checked against the artifact (3.4).
- Exposure or intervention: an AI-written summary, explanation or comment that cannot be checked against the artifact. Whether the artifact it describes was written with AI is a matter of the population, not of the exposure.
- Outcome: for a benefit, the outcome and the neighbours of the record of 2026-12-17. For the predicted move, against a condition without an AI-written representation: less time or gaze on the artifact together with time or gaze on the representation; or more frequent acceptance of a statement that does not hold for the artifact when the representation asserts it than when it does not. No neighbour is named for the move.
- Prediction: verification moves onto the representation; no benefit is predicted.
- Falsifier: a demonstrated benefit from the representation; or the move measured and found reversed, or found absent with a precision that excludes a meaningful move (no size is registered, so a mere non-detection of the move is not a direction).
- How a row is read:
  - *A benefit.* A benefit is a gain on the record's outcome or on one of its neighbours with no detected loss in later understanding or detection. A gain with such a loss is not a benefit; a row with no other result that has a direction is then `Not informative` (`mixed-results`), and the card names both results.
  - *The comparison.* A benefit is read, outcome by outcome, against a condition without an AI-written representation where the source has one for that outcome, as the record's comparator asks; a difference between two AI-written representations is then not a benefit, and the card names it. Where no condition lacks an AI-written representation, an advantage of a representation that cannot be checked over the condition the source treats as its comparator is read as a benefit, and the card says that the result does not show a benefit over having none. Whether an advantage counts is decided as *Detections and non-detections* says, for either sign. Where the source treats neither condition as its comparator, this entry does not settle the reading: the row goes to the maintainer before it is labelled.
  - *The move.* Where the source measures the move, its result is read like any result on a predicted outcome: found, it is in the predicted direction; reversed, it is against the prediction; not detected, it gives no direction, because no size is registered.
  - *No gain, or a cost.* A cost or no gain, without a measure of the move, gives no direction for this part, and the card reports it as a result against the remedy as a practice. The record's sentence "no durable gain ... weakens the remedy tested" gives no label in this matrix, because the part predicts no gain.
  - *The code of a row without a direction.* The neighbours of the record are measures of this part. The code is chosen by the row's results on a benefit and on the move, the two results the falsifier names; a cost is reported in the text after the coherence line.
  - The rules of *Consistent and Not informative* apply as everywhere.

#### 3.3 Part `remedy: AI-written representation that can be checked against the artifact`

- Population and setting: receivers of AI-assisted output who are given an AI-written summary, explanation or comment on it that can be checked against the artifact (3.4).
- Exposure or intervention: an AI-written summary, explanation or comment that can be checked against the artifact. Whether the artifact it describes was written with AI is a matter of the population, not of the exposure.
- Prediction: intake time improves without lower later understanding or detection.
- Falsifier: no durable gain sufficient to justify total effort, or a loss in understanding or detection.

No registered source has a row for it.

#### 3.4 The test: can a representation be checked against the artifact?

> A representation can be checked against the artifact only where the brief records an operation, other than the receiver reading the artifact, that decides whether what the representation states holds for the artifact: running it (a test, an assertion, an invariant, a type check or a static check), or comparing a stated behaviour change, whose expected observable result is given, with what the artifact does. The operation must have been run before the handoff or have been available to the receiver. Prose that describes, summarises or explains the artifact, and states no behaviour with an expected observable result that such an operation decides, cannot be checked in this sense, also where it is placed beside the code that it describes or points to it.

- This is narrower than the card, whose examples are "tests, invariants, a stated behaviour change", the last without a condition.
- An AI-written test or check that is itself what is handed over belongs to *automated tests or checks before handoff*. One that comes with a summary, as the operation that checks it, makes that summary a representation of the part in 3.3.
- The line is a convention, chosen because two labellers can apply it from a brief; it is not derived from evidence.
- **Settling the kind.** The kind is settled from the description of the representation alone, the same way whatever the result. The labeller quotes what the brief records of the original's description of what the receiver was given. A representation described as text in natural language is prose unless the brief records, for what it states, an operation of the test above. Where the brief does not say what the representation consists of, the row is not labelled until the brief says so from the original. That addition is made under the brief's own flow, by a session that did not write the card's rows, and records what the representation consists of and whether the original's description of what the receiver was given names such an operation. Where the original does not describe what the receiver was given, the row is `Not informative` (`no-exposure`) in both parts, whatever its result, and the card lists it with its result.

#### 3.5 The parts without a row

The part of 3.3 and the parts *smaller batches*, *automated tests or checks before handoff* and *verification returned to the author* have no row today. Each has the verdict `Open` and no matrix. They have no row in the summary of findings, because the validator allows a row only for a matrix. The card and the gap map name each of them as `Open` with no registered row. The fields of the last three are written, as a dated entry, before the first source for one of them is labelled. The test of 3.4 applies to *automated tests or checks before handoff* as well.

#### 3.6 Where each row goes, and how the rows are labelled

By the remedy that the card's own account gives for each source (its paragraphs of 2026-12-17 and 2026-12-25):

| Part | Rows |
| --- | --- |
| AI tools for the receiving role | P-2024-03, P-2026-07, P-2026-08, P-2026-12, P-2026-17, P-2026-31, P-2026-33, P-2026-37, P-2026-41, P-2026-42 |
| AI-written prose that cannot be checked | P-2026-13, P-2026-39, P-2026-40 |

- The card counts one of the six rows of 2026-12-25 as "a combination of automated checks and an AI reviewer". By the card's description that is P-2026-33, a system that reviews and lands diffs selected as low-risk. It goes to the part of the AI tool, and the card will say that the source does not separate the two.
- P-2026-37 pools use by reviewers and by contributors and stays a row of the first part.
- The briefs of P-2026-42, P-2026-31 and P-2026-41 also give an indirect judgment for a second remedy (verification returned to the author, smaller batches, and an AI-written summary or explanation). No row is added for it.
- The brief of P-2026-40 says of its inline comments that "it is not clear on which side of the card's line they fall". By the test of 3.4 they are prose.
- A labeller who finds that a row tests another remedy gives `Not informative` (`no-exposure`), because that code comes first in the order, and names the remedy the source tests; the row is then labelled in that part. A row that reads `Weakens` or `Contradicts` leaves its matrix only in the change that labels it in the other part.
- By this entry, the procedure of *After a rule change* applies to the labelling of the new matrices, including the independent reviewer's confirmation of the rows it names.

#### 3.7 What the entry adds to the record of 2026-12-17

All of it is written with the results of the thirteen sources known, as far as the briefs record them.

1. The division of one part into six.
2. The words "or comment". The record says "summary or explanation". The rows of P-2026-13 and P-2026-40 concern comments.
3. The test of 3.4, and the rule for settling the kind. The record and the card give examples and no test.
4. The words "no benefit is predicted" for prose. The record says that a benefit is predicted "only for representations that can be checked against the artifact", and its falsifier counts a demonstrated benefit from one that cannot.
5. The measure of the move, with no neighbour named for it, and the second half of the falsifier: the move measured and found reversed or absent. This makes the prediction about prose easier to weaken, not harder.
6. The sentence that the artifact's being written with AI is a matter of the population.
7. The reading rules of 3.2: a benefit with its guard; the comparison; the move; the code of a row without a direction.
8. That the sentence "no durable gain ... weakens the remedy tested" gives no label in the prose part.

### 2026-12-28: one word in the list of neighbours (#236, step 4)

`post hoc`, and written by `claude-opus-5-6` with the results known. The remedy part names as a neighbour "accuracy or time in a laboratory judgement task". "Laboratory" stands there for a set task under conditions that the experimenter controls, wherever it is carried out. The card used the word in that sense of P-2026-13 ("in one laboratory task"), a controlled experiment run as an online survey; its brief says so since this date. The brief of P-2026-40 calls its own study "an online experiment in two trials". Read as a place, the word alone would keep both studies out of this neighbour. The entry does not define "judgement task". It holds for every part that keeps the neighbours of the record of 2026-12-17.

### 2026-12-28: the values that the rules let a record name (#236, step 4)

`post hoc`, and written by `claude-opus-5-6` with the results known. Version 3 of the rules (*Consistent and Not informative*) reads some results by a value that the record names: a meaningful size, a threshold for an agreement rate, or a level for a quantity that guards another. This record names none of the three for any part, and this entry adds none. So the readings that the rules give for a record without a value apply:

- *Size.* "The card states no size." A result in which no difference is detected gives no direction.
- *Agreement rate.* It counts against the hypothesis where the source itself reads it as inadequate; otherwise the rules do not read it as a measure of the outcome.
- *Guarding quantity.* It is held to the level that the source itself requires. Where the source names none, the result counts as mixed. The rule under *A benefit* in the entry on the remedy part above, that a gain with a detected loss in later understanding or detection is not a benefit, stays as written.

The measurement rivals of *Occurrence parts* do not apply to the parts of this record. The entry changes the reading of no row.

### 2026-12-29: the elements of each exposure (#236, after step 5)

`post hoc`. The rules (*Consistent and Not informative*, *An exposure with several elements*) ask for this entry before a matrix is labelled under them. The maintainer approved the lists on 2026-12-29 with the [proposal, draft 5](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644381), section 1; its table also says which rows the nearest other reading would treat differently. `claude-opus-5-6` wrote the lists with the results of all sources and the labels of 2026-12-28 known. The session that wrote them labels no row. No field of this record changes, and no row is labelled here.

- **Premise.** 1. measured AI use upstream of the handoff.
- **Mechanism**, both needed. 1. the volume per receiver; 2. the checking time available to that receiver. Both are recorded before outcomes are measured and not inferred from them. A time limit on a whole task is not checking time. Left out: "from duties and schedules", which says how the exposure is recorded; how far a source meets it is a matter of strength. Added: "not inferred from them", from the card.
- **Remedy, AI tools for the receiving role.** 1. an AI tool for the receiving role. As the rules say, an evaluation of its output on a named neighbour measures it. Use that the source does not separate from the use by another role does not.
- **Remedy, AI-written prose that cannot be checked against the artifact**, and **remedy, AI-written representation that can be checked.** 1. the AI-written summary, explanation or comment that the part names.

*The comparison* in 3.2 of the entry of 2026-12-28 stays in force, as the rule *The conditions compared* says. The three remedy parts that have no fields of their own yet (smaller batches, automated tests or checks before handoff, verification returned to the author) get their lists with their other fields, before the first source for one of them is labelled (3.5).
