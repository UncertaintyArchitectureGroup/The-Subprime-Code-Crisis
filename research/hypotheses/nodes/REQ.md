### Requirements — REQ-1 and REQ-2

**Boundary and comparison:** intent becomes shared domain meaning, constraints and acceptance expectations. Compare assigned changes of similar domain/risk under actual requirements practice and a specified drafting/oracle intervention. Follow from clarification through acceptance and a defined post-release semantic-error window.

| Intended function/outcome | Actual baseline | AI change or possible substitute and owner | Proposed observable and cost |
| --- | --- | --- | --- |
| Discover ambiguity, edge cases and conflicting domain assumptions | U: historical defect discovery and unresolved ambiguity unknown | Fast drafting can reveal or hide gaps; domain expert and analyst challenge cases against external records/user practice | Independently identified ambiguity and semantic corrections per assigned change; domain-validation hours |
| Negotiate scope, constraints and meaningful acceptance examples | U: specification volume does not establish correctness | AI produces candidate examples; product/domain owner supplies acceptance authority and a grounded oracle | Requirement violations per comparable task and completeness on held-out cases; negotiation and oracle-building effort |
| Build shared meaning and retain ownership of consequential decisions | U: participants' understanding and rights need observation | Generated text can replace transcription; maintainers/domain owner still demonstrate aligned interpretations | Agreement on unseen examples, later explanation and decision reversals; learning/handoff time |
| Preserve intent-to-design/code/test traceability and feed corrections back | U: actual trace usefulness and feedback unknown | Tool-assisted trace can replace manual linking; requirements owner maintains meaning across revisions | Time to locate/revise a mistaken assumption; downstream rework per requirement/change; upkeep and stale-link burden |

<!-- include: REQ-1/statement.md -->

<!-- include: REQ-2/statement.md -->

**Critical outcomes and decision:** the product/domain owner and engineering owner agree correctness and consequential constraint floors. Less drafting can be beneficial if shared meaning and accountable acceptance survive. Count validation cost against avoided user errors, delayed delivery and later support/rework.

**Starting verdict, 2026-10-22:** REQ-1 **Open**; REQ-2 **Open**. The logical possibility of a shared mistaken assumption does not establish its frequency or an AI-caused increase. No direct full comparison is assessed here. Next owner: [#90](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/90), coordinated with #94 for the oracle link.
