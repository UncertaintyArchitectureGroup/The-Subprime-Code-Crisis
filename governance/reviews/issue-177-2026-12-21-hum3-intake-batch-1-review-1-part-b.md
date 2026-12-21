# Issue #177 AC-6, HUM-3 intake batch 1: independent review 1, part B (P-2026-32, P-2026-33)

- Reviewer model ID: `claude-sonnet-5-5` (Sonnet 5.5). Authors named in the brief: the four briefs by `claude-opus-5-5`; registration, registry, index, bibliography, changelog and implementation record by `claude-fable-5-2`. I am neither.
- Date: 2026-12-21. Reviewed head: `0a29fb6`. Base: `80db487`. Worktree `/tmp/rv177i1`, read-only. Commands ran in a copy at `/tmp/rvB_copy`.
- Access to the author's notes: none. I read the brief and the committed files only.
- Statements about the maintainer's decisions (the quoted reply "Сам відсорту кращу послідовність", the AC-4 acceptance) come from the author's record. I cannot verify them.

## Outcome: Corrections required

Two material findings (F1, F2) and eight non-material ones. Nothing in P-2026-32 or P-2026-33 has an unsupported number, quote or locator. I found no omission that works against the card. The corrections concern one direction (ALT-5) and one checklist mark (conflict of interest).

## Start-of-work declaration (role-scoped reading)

- Active issue and master plan: #177 (HUM-3), AC-6; #143. Maintainer approval of scope: not verified by me. The author's record cites the maintainer's reply and the AC-4 acceptance.
- Role: `independent-reviewer`. Role-scoped reading under `AGENTS.md`, *Agent roles and harness*.
- Flow reviewed: Flow A, intake batch 1, part B only.
- Files in scope: the two briefs, their rows and entries in `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md` and `CHANGELOG.md`, and the statements about them in the implementation record.
- Source IDs: P-2026-32, P-2026-33.
- Evidence review and integration audit: both applicable. Content synchronization: applicable to the author. Independent reviewer: me.
- Substantive-change discussion potentially required: not by this review.

## What I read in full

I read each of these from the first line to the last:
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`.
- `.claude/agents/independent-reviewer.md` and the three skills `independent-review`, `flow-a-intake`, `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, and `templates.md` (all 441 lines, including the evidence brief standard and the *Source strength checklist*).
- `research/hypotheses/HUM-3/card.md` (359 lines).
- The implementation record (169 lines).
- Both briefs (621 and 565 lines).
- Both originals, every page, text and tables.

I read only parts of the following, as the brief allowed:
- `governance/hypothesis-evaluation.md`: *Compare explanations* (lines 39–118) and the *Source strength rubric* with *Concerns* and *Caps* (lines 454–599).
- `evidence/SOURCES.md`: the relevant rows, plus duplicate searches by grep.

I did not read `CONTRIBUTING.md` or `README.md`. I am not opening a PR.

## Originals opened (my own copies, outside the worktree)

| Source | Location | Result |
| --- | --- | --- |
| P-2026-32 PDF | `curl -sL` of the DROPS PDF into `/tmp/rvB_o1` | sha256 `342b776c…ab0f`, matches the record. 13 pages. Text via `pdftotext -layout` has sha256 `b9b37a15…3926`, matches the record. |
| P-2026-32 landing page | `https://doi.org/10.4230/LIPIcs.ESEM.2026.67` | Confirms publication date 2026-10-05, CC BY 4.0, 13 pages. The page states no review process (only the reference list contains the word "peer"). |
| P-2026-33 PDF | `https://arxiv.org/pdf/2605.30208v2` into `/tmp/rvB_o2` | sha256 `d7f6d4ef…8153`, matches. `pdfinfo` gives 11 pages (`file` says 9). Plain `pdftotext` has sha256 `9f335d21…e244`, matches the record. |
| P-2026-33 abstract page | `https://arxiv.org/abs/2605.30208` | Confirms v1 on 28 May 2026 and v2 on 12 June 2026. The page abstract says "increased the approve rate to 60.31%", as the brief states. |
| Zenodo replication package of P-2026-32 | not tried | Not opened. The brief reports the proxy refused it. |
| Channel Insider press report (P-2026-33) | `curl` | **Refused by the proxy (HTTP 403). Not worked around. Unopened, so the press report is unresolved.** |
| Tampere University MAISA page (P-2026-32) | `curl` | **Refused (403). Unopened. The brief's claim that Business Finland is the funder and that company partners exist is unresolved.** |

Figures rendered and read:
- P-2026-32 Figure 1 (400 dpi).
- P-2026-33 Figure 1 (150 dpi) and Table 4 (300 dpi).

## Commands and results

| Command | Result |
| --- | --- |
| `python3 tools/claim_check.py` on the P-2026-32 brief, with `p32.txt` | Text sha256 `b9b37a15…3926`. Sections read: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity. **Quotes 49 found, 0 not found. Numbers 234 found, 10 not found.** This equals the record. |
| Same, P-2026-33 brief, with `p33raw.txt` | Text sha256 `9f335d21…e244`. **Quotes 72 found, 0 not found. Numbers 128 found, 7 not found.** This equals the record. |
| `python3 -m tools.repository_validator` (copy) | passed |
| `python3 -m tools.evidence_state_check` (copy) | passed |
| RI `verify` (copy) | "context is fresh" |
| `python3 -m unittest discover -s tests -p 'test_*.py'` (copy) | 298 tests, OK |
| Repository Gate | not run, as instructed |
| Recompute script (`python3 -I`) | all derived values below |

Recomputed values, all matching the briefs:
- 0.441/0.333−1 = +32.4% (printed +32.2%).
- 0.231/0.211−1 = +9.5% (printed +9.6%).
- 2.6/3.5−1 = −25.7%.
- 107.4−67.5 = 39.9 pp (printed 39.8).
- 16.75−20.43 = −3.68 h.
- 7 months ≈ 213 days.
- 47,468/532 = 89.2.
- 22,792/669 = 34.1.
- 6,656/228 = 29.2.
- 331,720/535,290 = 62.0%.
- 2.059×1.51 = 3.11.
- 1/4.3 = 23%.
- 121/151 = 80%.
- 0.8×51 = 41.

Table 5 of P-2026-32: ten metrics have a within-developer adjusted p below 0.05, and six lose significance against controls, not seven. The brief is right and the paper's "seven of ten / 70%" is wrong.

Hand checks:
- P-2026-32, numbers the tool did not find: all 10, against the rendered Figure 1. See N3.
- P-2026-33, numbers the tool did not find: all 7. 151 and 121 read as about 152 and 122 (brief: "about"). 85% and 68% confirmed. 300 is a rendering resolution. 62% is derived. $1.25 is unresolved because the host was refused.
- Numbers the tool did find: I spot-checked 26 for P-2026-32 and 24 for P-2026-33 by direct string search of the originals. All were present. Examples are 22,792; 47,468; 83.2%; 720 hours; 65.3%; 0.649; 0.877; 535,290; 331,720; 60.31%; 26.31%; 3,000 and 59%; 8 out of 10; 2,000; 60 days.
- The page of every sampled locator for P-2026-33 (§2.2–§2.9, §3–§7, Tables 4–6, footnote 2) matches, checked page by page. P-2026-32 locators (67:4 to 67:11) match.
- Direction judgments, quotes, derived calculations, citation data, publication status and the difference lists are not otherwise contradicted by the originals, apart from F1, F2 and the non-material items.

## Findings

### Material

**F1. P-2026-32 brief, ALT-5 judgment: `Supports` is more favourable to the rival than the original supports.**

Location: `evidence/primary/2026-working-with-ai-agents-code-test-review.md`, the ALT-5 row of the HUM-3 table (line 396) and the *Source hypothesis comparison* paragraph (lines 399–413).

Problem, in four parts:
- The `Supports` rests on non-significance. All four review DiD results are non-significant (adjusted p 0.090 to 0.877) with no interval or standard error printed. Non-significance is not evidence of no agent-specific effect.
- The comparison is weak by the brief's own account. The control split is not calendar-aligned, the control reviewer count is blank, control medians are zero for three of four metrics, there is no pre-trend figure for review metrics, and turnaround is the largest difference.
- The card defines ALT-5 for the association between volume per receiver and the response. The same brief rules that exposure (a repository's first agent pull request) is not volume per receiver, and for that reason rates HUM-3 `Cannot distinguish`. The same limit applies to ALT-5 but was applied only to HUM-3.
- Line 396 calls the result "what ALT-5 predicts: an apparent effect that shrinks under a more credible comparison". The comparison is not shown to be more credible. The record (decision 5) already names `Cannot distinguish` as the cautious alternative.

Exact fix, row 396. Replace the Direction cell and the sentence "That is what ALT-5 predicts: an apparent effect that shrinks under a more credible comparison. Indirect, because the exposure is a repository's first agent pull request, not volume per receiver." with:

> Cannot distinguish (indirect; compatible with ALT-5 for the attribution of these review changes to agent adoption, which is not the card's exposure)

> Both results are carried: all four review metrics change within reviewers (r 0.192 to 0.411), and none differs detectably from controls (adjusted p 0.090 to 0.877; Tables 4 and 5). The second is non-significance without intervals, under a control split that is not calendar-aligned, so it does not show that no agent-specific effect exists. The study does not test ALT-5 as the card defines it, the association between volume per receiver and the response.

Keep the sentences that follow ("Against this reading: …").

Exact fix, lines 405–407. Replace "That favours ALT-5 over an agent-adoption reading of these review changes, within the limits above. It cannot separate HUM-3 from ALT-5 or ALT-1, because" with:

> That is compatible with ALT-5 for the attribution of these review changes to agent adoption, but it does not favour ALT-5 over HUM-3, because no interval excludes an agent-specific effect and the exposure is not volume per receiver. It cannot separate HUM-3 from ALT-5 or ALT-1, because

Also align implementation record decision 5. Remove "ALT-5 `Supports` (indirect) in P-2026-32 and" and say that P-2026-32 is now `Cannot distinguish`.

**F2. P-2026-33 brief, conflict of interest `Major concern` rests on a source the reviewer could not open and that does not meet the rubric's wording.**

Location: `evidence/primary/2026-meta-radar-low-risk-code-review.md`, lines 395–415. The counts in lines 424–431 depend on it.

Rubric: `Major concern` only where a vendor or sponsor link is visible and the company sells tools of the kind the study evaluates. A product need not be the one studied. Without such a link the item is `Minor concern`.

Findings:
- What is visible in the paper: all authors give Meta as their only affiliation, and the system and telemetry are Meta's own. The paper names no product sold.
- The only evidence of a sale is one press report, found by web search. It is dated after v2. It describes a terminal coding agent, not a review or landing system, and mentions no review feature. The brief itself says the two facts "weigh the other way".
- The Channel Insider host was refused for me (403), so I could not check what the report says. The brief says Meta's own page was not opened.
- A mark that changes a checklist count should not rest on an item that is neither a source in the repository nor confirmed by the reviewer.
- The mark does not change any derived strength. Every result keeps at least four other major concerns, so the maximum is `Weak` either way. The E3 cap question stays with the maintainer. This is a mark-correctness finding, not a strength-changing one.

Exact fix, lines 395–415. Replace the paragraph from "Conflict of interest: Major concern." through "…the product is a coding agent, not a review tool." with:

> Conflict of interest: Minor concern. Funding and conflict of interest are not stated: no funding, acknowledgement or conflict statement was found on the title page, in the author's-address note, in sections 1 to 7 or after the references of the v2 PDF (read 2026-12-21). A vendor or sponsor link of the rubric's kind is not established from the paper: all 31 authors give Meta as their only affiliation, and the system, its models and the telemetry are Meta's own (§6.1), but the paper names no product sold to customers and describes RADAR, ACR, DRS and RACER as internal. A press report found by web search on 2026-12-21 (Channel Insider, dated 6 August 2026) states that Meta released a terminal-based coding agent in beta; it dates from after v2, concerns a different kind of tool from a review and landing system, mentions no review feature, and was not opened by the independent reviewer (host refused), so it is not relied on for this mark. Meta's own product page was not opened. The builders and operators of the system evaluate it on their own telemetry; this is recorded under *Facts for the E3 cap*, not as a conflict mark.

Then correct lines 424–431:
- motivation figures: "five major concerns (selection, confounding, measurement, precision, transparency)"
- Table 4: "four major concerns (selection, confounding, measurement, transparency), precision a minor concern"
- Table 5: "five major concerns"
- Table 6: "five major concerns"

Alternative the maintainer may choose instead: keep `Major concern` but add "press report not opened by the independent reviewer" and the unresolved reading. I judge `Minor concern` the correct reading. This is the part of F2 where reasonable reviewers could differ.

### Non-material

**N1. P-2026-33 brief, line 333, prediction 1 label inconsistent.**

Present: "Cannot distinguish (not measured)". P-2026-32 gives "Not applicable" for the same prediction, and P-2026-33 itself uses "Not applicable (not measured)" for predictions 2 and 3. The brief's own reason is that no response is related to size or count.

Replacement for the direction cell: `Not applicable (not measured)`.

**N2. P-2026-32 brief, lines 458–478, conflict-of-interest mark.**

The rubric gives a funding statement with no separate conflict statement and no visible link as `No concern`. The brief marks `Minor concern` from outside material (the Tampere page), which I could not open. Outcome-neutral: no major-concern count changes, and the brief says it is a judgment for the reviewer.

Either keep `Minor concern`, or change the line to "Conflict of interest: No concern (funding statement present, no conflict statement, no visible link; the project's company partners are named only on a page outside the paper, which the independent reviewer could not open)". Same product-and-judgment sentence as now.

**N3. P-2026-32 brief, lines 245–248 (Figure 1 reading).**

Present: "while treatment stays between about 0.85 and 1.1". In the rendered figure the treatment series at months −4 and −3 is about 1.15 and 1.18.

Replacement: "while treatment stays between about 0.85 and 1.2".

**N4. P-2026-32 brief, lines 335–336.**

Present: "about a seventh of the treatment's". 7,168 / 47,468 = 15.1%.

Replacement: "about 15% of the treatment's".

**N5. Registry row P-2026-33, `REFERENCES.md`, `CHANGELOG.md`: "all authors are Meta employees".**

The paper prints only the affiliation "Meta"; employment is an inference. The brief itself writes "31 Meta employees (sole printed affiliation)".

Replacement in all three places: "all 31 authors list only Meta as their affiliation". The registry row, `evidence/primary/README.md` and the changelog entry for P-2026-33 carry the same wording.

**N6. Registry row P-2026-32.**

It gives venue and date but no publication-status note, while rows for the other three sources say "preprint". Add, after "published 5 October 2026": "; the review process of this track is not stated".

**N7. Implementation record, "Duplicate and version check" (lines 58–60).**

It says the AIDev candidates are "none of them registered yet". The P-2026-32 brief correctly names registered sources that also use AIDev (P-2026-02, 24, 25, 27). I confirmed those briefs in the repository, and P-2026-26 uses a different dataset. Add to the record: "Registered sources using AIDev: P-2026-02, P-2026-24, P-2026-25 and P-2026-27 (see the P-2026-32 brief)."

**N8. Changelog, "each finding carries a locator and a verbatim quote".**

The Table 4 finding of P-2026-33 is deliberately a paraphrase (the brief says so), with one verbatim quote (footnote 2) in the same bullet. Replacement: "each finding carries a locator and, where the text allows, a verbatim quote".

## Items the brief asked me to judge (all non-contradicted unless listed above)

**1. Directions, HUM-3 section.**
- Both briefs keep results that point both ways. P-2026-32 carries the within-reviewer fall in depth and the null DiD. P-2026-33 carries falling timely review and the RADAR substitute under ALT-1.
- Non-significance is kept as "no difference detected", never as equivalence. P-2026-32 repeats this in the brief, registry and index.
- Elapsed turnaround is never read as checking time. Output per author is never read as content per receiver.
- The `Cannot distinguish` for part 1 in both briefs is not less favourable to the card than the originals support. The card treats P-2025-11 the same way.
- The only direction I find stronger than the original supports is the ALT-5 `Supports` in P-2026-32 (F1). P-2026-33's ALT-5, ALT-1, ALT-3 and ALT-6b judgments hold.
- The P-2026-33 `Cannot distinguish` for "hands checking to automation" is conservative and consistent with the card's warning about after-the-fact classification.
- The brief's list of judgment calls (record, item 5) is complete for these two sources.

**2. Strength checklists.**
- All items other than conflict of interest follow the rubric and the originals.
- P-2026-32, count of major concerns:
  - R1 (the within-developer before/after changes) has three: selection, confounding, measurement.
  - R2 (the DiD against controls) has three.
  - Precision `Minor concern` follows the rule for p-values without intervals.
  - Transparency `Minor concern` is acceptable, but it depends on a package nobody on this batch opened.
- P-2026-33: precision `Major concern` for the motivation figures and Tables 5 and 6, and `Minor concern` for Table 4, follows the rubric. Transparency `Major concern` is supported by §6.1.
- The E3 facts are complete and neutral in both briefs, and the question is correctly left to the maintainer.
- P-2026-33 was not marked an E3 case by the brief. I agree with leaving it open.

**3. Findings against the originals.**
- Quotes, numbers, locators, units, denominators and populations check out apart from N3 and N4.
- `claim_check`: no quote is missing in either brief.

**4. Separation of finding, authors' interpretation and repository interpretation.**
- Good in both briefs.
- No omission that works against the card. The one thing P-2026-33 leaves out is the paper's own statement that "the author always retains full control" under RADAR Verification (§2.9, p. 5). This is not material.

**5. Citation, authors, version, dates, status.**
- All checked (landing page and abstract page).
- Differences from the screening records, sample of five per brief:
  - P-2026-32: page count; publication date; peer-review wording; "Table 4" locator; "228 matched control developers".
  - P-2026-33: "9 pages"; p-value exponents; "normalised" Figure 1d; "may support part 1"; Figure 1b.
  - All hold. The "H44/H46 share authors" difference could not be checked from the original.

**6. States.**
- Both briefs and rows say `Reviewed brief`, integration `In progress`, last verified `—`, and `current_use` is `REFERENCES.md` (exists, backticked in the registry). All consistent and valid, and the validator and state check pass.
- The `independent_review = "Corrections required"` placeholder:
  - It is disclosed in each brief's current-state paragraph, and no brief claims a review took place.
  - Earlier briefs (P-2024-02) use it, though that brief was at `Brief in progress`, so the P-2026-33 wording "as in the P-2024-02 brief" is loosely worded.
  - It reads like an outcome, but it is not a state the rules prohibit. Acceptable. It is replaced by the outcome of this review.
- The record's decision to let the calling session set `Reviewed brief` and edit the brief's state sentence is not a rule violation.

**7. Duplicates.**
- I searched `evidence/SOURCES.md` for the authors, titles, DOI, LIPIcs and arXiv numbers. No duplicate of P-2026-32 or P-2026-33, in this or any other version.
- The same-dataset overlap is stated correctly in the P-2026-32 brief.

**Registry, index, bibliography and changelog sentences.**
- Every number in the P-2026-32 and P-2026-33 registry rows is traceable to the brief and the original. The exceptions are the wording in N5, N6 and N8.

## Limits of this review

- Not opened, so unresolved: the Zenodo package; the Channel Insider article; the Tampere page; Meta's product page; P-2026-33 v1.
- Figure 1 of P-2026-32 and Figure 1 and Table 4 of P-2026-33 were rendered. I did not render P-2026-32 Figures 2–4 or P-2026-33 Figures 3–4, because no brief number is read from them.
- Review of metadata on `evidence/primary/README.md` and the other two sources of the batch (P-2026-31, P-2026-34) belongs to part A.
- I assign no verdict on the hypothesis. The Repository Gate was not run.
- This is a review by a model of the same family as the authors. The cluster's model-diversity check (outside the Claude family) is not done by this review.
- This round is round 1 for part B.

## Outcome

**Corrections required.** Make the F1 and F2 corrections. Apply N1–N8 with them. Then a delta review of the touched passages is enough: the two ALT-5 passages, the conflict-of-interest paragraphs and counts, and the registry, index, bibliography and changelog sentences listed in N5, N6 and N8.
