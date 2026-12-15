# Issue #147, C2 intake batch 10: independent review 1

- **Reviewer:** Claude Opus 5.5 (model ID `claude-opus-5-5`). I ran as a read-only subagent launched from the author's parent session. I had no access to the author's notes and only had the task brief. The brief names the author model as Claude Fable 5.2. Disclosure: the paper says its authors used Claude Opus 5.5 to propose labels and structure rules (§3.8). My model is therefore the same as the study's tool. That is not a conflict under the rubric.
- **Date:** 2026-12-15
- **Commit reviewed:** `6b7609d` (base `600f8e4`), detached worktree `/tmp/review147u`, clean.
- **Flow reviewed:** Flow A (Add source), P-2026-30 (C2 candidate K68).
- **Review round:** 1
- **Rules read:**
  - `AGENTS.md` in full, `governance/independent-review.md` in full, `governance/evidence-review.md` in full.
  - The source strength rubric (`governance/hypothesis-evaluation.md` §Source strength rubric).
  - In `governance/templates.md`: the source strength checklist, the source hypothesis comparison and the independent review record.
  - `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`.
  - From `report/appendices/mechanism-hypotheses.md`: cards ALT-1, ALT-5, DES-1/DES-2 and DEBT-1.
  - K68 in `governance/reviews/issue-147-2026-12-01-c2-candidates.json`.
  - For consistency of directions: the hypothesis tables and strength lines of the P-2026-26, P-2026-28 and P-2026-29 briefs.
  - I read the batch 10 implementation record only after my own reading of the original.
- **Originals opened by the reviewer:**
  - `/tmp/rev10/k68/paper.pdf`, arXiv 2611.29916v1. `pdfinfo` gives 41 pages, title and authors match. sha256 is `ff646a8bfc933193fc48859ab025f11222da79a06339b10fffcc71616eae0a09`, which matches the stated prefix `ff646a8bfc933193`.
  - `k68.flow.txt`, read in full: sections 1 to 8, Tables 1 to 9, all figure captions and printed numbers, Statements and Declarations, and the whole reference list [1] to [103].
  - PDF page 23 rendered to an image to read Figure 6: Agent-assisted n=1,728 with 7 flagged and 5 confirmed; Other n=5,752 with 23 flagged and 9 confirmed. Figure 6a shows 129 / 51 (33 confirmed) / 4.
  - `k68.abs.txt`: submitted 23 Nov 2026, only v1 listed.
- **Recomputed by script** (`python3 -I`, scripts in `/tmp/rv10/`):
  - 33/184 = 17.93%; 54/184 = 29.35%; 32/184 = 17.39%; 5/40 = 12.5%.
  - 1,728/7,480 = 23.10%; 7,480 − 1,728 = 5,752.
  - 5/1,728 = 0.289%; 9/5,752 = 0.156%; ratio 1.849. Per 1,000 commits: 2.89 and 1.56.
  - 7/1,728 = 0.405%; 23/5,752 = 0.400%; ratio 1.01.
  - 29 × 1,728/7,480 = 6.70; 1,332 + 65 + 331 = 1,728; 331/1,397 = 23.69%.
  - 14/58 = 24.14%; 19/126 = 15.08%.
  - 706/1,151 = 61.3%; 445/1,151 = 38.7%; 2,182/41,090 = 5.31%; 226/1,857 = 12.17%.
  - 5/7 = 71.4%; 9/23 = 39.1%; 26/33 = 78.8%; 24/33 = 72.7%; 176/357 = 49.3%.
  - Quotations: `/tmp/rv10/quotes.py`. It normalises Unicode, quotes, dashes, hyphenation and whitespace, and strips running page headers. It checks every double-quoted string in the brief against `k68.flow.txt`.
- **Checks run:**
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - RI `verify`: "Repository Intelligence context is fresh."
  - `git diff 600f8e4 6b7609d -- report protocols`: empty.
  - Prior-use `git grep -i` at `600f8e4` over the listed paths for "2611.29916", "Map Match the Territory", "Ghimire", "Damian": no hit.
  - Registry search for every author and title in the reference list.
- **Full-check scope and sample:** a full check, with no sampling, of:
  - the brief (every section);
  - the `evidence/SOURCES.md` row;
  - the `evidence/primary/README.md` line;
  - the `REFERENCES.md` entry;
  - the top `CHANGELOG.md` entry;
  - the work record;
  - the implementation record.

  No matrix row or verdict changed.

## Outcome

**Corrections required**

## Material findings

### M1. The "difference appears after human review" observation is wrong for the paper's within-project comparison, and the blinding remark insinuates more than the paper says

- **Brief location and text:**
  - Derived calculations (lines 135–138): "Flagged breaks: 7 / 1,728 = 0.41% and 23 / 5,752 = 0.40%, so before human review the raw rates of the two groups are equal; the difference in confirmed rates comes from review confirming 5 of 7 agent-assisted and 9 of 23 other flagged commits."
  - Repository interpretation (lines 171–173): "The raw rates of commits flagged by the checker are equal in the two groups; the difference appears after human review, which was not blind to the commit group as far as the paper says."
  - The same reading appears in the implementation record: decision 8 ("the difference appears after human review") and the Differences list ("the equal raw rates of flagged commits before review").
- **Source locator and verbatim quotes:**
  - §4.3, p. 24: "Our checker flagged 30 commits as adding a rule break: 7 agent-assisted and 23 other, or 0.4% of each group (Figure 6b)."
  - §4.3, p. 24, robustness: "With all 30 flagged breaks, before human review, the odds ratio is 2.4 (95% interval 0.9 to 6.5, p = 0.13)."
  - §3.7: "We therefore compare the groups within each project and then combine the projects using the Mantel-Haenszel odds ratio".
  - §3.10: the second reviewer verified "all 35 commit-rule pairs flagged as adding a break" and accepted "34 of 35 for flagged commits".
  - The paper says nothing anywhere about whether reviewers knew the commit group. A search for "blind", "masked", "without knowing" and similar terms found only unrelated hits.
- **Why it matters:**
  - The arithmetic is right only for rates pooled across projects. Compared within projects, which is how the paper tests the groups, the flagged breaks already show a difference before review: odds ratio 2.4 (0.9 to 6.5), against 2.6 (0.7 to 10.2) after review. The brief prints this figure itself in "Sensitivity of the comparison".
  - So "the difference appears after human review" misstates what the source shows. The equal pooled rates reflect a project mix that the stratified analysis removes.
  - Pairing that claim with "which was not blind to the commit group as far as the paper says" reads as a statement that the paper shows non-blind review. It points the reader to reviewer bias as the source of the difference. The paper is silent on blinding, so the honest statement is that blinding is not reported. The Measurement item of the brief already says this correctly ("whether review of flagged commits was blind to commit group is not stated").
  - This changes a reader's understanding of what the source shows about the comparison.
- **Exact correction:**
  - Derived calculations: replace the sentence from "Flagged breaks:" to "other flagged commits." with:
    > Flagged breaks: 7 / 1,728 = 0.41% and 23 / 5,752 = 0.40%, which the paper reports as "0.4% of each group"; review confirmed 5 of 7 agent-assisted and 9 of 23 other flagged commits (71% and 39%). Pooled over projects the flagged rates are therefore equal, but compared within projects, as the paper's test does, the flagged breaks already give an odds ratio of 2.4 (0.9 to 6.5, p = 0.13) before review, against 2.6 after it.
  - Repository interpretation: replace "The raw rates of commits flagged by the checker are equal in the two groups; the difference appears after human review, which was not blind to the commit group as far as the paper says." with:
    > Pooled over projects, the rates of commits flagged by the checker are equal in the two groups (0.4% each); within projects, as the paper compares them, the flagged breaks already give an odds ratio of 2.4 (0.9 to 6.5) before human review. The paper does not say whether the review of flagged commits was blind to the commit group; a second reviewer, who saw the first author's labels, checked all 35 flagged commit-rule pairs and accepted 34.
  - Implementation record, decision 8 and the Differences list: correct to match. Decision 8 should then read that the pooled flagged rates are equal while the within-project odds ratio before review is 2.4, and that the paper does not report blinding.

## Non-material findings

### N1. A per-file observation window is presented as the time broken rules persisted

- **Brief location and text:**
  - Repository interpretation: "and stayed violated through a median window of about two months".
  - DEBT-1 row: "Persistence is observed over a median of 67 days".
- **Source locator and quote:** §3.2: "Our observation window runs from two days before a project's first context file was created to the snapshot. The median window is 67 days per file." The paper gives no follow-up time per rule. A rule written after the file was created is observed for less time.
- **Why it matters:** it slightly overstates how long the observed persistence lasted.
- **Exact correction:**
  - Repository interpretation: replace with "and nearly all stayed violated to the snapshot, within observation windows with a median of 67 days per context file; the paper does not report how long each rule was followed".
  - DEBT-1 row: replace with "Persistence is observed up to the snapshot, within observation windows with a median of 67 days per context file; no cost is measured."

### N2. Some reported results are omitted, mostly ones that bear on agents and erosion

- **Brief location:** Directly observed findings.
- **Source locators and quotes** (all §4.3 unless marked):
  - "Only 4 rules held when written and were broken later."
  - "Only 8 of the 51 projects with both groups had any confirmed break."
  - "Most of these rules (24 of 33) were written in commits without an agent trace. In three projects, agent-assisted commits wrote both a rule and some of the code that broke it."
  - §4.1: "Files first committed with an agent trace show a similar rate to other files (4.9% vs. 5.5%). We did not estimate precision for each subgroup, so small differences may be noise."
- **Why it matters:** these give the reader the rule-level count of erosion after writing, the sparseness behind the odds ratio, and the only agent comparison in RQ1. The overall picture does not change.
- **Exact correction:**
  - Add the first quote to the "Close to one dependency rule in five" bullet.
  - Add the second quote to the odds-ratio bullet.
  - Add the third quote to the "rule-breaking code mostly predates the rule" bullet.
  - Add the §4.1 sentence pair to the path-claim bullet, labelled as raw missing rates with no test.

### N3. The ALT-1 direction is not consistent with the brief's own comparison or with precedent

- **Brief location and text:**
  - ALT-1 row is `Context`.
  - The Source hypothesis comparison weighs DES-1 against ALT-1 and concludes "It cannot decide between the two".
  - P-2026-28 and P-2026-26 rate ALT-1 `Cannot distinguish (indirect; weak)` when they make the same kind of comparison.
- **Why it matters:** this is a consistency issue only. Neither value is directional.
- **Exact correction:** set ALT-1 to `Cannot distinguish (indirect; weak)`, keeping the row's reason: "Rare new breaks in both commit groups are compatible with existing practice holding stated boundaries; with this sample the paper cannot say more."

### N4. The registry row labels pooled rates as the within-project comparison

- **Location and text:** `evidence/SOURCES.md` row: "in an exploratory within-project comparison agent-assisted commits broke rules more often than other commits (0.29% against 0.16%; odds ratio 2.6, …)".
- **Source:** 0.29% and 0.16% are pooled rates ("Counted per 1,000 exposed commits", §4.3). Only the odds ratio is within-project.
- **Exact correction:** "in an exploratory comparison agent-assisted commits broke rules more often than other commits (0.29% against 0.16% pooled; within-project odds ratio 2.6, 95% interval 0.7 to 10.2)".

## What I checked and found correct

- **Identity and version.** Title, authors, University of Victoria affiliation, arXiv v1 as the only version, and the 23 November 2026 submission date are correct. The register date (24 November) is recorded as a difference. The Empirical Software Engineering manuscript template is noted with no acceptance stated, and preprint status is recorded. Page count and hash match.
- **Quotations.** Every quotation the brief attributes to the paper matches the original verbatim after normalisation. The script's misses are only repository strings (states, register wording, file names) and the DES-2 card phrase "architectural checks", which the card does contain.
- **Locators.** Every locator was checked by hand: abstract, §1, §3.2, §3.3, §3.4, §3.6, §3.7, §4.1, §4.2, §4.3, §5.3, §5.4, §5.6, §6, and Statements and Declarations. All are correct.
- **Transcribed numbers.** Every transcribed number, interval and count in the brief and on every summary surface matches the paper's text, tables and Figure 6. This includes:
  - 36,710; 3,346/3,602; 41,090; 300/100; 1,645; 184 rules in 115 projects; 7,480/1,728.
  - 2.2% (1.9–2.6) and 3.5% (2.7–4.6); 61%/39%; median 59 days.
  - 33/51/50; 5 of 40; 26 of 33; 30 flagged, 14 confirmed (5 and 9); 100 unflagged commits.
  - OR 2.6 (0.7–10.2, p = 0.21); 2.4 (0.9–6.5); 2.7 (0.7–10.3); 1.9–5.4; about 54,000; 2.9 and 1.6; 29 repairs, 2 agent-assisted, about 7 expected.
  - 3 of 53 sampled other commits with a trace; 67 days.
- **Derived calculations.** All recompute correctly; M1 concerns only the inference drawn from one of them.
- **Balance.** Favourable results (path accuracy, fixes), adverse results (rules broken when written, persistence), null or imprecise results (the commit comparison) and limiting results are all reported.
- **Nonsignificance.** It is not read as equivalence or as a difference on any surface: the brief, the registry row, the index line, REFERENCES and CHANGELOG all say "not significant" or quote the authors' "neither" framing.
- **Quantifying words.** "Close to one in five" (18%; the paper says "Almost one in five"), "mostly accurate", "rare", "about half" (176 of 357 rule sentences checkable; §6 "About half") and "mostly predates" (26 of 33) are all supported.
- **Separation.** The authors' interpretation (abstract maxim, §5.3 two readings, §5.4 intent debt, §5.6 recommendations) is kept apart from the findings.
- **Hypothesis directions.**
  - DES-1 `Cannot distinguish (indirect; weak)` fits the card's chain (exposure through coupling to later effort) and matches the P-2026-26 and P-2026-28 precedent.
  - DES-2, ALT-5 and DEBT-1 `Context` are justified by the cards' wording: the remedy is not tested, selection and generalisation limits apply, and no cost is measured.
  - The Source hypothesis comparison neither claims nor overstates discrimination.
- **Source strength.**
  - Design: "observational with controls" for the within-project stratified commit comparison is a defensible reading of the rubric. The brief correctly says the path-claim and rule-status results are descriptive. With two major concerns, or a descriptive design, the rubric gives `Weak` either way, so the choice has no downstream effect.
  - Confounding Major: quote correct, and only project is held fixed. Precision Major: an interval of 0.7–10.2 on 14 events.
  - Selection Minor and Measurement Minor: the reasons are supported (§3.10 and §6 on the second reviewer seeing the labels, shared LLM errors, missed breaks).
  - Conflict of interest `No concern`: supported by "Funding. Not applicable." and "The authors declare that they have no competing interests."
  - Transparency Minor: a replication package is linked but was not opened.
- **Dependence note.**
  - [46] is Larsen and Moghaddam, registered as P-2026-28, cited for "no change in the number of architectural smells". [31] is Galster et al., the project dataset, which is not registered.
  - I searched the whole reference list against `evidence/SOURCES.md` and found no other registered source. Denisov-Blanch et al. [24] is a different paper from P-2026-12. AIDev [48] is cited only as related work and is not registered.
- **States and metadata.**
  - States are `Reviewed brief` / `In progress` / `—` in both the brief front matter and the registry. `Current use` is `REFERENCES.md`.
  - The index line, REFERENCES entry and CHANGELOG entry are consistent with the brief, apart from N4.
  - The work record has one new file and its declared surfaces are consistent.
  - Validator, evidence-state check and RI verify all pass. Report and protocols are unchanged. The prior-use search found no hits.

## Limits of this review

- The replication package and the dataset were not opened, and nothing in them was checked.
- I did not check whether the paper has a published journal version.
- The figures are read from the rendered PDF (page 23 in full) and the text extraction. Other figures were checked only for captions and printed numbers.
- Unit tests and the Repository Gate were not run; only the three checks the task named were run.
- I share a model family with the author and, as disclosed above, the same model the study used as a tool. The cluster's model-diversity check is not provided by this review.
