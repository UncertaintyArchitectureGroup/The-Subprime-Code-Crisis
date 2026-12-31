# Issue #236: what the briefs of P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18 left out, report 10 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# Look 10: results in six REQ-1 originals that the briefs do not record

Scope: P-2023-04, P-2024-04, P-2025-15, P-2025-16, P-2025-17, P-2025-18; part REQ-1. No row is labelled and nothing is said about support. Page numbers are PDF pages.

# P-2023-04

## 1. What was opened and searched

All 8 pages (`pdftotext -layout`, plain `pdftotext` for pp. 5-7). Pages 3 and 4 viewed as images. Figures 3, 4 and 5 extracted as images and read at full size (Figure 3 for all six questions). Figures 1 and 2 seen on p. 3. There is no table, footnote of substance or appendix; section VIII is a link only. Not opened: the Zenodo record; the publisher's version.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (rated quality of a draft) | Figure 5's panels do not carry the data their labels name. Against Figure 3, the panel labelled "Unbiased & Fair Data" plots Q5 (first cell 5.24 / 7.00), "Transparency & Explainability" plots Q6 (5.56 / 7.40), "Human Oversight" plots Q3 (4.96 / 7.00) and "Other TAI Requirements" plots Q2 (5.88 / 6.60). Q1 and Q4 are correct. §IV-C names its four expert-higher cells by these panel labels. By Figure 3 the four are: Q1 unambiguity 5.64 v 4.60, Q2 feasibility 6.28 v 6.20, Q3 feasibility 6.00 v 5.40, Q6 feasibility 5.20 v 4.20 (expert v ChatGPT) | pp. 4-6, Figures 3 and 5; §IV-C | Records that the text and Figure 3 disagree on one cell (human oversight) and that the count of four holds. Does not record that Figure 5 is mislabelled, so its list of the topics the text names is not the list of cells that are expert-higher |
| REQ-1, outcome neighbour (rated quality of a draft) | Q6 block in Figure 3 (expert / ChatGPT): abstraction 5.56/7.40, atomicity 5.08/5.40, consistency 6.12/6.40, correctness 6.24/6.40, unambiguity 4.80/6.60, understandability 6.20/7.40, feasibility 5.20/4.20 | p. 4, Figure 3 | "the question 6 block rests on the text"; no Q6 values except feasibility 4.2 |
| REQ-1, outcome neighbour (rated quality of a draft) | Spread: the only dispersion reported is HR-STDEV, 1.34 to 2.96 across the 42 cells, drawn as whiskers on the expert bars. No spread for ChatGPT, no test. Example: Q1 unambiguity gap 1.04 against an expert SD of 2.14 | pp. 4 and 6, Figures 3 and 5 | Says the SD of expert scores was computed and "No statistical test"; gives no value |
| REQ-1, exposure 1 (drafted quickly) and neighbour (drafting time or cost) | No time is measured. §V asserts: "This process can reduce time and effort compared to preparing requirements manually", and that LLM outputs "may have improved quality compared to manually crafted outputs, as observed here" | p. 7, §V | Records the proposal to turn transcripts into specifications; neither the time claim nor that no time was measured |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (rated quality of a draft) | Unambiguity: ChatGPT higher in 5 of 6 cells. Feasibility: ChatGPT higher in 3 of 6 only (Q1 6.80 v 6.64, Q4 6.60 v 6.36, Q5 5.80 v 5.68) and lower in 3 (Q2, Q3, Q6). The three gains are 0.12 to 0.24; two of the losses are 0.60 and 1.00 | p. 4, Figure 3 | "on those too its averages were above the experts' in most cells". True of the two attributes pooled (8 of 12), not of feasibility |

## 4. Data or code that the source links

- `https://doi.org/10.5281/zenodo.8124936` (§VIII). The brief says it was not opened. By the paper's account it holds the six ChatGPT responses (not the expert ones). On the outcome, neighbour and exposure it would probably show what assumptions the drafts leave open or invent, which the paper does not.

# P-2024-04

## 1. What was opened and searched

All 9 pages (`pdftotext -layout`, plain `pdftotext` for pp. 7-9); pp. 4-7 viewed as images. Figures 2, 3 and 4 (vector) rendered at 300 dpi and read; bar heights of Figure 3 measured from pixels (about +/-0.02). Tables I-VII and footnote 1 read. No appendix. Not opened: the GitHub repository; the publisher's version.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (rated quality of a draft) | Figure 2 values (Human / CodeLlama / GPT-4): complete 2.75 / 3.25 / 2.75; concise 4.25 / 3.75 / 4.50; internally consistent 4.75 / 5.00 / 4.50; non-redundant 4.50 / 3.50 / 4.75. Completeness of all three documents sits around 3, which Table I defines as meeting the standard "but the document misses some details" | p. 4, Figure 2; Table I | Gives the order in words only, "as described" |
| REQ-1, outcome neighbour (rated quality of a draft) | Figure 3, cell by cell (20 cells). GPT-4 against Human: higher in 8, level in 1, lower in 11. CodeLlama against Human: higher in 6, lower in 14. Performance requirements hold the largest gaps: unambiguity 2.5 (human) v 4.0 and 4.1; verifiability 3.4 v 4.6 and 4.5. Design constraints: GPT-4 below the human on all four (3.2 v 3.8, 4.5 v 4.8, 3.9 v 4.6, 4.25 v 4.4) | p. 5, Figure 3 | Directions by section in words; no values |
| REQ-1, neighbour (detection of ambiguity in a document) | Figure 4, mean deviation from human graders. GPT-4 is +1.5 on unambiguity of the performance requirements (the section the graders marked most ambiguous), +0.9 correctness there, -0.9 verifiability for security. CodeLlama is +2.0 on performance unambiguity and between -1.9 and -3.2 on verifiability | p. 6, Figure 4 | "within +/-1 ... for the vast majority of cases"; CodeLlama "deviated strongly on correctness and verifiability". The overrating of unambiguity in the ambiguous section is not recorded |
| REQ-1, neighbour (detection of ambiguity in a document) | In Table IV, four of the five examples carry the identical GPT-4 score vector "3, 4, 5, 3" (the fifth "4, 5, 5, 4"), while human unambiguity on those four ranges from 1.75 to 4 | p. 7, Table IV | Not recorded |
| REQ-1, exposure 2 and 3 (assumptions left unresolved, identified independently) | GPT-4 rewrites add specifics absent from the old requirement and checked by no one: "up to 10,000 concurrent users"; "latest two versions" of five named browsers incl. Edge and Brave; "data encryption, regular audits". The authors say both models' corrections "improve the overall quality of the requirements, making them more comprehensive and reducing ambiguities" | pp. 6-7, §V-B, Table IV | "ChatGPT rewrote ten of the eleven requirements it flagged." Neither the added specifics nor the authors' claim of improvement |
| REQ-1, exposure 2 and 3 (assumptions left unresolved, identified independently) | A second CodeLlama rewrite changes intent: old 6.2 says users "would be redirected to Google API's interface"; new says they access the application "without being required to go through the Google API's interface". Humans had scored the old one 4.75 on all four criteria; the CodeLlama score cell reads "Not Found" | p. 7, Table V | Records only the 300 ms to 500 ms change |
| REQ-1, exposure 2 and 3 (assumptions left unresolved, identified independently) | Content faults in the drafts: ChatGPT and the human SRS had generic requirements like "the database should contain K concurrent users"; CodeLlama "recycled requirements from other sections" and "often contained irrelevant requirements"; in external interfaces ChatGPT included the database schema and CodeLlama mislabelled design constraints | p. 5, §IV-A | Records that sections were mixed up and that both were "much worse" on external interfaces; not the unfilled placeholder or the irrelevant and recycled requirements |
| REQ-1, outcome neighbour (rated quality of a draft) | On functional requirements the authors state a null without a test: "as the high scores for all documents suggest, the difference was not significant" | p. 5, §IV-A | "functional requirements close on all criteria"; the source's statement of no significant difference is not recorded |
| REQ-1, neighbour (drafting time or cost) | The human hours are those to create the document "once the requirements were specified" | p. 6, §VI | Records the hours as "Approx. time for Human SRS" without this condition |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (rated quality of a draft) | Figures 2 and 3 draw an error bar on every bar (e.g. completeness: human about 2.0-3.5, CodeLlama 2.5-4.0, GPT-4 2.0-3.75). What the bars are (SD, interval, range) is not stated | pp. 4-5, Figures 2 and 3 | "No interval, variance or test; rating values only in figures" (Source strength). Wrong as to interval or variance |
| REQ-1, outcome neighbour (rated quality of a draft) | §IV-A says ChatGPT's document "almost always performs worse" than CodeLlama's. Figure 3 does not show this: GPT-4 is higher than CodeLlama in 8 of 20 cells and lower in 12, several of the 12 by 0.1 or less; it is lower on all of design constraints and external interfaces | p. 5, Figure 3 | Quotes the sentence as a directly observed finding and repeats it in the interpretation ("GPT-4 mostly below CodeLlama") without saying the figure does not bear it out |
| REQ-1, outcome neighbour (rated quality of a draft) | External interfaces: the large gap is unambiguity (4.7 human v 3.9 and 3.75). On the other three criteria the LLMs are 0.1 to 0.4 below | p. 5, Figure 3 | Quotes "much worse than the human benchmark" with no qualification |

## 4. Data or code that the source links

- `https://github.com/madhava20217/LLMs-for-SRS-Prompts` (footnote 1: "final prompts, settings, and chats"). The brief says it was not opened. It would probably show the drafts and the validation chats, so which requirements state assumptions or values the prompt did not give; the paper does not. It is not said to hold the human ratings. (Other URLs in the paper are tool references.)

# P-2025-15

## 1. What was opened and searched

All 8 pages (`pdftotext`, both modes); pp. 4, 5 and 7 viewed as images; Figures 1-4 extracted as images and read at full size; Tables I and A-1 to A-7; appendix Figures A-I and A-II as text. Not opened: v1.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (perceived alignment) | Figure 1 histogram (ratings 1-10). AI: 3:1, 5:1, 6:1, 7:5, 8:12, 9:21, 10:9. Human: 1:1, 2:1, 3:4, 4:1, 6:6, 7:9, 8:8, 9:14, 10:6. So 6 or lower: AI 3 of 50, human 13 of 50 | p. 4, Figure 1 | Means, variances and "the human document had a wider range". Says Figures 1-4 were read only through captions and text |
| REQ-1, outcome neighbour (rated quality: completeness) | Figure 4 counts, Not / Fairly / Fully Complete: AI 4 / 28 / 19; human 7 / 23 / 19. "Fully Complete" is identical. The AI counts sum to 51 although n = 50 is stated | p. 5, Figure 4 | No counts; does not record that "Fully Complete" is equal |
| REQ-1, outcome neighbour (perceived alignment) | Table A-5 subgroups (AI / human): weekly users 7.5 / 7.7 (favours the human document), monthly 8 / 6, never 9 / 8.5; all "p >0.05". Four subgroups, no correction reported | p. 7, Table A-5 | Daily users only; "other usage groups gave no reliable signal" |
| REQ-1, exposure 2 (assumptions left unresolved) | Experts with questions were told "they should use their best guess and expertise". §VI: because participants gave only the description, "it is likely that their output was just as vague" (authors' supposition about the human documents) | p. 3, §IV-B; p. 6, §VI | Records that the expert had no access to the participant; neither the instruction to guess nor the authors' remark on vagueness |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (perceived alignment) | Figure 1 with one human rating of 8 removed gives mean 7.347 and variance 5.231 (both as printed); with one AI rating of 9 removed, mean 8.469 and variance 1.838 (variance as printed). 8.469 - 7.347 = 1.122, the stated difference. So the odd figure is the AI mean 8.450 in Table A-1. The printed SDs 1.344 and 2.266 are the square roots of the n = 50 variances (1.806, 5.133). n = 50 means are 8.48 and 7.36 (difference 1.12). This is my derived calculation | p. 4, Figure 1; p. 7, Table A-1 | "8.450 - 7.347 = 1.103, not the stated 1.122 ... the two figures may rest on different subsets", and Table A-1's SDs are not the roots of its variances. The figure explains both and supports 1.122 |
| REQ-1, outcome neighbour (rated quality: completeness) | 14.3% equals 7/49, the human document's own share of "Not Complete"; the AI share by Figure 4 is 4/51 = 7.8% (4/49 = 8.2%). The gap is about 6 points, not 14.3. (10.2% does equal (28-23)/49.) | p. 5, §V-C and Figure 4 | "the human document had a 14.3% higher share of 'Not Complete'" (repeats the paper's wording without the check) |

## 4. Data or code that the source links

- No link to data or code. The prompt and the job post are printed. The brief says no data or rated documents are released; that matches.

# P-2025-16

## 1. What was opened and searched

All 11 pages (`pdftotext -layout`); pp. 5-10 viewed as images, including Figures 2-5 and Tables I-IV; footnotes read. Not opened: the online appendix on GitHub; the publisher's version.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome neighbour (rated quality of a draft: coverage of the analysts' stories) | Figures 3, 4 and 5 show, for each model separately, 7 of the 19 analyst stories (37%) linked to no generated story (GPT-3.5, GPT-4o, Llama alike), and 12 linked. Three IDs are unmatched by all three (SDP-37352, -37999, -36781). The text nevertheless says "Almost all US generated by Llama ... have a direct one-to-one match" and that this "indicates Llama could provide good coverage" | pp. 6-7, Figures 3-5; §V-A | "Some analyst stories were covered by no model (the text names three)"; "gaps wherever the needed knowledge was not written down". No per-model count; says Figures 3-5 were read only through the text |
| REQ-1, outcome neighbour (rated quality of a draft) | Table I by defect type (analysts / GPT-3.5 / GPT-4 / Llama): conjunctions 21.05 / 46.15 / 0 / 7.14%; non-uniform format 10.53 / 46.15 / 10 / 0%; repetition 10.53 / 0 / 0 / 0% | p. 8, Table I | Share of stories with any defect only |
| REQ-1, outcome neighbour (rated quality of a draft) | "The US generated by the analysts and LLMs satisfied all the quality criteria expressed over the entire set of US" (set-level criteria, not scored) | p. 8, §V-B | Not recorded |
| REQ-1, outcome neighbour (rated quality of a draft) | The interviewed analyst "found that a human-written FDS document was more contextually accurate and detailed" | p. 9, §V-C | Records that the FDS "lacked technical depth for direct use"; not the direct comparison on accuracy |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- `https://github.com/EmanuelePiemontese/Exploring-the-Use-of-LLMs-for-Requirements-Specification-in-an-IT-Consulting-Company` (ref. [12]). The brief says the online appendix was not opened. It would probably show the prompts, templates, GPT-4 example documents and the analyst's transcript, so what she said was missing or wrong beyond the paraphrase. The paper says not all generated documents are disclosed.

# P-2025-17

## 1. What was opened and searched

All 12 pages (`pdftotext`); pp. 2-7 viewed as images; Figures 1-4 read from the rendered pages (Figure 4 enlarged); Table 1; footnotes. Reference list skimmed only. Not opened: the Google document of footnote 1.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, neighbour (self-reported practice); competing explanation (ALT-1) | Likert item "I am concerned about deprecation of my PM expertise and skillset" (ICs): agree 14% + strongly 5% = 19%; disagree 39% + 25% = 64%; neutral 18% | p. 6, Figure 4 | Records one quoted worry about loss of judgment (P329); not that most ICs disagree with the concern |
| REQ-1, neighbour (self-reported practice) | "Generative AI has increased how much I collaborate with others": agree 21%, neutral 38%, disagree 42% | p. 6, Figure 4 | Not recorded |
| REQ-1, neighbour (self-reported practice); rated quality | "saves me time": 36% strongly agree, 45% agree, 12% neutral, about 7% disagree. "improves the quality of my deliverables": 28% + 44%, 19% neutral, about 9% disagree | p. 6, Figure 4 | 81% and 72% only |
| REQ-1, neighbour (self-reported practice) | Figure 3 counts for coded barriers: low-quality output 22 (15.7%), overhead reduces efficiency 10 (7.1%), literacy needed 37 (26.4%) | p. 6, Figure 3 | Gives 22 for quality and names overhead with no count |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, neighbour (self-reported practice) | Figure 2 is a five-point scale. ICs encouraged by their manager: 31% agree + 47% strongly agree = 78%. Managers who encouraged: 26% + 68% = 94%. The paper's 47% and 68% are the "strongly agree" segments alone | p. 5, Figure 2; §4.1.1 | "47% of individual contributors reported being encouraged by their manager" |
| REQ-1, neighbour (self-reported practice) | The item is printed: "Since I started using Generative AI, the effort it takes to do my work has decreased" | p. 6, Figure 4 | "The wording of the survey item is not given in the text"; the interpretation says the gap cannot be interpreted "without the item wording" |
| REQ-1, neighbour (self-reported practice) | Same item: agree 33% + 11% = 44%; disagree 20% + 8% = 28%; neutral 28%. The paper's "hasn't decreased for most PMs (56%)" adds neutral to disagree. More report a decrease than deny one | p. 6, Figure 4 | "56% do not report lower effort"; the 44% / 28% split is not recorded |

## 4. Data or code that the source links

- `https://docs.google.com/document/d/1tuNQB6ij9wxsO-6Rmd2Mn4RiLPy3YgNl6Sw2vlRdGl8/...` (footnote 1: survey, interview guide, methods diagram). The brief says it was not opened. It would probably show the item wordings and whether any item asks about specification quality or rework; no data.

# P-2025-18

## 1. What was opened and searched

All 25 pages as text (`pdftotext`), including section 2 and the reference list, which the brief's author did not read; pp. 7 and 16 viewed as images (Figure 1, Table 5); Tables 1-4 from the text. Not available: Supplementary Materials A and B (not in the PDF). v1 and v2 not compared.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where (page, table, figure) | What the brief says now |
|---|---|---|---|
| REQ-1, outcome (semantic errors or rework) as practitioners report it; neighbour (self-reported practice) | Stage 3: "AI-assisted outputs required substantial human intervention. Participants frequently corrected callbacks, adjusted backend logic", particularly where solutions "failed in edge cases". P17: "Sometimes Cursor gives you lines of code that don't do anything at all" | p. 9, §4.1.1 | Only "substantial manual debugging" in the interpretation; no directly observed finding |
| REQ-1, outcome (semantic errors or rework) as practitioners report it; neighbour (self-reported practice) | Rework described: P1, database connections "almost always" break "with wrong queries. I end up fixing it manually"; small changes "could cause cascading breakages"; agents enter "repetitive correction loops"; P15: "It forgets what the outcome was supposed to be and my earlier instructions" | p. 11, §4.3.1-4.3.2 | Records context loss (P6), unrequested output (P17), code bloat (P13); not these |
| REQ-1, neighbour (drafting time) | Contrary to the speed reports: AI tools "could slow down iteration after reaching the Minimum Viable Product (MVP) stage, especially for experienced practitioners" | p. 11, §4.3.1 | Not recorded |
| REQ-1, exposure 2 (assumptions left unresolved) | Stage 2 practice: avoid "broad or under-specified requests"; P11: "If I change it too much at once, it might hallucinate or just forget part of the request" | p. 8, §4.1.1 | Records making assumptions explicit before generating (Stage 1); not this |
| REQ-1, neighbour (self-reported practice); detection | Table 5 (authors' synthesis): product managers have "difficulty assessing correctness; reliance on others for validation" and "high risk in misinformed decisions if outputs are incorrect"; UX researchers "difficulty validating AI-generated outputs" | p. 16, Table 5 | Lists Table 5 as read; records none of it |
| REQ-1, neighbour (self-reported practice) | Favourable counterparts to context loss and haste: P18, "AI can keep track of all the details and recall them instantly"; P14, the pause while tools generate "gives me a moment to breathe and reset" (some participants: supports reflection) | p. 10, §4.2 | Not recorded |
| REQ-1, neighbour (self-reported practice); detection | Further Figure 1 counts for checking: hands-on testing of correctness, usability and visual quality, 5 (P2, P3, P10, P11, P14); expert removal of harmful code, 3 (P2, P17, P19); AI-assisted debugging with verification, 2 (P7, P8). Text, P3: "I check whether the component behaves as expected, not just whether it looks right" | p. 7, Figure 1; p. 9, §4.1.1 Stage 4 | Gives 13, 7, 7 and 1 from Figure 1; not these |

## 3. Wrong or imprecise in the brief

none

## 4. Data or code that the source links

- No link to data or code. The interview guide and code manual are cited as Supplementary Materials A and B, with no link; the brief says they were not available and not inspected. Other URLs are product pages, blogs and news.

# 5. What I could not decide

- P-2024-04: what the error bars in Figures 2 and 3 are. Bar values are read from the figure, so differences of 0.1 or less are not firm.
- P-2025-15: the explanation of the 1.103 / 1.122 mismatch is my reconstruction from the histogram, not a statement of the source. I cannot tell why Figure 4 has 51 AI ratings.
- P-2025-16: Figure 5 prints SPD-37353 and SPD-39425, and Figure 3 SDP-33883, which match no ID elsewhere and look like typing errors; the counts per figure (19 analyst stories, 7 unmatched) do not depend on this.
- P-2023-04: Figure 3 gives every rater's score, so per-rater comparisons could be calculated (for example, evaluator I5 scores the expert answers' abstraction 0 to 3 on every question). I did not calculate any; it would be a derived figure.
- P-2025-17, P-2025-18: whether single quotations and authors' synthesis tables count as results or descriptions "on" a field. I listed those that bear on a field in the record's words.
- Exposure element 1: none of P-2023-04, P-2025-15 or P-2025-16 measures drafting time; the record's post hoc entry says a model draft counts, so I did not treat this as a finding beyond the one noted for P-2023-04.

# 6. What I could see of earlier judgments

None of how any row of these sources was labelled. Visible, and not used: the briefs say which matrices hold a row for each source and give source-strength marks (major and minor concerns) and their history; the C2 record lists sources already known for each hypothesis; "[passage removed]" marks show where statements were cut. The background handed to me at the start concerned a decision about text on an experiment with 54 students and named none of these sources' labels.

Model ID: claude-sonnet-5-6
