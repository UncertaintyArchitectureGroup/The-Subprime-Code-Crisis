# Issue #147, C2 intake batch 13 — Flow A implementation record

Date: 2026-12-15. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-13`, stacked on the batch 12 branch (head
`b25cb86`, no PR yet), which is stacked on the batch 11 branch (no PR yet).
For both of those the second review returned `Corrections required`; when
this batch was written the maintainer's decision under the round limit was
pending, and the third reviews that the maintainer then decided on
returned `Confirmed` (see those batches' records). Below them are
batch 10 (draft PR #193) and batches 9 to 1 (draft PRs #192, #191, #189,
#188, #187, #186, #185, #180 and #179, base `origin/main` `b67c94c`).
Input: the [C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json).
Model: the [batch 12 implementation record](issue-147-2026-12-15-c2-intake-batch-12-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Role: evidence-scout work for Flow A (no role file changes); the
  independent review is by a different model, as `research/models.yaml`
  requires.
- Maintainer approval: maintainer's instruction of 2026-12-12 in the project
  thread (Flow A intake of the 26 accepted C2 candidates in reviewed
  batches).
- Selected primary flow: **Flow A — Add source**, for one object.
- Files in scope: one new brief under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-15-issue-147-c2-intake-batch-13.toml`; RI
  output.
- Source IDs in scope: P-2025-21.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`. No matrix row is written; the
derived-verdict rules of #181 therefore do not apply to this change.

## Duplicate and version check against the registry

A search of `evidence/SOURCES.md` and `REFERENCES.md` for "aivalue",
"Shiwei", "Effort Reallocation" and "Task Efficiency and Signaling" found
no registered source.

Version. The file carries "This Version: September 3, 2025" on its title
page. The server reported it as last modified on 13 December 2026. The
title page links to a "latest version"; that link was not opened, so
whether a later text exists was not checked. The register mentions
conference programme listings for 2026; they were not opened.

## Access method and its limits

- The PDF was fetched from `shiwei-ye.github.io` with `curl` into a
  directory of its own and converted with `pdftotext` in layout mode and in
  reading order. 78 pages, sha256 prefix `bf8b55b422181867`.
- Read in full: sections 1 and 3 to 6, Tables 1 to 9, Internet Appendix
  Tables IA1 to IA7 and the prompt in Internet Appendix A.3. Section 2 and
  Appendix A (the model) were read for their statements only; the
  derivations were not checked. Internet Appendix B (a second model) was
  not read.
- Figure 4 (PDF page 42) was rendered and read; values taken from it are
  approximate. Figure IA1 (PDF page 67) was rendered and read after
  independent review 1. The other figures were read for captions only.
- The extracted text contains ligature characters; quotations were checked
  against a copy normalised to compatibility form.
- Not read: the companion paper that defines the value measure (Emery, Lim
  and Ye, 2024); the linked later version.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K61 | P-2025-21, `evidence/primary/2025-ye-genai-effort-reallocation-firm-value.md` | Working paper dated 3 September 2025, author's site | PDF text (78 pages); Figure 4 rendered | `bf8b55b422181867` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- **Direction.** The register's "May weaken INT-1's admission prediction
  within firms; value proxy favourable to ALT-1/ALT-3" is not adopted as a
  direction. The source measures starts of firm-owned public projects by
  developers, stars and a stock-reaction value; it does not measure
  justification, the selection practice, effort or realised value. The
  brief states that on these proxies the result runs against the card's
  prediction and gives INT-1 `Cannot distinguish (indirect; weak)`.
- **Starts.** Confirmed: −0.0021 and −0.0012, neither significant. Added:
  t-statistics, an approximate interval from the printed t-statistics, and
  that the baseline rate of starting projects is not reported. The brief
  does not call this "no change".
- **Junior developers.** Confirmed: −0.0065 at the 1% level. Added: the
  total for senior developers (0.0006) and that neither group's coefficient
  for the number of projects is significant.
- **Value.** The register says about 8% at the 10% level. Added: with a
  repository-exposure control the coefficient is 0.0747 (t = 1.64) and
  carries no significance mark; projects by high-exposure innovators
  already have a higher value before the event (0.0523, t = 2.06); the
  seniority interaction (0.3012 and −0.4256) and the implied negative point
  estimate for all-senior teams, which the paper does not test.
- **Exit.** Added: exit from the sample rises with exposure after the event
  (0.0167; 0.0263 among project initiators), Internet Appendix Table IA3.
- **Prior trend.** Added: the paper says the pre-launch coefficients
  confirm parallel trends for coding activity; in the rendered Figure 4
  several pre-launch quarterly estimates are about 0.05 to 0.07 with
  intervals above zero. No event study is shown for project starts or for the
  stars and value of new projects; Figure IA1 (developer-level stars and
  issues) was not read before review and is added in correction round 1.
- **Exposure.** Added: the score is a language model's answer to one
  prompt; the text names ChatGPT and the appendix GPT-4.
- **Funding.** The register says the visit to the London School of
  Economics was funded by the Erasmus Trustfonds. The acknowledgement
  thanks the school for a visit and separately acknowledges the fund's
  support; the brief quotes it and does not join the two.

## Decisions and judgment calls

1. **Classification and ID.** Primary empirical research. The ID year
   follows the date on the title page, 3 September 2025; no earlier public
   version was located. P-2025-21 is the next free number in 2025.
2. **Reviewed object.** A file on a personal site, identified by its hash
   and its title-page date, stated on every surface together with the fact
   that a linked later version was not opened.
3. **Independence.** No shared data with a registered source. The exposure
   and event belong to the same family as P-2025-03 and P-2024-05 (how
   well Copilot serves a language, before and after a Copilot release);
   recorded in the brief. The value method depends on an unregistered paper
   by the same author.
4. **Design class.** `quasi-experimental`.
5. **Directions.** INT-1 and ALT-3 `Cannot distinguish (indirect; weak)`;
   ALT-1, ALT-5 and HUM-1 `Context`. The card's endpoint is unmeasured, so
   a result on a proxy gets the indirect label whichever way it points. No
   matrix row is written.
6. **Major concerns.** Four: selection (exit differs by exposure; the
   repository sample's derivation is not stated; job outcomes for 49.4%),
   confounding (language-based exposure, ChatGPT inside the post period,
   pre-launch estimates in Figure 4, no event study for the project
   outcomes), measurement (unvalidated exposure score, stock-reaction
   value, two-week public-push definition, two definitions of seniority),
   transparency (no data or code statement, value method elsewhere, one
   unreported analysis). Precision is `Minor concern`.
7. **Conflict of interest.** `No concern` (university author), with the
   open question for the maintainer on unstated conflict statements
   repeated in the brief.
8. **C1 relevance.** The coding-activity result concerns the coding node.
   No C1 card or matrix is touched (the C1 matrices are maintained
   elsewhere); routing is left to final verification.
9. **Repository observations that are not in the paper**, each a statement
   about what the text does or does not contain: the baseline rate of
   project starts is not reported; the sum of the two coefficients in Table
   7, panel (b), column 4 is not tested or discussed; the three internal
   inconsistencies listed in the brief; the mismatch between the sentence
   on parallel trends and Figure 4 as rendered.

## Repository-wide search and claim-to-source trace

Search on 2026-12-15 with `git grep -i` at the base `b25cb86` over `report/`,
`README.md`, `protocols/`, `REFERENCES.md`, `evidence/`,
`TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md` for
"aivalue", "Shiwei", "Effort Reallocation" and "Task Efficiency and
Signaling": no hit. The #147 discovery records under `governance/reviews/`
mention the candidate.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B13-1 | One new bibliography entry | `REFERENCES.md` | The brief | Direct | Added in this commit |
| T147B13-2 | One registry row with a "Can support" summary | `evidence/SOURCES.md` | The brief | Direct | Added in this commit |
| T147B13-3 | One index entry | `evidence/primary/README.md` | The brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
exp(0.0796)-1 = 8.3%; exp(0.0747)-1 = 7.8%; exp(0.4382)-1 = 55.0%;
exp(0.3012)-1 = 35.1%; 0.3012-0.4256 = -0.1244; 0.4256/5 = 0.085;
12,858/26,026 = 49.4%;
0.0021/1.42 = 0.0015; -0.0021 +/- 1.96*0.0015 = -0.0050..+0.0008;
0.0012/0.39 = 0.0031; -0.0012 +/- 1.96*0.0031 = -0.0072..+0.0048
```

The standard errors are implied by the printed t-statistics, which are
rounded to two decimals, so the intervals are approximate.

Every quotation in the brief was checked by script against the extracted
text in compatibility form; the strings not found are repository phrases
(the register's routing wording and the placeholder value), the search term
"aivalue" and the title-page label, which was quoted in lower case and is
corrected in round 1.

## Correction round 1 — 2026-12-15

[Independent review 1](issue-147-2026-12-15-c2-intake-batch-13-review-1.md)
(Claude Opus 5.5, head `52b2079`) returned **Corrections required**: two
material and ten non-material findings; every quotation from the paper and
every recomputed number matched. Each finding was checked against the
original before the text was changed; Figure IA1 (PDF page 67) was rendered
and read for M1, and the author's render of Figure 4 was read again for N1.

| Finding | Action |
| --- | --- |
| M1 (Figure IA1 not read; an absence statement wrong; pre-launch movement behind the issues-per-star result omitted) | Accepted. The author's render of Figure IA1 matches the reviewer's description. Bullet, confounding item, reading list and this record replaced with the reviewer's text. |
| M2 (nonsignificant results described as established nulls in headings, the interpretation, the INT-1 row, the comparison and the registry row) | Accepted; replaced with the reviewer's wording in all seven places. |
| N1 (Figure 4 described by its adverse features only) | Accepted after re-reading the render. In the interpretation the author writes "three of the four quarters from −5 to −2" instead of the reviewer's "quarters −5 to −2", because quarter −4 is about 0.03 with an interval including zero. Changelog phrase narrowed. |
| N2 (registry row: level of the value result) | Added. |
| N3 (pre-event differences in Table 7 reported only where significant) | Added after checking Table 7, panels (a) and (b). |
| N4 (coding by seniority; any job change; stock-return windows and panel (b)) | Added after checking Tables 3, 8 and 9. |
| N5 (footnote 26 against Table 6) | Added to the internal inconsistencies. |
| N6 (exposure score obtained in April 2024; support uses the outcome) | Accepted. The author's wording says "predicts greater coding activity, which is the study's own outcome" instead of "post-launch coding activity", following the sentence in §4.2. |
| N7 (novelty score defined and not used) | Added; a search of the text for "novel" finds the score only in Table IA1. |
| N8 (ALT-1 paraphrase) | Replaced with the card's wording. |
| N9 (title-page label; this record) | Corrected. |
| N10 (intervals in figures) | Corrected. |

No number in "Derived calculations" changed.

## Review 2 — 2026-12-15

[Independent review 2](issue-147-2026-12-15-c2-intake-batch-13-review-2.md)
(Claude Opus 5.5, head `7052242`) returned **Confirmed**: all twelve
findings of review 1 resolved, both departures from review 1's wording
supported by the original, no new material finding, and eight non-material
observations on which the outcome does not depend. Observations O1 to O6
were applied afterwards, each checked against the original (Tables 2, 4, 5
and 9, footnote 26, the author's render of Figure IA1), and have not been
reviewed again: the stock-return heading no longer says "trading" days and
names the interaction, with the untested implied sum (−8.9922 − 9.0036 +
16.3546 = −1.64); the prior-trend wording in the confounding item and the
registry row says three of five quarters; footnote 26 is quoted with its
closing clause; the Figure IA1 description notes months 0 and 1; the
seniority splits of Tables 4 and 5 and the pre-launch difference in coding
(Table 2, panel (b)) are added. O7 (detail of Table IA4) was not applied.
O8 (the open question on unstated conflict statements) needs no change
now. The front matter of the brief and the work record now carry
`Confirmed`. The reviewer notes that the cluster's model-diversity check is
not provided by this review.

## Quotes and numbers check (E7) — 2026-12-16

The author ran `tools/claim_check.py` on the final brief before the pull
request was marked ready for review. The reviews of this batch did not run it.

```text
python3 tools/claim_check.py evidence/primary/2025-ye-genai-effort-reallocation-firm-value.md --source <plain-text copy of the original>
Sections checked: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity
Original text SHA-256 a1ba28a55b9e7c89e504b46a2aa071b43f49fa62e53b1e601c0b77f5f505bf5f
Quotes: 15 found, 0 not found, 0 not checked
Numbers: 197 found, 4 not found, 0 not checked
```

The plain-text copy is the `pdftotext` extraction that review 2 read. Each
miss was checked by hand:

- −5 (twice) and −3: quarter and month labels on the axis of the rendered
  Figure 4, which is an image and not in the text extraction; the brief
  says the estimates are from the rendered figure.
- 49.4%: a repository computation, 12,858 / 26,026, from the matched and
  total developer counts the paper reports.

This is the author's run, not an independent review, and it does not change
the outcome of review 2.

## What remains


- A draft PR for this batch once the branches below it have PRs.
- Merge of batches 11 and 12, on which this branch is stacked.
- The remaining Intent candidates K48 and K62, which need PDFs from the
  maintainer because the host refuses automated access; matrices and
  verdicts under the derived-verdict method; one final-verification PR for
  the whole C2 intake.
