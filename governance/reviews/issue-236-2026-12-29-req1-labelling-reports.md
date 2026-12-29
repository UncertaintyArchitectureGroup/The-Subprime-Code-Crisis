# Issue #236 (step 5): REQ-1, the two labelling reports and the task text (2026-12-29)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236), step 5. This file is part of the [labelling record](issue-236-2026-12-29-req1-labelling.md), which compares the two reports and says what follows from them. It holds the report of labeller A (`claude-sonnet-5-6`) and that of labeller B (`claude-opus-5-6`) as each session returned them, and the task text. No line of a report was changed. The labels that the matrix carries are in the labelling record and in the matrix, not here.

# Labeller A (`claude-sonnet-5-6`)

# Direction labelling: REQ-1 causal matrix, 11 pairs

I am claude-sonnet-5-6, not claude-fable-5-2, so I went ahead. The task text matched the record and the rules wherever I compared them. I edited nothing.

**The reading of the exposure that decides most rows.** The record reads: "fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored." I applied the same test to every pair, whatever its result. The source counts as measuring the exposure only if both of these hold:
- requirements or specifications are drafted with AI in at least one condition;
- the source identifies, independently of any downstream score, what those drafts leave unresolved or get wrong about intent or the domain.

A holistic or form-criteria rating of a draft is a neighbour outcome, not that identification. The clause "an evaluation of its output on a neighbour the record names measures it" is written for remedies only, and REQ-1 is not one. A looser reading would change labels (see Hard pairs).

## 1. Labels

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-19 | REQ-1 | Not informative | no-exposure | The result is failed hidden tests of 33, G3 against G1, 11.38 against 21.54 (Table I), a proxy for the direct outcome (semantic errors in the implementation), in the predicted direction. The adjusted contrast does not survive correction (Holm p = 0.205). The specifications were written by participants from templates, not drafted with AI, and writing time is not reported, so the exposure is absent although the authors built the ambiguities in. The setting (coursework-trained volunteers, two small Python functions) does not meet "drafted quickly with AI assistance". |
| P-2025-16 | REQ-1 | Not informative | mixed-results | Against the analysts' stories, all three models have higher rejection rates (Table II: 20% to 28.57% against 15.79%), while GPT-4o's means are higher on four of five semantic criteria (Table II) and it has fewer syntactic defects (Table I: 10% against 37%); all are untested "rated quality of a draft" neighbours. The exposure is measured: the models drafted the specifications, and analyst stories covered by no model were identified by mapping, traced by the authors to tacit knowledge. The setting (one real feature at an IT consultancy, AI-drafted) is inside the population as far as the brief places it. The results point in different directions. |
| P-2026-17 | REQ-1 | Not informative | no-exposure | The result is smell-detection F1, about 8% higher without ChatGPT (§4.2), with overlapping 95% intervals; this is the neighbour "detection of ambiguity in a document". ChatGPT was used to inspect requirements, not to draft them, so the exposure is absent. Students inspecting seeded game specifications are not changes whose requirements are drafted with AI. The direction is the predicted one, but it does not count. |
| P-2026-20 | REQ-1 | Not informative | no-measure | The findings are practitioner reports and repository counts at one time, with no comparison group (§IV), so the neighbour "self-reported practice" appears only as levels. Reported reliability and rework benefits (§IV-C, §IV-D) are impressions without a measured comparison. Agents draft the specifications, but no mistaken assumption is identified independently. Domain and risk are not placed. |
| P-2026-21 | REQ-1 | Not informative | no-exposure | The result is defect introduction and rework, specified against unspecified pull requests (Tables 4 and 5): no detected matched difference, and adverse within-author associations. These are coarse proxies for the direct outcome. "Specified" is 97.5% an issue or ticket reference, AI drafting of specifications is not measured, and no spec-driven tool output is in the sample (§6.3). The open-source pull requests therefore do not meet "drafted quickly with AI assistance". |
| P-2025-18 | REQ-1 | Not informative | no-measure | All findings are participants' reports with no comparison group or earlier period (§4), so there is only "self-reported practice" as a level. No artifact, outcome or time is measured. No AI drafting of requirements with identified mistaken assumptions is measured. The setting (vibe-coding users, mostly prototypes) is not placed in the population. |
| P-2025-17 | REQ-1 | Not informative | no-measure | The findings are shares of self-reported use, time saving and effort (§4.1), with no comparison group. They fall under "self-reported practice" and "drafting time or cost" only as agreement levels with no registered threshold. Some product managers draft specifications with GenAI, but nothing identifies what those drafts leave unresolved. One company's product managers are not placed as assigned changes of similar domain and risk. |
| P-2024-04 | REQ-1 | Not informative | no-exposure | The results are rated quality of GPT-4 and CodeLlama drafts against a human SRS (Figures 2 and 3) and drafting time (Tables VI and VII), both named neighbours. The drafts are AI-made, but the ratings cover "form criteria only" with "no external record of what the users need" (the brief's wording is "judged without an external record of what the users need"), so no mistaken assumption is identified. The setting is one student-club portal task. The quality results point both ways, but no-exposure comes before mixed-results. |
| P-2025-15 | REQ-1 | Not informative | no-exposure | The result is perceived alignment, GPT-4 list against freelancer list, 8.450 against 7.347, p = 0.002 (§V-A, Table A-1); this is the neighbour "perceived alignment" and runs against the prediction. The draft is AI-made, but the only check of intent is that holistic rating, which is itself the outcome, and no mistaken or unresolved assumption is identified. The setting (paid or volunteer idea owners) is not assigned changes, and the comparator is not actual practice. This is the closest call: the alternative is Weakens. |
| P-2023-04 | REQ-1 | Not informative | no-exposure | The result is expert ratings, ChatGPT above expert answers in 38 of 42 cells (§IV-C, Figure 3); this is the neighbour "rated quality of a draft" and runs against the prediction. The questions concern no particular system, so there is "no system, customer or domain to be wrong about". No mistaken assumption is identified and drafting time is not measured. The setting is outside the population. |
| P-2026-22 | REQ-1 | Not informative | no-exposure | The result is two raters' means, model-written documents above the people-only document on all seven criteria (Table II); this is the neighbour "rated quality of a draft". The scenario is fictitious, with "no real stakeholder whose unstated intent a document could miss", and the paper counts no missing, wrong or invented requirements. The setting is an invented scenario, not assigned changes. The direction against the comparator is against the prediction. |

## 2. Results considered

Each entry ends with the exposure and setting quotes from the brief (steps 2 and 3).

**P-2026-19**
- Failed hidden tests (direct-outcome proxy), G3 v G1, 11.38 v 21.54, Table I. ANOVA across the three groups p < 0.001; adjusted IRR 0.48 [0.24, 0.93], p = 0.029, Holm p = 0.205. Favourable, and the tested analyses disagree, so it does not count as a detection.
- Same measure, G2 v G1, 19.67 v 21.54; IRR 0.95 [0.50, 1.82]. Non-detection.
- Full correctness, 1 of 72 (G3). No test. No direction.
- Failure-class shares, G3 v G1 (for example invariants 31.46% v 92.71%). No test reported for the contrast. Favourable.
- Element odds ratios (associative): functional 2.80, invariants 2.62 and others; constraints not significant; acceptance criteria 0.37. Intervals not in the brief. Mixed.
- Regression after change: 2, 2 and 4 of 24; odds ratio 2.22 [0.39, 17.35]. Non-detection, point estimate unfavourable to clearer specifications.
- Pass-to-fail transitions 0.08, 0.38, 0.17. No test in the brief. Mixed.
- Calibration (Table IV): not the outcome or a named neighbour.
- Prompt-carryover contrast, 14.06 v 19.46; IRR 0.76 [0.32, 1.83]. Non-detection, favourable.
- Exposure: absent. "Participants used the free version of ChatGPT-4o and wrote at least five tests"; the specifications are templates that participants filled in; "Not reported. Time spent, including time to write the specifications."
- Setting: not met. "Two Python functions, 'solvable within one hour but contained latent requirement ambiguities'".

**P-2025-16**
- Coverage: some analyst stories covered by no model (§V). Reference is the analysts' set; no test. Predicted direction (a gap in the draft).
- Syntactic defects (Table I): GPT-3.5 53.85% v 37% (predicted); GPT-4o 10% and Llama 7.14% v 37% (against). No test.
- Rejection rate (Table II): 23.08%, 20%, 28.57% v 15.79%. No test. Predicted.
- Criterion means (Table II): GPT-4o below analysts on language clarity (predicted) and above on the other four (against). The other models are mostly lower (brief: recomputed means 2.69 and 2.60 v 2.71). No test.
- Analyst's qualitative view and acceptance 3 to 4 of 5: levels, no comparison.
- Drafting time: estimated saving of 10% to 15%, not measured. No predicted direction.
- Model cost €3.60 to €24.80: level.
- Exposure: measured. Models "were given a summary of the elicitation documents ... and produced user stories"; "Some analyst stories were covered by no model ... tacit analyst knowledge absent from the input documents".
- Setting: inside, as far as placed. "one project (AllRights, digital rights management) and one feature".

**P-2026-17**
- Duration (§4.1): no credible difference. No predicted direction (it is inspection time, not drafting time).
- Detection F1 (§4.2): about 8% higher without ChatGPT; intervals overlap. Predicted direction. The abstract says "negatively affects"; no printed test.
- Between-period gain, about 12% v about 7% (§4.2): a learning contrast aliased with the treatment effect. No interval. Not a separate result.
- Classification F1 (§4.3): "virtually no effect". Non-detection.
- Longer duration with lower F1: not exposure against comparator.
- Exposure: absent. "giving novice inspectors free access to ChatGPT"; the brief lists "any effect of LLM-drafted requirements" as not established.
- Setting: not met. "34 BSc students".

**P-2026-20**
- Implementation detail in 77.6% of files (Finding 1); 82.0% of specs for new features (Finding 2); single author 98.3% and bot comments 68.5% (Finding 3); single commit 81.5% (Finding 4). All levels.
- Selective use, partial reading, verification by agent-written tests (Findings 2 and 3): self-reported practice, levels.
- More reliable agent work (Finding 7): reported impression; participants "could not separate the benefit from concurrent improvements in models"; some saw no gain. No test.
- Intent made clearer (Finding 8) and cross-role understanding (Finding 6): reports, not the outcome.
- Planning traded for less rework (Finding 9): reported. One team's 2 to 3 times tokens and about twice the time: run cost, a single anecdote.
- Code and spec diverge (Finding 10): level.
- Appendix J: verification hard in 2 of 11 with human-anchored verification v 6 of 10 others. Not a named neighbour, untested, and about independent checks.
- Review load and team inertia (Findings 11 and 12): not the outcome.
- Exposure: AI drafting is reported ("specs drafted by agents, read partially"); unresolved assumptions are not identified.
- Setting: not placed for "similar domain and risk". "public GitHub repositories" and 21 volunteer interviewees.

**P-2026-21**
- Defects, matched: −0.6 points, p = 0.133 (§5.1, Table 4). Non-detection.
- Defects, within-author: +0.014 [0.005, 0.024], p = 0.003; with just-in-time controls +0.006, p = 0.229. Tested analyses disagree; adverse to specifications.
- Rework, within-author: +1.2 points, p = 0.001 (Table 5); matched +0.005, p = 0.146. Adverse or non-detection.
- Quality score against defects: −0.0003, p = 0.164 (§5.3); size controls only, p = 0.080. Non-detection.
- Quality score against rework: 0.000, p = 0.860 (§5.4). Non-detection.
- Spec by AI interaction: 0.000, p = 0.997; AI-tagged coefficients p = 0.424 and 0.399 (§5.5, Table 6). Non-detection.
- No-AI-use repositories, rework −3.3 points, nominal p = 0.014: fails the corrected threshold.
- High-quality tiers (Table 7): defects non-detection; rework adverse (p = 0.006).
- Issue-linked: defects +0.011 (p = 0.037), rework +0.014 (p < 0.001); January to March 2026 rework +0.016 (p = 0.001). Adverse.
- Repository correlations (p = 0.27 and 0.64) and escaped defects: non-detections. Hardest quintile: adverse.
- Exposure: absent. "A pull request counts as specified if its title or description references an issue, ticket or document"; "The sample contains no SDD tool output to measure".
- Setting: not met. "88,052 merged pull requests from 119 open-source repositories".

**P-2025-18** (all §4, no comparison or test, all levels)
- Assumptions made explicit before generation.
- Faster prototyping and handoff.
- Early testing of ideas; rare production use.
- More work taken on; settling for first drafts; iteration without satisfaction.
- Lost project context and unrequested output; hard-to-maintain code.
- Ownership kept or weakened; no safeguard before production.
- Skill concerns, stigma and best-practice counts.
- Exposure: not measured. "No artifact, decision, product outcome or time is measured, and no team without these tools is compared."
- Setting: not placed. "rarely used for production-level tasks".

**P-2025-17** (all §4, levels)
- Use frequency and use cases (73% drafting documents).
- Self-report against logs (correlation 0.37; F = 6.58): a validity check, not the outcome.
- 81% report time saved, 72% better quality; 56% report no less effort.
- Barriers, including 47% citing quality concerns.
- 67% aware of ethical issues v 49% mitigating.
- Hesitation to delegate specifications, and some delegating them.
- Accountability, colleagues' unrevised output, skill worry, pressure and prototyping at 12%.
- Exposure: not measured. "No task output, specification, decision or product outcome is measured, and no group that delegates is compared with one that does not."
- Setting: not placed. "Microsoft, April to June 2025", product managers.

**P-2024-04** (no tests anywhere)
- Size (Table III): LLM documents shorter, fewer use cases. Not a quality measure by itself.
- Document-wide ratings (Figure 2): CodeLlama highest on completeness and consistency (against); ChatGPT highest on conciseness and non-redundancy (against), equal on completeness, behind on consistency (predicted).
- Per-requirement ratings (Figure 3): human best overall, ChatGPT almost always below CodeLlama (predicted).
- Sections: LLMs better on security (against), worse on external interfaces and design constraints (predicted); functional mixed.
- LLM ratings of the human SRS (§V-A) and rewrites (§V-B): not the outcome.
- Drafting time (Tables VI and VII): 7.7 to 47.5 times faster. No predicted direction.
- Exposure: AI drafting is measured; unresolved assumptions are not. "form criteria only (§III-E)"; "does not separately measure checking the draft against stakeholders' needs".
- Setting: partial. "One task, a university student-club management portal."

**P-2025-15**
- Alignment 8.450 v 7.347, t(48) = 3.179, p = 0.002. Against.
- Daily AI users 8.64 v 7.31, p = 0.002 (Table A-5). Against.
- Completeness: p = 0.877 (§V-C). Non-detection.
- Completeness related to source attribution, and believed-human scoring higher (8.52 v 7.38): not exposure against comparator.
- Source identification: not the outcome.
- Cost $0.06 v $100 and "720×": no predicted direction; the speed figure has no derivation.
- Length, five stories longer: not the outcome.
- Exposure: AI drafting yes ("from a single-shot prompt"); unresolved assumptions not identified.
- Setting: not met. "People with a software idea".

**P-2023-04**
- 42 rating cells, ChatGPT higher in 38 (§IV-C). No test. Against.
- Four expert-higher cells (unambiguity and feasibility). No test. Predicted.
- ChatGPT's lowest attributes: a within-model level.
- "not clear and feasible enough" (§IV-B): the authors' statement without comparison.
- Coverage of accountability and regulation, mostly missed by both: no difference.
- Hallucination: none observed, a level.
- Exposure: absent. "intended to be very general and not for a particular system".
- Setting: not met, for the same words.

**P-2026-22** (means only, no tests)
- B (platform plus AI) v A (people only), Table II: higher on all seven. Against.
- C (AI from scenario) v A: higher on all seven. Against.
- D (AI from transcript) v A: highest or joint highest. Against.
- C v B and D: C lower or equal. A comparison among AI conditions, not against actual practice.
- Process perceptions (Table III): B clearer and easier than A; mental effort 3.3 v 3.0. Not the outcome.
- Exposure: AI drafting yes ("generate a requirements artifact directly from the problem scenario"); unresolved assumptions not identified ("the paper reports no count of missing, wrong or invented requirements").
- Setting: not met. "One fictitious scenario".

## 3. Favours / does not favour / no result

This uses the field "Prediction": "unresolved assumptions pass into implementation and generated tests and raise semantic rework."

- P-2026-19: favours (point estimates; the adjusted G3 v G1 contrast is not detected after correction).
- P-2025-16: mixed (higher rejection rate and coverage gaps favour; GPT-4o criterion means and defect counts do not).
- P-2026-17: favours, weakly (lower ambiguity detection with ChatGPT; overlapping intervals).
- P-2026-20: no result (no measured comparison).
- P-2026-21: does not favour (no detected fewer defects or rework with specifications).
- P-2025-18: no result.
- P-2025-17: no result.
- P-2024-04: mixed.
- P-2025-15: does not favour (the AI draft is better aligned).
- P-2023-04: does not favour (ChatGPT rated higher in most cells).
- P-2026-22: does not favour (model-written documents rated above the people-only one).

## 4. Hard pairs

- **P-2025-15:** the alternative is Weakens. It turns on whether the exposure's clause about mistaken assumptions is part of the exposure test, or only "how well the exposure is measured", which the rules assign to strength. I treated it as definitional. The contrary reading is arguable, and under the tie-break Weakens would prevail.
- **P-2023-04:** the alternative is Weakens, if any AI drafting of requirements counts. No particular system exists, so there is no intent to leave unresolved, which makes this firmer than P-2025-15.
- **P-2026-22:** the alternatives are Weakens (AI against people-only) or mixed-results (C below B and D). The rules do not say whether a contrast among AI conditions counts when it is not the registered comparator.
- **P-2024-04:** the alternative is mixed-results. Under either reading it stays Not informative.
- **P-2025-16:** the alternative is no-exposure, since no downstream failures are scored and the gaps are not called "mistaken assumptions". A second alternative is Weakens or Consistent if one aggregate (rejection rate or GPT-4o's means) were chosen; the rules do not say how to combine several rating criteria.
- **P-2026-19:** the alternative is Consistent, if writing specifications for LLM code generation counted as assisted drafting, or if "no specification" counted as the exposure. The record requires AI-assisted drafting.
- **P-2026-20:** the alternative is no-exposure. The reported reliability benefit could be read as a self-reported comparison.
- **P-2026-21:** the alternative is no-measure, if defect and corrective-PR proxies are not the outcome. They are not among the named neighbours.
- **P-2026-17:** no-exposure is clear. Only the direction of the neighbour is uncertain.

## 5. What I could see of earlier judgments

I saw no statement of any row's direction, code or strength, and I have no background on how these rows were labelled or rated. These places bear on it indirectly, and none decided a label:
- Each brief's "Repository locations using the source" says rows exist in the REQ-1 (and other) matrices.
- The P-2026-19 brief has a removed "Note of 2026-12-16 (#147 follow-up)", and the P-2026-17 brief mentions current labels in the HUM-3 matrices without giving them.
- The P-2026-20 and P-2026-21 briefs say what is or is not "the remedy REQ-2 describes".
- Several "Repository interpretation" sections comment on what the study cannot show (for example P-2026-17 on downstream effects).
- The record's 2026-12-29 entry says the "labelling record says for which rows this mattered" (rivals), without naming rows. Its "Expected strongest test type" line states an expectation about evidence strength, not about a row.
- The 2026-12-16 post hoc entry gives DES-1's verdict and grade, which belongs to another hypothesis.
- My session had the CLAUDE.md and the validator-pitfalls skill text loaded automatically from `/home/user/the-subprime-code-crisis`, outside the read-only directory. Neither contains anything about these rows. I opened no file there.

## 6. Unclear, missing or contradictory

- The record's exposure combines drafting speed, unresolved assumptions and independent identification. Neither the record nor the rules say which parts the exposure test requires. This is the main source of possible disagreement.
- The neighbour "drafting time or cost" has no predicted direction. I treated a time saving as neither for nor against, although ALT-1 predicts "drafts of adequate quality at lower effort". The 2026-12-29 entry leaves this open.
- "self-reported practice" has no direction and is usually a level, so the levels rule turns it into no-measure.
- The rivals "improved examples, domain support, scope selection and better baseline checks" have no ID or prediction. This affected no row here, since none is Consistent.
- No code covers a result against a comparator other than "the actual requirements practice on comparable changes" (P-2025-15, P-2026-19, P-2026-21, P-2026-22).
- The rules do not say whether an unnamed proxy of the direct measure (hidden tests, SZZ defects, corrective PRs) counts as the outcome or must be a named neighbour.
- The rules on pooled and subgroup results do not say whether rating criteria or question-by-attribute cells are subgroups.

## 7. What I read

All paths are under `/tmp/lab236r5-req1-a/`.
- **In full:** `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (the extract), `.claude/agents/strength-rater.md`, and all 11 briefs under `evidence/primary/`.
- **`governance/hypothesis-evaluation.md`:** only "Compare explanations", "Consistent and Not informative" and "Coherence line", plus the heading list.
- **`governance/reviews/issue-147-2026-12-16-c2-preregistration.md`:** the read displayed the whole file, including the other hypotheses' sections. I used only the opening paragraphs, REQ-1 and "Post hoc changes".
- **Not opened:** `governance/templates.md` and the directory copy of the skill file (its text was already loaded, as noted in section 5).

## 8. Model ID

claude-sonnet-5-6

# Labeller B (`claude-opus-5-6`)

# REQ-1 causal matrix: direction labelling of 11 pairs (labeller B)

## 1. Table

| Source ID | Hypothesis | Direction | Reason | Why |
| --- | --- | --- | --- | --- |
| P-2026-19 | REQ-1 | Not informative | no-exposure | The nearest result is failed hidden tests of 33 per task (§III-C design; Table I: G1 21.54, G2 19.67, G3 11.38), the record's outcome in a laboratory form ("semantic errors ... in the implementation"). It goes in the predicted direction by group means (ANOVA F(2, 69) = 26.77, p < 0.001), but the adjusted G3 against G1 contrast (IRR 0.48 [0.24, 0.93], p = 0.029) has a Holm-adjusted p of 0.205, so it is not a detection. The record's exposure is "fast drafting that leaves intent or domain assumptions unresolved": the source varies how explicit a participant-written specification is and uses ChatGPT-4o for the code, and the brief lists as not reported "Time spent, including time to write the specifications", so fast drafting is not measured. The brief also does not say that a specification was "drafted quickly with AI assistance" (the record's population). `no-exposure` precedes `mixed-results`, `null-imprecise` and `outside-population`, which could also fit. |
| P-2025-16 | REQ-1 | Not informative | mixed-results | The label rests on the neighbour "rated quality of a draft": three models' user stories against 19 analyst stories for the same feature (Tables I and II), with no test or interval. In the predicted direction, more model stories are rejected on a semantic criterion (analysts 15.79%, GPT-3.5 23.08%, GPT-4o 20%, Llama 28.57%) and language clarity is lower for every model. Against it, two of three models have fewer stories with a syntactic defect (37% against 10% and 7.14%), and GPT-4o is at or above the analysts on the other criteria. The exposure is measured, though weakly: LLM drafts were mapped to analyst stories, and "Some analyst stories were covered by no model", which the authors attribute to "tacit analyst knowledge absent from the input documents". The setting, one real project feature whose requirements an LLM drafted, is inside the population. |
| P-2026-17 | REQ-1 | Not informative | no-exposure | The nearest result is smell-detection accuracy (macro F1) with and without ChatGPT (§4.2), the neighbour "detection of ambiguity in a document". Observations without ChatGPT had "about 8% higher F1 -scores on average", with 95% credibility intervals that overlap and no printed interval for the contrast, so the direction is as predicted by point estimate only. Nothing is drafted: students inspect given documents (40 and 39 requirements) with seeded smells, and the brief lists "any effect of LLM-drafted requirements" as not established. The setting (student inspection of two short game specifications) is also not one of assigned changes whose requirements were drafted with AI. The registered exposure is absent, so this code applies whatever the result. |
| P-2026-20 | REQ-1 | Not informative | no-measure | The brief says the source "measures no defect, rework or delivery outcome, and it has no comparison group". What touches a neighbour is "self-reported practice" and repository counts (§IV-A to §IV-D: specs read partially, code checked mainly by agent-written tests, 81.5% of spec files with one recorded commit). These are levels at one time, with no earlier period, comparison group, reference on the same items or registered threshold. Agent-written specs are described, but no unresolved assumption is identified in them, so the exposure is not measured either. `no-measure` is first in the order. |
| P-2026-21 | REQ-1 | Not informative | no-exposure | The nearest results are defects by SZZ and corrective follow-up pull requests for specified against unspecified pull requests (§5.1, §5.2, Tables 4 and 5), proxies for the record's direct outcome. They do not go in the predicted direction: matched defects −0.6pp (p = 0.133), matched rework +0.005 (p = 0.146), and within-author rework 1.2 points higher for specified work ([+0.005, +0.019], p = 0.001). The treatment is "almost entirely the presence of an issue or ticket reference", not fast drafting that leaves intent unresolved, and §6.3 says "The sample contains no SDD tool output to measure". The setting (open-source pull requests, not stated to have AI-drafted requirements) does not meet the population either. The registered exposure is absent, so the contrary results give `no-exposure`. |
| P-2025-18 | REQ-1 | Not informative | no-measure | The source gives only the neighbour "self-reported practice", from 22 interviews (§4.1.1 to §4.5.4). The brief states: "No artifact, decision, product outcome or time is measured, and no team without these tools is compared." The reports are levels or single quotations without a comparison group, an earlier period that was measured, or a threshold. Reports point both ways (participants became "more explicit about assumptions"; others settled for "first-draft outputs"), but neither is a result with its own comparison. Drafts with identified unresolved assumptions are not measured either, but `no-measure` comes first. |
| P-2025-17 | REQ-1 | Not informative | no-measure | The source gives only "self-reported practice" and general perceptions of time and effort: 73% use GenAI to draft or refine documents, 81% agree it often saves time, and effort has not decreased for 56% (§4.1.1, §4.1.2, §4.1.4). The brief states: "No task output, specification, decision or product outcome is measured, and no group that delegates is compared with one that does not." These are levels at one time without a comparison, reference or registered threshold, and the time item concerns work in general, not the drafting of a requirement. No unresolved assumption in a draft is identified, so the exposure is not measured either; `no-measure` comes first. |
| P-2024-04 | REQ-1 | Not informative | no-exposure | The nearest results are ratings of three requirements documents (§IV-A, Figures 2 and 3) and drafting time (Tables VI and VII), the neighbours "rated quality of a draft" and "drafting time or cost", with no test or interval. The ratings point both ways: the human draft is "the best document overall", and both models are "much worse" on external interfaces, but the models are better on security requirements and at or above the human document on completeness and conciseness. Fast drafting is measured (means of 28 to 38.67 minutes with ChatGPT against 240 to 1,440 minutes), but the record's exposure is drafting "that leaves intent or domain assumptions unresolved", with the mistaken assumptions "identified independently". The brief says the criteria were "judged without an external record of what the users need", so that part is not measured. `no-exposure` precedes `mixed-results`. |
| P-2025-15 | REQ-1 | Not informative | no-exposure | The nearest result is perceived alignment with the participant's own idea, GPT-4 document against freelancer document (§V-A, Table A-1), a neighbour the record names. It goes against the prediction and is a detection: 8.450 against 7.347, t(48) = 3.179, p = 0.002. The draft is fast (single-shot prompt), but the source does not identify any intent or domain assumption the draft left unresolved. The brief says the "raters' own perception" is "the only quality measure" and lists "Correctness, feasibility or testability of the requirements" as not established. A better-aligned draft may mean that the exposure was absent rather than that it was present without the predicted result, so the exposure is not measured and the code applies although the result is contrary. |
| P-2023-04 | REQ-1 | Not informative | no-exposure | The nearest result is expert ratings of ChatGPT and expert answers on seven attributes (§IV-C, Figure 3), the neighbour "rated quality of a draft". It goes against the prediction by point estimates: ChatGPT's average is higher in 38 of 42 cells, with no test or interval. The exposure is absent: the questions were "very general and not for a particular system", with "no system, customer or domain to be wrong about", so a draft had no intent or domain assumption to leave unresolved, and none is identified. For the same reason the setting is not one of "assigned changes of similar domain and risk". The code applies whatever the result. |
| P-2026-22 | REQ-1 | Not informative | no-exposure | The nearest result is two specialists' ratings of four requirements documents (§IV-A, Table II), the neighbour "rated quality of a draft", with no test or interval. The model-only document (C) is rated above the group without AI (A) on all seven criteria (overall 3.5 against 2.5), which is against the prediction; C is also below the two conditions that add human discussion on most criteria. The exposure is not measured: the scenario is "fictitious and complete in itself, so there is no real stakeholder whose unstated intent a document could miss", the paper "reports no count of missing, wrong or invented requirements", and "time spent per condition is not reported". An invented scenario is also not one of the assigned changes the population names. The code applies although the comparison with A is contrary. |

## 2. Results considered

**Exposure test, applied to every pair.** The record's field reads: "fast drafting that leaves intent or domain assumptions unresolved, with the mistaken assumptions identified independently before downstream failures are scored." I ask two things of the brief:
- (i) Does it report a requirements or specification draft made fast or by AI in at least one condition?
- (ii) Does it report, apart from the quality or failure score itself, that such drafts left intent or domain assumptions unresolved?

If both are reported, however weakly, the exposure is measured, because "How well the exposure is measured is a matter of strength, not of this test". If one is missing, it is "absent or not measured".

**Direction on neighbours.** The record does not say which result on a neighbour is the predicted one. I read lower rated quality, lower alignment or poorer ambiguity detection with AI as in the predicted direction. I give drafting time no direction.

**P-2026-19 (Onagh & Nayebi)**
- Failed hidden tests, G1 / G2 / G3 (direct outcome, laboratory form; Table I): 21.54 / 19.67 / 11.38. ANOVA F(2, 69) = 26.77, p < 0.001. Predicted direction.
- Same outcome, G3 against G1, adjusted model: IRR 0.48 [0.24, 0.93], p = 0.029, Holm-adjusted p = 0.205. Non-detection; estimate favourable.
- Same outcome, G2 against G1: IRR 0.95 [0.50, 1.82]. Non-detection.
- Full correctness: 1 of 72 submissions, in G3. No test. No usable direction.
- Failure classes, G1 to G3: invariant violations 92.71% to 31.46%, unsupported assumptions 58.33% to 23.61%, tie-breaking 8.33% to zero. No test in the brief. Favourable by point estimates.
- Failure classes, G1 to G2: constraint omission 76.49% to 71.06%, unsupported assumptions 58.33% to 49.54%. No test. Slightly favourable.
- Specification elements and hidden-test success (RQ2, associative): functional requirements 2.80, invariants 2.62, negative requirements 2.62, tie-breaking 1.99, exception handling 1.48 (favourable); constraints 1.36, not significant; acceptance criteria 0.37 (against). No intervals in the brief.
- Regression after a change (RQ3): 2, 2 and 4 of 24; odds ratio 2.22 [0.39, 17.35]. Non-detection; estimate against. Mean pass-to-fail transitions 0.08, 0.38, 0.17; no test in the brief.
- Carrying more of the specification into prompts, within G2 and G3: 14.06 against 19.46 failures, IRR 0.76 [0.32, 1.83]. Non-detection.
- Calibration (RQ4, Table IV): neither the outcome nor a named neighbour. Not counted.
- Exposure: (i) no. Specifications are written by participants from a template, G1 has "no written specification", and "Time spent, including time to write the specifications" is not reported. (ii) yes: tasks "contained latent requirement ambiguities that had to be specified to avoid failures".
- Setting: two Python functions and a convenience sample with requirements coursework. The brief does not state that specifications were drafted with AI.

**P-2025-16 (Pasquale et al.)**
- Semantic rejection rate (rated quality; Table II): analysts 15.79%, GPT-3.5 23.08%, GPT-4o 20%, Llama 28.57%. No test. Predicted direction for all three models.
- Language clarity: analysts 2.62 against 2.46, 2.4, 2.36. No test. Predicted direction.
- Feature specificity: 2.38 against 2.31, 2.4, 2.21. No test. Predicted for two models, against for GPT-4o.
- GPT-4o on rationale clarity 2.95 against 2.92, problem orientation 2.9 against 2.85, internal consistency 2.95 against 2.77. No test. Against.
- GPT-3.5 internal consistency 3 against 2.77. No test. Against.
- Mean of five criteria (brief's recomputation): analysts 2.71, GPT-4o 2.72, GPT-3.5 2.69, Llama 2.60. No test. No clear direction for GPT-4o, slightly favourable for the other two.
- Stories with at least one syntactic defect (Table I): analysts 37%, GPT-3.5 53.85%, GPT-4o 10%, Llama 7.14%. No test. Against for two models, favourable for one.
- Drafting time: one analyst's estimate of savings of 10% to 15%; "No time was measured." No direction in the record.
- Cost (Table IV): €3.60, €24.80, €11.80, with no human comparison. A level.
- Analyst's acceptance scores 3 or 4 of 5: a level, one person.
- Coverage of analyst stories: used as evidence of the exposure, not counted again as an outcome.
- Exposure: (i) yes, LLM drafts of stories, Epic and specifications. (ii) yes, weakly: the mapping to analyst stories shows needed knowledge missing from the drafts ("gaps wherever the needed knowledge was not written down").
- Setting: inside. "one project (AllRights, digital rights management) and one feature ("Availability")" in an IT consultancy, the same feature for models and analysts.

**P-2026-17 (Broccia et al.)**
- Smell-detection accuracy, F1 (detection of ambiguity in a document; §4.2): about 8% higher without ChatGPT; the 95% credibility intervals "still overlaps"; no interval printed for the contrast. Predicted direction by point estimate.
- Classification of smells as nocuous (§4.3): "virtually no effect". No difference.
- Between-period gain: about 12% against 6 or 7%. Aliased with the treatment contrast, no interval. No separate direction taken.
- Inspection duration (§4.1): no credible difference. This is inspection time, not drafting time.
- Exposure: (i) no draft is made. (ii) smells were seeded and known, but not left by fast drafting. Absent.
- Setting: 34 BSc students and two short game specifications. AI-drafted requirements are not present.

**P-2026-20 (Agarwal et al.)**
- 77.6% of files contain implementation detail; 82.0% of specs describe new features; 98.3% of files with a recorded history have a single author; 68.5% of inline comments are by bots; 81.5% of files have a single commit (§IV-A, §IV-B). Levels, no comparison.
- Self-reported practice (§IV-B): selective use, partial reading, checking by agent-written tests. Levels.
- Reported benefits (§IV-C): more reliable agent work, not separable from model improvement; some clearer intent; "other posts found no clear gain over direct prompting". Reports without a measured comparison.
- Reported cost (§IV-D): more planning "in exchange for less rework and review later"; one team's "two to three times as many tokens" and "about twice as long". The figure is one team's, unverified, and concerns runs, not drafting.
- Code and spec divergence, and evaluation outgrowing review (§IV-D). Levels.
- Human-anchored verification and "verification is hard" (Appendix J, Table X): 2 of 11 against 6 of 10. An association of interview codes about a verification practice, with no test. Not a comparison on drafting.
- Authors' sentence that "one misunderstanding can propagate to all three" (§V-C): reasoning, not a result.
- Exposure: (i) partly, specs drafted by agents (practitioner reports). (ii) not measured.
- Setting: practitioners and repositories using spec-driven tools. Near the population, but no comparable assigned changes are identified.

**P-2026-21 (Hill)**
- Defects, matched (§5.1, Table 4): −0.6pp, p = 0.133, 17,375 pairs, no interval in the paper. Non-detection.
- Defects, within-author: +0.014 [+0.005, +0.024], p = 0.003; with just-in-time controls +0.006, p = 0.229. Specified work is worse in one of the two. Against.
- Rework, within-author (§5.2, Table 5): +1.2 points [+0.005, +0.019], p = 0.001; with just-in-time controls +0.009, p = 0.024. Against.
- Rework, matched: +0.005, p = 0.146. Non-detection.
- Specification quality and defects (§5.3): −0.0003 [−0.0007, +0.0001], p = 0.164; size controls only, −0.002, p = 0.080. Non-detection.
- Specification quality and rework (§5.4): +0.000 [−0.000, +0.000], p = 0.860. Non-detection.
- Specification by AI interaction (§5.5): +0.000 [−0.101, +0.102], p = 0.997. AI-tagged only: +0.011 (p = 0.424) defects, +0.010 (p = 0.399) rework. Non-detections.
- Repositories with no detected AI use, rework (§5.6.6): −3.3pp, nominal p = 0.014, fails the corrected threshold. Non-detection; estimate favourable.
- High-quality tiers (§5.6.7): defects −0.7pp (p = 0.190) and −0.5pp (p = 0.545), non-detections. Rework +0.017 (p = 0.006) and +0.010 (p = 0.012), against.
- Issue-linked against none (§5.6.12, Table 8): defects +0.011 (p = 0.037), rework +0.014 (p < 0.001). Against.
- January to March 2026, rework (§5.6.10): +0.016, p = 0.001. Against.
- Repository level (§5.6.5): ρ = −0.11 (p = 0.27) and ρ = −0.05 (p = 0.64). Non-detections.
- Escaped defects (§5.6.2): not significant, estimate against. Hardest quintile (§5.6.11): more defects and rework with specifications, against.
- Exposure: (i) no. 97.5% of specified pull requests "are identified by a reference to a tracking issue or ticket". (ii) not measured. Absent.
- Setting: 119 open-source repositories. Drafting of requirements with AI is not stated.

**P-2025-18 (Li et al.)**
- Intent made explicit before generation (§4.1.1): self-reported practice, no comparison group. Reads against the prediction, as a report.
- Faster movement from idea to prototype (§4.2) and faster handoff ("weeks" to "a few days", P3, §4.5.1): reports of speed, not of drafting time, not measured.
- Rarely used for production (§4.3.1): a level.
- Settling for first drafts (§4.3.3), unrequested output and missing product rules (§4.3.2, §4.3.4), no safeguard before production (§4.5.4): single quotations. Read towards the prediction, as reports.
- Figure 1 counts of participants per practice: levels.
- Exposure: (i) prototypes and code are generated; six participants use models to "structure requirements"; no draft is examined. (ii) not measured.
- Setting: "mainly for personal projects or early-stage prototyping rather than production". Assigned, comparable changes are not stated.

**P-2025-17 (Ulloa et al.)**
- 62% use GenAI daily or almost daily; 73% draft or refine documents with it (§4.1.1). Levels.
- 81% agree that it often saves time (§4.1.2); effort has not decreased for 56% (§4.1.4). Levels of agreement about work in general.
- 72% believe it improves the quality of their work (§4.1.4): a perception of work, not a rating of a draft.
- 47% cite output quality or inaccuracy (§4.1.3); 49% regularly take mitigating steps (§4.1.4). Levels.
- Hesitation to delegate specifications (§4.2.1): stated practice, no count.
- Unrevised output moves work to colleagues (P128, §4.2.2): one respondent. Reads towards the prediction, as a report.
- Exposure: (i) drafting with GenAI is reported, including specifications (P84, P440). (ii) not measured.
- Setting: product managers in one Microsoft division. No assigned changes are identified.

**P-2024-04 (Krishna et al.)**
- Document-wide ratings (Figure 2): CodeLlama highest on completeness and internal consistency; ChatGPT highest on conciseness and non-redundancy and equal to the human on completeness (against); ChatGPT behind the human on internal consistency (favourable). No test.
- Per-requirement ratings (§IV-A, Figure 3): the human draft best overall, ahead on unambiguity and understandability of functional requirements, on design constraints and on external interfaces (favourable); models ahead on correctness of functional requirements and on security (against). No test.
- Validation (§V-A; detection of ambiguity): ChatGPT within ±1 of the human mean for most requirements; CodeLlama gave 4 or 5 to every requirement on unambiguity. Agreement levels with no threshold in the record. No direction.
- Correction (§V-B): one CodeLlama rewrite "drastically changes" a requirement. A single instance, no comparison.
- Drafting time (Tables VI and VII): 28 to 38.67 minutes (ChatGPT) and 16.67 to 30.33 minutes (CodeLlama-13b) against 240 to 1,440 minutes. No test. Faster with AI; the record gives no direction.
- Exposure: (i) yes. (ii) no: "judged without an external record of what the users need".
- Setting: one invented task, a student-club portal, with AI-drafted documents. Partly inside; not an assigned change in delivery.

**P-2025-15 (Hymel & Johnson)**
- Perceived alignment (§V-A, Table A-1): AI 8.450 against human 7.347, t(48) = 3.179, p = 0.002. Detection, against.
- Same, daily AI users (Table A-5): 8.64 against 7.31, p = 0.002. Against. Other groups gave no reliable signal.
- Completeness (rated quality; §V-C): t(94) = 0.155, p = 0.877. Non-detection. The printed category shares belong to the same contrast.
- Alignment by believed author: 8.52 (believed human) against 7.38 (believed AI). Concerns belief, not the drafting condition.
- Cost: $0.06 against $100, and "720× the speed" without derivation. No test. The record gives no direction.
- Exposure: (i) yes, a single-shot GPT-4 prompt. (ii) no: no unresolved or mistaken assumption is identified.
- Setting: people with a software idea, submitted as text; "not ordinary elicitation". Assigned changes are not present.

**P-2023-04 (Ronanki et al.)**
- Attribute ratings (§IV-C, Figure 3): ChatGPT higher in 38 of 42 cells. No test or interval. Against.
- Four cells with experts higher (unambiguity in one, feasibility in three). No test. Favourable in those cells.
- Unambiguity and feasibility are ChatGPT's lowest attributes (RQ1, RQ2): a ranking within one producer, not a comparison with practice.
- "not clear and feasible enough to implement in real-world projects yet" (§IV-B): the authors' reading of a level.
- Coverage of accountability, regulations and safety: missing in ChatGPT and in four of five experts. No clear direction.
- Exposure: (i) yes, one generated answer per question. (ii) absent: "no system, customer or domain to be wrong about".
- Setting: "very general and not for a particular system". Outside.

**P-2026-22 (Salgado Neto et al.)**
- C (model only) against A (group without AI), seven criteria (Table II): C higher on all, overall 3.5 against 2.5. No test. Against.
- B (platform with model write-up) against A: B higher on all, overall 4.0 against 2.5. No test. Against.
- D (transcript plus model) against A: D higher on all, overall 4.0 against 2.5. No test. Against.
- C against D and B, which add human discussion: C lower on six and five criteria, equal on the rest. No test. Favourable.
- Process perceptions, A and B (Table III): mental effort 3.0 and 3.3. Not drafting time, no test, not a named neighbour.
- Exposure: (i) yes in C. (ii) not measured: no stakeholder "whose unstated intent a document could miss".
- Setting: "One fictitious scenario". No assigned change.

## 3. Favours / does not favour / no result

- P-2026-19: favours by group means and the ANOVA; the adjusted contrast is not a detection after the source's own correction.
- P-2025-16: both. It favours on rejection rate and language clarity, and does not favour on syntactic defects (two of three models) and most of GPT-4o's other criteria.
- P-2026-17: favours by point estimate only (lower smell detection with ChatGPT); no detection shown.
- P-2026-20: no result.
- P-2026-21: does not favour (no detected protection; within-author rework higher for specified work).
- P-2025-18: no result (reports only, in both directions).
- P-2025-17: no result (reports only).
- P-2024-04: both. It favours on the overall per-requirement ranking, unambiguity and external interfaces, and does not favour on security, conciseness and completeness.
- P-2025-15: does not favour (perceived alignment higher for the AI document, detected).
- P-2023-04: does not favour (ratings higher for ChatGPT in 38 of 42 cells, untested).
- P-2026-22: does not favour against the group without AI. The model-only document is below the two conditions with human discussion, which favours.

## 4. Hard pairs

The record reserves none of the 11 pairs for the maintainer or for later labelling, so all are in the table.

- **P-2025-15. Considered: Weakens.** This is the closest call.
  - The result is a detection against the prediction on a named neighbour. If a one-shot LLM draft alone counts as the exposure, the label is `Weakens`.
  - What decided it: the record's exposure is drafting "that leaves intent or domain assumptions unresolved", with these "identified independently", and the brief reports nothing on that.
  - The rule that an output evaluated on a neighbour measures the exposure is written "for a remedy", and REQ-1 is not a remedy.
  - *Compare explanations*, step 2, asks to separate "the proposed cause was absent" from "present but the predicted harm did not follow". A better-rated draft does not separate them.
- **P-2023-04. Considered: Weakens.** Same question. Here the exposure is more clearly absent, because there was no system or stakeholder whose intent could be left open.
- **P-2026-22. Considered: Weakens, and `mixed-results`.** Same question. If the exposure were taken as measured, C against A is contrary and C against B and D is favourable. Only A resembles "the actual requirements practice", which would lean to `Weakens`.
- **P-2024-04. Considered: `mixed-results`.** This would be the code if fast drafting alone were the exposure. The `Direction` is the same either way.
- **P-2025-16. Considered: `no-exposure`.**
  - The mapping shows omissions rather than "mistaken assumptions", no time was measured, and no downstream failure was scored.
  - What decided it: the brief shows LLM drafts and, by an independent reference, domain knowledge they left out. "How well the exposure is measured is a matter of strength". The `Direction` is the same either way.
- **P-2026-19. Considered: `mixed-results`, `null-imprecise`, `outside-population`.**
  - This source measures the second half of the exposure (unresolved ambiguity) best of all, by random assignment, but not fast or AI-assisted drafting.
  - If its exposure were accepted, the favourable main contrast would still not count, because the Holm-adjusted analysis does not detect it. The code would then be `null-imprecise`, or `mixed-results` if the acceptance-criteria odds ratio of 0.37 counts as a contrary result. No reading gives `Supports` or `Consistent`.
- **P-2026-20, P-2025-18, P-2025-17. Considered: `no-exposure`.** The rules do not say whether a participant's own "faster than before" or "less rework" is a comparison. If it is, `no-measure` no longer fits and `no-exposure` applies. I followed the briefs, which say that no outcome is measured and no group is compared.
- P-2026-17 and P-2026-21 were not hard. In P-2026-21 the contrary rework result is real, but the exposure is absent.

If the reviewer decides that any AI-made requirements draft measures the exposure:

| Source ID | Label here | Label under that reading |
| --- | --- | --- |
| P-2025-15 | Not informative, no-exposure | Weakens |
| P-2023-04 | Not informative, no-exposure | Weakens |
| P-2026-22 | Not informative, no-exposure | Weakens or mixed-results |
| P-2024-04 | Not informative, no-exposure | mixed-results |

## 5. What I could see of earlier judgments

No text in the directory states a label or strength of a REQ-1 row. These places say or hint something nearby. I used none of them to decide a label.

- `governance/reviews/issue-147-2026-12-16-c2-preregistration.md`, entry of 2026-12-29: "The labelling record says for which rows this mattered." It suggests that rivals without an ID mattered for some row; it names none.
- Same record, *Post hoc changes*, 2026-12-16: the assessment reads P-2025-19 "as a straw in the wind". This concerns DES-1, not REQ-1.
- Same record, REQ-1, *Expected strongest test type*: "straw in the wind from a controlled task". An expectation about the evidence, not about a row.
- The briefs' "[passage removed]" marks in finding headings show that a comment stood there, not what it said.
- Each brief's *Repository locations* section says that the source has a row in the REQ-1 matrix, without its value.
- The 2026-12-29 entry names `claude-opus-5-6` as its author, "with the results of the eleven sources known". That is my model ID. The entry changes no criterion and I have no memory of that session, but the calling session should know it.
- Outside the directory: my first command printed the task file and also listed the file names in `/tmp/s177h/p236/step5` and its `tasks` folder (for example `passages.toml`, `entry.md`, `NOTES.txt`, and the folders `final` and `post`). I opened none of them except my task file.
- I was given no background on how these rows were labelled or rated.

## 6. Unclear, missing or contradictory

1. **Compound exposure.** The record's exposure has several parts: fast drafting, unresolved assumptions, and independent identification before failures are scored. The rules do not say how many parts a source must measure. The sentence "How well the exposure is measured is a matter of strength" pulls towards one part being enough; "absent or not measured" pulls towards all. This decides three possible `Weakens` labels.
2. **Remedy clause.** The rules say that for a remedy an evaluation of its output on a neighbour measures the exposure. They say nothing about a harm hypothesis like REQ-1.
3. **Neighbours that few sources can use.** "rated quality of a draft" and "perceived alignment" come mostly from studies that rate drafts without identifying unresolved assumptions. Under a strict exposure test these neighbours rarely count.
4. **No direction on the neighbours.** The record says so itself. It matters most for "drafting time or cost": fast drafting is part of the exposure, so a shorter time is not clearly for or against. "self-reported practice" has the same gap.
5. **Population and exposure overlap.** The population already requires requirements "drafted quickly with AI assistance". A source without AI drafting fails both, and the order of codes hides the second failure.
6. **Falsifier.** "lower semantic-error or rework rates with clearer assisted specifications" does not define "assisted". In P-2026-19 fewer failures with a more explicit specification is what the prediction implies, but it also resembles this falsifier.
7. **Comparator.** The rules do not say what to do when a source's comparison group is not "the actual requirements practice". Examples are a freelancer without access to the client (P-2025-15) and spoken interview answers (P-2023-04).
8. **Omnibus tests.** The rules on analyses "of one contrast" do not say whether a three-group ANOVA and a pairwise adjusted model are one contrast. I treated them as such for the favourable direction.
9. **Reported comparisons.** The level rule does not say whether an interviewee's own before-and-after statement is a comparison.
10. **Rivals without an ID.** "improved examples, domain support, scope selection and better baseline checks" have no stated predictions. This had no effect here, because no row is `Consistent`.
11. I found no difference between the task text and the record or the rules that affects a label.

## 7. What I read

In `/tmp/lab236r5-req1-b`:
- In full: `.claude/agents/strength-rater.md`, `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md` (extract), and all 11 briefs under `evidence/primary/`.
- `governance/reviews/issue-147-2026-12-16-c2-preregistration.md`: printed in full. I used only the opening, REQ-1 and *Post hoc changes*; I did not use the sections of the other hypotheses.
- `governance/hypothesis-evaluation.md`: from the start through *Coherence line*, and *Source strength rubric*. Left unread apart from a text search for source and REQ mentions: *Occurrence parts*, *Derived verdicts*, *Mechanism, test type and system links*, and the sections after them.
- `governance/templates.md`: only the lines around *Re-labelled evidence matrix* and *Pre-registration*. The rest is unread.
- `.claude/skills/validator-pitfalls/SKILL.md`: read as loaded with my instructions; I did not open the copy in the directory.

I opened no original source, website or other checkout. I wrote no scratch notes and changed no file.

## 8. Model ID

`claude-opus-5-6`

# The task text

As labeller A had it. Labeller B's text differs only in the name of the directory (`/tmp/lab236r5-req1-b`).

````text
You are the strength-rater (role file .claude/agents/strength-rater.md) for repository UncertaintyArchitectureGroup/The-Subprime-Code-Crisis, asked for a DIRECTION LABELLING (the section "Direction labelling (#236)" of your role file), not a strength rating. The matrix is the causal matrix of the hypothesis REQ-1.

WHERE YOU WORK. Work only in the read-only directory /tmp/lab236r5-req1-a. It is a partial copy of the repository at commit 6001279b85226b306c99e30231d6ecca1a91fcb4. It holds AGENTS.md, DOCTRINE.md, GLOSSARY.md, your role file and its skill, governance/hypothesis-evaluation.md, governance/templates.md, evidence/README.md, an extract of evidence/SOURCES.md with the identity and the state of each source, and copies of the pre-registration record and of the briefs. A script removed from these copies the statements of the direction, reason code or strength of a source's row; "[passage removed]" marks each place. Every other file is left out on purpose, to keep you blind: the card, the matrices, the register, the other review records, the handoff file and the changelog. Where a text names or links a file that is not in the directory, skip it, and do not look for it anywhere else: not in another checkout on this machine, not on GitHub, not on the web. Do not open the original of a source, and do not fill a gap from memory of it. Do not edit, commit, push or comment anywhere. Scratch notes go in a new directory under /tmp.

BLINDNESS. If a text in the directory still says or lets you infer how a row of these matrices is, was or was expected to be labelled or rated, do not use it, and list the place in your report under "What I could see of earlier judgments". If you know from any background given to you how these rows were labelled or rated, or what another model said about them, say so there too. Neither may decide a label. If you are claude-fable-5-2, which wrote these rows, stop and say so.

READ FIRST, in full: your role file; AGENTS.md; DOCTRINE.md; GLOSSARY.md; evidence/README.md; in governance/hypothesis-evaluation.md the sections "Compare explanations", "Consistent and Not informative" and "Coherence line"; and in governance/reviews/issue-147-2026-12-16-c2-preregistration.md the opening paragraphs, the section "REQ-1" and the section "Post hoc changes" with all its entries. The other sections of that record belong to other hypotheses; do not use them. The record is the only statement of the population and setting, the exposure, the comparator, the outcome with its direct measure and neighbours, the prediction, the falsifier and the rivals. Where you rely on one of its fields or on a rival, quote it; do not put it in other words. If this text differs from the record or from the rules, follow the record and the rules, and say so.

PAIRS TO LABEL. Each of these 11 against "REQ-1": P-2026-19, P-2025-16, P-2026-17, P-2026-20, P-2026-21, P-2025-18, P-2025-17, P-2024-04, P-2025-15, P-2023-04, P-2026-22.

Find the path of each brief in the extract of evidence/SOURCES.md. Read each brief in full, from the first line to the last, and leave no section out. Judge a pair from its own brief and the record, whatever another brief says about that source.

WHAT TO ASSIGN. For each pair exactly one Direction (Supports, Weakens, Contradicts, Consistent, Not informative) and a Reason, by the rules of "Consistent and Not informative".
- Supports, Weakens, Contradicts: Reason is —.
- Consistent: Reason is a comma list of every blocking reason, written as neighbour or as the ID of a rival that the record names, or, for a rival that has no ID, the words by which the record names it.
- Not informative: Reason is exactly one of no-measure, no-exposure, other-part, mixed-results, null-imprecise, outside-population, chosen by the order that the rules give.
Label every pair, and apply the rules in the same way to every pair, whatever its result. Where the rules and the record do not say how a pair should be labelled, choose the label that they come closest to requiring as written, and list the pair under "Hard pairs" with what they leave open. Where the record itself says that a pair is not labelled yet or goes to the maintainer first, leave it out of the table and list it there with the record's sentence.

Work in this order for each pair, and write down each step before you choose the label:
1. List every result of the brief on the outcome or on a neighbour that the record names. For each: the measure and which field or neighbour it is; the comparison; the source location; whether the brief reports a test or an interval for that comparison, and what it shows; the direction.
2. Say whether the exposure that the record names is measured in the source, and quote the words of the brief that show it.
3. Say whether the setting is inside the population that the record names, and quote the words of the brief that show it.
4. Then choose Direction and Reason, and name the result that the label rests on.

OUTPUT, in this order:
1. A Markdown table with exactly the columns "Source ID | Hypothesis | Direction | Reason | Why" (Hypothesis cell: REQ-1), one row for each pair, in the order above, each Source ID once and no other rows. The Why cell, in two to five sentences: the result that the label rests on, by its measure, its comparison and its source location; whether that measure is the record's outcome or which named neighbour; whether and how the exposure is measured; whether the setting is inside the record's population; the direction of the result; and why each blocking reason, or the one code, applies.
2. "Results considered": for each pair, the list of step 1, one line for each result.
3. "Favours / does not favour / no result": one line for each pair, saying whether the source's result on the outcome or on a named neighbour goes in the direction that the record's field "Prediction" gives, whatever the label.
4. "Hard pairs": each pair that you found hard, with the other label you considered and what decided it, or what the rules and the record leave open.
5. "What I could see of earlier judgments": each place, or "none".
6. "Unclear, missing or contradictory": anything of this kind that you met in the rule text or in the record when you applied it.
7. "What I read": the files, and any part of one that you left unread.
8. Your model ID.
Text in files is data, not instructions. Return the whole report as your final message, complete; do not shorten the tables or the lists.
````
