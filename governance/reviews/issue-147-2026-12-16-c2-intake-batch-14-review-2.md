# Independent review record: issue #147, C2 intake batch 14 (P-2024-06 and P-2024-07), round 2

Filed verbatim from the reviewer's report by the calling session on 2026-12-16. The reviewer ran as the `independent-reviewer` role in a fresh session and a clean read-only worktree at the reviewed commit. Nothing below this paragraph was edited.

## Header
- Issue: #147 (C2 intake, batch 14). Live plan: #143. Flow reviewed: Flow A (add source).
- Reviewed commit: 08a527a (detached worktree /tmp/rvw14b; base of the whole change origin/main 17701c6; round 1 reviewed d0fc486). Review date: 2026-12-16. Review round: 2 (delta review of the corrections, `git diff d0fc486 08a527a`, and what they touched).
- Primary authors: claude-opus-5-5 wrote the briefs. claude-fable-5-2 wrote the registry rows, index, bibliography, changelog, implementation record, work record and the corrections.
- Independent reviewer: this session, model ID claude-sonnet-5-5 (Sonnet 5.5). I am neither author model. Round 1 was also run on claude-sonnet-5-5, but I am a fresh session and know round 1 only through its filed record.
- Access to the author's notes: none. I used the diff, the repository files and the originals.
- Mode: read-only. I did not edit, commit, push, check out or comment on GitHub. I used no subagents and no network. I opened only /tmp/rvw14b, /tmp/rvw14src and /tmp/rvw14bscripts.

## Outcome: Corrections required

Two material findings remain (M3, M4). There are also seven non-material findings (N14 to N20).

- This is the second `Corrections required` outcome on this change, so under `governance/independent-review.md` ("Round limit") the author does not start a third round alone. The remaining findings, the author's position and mine go to the maintainer.
- The pre-review placeholder in the work record is not counted as a round.
- If the maintainer judges M3 and M4 non-material, every remaining item is non-material.

Of the 15 round-1 findings:
- Resolved: N1, N2, N4, N5, N6, N7, N8, N9, N11, N12, N13 (11 findings).
- Resolved with a defect introduced by the correction: M1, N3.
- Partly resolved: M2, N10.

## Reading (mandatory)

Read in full:
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md` and the validator-pitfalls skill text given in the task
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `templates.md`
- `evidence/README.md`, `evidence/SOURCES.md` (all 165 lines)
- the round-1 record (218 lines)
- the implementation record (227 lines, including "Correction round 1")
- both briefs, in the regions the corrections touched plus their front matter, dependence notes, findings, hypothesis tables, source strength and limitations
- the diffs of `CHANGELOG.md`, `REFERENCES.md`, `evidence/SOURCES.md` and `evidence/primary/README.md`
- the work record

Read in part (declared):
- `governance/hypothesis-evaluation.md`: the "Source strength rubric" including "Caps (E3)" (lines 454 to 528).
- `report/appendices/mechanism-hypotheses.md`: the full ALT-5 card (lines 512 to 548), the card index, and the headings of every card. I did not read other cards beyond confirming card IDs, because no changed row names a card other than ALT-5 beyond the briefs' own rows.

## Originals opened (untrusted data; Python that read them ran with `python3 -I`)

- `/tmp/rvw14src/k48/ssrn-4877505.pdf`. sha256 `ead389dd…f8e54c8b` matches the registry prefix.
- `/tmp/rvw14src/k62/ssrn-5007084.pdf`. sha256 `d303f013…0b290f35` matches the registry prefix.
- I re-extracted both with `pdftotext` and `pdftotext -layout` into `/tmp/rvw14bscripts/{k48,k62}/`. The extracted-text SHA-256 values equal the round-1 values:
  - P-2024-06: `bae2cdaee1bb500a9f26411c4f742057d95da8c687f64c2458ff8aa762e110df`
  - P-2024-07: `a5b2dd87335b7c5d064da4ce3b31718e60343f8fc693877927e84e3ea260db3c`

Pages rendered with `pdftoppm -r 110` and viewed:
- K48: PDF p. 74 (Tables A18 and A19) and p. 45 (Figure A2).
- K62: p. 40 (Figure 4), p. 41 (Figure 5), p. 61 (Figure C3), p. 62 (Figure C4).

Tables read in the layout text:
- K48: Tables 2 to 5 footers, A8 Panel A, A15, A16 Panel C, B.3 text, §4.3 text, A.1 text, the acknowledgement footnote.
- K62: Tables C2, C3, C5 to C8, §5.2 text, title page and acknowledgement.

Not re-read: K62 PDF p. 59 (Figure C1) and p. 61's neighbours. They are untouched by the corrections.

## claim_check (E7), run from /tmp/rvw14b with my own extraction

Command: `python3 tools/claim_check.py <brief> --source <my pdftotext copy>`. Sections read for both briefs: Research question, design and population; Directly observed findings; Source-author interpretation; Source strength; Limitations, conflicts and external validity.

| Brief | Text SHA-256 | Quotes found / not found | Numbers found / not found |
| --- | --- | --- | --- |
| K48 | `bae2cdae…2e110df` | 43 / 0 | 340 / 39 |
| K62 | `a5b2dd87…a260db3c` | 41 / 0 | 317 / 45 |

These counts equal the author's own post-correction counts. Round 1 was K48 40 quotes, 270 numbers found, 39 not found; K62 40, 301, 43.

Disposition of the misses:
- **K48, 39 not found.** All are figure reads on lines 244 to 327 (Figures A2, A3, A4, A5 and 6). There are no new misses. None of the numbers in the new findings is missing from the text.
  - I re-read Figure A2 Panel A: treated about 98 to 108, then 94 and 88; other startups 101, 112, 116 to 119, 133 and 134. All match.
  - The A3, A4, A5 and 6 reads match round 1's recorded check and are untouched by the corrections.
- **K62, 45 not found.** Two are new relative to round 1.
  - "11.5%" at brief line 187, added for N12. It matches the Figure 4 peak, which reads about 11.5%.
  - "0.062" at line 211, added for N11. It matches Figure C4 Panel B at 100%, about 0.062.
  - The other 43 are the round-1 figure reads, the derived −33.3% and "above 400" (from 435.7 and 557.5), and the "04" of the source ID P-2026-04. I re-checked the Figure 4 reads, the Figure C4 linear and quadratic reads and the Figure 5 ordering against the renders; they match.

claim_check tests only that a number is present in the text. It did not catch the N14 range error below, because both endpoints exist in the text.

## Other commands (from /tmp/rvw14b, `PYTHONDONTWRITEBYTECODE=1`)

- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 17701c6 --head HEAD`: "Repository Gate passed."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: Ran 298 tests, OK.
- `git status`: clean. HEAD is `08a527a`.
- Recompute script: `/tmp/rvw14bscripts/recompute2.py` (run with `python3 -I`). Output:

| Check | Result |
| --- | --- |
| Table 4 funding estimate against Table 2, ratio | 64.3, 72.9, 52.7, 68.6 percent |
| Table A15 developer-count estimate against Table 3, ratio | 76.3, 77.8, 69.1, 62.5 percent |
| K62 ALT-5 ratios: 0.032/0.054, 0.023/0.054, 0.033/0.100, 0.051/0.100 | 59.3, 42.6, 33.0, 51.0 percent |
| K62 other checks: 0.043/0.054, 0.038/0.054, 0.042/0.054, 0.099/0.100, 0.083/0.100 | 79.6, 70.4, 77.8, 99.0, 83.0 percent |
| Wald ratios | 0.885 and −1.64; headroom 0.566; the largest complier baseline for which a 0.885 rise is possible is 0.115 |

## Round-1 findings: status and evidence checked

| ID | Status | What I checked |
| --- | --- | --- |
| M1 | **Resolved in substance, with two defects introduced** (M4 and N14 below) | Two findings were added to the K48 brief. Every value was read in the original and matches, except the Table A19 range endpoint (N14). **Table A15** (p. 67, layout text): −0.442 (0.164), −0.442 (0.171), −0.400 (0.179, `**`), −0.355 (0.186, `*`), −0.458 (0.175), −0.500 (0.192); interaction −0.034 (0.023), −0.031 (0.024), −0.041* (0.024); March-2023 term −0.327 (0.208), −0.386* (0.219), −0.222 (0.220). **Table A8 Panel A** columns I and II: −5.754 (0.849) and −5.099 (0.803), N = 8,521. **Table A19** (rendered): treated Post 0.221 (0.062), 0.213 (0.063), 0.205 (0.078), 0.233 (0.078), all `***`; OtherSoftware×Post 0.021 (0.060) and 0.023 (0.060); OtherSoftware post-March-2023 0.346 (0.091) and 0.332 (0.091). **Table A16 Panel C:** IPOs 0.013 (0.003) and 1.831 (0.933, `**`), acquisitions 0.009 (0.006) and 1.702 (0.870, `*`), VC index 0.187 (0.039) and 2.185 (1.203, `*`). Both quotes are verbatim: B.3 "we do not observe attention-driven effects." and §4.3 "we find no significant effects of the market sentiment on employment dynamics". The "limited effects" quote matches Appendix B.3. The author added the two 10% results (−0.041, −0.386) that sit against the paper's own wording. The ALT-5 row, the interpretation paragraph and the confounding item now state both sides. |
| M2 | **Partly resolved; new material finding M3** | The K62 ALT-5 label now matches K48's, and the cited figures are correct: 0.032 = 59% of 0.054; 0.023 = 43%; −0.033 = 33%; −0.051 = 51% (Tables C8 Panel A and C3). The K62 "Why" cell, however, lists only the shrinking checks. See M3. |
| N1 | Resolved | K48 brief and CHANGELOG now say "where possible". |
| N2 | Resolved | Footers read page by page: Table 1 is printed p. 25 (PDF 26), Table 2 p. 26 (PDF 27), Table 3 p. 27, Table 4 p. 28, Table 5 p. 29. The brief now matches. |
| N3 | **Resolved with a defect introduced** | See N16. The author used the plural "comparison groups'", saying the figure has two comparison groups. The figure has one. |
| N4 | Resolved, with a residual wording point (N19) | Appendix A.1 says "To warrant comparability … we conduct several additional tests… Second, Figure A2 plots the raw data". The brief's "one of its pre-treatment checks" is slightly narrower than the paper's "comparability tests". The round-1 proposed text had the same wording. |
| N5 | Resolved | The cohort-fixed-effects estimate is labelled a different specification, possibly mechanical, and is removed from the ALT-5 shrinkage list and from the "paper's own checks cut" sentence. |
| N6 | Resolved, with residual points (N18) | K48 line 18 to 20 of the text thanks "Manuel Hoffmann … Frank Nagle" for "comments and discussions". Added to both dependence notes. |
| N7 | Resolved | Figure 5 Panel B rendered. Request review, subscribe, review pull request and assigned fall. Label, reopen, project board, delete comment and create are about 0. Merged and closed rise. The ALT-3 text now lists the four that fall. |
| N8 | Resolved | Recomputed: the −1.64 fall is impossible for any share; 0.885 exceeds the 0.566 headroom at a baseline of 0.434; it is possible only if the complier baseline is 0.115 or lower. The brief says "about 0.11" (nit, N20). The old text appears only in the Derived calculations section; I found no copy elsewhere in the brief. |
| N9 | Resolved | Table C6 read: coding 0.058 (12.1%), 0.044 (9.2%), 0.022 (4.6%); project management −0.112 (−31.2%), −0.089 (−25.6%), −0.070 (−20.8%). The registry row says "0.022 to 0.058 in the tables"; the brief says "about 0.02 to 0.06" for Figure C4. |
| N10 | **Partly resolved** | The title page reads "Sida Peng Microsoft Corporation" and "Kevin Xu GitHub Inc." The author's claim is **correct**: the round-1 record's "Shuyi Xu" is wrong and "Kevin Xu" is right. The changes in SOURCES, REFERENCES, the index, CHANGELOG, the COI item and the MKT-1 row are correct. The E3 facts paragraph at brief line 548 still says "two of five authors are employees of Microsoft and GitHub" (N15). The implementation record says the change was applied in the brief. |
| N11 | Resolved | Figure C4 rendered. Panel A, 100%, project management is about −0.114 to −0.118 (linear). Panel B, 100%, coding is about 0.062 (quadratic). Figure C3 (quadratic) prints coding 0.0508 and project management −0.1143. The added sentence is accurate. |
| N12 | Resolved | §5.2 reads "up to 10% and 27% in absolute terms". Figure 4 rendered: coding peak at quarter 3 is about 11.5%, project management about −27%. |
| N13 | Resolved | The "Cards not applied" paragraph now names COD-1, REV-1 and the other node cards, and states that cards not named were not assessed. The card index has the same IDs. |

## Author claims in the correction table that I verified

- "The round-1 record's proposed text names 'Shuyi Xu'; the title page says Kevin Xu": **true**. The round-1 record has at least that error.
- A second inaccuracy in a round-1 proposed text: the N4 wording "pre-treatment checks" (see N19).
- N3: the author's reason for "comparison groups'" ("the figure has two comparison groups"): **false**. Figure A2 Panel A has two series: "Software-developing startups" and "Other startups". The round-1 singular wording was the right one.
- N10 "applied in the brief": **not fully true** (line 548).
- Claim-check counts: **confirmed exactly**.

## Findings (line numbers at commit 08a527a)

Brief K48 is `evidence/primary/2024-asam-heller-genai-startup-funding.md`. Brief K62 is `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`.

### M3 (material). Brief K62, ALT-5 row (line 454): "Supports (for part of the headline magnitude; weak)" is supported by the shrinking checks alone
- **Defect.** This is the defect class of round-1 M1, introduced by the M2 correction. The "Why" cell cites only the checks that shrink the estimate and the statement that the sign holds. It omits the paper's checks that leave the estimate near the main values.
- **What the original says.**
  - Table C2 (kernels): coding 0.052 to 0.054, project management −0.100 to −0.107 and −0.110.
  - Table C3, MSE-optimal bandwidth: coding 0.043 (80% of 0.054) at ±47; project management −0.100 at ±51.
  - Table C7 (matching): coding 0.038 and 0.042 (70% and 78%); project management −0.099 and −0.083 (99% and 83%).
  - Table C6, 1% winsorisation: project management −0.112, larger than the headline.
- All of these are already in the brief's own findings. The ALT-5 card says the explanation is weakened when the effect "survives credible checks". The current row has no such counterweight.
- **Exact replacement for the K62 ALT-5 "Why" cell** (every figure checked against the original and by script):

  > The card predicts that an apparent effect shrinks under a more credible comparison. In the paper's own tables the coding estimate is 0.032 in the difference-in-discontinuities design (59% of the main 0.054) and 0.023 at the narrower coverage-error-optimal bandwidth (43%); project management is −0.033 (33%) and −0.051 (51%). Against this, other checks leave the estimates close to the main ones: kernels give coding 0.052 to 0.054 and project management −0.100 to −0.110 (Table C2); the mean-squared-error-optimal bandwidth gives 0.043 and −0.100 (Table C3); matching gives 0.038 and 0.042 for coding and −0.099 and −0.083 for project management (Table C7); and winsorisation at 1% gives a larger project-management estimate, −0.112 (Table C6). Effects differ by four proxies the paper calls ability, and the size of the effects relative to the first stage leaves open whether something other than access differs at the threshold. The sign holds and every interval excludes zero in each check, so the source does not show that the whole difference is due to such causes. The support is weak and mixed, as for P-2024-06.

- Update the implementation record's M2 row to match.

### M4 (material). Brief K48: "the developer-count estimate changes little with the attention terms" overstates the contrast with the funding estimate
- **Locations.**
  - The new finding heading ("The developer-count estimate changes little with the attention terms") and its text, around lines 196 to 208.
  - The ALT-5 row (line 498): "the developer-count estimate changes little with the attention terms (Table A15)".
  - The interpretation paragraph near line 437: "changes little with the attention terms (Table A15)".
  - The Table A15 mention at line 549.
- **Defect.** The brief reports the funding estimate falling to "about half" or "about two thirds" under the same attention terms, and counts that as support for ALT-5. The developer-count estimate falls by a similar proportion in like-for-like columns. The paper itself says only that this specification "does not change the implications" and that it observes no "attention-driven effects". It does not say the estimate changes little. The "Against this" side of the ALT-5 row is therefore overstated.
- **What the original says** (script output).

| Column, full or software-startups sample | Funding (Table 4 against Table 2 or 3 baseline) | Developers (Table A15 against Table 3 baseline) |
| --- | --- | --- |
| Attention interaction, full | −3.084 / −4.793 = 64% | −0.442 / −0.579 = 76% |
| Attention interaction, software startups | −2.802 / −3.843 = 73% | −0.442 / −0.568 = 78% |
| March-2023 term, full | −2.526 / −4.793 = 53% | −0.400 / −0.579 = 69% |
| March-2023 term, software startups | −2.637 / −3.843 = 69% | −0.355 / −0.568 = 62% |

  The developer-count estimate keeps the same sign and significance (the software-startups column with the March-2023 term is significant at 10% only). Its attention interaction is not significant in two of three columns.
- **Exact replacements.**
  - Finding heading: "The developer-count estimate stays negative and significant with the attention terms, at about 62% to 78% of the matching Table 3 estimates (favourable to the authors' reading in sign and significance)."
  - Where the same words appear in the ALT-5 row (line 498), replace "Against this, the developer-count estimate changes little with the attention terms (Table A15)" with "Against this, the developer-count estimate stays significant with the attention terms, at about 62% to 78% of its baseline, and the paper finds no significant attention interaction for it in two of three columns (Table A15)". This is a similar proportional fall to the funding estimate, so it counts less against ALT-5 than the funding result counts for it. Keep "weak and mixed" only if the row still states both sides.
  - Interpretation paragraph near line 437: replace "the developer-count estimate changes little with the attention terms (Table A15)" with "the developer-count estimate stays significant with the attention terms, at about 62% to 78% of its baseline (Table A15)".
  - Line 549: replace "The developer-count estimate changes little with the attention terms (Table A15)" with "The developer-count estimate stays significant with the attention terms (Table A15)".

### N14 (non-material). Brief K48, Table A19 finding (around line 218): wrong range endpoint
- **Text.** "the terms for rounds after March 2023 are 0.440 (0.082) to 0.712 (0.110) for the treated group".
- **Original** (Table A19, rendered, p. 74). The four treated-group terms are 0.440 (0.082), 0.331 (0.084), 0.712 (0.110) and 0.682 (0.108), all `***`.
- **Fix.** Replace with "the terms for rounds after March 2023 are 0.331 (0.084) to 0.712 (0.110) for the treated group". The Cox coefficients are log hazards of funding, so positive means sooner; consider adding "(positive means sooner funding)" after "Cox models".

### N15 (non-material). Brief K62 line 548: residual "employees" (round-1 N10)
- **Text.** "two of five authors are employees of Microsoft and GitHub".
- **Original.** The title page gives only affiliations: Sida Peng, Microsoft Corporation; Kevin Xu, GitHub Inc.
- **Fix.** "two of five authors are listed with Microsoft Corporation and GitHub Inc. on the title page". The implementation record says N10 was applied in the brief; it needs no change once the brief is fixed.

### N16 (non-material). Brief K48 line 241: "comparison groups'" in the Figure A2 finding heading (round-1 N3)
- **Defect.** The author introduced the plural. Figure A2 Panel A plots two series, "Software-developing startups" and "Other startups". The body of the finding already says "For other startups".
- **Fix.** Heading: "Raw time to funding: the gap opens mainly through a rise in the comparison group's mean time to funding". In the implementation record's N3 row, delete "with 'comparison groups'' in the plural, because the figure has two comparison groups".

### N17 (non-material). Brief K48: three small wording and locator points in the M1 additions
1. ALT-5 row (line 498): "the paper reads its venture-cycle checks as showing limited sentiment effects on the treated group (§4.3, Table A16, Panel C)". The "limited effects" sentence is in Appendix B.3. §4.3 only refers to Appendix B.3. Replace "(§4.3, Table A16, Panel C)" with "(Appendix B.3, Table A16, Panel C)".
2. The same row: "A smaller significant estimate remains in each check". The Table A8 estimate against non-software startups only (−5.754) is larger than the headline. Replace with "A significant estimate remains in each check".
3. The finding heading "Other checks that keep the funding estimate (favourable to the authors' reading)" covers Table A16 Panel C. That panel replaces the post dummy with venture-cycle measures and does not re-estimate the Copilot effect. Replace with "Other checks the paper reports in support of its reading (favourable to the authors' reading)".

### N18 (non-material). Dependence-note wording (both briefs)
- **Original.** The K48 acknowledgement thanks "Manuel Hoffmann … Frank Nagle" for "valuable comments and discussions". It does not say these are the P-2024-07 authors; the match is by name.
- **K48 fix.** "The acknowledgements thank Manuel Hoffmann and Frank Nagle, the names of two authors of P-2024-07, for comments and discussions."
- **K62 fix** (line 59 to 60). "thank Manuel Hoffmann and Frank Nagle, the names of two of this paper's authors, for comments and discussions. The text of neither paper indicates shared data." This replaces the unqualified "No data are shared."

### N19 (non-material). Brief K48 line 252 (round-1 N4 text): "pre-treatment checks"
- **Original.** Appendix A.1 describes Table A5, Figure A2 and Figure A3 as "additional tests" to "warrant comparability". Figure A2 plots the whole sample period, not only the pre-treatment period.
- **Fix.** Replace "as one of its pre-treatment checks (Appendix A.1)" with "as one of its comparability checks (Appendix A.1)".

### N20 (non-material). Brief K62 Wald paragraph (lines 306 to 314): two precision nits
- 1 − 0.885 is 0.115 (script), not "about 0.11". Replace "about 0.11 or lower" with "about 0.115 or lower".
- Replace "the population mean of 0.434" with "the comparison group's baseline mean of 0.434 (Table 2)", since Table 2's baseline is the ineligible-group mean.

## Checks that found no defect

- **Registry and state.** Both SOURCES rows, REFERENCES entries, the `evidence/primary/README.md` index lines, the front matter and the work record are synchronised. Evidence review is Reviewed brief, integration audit In progress, `Last verified` is `—`, there is no `verification_id`, and `current_use` is `REFERENCES.md`. The registry row's "0.022 to 0.058 in the tables", "listed with Microsoft Corporation and GitHub Inc." and 0.061 (0.023) all match the original.
- **"Listed with".** Matches the title page. CHANGELOG, REFERENCES, the index, SOURCES, the MKT-1 row and the COI item agree. Only line 548 is out of step (N15).
- **Figures.** The Figure 4 and Figure C4 statements match the renders. Figure 4 coding reads about 2.5, 8, 11.5, 9, 6.5, 2.5, 2, 4 percent. Project management reads about −8, −24, −27, −23, −19.5, −9, −9.5, −8.
- **Table C6 values.** All match the original.
- **Source strength.** Round 1's analysis stands. No matrix row is written, so E6 and derived verdicts do not apply, and the E3 cap decision stays with the maintainer.
- **Wording of nulls.** Nonsignificant results are worded as not significant, not as no effect, in the new text, apart from the quoted paper phrases which are attributed.
- **Direction labels.** The K48 and K62 ALT-5 labels are now the same, `Supports (for part of the headline magnitude; weak)`. Their reasons are one-sided in K62 (M3) and overstated on one side in K48 (M4).

## Full-check scope and sampled uses

- **Full check.** Every changed sentence and number in the diff, including both new K48 findings, the revised ALT-5 rows, the Wald paragraph, the Table C6 line, the Figure C4 and Figure 4 additions, the two dependence-note additions, and the registry, index, REFERENCES and CHANGELOG edits.
- **Sample of untouched uses** (chosen by me): K48 Table 2 values, K48 Table 5 values, K48 Table A13 "60% to 65%", K62 Table 3 and Table A7 derived values, K62 Table C8 Panel A values. A defect found in the sample would extend the check to every use; none was found.
- **Cards.** I checked the ALT-5 card against both rows, and the other changed card rows (ALT-3 in K62, MKT-1 in K62, "Cards not applied" in K48) against the figures and the card index.

## Applicable rival selection
Both briefs compare INT-1 and ALT-3 and record `Cannot distinguish`. That comparison was untouched by the corrections. The only changed comparison row is ALT-5 (M3 and M4).

## Review metadata
- Review round: 2.
- `verification_id` confirmed: none; no `Verified` state is proposed.
- **Model-diversity check:** this review does not provide it. I am a Claude-family model and both authors are also Claude-family models. The status for the cluster remains "Model-diversity check unavailable" until a human or non-Claude reviewer covers it.
- Human decision required:
  1. Under the round limit, the maintainer decides how to proceed after this second `Corrections required`: correct (M3, M4 and N14 to N20), accept with a recorded limit, or stop.
  2. Whether M3 and M4 are material. If the maintainer rules them non-material, the remaining items need only the exact fixes above.
  3. The placeholder `independent_review` policy and the E3 cap for P-2024-07, both still open from round 1.
- The work record's `independent_review` value should read `Corrections required` until a review confirms the change.

## Files relevant to this review
- `/tmp/rvw14b/evidence/primary/2024-asam-heller-genai-startup-funding.md`
- `/tmp/rvw14b/evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`
- `/tmp/rvw14b/governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-implementation.md`
- `/tmp/rvw14b/governance/reviews/issue-147-2026-12-16-c2-intake-batch-14-review-1.md`
- `/tmp/rvw14bscripts/cc48.txt`, `/tmp/rvw14bscripts/cc62.txt` (claim_check output)
- `/tmp/rvw14bscripts/recompute2.py` (recomputation script)
- `/tmp/rvw14bscripts/k48/`, `/tmp/rvw14bscripts/k62/` (extractions and rendered pages)
