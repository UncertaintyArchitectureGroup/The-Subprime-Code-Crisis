# Issue #153 phase 1, Batch B — Flow A implementation record

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-153-phase1-batch-b`, base `origin/main` `e1cff0d` (Batch A merged
through PR #155). Inputs: the #111
[Candidate Register](issue-111-2026-10-23-candidates.json) and its
[continuation](issue-111-2026-10-23-candidates-continuation.json). Model: the
Batch A [implementation record](issue-153-2026-11-29-implementation.md), its four
review records and the Batch A briefs.

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #153; #143.
- Maintainer approval: phase 1 is #153 (decision of 2026-11-29 on #143,
  [comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143#issuecomment-7255882585));
  that decision scopes phase 1 as "nine R0-accepted objects, then the #111
  candidates", and the #153 body lists Batch B as a separate PR under the issue.
- Selected primary flow: **Flow A — Add source**, for 13 objects.
- Files in scope: 13 new briefs under `evidence/primary/`; `evidence/SOURCES.md`;
  `evidence/primary/README.md`; `REFERENCES.md`; `CHANGELOG.md`;
  `governance/memory.md`; this record; the work record
  `governance/work-records/2026-11-29-issue-153-phase1-batch-b.toml`; RI output.
- Source IDs in scope: P-2023-03, P-2025-13, P-2025-14, P-2026-07 to P-2026-16.
- Evidence review required: Yes. Integration audit required: Yes (repository-wide).
- Content synchronization assessment required: Yes (registry, briefs, index,
  bibliography).
- Independent reviewer available: not in this session; proposed Claude Fable 5.2
  in a clean session without these notes.
- Substantive-change discussion potentially required: Yes, if an audit finding
  touched a report claim, verdict, protocol, map or attribution text. None did.
- Read: `AGENTS.md`, status model, evidence review, integration audit, content
  synchronization, templates, hypothesis evaluation (method sections used),
  `report/appendices/mechanism-hypotheses.md` (card definitions H0-A/B/R, ALT-1 to
  ALT-6b, COD, REV, TST, HUM-1, BAL-1), `evidence/SOURCES.md`, `REFERENCES.md`, the
  Batch A record, briefs and review records.

Out of scope: report text, verdicts, evidence matrices, protocols,
`TERMINOLOGY_AND_ATTRIBUTION.md`. No hypothesis card, verdict, matrix, report
claim, protocol or map is changed.

## Duplicate and version check against the registry

Each candidate was searched in `evidence/SOURCES.md` and across the repository by
arXiv ID, title fragment, first author and organization.

- **D11 (Cihan et al., arXiv 2412.18531)** is registered as **P-2024-03** (Batch A,
  reviewed object v2; #111 read v1). Not registered again; no Flow C note is
  needed because the registered object already records the v1→v2 relationship.
- **No other candidate duplicates or versions a registered object.** Related but
  distinct objects, recorded as dependence notes in the briefs: D03 shares three
  authors with P-2025-12 and P-2026-02 (different, proprietary enterprise data);
  D27 shares Valerie Chen with D20; D19 belongs to a NAV research programme with
  earlier papers that are not registered; D21 is included in the #111 lead D04
  (a meta-analysis, not registered).

## Access method and its limits (applies to every source)

- `curl` through the egress proxy was refused for arxiv.org, export.arxiv.org and
  linuxfoundation.org (HTTP 403 from the proxy). Every original was read with
  **WebFetch**, which converts a page or PDF to text and answers through a helper
  model. Each quote in the briefs was confirmed with an exact-string prompt
  against that conversion; this is **not a byte-level comparison**. WebFetch
  refuses quotes over about 125 characters, so long sentences are quoted in part
  and marked "partial quote". Values described "as extracted" come from the helper
  model's reading of a table or passage and were not separately confirmed as
  exact strings.
- arXiv rate-limited the versioned HTML of 2604.18538 repeatedly; that paper was
  read from the unversioned HTML URL, whose header stamp is v1 (the only version).
- Figures were not inspected as images for any source. Where a result exists only
  in a figure, the brief says so and records no value.
- No browser was connected, no form was submitted, nothing was downloaded to disk,
  and no account was used.

## Per-source record

| #111 ID | Source ID, file | Version reviewed | Access depth | Verified verbatim (examples) | States set |
| --- | --- | --- | --- | --- | --- |
| D03 | P-2026-12, `evidence/primary/2026-he-enterprise-2x-mandate.md` | arXiv **v3**, 2026-11-11 (#111 read v1) | Abstract page; v3 HTML, three passes; supplementary figures not seen | Abstract strings (tenth month; mandate date; review load doubled; automated coverage); §I; §IV-A main estimate; §IV-B; §V; footnote 1; §IV-C coverage figures; App. E-D 0.3-point sentence | Reviewed brief / In progress / — |
| D05 | P-2026-15, `evidence/primary/2026-bergh-chatgpt-retention-ownership.md` | arXiv v1, 2026-09-18 | Abstract page; v1 HTML (conversion ends in §5.3); v1 PDF for §6, §7, acknowledgements, AI disclosure | Abstract score, decay and ownership strings; §3.3; §5.1; §5.2; §5.3; §6 (two); §7; acknowledgement; AI disclosure | Reviewed brief / In progress / — |
| D09 | P-2026-10, `evidence/primary/2026-gardella-pair-programming-retention.md` | arXiv v1, 2026-04-20 | Abstract page; full HTML (unversioned URL, v1 stamp), two passes | §3.1 completion; §3.5 incentive; §4.2 relative and absolute retest; abstract retest sentence; §7 | Reviewed brief / In progress / — |
| D14 | P-2026-08, `evidence/primary/2026-crupi-manual-vs-automated-review.md` | arXiv v1, 2026-02-12 | Abstract page; v1 HTML to character 100,000 of 104,739 (tail is references) | RQ; 45/447 and 103/447 sentences; ~40% sentence; abstract conclusion; §4.2 cost sentence; acknowledgement | Reviewed brief / In progress / — |
| D15 | P-2026-07, `evidence/primary/2026-du-llm-static-false-positives.md` | arXiv v1, 2026-01-26 | Abstract page; whole v1 HTML; Figure 3 not seen | Abstract 94–98%; §5.1.1 recall threshold; §4.3.2; §3.1; §4.2 manual time; §5.1.1 10→3 minutes | Reviewed brief / In progress / — |
| D17 | P-2026-13, `evidence/primary/2026-kaufman-llm-assertion-judgment.md` | arXiv v1, 2026-07-09 | Abstract page; v1 HTML, two passes; Figures 4, 6 not extractable | Abstract (four strings); §5 counts; §6.1 (two); §6.2; §3.1.2 and §9 model sentences; funding | Reviewed brief / In progress / — |
| D19 | P-2025-14, `evidence/primary/2025-stray-nav-copilot-longitudinal.md` | arXiv v2, 2026-01-28 (v1 2025-09-24) | Abstract page; v2 HTML, two passes; figures not seen | RQ1; abstract (two); §4.1 (four); §5.1; funding (partial) | Reviewed brief / In progress / — |
| D20 | P-2025-13, `evidence/primary/2025-chen-agent-vs-copilot.md` | arXiv v2, 2025-09-13 | Abstract page; v2 HTML, two passes | §4.1 correctness and effort sentences; §5.2; "2 out of 6"; RQ3 finding; participant quote; acknowledgements | Reviewed brief / In progress / — |
| D21 | P-2023-03, `evidence/primary/2023-kazemitabaar-novice-code-generators.md` | arXiv v2, 2023-02-21 | Abstract page; whole v2 HTML in two parts; Figures 10–11 not seen | Abstract (two); §5.2.2; §6 RQ1 and RQ4; §7 (two); §8; acknowledgements | Reviewed brief / In progress / — |
| D23 | P-2026-16, `evidence/primary/2026-linux-foundation-oss-genai-survey.md` | October 2026 PDF linked from the report page | Report page; PDF text, two passes; charts and logos not seen; announcement not opened | p. 9 25% sentence; Figure 2 label; cover; p. 6 64%; p. 15 71%; p. 29 sample, distribution, margin, AI disclosure; Figure 18/19 n labels | Reviewed brief / In progress / — |
| D24 | P-2026-09, `evidence/primary/2026-armesto-orchestrated-delivery.md` | arXiv v1, 2026-03-20 | Abstract page; v1 HTML, two passes; figures captions only | Abstract (three); §1; §3.3; §4.4; §4.5; §6; §7; Table 3 rows | Reviewed brief / In progress / — |
| D27 | P-2026-14, `evidence/primary/2026-balepur-agent-comprehension.md` | arXiv v1, 2026-07-29 | Abstract page; v1 HTML to character 100,000 of 101,892; in correction round 1, the v1 PDF (0–100,000 and the tail of 111,188) with Appendix A (Tables 5–8, Figure 9 path model); **Figure 4 main-outcome group means and intervals are figure-only, not read** | Abstract; §3 recruitment, exclusion and assignment; §4.1 (two); §4.3 (two); Figure 1, 4, 5, 6 captions (in parts); extension sentence; §5 (two, including "n=27"); funding (partial) | Reviewed brief / In progress / — |
| D39 | P-2026-11, `evidence/primary/2026-singh-deferred-ai-hints.md` | arXiv v1, 2026-04-21 | Abstract page; v1 HTML, two passes; Figures 5–6 not seen | Abstract; §1; §4 post-test, attrition, matching, β sentence and Level 1 sentence | Reviewed brief / In progress / — |

### Differences from the #111 record found in this review

- D03: current version is **v3** (2026-11-11); #111 read v1. The paper's main
  estimate is the calendar-fixed-effects **1.46×**; #111 cited the descriptive
  2.09× per-engineer rise, which the paper also reports (Table VIII prints 43.4,
  not 44.3, for April 2026). The fix-minus-placebo difference is stated as 0.3
  points although 5.3 − 4.8 = 0.5.
- D05: assignment is "pseudo-random" to balance gender, not plain randomization;
  ChatGPT-4.5; Google.org grant support found in the PDF acknowledgements.
- D09: the comparator is a human pair partner; the retest reused the same tasks.
  The decrement coefficient equals the absolute-retest coefficient minus the
  Session 1 coefficient (checked).
- D14: the manuscript's ICPC '26 DOI was not checked at the publisher.
- D15: no funding statement in the text; LLM4PFA is the authors' own technique;
  §4.3.2's claim that all LLM methods outperform deep-learning baselines does not
  hold for every metric in the tables.
- D17: the paper's comment conditions are "exact", "over-specified",
  "under-specified", "incorrect" and none; #111's "faithful" is not the paper's
  label and is not used.
- D19: HICSS-59 proceedings listed as journal reference; a +16 net-lines figure
  that simple subtraction of the extracted means does not reproduce (+19).
- D20: the printed order of the 25% / 60% values with "respectively" would assign
  25% to agents; the paper's claim and the 35-point gap imply the reverse. #111's
  reading (agents 60%) is retained and the ambiguity recorded.
- D21: retention authoring is "9.0% higher" in text while 59.1 − 49.8 = 9.3.
- D23: the DOI is on the report page, not in the PDF text; the time-savings item
  (Figure 19) and non-adopter item (Figure 18) both print n = 96.
- D27: per-condition counts are not stated; the Figure 4 main-outcome group means
  are figure-only (not read). Appendix A (PDF) prints Table 7 by question and file
  type and the Figure 9 path model (correction round 1).
- D39: deferred versus on-demand overall hint quality is not reported.

## Decisions and judgment calls

1. **Classification.** All 13 are primary empirical research (`P-`): experiments
   and user studies (D05, D09, D17, D20, D21, D27, D39), observational studies
   (D03, D19), industrial evaluations (D14 retrospective comparison, D15), a
   retrospective field study (D24) and a survey report (D23, as P-2024-01 Stack
   Overflow). IDs take the year of first publication and are numbered in order of
   first submission date within each year.
2. **All 13 at `Reviewed brief`.** Every original was readable as full text. For
   D27 the key statistics are only in figures; the brief records only text,
   caption and table values and says so. A reviewer may judge this insufficient;
   the alternative is `Brief in progress` until the figures are read.
3. **D03 version.** Reviewed at v3, not the v1 #111 screened. This is a Flow A
   registration of the current version; v1 is not separately registered.
4. **Current use.** None of the 13 has any reader use other than the new
   `REFERENCES.md` entry. `TERMINOLOGY_AND_ATTRIBUTION.md` does not name them.
5. **Pre-review states.** Flow A step 4 (audit started): integration `In progress`,
   `Last verified = —`. The audit found no defect, so `Corrections required` is
   not used as an integration state.
6. **Placeholder review outcome.** The briefs and work record use `Corrections
   required` as a pre-review placeholder, as in Batch A (it blocks any `Verified`
   transition and implies no confirmation). Each brief says it records no
   reviewer finding.
7. **Hypothesis directions (AC-2)** use supports / weakens / mixed / context,
   qualified by strength in words, and were checked against the card definitions in
   `report/appendices/mechanism-hypotheses.md`. Remedy cards (H0-R, BAL-1) are
   `Context` where the source's intervention was not predefined against an
   independently identified constraint (D24). They are inputs for the C1–C4
   matrices; no matrix or verdict is written.
8. **Quotes in context.** Where #111's summary attached a result to a different
   comparator or label (D09 human pair; D17 "faithful"; D27 chatbot extension), the
   brief uses the source's own terms.

## Repository-wide search and claim-to-source trace

Search on 2026-11-29 with `git grep` over `report/`, `README.md`, `protocols/`,
`REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and
`DOCTRINE.md` for each arXiv ID, first and distinctive author names, title
fragments, organizations and tools ("He, Agarwal", "Denisov", "Mandate", "2×
mandate", "196,212", "802 developers", "Bergh", "Renzella", "Gardella", "Prather",
"Crupi", "Tufano", "Bavota", "Xueying", "LLM4PFA", "BkCheck", "Tencent",
"Kaufman", "Endres", "postcondition", "Stray", "Wivestad", "NAV IT", "Neubig",
"OpenHands", "All Hands", "Kazemitabaar", "Codex", "Boysel", "AI slop", "Linux
Foundation", "Armesto", "Taller", "Chiron", "Balepur", "Boyd-Graber", "Aider",
"Hint-Writing", "deferred"). Hits: "Mandate" in unrelated report text; "Codex"
only for OpenAI's product (D-2025-08) and its uses; "deferred" only in unrelated
senses. The #111 discovery records in `governance/reviews/` and the
`mechanism-hypotheses.md` links to #111 mention the search, not these sources.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T153B-1 | Thirteen new bibliography entries | `REFERENCES.md` | Each brief | Direct | Added in this commit |

No report chapter, README table, Evidence Map, Crisis Map, hypothesis card,
protocol or attribution text uses any of the 13. **Protocol outcome for all 13:
No protocol change.**

### Numbers recomputed (script)

Script `/tmp/scripts153b/numbers.py` (not committed; inputs are the reported
values). Output on 2026-11-29:

```text
D03: 44.3/21.2 = 2.09; 43.4/21.2 = 2.05; exp(.38) = 1.46; exp(.354)-1 = 42.5%;
     exp(.093)-1 = 9.7%; exp(.54) = 1.72; exp(.11)-1 = 11.6%; exp(.143)-1 = 15.4%;
     exp(.181)-1 = 19.8%; exp(.202)-1 = 22.4%; 3.1/1.5 = 2.07; 451+113 = 564;
     5.3-4.8 = 0.5 (stated 0.3)
D05: Holm (3 tests, rounded p) ≈ .010 for both recall tests (reported .011);
     decay -0.01 / -0.02; 59-4 = 55 = 29+26
D09: -4.79 - 14.09 = -18.88 (equals the reported decrement coefficient)
D14: 45/447 = 10.07%; 103/447 = 23.04%; 115/269 = 42.75%; 68/269 = 25.28%;
     86/269 = 31.97%; 142/179 = 79.3%; 739-447 = 292; 99/447 = 22.1%
D15: 328/433 = 75.8%; type totals 136/158/139; missed TPs (1-recall)*105:
     26.2 / 12.6 / 22.0 / 14.7; 600-1200 s vs 12.6-58.3 s = 10x-95x
D17: 106-86 = 20; 26*2*5 = 260
D19: net lines 83 -> 102 (+19; stated +16); 105*39 = 4095; 25+14 = 39
D20: 60-25 = 35 points (= +140% relative)
D21: 59.1-49.8 = 9.3 (stated 9.0); 33+36 = 69 = 90-21; 503/1015 = 49.6%
D23: 1.96*sqrt(.25/234) = 6.41%
D24: per-project values reproduce Table 3 exactly (weeks, raw PD, SEE days,
     issue load, task-weighted coverage for all five configurations);
     36/9.3 = 3.87; 28.6/9.3 = 3.075; 90.5-77.0 = 13.5 (stated 13.4);
     1-122/251 = 51.4%
D39: 30+39+28 = 97; 20+27+15 = 62; 97-62 = 35; 20+20+15 = 55
```

Not reproducible: every model estimate (no microdata opened or available); D27
Figure 4 main-outcome group means (figure-only; the Appendix A Table 7 Δ values and
the Figure 9 path sums are rechecked in correction round 1); D23 counts
(percentages only).

## Content synchronization assessment

- Canonical change: register and brief 13 Flow A objects; add bibliography and
  index entries.
- Surfaces assessed: all twelve matrix surfaces.
- Artifacts updated: 13 briefs; `evidence/SOURCES.md`; `evidence/primary/README.md`;
  `REFERENCES.md`; `CHANGELOG.md`; `governance/memory.md` (stale Batch A line and
  next action); this record; work record; RI output.
- Not applicable: report, protocols, README, maps (no use; no claim changed);
  doctrine, glossary and attribution text (no term, claim class or boundary
  changed, and none of the 13 is named there); repository architecture; contributor
  guidance.
- Changelog: Updated.
- Unresolved drift or maintainer decision: none.
- Assessment record status: Completed for this pre-review commit.

## What must happen before the final `Verified` state (V1)

As in Batch A, the same-PR rule ([status model](../status-model.md#same-pr-final-verification))
requires the head under review to carry the proposed state:

- **F-1, verification-proposal commit (author, before review).** Bring the branch up
  to date with `main`. For each `Reviewed brief` source whose audit is complete:
  `Integration audit = Verified`, `Last verified = 2026-11-29` in the registry and
  brief; `independent_review = "Confirmed"` in the brief; "Current state",
  "Repository integration audit" and "Independent review" prose written as a
  proposal pending review. The work record stays at `Corrections required`, so the
  Repository Gate is expected to fail on that head only with the
  Verified-without-`Confirmed` message.
- **F-2, independent review** of that exact head by Claude Fable 5.2 in a clean
  session, opening the originals and recomputing numbers. Planned record name
  `issue-153-2026-11-29-batch-b-independent-review.md`; the review was instead
  recorded in two parts, `governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`
  and `governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md` (outcome
  `Corrections required`; see correction round 1), and the repeat review is to be
  recorded at `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md`. Any
  other outcome or date changes state or date in a new commit and the review
  repeats.
- **F-3** (attribution clause, Batch A) has no Batch B equivalent: no attribution
  surface names these sources.
- **F-4, record-only commit after `Confirmed`**: add the review record, set the work
  record to `Confirmed`, rebuild RI, record `git diff --name-only <reviewed head> HEAD`.
- **F-5, merge** with a merge commit; otherwise use the two-PR path.

AC status at this commit: AC-1 met for 13 objects (registration and reviewed
briefs); AC-2 met (card directions for each); AC-3 and AC-4 open.

## Verification proposal (F-1)

Added on 2026-11-29 in the verification-proposal commit, before independent
review. D = **2026-11-29**. Nothing in this section states that a review has taken
place or that any source is verified; it lists the proposed state that the named
review is asked to confirm.

**Branch currency.** `git fetch origin` on 2026-11-29: `origin/main` is still
`e1cff0d`, an ancestor of this branch (0 commits behind). No merge was needed.

**Eligibility.** All 13 briefs are complete (`Reviewed brief`) and the
repository-wide audit is complete for each: the only use is the new
`REFERENCES.md` entry, which matches the brief, and no defect is open. No source
is held back at an earlier state. The reviewer may hold any source back, notably
P-2026-14 (figure-only statistics, judgment call 2).

**Exactly what changed** (P-2023-03, P-2025-13, P-2025-14, P-2026-07 to P-2026-16):

- `evidence/SOURCES.md`: each of the 13 rows changes `Integration audit` from
  `In progress` to `Verified` and `Last verified` from `—` to `2026-11-29`. No
  other column changes; `Current use` sets are unchanged.
- Each brief, front matter: `integration_audit = "Verified"`,
  `last_verified = "2026-11-29"`, `independent_review = "Confirmed"`; `current_use`
  unchanged.
- Each brief, prose: "Current state" states the proposed `Verified / 2026-11-29`
  state, that no independent review has yet taken place and that the values stand
  only if the review confirms this exact head on 2026-11-29; "Repository
  integration audit" states the proposed status, not yet confirmed; "Independent
  review" names the proposed reviewer (Claude Fable 5.2, clean session without the
  author's notes), the proposed outcome as pending and a future record path, with
  review date `—` (pending). (The path named in that commit,
  `issue-153-2026-11-29-batch-b-independent-review.md`, was never used; correction
  round 1 points every brief at the two review parts and the repeat-review path.)
- `CHANGELOG.md` Batch B entry, `governance/memory.md` Batch B line and the work
  record's changelog reason and comment state the proposal. The work record keeps
  `independent_review = "Corrections required"`.
- **Unchanged:** briefs' findings, card directions and limitations; report,
  protocols, maps, `TERMINOLOGY_AND_ATTRIBUTION.md`, `DOCTRINE.md`, `GLOSSARY.md`.

**Expected checks on this head.** Every check passes except the Repository Gate,
which is expected to fail only with the Verified-without-`Confirmed` message for
the 13 IDs. F-2 (independent review of this exact head) is next.

## Correction round 1

Added on 2026-11-29 after the first independent review of head `37153f9`
(Claude Fable 5.2), recorded in two parts:
[part 1](issue-153-2026-11-29-batch-b-review-part-1.md) (P-2023-03, P-2025-13,
P-2025-14, P-2026-07 to P-2026-10) and
[part 2](issue-153-2026-11-29-batch-b-review-part-2.md) (P-2026-11 to
P-2026-16). Both returned `Corrections required`. This round adds both records
unchanged and applies every numbered correction in one commit that is not
record-only. Each correction was checked against the original through WebFetch
on 2026-11-29 before it was written (same access route and limits as above:
helper-model text conversion, exact-string prompts, no byte comparison, no
figure image). The repeat review of the new head is to be recorded at
`governance/reviews/issue-153-2026-11-29-batch-b-rereview.md`.

The proposed state is kept for all 13 sources (`Reviewed brief` / `Verified` /
2026-11-29, brief front matter `independent_review = "Confirmed"`), as a proposal
for the repeat review of this head. The work record stays `Corrections required`,
so the Repository Gate is still expected to fail only with the
Verified-without-`Confirmed` message. No report text, verdict, matrix, protocol,
map or `TERMINOLOGY_AND_ATTRIBUTION.md` text changed. No card direction changed
except P-2026-14 COD-1 (part 2, correction 6).

### Part 1 corrections

| No. | Source, file | What changed |
| --- | --- | --- |
| 1 | P-2023-03 brief, "Prior competency" | Abstract quote completed ("… if they had prior access to Codex."); §5.3 Codex-High (n = 16) versus Baseline-High (n = 18) on retention, low groups similar except training authoring; exploratory; statistics in Figure 10 only. |
| 2 | P-2023-03 brief, ALT-5 row | "grading by the first authors" replaced: §4.4 "two independent researchers graded each submitted solution", full agreement on 79%; graders not named; blinding of correctness grading not stated. Experimenter assistance kept (first three authors, §4.1). |
| 3 | P-2023-03 brief, findings | Added immediate multiple-choice loops 50.2% versus 33.8%, p = .041; retention loops 40.6% versus 24.7%, p = .04, and arrays 30.9% versus 16.7%, p = .047; retention modification errors 0.81 versus 0.57, p = .229. Changed from the reviewer's wording in one respect: the paper says of the retention subtopics that "neither of these differences reached statistical significance" (topic-level Bonferroni α .01), so they are recorded as favouring Codex in direction and as not significant by the paper's rule. |
| 4 | P-2025-13 brief, findings, interpretation, HUM-1 row | Added §5.1 / Table 3: OpenHands rated more competent than a human programmer (F1, p = 0.002) while participants "would still often prefer to use GitHub Copilot" (F2, p = 0.04); F2 is worded in opposite directions in Table 3 and Appendix C.2, the prose gives the reading. Reflected in the repository interpretation and the HUM-1 rationale (direction unchanged). |
| 4a | P-2025-13 brief, effort bullet, derived calculations, interpretation, ALT-1 row; `evidence/SOURCES.md` | Effort measured only for correct solutions (Figure 4 caption quoted); the 25.1 and 12.5 minute means come from different subsets (25% and 60% of sessions). "took less of their own time" and the registry's "cut user effort" now say "among correct solutions" / "on correct solutions". |
| 5 | P-2025-14 brief, quality bullet, "does not establish" | Bullet retitled "stated, not measured in the text"; adds the "structural metrics (e.g., function complexity, average module size) remained virtually unchanged" sentence, that §3 describes no collection of such metrics and that no value or test is reported; "not a measured null". |
| 6 | P-2025-14 brief, volume bullet | Added non-users: about 80 additions and 40 deletions per week before, "a small decline in both additions (70) and deletions (30)" after, roughly flat net; symbol lost in the conversion, marked as extracted. |
| 7 | P-2026-07 brief, TST-2 row; `evidence/SOURCES.md` | 94–98% and recall 0.75–0.88 attributed to LLM4PFA; both hybrid techniques span FPR_R 0.84–0.98 and recall 0.65–0.88 (Table 2 re-read); abstract wording kept as the source's. |
| 8 | P-2026-09 brief, design, limitations, H0-B row | States that the paper does not say any program was delivered by a traditional team or re-executed per version; the 15 cells are a retrospective benchmark from records and recall without cell-level provenance. The H0-B row keeps `Supports (weak, descriptive)` and now states that the baseline's provenance is unstated. |
| 9 | P-2026-09 brief, findings, derived calculations | Added task totals (3,200; 5,850) and absolute validation issues (257 / 505 / 478 / 245 / 122) with changes from the baseline (V1 +96.5%, V2 +86.0%, V3 −4.7%, V4 −52.5%) beside the per-100-task changes, recomputed from Tables 6–8. |
| Shared | `CHANGELOG.md`; pointer | Batch B entry now says the briefs record every summary result after correction round 1 and that the first review is recorded in two parts; pointer fixed as under part 2, correction 14. |

### Part 2 corrections

| No. | Source, file | What changed |
| --- | --- | --- |
| 1 | P-2026-12 brief, design, throughput, interpretation, H0-A and H0-B rows; `evidence/SOURCES.md` | Outcome stated as PRs authored per developer-month (§III-C, footnote 3); mandate metric merged PRs per engineer; 196,212 are all non-bot PRs. New bullet with footnote 6 (authored PRs per active developer; 2.31× on merged PRs per engineer with zero-output months; Eq. 1 on merged PRs +0.347 versus +0.354; merge rate 91% → 85%; 1.46× not re-estimated on merged PRs). "merged-PR throughput" → authored-PR throughput; the sentence "Because the counted output is merged PRs, the gain passed through the review gate in count terms" deleted and replaced by the merged-PR re-estimate and merge-rate drift. H0-A and H0-B rationales rewritten on authored PRs (directions unchanged). Registry: "1.46× authored PRs with AI adoption (main estimate)". |
| 2 | P-2026-12 brief, findings | Added the working-days result (abstract "at most one-fifth"; §IV-A one active day more, 14.1 to 15.2; about a third of the adoption jump, a fifth of the total gain; upper bound) and the four missing Table I rows with both columns, including Merge Rate +0.006 / −0.013\*. The repository interpretation no longer lists merge rate among proxies that showed no harm. |
| 3 | P-2026-12 brief, REV-1 row | "merge probability did not fall" replaced by the two results kept apart: per-PR label P(merged) +0.006 / +0.011 (p < 0.10); developer-level merge rate −0.013\* after the mandate (91% → 85%); §IV-C "essentially flat" and "says little about quality". Direction unchanged. |
| 4 | P-2026-12 brief, throughput bullet and ALT-5 row | Noted that Table VII's drop-never-adopters estimate +0.369 lies outside the quoted "+0.13 to +0.35" range (source-internal). |
| 5 | P-2026-14 brief, access, design, findings, derived calculations, interpretation; this record (D27 row, differences, "Not reproducible") | Read the v1 PDF Appendix A. Added Table 7 by question type (including change Δ −0.009, p = 0.916) and by file type (CSS p = 0.061), the Figure 9 path model (direct 0.065, p = .608; via initial accuracy +0.177, p = .006; via comprehension −0.204, p = .003; total 0.038, p = .712), Tables 5–6 (lines 124.89 versus 83.08, and other readability metrics) and Table 8. "(null after adjustment)" and "the apparent extension advantage disappears" replaced by the printed values, with the three differing descriptions (Figure 1 caption, Figure 4 caption, §4.3). States what remains unread: the Figure 4 means and intervals (background, initial accuracy, time, extension), the Figure 9 panel (a) standardized coefficients, and the cells missing from the Table 5–6 conversion; a Figure 4 magnitude must not be used until the figure is read. The Table 7 agent column was legible in this conversion (stacked; matched by order and consistent with each Δ). Decision: the brief is complete except for figure-only means, so the `Verified` proposal is kept with that limit stated. |
| 6 | P-2026-14 brief, COD-1 row | `Supports (weak, bounded)` → `Context`: the initial gain is in rubric-scored correct completion and the extension comparison is a different task with a different tool. |
| 7 | P-2026-14 brief, findings, limitations, HUM-1 row | Added Figure 5 caption (agents equalize users regardless of background), Figure 6 caption (adjusted R² 0.40 → 0.42), all Table 3 rows from the HTML (ownership 2.5 versus 3.7, mental effort 1.9 versus 3.7, ease of extension 3.1 versus 3.2, preferences including agent 4.2 versus 3.9) and the prompt counts (initial 5.8 versus 11.6). §5 "n=27" stated as the §5 interaction-analysis sample (by implication the agent group); "all analyses are exploratory" refers to §5; limitations line adjusted. HUM-1 rationale adds the ownership row (direction unchanged). |
| 8 | P-2026-14, `evidence/SOURCES.md` and `REFERENCES.md` | Registry: "main-outcome group means are figure-only and not read". Bibliography note aligned ("the appendix values and the figure-only main-outcome means (not read)"). |
| 9 | P-2026-13 brief, findings, interpretation, REV-2 and ALT-6b rows; `evidence/SOURCES.md` | OR 0.58 stated as relative to exact comments; against no comment 54.3% versus 62.7%, no test; confidence 4.25 versus 3.99 relative to no comment. Registry: "under-specified ones less accurate than exact ones". |
| 10 | P-2026-13 brief, findings, interpretation, ALT-6b row | Added response time by comment condition (p = 0.022; 94.3 s no comment to 114.5 s exact) and the two less favourable exploratory patterns (implications OR 0.69, p = 0.05; element-property OR 0.66, p = 0.07). |
| 11 | P-2026-16 brief, review-time bullet and REV-1 row | "52% of maintainers overall" removed (chart-only, row assignment not confirmed); REV-1 rests on the text values 64%, 55%, 46%. |
| 12 | P-2026-16 brief, review-time bullet and REV-1 row | Added the "Reduced review time" category (shares chart-only), the solo-maintainer and lead/co-maintainer sentences. Registry row not changed. |
| 13 | P-2026-16 brief, findings | Added the executive-summary 25%–40% maintainer savings sentence, the Figure 20 by-role reductions (−26% / −7%, −25% / −12%, −58% / −49%), the 79% and 83% low- and moderate-complexity shares, and that the five other Figure 8 rows are chart-only and not read; the 40% upper end is not traced to a printed value. "Every key finding" changed to "Every key finding stated in text … chart-only values are named and not recorded". |
| 14 | All 13 briefs | "Review record" line now names both parts precisely, the part holding the source, the correction round and the repeat-review path `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md`; review date says the repeat review is pending. The "Proposed outcome" line names the corrected head. The same pointer is fixed in F-2 and the F-1 section of this record. |

Also updated for accuracy: the work-record comment (the value stays
`Corrections required`), the `governance/memory.md` Batch B lines, and
Repository Intelligence (rebuilt).

### Checks on the correction head

Run with `PYTHONDONTWRITEBYTECODE=1` on the staged correction tree, base
`origin/main` `e1cff0d`:

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh after rebuild |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, the expected one: Verified transition for the 13 IDs requires work record `independent_review = "Confirmed"` |

A passing check does not establish review or verification.

## Correction round 2 (Codex P1, PR #156)

Source: automated Codex review on PR #156 at `95b9e58`, P1, on
`evidence/primary/2026-bergh-chatgpt-retention-ownership.md`. Confirmed against
the brief's own recorded values: §4.2.1 reports group × time p = .391, a
non-significant interaction, and no equivalence test.

- The repository-interpretation paragraph no longer states equal forgetting
  rates or reduced encoding as established; it records no statistically detected
  difference in decay over 48 hours, not an equivalence test, and keeps reduced
  encoding as an interpretation.
- The §5.1 quote is labelled as the authors' reading of a non-significant
  interaction.
- HUM-1 rationale reworded the same way; the direction is unchanged.
- "Equal decay" summaries in `evidence/SOURCES.md`, `REFERENCES.md` and
  `evidence/primary/README.md` replaced with "no detected difference in decay".
- Next: independent review of this delta; then a record-only commit.
