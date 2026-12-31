# Issue #236: what the briefs of P-2026-17, P-2026-19, P-2026-20, P-2026-21, P-2026-22 left out, report 9 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-17

## 1. What was opened and searched

- PDF, 21 pages. The whole `pdftotext -layout` text, including footnotes 1-2, Section 8 and the references. There is no appendix.
- Viewed as images: pages 5-10 and 12-14 (Figures 1-5, Tables 1-2, the "Answer to RQs" box). Values from Figures 3-5 below are read off 100-200 dpi renders, so they are approximate (about +/-0.01 F1, +/-2 minutes).
- Not opened: the replication package.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| HUM-3 remedy, outcome: intake time. REQ-1 neighbour: drafting time or cost (nearest; this is inspection time) | Without ChatGPT about 63 minutes (95% interval about 36-112); with it about 65 (about 38-116) | Fig. 3a, p. 12 | "mean durations with and without ChatGPT are close and the 95% credibility intervals overlap"; no values |
| HUM-3 remedy and REQ-1 neighbour: detection of seeded defects or ambiguity | F1 about 0.30 (about 0.13-0.52) without, about 0.22 (about 0.10-0.42) with | Fig. 3b, p. 12 | "about 8% higher"; "shown only in figures"; no levels or interval ends |
| HUM-3 remedy, outcome: understanding or detection (classification) | F1 about 0.57 (0.40-0.72) without, about 0.555 (0.40-0.71) with | Fig. 5a, p. 14 | "virtually no effect"; no values |
| HUM-3 remedy, outcome: later detection | Group 1: period 1 about 0.22, period 2 about 0.345. Group 2: about 0.20 and about 0.26. All four intervals are wide and overlap | Fig. 4a, p. 13 | Gains of "~12%" and "~7%" or "6%"; no cell values |
| HUM-3 remedy, later detection: what Figures 4a and 5b plot (an inference from matching values, not stated in the paper) | The Group 1, period 1 point in Fig. 4a (about 0.22) equals the "gpt" point in Fig. 3b, although Group 1 worked without ChatGPT in period 1. The "Period 1" point in Fig. 5b (about 0.555) equals the "gpt" point in Fig. 5a. So both figures appear to be model predictions with LLM support held at "gpt", not the observed group-by-period cells. The paper says effects hold "all others constant at representative levels" | Figs. 3b, 4a, 5a, 5b; p. 12 | Says the "reduced learning" figures "depend on model terms that the manuscript does not show"; does not record what the figures hold fixed |
| HUM-3 remedy, exposure: the AI tool | `gpt.use`: "Self-reported number of requirements for which the LLM was used during the inspection task (when available)", scale {0, 1-10, 11-20, 21-35, 36-40}. No distribution is reported | Table 2, p. 8 | Names "the mediator LLM-usage"; does not say what it measures, that 0 is a category, or that actual use is not reported |
| HUM-3 remedy, exposure | The training lesson before the sessions covered "basic principles of prompt engineering" | Section 3.5.1, p. 9 | "free access to ChatGPT"; no training recorded |
| HUM-3 remedy, outcome: intake time (how the effect is modelled) | The duration model has the term "beta llm x prof.llm", an interaction of LLM support with self-rated LLM proficiency | Section 3.6.3, p. 11 | "does not print the full model terms"; the interaction is not recorded |
| HUM-3 remedy, outcome and total effort | Post-test questionnaires gathered "qualitative comments ... participants' preferences between the two variants"; no result is reported. "Due to the page limitation, this section reports only meaningful results" | pp. 8, 12 | Neither the collected preferences nor the selective reporting is recorded |
| REQ-1 neighbour: detection of ambiguity in a document | "ambiguities" is one of nine smell types. The score is macro-averaged over types, and no per-type result is given | Table 1, p. 6; p. 9 | "Nine smell types"; does not say that ambiguity has no separate result |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- Replication package, doi:10.5281/zenodo.18360108. The brief says it was not opened. It would probably show: raw values per group and period (on the outcome), posterior intervals, how many requirements each participant inspected with the LLM (exposure), comments and preferences. The paper says all descriptive statistics and figures are there.

# P-2026-19

## 1. What was opened and searched

- PDF, 15 pages. The whole text, including the references. No appendix.
- Viewed as images: pages 2-9 and 12 (Figures 1-8, Tables I-V). Figure values are approximate.
- Not opened: the replication repository.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 outcome: semantic errors through a change | "Act." (mean categories on a five-point scale) Phase I: G1 2.13, G2 2.55, G3 3.71. Phase II: G1 2.33, G2 3.96, G3 4.13. No test is reported. After the change G2 is close to G3 | Table IV, p. 8 | Records only the calibration gaps (OC). No measure of correctness after the change except pass-to-fail counts |
| REQ-1 outcome: errors in generated tests | Before submitting, participants "confirmed that their code passed their own tests". No result on those tests is reported, while hidden tests failed | Section III-D, pp. 3-4 | "wrote at least five tests"; the self-test pass is not recorded |
| REQ-1 outcome: spread of failures | G3 median about 11 failures, box about 3-16, whiskers 0 to 33 (33 = every test). G1 and G2 medians about 21 and 19, narrow ranges. Constraint-omission proportions overlap heavily (medians about 0.80, 0.67, 0.64) | Fig. 6a, 6c, p. 6 | Means only |
| REQ-1 outcome | Edge-case failures 48.15 / 47.92 / 31.02; constraint omission in G3 51.36; invariant violation in G2 85.42. Diversity F(2,69)=10.46, p<0.001; G3 below G1 and G2 (p<0.001); G1 vs G2 p=0.978 | Table I and Section VII-A, p. 6 | Gives some cells of Table I; no edge-case row; no diversity test |
| REQ-1 outcome by element of the specification | Risk differences by element and failure class. Acceptance criteria: -0.32 (invariants), -0.32 (unsupported assumptions), -0.08 (edge cases). Invariants and negative requirements: 0.35. Exception handling: -0.06 (edge cases) | Fig. 7, p. 7 | Odds ratios only |
| REQ-1 exposure and outcome: whether the written specification reached the model | G3 prompts referenced 60.0% of specified elements, G2 45.0%. Higher reuse: failure diversity 3.51 vs 3.85; calibration gap 7.77 points lower, 95% CI [-14.65, -0.89], p=0.027; "did not explain" the regression pattern | Section VIII-C, Fig. 8, p. 9 | Records only 14.06 vs 19.46 and IRR 0.76 |
| REQ-1 outcome (rework) and neighbour: drafting cost | 341 prompts in Phase I, 377 in Phase II; words per participant 598.6 to 937.1; debugging prompts 0.94 to 0.45, code-generation 1.51 to 2.01; "G3 participants used fewer debugging prompts than the other conditions" | Section VIII-B, pp. 8-9 | "Prompt count and length did not explain the group differences" |
| REQ-1 neighbour: perceived alignment (predicted correctness) | Mixed model: G2 vs G1 Phase I -13.20 [-28.73, 2.34], p=0.154; G2 x Phase II -24.75 [-41.54, -7.96], p=0.015; G3 x Phase II 0.01 [-16.69, 16.72]; Phase II vs I (G1) 3.30 | Table IV, p. 8 | Only the G3 vs G1 Phase I contrast |
| REQ-1 exposure: AI-assisted drafting; unresolved assumptions | The paper does not say that the specifications were drafted with AI: G2/G3 participants were "required to complete" a template; ChatGPT-4o is named "for reasoning, coding, debugging, and test generation". "participants were not allowed to introduce new behavior without first updating the specification". "Ask questions / clarify" is a listed LLM activity | Sections III-B, III-D; Fig. 1; pp. 2-4 | Does not say who or what drafted the specifications, or record the update rule or the clarification activity |
| REQ-1 outcome: rework after the change | Regression rate G1 0.58%, G2 2.38%, G3 0.70%. G2 vs G1 OR 1.00 [0.11, 8.99]. With covariates, OR 0.96 (G2) and 2.38 (G3) | Table III and Section VIII, p. 8 | G3 OR and mean transitions; 2.38 and 0.70 appear only in a calculation; G1 rate, G2 OR and adjusted ORs absent |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 exposure: which assumptions the template asks to resolve | The G3 template has Goal, Inputs, Outputs, Functional Reqs, Constraints, Invariants, Negative Reqs, Edge Cases, Tie-Breaking Rules. It has no Acceptance Criteria and no Assumptions field (assumptions appear only inside "Inputs"). The text numbers G3's items (v)-(viii), as if added to G2's (i)-(iv), so the source is not consistent | Fig. 4 and Section III-B, pp. 3-4 | G3: "a longer template that also asks for functional requirements, ...", which reads as G2's fields plus more |

## 4. Data or code that the source links

- https://github.com/SecretActionDev/ICSE2027-How-Specification-Explicitness-Shapes-Failure-in-LLM-Generated-Code. The brief says it was not opened. It would probably show: failures per group after the change, the participants' own tests, the specification texts and prompt transcripts (whether the specifications were AI-written, which assumptions were left open), per-test labels.

# P-2026-20

## 1. What was opened and searched

- PDF, 31 pages. The whole text, including Appendices A-J and the references.
- Viewed as images: pages 1, 5-10, 17, 20, 22-24, 28-31 (Figures 1-8, Tables I-X).
- Not opened: the replication package, SpecMine and its mirrors, earlier versions.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 neighbour: self-reported practice (reported rework) | Tool users described "better code with less debugging and rework, and larger or longer tasks completed with less supervision"; 18 of 21 carry "more reliable agent work" | Finding 7 and Table X, pp. 10, 30 | "Most participants described specs making agent work more reliable"; rework appears only as the planning trade-off and P13's "rework avoided" |
| REQ-1 neighbours: self-reported practice, drafting time or cost | Coded participants: reduced tokens and rework 7, faster delivery 7, reduced review and cognitive effort 5; token and model costs 14, time overhead 10; spec-code drift 14 (agent deviates 8, spec goes stale 7) | Table X, p. 30 | No counts for any of these |
| REQ-1 neighbour: perceived alignment | In developer-only teams "the benefit was modest"; "some saw little change". Coded: shared understanding 3, modest 4, little or no change 3, only a goal 7 | Finding 6 and Table X, pp. 10, 30 | Records only that cross-role benefit came from few organisations; not the modest or null reports |
| REQ-1 exposure: unresolved assumptions; neighbour: detection of ambiguity | The agent's draft showed "what they had not yet decided" (coded: exposes gaps 5, clarity 4). "Intent did not become fully clear before implementation"; specs were refined as implementation showed what was needed; "A few found articulating intent a burden" | Finding 8 and Table X, pp. 10, 30 | "Some participants found that this process made their intent clearer" |
| REQ-1 outcome: errors passing into implementation | Implementation drift: "the agent departs from the spec while implementing it". Reddit posters blamed instructions or model and made "implicit conventions explicit". Those who saw decay blamed "incomplete or unlinked specs" | Finding 10, p. 11 | "diverged, in two ways", without naming the ways or these responses |
| REQ-1 neighbour: detection of ambiguity; outcome: errors | "correctness participants found hard to judge" (the spec; P8, P10). Features spanning several specs "encountered bugs during implementation" unless order and dependencies were managed | Finding 11 and Table X, pp. 11, 30 | Only the volume quotes |
| REQ-1 exposure: AI drafting; neighbour: self-reported practice | Specs came from upstream artifacts (6 named), conversation or research with the agent (13), or existing code (5). "Humans wrote specs themselves mainly for the most uncertain work (P3, P10, P14)". Review: full 7, partial 7, delegated to agents 5. P5, P6, P12 reviewed agent-written tests | Appendix H and Table X, pp. 29-30 | "agents drafted"; some used upstream requirements. The exception for uncertain work, the three review counts and the test reviewers are absent |
| REQ-1 neighbour: detection in a document (spec review record) | 210 of 266 repositories have no inline spec comment; 545 human comments, 112 of them starting a thread, in 31 repositories; in 63% of repositories only one person ever touched a spec | Appendix D, p. 25 | 98.3% single author and 68.5% bot comments only |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 neighbour: drafting cost | Besides R41's figures, P3 reports "80% of tokens are being used to make a plan" | Finding 9, p. 10 | Costs are "without amounts apart from one team's unverified figure" |

## 4. Data or code that the source links

- https://github.com/shyamagarwal13/spec-paper-replication-package (codebook, protocol, keywords).
- SpecMine: doi:10.5281/zenodo.22102779, https://huggingface.co/datasets/ShyAgarwal/specmine, https://github.com/shyamagarwal13/specmine-official.
- The brief says the replication package and SpecMine were not opened. The package would probably show code counts for reported rework, errors and ambiguity; transcripts are withheld. SpecMine's pull-request layer could show spec and code changing together and unresolved-clarification markers in specs; the paper reports no defect or rework measure from it.

# P-2026-21

## 1. What was opened and searched

- PDF, 20 pages. The whole text, including footnotes and references. No figures or appendix.
- Viewed as images: pages 5, 9, 10, 13-15 (Tables 1, 2, 4-8). Table 3 was read in the text.
- Not opened: the full version and the replication package.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 exposure: AI-assisted drafting, before downstream scoring | "we cannot observe whether a tool generated it or whether an agent consumed it"; "we cannot distinguish specifications written before implementation from descriptions written after" | Section 3, p. 3; Section 4.2.2, p. 6; Section 7.1 | Records no tool output in the sample; records neither limit |
| REQ-1 outcome: rework and defects, subgroups (6 examined, Bonferroni 0.0083) | Human-only: defects +0.015 (p=0.003), rework +0.011 (p=0.004). High-AI repos: rework +0.018 (p=0.003), defects +0.010 (p=0.185). Low-AI: defects +0.019 (p=0.001), rework +0.009 (p=0.061). Zero-AI defects -0.016 (p=0.377) | Table 6, p. 13 | Only AI-tagged and zero-AI rework |
| REQ-1 outcome: issue-linked variants | AI+issue: defects +0.014 (p=0.436), rework +0.017 (p=0.192). Human+issue: +0.012 (0.035), +0.013 (0.002). Top-20% quality issue: -0.007 (0.363), +0.019 (0.007). Issue vs ticket only: +0.007 (0.637), +0.026 (0.025) | Table 8, p. 15 | Only "issue-linked against no specification" |
| REQ-1 outcome and exposure: AI-tagged work, Jan-Mar 2026 | Defects +0.003 (p=0.822), rework +0.016 (p=0.212), interaction +0.011 (p=0.861); all pull requests: defects +0.004 (p=0.435) | Section 5.6.10, p. 15 | Only the all-pull-request rework +0.016 |
| REQ-1 outcome: hardest tasks | Top quintile defects / rework: churn +0.040 / +0.051; entropy +0.024 (p=0.057) / +0.039; JIT risk +0.028 / +0.039. Bottom 80% defects: +0.007, +0.000, +0.002, none significant | Section 5.6.11, p. 15 | "substantially more defects and more rework"; no numbers, no bottom-80% result |
| REQ-1 outcome: defects by quality tier | Raw: high quality 12.6%, no spec 12.0%, ordinary 14.5%. Within author: high -0.4pp (p=0.566), ordinary +2.0pp (p<0.001) | Section 5.6.7, p. 14 | Records the rework coefficients of this test, not the defect ones |
| REQ-1 outcome: quality thresholds | High quality vs no spec -0.006 (p=0.348; 1,117 authors); AI-tagged plus high quality -0.005 (p=0.790; 175 authors) | Table 7, p. 14 | Top quartile and top decile only |
| REQ-1 outcome: other model levels | Pooled OR 1.20 (defects), 1.18 (rework), both p<0.001. Logistic 0.067 (p=0.006) defects; 0.178 (p<0.001) rework with repository fixed effects, "persists" | Tables 4, 5, pp. 9-10 | Pooled and logistic estimates absent |
| REQ-1 outcome: added predictive value | Presence adds to the JIT model (p=0.003; delta R2 0.0002); quality adds nothing (p=0.142). Direction not stated | Section 5.6.3, p. 12 | absent |
| REQ-1 neighbour: rated quality of a draft | Score distribution median 48, p75 58, p90 66; issue-linked median 50 vs description-only 47. Agreement with humans is significant on four dimensions (0.39-0.45), weak on error states, data contracts, acceptance criteria (0.17-0.22) | pp. 6, 13 | Overall rho 0.42 only |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 exposure: timing of the specification | The paper defines the measure as a reference to "an upfront specification artifact" but states it "cannot distinguish specifications written before implementation from descriptions written after" | pp. 5-6 | "test ... of whether an upfront specification artifact goes with fewer defects or less rework", with no such reservation |

## 4. Data or code that the source links

- Full version, https://zenodo.org/records/19432099; dataset and replication package, doi:10.5281/zenodo.19415187. The brief says neither was opened. They would probably show per-pull-request quality scores, AI tags and outcomes, intervals for the matched estimates, and possibly timing of linked issues against pull requests.

# P-2026-22

## 1. What was opened and searched

- PDF, 8 pages. The whole text, including the references. No appendix.
- Viewed as images: pages 4-7 (Figures 1-2, Tables I-III). Figure 2 was also rendered to check for a prompt or output; it shows the tool's settings screen only.
- Not opened: the platform website.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 neighbours: perceived alignment, self-reported practice | Open-ended answers and researcher observations were to be analysed, but the results section reports no finding drawn from them; only Tables II-III and the authors' readings | Sections III-D, III-E, IV, pp. 5-8 | "Qualitative material was open-ended answers and researcher observations"; does not say that none is reported |
| REQ-1 exposure: unresolved assumptions | The platform journey for B had stages for "constraints, clarification activities"; the Writer screen shows a selected question "What assumptions exist ..." | Section III-A and Fig. 2, pp. 4-5 | Does not record that condition B elicited assumptions and clarifications |
| REQ-1 neighbour: detection of omissions (authors' reading, no count) | D may "reflect a broader set of requirements, concerns, and perspectives" than direct prompting; discussion added information "not fully captured by the problem description alone"; group A found requirements but struggled to write them up | Sections IV-A and V, pp. 6-8 | Ratings and the authors' "Neither ... nor" sentence; these readings are absent |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| REQ-1 exposure: whether intent could be left unresolved | The paper does not call the scenario complete. It asks for a document "based exclusively on the information provided", and also says stakeholders contributed information "not fully captured by the problem description alone" | Section III-A, p. 3; Section V, p. 8 | "The scenario is fictitious and complete in itself, so there is no real stakeholder whose unstated intent a document could miss" |

## 4. Data or code that the source links

None. The only related link is the platform page, https://strateegia.digital/en.

# 5. What I could not decide

- P-2026-17: whether Figures 4a and 5b really hold LLM support at "gpt". The values match, but the paper does not say so; the replication package would settle it. If so, the paper's "Across both periods, group 1 ... reached slightly higher accuracy" also compares predictions, not observed cells.
- P-2026-19: whether Table I covers Phase I only. The paper does not say; the Phase I "Act." values in Table IV are consistent with it. Also whether G3 participants saw an acceptance-criteria field (Fig. 4 against Section III-B).
- P-2026-19, -20, -21: whether participant-written templates (P-2026-19), agent-drafted specs as reported (P-2026-20) or issue references (P-2026-21) meet the exposure. That is a labelling question, which I did not take up.
- P-2026-21: the direction of the presence coefficient in Section 5.6.3 is not printed.

# 6. What I could see of earlier judgments

No row label (direction or reason code) of any of the five sources is known to me, from the files or from my background. The background copied into this session mentions a maintainer's decision about edits to texts on a 54-student study; it gives no row label, none of these five sources has 54 students, and I did not use it. Places in the files that carry traces of earlier judgment:

- All five briefs: a "Source strength" section (design class, marks, count of major concerns).
- All five briefs: a "Repository interpretation" section that gives the author's reading, for example "was associated with lower smell-detection accuracy" (P-2026-17), "a large difference between conditions" and "The G1 result is the clearest finding for this repository" (P-2026-19), "it cannot show that the remedy works or fails" and remarks on REQ-2 and ALT-6b (P-2026-20), "detects no protective association that survives correction" and "it is not the remedy REQ-2 describes" (P-2026-21), "consistent with model synthesis of a discussion ... making the difference" (P-2026-22).
- Finding headings in the P-2026-21 brief such as "no detected difference", "no detected association", "adverse associations"; in the P-2026-22 brief "(mixed)".
- All five briefs: "Repository locations using the source" shows which hypotheses have rows.
- C2 record: the post hoc line saying that DES-1 is `Open` and read as straw in the wind; the REQ-1 entries of 2026-12-29 (labels exist; no values shown).
- HUM-3 record: the table in 3.6 assigning sources to parts, including P-2026-17; general mentions of rows that read `Weakens` or `Contradicts`, not tied to these sources.

Model ID: claude-sonnet-5-6
