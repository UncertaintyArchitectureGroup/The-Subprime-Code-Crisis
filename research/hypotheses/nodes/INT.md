### Intent — INT-1 and INT-2

**Boundary and comparison:** an observed user/system problem becomes an admitted initiative, an experiment or a reasoned stop. Compare similar initiative portfolios and available budgets under the actual selection practice, with and without the specified coding assistance or selection intervention. Follow selection through the decision horizon and the later benefit/learning window; include stopped initiatives.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Select a worthwhile problem; distinguish desired outcome from proposed feature | U: prior selection quality and evidence use need assessment | Cheaper prototypes expand options; product owner and user research can supply independent problem checks | Justified/admitted/stopped initiatives per evaluated initiative; user problem evidence and later outcome, not proposal count; discovery and experiment hours |
| Establish shared purpose, assumptions and decision ownership | U: agreement and competent ownership are not inferred from an approved brief | Drafted proposals may compress discussion; product/engineering decision owners can explain assumptions and challenge alternatives together | Independent agreement on consequential goals/constraints; mistaken-assumption corrections per initiative; decision and coordination time |
| Negotiate priorities and opportunity cost; hand intent to Requirements | U: decision rights, tradeoffs and handoff quality unknown | AI ranks or elaborates options; accountable portfolio owner retains the decision and its rationale | Traceable priority changes; work displaced and clarification cycles per initiative; total invested capacity |
| Stop unsuitable work and preserve useful learning | U: prior stop practice and reuse of learning unknown | Cheap experiments can improve learning; named product owner records what changes the next decision | Decision accuracy against later evidence, time to stop/learn and avoided effort; useful no-release experiments remain benefits |

<!-- include: INT-1/statement.md -->

<!-- include: INT-2/statement.md -->

**Critical outcomes and decision:** product/portfolio owner accepts discovery cost and speed tradeoffs while protecting relevant user need, safe experimentation and accountable decisions. The downstream test is improved user outcomes, useful learning or avoided waste at justified total effort, not more approved projects.

**Starting verdict, 2026-10-22:** INT-1 **Open**; INT-2 **Open**. No assessed direct comparison here establishes either selection deterioration or this remedy. Marketplace activity is not a measurement of intent quality. Next owner: [#89](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/89); distinguish incentive evidence owned by #100 and outcomes owned by #98.

**Assessment after #147 (C2), 2026-12-16:** INT-1 and INT-2 remain **Open**. Only
sources that were `Verified` on this date are used; each linked brief owns the
figures below, and the
[implementation record](../../governance/reviews/issue-147-2026-12-16-c2-matrices-implementation.md)
lists every source considered. A brief's `Context` bearing is entered in a matrix
as `Cannot distinguish`, as in the C1 matrices.

*INT-1.* No `Verified` source observes an admission decision with its
justification, the selection incentive, the effort invested or the value realised.
Seven quantitative sources measure neighbours. On Product Hunt, Cao and Bhatia find
launches up by about a fifth in categories exposed to AI coding and one-year
survival down by 3.5 and 5.8 percentage points for partial and full exposure
(3.1, not significant, and 5.1 with venture controls; the 2021 yearly
coefficient has the same sign, −1.7 points against −3.3 and −3.4 for 2023 and
2024), with financing among survivors
moving the other way; Kim, Kang and Song find more launches after ChatGPT, most
from single makers, a slightly higher share not updated within 12 months and a
lower solo share of the daily Top 10 (0.491 to 0.453). The two use one platform and are one
family. More entry with lower survival is the direction the card predicts on a
proxy, and it is also what cheaper experimentation (ALT-3) predicts. Demirer, Musolff
and Yang's separate marketplace series (four catalogues, usage for three) are
of the same kind: entry rises on iOS and slightly on SourceForge, a decline reverses on
Android and Chrome's growth starts before the agentic period, while over three
months new non-incumbent cohorts' iOS rating totals are roughly stable, Android download
totals rise modestly and Chrome's usage proxy declines on an earlier trend;
demand, discovery, entry selection and lag are competing readings. Ye finds
that starts of firm-owned public projects do not rise significantly and that
projects started by high-exposure developers have more stars and a higher
market-based value (at the 10% level in one of two specifications): on these
proxies the direction is against the card's prediction. Asam and Heller find
startups in software-developing fields funded sooner and with fewer developers
after the Copilot release; funding speed is not selection quality; the estimate
is about half as large without rounds after March 2023, and about two thirds
remain with an investor-attention control.
Yeverechyahu et al. (commit mix in open-source packages) and Hoffmann et al.
(activity shares of maintainers eligible for free Copilot; vendor-affiliated
authors, strength capped under E3) measure a change in the recorded mix of work,
not admissions. Li et al. report, from 22 interviews, both prototypes used to
test ideas and acceptance of first-draft output with more work taken on. Every
row is `Cannot distinguish`: no source separates weakly justified admission from
useful experiment, and marketplace activity is not a measurement of intent
quality.

*INT-2.* No `Verified` source defines the practice (explicit problem and value
hypotheses, decision owners, stop criteria) and compares it with actual
selection. Ulloa et al. (a survey of product managers at Microsoft) report that
respondents say accountability for AI-assisted work stays with them; Li et al. report that
participants tie ownership to setting intent and that some describe weaker felt
ownership of AI-drafted work. Both are stated practice without an outcome.

**Method fields, #147 (C2), 2026-12-16.** These restate the card in the fields of
the [evaluation method](../../governance/hypothesis-evaluation.md#mechanism-test-type-and-system-links).

*INT-1.*

- Context: organisations, teams or founders that decide which initiatives to
  admit, where implementation became cheaper and selection rewards activity. Not
  expected where admission is tied to validated need.
- Mechanism: a lower cost of building lowers the bar for admission, so more
  weakly justified initiatives enter.
- Outcome: need-to-admission fit and realised value per invested effort, per
  evaluated initiative, with stopped initiatives included.
- Test type: straw in the wind. Market and repository proxies (launches,
  survival, project starts, funding speed, activity mix) point in both
  directions and none measures justification or value; the directions on
  proxies are recorded in the text only, and every row is `Cannot distinguish`. Routing: primary data, or
  a new study that observes admission decisions and later value.
- System links: downstream, admitted initiatives become Requirements work
  (inferred). Market incentives (MKT-1) and outcomes (VAL-1) are owned by other
  cards and are not drawn in the system model.

*INT-2.*

- Context: teams that can adopt explicit problem and value hypotheses, named
  decision owners and stop criteria.
- Mechanism: explicit hypotheses and stop criteria make weak initiatives visible
  earlier and keep the decision with an accountable owner.
- Outcome: value or useful learning per invested effort, decision accuracy
  against later evidence and time to stop.
- Test type: none available. No `Verified` source compares the practice with
  actual selection. Routing: primary data, the practice against actual selection
  with decision cost counted.
- System links: earlier stops lower the load on Requirements and, through it, Design
  (inferred).

<!-- include: INT-1/matrix-main.md -->

<!-- include: INT-2/matrix-main.md -->

*Measures INT-1 and INT-2 lack.* INT-1 needs admission decisions observed with
their justification and incentive, and value per invested effort for admitted and
stopped initiatives; its eight rows cannot distinguish. INT-2 needs the defined
practice compared with actual selection on value, learning and decision cost; its
two rows report stated accountability only.

**Verdicts by function (Intent)**

| Function | Verdict | Matrix label |
| --- | --- | --- |
| Select a worthwhile problem; distinguish desired outcome from proposed feature | Open | INT-1 |
| Establish shared purpose, assumptions and decision ownership | Open | INT-2 |
| Negotiate priorities and opportunity cost; hand intent to Requirements | Open | — (no Intent hypothesis) |
| Stop unsuitable work and preserve useful learning | Open | INT-2 |

**Detection metrics (Intent).** Both hypotheses are `Open`, so these are framed as
"measure this to find out".

| Metric | Exact definition and unit | Data source | Problem signal (direction) | Leading or lagging | Minimum window | Gaming risk |
| --- | --- | --- | --- | --- | --- | --- |
| Admission rate | Initiatives admitted ÷ initiatives evaluated, per quarter | Tracker, planning records | Rises without a rise in validated need | Leading | Two quarters | Not recording rejected proposals |
| Evidence at admission | Share of admitted initiatives with a recorded user-problem observation and a stated value hypothesis | Tracker | Falls | Leading | Two quarters | Boilerplate hypotheses |
| Stop rate and time to stop | Initiatives stopped ÷ admitted, and median days from admission to stop | Tracker | Stop rate near zero, or time to stop rising | Lagging | Two quarters | Renaming stopped work |
| Realised use per effort | Initiatives that reach their stated usage or outcome target ÷ person-weeks invested | Tracker, product analytics | Falls | Lagging | Two to four quarters | Easy targets |

**Intervention candidates (Intent)**

| Intervention | Function supplied | Evidence grade | Target metric and direction | Cost and preconditions | Protocol layer | Experiment (baseline, comparison, duration, stop rule) |
| --- | --- | --- | --- | --- | --- | --- |
| One-page problem and value hypothesis with a named owner and a stop criterion before admission (INT-2) | Select a worthwhile problem; stop unsuitable work | Proposed (INT-2 is Open; no registered comparison) | Evidence at admission up; time to stop down | Owner time per initiative; a recorded proposal log | Protocol 2 | Baseline: two quarters of admissions; comparison: teams using the page; two quarters; stop if decision time rises with no change in stops or realised use |
| Prototype as a declared experiment with a decision date | Preserve useful learning | Proposed | Stop rate above zero; realised use per effort not falling | Product-owner time to record what the prototype changed | Protocol 2 | Baseline: current prototypes; comparison: prototypes with a declared question and decision date; one quarter; stop if no decision is recorded |
