# Issue #208 (company pages): independent review, part B (nine citing briefs)

- Reviewer: Claude Sonnet 5.5, model ID `claude-sonnet-5-5`. Date: 2026-12-20.
- Reviewed head: `ab4284a`, branch `issue-208-company-pages`. Base: `f69fc2a`. Clean read-only worktree `/tmp/rvcpb`.
- Authors: `claude-opus-5-5` (briefs and checklist changes, source-reviewer role); `claude-fable-5-2` (work record, changelog, memory line), as stated in the task. I am neither. I had no access to the author's notes. Statements about maintainer decisions come from the author's record and from the caller. I could not verify them.

## Start-of-work declaration (role: independent-reviewer)
- Issue #208, plan #143. Scope: the changed `## Source strength` sections of nine primary briefs, the held-back briefs P-2025-18, P-2026-29 and P-2026-22, the six documentary briefs D-2026-11 to D-2026-16, and the author's record.
- Flow under review: Flow A for D-2026-11 to D-2026-16, plus checklist-only changes to nine `Verified` briefs under the status-model paragraph "Source strength checklist".
- Evidence review and integration audit were already done by the author. This is the independent review.
- Content synchronisation assessment: not part of my part.
- The substantive-change gate was not triggered by my work.

## What I read in full
- Mandatory reading, in full: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md` and the validator-pitfalls skill, `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- Section-only reading, as the task specified: in `hypothesis-evaluation.md`, lines 454-599 (*Source strength rubric*); in `templates.md`, lines 88-112 (*Source strength checklist*).
- The `evidence/SOURCES.md` rows of the nine sources and of D-2026-11 to D-2026-16.
- The implementation record and the work record, in full.
- The C2 alignment record `issue-208-2026-12-17-c2-checklists-alignment-implementation.md`, in full.
- The full `## Source strength` section of each of the nine briefs.
- The held-back briefs P-2025-18, P-2026-29 and P-2026-22, in full.
- D-2026-11 to D-2026-16, in full. The "Current state" boilerplate of D-2026-11, 12 and 13 is identical to that of D-2026-14, 15 and 16, which I read.
- The diff, including the registry, bibliography, index, changelog and memory changes.

## Commands run
- Validators: `python3 -m tools.repository_validator` gave "Repository contract passed". `python3 -m tools.evidence_state_check` gave "Evidence-state integrity passed". RI `verify` gave "fresh". `hypothesis_register.py check` gave "matches".
- Not run: the unit test suite and the Repository Gate.
- `/tmp/rvscripts/outside.py` (check 1): splits each brief at `## Source strength` and compares the text before and after. All nine have identical text outside the section, so front matter, state, date and everything else is unchanged. The `SOURCES.md` diff is 6 added rows and 0 removed. Only the nine primary files under `evidence/primary/` changed.
- `/tmp/rvscripts/count.py`: parses the marks and counts major concerns per brief.
- `/tmp/rvscripts/strength.py`: searches the nine sections for `Strong`, `Moderate`, `Weak`, `E3` and `cap`.
- `/tmp/rvscripts/ns.py`: lists every "not stated".
- `python3 -I tools/claim_check.py <brief> --source <text>` on each of the six documentary briefs against my own page copies:
  - D-2026-11: 13 quotes found, 0 not found.
  - D-2026-12: 7 found, 0 not found.
  - D-2026-13: 7 found, 0 not found.
  - D-2026-14: 13 found, 0 not found.
  - D-2026-15: 20 found, 0 not found.
  - D-2026-16: 21 found, 0 not found.
  - The "numbers not found" are Source IDs and dates, as the author said.
- `claim_check.py --sections "Source strength"` on the nine primary briefs, once against the paper and once against the cited page.
  - Every page quote is found in the page text.
  - The only quotes not found are paper or report quotes that live in the other source.
  - Numbers not found were checked by hand: the Tufano intervals, p-value and phi coefficient (§5.1.3, §5.3.1), and the Xia 21.3% (pre-existing).

## Pages and originals opened
- Pages fetched 2026-12-20 with `curl -sL`, each in its own new directory, text extracted with my own script under `python3 -I`:
  - Notion `/product/ai`; KPMG `/kr/ko/services/consulting.html`; strateegia.digital `/en`, `/en/termos-e-condicoes` and `/en/planos`; the Fincons page; logicstar.ai; insights.logicstar.ai; cloud.google.com/gemini.
  - Byte sizes equal the author's for KPMG, strateegia, Fincons and LogicStar. My copies differ slightly for Notion (199,580 against 199,618) and Google (360,475 against 360,459). All quoted strings are present in my copies.
- Not opened:
  - `kpmg.com/kr/ko/ai/ai-agent-platform-kaigen.html` returned HTTP 404 on my single try. The author's record says they read it; I cannot confirm that.
  - `services.google.com` (the DORA report), per the task. Collov AI and Crowdbotics, not allowed hosts.
- arXiv PDFs downloaded and converted with `pdftotext`. SHA-256 of the files:

| Paper | arXiv version | SHA-256 (start) |
|---|---|---|
| P-2025-18 | 2509.10652v3 | `833ad21d…` (equals the author's) |
| P-2026-29 | 2611.01265v1 | `dff03619…` (equals) |
| P-2026-22 | 2606.24060v1 | `ab9c35e2…` (equals) |
| P-2026-18 | 2608.17177v2 | `26462b01…` (equals) |
| P-2025-12 | 2511.04427v3 | `9ad060ac…` |
| P-2026-20 | 2608.25202v5 | `39b2f4d7…` |
| P-2026-26 | 2607.09902v1 | `e7d58669…` |
| P-2025-16 | 2507.19113v1 | `c82525d4…` |

## Per-brief table

| Source ID | Original opened | Old COI mark | Author's new mark | My mark | Author's count | My count | Verdict |
|---|---|---|---|---|---|---|---|
| P-2025-10 (DORA) | No (services.google.com refused). The changed text rests on D-2026-16 and the brief. | Minor | Major | Major | 5 | 5 | Agree |
| P-2025-12 (He) | Yes, v3 | Minor | Major | Major | (a) 1, (b) 1 | (a) 1, (b) 1 | Agree |
| P-2025-16 (Pasquale) | Yes, v1 | Minor | Major | Major (reading question (a), weakest of the raised five) | 4 | 4 | Agree on the recorded reading |
| P-2025-18 (Li) | Yes, v3 | Major | Minor | Minor | 4 | 4 | Agree. Aligned except finding 1 |
| P-2026-18 (Tufano) | Yes, v2 | Major | Major | Major | (a) 2, (b) 3, (c) 3, (d) 3 | same | Agree. Aligned except findings 2 and 4 |
| P-2026-20 (Agarwal) | Yes, v5 | Minor | Major | Major | 4 | 4 | Agree |
| P-2026-22 (Salgado Neto) | Yes, v1 | Major | Minor | Minor (reading question (f)) | 5 | 5 | Agree on the literal rule. Finding 3 |
| P-2026-26 (Xia) | Yes, v1 | Minor | Major | Major | 3 | 3 | Agree |
| P-2026-29 (Eun) | Yes, v1 | Major | Minor | Minor (reading question (e)) | 4 | 4 | Agree |

## Outcome
**`Confirmed`** for part B. I found no material discrepancy. The findings below are non-material.

One consequence for the caller. Under same-PR condition 3, only a record-only commit may follow the review. Applying any fix below to a brief changes the reviewed head and needs a repeat review. A delta-only repeat is sufficient. Alternatively, leave the findings recorded and unapplied. The fixes are optional and none changes a mark or a count.

No original was unopenable except the DORA report. I did not verify the pre-existing report-level facts of P-2025-10 (its "producer link" and sponsor statements). They stay unresolved, not validated. The changed text does not depend on them beyond what the brief already records.

## Checks 1 to 6

**1. Scope (script).** Each of the nine briefs changes only inside its `## Source strength` section. No other primary brief changed. No front matter, state, date or primary registry row changed. The other changes are the six new D rows, `REFERENCES.md`, the documentary index, the changelog, the memory line, RI, the record and the work record.

**2. Facts against the originals. All held, with the findings below.**
- **P-2025-10:**
  - Quoted D-2026-16 phrases are present on the page: "our agentic development platform built for software engineers" and "enterprise AI coding in Google Antigravity".
  - Paid plans, the Gemini API and the footnote that Antigravity is bought online all hold.
- **P-2025-12:**
  - The Acknowledgments are on p. 11 and match: NSF awards; "research awards from Google and the Digital Infrastructure Fund" for Vasilescu and Agarwal; Google Cloud research credits. All authors are at CMU.
- **P-2025-16:**
  - Footnote "This author conducted a student internship at Fincons group" and footnote 1 "specializing in digital transformation" are present.
  - §VIII Acknowledgment names TITANUX, Apulia Region.
  - There is no COI statement. The study was run June to September 2024.
  - The three Fincons quotes and "Request a demo" are on the page. The page has no prices and no word "requirement" (0 hits).
- **P-2025-18:**
  - Authors: Notion Labs (Hou), Collov AI (Lin), "Cake Researcher" (Li).
  - Tools named in §4.1.1 Stage 2 and Table 3: Cursor, Replit, Bolt, V0, Lovable, Figma Make.
  - 22 selected from 50 responses (§3.1). The positionality statement is present, with no funding, acknowledgement or conflict statement. Supplementary material is not in the PDF.
- **P-2026-18:**
  - All per-result numbers match §5.1.2, §5.1.3, §5.2, §5.3.1 and Table 4: 151/275 against 34/175, Fisher p = 3.62×10^−14, phi = 0.35, 78.9% [70.0, 86.7], 77.8%, 56.7%, "high self-agreement (≥90%)" in §5.2, branch coverage 46.4 [39.6, 53.3] and 48.9 [41.4, 56.4].
  - McNemar and Wilcoxon tests, Table 4 with no uncertainty, all authors at Google, Gemini 3 Flash and Gemini 3.1 Pro, and no acknowledgement or availability statement all hold. The Conclusions are followed directly by the References.
- **P-2026-20:** Google author (Macvean), §IX "NSF Award #2217572, CMU S3D Presidential Fellowship, and Google research gift", Gemini CLI in the Appendix C table, gemini-2.5-pro as judge. The Antigravity uses "Turn requirements into technical specs" and "Run background agents across repositories" are on the page. Marks on 2026-12-16 and 2026-12-17 were both Minor (git history).
- **P-2026-22:**
  - §III-A: "The motivation for selecting Strateegia was the availability of the Writer applet", footnote 1 URL, and reference [12] by Neves, Meira, Calegário, Medeiros, Belém and Belfort (2022).
  - The paper has no funding, acknowledgement, conflict or availability statement.
  - The three Strateegia quotes are on the page.
- **P-2026-26:**
  - Reference [49] is "C. Mürtz and M. N. Müller, 'Agents in the wild – dashboard', https://insights.logicstar.ai, 2025, code at github.com/logic-star-ai/insights". The authors are at UIUC and GWU. There is no funding or conflict statement.
  - The LogicStar quotes are present, including "Each result comes from an engagement, measured on the customer's own repositories and what happened after merge". The page does not mention the dashboard.
- **P-2026-29:** all six authors list KPMG Korea. The paper has no funding or conflict statement and no availability statement. "the pilot does not include independent double coding or an inter-rater agreement analysis" is quoted correctly. The Korean strings on the KPMG page are present, and the page has no coding-agent, AI-coding-tool or software-maintenance terms.
- **"Not recorded elsewhere" searches:** see findings 4 and 5.

**3. Conflict-of-interest marks re-derived under the rubric as written, same standard in both directions.**
- **(a) Fincons, P-2025-16: I also mark Major, but it is the closest call of the five raised marks.**
  - The link is visible: the company studied supplies the data and the comparator, and one author interned there.
  - The page shows a generative-AI migration engine that generates code, technical documentation, test cases and "as-is" functional documentation. It does not mention requirements.
  - Reading A: "kind" means generative-AI tools that produce software artefacts and documentation. This is the maintainer's "product need not be the one studied; a service counts" and the Tencent precedent. It gives Major and a count of 4, as recorded.
  - Reading B: "kind" means LLM tools for requirements specifications. This gives Minor and a count of 3.
  - The recorded text states the page's limits openly, so this is a reading question for the maintainer, not a finding. No row changes either way (all rows Weak).
- **(b) LogicStar, P-2026-26: I agree, Major.**
  - A link is visible in the data source. This is the rubric's own example ("the data source").
  - The page shows offers to customers: "Delivered for customers", customer CTO quotes, "Request an evaluation". It shows no price or purchase button, and D-2026-15 itself says sales and prices are not established.
  - "Sells" is therefore the author's reading of "offers to customers". See finding 6.
  - Additional facts the author did not record: the registered page names "Mark Müller, Co-Founder and CTO", and reference [49] is by "M. N. Müller". The dashboard page (not registered; I opened it) says "A project by LogicStar AI and the Secure, Reliable, and Intelligent Systems Lab at ETH Zürich". These make the link firmer than "the hosting domain". I have not established that the two Müllers are the same person.
- **(c) Antigravity as "of the kind": I agree for DORA, He and Agarwal.** An agentic development platform for software engineers is of the kind studied by a survey of AI-assisted development, by a Cursor adoption study, and by a study of spec-driven tools and coding agents. For He, the product need not be the one studied.
- **(d) Notion AI not of the kind for a vibe-coding study: I agree on the registered page.**
  - Notion AI works on pages, documents, tasks and databases. The page's only mention of code is "Workers … custom code to build agent tools".
  - The page also says "Your Notion Agent can build, edit, and take action" and has a banner "New: Agent can build forms". D-2026-11 and the P-2025-18 item do not record these. See finding 5.
  - Collov AI stays open and the mark is Minor on the registered evidence. This is consistent with the rule: Major needs a visible link and a product of the kind on the evidence of the paper or a registered source. The item says so openly.
- **(e) KPMG Korea not of the kind for a coding-agent study: I agree on the registered page. It is a reading question.**
  - The page lists "Enterprise Application 설계 및 구축" applying "AI 등 신기술", an "AI 도입전략 및 구축" service, and a menu label "AI Agent 플랫폼 (KAIgen)".
  - Reading A (author): no coding-agent tool or service is shown. This gives Minor and a count of 4.
  - Reading B: AI-assisted application-building services are services of the kind. This gives Major and a count of 5.
  - The page does not say AI is used as a coding tool, and the brief says so. I could not open the KAIgen page (404).
  - Fincons and KPMG are treated differently because the Fincons page shows a GenAI tool generating software artefacts and the KPMG page shows none. That is defensible and consistent with the record.
- **(f) Strateegia lowered to Minor: I agree on the literal rule. It is a reading question.**
  - The rule needs a visible vendor or sponsor link, and no link between vendor and authors is shown.
  - Reading A (author): the product evaluated is not itself a link. This gives Minor and a count of 5.
  - Reading B: evaluating one vendor's own product counts as a link. This gives Major and a count of 6.
  - The Xia case differs in kind: the vendor hosts the data source of the study.
  - New facts that neither the paper nor D-2026-13 shows: the page's linked terms page names the operator as DIGITAL STRATEGY TECNOLOGIA DA INFORMAÇÃO LTDA., Recife/PE; the authors are at CESAR School, Recife; and reference [12] is a 2022 description by authors including S. Meira. Meira's role is not shown in any registered source. None of this shows a link to the authors. The item's statement "the page names no operator" is true of the home page.
  - If a link is shown later, the item already says the mark becomes Major and the count 6.
- P-2025-10, P-2025-12, P-2026-18, P-2026-20 and P-2026-26: no further difference of reading.

**4. Alignment of the held-back four.**
- P-2025-18, P-2026-29, P-2026-22 and P-2026-18 are aligned with the rule as written:
  - product and judgment recorded;
  - "not stated" with a place in the conflict-of-interest and most other items;
  - the precision sentence "no measure of uncertainty is reported";
  - transparency items with an explicit "not stated";
  - last-bullet design class and count equal to the marks.
- Tufano carries per-result marks and counts in the design, confounding, precision and last bullets, as the *Several results* bullet requires. Measurement validity is the same for all four results.
- Marks and counts check by script. Counts equal the marks in all nine: DORA 5, He 1/1, Pasquale 4, Li 4, Agarwal 4, Eun 4, Salgado 5, Tufano 2/3/3/3, Xia 3.
- Eun and Salgado: no per-result split is required (one design class, same precision reporting).
- Open gaps in alignment: findings 1 to 3.

**5. No strength or E3 cap.** No `Strong`, `Moderate`, `Weak`, "E3" or "cap" appears in any of the nine sections.

**6. Record claim "no matrix row strength changes".** Checked in `research/hypotheses/` and the built register.

| Source | Rows (all `Cannot distinguish`, all `Weak`) |
|---|---|
| P-2025-16 | REQ-1 |
| P-2026-26 | DES-1, DES-2 |
| P-2025-12 | DES-1, TST-1, COD-1 (correct accepted useful change), REV-1 |
| P-2025-10 | REV-2 (specified combination), COD-2, COD-1 (two matrices), REV-1, plus the COD node rating-table cell |
| P-2026-20 | REQ-1, REQ-2 |
| P-2026-18 | REQ-2 |
| P-2025-18 | REQ-1, INT-1, INT-2 |
| P-2026-29 | DES-1, DES-2 |
| P-2026-22 | REQ-1, REQ-2 |

- No row is above `Weak`, so the claim holds.
- The raised marks can only lower a derived strength, and every row is already at `Weak`.
- The lowered marks cannot raise any row. Li and Salgado Neto are descriptive designs, which derive `Weak`. Eun (quasi-experimental) still has 4 major concerns, which also derives `Weak`.
- Whether a row's `Weak` equals its derived value is for the owning cluster check (E6). The raised P-2025-12 mark does remove a possible `Moderate` for (a) with indirect fit.
- "Open points" and "Least-sure judgments" are accurate:
  - Bergh P-2026-15 line 209 and 240, DORA 2024 line 86, and P-2025-10 and P-2025-12 Limitations lines 266 and 290 all carry unsourced "Google sells AI … tools".
  - The COD cell "m: Google sells AI coding tools" exists.
  - Rahman finding 5 is unapplied.
- The newest `CHANGELOG.md` entry and the memory line are accurate. "Marks of eight evidence briefs change" is five raised plus three lowered.

## Findings (all non-material)

1. **P-2025-18, Confounding bullet.** "how such influences were handled is not stated" names no place.
   - File: `evidence/primary/2025-li-vibe-coding-product-teams.md`, `## Source strength`.
   - Fix: replace "how such influences were handled is not stated." with "how such influences were handled is not stated in §3 (method) or §5.5 (study limitations) of the v3 PDF (read in the original on 2026-12-20)."
   - I checked §3 and §5.5: neither addresses it.

2. **P-2026-18, Confounding (b).** "is not stated" names no place.
   - File: `evidence/primary/2026-tufano-spec-driven-test-generation.md`.
   - Fix: end the sentence "…is not stated in §5.3.1 or §6 (threats to validity) of the v2 PDF (read in the original on 2026-12-20)."
   - §5.1.2 does report wide variation in bug difficulty, but not in relation to contract coverage.

3. **P-2026-22, Transparency.** "a data-availability statement is not stated" names no place, unlike P-2025-18 and P-2026-29.
   - File: `evidence/primary/2026-salgado-neto-ai-supported-requirements-elicitation.md`.
   - Fix: replace "and a data-availability statement is not stated; the models in C and D are not named." with "and a data-availability statement is not stated (none in the v1 PDF; read in the original on 2026-12-20); the models in C and D are not named."

4. **"Not recorded elsewhere in this brief" is partly inaccurate (the brief records the matter in general terms).**
   - P-2026-18, Precision (b): the brief records 78.9% at line 99 (without its interval).
     - Fix: "(read in the original on 2026-12-20, v2 PDF, §5.3.1; the brief records the 78.9% but not its interval, the Fisher test or the phi coefficient)".
   - P-2026-26 (unchanged sentence): Limitations line 360 records "No funding statement."
     - Fix: replace "not recorded elsewhere in this brief" with "the brief's Limitations records 'No funding statement' without the places checked".
   - P-2025-16 (unchanged sentence): Limitations line 233 records "Funding: TITANUX, Apulia Region."
     - Fix: replace "(read in the original on 2026-12-17, v1 PDF; not recorded elsewhere in this brief)" with "(read in the original on 2026-12-17, v1 PDF; the brief's Limitations records the funding without its location)".
   - The Xia and Pasquale sentences are outside the changed text.
   - The other occurrences check out: P-2025-18 tools, P-2026-18 judge self-agreement and Fisher/phi, P-2026-22 reason, reference and operator, and the He and Agarwal sentences.

5. **D-2026-11 and the P-2025-18 Notion judgment omit page statements that bear on it.**
   - Files: `evidence/documentary/2026-notion-ai-product-page.md` ("Documented content") and the P-2025-18 item.
   - Fix for D-2026-11: add a bullet "Banner 'New: Agent can build forms'; plan text 'Your Notion Agent can build, edit, and take action. Anything you can do in Notion, your Notion Agent can do for you'; the Free plan lists 'Basic forms' and 'Basic sites' (publish a Notion page to the web). The page does not say that Notion AI writes software code or builds applications or prototypes."
   - Fix for the P-2025-18 item: after "the page does not say that Notion AI writes software code or builds applications or prototypes" add "(it says the Notion Agent 'can build, edit, and take action' and a banner reads 'New: Agent can build forms'; the author reads these as building pages and forms inside Notion, not software applications)".
   - The judgment survives. The page may have changed since the author's fetch.

6. **"Sells" against "offers", for the Major marks resting on a page without prices (LogicStar, Fincons).**
   - Files: the P-2026-26 and P-2025-16 conflict-of-interest items.
   - Fix for P-2026-26: after "so the link rests on the hosting domain" add "; the page documents offers to customers and named customer engagements, not a sale or a price, and the author reads that as selling". Optionally add: "(the page names 'Mark Müller, Co-Founder and CTO'; reference [49] lists 'M. N. Müller'; identity not established)".
   - Fix for P-2025-16: after "(…the page shows no prices)" add ", and the author reads an offer with a demo request as selling".
   - Without this, the Major marks depend on a reading the text does not state. The maintainer may prefer to rule on "sells".

7. **Record paragraph "No matrix row strength changes".** It omits the rows of P-2025-16 and P-2026-26. The claim itself is true.
   - File: `governance/reviews/issue-208-2026-12-20-company-pages-implementation.md`.
   - Fix: replace the parenthesis with "(P-2025-16 in REQ-1; P-2026-26 in DES-1 and DES-2; P-2025-12 in DES-1, TST-1, COD-1 and REV-1; P-2026-20 in REQ-1 and REQ-2; P-2026-18 in REQ-2; P-2025-10 in REV-2, COD-2, COD-1 (two matrices) and REV-1; the three lowered: P-2025-18 in REQ-1, INT-1 and INT-2; P-2026-29 in DES-1 and DES-2; P-2026-22 in REQ-1 and REQ-2)".
   - I checked all of these as `Weak`.

Observations, not findings, for the maintainer:
- D-2026-13's page links to a plans page showing prices (R$ 9.99 to R$ 999.99 per month). The brief and registry say "no price shown as text", which is true of the home page.
- The work record's `independent_review` value is for after review.

**Reviewer model:** `claude-sonnet-5-5`. **Authors:** `claude-opus-5-5` and `claude-fable-5-2`.
**Key paths:** `/tmp/rvcpb` (worktree), `/tmp/rvscripts/*.py` (my scripts), `/tmp/rvdl/*` (my downloads and text copies).
