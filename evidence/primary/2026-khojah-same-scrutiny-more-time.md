+++
source_ids = ["P-2026-36"]
evidence_review = "Reviewed brief"
integration_audit = "Needs re-verification"
last_verified = "—"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md"]
+++

# Khojah et al.: gaze time and scan length of 32 practitioners reviewing the same human-written code with and without an "LLM-generated" label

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

This section supersedes the state sentences of the dated section below.
Integration audit is proposed as **Verified** with `Last verified` 2026-12-25 in
the final verification PR of the HUM-3 intake
([implementation record](../../governance/reviews/issue-177-2026-12-25-hum3-final-verification-implementation.md)).
The proposal stands only if the independent review of the head that carries
it is `Confirmed` (record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`,
which is also the `verification_id`) and the PR merges as a merge commit.

- Version check on 2026-12-25: arXiv 2606.26505 lists v1 and v2; v2 is current and is the version read.
- Uses found on 2026-12-25: `REFERENCES.md`, the registry row and the primary
  index entry. No report, README, protocol or hypothesis-register text uses
  this source yet.

## Current state — 2026-12-21, #177 AC-6, intake batch 2

Registered and briefed under Flow A in
[#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(HUM-3 candidate H17, screened a second time as F05 and routed "Accept for
Flow A" in the [HUM-3 Candidate
Register](../../governance/reviews/issue-177-2026-12-21-hum3-candidates.json)).
Evidence review is **Reviewed brief**. Integration audit is **In progress**:
this PR does not propose `Verified`. Independent review 1 (2026-12-21, head `fe6133f`) returned `Corrections required`; its corrections are applied in commit `76812b6`. Independent review 2, part A (2026-12-21, head `76812b6`) also returned `Corrections required`. Independent review 3 (2026-12-22, head `ba3efd1`), a check of the corrections after review 2, returned `Confirmed`; the front-matter value records that outcome. It does not set `Verified`.

Each finding below carries a locator and a verbatim quote (E7,
[#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)).
Page numbers are PDF pages of the v2 file (the paper prints none).

## Citation, version and access

Ranim Khojah, Francisco Gomes de Oliveira Neto, Mazen Mohamad, Julian
Frattini and Philipp Leitner (Chalmers University of Technology and University
of Gothenburg; Mohamad also RISE Research Institutes of Sweden). *Same
Scrutiny, More Time: Eye Tracking Insights into Reviewing LLM-Labelled Code*.
[arXiv:2606.26505v2](https://arxiv.org/abs/2606.26505v2), 30 August 2026; v1
is dated 25 June 2026 and was not read. The arXiv comment says "Accepted at the 41st IEEE/ACM
International Conference on Automated Software Engineering (ASE 2026)". The
proceedings version was not opened (dl.acm.org was refused by the session's
proxy), so the acceptance rests on the authors' arXiv comment. The Candidate
Register gives DOI 10.1145/3832783.3834423 and pages 1170–1181 from a Chalmers
record; that record was also refused here and is not confirmed.

**P-2026-36; primary empirical research; counterbalanced crossover laboratory
experiment with eye tracking, and exit interviews.** Read on 2026-12-21: the
abstract page (https://arxiv.org/abs/2606.26505) and the v2 PDF
(https://arxiv.org/pdf/2606.26505v2; 13 pages; SHA-256
`120a66874e511f7949726b0c9e933944614e2566bb87a9352b23330b3a540ace`), fetched
with `curl -sL` and converted with `pdftotext` (default-mode copy SHA-256 prefix `1d1d1fd0c4a04414`; layout and raw modes also used). Read in full: every page,
Tables I to IV and the reference list. Figures 2 to 10 were rendered and read;
Figure 1 (a process diagram) was read as text only. The replication package
(reference [7], Zenodo) was refused by the proxy and was not opened.

Dependence notes. Julian Frattini is also an author of P-2026-17 (Broccia et
al., requirements inspection), a different study with different data. Reference
[15] (Tang et al., VL/HCC 2024) has the same authors as HUM-3 candidate H19 and
a near-identical title; it is cited, with no shared data stated. No shared data
with a registered source is stated.

## Research question, design and population

Questions (§I, page 1): "To what extent does the presence of labels identifying
code as LLM-generated affect how developers visually process the code during
review?" (RQ1) and "What reviewing approaches do developers adopt when
reviewing code perceived as LLM-generated?" (RQ2).

- **Participants (§IV-A and Table I, page 3).** Quote: "We recruited 32
  software engineering practitioners of different roles who work across 20
  software organisations", in three cities in two European countries. 20 are
  software developers or engineers; mean industry experience is 7.0 ± 5.1
  years. Only people familiar with Python who use version control and pull
  requests were invited. How they were found, and how many declined, is not
  stated.
- **Material (§IV-B, page 3).** Quote: "Participants reviewed four Python files
  (on average, 77 ± 10 lines of code), each presented as a pull request in a
  review session that lasted up to 10 minutes." The code comes from two
  open-source projects, in versions from before October 2021, so all of it is
  human-written, and was cut down to standalone files. Quote: "We did not
  provide any tests".
- **Treatment (§IV-B, page 4; Figures 2 and 3).** Seven code segments ("areas
  of interest", AOIs) of 6, 10, 25, 5, 4, 2 and 21 lines (Table II) appear with
  or without a label. The label is more than a statement of origin. Quote: "the
  label also included a generation timestamp and the prompt used to produce the
  code. The header and the associated code segment were highlighted in the IDE".
  In Figures 2 and 3 it adds five comment lines around segments of five and six
  lines. The tool named in it is fictional.
- **Assignment (§IV-B, pages 4 to 5; Table IV).** Eight orders, four
  participants each, with labelled and unlabelled files alternating. Whether
  participants were assigned to orders at random is not stated; the paper says
  labels were "rotated across participants" (page 3). Each participant saw each
  file once, so the same segment with and without its label is compared between
  participants, and the within-person comparison is between different code.
- **Outcomes (§II, page 2; §IV-D, page 5).** Total fixation duration within a
  segment, and saccade length. A fixation is the eye staying still for more than
  200 ms. Quote: "saccade length is a suitable proxy for the thoroughness of a
  reviewer's inspection"; shorter saccades are read as closer inspection.
- **Analysis (§IV-D, pages 5 to 6).** One Bayesian regression per outcome
  (gamma for fixation, lognormal for saccades) with label, segment, their
  interaction, sequence, period, carryover and participant intercepts; 95%
  credibility intervals. Quote (page 6): "An effect is considered credible when
  its CI does not include zero."
- **Interviews (§IV-C, page 5; §IV-D, page 6).** A 10-minute semi-structured
  exit interview each, coded by the authors together with the gaze paths.
- **Instructions (§IV-C, page 5; §VIII, page 11).** People were invited to a
  code review study "without being informed that LLM-generated code was
  involved"; at the session they were told the company's policy permits an
  internal chatbot if its code is labelled.
- **Not measured or not reported.** Volume of work per reviewer (fixed by
  design), faults found, understanding, and any later outcome. Faults and code
  smells were injected (Table III), but, quote (page 4): "We did not evaluate
  detecting these issues and informed participants that we would not assess
  their performance". Participants wrote comments and chose a review decision
  (page 5); neither is reported.

## Directly observed findings

### RQ1: gaze on labelled and unlabelled code

- **More fixation time on labelled code.** Locator: §V, page 6. Quote: "For
  fixation duration, the effect of the LLM label is credible", with 95% CI
  [0.09, 0.56] and µ = 0.33 on the model's log scale. Fixation time is "fixation
  time alone, not the full time spent on review" (page 7). Period and
  carryover effects "are not credible" (page 6); the sequence effect is not
  reported.
- **The difference is confined to some segments.** Locator: §V and Figure 5,
  page 6. The authors say review times for labelled code are comparable to
  or longer than for the same unlabelled code, and that the difference is larger
  (quote: "up to 15 seconds") for code that takes "more than 20 seconds" to
  review and negligible otherwise. Figure 5, digitised,
  approximate seconds without and with the label: AOI 1 (6 lines) 22.5 and
  27.9; AOI 2 (10 lines) 7.2 and 6.9; AOI 3 (25 lines) 35.6 and 49.6; AOI 4 (5
  lines) 13.7 and 13.5; AOI 5 (4 lines) 13.4 and 12.8; AOI 6 (2 lines) 15.8 and
  16.8; AOI 7 (21 lines) 46.8 and 56.2. So three of seven segments show a visible
  increase. The two plotted intervals overlap in every segment (AOI 3: about
  26 to 48 and 36 to 68), and no interval for a per-segment difference is
  printed.
- **The printed percentages do not match Figure 5.** Locator: §V, page 7. For
  AOI 1, quote: "with an average time of 15 seconds, an additional 5 seconds is
  approximately a 33% increase in reviewing duration". For AOI 3, quote:
  "reviewers spent an extra 15 seconds, a 60% increase", repeated in the
  introduction as "up to 60% for more complex code" (page 1). Figure 5 shows
  about 22.5 seconds for unlabelled AOI 1 and about 35.6 for unlabelled AOI 3
  (see *Derived calculations*).
- **No difference detected in saccade length.** Locator: §V, page 7. Label
  effect 95% CI [-0.07, 0.10], µ = 0.01, on the model's scale. Quote: "The CI
  overlaps with zero", which the authors call a non-significant effect.
  The authors set no margin for equivalence.
- **The plotted centres of two segments differ, in opposite directions.** Locator: §V and Figure 6,
  page 7. Quote: "we notice gaps in the opposite directions for the two
  shortest codes". Figure 6, digitised, approximate pixels without and with the
  label: AOI 5 105 and 124 (longer scans, read as less close inspection, when
  labelled); AOI 6 96 and 86 (closer when labelled). The other five differ by
  about 3 or less. The text gives a "20–25 pixel difference" for the two, while
  the figure shows about 19 and 9; it gives "85-110 pixel length scans" for all code, while labelled AOI 5 is at about 124. The plotted intervals of the two conditions overlap for both segments and no interval for a difference is printed; the authors say there is "no clear rationale" for the gap and argue that it "is not significant in practice" (page 7).

### RQ2: what participants said and did

- **Most reported no change of approach; some shifted criteria.** Locator:
  §VI-A and §VI-B, page 8. "Many participants (n=20, 62.5%)" said their approach
  and criteria did not change; "Some participants (n=12, 37.5%)" adjusted their
  criteria, towards readability and consistency if they trusted AI more, or
  towards logical correctness if they trusted it less. No numbers are given
  for the higher- and lower-trust groups.
- **Statements of closer review and of lighter review both occur.** Locator:
  §V, page 7: "Many also mentioned that they reviewed LLM-labelled code more
  thoroughly" (no count). Locator: §VI-A, page 8: the authors say that participants who reported no change still tended to pay brief attention to the prompt or the labelled segments, as "a quick, instinctive check for obvious issues", and quote one engineer: "I would take a glance to see if it is doing something absolutely stupid, or else, I would depend on the test cases". That quote is the authors' example of extra attention; the statement of lighter review is the next one. One test manager who trusted AI more said they did
  not pay much attention to labelled code "unless they had extra time" (page 8),
  yet spent less time on the two unlabelled files than on the two labelled ones
  (§VII, page 10; no values, and the files differ).
- **Gaze paths did not separate the groups.** Locator: §VI-B, page 9. Quote:
  "we did not observe a consistent gaze pattern that clearly distinguishes
  those who changed their evaluation criteria from those who did not."
- **The prompt in the label was used.** Locator: §VI-C, page 9. 14 participants
  reported using it: 5 as a requirement to check the code against, 7 as
  documentation, 2 as both. The first use went with "a characteristic
  back-and-forth gaze pattern between the label and the corresponding code
  segments". No count of time spent on the prompt is given.

### Further results of the original (2026-12-31, #236)

Before the rows of this source for HUM-3 are labelled again, a second session compared
this brief with the original for results that it did not record (rule *What a brief
leaves out*, `governance/hypothesis-evaluation.md`;
[report](../../governance/reviews/issue-236-2026-12-31-look-report-05.md)). The table
gives what it found. Values read off a figure are approximate. The table does not say
what a result means for a hypothesis.

| Result | What the original says | Where |
| --- | --- | --- |
| Length of single reviews on the gaze timelines | Gaze timelines show how long single reviews lasted (read by eye, approximate seconds). Test manager: unlabelled storage.py about 190, labelled utils.py about 430. Developer with 2 years: unlabelled storage.py about 520, labelled utils.py about 590. Labelled temperature.py: about 600 (10-year engineer) and about 550 (security engineer). These are single people and different files, with no test. | pp. 8 to 10, Figures 7 to 10 |
| Time on one labelled segment | One developer "spent around two minutes reviewing the first labelled code segment (gaze spanning between seconds 80–200)" and revisited the second later. | p. 9, text on Figure 8 |
| Time on labelled segments, participants with higher trust | Of the higher-trust participants: "a similar reviewing flow across labelled and unlabelled files ... but with more time spent on LLM-labelled segments", called their "general tendency". No count. | p. 8, VI-B |
| Self-reported thoroughness by author | "some participants reported reviewing PRs from known or more senior colleagues less thoroughly". No count. | p. 10, VII-a |
| Reviews close to the time limit | The limit is 10 minutes. Three figures show a review at about 550 to 600 seconds: Figure 8 (labelled file; its unlabelled file is about 520), Figure 9 and Figure 10. | pp. 9 and 10 |

## Derived calculations (repository computations)

Computed by script from the printed values and from Figures 5 and 6 digitised at
260 dpi. Figure values are approximate.

- exp(0.33) = 1.39, with exp(0.09) = 1.09 and exp(0.56) = 1.75: about 39% more
  fixation time (9% to 75%), if the log-scale effect carries to the mean.
- exp(−0.07) = 0.93 and exp(0.10) = 1.11: the saccade interval leaves room for
  about 7% shorter to 10.5% longer scans, on the same reading.
- Figure 5 ratios, labelled over unlabelled, AOI 1 to 7: 1.24, 0.96, 1.39,
  0.99, 0.96, 1.06, 1.20. Their geometric mean is 1.10. The sums over the seven
  segments are 155.0 and 183.7 seconds (+18.5%).
- Against the text: AOI 1 rises by about 5.4 seconds, 24% and not 33%; AOI 3 by
  about 14.0 seconds, 39% and not 60%. The text's percentages need baselines of
  15 and 25 seconds, which are close to the lower ends of the plotted intervals
  for unlabelled code (about 15 and 26), not to the plotted centres.
- The model has a label-by-segment interaction, and the paper does not say which
  segment, or what average, the main effect of 0.33 refers to. It equals the
  ratio for AOI 3 (1.39) and is well above the seven-segment mean (1.10), so it
  may describe one segment. The model code was not available to check this.
- Table IV: each file is labelled for 16 participants and unlabelled for 16.
  Table III: 14 faults and 8 code smells in four files.

## Source-author interpretation

The authors conclude (abstract, page 1) that "while the thoroughness of code
review did not change for participants, they spent more time fixating on
LLM-labelled code, indicating that the label itself influences attention". They
read this as a gap between intention and behaviour: "this additional time does
not translate into a more thorough review as measured via saccade lengths"
(§IX, page 11). The takeaway box says "Practitioners review LLM-labelled code
with the same thoroughness as unlabelled code" (page 7), which is stronger than
an interval that includes zero.

They say the effect "grows stronger in more complex code" (page 7) and attribute it
to complexity rather than size; complexity is their judgment of the segments
and is not measured. They call it concerning because models can produce large
pull requests (page 7); large changes were not studied.

On cause (§IX, page 11): the design "allows us to attribute any behavioural
differences solely to developers' perception of the code's origin". The label
also carried a prompt, a timestamp and highlighting, which this statement does
not address.

Proposals, not tested (§VII, pages 10 to 11): policies with "constraints on the
size of LLM-generated code" and a defined verification process, and prompts kept
as metadata that reviewers can open on demand.

## Repository interpretation

The study holds the code and the amount of code fixed and changes what
reviewers are told about it. It therefore speaks to how a label affects review,
and not to what happens when more content reaches a reviewer.

Its two gaze measures bear on "depth" differently. Fixation time per segment is
close to HUM-3's active checking time per unit of content, and it was higher
with the label. Saccade length, the authors' measure of thoroughness, showed no
detected difference. Neither shows shallower checking of labelled code on
average. Neither shows better checking either, since faults found were not
assessed.

Part of the extra time may be the label's own content: 14 participants used the
prompt, and some went back and forth between prompt and code. The figures plot
gaze on the label separately from gaze on the segment, which suggests that label
lines are not counted in the segment's time, but the paper does not say so for
the model. Time on the code spent comparing it with the prompt would count.

The headline size is uncertain. "Up to 60%" is not what Figure 5 shows (about
39% at most), and four of seven segments show little or no increase.

## Hypothesis cards this source bears on (HUM-3, #177 AC-6)

Judgments are this brief's, provisional until the independent review and the
matrix update of AC-6; they are not matrix rows, verdicts or strength ratings.

| Card part, prediction or rival | Direction | Why (finding and locator) |
| --- | --- | --- |
| HUM-3 part 1 — premise (volume per receiver) | Not applicable | Every participant reviewed the same four files (77 ± 10 lines on average; §IV-B, page 3). Volume is fixed by design and no AI was used upstream. |
| HUM-3 part 2 — mechanism (four responses) | Cannot distinguish (indirect) | The card predicts responses to higher volume per receiver; volume did not vary. Checks less deeply: not observed for the label. Fixation time per segment was higher (µ = 0.33, 95% CI [0.09, 0.56]; §V, page 6) and no difference was detected in saccade length (µ = 0.01, [-0.07, 0.10]; page 7), with the plotted centres of two segments moving in opposite directions inside overlapping intervals (Figure 6). This would count against an idea that an AI label alone shortens checking, which the card does not claim. More active checking time: observed in fixation time, but as a response to a label, and whether it displaces other work is not measured. Waiting and hand-off to automation: not measured. Later understanding or detection: not measured, although faults were injected (page 4). |
| Prediction 1 (responses scale with content, not count) | Not applicable | Neither content nor count per reviewer varies. |
| Prediction 2 (checking time per unit of content falls with change size) | Not applicable | No contrast in change size was designed (files of 77 ± 10 lines). The seven segments differ in size but are different code inside files of similar size, and no volume contrast exists. |
| Prediction 3 (effect also without a handoff) | Not applicable | Participants reviewed other people's code only. |
| Prediction 4 (stronger where machine checking is thinner) | Not applicable | Tests were withheld from everyone (page 3); there is no comparison across levels of machine checking. |
| Remedy 1: smaller batches | Not applicable | Not tested. Size limits are an untested proposal (§VII, page 10). |
| Remedy 2: automated tests or checks before handoff | Not applicable | No tests were provided. |
| Remedy 3: AI-written summary or explanation | Not applicable | No summary was given. The label's prompt is the nearest thing: 14 of 32 said they used it (§VI-C, page 9), but it adds text to read, it is presented as the input and not a description of the code, and it was never separated from the label. |
| Remedy 4: AI tools for the receiving role | Not applicable | None was provided. |
| Remedy 5: verification returned to the author | Not applicable | Not tested; participants were divided on who is responsible for verifying (§VII, page 10). |
| ALT-1 (capability or substitute absorbs the volume) | Cannot distinguish (indirect) | No higher demand was imposed, so nothing was absorbed or not absorbed. Unchanged saccade length with more time fits spare attention inside a 10-minute limit, but detection was not evaluated and no difference detected is not equivalence. |
| ALT-2 (transitional adaptation) | Not applicable | One session of about an hour. Reviewers' different strategies for labelled code are not a mismatch that shrinks over time. |
| ALT-3 (task mix, scope or counting) | Not applicable | Tasks are assigned and equal; no activity count is explained. |
| ALT-5 (selection, setting or concurrent change) | Not applicable | The label was assigned and rotated, not chosen, and there is no association with volume to explain. Limits of assignment and setting are under *Source strength*. |
| ALT-6b (remedy adds too little) | Not applicable | No remedy is compared with unchanged practice. |

**Source hypothesis comparison.** HUM-3 part 2 predicts that more content per
reviewer than can be understood in the time available brings waiting, shallower
checking, automation or displaced work; ALT-1 predicts that capacity or a
substitute absorbs it. A test needs volume to vary against available time. Here
it does not, so the results (more gaze time with the label, no detected change
in scan length) fit both and separate neither. What the source adds is a bounded
point for reading other studies: at small, equal content, telling reviewers that
code came from an LLM did not shorten their gaze on it on average. A fall in
checking seen elsewhere would then need another cause than the label alone, if
this laboratory result carries over. It does not show that real AI-generated
code, larger changes or a heavy queue are checked as closely.

## Source strength

- Source kind: study (arXiv v2; accepted at ASE 2026 according to the arXiv
  comment).
- Design (studies), a class per named result:
  - label effects on fixation time and saccade length, overall and per segment:
    quasi-experimental (assigned label, counterbalanced crossover with adjustment
    for period, sequence and carryover; random assignment is not stated);
  - interview results: descriptive.
- Selection: Minor concern. Invitation criteria, roles, experience and number of
  organisations are given, and all 32 recruited participants are in the
  analysis of gaze paths and interviews (§VI, page 7). How people were found and
  how many declined are not stated. Exposure was assigned, not self-selected.
- Confounding, a mark per named result:
  - label effects: Minor concern. Order effects are balanced and modelled, and
    the code is identical in both conditions. Random assignment is not stated,
    and a segment's two conditions are seen by different people;
  - interview results: Not applicable (no comparison is claimed).
- Measurement validity: Major concern. "Thoroughness" is saccade length alone;
  share of code covered, comments, decisions and faults found are not reported.
  The label bundles origin with a prompt, a timestamp and highlighting, so the
  effect is of the bundle. Whether gaze on the label's own lines counts is not
  stated. The printed percentages and pixel gaps do not match Figures 5 and 6.
  Fixation time itself is an established measure of visual attention.
- Precision and reported uncertainty, a mark per named result:
  - overall fixation effect: Minor concern (interval reported, wide: 0.09 to
    0.56);
  - overall saccade effect: Minor concern (interval reported, -0.07 to 0.10; no
    margin set for calling it unchanged);
  - per-segment differences, including the 33% and 60%: Major concern (plotted
    intervals for each condition only, none for a difference);
  - interview counts: Major concern (counts without uncertainty).
- Conflict of interest: No concern. Funding is stated (acknowledgement, pages 11
  to 12): the Wallenberg AI, Autonomous Systems and Software Program (WASP),
  "funded by the Knut and Alice Wallenberg Foundation", and "the HIVEMIND
  project funded by the European Union's Horizon Europe research and innovation"
  programme (grant agreement 101189745). A separate conflict-of-interest
  statement is not stated: none was found on the title page, in the footnotes,
  in sections I to IX or in the end matter of the v2 PDF (read 2026-12-21).
  Product and judgment: the authors list two universities and a research institute;
  the labelled tool, CodeForgeAI, is fictional; no company that sells coding or
  review tools is visible as employer, funder or data source.
- Transparency of data, method or code: Minor concern. Method, orders, model form
  and faults are described, and a replication package is cited with a DOI. The
  paper withholds interview transcripts and raw data to protect anonymity (page
  11). The package could not be opened in this review.
- Grey literature only: Not applicable.
- Design class and number of major concerns, per named result (strength itself
  is derived per hypothesis, with fit, beside each matrix row):
  - overall fixation effect: quasi-experimental; one (measurement validity);
  - overall saccade effect: quasi-experimental; one (measurement validity);
  - per-segment differences: quasi-experimental; two (measurement validity,
    precision);
  - interview results: descriptive; two (measurement validity, precision).

**Facts for the E3 cap.** The cap concerns a study that a vendor runs on its own
customers' or users' data (`governance/hypothesis-evaluation.md`, *Caps (#181,
E3)*). Here the authors list two universities and a research institute, the data come
from a laboratory session they ran, and the stated funders are a foundation and
the European Union. On these facts the cap does not apply; the decision is not
this brief's.

## What the source does not establish

That reviewers check AI-labelled code equally well, or that scan length is
equivalent with and without a label (no margin, faults found not evaluated);
that actual LLM-generated code is reviewed in this way, since all code was
human-written; that the time difference comes from perceived origin alone and
not from the prompt or the highlighting; a 60% increase; that the effect grows
with complexity, which was not measured; anything about larger changes, several
changes in a queue, time pressure or volume per reviewer; later understanding or
defects; the value of size limits, policies or prompt traceability.

## Limitations, conflicts and external validity

Authors (§VIII, page 11): trust may moderate the effect, so results "may not
generalize to a more or less trusting sample of subjects"; people may behave
differently under eye tracking; participants "reviewed a reduced version of
these code files", presented as entirely new, "whereas real PRs typically
contain a mix of added, deleted, and modified lines"; and analysis choices such
as priors are subjective.

Repository additions: 32 people in two countries, four short Python files, one session
of about an hour, no tests, no colleague as author, no consequence for the result, and
participants told that performance would not be assessed. In Figures 8, 9 and 10 one
review each runs close to the 10-minute limit; how often the limit was reached is not
stated. The paper lists "shared scripts and data from our BDA" as a contribution (page
2) and states that raw data cannot be shared (page 11); what the package holds was not
checked. Funding and conflicts: see *Source strength*.

## Screening record H17 compared with the original (repository review)

The record was written from the abstract and method (first arm) and the abstract
and introduction (second arm, F05). Differences found against the v2 PDF:

1. *Error in the first arm.* It says "20 participants described criteria
   shifts". The paper says the opposite: 20 reported no change and 12 shifted
   criteria (§VI, page 8). The second arm has this right.
2. *Direction.* Both arms record a weakening of "checks less deeply". Volume per
   reviewer, the card's condition, never varied; this brief records `Cannot
   distinguish` for part 2.
3. *"Did not change".* The first arm states unchanged thoroughness. The result
   is an interval that includes zero ([-0.07, 0.10]) with no equivalence margin,
   and the plotted centres of two segments differ in opposite directions inside overlapping intervals; both facts are missing.
4. *"Up to 60%".* The second arm repeats it from the introduction. Figure 5
   shows about 39% for that segment, and little or no increase in four of seven.
5. *Magnitudes.* "Posterior magnitudes not yet read" is now filled: 0.33 [0.09,
   0.56] and 0.01 [-0.07, 0.10].
6. *Treatment.* The first arm's scope says "label manipulation only". The label
   also held a prompt and a timestamp and was highlighted.
7. *Detection.* The second arm found no detection result in what it read. The
   paper states that detection was not evaluated although faults were injected
   (page 4).
8. *Funding.* Recorded as unknown or not located; it is stated (pages 11 to 12).
   No conflict statement was found.
9. *ALT-2 and ALT-1.* The second arm names ALT-2, which a single session cannot
   test. ALT-1 is recorded here as `Cannot distinguish`.
10. *Publication.* "Peer-reviewed" rests on the arXiv comment and on a Chalmers
    record that could not be opened here.

The sample, organisations, file sizes, time limit, the count of 14 prompt users,
versions and dates agree with the original.

## Repository locations using the source

- `report/appendices/mechanism-hypotheses.md` (new in #177, 2026-12-25): rows in
  the HUM-3 matrices (mechanism), each `Cannot distinguish` when added, and a
  sentence in the card's matrix update. State on 2026-12-26, after the
  re-labelling under #236: mechanism `Not informative` (`no-exposure`) / `Weak`.
  The matrices hold the current labels; the judgments on this card elsewhere in
  this brief are those made at intake and are not changed here. The register is
  a non-resetting `Current use` path.
- `REFERENCES.md`: bibliography entry added in the batch 2 intake PR (#223) by the calling session. No report, README, map or protocol use.
- The #177 Flow E records under `governance/reviews/` and the handoff
  `governance/memory.md` mention the candidate; they are records, not uses.

## Repository integration audit

- Source ID and exact version: P-2026-36, arXiv 2606.26505 v2 (30 August 2026),
  PDF SHA-256 prefix `120a66874e511f79`, read 2026-12-21.
- Search on 2026-12-21 (this session, read-only) for "2606.26505", "Khojah",
  "Same Scrutiny" and "H17" across the working tree: hits only in the records
  named above and an unrelated "H17" string in a #86 record. No duplicate in
  `evidence/SOURCES.md`. The calling session repeats the search on the final
  tree and records the trace.
- Protocol outcome: **No protocol change**.
- Integration status: **Verified** proposed, `Last verified` 2026-12-25 (see the
  first section). It was **In progress** from registration until then.

## Independent review

- Primary agent: #177 AC-6 intake batch 2 source-reviewer (Claude Opus 5.6,
  `claude-opus-5-6`).
- Independent reviewer: `claude-sonnet-5-6`, clean sessions without the author's notes; review 1, part A, at head `fe6133f`; review 2, part A, at head `76812b6`.
- Outcome: `Corrections required` in reviews 1 and 2; `Confirmed` in review 3 (`claude-sonnet-5-6`, head `ba3efd1`, a check of the corrections after review 2). Reports: [review 1, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-1-part-a.md), [review 2, part A](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-2-part-a.md) and [review 3](../../governance/reviews/issue-177-2026-12-21-hum3-intake-batch-2-review-3.md). No `Verified` state was proposed at intake.
- Final verification (2026-12-25): independent review of the head that carries `Verified`, by a model that wrote neither this brief nor the change; record `governance/reviews/issue-177-2026-12-25-hum3-final-verification-review.md`.
