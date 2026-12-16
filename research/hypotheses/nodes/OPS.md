### Operation — OPS-1 and OPS-2

**Boundary and comparison:** deployed capability becomes maintained, reliable service, support and feedback. Compare similar service/risk and user demand under actual operation, with the specified production/change exposure and recovery intervention. Follow through routine operation, later maintenance and a declared incident/recovery window; record censored/rare events.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Sustain useful, reliable service and respond to user problems | U: historic reliability/support baseline unknown | More or better changes can alter load; automated service support may substitute for routine work; service/support owners remain accountable | Service-quality outcomes, support burden per user/service interval and user-task disruption; operating cost |
| Detect and diagnose consequential failures | U: logs/runbooks do not establish retained knowledge | AI diagnostics may help; operations/component owners test explanation and diagnosis on unfamiliar failures | Correct diagnosis, detection/diagnosis time and false alarms; human/tool effort |
| Contain/recover and preserve competent ownership beyond one agent/person | U: actual fallback capability and knowledge distribution unknown | Explicit owners, drills and an independent recovery path may substitute for extensive manual code inspection | Containment/restoration and safe-change success with and without preferred agent; recovery limits, dependency and exercise/upkeep costs |
| Maintain the system and feed usage, incident, effort and cost lessons upstream | U: future maintenance and feedback effectiveness unknown | Assisted repair/analysis can improve or shift work; service/technical/product owners receive the evidence | Later change/maintenance hours, repeated incidents, adopted feedback and user effects; lifecycle effort and opportunity cost |

<!-- include: OPS-1/statement.md -->

<!-- include: OPS-2/statement.md -->

**Critical outcomes and decision:** the accountable service/operations owner accepts inspection/tooling tradeoffs while protecting reliability, intervention authority and demonstrated recovery capability. Measure user disruption, sustained team capability and operating/maintenance cost together. Additional UA runtime authority/evidence/fallback analysis applies when consequential model judgment is inside the product; AI-written conventional software does not automatically meet that condition.

**Starting verdict, 2026-10-22:** OPS-1 **Open**; OPS-2 **Open**. Current coding/activity evidence does not establish this longitudinal operating mechanism or substitute efficacy. Next owner: [#97](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/97), with #49 for recovery and HUM-2 for measured human outcomes.
