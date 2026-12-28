# Issue #236, step 4 (first part): independent review 1, part A — P-2026-13

**Outcome for part A: `Corrections required`.** The paper's results by comment condition are recorded completely and correctly. There are two material findings, both small statements in the brief that are false. No value, matrix row, strength, state or flow condition is wrong.

## Reviewer, author, head

- **Reviewer:** independent reviewer, `claude-sonnet-5-6`, a Claude-family model, clean context. Attribution session `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Author:** `claude-opus-5-6` (source-review session, which rewrote the brief; a second session added sentences and wrote the other files). The November brief was written and reviewed by other Claude sessions.
- **Limit on independence:** my model made one of the two labellings and one of the two strength ratings of the HUM-3 rows on 2026-12-26, among them the row of this source.
- **Finished:** 2026-12-28, about 14:10 UTC (last `date -u`: 14:09:30, before writing this report).
- **Reviewed head / base:** `3418e76f319b4e9fcb5c29b624b9f29d62666000` / `3a30547836db3f55cc417dfb7dbebe72a233e03c`, worktree `/tmp/rv236s4-a1`. Clean after the review.

## Start-of-work declaration

- **Role:** `independent-reviewer`. Read-only, part A only. Issue #236 step 4; Flow D for P-2026-13.
- **Read in full from the worktree:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, the role file and both skills, `independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `evidence/README.md`, the brief at head and at base.
- **Read in part:**
  - `hypothesis-evaluation.md`: the two named sections, E1–E8 and the start of *Occurrence parts*.
  - `templates.md`: the named templates.
  - `evidence/SOURCES.md`: the diff and the P-2026-13 row.
  - Cards, `REV.md`, `TST.md` and records: the passages that name or bear on the source.
  - Implementation record: the output was truncated inside the appended task text, after item D; the body was read.
- **Harness injection:** it loaded `CLAUDE.md` and the two skill texts from `/home/user/the-subprime-code-crisis` by itself. I opened no file there and no author note.

## Original

- **Listing:** `https://arxiv.org/abs/2607.08885` (SHA-256 `0d0609b4…3a3c3`). v1 only; comments field "10 pages, 6 figures".
- **PDF:** `https://arxiv.org/pdf/2607.08885v1`, SHA-256 `9c01c70d7f469faea0b637584dee8d37e23f05303c286c0069aa20119311ce9c`, the same as the brief's. 12 pages.
- **Read:** all 12 pages as text and as 200 dpi page images, including Figures 1–6. Figures 4 and 5 print their values. Figure 6 has none.
- **Not opened:** the OSF package; the v1 HTML.

## Commands and results

| Command | Result |
| --- | --- |
| `claim_check.py <brief> --source v1.txt` (text SHA-256 `340b6eaa…5036f`) | Quotes 78 found, 3 not found. Numbers 263 found, 4 not found. Exit 1 |
| `repository_validator` | passed |
| `evidence_state_check` | passed |
| `hypothesis_register.py check` | register matches |
| RI `verify` | fresh |

- **Quotes not found (lines 304–306):** the three example comments of Figure 2. I compared them on the page 4 image; they are correct.
- **Numbers not found:** 860 (lines 231, 579, 690) and 719 (line 430). Both are the brief's own arithmetic and are correct.
- **Figure 4 by script (totals up to 860):** 269 / 95 / 174 / 181 is the only fit, sum 719.

## What I checked (items 1–9)

**1(a). No matrix change.** Under `research/` only `HUM-3/card.md`, `HUM-3/state.toml` and `nodes/REV.md` changed. No table row of the built register changed.

**1(b). Strength marks.** I would keep every class, mark and count that is there.

| Item | Judgment |
| --- | --- |
| Design | Keep: quasi-experimental, observational with controls, descriptive as assigned |
| Selection | Keep `Minor concern`; see matters for the maintainer |
| Confounding | Keep every mark, the change from `No concern` to `Minor` included (order and allocation not reported) |
| Measurement | Keep |
| Precision | Keep, the four new `Major concern` marks included |
| Conflict of interest, transparency | Keep `No concern` |
| Missing | The experience result has no class or mark (A-M1) |

**1(c). Rows that cite the source.**

| Matrix | Direction / strength |
| --- | --- |
| REV-1 (demand/capacity) | Cannot distinguish / Weak |
| REV-2 (specified combination) | Weakens / Weak |
| REV-2 (tested AI review aids) | Weakens / Weak |
| TST-1 | Cannot distinguish / Weak |
| TST-2 | Cannot distinguish / Weak |
| HUM-3 remedy | Weakens / — / Weak |

No rule at head obliged a label or strength change here. No rule changed, and the source, fit and direction of each row are unchanged. A stricter mark can only lower a strength, and all six are `Weak`. A brief change alone does not trigger E6.

**2. What participants were given.** The parts of a trial, their authorship, comment generation, the five definitions (verbatim), the examples and the statements on what participants could do all match the paper. I tested each "follows from the definitions" inference:

| Comment | Correct postcondition | Incorrect postcondition |
| --- | --- | --- |
| Exact | nothing wrong about the function: follows | carries the error: follows |
| Over-specified | "not reported" for the added constraint: right | fails wherever the postcondition fails, so carries the error: follows |
| Under-specified | nothing wrong: follows | "not reported": right |
| Incorrect | "not reported": right | "not reported": right |

Each inference is marked as the repository's own. Nothing wrong was concluded; small omissions are in A-N1 and A-N2.

**3. Results by comment condition.** I found these in the paper, and all are in the brief with the right number, reference and locator:

- **Accuracy:** 62.7% (none) and 54.3% (under-specified), no test. Under- against exact p = 0.037, OR = 0.58. Comments against none p > 0.1 (§1: p > 0.05).
- **Confidence:** 3.99 (none) against 4.25 (under-specified), p = 0.005.
- **Time:** 94.3, 114.5, 105.3, 109.6, 111.8 (none, exact, incorrect, over, under); one test, p = 0.022; no unit in that sentence.
- **By correctness:** only "these effects did not differ", with no statistic.

Every "not reported" and "no test reported" holds against a search of the whole paper. The brief gives no value that the paper does not.

**4. Other results.** The other numbers, quotations and locators are right, apart from the locator in A-N3. The old words in the table stood in the brief at `3a30547` ("as extracted" occurs nine times), and each new statement is right. Two changes of meaning are not listed (A-N5).

**5. Wording.** No non-detection is given as "no effect" in the brief. "No overall benefit" in the registry is the paper's own wording (A-N7). No repository inference is presented as the authors'.

**6. Uses.** I searched the ID, arXiv number, authors, family, "postcondition", "assertion", "about half" and "49%", and checked every use outside `governance/`.
- The changed sentences of `REV.md`, the card and the registry are true of the paper.
- The *Action* column matches the diff.
- **The "laboratory" entry:** what it says of the card and of the two briefs is true. It is a dated `post hoc` entry, which a record may take. It is not a size, threshold or level, so the named-late rule does not apply. It assumes one thing it does not say (A-N8).

**7. Flow and state.** Flow D is right: the source is unchanged and repository content that relies on it changed.
- `Reviewed brief` is right for this head, not `Needs re-review`. The playbook keeps it "unless the brief is inadequate", and otherwise routes through re-review work "rather than assuming adequacy".
- The old brief was inadequate for what step 4 needs (no condition definitions, some wording beyond the paper). The re-review work was in fact done: a full reading, a rewrite and this review. No merged state relies on the old brief as confirmed for the new use.
- The front matter, the registry and `verification_id` agree with the same-PR rule.
- The history notes agree with the linked records (A-N10).

**8. Records.** The statements in the implementation record, CHANGELOG and memory on this source agree with the brief and diff, except as below.
- "Strength marks are given for each named result" is untrue until A-M1 is applied.
- One inference for the maintainer is wrongly reasoned (A-N9).
- Commit `8f6da76` holds the brief with the stated SHA-256 `e23deed2…`, and the later diff is what is described.
- No record says that a review of this change was done or what it found.

**9.** See *Commands and results*. Tests and the gate belong to part B.

## Material findings

All paths are `evidence/primary/2026-kaufman-llm-assertion-judgment.md`.

### A-M1. One named result has no mark, and the count of unmarked-uncertainty results is wrong

- **Present text, lines 71–72:** "precision: from `Minor concern` to `Major concern` for the four results without any measure / of uncertainty; `Minor concern` as before for the others."
- **Present text, line 561:** "given for each named result."
- **Evidence:** the brief reports the experience result (line 462), and §6.3.1 (p. 7) gives no statistic for it. It is a fifth result without any measure of uncertainty. It has no design class, mark or count. No row relies on it, and a rater would default to `Major concern`, so no strength changes.
- **Exact replacement, lines 71–72:**
  > - precision: from `Minor concern` to `Major concern` for the four results of the comment and think-aloud analyses without any measure of uncertainty, and `Major concern` for the fifth such result, experience and LLM use against accuracy; `Minor concern` as before for the others.
- **Add, each as a new sub-bullet:**
  - Design, after line 573: "experience, Python expertise, assertion-writing experience and LLM use against accuracy (§6.3.1, p. 7): descriptive. None was set by design, and the paper names no analysis;"
  - Confounding, after line 595: "experience and LLM use against accuracy: Major concern. §6.3.1 (p. 7) names no model and no control;"
  - Measurement, after line 611: "experience and LLM use against accuracy: Minor concern. Self-reported (§5, pp. 5–6); the categories used in this analysis are not given;"
  - Precision, after line 636: "experience and LLM use against accuracy (§6.3.1, p. 7): Major concern. \"No evidence\" with no statistic;"
  - Counts, after line 666: "experience and LLM use against accuracy: descriptive; two (confounding, precision);"
- **Also:** in the design change listed at lines 63–65, add "experience and LLM use" to the descriptive results.

### A-M2. "The other briefs do not name the source" is false at head

- **Present text, lines 719–720:** "The root `README.md`, the report chapters, the protocols, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md` and the other briefs do not name the source."
- **Evidence:** `evidence/primary/2026-he-enterprise-2x-mandate.md` line 65 names P-2026-13. This same change added it.
- **Exact replacement:**
  > The root `README.md`, the report chapters, the protocols, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` do not name the source. Of the other briefs, only that of P-2026-12 names it, in its first section, to say that one review serves both briefs; it uses none of its findings.

## Non-material points

- **A-N1. Analysis, lines 239–241.** Append: "Completeness ratings by correctness use a Wilcoxon rank-sum test and the construction patterns χ² tests (§6.3, p. 7), not mixed-effects models. The paper says that the pre-registered analyses are three mixed-effects models that jointly estimate all effects, rather than requiring separate post hoc comparisons (§4.1, p. 5)."
- **A-N2. Think-aloud, line 466.** Append: "In 31 of the 50 responses participants went top-down, first reading the docstring or comment and then parsing the code (§6.4, pp. 7–8)."
- **A-N3. Line 365.** 133.5 s is only in §5. Replace "a mean of 133.5 seconds for a question (§5, p. 5; §6.1, p. 6)" with "a mean of 133.5 seconds for a question (§5, p. 5), and 123.0 s and 97.1 s (§6.1, p. 6)".
- **A-N4. Line 508.** No reference condition is named. Replace "With generated natural-language comments no difference" with "With generated natural-language comments, against no comment, no difference".
- **A-N5. Old/now table (first section).** Add two rows:
  - "ALT-6b: \"no meaningful added benefit\"" → "No added benefit in judgment accuracy was detected; no margin was set".
  - "Completeness ratings tracked mutation-based completeness" → "For correct postconditions only".
- **A-N6. `research/hypotheses/nodes/REV.md`.**
  - Line 107: "so the gap was" has no antecedent. Use "so this quality gap was", then rebuild the register.
  - Unlike that passage, the reworded REV-2 sentences in the dated 2026-11-29 paragraph carry no note. Add "(Kaufman et al. reworded on 2026-12-28.)" after them.
- **A-N7. Short summaries.**
  - `evidence/SOURCES.md` line 69: "generated comments no overall benefit" → "no overall accuracy benefit of generated comments detected".
  - `evidence/primary/README.md` line 45: "comments no overall help" → "no overall accuracy benefit of comments detected".
- **A-N8. Pre-registration record, line 133.**
  - "calls that study" can be read as P-2026-13. Use "calls its own study".
  - The entry treats P-2026-40's answers to questions about code as a "judgement task" without saying so. Add: "The entry does not define \"judgement task\"; both labellers of 2026-12-26 read the answers of P-2026-40 as one."
- **A-N9. Implementation record, lines 271–274.**
  - The reason given is wrong. A wrong assertion is *asserted* by an exact or over-specified comment on an incorrect postcondition, not by an "incorrect comment", which need not state the error.
  - Replace the first two sentences with: "The paper reports no accuracy by comment condition for incorrect postconditions alone, and none at all for exact, over-specified or incorrect comments. So it does not show whether people accept a wrong assertion more often when a comment asserts it, which is one of the two forms of the predicted move in the approved entry."
- **A-N10. Brief, history note of 2026-11-29 (line 158).** Before "The pull request (#156) merged", add: "The pull request then changed for another source (P-2026-15), and that delta was `Confirmed` for head `ad1f91b` ([record](../../governance/reviews/issue-153-2026-11-29-batch-b-review-4.md))."

## Matters for the maintainer

1. **Selection is a judgment call.** 737 responses are reported where 86 × 10 would give 860, so 123 (14%) are unexplained, with no split by condition. The rubric's "not stated who dropped out" could support `Major concern`. I would keep `Minor`, because participant exclusions and the rushed responses are stated. No current row strength depends on it.
2. **At the next labelling,** the remedy matrices' `Pre-registration` line will need its `post hoc` text to cover the split and the "laboratory" entry (E5).

## Limits

- I did not open the OSF package, so "not reported" means not in the PDF.
- I did not compare the v1 HTML.
- I could not verify the author sessions' accounts of what they read or in what order.
- Tests and the Repository Gate were not run (part B). The P-2026-12 material was not reviewed.
- All load-bearing uses outside `governance/` were checked, so I drew no one-in-five sample.
- Same model family as the author, plus the labelling and rating involvement stated above.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`.
- **Independent reviewer:** `claude-sonnet-5-6`.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, `session_01K7YjB1KYFN27bYPXvtxJa3`.
- **Access to the author's notes or session:** None.
- **Flow reviewed:** D (P-2026-13).
- **Materials independently checked:** see the declaration and items 1–9.
- **Originals opened:** arXiv 2607.08885 listing and v1 PDF; OSF and HTML unopened.
- **Numbers recomputed:** by script (claim check; Figure 4 counts) and by hand arithmetic (106 − 86, 260, 860, 61.6%).
- **Rival selection, predictions and diagnostic conclusions:** the brief's source comparison is history with a dated note; no row changed.
- **Full-check scope and sample:** every use outside `governance/`.
- **Review round:** 1.
- **verification_id confirmed:** none (`issue-236-2026-12-28-hum3-briefs-review` not confirmed).
- **Model-diversity check:** not part of this review.
- **Outcome:** `Corrections required`.
- **Discrepancies found:** A-M1, A-M2; A-N1 to A-N10.
- **Corrections completed:** none (read-only).
- **Human decision required:** none from part A.
- **Review date:** 2026-12-28.

**Outcome for part A: `Corrections required`**
