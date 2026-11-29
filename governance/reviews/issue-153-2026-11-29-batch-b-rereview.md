# Issue #153 phase 1, Batch B — repeat independent review of the correction-round-1 head

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-batch-b`, head `0132044921d742d94deda40ac7746172e219ff28`,
base `origin/main` `e1cff0db7616068b53e948dc7a973799ba8e3d6a` (`git ls-remote origin refs/heads/main`
returned this commit at review time; the head contains it and is 0 commits behind).

**Scope of this record.** The delta `git diff 37153f9 0132044`, checked against every
numbered correction in [part 1](issue-153-2026-11-29-batch-b-review-part-1.md)
(corrections 1 to 9, 4a and the shared notes) and
[part 2](issue-153-2026-11-29-batch-b-review-part-2.md) (corrections 1 to 14). The
content of the 13 briefs that did not change between `37153f9` and `0132044` was
reviewed in the two parts and is not reviewed again here.

This is a pre-merge candidate review. It does not state that anything is merged or
canonical. Adding this record makes Repository Intelligence stale until it is
rebuilt in the record-only commit.

## Independent review

- **Primary agent or reviewer:** Claude Opus 5.5, named as co-author of commits `ee730e9`, `a6317e4`, `37153f9` and `0132044`.
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change or the corrections.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, which is also named in the author's commit trailers and in the two part records. The model differs from the author's. The two parts were written by the same model as this reviewer in other contexts; this reviewer did not see those contexts.
- **Access to the author's notes or session:** None. Inputs: (1) the launching brief, which named the head, the delta, the checks to run and the points to examine (P-2026-14 completeness, P-2026-12 "authored PRs", pointer-only changes, scope, shared records, the "verification-proposal commit" wording); (2) the two committed part records; (3) the committed implementation record, "Correction round 1"; (4) the Batch A repeat-review record, read for precedent. Every finding rests on originals opened and commands run by this reviewer.
- **Flow reviewed:** Flow A — Add source, for the 13 Batch B sources; delta review of the corrections.
- **Materials independently checked:** every hunk of `git diff 37153f9 0132044` (22 files); the same-PR rule in `governance/status-model.md`; the corrected briefs' changed passages in their surrounding text; the P-2026-12 brief in full for the outcome label; registry, bibliography, changelog, handoff and work-record deltas.
- **Originals opened by the reviewer (exact version and location; unopened originals):** see [Originals opened](#originals-opened). Unopened in this repeat review: the originals of P-2026-08, P-2026-10, P-2026-11 and P-2026-15 (no content change; confirmed against originals in the parts); every figure as an image; the final 11,188 characters of the P-2026-14 PDF conversion and the final 15,621 characters of the P-2023-03 HTML conversion (the passages needed were in the part read); all abstract pages (no citation field changed).
- **Numbers recomputed (script or method; where not possible, why):** by Python script, see [Numbers recomputed](#numbers-recomputed). No model estimate can be re-run (no microdata).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for every card row that changed (P-2023-03 ALT-5; P-2025-13 ALT-1, HUM-1; P-2026-07 TST-2; P-2026-09 H0-B; P-2026-12 REV-1, H0-A, H0-B, ALT-5; P-2026-13 REV-2, ALT-6b; P-2026-14 HUM-1, COD-1; P-2026-16 REV-1). The only changed direction is P-2026-14 COD-1, `Supports (weak, bounded)` to `Context`, as part 2 required.
- **Outcome:** `Confirmed`
- **Discrepancies found:** None that is material. Seven observations, none blocking, under [Observations](#observations).
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None. The maintainer may note observation 1 (stale "Current state" wording) and observation 2 (one limitation line in P-2023-03), neither of which this reviewer judges to affect the state.
- **Review date:** 2026-11-29.

## What the outcome covers

`Confirmed` applies to the exact head `0132044`, with the proposed state it
carries: `Reviewed brief` / `Verified` / `Last verified` 2026-11-29 for all 13
sources, brief front matter `independent_review = "Confirmed"`.

Coverage of the full change `origin/main..0132044`:

- The two parts reviewed the whole content of all 13 briefs and their registry,
  index and bibliography rows at `37153f9` against the originals. They found four
  sources without discrepancy and listed 9 + 1 (part 1) and 14 (part 2) corrections
  for the other nine.
- This record confirms that every one of those corrections is made in `0132044`,
  that the new text, quotes and numbers match the originals, and that the delta
  contains nothing else.
- Together, the three records cover `origin/main..0132044` for each of the 13
  sources. This reviewer did not re-read the unchanged brief text against the
  originals and relies on the parts for it; that reliance is the stated basis of
  the delta-only repeat that both parts allowed.

| Source | Position |
| --- | --- |
| P-2023-03 (Kazemitabaar et al.) | Confirmed. Corrections 1 to 3 made and exact. Observation 2. |
| P-2025-13 (Chen et al.) | Confirmed. Corrections 4 and 4a made and exact. |
| P-2025-14 (Stray et al.) | Confirmed. Corrections 5 and 6 made and exact. |
| P-2026-07 (Du et al.) | Confirmed. Correction 7 made; ranges recomputed from Table 2. |
| P-2026-08 (Crupi et al.) | Confirmed. Pointer and status lines only. |
| P-2026-09 (Armesto and Kolb) | Confirmed. Corrections 8 and 9 made; counts recomputed. Observation 5. |
| P-2026-10 (Gardella et al.) | Confirmed. Pointer and status lines only. |
| P-2026-11 (Singh et al.) | Confirmed. Pointer and status lines only. |
| P-2026-12 (He et al.) | Confirmed. Corrections 1 to 4 made and exact; "authored PRs" applied throughout. |
| P-2026-13 (Kaufman et al.) | Confirmed. Corrections 9 and 10 made and exact. |
| P-2026-14 (Balepur et al.) | Confirmed. Corrections 5 to 8 made; Appendix A values exact; figure-only limit stated. Observations 3 and 4. |
| P-2026-15 (Bergh et al.) | Confirmed. Pointer and status lines only. |
| P-2026-16 (Linux Foundation) | Confirmed. Corrections 11 to 13 made and exact. |

`Last verified` 2026-11-29 stands: the confirming review is dated 2026-11-29, the
date the head carries, and the head was up to date with `main` when confirmed.
The state takes effect only under the remaining same-PR conditions: a record-only
commit (this record, the work record's `independent_review` value, Repository
Intelligence), a recheck that `git diff --name-only 0132044 HEAD` lists nothing
else, all gates passing on the final head, and a merge commit.

## Originals opened

Same access route and limit as the parts: WebFetch only (page or PDF converted to
text and answered by a helper model that quotes at most about 125 characters at a
time). "Exact" below means an exact-string or exact-number question against that
conversion, with long sentences returned in consecutive pieces; it is not a byte
comparison. No figure was seen as an image.

| Source | Version and location opened | Result for the corrected text |
| --- | --- | --- |
| P-2023-03 | arxiv.org/html/2302.07427v2, characters 0–100,000, two passes | Abstract: "learners with higher Scratch pre-test scores performed significantly better on retention post-tests," then "if they had prior access to Codex." §5.3: group sizes 16 / 17 / 18 / 18; "performed significantly better than the Baseline-High group" … "on multiple measures during the retention post-tests"; "had nearly similar performance levels" … "except on authoring tasks during the training phase". §4.4: "two independent researchers graded each submitted solution"; "fully agreed on 79% of the submissions"; no statement of blinding in §4.4. §4.1: experimenters are the first three authors. Immediate loops 50.2% / 33.8%, t(58) = 2.08, p = .041, "did not reach statistical significance"; retention loops 40.6% / 24.7%, t(58) = 2.09, p = .04; arrays 30.9% / 16.7%, t(39) = 2.02, p = .047; "neither of these differences reached statistical significance"; modification errors 0.81 / 0.57, p = .229, "slightly higher". §5 opening: a Bonferroni-adjusted alpha for analyses at the topic level (five topics; Figure 7 caption: α = 0.05/5 = 0.01), which supports the brief's "topic-level α .01". All exact. |
| P-2025-13 | arxiv.org/html/2507.08149v2 | Figure 4 caption: "user effort spent to build a correct solution" "(i.e., excluding incomplete or incorrect solutions)." §5.1: "OpenHands is perceived as being significantly more competent than other human programmers" (F1; p = 0.002); "study participants would still often prefer to use GitHub Copilot" (F2; p = 0.04). Table 3 F2 "… OpenHands over Github Copilot"; Appendix C.2 "… Github Copilot over OpenHands". 25.1 min (SE 6.22), 12.5 min (SE 2.8), p = 0.01. All exact. |
| P-2025-14 | arxiv.org/html/2509.20353v2 | "compared to non-users' 80 additions and 40 deletions"; "showed a small decline in both additions ( 70) and deletions ( 30)" with a blank where a symbol was dropped; "(thus a roughly flat net change)". Quality sentence and the next sentence ("The structural metrics (e.g., function complexity, average module size) remained virtually unchanged" "and showed no significant differences between users and non-users."). §3 describes repository lists, PyDriller commit data, insertions and deletions and weekly aggregates; no structural metric, value or test anywhere. All exact. |
| P-2026-07 | arxiv.org/html/2601.18844v1, characters 0–100,000 | Table 2 in full. LLM4SA: FPR_R 0.84 / 0.89 / 0.96 / 0.92, recall 0.84 / 0.72 / 0.65 / 0.86. LLM4PFA: FPR_R 0.98 / 0.94 / 0.98 / 0.95, recall 0.75 / 0.88 / 0.79 / 0.86. Abstract: "hybrid techniques of LLM and static analysis eliminate 94–98% of false positives with high recall". §5.1.1: "recall remains below the enterprise-expected threshold of 90%". |
| P-2026-09 | arxiv.org/html/2603.20028v1 | Tables 6–8: tasks 400 / 2,500 / 300 (traditional) and 800 / 4,500 / 550 (V1–V4); validation issues 35 / 200 / 22, 80 / 380 / 45, 76 / 360 / 42, 40 / 180 / 25, 20 / 90 / 12. Table 3 loads 8.03 / 8.63 / 8.17 / 4.19 / 2.09. "The benchmark was compiled retrospectively from engineering records and practitioner recall."; "The versions are not independent replications."; "did not contain a cell-level provenance matrix". Table 2 gives traditional durations (10.0, 20.0, 6.0 weeks) with no statement of how they were obtained. The paper nowhere says a program was delivered by a traditional team or re-executed per version. |
| P-2026-12 | arxiv.org/html/2607.01904v3, two passes | §III-C: "the number of PRs authored by developer i in month t". Footnote 3: "The mandate's metric is *merged* PRs." "We count *authored* PRs because whether a PR merges also depends on its reviewers." Footnote 6: every quoted piece exact (2.31×; +0.354 to +0.347; 91% to 85%). Table I: all six rows as in the brief, including Merge Rate +0.006 / −0.013\*. Abstract: "extra working days account for at most one-fifth of the throughput increase". §IV-A: the three working-day sentences exact. §IV-C: "The merge rate stayed essentially flat (Figure 8), so the added volume shipped rather than remaining open."; "The merge rate says little about quality, however, since once review becomes lenient or automated, the gate itself has changed." Table IV P(merged) +0.006 (unmarked) / +0.011 (p < 0.10). Table VII: +0.354, +0.201, +0.369, +0.162 (ns), +0.132 (p < 0.10). §V-C: "(+0.13 to +0.35 across estimators, Suppl. D-D)". The 1.46× model is not re-estimated on merged PRs; 2.31× is a raw ratio. §III-B: "196,212 non-bot PRs across 364 active repositories". |
| P-2026-13 | arxiv.org/html/2607.08885v1 | OR 0.58, p = 0.037, against exact comments. "Anecdotally, participants were also slightly less accurate with under-specified comments than with no comment at all" (54.3% versus 62.7%, no test). Confidence 4.25 versus 3.99, p = 0.005, against no comment. Response time p = 0.022; 94.3 / 114.5 / 111.8 / 109.6 / 105.3 s; "Participants took the longest time to respond when looking at exact comments" (§6.2). Implications OR 0.69, p = 0.05; element-property OR 0.66, p = 0.07; "were associated with decreased performance". Type checks OR 2.10; arithmetic equalities OR 2.07. |
| P-2026-14 | arxiv.org/pdf/2607.26375v1, characters 0–100,000, two passes; arxiv.org/html/2607.26375v1, characters 0–100,000 | PDF Appendix A — Table 7: all seven rows, agent and chatbot means, Δ, p and d as in the brief (this conversion also needed rows matched by position; each agent − chatbot difference equals the printed Δ within 0.001). Figure 9 panel (b): 0.065 (SE 0.127, p = .608); 0.177 (p = .006); −0.204 (p = .003); −0.027 (p = .810); 0.038 (SE 0.103, p = .712). Panel (a) has no values in the text. Tables 5 and 6: every value in the brief; number-of-functions column and Table 6 entropy not recoverable, as the brief says. Table 8: 0.327 and 0.203, p < .001. HTML — Table 3: all ten rows as in the brief. Captions of Figures 1, 4, 5 and 6: every quoted piece exact. §3.5 prompt counts 5.8 ± 0.4 / 11.6 ± 2.5 and 6.8 ± 0.9 / 4.7 ± 0.6. §5: "Our sample size (n=27) matches Shen and Tamkin (2026) but is still moderate, so all analyses are exploratory." §4.1 and §4.3 quotes exact. The paper states no per-condition count and no overall group mean for comprehension, initial accuracy, time or extension outside the figures. |
| P-2026-16 | linuxfoundation.org/research/oss-development-gen-ai-era-2026 (report page); the PDF linked from it, two passes | p. 9: legend "Increased review time" / "Reduced review time"; "large projects see a markedly higher increased-review share (64%) than small (46%) or medium (55%) projects"; the solo-maintainer and lead/co-maintainer sentences exact, the latter ending "(Figure 1)."; no all-maintainers or reduced-time share in any sentence; the same 14 loose chart numbers. p. 6: "Maintainers specifically benefit from highly efficient technical discussions and proposal reviews" … "saving between 25% and 40% of their time"; "64% of maintainers on these projects report extended review periods". p. 24 (n = 96): the four by-role strings exact. p. 25: "Generative AI saves time most reliably for low [79% save time] and moderate [83% save time] complexity tasks (Figure 21)", square brackets as printed. Figure 8: seven row labels; only barrier to entry and community trust have values in sentences. |

## Numbers recomputed

Reviewer script `/tmp/rr153/n.py` (not committed; run with `python3 -I` from a
scratch directory; inputs are the values read from the originals above).

| Quantity | Inputs | Recomputed | Brief or registry |
| --- | --- | --- | --- |
| Armesto task totals | 400 + 2,500 + 300; 800 + 4,500 + 550 | 3,200; 5,850; +82.8% | same; "rises by 83%" |
| Armesto validation issues | sums of Tables 6–8 | 257 / 505 / 478 / 245 / 122 | same |
| Armesto absolute change from baseline | x / 257 − 1 | +96.5% / +86.0% / −4.7% / −52.5% | same |
| Armesto per-100-task change | from printed loads 8.03 … 2.09 | +7.5% / +1.7% / −47.8% / −74.0% | same (observation 5) |
| Armesto loads | 257 / 32.00; 122 / 58.50 | 8.03; 2.09 | same |
| Du LLM4PFA range | Table 2, four models | FPR_R 0.94–0.98; recall 0.75–0.88 | same |
| Du LLM4SA range | Table 2, four models | FPR_R 0.84–0.96; recall 0.65–0.86 | same |
| Du both hybrid techniques | union | FPR_R 0.84–0.98; recall 0.65–0.88 | same (brief and registry) |
| He footnote 6 | +0.354 versus +0.347; 91% → 85% | difference 0.007; exp(0.347) − 1 = 41.5% against 42.5% | "nearly unchanged": holds |
| He main estimate and ratio | exp(0.38); 44.3 / 21.2 | 1.462; 2.09 | 1.46×; 2.09× |
| He active days | 15.2 − 14.1 | 1.1 | "about one active day" |
| He range note | Table VII maximum against +0.35 | +0.369 > +0.35 | "lies outside that quoted range" |
| Balepur Table 7 Δ | agent − chatbot, seven rows | −0.092, −0.367, −0.230, −0.009, −0.204, −0.128, −0.309 | printed −0.093, −0.367, −0.230, −0.009, −0.203, −0.127, −0.309; the brief states the three rounding differences |
| Balepur Figure 9 | 0.065 + 0.177 − 0.204; 0.177 − 0.204 | 0.038; −0.027 | same |
| Balepur Table 5 lines | 124.89 / 83.08 | 1.50 | 1.50 |
| Kaufman | 62.7 − 54.3; 114.5 − 94.3 | 8.4 points; 20.2 s | consistent with the text |
| Kazemitabaar | 0.05 / 5 | 0.01 | "topic-level α .01" |
| Stray non-users | 80 − 40; 70 − 30 | 40; 40 | "roughly flat net change" |
| Chen | 60 − 25 | 35 points | same |

Not reproducible: every test statistic and model estimate; the P-2026-14 Figure 4
means (figure-only); the P-2026-16 chart-only shares.

## Per-correction findings

### Part 1

| No. | Delta | Verdict |
| --- | --- | --- |
| 1 | P-2023-03 "Prior competency" bullet: the abstract quote is completed in two parts, §5.3 comparison and all four subgroup sizes named, "exploratory", Figure 10 statistics marked not read. | Made as required. Exact. |
| 2 | P-2023-03 ALT-5 row: "grading by the first authors" replaced by the §4.4 wording, 79% agreement, graders not named, blinding of correctness grading not stated in §4.4; experimenter assistance attributed to the first three authors. | Made as required. Exact. See observation 2. |
| 3 | P-2023-03 findings: immediate loops, retention loops and arrays, retention modification errors added with means, t and p. The author departs from the part's wording by recording the paper's own "did not reach statistical significance" for the retention subtopics. | Made as required. The departure is right: the paper says so, and its §5 opening gives the topic-level adjusted alpha. |
| 4 | P-2025-13: new §5.1 / Table 3 bullet, the reversed F2 wording (Table 3 against Appendix C.2), repository interpretation and HUM-1 rationale. | Made as required. Exact. Direction unchanged. |
| 4a | P-2025-13: Figure 4 caption quoted; effort bullet, derived calculations, interpretation and ALT-1 row now conditional on correct solutions; registry row "cut user effort on correct solutions". | Made as required. Exact. |
| 5 | P-2025-14: bullet retitled "stated, not measured in the text", next sentence quoted, absence of method, values and tests stated, "not a measured null"; "does not establish" extended. | Made as required. Matches the original. |
| 6 | P-2025-14: non-users' 80 / 40 before and about 70 / 30 after, with the lost symbol stated. | Made as required. Exact. |
| 7 | P-2026-07 TST-2 row and registry row: 94–98% and 0.75–0.88 attributed to LLM4PFA; both-technique ranges given; abstract wording kept as the source's. | Made as required. Ranges recomputed. |
| 8 | P-2026-09 design paragraph, limitations and H0-B row: provenance of the cells stated as unstated; "not 15 observed deliveries"; H0-B keeps `Supports (weak, descriptive)` and says the baseline's provenance is unstated. | Made as required. Part 1 allowed the direction to stay on that condition; the row now also carries the absolute counts. Acceptable. |
| 9 | P-2026-09 findings and derived calculations: task totals, absolute validation issues, absolute and per-100-task changes. | Made as required. Recomputed. |
| Shared | `CHANGELOG.md` bullet reworded; review-record pointer fixed in all 13 briefs and in the implementation record; RI rebuilt. | Made. See [Shared files](#shared-files). |

### Part 2

| No. | Delta | Verdict |
| --- | --- | --- |
| 1 | P-2026-12: (a) outcome defined as authored PRs with §III-C and footnote 3, mandate metric named, 196,212 as all non-bot PRs; (b) new footnote 6 bullet; (c) interpretation rewritten, the "passed through the review gate" sentence deleted; (d) H0-A and (e) H0-B rationales rewritten; (f) registry row "1.46× authored PRs with AI adoption (main estimate)". | Made as required. Exact. See "P-2026-12" below. |
| 2 | P-2026-12: working-days bullet (abstract and three §IV-A sentences); four Table I rows with both columns. | Made as required. Exact. |
| 3 | P-2026-12 REV-1 row: the two merge results kept apart; "essentially flat" and "says little about quality" both cited. | Made as required. Exact. Direction unchanged. |
| 4 | P-2026-12: +0.369 noted as outside the quoted range, in the throughput bullet and the ALT-5 row. | Made as required. |
| 5 | P-2026-14: PDF Appendix A read and recorded (Table 7, Figure 9, Tables 5, 6 and 8); access paragraph, extension bullet, derived calculations and interpretation rewritten; unread items listed; rule against using a Figure 4 magnitude added; implementation record D27 row and "Not reproducible" line updated. | Made as required. Every value exact. See "P-2026-14" below. |
| 6 | P-2026-14 COD-1: `Context`, with the required reason. | Made as required. |
| 7 | P-2026-14: Figure 5 and 6 captions, all ten Table 3 rows, prompt counts, the §5 "n=27" scope, limitations line; HUM-1 rationale adds the ownership row. | Made as required. Exact. The brief says the link from n = 27 to the agent group is by implication and not stated, which is correct. |
| 8 | Registry: "main-outcome group means are figure-only and not read"; bibliography note aligned. | Made as required. See observation 3. |
| 9 | P-2026-13: comparators separated in the findings bullet, interpretation, REV-2 and ALT-6b rows; registry "less accurate than exact ones". | Made as required. Exact. |
| 10 | P-2026-13: response-time bullet and ALT-6b rationale; the two less favourable exploratory patterns added. | Made as required. Exact. |
| 11 | P-2026-16: "52% of maintainers overall" removed from the review-time bullet and the REV-1 row; REV-1 rests on 64%, 55%, 46%. | Made as required. The remaining "52%" strings in the brief are the code-authoring time reduction and an attribution share, both in the text. |
| 12 | P-2026-16: "Reduced review time" category, chart-only shares named as not recorded, solo-maintainer and lead/co-maintainer sentences, in the findings and the REV-1 row. Registry row unchanged. | Made as required. Leaving the registry row unchanged is within the correction; "maintainer reports of longer review" is still supported by the three text values. |
| 13 | P-2026-16: executive-summary sentence, by-role reductions, 79% and 83%, the five chart-only Figure 8 rows; heading changed. The brief adds that the 40% upper end is not traced to a printed value. | Made as required. Exact; the added caution is correct. |
| 14 | All 13 briefs: "Review records" lines name both parts, the part that holds the source, the correction round and this record's path; "Proposed outcome" line names the corrected head. | Made as required. Each brief names the right part. |

### P-2026-12: is "authored PRs" applied everywhere?

Yes. `grep -n -i merge` over the brief returns only: the mandate's own metric
(merged PRs per engineer, correct), footnotes 3 and 6, the merged-PR re-estimate,
the merge-rate rows and P(merged). No sentence now calls 21.2 → 44.3, 2.09×,
+0.354, +0.38 or 1.46× a merged-PR result. The registry row and the generated RI
entry say "authored PRs". `REFERENCES.md`, `evidence/primary/README.md`,
`CHANGELOG.md`, `governance/memory.md` and the implementation record's earlier
sections never used "merged PRs" for this source. The H0-A rationale ("the count
largely survives the merge gate") is supported by footnote 6 and is bounded by the
statement that the 1.46× model was not re-estimated.

### P-2026-14: complete enough for `Reviewed brief` / `Verified`?

Yes. Part 2 set the test: the appendix read, the tabulated results recorded, and a
plain statement of what is and is not read. At `0132044` the brief records every
value the text, captions and tables print (Tables 1–3 and 5–8, the Figure 9 path
effects, the caption bounds p < 0.002 and d > 0.80), states that the Figure 4 means
and intervals for background ability, initial accuracy, time and extension
accuracy are figure-only and not read, lists the other unread cells, and forbids
repository use of a Figure 4 magnitude until the figure is read. The registry row
and bibliography note carry the same limit. The only repository use is a
bibliography line. The evidence-review playbook requires numbers and uncertainty
where the source gives them in a readable form and the limits stated; that is
met. The limit is real and should stay visible: this source's headline effect
sizes are known here only as caption bounds and appendix sub-scores.

## Nothing else changed

`git diff --name-only 37153f9 0132044` lists 22 files. Every hunk was read.

- Thirteen briefs. Nine carry the corrections above plus the pointer lines. Four —
  P-2026-08, P-2026-10, P-2026-11 and P-2026-15, the sources the parts found
  without discrepancy — change only in the "Proposed outcome", "Review records" and
  "Review date" lines of the "Independent review" section. (The launching brief
  spoke of six clean sources; the parts list four, and the delta agrees with the
  parts.)
- `evidence/SOURCES.md`: five rows reworded (P-2025-13, P-2026-07, P-2026-12,
  P-2026-13, P-2026-14). No state, date, link or `Current use` cell changed.
- `REFERENCES.md`: one note (P-2026-14).
- `CHANGELOG.md`, `governance/memory.md`, the work record (comment lines only; the
  value stays `Corrections required`), the implementation record, the two part
  records (added), `governance/repository-intelligence/agent-context.json`
  (digests, two new entries, the five reworded registry strings).
- No brief front matter changed. `evidence/primary/README.md` is unchanged.
- `git diff 37153f9 0132044 -- report protocols README.md TERMINOLOGY_AND_ATTRIBUTION.md GLOSSARY.md DOCTRINE.md tools tests .github`
  is empty, and so is `git diff origin/main 0132044` over `report`, `protocols`,
  `README.md`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`.

The two part records were untracked before `0132044`, so "added unchanged" in the
implementation record cannot be checked against an earlier commit. Their content
is consistent with the corrections applied.

## Shared files

- `CHANGELOG.md`: accurate. "Nine briefs", "five registry rows' wording", "one bibliography note" and "every brief's review-record pointer" match the delta. The reworded first bullet no longer claims every summary result without limit.
- `governance/memory.md`: accurate at `0132044` (first review `Corrections required`, round 1 applied, repeat review pending, this record's path named).
- Work record: `independent_review = "Corrections required"`, with a comment that the value is now also the first reviewer's outcome. Accurate. It must be set to `Confirmed` only in the record-only commit.
- Implementation record, "Correction round 1": each row describes its delta correctly. The checks table matches the results below.

## Checks run

At head `0132044`, with `PYTHONDONTWRITEBYTECODE=1`, before this record was added.
`git status --short` was empty before and after the checks. Tracked bytecode: 0.

| Check | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `PYTHONPATH=. python3 tools/evidence_transition_gate.py --policy-root . --candidate-root . --repo . --base origin/main` | Evidence-state transitions passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Context is fresh (stale once this record is added) |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Failed with one issue, the expected one: Verified transition for the 13 IDs requires work record `independent_review = "Confirmed"` |
| `git ls-remote origin refs/heads/main` | `e1cff0d`; the head contains it |

A passing check does not establish review or verification.

## Corrections required

None.

## Observations

Not blocking. None changes a state, a date, a direction or a number.

1. **"Current state" paragraphs, all 13 briefs.** Each still says the state is
   proposed "in this verification-proposal commit (implementation record item
   F-1)" and that "**No independent review has taken place yet**". At `0132044`
   both are out of date: the head is the correction-round-1 commit, and a first
   review took place and returned `Corrections required`. The same file's
   "Independent review" section says so correctly, and so do the implementation
   record, the changelog and the handoff. The paragraph is therefore stale and
   inconsistent with the section below it, but it does not overstate anything: it
   understates the review history and still calls the state a proposal. The eight
   Batch A briefs merged in `e1cff0d` carry the same paragraph after their own
   correction round, and under the same-PR rule a brief cannot be edited after the
   confirming review, so every same-PR brief keeps pre-review wording after merge.
   This reviewer judges it not misleading as to the evidence or the state. A
   later flow that reopens these briefs should replace the paragraph with a dated
   history line.
2. **P-2023-03, ALT-5 row.** "§4.4 does not state that correctness grading was
   blind to condition" is true of §4.4. The paper does say, in §4.1.2 and the
   Figure 5 caption, that the grading dashboard used by the researchers during
   training "did not display any information that would reveal the identity of
   learners or their group". It does not say that the two independent researchers
   of §4.4 used that dashboard or graded the post-tests blind. The row is accurate
   as scoped; a later edit could add the §4.1.2 sentence so that the limit is not
   read as wider than it is. Part 1 asked for the present wording.
3. **P-2026-14, registry key-finding cell.** "extension with chatbot not better
   after adjustment" was not in part 2's correction 8 and is unchanged. It is
   defensible (the Figure 1 caption says the advantage "reverses when controlling
   for initial task accuracy"; the direct effect is 0.065, p = .608), but the brief
   now uses the more exact "similar accuracy" (total effect 0.038, p = .712). The
   two could be aligned when the row is next edited.
4. **P-2026-14, source-internal points not in the brief.** Appendix A.11's prose
   says agent users write code "with less comments", while the Table 5 and 6
   captions say "more comments" and the tables print 0.13 versus 0.07 and 0.12
   versus 0.07; the brief gives the table values, which is the right choice.
   Appendix A.9.2 says "the same trend across file types" although CSS is
   p = 0.061; the brief marks CSS as not significant. Appendix A.5 words the path
   result as offsetting pathways "yielding a non-significant total effect", which
   agrees with the brief's reading.
5. **P-2026-09.** The per-100-task change for V3 is −47.8% from the printed loads
   (4.19 / 8.03) and −47.9% from the unrounded counts. The brief's −47.8% is
   right for the printed values.
6. **P-2026-12.** Table IV's pooled P(merged) +0.006 carries no significance mark;
   only the post-mandate +0.011 is p < 0.10. The brief's "+0.006 / +0.011
   (p < 0.10)" reads correctly if the parenthesis is attached to the second value,
   as in the paper. The paper does not say in words that the 196,212 PRs include
   unmerged ones; the brief's statement follows from the 91% and 85% merge rates.
7. **Access.** As in the parts and the author's record: no original was
   byte-compared and no figure was seen. A browser or download route would settle
   the P-2026-14 Figure 4 means and the P-2026-16 Figure 1 shares directly.

## After this record

The author adds the record-only commit: this record, the work record's
`independent_review = "Confirmed"`, and regenerated Repository Intelligence;
nothing else. Then every required check is rerun on the final head, including the
Repository Gate, which must pass there, and `git diff --name-only 0132044 HEAD` is
recorded. If any other file changes, or `main` moves and the branch is updated,
this confirmation no longer applies and the review is repeated.
