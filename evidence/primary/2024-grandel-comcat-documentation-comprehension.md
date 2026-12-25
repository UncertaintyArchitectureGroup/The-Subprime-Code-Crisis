+++
source_ids = ["P-2026-40"]
evidence_review = "Reviewed brief"
integration_audit = "In progress"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md"]
+++

# Grandel et al.: correct answers about short C/C++ code with comments written by an AI pipeline or by the original developers (30 participants), and developers' preferences between comments (32 participants)

## Current state — 2026-12-24, #177 AC-6, intake batch 3

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate F12, routed "Accept for Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. Independent review 1, part A (2026-12-24, `claude-sonnet-5-6`, head `d5d9268`) returned `Corrections required`; its findings are applied in this text (see *Independent review*). Independent review 2 (2026-12-24, `claude-sonnet-5-6`, head `0d8357a`), a check of those corrections, found them all applied and returned `Corrections required` for one sentence of the batch 3 implementation record, since corrected. Independent review 3 (2026-12-25, `claude-sonnet-5-6`, head `b9e2fbd`), a short check of the corrections after review 2, returned `Confirmed`. The front-matter value `independent_review = "Confirmed"`, a schema placeholder before review 1 and `Corrections required` after reviews 1 and 2, records this latest outcome; it does not set `Verified`.

Each finding below carries a locator and, where the text allows, a short verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are the ones printed in the v1 PDF, which are also its PDF pages.

## Citation, version and access

Skyler Grandel, Scott Thomas Andersen, Yu Huang and Kevin Leach (Grandel, Huang
and Leach: Department of Computer Science, Vanderbilt University; Andersen:
Department of Computer Science, Universidad Nacional Autònoma de Mèxico, as
printed). *COMCAT: Leveraging Human Judgment to Improve Automatic Documentation
and Summarization*. [arXiv:2407.13648v1](https://arxiv.org/abs/2407.13648v1),
18 July 2024, the only version listed on 2026-12-24. Preprint; the PDF and the
abstract page state no venue or peer review.

**A later version exists and was not read.** The ASE 2025 programme lists
[*ComCat: Expertise-Guided Context Generation to Enhance Code
Comprehension*](https://conf.researchr.org/details/ase-2025/ase-2025-journal-first-track/21/ComCat-Expertise-Guided-Context-Generation-to-Enhance-Code-Comprehension)
in its Journal-First track, by four people with matching surnames and
affiliations. The track name implies a journal article; the page, seen only as
web-fetch extracts, names no journal or DOI. The extracts give an overall gain
of 13.3%, where v1 gives 12%, so results or their calculation may have changed.
A direct request to the page was refused by the session's proxy. Nothing below
describes that version. If it is opened, it is a version of this source (Flow
C), not a new one.

**P-2026-40; primary empirical research; an online experiment with random
assignment of comment version per question, and a survey of preferences, by the
authors of the evaluated tool.** The year in the Source ID is the year of
registration. Read on 2026-12-24: the abstract page
(https://arxiv.org/abs/2407.13648) and the v1 PDF
(https://arxiv.org/pdf/2407.13648v1; 12 pages; SHA-256
`4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718`), fetched
with `curl -sL` and converted with `pdftotext` in default mode (SHA-256 prefix
`fbebc4b919ae83a1`, the copy used for the quotes check) and layout mode. Read in
full: every page, Tables I to III and the reference list. Figures 2 and 3 and
Tables II and III were rendered and read; Figure 1 (the pipeline diagram) was
read as text only. The replication package (an OSF link, page 2) was refused by
the proxy and was not opened.

Dependence notes. A Yu Huang of Vanderbilt University is also an author of
[P-2026-34](2026-fang-conversation-to-contribution.md) (chat logs and
repository activity); the data are different. No shared data with a registered
source is stated.

## Research question, design and population

Questions (§V, page 7): whether the tool improves "developer performance on code
comprehension tasks" (RQ1), which tasks it aids most (RQ2), and whether
developers see its comments as "higher quality than human-written and standard"
ChatGPT comments (RQ3).

- **The tool (§III to §IV, pages 3 to 6).** COMCAT splits a C/C++ file into
  code snippets, predicts which of four comment types suits each one (function,
  variable, snippet functionality, branch), and prompts ChatGPT-3.5 with a
  template for that type and the whole file as context. The comments are placed
  above the code they describe. Inline comments are limited "to 30 words" by
  the prompt (page 6).
- **Study 1, "HSR1" (§III-B, page 4).** A survey of 24 student and professional
  developers who sorted existing comments into categories. It built the tool: "a
  dataset of 952 examples of comments", with agreement between raters of
  α = 0.56. It is not an evaluation.
- **Study 2, "HSR2", the experiment (§V-A, page 7).** Quote: "a study of 30
  developers (15 students and 15 professionals)". All had "at least 2 years of
  C/C++ experience" and passed a prescreening test. Each took "a 16 question
  survey" online: 10 code files with three short-answer questions each, three
  code-writing questions and, by subtraction (the paper prints no number), three
  debugging questions. Code windows held
  "between 15 and 50 lines".
- **Assignment and comparator (§V-A, page 7).** Quote: "For each question, each
  participant is randomly assigned either" version. Quote: "The code is identical
  between cohorts; only the comment changes." The comparator is the comments in the
  original GitHub repositories, which the authors "consider these to be ground
  truth, high quality human-written comments". There is no version without comments,
  and none with plain ChatGPT comments. The code comes from C/C++ GitHub
  projects from "the DARPA MUSE project" (page 3); nothing says that any of it was
  written by AI.
- **Outcome (§V-A, page 7).** Each answer is marked correct or incorrect on a
  rubric. Quote: "Three raters graded all responses in this study", with
  κ = 0.81. Whether raters knew which comments an answer came from is not
  stated. Whether participants were told that some comments were written by AI
  is not stated for this study.
- **Study 3, "HSR3", preferences (§V-C, pages 8 to 10).** 32 different
  developers saw the same code twice, with COMCAT's comments and with either
  human or standard ChatGPT comments. Quote: "Participants are not informed of
  the method used to generate each comment." They chose the version they found
  more "readable, accurate, and useful for understanding, editing, debugging, or
  reusing the associated code", or no preference (page 9). This is one question that
  covers all these qualities.
- **Who took part (page 4, footnote 4).** Quote: "10 participants in HSR1 from
  Mechanical Turk and 15 participants in HSR2 from Prolific". Quote: "All other
  participants were student volunteers from various universities." On that
  reading all 32 participants of study 3 were students, while §V (page 7) says that all
  studies drew on "student and professional populations". How many people failed the
  prescreening, dropped out or were left out of study 2 is not stated.
- **Analysis.** p-values are printed without the name of the test, an interval
  or a standard error. Each participant gave many answers; whether the tests
  allow for that is not stated. No plan fixed before the study is mentioned.
- **Not measured.** Amount of new content per person; the time values; whether
  readers checked a comment against the code; errors in the comments; any later
  or repeated test; finding a fault that the participant was not told about;
  review of a change; any work on code written by AI.

## Directly observed findings

### Study 2: correct answers with the two kinds of comments (30 participants)

- **More correct answers overall with the AI-written comments.** Locator: §V-A,
  page 7. Quote: "Participants given human-written comments scored an average of
  71.90% correct", against "an average of 83.88% correct" with COMCAT's comments
  (p<0.001). The authors call this 12%; it is a difference in percentage
  points.
- **Short-answer questions: more correct answers.** Locator: §V-B1, page 8.
  Quote: "the correctness is improved by 14.08% from 72.38% correct (for
  human-written) to 86.46% correct" (p<0.001). The questions are: "Under what
  circumstances is this function called?", "How can we tell that this function
  has executed correctly?" and "What will be the direct impact of this change?"
  (page 7).
- **Code writing: higher, but no difference detected.** Locator: §V-B2, page 8.
  Quote: "correctness is improved by 15.55% from 66.67% correct (for
  human-written) to 82.22% correct"; "the difference is not significant
  (p=0.097)". With three such questions per person this comparison is
  imprecise; it is not evidence of equal results.
- **Debugging: the same average.** Locator: §V-B3, page 8. Quote: "participants
  performed exactly the same given both versions of the commented code", at
  "75.6% correctness" for both. No interval is given. Participants received "a
  natural language description of the buggy behavior" and had to "identify and
  fix a single buggy line of code", so the task starts after the fault is known.
- **Time: no difference detected.** Locator: §VI, page 10. Quote: "but found no
  significant change in time taken (p=0.17)". The paper prints no times, no
  direction and no interval.
- **Experience: no difference in the gain detected.** Locator: §VI, page 10. By
  years of programming experience there is "no significant difference in the
  change in correctness" (p=0.21). No values by group are printed.
- **Most participants did better; the share is printed in two ways.** Locator:
  §V-A, page 7. Quote: "83.33% of participants perform better", and "an
  additional 6.33% perform equally well". The abstract (page 1) says "up to 12%
  for 87% of participants" and the contributions list (page 2) "an average of
  12% for 87% of developers". The paper does not reconcile them. For short answers the
  share is "90% of participants" (page 8).

### Study 3: preferences (32 participants)

- **Preferred over human comments.** Locator: Tables II and III, page 10. A
  majority preferred COMCAT's version on 80% of the questions about single
  comments and on 100% of those about entire files. The average participant
  preferred it 66% of the time (p<0.001) and 82% of the time (p<0.001).
- **Preferred over standard ChatGPT for single comments; no difference detected
  for entire files.** Locator: Tables II and III, page 10. Majority shares: 92%
  and 60%. Participant averages: 78% (p<0.001) and 56% (p=0.082). Quote on the
  last value: it "remains inconclusive" (page 10). How many questions each share
  rests on is not stated.
- **Far more comments.** Locator: Figure 3, page 9 (labels printed in the
  figure). Comments per 100 lines of code: 21.76 with COMCAT and 3.43 with
  human authors. By type: function 2.28 and 0.42; variable 8.34 and 0.24; block
  3.67 and 2.46; branch 7.4 and 0.31. Human authors commented "only 18.42% of
  functions" (page 9). These values describe the dataset; the density in the
  windows used in study 2 is not reported.

## Derived calculations (repository computations)

Recomputed by script from the printed values.

- Overall: 83.88 − 71.90 = 11.98 percentage points, a relative rise of 16.7%.
  Short answers: 14.08 points. Code writing: 15.55 points.
- Weighting the three tasks 10 : 3 : 3, as the numbers of code windows, gives
  83.63% and 71.91%, close to the printed 83.88% and 71.90%. The paper does not
  state the weights. If they are these, the overall gain is mostly the
  short-answer gain.
- 82.22%, 66.67% and 75.6% equal 37, 30 and 34 of 45. That would fit 90 answers
  per task (30 people, three questions) split equally between the versions, if
  there were three debugging questions. The paper prints neither that number nor
  the split.
- 25 of 30 is 83.33% and 26 of 30 is 86.67% (about 87%). 6.33% is not a whole
  number of 30 people (two are 6.67%).
- Comment density: 21.76 / 3.43 = 6.3 times. The four printed COMCAT values add
  to 21.69, not 21.76; the human values add to 3.43.

## Source-author interpretation

The abstract (page 1) says the comments "significantly improve developer code
comprehension across three indicative software engineering tasks". By task, one
of three differences is significant. In the text the authors say this
themselves: the short-answer task "showed significant results", while for the
other two tasks they call the documentation "equally helpful" (page 8). For debugging they say
"we cannot make any conclusions regarding the superiority of either version",
and then that the comments "are likely no worse than human-written comments"
(page 8). No margin for "no worse" is set.

They suggest that debugging did not improve because the comments describe "what
the code is actually doing, not what it is intended to do" (page 8). This was not
tested. For short answers they credit inline comments (page 8), and for the
preferences "appropriate comment structure and density" (page 10).

On time they conclude that the tool "has no significant effect on the time taken
to comprehend code when compared to code that is commented by humans" (page 10),
and on experience that it is "similarly helpful for both students and
professionals" (page 10). Both rest on differences that were not significant.

From the preferences they conclude that the comments are "at least as accurate
and readable as human-generated comments" (abstract, page 1). Accuracy was not
checked separately; it is one word in the preference question.

## Repository interpretation

The study shows a bounded gain. On short, self-contained C/C++ code that people
had not written, readers answered more questions correctly, straight away, with
one AI pipeline's comments than with the comments the original developers left.
The gain is clearest in short answers. On debugging the averages are equal. No difference in time was detected, and the paper prints no direction.

The comparison is between two sets of comments, not between comments and none,
and not between reading a summary and reading the code. Readers had the code in
both versions. COMCAT also writes many more comments and spreads them over
other types. So the gain may come from more comments or from better placed ones,
and not from AI authorship. The authors' own trial of plain ChatGPT comments
covers preference only.

For HUM-3 two things are missing. The code was not produced with AI, and nobody
received more of it than before. And the study does not look at whether readers
trusted a comment without checking it, or what happens when a comment is wrong.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Not applicable | Every participant took a survey of the same size, 16 questions (§V-A, page 7). No AI was used to produce the code, and volume per person was fixed. The comment density (21.76 against 3.43 per 100 lines; Figure 3, page 9) describes a tool's output, not what a receiver had to take in. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | Volume per receiver did not vary, so no response to it can be seen. Waiting, checking depth, hand-off to automation and displaced work are not measured. The test of time (p=0.17; §VI, page 10) compares kinds of comments, not volumes. No later understanding or detection is measured. |
| Prediction 1 (responses scale with content, not count) | Not applicable | Neither content nor count of changes varies. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | No changes are checked and no result by code length is reported. |
| Prediction 3 (effect also without a handoff) | Not applicable | Participants read code written by others. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | No comparison across levels of machine checking; whether participants could compile or test is not stated. |
| Remedy 1: smaller batches | Not applicable | Not tested. |
| Remedy 2: automated tests or checks before handoff | Not applicable | Not tested. |
| Remedy 3: AI-written summary or explanation | Cannot distinguish (indirect) | Toward a benefit, and so, if the comments count as prose (see *Source hypothesis comparison*), against the card's expectation for prose: more correct short answers (86.46% against 72.38%, p<0.001; §V-B1, page 8) and overall (83.88% against 71.90%, p<0.001; page 7). Code writing was also higher (82.22% against 66.67%), with no difference detected (p=0.097; page 8). No gain is shown for debugging (75.6% for both, no measure of uncertainty; §V-B3, page 8) or time (no difference detected, p=0.17, no times or direction printed; page 10). No reported correctness average favours the human comments. The card's prediction is that checking moves onto the prose. The study does not test it: both versions carry prose, readers kept the code, and use of the comments or errors in them were not recorded. The unchanged AI-assisted workflow is not the comparator, and nothing later is measured. |
| Remedy 4: AI tools for the receiving role | Not applicable | Participants used no tool; the comments were made beforehand. They are assessed under remedy 3. |
| Remedy 5: verification returned to the author | Not applicable | Not tested. |
| ALT-1 (capability or substitute absorbs the volume) | Not applicable | No higher demand was imposed and no spare capacity measured. |
| ALT-2 (transitional adaptation) | Not applicable | One survey per person; nothing is followed over time. |
| ALT-3 (task mix, scope or counting) | Not applicable | Tasks were set by the study; no activity count is explained. |
| ALT-5 (selection, setting or concurrent change) | Not applicable | The comment version was assigned at random, and there is no association with volume to explain. Limits of recruitment are under *Source strength*. |
| ALT-6b (remedy adds too little) | Cannot distinguish (indirect) | The gain in correct answers, overall and on short-answer questions, counts against "too little" at the immediate level. Code writing was higher with no difference detected (p=0.097), no difference in time was detected (p=0.17), and the debugging averages are equal with no measure of uncertainty; none of these three shows too little gain or equivalence. The cost of making, reading and correcting the comments is not measured, and unchanged AI-assisted practice is not the comparator. |

**Source hypothesis comparison.** The card predicts a benefit from a
representation that can be checked against the artifact. For prose that cannot
be, it predicts that checking moves onto the prose, and it says that a
demonstrated benefit from such prose would weaken that prediction. ALT-6b
predicts too little gain for the cost. This study shows one immediate gain over
human comments, and no detected gain on two other tasks or on time. It cannot
decide between these accounts, for three reasons. Short inline comments that sit
beside the code can be compared with it line by line, so it is not clear on
which side of the card's line they fall; the paper does not address this. The
comparator is other prose. And neither checking behaviour, later understanding
nor cost was observed. The result is a caution for the card: AI-written prose
next to the code did not lower immediate understanding here, and raised it on
short-answer questions. A test that could decide would give readers of
AI-assisted changes a correct or a faulty explanation, or none, and measure
time, faults found and a delayed question.

## Source strength

- Source kind: study (arXiv preprint v1; a later version was not read).
- Design (studies), a class per named result:
  - study 2, correct answers (overall and by task) and time: randomised (comment
    version assigned at random for each question and participant);
  - study 2, share of participants who did better: descriptive;
  - study 3, preferences: descriptive survey (paired choices between versions
    with the source hidden; random order or position is not stated);
  - comment density: descriptive.
- Selection: Major concern. Recruitment routes, the experience rule and a
  prescreening test are given. How many people failed the test, dropped out or
  were left out of study 2 is not stated, and the rubric marks an unstated
  drop-out as major. Footnote 4 (page 4) also does not fit the description of
  study 3's population (page 7).
- Confounding, a mark per named result:
  - study 2, correct answers and time: Minor concern. The code is identical and
    the version random. The versions differ in author, in the types of comment
    and, in the dataset, in number, so the gain cannot be tied to one of these. Balance per
    question and order effects are not reported;
  - study 2, share of participants, and comment density: Not applicable (no
    causal contrast is relied on here);
  - study 3: Minor concern. Same code and hidden source; position of the
    versions is not stated.
- Measurement validity: Minor concern. Correct answers graded on a rubric by
  three raters (κ = 0.81) measure immediate understanding directly. The rubric
  is not shown in the paper, blinding of raters is not stated, and the shares of
  participants are inconsistent (83.33% and 87%). The claim that the comments are
  "at least as accurate" rests on a preference question and is not measured; a
  row that relied on it would need a stricter mark.
- Precision and reported uncertainty, a mark per named result:
  - overall, short answers and code writing: Minor concern (p-values only; the
    test is not named and repeated answers per person are not addressed);
  - debugging: Major concern (equal averages, no measure of uncertainty);
  - time: Minor concern (p-value only; no estimate is printed either);
  - share of participants who did better: Major concern (no uncertainty);
  - study 3, participant averages (Table III): Minor concern (p-values only);
  - study 3, majority shares (Table II), and comment density: Major concern (no
    uncertainty).
- Conflict of interest: Minor concern. Funding and conflicts of interest are not
  stated: no funding, acknowledgement or conflict statement was found on the
  title page, in the footnotes, in sections I to VII or after the references of
  the v1 PDF (read 2026-12-24). Product and judgment: the authors list two
  universities; they built the pipeline they evaluate, and the paper offers it as
  a replication package and names no sale. The pipeline calls OpenAI's ChatGPT;
  no link between the authors and OpenAI is stated. No vendor or sponsor that
  sells tools of this kind is visible.
- Transparency of data, method or code: Minor concern. The templates, model
  names and question sources are given, and a replication package is linked (page
  2). It could not be opened in this review, and the statistical tests are not
  named.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - overall, short answers, code writing: randomised; one (selection);
  - debugging: randomised; two (selection, precision);
  - time: randomised; one (selection);
  - share of participants who did better: descriptive; two (selection,
    precision);
  - study 3, Table III: descriptive; one (selection);
  - study 3, Table II: descriptive; two (selection, precision);
  - comment density: descriptive; two (selection, precision).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here university authors test their own research pipeline on recruited
participants and public GitHub code; no company is named as partner, funder or
data source. On these facts the cap does not apply; the decision is not this
brief's.

## What the source does not establish

That AI-written comments improve all three tasks, as the abstract suggests; that
debugging or time is equivalent with the two kinds of comments; that comments of
any kind beat none; that plain ChatGPT comments improve understanding; that the
AI-written comments are accurate; that AI authorship, and not the number, type
or place of the comments, produced the gain; that readers check the code when a
comment is there, or notice a wrong one; anything about reviewing changes, code
written by AI, larger code, volume per reviewer, later understanding or faults
that readers must find themselves; that the pipeline saves cost.

## Limitations, conflicts and external validity

Authors (§VI-A, page 10): the dataset "might have biases inherent in the code and
comments scraped from GitHub projects"; they rely on "subjective human raters";
the work covers C/C++, and they "expect that the insights derived from this
research are applicable to other programming languages"; and the comparison with
ChatGPT is "reliant on prompt quality".

Repository additions: 30 people; windows of 15 to 50 lines chosen so that no
outside information is needed; an online survey; immediate answers; a model of
2024 or earlier. Human comments came from what developers had left in public
repositories, which study 3's participants describe as often "written only for
the author's understanding" (page 10), although the authors treat them as high
quality; a weak comparator makes a gain easier. Study 3 used snippets held out
from training (page 9); study 2's snippets came from the same dataset, and
whether they were held out is not stated (page 7). Funding and conflicts: see
*Source strength*.

## Screening record F12 compared with the original (repository review)

The record's `relationship` field reads, whole: "weaken (part 3 remedy 3: an
AI-written explanation improved comprehension in a human experiment); the tested
representation is checkable against the code line by line". Differences found
against the v1 PDF:

1. *Direction.* The record expects "Weakens (prediction on prose explanation)".
   Its own field calls the representation checkable against the code line by
   line. The card's examples of a checkable representation are tests, invariants
   and a stated behaviour change, and it is not clear on which side short inline
   comments fall. If they are checkable, the gain does not bear on the prose
   prediction; if they are prose, it is a gain over other prose, not over the
   unchanged AI-assisted workflow. This brief records `Cannot distinguish`.
2. *Time.* The record omits the time result: no significant change (p=0.17;
   page 10). It is the nearest result to intake time.
3. *Shares of participants.* The record repeats 87% from the abstract. The results
   section gives 83.33% and a further 6.33% equal (page 7).
4. *Accuracy.* The record says comments were found "at least as accurate and
   readable" in 80 to 100% of cases, as the paper's contributions list does.
   Table II reports a preference on a question that bundles several qualities.
5. *Preference.* "Up to 92% of snippets" is kept; the inconclusive result for
   entire files (56%, p=0.082) is not.
6. *Amount of comments.* The record does not mention that the tool writes about
   six times as many comments per line of code.
7. *Debugging.* The record calls this task "the nearest to detection".
   Participants were told what the fault did, so it is locating and fixing, not
   finding.
8. *Randomisation, experience and sample.* Random assignment per question, the
   experience test (p=0.21) and the mix of 15 students and 15 professionals are
   not recorded.
9. *Version.* The record says "venue not read". A later version is listed in the
   ASE 2025 Journal-First track; it was not opened here.
10. *Funding.* "Not located in the text read" now holds for the whole PDF.

The task percentages and their p-values, the three sample sizes, the
affiliations, the missing no-comment version and the date agree with the
original.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in this PR by the calling session.
  No report, README, map, protocol or hypothesis-register use.
- The #177 Flow E records under `governance/reviews/` mention the candidate; they
  are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-40, arXiv 2407.13648 v1 (18 July 2024),
  PDF SHA-256 prefix `4bc01c89bfe77d37`, read 2026-12-24.
- Search on 2026-12-24 (this session, read-only) for "2407.13648", "Grandel" and
  "ComCat" across the working tree: hits only in the #177 Flow E records under
  `governance/reviews/`. No duplicate in `evidence/SOURCES.md`. The calling
  session repeats the search on the final tree and records the trace.
- Protocol outcome: **No protocol change**.
- Integration status: **In progress**; `Last verified` —. Not proposed as
  `Verified` in this PR.

## Independent review

- Primary agent: #177 AC-6 intake batch 3 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes.
- Review 1, part A (head `d5d9268`): **Corrections required**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-a.md). Its findings are applied in this text; where one was applied with a difference, the batch 3 implementation record says so. No `Verified` state is proposed.
- Review 2 (head `0d8357a`, a check of the corrections after review 1): **Corrections required**, for one sentence of the batch 3 implementation record; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-2.md). The sentence is corrected, and the wording observations that concern this brief are applied in this text.
- Review 3 (head `b9e2fbd`, a short check of the corrections after review 2): **Confirmed**; [record](../../governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-review-3.md). No `Verified` state is proposed.
