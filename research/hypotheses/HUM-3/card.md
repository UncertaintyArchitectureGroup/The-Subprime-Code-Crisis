### HUM-3 — Comprehension asymmetry at nodes and handoffs

**Origin and status.** Proposed by the maintainer on 2026-12-12 and owned by
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177).
It names a candidate for the capability that H0-B and REV-1 leave unidentified:
the rate at which a person can take in and verify output that someone else, or
an AI tool, produced. It is a decomposition of a publicly discussed idea, not a
first observation: that coding gains leave the constraint elsewhere in
delivery is public since at least 2023, and the review-specific form ("AI that
codes faster than humans can review") is located from 2025
([R0](../../governance/reviews/issue-145-2026-11-28-discovery-report.md));
P-2026-12 states the review case directly. The card has three parts that can
receive different answers. **Starting verdicts, 2026-12-12: Open** for each
part. No evidence matrix is assessed yet; its evidence matrices, test type,
context–mechanism–outcome fields and system links are pending under #177
(AC-3, AC-5), as for a card pending application under the evidence matrix
rule. The sources named below are adjacent observations, not a completed
assessment.

**Part 1 — premise (volume per receiver).** *Prediction:* at a node or handoff
where AI assistance is used upstream, the volume of new content that one
accountable person must take in per unit of time rises. Measure it as new
content per receiving person and period (for example changed lines, requirement
items or test cases to check), independently of any queue or delay. Compare
the same handoff before and after the measured AI use, or with a comparable
handoff without it, over a period the owning task sets before testing. *What
would weaken it:* stable or lower volume per receiver under measured AI use,
for example because changes get smaller or fewer are admitted. *Other
explanations:* changed task mix, scope or counting, not AI-assisted production,
explains the higher volume (ALT-3); who adopts AI, or a concurrent change in
staffing or review policy, explains the association (ALT-5).

**Part 2 — mechanism and consequences (comprehension is the binding limit).**
*Prediction:* where part 1 holds and, before the volume rose, no substitute
had been shown to supply the checking function (judged from the workflow, not
from the later outcome), the receiver's comprehension rate limits the node, and
the team shows at least one of four observable responses: it waits longer, it
checks less deeply per unit of content, it hands checking to automation, or the
receiver spends more active checking time taken from other work or hours
(displaced work; the link to HUM-2). A hand-off to automation counts as a
response here; whether that automation supplies the checking function is
tested under part 3 and ALT-1, not assumed. A fifth outcome is not expected:
higher volume absorbed without longer waiting, without a lower human-covered
share and without lower active checking time per unit of content, with the
added checking time found within the checking time available to the receiver
beforehand rather than taken from other work or hours. That outcome fits ALT-1
(spare capacity) and weakens this part in that setting. Shallower checking is then predicted to lower later independent
understanding (the link to HUM-1) and detection (the links to REV-1 and TST-1).
Follow later understanding and detection over a follow-up period set before
testing. Define exposure as volume per receiver against the checking time
available to that receiver, recorded from duties and schedules before the
outcomes are measured. Active checking time per unit of content is an outcome
(the "checks less deeply" response), not part of the exposure. Do not infer
overload from a queue, or from shallower checking, and then use it as
confirmation.

*Predictions that separate this card from REV-1, and where stated from ALT-1
and HUM-1,* written before any matrix row is assessed:

1. The part 2 responses scale with the volume of new content per receiver,
   not with the number of changes: at an equal count of changes, more content
   gives more waiting or shallower checking. A per-change service model, in
   which each change costs about the same to check, predicts that the count
   matters at equal content. REV-1 does not state whether its service
   requirements follow count or content, so this prediction separates the two
   cards only once REV-1's owning task specifies that before testing.
2. Active checking time per unit of content falls as the size of a change
   rises, more steeply under higher volume per receiver than in the same
   teams' baseline before the measured AI use, and changes checked at the
   lower rate show lower later detection or understanding. The same slope in
   the baseline without that later loss fits ALT-1 (full reading was never the
   baseline) and does not separate this card from it.
3. The effect appears without a handoff, when a person checks their own
   AI-assisted work. This separates the card from REV-1, not from HUM-1: to
   separate it from HUM-1, the loss of understanding should rise with the
   volume of generated content accepted per unit of time, at equal delegation
   of practice.
4. The effect is stronger where machine checking (compiler, types, tests) is
   thinner. Requirements and design handoffs should show it more than code
   that arrives with passing tests. An equal effect regardless of machine
   checking weakens the mechanism.

*Other explanations and what would weaken it:* full reading was never the
actual baseline and existing practice, spare capacity or a working substitute
absorbs the volume (ALT-1); teams adapt within a defined period (ALT-2);
selection of adopters or concurrent changes explains the association between
volume and the observed response (ALT-5). Preserved later understanding and
detection under higher measured volume per receiver, at unchanged waiting and
unchanged active checking time per receiver, weakens this part in that
setting. If active checking time rose beyond the checking time available
beforehand, taken from other work or hours, the volume was absorbed by
displaced work, which is a cost and does not weaken it; a rise within the
available checking time is spare capacity (ALT-1) and does.

**Part 3 — remedy (verifiable compression).** *Prediction:* a specified way of
reducing what the receiver must read improves intake time without lowering
later understanding or detection, compared with the unchanged AI-assisted
workflow and counting every displaced cost. "Compression" covers five different
remedies, and each needs its own comparison (ALT-6b):

| Remedy | What it changes | Known risk to test |
| --- | --- | --- |
| Smaller batches | Volume per handoff | More handoffs and coordination |
| Automated tests or checks before handoff | Replaces reading with executable evidence | Tests generated with the code can share its assumptions (TST-1) |
| AI-written summary or explanation | What the receiver reads | The receiver verifies the summary, not the artifact |
| AI tools for the receiving role | The receiver's rate | Automation replaces human coverage without a check on ownership |
| Verification returned to the author | Who checks | The work is displaced, not removed; the same asymmetry moves inside one role |

Among remedies that change what the receiver reads (automated checks and
AI-written summaries), part 3 predicts a benefit only for representations that
can be checked against the artifact (tests, invariants, a stated behaviour change). A representation
that cannot, such as a prose summary, is still tested; the prediction for it
is that verification moves onto the summary, and a demonstrated benefit from
it would weaken that prediction. No
durable gain sufficient to justify total effort, or a loss in understanding or
detection, weakens the remedy tested.

**Functions and outcomes.** Quality and ownership gates at every handoff
(see [Review has two gates](../../governance/hypothesis-evaluation.md#review-has-two-gates)),
knowledge transfer and the receiver's capacity. Actual baseline checking depth
is unmeasured. Observe volume per receiver, active checking time, elapsed
waiting, share of content covered by human and by automated checks, a delayed
held-out explanation or diagnosis task, and escaped defects. Elapsed time is
not active effort, and an approval is not an ownership result.

**Handoffs to assess.** One line per handoff; each owning cluster fills its
lines. `U` means unmeasured in registered sources.

| Handoff (receiver) | Volume measure | Intake measure | Machine checking available | Registered observations | Owner |
| --- | --- | --- | --- | --- | --- |
| Self-check of AI-assisted work (author) | Generated content accepted per session | Delayed unassisted explanation or quiz | Varies | P-2026-05: lower immediate unassisted quiz performance with AI assistance than without; P-2026-15: lower cued recall of one's own code with AI assistance than without, immediately and at 48 hours (learning tasks); P-2026-14: lower comprehension of one's own code with an editing agent than with a restricted chatbot. HUM-1 predicts these results without a volume mechanism, so they cannot separate the two cards | C1 [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146), HUM-1 |
| Intent and requirements (product owner, analyst) | Requirement items or pages per reviewer | U | Little | None registered; C2 candidates are not yet taken in | C2 [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147) |
| Design (architect, lead) | Design decisions or documents per reviewer | U | Little | None registered | C2 #147 |
| Code to review (reviewer) | Changed lines and PRs per reviewer | Active review time per line; elapsed time is a proxy only | Compiler, types, tests | P-2026-12: PRs per reviewer about 2× (3.1× PR volume against a 1.5× reviewer pool; a descriptive organisation-level series of total PR volume, not volume attributed to AI, and a count of changes, not content) and median PR size 35 → 61 lines; P-2025-11: average PR size +154% with adoption (vendor telemetry); P-2026-04: longer elapsed merge time relative to not-yet-adopters, with upward pre-adoption drift (waiting, not volume); P-2026-16: self-reported higher contribution volume and longer review time, with solo maintainers reporting reduced review time approaching or exceeding an increase | C1 #146 |
| Review to test (tester) | Changes and test cases to assess per tester | U | Test suite | None registered | C1 #146 |
| Integration, deployment, operation (operator) | Changes per release; alerts and diagnoses per operator | U | Pipelines, monitoring | None registered | C3 [#148](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/148) |
| User outcomes and economics (owner) | Shipped changes to evaluate per decision | U | Product telemetry | None registered | C4 [#149](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/149) |

**Adjacent observations and their limits (not an assessment).**

- For part 1 the registered observations cover the code-to-review handoff
  only. "At every node" is an extrapolation until each cluster fills its line.
- For part 2 no registered source measures comprehension rate or active
  checking time against volume. Reading Chen–Stratton (P-2026-04) as "wait
  longer" and He et al. (P-2026-12) as "hand checking to automation" was done
  after the results were known and is retrospective. He et al. also report
  short-horizon quality proxies that are not worse, which fits ALT-1 as well.
- Against a simple reading of part 2: in METR's internal exercise (P-2025-02)
  scoring a PR was faster than implementing it. The asymmetry claimed here is
  between generation time and comprehension time, which that exercise does not
  measure.
- For part 3: in Kaufman et al. (P-2026-13) generated comments gave no overall
  accuracy benefit and lengthened responses (94.3 s with no comment against
  105.3–114.5 s with one). This bears on prose explanations in one laboratory
  task, not on the other four remedies.

**Next.** [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
owns the matrices from registered C1 sources, a bounded Flow E search, the gap
map routing and the Flow A intake of accepted sources. Parts with no public
test are routed to primary data or a new published study; no pilot or data
collection is planned.
