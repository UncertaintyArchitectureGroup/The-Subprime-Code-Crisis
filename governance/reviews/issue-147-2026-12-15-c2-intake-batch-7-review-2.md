# Issue #147, C2 intake batch 7: independent review 2

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent and had no access to the author's working notes or scripts.
  - Disclosure: the attribution reminder in this environment carries the session URL `session_01K7YjB1KYFN27bYPXvtxJa3`. That is the same parent session as the author and as review 1.
  - I am a different model from the author, who is named in the briefs as Claude Fable 5.2. I am the same model as the review-1 reviewer. I did not see review 1's notes or scripts, and I worked only from its committed record.
- **Date:** 2026-12-15.
- **Commit reviewed:** `a020e14`, detached in `/tmp/review147q`. HEAD was confirmed as `a020e14…` and the working tree was clean.
  - Base: `022a710`.
  - Previous reviewed head: `d8dc4f2`.
  - The corrections reviewed are `git diff d8dc4f2 a020e14`.
- **Flow:** Flow A (Add source) for P-2026-24 (K41) and P-2026-25 (K42).
- **Review round:** 2.

## Materials opened

**Rules read:**
- `AGENTS.md`: independent review, the state model, the Flow table and the round limit.
- `governance/independent-review.md` in full.
- `governance/evidence-review.md`.
- The source strength rubric in `governance/hypothesis-evaluation.md` and the record template in `governance/templates.md`.
- These cards in `report/appendices/mechanism-hypotheses.md`:
  - The DES-1 card text, including "Static complexity alone measures neither human load nor money-valued debt".
  - The DEBT-1 card in full. Its "Changed lines, short-term rework and throwaway code are not debt stock" is verbatim at line 2284 f.
  - ALT-1, ALT-3 and ALT-5 as the briefs use them.
- The K41 and K42 register entries.
- `governance/reviews/issue-147-2026-12-15-c2-intake-batch-6-review-2.md`, for the record's shape.

**Repository files:**
- The review-1 record in full.
- The full diff `d8dc4f2..a020e14`.
- Both briefs in full at HEAD.
- The two `evidence/SOURCES.md` rows, the two `evidence/primary/README.md` lines, the two `REFERENCES.md` entries and the `CHANGELOG.md` entry.
- The "Correction round 1" section of the implementation record and the work-record diff.

**Originals (untrusted; read with `python3 -I`; scripts in `/tmp/rv7b/`):**
- **K41** (`/tmp/rev7/k41/k41.flow.txt`, plus `k41.txt` for line-break checks), read in full:
  - §1 (lines 120–160).
  - Table 2 and its note.
  - §3.2 and §3.3 with Tables 3 and 4 and the captions of Figures 1 and 2.
  - The RQ1 Summary.
  - The RQ3 Summary, §6.1 to §6.5, §7 and §9, Data Availability and the Acknowledgement.
- **K42** (`/tmp/rev7/k42/k42.flow.txt`), read in full:
  - §4.2, §4.3, §4.4 and §4.5, including tracker accuracy.
  - The window paragraph of §4.8.
  - §5.2: retention, Steps 1 to 5 and Table 6.
  - §7.2 with Table 10, the piecewise results and the per-agent results.
  - §9.2 with Table 14.
  - §10.1 with Figure 10 and Table 16.
  - §11.2, §11.5, §12.2, §12.3 and §12.4.
  - The Figure 1 text layer, at "(100 by two raters)".
- I did not re-read sections that are unaffected by the corrections and that review 1 had confirmed, except where task (b) led me to them.

**Recomputed:**
- **Quotations.** `/tmp/rv7b/q.py` runs a normalised substring check: NFKC, quotes and dashes unified, whitespace collapsed, and a lenient pass that ignores line-break hyphenation. It ran over both briefs, with front matter and code spans stripped, against the `flow`, `txt` and `abs` files.
  - Every quotation added or changed in `a020e14` is verbatim.
  - The strings the check did not find are of three kinds:
    - repository phrases;
    - quotations split by `pdftotext` hyphenation ("supervised-assistant", "human-supervised"), which I checked by eye;
    - the DEBT-1 and DES-1 card sentences, which are in the hypothesis register.
- **Locators.** I checked every new locator by hand against the section headings:
  - K41: §3.3 Calendar time; §3.3 Attribution, file history and repository activity; §3.3 Task type; §6.2; RQ1 Summary; §6.1; §9.
  - K42: §4.3; §4.5; §5.2; §6.2; §7.2; §9.2; §10.1; Table 6; Table 16; Figure 6b; §4.8; §11.5; §12.2; §12.3.
- **Arithmetic** (`python3`):
  - 1,816 / 2,070 = 87.7%.
  - 36,537 / 87,634 = 41.7%.
  - 85 / 88 = 96.6%; 151 / 166 = 91.0%; 143 / 166 = 86.1%.
  - 10 / 171 = 0.058; 161 / 215 = 74.9%.
  - 0.38 / 0.008 = 47.5.
  - The Table 10 sums 24 / 19 / 22.
  - The K42 §5.2 sample shares for the 26,963 lines: 56.3 + 20.5 + 11.8 = 88.6%.
- **Transcribed numbers.** Every number added in the correction matches the papers:
  - K41: 0.70 [0.57, 0.84], 0.73 [0.58, 0.92], 0.61 [0.44, 0.84] and 133 PRs; 0.88 [0.79, 0.98] and 0.81 [0.70, 0.93]; 0.77 [0.61, 0.96]; 35.6% and 24.1%; 12.0% and 9.6%; Table 3 Devin "Line, unweighted" 1.06 [0.65, 1.71].
  - K42: 0.765; 0.742 [0.487, 0.967]; 88.8%, 88.2% and 90.4%; 1.20 [0.67, 2.15] and 0.45 [0.23, 0.90]; 1.736 [1.11, 2.71] and 1.440 [1.01, 2.05]; p = 0.008 to 0.040, 0.052, 0.046 and ≥ 0.21; 2.8 and 42.0 days; 14 of 20 and 6 of 20; 37.7%; 93.3%; 26,963.

**Checks on `a020e14`:**
- `python3 -m tools.repository_validator` reported "Repository contract passed."
- `python3 -m tools.evidence_state_check` reported "Evidence-state integrity passed."
- `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify` reported "Repository Intelligence context is fresh."
- `git diff 022a710 a020e14 -- report protocols` is empty (0 bytes).
- The front matter of both briefs and the work record carry `independent_review = "Corrections required"`. That is now the true outcome of review 1, and both say that a repeat review is pending. `Last verified` is `—` and no `Verified` state is proposed.

## Outcome

**Confirmed**

No material finding remains. The non-material findings below should be corrected before merge, but they do not prevent `Confirmed`.

## Review-1 findings

| Finding | Status | Assessment against the original |
| --- | --- | --- |
| M1 (K41: post–16 May 2025 result omitted) | Resolved | The new findings bullet quotes §3.3 Calendar time verbatim and gives the authors' reading verbatim. The Repository interpretation, the ALT-5 row, the registry row ("among pull requests merged from 16 May 2025 Devin lines are also modified later (0.61, 0.44 to 0.84; 133 pull requests)") and `REFERENCES.md` now carry it. "From 16 May" matches "on or after May 16, 2025". The merge-month caveat (0.96 [0.74, 1.24]) is kept. |
| M2 (K42: "structural definition only") | Resolved | The heading is now limited to "all lines, each line counted once". The §6.2 quotation is unchanged and verbatim. The §7.2 quotation on 0.765 is verbatim. "Holds with file covariates (0.742 [0.487, 0.967])" matches §7.2 and §11.2. |
| M3 (K42: adverse Devin results understated) | Resolved | The DES-1 row and the source hypothesis comparison now state the hunk result (1.56 [1.07, 2.28]) and the eight-month-cohort line results (1.704 [1.00, 2.90]; 1.717 [1.010, 2.916]), with "lower bound about 1.00". They also state the full-window permutation result and the within-repository null. The new §10.1 bullet is verbatim and flagged post hoc, and §4.8 does say "We added the window dimension after seeing the results of the other dimensions". The Table 6 block estimates are correct. The Repository interpretation adds that these comparisons mix project and agent differences (§7.2). No "survives its own checks" wording remains. |
| N1 (K41: "every line counts once") | Resolved in the brief, not in the registry | The Repository interpretation is fixed. The registry row still says "unweighted, no line-level difference is significant" (see N-a). |
| N2 (K41: §6.1 half-quoted) | Resolved | Both sentences are quoted verbatim. The kappa 0.38 note correctly says "its keyword rules", meaning P-2026-25's own rules. |
| N3 (K41: "any design") | Resolved, but the correction overstates one part | The registry row now says "in the paper's line-level designs". The unweighted Devin hunk estimate is a real contradiction. The 12.0% against 9.6% is not (see N-c). On that point I partly disagree with review 1. |
| N4 (K41: derived explanations) | Resolved | The Table 2 note is quoted verbatim. The tier model and per-agent model of §3.2 are offered as a possible explanation, hedged correctly, since the tables do not say which model they report. |
| N5 (K41 registry: unnamed group) | Resolved | The row now says "the supervised-assistant estimate". |
| N6 (K41: file-history adjustment omitted) | Resolved, with a wording error in the new heading | The quotations are verbatim. The heading attributes part of the difference to task type, which the paper says does not explain it (see N-b). |
| N7 (measurement consistency) | Resolved, with a locator and scope slip | The K41 Measurement item now rests on the tracker, attribution and classifier, and the proxy point is recorded as fit. See N-d on "§4.5" and "26,963 such lines". The Major rating is defensible. |
| N8 (K42: cross-paper comparison) | Resolved | The comparison is now like for like with K41 Table 3 "Line, unweighted": Devin 1.06 [0.65, 1.71] against 1.059 [0.409, 2.076]. |
| N9 (K42: "not discussed", "lower bound") | Resolved | Both quotations are verbatim, at §12.2 and §12.3. "Lower bound" is removed. |
| N10 (K42: human-baseline labelling) | Resolved | The text now matches §4.3: rules for the 35 bot PRs, the 30 empty-description PRs and the no-signal PRs; 26 by hand; 100 labelled from their pages. Figure 1's "(100 by two raters)" is cited in the reporting gap. |
| N11 (K42: early period and self-modification) | Resolved | The §5.2 quotation and the §7.2 piecewise values are correct, and "across repositories" is right for both. The §9.2 quotation, the 14 of 20 and 6 of 20, the §11.5 conjecture and the 37.7% figure are all correct. "Nearly always" matches §9.2's "almost always". See N-f on the new heading. |
| N12 (DEBT-1) | Resolved | K41 has a DEBT-1 `Context` row and K42's DES-1 row names DEBT-1. The card quotation is verbatim. `Context` is a fair direction: the source measures exactly what the card says is not debt stock. |
| N13 (conflict of interest) | Unchanged, as review 1 accepted | It remains a question for the maintainer. |
| N14 (K42 locators, "for Devin") | Resolved | The window is in §4.5 ("Observation window"). "For Devin" is added. See N-e on the new human-supervised clause. |

## New findings

### Material

None.

### Non-material (they do not prevent `Confirmed`)

**N-a. K41 registry row: "unweighted, no line-level difference is significant" is still too general.**
- **Where:** `evidence/SOURCES.md`, P-2026-24 row. The findings bullet heading "Without PR weighting no difference is significant (null)" in the K41 brief has the same problem.
- **Source:**
  - §3.3, Task type: "Without weighting, the supervised-assistant difference is now significant (0.77 [0.61, 0.96])." This estimate is within repository and task type, at line level.
  - The paper's own "without weighting, no difference is significant" (§3.3, Weighting) refers to the Table 3 designs.
- **Correction:** in the registry row, write "unweighted, no line-level difference is significant in the main designs (one exception within repository and task type)", or similar. In the bullet heading, add "in the Table 3 designs".

**N-b. K41: the heading "File history and task type explain part, not all, of the difference" is wrong about task type.**
- **Source:**
  - §3.3, Task type: within repository and task type, the supervised-assistant HR is 0.77 [0.65, 0.91]. "The difference therefore does not come from the tasks that the supervised assistants are given."
  - §7, Internal validity: stratifying by task type "leaves the supervised-assistant difference unchanged".
  - Only file history explains "about a quarter".
- **Correction:** for example, "File history explains about a quarter of the difference; task type does not explain it". The body of the bullet is correct.

**N-c. K41: the 12.0% against 9.6% within two weeks is presented as contradicting "in any design we examined". It is weaker than that, and the paper does comment on it.**
- **Brief:** "this unweighted hunk estimate, and the 12.0% against 9.6% of lines modified within two weeks for Devin, are in the other direction, and the paper does not reconcile them with that statement."
- **Source:**
  - The 12.0% and 9.6% are descriptive PR-weighted shares with no test (§3.3).
  - The design estimate for that period is null: in the piecewise split, "Devin does not differ from human code in any period" (§3.3).
  - §6.5 offers a reason: "which may reflect when its PRs were merged".
  - The unweighted hunk estimate, 1.24 [1.00, 1.53] with p = 0.049, is a genuine counter-example.
- **Correction:** keep the hunk sentence. Describe the 12.0% against 9.6% as a descriptive share that is not tested, while the within-repository Devin HR for days 0 to 14 is null and §6.5 attributes the share to merge timing.

**N-d. K41 Measurement item: wrong locator, and "such lines" is too broad.**
- **Brief:** "P-2026-25 §4.5 puts its 'modified' claims at 93.3% correct and finds 26,963 such lines".
- **Source:**
  - The 93.3% is in §4.5.
  - The 26,963 is in §5.2, Step 1. It counts the lines the earlier tracker records as modified that identity tracking finds retained, on all 854,139 lines including vendored code.
  - In a sample of 1,000 of those lines, 88.6% were renamed, moved or copied, and 2.9% were "changed only on a side branch". So not all of them are "such" (moved or renamed) lines.
  - K41 §7 itself says its tracker "follows the lines of a renamed file". K42 §4.5 says that tracker runs "without rename or copy detection". The brief adopts K42's account without noting the conflict.
- **Correction:** write "(P-2026-25: 93.3% of its 'modified' claims correct, §4.5; 26,963 lines it records as modified are retained under identity tracking, most of them renamed, moved or copied, §5.2)". Add a half-sentence noting that the two papers describe the tracker's handling of renamed files differently.

**N-e. K42 Repository interpretation: "not its direction" omits the paper's stated exception.**
- **Brief:** "for human-supervised code they change the size and significance of the effect, not its direction."
- **Source, §10.1:** "Apart from the two specifications that combine hunk units with line-number tracking, no specification reports human-supervised code modified sooner under any estimator, and 42 of its 44 point estimates lie below 1." Table 10 shows one within-repository "sooner" verdict under repository clustering.
- **Correction:** add "apart from two specifications that combine hunk units with line-number tracking (§10.1)".

**N-f. K42: the heading "In the first month neither tier is ahead of human code" softens an adverse descriptive result.**
- **Source, §5.2:** "lines of both tiers are modified slightly sooner than human lines". The across-repository piecewise HR for days 0 to 30, 1.20 [0.67, 2.15], is not significant.
- **Correction:** for example, "In the first month both tiers are modified slightly sooner than human code (descriptive; not significant)".

## Not checked

- Plotted values that are not printed as numbers (K41 Figure 2; K42 Figures 4, 6, 7, 9 and 10 beyond their printed counts and captions).
- Reference lists.
- Both replication packages.
- K41 v1 and v2, and K42 v1. No version comparison was made.
- Venue acceptance.
- The JSON content of `agent-context.json`, beyond the `verify` result.
- Whether the committed review-1 record matches what reviewer 1 delivered.
- Unchanged brief text that review 1 confirmed and that the corrections did not touch. I read both briefs in full once more, but re-checked against the originals only the passages listed under "Originals" above.

## Human decision required

None for this round. The N13 conflict-of-interest question from review 1 remains with the maintainer.

Confirmed
