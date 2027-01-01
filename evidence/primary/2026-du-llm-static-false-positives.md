+++
source_ids = ["P-2026-07"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Du et al.: LLMs filtering static-analysis false alarms at Tencent

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and 2 passages that were wrong, imprecise
or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for TST-2. What it found is
added under *Further results of the original, second look*, and 2 passages that were
wrong, imprecise or out of date are corrected
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: REV-2 `Cannot distinguish` / `Weak` (`tencent-alarm-triage`); TST-2 `Supports` / `Weak` (`tencent-alarm-triage`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v1 (26 January 2026) as the current version; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D15, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Xueying Du, Jiayi Feng, Yi Zou, Wei Xu, Jie Ma, Wei Zhang, Sisi Liu, Xin Peng and
Yiling Lou. *Reducing False Positives in Static Bug Detection with LLMs: An
Empirical Study in Industry*. [arXiv:2601.18844v1](https://arxiv.org/abs/2601.18844v1),
26 January 2026, the only version listed. No comment, journal reference or venue;
preprint.

**P-2026-07; primary empirical research; industrial evaluation study.** Reviewed object:
arXiv **v1**. Read on 2026-11-29 through WebFetch (abstract page and the whole v1 HTML
text in three passes; quotes confirmed by exact-string prompts). Figure 3 (results by
bug type) is an image; it was read on 2026-12-31.

## Research question, design and population

RQs (§1, §3.2): prevalence of false positives in industry (RQ1); effectiveness of
LLM-based false-alarm reduction, by basic LLMs, prompting strategies, hybrid
LLM-plus-static-analysis techniques and comparison with learning-based methods (RQ2);
time and monetary cost (RQ3); results by bug type and failure cases (RQ4). Setting:
Tencent's advertising and marketing services business line; proprietary static analyzer
BkCheck; three bug types (null-pointer dereference, out-of-bounds, divide-by-zero),
September 2024 to June 2025, mostly C/C++. Dataset (Table 1): **433 alarms, 328 false
and 105 true** (NPD 107/29, DBZ 139/19, OOB 82/57), labelled in two manual rounds
(developers, then reviewers, seniors for disputes); unresolved or context-incomplete
cases were removed. §3.1 says of the manual review, and not of the removed cases, that
"it is highly unlikely that true positives were inadvertently discarded". Methods: four
LLMs (GPT-4o, Claude-Opus-4, Qwen-3-Coder, DeepSeek-R1) with four prompting strategies;
two hybrid techniques, LLM4SA and LLM4PFA; four learning-based baselines trained on
public data. FPR_R is the share of false alarms eliminated; recall is on true bugs.

## Directly observed findings

Every summary result of §4 (as extracted from Tables 2–4):

- **Hybrid techniques (favourable).** Abstract (verbatim): "hybrid techniques of
  LLM and static analysis eliminate 94–98% of false positives with high recall".
  LLM4PFA: FPR_R 0.98 / 0.94 / 0.98 / 0.95 with recall 0.75 / 0.88 / 0.79 / 0.86
  (GPT-4o / Claude / Qwen / DeepSeek). LLM4SA: FPR_R 0.84–0.96, recall 0.65–0.86.
- **Recall below the firm's threshold (limiting).** §5.1.1 (verbatim): "recall
  remains below the enterprise-expected threshold of 90%".
- **Standalone prompting (weaker).** FPR_R ranges: basic 0.26–0.52, chain of
  thought 0.24–0.40, few-shot 0.43–0.72, bug-type prompts 0.52–0.65; accuracy as low
  as 0.40 for basic prompting.
- **Learning-based baselines.** FPR_R 0.19–0.34 for Devign, ReGVD and LLMAO;
  LineVul labelled everything a false positive (FPR_R 1.00, recall 0.00). §4.3.2
  (verbatim): "all evaluated LLM-based methods consistently outperform deep
  learning approaches"; this is not true for every metric in the tables (basic
  prompting accuracy 0.40 is below Devign's 0.44).
- **Cost (favourable, Table 4).** Time per alarm 2.1 s to 109.5 s (LLM4PFA 12.6–58.3
  s); API cost per alarm $0.0011 to $0.12 (LLM4PFA $0.0025–$0.120). The manual
  comparison is interview-based: §4.2 "the average time required to examine a
  single alarm was approximately 10 minutes per round" and "one single bug alarm
  would cost 10 to 20 minutes of manual inspection effort" (five interviewees). It
  is not a measured labour comparison.
- **Prevalence.** The dataset is 76% false positives; the RQ1 answer cites about 90%
  including excluded records (two figures for different denominators).
- **Failure cases (§4.5).** Failures concentrated in long functions and many
  conditionals; the text says that performance "is lowest on Null Pointer Dereference".
  In Figure 3 the accuracy of the hybrid methods is not always lowest there: LLM4PFA is
  lower on out-of-bounds with both models, and LLM4SA with Qwen (see *Further results of
  the original*).
- **Unmeasured claim.** §5.1.1: explanations cut reviewer time "from about 10
  minutes to approximately 3 minutes" (partial quote); no method is described.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-08.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Results by type of bug, in the order NPD/OOB/DBZ, for basic, CoT, few-shot, bug-type, LLM4SA and LLM4PFA | GPT-4o accuracy: .33/.51/.64; .49/.52/.46; .36/.42/.70; .35/.63/.59; .77/.83/.95; .92/.88/.97. GPT-4o FPR_R: .32/.35/.61; .42/.38/.39; .27/.26/.65; .23/.77/.59; .75/.82/.94; .95/1.00/.99. Qwen accuracy: .47/.50/.66; .40/.46/.56; .56/.79/.78; .41/.68/.82; .92/.84/.98; .96/.86/.98. Qwen FPR_R: .48/.34/.67; .31/.23/.51; .52/.87/.78; .30/.79/.83; .93/.96/.99; .95/1.00/.99. Recall by type is not given. | p. 9, Figure 3 (values printed on bars) |
| Recall of the other methods | Recall: basic .66/.83/.62/.84 (GPT-4o/Claude/Qwen/DeepSeek); CoT .76/.94/.79/.90 (two reach 90%); few-shot .64/.74/.59/.83; bug-type .54/.87/.64/.83; Devign .61, ReGVD .87, LLMAO .67 (LineVul .00) | p. 8, Tables 2 and 3 |
| What the authors conclude for practice | "recall remains below the enterprise-expected threshold of 90% ... Nevertheless, LLM-based methods can feasibly replace at least one round of manual review in multi-stage validation workflows, reducing overall human effort significantly" (not measured) | p. 9, §5.1.1 |
| Where the results may not hold | Strong performance "partly reflects the limited context sensitivity of the static analyzers used, where most warnings involve only short code fragments. For cases requiring deeper interprocedural reasoning, effectiveness degrades" | pp. 9-10, §5.1.1 |
| Cases that every method got wrong | Functions of all-method failures: 95.6 lines longer than the dataset average, 67.7 longer than cases only LLM4PFA got right; conditionals 21 and 18.9 higher. | p. 9, §4.5 |
| Prose and Figure 3 on the type of bug | The prose says performance "is lowest on Null Pointer Dereference", but Figure 3 has OOB below NPD for LLM4PFA accuracy (GPT-4o .88 vs .92; Qwen .86 vs .96) and LLM4SA Qwen accuracy (.84 vs .92); CoT GPT-4o is lowest on DBZ for accuracy (.46) | p. 9, §4.5 and Figure 3 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for TST-2 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-06.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Precision of each method | Precision, F1 and FPR_P for every method. LLM4SA precision .63/.68/.85/.77, F1 .72/.70/.74/.81 (GPT-4o/Claude/Qwen/DeepSeek). LLM4PFA precision .93/.83/.93/.84, F1 .83/.85/.86/.85. Standalone prompting precision .26-.46. Devign, ReGVD, LLMAO, LineVul precision .35/.26/.22/.00. | p. 8, Tables 2 and 3 |
| The two variants whose recall reaches 90% | Chain-of-thought prompting. With Claude-Opus-4: recall .94, FPR_R .25, precision .29. With DeepSeek-R1: recall .90, FPR_R .24, precision .28. The other two models with this strategy: GPT-4o recall .76, FPR_R .40; Qwen-3-Coder .79 and .38. (Row added after the labelling of TST-2, from the table as an image.) | p. 8, Table 2 |
| Limit on finding new bugs | "their capacity to discover new bugs remains bounded by the detection capabilities of static analyzers themselves" | p. 10, §5.1.1 |
| The manual inspection that the labels come from | The two-round manual inspection is the routine process: "this review phase is part of Tencent's routine code review workflow", and its records are the ground-truth labels. BkCheck is "a critical gated check-in by scanning each commit". | p. 4, §3.1; p. 6, §4.2 and Figure 2 |
| What the two hybrid techniques and the few-shot prompts use | LLM4SA gives the model "extensive code context surrounding the reported sink (e.g., callers, callees, and hundreds of lines of relevant code)". LLM4PFA "integrates static analysis-derived path constraints with agent-driven, context-aware reasoning" to judge source-to-sink reachability. Few-shot examples "were manually constructed". | p. 5, §3.2; p. 10, §5.2 |

## Derived calculations

Recomputed by script: 328 / 433 = **75.8%** false; per-type totals 136, 158 and
139. Missed true bugs implied by LLM4PFA recall on 105 true alarms: about **26**
     (GPT-4o), **13** (Claude), **22** (Qwen) and **15** (DeepSeek), rounded from the
     printed recall. Machine time of LLM4PFA (12.6 to 58.3 seconds for an alarm, Table
     4) is about 10× to 95× below the 600–1,200-second interview estimate, and that of
     all methods together (2.1 to 109.5 seconds) about 5.5× to 570×, but machine time
     and the interview estimate are measured differently.

## Source-author interpretation

LLM-based filtering, especially combined with static analysis, shows large
potential for reducing false alarms cost-effectively; recall must
improve for enterprise use.

## Repository interpretation

A narrow, favourable control result in one company: an automated triage step
removed almost all false static-analysis alarms at low machine cost, while missing
roughly 12–25% of the true bugs, below the firm's own 90% recall threshold. It is
a candidate functional substitute for one review/test chore, alarm triage, not a
whole-node improvement. Labour savings are inferred from interview estimates, not
measured. LLM4PFA is the authors' own earlier technique and the evaluation runs on
company-controlled data.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| TST-2 | Supports (narrow, bounded) | The better hybrid technique, LLM4PFA, eliminated 94–98% of false alarms with recall 0.75–0.88 (Table 2); across both hybrid techniques FPR_R is 0.84–0.98 and recall 0.65–0.88 (LLM4SA 0.84–0.96 and 0.65–0.86). The abstract's "94–98% … with high recall" is the source's wording. This cuts false-alarm burden at low machine cost; but recall below 0.90 means missed true bugs, below the 90% threshold (§5.1.1), and human effort was not measured. |
| ALT-1 | Partly consistent (narrow) | Automated triage supplies part of the alarm-review function; the missed true bugs show the substitute is incomplete. |
| REV-2 | Context | Alarm triage is adjacent to review; no review-path cost or ownership outcome. |
| ALT-6b | Context | Net value depends on the cost of missed true bugs, which is not valued. |

**Source hypothesis comparison.** TST-2 predicts better assurance per total
effort from suitable automation; its weakening condition includes "unchanged or
worse relevant detection". Here false-alarm burden falls sharply while some true
detections are lost, so the result supports a lower-burden triage step only if
the lost recall is acceptable to the owner, which the source does not decide.
Strength if used: moderate for false-alarm reduction on this dataset; weak for
labour or lifecycle value.

## Source strength

- Source kind: study.
- Design (studies): descriptive, survey or case study. Industrial evaluation
  study: four LLMs, four prompting strategies, two hybrid techniques and four
  learning-based baselines run on one labelled dataset of 433 alarms (§3,
  Table 1, Tables 2–4).
- Selection: Major concern. Alarms from one business line, three bug types,
  September 2024 to June 2025, mostly C/C++ (Table 1). Unresolved or
  context-incomplete cases were removed during labelling; the dataset is 76%
  false positives against about 90% including excluded records. The number of
  excluded alarms is not stated (read in the original on 2026-12-17, §3.1 and
  §4.2; not recorded elsewhere in this brief).
- Confounding: Minor concern. All methods run on the same alarms; LLM
  randomness handled by three runs and a majority vote (§6). The
  learning-based baselines were trained on public data, not on the company's
  alarms.
- Measurement validity: Minor concern. FPR_R and recall measure what they
  claim, but labels rest on internal reviewers without agreement statistics
  (§6). Manual effort is an interview estimate (§4.2), and the claim that
  explanations cut reviewer time (§5.1.1) has no method described.
- Precision and reported uncertainty: Major concern. Tables 2–4 give point
  values only, with no interval, standard deviation or test, and no variance
  across the three runs (read in the original on 2026-12-17, §4.1 and
  Tables 2–4; not recorded elsewhere in this brief).
- Conflict of interest: Major concern. Four authors are Tencent employees
  (affiliation 2) and the data are Tencent's. The paper describes Tencent as
  covering 'social media, digital entertainment, and cloud computing' (§1) and
  BkCheck as developed by 'Tencent's CodeCC platform' (§3.1, read in the
  original on 2026-12-17; not recorded elsewhere in this brief); it does not
  say that Tencent sells static-analysis or LLM tools. Tencent's sale of such a
  tool: Tencent Cloud sells CodeBuddy, an LLM-based code assistant whose listed
  capabilities include code completion and code review, with a purchase button
  and a promotion for new purchases, renewals and expansions; the page shows
  no prices (Tencent Cloud product page,
  [D-2026-09](../documentary/2026-tencent-cloud-codebuddy-page.md),
  https://cloud.tencent.com/product/acc, in Chinese, opened on 2026-12-17; the
  author's reading of the page). The study evaluates LLM-based techniques for
  analysing code, so the author judges this a tool of the kind studied. Four
  authors (Du, Zou, Peng, Lou, Fudan University) wrote LLM4PFA, the best
  technique evaluated. Funding not stated: no funding or acknowledgements
  statement appears in the paper (read in the original on 2026-12-17).
- Transparency of data, method or code: Minor concern. The dataset is not
  released for confidentiality; methods and detailed results are in a
  replication package (read in the original on 2026-12-17, §1 and reference
  list; not recorded elsewhere in this brief). The analyzer BkCheck is
  proprietary.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive (industrial
  evaluation on one dataset); three major concerns.

## What the source does not establish

Measured reviewer time savings; acceptability of the missed true bugs;
generalization to other analyzers, languages, bug types or firms; lifecycle ROI;
performance on alarms excluded during labelling.

## Limitations, conflicts and external validity

§6: label reliability rests on internal reviewers without agreement statistics;
LLM randomness (three runs, majority vote); one company over ten months; mostly
C/C++ memory-safety bugs; cost and time depend on the API and hardware. Four
authors are Tencent employees and the data are Tencent's; four authors (Du, Zou,
Peng, Lou) wrote LLM4PFA, the best technique evaluated. Affiliations: Fudan
University and Tencent. No funding or acknowledgements statement appears in the
text read.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (REV-2 `Cannot distinguish` / `Weak` (`tencent-alarm-triage`); TST-2 `Supports` / `Weak` (`tencent-alarm-triage`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
- `report/appendices/mechanism-hypotheses.md`, HUM-3 matrices (entry added on
  2026-12-26 under #236; the source has had a row there since 2026-12-17, under
  #177). State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): remedy, AI tools for the receiving role: `Weakens` /
  `Weak`. The matrices hold the current labels. The register is a non-resetting
  `Current use` path, so no state or date changes.

**TST-2 on 2026-12-31,** after every row of its matrix was labelled again (#236, step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-tst2-labelling.md)):
`Not informative` (`mixed-results`) / `Weak`. The matrix holds the current label, and
what this brief says elsewhere of TST-2 is history. The register is a non-resetting
`Current use` path.

## Repository integration audit

- Source ID and exact version: P-2026-07, arXiv v1 (2026-01-26), read 2026-11-29.
- Search on 2026-11-29: ID, "2601.18844", "Xueying", "Tencent", "LLM4PFA",
  "BkCheck", "false positives" across `report/`, `README.md`, `protocols/`,
  `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`,
  `DOCTRINE.md`. Only the #111 review records mention it.
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`, the seven
  sources P-2023-03, P-2025-13, P-2025-14 and P-2026-07 to P-2026-10, which include
  this one); the other six sources are in [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
