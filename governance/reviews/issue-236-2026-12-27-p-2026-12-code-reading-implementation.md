# Issue #236, step 2: the authors' code for P-2026-12 read (Flow D) — implementation record

Date: 2026-12-27. Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236)
(*Work after the pilot*, step 2). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-236-p-2026-12-code`, from `main` at `749f833`.
Primary flow: Flow D for P-2026-12, with
[same-PR final verification](../status-model.md#same-pr-final-verification).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review, and it states no review outcome: the outcome of the
independent review of this change is in its own record under
`governance/reviews/`.

## Start-of-work declaration

- Active issue and live master plan: #236, step 2; #143.
- Role: the calling session (`claude-fable-5-2`), which read the code and wrote
  the change. The findings of the brief were written by `claude-opus-5-6`
  (rewrite of 2026-12-25). The reviewer runs on a model that wrote neither.
- Maintainer approval: on 2026-12-27 the maintainer chose "Rule fixes, then the
  code" after the pilot report (07:33 UTC) and "Approve, strict reading" for
  draft 4 of version 3 of the rules (10:16 UTC). Section 7 of part 2 of that
  draft lists this step: "The authors' code for P-2026-12, as a new reading of a
  `Verified` source (Flow D): what it gives for each of the four measurement
  rivals, and the caption of Figure 2 into the brief." The findings were
  reported in the issue before anything changed
  ([report](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8119750270)).
  The maintainer has not answered the report. What goes beyond the words of the
  approved step is listed under *For the maintainer to weigh*.
- Files in scope: the brief of P-2026-12; its row in `evidence/SOURCES.md`
  (one summary sentence and the state cells); the HUM-3 card, its `state.toml`
  (`next_action`) and the gap-map paragraph on the HUM-3 occurrence part in
  `research/hypotheses/register.md`; the built register; `CHANGELOG.md`;
  `governance/memory.md`; this record; the review record or records; the work
  record; RI output.
- Evidence review required: yes, for the corrected and added text of the brief.
  Integration audit: yes; see the trace below.
- Content synchronization assessment: yes.
- Independent reviewer available: yes, on a Claude model that did not write the
  change. No reviewer outside the Claude family is available to this session.
- Substantive-change discussion: not triggered; no rule changes.

## What was read

- **The arXiv listing**, fetched on 2026-12-27: v4 (Tue, 1 Dec 2026 01:06:45
  UTC) is the latest of four versions; no comment and no journal reference.
- **v4**, the copy of 2026-12-25 (PDF SHA-256
  `3a72cd9584da0db11ee07e9148165fa9c55411517f4e4d7560e507e4f5a71a91`; text
  SHA-256 prefix `b344e46e26f849d0`). Pages 4 and 6 were rendered at 600 dpi
  and Figures 2 and 4 read as images.
- **The code**, `https://github.com/CMUSTRUDEL/2x-mandate`, cloned on
  2026-12-27. Remote head then and at a second check the same day:
  `eb565755e3c3d950639912aa19573035c0b13168`; the remote lists one branch,
  `main`, and no tags. Three commits:
  `a5f53539cff0394196ea2a8d4de2a94069bafe1d` (23 October 2026, 17:51:49 UTC),
  `315b8ff2abff5a35776e7916cb313166b4427a1c` (23 October 2026, 18:04:13 UTC) and
  the head (1 December 2026, 00:57:27 UTC). All 14 files of the head were read
  in full: `README.md`, `reproduce.Rmd`, `.gitignore` and eleven scripts under
  `R/`. The two earlier commits were read as differences, with three files that
  exist only in the first commit: its `README.md`, `expected/paper_values.csv`
  and `R/check_paper.R`.
- **Nothing was run.** The clone was treated as untrusted data: it was read
  with `git show` and text tools only, and no script of it was executed. The
  repository holds no data and no output, so no number could be reproduced.
- **Not opened:** v1 and v2 of the paper. The removed check file predates v2;
  its three values for the load are the ones v3 and v4 print, so v2 was not
  needed for the statement made about it.

## What the reading found

The brief's new section, *The statistical code linked by the authors*, holds
the findings with locators. In short:

1. **One sentence of the brief was wrong.** From 2026-12-25 it said that the
   numerator of the load ratio was "the non-bot PRs per month of the estimation
   sample (Figure 4; footnote 5)". The caption of Figure 4 says "the companywide
   PR volume (gray area, right) grows 3.1×", and the code takes the volume from
   every pull request not flagged automated. Footnote 5 is attached to the
   per-developer increase. The rewrite of 2026-12-25 first said "All non-bot PRs
   per month". Flow C review 1 proposed the wrong sentence as a correction
   ([record](issue-177-2026-12-25-p-2026-12-flow-c-review-1.md), non-material
   point 1),
   and it was applied; Flow C review 2 saw that the caption says company-wide and
   let the brief follow the footnote
   ([record](issue-177-2026-12-25-p-2026-12-flow-c-review-2.md)). A text that a
   reviewer proposes is checked against the original like any other.
2. **The reviewer pool has two computations in the code, and no counts.** They
   differ in the account field counted, in the events left out and in the month
   an event is counted in, and the load ratio also in how the baseline is
   averaged. The README maps §IV-C to both. At the head of the repository no
   file says which gives the printed 3.1×, 1.5× and 2.0×; a check file in the
   first commit, removed twelve minutes later, lists those three values under
   the names of the first.
3. **Rules in the two periods.** One function computes every month. The flags
   for automated accounts and templated events are inputs; the code cannot show
   how they were made.
4. **Counts and periods.** No number of reviewers is given for any month, in
   v4 or in the code. The ratio is given for one pair of periods; the code
   computes the monthly numbers from January 2024 and records only the ratios.
   No dated plan was found.
5. **Figure 2.** By the code its series counts any AI-attribution label, on the
   estimation sample, where v4 names the one label `created-by-ai`. The share
   with that label is printed for the whole window (30.2%) and not for its end.
6. **Outside the load ratio.** The coverage shares are on the estimation
   sample, and the volume and the pool company-wide. Figure 11 comes from
   regressions of its own, on another sample and another timing variable than
   Table VI. The comment outcome of Table I uses a column that, by the code's
   comment, includes automated comments. Where review timing starts in Tables
   IV and VI is not settled by the code. The printed 0.3 points is a coefficient
   of a stacked model, not 5.3 − 4.8. The 44.3 and the 43.4 pull requests per
   developer come from different computations; read off Figure 4 at 600 dpi,
   the last point of the plotted line stands at about 43.4.

## What changed

- **The brief** (`evidence/primary/2026-he-enterprise-2x-mandate.md`):
  - front matter: `last_verified = "2026-12-27"`, `verification_id =
    "issue-236-2026-12-27-p-2026-12-code-reading-review"`;
  - a new *Final verification proposal* section; the section of 2026-12-25 is
    retitled as history, with a note that its review was filed `Confirmed` for
    head `cfbd738` and that PR #234 merged;
  - *Citation, version and access*: the code copy, the version check of
    2026-12-27, the figures read as images;
  - findings: the corrected bullet of *Review load per reviewer*, with a dated
    note that quotes the wrong words; a new heading *Share of AI-labelled PRs*
    with the caption of Figure 2 and the paper's sentences on the label;
    pointers under throughput, median size, coverage, Figure 11 and Table I;
  - the new section on the code (nine headings);
  - *Derived calculations*: two notes; *Hypothesis cards*: a dated note and a
    table that says where the brief records what rule 5 names for each
    measurement rival; *Source strength*: two items reworded, no mark changed;
    *What the source does not establish* and *Limitations*: reworded and
    extended; *Repository locations using the source*: a table of uses for this
    change; *Repository integration audit* and *Independent review*: a bullet
    each.
- **The registry row**: one sentence of its summary now says that the pull
  requests are the company's and that the coverage shares are those of the
  estimation sample; `Last verified` 2026-12-27.
- **The HUM-3 card**: a dated paragraph on the code; dated sentences in the
  premise text (one parenthesis), where the occurrence part is introduced (the
  indicator), and in three bullets of the occurrence part; *Next*. Its
  `next_action` follows.
- **The gap map** (`research/hypotheses/register.md`): the paragraph on the
  HUM-3 occurrence part no longer says that the code has not been opened; the
  route is now the monthly counts, which only the authors hold, or a second
  setting.
- The register is rebuilt from these files.

## What did not change, and why

- **No matrix row, direction, reason, strength or verdict.** The row of
  P-2026-12 in the HUM-3 occurrence part stays `Consistent`
  (`definition-change, sample-change, denominator-undefined,
  selective-reporting`) / `Weak`, and the part stays `Open`. Whether what the
  brief now records removes any of the four reasons is a labelling question.
  Under version 3 of the rules every row of the four HUM-3 matrices is labelled
  again by two labellers on models that did not write the rows (step 4 of
  #236); the author of the brief text does not decide it here.
- **No checklist mark.** *Measurement validity* and *Transparency* are reworded
  and stay `Minor concern`. The measurement item now names four points from the
  code and says which kinds of row would need a stricter mark. The rubric gives
  one measurement mark for a source and no threshold between `Minor` and
  `Major`. Under the strictest alternative, `Major concern` for the whole
  source, no derived strength in the register would change: ten of the eleven
  rows that cite the source are `Weak` already, and the REV-1 review-process row
  (`Supports` / `Moderate`; observational with controls, no major concern) would
  have one major concern, with which derivation rule 2 still gives `Moderate`.
  The reviewer is asked to judge the mark.
- **No merged record.** The pre-registration record of the HUM-3 occurrence
  part repeats the wrong sentence and says that the code was not opened. One
  labeller's report in the labelling record gives the numerator's frame among
  the grounds for `sample-change` and in a note, and both raters' reports in
  the rating record did not take the series as a complete count of the firm for
  that reason. Independent review 1 of the occurrence part resolved the four
  reasons on the ground that the brief recorded no evidence that removes any of
  them, and both raters gave `Weak` because the source does not define the
  denominator, so neither the reasons nor the strength rest on the wrong
  sentence. The pre-registration record is corrected by a dated entry in step 4
  of #236, where the row is labelled and rated again.
- **`REFERENCES.md`, the primary index line, the P-2026-20 brief, the COD and
  REV cards, the system model**: read again; nothing in them rests on the
  corrected sentence, on the label behind Figure 2 or on the comment counts of
  this source. The REV card already says "organization-wide PR volume 3.1×".

## Why Flow D, and why in one pull request

- The source is unchanged: v4 is still the latest version. What changed is the
  brief, on which repository text relies. `governance/status-model.md` treats a
  correction of a finding in a brief as Flow D.
- Evidence review stays `Reviewed brief`. One sentence was wrong; it is
  corrected in this change, and the corrected and added text is what the
  independent review of this change reads against v4 and the code. The
  alternative, `Needs re-review`, is put to the reviewer.
- The reset that Flow D asks for and the new verification are in one pull
  request, by the same-PR final verification path: the head under review carries
  the proposed `Verified` and `Last verified` 2026-12-27 in the registry and in
  the brief, with a new `verification_id`. The proposal stands only if the
  review of that head is `Confirmed` on 2026-12-27 (UTC) and the pull request
  merges as a merge commit. With another outcome or date, a new commit changes
  the head and the review is repeated.
- After a `Confirmed` review only one record-only commit follows: the review
  record, the work record's `independent_review` and the RI rebuild.

## Integration audit trace (2026-12-27, final tree)

Search for `P-2026-12`, `He et al.`, `2607.01904` and `2x-mandate` over the
tracked text files:

| Location | Kind | Result |
| --- | --- | --- |
| `evidence/SOURCES.md` | registry row | summary sentence made exact (company's pull requests; coverage shares of the estimation sample); state date changed here |
| `evidence/primary/README.md` | index line | agrees with the brief; unchanged |
| `REFERENCES.md` | bibliography entry | agrees with the brief; unchanged |
| HUM-3 occurrence matrix | one row | rests on the load ratio; unchanged, labelled again in step 4 |
| HUM-3 premise, mechanism and remedy matrices | three rows | basis unchanged; unchanged |
| COD-1 (two rows), COD-2, REV-1 (two rows), REV-2 (two rows) matrices | seven rows | basis unchanged; unchanged. For REV-1's review-process row see the brief's table of uses |
| `research/hypotheses/HUM-3/card.md` and the generated register | prose | handoff table and premise text agree with the corrected numerator; dated additions made here |
| `research/hypotheses/register.md` | gap-map paragraph | reworded here |
| `research/hypotheses/nodes/COD.md`, `REV.md`; system model | prose | true of v4 and of the code where it applies; unchanged |
| `evidence/primary/2026-agarwal-spec-driven-development-practice.md` | dependence note | shared authorship; unchanged |
| `governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md`, `…-labelling.md`, `…-strength-rating.md` | merged records | carry the wrong sentence or reason from it; not changed (see above) |
| `CHANGELOG.md`, `governance/memory.md` | dated history | new entries added |
| Other records under `governance/` | merged records | unchanged |

No README, map, protocol or report chapter names the source. Protocol outcome:
no protocol change.

## Checks made by the author

- **Quotes and numbers.** `tools/claim_check.py` on the changed brief against
  the v4 text alone: quotes 81 found and 43 not found; numbers 517 found and 9
  not found. The 43 are the 28 quotations from the code and the 15 quotations
  from v3 in the differences section (the same 15 as before the change); the 9
  are the 8 values of v3 in that section (the same 8 as before) and one value
  from the removed check file. Before the change: quotes 65 and 15, numbers 412
  and 8. Every quotation that the brief attributes to v4 is found in the v4
  text.
- **Quotes from the code.** The same tool against one text made of the v4 text,
  the 14 files of the head, the three files that exist only in the first commit
  and the three commit messages (285,941 bytes; SHA-256
  `2cddb0abf79469e52b349be2ed80bd71d2e12b65bd7e125d4376b6ea7c4c1e9b`): quotes
  109 found and 15 not found (the v3 quotations); numbers 518 found and 8 not
  found (seven v3 values, and the 2.3 of the removed check file, which the tool
  does not find in the comma-separated row `rq1.stayers_ratio,2.3,0.05`; read by
  eye there and in v3). This text is not an original; it exists so that the
  tool can find a quotation in the code.
- **Locators.** The brief has 91 distinct locators of the form file and lines.
  A script printed the lines of each at commit `eb565755`; all are in range,
  and each was read beside the sentence that cites it.
- **Rule 5.** The nine quotations of rule 5 in the brief's table were compared
  with `governance/hypothesis-evaluation.md` by script; all are exact.
- **Counts.** Eleven matrix rows cite the source (HUM-3 four, COD three, REV
  four), counted by script in the built register.
- **Figures.** Pages 4 and 6 of the v4 PDF were rendered at 600 dpi. Marker
  positions were measured in pixels against the axis ticks and values taken by
  linear interpolation. Checks against printed labels: the last point of Figure
  2 measures 91.1% (printed 91%); the gray area of Figure 4 gives about 19.0
  thousand against a baseline mean of about 6.1 thousand, a ratio of 3.1
  (printed 3.1×); the baseline mean of the per-developer line measures 21.1
  (printed 21.2), and its last point about 43.4. Values read off figures are
  approximate and marked as such in the brief.
- **Repository checks.** `python3 -m tools.repository_validator`;
  `python3 -m tools.evidence_state_check`; register build and check; RI `build`
  and `verify`; the unit tests; the Repository Gate against `origin/main`.
  Results are in the pull request. Until the work record says `Confirmed`, the
  gate is expected to fail on that one point.

## Decisions of the author, for the reviewer

1. Same-PR final verification, with `Reviewed brief` kept (above).
2. No checklist mark changed (above).
3. The findings are written by measurement question and name no reason code.
   Reason codes, labels and strengths appear only in *Hypothesis cards this
   source bears on* and *Repository locations using the source* (and in one
   history section), which is where the list of passages for the labellers'
   copies of step 4 will have to look.
4. A file that the authors removed is cited, as history and with its status,
   because it is the only place that ties the printed numbers to one of the
   two computations.
5. Statements marked *Repository reading* are the author's inferences from the
   code, not statements of the authors: the plotted share as an upper limit on
   the `created-by-ai` share, and the shorter time that pull requests of late
   April 2026 had to collect review events.
6. Against the report in the issue, the change differs in one point: the
   report said that the source "is reset to `Needs re-verification` and
   verified again after independent review". The reset and the verification are
   in one pull request here, by the path named above.

## For the maintainer to weigh

None of these blocks the pull request.

1. The brief records more than the approved step names: the frames of the
   series, the three discrepancies, the comment counts, the start of review
   timing and the reading of Figure 4. Each is a finding of the same reading
   and is in the brief with locators.
2. The question on the open decision card, whether to draft a request to the
   authors for the monthly counts. By rule 5 the evidence has to be in the
   registered source or its published supplement or code, so a private reply
   would not count; a published file would.
3. REV-1: for the owner of that card, the review-lead result of Table IV
   (+0.181) rests on timing columns whose start the code does not settle; the
   total cycle time (+0.202) does not depend on it.
4. Steps 3 and 4 of #236 follow: the split of the HUM-3 remedy part, as its own
   proposal; a dated entry in each of the two HUM-3 pre-registration records;
   the script for the labellers' copies; the four HUM-3 matrices labelled again
   in full.
