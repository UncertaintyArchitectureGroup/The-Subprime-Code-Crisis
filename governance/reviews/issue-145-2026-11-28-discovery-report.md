# Issue #145 R0 — Flow E discovery report: prior art for the delivery-system thesis

Owner: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145). Search date: 2026-11-28. Correction date: 2026-11-28. Primary searcher: Claude agent session (Opus 5.5). Strategy: [`issue-145-2026-11-28-strategy.md`](issue-145-2026-11-28-strategy.md), frozen at `d4e91d6`, SHA-256 `d6974dc1cf115d37d1f219d724a52c05fb2fa8544dfad9599c5f616f5589e5fc`. Data: [`issue-145-2026-11-28-queries.json`](issue-145-2026-11-28-queries.json) (57 primary queries, 8 recorded reviewer queries, and correction-pass logs: round 1 with 1 query and 2 fetch actions, round 2 with 3 queries and 1 fetch action), [`issue-145-2026-11-28-candidates.json`](issue-145-2026-11-28-candidates.json) (C01–C60) and [`issue-145-2026-11-28-candidates-continuation.json`](issue-145-2026-11-28-candidates-continuation.json) (R01–R13). Every record carries every Candidate Register field and an E1–E6 locator. Review records: [`issue-145-2026-11-28-independent-search-review.md`](issue-145-2026-11-28-independent-search-review.md) (first review) , [`issue-145-2026-11-28-independent-search-rereview.md`](issue-145-2026-11-28-independent-search-rereview.md) (repeat review) and [`issue-145-2026-11-28-independent-search-review-3.md`](issue-145-2026-11-28-independent-search-review-3.md) (third review).

**Status.** Primary screening is complete. The Independent Search Review returned "Corrections required". Round 1 of corrections followed. The repeat Independent Search Review also returned "Corrections required", with five discrepancies. Round 2 followed. The third Independent Search Review returned "Corrections required", with three discrepancies. This version applies all three rounds; see section 8. A further Independent Search Review is pending; the third review says it can be limited to its three items. The primary searcher cannot confirm its own corrections. Nothing here is accepted evidence. Nothing here changes a report claim, a source status or a map. "Earliest located" never means "first". No copying, influence or intent is inferred from any order of dates.

## 1. Method

- The primary searcher ran all six query families through the general web index (US): 53 standard and 4 extended queries, all in English.
- The independent reviewer ran 24 more searches, including one Russian, one German and one Ukrainian query. The 8 queries that located R01–R10 are recorded in `queries.json` under `independent_review_queries`, in the abbreviated form the review record gives.
- The repeat reviewer ran 8 more omission searches on E4 and E5. Its record does not give their text, so they are noted in `queries.json` under `repeat_review_queries` and are not counted as recorded queries. They located R11–R13. In correction round 2 the primary searcher located each again (CQ02–CQ04).
- Originals were opened with WebFetch where possible. In correction round 1, every R01–R10 original and the C02 announcement were re-opened before their entries were written. In round 2, the R11–R13 originals were re-opened before their entries were written. In round 3, the C52 v3, C53 v1, C23 v1 and v3, C54 v2, R12 v1 and R13 v1 PDFs were re-opened before any rating or figure was changed. Quotes come from WebFetch extracts and must be checked word for word in Flow A.
- Existing registrations were checked to avoid duplicates. P-2025-03, M-1984-01 and P-2026-01 are already registered and have no newer version, so nothing routes to Flow C.
- **Stop rule.** The 60-candidate cap was reached and was a binding limit. 18 of the 60 slots went to post-cutoff works. 5 went to works of undetermined date (C02, C31, C37, C44, C60); C02 has since been dated. Pre-cutoff works that bear directly on the question were left out. Ten objects screened after the cap are in `screened_beyond_stop_rule`. One of them, the Huuck article, was misdated through a syndicated copy and is now R09. R01–R10 were added from the first independent review and R11–R13 from the repeat review, not by extending the primary search.

**Rating rules.**

- Y = Yes, P = Partial, N = No: the element was not found in the text read.
- U = not read: the text could not be read. That is missing measurement, not measured absence. In the JSON these cells carry the rating "Not read". This legend (U and X/U) was not in the frozen strategy. It was written at the correction stage.
- X/U (for example P/U) = the rating holds for the part read; another part of the work is unread. This applies to C03 beyond about p.52.
- Other partial reads (for example "first portion" of a PDF) are stated in each record's `access_depth`.

**E4 rule.** This rule was not in the frozen strategy. It was written at the correction stage (round 1), narrowed in round 2 and applied to the bodies of the empirical studies in round 3; see section 8. Yes: the work states separately testable hypotheses for the delivery-system thesis and observations that would weaken them. Partial: the work itself states a hypothesis, in its own words, and may test it, but does not decompose the thesis or state weakening observations (C02 vacuum hypothesis; C03, which states and tests its own hypotheses, p.38 and p.45; C52, hypotheses H1–H5, tested in its results section; C53 v1, null hypotheses H01–H04, section 4.2.1). The hypothesis need not concern E1 or E2. No: measurable claims or proposed metrics only, or nothing. A statistical or causal estimate without a hypothesis the work itself states is a measurable claim, and so is No. This covers C05, C18 and C29, and also the empirical studies C23, C54 and R12. Research questions without a stated expected result are not hypotheses under this rule (R12, C54).

**E5 rule.** This rule was not in the frozen strategy. It was written at the correction stage (round 1). Yes: the text states review as both a quality or risk gate and a means of shared understanding, knowledge transfer or ownership. Partial: review is treated as more than a capacity cost, and the text states one of the two functions. That is either the quality or risk gate, including human accountability for it (C49, R09, the precursor), or understanding, knowledge or ownership (C32, C24). Partial also covers texts that name both but do not tie the second to review (C45). No: review appears only as a capacity cost, delay or bottleneck, or not at all in the text read.

**Accept-versus-Context rule.** This rule was not in the frozen strategy. It is written here at the correction stage, to state the rule the primary routing followed, and it is applied to every Included candidate. An Included candidate that is not already registered or owned by another register routes to "Accept for Flow A" when at least one of these holds:

- A1. It is a primary original with its own data or method (survey, telemetry, experiment, repository study) and rates Yes on E1 or E2. (C03 with C04, C05, C29, C54)
- A2. It rates Yes on E1 and E2 and Yes on at least one of E3–E6. (C18, C29)
- A3. It is the earliest located dated Yes for an element or combination in section 3. This covers each earliest-located entry named in the "Yes" column of section 3, with the qualifier stated there. (R02; R11 and R12 for E5; R01 qualifies but is held for its date)
- A4. It is a must-screen work named in #145 and rates at least Partial on E1 and E2. (C01, C03)

All other Included candidates are "Context only". This covers derivative syntheses, essays and vendor posts without own data that meet none of A1–A4, and objects owned elsewhere. Applied to the cases the reviewer named:

- C12 (Y, Y, P, N, N, P): Context only. A synthesis of C05, with no own data, and no Yes beyond E2.
- C20 (Y, Y, P, N, N, P): Context only. Vendor post with no own data, and no Yes beyond E2.
- C48 (Y, Y, P, N, N, N): Context only. Personal essay with no own data, and no Yes beyond E2.
- C54 (P, Y, N, N, N, N): Accept under A1. An empirical repository study with E2 Yes. E1 Partial does not block A1.
- C53: corrected from Excluded to Included. It addresses E2 as contrary evidence, and unfavourable relevance is not an exclusion reason. It stays Context only because it is already a #111 Select lead, which owns its routing.
- R03 (Bain 2024, all Partial): Context only. Flow A for C29 should record it as the earlier same-entity version.
- R11 (GitHub Blog, N, P, N, N, Y, N): Accept under A3. It is the earliest located dated E5 Yes that applies both functions of review to AI-assisted development. GitHub sells the product the article promotes; that is recorded as a conflict, not a reason to change routing.
- R12 (Cihan et al., N, P, N, N, Y, P): Accept under A3. It is the earliest located dated E5 Yes in a work on AI-assisted development. Its E5 statement is background on review's purpose, in a study of AI as reviewer. The paper does not say whether the reviewed changes were written by people or with AI; reading them as human-written is the searcher's inference. Flow A should weigh it as such. Four co-authors work at Beko, where the tool was deployed, and the paper has no funding statement; that is recorded as a conflict, not a reason to change routing. The repeat review proposed context only; rule A3 as written gives Accept.
- R13 (Dorner et al. v1, N, P, N, N, Y, N): Context only. It meets none of A1–A4. The repeat review proposed Hold because the body was unread; the v1 body was read in round 2, so no access reason remains.

Hold is used when a candidate would otherwise route to Accept or Context but its date, attribution or access is not yet established.

## 2. Coverage table

Dates are displayed or metadata dates. Cutoff: before 2026-01-05. Legend as in section 1: Y, P, N, U (not read), X/U (part unread).

| ID | Work | Date | Pre-cutoff | E1 | E2 | E3 | E4 | E5 | E6 | Routing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C01 | Nathen Harvey, Derek DeBellis; DORA / Google Cloud, Announcing the 2024 DORA … | 2024-10-22 | Yes | P | P | N | N | N | N | Accept for Flow A |
| C02 | Derek DeBellis, Kevin M. Storer, Daniella Villalba, Nathen Harvey, Sarah D'An… | 2025-04-24 | Yes | P | P | N | P | N | P | Hold |
| C03 | DORA / Google Cloud (announcement by Nathen Harvey, Derek DeBellis), State of… | 2025-09-23 | Yes | Y | P/U | P/U | P | N/U | P | Accept for Flow A |
| C04 | Nathen Harvey, Allison Park; DORA / Google Cloud, From adoption to impact: Pu… | 2025-12-09 | Yes | Y | Y | P | N | N | N | Accept for Flow A |
| C05 | Faros AI (Faros Research), The AI Productivity Paradox Report 2025 | 2025-07-23 | Yes | Y | Y | P | N | N | P | Accept for Flow A |
| C06 | Erik Brynjolfsson, Daniel Rock, Chad Syverson, The Productivity J-Curve: How … | 2018-10 (NBER WP); 2021-01 (AEJ: Macro) | Yes | P | P | N | N | N | P | Context only |
| C07 | Eliyahu M. Goldratt, Jeff Cox, The Goal: A Process of Ongoing Improvement | 1984 | Yes | N | N | N | N | N | N | Context only |
| C08 | Nick Vigier, Subprime Code: How Vibe Coding Could Trigger the Next Great (cri… | 2025-09-16 | Yes | P | U | U | U | U | U | Hold |
| C09 | Richard Ewing, The Subprime Code Crisis: What Happens When Unverified AI Code… | 2025-11-12 (displayed date in earlier repository review); current page content is 2026 | Yes | N | P | N | N | N | P | Hold |
| C10 | Igor Światowski, The Subprime Code Crisis Has Started | 2025-12-16 (profile listing, per repository record) | Yes | U | U | U | U | U | U | Hold |
| C11 | Addy Osmani, The 70% problem: Hard truths about AI-assisted coding | 2024-12-04 | Yes | P | P | P | N | N | N | Context only |
| C12 | Addy Osmani, The reality of AI-Assisted software engineering productivity | 2025-08-16 | Yes | Y | Y | P | N | N | P | Context only |
| C13 | Franciska Dethlefsen (Zed), reporting a talk by Addy Osmani, AI and the 70% p… | 2025-11-06 | Yes | P | P | N | N | N | N | Context only |
| C14 | Addy Osmani, Code Review in the Age of AI | 2026-01-05 | No | P | Y | N | N | Y | N | Context only |
| C15 | Gergely Orosz (The Pragmatic Engineer; byline metadata Ivan Klaric), The Puls… | 2026-07-23 | No | N | P | N | N | P | N | Context only |
| C16 | Birgitta Böckeler, Alessio Ferri, Martin Fowler; Thoughtworks, AI-first softw… | 2025-05 | Yes | P | P | P | N | N | P | Context only |
| C17 | Thoughtworks Technology Advisory Board, Complacency with AI-generated code (T… | 2024-10-23 (first); 2025-04; 2025-11 | Yes | N | P | N | N | P | N | Context only |
| C18 | Matthias Patzak, AWS Executive in Residence, Measuring the impact of AI assis… | 2025-10-29 | Yes | Y | Y | P | N | N | Y | Accept for Flow A |
| C19 | Matthias Patzak, AWS, Your AI coding assistants will overwhelm your delivery … | 2026-01-07 | No | Y | Y | P | N | N | P | Context only |
| C20 | Jacob Schmitt, CircleCI, AI is speeding up coding. Delivery is the new bottle… | 2025-09-19 | Yes | Y | Y | P | N | N | P | Context only |
| C21 | Evan Meagher, Amdahl's law and agentic coding | 2026-01-30 | No | Y | Y | P | N | N | N | Context only |
| C22 | Fernando Bordallo, Atlassian, How Amdahl's law still applies to modern-day AI… | 2026-04-03 | No | Y | Y | N | N | N | N | Context only |
| C23 | Feiyang (Amber) Xu, Poonacha K. Medappa, Murat M. Tunc, Martijn Vroegindeweij… | 2025-10-11 (v1) | Yes | P | Y | N | N | N | P | Context only |
| C24 | The New Stack (no byline; Harjot Gill of CodeRabbit interviewed by Alex Willi… | 2025-05-27 | Yes | N | P | N | N | P | P | Context only |
| C25 | The New Stack (no byline; reports Sonar State of Code survey), The AI verific… | 2026-01-12 | No | P | Y | N | N | N | N | Context only |
| C26 | Chris Stokel-Walker, LeadDev, You can't verify all the AI-generated code | 2026-03-03 | No | N | P | N | N | P | N | Context only |
| C27 | Patrick Farry (InfoQ); Ox Security; Ana Bildea (Medium), AI-Generated Code Cr… | 2025-11-18 (InfoQ); Ox report late Oct 2025 (day unknown) | Yes | P | P | N | N | N | N | Hold |
| C28 | Ganesh Hananda, TypeDB, The new economics of code: verification is the new bo… | 2026-06-10 | No | N | Y | N | N | N | P | Context only |
| C29 | Purna Doddapaneni, Bill Radzevych, Steven Breeden, Bharat Bansal, Tanvee Rao;… | 2025-09-23 | Yes | Y | Y | Y | N | N | Y | Accept for Flow A |
| C30 | The New Stack (no byline), The AI code bottleneck myth | 2026-07-16 | No | P | P | N | N | N | N | Context only |
| C31 | DevOps.com (author not shown), The coding assistant bottleneck: applying the … | Unknown | unknown | Y | Y | P | N | N | P | Hold |
| C32 | Pedro Tavares, Writing Code Was Never The Bottleneck | 2025-06-30 | Yes | P | Y | N | N | P | N | Context only |
| C33 | Harness (survey by Coleman Parkes), Harness Report Reveals AI Velocity Parado… | 2025-09-30 | Yes | Y | Y | P | N | N | P | Hold |
| C34 | Abi Noda (DX, Engineering Enablement), Why aren't AI productivity gains higher? | 2026-03-19 | No | Y | P | P | N | N | N | Context only |
| C35 | Nicholas Arcolano, Jellyfish, AI Use in Engineering Up 260% YoY, According to… | 2025-06-18 | Yes | N | P | N | N | N | N | Hold |
| C36 | Tim Anderson, DevClass, Research: AI can help or hinder software development,… | 2025-12-11 | Yes | P | N | N | N | N | N | Context only |
| C37 | The Beautiful Mess newsletter (author inferred as John Cutler; no byline in f… | Unknown | unknown | P | P | N | N | N | N | Hold |
| C38 | David Sabine, Scrum.org, The Bottleneck Has Moved | 2026-11-04 | No | Y | P | P | N | N | N | Context only |
| C39 | Michael Coté, VMware Tanzu, After Code Generation | 2026-01-28 | No | Y | Y | P | N | N | N | Context only |
| C40 | Gaurav Gaur, HackerNoon, AI Productivity Myths: Lessons from the Real World #2 | 2026-10-21 | No | P | Y | N | N | N | N | Context only |
| C41 | Charlotte Relyea, Martin Harrysson, Matt Linderman; McKinsey & Company, Unloc… | 2025-11-03 | Yes | P | N | P | N | N | P | Context only |
| C42 | Gene Kim, Steve Yegge (IT Revolution), Vibe Coding: Building Production-Grade… | 2025 (exact release date not established) | Yes | U | U | U | U | U | U | Hold |
| C43 | Borna Almasi, Georgian AI Lab, Review is the new bottleneck: how teams are ha… | 2026-07-21 | No | N | Y | N | N | N | N | Context only |
| C44 | Bala Paranj, DEV Community, Fallacies of GenAI Development #1: Faster Code Ge… | Unknown (May 28; year not shown) | unknown | Y | Y | N | N | N | N | Hold |
| C45 | Werner Vogels, Amazon, AWS re:Invent 2025 closing keynote ('the renaissance d… | 2025-12-04 (inferred) | Yes | N | P | N | N | P | N | Hold |
| C46 | Kent Beck, Augmented Coding: Beyond the Vibes | 2025-06-25 | Yes | N | P | N | N | N | N | Context only |
| C47 | Stephan Schmidt, Limits to AI Productivity Gains | 2025-04-03 | Yes | N | P | N | N | N | N | Context only |
| C48 | Colton Voege, No, AI is not Making Engineers 10x as Productive (curing your A… | 2025-08-05 | Yes | Y | Y | P | N | N | N | Context only |
| C49 | Simon Willison, Your job is to deliver code you have proven to work | 2025-12-18 | Yes | N | P | N | N | P | N | Context only |
| C50 | Jennifer Riggins, LeadDev, Writing code was never the bottleneck | 2025-08-04 | Yes | P | P | P | N | P | N | Context only |
| C51 | Andrew Boyagi, Atlassian, Atlassian research: AI adoption is rising, but fric… | 2025-07-09 | Yes | P | P | N | N | N | N | Context only |
| C52 | Elise Paradis et al. (Google), How much does AI impact development speed? An … | 2024-10-16 (v1) | Yes | N | N | N | P | N | N | Context only |
| C53 | Markus Borg et al. (CodeScene, Equal Experts, Lund University), Echoes of AI:… | 2025-07-01 | Yes | N | P | N | P | N | N | Context only |
| C54 | Hao He, Courtney Miller, Shyam Agarwal, Christian Kästner, Bogdan Vasilescu, … | 2025-11-06 (v1) | Yes | P | Y | N | N | N | N | Accept for Flow A |
| C55 | Thoughtworks; Rob Zuber (CircleCI), Rickey Zachary, The velocity trap: Why ge… | 2026-04-08 | No | Y | Y | N | N | N | P | Context only |
| C56 | Rachel Laycock, Thoughtworks, AI changed the constraint; now what? (CTO Refle… | 2026-08 | No | P | P | P | N | N | P | Context only |
| C57 | Lumenalta, Why AI-assisted coding does not fix enterprise delivery bottlenecks | 2026-02-24 | No | Y | Y | P | N | N | P | Context only |
| C58 | Eric D. Brown, The AI Coding Paradox | 2026-01-19 | No | Y | Y | N | N | N | N | Context only |
| C59 | Charlotte Brandebusemeyer, Tobias Schimmer, Bert Arnrich, Developers' Experie… | 2025-12 (arXiv id 2512; exact day not shown) | Yes | N | N | N | N | N | N | Reject |
| C60 | DevOps.com (author not shown), GenAI in software development: does it really … | Unknown | unknown | N | N | N | N | N | P | Reject |
| R01 | Mik Kersten (CTO, Planview), Generative Value Streams: When Code is not a Co… | 2023 (day not established) | Yes | Y | Y | P | N | N | P | Hold |
| R02 | Birgitta Böckeler, Thoughtworks, Three things GenAI will not change about so… | 2023-11-29 | Yes | Y | Y | P | N | N | P | Accept for Flow A |
| R03 | David Crawford, Bill Radzevych, Jue Wang, Purna Doddapaneni, Martin Goette;… | 2024-09-25 | Yes | P | P | P | N | N | P | Context only |
| R04 | Sichu Zhang, Thoughtworks, How much faster can coding assistants really make… | 2025-02-18 | Yes | P | P | N | N | N | N | Context only |
| R05 | IBS company blog (account IBS_habrablog), Habr; no individual author, Как ИИ… | 2025-09-06 | Yes | Y | Y | P | N | N | N | Context only |
| R06 | "ulechka" (pseudonymous), Beget company blog, Habr, Непопулярное мнение: ИИ… | 2025-06-16 | Yes | P | P | P | N | N | N | Context only |
| R07 | GitLab Inc. (survey by The Harris Poll), GitLab Survey Reveals the 'AI Parad… | 2025-11-10 | Yes | Y | P | P | N | N | P | Hold |
| R08 | Nicole Forsgren (keynote); reported by Steef-Jan Wiggers, InfoQ, First Keyno… | 2025-11-18 (InfoQ report) | Yes | Y | Y | P | N | N | P | Hold |
| R09 | Logilica (no byline on the original; Ralf Huuck, CEO, named after the refere… | 2025-12-09 | Yes | Y | Y | P | N | P | P | Context only |
| R10 | Alberto Bacchelli, Christian Bird, Expectations, Outcomes, and Challenges of… | 2013-05 | Yes | N | N | N | N | Y | N | Context only |
| R11 | Elle Shwer, GitHub Blog, Code review in the age of AI: Why developers will a… | 2025-07-14 | Yes | N | P | N | N | Y | N | Accept for Flow A |
| R12 | Umut Cihan, Vahid Haratian, Arda İçöz et al., Automated Code Review In Practice | 2024-12-24 (v1) | Yes | N | P | N | N | Y | P | Accept for Flow A |
| R13 | Michael Dorner, Andreas Bauer, Darja Šmite et al., Quo Vadis, Code Review? Exp… | 2025-08-09 (v1) | Yes | N | P | N | N | Y | N | Context only |

Routing, 73 records: Accept for Flow A 10 candidate IDs, 9 objects (C01; C03 with C04 as one object; C05; C18; C29; C54; R02; R11; R12). Route to Flow C 0. Hold 15 (12 earlier, plus R01, R07, R08). Context only 46 (39 earlier, plus R03, R04, R05, R06, R09, R10, R13). Reject 2. Before round 1 the Accept line read "7", which was 7 candidate IDs and 6 objects. Before round 2 it read 8 candidate IDs and 7 objects, over 70 records.

## 3. Earliest located pre-cutoff works

"Earliest located" is bounded by the channels in section 1. It is not "first". The right-hand column lists other dated pre-cutoff partial statements, earliest first.

| Element or combination | Earliest located "Yes" | Other pre-cutoff partial statements located |
| --- | --- | --- |
| E1 whole-system thesis | Kersten, Planview, 2023, day not established (R01, Hold); Böckeler, Thoughtworks, 2023-11-29 (R02). Earliest located with company-level data: Faros AI, 2025-07-23 (C05). | Bain, 2024-09-25 (R03); DORA 2024 blog, 2024-10-22 (C01); Zhang, Thoughtworks, 2025-02-18 (R04); DORA gen-AI report, 2025-04-24 (C02) |
| E2 mechanism | Kersten, 2023 (R01, Hold); Böckeler, 2023-11-29 (R02). Then Tavares, 2025-06-30 (C32), and system-level Amdahl framing in Faros, 2025-07-23 (C05). | Bain, 2024-09-25 (R03); DORA 2024 batch size, 2024-10-22 (C01); Osmani, 2024-12-04 (C11); Cihan et al. (review closure time rose with an AI review tool), 2024-12-24 (R12); Zhang, 2025-02-18 (R04); Schmidt (Amdahl, individual level), 2025-04-03 (C47) |
| E3 complete SDLC | Bain, 2025-09-23 (C29) | Kersten, 2023 (R01); Böckeler, 2023-11-29 (R02); Bain, 2024-09-25 (R03); Osmani, 2024-12-04 (C11); Thoughtworks Perspectives 36, 2025-05 (C16) |
| E4 falsifiable decomposition | None located | Four pre-cutoff works state and test hypotheses of their own, but none decomposes the delivery-system thesis or states weakening observations for it: Paradis et al., task-level hypotheses H1–H5, 2024-10-16 (C52); DORA gen-AI report names the "vacuum hypothesis", 2025-04-24 (C02, Hold); Borg et al., null hypotheses H01–H04 in a preregistered experiment, v1 section 4.2.1, 2025-07-01 (C53); DORA 2025 states and tests its own hypotheses, 2025-09-23 (C03). Works that estimate effects statistically but state no hypothesis of their own rate No under the E4 rule (section 1): DORA 2024 blog, 2024-10-22 (C01); Cihan et al., 2024-12-24 (R12); Faros, 2025-07-23 (C05); Xu et al., 2025-10-11 (C23); He et al., 2025-11-06 (C54). C01 was rated on the blog only, because the DORA 2024 PDF did not load, and C05 on the landing page only, because the report PDF was not read; for those two the No is not measured absence in the full reports. Under the broader round-1 wording ("tests one statistically") these five would be Partial. |
| E5 review as quality plus ownership | Cihan et al., arXiv v1, 2024-12-24 (R12): both functions stated as review's purpose, in a study of an AI review tool. The paper does not apply them to AI-written code and does not say who or what wrote the reviewed changes; reading them as human-written is the searcher's inference. Shwer, GitHub Blog, 2025-07-14 (R11): the earliest located that applies both functions to AI-assisted development. Dorner et al., arXiv v1, 2025-08-09 (R13). Osmani (C14) is dated 2026-01-05, the cutoff day, so it is not pre-cutoff. As general theory, not for AI: Bacchelli and Bird, ICSE 2013 (R10). | Thoughtworks Radar, 2024-10-23 (C17); The New Stack / CodeRabbit, 2025-05-27 (C24); Tavares, 2025-06-30 (C32); LeadDev, 2025-08-04 (C50); Vogels, 2025-12-04, inferred (C45); Logilica, 2025-12-09 (R09); Willison, 2025-12-18 (C49) |
| E6 lifecycle economics / value endpoint | Bain, 2025-09-23 (C29); AWS Patzak, 2025-10-29 (C18) | Kersten, 2023 (R01); Böckeler, 2023-11-29 (R02); Bain, 2024-09-25 (R03); Cihan et al. (AI review tool cost against benefit), 2024-12-24 (R12); DORA gen-AI report, 2025-04-24 (C02); Faros, 2025-07-23 (C05). No pre-cutoff work develops full maintenance and operations cost as the endpoint. |
| E1+E2 | Kersten, 2023 (R01, Hold); Böckeler, 2023-11-29 (R02); then Faros, 2025-07-23 (C05), the earliest located with company-level data. After Faros, ten more entities from August to December 2025 (C48, C12, R05, C20, C29, C33, C18, R08, C04, R09). In all, 13 entities; 3 of them held (R01, C33, R08). | |
| E1+E2+E3 | Bain, 2025-09-23 (also E6) (C29) | |
| All six | None located | |

## 4. The project's own precursor (D-2026-05) scored on the same scale

Scored from the DOU article "Ілюзія економії: чому заміна розробників на AI — це шлях до технічного дефолту" (https://dou.ua/forums/topic/57244/). WebFetch extract; quotes to be re-checked word for word.

**Date and snapshot caveat.** The page shows «5 січня, 15:30» with no year. The year 2026 does not come from the page. It rests on the repository's own record, [`issue-62-2026-10-21-provenance-audit.md`](issue-62-2026-10-21-provenance-audit.md), which records author-comment anchors dated 08.01.2026 and an earlier publication record dating the article 2026-01-05. That audit also records that the current text "is not an immutable January snapshot". The scores below are for the text as served on 2026-11-28, not for a January 2026 version.

- E1 Partial: "індивідуальна продуктивність … злітає до небес, але командна швидкість (фічі, доставлені в продакшн) падає". The reviewer confirmed the first part and «фічі, доставлені в продакшн»; the rest only in paraphrase.
- E2 Yes: "процес рев’ю стає масивним «пляшковим горлечком»", with rework and accumulated technical debt.
- E3 Partial: production, support of existing systems and user needs are mentioned, but not analysed as separate functions.
- E4 No: the article states no hypotheses and no weakening observations. It cites measurable claims from other sources. Under the E4 rule in section 1, measurable claims alone are No, as for C05, C18 and C29. (Corrected from Partial.)
- E5 Partial: the senior as quality «воротар» (gatekeeper). This is the quality-gate function only. The knowledge-loss passage concerns dismissing people, not review. Under the E5 rule this is Partial, as for C49.
- E6 Yes: transition costs, «фальшива економія» and «Вимірюйте цінність, а не обсяг». This is transition economics and value measurement. Like Bain, it does not develop full maintenance and operations cost.

The precursor reads P, Y, P, N, P, Y. On this scale that is narrower coverage than Bain 2025 (C29: Y, Y, Y, N, N, Y) and close to AWS Patzak (C18: Y, Y, P, N, N, Y). It states E2 and E6, and partly E1, E3 and E5. It does not state E4. The six-element combination, with explicit E4 and E5, appears only in this repository's later 2026 work (#84 register from 2026-10-22). It does not appear in the January article.

## 5. Which rival account the record fits

- **PR-2 fits, and more strongly than first reported.** Its discriminating observation is met by dated pre-cutoff originals from 2023: Kersten (R01, day not established) and Böckeler (R02, 2023-11-29). Bain 2024 (R03) states E1 and E2 in part. In 2025, Faros, Bain, AWS, DORA 2025 and its 2025-12-09 capabilities blog state E1 and E2. Bain 2025 and AWS also state E6, and Bain 2025 states E3.
- **PR-4 fits, framed as a continuous line.** The record is not a set of near-simultaneous formulations in late 2025. It is a line of separately published statements of E1+E2 from at least 2023. The line grows dense from mid-2025 (13 entities in all, 11 of them from July to December 2025). It includes at least one non-English statement (IBS on Habr, 2025-09-06, R05). No single originator is located.
- **PR-3 fits for E1, E2 and the content of E5.** Faros invokes Amdahl's law. Kersten (R01) applies value-stream and constraint reasoning to AI code generation in 2023. He uses "constraint" and "bottleneck" but does not name the Theory of Constraints. Böckeler (R02) names the bottleneck pitfall in 2023. For E5, the two functions of review are established general theory, at least from Bacchelli and Bird (ICSE 2013, R10). Cihan et al. (R12) restate them in 2024 as background. GitHub (R11) and Dorner et al. (R13) restate them for AI-assisted development in 2025. No pre-cutoff work applying the productivity J-curve to AI coding was located; the reviewer did not re-test this.
- **PR-1 survives only in a narrow form.** No located pre-cutoff work combines E1–E6, and none rates Yes on E4. E5 is not new. The element predates AI (R10). Both functions of review are stated in a work on AI-assisted development by 2024-12-24 (Cihan et al., R12), as background on review's purpose. The earliest located statement that applies both functions to AI-assisted development is the GitHub Blog article by Shwer, 2025-07-14 (R11). Dorner et al. follow on 2025-08-09 (R13, v1). Osmani (C14), dated 2026-01-05, is therefore not the earliest located. The precursor states neither E4 nor the shared-understanding half of E5. The integrated form is a 2026 development of this repository.
- **Contrary evidence on the mechanism.** Jellyfish (C35) reports shorter review time. The DORA gen-AI report (C02) says AI helps reduce review bottlenecks. Its announcement of 2025-04-24 reports AI adoption associated with faster "code review speed and approval speed". DORA 2025 reports a positive throughput association. Borg et al. (C53) find no maintainability loss. Cihan et al. (R12) are mixed: with an LLM-based review tool, average pull request closure time rose from 5 h 52 min to 8 h 20 min, and most practitioners reported a minor quality improvement. That concerns AI as reviewer. The paper does not say whether the reviewed code was written with AI; reading it as review of human-written code is the searcher's inference. These weaken a review-specific E2, not E1.

## 6. Blind spots

- LinkedIn originals (Vigier C08, Światowski C10) could not be read (HTTP 403). Their cells are U. The Kim/Yegge book (C42) was not read; its cells are U. Ewing's 2025 text cannot be separated from his 2026 revisions.
- The DORA 2024 PDF did not load, for the primary or for the reviewer.
- DORA 2025 (C03): the WebFetch extract is 117,615 characters and ends at about p.51–52, inside the AI capabilities chapter. The value stream management chapter (about p.73) and every chapter after about p.52 are unread. A direct download was refused by the proxy in the correction pass. C03's E2, E3 and E5 carry missing measurement for that part. The VSM chapter must be read by another route before C03 enters Flow A. A further fetch in round 2 also ended before the VSM chapter. **Owner: the phase 1 Flow A intake under plan [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).** The read is a precondition of C03's Flow A registration, and Flow A reads the full original anyway. #145 keeps it visible as an open hold until then.
- Kersten (R01): the talk day is not established. The event ran 2023-10-03 to 2023-10-05 per a third-party listing. The wording comes from a transcript, not the recording. **Owner: the phase 1 Flow A intake under plan [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).** Fixing the day belongs with the Flow A check of the wording against the recording. No ordering in this report depends on the day: any day in the event range is before R02 and the cutoff.
- R11: search results list github.blog paths with 2024 dates in the slug. One was opened and serves the same page dated 2025-07-14. They are treated as URL aliases; no web-archive check was made.
- R12 and R13: figures were seen as captions only. R13 is rated on v1 (2025-08-09); v2–v6 (to 2026-06-12) were not read.
- No web-archive date checks. Four candidates are undated (C31, C37, C44, C60). The precursor page shows no year (section 4).
- Unread originals: the full Harness report, the Ox Security report, the Kim/Yegge book, the Vogels keynote video, the full GitLab DevSecOps report (R07), the Forsgren keynote and the book *Frictionless* (R08).
- Language: the primary ran no non-English queries. The reviewer sampled Russian, German and Ukrainian with one query each. Only the Russian query yielded register entries. Japanese, Chinese, Polish, Spanish and French sources were not searched.
- Channels: no direct Google Scholar, SSRN, IEEE Xplore or ACM Digital Library search, and no web archives. The index is US-only. Conference talks from 2023–2024 other than Kersten's were not searched to any depth.
- The 60-candidate cap was binding (section 1).

## 7. Candidate wordings for the project's claim (for the maintainer's AC-4 decision)

- **W1, bounded integration.** "In a bounded search run on 2026-11-28 and corrected after independent review (69 recorded queries in the general web index, mostly English, with a small Russian, German and Ukrainian sample; 73 candidates), we located no public work dated before 2026-01-05 that combines all six elements of this framework. The core thesis and mechanism were stated from at least 2023, by Planview and Thoughtworks, and widely in 2025, by Faros AI, Bain, AWS, DORA and others. This is not a claim to be first."
- **W2, contribution as decomposition.** "That AI coding gains are absorbed downstream has been stated publicly since at least 2023. This project's contribution is narrower: it combines these elements in one framework and adds separately testable hypotheses for each delivery function, with stated weakening observations. We located no earlier work that does this."
- **W3, fallback.** "The project builds on a line of work, from 2023 onward, that includes DORA 2025's 'AI as amplifier' and value-stream findings. It works at mechanism level. It specifies how uneven capacity change across functions produces queues, rework and debt, and states what would weaken each step."

The record does not support "first to put forward a systemic thesis and explain the mechanism". The thesis and mechanism were public from 2023. W2 is the strongest wording the record supports. It does not present the two functions of review (general theory since at least 2013, and stated for AI-assisted development by 2025, R11) or a value endpoint (Bain and AWS, 2025) as new. W1 is only accurate together with section 4, because the six-element form was published in 2026 and the January precursor does not state E4. W3 must not be read as saying DORA 2025 is the only or the earliest lineage.

## 8. Correction log, 2026-11-28

### Round 1

Corrections are numbered as in the first review record, section 7.

| # | Correction | What changed |
| --- | --- | --- |
| 1 | Add R01–R10 | New `issue-145-2026-11-28-candidates-continuation.json` with R01–R10 in the same field shape as `candidates.json`. Each original was re-opened with WebFetch first. All ten opened, so none is held for access. Dates and quotes confirmed. Changes from the reviewer's draft: R01 date work recorded (event 2023-10-03 to 2023-10-05, day still unknown); R08 quotes are reporter narration, not Forsgren's words; R09 original has no byline; R09 E5 is Partial under the written E5 rule (accountability checkpoint), not No; R05 is a synthesis citing Faros; R03 routes Context only under the Accept rule. Reviewer queries recorded in `queries.json` (`independent_review_queries`). |
| 2 | DZone / Logilica | `queries.json` `screened_beyond_stop_rule`: the "Post-cutoff" note replaced. The DZone copy (2026-03-10) is a syndication of the Logilica original (2025-12-09); same opening sentence. Object moved to the register as R09. |
| 3 | C02 date | `candidates.json` C02: `publication_date` 2025-04-24, `pre_cutoff` true, `date_established_by` the Google Cloud announcement by Nathen Harvey (re-opened). Hold reason rewritten: contrary review evidence and partial read, not the date. Section 2 row and section 6 updated. |
| 4 | Earliest-located table | Section 3 rewritten. E1, E2 and E1+E2 start in 2023 (R01, R02); Faros is the earliest located with company-level data. Bain 2024 and Zhang added as partials; Bain 2024 added for E6. E1+E2 count now 13 entities. C02 added as an earlier E4 partial. E5 partials completed (C17, C24, R09) and R10 added as general theory. |
| 5 | Precursor E4 and date | Section 4: E4 changed from Partial to No under the written E4 rule. Summary changed to P, Y, P, N, P, Y. Added that the page shows no year, that 2026 rests on the #62 provenance record, and that the current text is scored, not an immutable January snapshot. |
| 6 | C03 access depth | `candidates.json` C03 `access_depth`, E2/E3/E5 locators and diagnostic assessment: the extract ends at about p.52; the VSM chapter and later chapters are unread. Re-checked at offset 110,000. A direct download was refused (HTTP 403), so the VSM chapter is still unread. Section 2 shows P/U, P/U, N/U. Section 6 updated. |
| 7 | PR-3 | Section 5: "could not be dated" replaced with R01 (2023 value-stream application), R02 (2023 bottleneck statement) and R10 (review's two functions as 2013 theory). |
| 8 | PR-2 and PR-4 | Section 5: date range extended to 2023–2025. PR-4 reframed as a continuous line from at least 2023, dense from mid-2025, with a non-English statement. |
| 9 | PR-1 | Section 5: added that C14 states E5 explicitly on the cutoff day and that the precursor states neither E4 nor the shared-understanding half of E5. |
| 10 | W1 | Section 7: prior statements dated from at least 2023 (Planview, Thoughtworks) and widely in 2025. Counts updated to 66 recorded queries (57 primary, 8 reviewer, 1 correction pass) and 70 candidates. "English web index" dropped; the language sample is stated. |
| 11 | W2 | Section 7: "since at least 2023"; the reviewer's suggested contribution sentence used. The two functions of review and the value endpoint are no longer presented as new. |
| 12 | Routing and E5 rules | Section 1: Accept-versus-Context rule stated and applied to C12, C20, C48, C54 and R01–R10. Accept line now "8 candidate IDs, 7 objects" (before: 7 IDs, 6 objects). C53 changed from Excluded to Included, still Context only. E4 and E5 Partial-versus-No rules stated. |
| 13 | Unread cells, cap, blind spots | Section 1 and 2: "U" for unread cells (C08 E2–E6, C10, C42) and X/U for C03 beyond p.52; JSON ratings for those cells set to "Not read". Section 1 states the cap was binding (18 post-cutoff, 5 undetermined). Section 6: reviewer's language sample, DORA 2024 PDF failure for both searchers, and unsearched Scholar, SSRN, IEEE, ACM and web archives. `queries.json` boundaries updated to match. |

Not done in round 1: the VSM chapter of DORA 2025 is still unread (correction 6 asks for this before C03 enters Flow A), and the R01 talk day is still unknown. Both stay open as missing measurement.

### Round 2

Corrections are numbered as in the repeat review record, [`issue-145-2026-11-28-independent-search-rereview.md`](issue-145-2026-11-28-independent-search-rereview.md), section 7. The strategy is unchanged. No review record was edited.

| # | Correction | What changed |
| --- | --- | --- |
| 1 | Add R11–R13 | Continuation register: R11 (Shwer, GitHub Blog, 2025-07-14), R12 (Cihan et al., arXiv 2412.18531, v1 2024-12-24) and R13 (Dorner et al., arXiv 2508.06879, v1 2025-08-09), each with every register field. Each original was re-opened first (CF03); located again with CQ02–CQ04. Dates and quotes confirmed. R11 rated N, P, N, N, Y, N, as the repeat review rated it; Accept under A3. R12 rated N, P, N, N, Y, P; Accept under A3, where the repeat review proposed context only (section 1 gives the reason). R13: the v1 body was readable, so E5 is Yes, not "at least Partial", and it routes Context only, not Hold. No cell is U. Report: header counts, section 1 (method, A3, applied cases), section 2 rows and routing line (73 records; Accept 10 IDs, 9 objects; Context only 46), section 3 (E2 and E6 partials add R12; E5 row rewritten), section 5 (PR-1, PR-3, contrary evidence), section 6 (R11 alias paths, R12/R13 limits), section 7 (W1: 69 recorded queries, 73 candidates; closing paragraph). `queries.json`: `repeat_review_queries` note (8 searches, text not in the record, not counted) and `correction_pass.round_2`. C14 `hypothesis_comparison` no longer calls it the earliest located E5 statement. |
| 2 | E4 rule | Chose to narrow the wording, not to re-rate. The round-1 wording ("tests one statistically") could not be applied evenly: on a literal reading it also makes C01, C05 and R12 Partial, and C05 was the rule's own example of No. The narrowed rule asks whether the work itself states a hypothesis. That can be checked in the text, and it is what the primary applied to C02 and C03. C03 was re-checked: the PDF states and tests its own hypotheses (p.38, p.45); its locator no longer rests on InfoQ. Abstracts of C23, C53 and C54 and the C05 page were re-checked: none states a hypothesis. C05, C23, C52, C53 and C54 keep No; their E4 locators now give the design and the reason. The narrowing runs slightly in the project's favour (fewer E4 partials), so section 3 lists every pre-cutoff work that would be Partial under the round-1 wording. No E4 Yes, and the precursor's E4 No, are affected either way. [Corrected in round 3: the statement that C52 and C53 keep No was wrong. Their bodies state labelled hypotheses (C52 H1–H5; C53 v1 H01–H04, section 4.2.1). Both now rate Partial, and section 3 lists four E4 partials. C05, C23 and C54 keep No.] |
| 3 | Rule disclosure | Section 1: the E4 rule, the E5 rule and the U and X/U legend now say in place that they were not in the frozen strategy and were written at the correction stage. |
| 4 | C14 | `candidates.json` C14 `inclusion_result` changed from Included to Excluded, matching the other 17 post-cutoff records. Routing stays Context only. Section 2 shows no inclusion column, so no total there changes. |
| 5 | Owners for the holds | Section 6: both the DORA 2025 VSM chapter read and R01's talk day are owned by the phase 1 Flow A intake under plan #143. Both must close in Flow A, and neither changes sections 3 to 5. |
| — | Optional items | R02 E5 locator mentions the pair-programming section and the image caption. The R09 note in `screened_beyond_stop_rule` no longer calls the title "the same sentence". |

Not done in round 2: the DORA 2025 VSM chapter is still unread and R01's talk day is still unknown; both now have an owner. Quotes for R11–R13 come from WebFetch extracts and need a word-for-word check in Flow A. The maintainer's AC-4 wording decision remains open.

### Round 3

Corrections are numbered as in the third review record, [`issue-145-2026-11-28-independent-search-review-3.md`](issue-145-2026-11-28-independent-search-review-3.md), section 6. The strategy is unchanged. No review record was edited. Every original named below was re-opened with WebFetch on 2026-11-28 before its rating or figure was changed.

| # | Correction | What changed |
| --- | --- | --- |
| 1 | E4 rule applied to the bodies | `candidates.json`: C52 E4 changed from No to Partial. The v3 PDF states H1–H5 (Section IV-B) and the results section reports each (Section VI: H1 supported, H2 and H3 partially supported, H4 and H5 rejected). C53 E4 changed from No to Partial. The v1 PDF, section 4.2.1, states "we hypothesize that the use of AI assistants will have a positive impact" and four null hypotheses H01–H04, in a preregistered study. C23 E4 stays No: v1 states one usage expectation only; the locator now quotes it and the v3 technical-debt expectation, which is post-cutoff and borderline. C54 E4 stays No: the locator now says the v2 body states one research question and no hypothesis. Access depth updated for all four. Report: section 1 E4 rule (C52 and C53 moved to the Partial examples; C54 added as a research-question case); section 2 rows for C52 and C53 (E4 N to P); section 3 E4 row (four pre-cutoff partials: C52, C02, C53, C03; C52 and C53 removed from the no-hypothesis list; C01 and C05 marked as rated on the blog and landing page only); section 5 PR-1 ("none states E4" now "none rates Yes on E4"); row 2 of the round-2 log (dated correction note). No E4 Yes, the precursor's E4 No, routing and W2 are unchanged. |
| 2 | R12 funding and conflicts | Continuation register, after the v1 PDF was re-opened: research entity Bilkent University and Beko, four authors at each; no funding or acknowledgement statement; conflict position recorded (four co-authors employed by Beko, where the tool was deployed, one in a managerial position). E4 locator and diagnostic assessment now give four research questions (RQ1–RQ4). "AI reviewing human-written changes" is reworded as the searcher's inference, since the paper does not say who or what wrote the reviewed code, in `hypothesis_comparison` and `external_validity` and in report sections 1, 3 and 5. Ratings and routing unchanged. |
| 3 | R13 sample figures | Continuation register: diagnostic assessment and external validity now give 92 developers at four companies (SAP, Ericsson, an anonymous bank, JetBrains), from the v1 body, and note that the v1 abstract page says 100 developers and five companies. Funding recorded (KKS Foundation, SERT Project, grant 2018/010). Affiliations recorded (Blekinge Institute of Technology; fortiss, Ericsson, JetBrains Research, SAP); co-authors at three of the four sampled companies recorded as an industry-affiliation position. Ratings and routing unchanged. |
| — | Optional A3 wording | Section 1: A3 now says it covers each earliest-located entry named in the "Yes" column of section 3, with the qualifier stated there. No routing changes. |

The continuation register's `status`, `review_record` and `common_boundaries` were updated for round 3. Routing counts are unchanged: Accept 10 IDs and 9 objects, Hold 15, Context only 46, Reject 2.

Not done in round 3: `queries.json` was not changed, so its correction-pass log does not list the round-3 fetches; they are listed here. The C53 v1 extract covered about the first 100,000 of 113,164 characters. Quotes come from WebFetch extracts and need a word-for-word check in Flow A. The DORA 2025 VSM chapter and R01's talk day keep their round-2 owner. The maintainer's AC-4 wording decision remains open.
