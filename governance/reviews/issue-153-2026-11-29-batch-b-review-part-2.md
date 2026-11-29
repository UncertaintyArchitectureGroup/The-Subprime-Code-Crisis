# Issue #153 phase 1, Batch B — independent review, part 2 (P-2026-11 to P-2026-16)

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-batch-b`, head `37153f942c8c7d151c285a2b86e5f1e1f848ea70`,
base `origin/main` `e1cff0d` (an ancestor of the head; 0 commits behind in the local clone).

**Scope of this record.** Six of the 13 Batch B sources: P-2026-11 (Singh),
P-2026-12 (He), P-2026-13 (Kaufman), P-2026-14 (Balepur), P-2026-15 (Bergh) and
P-2026-16 (Linux Foundation); their briefs under `evidence/primary/`, and their
rows in `evidence/SOURCES.md`, `REFERENCES.md` and `evidence/primary/README.md`.
The other seven sources, and the shared changelog, handoff and work record, are
covered by a separate reviewer and are not judged here, except where those
files describe these six.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. Adding this record makes Repository
Intelligence stale until it is rebuilt.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `ee730e9`, `a6317e4` and `37153f9`.
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, which is also the session named in the author's commit trailers. The model differs from the author's.
- **Access to the author's notes or session:** None to the author's conversation or reasoning. Inputs: (1) the committed [implementation record](issue-153-2026-11-29-batch-b-implementation.md) and work record, read for access routes, judgment calls and claims to test; (2) the launching brief, which named the six sources and the checks to run; (3) the Batch A [review record](issue-153-2026-11-29-independent-review.md), read for the record shape. Every finding rests on originals opened and commands run by this reviewer.
- **Flow reviewed:** Flow A — Add source, for P-2026-11 to P-2026-16.
- **Materials independently checked:** the status model, evidence-review, integration-audit and independent-review playbooks; the six briefs in full; their registry, index and bibliography rows; the card statements for H0-A, H0-B, ALT-1, ALT-5, ALT-6, COD-1/2, REV-1/2, TST-1/2 and HUM-1 in `report/appendices/mechanism-hypotheses.md`; the registry rows for P-2025-12 and P-2026-02; a repository-wide search for each source.
- **Originals opened by the reviewer (exact version and location; unopened originals):** see [Originals opened](#originals-opened). Unopened: every figure as an image; the P-2026-12 supplementary appendices beyond what the v3 HTML conversion carries; v1 and v2 of P-2026-12; the OSF and Zenodo materials of P-2026-13 and P-2026-16; the P-2026-14 PDF between the main text and the rubric appendix was opened only as converted text (Table 7 partly garbled).
- **Numbers recomputed (script or method; where not possible, why):** by Python script; see [Numbers recomputed](#numbers-recomputed). No model estimate can be re-run (no microdata).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, each card table and source hypothesis comparison against the card statements. Findings are in the per-source section.
- **Outcome:** `Corrections required`
- **Discrepancies found:** P-2026-12: the main outcome is authored PRs, which the brief and registry call merged PRs, and two card rationales rest on that label; an abstract-level result and four Table I rows, one of them adverse, are missing. P-2026-14: the PDF's appendix, which holds tabulated results the brief says do not exist in text, was not read; one card direction is overclaimed; several text and caption results are missing; the registry phrase about group means is wrong. P-2026-16: a chart-only value is given as a finding, and the favourable side of the same chart and a favourable executive-summary result are missing. P-2026-13: comparators merged in the card rows; a cost result missing. Listed under [Corrections required](#corrections-required).
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None new. The maintainer may wish to decide whether P-2026-14 can carry `Verified` while its main-outcome group means remain figure-only (see the per-source finding; this reviewer's answer is yes, once the appendix is read and the brief says exactly what is and is not read).
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to this record's scope at head `37153f9`. Under
the [same-PR rule](../status-model.md#same-pr-final-verification), condition 2,
the proposed `Verified` / 2026-11-29 state does not stand on this head for the
sources that need corrections; the corrections need a new commit that is not
record-only, and review is repeated on the new head. The repeat can be limited to
the delta if the delta is limited to the corrections below.

| Source | Evidence content at this head | Confirmable unchanged |
| --- | --- | --- |
| P-2026-11 (Singh) | No material discrepancy; two observations | Yes |
| P-2026-15 (Bergh) | No material discrepancy; one observation | Yes |
| P-2026-13 (Kaufman) | Quotes and numbers right; comparator wording and one omitted result | After corrections 9 and 10 |
| P-2026-16 (Linux Foundation) | Quotes right; one chart-only value presented as read, favourable results omitted | After corrections 11 to 13 |
| P-2026-12 (He) | Material mislabel of the main outcome; omitted results | After corrections 1 to 4 |
| P-2026-14 (Balepur) | Evidence review incomplete: appendix unread; one direction overclaimed | After corrections 5 to 8 |

This is not a partial confirmation. No source is `Confirmed` by this record.

## Originals opened

`curl` through the proxy reached none of arxiv.org, export.arxiv.org or
linuxfoundation.org (no connection). Every original was read through WebFetch (a
page or PDF converted to text and answered by a helper model that will not quote
more than about 125 characters). "Confirmed" below means an exact-string or
exact-number question against that conversion, in most cases in two separate
passes; it is not a byte comparison. Figures were not seen as images.

| Source | Version and location opened | Passes | Result |
| --- | --- | --- | --- |
| P-2026-11 | arxiv.org/abs/2604.19931v1; arxiv.org/html/2604.19931v1 | 1 + 2 | Title, five authors, v1 only, 2026-04-21, no comment or journal reference: confirmed. All quotes, counts, Table 2 values, β, SE, p-values, time medians and percentages: confirmed. |
| P-2026-12 | arxiv.org/abs/2607.01904 (shows v3, 2026-11-11, submitted 2026-07-03); arxiv.org/html/2607.01904v3 | 1 + 4 | Citation, six authors, dates: confirmed. Tables I, II, III, IV, VII, all quoted strings, footnote 1, App. E-D, App. C-D: confirmed. **Outcome definition differs from the brief** (§III-C, footnotes 3 and 6). |
| P-2026-13 | arxiv.org/abs/2607.08885v1; arxiv.org/html/2607.08885v1 | 1 + 2 | Citation, four authors, v1 only, 2026-07-09: confirmed. All quotes, 106/86, 26 × 2 × 5, 73.9%/49.0%, OR 2.94, p = 0.037, OR 0.58, 3.99/4.25, times, ρ, 7/12, funding: confirmed. |
| P-2026-14 | arxiv.org/abs/2607.26375v1; arxiv.org/html/2607.26375v1 (to character 100,000 and the tail from 100,000); **arxiv.org/pdf/2607.26375v1** (characters 0–100,000 and the tail of 111,188) | 1 + 3 + 2 | Citation, six authors, v1 only, 2026-07-29: confirmed. Quotes, Tables 1–3 values, funding: confirmed. The HTML conversion ends in the references and has no appendix body; **the PDF conversion carries Appendix A with Tables 5–8 and the Figure 9 path-model values**, which the brief does not use. |
| P-2026-15 | arxiv.org/abs/2609.21194v1; arxiv.org/pdf/2609.21194v1 | 1 + 1 | Citation, four authors, v1 only, 2026-09-18: confirmed. Every Table 3 and Table 4 value, ANOVA, LRT values, quotes, exclusions, usage split, grant sentence, AI disclosure, ethics: confirmed. |
| P-2026-16 | linuxfoundation.org/research/oss-development-gen-ai-era-2026 (report page); the PDF linked from it | 1 + 3 | Authors, foreword, October 2026 cover, DOI on the page only, CC BY-ND 4.0, Red Hat as sponsor: confirmed. p. 6, p. 9 and p. 15 sentences, Figure 2 label, p. 29 table, n labels: confirmed. The Figure 1 "52%" is **not in any sentence**; it is one of 14 unaligned chart numbers. |

## Numbers recomputed

Script `/tmp/rev2/scripts/numbers.py` (not committed; inputs are the values the
sources print). Output on 2026-11-29:

```text
P-2026-11: 30+39+28 = 97; 20+27+15 = 62; 97-62 = 35; 20+20+15 = 55;
           27.68/11.13 = 2.49 and 27.68/11.60 = 2.39 ("more than twice": holds)
P-2026-12: 44.3/21.2 = 2.09; 43.4/21.2 = 2.05; exp(.38) = 1.462; exp(.354)-1 = 42.5%;
           exp(.093)-1 = 9.75%; exp(.54) = 1.716; exp(.11)-1 = 11.6%; exp(.143)-1 = 15.4%;
           exp(.181)-1 = 19.8%; exp(.202)-1 = 22.4%; 3.1/1.5 = 2.07; 451+113 = 564;
           5.3-4.8 = 0.5 (source states 0.3); .14+.45-.05 = .54; 1-21/39 = 46%;
           89-68 = 21 points; Table VII maximum .369 (the quoted range ends at .35)
P-2026-13: 106-86 = 20; 26*2*5 = 260; 100-49.0 = 51.0; 86*10 = 860 (source: "18/737");
           62.7-54.3 = 8.4 points (untested)
P-2026-14: 59-5 = 54; Table 1 n sum 45 and Table 2 n sum 48 (not partitions of 27);
           PDF Figure 9: .065+.177-.204 = .038 (equals the printed total effect)
P-2026-15: 59-4 = 55 = 29+26; Hedges g from the rounded means and SDs: -1.26, 0.74,
           0.73, 1.05, 1.11 (reported -1.24, 0.71, 0.77, 1.05, 1.11; within rounding);
           Holm on (<.001, .005, .010) gives .010 and .010 (reported .011);
           14/29 = 48%, 22/26 = 85%, 13/29 = 45%, 17/26 = 65%, 12/29 = 41%
P-2026-16: 1.96*sqrt(.25/234) = 6.41%; the same formula gives 10.0% at n = 96,
           9.3% at n = 111, 7.4% at n = 174; 33+38 = 71; 1-126/258 = 51%
```

All values in the briefs' "Derived calculations" sections match. Not
reproducible: every model estimate; the P-2026-14 group means (figure-only); the
P-2026-16 counts (percentages only).

## Per-source findings

**P-2026-11 — Singh et al.** Citation, version and date are right. Every quote is
verbatim and in context: "Across conditions, we found no significant differences
in the learning outcomes" is in the introduction; "There was no significant
difference between the other two pairs of conditions" follows the Level 1 result;
the abstract's "highest-quality hints" is correctly bounded in the brief by the
statement that Deferred versus on-demand is not reported for overall quality. The
null learning result, the favourable hint-quality result, the time cost and the
attrition are all present. Card rows are supported: HUM-1 `Context` for a
non-significant result after 35 of 97 post-tests were lost is right, and the brief
does not treat it as equivalence. Observations 1 and 2 only. **No material
discrepancy.**

**P-2026-12 — He et al.** Citation, v3 date, tables and quotes are right, and the
two source-internal discrepancies the brief reports (43.4 versus 44.3; 0.3 versus
5.3 − 4.8) are real. Three defects:

- *Outcome label (material).* §III-C defines the outcome as "the number of PRs
  authored by developer i in month t"; footnote 3: "We count *authored* PRs because
  whether a PR merges also depends on its reviewers." Footnote 6: "This counts
  authored PRs per *active* developer", and on "the mandate's own metric, merged PRs
  per *engineer* with zero-output months included, the increase is larger" (2.31×);
  "Re-estimating Eq. 1 on merged PRs barely changes the adoption coefficient
  (+0.354 to +0.347)", "since the merge rate drifts down only slightly (from 91% to
  85%)". The 196,212 PRs are all non-bot PRs. The brief's repository interpretation
  says "merged-PR throughput per developer rose … (main estimate 1.46×)" and
  "Because the counted output is merged PRs, the gain passed through the review
  gate in count terms"; the H0-A row says "Merged PRs are already downstream of
  review"; the H0-B row says "Accepted work grew (merged PRs)"; the registry row
  says "1.46× merged PRs with AI adoption". None of 21.2 → 44.3, 2.09×, +0.354,
  +0.38 or 1.46× is a merged-PR number. The only merged-PR results are +0.347
  (Eq. 1) and the raw 2.31×; the 1.46× calendar-fixed-effects estimate was not
  re-estimated on merged PRs.
- *Omitted results.* The abstract's "extra working days account for at most
  one-fifth of the throughput increase" (§IV-A: "only a fifth of the total gain at
  April 2026 usage"; about a third of the adoption jump) is absent, although it is
  one of the abstract's findings. Table I has six outcome rows; the brief gives two.
  Missing: log(1+Avg PR Size) +0.317\*\*\* / +0.286\*\*\*; log(1+Avg Review Time)
  +0.111\* / −0.029; log(1+Avg Review Comments) +0.037 (p < 0.10) / +0.340\*\*\*;
  **Merge Rate +0.006 / −0.013\*** (adoption / post-mandate). The brief claims
  "Every summary result of §IV, favourable, null and adverse".
- *Card wording that depends on the omission.* The REV-1 row lists "merge
  probability did not fall" among the evidence against harm. That is true of the
  per-PR label estimate in Table IV (+0.006 / +0.011), but the developer-level
  merge rate fell after the mandate (−0.013\*; 91% → 85% in footnote 6), while
  §IV-C says "The merge rate stayed essentially flat". The paper itself says the
  merge rate "says little about quality" because the gate changed.

The directions themselves (REV-1 `Mixed`; H0-A, H0-B, ALT-1, REV-2, ALT-5, ALT-6a
`Context`) are supported once the rationales are corrected. "Automated review
replacing human coverage" in the registry is the paper's own reading ("Automated
review thus replaced part of human review rather than only adding to it", §IV-C).
The dependence statement is right and sufficient: He, Agarwal and Vasilescu are
authors of P-2025-12 and P-2026-02; the paper says it "previously used" the same
design in its reference to *Speed at the Cost of Quality*; the data are separate
and proprietary. The registry and index rows carry the same-author-family note.

**P-2026-13 — Kaufman et al.** Citation and all quotes are verbatim and in
context. The brief is right that the paper's labels are exact, over-specified,
under-specified, incorrect and no comment, and that "faithful" is not a condition.
The null result for comments, the adverse under-specified result and the
favourable exploratory results are present. Two defects:

- *Comparators merged.* OR = 0.58 (p = 0.037) compares under-specified with
  **exact** comments. The confidence result (4.25 versus 3.99, p = 0.005) compares
  under-specified with **no comment**. Against no comment, the paper reports
  accuracy of 54.3% versus 62.7% and no test. The findings bullet keeps these
  apart, but the repository interpretation ("vague comments lowered accuracy while
  raising confidence"), the REV-2 row ("under-specified explanations reduced
  accuracy (OR 0.58) while raising confidence") and the ALT-6b row ("a harm for
  under-specified comments") read as one comparison against no aid, which is the
  comparison a remedy card needs and the one the paper did not test.
- *Omitted result.* §6.1/§6.2 report that comment condition affected response time
  (p = 0.022; estimated means 94.3 s with no comment, 114.5 s exact, 111.8 s
  under-specified, 109.6 s over-specified, 105.3 s incorrect; "Participants took
  the longest time to respond when looking at exact comments"). This is a cost of
  the aid with no accuracy gain and bears directly on the ALT-6b row. The brief
  claims "Every summary result of §6".

Directions (REV-2 `Weakens (within scope)`, ALT-6b `Supports (within scope)`, the
rest `Context`) are supported by the pages read.

**P-2026-14 — Balepur et al.** Citation and quotes are verbatim. The §4.3 sentence
"agent users still have significantly lower comprehension" belongs to the
comprehension regression that adds initial accuracy, as the brief says. Four
defects, and the judgment asked of this review:

- *Appendix not read.* The brief reads the HTML, whose conversion ends in the
  reference list. The PDF (`arxiv.org/pdf/2607.26375v1`) converts to 111,188
  characters and carries Appendix A. This reviewer read from it: Table 7
  (comprehension by question type, chatbot mean, Δ, p, d: select names and IDs
  −0.093, p = 0.035; identify own code −0.367, p < 0.001; purpose −0.230,
  p = 0.004; **change −0.009, p = 0.916**), which is the content of the Figure 4
  caption's "poor comprehension persists for 3/4 question types (all but change
  questions)"; Δ by file type (−0.203, −0.127 with p = 0.061, −0.309); the Figure 9
  path model (group → extension accuracy: direct 0.065, p = .608; through initial
  accuracy 0.177, p = .006; through comprehension −0.204, p = .003; total 0.038,
  p = .712); Tables 5 and 6 (agent code longer: 124.89 versus 83.08 lines); and
  Table 8. The agent column of Table 7 was garbled in this conversion. The brief's
  statements "No group means are available in the text" and the registry phrase
  hold for the Figure 4 outcomes but not for the paper as a whole. The path-model
  total (0.038, p = .712) also matters for wording: the Figure 1 caption says
  "Agent users can better extend their code without agents, but this reverses when
  controlling for initial task accuracy", the Figure 4 caption says agent users are
  more accurate in the initial task "but not when extending code", and §4.3 speaks
  of "similar extension accuracy over ai groups". The brief's "apparent extension
  advantage disappears" should be replaced by the source's own numbers.
- *COD-1 direction overclaimed.* COD-1 predicts that the gain in candidate coding
  activity exceeds the gain in correct, accepted useful change. Here the agent
  raised rubric-scored accuracy on the initial task, which is correct completion,
  not activity. The extension task was a different task done with a different tool
  (the restricted chatbot, after a five-minute warm-up for agent users) and showed
  similar accuracy. That is not an activity-versus-accepted-change comparison.
  `Supports (weak, bounded)` is not supported by the pages read; `Context` is.
- *Omitted results available in text and captions.* The brief claims "Every summary
  result available in text, captions and tables". Missing: the Figure 4 caption's
  null result for change questions; Figure 5 caption, "BG ability only predicts
  initial task accuracy in chatbot users, with agents equalizing users regardless of
  BG" (favourable to the agent); Figure 6 caption (adjusted R² 0.40 → 0.42); Table 3
  rows "Code feels like my own" 2.5 ± 0.2 versus 3.7 ± 0.2 (an ownership self-report
  that bears on HUM-1), "Took mental effort" 1.9 versus 3.7, "Could easily extend my
  code" 3.1 ± 0.3 versus 3.2 ± 0.2 (null) and the preference rows (agent preferred
  by both groups, 4.2 and 3.9); prompt counts (5.8 versus 11.6 initial). §5's
  "Our sample size (n=27)" is also the only statement of the agent group's size and
  shows that "so all analyses are exploratory" refers to the §5 interaction
  analyses, not to the main comparison; the brief's limitations line ("moderate
  samples and exploratory analyses") should say so.
- *Registry phrase.* "group means read only from text and captions" says the group
  means were read. They were not; the main-outcome means are in Figure 4 only.

*Is `Reviewed brief` / `Verified` permissible with figure-only statistics?* At this
head, no: the evidence review is incomplete because a readable part of the original
with tabulated results was not read, and the brief asserts completeness. After
corrections 5 to 8, this reviewer's judgment is yes. The status model does not
require every figure value; the evidence-review playbook requires exact numbers and
uncertainty to be recorded where the source gives them and the limits to be stated.
The brief then records the caption bound (p < 0.002, d > 0.80), the appendix
values, and a plain statement that the Figure 4 means and intervals for background,
initial accuracy, time and extension were not read. The only repository use is a
bibliography line. Any later report use of a magnitude for this source would need
the figure read first; the brief should say that.

**P-2026-15 — Bergh et al.** Citation and every quote are verbatim and in context.
All Table 4 values, the ANOVA, the likelihood-ratio results, the exclusions
(one AI participant never used the assistance; three did not attempt Task 3, two of
them No AI), the 15/14 usage split (reported in §6 as not an a priori factor), the
Google.org grant sentence and the AI disclosure match. Favourable (score, time),
null (decay, difficulty, pupil, HRV) and adverse (recall, ownership) results are
all present; the "inconclusive" reading of HRV is kept. HUM-1 `Supports (immediate
individual component, bounded)` is supported and correctly limited by the
equal-decay result and the web-search comparator. The sentence that the deficit
"reflects reduced encoding during the task" is labelled repository interpretation;
the paper's wording is that both groups "forgot at the same rate". **No material
discrepancy.** Observation 3.

**P-2026-16 — Linux Foundation.** Authors, date, DOI location, licence and sponsor
are right. The p. 6, p. 9 and p. 15 sentences and the Figure 2 label are verbatim,
and the brief is right that the label ("low-quality and/or AI-generated") is wider
than the p. 9 sentence and the cover's "AI slop". Three defects:

- *Chart-only value presented as read.* The brief gives "increased review time
  reported by 52% of maintainers overall" for Figure 1 and builds the REV-1 row on
  it. No sentence in the report states 52% for review time; the text gives only
  64%, 55% and 46% by project size. In the conversion, 52% is one of 14 unaligned
  numbers in the chart area (29, 32, 13, 20, 21, 7, 17, 23, 57, 55, 46, 64, 52, 61)
  against seven row labels. The assignment to "All maintainers, increased" is
  plausible but was not confirmed by this reviewer and cannot have been by the
  author, who did not see the chart. The implementation record's rule is that a
  figure-only result records no value.
- *Favourable side of the same chart omitted.* Figure 1's legend has two
  categories, "Increased review time" and "Reduced review time". The text says
  "Solo maintainers stand out as the only role where reduced review time approaches
  or exceeds the share reporting an increase" and "Lead and co-maintainers bear the
  heaviest burden". The brief reports only the increase, on a card (REV-1) whose
  falsifier is stable or lower burden.
- *Favourable and unread results.* The executive summary says "Maintainers
  specifically benefit from highly efficient technical discussions and proposal
  reviews, saving between 25% and 40% of their time"; the text near Figure 20 gives
  maintainers −25% and contributors −12% for technical discussion, −26% and −7% for
  discussion on proposals, contributors −58% and maintainers −49% for code
  authoring. Low- and moderate-complexity tasks: 79% and 83% save time. None of
  this is in the brief, which claims "Every key finding". Figure 8 also has rows
  for improved code quality, improved security, lower maintenance burden, increased
  sustainability and increased innovation whose values are chart-only; the brief
  reports two rows and does not say the others exist and were not read.

REV-1 `Supports (weak, self-reported)` is defensible on the three text values by
project size, with the reduced-time category stated; the other directions are
`Context` and supported.

## AC-2 mappings

Every card ID named in the six briefs exists in
`report/appendices/mechanism-hypotheses.md` (HUM-1, HUM-2, ALT-1, ALT-5, ALT-6a,
ALT-6b under ALT-6, COD-1, REV-1, REV-2, TST-1, H0-A, H0-B).

| Source | Finding |
| --- | --- |
| P-2026-11 | HUM-1 `Context`, HUM-1 remedy `Mixed`, ALT-6b and ALT-5 `Context`: supported. |
| P-2026-12 | Directions supported; H0-A, H0-B and REV-1 rationales to correct (corrections 1 and 3). |
| P-2026-13 | Directions supported; REV-2 and ALT-6b rationales to state comparators (correction 9). |
| P-2026-14 | HUM-1 `Supports (immediate, bounded)`, ALT-1 `Weakens (within scope)`, REV-2 and ALT-5 `Context`: supported. COD-1 `Supports` is not (correction 6). |
| P-2026-15 | All supported. |
| P-2026-16 | Directions supported; REV-1 rationale to correct (corrections 11 and 12). |

## Integration audit and the proposed state

`git grep` at the head for each Source ID, arXiv ID, DOI, title fragment and
distinctive author name over the whole tree, apart from the generated RI file.
Outside the six briefs, the mentions are: `REFERENCES.md` (six entries),
`evidence/SOURCES.md` (six rows), `evidence/primary/README.md` (six lines),
`evidence/primary/2025-chen-agent-vs-copilot.md` (dependence note for P-2026-14),
`CHANGELOG.md`, `governance/memory.md`, the work record, the implementation record
and the #111 discovery records. No file under `report/`, `protocols/`, `README.md`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` or `DOCTRINE.md` names or uses any of
the six. `Current use = REFERENCES.md` is the actual use for each. The bibliography
entries match title, authors, version, date and URL. **Protocol outcome confirmed:
No protocol change.**

The registry, index and bibliography rows need the changes in corrections 1, 8, 9
and 12. The proposed state on this head (`Reviewed brief` / `Verified` /
2026-11-29, front matter `Confirmed`) is internally consistent for all six, and
the briefs say that it is a proposal. It does not stand, for the reasons above.

Each brief names the future review record as
`governance/reviews/issue-153-2026-11-29-batch-b-independent-review.md`. This record
has a different file name; the correction commit should point the six briefs at the
record or records that actually exist.

## Checks run

At head `37153f9`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was added:

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh |
| `PYTHONPATH=. python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue: the Verified-without-`Confirmed` message for the 13 IDs. Expected by design. |

`git status` was clean after the checks. A passing check does not establish
review or verification.

## Corrections required

**P-2026-12** (`evidence/primary/2026-he-enterprise-2x-mandate.md` unless stated)

1. *Outcome label.* (a) "Research question, design and population": state that the
   outcome is PRs **authored** per developer-month (§III-C, footnote 3), that the
   mandate's own metric is merged PRs per engineer, and that the 196,212 are all
   non-bot PRs. (b) Throughput bullet: add footnote 6 (authored PRs per active
   developer; 2.31× on merged PRs per engineer with zero-output months; Eq. 1 on
   merged PRs +0.347 versus +0.354; merge rate 91% → 85%). (c) "Repository
   interpretation": replace "merged-PR throughput per developer rose" with authored
   PRs, and delete or rewrite "Because the counted output is merged PRs, the gain
   passed through the review gate in count terms" to what the source supports (the
   pooled coefficient is nearly unchanged on merged PRs; the 1.46× estimate was not
   re-estimated on merged PRs; the merge rate drifted from 91% to 85%). (d) H0-A
   row: replace "Merged PRs are already downstream of review" with a rationale based
   on authored PRs and the merged-PR re-estimate. (e) H0-B row: replace "Accepted
   work grew (merged PRs)". (f) `evidence/SOURCES.md`, P-2026-12 row: "1.46× merged
   PRs with AI adoption" → "1.46× authored PRs with AI adoption (main estimate)".
2. *Omitted results.* Add the working-days result (abstract; §IV-A: about a fifth
   of the total gain, about a third of the adoption jump) and the four missing
   Table I rows with both columns, including Merge Rate +0.006 / −0.013\*.
3. *REV-1 row.* Replace "merge probability did not fall" with the two results
   separately: per-PR label P(merged) +0.006 / +0.011 (p < 0.10); developer-level
   merge rate −0.013\* after the mandate (91% → 85%), which the paper says "says
   little about quality". Note that §IV-C calls the merge rate "essentially flat".
4. *Range.* Where "(+0.13 to +0.35 across estimators, Suppl. D-D)" is quoted, note
   that Table VII's drop-never-adopters estimate is +0.369, outside the quoted
   range (source-internal).

**P-2026-14** (`evidence/primary/2026-balepur-agent-comprehension.md` unless stated)

5. *Read the appendix and record it.* Open the v1 PDF, read Appendix A, and add:
   Table 7 by question type, including the null for change questions, and by file
   type; the Figure 9 path-model values for group → extension accuracy (direct,
   two indirect, total, with p-values); Tables 5, 6 and 8 as relevant. Correct
   "Citation, version and access", "Derived calculations" and the extension bullet
   accordingly: replace "(null after adjustment)" and "the apparent extension
   advantage disappears" with the printed values and note that the Figure 1
   caption, the Figure 4 caption and §4.3 describe the raw extension result
   differently. State exactly what remains unread: the Figure 4 group means and
   intervals for background, initial accuracy, time and extension, and any garbled
   table column. Add that a magnitude for those outcomes must not be used in the
   repository until the figure is read. The implementation record's D27 row and
   "Not reproducible" line change with it.
6. *COD-1 row.* Change `Supports (weak, bounded)` to `Context`, with the reason
   that the initial gain is in rubric-scored correct completion and the extension
   comparison uses a different task and tool.
7. *Omitted text and caption results.* Add the Figure 5 caption result
   (agents equalize across background ability), the Figure 6 caption R², the Table 3
   rows for ownership ("Code feels like my own" 2.5 versus 3.7), mental effort, ease
   of extension (3.1 versus 3.2) and preferences, and the prompt counts. State that
   §5's "n=27" is the size of the sample used in the interaction analyses and that
   "so all analyses are exploratory" refers to §5; adjust the limitations line.
8. *Registry phrase.* `evidence/SOURCES.md`, P-2026-14 row: "group means read only
   from text and captions" → "main-outcome group means are figure-only and not
   read". Align the `REFERENCES.md` note if its wording changes.

**P-2026-13** (`evidence/primary/2026-kaufman-llm-assertion-judgment.md` unless stated)

9. *Comparators.* In "Repository interpretation", the REV-2 row and the ALT-6b
   row, state that the accuracy reduction (OR 0.58) is relative to exact comments,
   that against no comment accuracy was 54.3% versus 62.7% with no test reported,
   and that the confidence increase is relative to no comment. In
   `evidence/SOURCES.md`, P-2026-13 row, "under-specified ones harmful" →
   "under-specified ones less accurate than exact ones".
10. *Omitted result.* Add the response-time result by comment condition (p = 0.022;
    94.3 s with no comment to 114.5 s with exact comments) to the findings and to
    the ALT-6b rationale. Optionally add the two less favourable exploratory
    patterns (implications OR 0.69, p = 0.05; element-property OR 0.66, p = 0.07)
    beside the two favourable ones already listed.

**P-2026-16** (`evidence/primary/2026-linux-foundation-oss-genai-survey.md` unless stated)

11. *Figure 1.* Either remove "52% of maintainers overall" from the review-time
    bullet and the REV-1 row, or mark it "chart value; row assignment not
    confirmed". Base the REV-1 rationale on the text values (64%, 55%, 46%).
12. *Reduced review time.* Add that Figure 1 has a "Reduced review time" category,
    the solo-maintainer sentence and the lead/co-maintainer sentence, in the
    findings and the REV-1 row; state that the reduced-time shares are chart-only.
    If the registry row is changed, keep "longer review" qualified as "more often
    on larger projects".
13. *Favourable and unread results.* Add the executive-summary sentence on
    maintainers saving 25% to 40%, the by-role reductions near Figure 20, and the
    low- and moderate-complexity shares (79%, 83%). State that Figure 8's rows on
    code quality, security, maintenance burden, sustainability and innovation are
    chart-only and were not read. Change "Every key finding" to match.

**All six**

14. Point each brief's "Review record" line at the review records that exist.

## Observations

Not required for confirmation.

1. P-2026-11: the 5% grade weight is per hint-writing assignment (two
   assignments). Week 2 had 95 participants (28 / 38 / 29); the mixed model uses
   both weeks with student as random effect and does not adjust for pre-test. The
   "2023-era LLMs" point is in the Discussion, not the Limitations subsection.
2. P-2026-11: the paper's 17% "negative GPT influence" is "of the hints" in the
   results and "students" in the discussion. Table 1 prints the same Week 2 IQR
   (4.93–21.13) for Baseline and Deferred. Neither is used by the brief.
3. P-2026-15: the line-level recall table also gives 48-hour values (accurate
   recall 45% AI versus 65% No AI; no recall 41% versus 4%), descriptive only. The
   brief gives the immediate pair. Adding the 48-hour pair would complete it.
4. P-2026-12: the P-2025-12 and P-2026-02 briefs do not name P-2026-12 in return.
   The registry row covers the dependence; a reciprocal line could be added when
   those briefs are next opened under their own flow.
5. P-2026-13: "18/737 total stimuli" is not reconciled with 86 × 10 = 860 in the
   paper. The brief does not use it.
6. P-2026-16: project-size bins differ inside the report (footnote 1: fewer than
   10, 11 to 50, more than 50; Figure 34: micro, 2–10 and others). The report gives
   no limitation statement on self-selection; the brief's limitation is the
   repository's reading, and is labelled as such.
7. Access: this review has the same limit as the author's. No original was
   byte-compared and no figure was seen. A browser or download route for arXiv and
   linuxfoundation.org would settle the Figure 1 and Figure 4 values directly.

## After this record

The author makes corrections 1 to 14 in a new commit, reruns the checks and
requests a repeat review of the new head. The repeat can be limited to the delta
for these six sources if the delta is limited to the corrections. The work record
stays non-`Confirmed`. Nothing here states the outcome for the other seven
sources or for the PR as a whole.
