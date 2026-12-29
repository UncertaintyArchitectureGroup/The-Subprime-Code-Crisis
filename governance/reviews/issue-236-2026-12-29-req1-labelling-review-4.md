# Issue #236, REQ-1 labelled again: independent review 4

**Outcome: Confirmed.** I found no material finding. There are three non-material points, all wording.

- **Reviewer:** independent reviewer, `claude-sonnet-5-6`, a Claude-family model.
- **Author of the change and its records:** `claude-opus-5-6`.
- **Date, finish time:** 2026-12-29, 12:27:46 UTC (`date -u`); the report was written immediately afterwards.
- **Reviewed head:** `bca0045eea13ce0cc46c6464e361d1a5e4b5a10e`. **Base (`main`):** `68ddfc749523c82157bc97482128a5e272313e46`. GitHub showed the same two for PR #253, which was open and in draft.

## Start-of-work declaration

- **Role:** independent reviewer, read-only, worktree `/tmp/rv253-4`.
- **Read in full:** the task file; `AGENTS.md`; the role file; the `independent-review` skill (the `validator-pitfalls` skill was also loaded); `governance/independent-review.md`.
- **Read in the parts that apply:**
  - `governance/hypothesis-evaluation.md`: Consistent and Not informative, coherence line, derived verdicts, strength rubric.
  - The pre-registration record: opening, REQ-1 and post hoc changes.
- **Read after step 1, with some output truncated:** `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, the five registry rows, the matrix, the node, the labelling and implementation records, review 3, the rating record, the five briefs and the diff.
- **Read by search or in part only:** the reports file and reviews 1 and 2.

## Step 1: my labels, as written

File `/tmp/rv253-4-scratch/step1-labels.md`, SHA-256 `9c71d711b38d3256052c94fc9a467d33c1caf5bcad0fedb64b9e632627331ce4`, unchanged since it was written.

```
STEP 1 LABELS (written from the five originals and the pre-registration record only; matrix, briefs, node, register, records not yet opened)
Time written (UTC): 2026-12-29 12:23:21 UTC

Common reading. REQ-1 exposure: "fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored". Outcome: semantic errors or semantic rework per assigned change. Named neighbours: rated quality of a draft, perceived alignment, drafting time or cost, detection of ambiguity in a document, self-reported practice. "A result against the prediction from a source that does not measure the exposure is Not informative (no-exposure) whatever its result." Code order: no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population.

P-2023-04: Not informative (no-exposure).
 Deciding: III-B to III-D (ChatGPT answered six general Trustworthy-AI elicitation questions, "not for a particular system"; 30 expert responses; 5 other experts rated 36 responses on seven attributes 0-10). No mistaken assumption is identified, nothing is implemented. V: "even if the average scores of ChatGPT-generated requirements for Unambiguity and Feasibility are still higher than human-formulated requirements in the majority of instances"; IV-B: expert requirements outperform "in 4 out of 42 instances". So the named neighbour "rated quality of a draft" is measured with a comparison.
 Strongest alternative: Weakens (AI drafts rated as good or better than expert drafts, the ALT-1 pattern). Rejected: exposure not measured; also no test is printed.
 Other reading of exposure (exposure = fast AI drafting as such): the neighbour result would count against REQ-1 (Weakens at Weak, or mixed-results because four cells favour experts). It goes against the prediction, so a card that lists such rows should list it.

P-2025-17: Not informative (no-exposure).
 Deciding: 3 (survey of 885 PMs, 15 interviews, telemetry, one company); 4.1.2 "81% of ICs selected 'Strongly Agree' or 'Agree' ... Using GenAI often saves me time"; 72% quality; "the effort required to do their work hasn't decreased for most PMs (56%)"; 4.2.1 "hesitated with high-accountability work such as writing specifications or journey maps". No assumption, implementation error or rework is measured.
 Strongest alternative: no-measure (the percentages are agreement rates at one time with no threshold, which the level rule sends to no-measure). Not chosen because the source also reports accounts of changed drafting time and of practice around specifications (named neighbours). This is a close call; direction is the same.
 Other reading: none that would count for or against (no contrast on requirements).

P-2025-18: Not informative (no-exposure).
 Deciding: 3.1 (22 interviews, May-June 2025); Table 4 "Workflow Speed: Very fast ... / Slower" (as reported by participants); 4.3.4 "It also doesn't really know our product-specific rules." [P6]; 4.3.2 "It forgets what the outcome was supposed to be" [P15]; 4.3 "vibe coding was rarely used for production-level tasks" (4.3.1). Self-reported practice and speed only; no identified mistaken assumption, no rework measure.
 Strongest alternative: no-measure (interview accounts, no measure of rework). Not chosen: self-reported practice with a participant comparison to non-AI tools is a named neighbour.
 Other reading (exposure = prompt-driven prototyping that loses product rules): the accounts would at most be consistent with REQ-1 (neighbour, ALT rivals), not against. Stronger rival reading: these accounts are about generation losing context, not about unresolved assumptions in a drafted requirement.

P-2026-17: Not informative (no-exposure).
 Deciding: 1 and 3 (34 BSc students, crossover, inspect requirements with and without ChatGPT); 3.3 documents written from earlier ones with smells "injected" by an author; 4.2 "control group ... achieved about 8% higher F1-scores on average. The total uncertainty ... 95%-credibility intervals, still overlaps." ; abstract "LLM support negatively affects smell detection accuracy". The requirements were not drafted with AI; AI assisted inspection. Exposure absent.
 Strongest alternative: Consistent (neighbour = detection of ambiguity: AI support lowered detection, so unresolved issues would pass on). Rejected: exposure is drafting, which is absent; also the outcome is a macro F1 over nine smell types, only one of which is ambiguity. Second alternative: no-measure for the same reason; not chosen because requirements-smell detection covers ambiguity.
 Other reading (exposure = AI assistance anywhere in requirements work): would count in favour (neighbour), not against.

P-2026-20: Not informative (no-exposure).
 Deciding: III (Reddit, 21 interviews, 266 repositories); Finding 7 "specs made agent work more reliable, although they could not separate this benefit from improvements in models" with "better code with less debugging and rework"; Finding 8 "Intent did not become fully clear before implementation"; Finding 10 agents depart from specs and specs go stale; V-C "when one agent writes the spec, the code, and the tests, one misunderstanding can propagate to all three" (authors' argument, not an observation). No mistaken assumption is identified independently; no rework is measured.
 Strongest alternative: mixed-results (reported less rework against reported drift and verification debt). Rejected: no-exposure precedes. Also Weakens (the falsifier "lower semantic-error or rework rates with clearer assisted specifications"): rejected, self-reports with no identified exposure.
 Other reading (exposure = agent-drafted specification as such, or spec-driven versus direct prompting as clearer assisted specification): the self-reported reliability and rework accounts would count against REQ-1; the propagation sentence could not count for it, being argument.

Common observation: none of the five measures the registered exposure; a result against the prediction exists on another reading in P-2023-04 and P-2026-20.
```

## 1. Comparison with the matrix

| Source | My label | Matrix | Strength | Result |
|---|---|---|---|---|
| P-2026-17 | NI `no-exposure` | NI `no-exposure` | Weak | agree |
| P-2023-04 | NI `no-exposure` | NI `no-exposure` | Weak | agree |
| P-2026-20 | NI `no-exposure` | NI `no-measure` | Weak | code differs |
| P-2025-18 | NI `no-exposure` | NI `no-measure` | Weak | code differs |
| P-2025-17 | NI `no-exposure` | NI `no-measure` | Weak | code differs |

**The three differences.** I accept the matrix.
- The level rule sends to `no-measure` a level with no earlier period, comparison group, reference on the same items or registered threshold.
- A one-time interview or survey account has none of these four, and a participant's recollected "faster than before" is none of them on the literal text.
- `no-measure` precedes `no-exposure`.
- My step-1 reason for `no-exposure` counted such accounts as named neighbours. The rules do not say that this makes them a comparison. The labelling record already states this gap (finding 7, labeller B's hard pair), so it is a matter for the maintainer, not a defect.

## 2. Statements against the originals

- **Matrix rows, node, labelling record and register:** I found no misstatement about the five. One node phrase is loose (N1).
- **P-2023-04:** I had transcribed all 42 cells of Figure 3 from a rendered image.
  - ChatGPT is higher in 38 and experts in 4, with no ties.
  - The four are Q1 unambiguity and Q2, Q3 and Q6 feasibility.
  - The brief is right that the text's account of Q5 disagrees with the figure.
  - Unambiguity and feasibility are ChatGPT's two lowest attributes, as the brief says (see N2 on "most cells").
- **P-2026-17:** 34 students, the 8% F1 difference with overlapping intervals and the injected smells are correct.
- **P-2025-18:** 22 interviews and the named participant groups are correct.
- **P-2025-17:** 885, 73%, 81%, 72%, 56% and the statements attributed to respondents are correct.
- **P-2026-20:** the REQ-1 row of the brief is correct. The sentence on propagation is the authors' reasoning, and the brief says so (see N3).

**`claim_check`** on each brief against non-layout `pdftotext` text of its original:

| Source | Quotes found / not found | Numbers found / not found | Explanation of misses |
|---|---|---|---|
| P-2023-04 | 11 / 0 | 19 / 5 | 5.68, 5.80 (twice), 6.28, 6.40 are in Figure 3, which is an image; checked by eye |
| P-2025-17 | 40 / 0 | 53 / 0 | |
| P-2025-18 | 40 / 4 | 31 / 0 | the four quote a Notion product page (brief lines 277-281), not this paper; not checked |
| P-2026-17 | 11 / 0 | 33 / 0 | |
| P-2026-20 | 39 / 5 | 61 / 1 | one quote found by hand (split across columns); lines 292-295 quote the Google Cloud page D-2026-16, not checked; "02" is part of the ID P-2026-02 |

## 3. Strength

`Weak` is what the rubric gives for all five.
- Each measures at most a neighbour.
- P-2023-04, P-2025-17, P-2025-18 and P-2026-20 are descriptive with three or more major concerns.
- P-2026-17 is quasi-experimental with two major concerns (confounding, precision).

No new E6 rating is needed, since the only change for these rows is `Cannot distinguish` to `Not informative`.

## 4. Coherence line and verdict

- **Code changes** between `no-measure` and `no-exposure` change nothing in the line.
- **A change to Consistent, Weakens at Weak, or null** would change the counts in the line but not the verdict, which stays `Open`.
- **Only a `Supports` row** would move the verdict, and none of the five can plausibly be one.
- "11 not informative, null 0" is correct.

## The diff `228e605..bca0045`

- **The three points of review 3** are applied as it asked (N1 and N2 in the labelling record, N3 in the implementation record).
- **The added sentences** are true:
  - Reviews 1 to 3 did not open the four originals, and review 3 opened P-2023-04 for its ratings only.
  - The Codex comment on PR #253 (2026-12-29T12:16:28Z) names the four sources.
  - "Four of 42 cells" and "both named `Weakens`" are correct.
- **The work record's `independent_review = "Confirmed"`** matches review 3. It is to be set to this review's outcome, which is also `Confirmed`.
- **The added account of this review** as filling a gap, not starting a new correction round, is consistent with what I did.

## Commands and results

| Command (in `/tmp/rv253-4`) | Result |
|---|---|
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| `python3 tools/hypothesis_register.py check` | the appendix matches `research/hypotheses/` |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | context is fresh |
| `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 68ddfc749523c82157bc97482128a5e272313e46 --head HEAD` | "Repository Gate passed." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 471 tests, OK |

The worktree was clean after the runs. I edited, committed, pushed and commented nothing.

**Originals used** (all fetched with `curl`, HTTP 200; files in `/tmp/rv253-4-scratch/dl/`):

| Source | arXiv version | PDF SHA-256 |
|---|---|---|
| P-2023-04 | 2307.07381v1 | `0fed696bd801d3e29f1b2654a33034f035ef8be3e95e190c1e9d41c4c581dd68` |
| P-2025-17 | 2510.02504v1 | `5f1cef0bc28e6530675583980764e727d0fb75ab6a20a497ffa30950121b4586` |
| P-2025-18 | 2509.10652v3 | `833ad21daf0644f80caf12cf196e8dd7a42bb3943b79ec65bac085d614c594cf` |
| P-2026-17 | 2608.21298v1 | `ec69c332939790eedd79ea53692248700d7171436644cbf3fdef5fd4af6d1572` |
| P-2026-20 | 2608.25202v5 | `39b2f4d75267d0e69e1c68b6f105915ea5ea2c5b795aaf8453b0862d1723fcb6` |

## Material findings

None.

## Non-material points

**N1. A uniqueness phrase in the node is loose.**
- **Location:** `/tmp/rv253-4/research/hypotheses/nodes/REQ.md`, lines 187-188, built into `/tmp/rv253-4/report/appendices/mechanism-hypotheses.md`, lines 1517-1518.
- **Present text:** "The one that shows gaps in models' drafts (P-2025-16) observes nothing after the draft."
- **Why:** other registered sources also report omissions or incompleteness in model output. P-2023-04 §IV-B says ChatGPT's Q6 answer had no requirements on accountability, regulations or safety. The brief of P-2024-04 says ChatGPT's compact answers were often incomplete. Neither measures them against a real project's intent, so the conclusion of the paragraph holds.
- **Replacement:** "The one that finds requirements missing from models' drafts for a real project's feature (P-2025-16) observes nothing after the draft."
- **Also:** run `python3 tools/hypothesis_register.py build`, then rebuild the repository intelligence context.

**N2. "Most cells" hides that feasibility alone is half.**
- **Location:** `/tmp/rv253-4/evidence/primary/2023-ronanki-chatgpt-requirements-elicitation.md`, lines 135-137 and line 144. This change did not write this text.
- **Present text (lines 135-137):** "although on those too its averages were above the experts' in most cells."
- **Why:** unambiguity is higher in 5 of 6 cells and feasibility in 3 of 6, so "most" is true only jointly.
- **Replacement:** "although on those too its averages were above the experts' in 8 of the 12 cells (unambiguity 5 of 6, feasibility 3 of 6)."
- **Line 144:** replace "(still above the expert average in most cells)" with "(still above the expert average in 8 of those 12 cells)".

**N3. "No comparison group" leaves out one quoted comparison.**
- **Location:** `/tmp/rv253-4/governance/reviews/issue-236-2026-12-29-req1-labelling.md`, line 32.
- **Present text:** "Practitioner reports and repository counts at one time, no comparison group"
- **Why:** true of the study design. The paper does quote one team comparing spec-driven runs with direct prompting on tokens and time (R41; brief lines 149-150).
- **Replacement:** "Practitioner reports and repository counts at one time, no comparison group in the study design (one team's own comparison is quoted, brief, R41)"

## Matters for the maintainer

1. **Self-reported change.** The rules do not say whether a participant's own "faster" or "less rework than before" is a comparison. This decides the code of P-2026-20, P-2025-18 and P-2025-17, with no effect on any count or verdict.
2. **A consequence of that answer.** If such a report is a comparison, P-2026-20's reported "less debugging and rework" (Finding 7) and "rework avoided" (Finding 9) become results against the prediction. The card would then have to list them.

## Limits of this review

- **Not a model-diversity check.** I am a Claude-family model, the same model as reviewers 1 to 3, labeller A and strength rater A. The author's model is also that of labeller B and rater B. I did not take a reviewer's proposal as proof, but shared blind spots remain possible.
- **Scope.** I did not re-check the other six rows, their originals or their sources.
- **Partial reading.** Some long tool outputs were truncated, so I did not see every line of every paper, brief, glossary entry or diff hunk.
- **Not opened:** supplementary material and replication packages, the web pages quoted in two briefs, the labelling copies and passages files, and most files citing the five sources. Only state lines of the briefs changed.
- **Figure 3** of P-2023-04 was transcribed by eye from a rendered image.
- **P-2024-04:** the statement used in N1 rests on its brief; I did not open its original.
- **A quotation in my step-1 text** ("A result against the prediction from a source...") is in quotation marks but is my paraphrase of the rule. I left the text unchanged as instructed.
- **Downloads** went into one directory, not one each.

## Independent review record

- **Primary agent or reviewer:** `claude-opus-5-6`.
- **Independent reviewer:** independent reviewer role, review 4.
- **Reviewer model ID and session:** `claude-sonnet-5-6`, subagent of https://claude.ai/code/session_01K7YjB1KYFN27bYPXvtxJa3.
- **Access to the author's notes or session:** None. I had the task file and the harness-loaded project instructions and skill texts.
- **Flow reviewed:** #236 step 5, REQ-1 labelled again (PR #253).
- **Materials independently checked:** five matrix rows, their strengths, the statements about them, the diff `228e605..bca0045`, the repository checks.
- **Originals opened by the reviewer:** the five above. The originals of the other six rows were not opened.
- **Numbers recomputed:** the 42 cells of P-2023-04 Figure 3 counted by hand; the others matched with `tools.claim_check` as above. No statistics were re-estimated.
- **Rival selection, predictions/results and diagnostic conclusions checked:** strongest alternative label and other exposure reading for each of the five; sensitivity of the coherence line and verdict.
- **Full-check scope and sampled uses:** full for the five rows; no sampled uses outside matrix, node, register, records and briefs.
- **Review round:** fourth review, filling a gap in the full check of reviews 1 to 3.
- **`verification_id` confirmed:** not applicable; no `Verified` state.
- **Model-diversity check:** Model-diversity check unavailable from this review.
- **Outcome:** Confirmed.
- **Discrepancies found:** N1 to N3, non-material.
- **Corrections completed:** none by me (read-only).
- **Human decision required:** none to confirm; the two matters above are open for the maintainer.
- **Review date:** 2026-12-29.

## Outcome

**Confirmed**
