# Issue #147 (C2 matrices): independent review, part B (Requirements)

- Reviewer model: `claude-sonnet-5-5` (Sonnet 5.5). Author: `claude-fable-5-2`. The models differ, so I may review.
- Date: 2026-12-16. Reviewed head: `d834ff8` (base `7bceea9`), read-only worktree `/tmp/rvmx`.
- Hypotheses: REQ-1, REQ-2. Sources: P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18, P-2026-17, P-2026-18, P-2026-19, P-2026-20, P-2026-21, P-2026-22.
- I had no access to the author's notes. I did read the author's records that the brief lists (implementation, pre-registration, strength-rating).

## Outcome: Corrections required

One material finding (F1) and several non-material ones. The E6 resolution (Weak) is given below. The report sentence is accurate and calibrated, apart from the change F1 would require.

## What I read

**In full**
- `.claude/agents/independent-reviewer.md`.
- Skills `independent-review` and `validator-pitfalls`, as delivered in the task prompt.
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `evidence/SOURCES.md` (all registry tables and maintenance rules).
- `governance/independent-review.md`.
- `governance/hypothesis-evaluation.md` lines 255–760: *Hypothesis verdict vocabulary*, *Direction and certainty*, *Evidence matrix*, *Source strength rubric*, *Derived verdicts*, *Mechanism, test type and system links*, *Node output for the playbook*, plus the closing *Integrate and hand off* section.
- All twelve briefs, first line to last.
- `research/hypotheses/REQ-1` and `REQ-2` (statement, matrix, state), `nodes/REQ.md`.
- The `register.md` diff, the `report/01_the_illusion.md` diff, the CHANGELOG entry.
- The three author records and the strength-rating record (both rater tables, agreement, resolution section).

**Not read**
- `hypothesis-evaluation.md` lines 1–254 (*Compare explanations*, *Judge evidence by fit and independence* and others). The brief did not list them.
- The REQ-relevant diff of `report/appendices/mechanism-hypotheses.md` was checked only through `hypothesis_register.py check` and by grep, not line by line.
- The work record and RI were not reviewed. They are outside part B.

## Commands and originals

**Repository checks**
- `python3 -m tools.repository_validator`: passed.
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: the appendix matches `research/hypotheses/`.
- `python3 -m unittest discover -s tests -p 'test_*.py'`: 298 tests, OK.
- RI verify and Repository Gate: not run.

**E7: `python3 tools/claim_check.py <brief> --source <text>`**

| Source | Quotes found / not found | Numbers found / not found | SHA-256 of text (full) |
|---|---|---|---|
| P-2023-04 | 11 / 0 | 19 / 5 | cc1d7ac1c3ce1002e60e44cbd109ad1e56c1b86f74d45b2075034e3eb7d9489a |
| P-2024-04 | 11 / 1 | 43 / 0 | e19ad8465eaac143422c822f7114fe621d76e9fc8850d74068578f0a96fe53fe |
| P-2025-15 | 13 / 0 | 49 / 1 | b4214bea3297b72ef78402e70e7ea5946a05c45e58d82ef24d55c0a623e9570a |
| P-2025-16 | 11 / 0 | 66 / 0 | 40394505ca09b9df6ddbf47c3831d7a031a43dea32c68b53a9aa84ef2d05096e |
| P-2025-17 | 39 / 0 | 51 / 0 | ce0a4c48087c343e3ff6dd121a96249c795601207af8abd56a72ee40152f7e86 |
| P-2025-18 | 39 / 0 | 18 / 0 | 0a0b1d5e1cf2c7740baf3db4d8165ae56ff889d747aa216a2752cc0e45cd7b3a |
| P-2026-17 | 11 / 0 | 33 / 0 | 17902b374c34d465362b40fca56429a473149eb755e6e156ac2394a1e8c899a8 |
| P-2026-18 | 3 / 0 | 46 / 0 | 5a3c45a2175505da7e9d75d3291c810e772528cabbe500da7f2cedc92550bb12 |
| P-2026-19 | 8 / 0 | 59 / 0 | cfaa493ab235bf0e733514dad821a2ad701a99d1b433f2e74e619dfbbc18f480 |
| P-2026-20 | 39 / 1 | 53 / 1 | b68625abc7a0ecef351eca3aa2b98797fd5c3d21d9e4aeca912047c57641c91c |
| P-2026-21 | 22 / 0 | 75 / 0 | 2e744f2260bf415d45834b0c8557a8193ee64d2b0e1a3dd4384311dd5e5c1030 |
| P-2026-22 | 20 / 0 | 46 / 0 | 3c1d4deeb69d1f4a6e9b480ac463736d8ae2cca39872dca1fb0d016009f3047d |

All the not-found items are resolved by hand:
- P-2023-04: the five numbers are Figure 3 cell values. I rendered page 4 of the PDF and read them; 5.68/5.80, 6.28, 6.40 and the Q6 feasibility 5.20/4.20 are as the brief states. The count of 4 expert-higher cells (Q1 unambiguity, Q2, Q3 and Q6 feasibility) holds.
- P-2024-04: the quote exists in the original ("…human SRS is the best document overall, the CodeLlama SRS often comes close…"). Figure text interleaved in the extraction defeated the tool.
- P-2025-15: the original prints p = 1.18E-06 and 1.30E-08. "p < 0.001" is a correct rounding.
- P-2026-20: the quote exists, with "end-toend" hyphenation in the text. The number "02" is the tail of "P-2026-02" in the brief.

Other checks:
- P-2026-19, by script and regex on the original text: Table I (21.54, 19.67, 11.38, IRR 0.48 [0.24, 0.93], p 0.029 / Holm 0.205, IRR 0.95 [0.50, 1.82]); regressions 4/24 against 2/24 (OR 2.22 [0.39, 17.35]); calibration +22.78 and +22.73; F(2, 69) = 26.77. All match. The paper has no funding or conflict statement.
- Rating record: I parsed both rater tables and the REQ matrices. All 18 REQ pairs are present in both tables, and the matrix carries `Weak` for every row. The only disagreement is P-2026-19 against REQ-1. E6 holds except that the resolution is still open (see below).
- Overall, the extraction in the table above did not cover every quote and number in the briefs. The figures I confirmed above are the ones the node text and the matrix use.

## Findings

### F1 (material). REQ-2: the `Supports` direction for P-2026-19 contradicts the pre-registered exposure and is treated asymmetrically with Hill and Tufano

**Location**
- `research/hypotheses/REQ-2/matrix-main.md`, row `| P-2026-19 | Supports | Weak | onagh-specification-experiment |`.
- The REQ-2 verdict `Provisional support` and everything repeating it:
  - the label of `REQ-2/matrix-main.md`;
  - the register summary row and gap-map row for REQ-2;
  - `nodes/REQ.md`, the REQ-2 paragraph, the function row at line 143 and the intervention-candidate row at line 163;
  - CHANGELOG line 6;
  - the report sentence at `report/01_the_illusion.md:217`.

**Problem**
- REQ-2 is the *independently grounded* remedy. The pre-registration (`issue-147-2026-12-16-c2-preregistration.md`, REQ-2) defines the exposure as "examples or oracles grounded independently of the implementer's and the model's own reading, and traceability". The comparator is actual baseline checking.
- In P-2026-19 the obligations are the participant's own, and no stakeholder could be asked. The brief and the node text both say they are "not independently grounded". Nothing in the study tests independent grounding. The study supports a different, weaker claim: writing explicit obligations before prompting helps.
- The author withheld `Weakens` from Hill, because its treatment (an issue or ticket reference) "is not the card's remedy". The author entered Tufano as `Cannot distinguish`, because its contract is the agent's own reading. The same test, applied to P-2026-19, gives `Cannot distinguish`.
- As entered, the only row that lifts REQ-2 from `Open` to `Provisional support` is one whose treatment the pre-registration excludes. A favourable row with a mismatched treatment is accepted, while an adverse row and a favourable vendor row with mismatched treatments are not. The favourable row has the same kind of mismatch as the two others, only less extreme. This is an asymmetry in how contrary and favourable evidence are treated (Constitution 5).
- The "Verdicts by function" row at `nodes/REQ.md:143` then gives `Provisional support` to "Negotiate scope, constraints and meaningful acceptance examples". The study has no negotiation, owner or acceptance examples.

**Not material on its own:** that the node text discloses the narrowness. The disclosure is clear. The point is the direction, which decides `Open` against `Provisional support`.

**Exact fix, preferred (A).** Enter P-2026-19 for REQ-2 as `Cannot distinguish`. The derived verdict is then `Open`:
- `REQ-2/matrix-main.md`: label `verdict: Open`; the P-2026-19 row `Cannot distinguish`; assessment line exactly `**Assessment —** direction: Open · certainty: Not assessed`. Drop the `Pre-registration` line, as for INT-1, INT-2, DES-1 and DES-2.
- Register summary row for REQ-2: `Open | Open | Not assessed | — | — | 0`.
- Gap-map row for REQ-2: `0 / 0 / 7`.
- `nodes/REQ.md`: reword the REQ-2 paragraph to say that the experiment bears on a weaker, self-written form of the remedy and is entered as `Cannot distinguish`. Set the function row at line 143 to `Open`. Change the intervention-candidate evidence grade at line 163 to `Proposed (REQ-2 is Open; one controlled task with self-written obligations, effort unmeasured)`. Rewrite "Measures REQ-1 and REQ-2 lack" for REQ-2 accordingly.
- CHANGELOG line 6 and `report/01_the_illusion.md:217`: REQ-1 alone carries `Provisional support` at `Very low`; REQ-2 stays `Open`.
- Then `hypothesis_register.py build` and `check`, and the usual RI rebuild.
- REQ-1 is unaffected; its row is sound (see "Rows and independence" below).

**Alternative (B).** Keep `Supports`, but only on an explicit maintainer decision. The node text must state that the pre-registered exposure excludes the supported treatment, and that the maintainer accepts the broader reading and the asymmetry with Hill and Tufano. The decision reference goes beside the row. I regard A as better supported by the repository's own criteria. B is not available as an author-only choice.

### F2 (non-material, required by E6). Record the resolution of the rating disagreement

**Location**
- `governance/reviews/issue-147-2026-12-16-strength-rating.md`, last section: "Not resolved when this record was written…".
- `research/hypotheses/nodes/REQ.md` lines 131–133: "the more cautious value stands until the difference is resolved (E6)".

**Fix**
- Replace the last section of the rating record with the resolution below, citing this review.
- Change the node sentence to "…rated `Moderate` by one blind rater and `Weak` by the other; the independent review of 2026-12-16 resolved it as `Weak`".
- No matrix change is needed.

### F3 (non-material, E8 calibration at `Very low`). "Requirements left implicit became wrong behaviour that the author did not notice" is stated as an observation

**Location**
- `nodes/REQ.md:29-30`: "One source observes the step from unresolved assumptions to wrong behaviour."
- `register.md:843` (system-model row Requirements → Code): "requirements left implicit became wrong behaviour that the author did not notice".
- CHANGELOG line 6.
- `nodes/REQ.md:142`: "for implicit requirements becoming unnoticed wrong behaviour".

**Problem**
- "Wrong behaviour" means failing hidden tests that encode the authors' intended rules. The brief says the experiment shows only that prompting people to think about those classes brings their solutions closer to the authors' intended behaviour, where no stakeholder could be asked.
- At `Very low` certainty the wording should be hedged.

**Fix**
- Replace with: "In one controlled task, participants who gave the LLM no written specification failed 21.54 of 33 hidden tests that encode the authors' intended rules and over-estimated their correctness by about 23 points; this is consistent with unresolved assumptions passing unnoticed into code, and no delivery setting, rework or comparison with work without an LLM is measured."
- Use the same shortened phrasing in the system-model row, the CHANGELOG and the function row.

### F4 (non-material). Pasquale et al. wording in the node text

**Location:** `nodes/REQ.md:44-47`.

**Problem**
- "find LLM drafts well formed": only two of three models had fewer syntactic defects than the analysts (GPT-3.5: 53.85% against 37%).
- "(a difference of one or two stories)": the raw rejected counts are 3 of 19 against 3 of 13, 4 of 20 and 4 of 14, so a difference of zero or one story. "One or two" holds only after rescaling to 19 stories. The brief carries the same phrase.

**Fix**
- "find that two of three models' drafts had fewer syntactic defects than the analysts', with stories that depended on unwritten analyst knowledge missing and somewhat higher semantic rejection rates than the analysts' (3 of 19 stories against 3 of 13, 4 of 20 and 4 of 14)".

### F5 (non-material). The ALT-1 sentence omits Salgado Neto

**Location:** `nodes/REQ.md:52-53`: "…the first three give some weak support to ALT-1…".

**Problem:** the P-2026-22 brief also enters ALT-1 as `Supports (very weak; documentation step only)`.

**Fix:** "…all four give some weak support to ALT-1 for drafting quality or form (Salgado Neto et al. very weakly, documentation step only)".

### F6 (non-material). Overstatement about cost

**Location:** `nodes/REQ.md:85-86`: "no source reports its human cost".

**Problem:** Agarwal et al. report qualitative human cost: reading load, "human attention was the bottleneck", planning cost.

**Fix:** "no source measures its human cost".

### F7 (non-material). Significance wording in the REQ-2 paragraph

**Location:** `nodes/REQ.md:62-63`: "(21.54 to 11.38 of 33; not significant after correction)".

**Problem:** the correction applies to the adjusted contrast. The unadjusted group test is significant (F(2, 69) = 26.77, p < 0.001).

**Fix:** "(21.54 to 11.38 of 33; the unadjusted group test is significant, the adjusted contrast is not after the paper's correction, Holm p = 0.205, with the gap between the two unexplained)".

### F8 (non-material, record only). The pre-registration is silent on hidden-test failures for REQ-1

**Location:** pre-registration, REQ-1, "Neighbours".

**Problem**
- REQ-1 lists neighbours (rated draft quality, perceived alignment, drafting time or cost, detection of ambiguity in a document, self-reported practice) but not task-level hidden-test failures. REQ-2 lists them.
- This silence is the likely cause of rater A's `Moderate` for REQ-1 and `Weak` for REQ-2 on the same source and outcome.

**Fix:** do not edit the pre-registration, because that would be a post hoc change after results and ratings. Record the clarification in the E6 resolution below.

## Resolution of the rating disagreement

I choose **`Weak`** for P-2026-19 against REQ-1. The matrix already carries it, so there is no matrix change.

1. **Derivation.**
   - Rule 1 (`Strong`) and rule 2's second clause (a design that would be `Strong`, with indirect fit) both need no major concern. The source has one major concern (measurement validity: the hidden tests encode the authors' intended rules for tasks built to be ambiguous). Both raters and the brief agree on this.
   - The only route to `Moderate` is rule 2's first clause: a comparison with at most one major concern and direct fit. The choice therefore turns on fit alone.
2. **Conflict of interest.**
   - Rater B counted the unstated conflict-of-interest item as a second major concern. I do not adopt that count.
   - Rubric item 6 asks whether the producer sells something the result promotes. The authors are academics and sell nothing, and the brief marks `No concern`.
   - My decision does not depend on this. Neither count changes the result.
3. **Fit for REQ-1 is indirect.**
   - REQ-1 is about fast AI drafting leaving unresolved assumptions that propagate into implementation and generated tests and raise semantic rework, compared with actual practice.
   - The study varies how explicit a participant-written specification is before LLM coding. It has no AI drafting of requirements and no actual-practice comparator.
   - Its outcome is hidden-test failures in a one-hour task with designed ambiguities, with no stakeholder, no rework and no delivery setting. It measures one link, implicit requirements to failing hidden tests.
   - This is a neighbour of the delivery-level outcome, not the outcome.
4. **Consistency.**
   - The brief itself marks P-2026-19 `indirect; weak` against REQ-1 and says every row derives weak.
   - The assessment line lowers REQ-1 certainty by two levels for indirectness. A `Moderate` row (direct fit) beside that downgrade would contradict it.
   - Rater A gave `Weak` for REQ-2 for the same source and outcome, calling hidden-test failures a neighbour. The pre-registration lists them as a neighbour for REQ-2 and is silent for REQ-1 (F8). The same outcome class gets the same fit.
5. **Effect.**
   - The derived verdict, the certainty and E2 are the same under either value. The start, the downgrades and the single supporting family do not depend on row strength.
   - If the maintainer prefers `Moderate`, no verdict or certainty changes.

## Checks that passed (no finding)

**Directions of the other rows**
- REQ-1: the ten `Cannot distinguish` rows are each defensible.
- Their bearings follow the briefs, which give `Context` throughout.
- Pasquale as `Cannot distinguish` is defensible because the rejection-rate difference is about zero or one story.
- Broccia is `Cannot distinguish` because its intervals overlap and the LLM assists inspection, not drafting.
- No registered requirements-relevant source is missing. I grepped every brief for specification, requirements, acceptance-criteria and ambiguity terms. Kaufman (P-2026-13) bears on REV and TST, and the other hits are INT, DES or C1 sources.
- REQ-2: Hill is rightly not entered as `Weakens`, and Tufano is rightly `Cannot distinguish`. The inconsistency is only P-2026-19 (F1).

**Strengths (E3 and rubric)**
- I re-derived every REQ row from the rubric. All are `Weak`, matching both raters except the one disagreement. The 18 REQ pairs agree 17 of 18.
- The E3 cap question on P-2026-18 and P-2025-17 changes nothing, since both are `Weak` by derivation.

**Independence families**
- All REQ rows carry distinct families, and one `Supports` family each. `cmu-vasilescu-group` for P-2026-20 is only a label here.
- Hill and Agarwal share no data. P-2026-20 cites an earlier version of Hill only as a reference.

**Assessment lines**
- Start `High` (randomised) and downgrades `indirectness`, `imprecision` give `Very low`. Three levels from two reasons is within bounds. `triangulated: no` is correct.
- No E4 line is needed at `Provisional support`. The pre-registration line is `retrospective`, which is acceptable.
- For REQ-1 the derivation is correct: one `Supports` row and no material contrary row give `Provisional support`.
- For REQ-2 it is correct only if the row direction stands (F1).

**Derived-rows and node-text items**
- Summary-of-findings and gap-map rows: counts 1/0/10 and 1/0/6 match the matrices, as do the supporting-family count (1) and the test type.
- Detection metrics are all framed as "measure this to find out", with every required field. No intervention is graded above `Proposed`, which is more cautious than the verdict would allow.
- Figures in the REQ node text match the briefs and the originals: Onagh numbers, Ulloa 73%, Hill −0.6 p = 0.133, +1.2 p = 0.001, +0.5 p = 0.146, 97.5%, and Tufano 63.2% against 53.4%, p = 0.0352, 1.38×. The roll-ups "ten" and "six further rows" are correct.

**Report sentence (`report/01_the_illusion.md:217`)**
- Accurate and calibrated. "demonstrates" became "illustrates", and "each for one narrow part observed in one controlled task; both remain untested in delivery settings" is faithful.
- "a measured benefit of independent acceptance checks" is correctly not claimed. The link anchor is unchanged.
- It must be revised if F1 fix A is taken: REQ-1 `Provisional support`, REQ-2 `Open`.

## Model diversity

The rating record states that the once-per-cluster check outside the Claude family is not provided. I add nothing to that. The maintainer's decision is still needed before merge.

## Files relevant to this review (absolute paths)

- `/tmp/rvmx/research/hypotheses/REQ-1/matrix-main.md`
- `/tmp/rvmx/research/hypotheses/REQ-2/matrix-main.md`
- `/tmp/rvmx/research/hypotheses/nodes/REQ.md`
- `/tmp/rvmx/research/hypotheses/register.md`
- `/tmp/rvmx/report/01_the_illusion.md`
- `/tmp/rvmx/CHANGELOG.md`
- `/tmp/rvmx/governance/reviews/issue-147-2026-12-16-strength-rating.md`
- `/tmp/rvmx/governance/reviews/issue-147-2026-12-16-c2-preregistration.md`

**Outcome: Corrections required**
