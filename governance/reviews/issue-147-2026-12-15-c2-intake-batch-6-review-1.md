# Issue #147, C2 intake batch 6: independent review 1

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent and had no access to the author's working notes or scripts. Disclosure: the attribution line in this environment carries the same session URL (`session_01K7YjB1KYFN27bYPXvtxJa3`) as the `Claude-Session` trailer of commit 86673e5. I am a different model from the author (Claude Fable 5.2) and ran in a separate context, but I was launched from the same parent session.
- **Date:** 2026-12-15.
- **Commit reviewed:** `86673e5` on base `5df87e7`, in the worktree `/tmp/review147m`.
- **Flow reviewed:** Flow A (Add source) for P-2026-23 (K23) and P-2025-18 (K24).
- **Review round:** 1.
- **Rules read:**
  - `AGENTS.md` (independent review and state sections).
  - `governance/independent-review.md` and `governance/evidence-review.md`.
  - The source strength rubric in `governance/hypothesis-evaluation.md`.
  - The independent review record template in `governance/templates.md`.
  - The cards INT-1/INT-2, REQ-1, ALT-1, ALT-3, ALT-4 and ALT-5 in `report/appendices/mechanism-hypotheses.md`.
  - Register entries K22, K23 and K24.
  - The batch 5 review 1 record, for shape and for the conflict-of-interest precedent (its M3).
  - The batch 6 implementation record and work record.
- **Originals opened by the reviewer:**
  - **K23:** `/tmp/src/2605.10291/`. I read paper.pdf (40 pages, sha256 prefix `2ee28eb917213e7e`, v1) in full from `flow.txt`: sections 1 to 7, Appendices A, B and C, and Tables A1 to A7. I used `paper.txt` (layout mode) to place the Figure 4 coefficients in their panels. From `abs.html`, only [v1] is listed, submitted 11 May 2026.
  - **K24:** `/tmp/src/2509.10652/`. I read paper.pdf (25 pages, sha256 prefix `833ad21daf0644f8`, v3) in full from `flow.txt`, including section 2 and the positionality statement. The reference list was skimmed only. From `abs.html`: v1 is dated 12 Sep 2025, v2 6 Feb 2026 and v3 1 May 2026. No ancillary files or comments are listed.
- **Recomputed by script** (`python3 -I`, scripts in `/tmp/rv3/`):
  - **Quotations.** Every quotation in both briefs was checked with a whitespace- and quote-normalised substring check (`/tmp/rv3/q.py`, `/tmp/rv3/chk.py`) against `flow.txt`. All are verbatim. I checked each locator by hand.
  - **K23 numbers:**
    - 41,169/29,326 = 1.404.
    - exp(0.621) − 1 = 0.861 and exp(0.264) − 1 = 0.302.
    - Table A1 × 32 months: 53,265 + 106,878 = 160,143. Team shares 20.8% and 16.2%.
    - Table A6 "All": 22,405 + 58,353 = 80,758.
    - Table A7 sums: 6,461 and 6,703. Solo shares 3,171/6,461 = 0.491 and 3,036/6,703 = 0.453.
    - Days per window: 974 and 974 (1 Apr 2020 to 30 Nov 2022; 1 Dec 2022 to 31 Jul 2025). Tier launches per day: Top 10 6.8 and 7.1; Top 30 18.5 and 19.4; Top 50 22.8 and 27.5; All 23.0 and 59.9.
    - Team counts implied by A6 against A7.
    - The scale of "215 additional entries".
  - **K24 numbers:**
    - Tables 1 and 2: roles 9/4/2/3/4, experience 10/7/5, organisation size 9/4/2/4/3, regions 12/8/2. Each sums to 22.
    - 22/50 = 44%. 617/22 ≈ 28.
    - Figure 1 lists: 13, 7, 7 and 1.
  - **Repository search:** `git grep` at `5df87e7` for the arXiv IDs, "Product Hunt", "Solo Entrepreneurship" and "Vibe Coding in Product Teams" found no hit, as the briefs state.
- **Checks run on `86673e5`:**
  - `python3 -m tools.repository_validator` reported "Repository contract passed".
  - `python3 -m tools.evidence_state_check` reported "Evidence-state integrity passed".
  - `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` reported "Repository Intelligence context is fresh".
  - `git diff 5df87e7 86673e5 -- report protocols` is empty.
- **Not checked:**
  - Plotted values that are not printed as numbers in figures (K23 Figures 1–5 and A1–A6).
  - The reference lists.
  - Whether published versions exist.
  - The K24 Supplementary Materials A and B. I found them neither in the PDF nor among arXiv ancillary files.
  - Any comparison of K24 v2 against v3.
  - The JSON content of `agent-context.json`, beyond the diff stat.
  - Earlier batches.

## Outcome

**Corrections required**

## Material findings

**M1. P-2026-23: the Selection item rests on a statement the source does not make.**
- **Brief, Source strength:** "Selection: Minor concern. All launches on the platform in the window, so no sampling within it; one platform whose users choose to launch there, and the ranking analyses use about half of the launches for an unstated reason."
- **Source:** the paper never says the sample is all launches.
  - §3 says only: "The sample includes 160,143 product launches."
  - Nothing describes how the data were obtained. The brief itself says, under Data: "How the data were obtained is not described in the text read."
  - Appendix A gives only a platform total since 2013: "As of July 30, 2025, more than 315,000 products had been launched on the platform."
  - The ranking analyses (Table A6) use 22,405 and 58,353 launches, which is 42% and 55% of the Table A1 totals. No reason is given.
- **Rubric:** "A missing or unstated item counts as `Major concern`."
- **Correction:**
  - Remove "All launches on the platform in the window". Mark Selection `Major concern`, because sample construction is unstated and the subsample used for the quality outcome is unexplained. Alternatively, give a source-based reason for keeping it Minor.
  - Update the count to "quasi-experimental; four major concerns", and update implementation-record decision 2 or 6 as needed.
  - The derived strength is unchanged: two or more major concerns already give `Weak`.

**M2. P-2026-23: the one-shot measure is described as "never updated" in the registry row, the changelog and the brief.**
- **Repository text:**
  - `evidence/SOURCES.md`: "the share never updated rose from about 95% to 97% among solo launches".
  - `CHANGELOG.md`: "slightly more never updated".
  - Brief, Repository interpretation: "slightly more of them were never updated on the platform".
  - INT-1 row: "a slightly higher share never updated".
- **Source:** §4: "a venture is classified as one-shot if it exhibits no subsequent updates within 12 months of its initial launch". Appendix B2: "has no follow-up post within 12 months". Footnote 2 notes a mean time to first update of 9.6 months, so some later updates fall outside the window.
- **Why it matters:** the brief's own interpretation section says the measure is "the absence of an update post within 12 months". The summary surfaces turn it into permanent non-update, which overstates abandonment.
- **Correction:** replace "never updated" with "not updated on the platform within 12 months" in all four places.

**M3. P-2025-18: "single participants" misstates the source's quantifiers for the productivity-paradox and first-draft findings.**
- **Repository text:**
  - `evidence/SOURCES.md`: "single participants describe taking on more work and stopping at the first acceptable output".
  - INT-1 row: "single participants describe taking on more projects and stopping at the first acceptable answer".
  - Repository interpretation: "In the findings it rests on §4.3.3, where one participant is quoted on stopping at the easy answer and one on taking on more projects".
  - Implementation record: "rests in the findings on single quoted participants".
- **Source:**
  - §4.3.3: "Some participants warned of a 'productivity paradox', where speed gains encouraged taking on more work …" and "Others noted that AI's convenience could lead to shallow creativity, with teams settling for first-draft outputs".
  - §5.3: "A recurrent finding from product team members was the so-called 'productivity paradox' (Sec 4.3.3)".
  - Table 5, UX/UI Designers, Key Challenges: "risk of shallow design exploration".
- **What the source supports:** the paper attributes each pattern to more than one participant, gives no count, and illustrates each with one quote (P19, P21). "One participant quoted" in the findings bullets is accurate. "Single participants describe" and "rests on single quoted participants" are not.
- **Correction:** say "reported for 'some participants' / 'others' (§4.3.3) and called 'a recurrent finding' (§5.3), with no count and one illustrative quote each". This change applies to the registry row, the INT-1 row, the Repository interpretation and the implementation record. The Context direction is unaffected.

**M4. P-2025-18: the REQ-1 (and INT-1/INT-2) context leaves out the source's favourable intent-articulation findings.**
- **Brief, REQ-1 row:** "Participants report that tools lose project context, do not know product-specific rules and add components nobody asked for, and that they correct this by hand."
- **The findings list has no Stage 1 entry.** The source reports the opposite pattern as well:
  - §4.1.1, Stage 1: "Before generating anything, participants described spending time constructing the problem in a form that AI could act on."
  - §4.1.1: "Participants noted that the process forced them to become more explicit about assumptions, constraints, and desired outcomes."
  - §4.1.1, P22: "I always set aside time to brainstorm on my own."
  - Figure 1, Stage 1 best practices: "Articulate intent, scope, and constraints clearly (P2, P3, P11, P12, P17)" (5 participants) and "Use LLMs to develop design strategies and structure requirements (P6, P8, P9, P16, P18, P22)" (6 participants).
- **Why it matters:** REQ-1 names "improved examples" and clearer assisted specifications as what would weaken it, so this is the rival-relevant observation. The row and findings currently present only the adverse side.
- **Correction:**
  - Add a findings bullet for Stage 1 (explicit assumptions and constraints; Figure 1 counts).
  - Mention it in the REQ-1 row, and in the INT-1/INT-2 rows where intent-setting is discussed.
  - Directions stay Context.

## Non-material findings

**N1. P-2026-23: Top 10 places per day.**
- **Brief, Derived calculations:** "The daily Top 10 has a fixed number of places: 6,616 and 6,919 launches over two 32-month windows are about seven per day." I confirm the arithmetic: 974 days in each window, 6.8 and 7.1 per day.
- **What the brief does not say:** a daily Top 10 has ten places, so the analysed sample holds only about seven of them, and its count rose 4.6% between windows.
- **The likely reason is in Appendix A, which the brief read only in part:** "each update undergoes the same ranking and evaluation process as an initial launch, receiving upvotes, comments, and daily ranking placement." The paper does not say whether updates are excluded from the tiers.
- **The "All" tier:** in the pre-period, "All" (22,405) exceeds Top 50 (22,196) by only 209 launches, against 31,522 in the post-period. The pre-period "All" share (0.342) is therefore effectively the Top 50 share (0.344). This explains why "All" is not comparable.
- **Correction:**
  - Qualify "fixed number of places" in the Derived calculations, the Repository interpretation and the `REFERENCES.md` entry ("about seven of ten daily places are in the analysed sample; the reason is unstated").
  - Add the 209 against 31,522 observation.

**N2. P-2026-23: Tables A6 and A7 agree on team counts.**
- **Implied team counts:**
  - Table A6: 0.497 × 6,616 = 3,288 and 0.530 × 6,919 = 3,667.
  - Table A7: 6,461 − 3,171 = 3,290 and 6,703 − 3,036 = 3,667.
- **Where the gap lies:** the discrepancy is entirely in solo launches: 155 fewer before and 216 fewer after in Table A7.
- **Correction:** the brief's "do not touch the Top 10 result" holds for the team share. It should add that the Table A7 solo base differs.

**N3. P-2026-23: wording of the Confounding rationale.**
- **Brief:** "placebo tests permute group labels, which does not address a common time shock".
- **Problem:** in the entry difference-in-differences, a shock common to both groups is absorbed by month fixed effects (§5: "δt captures month-specific shocks common to both groups"). The unaddressed threat is a shock that affects solo and team launches differently. Common shocks do matter for the pre/post-only outcomes (one-shot share, tier shares).
- **Correction:** reword. The Major rating stands.

**N4. P-2026-23: inconsistencies the brief does not list.**
- **Event-study window:** Table A3 reports an estimate for 2019 (event year −3) with "unit of observation … founding structure by month", while the monthly data run from April 2020. 2020 is partial, and 2025 is January to July only.
- **Dependent variable:** Table A2 uses "logarithm of one plus the number"; §5 uses the logarithm of the number.
- **Category classification:** the Figure A3 note classifies categories by the "median"; §4 says "mean".
- **"Majority" claim:** §6.4 says "teams account for the majority of the Top 10", but Table A6's pre share is 0.497.
- **Correction:** add these to the inconsistency paragraph.

**N5. P-2026-23: the "215 additional such entries per year" figure is omitted.**
- **Source (§6.3):** "The magnitude of the effect translates into approximately 215 additional such entries per year."
- **Scale:** this is small against about 17,800 additional solo launches a year (Table A1). It also does not reconcile with Table A1: 215/0.009 ≈ 23,900 and 215/0.019 ≈ 11,300 launches a year, against 33,581 solo launches a year after the release.
- **Correction:** add it to the one-shot bullet or the inconsistency paragraph.

**N6. P-2026-23: index wording overstates the Top 10 result.**
- **`evidence/primary/README.md`:** "teams hold the top ranks".
- **Table A6:** teams hold 53% of the Top 10, 40% of the Top 30 and 34% of the Top 50 after the release.
- **Correction:** "teams hold about half of the daily Top 10, a share that rose slightly".

**N7. P-2026-23: competing explanation for the rank result.**
- The ranking is "a platform-weighted algorithm that incorporates the number and velocity of user upvotes as well as user engagement" (§4). Team launches may gather votes through larger networks independently of product quality. That is ALT-4 territory (discovery, demand), and the card says "Separate marketplace series cannot identify the complete path from a particular production change to user benefit."
- **Correction:** add an ALT-4 Context row, or name the vote-mobilisation reading in the ALT-1 row.

**N8. P-2026-23: dependence on K22 not recorded.**
- **Register K23:** "Partial replication of K22's entry finding (same platform)". K22 (Cao and Bhatia) is also routed "Accept for Flow A".
- **Correction:** note the same-platform overlap in the brief, so that the two are not later counted as independent.

**N9. Implementation record misquotes the register for K23.**
- **Record:** "The register's 'May support INT-1 (more admissions, lower survival per admission)' is not adopted".
- **Register:** that text is K22's relationship. K23's is "May support INT-1 (more low-commitment admissions); top outcomes still led by teams".
- **Correction:** fix the quotation. The brief's shorter quotation "May support INT-1" is correct.

**N10. Conflict-of-interest ratings.**
- **K23 `No concern`:** defensible. Item 6 asks "whether the producer sells a product or service that the result promotes". The affiliations (SNU Business School) are stated, the paper evaluates no product, and so the item is not unstated in the sense batch-5 M3 applied to Salgado (where the authors' relation to the evaluated platform was unknown).
- **K24 `Major concern`:** defensible under the same strict reading (Notion Labs and Collov AI affiliations; no statement). The first author's "Cake Researcher, Netherlands" affiliation is not characterised.
- **Maintainer question:** the general question raised in batch-5 M3 remains open for the maintainer. Neither rating changes a derived strength.

**N11. P-2025-18: recruitment channels narrowed.**
- **Brief:** "A screening questionnaire posted in online communities, including Discord servers and mailing lists for AI-assisted development and AI design tools". Selection: "Volunteers from AI-tool communities". Repository interpretation: "recruited through communities for those tools".
- **Source §3.1:** "online communities and networks frequented by these professionals, including LinkedIn, Twitter/X, Discord servers for AI-assisted development, and mailing lists for AI design tool communities."
- **Correction:** include LinkedIn and Twitter/X. Selection stays `Major concern` because of the eligibility requirement and researcher selection of 22 from 50.

**N12. P-2025-18: omissions bearing on HUM-1 and junior roles.**
- **§5.2:** "despite that we find that fears of job replacement, especially among junior product designers (cf., [52]), are reduced, at least current United States data suggests otherwise." This sits against the §4.5.2 concern that the brief quotes.
- **§4.3.3:** "Concerns about over-reliance were also widespread."
- **§4.5.2, stigma:** "I feel a bit ashamed using AI in front of skeptical senior engineers." [P20]
- **Correction:** add these to the findings or to the HUM-1 row.

**N13. P-2025-18: P3 quote placement.**
- The P3 quote (§4.5.1) reads in full: "It speeds up handoff and iteration across different roles. What used to take weeks can now be done in just a few days." It is about cross-role handoff, not idea-to-prototype.
- **Correction:** quote the first sentence too, or move the quote to a collaboration bullet.

**N14. P-2025-18: Transparency rating.**
- **Brief:** `Minor concern`, with the interview guide and code manual "said to be in supplementary material, which is not part of the arXiv PDF and was not opened".
- **What I found:** the arXiv abstract page lists no ancillary files, so the materials could not be located. Transcripts and data are not shared.
- **Correction:** state where the supplement can be obtained, or reconsider `Major concern` under the unstated or unavailable reading. Derived strength stays `Weak` (descriptive).

**N15. P-2025-18: section 2.** I read it. It is background and related work only and contains no study findings. The author's decision not to read it omitted nothing material.

## Confirmed by the reviewer

- **Citations and metadata:**
  - Authors, affiliations and titles.
  - arXiv versions and dates. K23: v1, 11 May 2026; title page dated May 12, 2026. K24: v3, 1 May 2026, with v1 12 Sep 2025 and v2 6 Feb 2026.
  - Page counts and sha256 prefixes.
  - The CHIWORK '26 header, "Manuscript submitted to ACM" and the placeholder DOI.
- **Quotations:** every quotation in both briefs is verbatim and sits in the stated section, table, figure or note.
- **K23 numbers:**
  - Every Table A1, A2, A3, A5, A6 and A7 figure as transcribed.
  - The Figure 4 coefficients and their panels: solo b = 0.009, p < 0.001; team b = 0.004, p < 0.05.
  - The Figure 6 values.
  - The Table A3 note (−0.105, p = 0.006; −0.069, p = 0.053).
  - All Derived calculations.
  - The three disagreeing figures for the "All" tier (−2.0, −15.1, −4.6).
  - The one-shot discrepancy (1.9 points against b = 0.009).
  - The note that Table A5 does not show the fading claimed in §7.
  - The statement that teams of two changed by −0.3 points, not significantly (p = 0.723).
- **K24 numbers:** all participant counts and Figure 1 counts.
- **Design classes:** quasi-experimental for K23 (difference-in-differences and event study; pre/post for the other outcomes, as the brief says) and descriptive for K24 are defensible. With M1 the K23 count becomes four major concerns. Derived strength is `Weak` either way.
- **Card directions:**
  - K23: INT-1 and ALT-3 `Cannot distinguish (indirect; weak)`; ALT-5 and ALT-1 `Context`.
  - K24: all five rows `Context`.
  - All are justified by what the sources observe and by the card texts (including INT-1's "Marketplace activity is not a measurement of intent quality"). No row reads nonsignificance as equivalence. The K23 Top 30 (p = 0.057) and Top 50 results are reported with their intervals and are not overread.
- **Scope:**
  - No report, verdict, matrix, protocol or hypothesis-card file changed.
  - Briefs and registry agree on `Reviewed brief` / `In progress` / `—`.
  - `Current use` is `REFERENCES.md` only.
  - The placeholder `independent_review = "Corrections required"` is disclosed as a placeholder.
  - The search claim at `5df87e7` reproduces.
- **Other entries:** the `REFERENCES.md`, index and changelog wording is correct apart from M2, M3 (registry), N1 (references) and N6 (index).

## Human decision required

None for this round. The maintainer may still wish to settle how the rubric's "unstated counts as Major" rule applies to conflict-of-interest and data-provenance items when a paper makes no statement (N10, M1; batch-5 M3).
