# Issue #147, C2 intake batch 8: independent review 1

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent launched from the author's parent session. I had no access to the author's notes or scripts.
  - Disclosure: the attribution reminder in this environment carries the session URL `session_01K7YjB1KYFN27bYPXvtxJa3`, the same parent session as earlier batches.
  - The briefs name the author as Claude Fable 5.2, a different model. I ran in a separate context.
- **Date:** 2026-12-15.
- **Commit reviewed:** `23398af` on base `1d74638`, in the detached, clean worktree `/tmp/review147r`.
- **Flow reviewed:** Flow A (Add source) for P-2026-26 (K43) and P-2026-27 (K44).
- **Review round:** 1.
- **Rules read:**
  - `AGENTS.md` in full.
  - `governance/independent-review.md` and `governance/evidence-review.md` in full.
  - `governance/hypothesis-evaluation.md`: "Compare explanations" and the source strength rubric, including "A missing or unstated item counts as `Major concern`" and item 6.
  - `governance/templates.md`: the source strength checklist, the source hypothesis comparison and the independent review record.
  - `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`.
  - These cards in `report/appendices/mechanism-hypotheses.md`: DES-1/DES-2, ALT-1, ALT-3, ALT-5, REV-1 and DEBT-1.
  - Register entries K43 and K44 in `issue-147-2026-12-01-c2-candidates.json`.
  - Batch 7 review 1 in full, for shape and precedent.
  - The batch 8 implementation record and work record, read after my own reading of the originals. I relied on them for no fact.
- **Originals opened by the reviewer:** files treated as untrusted. Python ran with `-I`, from scripts in `/tmp/rv8/`.
  - **K43** (`/tmp/rev8/k43/`):
    - `paper.pdf`: arXiv 2607.09902v1, 13 pages per `pdfinfo`, sha256 `e7d586692aeba706…`.
    - I read `k43.flow.txt` in full: Abstract, §I–§IX, Tables I–VI and the figure captions.
    - I read the printed values of Figures 1 and 5–7 from `k43.txt` and from `pdftotext -bbox` coordinates.
    - From the reference list I read [44]–[50], [58] and [82]–[91].
    - I confirmed that no acknowledgement, funding or conflict statement exists.
    - `k43.abs.txt`: v1 Fri 10 Jul 2026 only, with no comments field.
  - **K44** (`/tmp/rev8/k44/`):
    - `paper.pdf`: arXiv 2605.06464v2, 6 pages, sha256 `fae032e3dad5b9ae…`.
    - I read `k44.flow.txt` in full: §1–§8, Tables 1–2, the Figure 1–2 captions, the Acknowledgments and the references.
    - `k44.abs.txt`: v1 Thu 7 May 2026, v2 Sat 9 May 2026. Comment: "Accepted at the 30th International Conference on Evaluation and Assessment in Software Engineering (EASE 2026)".
  - **Cross-check only:** `/tmp/rev7/k42/k42.flow.txt` (P-2026-25), for its statements about Xia and Miller and Sawada et al. (the "Comparison with Prior Work" passage and §11.1).
- **Recomputed by script:**
  - **Quotations.** `/tmp/rv8/q.py` does a normalised substring check (NFKC, unified quotes and dashes, collapsed whitespace, plus a lenient pass that ignores line-break hyphenation) against `flow.txt`, `txt` and `abs.txt`.
    - Every quotation of either paper in both briefs is verbatim.
    - Strings not found are repository text only: "Accept for Flow A", "May weaken DES-1", the DEBT-1 card sentence (present in the card), and "Xia and Miller, K43" / "Sawada et al., K44" (present in the P-2026-25 brief).
    - I checked locators by hand.
  - **K43 arithmetic:** 2,860−29−2,631−1−17 = 182; 177; 1.75^0.1 = 1.0576; 171,117; 46,320/217,437 = 21.30%; 169.8/2,030.5 = 8.36%; 243.0.
  - **K44 arithmetic:**
    - Table 1 sums 1,691 and 1,532.
    - All 20 Table 1 percentages and the 10 Diff values check.
    - 83.21%, 16.79%, 92.98%, 7.02%.
    - 3.037 and 3.337 commits per file, −9.0%.
    - 400/1,543 = 25.9%; 540/1,695 = 31.9%.
  - **Transcribed numbers:** I checked every interval in the briefs, the registry rows, the index lines, `REFERENCES.md` and `CHANGELOG.md` against Tables IV–VI and the text.
- **Checks run on `23398af`:**
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - RI `verify`: "Repository Intelligence context is fresh."
  - `git diff 1d74638 23398af -- report protocols` is empty.
  - `git grep -i` at `1d74638` over the stated scope for "2607.09902", "2605.06464", "Violent Delights", "Post-Merge Fate", "Agent-generated Code Require", "Chunqiu", "Sawada", "Xia and Miller", "Kashiwa", "Shirai" and "Courtney Miller".
    - The only hits are the P-2026-25 brief, plus the P-2025-12 and P-2025-17 briefs for "Courtney Miller".
    - This matches the briefs.
- **Full-check scope and sample:** no matrix row, verdict or report use is added, so nothing is load-bearing in the M4 sense. I checked every finding, number, quotation, direction row and strength item in both briefs, and all summary surfaces. No sampling was used.

## Outcome

**Corrections required**

## Material findings

**M1. P-2026-26: the DES-1 `Supports` and ALT-1 `Weakens` directions are not supported by the cards or the source, and are inconsistent with batch 7.**

- **Brief location and text:**
  - Hypothesis cards table:
    - DES-1 `Supports (very weak; indirect proxy)`.
    - ALT-1 `Weakens (very weak; indirect proxy)`.
  - Source hypothesis comparison: "On the proxy nearest to later corrective work it therefore leans to DES-1 and against ALT-1".
  - Implementation record, decision 5.
- **Source:**
  - The result depends on commits classified as bug fixes.
    - Table V: Cox bug fix 1.51 [1.06, 2.16]; corrective 1.49 [1.05, 2.12].
    - Table IV: Fine-Gray 1.45 [1.02, 2.07] and 1.46 [1.02, 2.08].
    - These come from 18 Fine-Gray estimates (Table IV), and no multiplicity adjustment is stated.
  - The intent labels come from "a rule-based and LLM-assisted classification pipeline. Particularly, commits near category boundaries (e.g., corrective versus perfective) may be mislabeled" (§IV-A, Limitations).
  - The overall endpoint is null: "Agentic lines are not significantly more or less likely to be terminated than human lines (HR = 1.11, 95% CI: 0.85–1.45, p = 0.45)" (§IV-B).
  - P-2026-25 §11.1: "Xia and Miller's [109] corrective hazard ratio becomes 0.68 with keyword-first labels and 1.37 with LLM labels on our data."
- **Why it matters:**
  - DES-1's exposure ("Faster local implementation expands coupling/dependencies faster than architectural assessment and ownership adapt") and its endpoint ("later change or maintenance effort") are both unmeasured. The brief concedes this.
  - ALT-1 is weakened only by "independently measured higher demand from comparable accepted work exposes a capability shortfall, persistent waiting or rework, or loss of required quality". Demand, capacity and comparability are not measured.
  - ALT-5 ("what work they choose") predicts the same pattern, and only file role is controlled. `AGENTS.md`: "A shared compatible result alone does not establish relative support."
  - Batch 7 gave both line-survival sources, including P-2026-25's intent-split results, `Cannot distinguish (indirect; weak)`, and review 1 confirmed this for proxy results favourable to agent code. Calling the adverse proxy result `Supports` on the same kind of outcome treats the two directions differently. `AGENTS.md` and §"Test harms and remedies symmetrically" require symmetric treatment.
  - The register's "May support DES-1" was a screening note, not a judgment.
- **Correction:**
  - DES-1 row: set the direction to `Cannot distinguish (indirect; weak)` and replace the Why text with:
    > "The card predicts more later change or maintenance effort where implementation outruns architectural assessment and ownership. Within repositories, agentic lines are terminated by commits classified as bug fixes at a higher rate (Cox 1.51 [1.06, 2.16]; Fine-Gray 1.45 [1.02, 2.07]), and a month's corrective commit share rises with the previous month's agentic share (1.08 [1.05, 1.12]). That is the direction the card predicts, but neither the card's exposure (coupling or dependencies outrunning assessment) nor its endpoint (effort) is measured. Overall termination shows no significant difference (1.11 [0.85, 1.45]). The corrective lower bounds are 1.02 to 1.06, among 18 Fine-Gray estimates with no stated multiplicity adjustment. The estimates depend on an intent classifier validated by one author on 100 commits, and P-2026-25 reports that an approximation of this estimate on other data gives 0.68 or 1.37 depending on the classifier. Which work was given to agents is controlled only through file role, so ALT-5 predicts the same pattern. DEBT-1 adds that "Changed lines, short-term rework and throwaway code are not debt stock"."
  - ALT-1 row: set the direction to `Cannot distinguish (indirect; weak)` and replace the Why text with:
    > "ALT-1 is weakened by a capability shortfall, persistent waiting or rework, or loss of required quality under independently measured higher demand. More bug-fix terminations and more static-analysis findings per changed line point against adequate quality on these proxies, but demand, capacity and effort are not measured, and the limits given for DES-1 apply. The null on overall termination is not evidence of equivalence (interval 0.85 to 1.45)."
  - Source hypothesis comparison: replace the third and fourth sentences with:
    > "The corrective result is in the direction DES-1 predicts, but ALT-5 (which work is given to agents) predicts it as well; the mechanism DES-1 names (coupling outrunning assessment) is not observed, effort is not measured, the estimates are just distinguishable from 1, and the same family of result was not stable to the classifier in another cohort. The source therefore cannot distinguish DES-1 from ALT-1 or ALT-5."
  - Make the matching changes to decision 5 and to "Differences from the C2 Candidate Register" in the implementation record.

**M2. P-2026-26: nonsignificance is read as no difference on every summary surface.**

- **Locations and text:**
  - Repository interpretation: "lines from agentic commits were changed about as often as human lines overall".
  - DES-1 row: "overall termination does not differ".
  - Source hypothesis comparison: "The source finds no difference in how often lines are changed".
  - Findings: "Within corrective work the split … does not differ (p = 0.385)".
  - Registry row: "modified or removed about as often as human lines (…; a null, not equivalence)". This contradicts itself.
  - `evidence/primary/README.md`: "no difference in overall line termination".
  - `REFERENCES.md`: "overall line termination does not differ".
  - `CHANGELOG.md`: "lines are changed about as often overall".
- **Source:**
  - §IV-B: "Agentic lines are not significantly more or less likely to be terminated than human lines (HR = 1.11, 95% CI: 0.85–1.45, p = 0.45). Although the HR suggests an ∼11% higher termination rate for agentic lines, the confidence interval includes 1, so the difference is not statistically significant."
  - §IV-B, on the corrective split: "does not differ significantly (Rao-Scott chi-square = 8.45, p = 0.385".
- **Why it matters:**
  - `AGENTS.md`: "Nonsignificance alone is not equivalence." The interval runs from 15% lower to 45% higher.
  - The brief's own findings heading ("null; not equivalence") is right, but the comparison that sets the direction, and five reader surfaces, state no difference.
- **Correction:**
  - Repository interpretation: "lines from agentic commits showed no significant difference from human lines in overall termination (hazard ratio 1.11, 95% interval 0.85 to 1.45)".
  - DES-1 row: as in M1.
  - Comparison: "The source finds no significant difference in how often lines are changed (1.11 [0.85, 1.45]; not an equivalence result)".
  - Findings: "does not differ significantly (p = 0.385)".
  - Registry: "lines from agentic commits show no significant difference from human lines in modification or removal (hazard ratio 1.11, 95% interval 0.85 to 1.45; a null, not equivalence)".
  - Index: "no significant difference in overall line termination".
  - `REFERENCES.md`: "overall line termination shows no significant difference".
  - `CHANGELOG.md`: "no significant difference in how often lines are changed overall".

## Non-material findings

**N1. P-2026-26: "agentic burden" in RQ3 is not defined, and "later cost" goes beyond the measure.**
- **Brief text:**
  - Repository interpretation: "It fits the idea that weak review goes with later cost".
  - The registry row and the REV-1 row say "higher agentic burden".
- **Source, §VI-A:** "for each project in our dataset, we fit a Cox PH model to measure the agentic maintenance burden relative to human lines, expressed as a hazard ratio (HR). This follows RQ1a". The burden is the per-project hazard of overall termination. It is neither corrective work nor cost.
- **Correction:**
  - Add to the findings bullet: "Here 'agentic maintenance burden' is each project's hazard ratio for overall termination of agentic against human lines (§VI-A)".
  - Replace "later cost" with "more later modification of agentic code".

**N2. P-2026-26: the authors' "weaker engineering safeguards" reading conflicts with their own test-share estimate. The brief does not note this.**
- **Source:**
  - §VI-A: "We expect projects with higher test file change share to have lower agentic maintenance burden".
  - Table VI: test file change share 1.90 [0.85, 4.26].
  - §VI-B nevertheless says "Technical debt and limited test infrastructure show non-significant effects in the same direction". §I says the same.
- **Correction:** add to the source-author interpretation: "The authors read technical debt and limited test infrastructure as pointing the same way as the no-review rate (§VI-B); as operationalised, the test-share point estimate (1.90 [0.85, 4.26]) is above 1, the opposite of the authors' stated expectation for that covariate (§VI-A)." Qualify the DES-2 row accordingly.

**N3. P-2026-26: the ALT-5 row omits the authors' calendar-period check.**
- **Source, §IV-A:** "Because agentic lines skew younger, we conduct a calendar-period sensitivity check … The gaps match in sign and magnitude, indicating that no calendar adjustment is needed."
- **Correction:** add this to the ALT-5 row: "the authors report a calendar-period check of the overall survival gap (August 2025 to May 2026) that matches 'in sign and magnitude', without numbers; it is not reported for the corrective estimates."

**N4. P-2026-26: one author limitation is omitted.**
- **Source, §IV-A:** "human contributions in our dataset may have unobservable AI assistance such as IDE inline suggestions or pasted agentic outputs. This makes the human baseline a lower bound on true AI involvement and may bias estimated differences between agentic and human contributions toward the null."
- **Correction:** add this to Limitations.

**N5. P-2026-26: Figure 7's removal bars are not reported.**
- **Source:** the printed bar values, read by position:
  - Semgrep, per 100 commits: agentic 7.1 introduced and 4.5 removed; human 4.3 introduced and 2.9 removed.
  - OSV-Scanner, per 100 commits: agentic 11.9 introduced and 11.1 removed; human 8.9 introduced and 13.4 removed.
- The paper models only introduced findings per changed line.
- **Correction:** add one sentence to the static-analysis bullet: "Figure 7 also shows findings removed per 100 commits, which the paper does not model or discuss."

**N6. P-2026-26: "within-repository or within-project comparisons with repository-clustered uncertainty" is too broad.**
- **Source, §IV-A and §V-A:**
  - Clustering applies to the survival models.
  - The GLMMs use "a repository random intercept".
  - The panel adds an observation-level random effect.
  - The meta-regression is across projects.
- **Correction:** "the survival estimates are stratified by repository with repository-clustered errors; the static-analysis and panel models use repository random intercepts".

**N7. P-2026-26: the independence notes.**
- **"Different repositories" is not established.** The brief says the two papers are "by different authors on different repositories". Neither paper reports whether their repositories overlap.
  - P-2026-25 §12.3 calls for replication "on other datasets, such as those of Xia and Miller".
  - **Correction:** "on different datasets (Agents in the Wild here, AIDev there); neither paper reports whether their repositories overlap".
- **The Miller identity rests partly on a name match.** K43 gives Courtney Miller at George Washington University, and the P-2025-17 brief gives Carnegie Mellon and Microsoft. K43 self-cites P-2025-12 as [47], which supports the identity for P-2025-12. For P-2025-17 the identity rests on the name.
  - **Correction:** "Courtney Miller is a co-author of P-2025-12 (cited here as [47]); a Courtney Miller is also a co-author of P-2025-17."
- **Citation of P-2026-24.** K43 cites P-2026-24 as [58]. Add that this is citation only, with no shared data.

**N8. P-2027 note, P-2026-27: RQ3 attribution of later commits.**
- **Source, §4 RQ3 Approach:** "we identified whether the author was an AI bot account or a human developer by matching committer names against known AI-agent account identifiers".
- **Correction:** add to the Measurement item: "later commits are attributed by committer name (§4, RQ3), and the paper does not say how commits that an agent authored but a person committed are counted; this bears directly on the 83.21% human share."

**N9. P-2026-27: the design-class judgment.**
- The paper compares two samples matched by repository and creation period (§3), so it has a comparison.
- `descriptive` is defensible because no model, test or interval is reported.
- Under the rubric the derived strength is `Weak` either way, with four major concerns. I accept the author's call. No change is required.

**N10. Conflict of interest (both briefs).**
- **K44:** `No concern` is correct. The Acknowledgments list JSPS and JST public grants.
- **K43:** the paper has no funding or conflict statement.
  - I read rubric item 6 as a question about the producer ("whether the producer sells a product or service that the result promotes"). It can be answered from the stated university affiliations, and the main results are adverse to agentic tools. So `No concern` is a defensible reading.
  - Under the strict reading ("A missing or unstated item counts as `Major concern`"), K43 would have three major concerns.
  - The derived strength is `Weak` under either reading, because a controlled observational design needs at most one major concern to be `Moderate`.
- The maintainer question left open by batch 5 M3, batch 6 N10 and batch 7 N13 remains open.

## What I checked and found correct

- **Identity and versions:**
  - Titles, authors and affiliations.
  - K43: v1 only, 10 July 2026, no venue stated, and the "TODO" note in Figure 2.
  - K44: v2 9 May 2026 and v1 7 May 2026, the EASE 2026 acceptance comment and the placeholder DOI.
  - Page counts (13 and 6) and sha256 prefixes match the implementation record.
- **Quotations:** every quotation from either paper is verbatim, and its locator is correct.
- **Numbers:** every transcribed number, interval and count in both briefs, both registry rows, both index lines, both `REFERENCES.md` entries and the changelog matches the papers. Both "Derived calculations" sections reproduce exactly. This includes the 243.0 unexplained commits, the 46%/45% against 49%/51% pairs, and the 9% whole-period difference for K44 with its follow-up caveat.
- **P-2026-26 completeness:**
  - The favourable raw survival (75.8% against 65.6%) and the lower style and management terminations are reported.
  - The near-half self-termination is reported, and "more than half of agentic bug fixes are performed by humans" is correctly separated from it.
  - The RQ2 association, and the authors' asymmetry argument labelled as their own reading, are correct.
- **P-2026-27:**
  - Favourable, limiting and alternative readings are all reported: the first-month gap, its narrowing, the authors' avoidance and unused-file alternatives, and the absence of any test.
  - Its `Cannot distinguish` rows for DES-1 and ALT-1, and its `Context` rows for ALT-3 and ALT-5, are justified by the card texts.
  - Its source strength items, design class and four major concerns are defensible.
  - The AIDev dependence note matches the papers: P-2026-27 §3, and P-2026-25's re-run giving 88.2% "with their design".
- **P-2026-26 strength and remaining rows:**
  - The `Context` rows for REV-1, DES-2 and ALT-5 are correct apart from N1 to N3.
  - The design class and the two major concerns (Confounding, Measurement) follow the rubric.
- **States and scope:**
  - `Reviewed brief` / `In progress` / `—`, with `Current use` set to `REFERENCES.md`, in both briefs and both registry rows.
  - No report, protocol, verdict, matrix or `Verified` change.
  - The prior-use search result is as stated, and all three checks pass.

## Limits of this review

- **Not read or checked:**
  - Plotted values that are not printed: K44 Figure 2; K43 Figures 3b, 4 beyond its labels, and 8.
  - Both artifact and replication repositories.
  - K44 v1 and the EASE proceedings version.
  - The full reference lists, beyond the entries named above.
  - The content of `agent-context.json`, beyond the `verify` result.
- **Read only as text:** the P-2026-25 and P-2025-17 statements were checked against the K42 text and the P-2025-17 brief, not against the P-2025-17 original.
- **Possible shared blind spots:** I am a Claude-family model launched from the author's parent session, so I may share blind spots with the author. This round includes no model-diversity check.
