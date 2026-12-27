# Issue #236, step 2: the authors' code for P-2026-12 read (Flow D) — implementation record

Date: 2026-12-27. Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236)
(*Work after the pilot*, step 2). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-236-p-2026-12-code`, from `main` at `749f833`.
Primary flow: Flow D for P-2026-12, with
[same-PR final verification](../status-model.md#same-pr-final-verification).

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`). It is not
an independent review. The outcome of each independent review of this change
is in its own record under `governance/reviews/`; this record names the
outcomes of reviews 1 and 2 only to say how their corrections were applied,
and it holds the maintainer's decision under the round limit.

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
  `research/hypotheses/register.md`; after review 1, one sentence of
  `research/hypotheses/nodes/REV.md`; the built register; `CHANGELOG.md`;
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
  `R/`. The two earlier commits were read as differences, with two files that
  exist only in the first commit, `expected/paper_values.csv` and
  `R/check_paper.R`, and that commit's `README.md`.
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
   the names of the first. On another row, 44.3 pull requests per developer,
   the file's name does not fit the code and Figure 4 (point 6), so a name in
   it is not proof of which computation gave a printed value. v4 prints a rule
   for which review events are automated (§III-B, p. 4). The first computation
   leaves out both kinds of event that the rule names and the second only one,
   and v4 does not say that the pool was counted by that rule (added after
   review 2).
3. **Rules in the two periods.** In each computation the same statements
   compute every month. The flags for automated accounts and templated events
   are inputs; the code cannot show how they were made.
4. **Counts and periods.** No number of reviewers is given for any month, in
   v4 or in the code. The ratio is given for one pair of periods; the code
   computes the monthly numbers from January 2024 and records only the ratios.
   No dated plan was found.
5. **Figure 2.** By the code its series counts any AI-attribution label, on the
   estimation sample, where v4 names the one label `created-by-ai`. The paper's
   about 90% for that label is, by the code, the broader series; for the label
   alone it prints the whole-window share (30.2%).
6. **Outside the load ratio.** The coverage shares are on the estimation
   sample, and the volume and the pool company-wide. Figure 11 comes from
   regressions of its own, on another sample and another timing variable than
   Table VI. The comment outcome of Table I uses a column that, by the code's
   comment, includes automated comments. Where review timing starts in Tables
   IV and VI is not settled by the code. The printed 0.3 points is a coefficient
   of a stacked model, not 5.3 − 4.8. For the 44.3 and the 43.4 pull requests
   per developer the code holds three computations on the estimation sample
   and does not show which gave 44.3: the removed check file puts 44.3 under a
   name whose computation should give nearly the same April value as the one
   behind 43.4, and, read off Figure 4 at 600 dpi, the last point of the line
   drawn from it stands at about 43.4.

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
  indicator), and in three bullets of the occurrence part; a dated parenthesis
  in the bullet on strength (after review 1); *Next*. Its `next_action`
  follows.
- **The gap map** (`research/hypotheses/register.md`): the paragraph on the
  HUM-3 occurrence part no longer says that the code has not been opened; the
  route is now the monthly counts, which are not published, or a second
  setting.
- **The REV card** (`research/hypotheses/nodes/REV.md`), after review 1: one
  sentence now names the frames of the load and coverage figures.
- The register is rebuilt from these files.
- **After review 2**: the brief; the HUM-3 card (the parenthesis in the
  premise text; the dated sentence in the bullet on the row with the measure;
  one bullet and the last paragraph of the dated paragraph on the code;
  *Next*) and its `next_action`; `CHANGELOG.md`;
  in `governance/memory.md`, the entry of this change and one line under
  *Decisions*; the work record. See *Independent review 2, the maintainer's
  decision and the corrections*.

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
  The reviewer is asked to judge the mark. After review 2 the item no longer
  says that rows using the load ratio keep the mark: that is left open (item 5
  of *For the maintainer to weigh*).
- **No merged record.** The pre-registration record of the HUM-3 occurrence
  part repeats the wrong sentence and says that the code was not opened. One
  labeller's report in the labelling record gives the numerator's frame among
  the grounds for `sample-change` and in a note, and both raters' reports in
  the rating record did not take the series as a complete count of the firm for
  that reason. Independent review 1 of the occurrence part resolved the four
  reasons on the ground that the brief recorded no evidence that removes any of
  them, and both raters gave `Weak` because the source does not define the
  denominator, so neither the reasons nor the strength rest on the wrong
  sentence. The second corrected sentence, found by review 2, is another
  matter. The pre-registration record repeats it as the brief had it from
  2026-12-25 (no rule for counting reviewers found in v4 beyond the words
  "developers acting as reviewers"); both labellers gave it as the ground for
  `denominator-undefined`, both raters as the ground for `Weak`, and review 1
  of the occurrence part quoted it. The corrected sentence still says that v4
  gives no rule for the pool, and adds v4's rule on which review events are
  automated. The author did not change the row on that account: what the
  addition means for the reason and for the strength is for the labellers and
  raters of step 4. The pre-registration record is corrected by a dated entry
  in step 4 of #236, where the row is labelled and rated again.
- **`REFERENCES.md`, the primary index line, the P-2026-20 brief, the COD and
  REV cards, the system model**: read again; nothing in them rests on the
  corrected sentence, on the label behind Figure 2 or on the comment counts of
  this source. The REV card already says "organization-wide PR volume 3.1×".
  After review 1 the sentence that follows it, which called the load and
  coverage figures "organization-level series", names the two frames. The
  card's phrases on the "organisation-level" cycle time follow v4's heading for
  that series and are left, as is its dated account of the rating of
  2026-12-20, which names the result as the rating record does (the brief's
  table of uses has a row for each).

## Why Flow D, and why in one pull request

- The source is unchanged: v4 is still the latest version. What changed is the
  brief, on which repository text relies. `governance/status-model.md` treats a
  correction of a finding in a brief as Flow D.
- Evidence review stays `Reviewed brief`. One sentence was wrong, and review 2
  found a second (how reviewers were counted: it left out a rule that v4
  prints). Both are corrected in this change, and the corrected and added text
  is what the independent review of this change reads against v4 and the code.
  The alternative, `Needs re-review`, is put to the reviewer.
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
| `research/hypotheses/nodes/COD.md`, `REV.md`; system model | prose | one sentence of `REV.md` now names the frames of the load and coverage figures (review 1, point 12); the rest is true of v4 and of the code where it applies and is unchanged |
| `evidence/primary/2026-agarwal-spec-driven-development-practice.md` | dependence note | shared authorship; unchanged |
| `governance/reviews/issue-236-2026-12-26-hum3-occurrence-preregistration.md`, `…-labelling.md`, `…-strength-rating.md` | merged records | carry the wrong sentence on the numerator or reason from it, and the sentence on the counting rule as it read before this change; not changed (see above) |
| `CHANGELOG.md`, `governance/memory.md` | dated history | new entries added |
| Other records under `governance/` | merged records | unchanged |

No README, map, protocol or report chapter names the source. Protocol outcome:
no protocol change.

## Checks made by the author

- **Quotes and numbers.** `tools/claim_check.py` on the changed brief against
  the v4 text alone, after the corrections that followed review 2: quotes 90
  found and 46 not found; numbers 548 found and 9 not found. The 46 are the 31
  quotations from the code and the 15 quotations from v3 in the differences
  section (the same 15 as before the change); the 9 are the 8 values of v3 in
  that section (the same 8 as before) and one value from the removed check
  file. At the head that review 2 read: quotes 82 and 44, numbers 531 and 9.
  At the head that review 1 read: quotes 81 and 43, numbers 517 and 9. Before
  the change: quotes 65 and 15, numbers 412 and 8. Every quotation that the
  brief attributes to v4 is found in the v4 text.
- **Quotes from the code.** The same tool against one text made of the v4 text,
  the 14 files of the head, three files of the first commit (the two that exist
  only there and its `README.md`) and the three commit messages (285,941 bytes;
  SHA-256 `2cddb0abf79469e52b349be2ed80bd71d2e12b65bd7e125d4376b6ea7c4c1e9b`):
  quotes 121 found and 15 not found (the v3 quotations); numbers 549 found and
  8 not found (seven v3 values, and the 2.3 of the removed check file, which
  the tool does not find in the comma-separated row
  `rq1.stayers_ratio,2.3,0.05`; read by eye there and in v3). At the head that
  review 2 read: quotes 111 and 15, numbers 532 and 8. At the head that review
  1 read: quotes 109 and 15, numbers 518 and 8. This text is not an original;
  it exists so that the tool can find a quotation in the code.
- **Locators.** The brief has 114 distinct locators of the form file and lines
  (110 at the head that review 2 read, 91 at the head that review 1 read). A
  script printed the lines of each at
  commit `eb565755`; all are in range, and each was read beside the sentence
  that cites it.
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

## Independent review 1 and the corrections (2026-12-27)

Review 1 (`claude-sonnet-5-6`, clean session, head `d6dc310`;
[report](issue-236-2026-12-27-p-2026-12-code-reading-review-1.md), filed as
returned) gave `Corrections required`: four material points and twelve
non-material ones. It confirmed the corrected sentence and found no matrix row,
label, strength or mark wrong.

Each point was checked against v4 and the code before it was applied, and so
was every sentence the reviewer proposed. All sixteen were applied. The table
says where, and how the applied text differs from the reviewer's words.

| Point | Applied in | Difference from the reviewer's words |
| --- | --- | --- |
| M1: properties of the first computation stated for both | Brief, *Rules in the two periods* and *Counts and units*; `CHANGELOG.md`; finding 3 above | One clause added: the flag for templated events is an input of the first computation only; the second does not use it (`R/03_rq3.R:40`, `R/data_layer.R:76-77`) |
| M2: the card's lead on rules in the two periods | HUM-3 card | None |
| M3: the share with the `created-by-ai` label at the end | Brief (three places); HUM-3 card (two); `CHANGELOG.md`; `governance/memory.md`; finding 5 above | In the *Repository reading* on Figure 2 the upper limit is also stated on a condition: that the figure was drawn as the published code draws it |
| M4: 44.3 against 43.4, and the check file | Brief: the throughput bullet, the bullet on 44.3 against 43.4, a new bullet under *Which computation gives the printed numbers*, the limitations bullet; a clause in the HUM-3 card and in `CHANGELOG.md`; findings 2 and 6 above | Five, below the table |
| 1: the registry summary was not "corrected" | `CHANGELOG.md`; work record (`primary_flow`, `changelog.reason`) | "names both frames" in place of "the frame of each figure": the summary holds other figures |
| 2: differences from the report | Decision 6 and *For the maintainer to weigh*, item 1 | The list also holds the points added after review 1 |
| 3: two files exist only in the first commit | *What was read* and *Checks made by the author* | None |
| 4: Figure 9 takes the mean | Brief, *Periods, baselines and measures reported* | Locator `R/04_figures.R:500-502` added |
| 5: one series "in Figure 4" | Brief, *Research question, design and population* | Two bullets added under *Frames of the other series*: the token spend of Figure 13, which the reviewer named, and the 90th-percentile cycle time of Figure 12, read for point 12 |
| 6: two items missing between the paper and its code | Brief, *Limitations, conflicts and external validity* | Placed inside the list, beside the items they extend |
| 7: "the size of the reviewer pool" | Brief, *Source strength*, measurement item | None when applied. After review 2 the reviewer's second sentence, that rows using the load ratio keep the mark, was replaced (M2 of review 2, below) |
| 8: "which only the authors hold" | Gap map; *What changed* above | None |
| 9: the rule proposal before HUM-3 is labelled again | HUM-3 card (*Next*), `state.toml`, `governance/memory.md`; item 4 below | None |
| 10: the denominator judgment predates the code reading | HUM-3 card, bullet on strength | None |
| 11: an inference before its marker | Brief, *Rules in the two periods* | None |
| 12: "organization-level" for the coverage figures | `research/hypotheses/nodes/REV.md`, register rebuilt; the brief's table of uses and audit bullet; trace above | The reviewer's words. Five more phrases were read and left, each with a row in the brief's table of uses |

**M4, the five differences.**

1. The reviewer's sentence said that the check file's row for 44.3 "names the
   frame of the first computation". The row's name is recorded beside the three
   names of the first computation, but from the estimation-sample frame, where
   the first computation uses the company-wide one (`R/figure_data.R:176`,
   `R/figure_data.R:180-184`). The brief says that.
2. The three computations of the mean are lettered (a) to (c): "the first" and
   "the third" could be read as computations of the reviewer pool.
3. "They should agree" is written for April 2026 and as "nearly the same
   value", with two edge cases: the inclusion rule, which the reviewer named,
   and Table XII's restriction to developer-months with an activity event in
   the month (`R/05_supplement.R:132-133`), found on checking. The statement
   was also checked at the first commit, to which the check file belongs: the
   lines are the same there.
4. The addition under *Which computation gives the printed numbers* is a bullet
   of its own. The HUM-3 card and `CHANGELOG.md` gained a clause that the
   reviewer did not ask for, so that neither states the tie to the first
   computation more firmly than the brief does.
5. A phrase followed: in the brief's *Added* bullet and in `CHANGELOG.md`,
   "where three discrepancies inside the paper can come from" became "what the
   code shows about three discrepancies inside the paper", because for the
   first of them the code no longer shows a source (listed after review 2,
   point 5).

**Point 12, the phrases left.** `nodes/REV.md` has "organization-level" or
"organisation-level" in four more places and the system model in one. Three in
the card and the one in the system model name the 90th-percentile cycle time,
which v4 itself heads "Organization-Level Latency"; by the caption of Figure 12
and by the code that series is on the estimation sample, and the brief now says
so. The fifth is in a dated account of the strength rating of 2026-12-20 and
names the result as the merged rating record does. The HUM-3 card's handoff
table calls the volume series organisation-level, which agrees with the
corrected numerator.

**Not changed after review 1.** No matrix row, direction, reason, strength,
checklist mark, state or date.

The corrections change the head, so the proposal of `Verified` needs a
`Confirmed` review of the new head on 2026-12-27 (UTC). That outcome is in its
own record.

## Independent review 2, the maintainer's decision and the corrections (2026-12-27)

Review 2 (`claude-opus-5-6`, clean session, head `1f04653`;
[report](issue-236-2026-12-27-p-2026-12-code-reading-review-2.md), filed as
returned) gave `Corrections required`: two material points and five
non-material ones. It found all sixteen corrections of review 1 applied, and
no matrix row, label, strength, mark, state or date changed by them.

**The round limit.** This was the second `Corrections required` on the change,
so the author did not start a third round alone
([rule](../independent-review.md)). The findings and both positions went to the
maintainer on a decision card of 2026-12-27 (13:49 UTC), "Decide what follows
the second review that asked for corrections", with a link to the filed report
and three options: "Correct, then a short review", "Accept with a recorded
limit" and "Stop the change". The card listed what would be corrected: the
paper's rule on which review events count as automated, added to the brief
with the statements that depend on it; the sentence that fixed a mark for the
load ratio, replaced; and five small wording fixes. While the card was open
the author drafted the corrections and the task text for a repeat review in a
scratch copy outside the branch; the branch was not changed and no review was
started before the decision.

- *The reviewer's position.* Correct: the edits are short and change no label,
  row or state, and the new head then needs a repeat review. On M2 the report
  leaves one question to the maintainer: whether the load ratio keeps `Minor
  concern` on measurement now, or that is settled before step 4.
- *The author's position.* Both material points and the five others are right;
  each was checked against v4 and the code. Correct them, leave the mark for
  the load ratio open until the row is rated again, and have the corrections
  reviewed once more on a model other than the author's.
- *The maintainer's decision.* Given in words, not by a tap on the card. At
  14:44 UTC the maintainer wrote that this evidence is to be registered in the
  way the repository's rules allow ("Але цей доказ як ми можемо за правилами
  репо так зареєструйте"). The author answered that it recommended the card's
  first option: the corrections, one more short review, and the source
  `Verified` again. At 14:45 UTC the maintainer wrote "Так роби" ("Yes, do
  it"). The author then closed the card on its first option, "Correct, then a
  short review", as its note of that answer (14:46 UTC). By the text of that
  option the open question on the measurement mark returns to the maintainer
  later.

Each point was checked against v4 and the code before it was applied, and so
was every sentence the reviewer proposed. All seven were applied. The table
says where, and how the applied text differs from the reviewer's words.

| Point | Applied in | Difference from the reviewer's words |
| --- | --- | --- |
| M1: v4's rule for automated review events was missing | Brief: *Review load per reviewer* (the bullet on how reviewers were counted); *Which computation gives the printed numbers* (one bullet reworded, one added); *Rules in the two periods*; *What the source does not establish*; *Limitations* (between the paper and its code). HUM-3 card. `CHANGELOG.md`. Finding 2 and decision 4 here | Eight, below the table |
| M2: a sentence fixed the measurement mark for the load ratio | Brief, *Source strength*, measurement item; item 5 below; the row for point 7 in the table of review 1 | None in the brief. The plan now names the open question, which the reviewer did not ask for: the HUM-3 card's *Next*, its `next_action`, the memory entry and item 4 below |
| 1: no other value printed for the label | Brief, *Share of AI-labelled PRs* | Reworded: "The only other values that v4 prints for the share of AI-authored PRs are those of Figure 2 (above), and by the code that series counts more than this label". The reviewer's "certain to be for this label alone" would say more of the 30.2% than a code that is a simplified rendering can show |
| 2: what the timing of Figure 11 leaves out | Brief, *Limitations* | None |
| 3: three computations on the estimation sample | Brief (the bullet on 44.3 against 43.4, re-wrapped; the limitations bullet); finding 6 here | None |
| 4: the page of Figure 13 | Brief, *Frames of the other series* | None |
| 5: a changed phrase was not listed | The differences under M4 of review 1, now five | None |

**M1, the eight differences.**

1. Under the bullet on how reviewers were counted, a dated note quotes the
   words that the bullet had from 2026-12-25, as the note on the numerator
   does: "No rule was found in v4 beyond the words", and so on. The reviewer
   quoted the bullet as this change had first reworded it ("v4 gives no rule
   beyond the words"); the note gives both wordings. The pre-registration,
   labelling and rating records of the occurrence part were written from the
   words of 2026-12-25.
2. The added bullet says that v4's rule "marks as automated" the two kinds of
   event, where the reviewer wrote "leaves out": v4 states a marking, and
   what a count leaves out is in the code. The bullet cites
   `R/figure_data.R:48` beside `R/figure_data.R:40-41`. Its conclusion begins
   "So v4's rule fits the first computation better", where the reviewer wrote
   "This fits". After the conclusion it adds what the header of
   `R/figure_data.R` says of its review series (`R/figure_data.R:3-11`), a
   test of the account and a test of the event, and that the header does not
   name the series of the reviewer pool.
3. In *Rules in the two periods*, two sentences stand beside the reviewer's.
   One, before it, quotes Supplement B (p. 14) on the signals by which reviewer
   accounts were flagged and on its example of a borderline case. One, after
   it, gives v4's two figures for the size of the automated part (bots, about
   38% of review rows, p. 3; review-bot comments, about half of all comment
   events, p. 4). Both passages of v4 bear on the flags and were not in the
   brief.
4. In the limitations bullet the reviewer's clause on Table IV is joined to
   the clause that was there, so that the counts of Table IV are named once.
5. A second sentence of the brief is now corrected, so the texts that said
   "one sentence" follow: the brief's *Final verification proposal* (the
   bullets *Corrected* and *States*) and its audit bullet, the title and one
   bullet of the `CHANGELOG.md` entry, the memory entry, the work record
   (`title`, `primary_flow`, `changelog.reason`) and *Why Flow D* above. Where
   these texts say what the second sentence was, they give it as it stood on
   `main`: that no rule was found.
6. Three more places of the brief follow, which the reviewer did not name.
   The measurement item of *Source strength* said that v4 gives no rule for
   counting reviewers, and the note of 2026-12-27 under the table of judgments
   for HUM-3 said that "the pool rule is not stated" holds for v4; each now
   has a clause on the rule for automated review events, and the mark of the
   item is not changed. The row for the occurrence part in the table of uses
   now lists that rule among what the brief records.
7. In the HUM-3 card, beyond the sentence that the reviewer gave: the dated
   parenthesis in the premise text, on what the brief records of the reviewer
   pool, now names the paper's rule; the dated sentence in the bullet on the
   row with the measure now says that the brief quotes that rule and had left
   it out when the row was labelled; and the last paragraph on the code now
   counts three statements of the pre-registration record that wait for step
   4, and says which earlier judgments gave the second sentence as their
   ground.
8. This record says the same under *What did not change, and why* (the bullet
   on merged records) and in item 7 of *For the maintainer to weigh*; the
   memory entry says it in one clause.

**M2, what is left open.** The brief's measurement mark is one mark for the
source: the rubric gives a class or a mark per named result for design,
confounding and precision (`governance/hypothesis-evaluation.md`, *Several
results*), not for measurement, and rule 6 of *Occurrence parts* takes the
marks from the brief's checklist. How a rater is to read the brief's notes on
rows that "would need a stricter mark" is therefore a question about the
rules as much as about this brief. It goes to the maintainer with the short
rule proposal that precedes step 4 (items 4 and 5 below).

**Not changed after review 2.** No matrix row, direction, reason, strength,
checklist mark, state or date.

The corrections change the head, so the proposal of `Verified` needs a
`Confirmed` review of the new head, on the date that the head carries as
`Last verified`. That outcome is in its own record.

## Decisions of the author, for the reviewer

1. Same-PR final verification, with `Reviewed brief` kept (above).
2. No checklist mark changed (above).
3. The findings are written by measurement question and name no reason code.
   Reason codes, labels and strengths appear only in *Hypothesis cards this
   source bears on* and *Repository locations using the source* (and in one
   history section), which is where the list of passages for the labellers'
   copies of step 4 will have to look.
4. A file that the authors removed is cited, as history and with its status,
   because it is the only place that sets the printed numbers beside the
   names of one of the two computations. v4's rule for automated review events
   (p. 4) fits the first computation and is not stated for the pool (added
   after review 2).
5. Statements marked *Repository reading* are the author's inferences from the
   code, not statements of the authors: the plotted share as an upper limit on
   the `created-by-ai` share, and the shorter time that pull requests of late
   April 2026 had to collect review events. After review 1 the first is stated
   on the condition that the figure was drawn as the published code draws it,
   and the second for the first computation only.
6. Against the report in the issue, the change differs in these points:
   - the report said that the source "is reset to `Needs re-verification` and
     verified again after independent review"; the reset and the verification
     are in one pull request here, by the path named above;
   - the report proposed to record its table by rival in the brief; the brief
     records the findings by measurement question, and a table in *Hypothesis
     cards this source bears on* points from each rival of rule 5 to the
     headings (decision 3);
   - the registry summary is edited, where the report said only that the
     registry row does not rest on the corrected sentence;
   - the brief records what the code shows on the comment outcomes of Tables I
     and IV and on 44.3 against 43.4 pull requests per developer, which the
     report did not name;
   - the card's *Next* and its `next_action` are edited, where the report named
     the card's occurrence text and one sentence of its premise text;
   - after review 1: one sentence of the REV card is edited, where the report
     said that the REV card does not rest on the corrected sentence; and the
     brief gives the frames of two more series (Figures 12 and 13);
   - after review 2: the brief corrects a second sentence (how reviewers were
     counted) and quotes v4's rule for automated review events, Supplement B
     on the flagging of reviewer accounts, v4's two figures for the size of
     the automated part and a header comment of `R/figure_data.R`, none of
     which the report named.

## For the maintainer to weigh

None of these blocks the pull request.

1. The change does more than the approved step names. The brief records the
   frames of the series, the three discrepancies, the comment counts, the start
   of review timing and the reading of Figure 4; each is a finding of the same
   reading and is in the brief with locators. Outside the brief, the registry
   summary names two frames, one sentence of the REV card does, and the HUM-3
   card's *Next* and `next_action` are brought up to date (decision 6).
2. A request to the authors for the monthly counts: decided, none is made. By
   rule 5 the evidence has to be in the registered source or its published
   supplement or code, so a private reply would not count; a published file
   would. The question was on a decision card. On 2026-12-27 the maintainer
   answered it in words (14:39 to 14:44 UTC): this one study is taken with
   limited trust, and no request is made ("Не треба."). The maintainer's
   direction on the systemic claim, from the same message, is in
   `governance/memory.md` (*Decisions*).
3. REV-1: for the owner of that card, the review-lead result of Table IV
   (+0.181) rests on timing columns whose start the code does not settle; the
   total cycle time (+0.202) does not depend on it.
4. Steps 3 and 4 of #236 follow: the split of the HUM-3 remedy part, as its own
   proposal; the short rule proposal on points M1 to M3 of review 1 of version
   3, with the open question of the measurement mark for the load ratio (item
   5); a dated entry in each of the two HUM-3 pre-registration records; the
   script for the labellers' copies; the four HUM-3 matrices labelled again in
   full.
5. From review 1 of this change: step 4 may rate the strength of the occurrence
   row again. Rule 6 of *Occurrence parts* turns on whether the source defines
   the denominator, the code holds two counting rules for it, and both raters
   named `Moderate` as the alternative. Nothing is rated here. From review 2:
   the measurement mark matters there too: the load series already has one
   major concern (precision), and rule 6 allows at most one for `Moderate`.
   The mark for the load ratio is therefore to be settled before the rating.
6. Every author, labeller, rater and reviewer of this change is a Claude model.
   No model outside the family checked it.
7. From the author's audit after review 2: the sentence on how reviewers were
   counted, as it read before this change, is the ground that both labellers
   of 2026-12-26 gave for `denominator-undefined` and both raters for `Weak`
   (*What did not change, and why*). The row is not changed here. Step 4
   labels and rates it again from the corrected brief.
