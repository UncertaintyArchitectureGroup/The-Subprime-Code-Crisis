# Issue #177 (HUM-3 matrices): third independent review (delta), part C

- Reviewer model ID: claude-sonnet-5-5. The author is claude-fable-5-2, so I am not the author. I am the same model as the round-two part C reviewer and as strength rater A, in a different session with no memory of either. I did not see the author's notes beyond the files named in the task.
- Date: 2026-12-17.
- Reviewed head: 1d106bf (branch issue-177-hum3-matrices, base main 95895fb). Worktree /tmp/rvh3c, read-only.
- Scope: the delta from ab8ba54 to 1d106bf, part C only. That is the card *Remedy* bullets, the implementation record's *Directions, Remedy* paragraph, and its entries for D-2025-11, P-2026-19 and P-2026-29. I also checked the P-2026-11 `current_use`, registry row and brief location list (task item 4).

## Outcome: Corrections required

I found one material finding (1) and two non-material findings (2, 3). The Kaufman response-time wording and the other second-round fixes hold. The new sentence "None of the five studies reviews output known to be produced with AI assistance" is contradicted by a source in the same bullet.

## What I read

Read in full, from disk, first line to last:
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `.claude/skills/validator-pitfalls/SKILL.md`
- `AGENTS.md` (511 lines)
- `governance/independent-review.md`
- `research/hypotheses/HUM-3/card.md` (348 lines) and the three `matrix-*.md` files
- The second-round part C report (226 lines)
- The five briefs of my part, each in full:
  - P-2026-13, `2026-kaufman-llm-assertion-judgment.md` (260 lines)
  - P-2026-08, `2026-crupi-manual-vs-automated-review.md` (236)
  - P-2026-17, `2026-broccia-llm-requirements-inspection.md` (266)
  - P-2024-03, `2024-cihan-automated-code-review.md` (208)
  - P-2026-07, `2026-du-llm-static-false-positives.md` (242)
- The whole diff ab8ba54..1d106bf:
  - The card, premise matrix, `evidence/SOURCES.md`, the P-2026-11 brief, CHANGELOG, work record, pre-registration, implementation record, register and RI JSON diffs, in full.
  - The new round-two part A and part B reports, by reading them. A few very long lines of part B were first shown cut at 400 characters, and I then read the cut tails.
  - The part C report is the one I read as my own.

Read in part:
- `governance/hypothesis-evaluation.md`: lines 255–644 only. That is the vocabulary, *Direction and certainty*, *Evidence matrix*, *Source strength rubric* and *Derived verdicts*. I read the heading list of the rest, and did not read lines 1–254 or 645–746. They are outside the sections named in the task.
- Partial, as the task directed: the bearing and findings sections only of D-2025-11 (`evidence/documentary/2025-github-code-review-ownership.md`, lines 68–145), P-2026-19 (`2026-onagh-specification-explicitness.md`, lines 61–195) and P-2026-29 (`2026-eun-boundary-contracts-pilot.md`, lines 66–215). I did not read their strength, audit or review-history sections.
- The He et al. brief (P-2026-12; part A's source): lines 140–215 and greps, to check finding 1.

## Commands and originals

- Run in the worktree:
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: passed.
  - `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
  - `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 95895fb --head HEAD`: passed.
  - RI `verify`: fresh.
- I did not rerun the unit tests.
- E7, `python3 tools/claim_check.py <brief> --source <text>`:

| Brief | Text (SHA-256 prefix) | Quotes | Numbers |
| --- | --- | --- | --- |
| P-2026-17 | `/tmp/src/2608.21298/flow.txt` (17902b37…c899a8) | 11 found, 0 not found | 33 found, 0 not found |
| P-2026-13 | raw pdftotext in `/tmp/rv2c_src/raw_2607.08885v1.txt` (340b6eaa…) | 14 found, 1 not found | 44 found, 3 not found |
| P-2024-03 | `/tmp/rv2c_src/raw_2412.18531v2.txt` (d9820253…) | 3 found, 3 not found | 25 found, 0 not found |
| P-2026-08 | `/tmp/rv2c_src/raw_2602.11925v1.txt` (cbf7209b…) | 7 found, 0 not found | 46 found, 2 not found |
| P-2026-07 | `/tmp/rv2c_src/raw_2601.18844v1.txt` (34345d80…) | 7 found, 0 not found | 59 found, 0 not found |

  - These counts equal the round-two reviewer's, and the briefs are unchanged since. The misses are the known ones: a GPT-4 hyphenation, the printed 123.0 and 97.1, derived Crupi counts, and the P-2024-03 paraphrased quotes (round-one F5, outside this change).
  - Only the P-2026-17 text is a supplied copy. The other four are PDF conversions that an earlier reviewer left in `/tmp/rv2c_src`. I treated them as untrusted data and ran only `claim_check.py` and `grep` on them.
- Originals:
  - Kaufman (`/tmp/rv2c_src/2607.08885v1.txt`, SHA-256 e7ac9e6a…). The response-time sentence reads "Comment condition also affected response time (p = 0.022) … emmeans = 94.3, 114.5, 105.3, 109.6, 111.8 for no comment, exact comment, incorrect comment, over-specified comment, and under-specified comment". I grepped for pairwise, post hoc, Tukey, "95%", "confidence interval" and "standard error", and found no pairwise test or interval for response time.
  - Broccia (`/tmp/src/2608.21298/flow.txt`). §3.3 says the documents were "extended versions of two documents previously used in [58]" and that "one of the authors extended" them. Nothing says an LLM produced them.
- Not opened: no byte-level original of Crupi, Cihan or Du beyond those PDF conversions. D-2025-11, P-2026-19 and P-2026-29 were checked against their briefs only, and no original was opened.

## Second-round part C findings: status

| Round-two finding | Status |
| --- | --- |
| 1. Stale reason in the implementation record (neighbour list) | Resolved. The *Remedy* paragraph now follows the proposed fix: Crupi has "no receiver and no time" and Broccia used "documents not produced by AI, with overlapping intervals and no later outcome". It states that the neighbour list was written after the results were known. It matches the briefs and the cards. |
| 2. Kaufman response-time wording | Resolved, and the author's difference is acceptable. The card now says "estimated mean responses were longer with a comment (94.3 s with no comment against 105.3–114.5 s with one; p = 0.022 for the comment condition overall, with no pairwise tests or intervals printed)". All figures match the brief and the original. The author did not add "even exact ones" because it was not checked. The omission is conservative, and the brief supports the phrase anyway (brief line 121). No "no effect" wording is used. |
| 3. D-2025-11, P-2026-19, P-2026-29 not listed as considered | Resolved in substance, with one non-material wording point (finding 3). |
| 4. Context mismatch stated for Broccia only | Not resolved. The sentence was added with the qualifier "by a receiver using the tool" dropped. As worded, it is contradicted by the brief of P-2026-12 (finding 1). The author's stated differences do not mention this change (finding 2). |

## Findings

**1. MATERIAL. The new absence sentence is contradicted by a source in the bullet it sits in.**
- File and lines: `research/hypotheses/HUM-3/card.md`, lines 287–289. The same text is in the built `report/appendices/mechanism-hypotheses.md`, lines 3452–3454.
- Text: "None of the five studies reviews output known to be produced with AI assistance, which is the remedy's own context. The rows are therefore `Cannot distinguish`."
- Problem:
  - The bullet "AI tools for the receiving role" discusses five sources: Crupi, Broccia, Cihan, Du and He et al. The sentence does not say which five it means.
  - The He et al. brief (`evidence/primary/2026-he-enterprise-2x-mandate.md`, lines 188–190 and 244) reports that human and automated review covered AI-labelled pull requests (the `created-by-ai` label). It reports review lead time +0.140 pooled and +0.181 post-mandate for AI-labelled pull requests, and automated review rising from ~19% to ~84%. So He et al. does review output known to be produced with AI assistance. The card's own *Mechanism* bullet says "longer review lead time for AI-labelled pull requests".
  - If the five instead include Kaufman, the original and brief say the stimuli were LLM-generated postconditions (P-2026-13, abstract and §3).
  - The round-two part C reviewer proposed the qualifier "by a receiver using the tool", which makes the sentence true. The author dropped it and recorded no reason. Without it, the sentence asserts an absence that the registered briefs contradict. It also mis-describes what the He et al. row observes.
  - The verdict and the `Cannot distinguish` rows are not affected.
  - It is material because a reader would be misled about what a source in the bullet found.
  - For the four named sources the claim holds, and the card's wording is "known to be":
    - Crupi: the brief says "ordinary merged PRs".
    - Cihan: the brief says "the paper does not say whether the reviewed code was written with AI assistance".
    - Broccia: original §3.3.
    - Du: static-analysis alarms on company code. Its brief does not say the code was AI-produced.
- Exact fix: in `research/hypotheses/HUM-3/card.md`, replace "None of the five studies reviews output known to be produced with AI assistance, which is the remedy's own context." with:
  "Crupi et al., Broccia et al., Cihan et al. and Du et al. do not review output known to be produced with AI assistance by a receiver using the tool, which is the remedy's own context; He et al. observe AI-labelled pull requests under automated and human review, without comparing receivers with and without a tool."
  Then run `python3 tools/hypothesis_register.py build`, then the RI `build` and `verify`.

**2. Non-material. The implementation record omits one difference from the proposed fix.**
- File and lines: `governance/reviews/issue-177-2026-12-17-hum3-matrices-implementation.md`, the paragraph "Non-material findings: applied (… part C, 1 to 4), with these differences".
- Problem: it lists only "Part C, 2: the words 'even exact ones' were not added". The part C finding 4 text was also applied without "by a receiver using the tool", and the record does not say so. This is the change behind finding 1.
- Fix: once finding 1 is fixed, nothing more is needed. Otherwise add "Part C, 4: the qualifier 'by a receiver using the tool' was not applied" with a reason.
- Note: this file sits in a merged-record layer. Edit it only through the correction.

**3. Non-material. "The same holds for P-2026-19 and P-2026-29" is looser than the briefs.**
- File and lines: the implementation record, *Considered and not entered*, the P-2026-18 and P-2026-09 bullet. It says the nearest sources "neither measure a receiver's intake with a remedy against the unchanged workflow", and continues "The same holds for P-2026-19 and P-2026-29."
- Problem:
  - P-2026-19 does compare two specification templates with unchanged AI-assisted practice (condition G1, no specification). What it lacks is a receiver and intake. Its outcome is hidden-test failures of the generated code, and it reports no time.
  - P-2026-29 compares one agent with and without a contract, with no person reviewing.
  - "No receiver intake" holds for both. "Against the unchanged workflow" does not hold for P-2026-19.
  - The D-2025-11 line ("vendor commentary on AI pre-review, entered as `Cannot distinguish` / `Weak` in the REV-1 and REV-2 matrices") is correct. I confirmed both rows (`research/hypotheses/REV-1/matrix-demand-capacity-mechanism.md` line 19; `research/hypotheses/REV-2/matrix-specified-combination.md` line 15).
- Fix: replace "The same holds for P-2026-19 and P-2026-29." with "Neither P-2026-19 (two specification templates against unchanged AI-assisted practice, outcome hidden-test failures, no receiver) nor P-2026-29 (an agent with and without a contract, no person reviewing) measures a receiver's intake."

## Other checks on the delta

1. **Sentences and figures.**
   - The Kaufman figures and the "one laboratory task" wording are unchanged. The brief calls it a "controlled online experiment", which is a pre-existing imprecision outside the delta.
   - The new *Remedy* paragraph in the record does not call a nonsignificant result "no effect".
   - It treats favourable, null and contrary rows alike: all six rows are `Cannot distinguish`.
2. **No matrix row, strength or verdict changed.**
   - `matrix-remedy.md` and `matrix-mechanism.md` are untouched by the delta.
   - `matrix-premise.md` changes only its `post hoc` text (part A). The assessment line and pre-registration line are still valid: the validator and `hypothesis_register.py check` pass, `risk of bias` is among the downgrades, and E1 and E5 hold.
   - The remedy stays `Open`, `Not assessed`, 6 rows with 0 `Supports`.
3. **P-2026-11 use (task item 4).**
   - The three surfaces agree. The brief front matter `current_use` and the registry row (`REFERENCES.md`, `report/appendices/mechanism-hypotheses.md`) match. The brief's location list gains a bullet for the register.
   - State and date are unchanged. It stays `Verified` / 2026-11-29 with no new `verification_id`. `governance/repository-contract.toml` line 128 lists the register as a non-resetting `Current use`, and the brief says so.
   - The card names P-2026-11 in the mechanism *Self-check* bullet, and the bullet says it is not a matrix row.
   - The CHANGELOG line, the RI and the work record (the `source-registry` and `evidence` surface notes were removed) are consistent. The Gate passed.
4. **Sample.** In addition to the full check of every added sentence in my part, I checked these other uses, chosen by me: the Crupi 43% figure (115 of 269) and "authors treat the tool as an addition" in the *Remedy* bullet; the Du "authors' own technique; the other hybrid removed 84–96%" clause; the pre-registration *Post hoc changes* paragraph; the CHANGELOG addition.

**Outcome: Corrections required.** Finding 1 is material. Findings 2 and 3 are non-material. A repeat review need check only the corrected sentence, the rebuilt register and RI, and the implementation record text.

This is the third review round of this change. Under the round limit of `governance/independent-review.md`, the maintainer decides how the correction is handled.
