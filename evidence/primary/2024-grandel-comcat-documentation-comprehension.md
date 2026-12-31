+++
source_ids = ["P-2026-40"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Grandel et al.: correct answers about short C/C++ code with comments written by an AI pipeline, by the original developers or by plain ChatGPT (54 participants in two trials), and developers' preferences between comments (32 participants)

## Changed brief — 2026-12-31, #236: results that the brief left out

2026-12-31: a second session compared this brief with the original. What it found is
added under *Further results of the original*, and one passage that was wrong, imprecise
or out of date is corrected
([record](../../governance/reviews/issue-236-2026-12-31-look-implementation.md)). The
source and the version read are unchanged, and evidence review stays **Reviewed brief**.
Integration audit is **Needs re-verification** and `Last verified` is —, reset on this
date under Flow D. The source is verified again in the one audit at the end of
[#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236),
as the maintainer decided on 2026-12-31
([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8264158278)).
The state sentences of the dated sections below are history.

## Final verification proposal — 2026-12-25, #177 (HUM-3)

This section supersedes the state sentences of the dated sections below.
Evidence review is **Reviewed brief** and integration audit is proposed as
**Verified** with `Last verified` 2026-12-25 in the final verification PR for
this source
([implementation record](../../governance/reviews/issue-177-2026-12-25-p-2026-40-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-p-2026-40-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit. The
front-matter value `independent_review = "Confirmed"` is part of that proposal
(the evidence-state check requires it with `Verified`); the outcomes filed
before it, for the Flow C change and for review 1 of this change, were
`Corrections required`.

- Version check on 2026-12-25: the arXiv abstract page lists v1 only and no
  journal reference. The journal version read is the article as the maintainer
  printed it from the publisher's page on 2026-12-25; that page could not be
  requested from this session, so a later correction notice there, if any,
  would not have been seen.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. The HUM-3 card, the register built from it and `state.toml` name the
  source only to say that it has no matrix row yet and that this decision is
  open. No report, README, protocol or matrix uses it as evidence. (Two HUM-3
  matrix rows were added later that day; see *Repository locations using the
  source*.)

## State at the Flow C change — 2026-12-25, #177 AC-6: journal version read

This section describes the rewrite and supersedes the dated section below it;
its *States* paragraph is history since the final verification proposal above.

- **Trigger.** The brief of 2026-12-24 was written from the arXiv preprint v1.
  On 2026-12-25 the maintainer supplied a copy of the journal version. A
  changed version of a registered source is Flow C, under the same Source ID.
- **What changed.** The journal version adds a second trial (24 more
  participants and a plain ChatGPT arm), names its statistical test, prints
  effect sizes and changes every correctness result of the comprehension
  experiment. For
  code writing and debugging the change is one of substance: v1 detected no
  difference, the journal version does. See *Differences between the preprint
  and the journal version*.
- **What each statement rests on.** Every finding, author interpretation,
  repository interpretation, hypothesis judgment and strength mark below rests
  on the journal version. The preprint is used only in the differences section,
  for the affiliations, and where a sentence names v1.
- **States (in the Flow C change, PR #229).** Evidence review **Needs re-review**; integration audit **Needs
  re-verification**; `Last verified` —. These were the reset states that Flow C
  and the evidence-state gate require in the change that replaces the cited
  version in the registry. The rewritten text below is complete, but
  `Reviewed brief` and any later integration state are for a following change,
  after the independent review of this rewrite. This text does not propose
  `Verified`.
- **Review.** Independent review 1 of this rewrite (2026-12-25,
  `claude-sonnet-5-6`, head `167ff1e`) returned `Corrections required`; its
  findings on this text are applied (see *Independent review*). Independent
  review 2 (head `2f34502`), a check of those corrections, returned
  `Corrections required` for one sentence of the review record below; it is
  corrected. Reviews 1 to 3
  of the intake (2026-12-24 and 2026-12-25) covered the text written from v1
  and do not cover this one.

Locators are section, table, figure and footnote numbers of the journal version,
because the copy read has no page numbers. Locators marked "v1" are printed
pages of the preprint.

## Earlier state — 2026-12-24, #177 AC-6, intake batch 3 (history)

*History. It describes the text written from the preprint v1; the three reviews
named here are reviews of that text.*

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate F12, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
On that date evidence review was `Reviewed brief` and integration audit `In
progress`; the batch 3 intake PR (#225) did not propose `Verified`. A later
version was known from the ASE 2025 programme and had not been opened.

- Independent review 1, part A (2026-12-24, `claude-sonnet-5-6`, head
  `d5d9268`): `Corrections required`; its findings were applied.
- Independent review 2 (2026-12-24, `claude-sonnet-5-6`, head `0d8357a`), a
  check of those corrections: all applied; `Corrections required` for one
  sentence of the batch 3 implementation record, since corrected.
- Independent review 3 (2026-12-25, `claude-sonnet-5-6`, head `b9e2fbd`), a
  short check of the corrections after review 2: `Confirmed`. The front matter
  recorded that outcome until this rewrite.

On 2026-12-25 the final verification of the HUM-3 intake left this source `In
progress` because the later version was unread, and the HUM-3 matrix update of
that day gave it no row.

## Citation, version and access

**Version of record.** Skyler Grandel, Scott Thomas Andersen, Yu Huang and Kevin
Leach. *ComCat: Expertise-Guided Context Generation to Enhance Code
Comprehension*. ACM Transactions on Software Engineering and Methodology,
Volume 35, Issue 3, Article No. 82, Pages 1 - 30.
[doi.org/10.1145/3742475](https://doi.org/10.1145/3742475). "Published: 13
February 2026". The tool's name is set in small capitals; this brief writes
COMCAT.

- **Publication history and peer review.** The page has a "Publication History"
  link that was not expanded, so received, accepted and online-first dates are
  not in the copy. The page labels the item "RESEARCH-ARTICLE" in a journal
  issue. It does not itself state that the article was peer reviewed, and the
  publisher's site could not be opened to check. This brief therefore says
  "journal article" and claims no more.
- **Access and licence.** Labelled "OPEN ACCESS", with Creative Commons
  Attribution icons linked to
  `https://creativecommons.org/licenses/by/4.0/`.
- **Data statement.** §1 says the authors "release our dataset of source code,
  Snippets, human-written comments, and anonymized human subject data for future
  research"; footnote 2 links the replication package on OSF (the same link as
  in v1). It was not opened: osf.io was refused by the session's proxy on
  2026-12-24, and it was not requested again.

**The copy read.** A print to PDF, made by the maintainer on 2026-12-25, of the
article's full-text HTML page on dl.acm.org. It is not the publisher's PDF. It
has 3 very long pages, page furniture, and no article page numbers. SHA-256
`bb0a231a149162158c8de9774527c986c35d495082d946368603b8272c18bb58`. It was
converted with `pdftotext` in default mode (SHA-256
`ebc85cecc110a7ebd46be34a988c2b215e018a0ed7063ecab26c928093848cc6`; the copy
used for the quotes and numbers check) and in layout mode. dl.acm.org and
doi.org are refused by the session's proxy and were not requested, so the copy
is identified by its content and was not compared with the server's page.

- *Present and read:* abstract, §1 to §7, all eight footnotes, Tables 1 to 6
  (Tables 1, 5 and 6 also as rendered images), Figure 1, the captions of all
  figures, and Appendices A and B.
- **Not rendered:** the images of Figures 2, 3, A1 and A2. Only their captions
  appear. Figure 2 (results by question type) summarises the results by question type that §5.2 reports;
  what else it shows, for example error bars, is **not readable**. The values of
  Figure 3 (comment density) are **not readable** and are not guessed.
- **Not expanded:** the reference list (entries 1 to 4 of at least 83 are shown),
  "Authors Info & Claims" (so no affiliations) and "Publication History".
- No funding, acknowledgement or conflict-of-interest statement appears in the
  copy. Whether the publisher's PDF has one is unknown.

**Preprint, kept as version history.** The same four authors. *COMCAT: Leveraging
Human Judgment to Improve Automatic Documentation and Summarization*.
[arXiv:2407.13648v1](https://arxiv.org/abs/2407.13648v1), 18 July 2024; the
abstract page listed no later arXiv version and no journal reference on
2026-12-25. 12 pages; SHA-256
`4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718`, fetched
again on 2026-12-25 with `curl -sL` and identical to the file of 2026-12-24;
default-mode text SHA-256
`fbebc4b919ae83a195c15be89f7a53b12dcd41c520c9861656e5da7b9d5b5eb1`. Read whole
again for the comparison. It gives the affiliations: Grandel, Huang and Leach,
Department of Computer Science, Vanderbilt University; Andersen, Department of
Computer Science, Universidad Nacional Autònoma de Mèxico (as printed).

**Link between the versions.** Authors, tool, section order, sample sizes of
the first and third studies and the OSF link match; the titles differ. The journal copy does not
mention the preprint. The brief of 2026-12-24 noted an ASE 2025 Journal-First
listing under the journal title with an overall gain of 13.3%; the journal
version prints that value (§5.1).

**P-2026-40; primary empirical research; an online experiment in two trials with
random assignment of comment source per question, and a survey of preferences, by
the authors of the evaluated tool.** The year in the Source ID is the year of
registration.

Dependence notes. A Yu Huang of Vanderbilt University is also an author of
[P-2026-34](2026-fang-conversation-to-contribution.md) (chat logs and repository
activity); the data are different. No shared data with a registered source is
stated.

## Research question, design and population

Questions (§5): whether COMCAT leads to "improved developer performance on code
comprehension tasks" (RQ1), "Which code comprehension tasks are most aided"
(RQ2), and whether developers see its comments as "higher quality than
human-written and standard" ChatGPT comments (RQ3).

- **The tool (§3.3 and §4).** COMCAT splits a C/C++ file into code snippets,
  predicts which of four comment types suits each one (function, variable,
  snippet functionality, branch), and prompts ChatGPT-3.5 with a template for
  that type and the whole file as context. Comments go on the line above the
  code. The prompts "limit inline comment length" to 30 words (§4.4).
- **Study 1, "HSR1" (§3.2).** 24 developers sorted existing comments into 12
  types. It built the tool: "a dataset of 952 examples of comments", with
  agreement α = 0.56. It is not an evaluation.
- **Study 2, "HSR2", the experiment (§5.1, Table 3).** "a study of 54 developers
  across two trials", with "no overlapping participants" (Table 3 note):

| | Trial 1 | Trial 2 |
| --- | --- | --- |
| Participants | 30 (15 students, 15 professionals) | 24 (all professionals) |
| Comment sources, random per question | COMCAT or original human | COMCAT, plain ChatGPT or original human |

- **Assignment (§5.1).** Assignment is random for each question and participant,
  "balanced to ensure that all versions receive equal numbers of respondents and
  each participant was shown a balanced number of questions from each source".
  "The code is identical between cohorts; only the comment changes." So
  each participant should have seen every source used in their trial, on
  different questions.
- **Comparators (§5.1).** (a) The comments in the original GitHub repositories,
  which the authors "consider these to be ground truth, high-quality
  human-written comments". (b) Plain ("standard") ChatGPT, prompted "as similarly
  as possible" without the pipeline (§5.3). **There is no version without
  comments.** The code comes from C/C++ GitHub projects of the DARPA MUSE project
  (§3); nothing says that any of it was written by AI.
- **Tasks (§5.1).** "This is a 16 question survey": 10 code files with three
  short-answer questions each, three code-writing questions and, by subtraction (the
  paper prints no number), three debugging questions. The counts agree only if a
  "question" is a code file: three questions on each of 10 files are 30 already, and the
  paper does not explain it. Code windows were "between 15 and 50 lines long".
  Participants "were unable to test or run their code" and were told not to use AI
  assistance.
- **Outcome and raters (§5.1).** Each answer is marked correct or incorrect on a
  rubric with an answer key. "Three raters graded all responses in this study",
  with κ = 0.83; disagreements were settled by discussion and majority. Whether
  raters knew which comments an answer came from is **not stated**. Whether
  participants knew that some comments were written by AI is not stated for this
  study.
- **Exclusions (§5.1).** Two kinds of data were removed after the answers were
  given: responses that looked machine-written ("overly generic and wordy
  phrasing or extensive use of bulleted or enumerated lists"), and participants
  who took less than half the average time. **How many responses or people were
  removed, and from which comment source, is not stated**; nor is how many failed
  the prescreening, or whether the 54 are counted before or after removal.
- **Analysis (§5, §5.1).** In §5, p-values and effect sizes are "derived from one
  way Student's t-tests, with Cohen's d"; no test is named for the time and
  experience p-values of §6.1. "One way" is not explained. The unit
  described is the response: the authors divide the data "into three groups" of
  responses and "compare the three populations of responses". Each participant
  gave many answers; no adjustment for that, or for several tests, is described.
  No group size, interval or standard error is printed. No plan fixed before the
  study is mentioned.
- **Are the two trials pooled? Yes, against human comments.** The comparison with
  human comments uses the total population (54 people: 15 students and 39
  professionals). Results by trial are not printed.
- **Does the ChatGPT comparison mix populations? Not clear.** Only trial 2's 24
  professionals saw plain ChatGPT comments. The authors say "Only professionals
  were examined for the comparison" (§5.1). But one COMCAT average is printed,
  84.7%, and the printed difference of 16.3 is that average minus 68.4%. The
  COMCAT average for trial 2 alone is not printed. So it is not established
  whether the COMCAT side of this comparison is trial 2, all professionals, or
  all 54 people including the students.
- **Study 3, "HSR3", preferences (§5.3).** 32 developers saw the same code
  twice, with COMCAT's comments and with either human or plain ChatGPT comments.
  "Participants are not informed of the method used to generate each comment."
  They chose the version they found more "readable, accurate, and useful for
  understanding, editing, debugging, or reusing the associated code", or no
  preference. This is one question that covers all these qualities.
- **Who took part (Table 3, footnote 4).** "10 participants in HSR1 from
  Mechanical Turk and 39 participants in HSR2 from Prolific"; "All other
  participants were student volunteers from various universities." The 39
  professionals of study 2 are thus the 39 people recruited on Prolific. All 32
  people of study 3 were students, and the authors "do not draw conclusions
  regarding professional populations from that study" (Table 3 note).
- **Not measured.** The amount of new content per person;
  whether readers checked a comment against the code; errors in the comments
  shown; any later test; finding a fault that the participant was not told about;
  review of a change; any work on code written by AI. Time was
  measured, but no time values are printed (§6.1).

## Directly observed findings

All values are from the journal version. "Points" are percentage points.

### Study 2: correct answers by comment source

Shares of correct answers are printed in §5.1 and §5.2, tests in Table 5. "vs
human" is the total population (54 people); "vs ChatGPT" is the comparison whose
COMCAT side is unclear (see above).

| Task | COMCAT | Human | Plain ChatGPT | vs human: p, d | vs ChatGPT: p, d |
| --- | --- | --- | --- | --- | --- |
| Overall | 84.7% | 71.4% | 68.4% | <0.001, 0.40 | <0.001, 0.50 |
| Short answer | 84.9% | 71.3% | 70.6% | <0.001, 0.49 | <0.001, 0.54 |
| Code writing | 85.9% | 67.2% | 55.0% | <0.001, 0.45 | <0.001, 0.79 |
| Debugging | 82.8% | 75.8% | 71.4% | 0.041, 0.16 | 0.025, 0.26 |

- **More correct answers overall with COMCAT's comments than with either
  comparator.** §5.1. Quote: "correctness improves by 13.3% given". The values
  13.3% and 16.3% are differences in points.
- **Short answers: more correct.** §5.2.1. Quote: "participants answer these
  questions correctly significantly more often given".
- **Code writing: more correct.** §5.2.2. Quote: "correctness is improved from
  67.2% correct (for human-written) and 55.0%".
- **Debugging: more correct, with the smallest effect.** §5.2.3. Quote:
  "Correctness improved from 75.8% (for human-written) and 71.4%". The authors
  add that "effect sizes were not as substantial". The task is to "identify and
  fix a single buggy line of code" after reading a description of the bug, so it
  starts after the fault is known. The printed p-value could not be reconciled
  with the printed effect size (see *Derived calculations*).
- **Human against plain ChatGPT comments:** the averages are 71.4% (both trials)
  and 68.4% (trial 2 only); no test of this pair is printed.

By population, COMCAT against human comments (Table 5):

| Task | Professionals (39): p, d | Students (15): p, d |
| --- | --- | --- |
| Overall | <0.001, 0.36 | <0.001, 0.48 |
| Short answer | <0.001, 0.45 | <0.001, 0.59 |
| Code writing | 0.003, 0.47 | 0.14, 0.36 |
| Debugging | 0.043, 0.22 | 0.39, 0.08 |

- **For students no difference was detected in code writing or debugging.** §5.2.
  Quote: "only the short answer task was significantly improved in the student
  population". Percentages by population are not printed. This is not evidence of
  no effect or of equal results.
- **Most participants did better.** §5.1. Against human comments "79.6% of
  participants perform better" and "an additional 3.7% perform equally well";
  against plain ChatGPT 62.5% better and 8.3% equal. As well or better, by task
  (§5.2.1 to §5.2.3), against human comments and against ChatGPT: short answer
  85.2% and 66.7%; code writing 82.8% and 90.9%; debugging 73.3% and 91.7%. No
  uncertainty or denominator is printed.
- **Time: no difference detected.** §6.1. Quote: "but found no significant change
  in time taken" (p = 0.15 against human comments, p = 0.83 against plain
  ChatGPT). The paper prints no times, no direction and no interval.
- **Years of experience: no difference in the gain detected.** §6.1. Quote: "no
  significant difference in the change in correctness" (p = 0.21, COMCAT against
  human comments). No values by group are printed.

### Study 3: preferences (32 participants, all students)

Table 6. "Individual" is the average share of times a participant preferred
COMCAT; "majority" is the share of questions on which most participants did.

| Task | Individual, vs human | Individual, vs ChatGPT | Majority, vs human | Majority, vs ChatGPT |
| --- | --- | --- | --- | --- |
| Single comments | 66% (p<0.001, d = 0.85) | 78% (p<0.001, d = 2.32) | 80% | 92% |
| Entire files | 82% (p<0.001, d = 1.50) | 56% (p = 0.082, d = 0.25) | 100% | 60% |

- **Entire files against plain ChatGPT: no difference detected.** §5.3.2. Quote:
  it "remains inconclusive and shows a negligible effect size". Participants said
  that there plain ChatGPT's comments "appeared more natural and human-like".
- How many questions each share rests on is not stated.

### The comments themselves

- **COMCAT comments more densely than the human authors.** §5.3 and the caption
  of Figure 3. Quote: "COMCAT generates a greater density of comments". Human
  authors documented "only 18.42% of functions" in this dataset, COMCAT every
  one. The densities are in Figure 3, which the copy does not render: **not
  readable**. The density in the code windows of study 2 is not reported.
- **Plain ChatGPT** comments nearly every function but "rarely produces variable
  and branch comments" (§5.3).
- **Consistency over repeated runs (Appendix B.1).** 10 code samples of study 2,
  10 runs each: average pairwise BLEU 0.334 for COMCAT and 0.197 for plain
  ChatGPT (p < 0.001, d = 1.53; "one way paired t-test"). This is similarity of
  wording, not correctness.
- **Plain ChatGPT can change the code (Appendix B.2).** With comments removed, the
  BLEU similarity to the original code was 1.000 for COMCAT and 0.949 for plain
  ChatGPT, which "occasionally alters the original code". The same kind of
  whole-file prompt made the plain ChatGPT comments of study 2 (Appendix B).
  Whether any altered code reached participants is not stated; §5.1 says that the
  code was identical.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-06.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| What the comments are asked to contain | The templates: function comments are a doc block with "@brief", a "detailed explanation of the function's purpose and functionality", "@param", "@return [Description of the return value]", "@exception [ExceptionType] [... when it can occur]"; inline ones are "Function: ... Approach: ..." and "Cond: [Conditions] ... Function: ...". | Journal Table 4; v1 Table I, p. 5 |
| One function with three kinds of comment | One function with human, plain ChatGPT and COMCAT comments. COMCAT's is a long doc block ("@return 1 if successful, 0 otherwise") plus several inline lines ("// Cond: If the Worksheet or the specified cell is NULL / // Function: Return 0, ending execution early"). The human one is a short header with a "Usage:" line. The text states return behaviour. No test or expected input and output is given with it. | Journal §1, Table 1 (image) |
| Time to generate the comments | "COMCAT typically takes less than a minute to run per 100 lines of code. Though this runtime is not trivial, developers can accomplish alternative tasks in parallel". No measurement is described. | Journal §6.2 |
| How answers were scored | The rubric "defines correctness based on whether the participant's response accurately reflects the intended behavior of the code Snippet". Short answers must describe the functionality, identify key elements and have no "critical misunderstandings". Code writing and debugging allow minor errors because code could not be run; code writing gave predefined function signatures. The short-answer questions include "How can we tell that this function has executed correctly?" and "What will be the direct impact of this change?" | Journal §5.1 |
| Comments per 100 lines | Comments per 100 lines, human against COMCAT: function 0.42 and 2.28; variable 0.24 and 8.34; block 2.46 and 3.67; branch 0.31 and 7.4; total 3.43 and 21.76. The added comments are mostly variable and branch. (Dataset figure, v1; the journal figure is not readable.) | v1 Figure 3, p. 9 |
| Number of questions | "This is a 16 question survey" and also "Each participant is given 10 code files ... and is asked to answer three short answer questions per file", with three code-writing questions. 30 + 3 + any debugging exceeds 16 unless a "question" means a code window. The paper does not resolve this. | Journal §5.1 (v1 §V-A the same) |

## Derived calculations (repository computations)

Recomputed by script on 2026-12-25 from the printed values.

- **Differences in points**, COMCAT minus human and COMCAT minus plain ChatGPT:
  overall 13.3 and 16.3; short answer 13.6 and 14.3; code writing 18.7 and 30.9;
  debugging 7.0 and 11.4. Relative rises overall: 18.6% and 23.8%.
- **Weights.** Weighting the tasks 10 : 3 : 3 (code windows) gives 84.69% for
  COMCAT and 71.38% for human comments, close to the printed 84.7% and 71.4%. For
  plain ChatGPT it gives 67.83%, not 68.4%. The paper does not state weights.
- **Shares of participants.** 79.6% and 3.7% are 43 and 2 of 54; 62.5% and 8.3%
  are 15 and 2 of 24; 85.2% is 46 of 54. But 82.8% (code writing) and 73.3%
  (debugging) are not shares of 54, and 90.9% (code writing, ChatGPT) is not a
  share of 24. The smallest fitting fractions are 24 of 29, 11 of 15 and 10 of
  11. So these rest on fewer people than the full groups, and the paper does not
  say how many or why.
- **Debugging p-value.** Three debugging questions for each of 54 people give at
  most 162 answers. If all were split equally between two sources, d = 0.16 would
  give t ≈ 1.02, a one-sided p of about 0.15 and a two-sided p of about 0.31. The
  printed p is 0.041; with d = 0.16 a one-sided p of 0.041 needs about 236
  answers per source. For professionals (at most 117 answers, d = 0.22) the same
  sum gives about 0.12 one-sided, against the printed 0.043. For students (45
  answers) it gives 0.39 for debugging and 0.11 for code writing, against the
  printed 0.39 and 0.14. This assumes three debugging questions per person, a
  number the paper does not print, and a normal approximation. It shows that the
  debugging values cannot be reproduced from what is printed, not where the
  difference comes from.
- **Effect sizes.** Treating answers as 0 or 1, the printed shares give d of about
  0.45 for code writing and 0.17 for debugging against human comments, as
  printed (0.45, 0.16), but about 0.33 for short answers and 0.33 overall, where
  the paper prints 0.49 and 0.40. The unit behind the printed values may
  therefore differ by row.
- **BLEU.** 0.334 / 0.197 is a rise of 69.5% (the paper says "about 70%").

## Differences between the preprint and the journal version

Preprint locators are v1 pages. This section is the only one that reports v1
values.

| Item | Preprint v1 (18 July 2024) | Journal version (13 February 2026) |
| --- | --- | --- |
| Title | *Leveraging Human Judgment to Improve Automatic Documentation and Summarization* (p. 1) | *Expertise-Guided Context Generation to Enhance Code Comprehension* (title) |
| Status | arXiv preprint | Journal article, ACM TOSEM 35(3), Article 82 |
| Study 2 participants | 30: 15 students, 15 professionals (p. 7) | 54: the same split in trial 1, plus 24 professionals in trial 2 (§5.1, Table 3) |
| Prolific participants in study 2 | 15 (p. 4, footnote 4) | 39 (footnote 4) |
| Comment sources in study 2 | COMCAT, human (p. 7) | Trial 2 adds plain ChatGPT (§5.1) |
| Assignment | Random per question (p. 7) | Random per question and balanced (§5.1) |
| Exclusions | None described | Fast respondents (HSR1 and HSR2), failed check questions (HSR1), responses judged machine-written (HSR2); no counts (§3.2, §5.1) |
| AI use by participants | Not mentioned | Forbidden and screened for (§5.1) |
| Test | p-values, test not named | Student's t-tests, Cohen's d (§5, Table 5) |
| Rater agreement, study 2 | κ = 0.81 (p. 7) | κ = 0.83 (§5.1) |
| Overall, COMCAT and human | 83.88% and 71.90%, p<0.001 (p. 7) | 84.7% and 71.4%, p < 0.001, d = 0.40 (§5.1) |
| Headline gain | 12%, "for 87% of participants" (p. 1) | 13%, "for 80% of participants" (abstract) |
| Short answer | 86.46% and 72.38%, p<0.001 (p. 8) | 84.9% and 71.3%, p < 0.001, d = 0.49 (§5.2.1, Table 5) |
| **Code writing** | 82.22% and 66.67%, **no difference detected** (p=0.097; p. 8) | 85.9% and 67.2%, **p < 0.001**, d = 0.45; students alone p = 0.14 (§5.2.2, Table 5) |
| **Debugging** | 75.6% for both, **identical averages** (p. 8) | 82.8% and 75.8%, **p = 0.041**, d = 0.16; students alone p = 0.39 (§5.2.3, Table 5) |
| Participants who did better / equally well | 83.33% / 6.33% (p. 7); short answer 90% better (p. 8) | 79.6% / 3.7% (§5.1); by task only "as well or better" (§5.2) |
| Results by population | None by task | Students and professionals (Table 5) |
| Time against human comments | p=0.17 (p. 10) | p = 0.15; against ChatGPT p = 0.83 (§6.1) |
| Experience | p=0.21 (p. 10) | p = 0.21, unchanged (§6.1) |
| Claim on experience | The tool "is similarly helpful for both students and professionals" (p. 10) | Sentence absent; the students' non-significant tasks are reported (§5.2) |
| Claim on debugging | "we cannot make any conclusions regarding the superiority of either version" (p. 8) | "a significant increase in performance" (§5.2.3) |
| Conclusion (§VII and §7) | Surpasses human comments for "answering project-relevant questions" (p. 10) | Adds "debugging, and reusing code" (§7) |
| Study 3 | 32 people; shares and p-values (Tables II, III, p. 10) | Same values; adds d, and the statement that all 32 were students (Tables 3, 6) |
| Comment density | Figure 3 (p. 9): 21.76 (COMCAT) and 3.43 (human) comments per 100 lines | Figure 3 not rendered in the copy; whether the values are the same is not readable |
| Comment types | Four useful types named (pp. 3 to 4) | Full 12-type table with "% Useful"; five useful, "Reasoning" merged into the rest; κ = 0.86 between the two categorisers (§3.1, Table 2) |
| Dataset | Size not printed | 3,715,791 code-comment pairs (§3) |
| Threats | Dataset bias, subjective raters, C/C++ only, prompt quality (p. 10) | Adds model variability and hallucination, prior familiarity, experience not controlled, purpose of human comments, no other models (§6.3) |
| Added parts | — | Table 1, integration advice (§6.2), Appendices A and B |
| Replication package | OSF link (p. 2, footnote 2) | Same link (footnote 2) |

**Values of v1 that no longer appear in the journal text:** 30 as the size of
study 2 as a whole; 12% and 87%; 83.88% and 71.90%; 86.46%, 72.38% and 14.08%;
82.22%, 66.67% (as a result for code writing), 15.55% and p=0.097; 75.6%; 83.33%,
6.33% and 90% (as shares of participants); κ = 0.81; p=0.17. The journal version does not say why they
changed, does not print trial 1 separately and does not mention the preprint.
Trial 1 has the size and composition of v1's experiment, so it is probably the
same trial (repository inference); if so, the new code-writing and debugging
results come from adding trial 2, from the new exclusions, from changed grading, or
from the new test.
The text does not say which.

**Consequence.** Two statements of the brief of 2026-12-24 do not hold for the
version of record: that no difference was detected in code writing, and that
debugging averages were equal. Its statement that plain ChatGPT comments were
compared on preference only does not hold either.

## Source-author interpretation

- The abstract says the comments "significantly improve developer code
  comprehension across three indicative software engineering tasks by up to 13%
  for 80% of participants". The 13.3 points are the average over everyone, not a
  maximum, and not the gain of that 80%.
- They conclude that "both professional and student developers find code easier to
  comprehend" with COMCAT (§5.1). For students this rests on the overall and
  short-answer results.
- They attribute the students' non-significant code-writing result "to sample
  size" (§5.2.3), and the short-answer gain to inline comments (§5.2.1). For
  debugging they credit comments on "code logic and potential failure points",
  and, as a possible reason for the smaller effects, say that COMCAT's and
  ChatGPT's comments describe "what the code is actually doing, not what it is
  intended to do", so a mistake may look intentional (§5.2.3). None of this was tested.
- On time they conclude that the tool "has no significant effect on the time taken
  to comprehend code when compared to code that is commented by humans" (§6.1).
  This rests on a difference that was not significant.
- For entire files against plain ChatGPT they conclude that COMCAT "is no worse"
  (§5.3.2). No margin for "no worse" is set.
- They call the comments "at least as accurate and readable as human-generated
  comments" (abstract). Accuracy was not checked separately; it is one word in the
  preference question.
- They say that comparing with plain ChatGPT serves to "isolate the effectiveness
  of the augmentation" (§5.3).
- They say their studies "found no meaningful differences in performance between
  student and professional developers" (§6.3). Table 5 has significant results on
  code writing and debugging for professionals and not for students; no test
  between the groups by task is printed.
- They recommend that the developer "verifies the quality of the generated
  comments" (§6.2).

## Repository interpretation

*Repository inference, not a finding of the source.*

The study shows a bounded gain. On short, self-contained C/C++ code that people
had not written, readers gave more correct answers, straight away, with one AI
pipeline's comments than with the comments the original developers left. The gain
is clearest on short answers. It is weakest for debugging, where the printed
p-value does not fit the printed effect size and where students show no detected
difference. No difference in time was detected, and the paper prints no
direction.

Every condition had comments. The study compares one set of comments with
another. It does not compare reading with a summary and reading without one, and
it does not compare comments with code alone. COMCAT also comments more densely
and on other kinds of code, so the gain over human comments may come from more or
better placed comments, and not from AI authorship. The plain ChatGPT arm bears on this, but does not settle it: with ChatGPT comments made without the pipeline the average was slightly
below that with human ones (68.4% and 71.4%; no test of this pair is printed, and
the two averages cover different people). The study therefore does not show whether AI authorship alone brings a gain or a
loss against the original comments.

For HUM-3 three things are missing. The paper does not say that any of the code was
produced with AI, and nobody received more of it than before. The study does not look at whether readers
trusted a comment without checking it, or at what happens when a comment is wrong.
And intake time was only tested between kinds of comments, with no later
understanding or detection beside it.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until an independent review of this text
and any later matrix update; they are not matrix rows, verdicts or strength
ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Not applicable | Everyone took a survey of the same size, 16 questions (§5.1). The paper does not say that AI was used to produce the code, and the amount of code per person was fixed. The denser comments (§5.3) describe a tool's output, not what a receiver had to take in at a handoff. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | Volume per receiver did not vary, so no response to it can be seen. Waiting, checking depth, hand-off to automation and displaced work are not measured. The time tests (p = 0.15 and p = 0.83; §6.1) compare kinds of comments, not volumes. No later understanding or detection is measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | Neither content nor count of changes varies. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | No changes are checked and no result by code length is reported. |
| Prediction 3 (effect also without a handoff) | Not applicable | Participants read code written by others. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | Participants could not run their code (§5.1), and this was the same for everyone; levels of machine checking are not compared. |
| Remedy 1: smaller batches | Not applicable | Not tested. |
| Remedy 2: automated tests or checks before handoff | Not applicable | Not tested. |
| Remedy 3: AI-written summary or explanation | Cannot distinguish (indirect) | Immediate correct answers were higher with COMCAT's comments than with human ones (84.7% against 71.4%, p < 0.001, d = 0.40; §5.1, Table 5) and higher on each task. But the comparators are other comments, by people or by plain ChatGPT; there is no arm without a representation and no unchanged AI-assisted workflow. The outcome this part needs is intake time together with later understanding or detection. For time no difference was detected and no values are printed (§6.1); nothing later is measured; the debugging fault was described to the reader. The card predicts that checking moves onto prose that cannot be checked against the artifact; use of the comments and errors in them were not recorded. |
| Remedy 4: AI tools for the receiving role | Not applicable | Participants used no tool and were told not to use AI (§5.1). The comments were made beforehand and are assessed under remedy 3. |
| Remedy 5: verification returned to the author | Not applicable | §6.2 recommends it to users of the tool; it was not tested. |
| ALT-1 (capability or substitute absorbs the volume) | Not applicable | No higher demand was imposed and no spare capacity measured. |
| ALT-2 (transitional adaptation) | Not applicable | One survey per person; nothing is followed over time. |
| ALT-3 (task mix, scope or counting) | Not applicable | Tasks were set by the study; no activity count is explained. |
| ALT-5 (selection, setting or concurrent change) | Not applicable | The rival concerns who adopts AI, or what else changes, behind an association with volume; there is none here. The comment source was assigned at random. Limits of recruitment, exclusions and pooling are under *Source strength*. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | A gain in immediate correct answers over other comments does not show the added value over the unchanged AI-assisted workflow, which was not a comparator. The missing time difference (p = 0.15; §6.1) is not evidence of too little gain. The effort of reading, checking and correcting the comments is not measured; §6.2 gives only the tool's run time, "less than a minute to run per 100 lines of code" typically. |

No part, prediction or rival is marked `Supports` or `Weakens`: nothing observed
here is predicted by one of these accounts and not by the others.

**Source hypothesis comparison.** The card predicts a benefit from a
representation that can be checked against the artifact. For prose that cannot
be, it predicts that checking moves onto the prose, and it says that a
demonstrated benefit from such prose would weaken that prediction. ALT-6b
predicts too little gain for the cost. The journal version shows a wider immediate
gain than v1 did, but it still cannot decide between these accounts, for three
reasons. Short inline comments beside the code can be compared with it line by
line, so it is not clear on which side of the card's line they fall; the paper
does not address this. The comparator is always other prose. And checking
behaviour, later understanding and cost were not observed. The result remains a
caution for the card: denser AI-written prose next to the code did not lower
immediate understanding here. A test that could decide would give readers of
AI-assisted changes a correct explanation, a faulty one or none, and measure time,
faults found and a delayed question.

## Source strength

Appraises the journal version.

- Source kind: study (journal article; print of the HTML full text read).
- Design (studies), a class per named result:
  - study 2 against human comments, correct answers (overall and by task) and
    time: randomised (source assigned at random for each question and
    participant, balanced; two trials pooled);
  - study 2 against plain ChatGPT, correct answers and time: randomised within
    trial 2; whether the printed comparison stays within trial 2 is not stated;
  - study 2, shares of participants who did better: descriptive;
  - study 3, preferences: descriptive survey (paired choices with the source
    hidden; random order or position is not stated);
  - comment density and share of functions documented: descriptive.
- Selection: Major concern. Recruitment routes, the experience rule, a
  prescreening test and the exclusion rules are given (§3.2, §5, §5.1). How many
  people failed the test, dropped out or were removed, and how many answers were
  discarded as machine-written, is not stated, in total or by comment source. The
  answers were discarded after assignment and by their wording. Three shares by
  task (82.8%, 73.3% and 90.9%) are not counts out of the full groups of 54 or 24
  (*Derived calculations*).
- Confounding, a mark per named result:
  - study 2 against human comments: Minor concern. Same code, random and balanced
    source, and both trials contain both sources. The versions differ in author,
    in the types of comment and in density, so the gain cannot be tied to one of
    these. Order effects are not reported, and the authors say that experience
    was not explicitly controlled (§6.3);
  - study 2 against plain ChatGPT: Major concern. Plain ChatGPT was seen only by
    trial 2's professionals, and the printed COMCAT average appears to be the one
    for all 54 people (§5.1); the paper does not state which people the COMCAT
    side holds. Plain ChatGPT can also alter the code (Appendix B.2), and whether
    that was corrected for the trial is not stated;
  - shares of participants, comment density: Not applicable (no causal contrast
    is relied on here);
  - study 3: Minor concern. Same code and hidden source; position of the versions
    is not stated.
- Measurement validity: Minor concern. Correct answers graded with a rubric and
  answer key by three raters (κ = 0.83; §5.1) measure immediate understanding
  directly. Blinding of the raters is not stated, and the rubric is described but
  not shown. The claim that the comments are "at least as accurate" rests on a
  preference question and is not measured; a row that relied on it would need a
  stricter mark.
- Precision and reported uncertainty, a mark per named result:
  - study 2, correct answers overall and by task, both comparators: Minor concern
    (p-value and Cohen's d; no interval, standard error or group size; repeated
    answers per person not addressed). For debugging the printed p-value does not
    follow from the printed d under the stated design (*Derived calculations*),
    so that result deserves the least weight;
  - time: Minor concern (p-value only; no estimate is printed either);
  - shares of participants who did better: Major concern (no uncertainty);
  - study 3, individual averages (Table 6): Minor concern (p-value and d only);
  - study 3, majority shares (Table 6), and comment density: Major concern (no
    uncertainty).
- Conflict of interest: Minor concern. Funding and conflicts of interest are not
  stated: none was found in the abstract, §1 to §7, the footnotes, the appendices
  or the page furniture of the journal copy, whose author-information panel was
  not expanded, nor in the v1 PDF (both read 2026-12-25). Product and judgment:
  the authors list two universities (v1, page 1). **They built the tool they
  evaluate**, and offer it as a replication package; no sale is named. It calls
  OpenAI's ChatGPT; no link between the authors and OpenAI is stated. No vendor or
  sponsor that sells tools of this kind is visible.
- Transparency of data, method or code: Minor concern. Templates, model name,
  question sources and tests are given, and a replication package with
  anonymized participant data is linked (§1, footnote 2). It could not be opened,
  and the exact prompts for plain ChatGPT are not in the text.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself is
  derived per hypothesis, with fit, beside each matrix row):
  - against human comments, correct answers (overall and each task) and time:
    randomised; one (selection);
  - against plain ChatGPT, correct answers and time: randomised within trial 2;
    two (selection, confounding);
  - shares of participants who did better: descriptive; two (selection,
    precision);
  - study 3, individual averages: descriptive; one (selection);
  - study 3, majority shares: descriptive; two (selection, precision);
  - comment density: descriptive; two (selection, precision).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here university authors test their own research pipeline on recruited
participants and public GitHub code; no company is named as partner, funder or
data source. On these facts the cap does not apply; the decision is not this
brief's.

## What the source does not establish

That comments of any kind beat none, or that a summary beats reading the code;
that students gain in code writing or debugging; that time is equal with the
different comments; that the AI-written comments are accurate; that AI
authorship, and not the number, type or place of the comments, produced the gain
over human comments; that the gain over plain ChatGPT comments was measured within
one population; that readers check the code when a comment is there, or notice a
wrong one; anything about reviewing changes, code written by AI, larger code,
volume per reviewer, later understanding or faults that readers must find
themselves; that the pipeline saves cost.

## Limitations, conflicts and external validity

Authors (§6.3): the data "might have biases inherent in the code and comments
scraped from GitHub projects"; "subjective human raters"; model output varies
between runs and "Hallucinations could similarly impact comment quality in our
trials"; participants may have known the projects; the study was "not explicitly
controlling for participant experience levels during HSR2"; the human comments
may have been written for other readers or purposes; the evaluation is "limited to
C/C++"; the comparison with ChatGPT is "reliant on prompt quality" and "does not
claim to exhaustively optimize ChatGPT's performance"; and there is no comparison
with other models.

Repository additions: 54 people; windows of 15 to 50 lines chosen so that no
outside information is needed; an online survey; immediate answers; one older
model (ChatGPT-3.5). "Professional" in study 2 means a Prolific recruit who passed
the screening. Human comments came from what developers had left in public
repositories, which study 3's participants describe as often "written only for the
author's understanding" (§6), although the authors treat them as high quality; a
weak comparator makes a gain easier. Study 3's single-comment task used snippets held out from training (§5.3.1);
whether its whole files were held out is less clear. Study 2's came from the same 952-sample dataset, and whether they were
held out is not stated (§5.1). Discarding wordy or list-like answers as
machine-written could act differently on the comment sources, because such wording
is also a feature of generated comments that a reader may echo; the paper gives no
counts to check this. Funding and conflicts: see *Source strength*.

## Screening record F12 compared with the original (repository review, history)

The brief of 2026-12-24 listed ten differences between the Flow E screening record
F12 and the v1 PDF; that list is in the file's history (`main` at `a3e9d49`). What
the journal version changes:

- *Direction.* F12 expected "Weakens (prediction on prose explanation)". The
  brief recorded `Cannot distinguish` from v1 and records the same from the
  journal version, for the reasons under *Source hypothesis comparison*.
- *Values.* The task percentages and p-values in F12 are v1's and are superseded.
- *Version and venue.* F12 said the venue was not read; it is now known.
- *Debugging.* F12 called this task the nearest to detection. The fault is still
  described to the participant (§5.1, §5.2.3), so it is locating and fixing, not
  finding.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry, added in the batch 3 intake PR (#225) and
  updated for the journal version on 2026-12-25 together with the registry row
  and the index line.
- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25, after
  the final verification): rows in the HUM-3 matrices (mechanism and remedy),
  each `Cannot distinguish` when added, and a paragraph in the card's matrix
  update. State on 2026-12-28, after every row was labelled again and the remedy
  part was divided (#236): mechanism: `Not informative` (`no-exposure`) /
  `Weak`; remedy, AI-written prose: `Weakens` / `Weak`. The matrices hold the
  current labels; the judgments on this card elsewhere in this brief are those
  made at intake and are not changed here. The register is a non-resetting
  `Current use` path. This replaces the earlier statement here that the card
  named the source only as having no row yet. No other report, README, map or
  protocol use.
- Records under `governance/` and `CHANGELOG.md` mention the source; they are
  records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-40, ACM TOSEM 35(3), Article 82 (13 February
  2026), HTML print SHA-256 prefix `bb0a231a14916215`; arXiv v1 (SHA-256 prefix
  `4bc01c89bfe77d37`) as history. Both read 2026-12-25.
- Search on 2026-12-25 (read-only) for "P-2026-40" across the working tree and for
  "Grandel" in the registry, bibliography, changelog, handoff file and register:
  only the locations above. The search was repeated on the final tree of the
  Flow C change; the trace is in its
  [implementation record](../../governance/reviews/issue-177-2026-12-25-p-2026-40-flow-c-implementation.md).
- Statements that rested on v1 and needed the journal values: the registry row,
  the `REFERENCES.md` entry and the `evidence/primary/README.md` line. All three
  were replaced on 2026-12-25 in the same change.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **Needs re-verification** in the Flow C change (PR #229).

## Independent review

- Primary agent: #177 AC-6 source-reviewer, Flow C rewrite of 2026-12-25 (Claude
  Opus 5.6, `claude-opus-5-6`); state fields, the States paragraph, three
  sentences of the location and audit sections and the text added or changed
  after review 1 by `claude-fable-5-2`. The text
  of 2026-12-24 was also written by `claude-opus-5-6`.
- **Review 1 of this rewrite** (2026-12-25, `claude-sonnet-5-6`, clean session,
  head `167ff1e`; both originals opened): **Corrections required**;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-40-flow-c-review-1.md).
  It found the numbers, tables, bibliographic facts, hypothesis judgments,
  strength marks and states to match the originals and the rules, and eight
  false or unsupported sentences in this brief (findings 1 to 7; finding 7
  names two sentences). All are corrected with the reviewer's text, as are its wording points N2 to N4. N1 (a
  further derived p-value for the plain ChatGPT debugging comparison) is not
  applied; it is not material. The answer counts it assumes do follow from the
  paper's balanced assignment (§5.1) and three debugging questions per person, a
  number the paper does not print: at most 24 answers with plain ChatGPT comments
  and 45 + 24 = 69 with the pipeline's.
- **Review 2 of this rewrite** (2026-12-25, `claude-sonnet-5-6`, clean session,
  head `2f34502`; a check of the corrections): **Corrections required**;
  [record](../../governance/reviews/issue-177-2026-12-25-p-2026-40-flow-c-review-2.md).
  It found the corrections after review 1 applied exactly and true, and one
  material defect: the reason first recorded here for not applying N1 was not
  accurate. The sentence above is the reviewer's replacement; its three wording
  points (a to c) are applied.
- After review 2 the maintainer chose, under the round limit, to have the
  correction applied and the Flow C PR (#229) opened without a further check;
  that PR recorded `Corrections required` as its outcome and proposed no
  `Reviewed brief` or `Verified` state.
- Final verification (2026-12-25): independent review of the head that carries
  `Reviewed brief` and `Verified`, by a model that wrote neither this brief nor
  the change, covering also the text changed after review 2.
  - Review 1 (`claude-sonnet-5-6`, clean session, head `52ac346`; both
    originals opened): **Corrections required**;
    [record](../../governance/reviews/issue-177-2026-12-25-p-2026-40-verification-review-1.md).
    It found the findings, numbers, tables, bibliographic facts, hypothesis
    judgments and strength marks to hold against the originals and the text
    changed after review 2 applied exactly, and three defects of state: two
    outdated status statements about this source in the HUM-3 card, the built
    register and `state.toml`; two sentences of this brief that misdescribed
    what those files say; and one count in the implementation record. All are
    corrected with the reviewer's text. Its wording points N1 (the authors'
    possible reason for the smaller debugging effects) and N2 (held-out
    snippets in study 3) are applied with the reviewer's text after a check
    against §5.2.3 and §5.3 of the journal text; N3 is not applied, because
    the condition it would drop holds until a review is `Confirmed`.
  - The confirming review is to be filed as
    `governance/reviews/issue-177-2026-12-25-p-2026-40-verification-review.md`.
- *History: reviews of the text written from the preprint v1, by
  `claude-sonnet-5-6` in clean sessions without the author's notes. They do not
  cover this text.*
  - Review 1, part A (head `d5d9268`): **Corrections required**;
    [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-a.md).
  - Review 2 (head `0d8357a`): **Corrections required**, for one sentence of the
    batch 3 implementation record;
    [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-2.md).
  - Review 3 (head `b9e2fbd`): **Confirmed**;
    [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-3.md).
