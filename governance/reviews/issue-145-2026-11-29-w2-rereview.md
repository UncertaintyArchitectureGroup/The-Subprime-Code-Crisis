# Issue #145 AC-4 — re-review of the corrections to the W2 contribution wording

Date: 2026-11-29. Owning issue: [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-145-w2-attribution`, head `73970a3`, base `origin/main` `8f476e5`.
Scope: the delta `git diff 9e872bf 73970a3` (one commit, four files): `TERMINOLOGY_AND_ATTRIBUTION.md`,
the work record `governance/work-records/2026-11-29-issue-145-w2-attribution.toml`, the generated
`governance/repository-intelligence/agent-context.json`, and the first review record
[`issue-145-2026-11-29-w2-independent-review.md`](issue-145-2026-11-29-w2-independent-review.md), added as a new file.
The delta was judged against the four corrections of that first review.

This is a pre-merge candidate review. It does not state that anything is merged,
canonical, verified or ready for merge. The review was made before this record
existed in the tree. Adding this record makes Repository Intelligence stale until
it is rebuilt.

## Independent review

- **Primary agent or reviewer:** the author of commit `73970a3` ("Apply review corrections to the W2 attribution text (#145)").
- **Independent reviewer:** Claude Fable 5.2 (claude-fable-5-2), separate clean-context session; did not write the change, the corrections, the R0 search or any earlier review.
- **Reviewer model ID and session:** `claude-fable-5-2`. The review ran as a separately launched agent context with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`. The first review of this change and the four R0 search reviews were made by the same model ID in other contexts.
- **Access to the author's notes or session:** No access to the author's conversation, notes or reasoning. Inputs: the delta; the first review record; the merged R0 record (discovery report sections 4 and 7, both candidate registers as cited by the first review); the hypothesis register and the #86 register audit; the launching brief, which listed the four items, named the "earlier" sentence and the 2026-10-22 date as points to check, and said item 4 was handled by disclosure.
- **Flow reviewed:** Application of a maintainer decision from Flow E (#145, AC-4). No new search; no Flow A–D.
- **Materials independently checked:** the whole delta; discovery report section 4 in full and section 7 in full; the first review record in full; the work record in full; `evidence/documentary/terminology-provenance.md` line 196; the current CHANGELOG entry; `report/appendices/mechanism-hypotheses.md` date lines; `governance/reviews/issue-86-2026-10-22-register-audit.md` header; `governance/memory.md`.
- **Originals opened by the reviewer (exact version and location; unopened originals):** Through the GitHub REST API on 2026-11-29: issue #143 (open; body), its only comment `7255882585` (account `oborskyivitalii`, 2026-11-29T12:32:12Z), and the #145 comments `7246989182` and `7253014917`. No R0 source original was opened; the delta adds no statement about a source beyond the R0 record. The January precursor article was not reopened; the statement about it is checked against report section 4 only.
- **Numbers recomputed (script or method; where not possible, why):** W2 block quote: compared by script with section 7 of the discovery report (identical, 322 characters) and with the text at `9e872bf` (identical). Unit tests: 190 run, 190 pass. Tracked bytecode: 0. Files in the delta: 4. The first commit date of the hypothesis register could not be read from git: the clone is shallow (50 commits, oldest 2026-10-24). The date 2026-10-22 was checked against repository records instead (see the table).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Not applicable to the delta beyond the comparison with report sections 4 and 7.
- **Outcome:** `Corrections required`
- **Discrepancies found:** One, in the work record's new disclosure sentence; see "Correction required". Items 1, 2 and 3 are resolved. Item 4 is adequately disclosed in substance, but the disclosure states a fact that the reviewer could not find.
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None new.
- **Review date:** 2026-11-29.

## What the outcome covers

`Corrections required` applies to the delta at head `73970a3`. It rests on one item. Everything else in the delta was checked and found accurate, and the W2 block quote is unchanged.

This record does **not** give `Confirmed` for the full change at `73970a3`. If the one item below is closed and a further check confirms it, that check, this record and the first review together would cover the full change `git diff origin/main` to that head: the first review covers `9e872bf` in full, and this record covers every line that `73970a3` changed. No later commit is covered.

## Checks run

All commands ran at head `73970a3` with `PYTHONDONTWRITEBYTECODE=1`. The working tree was clean before the review and holds only this record after it.

| Command | Result |
| --- | --- |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 190 tests, OK |
| `python3 -m tools.repository_validator` | Repository contract passed |
| `python3 -m tools.evidence_state_check` | Evidence-state integrity passed |
| `python3 -m tools.repository_gate --policy-root . --candidate-root . --repo . --base origin/main --head HEAD` | Repository Gate passed |
| `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` | Fresh at `73970a3`; stale once this record is added |

## The four items

| Item of the first review | Verdict | Basis |
| --- | --- | --- |
| 1. "the constraint moves downstream to review, testing and release" for statements from 2023 | **Resolved** | The clause now reads "speeding up coding alone leaves the constraint elsewhere in the delivery system". This is the wording the first review proposed. It names no function and uses no quotation marks. It fits R01 ("we're not addressing the constraint", work stuck "upstream and downstream") and R02 ("Creating bottlenecks by boosting individual parts"). |
| 2. State what "earlier" covers | **Resolved** | New paragraph after the block quote; each part is checked in the next table. |
| 3. Sentence after the contribution list still attributed "mechanisms" to the repository | **Resolved** | The sentence now asks for attribution of "this repository's formulation of those arguments and mechanisms, its hypothesis decomposition, evidence integrations, maps, and protocols", and adds "The general whole-system thesis and its mechanism are not attributed to this repository alone." This agrees with the list intro and with W2. |
| 4. `terminology-provenance.md` line 196 still carries the earlier contribution statement | **Disclosed; one fact in the disclosure is not supported** | Option (b) of the first review was taken. The brief is unchanged (line 196 reads as before). The work record's `evidence` reason now names the brief, says what it still states, says why it is not changed here, and names #143, which is open. That is an adequate disclosure in substance. The words "recorded as a follow-up on #143" are the problem; see "Correction required". |

## New sentences against the R0 record

| Statement in the delta | Verdict | Basis |
| --- | --- | --- |
| "'Earlier' here means before the 2026-01-05 cutoff." | Accurate | Strategy cutoff; report section 7, W1: "no public work dated before 2026-01-05". Placed after the block quote, it bounds "no earlier work" both in the quote and in the paragraph above it. |
| "The January precursor article itself states no hypotheses or weakening observations" | Accurate, with a limit the R0 record states | Section 4, E4: "the article states no hypotheses and no weakening observations". Section 4 scores the text as served on 2026-11-28, which "is not an immutable January snapshot". See observation 1. |
| "the decomposition appears in the hypothesis register from 2026-10-22" | Accurate | Section 4: the combination "appears only in this repository's later 2026 work (#84 register from 2026-10-22)". Repository records agree: the #86 register audit is dated 2026-10-22 and records the register expansion with node cards; the register's node cards carry "Starting verdict, 2026-10-22". Not confirmed from git commit dates (shallow clone). |
| "works published between those dates were not searched" | Accurate; not an overclaim | The search was designed for works dated before the cutoff. The sentence states a limit and claims nothing for the gap. The registers do hold 18 post-cutoff and 4 undated records met in passing, all E4 No; the sentence correctly does not lean on them. |
| "The general whole-system thesis and its mechanism are not attributed to this repository alone." | Accurate | Section 7 closing paragraph: "The thesis and mechanism were public from 2023." |
| W2 block quote | **Unchanged** | Identical to section 7 and to the text at `9e872bf` (script comparison). |

Overclaim check: the delta adds no "first", no new named source, no quotation and no claim about the period after the cutoff. The new paragraph narrows the claim. Underclaim check: none found.

## Other files in the delta

| Item | Verdict |
| --- | --- |
| First review record added to the tree | Present; its outcome and four items are those this re-review worked from. |
| `agent-context.json` | New digests for `TERMINOLOGY_AND_ATTRIBUTION.md`, the work record and the source identity; two entries for the first review record. Verified fresh. |
| Work record `independent_review = "Corrections required"` | Still matches the standing outcome. |
| CHANGELOG entry (not in the delta) | Still matches the corrected text. Its clause "no longer implies that the whole-system thesis or mechanism is new" is now true after item 3. No edit needed. |
| README (not in the delta) | Unchanged and consistent. |

## Correction required

1. **Work record, `[synchronization.non_applicable]`, `evidence`: "recorded as a follow-up on #143".** On 2026-11-29 the reviewer found no such record. The #143 body does not mention `terminology-provenance.md` or the contribution wording of that brief. #143 has one comment (`7255882585`); it sets the Edition 1 target and phases and does not mention the brief. No #145 comment records it either, and `governance/memory.md` does not. Do one of the following: (a) record the follow-up on #143 (a comment or a plan-body line that names `evidence/documentary/terminology-provenance.md`, the "Repository interpretation" sentence and the W2 decision), which makes the sentence true without a tree change; or (b) change the sentence to say what is true now, for example "aligning it is owned by #143 and is not made here", and rebuild Repository Intelligence. The rest of the disclosure sentence is accurate and should stay.

## Observations

These are not required corrections.

1. **Precursor snapshot.** Section 4 scores the article text served on 2026-11-28 and notes it is not a fixed January snapshot. The new sentence says "states no hypotheses", in the present tense, which matches what was scored. A January version with E4 content is not suggested by any record, so no change is required.
2. **"Not searched" and the passing records.** A reader who opens the registers will find post-cutoff entries. The sentence is still right, because those were not gathered by a search of that period. No change is required.
3. **Until the brief is aligned,** `TERMINOLOGY_AND_ATTRIBUTION.md` and the brief it links to state the contribution differently. The disclosure makes this visible in the work record only, not to a reader of the brief. This is the accepted consequence of option (b).

## After this record

This reviewer did not change the work record. Closing the one item, rebuilding Repository Intelligence (this record makes it stale) and a check of the closed item are steps for the primary agent and a further independent check.
