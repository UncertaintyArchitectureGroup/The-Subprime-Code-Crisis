+++
source_ids = ["P-2025-02"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["README.md", "report/02_broken_mechanics.md", "REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# METR: long-task capability, measurement and verification boundaries

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). On the
same day a further session compared it with the original for REV-1. What it found is
added under *Further results of the original, second look*
([record](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-implementation.md)).
The source and the version read are unchanged, and evidence review stays **Reviewed
brief**. Integration audit is **Needs re-verification** and `Last verified` is —, reset
on this date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Re-review completed against the full v4 PDF — 2026-11-29, #158 (part 2)

**Current state (proposed in this change).** Evidence review = **Reviewed
brief**; Integration audit = **Verified**; Last verified = **2026-11-29**, under
the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification).
The registry row's source identity (citation cell) is unchanged from the merged
#158 part 1 state, so the transition gate does not treat this as a changed
source. The front-matter `independent_review = "Confirmed"` must describe the
independent review of the head that carries this state and date; if that review
does not confirm it, the state and date go back to `Needs re-review` /
`Needs re-verification` / — in a new commit. This section supersedes the
"Flow C re-review — 2026-11-29, #158" section below as the current state; that
section's state paragraph and its access limits are history.

**Byte-level copy used.** The maintainer uploaded a full copy of the PDF on
2026-11-29: SHA256
`29216eb3af4daa417666757a462ab7c7b5f8c18c188ee5a56e258b04116211f7`,
6,195,770 bytes, **45 pages**, PDF metadata title *Measuring AI Ability to
Complete Long Software Tasks*. The side stamp reads "arXiv:2503.14499v4 [cs.AI]
10 Jul 2026". The printed author list has 26 names and includes **Chris
Painter**, matching the v4 listing comment. Its text was extracted with
`pdftotext -layout` (poppler 24.02.0); the extraction supplied with the PDF
(SHA256 `1340ee69337c95f035e8844454d3fcef9871fac94422d168a89748a7f492b63b`,
2,117 lines) is byte-identical to a fresh extraction made here. arxiv.org was
still not reachable, so the copy was identified by its content, not compared
with the file arXiv serves. The PDF is not redistributed.

**Strings re-checked in the full text.** Every v4 string quoted in the section
below was found in the extraction, with whitespace normalized; two break across
lines with a hyphen ("ev-ery seven months", "main-tainers") and one carries a
footnote marker ("8 runs⁴ per"). The "Time to score" sentences (Appendix C.2,
p.23) are exact. The v1 statement "149 total / 133 baselined" does **not**
appear anywhere in v4: neither number occurs in the text, and §2.2 gives "148
of the 169 tasks have human baselines".

**Appendices H.7–J, read for the first time (pp.40–45).**

- **H.7 "Randomizing file names"** (H.7.1 Methods, H.7.2 Results). One HCAST
  task (*Local Research TeX*) is modified: a less specific prompt, and folder and
  file names replaced with random integers and meaningless names. About a
  hundred agent runs across the two variants. o1's success rate is 34% on the
  original and 50% on the scrambled variant; baseliner time is 24 and 53
  minutes. The authors attribute o1's gain to the prompt no longer naming the
  "AR report" (the file is the "ARA report"), and conclude that "factors that
  make humans worse at some tasks may indeed improve agent performance". They
  call it "only one limited example".
- **H.8 "Correlation in performance between agents."** Per-task success rates
  correlate across models at 0.71; "excess success rates" (observed minus
  predicted, over predicted) correlate at 0.38, which the authors read as task
  factors common across models beyond length (Figures 22–23).
- **Figures 20–26** (pp.41–45): messiness against task length, success by
  messiness subset, the two correlation matrices, and the main trend re-plotted
  (linear axis, all models, frontier fit). Captions only were read; the figures
  repeat results already recorded.
- **I "Code."** Code and data for "some of the core figures" are to be
  supplementary material; the full codebase is not published.
- **J "Author contributions"** (pp.42 and 45, under a second "Acknowledgments
  and Disclosure of Funding" heading). Per-author roles; among them "Chris
  Painter suggested substantial framing and presentation changes", and Nate Rush
  "led the SWE-Bench and Internal PR experiments and drafted those sections".
  No funding source is named here either, so project-specific funding stays
  **not established**.

**Effect on the repository's uses: none.** The horizon definition (abstract,
§3.1), "approximately every seven months" (abstract) with 207 days, 95% CI
166–240 (§3.2), and the Appendix C.2 scoring finding are unchanged by anything
after H.6. H.7 adds a single-task illustration that agent and human difficulty
can move in opposite directions. That fits the brief's existing point that the
horizon depends on the task suite and baselining, and no use quotes it. H.8 and
I–J add no finding that a use relies on.

**One correction to the section below.** It says the v4 PDF "prints no venue
statement". Page 1 carries the NeurIPS template footer "Preprint. Under
review." The publication status recorded here still rests on the arXiv journal
reference and the NeurIPS 2025 proceedings page, so REFERENCES.md's "Conference
paper" stands. No use depends on the footer.

**Re-audit after this reading.** Every use in the
[#158 part 1 trace](../../governance/reviews/issue-158-2026-11-29-implementation.md#p-2025-02--per-use-audit-trace)
(M158-01 to M158-21) was re-checked against the full text; all fit, and only
the register's E-METR-Horizon version note changes, because it stated the
earlier `Needs re-review` state. The
[#158 part 2 record](../../governance/reviews/issue-158-2026-11-29-part-2-implementation.md)
holds the trace. Matrix rows stay REV-1 (mechanism and consequences)
`Weakens` / `Weak` and REV-2 `Cannot distinguish` / `Weak` (`metr-horizon`).
**Protocol outcome: No protocol change.**

Other source: Chen–Stratton's 19 November 2026 edition
([P-2026-04](2026-chen-stratton-firm-production.md)) cites this paper (Kwa et
al., 2025, NeurIPS). Its Appendix G.3.2 fits a 129-day doubling to METR's "Time
Horizon 1.1" measurements for frontier models released from January 2023. That
is METR's later data, not this paper's 207-day estimate. The repository adopts
neither.

## Flow C re-review — 2026-11-29, #158

**Current state.** Under [#158](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/158)
(Flow C), this brief is re-reviewed against **arXiv v4 (10 July 2026)**, the
current version, and every use is re-audited (see the
[#158 implementation record](../../governance/reviews/issue-158-2026-11-29-implementation.md)).
The state stays **Evidence review = Needs re-review / Integration audit = Needs
re-verification / Last verified = —** in this change. This change records the v4
identity in the [Source Registry](../SOURCES.md), and the evidence-state
transition gate accepts a changed source identity only with those reset states.
The independent review of the #158 change is `Confirmed` (after two correction
rounds; see `governance/reviews/issue-158-2026-11-29-review-3.md`). After this change is
merged with the source identity in place, a
separate final verification PR may set **Reviewed brief / Verified** with its
date, if every completion gate passes then. The front-matter
`independent_review = "Confirmed"` still records the earlier reviews of v1 and
its uses, not a review of this re-review. This section supersedes the dated
sections below as the current state.

### Versions and the pinned object

| arXiv version | Date (UTC) | Size | Title printed | Status here |
| --- | --- | --- | --- | --- |
| [v1](https://arxiv.org/abs/2503.14499v1) | 18 March 2025 | 27,258 KB | *Measuring AI Ability to Complete Long Tasks* | Reviewed 21 October 2026 (history below) |
| [v2](https://arxiv.org/pdf/2503.14499v2) | 30 March 2025 | 27,258 KB | *…Long Tasks* | Spot-checked: same title, 212-day estimate, Appendix B.2 scoring sentence, 13-model introduction and 170/169/149 task totals as v1 |
| [v3](https://arxiv.org/pdf/2503.14499v3) | 25 February 2026 | 6,625 KB | *Measuring AI Ability to Complete Long Software Tasks* | Spot-checked: restructured text; same estimates and scoring sentence as v4; Chris Painter already in the PDF author list |
| [v4](https://arxiv.org/abs/2503.14499v4) | 10 July 2026 | 6,625 KB | *Measuring AI Ability to Complete Long Software Tasks* | **Pinned current version, reviewed here** |

The arXiv comment for v4 reads "v4: added Chris Painter as listed author,
consistent with listing in the pdf". The listing now has 26 authors. The arXiv
journal reference is **NeurIPS 2025**. The
[NeurIPS 2025 proceedings page](https://proceedings.neurips.cc/paper_files/paper/2025/hash/85069585133c4c168c865e65d72e9775-Abstract-Conference.html)
lists the paper under the retitled name in *Advances in Neural Information
Processing Systems 38*, Main Conference Track, with 25 authors (no Chris
Painter). **Publication status therefore changes** from "preprint; peer-reviewed
publication not established" (v1 review) to a NeurIPS 2025 conference paper.
Whether v4's text is identical to the proceedings text was not checked; the
repository cites v4. The v4 PDF prints no venue statement; its
"Acknowledgments and Disclosure of Funding" heading follows the NeurIPS format.

### Access route and its limits

`curl` to arxiv.org was refused by the egress proxy (HTTP 403). Every version
was read with **WebFetch**, which converts the page or PDF to text and answers
through a helper model. Key v4 strings were confirmed with an exact-string
prompt (twelve strings, all exact, one with a footnote marker between words);
this is **not a byte-level comparison**, and no SHA256 or page count was taken
for v4 because nothing could be downloaded. Quotes over about 125 characters are
given in part. The v4 HTML conversion ends in Appendix B.2; the v4 PDF
conversion (119,578 characters) was read in full and ends inside Appendix H.6,
so Appendices H.7–J (including author contributions) were not reached. Figures
were not inspected as images. v2 and v3 were spot-checked for the strings
listed in the table, not re-reviewed in full.

### What changed between v1 and v4

| Item | v1 (reviewed 21 October 2026) | v4 (current) | Effect on repository use |
| --- | --- | --- | --- |
| Title | *…Complete Long Tasks* | *…Complete Long **Software** Tasks* | Citation titles updated |
| Publication | arXiv preprint | NeurIPS 2025 (proceedings page; arXiv journal-ref) | Status updated; no claim strength depends on it |
| Structure | Methods §§3–4; doubling §4.2; internal PRs §6.4 and App. B2; baseline selection §8.2 | Task suite and baselining §2; time horizon §3 (doubling §3.2, 80% §3.2.1); internal PRs §4 and **App. C.2**; successful-run filtering App. C.1.4; context App. E.3 | Locators updated |
| 50% doubling time | 212 days, 95% CI 171–249 (§4.2) | "time horizon has doubled every 207 days with a 95% bootstrapped confidence interval 166-240 days" (§3.2); 10,000 hierarchical bootstrap samples | Repository uses say "about seven months"; v4 abstract still says "approximately every seven months". No wording change needed |
| 80% horizon | "roughly 5x shorter" (§1), "approximately 5x shorter than the 50% horizons" (§8.3); 80% doubling 213 days against 212 (§4.2.1) | §1 still says "roughly 5x shorter"; §3.2.1: "models' 80% time horizons are 4-6x shorter"; "The doubling time in 80% time horizon (204 days) is similar to the doubling time of 50% time horizon (207 days), within margin of error." | Not used numerically in the repository |
| Models | Introduction 13; summary 11; Table 7 twelve | Introduction and §2.3: 12 frontier (plus 4 near-frontier); Discussion: 11 | Internal discrepancy persists in a different form; no use depends on it |
| Task counts | §3.1 170 (97/7/66); Table 2 169 with 148 baselined; App. B1 149 total / 133 baselined | Introduction and §2.1: 170 (97 HCAST, 7 RE-Bench, 66 SWAA); §2.2: "148 of the 169 tasks have human baselines", 21 HCAST tasks estimated; the 149/133 statement was not found in the converted text | The 170/169 discrepancy persists; no use depends on a total |
| Internal-PR scoring | App. B2 p.31: 3.5 minutes (maintainers), 8 minutes (contractors) per run; all issues faster to score than to complete | **Unchanged**, App. C.2 "Time to score": "contractors took an average of 8 minutes per run, while repo maintainers took an average of 3.5 minutes per run."; "all issues being faster to score than to complete" | Finding unchanged; locator updated |
| Forecast | >1-month horizon "between late 2028 and early 2031" (§1), central late 2029 (§7.1), with omitted trend-change uncertainty | §1: >1 month (167 work hours) horizon "between mid-2028 and mid-2031"; §5: "80% CI width about 2 years, central estimate mid-2029"; the Discussion gives an 80% interval "from mid-2028 to mid-2030". The §1 range does not match the §5 width or the Discussion interval | Not adopted, as before |

### Re-checked findings in v4

- **Definition.** The 50% time horizon is "the time humans typically take to
  complete tasks that AI models can complete with 50% success rate" (abstract);
  it is a fitted human-baseline task length at a chosen success level (§3.1).
  It is not agent elapsed time, a defect rate or required review time.
- **Trend.** 207-day doubling, 95% CI 166–240 days (§3.2); about seven months
  in the abstract, "though the trend may have accelerated since 2024"
  (abstract, as listed on the proceedings page); a fit on 2024 models gives 143 days (§4.1);
  SWE-bench Verified about 70 days, with different task-time estimation (§4.1).
- **Runs and baselines.** "We perform 8 runs per agent/task pair", approximate
  because of infrastructure failures (§2.3, footnote). Over 800 baselines
  totalling 2,529 hours (§2.2). Baseliners are "skilled professionals"; the
  authors filter to successful runs (App. C.1.4); "RE-Bench baseliners had
  access to AI tools, so the human scores on these tasks may be biased upwards."
  (App. C.1.2); "The human baseliners that determine the length of most tasks
  have much less context than average employees" (App. E.3).
- **Messiness.** Controlling for task length, models perform worse on messier
  tasks; "trends in AI agent performance over time are similar for the lower and
  higher messiness subsets" (§4; App. B.2, F.2, H.6).
- **Internal PRs (the counterexample the repository uses).** "We collected five
  real, recent, uncontaminated issues from an internal repository" (App. C.2);
  Tables 4–5 list six task IDs because issue 9 is split into 9-1 and 9-2.
  Maintainers scored solutions "as if they were pull requests", 1.0 meaning the
  PR could be merged as is. "contractors taking 5-18x longer to fix issues than
  repo maintainers" (§4); mean scoring 3.5 minutes (maintainers) and 8 minutes
  (contractors) per run; all issues faster to score than to complete (App. C.2).
  The authors find agent performance worse than maintainer time-to-complete
  predicts and consistent with contractor time-to-complete (§4).
- **Limits stated by the authors.** Automatic scoring, no interaction with other
  agents, lax resource constraints and further differences from real work
  (App. B.2); the extrapolation "does not account for future changes in the trend
  or external validity concerns" (§5).

### Funding and relationships (v4)

Footnotes mark one contributor as affiliated with Anthropic and one with Ohm
Chip, with work done at METR. The acknowledgments thank draft reviewers and name
people for graphic design, scoring methodology and publication support; no
funding source is named in the converted text. Project-specific funding remains
**not established**, as for v1; METR's organizational disclosures (21 October
2026 note below) are not backdated into project funding. Relationships imply no
misconduct.

### Repository interpretation and hypothesis bearings after #158

The content the repository relies on is unchanged in v4: the horizon definition,
a doubling of about seven months as historical capability progress, the
dependence on task suite, scaffold, baselining and success level, and the
internal-PR scoring counterexample. The changes are identity (title,
publication status, added author), locators and the doubling-time point
estimate and interval, which no repository use quotes. No current-model
threshold, forecast date or review-duration inference is adopted.

Register rows, retained: REV-1 (demand/capacity mechanism and quality/ownership
consequences) `Weakens` / `Weak`; REV-2 `Cannot distinguish` / `Weak`; family
`metr-horizon`. Reasons: the counterexample is the same five-issue internal
exercise in one repository, with manual scoring of benchmark submissions rather
than production assurance; conference publication does not enlarge it. No
verdict rests on these rows. Legacy H3/H4 and comparison C8 are unchanged in
substance; their locators now name v4. **Protocol outcome: No protocol change.**

**Hypothesis register, HUM-3 matrices** (paragraph added on 2026-12-26 under
#236; the source has had a row there since 2026-12-17, under #177). State on
2026-12-26, after the re-labelling under #236: mechanism `Not informative`
(`no-exposure`) / `Weak`. The matrices hold the current labels. The register is
a non-resetting `Current use` path, so no state or date changes.

## Source strength

Appraises arXiv v4 as recorded in the #158 sections above.

- Source kind: study.
- Design (studies): descriptive, survey or case study. Benchmark measurement:
  agent success fitted to human-baseline task length, and the trend of that
  horizon over model releases (§3.1, §3.2); the internal-PR exercise is a small
  manual comparison of maintainers and contractors on five issues (App. C.2).
- Selection: Major concern. The task suite (HCAST, RE-Bench, SWAA) is chosen by
  the authors; baseliners are "skilled professionals" and the authors filter
  to successful runs (App. C.1.4); the internal-PR exercise uses five issues
  from one internal repository (App. C.2).
- Confounding: Minor concern. Scaffold and elicitation effort differ between
  models; RE-Bench baseliners had AI access (App. C.1.2); baseliners have much
  less context than average employees (App. E.3). The authors discuss
  elicitation, weighting and extrapolation sensitivity (v1 §§6–8, App. B–D)
  and control for task length in the messiness analysis (§4).
- Measurement validity: Minor concern. The horizon is a fitted human-baseline
  task length at a chosen success level, not agent elapsed time, a defect rate
  or required review time (abstract, §3.1). Scoring is automatic, with lax
  resource constraints and further differences from real work (App. B.2).
  Internal-PR solutions were scored by maintainers "as if they were pull
  requests" (App. C.2).
- Precision and reported uncertainty: Minor concern for the doubling time;
  Major concern for the internal-PR scoring times. The doubling time has a 95%
  bootstrapped interval, 207 days, 95% CI 166–240 days, from 10,000
  hierarchical bootstrap samples (§3.2). The internal-PR scoring means that the
  register rows use (3.5 and 8 minutes per run) are reported without a standard
  deviation, range or interval (read in the original on 2026-12-17, App. C.2;
  not recorded elsewhere in this brief). The authors' forecast bands omit
  trend-change and external-validity uncertainty (§5).
- Conflict of interest: Minor concern. Project-specific funding is not stated
  in v4 (acknowledgments; App. J). Footnotes mark one contributor as affiliated
  with Anthropic and one with Ohm Chip, with work done at METR. METR's
  organizational disclosures (free tokens and access from AI companies) are
  not backdated into project funding.
- Transparency of data, method or code: Minor concern. Method and task suite
  are described in detail; code and data for "some of the core figures" are to
  be supplementary material; the full codebase is not published (App. I).
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): descriptive; two major
  concerns for the internal-PR result that the register rows use (selection,
  precision), one for the doubling-time result (selection).

## Flow C state — 2026-11-29, #146 (C1): later arXiv versions not yet reviewed (history)

**Dated note, 2026-11-29.** The repeat independent review of the #146 (C1)
change ([record](../../governance/reviews/issue-146-2026-11-29-c1-rereview.md),
finding N-1) found that arXiv 2503.14499 has versions after the v1 that this
brief reviews. The author confirmed the version history on the
[arXiv abstract page](https://arxiv.org/abs/2503.14499) on 2026-11-29: v1
18 March 2025 (27,258 KB), **v2 30 March 2025** (27,258 KB), **v3 25 February
2026** (6,625 KB) and **v4 10 July 2026** (6,625 KB; the listing's comment says
v4 adds Chris Painter as an author, to match the PDF). The reviewed v1 remains
served at its own URL ([arXiv:2503.14499v1](https://arxiv.org/abs/2503.14499v1)),
so the pinned object below is still identifiable. **Versions 2, 3 and 4 have
not been reviewed.** This brief does not say whether they change the methods,
findings, figures or the v1 internal count differences recorded below.

The one finding that the #146 matrix rows use (the internal-PR "Time to score"
result: mean manual scoring of 3.5 minutes per run for maintainers and 8 minutes
for contractors, all issues faster to score than to complete; v1 Appendix B2,
p31) is reported by the repeat reviewer as still present in v4, in Appendix
C.2. That report comes from the reviewer's helper-model reading of the first
part of the v4 HTML; it is not a re-review, and this brief does not adopt the
v4 text.

This is a Flow C trigger (changed or superseded source). Under the
[status model](../../governance/status-model.md#flow-c--changed-or-superseded-source)
the source is set to **Evidence review = Needs re-review**, **Integration audit
= Needs re-verification**, **Last verified = —** here and in the
[Source Registry](../SOURCES.md). The `Verified` / 2026-11-29 proposal that the
#146 verification-proposal commit (F-1) made for this source is **withdrawn**.
The statement in that commit's section that "Source, version and findings are
unchanged" is **withdrawn**: later versions exist that the repository had not
recorded. The front-matter `independent_review = "Confirmed"` records the
earlier reviews of v1 and its earlier uses; it is not a review of v2–v4 or of
the #146 use.

Repository use while re-review is pending: the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) keeps
this source's #146 matrix rows (REV-1 (mechanism and consequences) `Weakens` /
`Weak`; REV-2 `Cannot distinguish` / `Weak`; both `metr-horizon`). They rest
on v1, and the register marks the E-METR-Horizon entry and the #146 sentences
that cite the source as resting on v1, pending Flow C re-review. No verdict
rests on these rows. The other uses in `Current use` (`README.md`,
`report/02_broken_mechanics.md`, `REFERENCES.md`) also fall under this Flow C
re-review. Follow-up: Flow C re-review of P-2025-02 against v4 (new brief
version, then a complete re-audit of every use), recorded with P-2026-04's in
the [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).
The dated checkpoints below are history; this section supersedes them as the
current state.

## Final integration checkpoint — 2026-10-23, #110

Integration is **Verified / 2026-10-23** for accepted correction main
`6769de4ed9183f7c956e6980ba7fd0dce29126d8`, tree `7560a286f3e75a08a0a02a6a6affc0364e7b8876`,
merged through [PR #115](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115). Research, faithful-recording and
[actual-main eligibility](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115#issuecomment-6366534816)
reviews are **Confirmed**; required candidate and main checks passed.

The [final verification record](../../governance/reviews/issue-110-2026-10-23-final-verification.md) identifies the exact accepted
state and paired status/date completion. Findings, versions, limits and Current
use are unchanged. This verifies repository use, not a fresh reading of every
original, a stronger hypothesis verdict or efficacy of a proposed remedy.

This current checkpoint supersedes the dated history below. The final metadata
PR still has its own review/merge/checks; no future merge, issue closure or
next-issue authorization is asserted by this checkpoint.

## Comparison acceptance history — 2026-10-23, #110

The [independent acceptance report](../../governance/reviews/issue-110-2026-10-23-independent-acceptance.md)
confirms the comparison and integration correction at `22c4f589d7d9eb6adfa1b50138dc17e4471acd8f`.
It states which accepted original-source checks were reused and which fresh
access attempts were unavailable; it does not claim a fresh reading of every PDF.
The factual findings, accepted version, uncertainty and Current use are unchanged.

Evidence review remains **Reviewed brief**. Integration remains
**Needs re-verification / —** until the accepted content is merged and actual-main
checks pass. Independent review is **Confirmed** for the report’s stated content
scope, not for a future merge or a final Verified state. The dated notes below
are history and do not replace this current checkpoint.

## Comparative-use reset history — 2026-10-23, #110

The maintainer [approved T1–T4](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6361681797) after the
[nine-source comparison and exact treatment proposal](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/110#issuecomment-6360324854).
The new [comparison C8](../../report/appendices/mechanism-hypotheses.md#comparison-c8)
uses this same accepted source object. Its findings, version and historical
reviews below are preserved. Flow D retains **Reviewed brief** and resets
integration to **Needs re-verification / —** for the changed use.

Independent review of this new comparison is **Corrections required**. The
[separate review](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/pull/115#discussion_r4359943405) inspected all nine comparisons, their accepted
briefs and prior source checks, the synthesis and retained-use trace. It found
the reused factual premises of C3–C9 adequately covered by accepted original
checks and required synchronization of the stale review outcomes. This note
records that review, not final acceptance of this correction. Earlier
Confirmed reviews retain their dated scope; they do not certify the new
comparison by themselves. The
[primary integration record](../../governance/reviews/issue-110-2026-10-23-integration.md) identifies the inspected
surfaces, exact locators and remaining acceptance. No final verification, merge
or confidence promotion is claimed. This checkpoint supersedes older current-
state wording only for the new use; it does not erase earlier acceptance.


## Final integration checkpoint — 2026-10-22, #86

Changed-use integration is **Verified / 2026-10-22** for accepted correction main
`c67eb5787838735ab670a3788db4714d5ae45ff2`. Separate content, faithful-recording
and actual-main eligibility reviews are **Confirmed**. The
[final verification record](../../governance/reviews/issue-86-2026-10-22-final-verification.md)
records the reviewed trees, actual-main checks and exact source boundary.

The source's identity, findings, limitations and Current use paths are unchanged.
Verification covers the audited repository use; it does not validate every linked
hypothesis or proposed protocol remedy. This checkpoint supersedes the reset
history below. The live #86 issue records later acceptance of the final metadata PR.

## Changed-use reset history — 2026-10-22, #86

The full SDLC register adds or materially reframes this source's bounded evidence
coverage. Flow D retains **Reviewed brief** and resets integration to
**Needs re-verification / —** until the changed use is independently confirmed,
merged and checked on main. The source findings/version below are unchanged.
The earlier review and verification records remain historical. A separate
reviewer **Confirmed** the corrected #86 content on 2026-10-22, after I86-01’s
Design-test correction. The current review field records that actual outcome;
correction merge, actual-main acceptance and final integration verification
remain separate gates. See the dated audit for the exact reviewed commit/tree.

Current use includes `report/appendices/mechanism-hypotheses.md`, in addition to
the prior paths. The [#86 audit and occurrence trace](../../governance/reviews/issue-86-2026-10-22-register-audit.md)
record original locators, scope, outcome omissions, all-use checks and placement.
**Protocol outcome for #86: No protocol change.** Existing controls do not acquire
empirical efficacy from a new hypothesis map. This checkpoint supersedes earlier
integration-state prose for the new use; it does not rewrite prior acceptance.


## v1 assessment, 21 October 2026 (history)

The sections from here to the end are the v1 assessment and its review history.
They are kept unchanged. Where they differ from arXiv v4 (title, publication
status, section and appendix locators, doubling-time estimate, model and task
counts), the [#158 re-review](#flow-c-re-review--2026-11-29-158)
above is current.

## Identity, original and publication status

Thomas Kwa, Ben West, Joel Becker et al. / METR, *Measuring AI Ability to Complete Long Tasks*, [arXiv:2503.14499v1](https://arxiv.org/abs/2503.14499v1), **18 March 2025**; [original PDF](https://arxiv.org/pdf/2503.14499v1), [HTML](https://arxiv.org/html/2503.14499v1). Retrieved 21 October2026: **45 pages**, SHA256 `a630a66414b2e7651c7c7473de0aecf2c2161fca88c7d7d2f16e92c5ae0864c5`. Preprint; peer-reviewed publication not established. Locators use PDF pages, matching printed numbering.

This is a historical v1 assessment, not current frontier performance. The [19 March author post](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) now includes later TH1.0/TH1.1 data; its date does not date every chart point. No GPT-5.2/6–7-hour threshold is adopted.

## Design, baselines and reporting discrepancies

Sections3–4 fit model/agent success to log human-baseline task duration using logistic regression. Tasks come from HCAST, SWAA and RE-Bench, with task-family weighting and suite-specific pass criteria. Runs generally repeat about eight times per model/task, with some infrastructure failures; scaffold/elicitation effort differs between models. GPT-2 long-task failures are partly imputed. This measures an elicited system on a selected suite, not a model in every deployment.

V1 has unresolved internal count differences: Section3.1 says **170 tasks (97 HCAST, 7 RE-Bench, 66 SWAA)**; Table2/p8 says **169 (97, 6, 66)**, with **148 baselined / 21 estimated**. Appendix B1/p28 instead states **149 total / 133 baselined**. Introduction says thirteen models, summary/Appendix D says eleven, while Table7/p32 lists twelve. These are source-internal discrepancies, not numbers reconciled by guessing a single total. They limit exact cohort reconstruction; no repository claim depends on a chosen total.

Human times are noisy and suite-specific: successful HCAST completions use geometric means; some times are estimates; RE-Bench thresholds reflect roughly eight-hour expert performance and those human baseliners **had AI access**. SWAA timing excludes some instruction/context overhead. Successful-only baselines and encouragement to stop unpromising attempts can select durations (§8.2/p21). Skill and context vary. These lengths do not represent a universal employee's unaided time.

## Findings, uncertainty and positive evidence

The **50% horizon** is a fitted human-baseline task length at a chosen benchmark success level. It is not a 50% defect rate for every task, agent elapsed time, or an amount of necessary human review. Section4.2/p10 reports a **212-day doubling estimate**, 95% hierarchical bootstrap interval **171–249 days** from 10,000 resamples, about seven months. Capability improves in the studied period. The chosen success level matters: 80% horizons are substantially shorter while the historical trend is similar (p12). Neither curve supplies a production reliability threshold.

Sections5–6 describe improved tool use/recovery and lower performance on messier tasks, without clearly slower improvement trends in that split. SWE-bench comparisons have different task-time estimation and trend sensitivity. These are bounded positive and mixed findings, not evidence that capability progress is irrelevant.

**Contrary evidence for an inevitable verification burden:** Section6.4/Appendix B2 (pp16/29–31) tests five internal repository issues, split into six tasks. Maintainers and contractors differ sharply in implementation speed and context; scores also differ. Appendix B2’s “Time to score” prose (p31, following Table6) reports mean manual scoring times of **3.5 minutes for maintainers and 8 minutes for contractors**; all issues took less time to score than to complete. This small manual evaluation is a real counterexample to equating verification time with task duration. It is not a representative estimate of production security, maintenance, comprehensive review or net benefit of long autonomous work.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-08.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Minutes to score and minutes to write, per issue | Maintainer minutes for issues 1, 8, 9-1, 9-2, 10, 11: 5, 20, 235, 5, 20, 5. Baseliner minutes: 81 (score 1), 113 (score .25), none, 69 (score 1, "run on a slight variant"), none, 93 (score .75). Slowdown 16x, ~5.5x, 14x, 18.6x. | pp. 21-22, Tables 3 and 5 |
| What the scoring times are | Times are those "to score model solutions"; "Different issues had different average times to score, with easier issues generally being much quicker to score"; the scoring ratio was "less dramatic than time to complete" | p. 23, C.2 "Time to score" |
| Agreement between scorers | "repo maintainers scored results much more consistently than contractors. Contractor correlations were between 50-60%. Repo maintainer correlations were between 88-91%" (no sample size or definition given) | p. 23, C.2 "Manual scoring methods and results" |
| Scores of the models, per issue | Scale 0 / 0.25 / 0.75 / 1.0 ("could be merged as is"). Mean scores GPT-4o / Claude 3.5 Sonnet (New) / o1 (trials): issue 1 .35(5)/.45(5)/.875(6); 8: 0/0/0; 9-1: 0/0/0; 9-2: 0(5)/1.0(5)/.85(5); 10: 0/0/0; 11: .02(12)/0(11)/0(8) | pp. 21-22, Table 4 |

### Further results of the original, second look (2026-12-31, #236)

Before the rows of this source for REV-1 are labelled under the records of 2026-12-31, a
session that had seen no label compared this brief with the original for results that it
did not record (rule *What a brief leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-tst2-rev1-look-report-07.md)).
The table gives what it found. Values read off a figure are approximate. The table does
not say what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Scoring time and the cost of a reviewer | A model is cost competitive only if its total cost is below the maintainer's cost "(plus ancilliary costs, e.g. the time of a code reviewer)", which is why scoring time was tracked; the authors plan a cost metric that "takes into account scoring effort, model cost, and model success rate". | p.23, App. C.2 "Time to score" |

## External validity and forecasts

Sections6–8/Appendices B–D discuss task selection, success-only baselines, elicitation, weighting and extrapolation sensitivity. The suite is largely automatically scored, static, comparatively tolerant of mistakes and limited in interaction/coordination. Longer realistic tasks and very high reliability require additional measurement. Context differences in the internal PR experiment caution against treating low-context contractor hours as employee labor replaced.

The authors extrapolate future horizons, but their statistical bands omit important trend-change and external-validity uncertainty. This repository adopts no forecast date, job-automation prediction or current vendor ranking. The historical trend cannot calibrate code volume, review demand or liability. Full-source assessment here means review of methods, findings, limits and actual uses, not reproduction of benchmark runs or resolution of every internal reporting discrepancy.

## Funding and relationships

The paper's affiliation notes include Daniel Ziegler (Anthropic) and Luke Harold Miles (Ohm Chip), with work performed while at METR; acknowledgments thank draft reviewers, graphic design and scoring-method contributors; they do not establish project funding or token/access support. A complete project-specific funding/conflict allocation is **not established from v1**, not assumed absent. METR's [current About page](https://metr.org/about), inspected 21 October2026, says it is donation-funded with a small EU AI Office contract, receives no AI-company funding, and receives substantial free tokens/access from AI companies. This current organizational disclosure must not be backdated into proof of v1 project funding. Relationships imply no misconduct.

## Repository interpretation, placement and state

R2 Chapter5 uses the definition and bounded scoring counterexample beside the proposed verification-demand test; it does not use the paper to support exponential liability. [H3](../../report/appendices/mechanism-hypotheses.md) measures verification/rework separately from total human effort. Implementation savings can yield net benefit even when review demand grows. README, bibliography and the primary index route to this bounded source assessment.

The [Astra audit](../../governance/reviews/issue-63-2026-10-21-astra-review.md) supersedes the earlier pending-full-review disposition. Initial independent analytical outcome **Corrections required** on ef5b228/tree809141fe; corrected-candidate review **Confirmed**, 21 October 2026, at `317bc1a3103840866f7d353c29b55ec001cfebd0`, tree `b45614fcee03100bc58d643c5626229250755d43`, for source/argument/all-use scope. The two precise locator/disclosure corrections and actual outcome are recorded there. PR80 retained both reset states during identity correction. Following accepted merge `1233ea3663f3166d20918565565a3e970ab9afb8`, exact-main checks and actual independent source/all-use confirmation, the [final verification record](../../governance/reviews/issue-63-2026-10-21-final-verification.md) records **Reviewed brief / Verified / 2026-10-21** for this historical v1 integration. Internal reporting and project-funding gaps remain explicit; no current-model threshold or raw benchmark replication is certified.

## Preserved Sol review history

The following record describes the earlier bounded definition check, not the subsequent full source assessment or its final outcome.

<details>
<summary>Sol preparation review, 21 October2026</summary>

## Independent review

Independent reviewer `/root/sol_review_issue63` (separate Sol agent) returned **Confirmed** on 21 October 2026 at `1c0d33806824add200e5b215dd1f8194955ec441`, tree `1a8aa6b26b24b9e0901cbb8684443c3c7abd60a7`, for the bounded definition/limitation-disposition and implementation check. See the [dated audit](../../governance/reviews/issue-63-2026-10-21-mechanism-audit.md). This does not complete the full source review, establish original-book access, accept current model results, or replace Astra analytical acceptance. Both canonical source dimensions remain reset and no verification date is proposed.

</details>
