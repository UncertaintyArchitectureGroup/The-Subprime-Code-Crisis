# SDLC hypothesis and outcome evaluation

This guide explains how to test a claim about AI and software delivery: state the
idea, consider other explanations, compare it with the evidence and say what
remains unknown. A **node** means a part of the software development lifecycle
(SDLC), such as coding, review or operation.

Follow this guide when adding or materially changing a hypothesis about a delivery
activity, a claim that AI improves it, or a proposed control. It is a mandatory
extension of [AGENTS](../AGENTS.md#sdlc-hypotheses-and-complete-node-outcomes). Its
[comparison method](#compare-explanations) also implements the
[canonical comparison rule](../AGENTS.md#competing-explanations-and-diagnostic-evidence)
for relevant source assessments/searches. It runs inside the existing source and
governance procedures, not as a new source flow.
The [hypothesis register](../report/appendices/mechanism-hypotheses.md) owns the
research content. It is generated (#181) from one folder per hypothesis under
[`research/hypotheses/`](../research/hypotheses/README.md): edit the card,
statement or matrix file there and run `python3 tools/hypothesis_register.py build`;
the validator reports a register that does not match its cards; [live master plan #143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143)
(successor to #84, now historical) records the order of work. This is a method for testing the thesis and proposed
controls; adopting the method does not establish that either is correct.

## Start with a thesis and a discriminating question

Start with the explanation in ordinary words. Then split it into claims that
could receive different answers. Faster coding, different rates of improvement
across delivery activities, lost team understanding, checking and maintenance
obligations that remain unresolved, and higher total cost are separate claims.
Evidence for one does not establish the rest.

For each hypothesis, say who and what it concerns, what condition or change is
being tested, what it is compared with, what result it predicts and over what
period. Give plausible other explanations and results that would weaken the
hypothesis. Preserve existing IDs and links when revising the register. If an
earlier hypothesis is renamed or replaced, record where it went and why. A clear
thesis can make a strong argument while saying where it applies and which links
have yet to be measured.

## Compare explanations

Ask **“What else could produce this result, and what evidence would tell the
explanations apart?”** The register's
[ALT questions](../report/appendices/mechanism-hypotheses.md#competing-explanations)
help identify the strongest relevant alternatives. They cover different parts of
the argument and can sometimes be true together. They are a starting list, not
every possible explanation. `H0` is simply the ID of our main thesis; it is not the
statistical term “null hypothesis.”

Some ALT questions challenge the proposed mismatch or its persistence. Others
ask whether the work, measurement or user demand explains a particular result.
Two questions concern the decision to act: whether benefits exceed all costs
(ALT-6a), and whether a specified remedy adds enough benefit to justify its extra
costs (ALT-6b). Those two answers do not decide whether every individual harm
occurred. Keep the comparison in the existing source brief, register or task's
review record, using the [comparison template](templates.md#source-hypothesis-comparison).

1. **Choose the relevant questions.** For every source in the selected scope,
   identify the exact claim, delivery activity and relevant hypothesis/ALT IDs.
   Record who was studied, the condition or change, the comparison, the outcomes
   and the period measured. Explain why any important comparison does not apply.
   Say which explanations compete for the same result, which can coexist and
   which address different questions: coding speed, mismatch, duration, harm or
   value.
2. **Say what each explanation predicts.** Record the expected result and what
   would weaken that explanation. Describe evidence that could tell them apart:
   which way the result should change, how large a change would matter and over
   what period. Set those margins before testing; disclose choices made after
   seeing results. Distinguish “the proposed cause was absent” from “the proposed
   cause was present but the predicted harm did not follow.” Successful adaptation
   under the stated conditions can challenge a prediction of harm.
3. **Compare predictions with the original finding.** Give the exact source
   location, measure and unit, direction and size of the result, scope and
   uncertainty. Explain whether it supports, weakens or contradicts an account
   within that scope, or cannot tell the accounts apart. Say whether a missing
   answer comes from no measurement, an imprecise estimate or a study of a
   different question. A precise result can weaken a prediction of a meaningful
   effect. A statistically nonsignificant result alone does not show that two
   outcomes are equivalent. A result that fits several explanations may favor
   one if that explanation predicts its pattern more specifically. Explain why,
   and retain the study's design limits. Fitting the same result is not enough;
   do not invent probabilities or likelihood ratios to manufacture a distinction.
4. **Check other causes and all relevant outcomes.** Keep limits due to who chose
   the tool, which tasks they did, other simultaneous changes, measurement and
   the settings to which results can apply. Check for shared data, versions or
   analyses before counting evidence as independent. Use the full inventory below,
   including Review quality (such as fit, assumptions and security) and the team's
   ability to understand and take care of the system. Assess overall benefit
   (ALT-6a) separately from the added value of
   the specified remedy (ALT-6b). Benefits and harms can coexist; an overall gain
   cannot hide a loss in a critical outcome. An unchanged process that already
   works well can weaken the need for a remedy without disproving every proposed
   cause of harm.
5. **Record what follows and what is still needed.** Link the comparison to the
   hypothesis and the record of where the source is used. State unresolved
   outcomes and name the issue responsible for the next comparison or search.
   Source review checks the original finding; integration audit checks every
   material use; independent review looks for omitted alternatives and claims
   that the evidence tells them apart when it does not. These descriptions of
   support are not new source statuses or replacements for the hypothesis verdicts
   below. During a search (Flow E), judgments remain provisional. Before searching,
   record the question that could separate explanations and the search's scope
   and stopping point. Include evidence favorable to alternatives and against
   the proposed remedy.

**Example of the reasoning, not a study result:** if coding activity grows more
than releases, both a delivery constraint and a change in the type of work may
fit that pattern. The difference between the counts alone cannot decide which
explanation is better. The comparison must say what additional observation would
help, such as evidence about the work being done or the suspected constraint.

**Applying the method:** [#109](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/109)
introduced the method. [#110](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110)
owns its application to the nine accepted evidence entries, and
[#111](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/111)
owns the limited search for evidence that can tell explanations apart. Adopting
the method did not compare the older source cards or change their status. Actual
changes to a source or its material use still trigger the applicable Flow A–D.

## Inventory the whole node

Use the [node assessment template](templates.md#sdlc-node-assessment) for Intent,
requirements, design, code, review, test, integration, deployment and operation.
Include the post-operation boundaries of realized user outcomes and business
economics, with feedback to Intent. The categories may overlap or recur; they are
not mandatory sequential departments or an instruction to equalize staffing.

List what the previous process actually contributed, including every function
or result that materially matters:

- product or technical output and assurance;
- decisions, constraints and acceptance criteria;
- team understanding, learning and knowledge transfer;
- responsibility, decision rights and competent ownership;
- coordination, handoff and dependencies;
- feedback, correction and future ability to change or recover the system.

The list helps check for omissions. It does not assume that every team or part of
the old process performed all these functions well. Add results that matter in the
particular setting and explain exclusions. Separate what the process was meant
to do from what evidence shows it did: demonstrated, weak, absent or unmeasured.
These descriptions are not new source statuses. Include existing automation,
known defects and costs; compare AI with the real previous process.

Describe what the intervention adds, removes or moves. If another node, person,
tool or procedure supplies the function, name that mechanism, owner and cost.
Do not count displaced work as eliminated or count the same benefit twice.

## Compare outcomes, including unknowns

For every result that materially matters, say how it is measured, whether the
measure is direct or an indirect indicator, its unit or denominator, what it is
compared with and for how long. Record the evidence and uncertainty. Keep benefits,
losses, work shifted to someone else and missing measurements separate. Time spent
working differs from time spent waiting. Completing a task, shipping a change,
helping a user and earning a business return are also different results.

A source does not need to measure the entire inventory. Its brief states which
outcomes it measures and which remain outside its scope. The node synthesis then
shows the combined coverage and gaps. Missing measurement establishes neither
preservation nor deterioration. A result about one outcome remains useful as a
bounded result, even when no overall verdict is possible.

Before calling a change an overall improvement, say how that judgment will be
made, which critical outcomes must meet a minimum standard, what tradeoffs are
acceptable and who decides. Include effects on users and the wider system. Every
metric need not improve. A new tool or practice can replace an old one when it
demonstrably performs the needed function; keeping the same manual steps,
document count or staffing level is not the goal. A critical loss needs an
explicit remedy or decision and must not disappear inside an average score.
Justify acceptable margins for the setting; this method sets no universal number.

Assess the path to useful user outcomes and sustainable economics. Preserve service
quality, reduced user burden, avoided harm and useful learning as possible benefits;
an experiment that correctly stops unnecessary work can succeed without a release.
Separate realized user benefit, competitive advantage and ROI. Specify how benefits
and lifecycle costs connect in the given setting, including delayed maintenance,
support, failure and opportunity costs, rather than assuming those concepts coincide.

### Review has two gates

**Quality:** challenge assumptions, identify defects and assess fit, security,
maintainability and risk.

**Ownership:** the team knowingly takes responsibility and acquires or demonstrates
enough shared understanding to explain consequential behavior, diagnose failures,
make changes and contain or recover the system. Include knowledge transfer beyond
the original producer and the distribution of competent ownership.

Approval clicks, assigned names and generated explanations do not alone demonstrate
that capability. Possible observations include explanation of held-out behavior,
diagnosis/change/recovery tasks and dependence on a single author or preferred tool.
These are candidate measurements to justify in context, not universal mandatory
production gates. AI assistance can supply an effective replacement for manual
line inspection; the comparison concerns outcomes and total burden.

For example, faster merge and better defect detection with unmeasured understanding
support those two bounded gains. They do not yet establish improvement across the
whole Review node. Likewise, less manual reading is not evidence of lost ownership
when the proposed substitute demonstrably supplies it.

## Test harms and remedies symmetrically

State an adverse prediction and a separate intervention prediction. Define exposure
and intervention independently of the outcome: do not infer overload from a queue
and then use that queue as confirmation, or define lost ownership by the recovery
failure that is supposed to test it.

Specify the comparator, meaningful effect and quality/capability margins before
evaluating the result. For retrospective synthesis, say what was specified before
the search and what was learned afterward; do not claim preregistration after
seeing the findings. A nonsignificant difference does not establish equivalence.

Distinguish absence of the trigger, successful adaptation, disconfirmation under
the trigger and net benefit. Successful unchanged practice limits a claim that
rebalancing is necessary. A prespecified remedy that adds cost without sufficient
benefit weakens that remedy; do not rescue it by redefining "proper rebalancing"
afterward. An adverse local result does not demonstrate industry-wide prevalence.

## Judge evidence by fit and independence

Triangulation means that independent evidence families with **different sources
of bias** converge on the same scoped claim or on complementary links in its
stated mechanism. Different designs or data types supply that difference: for
example a quasi-experiment on platform telemetry and a randomised or laboratory
experiment, or a quantitative study and a qualitative study of the mechanism.
A macro/micro pair ("macro": a broader delivery population or organisational
system; "micro": the local task, team behaviour or mechanism) is one example of
such a difference, not the criterion. Record the actual unit and design: sample
size alone does not determine either category or its strength. For a matrix
under [derived verdicts](#derived-verdicts), rule E2 below makes this checkable.

Before assigning a triangulated verdict:

1. Map each result to the exact hypothesis, outcome and scope it bears on.
2. Assess methods, selection, comparator, uncertainty and plausible alternatives.
3. Check independence of underlying data/analysis. Versions, summaries, the same
   dataset reused, and the author's own essays are not independent replications.
4. Search for relevant positive, null, contradictory and successful-adaptation
   evidence, including evidence against the proposed remedy.
5. Explain what remains unsupported and what observation would change the verdict.

Two independent, relevant empirical evidence families with convergent results can
justify **Plausible — triangulated** when methodological adequacy, metric fit and
material contrary evidence have been addressed. Under derived verdicts each of
those families needs a `Supports` row of strength `Moderate` or `Strong`; a
`Moderate` and a `Weak` family do not triangulate. A macro/micro pair is one route,
not a rigid quota. Convergence on separate links does not itself identify the full
causal chain. A serious unresolved contradiction requires a narrower or mixed
verdict. Institution reputation and source counts do not substitute for this work.

A single rigorous study can support its own bounded finding. Do not downgrade that
finding solely because no macro/micro pair exists, or require a census of the
industry before a clearly labeled systems hypothesis can be investigated.

### Hypothesis verdict vocabulary

| Verdict | Meaning |
| --- | --- |
| **Open** | The scoped proposition has not been adequately assessed or material evidence is missing. |
| **Provisional support** | Relevant evidence supports part of the proposition; important gaps remain. |
| **Plausible — triangulated** | Independent, scope-compatible empirical families converge under the assessment above; the broader mechanism remains an inference where not directly identified. |
| **Supported within scope** | Evidence adequately establishes the stated bounded proposition, with design, uncertainty and limits explicit. This may describe one rigorous study's finding. |
| **Mixed / context-dependent** | Relevant results differ, conditions matter materially or the balance cannot be resolved at the proposed scope. |
| **Weakened / rejected within scope** | Relevant observations materially weaken or contradict the stated proposition within the tested setting. |

### Direction and certainty

Each verdict is also read as a direction and a certainty, so that a reader sees
why a verdict is weak (#163, M5). The approach is adapted from GRADE: certainty
is separate from direction, starts from the study design, and is lowered for
named reasons. **M5 is applied additively here.** Issue #163 M5 reads "split
the verdict" and makes `Triangulated` a flag. In this application the six
verdicts above stay the canonical label used by the matrix, the status rules and
the node output, and `Plausible — triangulated` stays a verdict as well as the
flag; the assessment line below carries the split next to every matrix.
Retiring the six-verdict label, or `Plausible — triangulated` as a verdict,
awaits a maintainer decision.

- **Direction** follows the verdict: `Provisional support`, `Plausible —
  triangulated` and `Supported within scope` carry `Supports`; `Mixed /
  context-dependent` carries `Mixed`; `Weakened / rejected within scope` carries
  `Against`; `Open` carries `Open`.
- **Start.** Certainty starts from the best design among the rows that carry
  the direction (for `Mixed`, among all rows that bear on the hypothesis):
  randomised comparison `High`; quasi-experimental comparison `Moderate`;
  observational with controls `Low`; descriptive, survey, case study or grey
  literature without a stated design `Very low`. Few organisation-level
  randomised studies exist here, so most assessments start at `Moderate` or
  below. An [occurrence part](#occurrence-parts) starts as its rule 7 sets.
- **Downgrades.** Certainty is lowered from the start for one or more of five
  named reasons: `risk of bias` (selection, confounding, pre-trends),
  `inconsistency` (results that disagree without explanation), `indirectness`
  (a proxy or neighbouring outcome, population or setting), `imprecision` (wide
  or unreported uncertainty) and `publication bias` (missing or selectively
  reported results). Each named reason lowers certainty by one level, or by
  two when it is very serious, and the levels add up: two reasons lower it by
  at least two levels. A concern that is not serious on its own is not named
  and lowers nothing. The rationale states the levels taken for each reason. A
  bias that runs against the claim lowers nothing. Certainty stops at `Very
  low`: when the floor is reached, further reasons are still listed, so an
  assessment that starts at `Very low` may name reasons and keep that level.
- **No upgrades.** This repository does not raise certainty above the start;
  GRADE's upgrade reasons (large effect, dose-response, opposing confounding)
  may be named in the rationale but do not change the level.
- **Triangulated** is a flag, `yes` or `no`. `yes` means the triangulation
  assessment under [Judge evidence by fit and independence](#judge-evidence-by-fit-and-independence)
  is met. It needs direction `Supports` and `Supports` rows from at least two
  independence families. The `Plausible — triangulated` verdict always carries
  `yes`; `Supported within scope` may carry either value; every other assessed verdict
  carries `no`. Meeting the two-family count alone does not set `yes`.
- `Supported within scope` needs certainty `High` or `Moderate`. An `Open`
  verdict has no certainty: it is `Not assessed`, except a derived `Open` from
  material contrary rows at `Very low` certainty ([derived verdicts](#derived-verdicts)).

Certainty is a grading of the existing verdict from its recorded rationale. Adding
it does not change the verdict, and a certainty that seems to conflict with the
verdict is raised for the owning cluster rather than resolved by editing either.

Record the rationale, source IDs/versions, outcome coverage, counterevidence and
date next to the verdict. These are claim-level assessments, not probabilities or
a compulsory ladder. They do not replace claim classes, `Evidence review`,
`Integration audit`, `Last verified` or independent-review outcomes. No existing
hypothesis receives a new verdict merely because this method was adopted.

### Evidence matrix

Every hypothesis card in the [register](../report/appendices/mechanism-hypotheses.md)
carries an evidence matrix. It makes the verdict inspectable. It does not
replace the rationale next to the verdict. Use the
[matrix template](templates.md#hypothesis-evidence-matrix). A label line names
the hypothesis ID and repeats its current verdict. A table with exactly these
columns follows it: `Source`, `Direction`, `Strength`, `Independence family`.
Write one row per source: a Source ID appears at most once in a matrix.

- **Source:** one registered Source ID from `evidence/SOURCES.md`.
- **Direction:** `Supports`, `Weakens`, `Contradicts` or `Cannot distinguish`,
  as in the [comparison method](#compare-explanations). A re-labelled matrix
  uses `Consistent` and `Not informative` in place of `Cannot distinguish`
  ([below](#consistent-and-not-informative)).
- **Strength:** `Strong`, `Moderate` or `Weak`, judged from design, fit and
  uncertainty for this hypothesis, and derived from the
  [source strength rubric](#source-strength-rubric) for every row added or
  changed after 2026-11-30 (for an occurrence row, rule 6 of
  [Occurrence parts](#occurrence-parts)).
- **Independence family:** a short lowercase hyphenated label. Rows that share
  data, analysis, a version line or the author's own essays share one label.

**Assessment line.** The first non-blank line after the matrix table is its
assessment line, in exactly this form:
`**Assessment —** direction: Supports · certainty: Low · start: Moderate · downgrades: indirectness · triangulated: no`.
`downgrades` is `none` when certainty equals the start, and otherwise names at
least one of the five reasons. An `Open` matrix has exactly
`**Assessment —** direction: Open · certainty: Not assessed`, except the graded
derived `Open` described under [derived verdicts](#derived-verdicts).

**Summary of findings.** Each cluster keeps one summary of findings table in the
register, under a heading that names no hypothesis ID, with one row per matrix
([template](templates.md#summary-of-findings)). Its `Hypothesis` cell is the
label's ID, with the part in parentheses for a split verdict. Its `Verdict`,
`Direction`, `Certainty`, `Downgrades` and `Triangulated` cells repeat the
matrix label and assessment line (`—` for downgrades and the flag of an `Open`
row), and `Supporting families` is the number of distinct independence families
among its `Supports` rows. A change that adds a matrix adds its row. An
[occurrence part](#occurrence-parts) has its row in a separate table headed
"Occurrence, not cause".

The verdict in the label must be the card's current verdict, from the table
above. A `Plausible — triangulated` verdict needs `Supports` rows from at least
two distinct independence families. `Supported within scope` is not held to the
two-family rule, because one rigorous study can support its own bounded finding.

**One matrix per hypothesis, or one per part of a split verdict.** A card whose
heading names several hypothesis IDs carries one matrix for each ID. A hypothesis
has one matrix. When the card gives one hypothesis different verdicts for
different parts, as H0-B does today, it carries one matrix for each part instead.
Each such label names the part in parentheses after the ID and gives that part's
canonical verdict, for example
`**Evidence matrix — H0-B (attenuation premise) — verdict: Provisional support**`
and `**Evidence matrix — H0-B (capacity mechanism) — verdict: Open**`. Do not
mix a matrix without a part and a matrix with a part for the same ID, and do not
repeat a part.

**Application.** Adopting this rule reassesses nothing and does not add matrices
by itself. Cards that exist at adoption receive their matrices through their
owning research cluster issue in the live plan
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143):

| Cards | Owner |
| --- | --- |
| COD, REV, TST | [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) |
| INT, REQ, DES | [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147) (C2) |
| INTG, DEP, OPS | [#148](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/148) (C3) |
| VAL, ECO; H0-A to H0-R; the cross-cutting MKT, HUM, DEBT and BAL cards and the ALT competing explanations | [#149](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/149) (C4), unless #143 assigns a card to an earlier cluster |

Until then, an existing card without a matrix is pending application, not a
defect. From adoption on:

- Any assignment of, or change to, a verdict other than `Open` needs a matrix
  for that hypothesis, or for that part of a split verdict, in the same change.
  This covers all five verdicts other than `Open` in the table above, and
  includes retaining such a verdict in a dated successor assessment.
- A change from any other verdict to `Open` also needs a matrix in the same
  change, so that the rows that no longer carry the earlier verdict can be
  inspected. Keeping `Open` on a card that is already `Open` does not by itself
  need one; that card receives its matrix through its owner above.
- A `Plausible — triangulated` verdict without a matrix is invalid.

**What the validator checks.** The repository validator checks every matrix
that is present: registered Source IDs, no repeated Source ID, the allowed
values, one matrix per hypothesis or part, and the two-family rule. For the
assessment line it checks the form and vocabulary, that the direction follows
the verdict, that certainty is not above the start, that a lower certainty names
a downgrade and an equal one names none (except at the `Very low` floor), that
the levels lowered lie between the number of reasons (capped at the levels
available above `Very low`) and twice that number, that `Supported within scope` is at
least `Moderate`, and that the triangulated flag meets the two-family count, is
`yes` for `Plausible — triangulated` and is `no` for verdicts other than that
and `Supported within scope`. It checks that every matrix has exactly
one summary of findings row and that the row repeats the label, the assessment
and the number of supporting families. It also
rejects a card in which any paragraph, list item or table row names
`Plausible — triangulated` (with an em dash, en dash or hyphen, in any letter
case) for a hypothesis ID that has no matrix labelled with that verdict in the
same card. A card is the text from a heading that names a hypothesis ID to the
next heading of any level. The hypothesis ID forms are those of the register:
`H0` and `H1` to `H5`; `H0-A` to `H0-R`; two or more capitals, a hyphen and
digits, such as `COD-1`, `INTG-2` or `ALT-6`; and that form with a lower-case
suffix, such as `ALT-6a`, which belongs to the card of its base ID (`ALT-6`).
An en-dash range in a heading, such as `H1–H5`, names every ID in it.
Evidence entries (`E-NBER`, `E-PENG`), Source IDs (`P-2026-01`), comparisons
(`C1`) and questions (`Q1`) are not hypothesis IDs, so their sections are not
cards. Matrix labels use the same forms and the same rule: a matrix labelled
`H0` belongs under the H0 heading, and one labelled `ALT-6a` or
`ALT-6 (ALT-6a)` under the ALT-6 heading. The ID a mention refers to is the
card ID, or its suffixed sub-hypothesis, named in the sentence with the
verdict; if that sentence names none, every such ID named in the paragraph or
item; if it names none, every ID in the card heading. A matrix for one part of
a split verdict counts for its ID, and also for the part when the part is a
suffixed ID such as `ALT-6 (ALT-6a)`. Its limits are pinned by a test: a
negated mention inside a card ("no `Plausible — triangulated` verdict") also
fails, so write such text outside the cards or add the matrix; text under a
heading that names no hypothesis ID is not checked, including a sub-heading
inside a card and the H1–H5 table under *Hypotheses and distinguishing
observations*; a verdict not written as those words is not detected; a colon
ends a sentence, so in "COD-1: Open. COD-2: Plausible — triangulated." the
mention is attributed to every ID in the paragraph (this fails closed); and an
ID named only for contrast in the verdict sentence ("Unlike COD-2, the first
hypothesis is …") takes the mention, so write the verdict with its own ID. It
does not compare the change with its base, so it cannot tell whether a verdict
was assigned or changed without a matrix.
The author and independent review check that rule against the diff. The
validator also cannot check that the label matches the prose verdict, or that
the strength, family, start, downgrade and triangulation judgments are sound;
independent review checks those. Three further limits: it does not check that a
summary of findings table sits under a heading without a hypothesis ID; it
accepts any text in the `Test type` cell; and it accepts direction `Supports`
on a matrix with no `Supports` row. Independent review checks these too.

### Consistent and Not informative

A matrix may be **re-labelled** (#236): `Cannot distinguish` is then replaced,
row by row, by one of two values, and a `Reason` column says why. The columns of
a re-labelled matrix are exactly `Source`, `Direction`, `Reason`, `Strength`,
`Independence family` ([template](templates.md#re-labelled-evidence-matrix)).

- `Consistent`: the source reports a result in the direction the hypothesis
  predicts, on the pre-registered outcome or on a neighbour named in the
  pre-registration record, in a setting inside the hypothesis's population, and
  the source measures the exposure named in the pre-registration record; and
  the row is not `Supports` because at least one named reason blocks it. The
  `Reason` cell names every blocking reason, separated by commas: the ID of
  each rival that predicts the same result (for example `ALT-3, ALT-5`), and
  `neighbour` when the measure is a neighbour of the outcome.
- `Not informative`: the source bears on the topic but gives no result on which
  the hypothesis and its rivals can be compared. The `Reason` cell gives
  exactly one code: `no-measure` (no measure of the outcome or of a named
  neighbour); `no-exposure` (the pre-registered exposure is absent or not
  measured); `null-imprecise` (no difference detected, and the result is not
  precise enough to exclude the pre-registered meaningful size, or no size was
  registered); `mixed-results` (results on the outcome or its named neighbours
  point in different directions; the card names each); `other-part` (the result
  concerns another part of the card); `outside-population` (a favourable result
  from a setting outside the registered population, or from one that the brief
  does not place; in an occurrence matrix, as rule 5 of *Occurrence parts*
  defines it). When more than one code fits, the first in this order applies:
  `no-measure`, `no-exposure`, `other-part`, `mixed-results`, `null-imprecise`,
  `outside-population` (an occurrence matrix has one exception, in rule 5 of
  *Occurrence parts*). A row whose code is not `null-imprecise` is not in the
  `null` count of the coherence line, even where its result is also a
  non-detection.
- **A level without a comparison.** `no-measure` also covers a level reported
  at one time only, with no earlier period, no comparison group, no reference
  measured on the same items and no registered threshold. Whether people
  accepted or resolved a tool's own output is not such a reference. An
  agreement rate is favourable only against a threshold the record names;
  without one it is against where the source itself reads it as inadequate, and
  otherwise `no-measure`.
- **Mixed, pooled and two-part results.** `mixed-results` needs two results,
  each with its own comparison, that point in different directions. A null
  precise enough to exclude the registered size counts as against; any other
  non-detection is not a direction. A pooled estimate against the prediction
  sets aside a favourable subgroup result. A favourable pooled estimate never
  sets aside a subgroup result against the prediction that the source detects:
  the row is `mixed-results` and the card names both. A main effect in a model
  with an interaction is not a pooled estimate. A favourable result that would
  leave a row `Not informative` on its own does not make the row
  `mixed-results`. A neighbour that names two quantities (one a gain, one
  guarding the outcome) is one result: it is favourable only if the guarding
  quantity is not worse than the level the record names or, where it names
  none, than the level the source itself requires; it is against if it is worse
  than that level; and where neither names a level it is `mixed-results`.
  Wherever the direction or the code of a row rests on a subgroup result,
  favourable or contrary, the card gives the number of subgroups examined and
  whether the source corrected for it, or says that the brief does not record
  this.
- **Nulls and results against the prediction.** A null result precise enough to
  exclude the pre-registered meaningful size is `Weakens`. A result in the
  direction against the prediction, on the outcome or a named neighbour, is
  `Weakens` or `Contradicts` at its rubric strength; it is not
  `Not informative` merely because a rival could explain it. A favourable
  result that a rival also predicts counts for nothing, and an unfavourable one
  counts as contrary evidence: the treatment is deliberately stricter on
  favourable results. A result against the prediction counts where the source
  measures the pre-registered exposure and, for a difference between
  conditions, they differ in it; it is then read under the rules for nulls
  above. How well the exposure is measured is a matter of strength, not of this
  test; for a remedy, an evaluation of its output on a neighbour the record
  names measures it. Where the exposure is absent or not measured the row is
  `Not informative` (`no-exposure`) whatever its result. The card lists by
  Source ID every such row whose result goes against the prediction, and says
  where a source found the exposure absent. A result against the prediction
  from a setting outside the registered population, or from one that the brief
  does not place, keeps its rubric strength; in a causal matrix the rubric's
  fit item accounts for the population, and in an occurrence matrix rule 5 of
  *Occurrence parts* says which settings count.
- **Detections and non-detections.** A test or an interval for the contrast
  decides whether a result is a detection, at 5% or at the source's stated
  level where that is stricter, after the source's own correction for multiple
  tests. A tested result that does not exclude no difference is a
  non-detection, whether the estimate is favourable or not; so is a result that
  the source reports as no difference without printing the test. Overlap of two
  group intervals is not by itself a test. Where the source reports neither,
  the point estimate gives the direction, for either sign; a favourable one
  that stands as `Supports` always names `imprecision`. Where any analysis of a
  contrast is tested, an untested figure for the same contrast does not count
  in the favourable direction. A favourable result that the source calls
  negligible is not a direction. Analyses of the same outcome over the same
  change of condition are analyses of one contrast even where their models or
  controls differ. Where tested analyses of one contrast disagree, a favourable
  result counts only if all of them detect it and an unfavourable one counts if
  any does, and the row takes the checklist marks of the analysis that detects
  it.
- **A size, threshold or level named late.** A size, threshold or level that a
  record names after a result it applies to was known counts only where it
  makes the reading of that result less favourable to the hypothesis than the
  reading without it. Without it, a non-detection is `Not informative`
  (`null-imprecise`), as the definition of that code says; an agreement rate
  has no threshold; and a guarding quantity is held to the level the source
  itself requires.
- **One reading for every row.** The test "does the source measure the
  pre-registered exposure" is applied the same way to every row of a matrix,
  whatever its result.
- **An exposure with several elements.** Before a matrix is labelled, a dated
  entry of its pre-registration record lists the elements of the exposure,
  numbered, in the words of the record's fields, and says where one of several
  is enough. A requirement that the cause be established before, or apart from,
  the outcome is an element. The entry names every other word of the exposure
  field that it leaves out, and why; how far a source meets such a word is a
  matter of strength. A source measures the exposure when it measures every
  element that does not belong to a set of which one is enough, and at least
  one element of each such set, whatever its result. The entry is written by a
  session that labels no row of the matrix, is marked `post hoc` where results
  are known, and is approved by the maintainer; the request shows by Source ID
  which rows this list and the nearest other reading would treat differently. A
  later change to the list is a rule change for that matrix. The card names the
  missing element of each `no-exposure` row whose source measures some of them,
  and the gap map names it as the observation to look for.
- **The conditions compared.** A difference between two conditions gives a
  direction only where they differ in the registered exposure: one has it and
  the other does not, or one has more of it. Where the exposure has several
  elements, the conditions differ where they differ in at least one. The source
  measures every element in the condition that has the exposure, or more of it;
  the other condition may lack an element without the source measuring it
  there. Which condition has the exposure, or more of it, is read from the
  source's measure of it for the conditions as the source splits them. A
  condition in which that measure shows none has none; use that the measure
  does not observe is a matter of strength. Where the measure shows both alike,
  or is reported for neither, the difference gives no direction, and a row left
  without a result for this reason is `no-exposure`. A dated entry of the
  record, approved by the maintainer before the matrix is labelled, may say how
  such a difference is read. A new entry of this kind treats a difference for
  and against the hypothesis the same way. *The comparison* in 3.2 of the HUM-3
  entry of 2026-12-28, approved before this rule, stays in force. A result read
  against a threshold, a reference on the same items or a level that the source
  requires needs the exposure only in what is evaluated. That something else
  changed at the same time is a matter of strength and, for a favourable
  result, of the rivals. Neither this item nor the one above applies to an
  occurrence matrix: rule 5 of *Occurrence parts* gives its test.
- `Consistent` is not a weaker `Supports`. For every rule that derives a
  verdict, a certainty, the triangulated flag or the number of supporting
  families, `Consistent` and `Not informative` rows count for nothing.
- `Reason` is `—` on `Supports`, `Weakens` and `Contradicts` rows.
- `Cannot distinguish` stays valid in a matrix that has not been re-labelled. A
  matrix does not mix it with the new values.
- A re-labelled matrix carries `derived: yes` and a `Pre-registration` line
  (E5) even when it is `Open`, and the line discloses under `post hoc` any
  neighbour that was listed after the results were known.

**How a row leaves `Consistent`.** Only when each blocking reason is removed by
evidence the brief records: for a rival, a result that the rival does not
predict; for `neighbour`, a measure of the outcome itself; for a measurement
rival of an occurrence row, the evidence that rule 5 of *Occurrence parts*
names. The gap map names that observation for each reason.

**Re-labelling an existing matrix.** Two raters on two models, neither of which
authored the rows, each assign direction and reason from the brief and the
pre-registration record, without seeing each other's table or the author's (the
`strength-rater` role, with the labelling task the calling session gives). They
label every row of the matrix, including rows that already read `Supports`,
`Weakens` or `Contradicts`, from copies of the briefs and the record prepared
as *After a rule change* says. The task text given to each labeller is filed
with the record. It does not put a field of the pre-registration record, a
rival or what a rival predicts into other words: it quotes them word for word,
or names the field and has the labeller quote it. A change from
`Cannot distinguish` to `Consistent` or `Not informative` alone does not
trigger a strength rating under E6. Where the raters differ, `Not informative`
prevails over `Consistent`, and any contrary label (`Weakens`, `Contradicts`)
prevails over both, and each of these prevails over `Supports`, until the
independent reviewer or the maintainer resolves it;
`python3 tools/rating_compare.py <A> <B> --direction` reports the disagreements
and the prevailing label. If re-labelling yields `Supports`, `Weakens` or
`Contradicts` for a row, that row is a reassessment under E1 to E6, not a
re-labelling, and the verdict may move in either direction. The record under
`governance/reviews/` holds both tables, each resolution and the agreement
rate, overall and separately for rows whose results favour and do not favour
the hypothesis. For an occurrence row that reports the direct measure, the
record says for each measurement rival whether it applies and whether the brief
records evidence that removes it, with the locator. A labeller who gives
`outside-population` in a causal matrix quotes the brief's description of the
setting and names the condition of the registered population that it does not
meet or does not state. The record says what the labellers could see of earlier
judgments.

**What a brief leaves out.** Before any row of a matrix is labelled, a session
that has seen no label of the matrix and wrote none of its rows looks in the
original of every source that is to have a row in it, figures and appendices
included, for results on the outcome, the named neighbours and the exposure
that the brief does not record, whichever way they point. It records for each
source what was opened and searched and what was found, or that it could not be
opened; such a source is labelled from its brief and the record names the
limit. It names any data or code that the source links and says whether that
was opened. What is found goes into the brief first. A figure that the
repository calculates from released data is recorded in the brief as a derived
calculation, with every count that was tried, and gives no row a direction. In
a matrix already labelled, a row whose source's brief changes in what it
records on the outcome, a neighbour or the exposure is labelled again from
copies prepared as *After a rule change* says, and E1 to E6 apply. No other row
is labelled again for this item.

**After a rule change.** After a change to this section or to *Occurrence
parts*, every row of each re-labelled matrix is labelled again, unless the
maintainer agrees that the change cannot alter a label. Two labellers on two
models, neither the author's, work from copies of the briefs and the
pre-registration record from which every statement of the direction, reason
code or strength that a source's row has, had or was expected to have has been
removed by script, from a list of passages filed with the labelling record; the
fields of the pre-registration record are not removed. They are not given the
earlier labels or the expected effect of the change, and the record says what
they could nevertheless see. The tie-break and E6 apply. The record lists every
row whose label changed, old and new; a row that leaves `Weakens` or
`Contradicts`, moves from `Contradicts` to `Weakens`, or moves to `Consistent`
or `Supports` is confirmed by the independent reviewer. After such a change,
and until the matrix is labelled again under it, a re-labelled matrix keeps its
labels as given under the rules at the commit its labelling record names and
its strengths as its rating records give them, and its card and its
pre-registration record need not yet meet what the change asks of them. The
rules on certainty, on the derived verdict and on wording, and the validator,
apply at once. A row added or changed in that time is labelled under the
current rules, and the record of that change says so. Every row of the matrix
is labelled again in the same change where a row is added as `Supports`,
becomes `Supports`, or leaves `Weakens` or `Contradicts`, or where any other
change to the matrix or to its assessment would raise the certainty of a
verdict that carries `Supports` or move the verdict to a later place in this
order: `Weakened / rejected within scope`, `Open`, `Mixed / context-dependent`,
`Provisional support`, `Supported within scope`, `Plausible — triangulated`.
The change that labels the matrix again applies the changed rules to the
matrix, to its card and, by dated entries, to its pre-registration record.
Where the maintainer agrees that a change cannot alter a label, it applies to
every re-labelled matrix from its merge.

**Wording.** A sentence about a `Consistent` row says "consistent with" and
names the blocking reason in the same sentence. It does not say "supports",
"evidence for" or "in favour of". Independent review checks this.

Adopting these values reassesses nothing. A matrix keeps `Cannot distinguish`
until its owning cluster re-labels it; HUM-3 is the pilot (#236). The rules of
this section bind a matrix from its re-labelling (after a later change of the
rules, as *After a rule change* says), and then every row of it, including rows
that already read `Supports`, `Weakens` or `Contradicts`. A change to one of
those is a reassessment under E1 to E6. They are not applied to single rows of
a matrix that still carries `Cannot distinguish`.

### Coherence line

A re-labelled matrix carries, after its record lines, one line in exactly this
form:
`**Coherence —** supports: <rows>/<families> · consistent: <rows>/<families> · against: <rows>/<families> · null: <rows> · not informative: <rows> · blocked by: <reason> ×<rows>; <reason> ×<rows>`.
`against` counts `Weakens` and `Contradicts` rows of any strength. `null`
counts `Not informative` rows with the code `null-imprecise`; `not informative`
counts the other `Not informative` rows. `blocked by` lists each blocking
reason of the `Consistent` rows with the number of rows that name it, most
frequent first and then in alphabetical order, or `—` when there is none.

The line is a count of the table. It is not a verdict, a certainty or a flag,
and no rule reads it. Neither the line nor text that cites it uses "pattern",
"convergent", "converge", "triangulated" or "independent support" for
`Consistent` rows: rows that share a blocking rival share a weakness, however
many families they come from.

Text that cites the `consistent` count gives, in the same sentence or the
next, the part's verdict, the `against`, `null` and `not informative` counts,
and the blocking reasons. For example: "The mechanism is `Open`. Of 23
sources, N report results consistent with it, all of them also predicted by
ALT-5; N are against it, N are null and N are not informative."

The validator checks the line itself. Independent review checks text that cites
it, for the banned words and this citing rule.

### Occurrence parts

A card may carry one or more **occurrence parts** beside its causal parts
(#236). An occurrence part grades a descriptive proposition and nothing more:

> In `<the settings named>`, `<measure>` `<rose / fell / stayed>` between
> `<period 1>` and `<period 2>`; `<indicator of AI use>` rose there over the
> same period.

1. **No attribution, and no gate.** The proposition does not say that AI use
   caused the change. An occurrence verdict is not a `Supports` row, a family
   or a reason in any causal matrix. It satisfies no gate that asks for a
   hypothesis verdict: it does not pass a claim under the
   [edition criterion](../AGENTS.md#completion-and-verification-gates) unless
   the claim is itself the occurrence proposition, with its measure and
   settings; it does not make an intervention `Evidence-backed`
   ([node output](#node-output-for-the-playbook)); and it does not support a
   link of the [system model](#mechanism-test-type-and-system-links).
2. **The proposition is stated in the measured quantity.** It names the measure
   as the sources define it (for example "pull requests per available
   reviewer"), not the construct the card cares about ("content a reviewer must
   take in"). A measure that stands for a construct is a neighbour and is named
   as one.
3. **Scope equals the settings observed.** The label names them, and the part
   begins exactly `occurrence: ` (a part whose name carries the word in any
   other spelling is still an occurrence part, and the validator rejects its
   name), for example
   `**Evidence matrix — <ID> (occurrence: <measure>; <settings>) — verdict: <derived verdict>**`.
   The label names every setting in which a registered source reports the
   direct measure over a period in which the indicator of AI use rose, whatever
   the result. A setting in which a source reports only a named neighbour is a
   row and is named in the card's text; it is not in the label, because the
   label's measure was not observed there. A setting that reports the direct
   measure and is left out because the rise of the indicator is not shown is
   named in the text after the coherence line, with its result. A wider
   statement is not an occurrence verdict. A setting is not left out of the
   label because of its result.
4. **Pre-registration (E5)** applies: the symptom, its measure and neighbours,
   the settings, the comparison period, the indicator of AI use, what would
   count against it (the measure stable or moving the other way), the size of
   the change (rule 5) and the measurement rivals. **Sibling measures:** the
   record lists every measure of the same symptom at that handoff in each
   source, and every registered source that measures it, including those that
   show no change or the opposite; the card reports them beside the verdict. A
   `retrospective` occurrence part always names `risk of bias` among its
   downgrades. Its certainty is therefore at most `Low`, so it cannot derive
   `Supported within scope`; `Provisional support`, `Mixed / context-dependent`
   and `Weakened / rejected within scope` remain possible. An occurrence part
   whose record was written after its results were seen writes
   `record: retrospective` on its `Pre-registration` line.
5. **Format and directions.** An occurrence matrix is a re-labelled matrix.
   `Supports`: the source measures the symptom in such a setting and finds the
   stated change. `Weakens` / `Contradicts`: it measures it and finds no change
   or the opposite. `Consistent`: it finds the change on a named neighbour in a
   setting the label names, or a measurement rival blocks it.
   `Not informative`: as in the causal matrices. Only `neighbour` and the
   **measurement rivals** block an occurrence row, each with its code in
   `Reason`: `definition-change`, `sample-change`, `denominator-undefined`,
   `selective-reporting`. ALT-3 blocks an occurrence row only through one of
   these codes. Causal rivals (who adopted, what else changed) do not block it,
   because the proposition claims no cause; the card names them as what the
   occurrence part leaves open. The rules for detections and non-detections in
   *Consistent and Not informative* apply to an occurrence row.

   - *Measurement rivals.* A measurement rival blocks a row that reports the
     stated change unless the brief records evidence that removes it; a source
     or a brief that is silent on a rival does not remove it, and evidence that
     the rival is true never does. It does not block a row that reports no
     change or the opposite. The `Reason` cell names every rival that is not
     removed. `definition-change`: what is counted as the measure changed
     between the periods compared. `sample-change`: the units counted were
     selected or filtered differently in the two periods, or the measure
     describes a filtered sample whose membership differs between them;
     ordinary entry and exit in a setting of which every unit is counted is
     part of the change described. `denominator-undefined`: the measure is a
     ratio and the source does not give the rule by which its denominator was
     counted. `selective-reporting`: the source reports this measure, baseline
     or period among several it could have reported, and the choice may follow
     the result. `denominator-undefined` is removed by the source's rule for
     counting the denominator. `definition-change` is removed by the source's
     rules for numerator and denominator with evidence that the same rules were
     applied in both periods. `sample-change` is removed by the counts in both
     periods with evidence that every unit of the setting was counted, or by
     the same measure for the units of the setting present in both periods.
     `selective-reporting` is removed by a record in the brief that the
     original was checked for it and that either a dated public plan fixed the
     measure and the periods, or the source reports the measure for every
     period its data cover, the stated change holds from every baseline that
     series allows, and no measure of the symptom that the source says it has
     is left out. The evidence is in the registered source or its published
     supplement or code. A pre-registration record may ask for more, not for
     less.
   - *No change.* Where the proposition states a rise or a fall, a result of no
     change is read under this rule. It is `Weakens`, unless the source's own
     test or interval leaves room for a change of the size the record names, in
     the stated direction; then it is `Not informative` (`null-imprecise`). A
     change smaller than that size is a result of no change, whether or not the
     source tests it. The record names the size before any row is labelled; a
     record without one adds it first, as a dated `post hoc` entry with its
     reason, and the rule for a size named late in *Consistent and Not
     informative* applies to it.
   - *Named neighbours.* In a setting the label names, a result on a named
     neighbour is read as a result on the symptom is: the stated change is
     `Consistent`, with `neighbour` and every measurement rival that is not
     removed; no change or the opposite is `Weakens` or `Contradicts` at the
     strength rule 6 gives a neighbour, or `Not informative`
     (`null-imprecise`). In a setting the label does not name, a neighbour does
     not test the proposition in either direction: the row is `Not informative`
     (`outside-population`), and the card reports the result and its direction
     beside the verdict.
   - *The codes `no-exposure` and `outside-population`.* In an occurrence
     matrix `no-exposure` means that the indicator of AI use named in the
     pre-registration record is absent, not measured, or not shown to have
     risen over the comparison period in the source's setting;
     `outside-population` means a result on a named neighbour from a setting
     the label does not name. For `no-exposure`, the indicator is shown to have
     risen where the source reports it higher at the end of the comparison
     period than at its start and, where the source tests that difference or
     gives an interval for it, the rise is a detection as *Detections and
     non-detections* in *Consistent and Not informative* reads one; a rise that
     the source reports as not detected, as no difference or as negligible,
     with or without a printed test, is not shown. Weak measurement of the
     indicator is not by itself a reason for this code. Where a source has
     results on the symptom or a named neighbour from a setting the label
     names, those results alone give the row its direction and code, and the
     card reports the others beside the verdict. A row whose only results on
     the symptom or a named neighbour are neighbour results from settings the
     label does not name takes `outside-population` where `mixed-results` or
     `null-imprecise` would also fit; `no-measure`, `no-exposure` and
     `other-part` still come first.
6. **Strength of an occurrence row** (first match wins; marks come from the
   brief's checklist; the confounding item is `Not applicable`; a change in
   definition or counting during the period is a measurement concern):
   - `Strong`: taken from records, not self-report; the measure and its
     denominator are defined by the source; a comparison between periods or
     settings that the source fixes; uncertainty reported; no major concern in
     selection, measurement, precision, conflict of interest or transparency;
     the measure is the pre-registered symptom.
   - `Moderate`: taken from records, with the measure and its denominator
     defined by the source, at most one major concern, and the measure is the
     symptom; or a row that would be `Strong` but measures a named neighbour.
   - `Weak`: everything else, including self-report, a measure or denominator
     that the source does not define, grey literature without a stated method,
     and any neighbour with a major concern.

   The marks are those of the result on the measure. How the indicator of AI
   use was measured is not counted as a concern here, although *Consistent and
   Not informative* calls it a matter of strength. Where the row is not `Not
   informative`, the card states beside the verdict each limit on how the
   indicator was measured that the brief records.

   A measure or its denominator is defined by the source when the source gives
   the rule by which it was counted (who or what is counted, and over what
   window), so that the count could be repeated on the same data. Words that
   name the quantity without a counting rule do not define it. A complete count
   is not by itself reported uncertainty for a comparison of two periods: the
   precision item stays as the rubric gives it.

   The [E3 caps](#source-strength-rubric) apply unchanged, and E6 rates the
   strength twice, blind.
7. **Certainty** starts from how the best row that counts under E1 was
   measured (a `Supports` row, or a `Weakens` or `Contradicts` row of strength
   `Moderate` or `Strong`; where rows of both kinds are present, the best of
   them all): records with a defined measure, a defined denominator and a
   stated comparison, `Moderate`; self-report, `Low`; grey literature without a
   stated method, `Very low`. It never starts at `High`. Rule 5 blocks a row
   whose measure or
   denominator the source does not define, so such a row never stands as
   `Supports`; an assessment that finds one returns the row to labelling. The
   five downgrade reasons apply, read for description: `risk of bias` (how the
   setting, sample or symptom was chosen; a definition that changed),
   `indirectness` (a neighbour of the symptom), `imprecision`, `inconsistency`,
   `publication bias`. A precision mark of `Major concern` on the row from
   which certainty starts always names `imprecision`. Where several rows that
   count share the highest start that any row that counts has (`Moderate`,
   `Low` or `Very low`), that row is the one of highest strength among them;
   where more than one of them has that highest strength, `imprecision` is
   named unless one of those is without that mark.
8. **Verdict.** E1 and E3 to E5 apply. An occurrence part reaches
   `Supported within scope` only with a `Supports` row of strength `Moderate`
   or `Strong`, and only when the rows and the assessment derive it; a verdict
   override does not give it. It never carries `Plausible — triangulated`,
   `triangulated: yes` or a `Triangulation` line. `Supported within scope` for
   an occurrence part means: the change was observed in the settings the label
   names.
9. **Wording.** The text that follows the coherence line of an occurrence
   matrix begins with the sentence "This does not say that AI use caused the
   change." A sentence that names an occurrence part (the hypothesis ID and the
   word "occurrence") gives its scope and does not join the change to AI use
   with "because", "caused", "causes", "due to", "owing to", "attributable to",
   "led to", "leads to", "driven by", "drives", "result of", "raises", "effect
   of", "thanks to" or "with AI"; it says "over the same period". A paragraph
   that cites an occurrence verdict also gives the verdicts of the card's
   causal parts.
10. **Summary of findings.** Occurrence parts are listed in a separate summary
    table under a heading that contains the words "Occurrence, not cause" and
    names no hypothesis ID, never in a table of hypothesis verdicts.
    `tools/hypothesis_register.py status` lists them after the words
    "occurrence, not cause".

Adopting this section adds no occurrence part and changes no verdict.

**What the validator checks for re-labelled matrices and occurrence parts
(#236):** the five columns and the allowed values, with no mixing of
`Cannot distinguish` and the new values; the `Reason` cell (`—`, one of the six
`Not informative` codes, or a list of `neighbour` and hypothesis IDs that have
a card in the register; in an occurrence matrix `neighbour` and the measurement
codes only); `derived: yes` and the `Pre-registration` line; the coherence
line, recomputed from the table, and its banned words; that `Consistent` and
`Not informative` rows count for nothing in the derived verdict, the flag and
the supporting families; that a `Consistent` row does not name its own
hypothesis as the blocking reason. A part whose name carries the word
"occurrence" in any spelling is an occurrence part for every check below, and
its name must begin exactly `occurrence: `. For an occurrence part it also
checks: the re-labelled format; a start no higher than `Moderate`;
`Supported within scope` only with a `Supports` row of strength `Moderate` or
`Strong` and only when the rows and the assessment derive it, which a verdict
override does not give; no triangulated verdict, flag or line; `risk of bias`
named when the pre-registration is `retrospective`; that the `Pre-registration`
line says `retrospective`, and does not name the record's path, when the record
file answers its `Written before assessing:` field, in the paragraph or list
item of the field, with an answer that begins `retrospective` or has the words
"results already seen" (one such answer in a file that holds several parts is
enough, so a file that mixes a retrospective part with one written in advance
fails, and so does an answer that uses those words to deny them); that the
record which the line names can be read inside the repository; the opening
sentence after the coherence line; the wording list in every prose sentence of
the register that names the part (not in headings or table cells), read across
line breaks within a paragraph or list item; the separate summary table; and
that a system-model link does not carry the word "occurrence" or name a
hypothesis whose only matrices are occurrence parts.
`python3 tools/rating_compare.py <A> <B> --direction` also reports an item of a
labeller's `Reason` cell that is not a known code; whether a known code fits
the direction of its row is checked on the matrix, not there. The validator
cannot check the label a row was given, the blocking reasons, that the
proposition is stated in the measured quantity, that the scope equals the
settings, that sibling measures are all listed, that `imprecision` is named
where the precision mark is `Major concern`, or wording in sentences that do
not name the part or that a colon, a semicolon or an abbreviation's full stop
splits (each ends a sentence for the check), or a part name that misspells
"occurrence"; and the wording list does not have "cause" or "causing". It also
cannot check: the banned words and the citing rule in prose that cites a
coherence line; the "consistent with" wording; that a paragraph citing an
occurrence verdict gives the causal parts' verdicts; that the start follows
rule 7. Nor can it check a rule that says how a result is read: which code
applies when more than one fits; a level without a comparison; mixed, pooled
and two-part results; detections and non-detections; a size, threshold or level
named late; and, in an occurrence matrix, whether a measurement rival is
removed, a result of no change and a named neighbour. It cannot check that the
card lists the rows set aside because the exposure is not measured; that the
label and the text after the coherence line name the settings rule 3 asks for;
that an occurrence record names a size, or when it named it; whether a record
that does not call itself retrospective in that field, or that answers it in
another paragraph or on a wrapped line that the validator takes for the next
list item, was written before its results were seen; that every row of a matrix
was labelled, or labelled again after a rule change; that the labelling record
lists every changed label and gives an answer for each measurement rival; that
the independent reviewer confirmed the rows that need it; that the card reports
a neighbour from a setting the label does not name; what was removed from the
labellers' copies; whether a task text put a field of the record into other
words; or the quotation that a labeller owes for `outside-population`.
Independent review checks those.

## Source strength rubric

Matrix `Strength` follows a short checklist instead of an impression (#163, M6).
It has two parts. The source part is recorded once in the source brief, using
the [source strength checklist](templates.md#source-strength-checklist). The
fit part is judged per hypothesis, next to the matrix row.

An occurrence row ([Occurrence parts](#occurrence-parts)) takes its strength
from rule 6 there, which is its form of this rubric, in place of the derivation
below; the *Concerns* rules and the E3 caps apply to it.

**Studies** (experiments, quasi-experiments, observational and survey research):

1. Design: randomised comparison; quasi-experimental comparison (for example,
   staggered adoption or difference-in-differences); observational with
   controls; descriptive, survey or case study.
2. Selection: who adopted, who responded, who dropped out.
3. Confounding: other changes at the same time, and how they were handled.
4. Measurement: whether the outcome measure is valid for what it claims.
5. Precision: whether uncertainty is reported, and how wide it is.
6. Conflict of interest: whether the producer sells a product or service that
   the result promotes.
7. Transparency: whether data, method or code can be inspected.

**Grey and vendor literature** (industry reports, vendor telemetry, essays).
These items are adapted from multivocal literature review practice in software
engineering. No methods source is cited for them, or for GRADE, realist synthesis
or process tracing named in this playbook: each is named as the origin of an
idea, not as evidence. A repository text that cites such a source for a claim
routes it through Flow A first:

1. Producer authority and track record.
2. Method stated: sample, period, metrics, analysis.
3. Objectivity and conflict of interest.
4. Date, and whether the result is still current.
5. Whether claims cite their own sources.

**Fit for this hypothesis:** whether the source measures this hypothesis's
outcome in this hypothesis's scope (directness), or only a neighbour of it.

**Source kind follows design, not publisher.** A source that reports a research
design (study item 1) is assessed with the study items; the grey-literature
items apply only to sources without one.

**Concerns.** Each study item 2–7 and each grey-literature item 1–5 is marked
`No concern`, `Minor concern`, `Major concern` or `Not applicable`. A checklist
item that the brief leaves blank, or a brief without the checklist, counts as
`Major concern` for that item.

What the source itself leaves unstated is marked by these rules (#208):

- **Conflict of interest.** A source with no funding or conflict-of-interest
  statement is `Minor concern`. It is `Major concern` only where a vendor or
  sponsor link is visible, for example in the author affiliations, the data
  source or the acknowledged support (maintainer decision of 2026-12-17). The
  brief writes "not stated" and names where it looked; it does not write that
  there is no funding or no conflict. The maintainer decided the first reading
  below on a second decision card on 2026-12-17 ("Major only if the company
  sells tools of the kind studied.") and approved the other two on a decision
  card on 2026-12-17 ("Approve all four", #208). On a further decision card
  on 2026-12-17 ("Approve all four details") the maintainer approved the details of these
  rules that the earlier card did not show: the product need not be the one
  studied and a service counts when it is of that kind; the condition "where
  the source says where the work was done"; "test statistic" beside "p-value"
  in the precision rule; and, for several results, the trigger and the
  per-result class and count. On a further decision card on 2026-12-17
  ("Approve both duties") the maintainer approved the two duties for the brief
  in this bullet: that it writes "not stated" and names where it looked and
  does not write that there is no funding or no conflict, and that it records
  the product and the judgment for each source. The readings:
  - a link counts when the vendor or sponsor sells tools of the kind the study
    evaluates (the maintainer's words); the product need not be the one
    studied, and a service counts when it is of that kind (approved on
    "Approve all four details"). The brief records the product and the
    judgment for each source (study item 6);
  - a link that is visible only through an affiliation taken up after the
    work, where the source says where the work was done, does not count;
  - a funding statement without a separate conflict-of-interest statement is
    `No concern` when no such link is visible.

  The same rules mark the grey-literature item "Objectivity and conflict of
  interest". An E3 cap applies whatever the mark.
- **Precision.** An interval or a standard error for the result the brief
  relies on is reported uncertainty; its width decides between `No concern` and
  a concern. A test statistic or p-value without an interval or standard error
  is `Minor concern`. A result with no measure of uncertainty is `Major concern`.
  For derivation rule 1, a result with an interval or standard error has
  reported uncertainty; a result with a test statistic or p-value alone does
  not, and such a source derives at most `Moderate`. The maintainer approved
  this rule on a decision card on 2026-12-17 ("Approve all four", #208), and
  "test statistic" beside "p-value" on the card "Approve all four details". The
  sentence "its width decides between `No concern` and a concern" restates the
  base rubric item 5 and is not part of that approval. In derivation rule 2, 'a
  design that would be `Strong` but with indirect fit' means a result that meets
  every condition of rule 1 except fit, including reported uncertainty; a
  result with a test statistic or p-value alone and indirect fit does not match
  that clause and derives `Weak` unless another clause of rule 2 applies. The
  maintainer approved this sentence on a decision card on 2026-12-17 ("Add the
  stricter sentence", #208).
- **Several results.** Where a source reports several results whose design,
  confounding or uncertainty reporting differ, the design bullet and the confounding and precision
  items give a class or mark for each named result, the last bullet gives a count for
  each, and a matrix row takes those of the result it relies on (approved by
  the maintainer on the decision card "Approve all four" and, for the trigger,
  class and count, on the card "Approve all four details", both 2026-12-17).
- **Measurement by result.** Where a source's results are measured differently,
  the measurement item gives a mark for each named result, with its reason and
  source location, the last bullet gives a count for each, and a matrix row
  takes the mark of the result it relies on. The session that calls the
  strength raters (E6) names that result for each row before they start, by its
  measure, comparison and source location and without its direction or value,
  and the rating record gives it. Apart from fields of the pre-registration
  record that the task text quotes or names, the session that calls the
  labellers does not tell them which result a row relies on. Where a brief says
  in words that a row relying on a named result needs a stricter mark, or
  leaves the mark for that result open, the change that adds or changes such a
  row first gives the result its mark in the brief. Where a brief gives one
  mark and does neither of these for the result a row relies on, a rater takes
  that mark; where it does either and gives that result no mark, the
  measurement item counts as `Major concern` for that row. A row is not left
  out, and its rating is not put off, because the mark is missing.
- **Other items.** Where the source does not say who was selected or who
  dropped out, what else changed, or whether data, method or code can be
  inspected, the item is `Major concern`, and the brief writes "not stated".
  Items not named here follow the rule in the first paragraph above: an item
  that the source does not state and the brief does not record is
  `Major concern`.

A mark is taken from what the brief records. A rater does not fill a gap from
memory of the paper.

**Derivation, first match wins:**

1. `Strong`: randomised or quasi-experimental comparison, no major concern,
   reported uncertainty, and direct fit.
2. `Moderate`: any comparison or controlled observational design with at most
   one major concern and direct fit; or a design that would be `Strong` but
   with indirect fit; or grey literature with a stated method that includes a
   comparison, at most one major concern and direct fit.
3. `Weak`: everything else, including descriptive, survey or case-study designs
   with indirect fit or two or more major concerns, grey literature without a
   stated method, and any other source that measures only a neighbouring outcome.

A descriptive or survey design without a comparison is `Weak` under rule 3,
even with a stated method and direct fit. A comparison reported without a stated design (for
example, before/after vendor telemetry) stays grey literature.

**Caps (#181, E3).** A study that a vendor runs on its own customers' or users'
data is at most `Weak` for any hypothesis that the result could promote,
whatever its size or design. The cap also applies to Chen–Stratton (P-2026-04):
the authors analyse Jellyfish customer telemetry under a data partnership with a
vendor that sells engineering analytics (maintainer decision of 2026-12-16). It
also applies to Hoffmann et al. (P-2024-07): two of the authors are listed with
Microsoft Corporation and GitHub Inc., the study uses GitHub's proprietary Copilot
usage and eligibility data and acknowledges financial and administrative support
from GitHub (maintainer decision of 2026-12-16, #147). It also applies to
Maddila et al. (P-2026-42) and to the RADAR study (P-2026-33): both are written
by Meta staff about tools Meta built, on Meta's own engineers and internal
telemetry, with no data released (maintainer decision of 2026-12-25, #177). A news item, blog post or summary that reports
someone else's study is not a matrix row: find and register the study itself.
The author's own essays and versions of the same dataset share one family and one
row, as above.

The derived value enters the matrix. When the reviewer's judgment differs,
record the reviewer's value and reason beside the row; the matrix keeps the
derived value until the author or the maintainer resolves the difference.
Adopting the rubric reassesses nothing. Existing matrix rows keep their
strength until their owning cluster next assesses that hypothesis.

## Derived verdicts

A matrix opts in by ending its assessment line with `· derived: yes` (#181). For
such a matrix the verdict follows from its rows, its assessment line and the record
lines below, under rules E1–E5 and E8 (E6 and E7 check its inputs); the author writes rows, strengths and
rationale, and the validator computes the verdict. E6 and E7 govern how row
strengths and the quotes behind them are checked. From 2026-12-14, every matrix
that is added, or whose rows, assessment or verdict change, carries `derived: yes`.
An existing matrix without it keeps the earlier rules until its owning cluster
re-derives it; the C1 matrices are re-derived first, as the #181 pilot. Adopting
these rules reassesses nothing by itself.

**E1. The verdict is derived.** `Supports` rows count at any strength;
`Weakens`/`Contradicts` rows count as material at `Moderate` or `Strong`. First
match wins. A single `Weak` row can therefore reach `Supported within scope` only
when the assessment grades the hypothesis at least `Moderate`; the start, the
downgrades and the caps (E3) are what hold certainty down, and independent review
checks them.

| Rows and assessment | Derived verdict |
| --- | --- |
| `Supports` rows and material `Weakens`/`Contradicts` rows | `Mixed / context-dependent` |
| Material `Weakens`/`Contradicts` rows only, certainty at least `Low` | `Weakened / rejected within scope` |
| Material `Weakens`/`Contradicts` rows only, certainty `Very low` | `Open` |
| No `Supports` row and no material `Weakens`/`Contradicts` row | `Open` |
| `Supports`, E2 met, certainty at least `Moderate` | `Plausible — triangulated` |
| `Supports`, certainty at least `Moderate`, E4 done | `Supported within scope` |
| `Supports` otherwise | `Provisional support` |

The label carries the derived verdict. When the maintainer decides otherwise, a
`**Verdict override —** derived: <derived verdict> · reason: <reason> · decision: <reference>`
line records it; the override must name the verdict the rows actually derive.
In every record line, ` · ` separates the keys, so a value must not contain it.
With an override, the assessment line and its checks still grade the derived
verdict the override names; the label and the summary row carry the maintainer's
verdict. A derived `Open` that comes from material contrary rows at `Very low`
certainty keeps its graded assessment (`direction: Open` with certainty, start,
downgrades and `triangulated: no`), and its summary row repeats that certainty,
those downgrades and `no`; any other `Open` uses the `Not assessed` form.

**E2. Triangulation.** `triangulated: yes` holds exactly when: `Supports` rows of
strength `Moderate` or `Strong` come from at least two independence families; a
`**Triangulation —** designs: <family> = <design>; <family> = <design>` line gives
those families at least two different design labels (lowercase hyphenated, such as
`quasi-experiment`, `randomised-experiment`, `qualitative-mechanism`); no material
`Weakens`/`Contradicts` row remains; E4 is done; and certainty is at least
`Moderate`. The flag must equal that result.

**E3. Strength caps.** See *Caps* in the [rubric](#source-strength-rubric).

**E4. Disconfirmation search.** A verdict above `Provisional support` needs a
recorded search for null, contrary and successful-adaptation evidence, normally
run by the `falsifier` role inside the cluster's Flow E:
`**Disconfirmation —** record: governance/reviews/<file>.md · queries: <N> · contrary found: <M>`.
`N` is at least 6 logged queries; `M` may be 0, which records that none was found.
Accepted contrary items enter the matrix through Flow A like any other source.

**E5. Pre-registration.** Every assessed derived matrix carries
`**Pre-registration —** record: <governance/reviews/ path, or retrospective> · date: <YYYY-MM-DD> · post hoc: <none, or what changed>`.
The record states, before the evidence is assessed, the population, exposure,
comparator, outcome and its direct or neighbouring measure, the predicted direction
and meaningful size, the falsifier, the rivals and the expected test type
([template](templates.md#pre-registration)). `retrospective` discloses that the
evidence was seen before the criteria were written, as for the C1 re-derivation.
Any change to the criteria after results were seen is named under `post hoc`, and
the assessment then names `risk of bias` among its downgrades.

**E6. Blind double rating of strength.** From the merge of this rule (#181, phase
3), the `Strength` of every row that is added to a derived matrix, or whose source,
fit, direction or strength changes (a change from `Cannot distinguish` to `Consistent` or `Not informative` alone excepted, see [re-labelling](#consistent-and-not-informative)), is rated twice against this playbook's [rubric](#source-strength-rubric), by two
raters who see neither each other's value nor the matrix value. The `strength-rater`
role does this, once on its default model and once on its alternate
(`research/models.yaml`), so the two ratings come from two different models,
neither of which authored the rows; when the author used one of them, another
model takes its place. The raters work from the brief and the
pre-registration record, not from the card's rationale; for a `retrospective`
pre-registration, the calling session gives them the hypothesis's population,
exposure, comparator, outcome and falsifier without the matrix. When the two values agree,
that value enters the matrix. When they differ, the independent reviewer or the
maintainer chooses one and records why; the more cautious value applies until then.
The rating record under `governance/reviews/` (`issue-<n>-<date>-strength-rating.md`)
holds both tables, the resolution of each disagreement and the agreement rate,
which `python3 tools/rating_compare.py <rater A table> <rater B table>` computes;
the rate is reported per cluster. A change to a row's rationale wording alone does not
trigger E6. Other rows keep their strength. The validator does not check E6; independent review checks that the
record exists and that the matrix carries the agreed or resolved values.

**E7. Quotes and numbers are checked by code.** A brief's verbatim quotes and the
numbers it attributes to the source are checked with `python3 tools/claim_check.py`
against a plain-text copy of the original, as the
[evidence review playbook](evidence-review.md#quotes-and-numbers-check) describes.
A quote not found is a finding; a number not found is checked by hand; with no
copy of the original, the result is `not checked`, never a pass.

**E8. Calibrated wording.** In a card with a derived matrix, a sentence that names
the hypothesis ID uses "shows", "demonstrates", "establishes", "proves" or
"confirms", in any tense, only at certainty `High`; the check skips a verb directly
after "not", "no", "never", "cannot" or "n't", and misses other negations such as
"fails to show", which review catches. Use "likely" at `Moderate`, "there are signs"
or "indicates" at `Low`, and "hypothesis" or "untested" at `Very low` and `Open`.
The same calibration applies to report text that relies on the verdict
([edition criterion](../AGENTS.md#completion-and-verification-gates)).

**What the validator checks for derived matrices:** the record lines' form and
keys, that record paths exist under `governance/reviews/`, the query minimum, the
`risk of bias` downgrade after a post hoc change, the E2 conditions against the
flag, the derived verdict against the label or override, and the E8 verbs in the
card. It cannot check that a strength, a design label, a family or a record's
content is sound, or that a matrix that should carry `derived: yes` does;
independent review checks those.

## Mechanism, test type and system links

The thesis is a claim about a mechanism. Public studies mostly measure coding
speed or overall delivery metrics, so many matrix rows are `Cannot
distinguish`. Each hypothesis card therefore states what kind of test the
available evidence can give, so that a dead end is visible and routed (#163,
M7). This applies to H0, H0-A to H0-R, the node hypotheses and the cross-cutting
cards; ALT cards state only the test type that would separate them from the
hypothesis they challenge. This borrows from realist synthesis (context–mechanism–outcome) and process
tracing (test types).

**Context–mechanism–outcome (CMO).** Each card states:

- Context: the settings and conditions in which the mechanism is expected to
  operate, and where it is not.
- Mechanism: what changes in capacity, flow, reasoning or ownership.
- Outcome: the observable result, with its unit.

**Test type.** For each hypothesis, record the strongest test the registered
evidence can give:

| Test type | Passing means | Failing means |
| --- | --- | --- |
| Hoop | The hypothesis survives; it is not confirmed | Strongly weakens |
| Smoking gun | Strongly supports | Weakens little |
| Doubly decisive | Strongly supports and excludes rivals | Strongly weakens |
| Straw in the wind | Weak support | Weak weakening |
| None available | — | — |

When the test type is `None available` from public evidence, the card says so
and routes the hypothesis either to primary data or a new published study, or to a
rewrite into an observable form. It does not wait for more
searching without a stated reason to expect a discriminating source.

**System links (#163, M12).** Each card names the upstream and downstream nodes
it affects and what happens to the constraint if only this node changes. The
register keeps one [system model](templates.md#system-model) under a heading
without a hypothesis ID: nodes, the flows and queues between them, where the
constraint sits, how it moves, and the reinforcing and balancing loops. Every
link names its supporting hypothesis ID and verdict, or is marked `inferred`;
an [occurrence part](#occurrence-parts) does not support a link.
The validator checks the model's graph (#181): every diagram link has one table
row and every row a diagram link (a bidirectional link such as `<-->` needs a row
for each direction, and a table without a readable Mermaid diagram fails), no diagram node is left without a link and no
two nodes share a label, every support cell names a hypothesis ID or `inferred`,
and a citation written `<ID> (<part>), <verdict>` (or with ` is `, ` has ` or
`: `, with the verdict capitalised as in the register) names an existing matrix part and its current verdict. Citations in other
wordings, and IDs that have no matrix yet, are not checked; unrecognised Mermaid
syntax fails the check. It does not check that a link is causally right or that
the hypothesis supports it; review does. The `system-analyst` role updates the
model in the `system-synthesis` step: when the first re-labelled matrices (C1,
C2, HUM-3) are merged, after each later cluster, and, once that first pass is
done, for the affected links when a merged change moves a verdict the model
cites. A change that adds or re-labels a matrix, or moves a verdict the model
names, keeps the verdict names in the model current and lists under the model
each link or statement it may have made stale; the next pass clears the list.
The C4 whole-thesis verdict is written against the model after the pass that
follows the C4 matrices, once that list is empty; if it is not, the analyst runs
again first.

## Node output for the playbook

Every node card ends with the output the per-node playbook (#165) needs (#163,
M11). This extends the node template's observable and cost columns:

- **Verdicts by function:** the verdict for each function in the node inventory.
- **Detection metrics:** name, exact definition, data source (Git or pull
  requests, CI, incidents, tracker, survey), the direction that signals a
  problem, leading or lagging, a minimum data window, and gaming risk. Prefer
  metrics a team can compute from data it already has.
- **Intervention candidates:** the function supplied, the evidence grade
  (evidence-backed, systems-derived or proposed, as in the
  [protocol labels](../AGENTS.md#repository-purpose-and-boundaries)), the metric it should move and in which direction, cost,
  preconditions, the owning protocol layer, and a small experiment to try it
  (baseline, comparison, duration, stop rule).

An [occurrence part](#occurrence-parts) is not a verdict for this purpose: it
does not make a metric or an intervention `Evidence-backed`.
A metric or intervention is never stronger than the verdict it rests on:
`Evidence-backed` needs a verdict of `Provisional support`, `Plausible —
triangulated` or `Supported within scope` for the
function it serves; `Systems-derived` needs a stated link in the system model;
anything else is `Proposed`. A node whose hypotheses stay `Open` still lists
metrics, framed as "measure this to find out", and labels its interventions as
proposed.

**Application.** Adopting the CMO, test type, system links, system model and
node output sections reassesses nothing and sets no verdict. Existing cards
receive them through their owning cluster in the
[matrix application table](#evidence-matrix). The C1 cards (Code, Review, Test),
the first system model and the C1 summary of findings received them in #163
Phase 2b on 2026-11-30, without changing any verdict or matrix row. Until its
cluster applies them, a card without them is pending application, not a defect.
A test type does not set or change a verdict. The assessment line and summary
row are required for every matrix from 2026-11-30, because every matrix present
on that date is a C1 matrix and received them in the same change.

## Integrate and hand off through existing flows

Use Flow E for a defined search; route accepted new or changed sources through A
or C. Use B/D when their existing triggers apply. Discovery notes cannot change
report claims or source status. Source impact reports, substantive approval,
integration audits, synchronization and independent review remain required.

When a node assessment changes report wording or a protocol, inspect all relying
claims and the consequences for other outcomes. Keep the four protocol layers;
map a proposed control to the function it supplies and the outcome it should
improve. Completing a research issue may legitimately leave a hypothesis open,
mixed or rejected. Complete all applicable procedural acceptance, then follow the
[one-issue plan checkpoint](issue-workflow.md#one-issue-execution-and-plan-checkpoint).
No requirement to prove every hypothesis or finish every node blocks an otherwise
accepted first readable edition; the master plan records the selected release scope.
The [edition criterion](content-synchronization.md#edition-release-check) still
applies: such hypotheses are labelled open in the edition.
