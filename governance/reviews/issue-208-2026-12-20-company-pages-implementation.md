# Issue #208 — Flow A registration of six company pages for conflict-of-interest items (implementation record)

Date: 2026-12-20. Owning issue: [#208](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/208).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-208-company-pages`, head `f69fc2a` at start, stacked on the
unmerged branches of PR #213 and PR #215.

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

Author: source-reviewer session, Claude Opus 5.5, model ID `claude-opus-5-5`.

## Start-of-work declaration

- Active issue and live master plan: #208; #143.
- Role: `source-reviewer` (`.claude/agents/source-reviewer.md`), skills
  `flow-a-intake` and `validator-pitfalls`.
- Maintainer approvals, as reported by the caller and not verified by this
  session: decision card of 2026-12-17, "Register before re-rating" (recorded
  in the [PR #209 implementation record](issue-208-2026-12-17-strength-checklists-batch-1-implementation.md));
  "Так роби" on 2026-12-17 to opening network access for Google (Gemini),
  Crowdbotics, Notion, KPMG, Fincons, LogicStar and Strateegia; the access
  change approved on 2026-12-20.
- Selected primary flow: **Flow A — Add source**, six objects, on the
  precedent of D-2026-08 to D-2026-10
  ([implementation record](issue-208-2026-12-17-vendor-pages-implementation.md)).
- Files in scope: six new briefs under `evidence/documentary/`;
  `evidence/SOURCES.md`; `evidence/documentary/README.md`; `REFERENCES.md`;
  the `## Source strength` section only of nine primary briefs (P-2025-10,
  P-2025-12, P-2025-16, P-2025-18, P-2026-18, P-2026-20, P-2026-22, P-2026-26,
  P-2026-29); this record; RI output. The work record, `CHANGELOG.md` and
  `governance/memory.md` are written by the caller.
- Source IDs in scope: D-2026-11 to D-2026-16 (new); the nine primary sources
  above (cite them; states unchanged).
- Evidence review required: Yes. Integration audit required: Yes
  (repository-wide).
- Content synchronization assessment required: Yes (registry, briefs, index,
  bibliography).
- Independent reviewer available: not in this session; to be arranged by the
  caller.
- Substantive-change discussion potentially required: only if a use were
  found defective; none was. Open points are listed for the maintainer below.
- Mandatory reading done: `AGENTS.md` in full, `DOCTRINE.md`, `GLOSSARY.md`,
  the role file and its two skills, `governance/status-model.md`,
  `governance/evidence-review.md`, `governance/integration-audit.md`,
  `governance/templates.md`, the source strength rubric in
  `governance/hypothesis-evaluation.md` (*Concerns*), `evidence/README.md`,
  `evidence/SOURCES.md`, `evidence/documentary/README.md`, the precedent record
  and its three briefs, the C2 alignment record, and the full text of the nine
  primary briefs.

## What was done

1. **Duplicate check.** `evidence/SOURCES.md`, `REFERENCES.md` and every
   evidence index searched for the six hosts and company names. No registered
   object is any of the six pages. The highest D-2026 number in use anywhere
   in the repository was D-2026-10, so D-2026-11 to D-2026-16 are free.
2. **Registration and classification.** Each page is a primary documentary
   source (first-party company or product page). ID year 2026, the year read;
   no page displays a publication date.
3. **Reading the originals.** One page per company, chosen as the page that
   states what the company offers in the area the citing study evaluates.
   Each fetched on 2026-12-20 with `curl -sL` into its own new, empty
   directory under `/tmp/co2/`. Plain-text copies made with a tag-stripping
   script of the author's own (`/tmp/co2s/totext.py`, standard library only,
   kept apart from the downloads, run with `python3 -I`); the copy keeps the
   title, meta description, `og:` fields and visible text and drops `script`,
   `style`, `noscript`, `template` and `svg`. Nothing downloaded was executed.
   No WebFetch, mirror, cache, archive or search-engine copy was used.
4. **Briefs.** Six briefs on the precedent's model, each with the source
   strength checklist in the grey-literature form.
5. **Checklist items.** In the nine primary briefs, only `## Source strength`
   was edited (see *Source strength changes in citing briefs*).
6. **Integration audit and synchronization.** Repository-wide search,
   claim-to-source trace, registry rows, documentary index, `REFERENCES.md`.

## Originals read (per source)

All fetched on 2026-12-20 through the egress proxy, TLS verified, HTTP 200,
no redirect (final URL equals the requested URL), unless stated.

| Source | Requested and final URL | Fetched (UTC) | HTML bytes; SHA-256 | Plain-text copy: bytes; SHA-256 | Canonical link; dates shown |
| --- | --- | --- | --- | --- | --- |
| D-2026-11 Notion | `https://www.notion.com/product/ai` | 2026-12-20T11:36:07Z | 199,618; `a6944038b642321767576b3bfd9bb78672fa3db739f40a3d491e7ed4b66a645b` | 9,853; `2f6a2f89e2a44b604fd46e9706822cde269fb7ab6475ef7ff56fd060d983df0a` | equals URL; no date; footer "© 2026 Notion Labs, Inc." |
| D-2026-12 KPMG Korea | `https://kpmg.com/kr/ko/services/consulting.html` | 2026-12-20T11:38:24Z | 189,574; `477860aae2685dcf0cc487de07c3eaa22fac03981daa797d20503fe0d754a043` | 7,138; `0fee51b40672a6577ebda523ec74e4c8ce528d09b1390e18dd6a3ed5034c7d3c` | equals URL; JSON-LD `dateCreated` 2026-10-19T03:58:14.788Z; `Last-Modified` 20 Dec 2026 03:04:31 GMT; no displayed date. The `og:title` and `og:description` describe a Legal page and are not used |
| D-2026-13 Strateegia | `https://strateegia.digital/en` | 2026-12-20T11:36:17Z | 72,901; `e306f0c353f85c2608f2747609dd3a4b7818b2003e1ffe80db6c28c02b73dc82` | 1,705; `85edc9684e3b1a7e4720ec0cccd74afad481be08d8e4bbb36e0ba96aeb7e7017` | no canonical link; no date; footer "© 2025 strateegia" |
| D-2026-14 Fincons | `https://www.finconsgroup.com/offering/proprietary-solutions/genai/the-power-of-genai-for-application-modernisation.kl` | 2026-12-20T11:39:04Z | 54,361; `11a0081321c7168b82b65c89a4772a4a835bda8c4289c3ec1c4b34d1a63356eb` | 6,655; `c76fbd6fe7bd87ff02fcaaf59104ca7a795d0443f50fd07f1918354b8e1dbd02` | equals URL; no date |
| D-2026-15 LogicStar | `https://logicstar.ai/` | 2026-12-20T11:36:14Z | 256,638; `638c110d7c68e175c72d35b7da6fa58863547a0d188a59b27ad5b4cce3daa42a` | 18,520; `67023386b95825ebe5256c204f36366c545df5dfe84cd53f07e5c774bd4bc4d9` | equals URL; `Last-Modified` Sat 19 Dec 2026 05:09:29 GMT; footer "© LogicStar AG · Zurich, Switzerland" |
| D-2026-16 Google | `https://cloud.google.com/gemini` | 2026-12-20T11:36:36Z | 360,459; `a1756475637f0d256c19defa746d2a9648141ae5b1239df71a896f3999158d56` | 13,936; `74f01eda61c3a91d21a263447b96ae261f850e3451b1a3646fec7270603b49a9` | equals URL; no date. The first request, `https://cloud.google.com/products/gemini` (same second), redirected to this URL |

Pages read for context and not registered (all HTTP 200, same method):
`notion.com/pricing`; KPMG Korea home, `/kr/ko/ai/kpmg-ai-service.html`,
`/kr/ko/ai/ai-agent-platform-kaigen.html` (business-process automation, SAP
and ERP), `/kr/ko/ai/ai-platform-development.html`; Fincons home,
`/offering/`, `/offering/consulting/`, `/offering/proprietary-solutions/`;
`logicstar.ai/platform`, `/software-factory`; `insights.logicstar.ai` (the
"Agents in the Wild" dashboard). These pages are not cited by any brief item;
where the briefs mention them, they say so.

### Not opened

| Request | Result (2026-12-20, UTC) | Recorded as |
| --- | --- | --- |
| `https://crowdbotics.com/` | HTTP 526 from the site, 16 bytes, 11:36:35Z | not opened (site error) |
| `https://www.crowdbotics.com/` | connection failure (curl exit 56) | not opened |
| `https://codeassist.google/` | redirect to `developers.google.com/…/code-assist-individuals`; proxy refusal (403) | not opened (host not allowed) |
| `https://cloud.google.com/products/gemini/code-assist` | redirect to `docs.cloud.google.com/gemini/docs/codeassist/sunset`; proxy refusal (403) | not opened (host not allowed) |
| `https://collov.ai/` | proxy refusal (403) | not opened (host not allowed) |

The Collov request was made once although the caller had said that host was
not on the allowed list; it was refused and not retried. No refusal or site
error was worked around, and nothing is inferred from the redirect paths.

### Primary originals re-read

To check the facts marked "read in the original on 2026-12-20" in the
checklists, the arXiv PDFs were downloaded the same way, each into its own
directory, and converted with `pdftotext`:

| Source | File | Bytes | SHA-256 (abbreviated) |
| --- | --- | --- | --- |
| P-2025-18 Li | arXiv 2509.10652v3 | 895,051 | `833ad21d…94cf` |
| P-2026-29 Eun | arXiv 2611.01265v1 | 844,002 | `dff03619…49dd` |
| P-2026-22 Salgado Neto | arXiv 2606.24060v1 | 1,950,344 | `ab9c35e2…a08f` |
| P-2026-18 Tufano | arXiv 2608.17177v2 | 950,411 | `26462b01…f03e` |

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <plain-text copy>` on each new
brief:

| Brief | Quotes | Numbers | Items checked by hand |
| --- | --- | --- | --- |
| D-2026-11 | 15 found, 0 not found (re-run on the corrected brief) | 0 found, 3 not found | "18", "12", "20": Source ID P-2025-18 and the read date |
| D-2026-12 | 7 found, 0 not found | 0 found, 4 not found | "29" (twice), "12", "20": Source ID P-2026-29 and the read date |
| D-2026-13 | 7 found, 0 not found | 0 found, 5 not found | "22" (three times), "12", "20": Source ID P-2026-22 and the read date |
| D-2026-14 | 13 found, 0 not found | 1 found, 3 not found | "16", "12", "20": Source ID P-2025-16 and the read date |
| D-2026-15 | 20 found, 0 not found | 3 found, 4 not found | "26" (three times), "12": Source ID P-2026-26 and the read date |
| D-2026-16 | 21 found, 0 not found | 7 found, 1 not found | "12": the read date |

Fixes made during the check: a Strateegia quote whose source text has a space
before a comma was rewritten as prose; the LogicStar brief's mention of
"Agents in the Wild" as a phrase the page does *not* contain was put in
italics, not quotes.

On the primary briefs, `claim_check.py --sections "Source strength"` was run
against the paper text and against the registered page text. Every quote in
each edited item is found in one of the two. For P-2026-18, the two Google
quotes are found in the D-2026-16 text, and the exponent "−14" in
"3.62 × 10^−14" was checked by hand in §5.3.1. For P-2025-10, two quotes not
found in the Google text are earlier DORA quotes found in the report text the
brief cites.

## Repository-wide search and claim-to-source trace

Search on 2026-12-20 (`git grep` over all tracked files, excluding the RI
projection and JSON) for: the six new IDs; the six hosts; "Notion",
"Collov", "KPMG", "Strateegia", "Fincons", "LogicStar", "Agents in the
Wild", "Antigravity", "Google sells", "sells AI". Inspected: `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/SOURCES.md`, every
evidence index and brief, `research/hypotheses/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.

Results: the new IDs appear only in the registry, the documentary index,
`REFERENCES.md` and the citing checklist items. The company names appear
elsewhere only in the citing briefs and in #147 and #208 review records
(history, not uses). "Google sells" also appears without a source in
P-2024-02 (DORA 2024), in P-2026-15 (Bergh) and in a rating-table cell of
`research/hypotheses/nodes/COD.md`; see *Open points*. No report chapter,
README table, map, protocol or hypothesis card cites any of the six pages.

| Claim ID | Repository text that uses the page | Location | Exact source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T208C-1 | Notion offers Notion AI, in a Free trial and in Business and Enterprise plans with monthly credits (the page shows no price), "working directly in your pages, docs, tasks, and databases", whose agents "create and edit pages and databases"; the page does not say Notion AI writes code or builds applications or prototypes | P-2025-18, `## Source strength`, Conflict of interest | D-2026-11: both quotes on the page; Notion AI offered in a Free trial and in Business and Enterprise plans with monthly credits, no price on the page; no mention of Notion AI writing software code, apps or prototypes | Direct; the "not of the kind" judgment is the author's | Keep |
| T208C-2 | KPMG in Korea offers consulting including "Enterprise Application 설계 및 구축", applying "AI 등 신기술", and an AI adoption and building service; no coding agents, AI coding tools, maintenance or a method like Boundary Contracts | P-2026-29, `## Source strength`, Conflict of interest | D-2026-12: both Korean strings on the page; AI service listed; no coding-agent terms | Direct; glosses and the judgment are the author's | Keep |
| T208C-3 | Strateegia is offered as "the collaborative artificial intelligence platform" that can "transform information into structured syntheses to support decisions" and "create content with AI", with plans and pricing; no operator named, no price as text | P-2026-22, `## Source strength`, Conflict of interest | D-2026-13: three quotes on the page; plans and pricing link; no company name beyond the brand | Direct | Keep |
| T208C-4 | Fincons offers a GenAI engine and method for application modernisation with "Automatic generation of readable code, technical documentation and test cases" and "production of the functional and technical documentation of the current state"; "Request a demo"; no prices | P-2025-16, `## Source strength`, Conflict of interest | D-2026-14: all three quotes on the page | Direct; "of the kind" is the author's judgment | Keep |
| T208C-5 | LogicStar offers coding agents ("Automated bug fixing", a review agent, "Auto-merge for safe changes", "Software factory") and measurement "measured on the customer’s own repositories and what happened after merge"; "Request an evaluation"; no prices; dashboard not mentioned | P-2026-26, `## Source strength`, Conflict of interest | D-2026-15: all quotes on the page | Direct; the link to the dashboard rests on the hosting domain, as the item says | Keep |
| T208C-6 | Google sells, in paid Google Cloud plans, Google Antigravity, "our agentic development platform built for software engineers", as "enterprise AI coding", and Gemini API access | P-2025-10, `## Source strength`, Conflict of interest | D-2026-16: both quotes on the page; paid plans; API access | Direct | Keep |
| T208C-7 | Google sells Antigravity, "our agentic development platform built for software engineers", as "enterprise AI coding" | P-2025-12, `## Source strength`, Conflict of interest | D-2026-16: as T208C-6 | Direct | Keep |
| T208C-8 | In the Engineering tab, a list headed "Gemini helps your team:" names "Turn requirements into technical specs" and "Run background agents across repositories" | P-2026-20, `## Source strength`, Conflict of interest | D-2026-16: both use labels on the page | Direct | Keep |
| T208C-9 | Google sells Gemini API access and Antigravity; in the same tab the list headed "Gemini helps your team:" names "Write and fix tests before release"; the page names Gemini 4 models, not Gemini 3 Flash | P-2026-18, `## Source strength`, Conflict of interest | D-2026-16: quote on the page; Gemini 4 named; Gemini 3 Flash not named | Direct | Keep |
| T208C-10 | Bibliography entries D-2026-11 to D-2026-16 | `REFERENCES.md` | Each brief | Direct | Added |

Numbers: no number from any page is used anywhere. Protocol outcome for all
six: **No protocol change**.

## States (proposal, not result)

| Source | Evidence review | Integration audit | Last verified | `verification_id` (front matter) | `independent_review` (front matter) |
| --- | --- | --- | --- | --- | --- |
| D-2026-11 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |
| D-2026-12 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |
| D-2026-13 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |
| D-2026-14 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |
| D-2026-15 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |
| D-2026-16 | Reviewed brief | Verified (proposed) | 2026-12-20 (proposed) | `issue-208-2026-12-20-company-pages-review` | `Confirmed` (proposal) |

As the [same-PR final verification rule](../status-model.md#same-pr-final-verification)
requires, this head already carries, for all six sources, the proposed
`Verified` state, the proposed date 2026-12-20, a new `verification_id` and
`independent_review = "Confirmed"` in the brief front matter. **No independent
review has taken place**: these values are a proposal for the review to be
recorded at `governance/reviews/issue-208-2026-12-20-company-pages-review.md`
(the `verification_id` is that file's stem), not its result. They stand only
if that review confirms this exact head on 2026-12-20; any other outcome or
date changes the state or date in a new commit and the review is repeated.
Conditions 3 and 4 of the rule remain for the caller.

**Primary sources unchanged in state.** The nine primary briefs keep their
evidence-review state, integration state, `Last verified` date, findings,
matrix rows and verdicts. Only their `## Source strength` sections changed.
Under the approved paragraph *Source strength checklist* in
`governance/status-model.md`, a checklist change that changes no finding,
quote, number, locator, interpretation or state does not trigger Flow D. The
new links make each primary brief a `Current use` path of the new D source;
that is a use of the D source, not of the P source.

## Source strength marks of the new briefs (author's)

All six: grey or vendor literature (no research design); study items `Not
applicable`; objectivity and conflict of interest `Major concern` (the
producer offers or sells the product, service or platform the page promotes); date and currency `Minor
concern` (no displayed date, no archive, read 2026-12-20); method stated and
cites own sources `Not applicable`. Producer authority `No concern`, except
D-2026-13 (`Minor concern`: the page names no operating company). One major
concern each.

## Source strength changes in citing briefs

| Brief | Conflict of interest, old → new | Major concerns, old → new | Reason |
| --- | --- | --- | --- |
| P-2025-16 Pasquale | Minor → Major | 3 → 4 (selection, confounding, precision, conflict) | Company link (author intern, data and comparator); Fincons offers GenAI generating code, test cases and functional and technical documentation (D-2026-14); judged of the kind |
| P-2026-26 Xia | Minor → Major | 2 → 3 (confounding, measurement, conflict) | Data from a dashboard hosted at `insights.logicstar.ai`; LogicStar offers coding agents and post-merge measurement (D-2026-15) |
| P-2025-12 He | Minor → Major | (a) 0 → 1; (b) 0 → 1 | Google research awards and Cloud credits; Google sells Antigravity (D-2026-16) |
| P-2025-10 DORA | Minor → Major | 4 → 5 | Google Cloud programme; Google sells Antigravity and Gemini API (D-2026-16) |
| P-2026-20 Agarwal | Minor → Major | 3 → 4 (selection, confounding, precision, conflict) | Google author and gift; Antigravity; the Engineering-tab list names "Turn requirements into technical specs" (D-2026-16) |
| P-2026-18 Tufano | Major → Major | per result: (a) 2, (b) 3, (c) 3, (d) 3 | Full alignment with the rule: product and judgment added (D-2026-16); conflict statement not stated; per-result design, confounding and precision marks; transparency adds that no data- or code-availability statement is given |
| P-2025-18 Li | Major → Minor | 5 → 4 (selection, confounding, precision, transparency) | Full alignment: Notion AI is a workspace AI, not of the kind (D-2026-11); tools studied named from §4.1.1 and Table 3; Collov open |
| P-2026-29 Eun | Major → Minor | 5 → 4 (selection, measurement, precision, transparency) | Full alignment: the KPMG page shows no coding-agent tool or service (D-2026-12) |
| P-2026-22 Salgado Neto | Major → Minor | 6 → 5 (selection, confounding, measurement, precision, transparency) | Full alignment: Strateegia is the product evaluated, but no operator or link to the authors is visible (D-2026-13) |

P-2025-16 and P-2026-26 were already aligned with the rule; only the item and
the count changed. P-2025-18, P-2026-29 and P-2026-22 were held back and are
aligned in full (precision and transparency wording, "not stated" with the
place looked). P-2025-15 (Crowdbotics) is unchanged and stays open.

No matrix row strength changes: every row that uses the five raised sources
is already `Weak` (P-2025-16 in REQ-1; P-2026-26 in DES-1 and DES-2; P-2025-12 in DES-1, TST-1, COD-1 and REV-1; P-2026-20 in REQ-1 and REQ-2; P-2026-18 in REQ-2; P-2025-10 in REV-2, COD-2, COD-1 (two matrices) and REV-1; the three lowered: P-2025-18 in REQ-1, INT-1 and INT-2; P-2026-29 in DES-1 and DES-2; P-2026-22 in REQ-1 and REQ-2). The three lowered marks change no derived strength under the rubric,
since each brief keeps several major concerns. P-2025-12 result (a) can no
longer derive `Strong`. Re-rating is for the owning cluster checks (E6).

## Content synchronization assessment

- Canonical change: register six documentary sources through Flow A and cite
  them in nine checklist items (maintainer decision "Register before
  re-rating", 2026-12-17, as reported).
- Surfaces assessed: registry, briefs, documentary index, `REFERENCES.md`,
  report, README and maps, protocols, hypothesis register, attribution,
  doctrine and glossary, governance rules.
- Artifacts updated: six new briefs; `evidence/SOURCES.md`;
  `evidence/documentary/README.md`; `REFERENCES.md`; nine `## Source
  strength` sections; this record; RI output.
- Not applicable: report, README, maps and protocols (no use, no claim
  changed); hypothesis register (no matrix row strength or verdict changes;
  see the open point on the COD rating table); doctrine and glossary;
  governance rules.
- Changelog: decided by the caller with the work record.
- Unresolved drift or maintainer decision: the open points below.
- Assessment record status: Completed for this pre-review head, except the
  changelog, memory and work record, which the caller adds.

## What could not be established

- That any product was sold at the time of the study that cites it: the
  pages are read on 2026-12-20 only; none is archived.
- What Crowdbotics sells (P-2025-15): the site returned HTTP 526 and the
  `www` host failed to connect.
- What Collov AI sells (P-2025-18): host not allowed.
- Google Code Assist pages: redirected to hosts not allowed.
- Who operates Strateegia: the page does not say.
- Whether the "Agents in the Wild" dashboard is a LogicStar product: the home
  page does not mention it; the dashboard page names LogicStar AI and an ETH
  Zürich lab as its makers, but that page is not registered.

## Open points for the maintainer (not changed)

1. P-2026-15 (Bergh): its item says "Google sells AI tools" with no source;
   D-2026-16 could be cited.
2. `research/hypotheses/nodes/COD.md` rating table: the P-2025-10 cell says
   "m: Google sells AI coding tools"; the checklist now marks the item
   `Major concern`. The derived value stays `Weak`; the cell is for the owning
   cluster check (E6).
3. Unsourced "Google sells AI … tools" sentences in the *Limitations*
   sections of P-2025-12 and P-2025-10 (outside the checklist), and in
   P-2024-02 (DORA 2024, `Brief in progress`).
4. PR #213 finding 5 (citing D-2026-08 for Claude as a writing aid in the two
   Rahman briefs) is still unapplied.
5. P-2025-13 Chen (All Hands AI) and P-2026-09 Armesto (Taller Technologies)
   have open product questions; their hosts were not approved.
6. P-2025-15 (Crowdbotics) and the Collov question in P-2025-18 stay open.

## Least-sure judgments

1. **Fincons, "of the kind".** Generative AI producing documentation of
   existing applications was judged of the kind as LLM generation of
   requirements specifications, following the broad reading used for
   Tencent (D-2026-09). A narrower reading would keep P-2025-16 at `Minor`.
2. **LogicStar, "sells".** The page shows customers, engagements and
   "Request an evaluation", no price. The link to the study rests on the
   dashboard's hosting domain.
3. **KPMG, not of the kind.** Enterprise application building "applying new
   technologies such as AI" was judged not to show a coding-agent tool or
   service. The consulting page was chosen over the AI service page; the AI
   pages read (KAIgen, AI platform development) also show no coding agent.
4. **Notion AI, not of the kind.** A workspace AI that writes and edits
   pages and databases was judged not a vibe coding tool.
5. **Strateegia lowered.** The product evaluated is the vendor's, but no
   vendor link to the authors is visible; the rule needs a visible link.
6. **Google, Antigravity.** Judged of the kind for DORA, He (Cursor) and
   Agarwal. The page names Gemini 4, not the models studied, and is undated.
7. **Direction of change.** Marks rise for five briefs and fall for three;
   the falls follow from the rule's default for a missing statement.
8. **Korean glosses** in D-2026-12 and P-2026-29 are the author's.

## Checks run on this head

Listed with results in the report to the caller. The validator's check for
exactly one new work record is expected to fail until the caller adds the work
record.

## First independent review and corrections (2026-12-20)

The first review (claude-sonnet-5-5, head `ab4284a`) was filed in two parts: [part A](issue-208-2026-12-20-company-pages-review-part-a.md) (six new sources), `Corrections required` with two material findings, and [part B](issue-208-2026-12-20-company-pages-review-part-b.md) (nine citing briefs), `Confirmed` with seven non-material findings. Because any correction changes the reviewed head, all findings that carried an exact fix were applied together by claude-fable-5-2, with the reviewers' texts, for one repeat review. No mark, count or design class changed.

| Finding | Where | Correction |
| --- | --- | --- |
| A-F1 (material) | D-2026-11 brief, registry row, `REFERENCES.md`, P-2025-18 item, trace T208C-1 | "sells ... in its paid plans" replaced: the page shows a Free trial and Business and Enterprise plans with monthly credits and no price. The same wording ("offers", "plans that include it") replaces "sells" and "paid for" in the brief's purpose, checklist and use sentences. |
| A-F2 (material) | D-2026-16 brief, integration audit | The list of unsourced "Google sells" texts now names all five places. |
| A-F3 | D-2026-16 interpretation; P-2026-20 and P-2026-18 items | The uses are attributed to the page's list headed "Gemini helps your team:" in the Engineering tab, not to Antigravity itself. |
| A-F4, B-5 | D-2026-11; P-2025-18 item | The page's "build" sentences are recorded, with the author's reading. Checked on the page again on 2026-12-20. |
| A-F6 | work record | "eight" → "nine" evidence briefs. |
| A-F7 | D-2026-14, D-2026-15 checklists | "sells the offer" → "offers to customers the service". |
| B-1, B-2, B-3 | P-2025-18, P-2026-18, P-2026-22 | "not stated" now names where the reader looked. |
| B-4 | P-2026-18, P-2026-26, P-2025-16 | "not recorded elsewhere in this brief" replaced by what the brief does record. |
| B-6 | P-2026-26, P-2025-16 items | The items now say that the page shows an offer to customers and no price, and that the author reads that as selling. The optional sentence about the name Müller was not added. |
| B-7 | this record | The paragraph "No matrix row strength changes" lists the rows of all nine sources. |

Deviations from the reviewers' texts: for B-5 the D-2026-11 bullet is part A's, without the Free-plan "Basic forms" and "Basic sites"; the A-F3 wording in the P-2026-20 and P-2026-18 items is the author's; the A-F1 extras are listed above.

For the maintainer, from the reviews (reading questions, not findings): whether Fincons' GenAI modernisation offering is "of the kind" for a study of LLM-written requirements (narrow reading: P-2025-16 back to `Minor concern`, count 3); whether an offer without a price counts as "sells" (LogicStar, Fincons); whether KPMG's AI-assisted application building is "of the kind" (broad reading: P-2026-29 `Major concern`, count 5); whether evaluating one vendor's product is itself a link (P-2026-22 would be `Major concern`, count 6). Part B also found, on pages that are not registered, that the Strateegia terms page names an operator in Recife and that the LogicStar dashboard page names LogicStar AI as one of its makers; neither is used here.

## Second independent review and the maintainer's decision (2026-12-20)

The [second review](issue-208-2026-12-20-company-pages-second-review.md) (claude-sonnet-5-5, head `63dd9a8`) found every first-review fix applied and returned `Corrections required` with findings R1 to R6: one material (R1: the "Exact source result" cell of trace row T208C-1 still said "paid plans") and five non-material wording points in this record, the D-2026-11 and D-2026-12 briefs, `REFERENCES.md` and the documentary index. Under the round limit the question went to the maintainer on a decision card; on 2026-12-20 the maintainer chose "Fix, then one short check". R1 to R6 were applied with the reviewer's texts, including the optional sentence in the D-2026-12 checklist; in the documentary index the replaced words were "the page shows no coding or prototyping product". No mark, count, design class, state or date changed.
