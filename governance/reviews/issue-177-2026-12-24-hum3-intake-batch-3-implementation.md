# Issue #177, HUM-3 intake batch 3 (remedy) — Flow A implementation record

Date: 2026-12-24. Owning issue: [#177](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/177)
(AC-6). Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-177-hum3-intake-batch-3`, from `origin/main` `8b861aa`. Input: the
[HUM-3 Candidate Register](issue-177-2026-12-21-hum3-candidates.json) and its
[discovery report](issue-177-2026-12-21-hum3-discovery-report.md). Model: the
[batch 2 implementation record](issue-177-2026-12-21-hum3-intake-batch-2-implementation.md).

This is the author's record. It was first written before independent review;
sections on corrections are added after each review. It does not state that
anything is verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #177 (HUM-3), AC-6; #143.
- Roles: `source-reviewer` (four sessions on the role's model, opus, one per
  source; each reported `claude-opus-5-6` in its final message and names it in
  its brief) wrote the briefs from the originals; the calling session
  (`claude-fable-5-2`, working as `hypothesis-steward` for #177) registered
  the sources, wrote the shared files and this record, repeated the
  quotes-and-numbers check, recomputed the PDF hashes and checked by script
  that each number in the registry and index sentences occurs in the brief.
  The independent review is by a model that authored neither part.
- Maintainer approval: on 2026-12-21 the maintainer left the order of intake
  to the calling session (batch 1 record); on 2026-12-24 the maintainer merged
  batch 2 (PR #223, "Готово").
- Selected primary flow: **Flow A — Add source**, for four objects.
- Files in scope: four new briefs under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; `governance/memory.md`; this record; the review records; the
  work record; RI output.
- Source IDs in scope: P-2026-39, P-2026-40, P-2026-41, P-2026-42.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model in clean sessions.
- Substantive-change discussion potentially required: not in this change.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
strength ratings for matrix rows, protocols and maps. No matrix row is written.

## Order of the intake

Batch 3 is the remedy batch announced in the batch 1 and batch 2 records: H54,
F12, F07 and H49. The screening records expected H54, F12 and F07 to weaken
part 3 of the card (remedies 3 and 4) and H49 to support its prediction.

## Duplicate and version check against the registry

Each source-reviewer session searched `evidence/SOURCES.md` for the title
words, authors and identifiers of its work; none is registered, in this or
another version. P-2026-41 shares three authors (Tufano, Martin-Lopez, Bavota)
and one grant (Swiss National Science Foundation 219294) with the registered P-2026-38, and two authors (Tufano, Bavota) and the same grant with the registered P-2026-08; they are different studies. P-2026-42 and the registered P-2026-33
are both by Meta staff about Meta's internal review tooling; they are
different studies, and whether their populations overlap is not stated.

## Per-source record

| Candidate | Source ID | Version read | PDF sha256 | Brief |
| --- | --- | --- | --- | --- |
| H54 | P-2026-39 | arXiv 2403.02491 v1, 4 March 2024, 15 pages | `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` | `evidence/primary/2024-yan-ivie-anchored-explanations.md` |
| F12 | P-2026-40 | arXiv 2407.13648 v1, 18 July 2024, 12 pages | `4bc01c89bfe77d3771e906359779ce32a05789ee2b5cc0f6805d66058f830718` | `evidence/primary/2024-grandel-comcat-documentation-comprehension.md` |
| F07 | P-2026-41 | arXiv 2411.11401 v3, 29 November 2024, 13 pages | `893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4` | `evidence/primary/2024-tufano-deep-learning-code-reviews.md` |
| H49 | P-2026-42 | arXiv 2507.13499 v1, 17 July 2025, 14 pages | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | `evidence/primary/2025-maddila-ai-assisted-fixes-review-comments.md` |

All four were fetched with `curl` from arxiv.org on 2026-12-24. The calling
session recomputed the four PDF hashes from the files the sessions left. Not
opened (refused by the proxy, one try each, not worked around):

- the publisher's version of P-2026-39 (dl.acm.org) and its supplemental
  material;
- the conference listings on conf.researchr.org for P-2026-40 (ASE 2025
  Journal-First track, under a different title), P-2026-41 (ICSE 2025 research
  track) and P-2026-42 (FSE 2026 industry papers); the sessions saw them only
  as search results or web-fetch extracts, so venue and peer review are not
  confirmed for these three;
- the replication packages of P-2026-40 (osf.io) and P-2026-41 (a GitHub
  repository outside this session's scope).

**Open version question, P-2026-40.** The listing seen as an extract names a
later journal version, *ComCat: Expertise-Guided Context Generation to Enhance
Code Comprehension*, and gives an overall gain of 13.3% where arXiv v1 gives
12%, so results may differ. The journal and DOI are not known here. The brief
and the registry row say that the later version was not opened. It should be
read before `Verified` is proposed for this source; that needs the maintainer
to supply a copy or allow a host that serves it.

## Quotes and numbers check (E7)

`python3 tools/claim_check.py <brief> --source <pdftotext copy>`, runs by the source-reviewer sessions before independent review, repeated by the calling session with the same result; the counts after the corrections are given under *Corrections after independent review 1* and, for P-2026-39 after review 2, under *Corrections after independent review 2*. All four text copies are default-mode
`pdftotext`.

| Source | Text copy sha256 | Quotes found / not found | Numbers found / not found | Numbers not found, checked by hand |
| --- | --- | --- | --- | --- |
| P-2026-39 | `5f4b7fc64d4909ba1300141f94512fff38e5d633d49aa78f78d504133bbd4bc5` | 32 / 0 | 155 / 4 | 77%, 95%, 89% (read off Figure 6, labelled so); 181 (issue number) |
| P-2026-40 | `fbebc4b919ae83a195c15be89f7a53b12dcd41c520c9861656e5da7b9d5b5eb1` | 48 / 0 | 131 / 1 | 181 (issue number) |
| P-2026-41 | `bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2` | 35 / 0 | 181 / 6 | 86% (Figure 5); 640, 680, 2,110, 2,030, 2,600 seconds (Figure 6 medians), all labelled as figure readings |
| P-2026-42 | `f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9` | 35 / 0 | 151 / 1 | 181 (issue number) |

## What the full reads changed against the screening records

Each brief lists the differences in full. The ones that change a direction:

- **P-2026-39 (H54).** Screened as weakening the card's prediction for
  remedy 3 at the level of immediate understanding. The brief records `Cannot
  distinguish`: the comparator is another AI explainer, not work without
  explanations; in 12 sampled sessions most correct answers repeated the
  explanations' wording in both conditions, which the authors raise as a threat to validity while noting that it held similarly for both; and no intake or later outcome is measured.
- **P-2026-40 (F12).** Screened as weakening remedy 3. The brief records
  `Cannot distinguish`: the comparator is other prose (the original human
  comments), readers kept the code, it is not clear whether a short inline comment is a checkable representation, for which the card predicts a benefit, or prose, and whether
  readers checked the comments was not observed. The screening record omitted
  the time result (no difference detected, p=0.17) and repeated the abstract's
  87% where the results section prints 83.33%.
- **P-2026-41 (F07).** Screened as weakening the value of remedy 4. The brief
  records `Cannot distinguish`: the differences in injected issues found and in
  time are non-significant, not null results, and the session's derived
  interval for detection is wide (odds ratio about 0.50 to 1.98). The screening
  record omitted the near-complete identification with the author-written
  review and said funding was not located; it is stated on page 11.
- **P-2026-42 (H49).** Screened as supporting the part 3 prediction. The brief
  records `Cannot distinguish` or `Not applicable` throughout: the artifact is
  a code fix answering the reviewer's own comment, not a representation that
  replaces reading; "removed the regression" is the authors' claim, the two
  trials are not tested against each other and the second is only
  non-significant; and the paper prints two different figures for the rise in
  time on the review page (6.7% in Table 4, 5.5% in the text).

No direction for HUM-3 or a rival is `Supports` or `Weakens` in any of the four
briefs.

## Decisions and judgment calls

1. **States.** As in batches 1 and 2: `Reviewed brief` and integration audit `In progress`. `independent_review` was a schema placeholder (`Corrections required`) before review 1, recorded that outcome after reviews 1 and 2, and is `Confirmed` after review 3; each brief's state paragraph and *Independent review* section say so.
   After each review the briefs' state paragraphs and *Independent review*
   sections are updated in the same commit as the corrections (batch 2's
   lesson).
2. **Registry and bibliography text.** The registry rows and the bibliography
   entries are the sessions' proposed texts. One difference: the P-2026-40
   bibliography entry is put in the two-bullet form of the other entries.
3. **Design class where random assignment is not stated.** P-2026-39 and
   P-2026-41 are classed quasi-experimental by their sessions for that reason,
   following the P-2026-36 brief. The reviewer is asked to judge.
4. **Selection `Major concern` in two randomised studies** (P-2026-40: drop-outs
   and failed prescreening not stated; P-2026-42: who was assigned, excluded or
   lost not stated). The reviewer is asked to judge.
5. **P-2026-42, conflict of interest `Minor concern`**, following P-2026-33:
   all ten authors are listed with Meta, which built the tool; the paper names
   no product sold and no page on Meta's products was opened. The E3 cap
   question (a firm reporting on its own engineers and its own internal tool)
   is the maintainer's, as for P-2026-33.
6. **P-2026-42, part 2 and prediction 1 `Cannot distinguish`.** Time on the
   review page rose under random assignment, in the direction the card
   predicts; the session held back because the amount of content, reviewers'
   available time and displaced work are not recorded. The reviewer is asked
   to judge.
7. **Derived values of the sessions' own** (P-2026-39: score of answering "no"
   throughout, an uncorrected p value, impossible Appendix C values;
   P-2026-40: number of debugging questions and task weights; P-2026-41 and
   P-2026-42: intervals back-calculated from printed statistics) are labelled
   as derived and conditional in the briefs. The reviewer is asked to recompute
   them.

## Corrections after independent review 1

Reports: [part A](issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-a.md)
(P-2026-39, P-2026-40) and [part B](issue-177-2026-12-24-hum3-intake-batch-3-review-1-part-b.md)
(P-2026-41, P-2026-42), both by `claude-sonnet-5-6` at head `d5d9268`, both
`Corrections required`. Both reproduced the PDF hashes, the quotes-and-numbers
counts and the derived values, found no wrong number or quote, and found no
direction that should become `Supports` or `Weakens`. Each agreed with the judgment calls on its own two sources, both those listed above and further marks: part A with the design class of P-2026-39, the selection mark of P-2026-40 and the conflict-of-interest marks of P-2026-39 and P-2026-40; part B with the design class of P-2026-41, the selection marks of P-2026-41 and P-2026-42, the conflict-of-interest mark of P-2026-42, and P-2026-42 part 2 and prediction 1.

Material findings, all applied with the reviewers' texts in every place named:

- **Part A M1 and M2 (P-2026-40).** The ALT-6b row and the remedy 3 row counted
  non-significant or equal results for the rival or against a benefit. Both
  rows now say what was and was not detected.
- **Part A M3 (P-2026-40 and this record).** The brief and this record said in
  one place that inline comments are a checkable representation and in another
  that this is unclear. Both now say that it is not clear.
- **Part A M4 (P-2026-39 and this record).** The authors' reply to the validity
  threat (answers resembled the descriptions similarly well in both conditions)
  was left out; it is added in the three places.
- **Part A M5 (P-2026-39).** The remedy 3 row now says that the error-state
  count has no test and carries the parameter results; its closing clause uses
  the card's own test of a checkable representation.
- **Part B M1 (P-2026-41).** The *Source strength* item said that "time
  reviewing" is defined differently in two places of the paper; it is not. The
  statement is removed; the mark and the counts are unchanged.
- **Part B M2 (P-2026-41).** The comparison paragraph said the source "leans
  towards ALT-6b"; it now says "compatible with … and does not decide it".

Non-material findings, all applied as written: part A N1 (quote "where the
text allows"), N2 (assumption behind the derived p-value), N3 (two facts added
under source strength), N4 (time wording), N5 (labels on hover), N6 (optional;
P-2026-40 part 2 aligned to `Cannot distinguish (indirect)`); part B N1
(P-2026-42 prediction 4 to `Not applicable (not measured)`), N2 (p-values on
page 10), N3 (changelog sentence), N4 (P-2026-08 added to the duplicate check
above). Part B's two optional observations (an omitted authors' statement in
P-2026-41; further small inconsistencies inside P-2026-42) came without
replacement text and are not applied; they are open for the step that proposes
`Verified`.

Two direction cells changed, neither to `Supports` or `Weakens`: P-2026-40
part 2 (`Not applicable` to `Cannot distinguish (indirect)`) and P-2026-42
prediction 4 (`Cannot distinguish` to `Not applicable (not measured)`).

In the same commit the state paragraph and the *Independent review* section of
each brief were changed to record review 1, and decision 1 above was updated.

Checks after the corrections (calling session, 2026-12-24): validator and
evidence-state check passed; `tools/claim_check.py` against the same text
copies gives P-2026-39 quotes 33 found, 0 not found, numbers 159 and 4;
P-2026-40 quotes 48 and 0, numbers 131 and 1; P-2026-41 quotes 35 and 0,
numbers 179 and 6; P-2026-42 quotes 35 and 0, numbers 151 and 1.

## Corrections after independent review 2

Report: [review 2](issue-177-2026-12-24-hum3-intake-batch-3-review-2.md), by
`claude-sonnet-5-6` at head `0d8357a`: `Corrections required`. It found every
finding of review 1 applied and resolved, the two changed direction cells as
stated, and the counts as stated.

- **Material (F1), this record.** The first paragraph of the section above said
  that both parts of review 1 agreed with all the listed judgment calls; each
  part judged only its own two sources. The sentence is replaced with the
  reviewer's text. No brief, direction, mark, number or state depends on it.
- **Non-material observations, all applied as written:** O1 (P-2026-40
  remedy 3 row, "if the comments count as prose"), O2 and O3 (P-2026-39,
  wording of what was not observed and of the authors' stated limit), O4
  (P-2026-39, pages 4 and 5).

In the same commit the state paragraph and the *Independent review* section of
each brief were changed to record review 2. `tools/claim_check.py` after these
edits: P-2026-39 quotes 33 found, 0 not found, numbers 161 and 4 (the page
numbers added by O4); the counts of the other three sources are unchanged from
the section above.

This was the second `Corrections required` on this change. Under the round
limit of `governance/independent-review.md` the next step is the maintainer's
decision; it is recorded below when taken.

**Maintainer's decision (2026-12-25, project thread, decision card "Decide how
to close the review of the four remedy studies"):** "One short check, then
PR". The corrections above are in commit `a95155f`; one short third check by a
model that did not write the work follows.

## Independent review 3

Report: [review 3](issue-177-2026-12-24-hum3-intake-batch-3-review-3.md), by `claude-sonnet-5-6` at head `b9e2fbd`: `Confirmed`. It found F1 and O1 to O4 of review 2 applied and resolved and no new material defect, and listed two optional wording observations on this record. The outcome does not set `Verified`; integration audit stays `In progress` for P-2026-39 to P-2026-42. Both observations are applied as written.

After review 3 only state and record text changed, with the reviewer's texts:
the front matter of the four briefs, one sentence of each state paragraph, one
line of each *Independent review* section, this record, the work record, the
memory line, the changelog and the regenerated index. These edits were not
reviewed again.

Limits that remain: no reviewer outside the Claude family took part; reviews 2
and 3 checked corrections, not the whole text again; the later journal version
of P-2026-40, the publisher's version of P-2026-39, the venue listings of
P-2026-40, P-2026-41 and P-2026-42 and the replication packages were not
opened by anyone; part B's two optional observations of review 1 are open for
the step that proposes `Verified`.

## Integration audit (started)

Repository search on 2026-12-24 for the four identifiers, arXiv numbers and
title words: the only hits outside this change are the #177 search records
under `governance/reviews/`, which are not uses of the new sources. Uses after
this change: the registry row, the primary index entry and `REFERENCES.md`. No
report, README, protocol, card or matrix text uses these sources.

## Checks

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence, the Repository Gate and the unit tests: results are
  in the pull request (the gate needs the work record, added after review).
