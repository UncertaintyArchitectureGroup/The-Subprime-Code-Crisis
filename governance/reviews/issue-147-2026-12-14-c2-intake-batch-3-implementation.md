# Issue #147, C2 intake batch 3 — Flow A implementation record

Date: 2026-12-14. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-147-c2-intake-batch-3`, stacked on batch 2 (branch
`issue-147-c2-intake-batch-2`, head `03cbe3c`, draft PR #180), which is stacked
on batch 1 (draft PR #179, base `origin/main` `3d298f1`). Input: the
[C2 Candidate Register](issue-147-2026-12-01-c2-candidates.json). Model: the
[batch 2 implementation record](issue-147-2026-12-12-c2-intake-batch-2-implementation.md).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #147 (C2); #143.
- Maintainer approval: as for batches 1 and 2 (maintainer's instruction of
  2026-12-12 in the project thread: Flow A intake of the 26 accepted C2
  candidates in reviewed batches). The maintainer's decision of 2026-12-14
  recorded in [#181](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/181)
  lets source intake continue while the method is revised, and postpones new
  matrices and verdicts until its phase 2.
- Selected primary flow: **Flow A — Add source**, for one object.
- Files in scope: one new brief under `evidence/primary/`;
  `evidence/SOURCES.md`; `evidence/primary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; this record; the work record
  `governance/work-records/2026-12-14-issue-147-c2-intake-batch-3.toml`; RI
  output.
- Source IDs in scope: P-2026-20.
- Evidence review required: Yes. Integration audit required: Yes; started
  here, not completed to `Verified`.
- Content synchronization assessment required: Yes.
- Independent reviewer available: Yes, a different model (Claude Opus 5.5) in a
  clean session.
- Substantive-change discussion potentially required: No finding touched a
  report claim, verdict, protocol, map or attribution text.

Out of scope: report text, hypothesis cards, verdicts, evidence matrices,
protocols, maps and `governance/memory.md`.

## Batch choice and what is deferred

Batch 3 was planned as the pair K19 and K39 on spec-driven development. It
holds K19 only. K39 (ESEM 2026, DOI 10.4230/LIPIcs.ESEM.2026.84) resolves to
`drops.dagstuhl.de`, which the session's network policy does not allow; no
preprint was found on arXiv. A request to allow the host was put to the
maintainer on 2026-12-12 and was not answered before this record. K39 stays a
candidate and is not registered from secondary descriptions.

## Duplicate and version check against the registry

No registered source has arXiv identifier 2608.25202, the title, or the term
"SpecMine". Shyam Agarwal and Bogdan Vasilescu are authors of P-2026-02,
P-2025-12 and P-2026-12: different papers, the same research group. The brief
carries an independence note for later matrix work.

## Access method and its limits

- arXiv abstract page and v5 PDF fetched with `curl` on 2026-12-12 into a
  directory of their own; converted with `pdftotext` in layout mode and in
  reading order. sha256 prefix of the PDF: `39b2f4d75267d0e6`; 31 pages.
- Read in full: sections I to IX. Read in part: Appendix B (sample
  construction, pull requests, LLM judging), Appendix D (authorship and
  revision). Not read: the remaining appendices (tool documentation table,
  normalisation rules, prompts beyond their opening, per-community counts,
  codebook, participant-to-claim table), earlier versions, the replication
  package and the dataset.
- Figures 2 to 6 were read only through their text layer; no figure value is
  used in the brief except the file counts printed beside Figure 2.

## Per-source record

| Candidate | Source ID and brief | Reviewed object | Opened | sha256 prefix | States |
| --- | --- | --- | --- | --- | --- |
| K19 | P-2026-20, `evidence/primary/2026-agarwal-spec-driven-development-practice.md` | arXiv v5, 2026-11-16 | Abstract page; v5 PDF text (31 pages), main text in full | `39b2f4d75267d0e6` | Reviewed brief / In progress / — |

### Differences from the C2 Candidate Register found in this review

- Version: the register gives "arXiv v4, 16 October 2026 (submitted 27 August
  2026)". arXiv lists v4 as 15 October 2026 (UTC), a later v5 of 16 November
  2026, and v1 as 25 August 2026; 27 August is v2. The reviewed object is v5.
- Counts: the register's "1,497 Reddit records (154 coded)", 21 interviews,
  470,795 files in 73,030 repositories, 77.6%, 81.5%, 266 repositories with
  36,890 files and the OpenSpec share of 78.4% are confirmed in v5.
- Added: 99 of the 154 coded Reddit records were relevant to the practice;
  98.3% of spec files have one recorded author and 68.5% of inline comments
  on specs are by bots; the authors state that commit counts cannot show
  decay; no agreement statistic for the coding and no reported comparison of
  the LLM judge with human labels in the parts read.

## Decisions and judgment calls

1. **Classification and ID.** Primary empirical research, descriptive. ID
   P-2026-20: year of first submission and the next free number after batch 2.
   File name by first author; the two first authors contributed equally.
2. **States.** `Reviewed brief` / `In progress` / —, as in batches 1 and 2.
3. **Locator and quote per finding.** The brief gives each finding a section
   and finding locator and a verbatim quote, anticipating E7 of #181. The
   quote check script confirms that every quotation occurs in the extracted
   text; `tools/claim_check.py` does not exist yet.
4. **Directions.** REQ-2 and ALT-6b are `Cannot distinguish`: the source has
   no outcome and no comparison group, and its benefit and cost statements are
   reports. TST-1 and REQ-1 are `Context`. No matrix row is written; under
   #181 new matrices wait for phase 2 of the method change.
5. **Abstract against body.** The abstract's "reported more reliable agent
   behavior alongside greater planning and review costs" matches Findings 7
   and 9; the brief adds the participants' own caveat on attribution.
6. **Conflict of interest** marked Minor: one Google author and a Google gift
   beside public funding. The paper does not say whether a studied tool is
   Google's, and the brief does not assert it.

## Repository-wide search and claim-to-source trace

Search on 2026-12-14 with `git grep` at `7ef572e` over `report/`, `README.md`,
`protocols/`, `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`,
`GLOSSARY.md` and `DOCTRINE.md` for "2608.25202", "SpecMine", "Singhal" and
"as Prescribed and as Practiced": no hit.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T147B3-1 | One new bibliography entry | `REFERENCES.md` | The brief | Direct | Added in this commit |
| T147B3-2 | One registry row with a "Can support" summary | `evidence/SOURCES.md` | The brief | Direct | Added in this commit |
| T147B3-3 | One index entry | `evidence/primary/README.md` | The brief | Direct | Added in this commit |

No report chapter, README table, map, hypothesis card, protocol or attribution
text uses the source. **Protocol outcome: No protocol change.**

### Numbers recomputed (script)

```text
K19: 8+13 = 21; 99/154 = 64.3%; 6,644+3,089+135+19,067 = 28,935;
     28,935/36,890 = 78.4%; 19,067/6,644 = 2.87; (165+71)/279 = 84.6%;
     266/85,300 = 0.31%
```

## Open items

- K39 once `drops.dagstuhl.de` is reachable; then the Intent and Design
  candidates.
- Matrices and verdicts for C2 wait for phase 2 of #181.
- One final-verification PR for the whole C2 intake.

## Correction round 1 — 2026-12-14

The first independent review (Claude Opus 5.5, head `4a1dfc4`,
[record](issue-147-2026-12-14-c2-intake-batch-3-review-1.md)) returned
`Corrections required` with four material findings and eight non-material
ones. All are applied:

| Finding | Correction |
| --- | --- |
| F1 (material) REQ-2: "reported practice lacks the independent grounding" unqualified; §V-C association omitted | Now "most reported practice"; a finding with the §V-C quote and the Appendix H quote on human-defined behaviour-level tests is added; interpretation, REQ-2 and TST-1 rows and the comparison name the minority. Direction unchanged. |
| F2 (material) independence note wrong and hedged | Now names Shyam Agarwal and Bogdan Vasilescu as co-authors of P-2026-02, P-2025-12 and P-2026-12 and places the source in that author family. |
| F3 (material) Precision marked Minor with no interval or test | Now Major; three major concerns. Derived strength stays weak. |
| F4 (material) registry row "so no effect of the practice" | Now "so it cannot show an effect of the practice". |
| F5 omitted reports bearing on ALT-6b | Added: a few saw no benefit and no clear gain over direct prompting; savings as rework avoided; speed credited to AI; the authors' plan-first rival account; the unreliable verify command. |
| F6 Finding 9 label one-sided | "(adverse; reported as a trade-off against rework)". |
| F7 heading stronger than the finding | "Most specs include implementation detail (LLM-judged)". |
| F8 TST-1 row scope | "most tool users". |
| F9 paraphrase and locator | The §III scope sentence is quoted in full; the agreement quote is located in §III, Trustworthiness; the two Reddit coders are named. |
| F10 index and bibliography wording | "in the recorded history"; "commit counts". |
| F11 judge validation | Stated firmly: no comparison with human labels; the quote-match rates are quoted. |
| F12 conflict-of-interest context | Gemini CLI as Conductor's agent (Appendix C) and the judge model are added, without asserting who makes the tool. |

This is the first `Corrections required` on this change; a second would pass
the decision to the maintainer.

## Review 2 and correction round 2 — 2026-12-14

The repeat review (Claude Opus 5.5, head `468984f`,
[record](issue-147-2026-12-14-c2-intake-batch-3-review-2.md)) found eleven of
the twelve corrections adequate and returned `Corrections required` on the
correction to F1 and four related points:

| Finding | Correction |
| --- | --- |
| N1 (material) "minority" set or checked acceptance criteria | Appendix J, Table X codes 11 of 21 participants with human-anchored verification. The finding, the interpretation and the REQ-2 row now say about half (11 of 21) and give the table as locator; "Most reported practice lacks" is now "Much reported practice lacks", with the note that the paper does not report whether human-set criteria meet the card's independent grounding. The author's count from Table X is 8 participants coded "verification is hard or unsolved" (the reviewer's report listed 7), 2 of them among the 11. |
| N2 (material) "fewer verification difficulties" | Now "fewer reports of verification as a challenge". |
| N3 (material) "favourable to REQ-2 and TST-2" on a finding heading | Label removed; "associative" kept. No TST-2 row is added. |
| N4 heading on agent-run checks broader than the source | Now "Self-built decay checks reported as costly and, when agents ran them, unreliable (adverse; one example)". |
| N5 (material) list of appendices read out of date | Appendix C Table VII, Appendix H and the Finding 3 rows of Table X are listed. |

This was the second `Corrections required` on this change. Under the round
limit the author does not start a third review alone; the maintainer decides.

## Review 3 and correction round 3 — 2026-12-15

The maintainer chose a third review on 2026-12-15 (decision card in the
project thread). Review 3 (Claude Opus 5.5, head `6cdb34a`,
[record](issue-147-2026-12-14-c2-intake-batch-3-review-3.md)) found N1 to N5
adequate and returned `Corrections required` on one phrase present since the
first head:

| Finding | Correction |
| --- | --- |
| M1 (material) "code checked mainly by tests from the same agent" under "What it does establish" | Now "agent-written tests", under "What it does describe", with the note that three of the four items are practitioner reports and that the paper does not say the tests come from the agent that wrote the code. |
| O1 caption paraphrase widened | The caption is quoted with its condition (absence from every code of a finding); "did not raise it" is now "were not coded with it". |
| O2 stale placeholder comment in the work record | Replaced. |
| O3 this record's access list and recomputation block out of date | Superseded here: Appendix C Table VII, Appendix H and Table X (Finding 3 rows and caption) were read in correction rounds 1 and 2. Recomputed from Table X, Finding 3: 11 coded human-anchored verification, 8 coded hard or unsolved, 2 in both; 9/11 and 4/10 not coded with it. |

The corrections of this round are not reviewed. The maintainer decides
whether to accept them with that limitation or to ask for another review.
