### Design — DES-1 and DES-2

**Boundary and comparison:** requirements become a choice of structure, interfaces and failure boundaries. Compare equivalent intended capability and risk under actual design practice, controlling for inherited architecture and concurrent change. Assess initial delivery and later comparable change, maintenance and recovery work over a declared horizon.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Explore alternatives, choose tradeoffs and define boundaries/invariants | U: alternatives considered and decision quality unknown | Rapid implementation can bypass or enrich design exploration; technical owner can evaluate prototypes and explicit alternatives | Reversed consequential decisions, invariant violations and future change effort; prototyping/design hours |
| Reconcile interfaces, security, reliability and operability constraints | U: prior architectural assurance and coordination unknown | Automated analysis/contracts can replace some manual inspection; component/security/operations owners maintain accepted boundaries | Cross-component failures and change propagation per comparable feature; checking and coordination cost |
| Build a shared system model and distribute knowledgeable ownership | U: diagrams and named owners do not establish capability | AI-generated explanations may help; design/maintainer owners test understanding through unfamiliar change/diagnosis tasks | Correct explanations, diagnosis/change success and dependence on one person/tool; learning and handoff effort |
| Preserve future changeability and useful feedback to Requirements/Operation | U: actual maintenance trajectory and feedback unknown | Generated dependencies may simplify or expand obligations; technical owner maintains rationale and removal/refactoring decisions | Comparable later change/maintenance hours, dependency-related incidents and avoided work; ongoing support cost |

<!-- include: DES-1/statement.md -->

<!-- include: DES-2/statement.md -->

**Critical outcomes and decision:** the accountable technical owner, with security/operations owners, accepts architectural investment and speed tradeoffs while preserving justified safety, operability and changeability floors. Lifecycle benefit is less effort or risk for useful service, with delayed costs observed rather than presumed.

**Starting verdict, 2026-10-22:** DES-1 **Open**; DES-2 **Open**. [Agarwal structural/activity proxies](#e-agarwal) can motivate the question but do not themselves establish the specified future-cost/ownership mechanism or remedy. Next owner: [#91](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/91); DEBT-1 keeps persistence separate.
