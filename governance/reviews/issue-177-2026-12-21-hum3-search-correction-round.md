# Issue #177 (HUM-3, AC-4): Flow E correction round, scout report

## Declaration
- Issue #177, AC-4; plan #143. Role: evidence-scout. Flow E correction round after Independent Search Review 1 returned `Corrections required`.
- Model: claude-opus-5-5.
- Branch read: issue-177-flow-e-search. Nothing in the repository was edited, committed or pushed. No GitHub comments were made. No source use or state was changed. Discovery is not acceptance.
- Output is only under /tmp/s177/corr/.

## Reading
Read in full: AGENTS.md, DOCTRINE.md, GLOSSARY.md, governance/evidence-discovery.md, governance/independent-review.md, evidence/README.md, evidence/SOURCES.md (in two pages), .claude/agents/evidence-scout.md, skills evidence-scout and competing-hypotheses, research/hypotheses/HUM-3/card.md, the strategy, the discovery report, and review parts A and B. Nothing mandatory was read only in part. The existing candidate IDs and titles (H01–H42, F07, F11, F12, F13, F16) were checked by script to avoid duplicates.

## Task 1: named records H43–H48
I opened every original and saved each in its own directory under dl/. The channel for each reads as required. My proposed routing for all six is Accept for Flow A, and the per-record rule is stated in each record.
- H43 (arXiv 2605.30208, RADAR, Meta). Meta evaluates its own system.
- H44 (ESEM 2026.93, Meta CodeCompose, about two months in spring 2025). Meta evaluates its own system.
- H45 (arXiv 2609.06213). A companion to H03: two authors overlap, so it is not independent. The dependence is recorded in `underlying_study` and `replication`.
- H46 (arXiv 2607.29516, ARCTIC).
- H47 (arXiv 2607.24601, Gao et al.).
- H48 (Tier B, Bosu, Greiler and Bird, MSR 2015). Opened through the Microsoft-hosted PDF. It bears only on the pre-AI baseline of part 2 and on ALT-1.

## Differences from the reviewers' descriptions
- H43: The version read is v2 (12 June 2026); review A gave only the v1 date. The "knowledge transfer network analysis" is only mentioned in Discussion §5.5, with no method or result shown. The 35% and "over 330%" figures come from an unspecified "difference in differences style comparison", and the "over 330%" reduction cannot be interpreted as stated. The 24-hour review share appears in a figure only. Footnote 2: no production incident was "deemed to have been detected by a human reviewer". The RADAR versus non-RADAR comparison sets selected eligible diffs against all others.
- H44: Review time here is elapsed waiting time. The introduction says centrality raises review time, but no significant interaction supports this. About 52% of diffs contain AI code; about 8% of landed bytes are from AI.
- H45: The authors are Yu, Liu and Danping Zhang, and the paper does not cite H03 by title. Its approval figures (30.5% to 36.6%) are close to H03's (30.1% to 36.8%). Mean comment length is flat (17.6 to 17.5 words).
- H46: The numbers match review B. However, the revert rate (0.33% against 0.17%) has no test and no denominator. The drift study sampled 247 pairs, leaving 193, split n = 94 against 99.
- H47: The reviewed code is human-written (TheAlgorithms/Python, under 55 changed lines). The AI recommendation always matched the real PR outcome, so agreement equals accuracy. Review A proposed Context only; I propose Accept, because the study measures trust and checking behaviour on the receiving side. This is a disagreement for the steward to settle.
- H48: The trend against file count is shown in Figure 8 only, with no statistical test. F16 shares the author Greiler and reports similar figures but does not cite this paper.

## Task 2: extra search (Q52–Q79, 28 queries)
- (a) Nine industrial-wording queries for families 1 and 5 (Q52–Q60).
- (b) Five second-channel scans (Q61–Q65): the ESEM 2026 listing of 96 titles on drops.dagstuhl.de, and four arXiv listing searches.
- (c) Four extended-mode queries, one for each handoff (Q66–Q69). The requirements and design queries found only Context-only items. The review-to-test and operation queries found only vendor or press material, and nothing qualified.
- (d) Remedy 2: Q70–Q72. Remedy 5: Q73–Q78. Q79 was a copy search for H48.

Five new records, H49–H53, all with proposed routing Accept for Flow A. One of them (H53) is Tier B.
- H49 (arXiv 2507.13499, MetaMateCR, Meta; randomised trials). A vendor evaluating its own tool. Table 4 gives TimeSpent +6.7% (p ≪ .001), but the text gives 5.5% (p = .029). With patches collapsed for reviewers, the change is not significant.
- H50 (arXiv 2601.22832, JiT catching tests, Meta). The 70% reduction is the triage team's load, not reviewer effort. 8 of 41 reach-outs were confirmed. Bears on remedy 2.
- H51 (arXiv 2606.18168, oracle signals, AITest 2026). Review effort is 2.4× higher for PRs with strong oracles, and 1.7×–2.5× within size buckets. Bears on remedy 2.
- H52 (arXiv 2405.13565, Google AutoCommenter). A vendor evaluating its own tool. In the A/B test, the change in review duration and active time was not statistically significant, and no magnitudes are reported. This is not evidence of no effect.
- H53 (Tier B, arXiv 1903.10893, PSP in Denmark). Bears on remedy 5 in non-AI review only. 10% of effort caught 27% of defects; the abstract says "almost one third". Table 3 is garbled in the text extraction.

The queries.json notes list the works I opened and judged Context only. They also list the works the reviews had already judged, which I did not record again.

## Originals not opened
- The proxy refused six hosts with HTTP 403. Each was tried once and not worked around: core.ac.uk, www.uber.com, devblogs.microsoft.com, conf.researchr.org, idm.fing.edu.uy and www.mdpi.com.
- Held for access: the PSP paper "Quality is free: personal reviews improve quality at no cost". I found no other legitimate copy. Request: the maintainer obtains a copy through a library or the author, so that its personal-review yield against effort can be checked.
- Several leads were screened at title or snippet level and not opened (listed in the queries.json notes). They are not candidates.

## Limits
- The results lean heavily on arXiv. Industrial blogs were mostly refused by the proxy.
- Many of the Tier A records are vendors evaluating their own tools (Meta, Google).
- I used five of the eight allowed new records, including one of the two allowed Tier B records. Tier B in this round is H48 (Task 1) plus H53.
- The extended handoff queries found no qualifying work. This reflects these queries only, not the absence of such work.
- No verdicts are given. Routing is proposed for the steward.
