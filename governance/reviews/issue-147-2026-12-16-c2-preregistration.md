# Issue #147 (C2): retrospective pre-registration for INT-1, INT-2, REQ-1, REQ-2, DES-1 and DES-2 (2026-12-16)

Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147). Rule: `governance/hypothesis-evaluation.md`, *Derived verdicts*, E5 and E6. Author: claude-fable-5-2 (hypothesis-steward role; the role's assigned model is `opus`, and the session that ran the C2 intake continued as steward).

**This record is retrospective.** The author wrote the 26 C2 briefs and read their results before writing these criteria. Each assessed C2 matrix therefore carries `record: retrospective` on its `Pre-registration` line, as the C1 re-derivation did. The criteria below restate each card's statement and its node's *Boundary and comparison* text in the template's fields. They add no condition that the card does not state. They were written before any matrix row, strength or verdict for these six hypotheses, and they are the scope given to the two blind strength raters (E6).

Sources already known when this was written: the 26 sources of the C2 intake (P-2023-04, P-2024-04 to P-2024-07, P-2025-15 to P-2025-21, P-2026-17 to P-2026-30) and two earlier sources that measure structure after adoption (P-2026-02, P-2025-12).

## INT-1

- Written before assessing: retrospective: results already seen.
- Population and setting: organisations, teams or founders that decide which initiatives to admit, where implementation has become cheaper through AI coding assistance and selection rewards activity.
- Exposure or intervention (defined independently of the outcome): a fall in the price or time of implementation, an increase in comparable admissions, and the incentive practice, each established apart from later value.
- Comparator: similar initiative portfolios and budgets under the actual selection practice without the coding assistance.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, fit between user need and admission, or realised value per invested effort, per evaluated initiative over the decision horizon and a later benefit window, with stopped initiatives included. Neighbours: counts of launches, projects, commits or funding events; survival; funding speed; activity mix.
- Prediction: direction and meaningful size: poorer need-to-admission fit or lower realised value per invested effort. The card states no size.
- Falsifier: no meaningful decline in selection quality under increased comparable admissions; more useful experiments at lower cost contradicts the waste reading.
- Competing explanations and what each predicts: unmet demand (more admissions that meet real need); better discovery (admission fit improves); deliberately purchased learning, ALT-3 (more cheap experiments, some of which fail usefully); ALT-5 (an apparent effect follows selection or another change).
- Expected strongest test type: straw in the wind from market or repository proxies; a hoop or better needs admission decisions with justification and later value observed.
- Registered sources already known (IDs): P-2024-05, P-2024-06, P-2024-07, P-2025-18, P-2025-20, P-2025-21, P-2026-23.

## INT-2

- Written before assessing: retrospective: results already seen.
- Population and setting: teams that select initiatives and can adopt explicit problem and value hypotheses, named decision owners and stop criteria.
- Exposure or intervention (defined independently of the outcome): that defined practice.
- Comparator: the actual selection practice, with its decision cost counted.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, value or useful learning per invested effort, decision accuracy against later evidence and time to stop. Neighbours: stated accountability, reported practice, document volume.
- Prediction: direction and meaningful size: more value or useful learning per invested effort. The card states no size.
- Falsifier: no meaningful decision or value gain, slower learning, or costs above the benefit. Extra documentation is not success.
- Competing explanations and what each predicts: ALT-1 (delegation already supplies the function adequately without the practice); selection of teams that already decide well.
- Expected strongest test type: none available without a comparison of the practice with actual selection.
- Registered sources already known (IDs): P-2025-17, P-2025-18.

## REQ-1

- Written before assessing: retrospective: results already seen.
- Population and setting: assigned changes of similar domain and risk whose requirements or specifications are drafted quickly with AI assistance.
- Exposure or intervention (defined independently of the outcome): fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored.
- Comparator: the actual requirements practice on comparable changes.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, semantic errors or semantic rework in the implementation and generated tests per assigned change, from clarification through acceptance and a defined post-release window. Neighbours: rated quality of a draft, perceived alignment, drafting time or cost, detection of ambiguity in a document, self-reported practice.
- Prediction: direction and meaningful size: unresolved assumptions pass into implementation and generated tests and raise semantic rework. The card states no size.
- Falsifier: lower semantic-error or rework rates with clearer assisted specifications; under identified shared mistakes, unchanged escape rates within justified margins weaken the propagation link.
- Competing explanations and what each predicts: improved examples, domain support, scope selection and better baseline checks; ALT-1 (drafts of adequate quality at lower effort).
- Expected strongest test type: straw in the wind from a controlled task; a stronger test needs delivery settings with rework measured.
- Registered sources already known (IDs): P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-19, P-2026-20, P-2026-21, P-2026-22.

## REQ-2

- Written before assessing: retrospective: results already seen.
- Population and setting: assigned changes implemented with AI assistance, where independently grounded examples, acceptance oracles and traceability can be added.
- Exposure or intervention (defined independently of the outcome): the specified independent-check practice: examples or oracles grounded independently of the implementer's and the model's own reading, and traceability.
- Comparator: actual baseline checking, not an intentionally unchecked implementation.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, semantic errors or rework per change, with total effort. Neighbours: hidden-test failures in a task, bug detection by generated tests, reported verification practice, defects linked to pull requests that reference a ticket.
- Prediction: direction and meaningful size: fewer propagated semantic errors at acceptable total effort. The card states no size.
- Falsifier: no meaningful reduction in semantic errors or rework, or greater total burden without a compensating benefit.
- Competing explanations and what each predicts: model improvement over time; task selection (specified work differs from unspecified work); ALT-1 (generation without the practice is already adequate).
- Expected strongest test type: straw in the wind from a controlled task; a stronger test needs the practice compared with actual checking, with effort.
- Registered sources already known (IDs): P-2024-04, P-2025-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22.

## DES-1

- Written before assessing: retrospective: results already seen.
- Population and setting: systems whose implementation becomes faster locally through AI assistance, with inherited architecture and concurrent change controlled.
- Exposure or intervention (defined independently of the outcome): output and structural exposure (coupling, dependencies) measured apart from the later effort endpoint, with a record of whether architectural assessment and ownership changed.
- Comparator: equivalent intended capability and risk under the actual design practice without that exposure.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, later change or maintenance effort for comparable work over a declared horizon. Neighbours: static complexity, smells or warnings; survival or modification of lines; later commits to a file; bug-fix classification of later commits; violations of stated dependency rules.
- Prediction: direction and meaningful size: higher later change or maintenance effort. The card states no size.
- Falsifier: under that exposure, stable or lower later effort with preserved or improved demonstrated capability.
- Competing explanations and what each predicts: purposeful added functionality, architecture simplification, better tools and effective existing boundaries; ALT-1 (no added later cost); ALT-5 (differences follow which work was given to the tool). Static complexity alone measures neither human load nor money-valued debt.
- Expected strongest test type: straw in the wind from repository proxies; a controlled hand-off experiment is a hoop for one feature on one system.
- Registered sources already known (IDs): P-2025-12, P-2025-19, P-2026-02, P-2026-24, P-2026-25, P-2026-26, P-2026-27, P-2026-28, P-2026-29, P-2026-30.

## DES-2

- Written before assessing: retrospective: results already seen.
- Population and setting: teams that can add suitable boundaries, simpler designs, knowledgeable ownership and architectural checks to AI-assisted work.
- Exposure or intervention (defined independently of the outcome): the actual, specified intervention.
- Comparator: equivalent capabilities delivered without it.
- Outcome, unit and horizon; direct measure or neighbouring proxy: direct, later change, maintenance or recovery burden at an agreed horizon, with the total cost of the intervention. Neighbours: immediate patch acceptance, scope of edits, truth of written rules about the code.
- Prediction: direction and meaningful size: lower later burden without erasing useful gains. The card states no size.
- Falsifier: no meaningful later improvement, or a total cost above the benefit at the agreed horizon. Design-document volume is not success.
- Competing explanations and what each predicts: ALT-1 (existing capability already keeps later burden down); model improvement; task selection.
- Expected strongest test type: none available without later burden measured under the intervention.
- Registered sources already known (IDs): P-2026-26, P-2026-29, P-2026-30.

## Post hoc changes

- None to a criterion. The whole record is retrospective, which is the disclosure E5 asks for; no population, exposure, comparator, outcome, prediction or falsifier was changed after a matrix row was written.
- 2026-12-16: the expected test type for DES-1 named a controlled hand-off experiment as a hoop. The assessment reads Borg et al. (P-2025-19) as a straw in the wind, after its results were seen, because the study had power for large effects only on a system too small for architectural effects. This changes an expectation, not a criterion; DES-1 is `Open` and carries no assessment grade.
- 2026-12-16: two sources were added to the known lists after the first independent review: P-2026-01 (INT-1) and P-2025-04 (DES-1).
- 2026-12-29 (#236, step 5), `post hoc`, written by `claude-opus-5-6` with the results of the eleven sources known and before a row of REQ-1 is labelled again: what this record says of the things that *Consistent and Not informative* reads from a record. It holds for REQ-1 only.
  - *Values.* The record names no meaningful size ("The card states no size."), no threshold for an agreement rate and no level for a quantity that guards another. This entry adds none, so the readings that the rules give for a record without a value apply.
  - *Rivals.* The field on the competing explanations names "improved examples, domain support, scope selection and better baseline checks" without an ID and without what each predicts, although the field asks for it. A prediction written now would be written with the results known, so this entry adds none. The labelling record says for which rows this mattered.
  - *Neighbours.* The field names five and does not say for each which result is in the predicted direction. This entry does not add it, for the same reason.
- 2026-12-29 (#236, after step 5), `post hoc`, written by `claude-opus-5-6` with the results of the eleven sources and the labels of the same day known: the elements of the exposure of REQ-1, as the rules (*Consistent and Not informative*, *An exposure with several elements*) ask. The maintainer approved the list that day with the [proposal, draft 5](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8185644381), section 1; its table also says which rows the nearest other reading would treat differently. The session that wrote it labels no row. It holds for REQ-1 only; the other hypotheses of this record get their lists before their rows are labelled again.
  - *Elements, all needed.* 1. requirements or specifications drafted quickly with AI assistance; 2. intent or domain assumptions left unresolved; 3. the mistaken assumptions identified independently, before downstream failures are scored.
  - *How they are read.* A draft written by a model counts as drafted quickly; its time need not be measured. A gap in a draft that the source itself reports as one and that is found by comparing it with an independent statement of what was wanted counts as a mistaken assumption. A source that scores no downstream failure meets "before". Both labellers of 2026-12-29 read P-2025-16 so.
  - *Added from outside the exposure field.* "requirements or specifications" and "with AI assistance", from the population field.
