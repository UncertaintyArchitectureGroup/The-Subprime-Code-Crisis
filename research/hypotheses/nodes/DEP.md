### Deployment — DEP-1 and DEP-2

**Boundary and comparison:** accepted software is exposed to real environments/users, with readiness, detection and recovery decisions. Compare releases of similar risk/exposure under actual deployment practice and a specified intervention. Follow rollout plus a consequence window long enough to include migration/data effects; report exposure as well as release count.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Make a knowledgeable readiness decision and expose change safely | U: actual readiness and risk control unknown | More accepted changes alter cadence; automated staging/canary checks can substitute for repeated manual steps; release owner decides exposure | Failed changes per comparable release/exposure, affected users and severity; preparation/approval effort |
| Preserve environment, configuration and migration/data integrity | U: baseline state reconciliation and recovery limits unknown | Generated deployment scripts can reduce work or create durable effects; data/platform owners validate state and boundaries | Failed/partial migrations, data-integrity checks and irreversible consequences; rehearsal/reconciliation hours |
| Transfer ownership, operational context and intervention capability | U: documented handoff does not demonstrate readiness | Generated runbooks may help; on-call/release team proves it can diagnose, contain and act | Held-out rollout diagnosis/intervention tasks and time; handoff/learning and standby burden |
| Detect failures, contain exposure, restore where possible and learn from the field | U: detection/recovery effectiveness and feedback unknown | Observability and automated fallback can substitute for some manual monitoring; release/operations owners retain control | Detection/containment time, rollback effectiveness and residual harm; observation/fallback cost and feedback time |

<!-- include: DEP-1/statement.md -->

<!-- include: DEP-2/statement.md -->

**Critical outcomes and decision:** release, data and operations owners agree exposure, integrity and response-capability floors. They accept deployment latency/cost tradeoffs against actual user harm and service continuity; a higher deployment frequency alone establishes neither improvement nor failure.

**Starting verdict, 2026-10-22:** DEP-1 **Open**; DEP-2 **Open**. Neither deployment harm nor this control package's effectiveness is established by the coding evidence assessed here. Next owner: [#96](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/96).
