# Issue #146 (C1) final verification — repeat independent review

Date: 2026-11-30. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-146-c1-final-verification`, head `df087c3` ("Add the
DORA 2024 brief to P-2025-10 Current use (Codex P1, #164)"), base `main`
`84d32ed`.

**Scope.** The proposed `Reviewed brief` / `Verified` / `Last verified`
2026-11-30 for D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12,
P-2025-13, P-2025-14, P-2026-07, P-2026-08, P-2026-09, P-2026-10, P-2026-12,
P-2026-13, P-2026-14, P-2026-15 and P-2026-16; their uses in
`report/appendices/mechanism-hypotheses.md` (Code, Review and Test assessments
and matrices), `REFERENCES.md`, `TERMINOLOGY_AND_ATTRIBUTION.md`, the registry
and the evidence indexes; and the `606894c..df087c3` delta (correction round 1).
This review answers the two accepted Codex P1 findings on PR #164: it checks the
corrected P-2025-10 surface, and it checks every register claim against the
original source, not against the brief.

This is a pre-merge candidate review. It does not state that anything is merged
or ready for merge. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commits `db24adc` and `df087c3` and of the [implementation record](issue-146-2026-11-30-final-verification-implementation.md).
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change or the first review.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. The first review of this PR was written by the same model in another context; this reviewer read its committed record only for its header format and did not reuse its source checks.
- **Access to the author's notes or session:** None beyond committed files. Inputs: the launching brief (head, base, the two Codex findings, the checks to run) and the committed implementation record. Briefs were opened only to locate URLs and to compare their wording with what the originals say; no claim below is confirmed from a brief.
- **Flow reviewed:** Flow D final verification, separate final verification PR path, correction round 1.
- **Materials independently checked:** `governance/independent-review.md`; the `606894c..df087c3` diff; the seventeen registry rows; the Code, Review and Test assessment text and matrices of the register on this head; `REFERENCES.md` and `TERMINOLOGY_AND_ATTRIBUTION.md` lines naming the sources; a repository-wide search of each Source ID (excluding `governance/` and `CHANGELOG.md`), with every hit outside the source's own brief read.
- **Originals opened by the reviewer:** all seventeen; see [Per-source original checks](#per-source-original-checks). None was unreachable.
- **Numbers recomputed:** no script was possible because direct download of arXiv files is refused by the session proxy (`curl`: CONNECT 403), so originals were read through WebFetch, which returns a helper model's reading of the page, not the raw text. Each figure was requested as a verbatim quotation with a locator. Simple arithmetic was done by hand: Chen et al. 60% − 25% = 35 points; He et al. 3.1 / 1.5 ≈ 2.07; Armesto and Kolb task totals 400 + 2,500 + 300 = 3,200 and 800 + 4,500 + 550 = 5,850. One helper reading was wrong and was corrected by direct `curl`: the DORA companion post date (helper "December 9, 2025"; page `datePublished` 2025-12-10 and "December 10, 2025").
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** each matrix Direction/Strength was compared with what the original measures. No row's direction or strength is contradicted by its original. Two wording defects are recorded below.
- **Outcome:** **Corrections required**.
- **Discrepancies found:** F-1 and F-2 below.
- **Corrections completed:** none by this reviewer (this record is the only file written).
- **Human decision required:** none for the corrections; the maintainer decides on merge after a further review.
- **Review date:** 2026-11-30.

## Per-source original checks

Every row was read on 2026-11-30. "OK" means the original says what the
registry row and the register sentence say. Locators are the original's own
sections, tables or pages, as reported by the fetch.

| Source | Original opened | Claims checked against the original | Result |
| --- | --- | --- | --- |
| D-2025-11 GitHub (Shwer) | github.blog post | Author Elle Shwer, 14 July 2025, metadata modified two seconds after publication. "AI changes none of that; it only moves the bottlenecks"; "PR threads are team classrooms". "cutting out back-and-forth by roughly a third" comes from "in-depth interviews" with no count, sample or method, so "no stated basis" and "unquantified interview basis" hold. Review functions named: defects and security, quality, knowledge sharing, ownership ("nothing ships until a person is willing to own it"). No capacity measure. | OK |
| P-2023-03 Kazemitabaar et al. | arXiv HTML v2 (stamp 21 Feb 2023) | 69 learners aged 10–17 (abstract, §4.2); random assignment within matched pairs, Codex 33, baseline 36 (§4.2.1). Authoring with Codex: correctness 80.1% vs 44.4%, p < .001; time 210 s vs 361 s (§5.1.2); completion 90.9% vs 79.0%, p = .006 (§5.1.1). Unaided modification 66.2% vs 58.4%, p = .202 (§5.1.4). Immediate post-test p = .838 and .953 (§5.2.1). One-week retention p = .262 and .092 (§5.2.2). No accepted-change measure. | OK |
| P-2024-03 Cihan et al. | arXiv HTML v2 (stamp 28 Dec 2024); abstract page | Beko, customized Qodo PR-Agent, before/after, no control group (§III). "73.8% of the comments are labeled as 'Resolved'" (§IV-C1). Average closure "from five hours 52 minutes to eight hours 20 minutes" (abstract, §IV-C3). Three projects; Project #2 faster (6h06m to 3h07m), #1 and #3 slower. Detection not measured, ownership not addressed. Some authors work at Beko (§VI-B). Comments field: ICSE 2025 SEIP. The tool is an AI reviewer, not AI-written demand. | OK. Note: the paper's conclusion (§VII) prints "50 minutes before and 48 minutes after", which conflicts with its own abstract; not used by the repository. |
| P-2025-10 DORA 2025 | Report PDF v. 2025.2 (pp. 1–51 as converted); both cloud.google.com posts | Footer "v. 2025.2". p. 42: "AI's relationship with software delivery throughput has turned from negative to positive". pp. 41, 43: associated with increasing instability; "continues its detrimental relationship with software delivery stability". p. 38: higher code quality and individual effectiveness. p. 39: "No relationship with friction", "No relationship with burnout". p. 40: friction "shifts from manual grind to deciding and verifying" and "could net out to roughly no change in total friction", an authors' conjecture. p. 50: seven capabilities including "Working in small batches", "shown to amplify the benefits of AI adoption"; within pp. 1–51 only the AI-stance capability has moderation figures (p. 51). "nearly 5,000" respondents (p. 3); "a snapshot, not a video" (p. 36). Announcement 23 September 2025: positive relationship with throughput, negative with stability; "acceleration can expose weaknesses downstream". Companion post 10 December 2025 (`datePublished`, by `curl`): small batches and the "downstream bottlenecks" sentence. | OK |
| P-2025-11 Faros | Report page | Published 23 July 2025, no update date; "analysis as of June 2025". "over 10,000 developers", "1,255 teams". 21% more tasks, 98% more merged PRs, review time +91%, PR size +154%, bugs per developer +9%. Method: per team, lowest versus highest adoption quarters (within-team), Spearman correlation. "no significant correlation between AI adoption and improvements at the company level" for throughput, DORA metrics and quality KPIs. No causal claim. Later, separately titled reports are promoted, not presented as revisions. | OK |
| P-2025-12 He et al., Cursor | arXiv HTML v3; abstract page (v3 26 Jan 2026) | 806 adopting repositories, 1,380 matched controls, staggered DiD (§1, §3). Lines added +28.58%, commits +2.63% (ns) (Table 2); "The only significant development velocity gain is in the first two months" (§4.1.1). Warnings +30.26%, complexity +41.64%, persisting (Table 2, §4.1.2). GMM: complexity −0.718 and warnings −0.588 on later lines added (Table 3, §4.2). Abstract: "quality assurance as a major bottleneck for early Cursor adopters"; "bottleneck" appears only there, and no test or coverage outcome exists, so "the authors' interpretation; testing was not measured" holds. No merged-PR or issue outcome. Authors as registered; MSR '26. | OK. Note: the paper's §5 cites complexity "25%", which differs from its Table 2; the repository uses no complexity magnitude. |
| P-2025-13 Chen et al. | arXiv HTML v2 and PDF v2 (stamp 13 Sep 2025) | 20 students recruited by mailing list, all regular Copilot users (§3.1); within-participant, Copilot versus OpenHands, six tasks. §4.1: "we observe a 35% increase in task correctness when users have access to agents as compared to copilots (µ = 25%, SE = 10% compared to µ = 60%, SE = 11% respectively)", p = 0.02. As printed, "respectively" assigns 25% to agents; 25% copilot and 60% agent is the only reading consistent with the stated increase, and the brief records this. 60 − 25 = 35 points. Effort on correct solutions 25.1 versus 12.5 minutes, p = 0.01; with agent time "the total amount would be comparable—on average 27.9 minutes". Three of four authors affiliated with All Hands AI. Task correctness is not an accepted-change measure. | Source claims OK. **F-1**: an uncited use exists. |
| P-2025-14 Stray et al. | arXiv HTML v2 (stamp 28 Jan 2026); abstract page | NAV IT; 39 developers, 25 users and 14 non-users; two years. "We did not find any statistically significant changes in commit-based activity for Copilot users"; users "were consistently more active than non-users, even prior to Copilot's introduction" (abstract, §4.1). Journal reference: HICSS-59, pp. 7413–7422, 2026. | OK |
| P-2026-07 Du et al. | arXiv HTML v1 (stamp 26 Jan 2026) | Tencent; 433 alarms (328 false positives, 105 true). LLM4PFA removes 94–98% of false positives with recall 0.75–0.88; LLM4SA 84–96% and 0.65–0.86; both together 84–98% and 0.65–0.88 (Table 2, §4.3.2). "recall remains below the enterprise-expected threshold of 90%" (§5.1.1). Machine cost 2.1–109.5 s and $0.0011–$0.12 per alarm (Table 4). Manual time of 10–20 minutes is from interviews, not measured (§4.2). LLM4PFA is cited as Du et al. 2025 with shared authors; affiliations Fudan and Tencent. | OK |
| P-2026-08 Crupi et al. | arXiv HTML v1 (stamp 12 Feb 2026) | 447 valid human comments from 179 PRs in 40 projects; ChatGPT-4 Turbo. Matched 45 (10%); 103 (23%) with partial matches (§4). Of sampled unmatched comments, 115 (43%) meaningful (§4.1, Table 3). With the augmented prompt it "approved the implemented changes without pointing to any issue" for 56% of PRs (§4.2). §4.2 heading: "We expect ChatGPT to increase the review cost rather than reducing it". Complementary use recommended. ICPC '26 stated on the manuscript. | OK. Note: the paper's abstract says "~40%" where its §4.1 says 43%; the repository's "about 43%" follows §4.1. |
| P-2026-09 Armesto and Kolb | arXiv HTML v1 (stamp 20 Mar 2026), two passes | Retrospective longitudinal field study, three programs, one organization, platform Chiron; "interpreted descriptively rather than causally" (abstract). Tasks: traditional 3,200, each of V1–V4 5,850 (Tables 6–8, summed). Validation issue load per 100 tasks: 8.03, 8.63, 8.17, 4.19, 2.09 (Table 3). Validation weeks longer in V1 and V2 than baseline in all three programs, shorter in V3 and V4 (Tables 6–8). V3 introduces "validation against task acceptance criteria" (Table 1). Effort "not directly logged labor-hours" (Table 10, §3.3). "Both authors hold executive roles at Taller Technologies, the company that developed Chiron" (§7). Versions are "successive delivery configurations, not ... independent experimental treatments". | Figures and design OK. **F-2**: the "tool-centric" and "orchestrated" labels do not match the source. |
| P-2026-10 Gardella et al. | arXiv PDF (stamp v1, 20 Apr 2026); abstract page. The HTML route was rate limited three times. | 22 participants, "novice or intermediate Python programming ability" (§3.1); within-subjects, human pair versus Copilot (§3.4). Performance +14.09 of 100 with Copilot, p < .001 (Table 1). Mental demand, temporal demand and effort lower with Copilot (Table 3). Retest: absolute difference −4.79, 95% CI −16.86 to 7.46, p = .397; decrement −18.88, p = .015, adjusted p = .054, "marginally significant" (Table 2, §4.2). | OK. See O-1. |
| P-2026-12 He et al., enterprise | arXiv HTML v3; abstract page (v3 11 Nov 2026) | One B2B software company, non-randomized rollout, 802 developers, 196,212 PRs (§III). Adoption coefficient +0.354 on monthly PRs; on merged PRs +0.347; merge rate "from 91% to 85%" (§IV-A, footnote 6). "We take this more conservative 1.46× as our main estimate" (§IV-A). Median PR size 35 to 61 lines. Table IV: review lead +0.181, total cycle time +0.202; review rounds −0.007 (ns); human review coverage −0.002 (ns). §IV-C: PR volume 3.1× and reviewer pool 1.5× over a January–April 2025 baseline (about 2.0× per reviewer); substantive review from about 39% to about 21%; automated review from about 19% to about 84%; "we report them descriptively rather than model them". Appendix D: cycle time peaks near 66 hours "and then recedes through early 2026". Reverts "declined slightly company-wide"; fix-minus-placebo p = 0.78 (§IV-C). Authors as registered. | OK |
| P-2026-13 Kaufman et al. | arXiv HTML v1 and PDF v1; abstract page (v1 9 Jul 2026) | 86 Python programmers retained of 106 (§5); judging postconditions for single HumanEval functions (§3.1); no workload or time-pressure manipulation. 73.9% of correct and "only 49.0% of incorrect postconditions" judged correctly (§6.1). Comments "did not significantly improve participant accuracy"; response time 94.3 s with no comment versus 105.3–114.5 s with comments, p = 0.022; under-specified less accurate than exact, OR = 0.58, p = 0.037; confidence 4.25 versus 3.99 for under-specified versus no comment, p = 0.005 (§6.2). | OK |
| P-2026-14 Balepur et al. | arXiv HTML v1 (stamp 29 Jul 2026), two passes | 54 students analysed (59 recruited), randomly assigned to an editing agent (Aider) or a restricted chatbot (§3.2, §3.5). "Agents users finish the initial task more accurately/quickly"; "Agent users score much lower on recall and reasoning questions" (§4.1); Figure 1: p < 0.002, d > 0.80. Extension task done by all with the chatbot; gains "do not largely transfer"; the raw agent advantage "reverses when controlling for initial task accuracy" (Figure 1 caption, §4.3). Table 2: accept each file 0.777 (n = 7), auto-accept 0.615 (n = 6); "all analyses are exploratory". Main-outcome group means appear in figures only. Valerie Chen is an author. | OK |
| P-2026-15 Bergh et al. | arXiv HTML v1 (stamp 18 Sep 2026) | 55 analysed of 59 undergraduates (29 AI, 26 no AI). Coding score 89% versus 69%, p < .001 (§4.1). Recall 41% versus 53% immediately (p = .010) and 39% versus 52% at 48 hours (p = .005); group × time interaction p = .391 (§4.2.1). Ownership 2.92 versus 4.30, p < .001; code attributed to self 45% versus 81% (§4.4). Individual measures only. | OK |
| P-2026-16 Linux Foundation | Report PDF; report page | Boysel and Lai, The Linux Foundation, October 2026; DOI 10.70828/BUHS3754 on the report page; no revision note. 234 qualified respondents, recruited through LF and partner newsletters and social channels (p. 29). Increased review time: 64% large, 55% medium, 46% small projects; for solo maintainers reduced review time "approaches or exceeds" the increase (pp. 8–9). Time-savings estimates 19%–52% (code review about 44%), respondents' estimates. Maintainers estimate 25% of incoming PRs low-quality and/or AI-generated. Policies: 35% formal permit, 10% prohibit (pp. 12–13). | OK |

Limits of these checks: the DORA report was read to p. 51 only, as the registry
states; the Faros full report was not read, as the registry states; group means
for Balepur et al.'s main outcomes are figure-only. Every reading is a helper
model's conversion of the page.

## The `df087c3` delta

- `evidence/SOURCES.md` and the P-2025-10 brief front matter both list
  `evidence/primary/2024-dora-accelerate-state-of-devops.md` in `Current use`;
  they match (`evidence_state_check` passes).
- The trace in the P-2025-10 brief ("Repository locations") is accurate: the DORA
  2024 brief's ALT-2 row ("reports the throughput sign reversed") is supported by
  the original's p. 42 sentence, opened by this reviewer: "AI's relationship with
  software delivery throughput has turned from negative to positive". The
  announcement post agrees ("Unlike last year, we observe a positive
  relationship").
- The work record's `independent_review = "Corrections required"` is the correct
  value for a head that awaits a repeat review.

## Search for uses outside `Current use`

Each Source ID was searched across the repository, and every hit outside the
source's own brief, the registry, `REFERENCES.md`, the register and the evidence
indexes was read.

- Batch review-record pointers ("sources P-2023-03, P-2025-13, P-2025-14 and
  P-2026-07 to P-2026-10 ..."; "sources P-2026-11 to P-2026-16 ...") make no
  claim about a source's content. Not uses.
- P-2025-13 brief on P-2026-14 ("Valerie Chen is also a co-author"): authorship
  only, confirmed from the Balepur et al. author list. Not a finding.
- P-2026-12 brief on P-2025-12 (shared authors, research group and measurement
  approach; separate data): authorship and data identity, confirmed from both
  author lists. It states no result of P-2025-12. See O-2.
- **P-2026-14 brief on P-2025-13** states a result of P-2025-13. See F-1.
- DORA 2024 brief: besides the ALT-2 row, it says "Same entity and method as
  P-2025-10" and that "the DORA 2025 report also supports" the
  `TERMINOLOGY_AND_ATTRIBUTION.md` mention. Both are in a file now listed in
  `Current use`. See O-3.
- `tests/test_repository_intelligence.py` uses "P-2025-10" only as a substring of
  a synthetic ID. Not a use.

## Findings

### F-1 (correction required). P-2025-13 has a claim-bearing use outside `Current use`

`evidence/primary/2026-balepur-agent-comprehension.md`, **Dependence** paragraph:
"Valerie Chen is also first author of P-2025-13, which found a correctness gain
for an agent over a copilot; ... their results concern different outcomes (task
correctness versus comprehension)." This states a finding of P-2025-13. It is
the same kind of use as the DORA 2024 ALT-2 row that correction round 1 accepted
as a use. P-2025-13's `Current use` (registry and brief) lists only
`REFERENCES.md` and the register.

The claim itself is accurate against the original (§4.1: 25% versus 60% correct,
p = 0.02; Chen is first author).

Correction: add `evidence/primary/2026-balepur-agent-comprehension.md` to
P-2025-13's `Current use` in the registry and brief, with a trace line in the
brief; or reword the note so it states authorship only. Then repeat the review
for that surface.

### F-2 (correction required). Armesto and Kolb: "tool-centric" and "orchestrated" are applied to versions the source labels differently

The source applies "tool-centric" to V1 only (§1 "tool-centric agent use (V1)";
Table 1; §2.2; §8 "the early tool-centric agentic configuration V1"). It
describes V2 as "CLI-orchestrated delivery pipelines for context preparation,
implementation, and validation" (Table 1). V2 has longer validation and a higher
issue load than the baseline (8.17 versus 8.03).

The repository says:

- register, COD-2: "the tool-centric ones (V1, V2) had higher load";
- register, REV-1 mechanism: "longer validation under tool-centric use";
- register, TST-1: "higher validation-stage issue load under tool-centric agent
  use";
- registry support limit: "tool-centric agent use lengthened validation;
  orchestrated versions shorter with fewer issues".

The figures are right. The labels are not the source's: a version the source
calls CLI-orchestrated is counted as tool-centric, and "orchestrated versions
shorter with fewer issues" is false for that version. This matters for remedy
reading (COD-2, TST-2), because it hides that one orchestrated configuration did
not improve validation. The P-2026-09 brief defines V1 and V2 correctly but uses
the same grouping in its title and synthesis.

Correction: name the versions (for example "V1 and V2 (tool-centric agent use
and CLI-orchestrated pipelines) had longer validation and higher issue load; V3
and V4, which add acceptance-criteria validation and repository-native review,
had shorter validation and lower load") in the register sentences, the registry
support limit and the brief's summary lines. No matrix direction or strength
changes: all four P-2026-09 rows stay `Cannot distinguish` / `Weak`.

### Observations (not blocking)

- **O-1 Gardella et al.** The registry says "22 novices". The paper's
  eligibility is "novice or intermediate Python programming ability" (§3.1), and
  its conclusion says "novice and intermediate programmers"; its title says
  "Novices". The brief records the eligibility text. "22 novice or intermediate
  programmers" would be exact.
- **O-2 P-2026-12 brief's dependence note on P-2025-12.** It states shared
  authorship and that the earlier studies are OSS panels, with no result. This
  reviewer does not count it as a use; if the maintainer's rule is that any
  statement about another source's design counts, P-2025-12's `Current use`
  would need the P-2026-12 brief as well.
- **O-3 DORA 2024 brief.** The P-2025-10 trace covers only the ALT-2 row. The
  same file also says the 2025 report supports the
  `TERMINOLOGY_AND_ATTRIBUTION.md` mention of DORA; the trace could name that
  line too. The claim is supported (announcement: "acceleration can expose
  weaknesses downstream").
- **O-4 Chen et al. correctness sentence.** The registry's "25% to 60%" rests on
  reading the paper's "respectively" as reversed. The brief says so; the
  registry row and the index line do not. No change is required.
- **O-5 Helper-model reading.** One helper reading was wrong (DORA post date)
  and was caught by a direct check. arXiv files could not be downloaded directly
  in this session, so the paper figures above could not be checked a second way.

## Checks run on this head

All with `PYTHONDONTWRITEBYTECODE=1`, before this record was written:

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh (stale once this record is added) |

## Outcome

**Corrections required.**

- Fifteen sources have no discrepancy between their uses and their originals:
  D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12, P-2025-14,
  P-2026-07, P-2026-08, P-2026-10, P-2026-12, P-2026-13, P-2026-14, P-2026-15,
  P-2026-16. The corrected P-2025-10 surface is accurate.
- P-2025-13 needs F-1 (an unlisted use). P-2026-09 needs F-2 (labels that
  contradict the source).
- No source is confirmed as `Verified` by this record. After the corrections, a
  further independent review of the corrected head is needed; it may be limited
  to the changed surfaces of P-2025-13 and P-2026-09 if nothing else changes.
