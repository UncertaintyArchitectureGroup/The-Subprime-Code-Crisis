# Issue #145 R0 — Independent Search Review (Flow E, section 14)

Owner: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145). Review date: 2026-11-28. Branch reviewed: `issue-145-r0-prior-art`.

## Independent review

- Primary agent or reviewer: Claude agent session (Opus 5.5), primary searcher for issue #145 R0.
- Independent reviewer: Claude Fable 5.2 (claude-fable-5-2), separate clean-context session, did not run the primary search.
- Flow reviewed: Flow E (evidence discovery), complete output: [`strategy`](issue-145-2026-11-28-strategy.md), [`queries`](issue-145-2026-11-28-queries.json), [`candidates`](issue-145-2026-11-28-candidates.json), [`discovery report`](issue-145-2026-11-28-discovery-report.md).
- Materials independently checked: see section 1.
- Applicable rival selection, predictions/results and diagnostic conclusions checked: PR-1 to PR-4 and wordings W1–W3; see sections 5 and 6.
- Outcome: **Corrections required**
- Discrepancies found: see sections 2 to 6. Summary: (a) pre-cutoff works stating E1+E2 from 2023 and 2024 were omitted, so the "earliest located" table is wrong by about 20 months; (b) one pre-cutoff original is recorded as post-cutoff through its later syndicated copy; (c) the held candidate C02 has a locatable date; (d) the project's precursor is scored more generously on E4 than comparable candidates; (e) the DORA 2025 report was read only to about page 52, which the register understates; (f) routing criteria are not declared; (g) W1 and W2 date the prior statements to 2025, which the corrected record does not support.
- Corrections completed: none. This reviewer did not edit the reviewed files. The 13 numbered corrections are in section 7.
- Human decision required: yes. The maintainer's AC-4 wording decision remains open. Under [`evidence-discovery.md`](../evidence-discovery.md) section 14, the search and Candidate Register must be updated and independently reviewed again before any candidate is accepted.
- Review date: 2026-11-28

**Boundary of this review.** My own checks used the same two channel types as the primary (web index and WebFetch page extracts), with added site-targeted, Russian, German and Ukrainian queries. Quotations below come from WebFetch extracts produced by a helper model, capped at short phrases. They need the same word-for-word check in Flow A as the primary's quotes. My E1–E6 ratings for omitted candidates are screening judgements on those extracts. "Earliest located" still never means "first".

## 1. What was independently checked

**Read in full:** the frozen strategy, the queries file (57 queries, 10 objects screened beyond the stop rule), the discovery report, section 14 of `evidence-discovery.md`, `independent-review.md`, and the independent review record and Candidate Register templates in `templates.md`. The candidates file was parsed in full for routing, inclusion results, dates, ratings and field completeness; 15 records were read in full.

**Register completeness.** All 60 records carry every Candidate Register field. Routing counts match the report: Accept for Flow A 7, Hold 12, Context only 39, Reject 2.

**Reruns and new queries (24 searches, 6 in extended mode):**

| Channel | What was run |
| --- | --- |
| General web index, standard | Reruns of families F1, F2, F3 and F5 with different wording; named-entity checks (Bain 2024, Thoughtworks, GitLab, Uplevel, DORA 2024, DX, Forsgren, LinearB, Swarmia, Sourcegraph, METR, GitClear, Agoda, McKinsey critiques) |
| General web index, extended | Theory of Constraints 2023–2024; review as knowledge transfer (E5), twice; IEEE Software, ACM Queue and CACM; arXiv position papers; Planview, Kersten, Farley and Kim value-stream material |
| Non-English | One Russian query (Habr), one German (heise and trade press), one Ukrainian (DOU) |
| Originals via WebFetch | 31 pages fetched; 3 failed (DORA 2024 PDF, heise, dev.to) |

**Channels I also could not use:** Google Scholar, SSRN, IEEE Xplore and ACM DL search interfaces; web archives; LinkedIn. The index is US-only.

## 2. Sample verification against originals (13 candidates)

| ID | Routing | Date check | Rating check |
| --- | --- | --- | --- |
| C03 DORA 2025 | Accept | PDF carries "v. 2025.2" and no date; announcement date not re-checked | E1 quote on p.3 confirmed. E2 Partial is fair for the text read: p.4–5 say VSM "ensures that local productivity gains translate into measurable improvements". **Problem:** the extract ends at about p.52. See correction 6. |
| C05 Faros | Accept | 2025-07-23 confirmed, no update date | All quoted phrases confirmed. No requirements content, review as "human approval" only. Ratings confirmed. |
| C29 Bain 2025 | Accept | 2025-09-23 and all five authors confirmed | Quotes confirmed. Stages named run from discovery to maintenance, so E3 Yes is fair. E6 Yes is fair with the register's own caveat: no maintenance or full-lifecycle cost. No testable hypotheses, so E4 No is right. |
| C18 AWS Patzak | Accept | 2025-10-29 confirmed; modified 2025-11-05 not recorded | Quotes confirmed. The page also names requirements clarification and operations, so E3 Partial is fair and slightly conservative. |
| C04 DORA blog | Accept | Not re-fetched | Record read only. |
| C02 DORA gen-AI report | Hold | **Date is locatable: 2025-04-24.** See correction 3. | Announcement reports AI adoption associated with faster "code review speed and approval speed", which is contrary evidence for a review-specific E2. |
| C31 DevOps.com | Hold | No date in fetched text; confirmed undated | Theory of Constraints quote confirmed. Hold is right. |
| C37 Cutler | Hold | No date in fetched text; confirmed undated | Partial ratings fair. Hold is right. |
| C35 Jellyfish | Hold | 2025-06-18 confirmed | 95.5 h to 83.8 h confirmed; 5.1 h of the 13.7 h saved is review time. Contrary reading confirmed. |
| C14 Osmani | Context only | 2026-01-05 confirmed, so not before the cutoff | E5 Yes confirmed: review is "how teams share system context" and builds "shared context and ownership". |
| C20 CircleCI | Context only | 2025-09-19, updated 2025-10-02, confirmed | Quotes confirmed. E1 Yes and E2 Yes confirmed. |
| C32 Tavares | Context only | 2025-06-30 confirmed | Quotes confirmed. E5 Partial is fair: shared understanding is named, but review is not framed as two functions. |
| C54 He et al. | Accept | v1 2025-11-06 confirmed | Abstract confirms transient velocity gain and persistent complexity. E2 Yes fair, E1 Partial fair. |

C44 (dev.to) could not be fetched, so its missing year stays missing. No rating in the sample was found to be wrong for the text the primary read.

## 3. Omitted candidates

Ten objects are listed in Candidate Register form so they can be added, for example as a continuation register (precedent: `issue-111-2026-10-23-candidates-continuation.json`). Common fields for all ten:

- Search provenance: independent review, WebSearch general web index (US), 2026-11-28, original opened with WebFetch unless stated.
- Hypothesis comparison: PR-1 to PR-4; discriminating question is whether a dated pre-cutoff original states E1 and E2 for AI-assisted software.
- Funding: unknown unless stated. Replication: unavailable unless stated.
- E4 is No for all ten. No testable hypotheses with weakening observations were found in the text read.

### R01 — Kersten, "Generative Value Streams: When Code is not a Constraint"

| Field | Record |
| --- | --- |
| Citation | Mik Kersten (Planview), conference talk, DevOps Enterprise Summit Las Vegas, 2023 |
| Canonical URL | https://videos.itrevolution.com/watch/872728914/ |
| Canonical version | Video with transcript, IT Revolution video library, "2023 Vegas Talks on AI" playlist. Exact day not shown. |
| Query | "generative AI" software "value stream" bottleneck "theory of constraints" Planview OR "Mik Kersten" … (extended) |
| Relevance / Relationship | Direct. Supports PR-2 and PR-3; weakens PR-1 for E1+E2; widens PR-4 back to 2023. |
| Diagnostic assessment | Transcript: development is "only 8% of the end-to-end value delivery time"; "So 10xing that won't help in these organizations"; work is "stuck upstream and downstream of development teams"; "it's not enough to look at how much code was generated". Missing: exact date; whether Theory of Constraints is named. |
| Coverage | E1 Yes, E2 Yes (wait states, overload, bottlenecks), E3 Partial (end-to-end value stream), E5 No, E6 Partial (value to market) |
| Inclusion result / Reason | Held. Pre-cutoff by year, but the day and the transcript wording need checking. |
| Research entity / Conflicts | Planview. Inferred risk: sells value-stream management software. |
| Scope / External validity | Practitioner talk using vendor customer data; not an independent study. |
| Proposed routing | Hold, then Accept for Flow A once the date is fixed. Earliest located E1+E2 statement. |

### R02 — Böckeler, "Three things GenAI will not change about software delivery"

| Field | Record |
| --- | --- |
| Citation | Birgitta Böckeler, Thoughtworks, 2023 |
| Canonical URL | https://www.thoughtworks.com/insights/blog/generative-ai/three-things-GenAI-will-not-change-about-software-delivery |
| Canonical version | Blog post, displayed date 2023-11-29 |
| Query | Thoughtworks Böckeler "How much faster can coding assistants really make software delivery" (result list) |
| Relevance / Relationship | Direct. Supports PR-2; weakens PR-1 for E1+E2. |
| Diagnostic assessment | Section heading "Pitfall: Creating bottlenecks by boosting individual parts"; teams "spend only a little more than 30% of their time on coding"; "The focus, therefore, always has to be on the team and the collaborative system as a whole"; "Measure outcomes over outputs". The pitfall section also names backlog, shipping, maintenance and technical debt (helper-model paraphrase). |
| Coverage | E1 Yes, E2 Yes, E3 Partial (backlog, shipping, customer support, monitoring value), E5 No, E6 Partial (outcomes and value) |
| Inclusion result / Reason | Included. Dated, attributable, pre-cutoff, explicit E1 and E2. |
| Research entity / Conflicts | Thoughtworks. Inferred risk: consultancy selling delivery services. |
| Scope / External validity | Practitioner essay; cites a GitHub 2023 survey for the 30% figure. |
| Proposed routing | Accept for Flow A |

### R03 — Bain, "Beyond Code Generation: More Efficient Software Development"

| Field | Record |
| --- | --- |
| Citation | David Crawford, Bill Radzevych, Jue Wang, Purna Doddapaneni, Martin Goette; Bain & Company, Technology Report 2024 |
| Canonical URL | https://www.bain.com/insights/beyond-code-generation-more-efficient-software-development-tech-report-2024/ |
| Canonical version | Report chapter, displayed date 2024-09-25. Same-entity predecessor of C29, with two shared authors. |
| Query | Bain Technology Report 2024 "Beyond Code Generation" … |
| Relevance / Relationship | Direct. Supports PR-2; moves Bain's statement one year earlier than C29. |
| Diagnostic assessment | "efficiency improvements of about 10% to 15% on average"; "Developers spend about half their time writing and testing code"; "companies fail to monetize even these gains"; "they're unable to reposition the saved time and resources to productive uses". The word "bottleneck" does not appear. |
| Coverage | E1 Partial, E2 Partial (attenuation by share of time, no queue mechanism), E3 Partial (testing, documentation, CI/CD), E5 No, E6 Partial |
| Inclusion result / Reason | Included. Dated pre-cutoff original with partial E1 and E2. |
| Research entity / Conflicts | Bain & Company. Inferred risk: consultancy. |
| Scope / External validity | Consulting report; survey and client-experience basis not inspected. |
| Replication | Same-entity (C29) |
| Proposed routing | Accept for Flow A as one object with C29, or Context only |

### R04 — Zhang, "How much faster can coding assistants really make software delivery?"

| Field | Record |
| --- | --- |
| Citation | Sichu Zhang, Thoughtworks, 2025 |
| Canonical URL | https://www.thoughtworks.com/insights/blog/generative-ai/how-faster-coding-assistants-software-delivery |
| Canonical version | Blog post, displayed date 2025-02-18 |
| Query | Same as R02 |
| Relevance / Relationship | Direct for E2 (attenuation arithmetic). Contextualizes PR-2. |
| Diagnostic assessment | "Development work accounted for about 55% of the team's total time"; "an approximate cycle time improvement of about 8% in this particular case". No queue, review or debt mechanism in the text read. |
| Coverage | E1 Partial, E2 Partial, E3 No, E5 No, E6 No |
| Inclusion result / Reason | Included. Dated pre-cutoff; a quantified attenuation example five months before Faros. |
| Research entity / Conflicts | Thoughtworks; single-team case. Inferred risk: consultancy. |
| Proposed routing | Context only |

### R05 — IBS, «Как ИИ действительно влияет на продуктивность разработчика» (Russian)

| Field | Record |
| --- | --- |
| Citation | IBS company blog (account IBS_habrablog), Habr, 2025 |
| Canonical URL | https://habr.com/ru/articles/944508 |
| Canonical version | Blog post, displayed 2025-09-06; no sign of being a translation |
| Query | ИИ ассистенты кодирования "узкое место" код-ревью производительность … habr |
| Relevance / Relationship | Direct. Supports PR-4: a non-English statement of E1+E2 before the cutoff. |
| Diagnostic assessment | «ИИ-модели повышают производительность разработчиков, но не производительность компании»; «экономия времени в написании кода не означает ускорения всего жизненного цикла разработки продукта». Synthesis of other studies; which ones was not checked. |
| Coverage | E1 Yes, E2 Yes (bottleneck moves to review, testing and process, per helper summary), E3 Partial, E5 No, E6 No |
| Inclusion result / Reason | Included. Dated, attributable entity, pre-cutoff. |
| Research entity / Conflicts | IBS (IT services company); no individual author. Inferred risk: vendor blog. |
| Proposed routing | Context only |

### R06 — «Непопулярное мнение: ИИ не изменит IT» (Russian)

| Field | Record |
| --- | --- |
| Citation | "ulechka", Beget company blog, Habr, 2025 |
| Canonical URL | https://habr.com/ru/articles/918772 |
| Canonical version | Blog post, displayed 2025-06-16 |
| Query | Same as R05 |
| Relevance / Relationship | Adjacent. Contextualizes E2 and E3 (upstream constraint). |
| Diagnostic assessment | «Производительность разработки ограничена не скоростью написания кода, а скоростью уточнения требований и проверки гипотез». |
| Coverage | E1 Partial, E2 Partial, E3 Partial (requirements), E5 No, E6 No |
| Inclusion result / Reason | Included. Dated pre-cutoff; pseudonymous author on a company blog. |
| Proposed routing | Context only |

### R07 — GitLab, "AI Paradox" survey press release

| Field | Record |
| --- | --- |
| Citation | GitLab Inc., "GitLab Survey Reveals the 'AI Paradox,' Faster Coding Creates New Bottlenecks Requiring Platform Solutions", 2025 |
| Canonical URL | https://about.gitlab.com/press/releases/2025-11-10-gitlab-survey-reveals-the-ai-paradox/ |
| Canonical version | Press release, 2025-11-10. Full Global DevSecOps Report not inspected. |
| Query | GitLab 2025 DevSecOps report "AI paradox" … |
| Relevance / Relationship | Direct. Supports PR-2 and PR-4. |
| Diagnostic assessment | "While AI accelerates coding, fragmented toolchains and new compliance complexities are creating bottlenecks"; "DevSecOps professionals lose 7 hours per week to inefficient processes". The mechanism is toolchain fragmentation and compliance, not review capacity. |
| Coverage | E1 Yes, E2 Partial, E3 Partial (operations and security in scope), E5 No, E6 Partial |
| Inclusion result / Reason | Held. Press release only, as with C33 Harness. |
| Research entity / Conflicts | GitLab; survey vendor not checked. Inferred risk: the remedy named in the title is the publisher's product category. |
| Proposed routing | Hold |

### R08 — Forsgren, "Reducing Friction", QCon San Francisco 2025 keynote

| Field | Record |
| --- | --- |
| Citation | Nicole Forsgren, keynote, QCon San Francisco, November 2025; reported by Steef-Jan Wiggers, InfoQ |
| Canonical URL | https://www.infoq.com/news/2025/11/forsgren-reduce-ai-friction (secondary) |
| Canonical version | InfoQ news report dated 2025-11-18. Keynote recording not inspected. |
| Query | Nicole Forsgren "Frictionless" OR interview 2025 … |
| Relevance / Relationship | Direct. Supports PR-2 and PR-4. |
| Diagnostic assessment | InfoQ's wording: "code can be written in minutes, but in large organizations, deployment can still take months"; AI "only exposes and amplifies existing bottlenecks in deployment and organizational processes"; "this systemic friction prevents companies from realizing the value of their faster development cycles". Which words are Forsgren's is not established. |
| Coverage | E1 Yes, E2 Yes, E3 Partial, E5 No, E6 Partial |
| Inclusion result / Reason | Held. Secondary report; the keynote and the book *Frictionless* (Forsgren and Noda, 2025) need inspection. |
| Proposed routing | Hold |

### R09 — Huuck, "The Shifting Bottleneck Conundrum" (already screened, misdated)

| Field | Record |
| --- | --- |
| Citation | Ralf Huuck, Logilica, "The Shifting Bottleneck Conundrum: How AI Is Reshaping the Software Development Lifecycle", 2025 |
| Canonical URL | https://www.logilica.com/blog/the-shifting-bottleneck-conundrum-how-ai-is-reshaping-the-software-development-lifecycle |
| Canonical version | Company blog original, displayed 2025-12-09. The DZone copy dated 2026-03-10 in `screened_beyond_stop_rule` is a later syndication of the same article. |
| Query | IEEE Software OR "ACM Queue" … generative AI developer productivity "bottleneck" … (extended) |
| Relevance / Relationship | Direct. Supports PR-2 and PR-4. |
| Diagnostic assessment | "accelerating one phase of development merely exposes or creates bottlenecks elsewhere in the pipeline"; calls it the "shifting bottleneck paradox". Cites Bain, METR and DORA 2024. |
| Coverage | E1 Yes, E2 Yes, E3 Partial (review, testing, security, release, production debugging; planning and maintenance by quotation), E5 No, E6 Partial |
| Inclusion result / Reason | Included. Pre-cutoff original; the primary classified it as post-cutoff from the syndicated copy. |
| Research entity / Conflicts | Logilica. Inferred risk: sells engineering analytics. |
| Proposed routing | Context only |

### R10 — Bacchelli and Bird, "Expectations, Outcomes, and Challenges of Modern Code Review"

| Field | Record |
| --- | --- |
| Citation | Alberto Bacchelli, Christian Bird, ICSE 2013 |
| Canonical URL | https://2013.icse-conferences.org/content/expectations-outcomes-and-challenges-modern-code-review.html |
| Canonical version | Peer-reviewed conference paper, 2013 |
| Query | Bacchelli Bird "Expectations, Outcomes, and Challenges of Modern Code Review" … |
| Relevance / Relationship | Contextual general theory for E5, the same role C06 and C07 play for E2. Supports PR-3 for E5. |
| Diagnostic assessment | Abstract: "finding defects remains the main motivation for review, reviews are less about defects than expected" and "provide additional benefits such as knowledge transfer, increased team awareness, and creation of alternative solutions". Not about AI-assisted development. |
| Coverage | E5 Yes as general theory, not for AI; E1 to E4 and E6 No |
| Inclusion result / Reason | Excluded under the strategy (not about AI-assisted development); recorded as context. |
| Research entity / Funding | University of Lugano and Microsoft Research. Funding not checked. |
| Proposed routing | Context only |

### Searched for and not found before the cutoff

- **E4.** No pre-cutoff work with separately testable hypotheses and stated weakening observations for the delivery-system thesis. This agrees with the primary.
- **E5 for AI-generated code.** No pre-cutoff work stating review as both quality gate and shared understanding or ownership. The explicit statements located are C14 (2026-01-05) and later ones: Laycock, martinfowler.com, 2026-09-02; Houck, DX, 2026-08-05. Dorner et al., "Quo Vadis, Code Review?" (arXiv 2508.06879, v1 2025-08-09) concerns the future of review under automation; its abstract does not state the two functions and the body was not read.
- **Named entities with no qualifying pre-cutoff original found:** LinearB (blog located is 2026-06-04), Swarmia, Sourcegraph, Uplevel (2024 study covered in the press; original not opened), METR, GitClear commentary, IEEE Software, ACM Queue (the article located, "Eight Myths on Software Engineering and GenAI", was not dated or opened), DX (podcast located, not opened), Agoda (2026-03).
- **Not searched to any depth:** Japanese, Chinese, Polish, Spanish and French sources; conference talks from 2023–2024 other than Kersten's. These are missing measurements.

## 4. The precursor's scoring (report section 4)

Checked against https://dou.ua/forums/topic/57244/ as served on 2026-11-28.

- **Date.** The page shows «5 січня, 15:30» with no year. The year 2026 rests on the repository's own record (`issue-62-2026-10-21-provenance-audit.md`: comment anchors dated 08.01.2026) and not on the page. That audit also records that the current text "is not an immutable January snapshot". Section 4 scores today's text and should say so.
- **E1 Partial: agreed.** «Результатом є парадокс: індивідуальна продуктивність (кількість згенерованих рядків коду) злітає до небес,» confirmed, and «фічі, доставлені в продакшн» confirmed. The rest of the quoted sentence was confirmed only in paraphrase.
- **E2 Yes: agreed.** «процес рев’ю стає масивним «пляшковим горлечком»» and «Вони просто збільшують швидкість, з якою накопичують технічний борг» confirmed.
- **E3 Partial: agreed.** Production, support of existing systems and user needs are mentioned, not analysed as functions.
- **E4 Partial: not supported on the scale used elsewhere.** The article states no hypotheses and no weakening observations. C05, C18 and C29 also contain measurable claims and are rated No; C18's locator reads "Metrics proposed, not falsifiable hypotheses". The two Partial ratings in the register (C02, C03) rest on a named or statistically tested hypothesis. By the same rule the precursor is **No**.
- **E5 Partial: agreed, with a condition.** «Сеньйор, який діє як «воротар» якості (gatekeeper)» states the quality-gate function only. The knowledge-loss passage concerns dismissing people, not review. This matches the rule applied to C49 (gate plus accountability, Partial). That rule should be written down.
- **E6 Yes: agreed.** «Вартість трансформації», «фальшива економія» and «Вимірюйте цінність, а не обсяг» confirmed. This is transition economics and value measurement; like Bain, it does not develop full maintenance and operations cost.

After the E4 change the precursor reads P, Y, P, N, P, Y. On this scale that is narrower coverage than Bain 2025 (Y, Y, Y, N, N, Y) and close to AWS Patzak (Y, Y, P, N, N, Y). The closing sentence of section 4 stays true and becomes more important: the six-element form belongs to the repository's 2026 work, not to the January article.

## 5. Routing, deduplication, missing measurement

- **Routing criteria are not declared.** The strategy defines inclusion but not what separates "Accept for Flow A" from "Context only". C12, C20 and C48 are dated, attributable, pre-cutoff and rated E1 Yes and E2 Yes, yet are context only, while C54 (E1 Partial) is accepted. The reasons given ("derivative of C05", "vendor content marketing") are sensible but not in the frozen criteria. Section 5 counts these works toward "at least eight entities", so the conclusion is unaffected. The rule needs stating.
- **Accept count.** "Accept for Flow A 7" lists seven IDs but six objects, because C03 and C04 are one object.
- **C53** meets the written inclusion criteria (dated, pre-cutoff, E2 Partial as contrary evidence) but is marked Excluded with the reason "Does not state E1 or E2". The rating and the reason disagree.
- **Deduplication.** One error: the Huuck article (R09). No other duplicate or mis-versioned record was found in the sample. C03 and C04 as one object, and C11, C12 and C13 as separate Osmani objects, are handled correctly.
- **Stop rule.** The 60-candidate cap was reached with 18 slots taken by post-cutoff works and 5 by works of undetermined date. Pre-cutoff works that bear directly on the question were left out. The strategy allowed this, but the report should say the cap was a binding limit.
- **Missing measurement.** The table legend merges "No" and "not read" into "N". For C08, C10 and C42 every "N" is an unread original. The statement "E5: none before the cutoff" depends on "N" values, so the table should show unread cells differently.
- **DORA 2025 access depth.** My fetch of the same PDF returned 117,615 characters, and the last segment covers about pages 46 to 52. The extract does not contain the value stream management chapter or anything after it. The register's wording ("the VSM chapter (p.73) and the capabilities chapter (p.49) were not fully extracted") understates this: the capabilities chapter is readable to p.52, and everything from about p.53 is unread. C03's E2, E3 and E5 ratings are missing measurements for that part of the report. E2 could be Yes once the VSM chapter is read; the same-object blog C04 already supplies E2 Yes.
- **Contrary evidence** is visible in section 5 and is not overstated. One addition: the DORA 2025-04-24 announcement reports faster code review and approval with AI adoption.
- **Boundary.** No candidate is treated as accepted evidence, and no claim, source status or map is changed. Respected.

## 6. Rival accounts and wordings

**PR-2 fits, and more strongly than the report says.** The discriminating observation is met by originals from 2023 (R01, R02), not only from July 2025.

**PR-4 fits, but its framing needs widening.** The record is not "several near-simultaneous formulations in late 2025". It is a continuous line of statements from at least 2023, growing dense from mid-2025, including at least one non-English one. "No single originator is located" stands.

**PR-3 is understated.** Section 5 says Theory of Constraints applications "could not be dated". R01 is a 2023 application of value-stream and constraint reasoning to AI code generation by the author of a flow framework, and R02 names the bottleneck pitfall in 2023. For E5, R10 shows the two functions of review are established general theory from 2013. PR-3 fits for E1, E2 and the content of E5. The J-curve finding (no pre-cutoff application to AI coding located) was not re-tested here.

**PR-1 survives only in the narrow form the report gives, and slightly narrower.** No located pre-cutoff work combines E1 to E6, and none states E4. For E5, the element itself predates AI, and an independent AI-specific statement (C14) appeared on the same day as the precursor. The precursor itself states neither E4 nor the second half of E5.

**No overreach against the project was found.** The report does not infer copying or influence, keeps "earliest located" bounded, and reports contrary evidence on the mechanism. The overreach found runs the other way, and it is small: dating the prior statements to 2025, and E4 Partial for the precursor.

**Wordings.**

- **The maintainer's intended claim** ("first to put forward a systemic thesis and explain the mechanism") is not supported. The corrected record contradicts it more clearly than the primary record does: thesis and mechanism were public from 2023.
- **W1** is accurate about the six-element combination but misdates the prior statements ("already stated in 2025"). It also needs section 4 alongside it, as the report says. Usable after correction 10.
- **W2** is the wording the record supports best, after two changes: "in 2025" becomes "since at least 2023", and the contribution list is tightened. Bain and AWS already treat value realization as the endpoint (E6 Yes), and the two functions of review are 2013 theory. What is not located elsewhere is the falsifiable decomposition (E4), and the combination of all six. See correction 11.
- **W3** follows from the record and is the safest. It should not imply that DORA 2025 is the only or the earliest lineage.

## 7. Numbered corrections

1. **`issue-145-2026-11-28-candidates.json`** (or a new `issue-145-2026-11-28-candidates-continuation.json`): add R01 to R10 from section 3 with full register fields. Re-open each original and confirm the ratings before use.
2. **`issue-145-2026-11-28-queries.json`**, `screened_beyond_stop_rule`, entry "Shifting bottleneck: how AI is reshaping the SDLC": replace the note "Post-cutoff" with the fact that the DZone copy (2026-03-10) is a syndication of the Logilica original dated 2025-12-09, and move the object into the register as R09.
3. **`candidates.json`, C02**: set `publication_date` to 2025-04-24 and `pre_cutoff` to true, with `date_established_by` the Google Cloud announcement by Nathen Harvey (https://cloud.google.com/blog/products/ai-machine-learning/sharing-new-dora-research-for-gen-ai-in-software-development). Rewrite the hold reason, since the date is no longer the obstacle. Update the C02 row in report section 2 and the "C02 has no publication date" line in section 6.
4. **`discovery-report.md`, section 3**: correct the earliest-located table. E1 and E1+E2: Kersten 2023 (day not established) and Böckeler 2023-11-29, with Faros 2025-07-23 as the earliest located with company-level data. E2 earlier partials: add Bain 2024-09-25 and Zhang 2025-02-18. E6 earlier partial: Bain 2024-09-25. Replace "then at least seven other entities from August to December 2025" with a count that includes the added candidates.
5. **`discovery-report.md`, section 4**: change E4 from Partial to No, or state a scale rule under which the article earns Partial and C05, C18 and C29 do not. Change the summary sentence to match. Add that the page shows no year, that 2026 rests on the #62 provenance record, and that the scoring is of the current text, which is not an immutable January snapshot.
6. **`candidates.json`, C03** `access_depth`, and **`discovery-report.md` section 6**: state that the extract ends at about p.52 and that the VSM chapter and all later chapters are unread. Mark C03's E2, E3 and E5 as carrying missing measurement for that part. Read the VSM chapter by another route before C03 enters Flow A.
7. **`discovery-report.md`, section 5, PR-3 paragraph**: replace "Theory of Constraints applications were found but could not be dated" with the dated 2023 value-stream application (R01) and the 2023 bottleneck statement (R02), and add that the two functions of review are prior general theory (R10).
8. **`discovery-report.md`, section 5, PR-2 and PR-4 paragraphs**: extend the date range to 2023–2025 and reword PR-4 so it does not rest on "between July and December 2025".
9. **`discovery-report.md`, section 5, PR-1 paragraph**: add that C14 states E5 explicitly on the cutoff day, and that the precursor states neither E4 nor the shared-understanding half of E5.
10. **`discovery-report.md`, section 7, W1**: replace "The core thesis and mechanism were already stated in 2025 by Faros AI, Bain, AWS and DORA" with wording that dates them from at least 2023 (Planview, Thoughtworks) and widely in 2025. Update the query and candidate counts after the correction round, and drop "English web index" if non-English queries are added to the log.
11. **`discovery-report.md`, section 7, W2**: replace "was stated publicly in 2025 by DORA, Faros, Bain and others" with "has been stated publicly since at least 2023". Reword the contribution so it does not present the two functions of review or a value endpoint as new in themselves. Suggested: "This project's contribution is narrower: it combines these elements in one framework and adds separately testable hypotheses for each delivery function, with stated weakening observations. We located no earlier work that does this."
12. **`discovery-report.md`, sections 1 and 2**: state the rule that separates "Accept for Flow A" from "Context only" and apply it to C12, C20, C48 and C54. Write "7 candidate IDs, 6 objects". Resolve C53 (Excluded with E2 Partial). State the rule that separates E5 Partial from No.
13. **`discovery-report.md`, sections 1, 2 and 6**: mark unread cells (C08, C10, C42, and C03 beyond p.52) differently from "No" in the coverage table. State that the 60-candidate cap was binding and that 18 slots went to post-cutoff works and 5 to works of undetermined date. Update the blind spots: Russian, German and Ukrainian were sampled with one query each in this review; the DORA 2024 PDF also failed for the reviewer; Scholar, SSRN, IEEE, ACM and web archives remain unsearched.

After these corrections the search and register must go through independent review again. The primary searcher cannot confirm its own corrections.
