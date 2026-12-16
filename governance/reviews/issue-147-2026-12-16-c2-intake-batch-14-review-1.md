# Independent review record: issue #147, C2 intake batch 14 (P-2024-06 and P-2024-07)

Filed verbatim from the reviewer's report by the calling session on 2026-12-16. The reviewer ran as the `independent-reviewer` role in a clean read-only worktree at the reviewed commit. Nothing below this paragraph was edited.

## Header
- Issue: #147 (C2 intake, batch 14). Live plan: #143.
- Flow reviewed: Flow A (add source).
- Reviewed commit: d0fc48600c7bba21e7cb542ea2eca50327d0fa39. Base: origin/main 17701c6. Review date: 2026-12-16. Review round: 1.
- Primary authors:
  - claude-opus-5-5 wrote the two briefs.
  - claude-fable-5-2 wrote the registry rows, index, bibliography, changelog, implementation record and work record.
- Independent reviewer: this session, model ID claude-sonnet-5-5 (Sonnet 5.5). I am neither author model.
- Access to author notes: none. I used only the diff, the repository files and the originals.
- Review mode: read-only. I did not edit, commit, push, check out or comment on GitHub. I used no subagents and no network.

## Outcome: Corrections required

There are 2 material findings (M1, M2) and 11 non-material findings (N1 to N11). I found no verification-state, registry, hash or arithmetic defect. Every derived number reproduces. Every quote claim_check tested was found.

## Scope and what I read

**Read in full:**
- `AGENTS.md` (511 lines), `DOCTRINE.md`, `GLOSSARY.md`
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `templates.md`
- `evidence/README.md`, `evidence/SOURCES.md` (all 165 lines)
- both briefs, the implementation record, the work record
- the diffs of CHANGELOG, REFERENCES and `evidence/primary/README.md`
- the K48 and K62 entries in `governance/reviews/issue-147-2026-12-01-c2-candidates.json`

**Read in part (declared):**
- `governance/hypothesis-evaluation.md`, lines 454 to 633 only. This covers the source-strength rubric, the E3 cap and derived verdicts E1 to E8.
- `report/appendices/mechanism-hypotheses.md`: H0-A, the Competing explanations section with ALT-1 to ALT-6, INT-1, COD-1, REV-1, MKT-1, HUM-1, HUM-2 and the start of HUM-3. I did not read the whole file.

**Originals opened.** Both are untrusted data. Python that read them ran with `python3 -I`, and my scripts are in `/tmp/rvw14scripts/`.
- `/tmp/rvw14src/k48/ssrn-4877505.pdf` (74 pages). sha256 `ead389dd...f8e54c8b`, which matches the registry prefix. Extracted-text sha256 `bae2cdaee1bb500a9f26411c4f742057d95da8c687f64c2458ff8aa762e110df`.
- `/tmp/rvw14src/k62/ssrn-5007084.pdf` (75 pages, "This version: April 18, 2025", HBS WP 25-021). sha256 `d303f013...0b290f35`, which matches the registry prefix. Extracted-text sha256 `a5b2dd87335b7c5d064da4ce3b31718e60343f8fc693877927e84e3ea260db3c`.

**Figures rendered at 110 dpi and viewed:**
- K48: Figures 5 and 6 (pages 32 and 33), A2, A3, A4, A5 and A8.
- K62: Figures 1 to 6 (pages 37 to 42), A2, A3 and C4.
- Not viewed: K62 pages 59 (C1) and 61 (C3) were rendered but I did not look at them. I checked their values from the printed tables and from Figure C4.
- Not viewed: K48 page 32 holds Figures 3 and 4. I checked their reported values (3.1 vs 2.3 developers, t = 6.624) against the printed text only.

## claim_check (E7), run from `/tmp/rvw14`

I ran it on both briefs, on the same five sections: research question/design/population; directly observed findings; source-author interpretation; source strength; limitations, conflicts and external validity.

| Brief | Quotes | Numbers found | Numbers not found |
| --- | --- | --- | --- |
| K48 | 40 found, 0 not found | 270 | 39 |
| K62 | 40 found, 0 not found | 301 | 43 |

Disposition of the not-found numbers:
- **K48 (39 numbers).** All are values read off Figures A2, A3, A4, A5 and 6. I checked every one against the rendered figures and all match. This covers the A4 event study, the A3 pre-trends, the A5 cohort coefficients (+14 to −11), the Figure 6 repository means and the A2 indexed series. The Figure 6 interval overlap up to 2021Q4, and the separation from 2022Q1, are correct.
- **K62 (43 numbers).** These are figure reads, derived values, and the "04" of the source ID P-2026-04.
  - Figure reads, all checked against the rendered figures:
    - Fig 2 fitted lines: about 8 and 2 days.
    - Fig 3 fitted gap: about 0.03 and −0.035.
    - Fig 4: coding quarters 1 to 8 at +2.5, 8, 11.5, 9, 6.5, 2.5, 2.5 and 4%; project management at −8, −24, −27, −23, −19.5, −9, −9.5 and −8%.
    - Figs 5 and 6, A2 and A3 (−26.5, −22, +6).
    - C4 linear coding 0.045, 0.047, 0.027, 0.036, 0.029; project management −0.117, −0.134, −0.114, −0.100, −0.090.
    - C4 quadratic coding 0.025, 0.033, 0.062, 0.042, 0.050; project management −0.076, −0.080, −0.115, −0.132, −0.142.
  - Derived values: "above 400" comes from 435.7 and 557.5, and −33.3% is computed.

## Recomputation (`/tmp/rvw14scripts/recompute.py`, `python3 -I`)

All derived numbers in both briefs reproduce.
- **K48:**
  - 18.5%, 23.1%, 19.6%, 13.5%, 19.9%, 20.3%
  - exp(0.294) = 1.342 and exp(0.429) = 1.536
  - 34.9%, 8.9%, 44.5%, 9.1%
  - confidence intervals
  - shares left: 45.3%, 53.0%, 64.3%, 23.0%, 59.1%
  - subgroup z-scores: 1.47, 0.93, 1.49, 0.60
  - group sizes: 3,707 (17.0%), 4,814, 13,313; 18,542/21,834 = 84.9%
- **K62:**
  - 12.4%, −24.9%; share sums 0.010 and 1.004
  - Wald ratios 0.885 and −1.64
  - F values 19.2, 7.0 (6.6 to 7.5 with rounding), 244, 324
  - exp-based 62.3%, 44.3%, −8.3%, −10.8%; the printed −9.1% and −12.0% equal the negated exp(+x)−1
  - 13.8 repositories; 19.0%, 22.5%, 1.41%
  - −13.6%, −33.3%; −79.3%, −49.1%; 0.18%
  - Figure 4 mean 7.75% (quarters 1 to 4)
  - diff-in-discontinuities ratios 59% and 33%; optimal-bandwidth ratios 43% and 51%

## Check commands (from `/tmp/rvw14`, `PYTHONDONTWRITEBYTECODE=1`)
- `python3 -m tools.repository_validator`: "Repository contract passed."
- `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify`: "Repository Intelligence context is fresh."
- `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base 17701c6 --head HEAD`: "Repository Gate passed."
- `python3 -m unittest discover -s tests -p 'test_*.py'`: Ran 298 tests, OK. One stderr line ("No such file or directory ... missing.md") is an expected test-fixture message.
- `git status`: clean. HEAD is `d0fc486`.

## Registry, metadata and synchronisation: no defects
- **State.** Both SOURCES rows read Reviewed brief / In progress / `—`, with `Current use` = `REFERENCES.md`. The brief front matter matches (`integration_audit = "In progress"`, `last_verified = "—"`, `current_use = ["REFERENCES.md"]`, no `verification_id`). The states are consistent with `governance/status-model.md`.
- **IDs and hashes.** P-2024-06 and P-2024-07 are unique. Their year follows the first-posting year in the Candidate Register, the same practice as P-2024-05. The sha256 prefixes in the SOURCES rows, REFERENCES and briefs match the actual files.
- **SOURCES row numbers.** Every number traces to the original: −4.793 (0.669); −3.843 (0.690); −0.579 (0.133); −2.169 (0.836); −3.084 (0.800); −2.020 (0.665); 0.061 (0.023) on 0.100; 0.054 (0.002) at 12.4%; −0.100 (0.002) at 24.9%.
- **Other uses.** No use exists outside this batch's files. The only other mention is "Hoffmann et al." in the Chen–Stratton brief (appendix row A9, "Not used"), and it is described correctly.
- **Cross-source dependence claims** are verified:
  - P-2024-05 dates Copilot's launch to October 2021.
  - P-2025-20 uses PitchBook.
  - The Hoffmann paper cites Yeverechyahu and Peng et al.
  - Sam Boysel is also an author of P-2026-16.
- **Hypothesis directions** follow from the cards:
  - K48: INT-1, ALT-1, ALT-3, ALT-4, H0-A, HUM-1, MKT-1.
  - K62: INT-1, ALT-1, ALT-2, ALT-3, COD-1, H0-A, REV-1, HUM-1, HUM-2, MKT-1.
  - The exceptions are ALT-5 (M1, M2).
- **Wording of nulls and silence.** Nonsignificant results are worded as "not significant / not an equivalence test", not as "no effect". Silence is worded as "not reported in the text read". Findings, source-author interpretation and repository interpretation are kept apart.
- **E6 and derived verdicts.** E6 blind double rating and derived verdicts do not apply, because no matrix row was written.

## Source strength (rubric in `governance/hypothesis-evaluation.md`)
- **K48.** The brief records four major concerns (selection, confounding, measurement, transparency), precision as minor, and conflict of interest as "No concern". The result is Weak whether or not COI is counted as major. I agree.
- **K62.** The brief records five major concerns (confounding, measurement, precision, COI, transparency). The result is Weak regardless of the E3 cap. Precision "Major" stretches the rubric, because the paper does report narrow uncertainty and the problem is unstated clustering and mismatched F-statistics and stars. At Minor the strength would still be Weak. So the maintainer's E3 decision does not change the derived strength.
- **E3 facts in the K62 brief.** They are accurate and complete: Peng at Microsoft, Xu at GitHub, GitHub financial and administrative support, proprietary GitHub data "in collaboration with GitHub", HBS funding "in part", no COI statement, and no statement of who ran the analysis. The one wording issue is N10.

## Judgment on the "Corrections required" placeholder
The authors put `independent_review = "Corrections required"` in the work record before any review existed.
- It is acceptable as a disclosed, conservative placeholder. It fails safe, it blocks Verified and the Gate's Verified transition, it is disclosed in three places, and the validator has no "pending" value.
- It should not be endorsed as a standing rule. It is a governance gap, not a blocker for this PR.
- This review is round 1. The placeholder is not a counted "Corrections required" round.
- The value must be replaced after this review. If the corrections below are applied, it should read per the outcome of the re-review.

## Findings

Line numbers refer to commit d0fc486. "Brief K48" is `evidence/primary/2024-asam-heller-genai-startup-funding.md`. "Brief K62" is `evidence/primary/2024-hoffmann-generative-ai-nature-of-work.md`. I rechecked the line numbers just before writing. For M1 and M2 I give the location and the exact content to add. The author must locate the existing ALT-5 table row text, which I did not re-grep.

### M1 (material). Brief K48: ALT-5 "Supports (weak)" rests on one-sided reporting of the robustness checks
- **Location.** Brief K48: the robustness findings (around lines 230 to 260, including line 241), the "paper's own checks cut" sentence around line 402, and the ALT-5 row of the hypothesis table.
- **Defect.** The brief reports only that the funding-time estimate shrinks under the investor-attention controls and sample cuts. It omits the paper's own checks that favour the authors' reading. The omission makes ALT-5 look better supported than the paper shows.
- **What the original says.**
  - Appendix B.3, Table A15: the developer-count estimate survives attention controls. The estimates are −0.442 (0.164), −0.442 (0.171), −0.400 (0.179), −0.355 (0.186, significant at 10%), −0.458 (0.175) and −0.500 (0.192). The first is about 76% of the baseline −0.579.
  - The paper says "we do not observe attention-driven effects" for developers.
  - §4.3 says "we find no significant effects of the market sentiment on employment dynamics".
  - Table A16, Panel C (IPO, acquisitions, VC-sentiment interactions): the authors read the positive interactions as showing limited sentiment effects on software-developing startups.
  - Table A19 (Cox with attention): Developer×Post 0.221 (0.062), 0.213 (0.063), 0.205 (0.078), 0.233 (0.078); OtherSoftware×Post 0.021 (0.060), 0.023 (0.060).
  - Table A8, Panel A, columns I and II (treated vs non-software only): −5.754 (0.849) and −5.099 (0.803).
- **Fix.**
  1. Add a finding bullet: "Developer-count estimate under attention controls. The estimate stays between −0.355 (0.186, 10% level) and −0.500 (0.192), against −0.579 (0.133) at baseline (Table A15, Appendix B.3). The paper states that it does 'not observe attention-driven effects' for developers, and finds 'no significant effects of the market sentiment on employment dynamics' (§4.3)."
  2. Add a second bullet with the Table A16 Panel C, Table A19 and Table A8 Panel A columns I and II values above, each with its locator.
  3. Amend the ALT-5 "Why" cell to: "The funding-time estimate shrinks under investor-attention controls and sample cuts, but the developer-count estimate is robust to attention controls (Table A15) and the paper finds limited sentiment effects (§4.3, Table A16). Weak, mixed support." Keep the label "Supports (weak)" only if this wording stays. Otherwise use "Mixed (weak)".

### M2 (material, or non-material at the maintainer's discretion). ALT-5 label inconsistent between the two briefs
- **Location.** Brief K62: the ALT-5 row of the hypothesis table (labelled "Context" in the table around lines 437 to 446). Brief K48: ALT-5 "Supports (weak)".
- **Defect.** The two briefs treat the same kind of observation differently. K62's own repository interpretation shows its estimate shrinking under the paper's more credible comparisons and optimal bandwidths, which is the observation ALT-5 predicts. The figures are: diff-in-discontinuities 0.032 and −0.033 (59% and 33% of main); CER-optimal bandwidth 0.023 and −0.051 (43% and 51%); and an unexplained gap relative to the first stage.
- **Fix.** Change K62's ALT-5 to "Supports (for part of the headline magnitude; weak)" and cite those figures in the "Why" cell. Alternatively, explain in the K48 and K62 "Why" cells why the two differ. After M1, K48's own label is defensible. The implementation record asked me to challenge it, and I find it defensible only with M1's amendment.

### N1 (non-material). Brief K48 line 23 and CHANGELOG line 5: "each finding carries a locator and a verbatim quote"
- **Original.** At least five K48 findings carry no quote: fewer developers, the fixed-age count, raw time to funding, the event study and the subgroup sizes.
- **Fix.** Replace with "each finding carries a locator and, where possible, a verbatim quote". The K62 brief already says "where possible".

### N2 (non-material). Brief K48: table page locators are off by one
- **Original.** The printed footer page of Table 1 is 25 (PDF page 26). Table 2 is on printed page 26, Table 3 on 27, Table 4 on 28 and Table 5 on 29. I confirmed this by per-page extraction.
- **Fix.**
  - line 148: "Table 2 (p. 25)" becomes "Table 2 (p. 26)"
  - line 162: "Table 3 (p. 26)" becomes "Table 3 (p. 27)"
  - line 180: the Table 4 page becomes "p. 28"
  - line 269: "(p. 28)" becomes "Table 5 (p. 29)"

### N3 (non-material). Brief K48 line 210: interpretation inside a finding heading
- **Text.** "Raw time to funding: the gap opens mainly because other startups became slower".
- **Fix.** Replace with "Raw time to funding: the gap opens mainly through a rise in the comparison group's mean time to funding".

### N4 (non-material). Brief K48 line 217: "The paper does not discuss this figure beyond its caption"
- **Original.** Appendix A.1 cites Figure A2 as one of its pre-treatment checks ("Second, Figure A2 plots the raw data on key funding outcomes…").
- **Fix.** Replace with "The paper cites this figure only as one of its pre-treatment checks (Appendix A.1) and does not discuss its post-release pattern."

### N5 (non-material). Brief K48 line 241 and line 402: incorporation-cohort fixed-effects result is not like-for-like
- **Defect.** "to about a quarter with incorporation-cohort fixed effects" is presented as one of the shrinkage checks supporting ALT-5. That specification replaces the time-of-funding fixed effects. The brief itself says the monotonic cohort fall may be mechanical, from truncation at 2023Q3.
- **Fix.** Remove it from the ALT-5 shrinkage list and from the "paper's own checks cut…" sentence at line 402. Alternatively, label it "a different specification (cohort fixed effects replace time-of-funding fixed effects), which may be mechanical".

### N6 (non-material). Dependence note omits shared acknowledgements
- **Original.** K48's acknowledgements thank Manuel Hoffmann and Frank Nagle, who are authors of K62. They are commenters, not shared data.
- **Fix.** Add one sentence to the K48 dependence note, and ideally to K62's: "The Asam and Heller acknowledgements thank two authors of P-2024-07 (Hoffmann and Nagle) as commenters; no data are shared."

### N7 (non-material). Brief K62 line 437 (ALT-3 row): "lower shares of review and most issue events"
- **Original.** Figure 5: of the issue events, only request review, subscribe and assigned fall. Label, reopen, create and delete-comment are about 0. Merged and closed rise (+0.008 and +0.009).
- **Fix.** Replace with "lower shares of review requests, issue subscriptions, assignments and pull-request reviews".

### N8 (non-material). Brief K62 line 303: Wald-ratio wording "neither is possible for a share"
- **Original and recomputation.** The project-management ratio of −1.64 is impossible for any share, since it exceeds 1 in magnitude. The coding ratio of 0.885 exceeds the headroom (1 − 0.434 = 0.566) only if compliers' baseline equals the population mean. It is possible if compliers' baseline is at or below about 0.11.
- **Fix.** Replace with "the implied project-management change (−1.64) is impossible for any share; the implied coding change (0.885) exceeds the available headroom if compliers' baseline equals the population mean (0.434)". Apply the same change in the Derived calculations and Repository interpretation sections.

### N9 (non-material). "coding 0.022 to 0.054" and "varies by a factor of more than two"
- **Locations.** Brief K62 around line 188, the SOURCES P-2024-07 row, the CHANGELOG entry, the `evidence/primary/README.md` index line, and implementation record line 179.
- **Original.** The upper end 0.054 is the main estimate, not the checks' maximum. Table C6 (1% winsorisation) gives 0.058. Figure C4 quadratic at 100% bandwidth is about 0.062.
- **Fix.** Replace with "coding 0.022 to 0.058 in the tables, about 0.02 to 0.06 in Figure C4". The "more than twofold" claim still holds.

### N10 (non-material). "Employed by" wording for Peng and Xu
- **Locations.** Brief K62 lines 508 (COI) and the E3 facts, the SOURCES P-2024-07 row ("work for", also line 446 of the brief), the CHANGELOG ("employed"), and implementation record line 134.
- **Original.** The paper lists only affiliations on the title page: Peng with Microsoft Corporation, Xu with GitHub Inc. It never says "employed".
- **Fix.** Replace with "Sida Peng is listed with Microsoft Corporation and Shuyi Xu with GitHub Inc. on the title page". The sentence "two of whose authors work for the tool's vendor" becomes "two of whose authors are listed with the tool's vendor (Microsoft, GitHub)". Apply the same change in the other files.

### N11 (non-material, optional). Brief K62: Figure C4 and Table 2 / C3 disagreements
- **Original.** Figure C4's linear project-management estimate at 100% bandwidth is about −0.114, against Table 2's −0.100. Figure C3 prints coding 0.0508, but C4 Panel B at 100% is about 0.062.
- **Fix.** Add one line: "Figure C4 at 100% bandwidth reads about −0.114 for project management and about 0.062 for quadratic coding, against −0.100 (Table 2) and 0.0508 (Figure C3). The paper does not reconcile these."

### N12 (non-material, optional). Brief K62: Figure 4 text vs figure
- **Original.** The text says the third-quarter coding peak is "up to 10%". The figure shows about 11.5%.
- **Fix.** Add "(the figure reads about 11.5%)".

### N13 (non-material, optional). Brief K48: "Cards not applied" list is incomplete
- **Fix.** Add COD-1 and REV-1 (not applicable) and any other cards the brief did not address, so the list is exhaustive.

## Hypothesis-card checks and open points
- ALT-5 is the only card where I disagree with a label (M1, M2).
- The cards I could not fully check are those outside the parts of `mechanism-hypotheses.md` that I read (see "Read in part"). Those include ALT-6 and HUM-3 beyond its start. The briefs' use of them should be spot-checked at the re-review.

## Model-diversity check
This review does not provide the cluster's model-diversity check. `governance/independent-review.md` requires a human or a non-Claude model. I am a Claude-family model (claude-sonnet-5-5), and both authors are also Claude-family models. The status is "Model-diversity check unavailable" until a human or non-Claude reviewer covers the cluster.

## Human decision required
- No maintainer decision is needed for source strength, because both sources are Weak without the E3 cap.
- The maintainer should decide the placeholder policy as a governance gap. It does not block this PR.
- The maintainer should decide whether M2 is material.

## Next step
Apply M1, M2 and N1 to N10, and optionally N11 to N13. Re-run the validator, evidence-state check, Repository Intelligence verify, Gate and unit tests, and request re-review. After that review, replace the `independent_review` placeholder in the work record with the real outcome.
