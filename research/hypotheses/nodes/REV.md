### Review — REV-1 and REV-2

**Boundary and comparison:** an admitted change receives a quality decision and a knowledgeable team takes responsibility for it. Compare similar risk/scope and reviewer familiarity under actual review practice, including existing automation. Measure admitted service demand and quality-preserving capacity independently of queue length. Follow through review, a delayed capability check and a defined post-release defect/recovery window.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| **Quality gate:** challenge assumptions; detect defects and assess fit, security and maintainability | U: previous review effectiveness needs measurement, not reputation | AI checks, specialist review or independent behavioral evidence can replace some line inspection; review/technical owner accepts risk | Detection and escaped-error rates per comparable change, severity and false alarms; human/automated triage effort |
| **Ownership gate:** accept informed responsibility and acquire/demonstrate shared understanding | U: approval clicks or named assignees do not establish capability | Assisted explanation/execution, paired diagnosis or other substitutes may build understanding; receiving maintainer team owns the result | Held-out behavior explanation and diagnosis/change/containment/recovery success, with and without the preferred assistant; capability distribution beyond the producer |
| Transfer domain context, standards and knowledge; support learning | U: prior knowledge transfer and retained learning unknown | Generated explanations can help or conceal assumptions; reviewer/mentor supplies independent challenge and feedback | Delayed transfer to an unfamiliar change, repeated error patterns and reliance on a single expert; mentoring/context-reconstruction hours |
| Coordinate admission and handoff; return changes/risks to author, design and operations | U: actual waiting, interruptions and decision quality unknown | Automated prioritization, smaller batches and clearer ownership may move work; review lead and receiving operations owner track the transfer | Queue age/WIP, active service versus elapsed merge time, repeated rework, interruption and handoff failure per risk stratum; total review-path cost |

<!-- include: REV-1/statement.md -->

<!-- include: REV-2/statement.md -->

**Critical outcomes and decision:** review lead and accountable receiving maintainers agree quality and competent-ownership floors appropriate to the change. Explicitly price learning time, interruptions and later recovery capability. Product/operations owners accept downstream risk/cost tradeoffs; individual review savings must not hide burden transferred to them.

**Starting #86 verdict, 2026-10-22:** REV-1 **Open** for this specified causal and full-outcome proposition; REV-2 **Open**. [Output attenuation](#e-nber) and [review-count proxies](#e-xu) motivated review investigation but did not identify active review burden or demonstrate lost ownership.

**Assessment after #87, 2026-10-22:** REV-1 has **Provisional support for its
review-process component in the observed agent setting; Open for the specified
demand/capacity mechanism and quality/ownership consequences**. [Chen–Stratton](#e-chen-stratton)
reports longer PR submission-to-merge elapsed time, more formal change requests
and comments, and broader reviewer participation. These measures add direct
process coverage beyond output counts; they do not identify active review labor,
competent capacity or lost understanding. Visible pre-period movements and
observational adoption limit causal attribution. REV-2 remains **Open**: the
descriptive adoption of AI review tools does not evaluate the proposed remedy.
The existing [METR scoring counterexample](#e-metr-horizon) remains relevant to
effort claims. Next owner: [#93](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/93),
with #4 for skill formation and #49 for recovery evidence.

**Coverage after #4, 2026-10-22:** [Shen–Tamkin](#e-shen-tamkin) provides adjacent
individual-learning evidence for the knowledge-transfer question. It does not
test production review, shared ownership or the proposed review intervention.
REV-1 retains **Provisional support for its observed review-process component;
Open for the specified demand/capacity mechanism and quality/ownership
consequences**. REV-2 remains **Open**. #93 retains the full quality and ownership
assessment; no review practice is validated by the new learning result.

**Assessment after #146 (C1), 2026-11-29:** REV-1 keeps its split, with the same two parts.
REV-1's review-process component retains **Provisional support**.
Its demand/capacity mechanism and quality/ownership consequences remain **Open**.
REV-2 remains **Open**. Only sources that were `Verified` on this date are used;
each linked brief owns the figures below, and the
[implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md)
lists every source considered.

*REV-1, review-process component.* Scope: in the observed settings, review
elapsed time is longer with AI or agent adoption; this is an association, not a
volume-linked or causal relation. Two independent moderate families bear on it,
but they share only one measure, review elapsed time. Chen–Stratton (Jellyfish
firm telemetry; figures from the reviewed 4 August 2026 edition, superseded by a
19 November 2026 edition pending Flow C re-review, see the
[edition note](#e-chen-stratton)) reports, with agent adoption, 3.45 additional
elapsed days from submission to merge on a 7.03-day baseline (approximate 95%
interval +0.31 to +6.59 days, as the brief records it), with more formal change
requests and comments per PR and a larger share of workers reviewing at least
one PR. That share measures participation, not load per reviewer. Its agent
plots for merge latency, change requests and reviewer participation show
pre-period estimates below zero that rise toward the reference period, and no
pretrend test is reported. He et al. (one enterprise, separate proprietary data)
estimate, post-mandate, review lead time +0.181 and total cycle time +0.202 (log
points, about +20% and +22%) for AI-labelled PRs against other PRs; this
Table IV estimate is a per-PR regression on a non-randomized label. He et al.
alone report per-reviewer load: organization-wide PR volume 3.1× against a
reviewer pool 1.5× over a January–April 2025 baseline, so load per reviewer
about 2.0×, and substantive human review falling from about 39% to about 21% of
PRs. These load and coverage figures are descriptive series (the load on the
company's pull requests, coverage on the estimation sample): the authors "report
them descriptively rather than model them". PR volume is total
volume, not volume attributed to AI. Per-reviewer load therefore rests on
one family and one descriptive series. Two weak families agree in direction:
Faros's within-team telemetry (review time +91%, average PR size +154%) and the
Linux Foundation survey's maintainer reports (increased review time reported by
64%, 55% and 46% of maintainers on large, medium and small projects;
self-reported). Limiting evidence: in He et al. the organization-level
90th-percentile cycle time peaked and receded in 2026, and the label shows no
significant effect on review rounds or human coverage per PR; Chen–Stratton's
assistant estimates show no significant change in merge elapsed time, formal
change requests or comments per PR (only reviewer participation rises,
modestly); in the Linux Foundation survey solo maintainers report reduced review
time approaching or exceeding an increase. Cihan et al.'s rise in average
closure time (5h52m to 8h20m) follows an AI reviewer, not more AI-generated
demand, and Xu et al.'s core review-count estimate is uncertain (p = .086);
neither distinguishes the claim. The verdict is not raised: only elapsed time is
measured by both moderate families, one of them is cited from a superseded
edition, and the pre-period movement limits attribution. A later upgrade limited
to review elapsed time could be considered after the Flow C re-review of
Chen–Stratton. This verdict covers elapsed waiting and process observations
only. It does not establish active review labour, a capacity shortfall, lost
quality or lost ownership. It would be weakened by comparable settings in which
AI or agent adoption leaves review elapsed time unchanged, or by evidence that
the patterns come from selection or pre-existing trends (ALT-5).

*REV-1, demand/capacity mechanism and quality/ownership consequences.* No
`Verified` source independently estimates service demand and available competent
review time, measures active review effort, escaped defects or team
explanation/recovery, or links them to the observed waiting. He et al.'s
short-horizon proxies show no harm (reverts fell; the fix-minus-placebo
difference is null, p = 0.78) while automated review replaced much human coverage;
the source cannot tell a function preserved by automation from one weakened but
not yet visible. METR's internal scoring exercise, where scoring was faster than
implementation, weakens equating checking time with doing time (arXiv v1,
unchanged in the current v4, Appendix C.2; [version note](#e-metr-horizon)). Kaufman et al.
find that programmers accepted about half of incorrect LLM-generated
postconditions in a task that neither varied nor measured load, so this quality gap was
found outside any test of the demand mechanism (reworded on 2026-12-28 after the
paper was read in full; the earlier words were "without any overload"). Individual comprehension results (Shen–Tamkin, Bergh et al.,
Balepur et al.) are adjacent to the ownership gate and measure no team ownership.
NBER, Faros, Xu et al., the Linux Foundation survey, He et al.'s Cursor panel,
DORA 2025 (no relationship with friction; its verification-cost reading is an
authors' conjecture), Armesto and Kolb (longer validation in V1 and V2, the tool-centric and CLI-orchestrated configurations,
retrospective and vendor-authored) and GitHub's vendor commentary describe or
assert the mechanism without measuring capacity. ALT-1 (automation or added
reviewers absorb the load) and ALT-2 (transitional adaptation, compatible with
the receding cycle time) remain undistinguished from the thesis.

*REV-2.* Three independent studies now test components of "appropriate AI
assistance" and point against them as tested. Crupi et al.: ChatGPT-4 Turbo
reproduced 10% of 447 human review recommendations (23% with partial matches),
about 43% of sampled extra comments were meaningful, and with fuller context it
approved 56% of changes with no issues; the authors expect it to increase review
cost. Kaufman et al. (a controlled single-function task, so weak for production
review): no overall accuracy benefit of generated comments was detected in
judging assertions, estimated response times were longer with a comment (one test
for the comment conditions together, none for a pair), and confidence was higher
with under-specified comments than with none (Kaufman et al. reworded on
2026-12-28). Cihan et al.: with an LLM reviewer, 73.8% of automated comments were
resolved but average closure time rose, with one of three projects faster. These
weaken the narrower claim that the tested aids preserve detection at lower cost,
and fit ALT-6b for those aids. None evaluates the specified combination of AI
assistance, risk-based review and smaller batches against actual practice, or
measures escaped defects or ownership, and Crupi et al. leave a complementary role
open; a weakened verdict for the AI-assistance component was considered and not
assigned for those reasons. The tested aids showed no measured benefit as studied. (Dated 2026-11-29; since 2026-12-15 REV-2 (tested AI review aids) is `Open`. Its assessment has been ungraded (`Not assessed`) since 2026-12-20, because no contrary row is `Moderate`.) A split
REV-2 verdict is a possible future refinement, not a pending decision. Balepur et al.'s exploratory association between
file-by-file acceptance of agent edits and comprehension (n = 7 versus 6)
suggests, but does not test, a review practice. Du et al.'s automated triage of
static-analysis alarms is adjacent (see TST-2). Adoption without evaluation is not
counted as support: automated review coverage in He et al. (about 19% to 84%),
near-80% firm take-up of AI review tools in Chen–Stratton (4 August 2026 edition,
superseded, pending Flow C re-review), small batches as DORA moderators, Linux
Foundation policies and self-reported review time savings, and GitHub's "roughly
a third" claim, which has no stated basis. METR's scoring counterexample bounds effort claims
(arXiv v1, unchanged in the current v4; [version note](#e-metr-horizon)).
Next owner: [#93](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/93)
under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).

**Assessment after #158, 2026-11-29:** every Review verdict and matrix row is
retained. METR's task-horizon paper (P-2025-02) is re-reviewed against arXiv v4
under Flow C; the internal-PR scoring result these rows use is unchanged (v4
Appendix C.2), and conference publication does not enlarge a five-issue,
one-repository exercise, so REV-1 (mechanism and consequences) `Weakens` /
`Weak` and REV-2 `Cannot distinguish` / `Weak` stand. Chen–Stratton (P-2026-04)
is **not** reassessed: its 19 November 2026 edition could not be read beyond
page 32, which excludes the review-process section, its coefficients and
standard errors and the pre-period plots (see the
[#158 record](../../governance/reviews/issue-158-2026-11-29-implementation.md)).
Its rows still describe the 4 August 2026 edition, superseded and pending Flow C
re-review, and no verdict is raised on them.

**Assessment after #158 (part 2), 2026-11-29:** every Review verdict and matrix
row is retained. REV-1's review-process component keeps **Provisional support**;
its demand/capacity mechanism and quality/ownership consequences stay **Open**;
REV-2 stays **Open**. Chen–Stratton is now assessed against its 19 November 2026
edition (maintainer-supplied text extract; see [E-CHEN-STRATTON](#e-chen-stratton)).

*REV-1, review-process component.* With agent adoption, PR submission-to-merge
elapsed time rises 1.99 days (SE 0.64) on a 3.56-day baseline at month 12,
about +21% to +91% (pooled +1.09 days, SE 0.35, about +11% to +50%). Among PRs
with a comment, the wait for a first human comment rises 1.67 days (59.9%) and
the time from that comment to merge 2.33 days (58.5%); both are elapsed time,
the second called "active review" by the authors, and their SEs are not
printed. Comments per PR rise 38.6%; formal change requests (+1.07 pp on 2.77%)
and the share of PRs with a comment rise by marginally insignificant amounts;
reviewer participation is no longer reported. Assistants show no significant
increase on these margins (their share of PRs with a comment falls, App. Figure
A14D, read 2026-11-30). The row stays `Supports` / `Moderate`. The new
decomposition gives direct elapsed-time evidence that waiting, not only
post-review iteration, lengthens, which fits the component's scope. Against it:
the text states a pre-trend result only for added lines; in the merge-time event
study (Figure 7A, inspected in the PDF on 2026-11-30) every pre-adoption
coefficient is negative and they drift upward toward adoption, with two of seven
95% intervals excluding zero, so part of the increase may continue an existing
trend (the backlog event study is flat before adoption); the decomposition has
no pre-period at all; the merge-time baseline halved between editions
without explanation, and the source's state stays `Needs re-review` in this
change. Whether the component's verdict should change after the source is
verified is a separate decision, recorded as a proposal for the maintainer in
the [#158 part 2 record](../../governance/reviews/issue-158-2026-11-29-part-2-implementation.md);
nothing is changed here.

*REV-1, demand/capacity mechanism and quality/ownership consequences.* The row
stays `Cannot distinguish` / `Moderate`. The source's model reads longer waits as
a capacity constraint and longer post-comment time as lower code quality, and its
minimum-distance estimates infer a shift of labor toward review (+43.4%) and a
non-significant fall in review productivity (−7.0%). Those are model-derived:
service demand and competent capacity are not measured independently of the
queue, the model's bug rate is the share of PRs drawing a comment, Jira bug
reports do not rise, stricter review standards remain a source-native
alternative, and no ownership outcome is measured.

*REV-2.* The row stays `Cannot distinguish` / `Weak`: 79.1% of firms had used AI
review tools by July 2026, and the text reports 23.3% of comments and 10.8% of
PRs involving AI (Figure 8B plots about 24.7% and 13.2%; the source does not
reconcile them);
this is descriptive uptake, not an evaluation of the specified remedy. The METR
rows are unchanged; that source's v4 appendices H.7–J, read in #158 part 2,
change nothing used here.

**Update after the #158 Chen–Stratton final verification, 2026-11-30:** the
maintainer supplied the 19 November PDF, and its event-study plots were read
(pre-period wording above updated; readings in the
[brief](../../evidence/primary/2026-chen-stratton-firm-production.md#research-question-design-and-identification)).
Merge time (Figure 7A) drifts upward before adoption: all seven pre-period
coefficients are negative, and two of seven intervals exclude zero. Backlog
size (Figure 7B) is flat. The plotted month-12 intervals of the decomposition
(Figure 7C) exclude zero for both the wait (about +0.50 to +2.84 days) and the
post-comment time (about +0.77 to +3.88 days), and the plotted comments-per-PR
interval (Figure 7D) excludes zero. Every Review verdict and matrix row is
retained. The row's scope is an association, and `Moderate` already reflects
the observational design. The merge-time drift explains part of the month-12
estimate under a linear continuation, not all of it. It weakens a causal
reading, so the conditional proposal to raise this component to the
triangulated plausibility verdict is not supported on present evidence (see the
[record](../../governance/reviews/issue-158-2026-11-30-chen-stratton-final-implementation.md)).
P-2026-04 is proposed `Reviewed brief` / `Verified` / 2026-11-30 in that change.
*Inventory addition, 2026-11-30:* every other figure and table of the PDF was
then read ([figure inventory](../../evidence/primary/2026-chen-stratton-firm-production.md#figure-and-table-inventory-19-november-2026-edition-pdf-read-2026-11-30)). Three readings qualify sentences above,
which are corrected: adopters' raw average merge time does not rise (App.
Figure A6), so the merge-time increase is relative to not-yet-adopters;
assistants reduce the share of PRs with a comment (App. Figure A14D), so their
review estimates show no significant increase rather than no change; and Figure
8B plots higher AI-review shares than the text. Merge time also rises about
equally across take-up terciles (App. Figure A24), which bears on the
demand/capacity mechanism but is not used here. Every verdict and matrix row is
retained; whether these readings call for a weaker REV-1 process row is a
follow-up for #146 (C1).

**Method fields, #163 Phase 2b, 2026-11-30.** These restate the card in the
fields of the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).
They change no verdict and no matrix row.

*REV-1, review-process component.*

- Context: settings where AI or agent adoption increases admitted change, like
  the observed firms and enterprise. Not expected where review headroom,
  automation or added reviewers absorb the change (ALT-1), or after adaptation
  (ALT-2).
- Mechanism: more or larger admitted changes reach a review stage whose
  practice has not adapted, so changes wait longer.
- Outcome: elapsed time from PR submission to merge, and the wait for a first
  reviewer comment, in days per PR, relative to not-yet-adopters
  (Chen–Stratton) or to other PRs (He et al.).
- Test type: hoop. Longer review elapsed time with adoption is what REV-1 needs
  to survive; passing does not confirm the mechanism, and failing in comparable
  settings would weaken it.
- Certainty: starts at `Moderate` (Chen–Stratton's staggered adoption). It is
  lowered two levels to `Very low`: one for risk of bias (all seven merge-time
  pre-period coefficients are negative and drift upward) and one for
  inconsistency (assistant estimates show no significant increase, He et al.'s
  organisation-level 90th-percentile cycle time receded, and among solo
  maintainers reports of reduced review time approach or exceed reports of an
  increase). The flag is `no`: the conditional proposal to raise this component was
  not supported.
- System links: upstream, Code supplies more changes (observed after adoption;
  COD-1 is `Open` since 2026-12-31; larger ones in the descriptive Faros and He et
  al. series); downstream, admitted changes go to Test and Integration, and change requests
  return work to Code. See the [system model](#system-model).

*REV-1, demand/capacity mechanism and quality/ownership consequences.*

- Context: as above, where admitted demand exceeds competent review capacity.
- Mechanism: demand above competent capacity leads to waiting, rework, or
  weaker quality and ownership functions.
- Outcome: independently measured service demand against competent capacity;
  active review effort; escaped defects; team explanation and recovery success.
- Test type: none available. No `Verified` source estimates demand and capacity
  independently of the queue. Routing: primary data or a new published study
  that measures active review effort, competent capacity and escaped defects.
- System links: if Review is the constraint, adding capacity or automation
  there moves it to Test, Integration or Operation; if automation replaces human
  review coverage, the ownership function may move or weaken downstream
  (inferred).

*REV-2.*

- Context: teams that can combine AI assistance, risk-based review and smaller
  batches, measured against actual practice.
- Mechanism: the combination keeps defect detection and shared ownership while
  lowering total review-path cost.
- Outcome: detection and escaped-defect rates per comparable change, ownership
  checks, and total review-path hours including setup and false alarms.
- Test type: none available for the specified combination. The component
  studies (Crupi et al., Kaufman et al., Cihan et al.) are straws in the wind
  against the tested aids. Routing: primary data or a new published study
  comparing the combination with actual practice.
- System links: lowers review cost per change if it works; smaller batches come
  from Code (COD-2); missed defects would move work to Test and Operation
  (inferred).

**E3 cap for Chen–Stratton, maintainer decision of 2026-12-16.** The maintainer
decided that the E3 cap on vendor data covers Chen–Stratton (P-2026-04),
Jellyfish customer telemetry supplied under a data partnership. Its rows in both
REV-1 matrices below are therefore `Weak`, not `Moderate`. Two blind raters on
different models (E6) both rated them `Weak`
([rating record](../../governance/reviews/issue-181-2026-12-16-strength-rating.md)).
The certainty start follows study design and is unchanged. REV-1
(review-process component) keeps **Provisional support** at `Very low`, and the
demand/capacity mechanism stays **Open**. Earlier dated paragraphs of this node
that call these rows or the Chen–Stratton family `Moderate` are history.

**Blind re-rating from the checklists, 2026-12-20 (#208, AC-7).** Every row of
the four Review matrices below was rated again by blind raters on different
models (E6), from the briefs' source strength checklists ([rating record](../../governance/reviews/issue-208-2026-12-20-c1-strength-rating.md)).
The first two raters (claude-sonnet-5-5 and claude-opus-5-5) agreed on every row. Rater B's model authored C1 rows, so a third rater on claude-haiku-5-5 rated every row too, and the pair that meets E6's non-author condition (the first and the third) agrees on every row of these four matrices except Kaufman et al. (P-2026-13) in REV-2 (tested AI review aids), which the third rater gave `Weak`, the value chosen below. Three rows change. In REV-1 (demand/capacity
mechanism and quality/ownership consequences) the He et al. row (P-2026-12) is
now `Weak`, not `Moderate`: it relies on the organisation-level review-load and
review-share series, which are descriptive with two major concerns
(confounding, precision) and measure a neighbouring outcome. The row is
`Cannot distinguish`, and the part stays **Open**. In REV-2 (specified
combination) the Crupi et al. row (P-2026-08) is now `Weak`, not `Moderate`: a
descriptive paired comparison with one major concern (precision) that tests a
single aid, a neighbouring measure for the combination. No material contrary
row remains in that matrix, so it takes the ungraded form (`Not assessed`) and
stays **Open**; the 2026-12-15 grading paragraph below it is history. Unchanged:
He et al.'s row in REV-1 (review-process component) stays `Moderate` (Table IV:
observational with controls, no major concern, direct fit). In REV-2 (tested AI
review aids) the Kaufman et al. row (P-2026-13) is now `Weak`, not `Moderate`,
and the Crupi et al. row stays `Weak`. The first two blind raters judged Kaufman et al.'s fit direct and gave `Moderate`, each noting that an indirect reading gives `Weak`, and the third rater gave `Weak` on the indirect reading; the independent reviewer chose the indirect reading on 2026-12-20,
because the card itself lists assertion judgment among the neighbouring
measures of this part (summary of findings, evidence gap map and the 2026-12-12
marks table) and a result with a p-value and odds ratio but no interval does
not meet the clause for a design that would be `Strong`. No material contrary
row remains in that matrix, so it takes the ungraded form (`Not assessed`) and
stays **Open**; the 2026-12-15 re-derivation paragraphs below are history.

<!-- include: REV-1/matrix-review-process-component.md -->

<!-- include: REV-1/matrix-demand-capacity-mechanism.md -->

<!-- include: REV-2/matrix-specified-combination.md -->

*Grading under the #181 re-derivation (2026-12-15).* The matrix has one
material contrary row (Crupi et al., `Moderate`), so E1 needs a graded
certainty. Certainty starts at `Moderate`: the best design among the contrary
rows is Kaufman et al.'s controlled experiment. It is lowered two levels to
`Very low` for very serious indirectness: every contrary row tests a component
(an AI review aid used alone), and none tests the specified combination of AI
assistance, risk-based review and smaller batches. At `Very low` the derived
verdict is `Open`, unchanged. The combination was specified on 2026-10-22,
before these results, so no post hoc change is named.

**Narrowed REV-1 and REV-2, maintainer decision of 2026-12-12.** The
maintainer chose to narrow hypotheses to what the registered evidence can test
([#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)).

*REV-1, review-process component.* Its claim is stated as an association only:
with AI or agent adoption, per-PR elapsed time from submission to merge is
longer, relative to not-yet-adopters (Chen–Stratton) or other PRs (He et al.).
It does not claim that AI causes review queues; that is the demand/capacity
mechanism, which stays `Open`. The verdict stays **Provisional support** and
the certainty `Very low`. Narrowing the wording does not remove either
downgrade: the merge-time pre-period drifts upward (risk of bias), and the
assistant estimates, He et al.'s receding organisation-level 90th-percentile
cycle time and the solo-maintainer reports still disagree (inconsistency).
Raising it to the triangulated verdict was not proposed, because a serious
unresolved contradiction requires a narrower or mixed verdict.

*REV-2 (tested AI review aids):* the AI review aids tested in registered
studies, as studied, preserve review detection or judgment accuracy at equal or
lower review time. This part was defined after the results were known, at the
maintainer's request to narrow hypotheses to the registered evidence. The
evidence points against it, though too weakly to reject it (see the
re-derivation below):

- Crupi et al. (P-2026-08): on merged OSS changes, ChatGPT matched 10% of 447
  human review recommendations (23% with partial matches); about 43% of its
  sampled extra comments (115 of 269) were meaningful.
- Kaufman et al. (P-2026-13): generated comments gave 86 programmers no overall
  accuracy benefit in judging LLM-generated postconditions (not significant; no
  equivalence margin), and estimated response times were longer with a comment
  (94.3 s with none against 105.3–114.5 s with one; one test for the comment
  conditions together, p = 0.022, none for a pair); accuracy on incorrect
  postconditions was 49% across conditions. (The words on response times were
  changed on 2026-12-28.)
- Cihan et al. (P-2024-03): in one firm, with the tool used beside human
  reviewers, average PR closure rose from 5 h 52 min to 8 h 20 min in
  unadjusted before/after observations, while 73.8% of automated comments were
  resolved and one of three projects closed faster (6 h 06 min to 3 h 07 min).
  There is no detection measure.
- He et al. (P-2026-12) report automated AI review rising from about 19% to 84%
  of PRs with fewer reverts, but do not isolate the aid's effect on detection
  (`Cannot distinguish`).

The rows lean against REV-2 for those aids, as studied, in those settings. They say
nothing about the specified combination (AI assistance with risk-based review
and smaller batches), which stays `Open`, nor about later models or tools.

- Certainty starts at `Moderate`: Kaufman et al. is a controlled experiment
  with conditions balanced within and across participants, but random
  assignment is not confirmed from the original, so the start is not `High`.
  It is lowered two levels to the `Very low` floor: one for indirectness
  (very serious; the floor stops a second level: a controlled online
  judgment ("laboratory" until 2026-12-28) of generated assertions, not review in
  delivery; one 2024-era model
  retrospectively; one firm without adjustment) and one for imprecision (the
  experiment's relevant result is a non-significant difference without an
  equivalence margin). The verdict `Weakened / rejected within scope` was
  assigned on 2026-12-12 under the earlier rules.
- Row strength, derived from the rubric on 2026-12-12 from the reviewed briefs
  (marks as in the Code card: N, m, M; recorded here because the briefs carry
  no `Source strength` section yet).

  | Source | Design | Selection | Confounding | Measurement | Precision | Conflict of interest | Transparency | Fit to this part | Derived |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | P-2026-08 | Comparison of human and ChatGPT recommendations on the same merged changes | m: 46 repositories, recent merged PRs; 292 of 739 comments discarded | m: base prompt saw one file and its diff; a fuller-context variant did worse | m: subjective labels, two evaluators | m: counts reported, no intervals | N | m: public OSS inputs; availability of labels not stated in the brief | Indirect: overlap with human review recommendations on merged changes, with human comments as the reference; no detection against ground truth and no time measure | Weak (neither randomised nor quasi-experimental, with indirect fit) |
  | P-2026-13 | Quasi-experimental (controlled experiment with balanced conditions; random assignment not confirmed) | m: 86 of 106 submissions retained; convenience recruitment | N | m: judgment of single assertions | m: odds ratios and p-values reported; no equivalence margin, no multiple-comparison correction | N | N: RQ2 pre-registered; microdata on OSF (not opened) | Indirect: assertion judgment, not review | Moderate (no major concern, reported uncertainty, indirect fit) |
  | P-2024-03 | Case study: unadjusted before/after in one firm | m: three focus projects of ten; outlier threshold | M: no adjustment for PR size or season | m | m | m: four authors work at the firm | M: proprietary firm data | Indirect: PR closure time, not review time or detection | Weak (two major concerns) |
  | P-2026-12 | Quasi-experimental: staggered difference-in-differences, one firm | m | M: company-wide "2×" mandate during adoption | m | N | m | m | Indirect: the aid's effect is not isolated | Weak (neighbouring outcome) |

  Under the derivation the Kaufman row changes from `Weak` to `Moderate` (a
  design that would be `Strong`, with indirect fit) and the Crupi row from
  `Moderate` to `Weak` (indirect fit, not a quasi-experimental design). Every
  row is indirect, so the `Weakens` direction rests on one `Moderate` row and
  two `Weak` rows. Indirectness is counted in the certainty downgrade above.
- Recorded limit (maintainer decision of 2026-12-12 after review 3): the
  assessment is kept at certainty `Very low` on that basis.
- Re-derivation under #181 (2026-12-15, maintainer decision on the C1 pilot):
  the matrix now carries a derived verdict. Its only material row against
  (Kaufman et al., `Moderate`) sits at certainty `Very low`, and a verdict of
  `Weakened / rejected within scope` needs at least `Low`, so the derived
  verdict is `Open`, graded at `Very low` with the same start. Because the part
  was defined after the results were known, the pre-registration names that
  change under `post hoc` and the assessment adds `risk of bias` (listed at the
  `Very low` floor, so certainty does not change).
  The rows still point against the tested aids; they are too weak to reject
  them. The pre-registration is retrospective: the part was defined after the
  results were known. It is a statement
  about the tested aids as studied, not about AI review aids in general, and a
  single stronger study in delivery settings could change it.

<!-- include: REV-2/matrix-tested-ai-review-aids.md -->

*Hypotheses left `Open` and the measure each lacks (2026-12-12).* COD-2: correct
useful completions per total effort under a predefined task-selection and
change-size policy, against actual practice. REV-1 (demand/capacity mechanism):
active review effort and competent review capacity, with escaped defects and a
delayed ownership check. REV-2 (the specified combination): detection and
ownership at total review-path cost against actual practice. REV-2 (tested AI
review aids, `Open` since the 2026-12-15 re-derivation): a study in delivery
settings that measures a current aid's detection against human review at total
cost. TST-1 and TST-2: see the Test card. No registered source measures these; the
[gap map](#evidence-gap-map--c1-code-review-test) gives the route for each.

**Verdicts by function (Review)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Quality gate: challenge assumptions, detect defects, assess fit, security and maintainability | Open; for the tested AI review aids as studied, also Open (2026-12-15 re-derivation; ungraded since 2026-12-20, because no contrary row is `Moderate`) | REV-1 (demand/capacity mechanism and quality/ownership consequences); REV-2 (tested AI review aids) |
| Ownership gate: informed responsibility and shared understanding | Open | REV-1 (demand/capacity mechanism and quality/ownership consequences) |
| Transfer domain context, standards and knowledge; support learning | Open | — (no Review hypothesis; HUM-1 is related) |
| Coordinate admission and handoff; return changes and risks | Provisional support, for longer elapsed waiting and process observations only | REV-1 (review-process component) |

**Detection metrics (Review).** Only elapsed waiting has `Provisional
support`; the capacity, quality and ownership metrics are framed as "measure
this to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Review elapsed time | Median days from PR submission to merge, by risk stratum | Git/PR | Rises against the team's own baseline | Leading | 8 weeks, with a pre-adoption baseline | Merging without review; splitting PRs |
| First-response wait | Median days from PR submission to the first human reviewer comment | Git/PR | Rises | Leading | 8 weeks | Placeholder comments |
| Load per reviewer | PRs opened ÷ distinct people who reviewed at least one PR, per month | Git/PR | Rises | Leading | One quarter | Counting rubber-stamp approvals as reviewers |
| Human review coverage | Share of merged PRs with at least one substantive human review comment | Git/PR | Falls | Leading | One quarter | Trivial comments |
| Escaped defects per change | Production defects traced to merged PRs ÷ merged PRs, by severity | Incidents, tracker | Rises | Lagging | Two quarters | Not tracing defects to changes |
| Ownership check | Share of sampled changes a non-author team member can explain, diagnose and change without the producer or the assistant | Structured exercise | Falls | Lagging | Quarterly sample | Choosing easy samples |

**Intervention candidates (Review)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| Combination of AI assistance, risk-based review and smaller batches (REV-2) | Quality and ownership gates at lower cost | Proposed (REV-2 is Open; the tested AI review aids gave no measured benefit as studied) | Escaped defects flat or down, review hours down | Setup and upkeep; false alarms; a risk classification must exist | Protocol 2 | Baseline: 8 weeks of current practice with escaped defects tracked; comparison: the combination on comparable changes; one quarter; stop on a critical rise in escaped defects or no fall in total review hours |
| Limit on work waiting for review | Coordinate admission | Systems-derived (the Code → Review queue link in the system model; its effect on waiting is inferred) | Review elapsed time down; load per reviewer down | Slower intake upstream; needs visible queue data | Protocol 2 | Baseline: 8 weeks; comparison: a stated limit on open PRs per reviewer; 8 weeks; stop if elapsed time does not fall or Code idle time rises without benefit |
| Sampled ownership check | Ownership gate | Proposed | Ownership check up | Team time for the sample | Protocol 2 | Baseline: one quarterly sample; comparison: the next quarter; stop if no change after two quarters |
