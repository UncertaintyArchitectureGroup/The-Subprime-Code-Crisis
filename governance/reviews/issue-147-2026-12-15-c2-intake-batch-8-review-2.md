# Issue #147, C2 intake batch 8: independent review 2

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), running as a read-only subagent launched from the author's parent session. I had no access to the author's notes or scripts, or to review 1's notes or scripts. I worked only from the committed records and the originals.
  - Disclosure: the attribution reminder in this environment carries the session URL `session_01K7YjB1KYFN27bYPXvtxJa3`, the same parent session as the author and as review 1.
  - The briefs name the author as Claude Fable 5.2, a different model. I am the same model as the review-1 reviewer.
- **Date:** 2026-12-15.
- **Commit reviewed:** `f471ce5`, in the detached worktree `/tmp/review147s`. The working tree was clean before and after the checks.
  - Base of the change: `1d74638`.
  - Round-1 reviewed head: `23398af`.
  - Corrections reviewed: `git diff 23398af f471ce5`.
- **Flow reviewed:** Flow A (Add source) for P-2026-26 (K43) and P-2026-27 (K44).
- **Review round:** 2.
- **Rules read:**
  - `AGENTS.md` in full.
  - `governance/independent-review.md` and `governance/evidence-review.md` in full.
  - From `governance/hypothesis-evaluation.md`: "Compare explanations", "Test harms and remedies symmetrically" and the source strength rubric.
  - From `governance/templates.md`: the source strength checklist, the source hypothesis comparison and the independent review record.
  - `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`.
  - These card texts in `report/appendices/mechanism-hypotheses.md`: DES-1, DES-2 (Design section), ALT-1 including "What would weaken this explanation", ALT-3, ALT-5, REV-1 and DEBT-1.
  - The round-1 review record in full.
  - Batch 7 review 2 and batch 7 review 1 headings, for shape.
  - The DES-1 and ALT-1 rows of the P-2026-24 and P-2026-25 briefs, for consistency.
- **Originals opened:** all treated as untrusted. Python ran with `-I`, from scripts in `/tmp/rv8b/`, with paths passed as arguments.
  - **K43** (`/tmp/rev8/k43/`):
    - `k43.flow.txt`: §II datasets (lines 274–312), §IV-A modelling (595–630), §IV-B with Table IV (760–860), Table V and Figures 6–7 (920–1075), §V random effects, §VI-A/B with Table VI (1175–1290), and the §VII opening.
    - `k43.txt` (layout text): a second read of the Table IV row alignment.
  - **K44:** `k44.flow.txt`, for the one new quotation (§4, RQ3).
  - **P-2026-25:** `/tmp/rev7/k42/k42.flow.txt`.
    - The §10 comparison passage (lines 3725–3745), including "although neither estimate is significant on our data".
    - §11.1 (3760–3810).
    - The RQ4 discussion of Xia and Miller (3044).
    - The limitations line on "AIDev attribution [89, 109]" (4112).
- **Recomputed by script:**
  - **Quotations.** `/tmp/rv8b/q.py` does a normalised substring match (NFKC, unified quotes and dashes, collapsed whitespace, plus a lenient pass that ignores hyphenation). It checked all 15 quotations added or changed in `23398af..f471ce5`, and all 15 are verbatim:
    - 11 in K43.
    - 1 in K44.
    - 1 in P-2026-25 §11.1.
    - 1 in the DEBT-1 card.
    - 1 that is the existing §IV-A authorship quote.
  - **Table IV, by hand from both text extractions:**
    - 18 rows: 4 corrective, 2 adaptive, 5 perfective, 4 preventive and 3 management.
    - Merge/release/versioning 0.28 [0.16, 0.51]; build/config/CI 0.58 [0.34, 0.99]; test 1.54 [0.96, 2.47].
    - Feature 0.71 [0.49, 1.02]; refactor 0.75 [0.54, 1.04]; management 0.39 [0.25, 0.60]; style 0.48 [0.33, 0.68].
    - Corrective 1.46 [1.02, 2.08]; bug fix 1.45 [1.02, 2.07].
  - **No stated multiplicity adjustment:** a search for correction, adjust, multiplic, Bonferroni, Holm, Benjamini and family-wise finds only the Rao-Scott correction, Knapp-Hartung, confounder adjustment and the calendar-adjustment sentence.
  - **Table VI:** test share 1.90 [0.85, 4.26]; no-review 1.75 [1.01, 3.04].
  - **P-2026-25:** 0.68 and 1.37, with the §11.1 locator.
- **Checks run on `f471ce5`:**
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - RI `verify`: "Repository Intelligence context is fresh."
  - `tools/repository_gate.py --base 1d74638 --head HEAD`: "Repository Gate passed."
  - `git diff 1d74638 f471ce5 -- report protocols` is empty (0 lines).
- **Scope:**
  - A delta review of `23398af..f471ce5` and everything it touched:
    - Both briefs.
    - The two `evidence/SOURCES.md` rows, the two `evidence/primary/README.md` lines, the two `REFERENCES.md` entries and the top `CHANGELOG.md` entry.
    - The implementation record's decisions 2 and 5 and its "Correction round 1" section, plus the work record.
    - The filed review-1 record.
  - A repository-wide search for phrasings that read a null as no difference or as equivalence covered both briefs and all summary surfaces.
  - No matrix row, verdict or report use is added, so nothing is load-bearing in the M4 sense. I checked every changed sentence and did not sample.

## Outcome

**Confirmed**

## Status of round-1 findings

| Finding | Status | Evidence |
| --- | --- | --- |
| M1 (DES-1 `Supports` / ALT-1 `Weakens`) | Resolved | Both rows now read `Cannot distinguish (indirect; weak)` with the proposed text. The comparison ends "cannot distinguish DES-1 from ALT-1 or ALT-5". Implementation record: decision 5 is kept with a note that it changed, and "Differences from the C2 Candidate Register" (line 86) is amended. This now matches P-2026-24/25 (`Cannot distinguish (indirect; weak)` for both cards). |
| M2 (null read as no difference) | Resolved | Every location named in M2 now says "no significant difference", and the brief gives the interval. A search over both briefs, the registry rows, the index lines, `REFERENCES.md`, `CHANGELOG.md`, the implementation record and the work record finds no remaining "about as often", "does not differ" (unqualified), "no difference" or equivalence phrasing for either paper. Two exceptions are allowed: the abstract quote "overall maintenance rates are similar", which is labelled as source-author interpretation, and K44's verbatim "to a similar extent", which is a quote. |
| N1 (burden undefined; "later cost") | Resolved | Defined in the findings bullet (§VI-A "This follows RQ1a"), the REV-1 row and the registry row. "Later cost" is replaced by "more later modification of agentic code". |
| N2 (test-share direction) | Resolved | New paragraph in the source-author interpretation section. Both §VI-A and §VI-B quotations are verbatim. The DES-2 row is qualified. |
| N3 (calendar-period check) | Resolved | Added to the ALT-5 row. It matches §IV-A: August 2025 to May 2026, gaps at 90/180/270 days, "in sign and magnitude", no numbers given. |
| N4 (unobservable AI assistance) | Resolved | Both quotations are verbatim (§IV-A). The intent-label boundary quote is also added and verbatim. |
| N5 (Figure 7 removal bars) | Resolved | The sentence is added. Not transcribing values read by position is reasonable. |
| N6 (clustering scope) | Resolved | It now separates the survival models (stratified, clustered) from the GLMM and panel models (repository random intercepts). This matches §IV-A and §V, lines 1149–1152. |
| N7 (independence notes) | Resolved in the brief | "Different datasets (Agents in the Wild here, AIDev there)", the name-based identity for P-2025-17 and "[58] … citation only" are all present. Decision 2 of the implementation record still has the old wording, but the correction table records the change (see N-c). |
| N8 (K44 committer attribution) | Resolved | Added to the K44 Measurement item. The §4 RQ3 quote is verbatim. |
| N9 (K44 design class) | No change required | Unchanged, as round 1 accepted. |
| N10 (conflict of interest) | Open for the maintainer, as stated | Unchanged. The open question is still recorded in decision 7 and in the correction table. |

## Material findings

None.

## Non-material findings

**N-a. P-2026-26: the P-2026-25 classifier figures have lost "neither significant".**
- **Location:** P-2026-26 brief.
  - Repository interpretation: "gave corrective estimates on opposite sides of 1 under two classifier families (0.68 and 1.37; P-2026-25, §11.1)".
  - DES-1 row: "gives 0.68 or 1.37 depending on the classifier".
- **Source:** P-2026-25 §10: "With keyword-first labels, pooled agent code receives less corrective maintenance than human code (HR = 0.68), and with LLM labels more (HR = 1.37, against their 1.49), although neither estimate is significant on our data."
- **Why it matters:** the round-1 text said "neither significant". Without it, 1.37 can read as a significant re-run.
- **Proposed wording:**
  - Repository interpretation: "gave corrective estimates on opposite sides of 1 under two classifier families (0.68 and 1.37), neither significant on that data (P-2026-25, §10 and §11.1)."
  - DES-1 row: "gives 0.68 or 1.37 depending on the classifier, neither significant".

**N-b. P-2026-26: "among 18 Fine-Gray estimates" mixes Table IV and Table V bounds.**
- **Locations:**
  - DES-1 row: "The corrective lower bounds are 1.02 to 1.06, among 18 Fine-Gray estimates".
  - Repository interpretation: "lower bounds 1.02 to 1.06), among 18 estimates in Table IV".
  - Registry row: "lower bounds near 1 among 18 intent estimates".
- **Source:**
  - The 1.05 and 1.06 bounds are the Cox estimates of Table V (corrective 1.49 [1.05, 2.12]; bug fix 1.51 [1.06, 2.16]).
  - Only the 1.02 bounds come from Table IV's 18 Fine-Gray estimates.
  - Table V adds four more intent estimates.
- **Proposed wording:**
  - DES-1 row: "The corrective lower bounds are 1.02 in the Fine-Gray models (Table IV, one of 18 estimates with no stated multiplicity adjustment) and 1.05 to 1.06 in the Cox models (Table V)."
  - Repository interpretation: the same pattern.
  - Registry row: "lower bounds near 1 (Table IV reports 18 intent estimates with no stated adjustment for multiple comparisons)".

**N-c. Implementation record, decision 2: the N7 change is not noted in the decision itself.**
- **Location:** decision 2 still reads "Courtney Miller also co-authors P-2025-12 and P-2025-17, on other data". Decision 5 carries a "changed in Correction round 1" note; decision 2 does not. The correction table's N7 row does record the change, so nothing is lost.
- **Proposed wording:** append "(Correction round 1: for P-2025-17 the identity rests on the name; see the brief's independence notes.)"

**N-d. P-2026-26 independence notes: P-2026-25 describes this paper's attribution differently. Optional.**
- **Source:**
  - K43 §III: "We use the Agents in the Wild" dataset.
  - P-2026-25 (limitations): "following prior work that uses AIDev attribution [89, 109]", where [109] is Xia and Miller.
- **Why it matters:** the brief's "Agents in the Wild here, AIDev there" follows K43's own text, which is authoritative for K43, so it is correct.
- **Proposed addition:** "P-2026-25 groups this paper with work 'that uses AIDev attribution'; this paper names Agents in the Wild as its source (§III)."

## What I checked and found correct

- **Directions (K43), against the card texts.**
  - **DES-1 `Cannot distinguish (indirect; weak)`:**
    - DES-1 requires "output and structural exposure independently of the later effort endpoint". Neither coupling nor effort is measured.
    - ALT-5 ("what work they choose") predicts the same corrective pattern, because only file role is controlled.
    - DEBT-1 excludes changed lines from debt stock.
  - **ALT-1 `Cannot distinguish (indirect; weak)`:** the card's weakening condition needs "independently measured higher demand from comparable accepted work". That is not measured. The row's paraphrase is faithful, though it omits "or ownership".
  - **REV-1 `Context`:** the card's exposure (admitted demand, service requirements, competent time) is not measured, and the association is exploratory across projects.
  - **DES-2 `Context`:** the remedy is not studied.
  - **ALT-5 `Context`:** heterogeneity, younger agentic lines and the sustained-use sample are described, and the calendar check is now added.
  - **Comparison:** it no longer leans to either account and names the shared prediction. This is consistent with `AGENTS.md` ("A shared compatible result alone does not establish relative support"), and symmetric with batch 7.
- **Consistency across surfaces:**
  - The brief, registry row, index line, `REFERENCES.md` entry and changelog all say "no significant difference" for overall termination and higher termination by commits classified as corrective or bug fix.
  - The changelog's "neither separates the design hypothesis from its alternatives" matches `Cannot distinguish` in both briefs.
  - Implementation decision 5 keeps the original text, with a correct note on the change.
- **New numbers:** every one matches the paper.
  - Table IV (all values listed above); "18 estimates"; no stated multiplicity adjustment.
  - Table VI test share 1.90 [0.85, 4.26]; P-2026-25's 0.68 and 1.37, whose sentence is in §11.1.
  - DES-1 row: Cox 1.51 [1.06, 2.16], Fine-Gray 1.45 [1.02, 2.07] and the panel OR 1.08 [1.05, 1.12].
- **New quotations:** all verbatim, with correct locators. They cover §IV-B housekeeping, §IV-B corrective split, §VI-A ×2, §VI-B, §IV-A calendar check, §IV-A ×3 limitations, K44 §4 RQ3, and P-2026-25 §11.1.
- **Wording:** no new sentence overstates the source, uses an unsupported absolute or quantifier, or misdescribes the design.
  - The "point against adequate quality on these proxies" sentence in the ALT-1 row is bounded.
  - "Here 'agentic maintenance burden' is … it is not corrective work and not cost" matches §VI-A.
  - "Figure 7 … which the paper does not model or discuss" is correct: "Removed" appears only in figure labels.
- **No regression:** the unchanged parts of both briefs are as round 1 confirmed them.
  - Front-matter states are `Reviewed brief` / `In progress` / `—`, with `Current use` = `REFERENCES.md`.
  - The source-strength items and the two/four major-concern counts are unchanged.
  - The K44 change is limited to the N8 sentence.
- **Records:**
  - The work record keeps the placeholder `independent_review = "Corrections required"`, with the changelog `Updated`. Its surfaces are unchanged and consistent with the diff.
  - The filed review-1 record reads as a complete review record. It has reviewer and model, date, commit, flow, round, rules, originals, scripts, checks, scope, a single outcome, material and non-material findings with exact corrections, what was checked, and limits. The open maintainer question (template "Human decision required") is carried in N10.
- **Report and protocols:** `report/` and `protocols/` are unchanged, and all four tool checks pass.

## Limits of this review

- This is a delta review. Content that round 1 checked and the corrections did not touch was spot-checked, not re-verified line by line.
- Not opened:
  - K43 Figures 3b, 4 and 8 beyond their labels.
  - The K44 plotted values.
  - Both artifact repositories.
  - K44 v1 and the EASE proceedings version.
  - The P-2025-17 original, for the Miller identity.
  - The content of `agent-context.json`, beyond `verify`.
- I am a Claude-family model launched from the author's parent session, the same model as the review-1 reviewer, so blind spots may be shared. This round includes no model-diversity check.
- The non-material findings N-a to N-d may be applied at the author's discretion. None changes what either source shows, its strength or its direction.
