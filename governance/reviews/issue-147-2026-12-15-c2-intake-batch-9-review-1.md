# Issue #147, C2 intake batch 9: independent review 1

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`). I ran as a read-only subagent launched from the author's parent session. I had no access to the author's notes or scripts.
  - Disclosure: the attribution reminder in this environment carries the session URL `session_01K7YjB1KYFN27bYPXvtxJa3`, the same parent session as earlier batches. The briefs name the author as Claude Fable 5.2, a different model. I ran in a separate context.
- **Date:** 2026-12-15.
- **Commit reviewed:** `66a80ce` on base `8bec611`, in the detached, clean worktree `/tmp/review147t`.
- **Flow reviewed:** Flow A (Add source) for P-2026-28 (K40) and P-2026-29 (K64).
- **Review round:** 1.
- **Rules read:**
  - `AGENTS.md` in full.
  - `governance/independent-review.md` and `governance/evidence-review.md` in full.
  - From `governance/hypothesis-evaluation.md`: "Compare explanations" and the source strength rubric, including item 6, "A missing or unstated item counts as `Major concern`", the derivation and the caps.
  - From `governance/templates.md`: the source strength checklist, the source hypothesis comparison and the independent review record.
  - `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`.
  - From `report/appendices/mechanism-hypotheses.md`: the DES-1/DES-2 node text, and the ALT-1, ALT-3, ALT-5 and DEBT-1 cards.
  - Register entries K40 and K64 in `issue-147-2026-12-01-c2-candidates.json`.
  - Batch 8 reviews 1 and 2 (precedent, including N7 and N10).
  - For consistency: the strength items and direction rows of the P-2026-24 to P-2026-27 briefs, and the strength items of P-2026-23 and of the Tufano brief (K18).
  - The P-2025-12 brief, for the He et al. figures.
  - The batch 9 implementation record and work record, which I read only after my own reading of the originals. I relied on them for no fact.
- **Originals opened by the reviewer:** I treated all files as untrusted. Python ran with `-I`, from scripts in `/tmp/rv9/`, with paths passed as arguments.
  - **K40** (`/tmp/rev9/k40/`):
    - `paper.pdf`: arXiv 2606.13298v1. `pdfinfo` gives 16 pages. sha256 `9f883d4c236362e8f7ed951dd9741be31e4bd756b744087cd43a2e2360d0d6d7`. Both values match the implementation record.
    - I read `k40.flow.txt` in full: Abstract, §1–§7, Tables 1–2, the captions and printed axis values of Figures 1–4, Data Availability and references 1–41. I also made my own `pdftotext -raw` extraction.
    - There is no acknowledgement, funding or conflict statement.
    - `k40.abs.txt`: v1 only (Thu 11 Jun 2026). The comment states acceptance at SEAA 2026 and the LNCS proceedings.
  - **K64** (`/tmp/rev9/k64/`):
    - `paper.pdf`: arXiv 2611.01265v1. `pdfinfo` gives 8 pages. sha256 `dff03619855f2037bf652f4541299b40a3a3a3a44ec04797a0e28845c97f49dd`. Both values match. The PDF metadata CreationDate is 3 Nov 2026; the arXiv stamp is 31 Oct 2026.
    - I read `k64.flow.txt` in full: Abstract, §1–§7, Tables 1–2, the Figure 1 caption and references [1]–[16].
    - I read §3 again from my own `pdftotext -raw` extraction of page 3, which separates the two columns correctly, and §4 from a `-layout` extraction of page 4.
    - There is no acknowledgement, funding, conflict or data statement.
    - `k64.abs.txt`: v1 only (Sat 31 Oct 2026). Comment: "Accepted at the 2nd Joint Workshop on AI for Software Engineering (JAWS 2), co-located with ASE 2026, Munich, Germany".
- **Recomputed by script:**
  - **Quotations.** `/tmp/rv9/qcheck.py` does a normalised substring check: NFKC, unified quotes, dashes and minus signs, collapsed whitespace, and a second pass that ignores line-break hyphenation. It ran against flow, layout, raw and abstract text.
    - Every quotation of either paper in both briefs is verbatim.
    - The strings not found are repository text only: "Accept for Flow A", "May weaken DES-1 at the architectural-smell level", "May support DES-2", "arXiv v1, 3 November 2026" (all present in the register), and the DES-1/DES-2 card sentences (present in the register file).
    - I checked every locator by hand.
  - **K40 arithmetic** (`/tmp/rv9/calc.py`):
    - 100×(exp(β)−1) for every Table 1 and Table 2 coefficient and interval. Results:
      - raw count +1.09% [−8.10%, +11.19%]
      - LOC +12.76% [+4.24%, +21.97%]
      - ASD −6.74% [−11.04%, −2.27%]
      - smells per package −3.13%
      - stale N=94 −4.05%
      - strict-log −12.98%
      - Lee bounds −2.26% and −9.93%
    - The raw-count interval rebuilt from its SE: 0.0108 ± 1.96×0.0486 = [−0.0845, 0.1061].
    - Sample counts: 74, 77, 16.1%, 17.8%, 14.4%, 80.8%, 11.99 snapshots per repository; tool counts 90 and 74.
    - 0.0108 − 0.1201 = −0.1093.
    - Contamination: −6.7/0.911 = −7.35, and on the coefficient −7.38%. Both round to −7.4.
    - Wald χ²(5) = 1.64 gives p = 0.896.
    - +30% on the count scale: z = (ln 1.3 − 0.0108)/0.0486 = 5.18.
  - **K64 arithmetic:**
    - 22.5%, 45.0%, 27.5%, 65.0%; 22 of 40; 2 and 7 of 19.
    - Two-sided Fisher exact by hypergeometric enumeration: 9/40 vs 18/40 gives p = 0.0576; 7/21 vs 11/21 gives p = 0.350.
    - For information: "Acceptable" 7/21 vs 13/21 gives p = 0.121.
  - **Transcribed numbers:** I checked every number, interval and count in both briefs, both registry rows, both index lines, both `REFERENCES.md` entries and the `CHANGELOG.md` entry against the papers' tables and text.
- **Checks run on `66a80ce`:**
  - `python3 -m tools.repository_validator`: "Repository contract passed."
  - `python3 -m tools.evidence_state_check`: "Evidence-state integrity passed."
  - RI `verify`: "Repository Intelligence context is fresh."
  - `git diff 8bec611 66a80ce -- report protocols` is empty.
  - The worktree is clean.
  - Prior-use search: `git grep -i` at `8bec611` over `report/`, `README.md`, `protocols/`, `REFERENCES.md`, `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md` and `DOCTRINE.md`. Search terms: "2606.13298", "2611.01265", "Mining Architectural Quality", "Agentic AI Adoption", "Bounding Coding-Agent", "Boundary Contract", "Larsen", "Moghaddam", "Heeyong", "Eun,", "Seungyeon", "Hyejee", "Youngeun", "Sukhyun", "Hyewon", "KPMG", "architectural smell" and "Arcan". There was no hit, which matches both briefs.
  - Not run: the unit tests and the Repository Gate.
- **Full-check scope and sample:** no matrix row, verdict or report use is added, so nothing is load-bearing in the M4 sense. I checked every finding, quotation, number, direction row, comparison and strength item in both briefs, and every summary surface. No sampling was used.

## Outcome

**Confirmed**

No finding below misleads a reader about what either source shows, its strength or its direction. The non-material findings are offered as corrections the author may make before final verification. Two items are for the maintainer (N6 and N7, both on conflict-of-interest readings).

## Material findings

None.

## Non-material findings

**N1. P-2026-28, the +30% yardstick in the Repository interpretation is statistically sound but not like-for-like.**
- **Brief text:** "it shows that an increase of the size this paper cites from He et al. for code-level warnings (+30%) is unlikely for architectural smells over this window."
- **Source:**
  - Table 2: raw smell count 0.0108, 95% CI [-0.0845, 0.1061], which is about −8.1% to +11.2%.
  - §2.3: He et al. report "+30% static-analysis warnings and +41% complexity".
  - §5.2: "He et al.'s [20] raw-count SonarQube metrics show warning growth (+30%) exceeding LOC growth (+28.6%)".
- **Assessment:**
  - "Unlikely" is a sound, even cautious, reading. +30% lies about 5.2 standard errors above the point estimate, far outside the 95% interval.
  - That reading depends on the model and on the retained panel. The Lee attrition bounds are reported for density only, not for counts.
  - The comparison is with a different construct (code-level warnings) in a different sample. The P-2025-12 brief records that He et al.'s +28.6% is lines added (a velocity measure), and that with controls for codebase size they found no significant adoption effect on warnings. So the yardstick is weaker than the sentence suggests. The brief does not repeat the paper's §5.2 conflation of lines added with LOC, which is correct.
- **Correction:** replace the sentence with:
  > "so it does not show that smells stay level. An increase of +30%, the size this paper cites from He et al. for a different measure (code-level static-analysis warnings, §2.3) in a different sample, lies well outside the interval; that figure is a reference size, not a like-for-like comparison. The closer yardstick is this paper's own code growth (+12.8%), and whether smells kept pace with code is what the density estimate tests (−6.7%), which under worst-case attrition cannot be distinguished from zero (§6)."

**N2. P-2026-28, "concentrated among the largest projects" is applied to all 29 lost repositories. The paper says it of the 24 lost in the Arcan analysis.**
- **Locations:**
  - Source strength, Selection: "29 of 180 matched repositories were lost, more from the treatment group (16 against 13) and concentrated among the largest projects".
  - Registry row: "29 of 180 matched repositories were lost, concentrated among the largest".
- **Source, §6:** "(5 controls dropped pre-Arcan for insufficient git history; 24 repositories, 16 treatment and 8 control, lost during Arcan analysis to JVM memory limits, concentrated among the largest projects)".
- **Correction:**
  - Selection: "29 of 180 matched repositories were lost, more from the treatment group (16 against 13); the 24 lost in the Arcan analysis (16 treatment, 8 control) were 'concentrated among the largest projects'".
  - Registry: "29 of 180 matched repositories were lost (16 treatment, 13 control); the 24 lost in the Arcan analysis were concentrated among the largest projects".
  - The brief's findings bullet, DES-1 row and Repository interpretation already say this correctly.

**N3. P-2026-28, the ALT-3 row attributes a DES-1 phrase to the ALT-3 card.**
- **Brief text:** "The card's "purposeful added functionality" is one reading of faster code growth without more smells".
- **Register:** "purposeful added functionality" appears only in DES-1 ("Alternatives include purposeful added functionality, architecture simplification, better tools and effective existing boundaries"). ALT-3 speaks of "broader work, useful experiments or different counting practices".
- **Correction:** "Broader work or added functionality (ALT-3; DES-1 also lists "purposeful added functionality" among its alternatives) is one reading of faster code growth without more smells; what the added code does is not examined."

**N4. P-2026-28, the dependence note states as fact that the repositories differ, which the paper does not establish.**
- **Brief text:** "The authors, the repositories (Java projects chosen for this study) and the outcome (Arcan architectural smells) are different from both; the two earlier papers are cited, not re-used."
- **Source:**
  - §2.3: "We follow their mining design one abstraction level higher".
  - §3.2: the detection markers include Cursor files.
  - §2.1: "Any detection strategy based on repository artifacts (including ours and He et al.'s [20])".
  - No statement about sample overlap.
  - The paper also cites the Stack Overflow 2024 survey [35] (registered as P-2024-01) in §2.1.
- **Precedent:** batch 8 N7.
- **Correction:** "The authors and the outcome (Arcan architectural smells) differ from both. The repository sample was drawn for this study (Java only, with its own detection patterns); the paper does not report whether any repositories overlap with the earlier samples. The two earlier papers are cited; their data are not re-used. The paper also cites the Stack Overflow 2024 survey (P-2024-01) for background ("AI tools are now used by 63.2% of professional developers", §2.1)."

**N5. P-2026-28, the Repository interpretation uses a causal verb without its assumptions.**
- **Brief text:** "the six months after a repository first shows signs of agentic tool use brought faster growth in code and in packages than in matched repositories".
- **Source, §6:** "the treatment may capture a modernization bundle … unobserved time-varying changes could confound the estimate."
- **Correction:** "in the six months after a repository first showed signs of agentic tool use, code and package count grew faster than in matched repositories (a difference-in-differences estimate under the assumptions the authors state in §6)".

**N6. P-2026-28, conflict of interest: my reading, and why the question is not moot here.**
- **Brief text:** `No concern`, "the paper has no funding or conflict statement".
- **Source:** university affiliations only. I confirmed there is no funding, acknowledgement or conflict statement. Arcan is a third-party tool, used in its trial edition.
- **My reading:** item 6 asks "whether the producer sells a product or service that the result promotes". The stated affiliations answer it, and nothing the authors offer is promoted. So `No concern` is defensible, as in batches 6–8.
- **Why it matters here:** unlike K43 in batch 8, the reading can change a derived strength. K40 is quasi-experimental with one major concern, so it is `Moderate` with direct fit. Under the strict reading ("A missing or unstated item counts as `Major concern`") it has two major concerns and is `Weak` whatever the fit. The current `Cannot distinguish (indirect; weak)` rows are unaffected.
- **Correction:** add to the item:
  > "Under the strict reading of the rubric this unstated item would be a second major concern, which would make the derived strength Weak even with direct fit; the reading is open for the maintainer."
- The maintainer question left open since batch 5 M3 remains open.

**N7. P-2026-29, the gold records and the patch coding are attributed to the authors on five surfaces. The paper does not say who prepared or checked them.**
- **Locations:**
  - Brief, Measurement validity: "Gold records and patch coding are the authors' own".
  - Brief, Repository interpretation: "with tasks, gold records and patch coding of their own" and "passed the authors' strict review".
  - Registry: "pass the authors' strict review".
  - Index: "more patches passing the authors' review".
  - `REFERENCES.md`: "on tasks and review records of their own".
  - `CHANGELOG.md`: "the agent's patches pass the authors' review more often with it".
- **Source:**
  - §4.2: "We construct eight recurring maintenance-task groups", which supports authorship of the tasks.
  - §4.2: "A separate gold record specifies the expected maintenance outcome".
  - §7: "patch coding was manually verified by an evaluator, but the pilot does not include independent double coding". No author is named for either.
- **Correction:** use "the study's" for "the authors'" in the registry, index, `REFERENCES.md` and `CHANGELOG.md` ("review records prepared within the study").
  - Measurement validity: "Gold records and patch coding were prepared within the study, and the paper does not say by whom;".
  - Interpretation: "with tasks they constructed, and gold records and patch coding prepared within the study by people the paper does not name".
- The `Major concern` stands unchanged.

**N8. P-2026-29, a measurement point is missing: both the contracts and the gold edit targets come from the study's own repository knowledge.**
- **Source, §3.2:** "The reusable maintenance knowledge is prepared separately from the task-specific gold evaluation records and is not derived from generated patches." Who prepared each is not stated.
- **Correction:** add to Measurement validity:
  > "The knowledge base from which contracts are generated and the gold records that define the expected edit targets were both prepared within the study; the paper states they were prepared separately (§3.2) but not by whom, so part of the edit-selection gain may reflect repository conventions encoded in both."

**N9. P-2026-29, "Nothing was executed" and "patches not executed" go beyond §7.**
- **Locations:**
  - Interpretation: "Nothing was executed, so "acceptable" is a reviewer's judgment".
  - Strength: "patches were not executed".
  - Registry: "patches not executed".
- **Source, §7:** "patch outcomes are assessed using predefined patch-based evaluation records rather than full execution of the repository's test suite." Whether any tests ran during the agent's session is not stated.
- **Correction:**
  - Interpretation: "The patches were assessed against predefined evaluation records, not by running the repository's test suite (§7), so "acceptable" is a judgment of a patch against a checklist."
  - Strength: "patches were not assessed by running the test suite".
  - Registry: "patches not assessed by running the test suite".

**N10. P-2026-29, small wording points.**
- **Concept:** the Interpretation says "one concrete form of an architectural boundary for agents and shows that … supplying it changed what the agent edited". The paper's concept is an "operational boundary" (§1: "this gap concerns an operational boundary rather than repository access alone"), and there was one run per task.
  - **Correction:** "one concrete form of what the authors call an operational boundary for agents, and reports that, in one setting and with one run per task, supplying it changed what the agent edited".
- **F1 is not a frequency:** the Interpretation says "matched the expected edit scope more often", and the registry says "selects the expected edit scope more often (macro F1 …)".
  - **Correction:** use "more closely" in both places.

## What I checked and found correct

- **Identity and versions:**
  - Titles, authors and affiliations (SDU for K40; KPMG Korea for all six K64 authors).
  - Single arXiv versions with the dates as stated, the SEAA and JAWS 2 acceptance statements, and the register's 3 November date recorded alongside 31 October.
  - Page counts and sha256 prefixes match the implementation record.
- **Quotations and numbers:** every quotation from either paper is verbatim, and its locator is correct. Every number on every surface matches the papers. Both "Derived calculations" sections reproduce exactly, including the exponentiated intervals and the two Fisher p-values. The Fisher tests are correctly labelled as ignoring the task pairing.
- **K40 completeness and balance:**
  - The favourable-looking density fall, the null count with its interval, the adverse unstable-dependency count signal (with and without Holm correction), the coupling and package results, the per-type density results, pre-trends, attrition with the Lee bounds, stale-snapshot sensitivity, contamination and the exploratory per-tool split are all reported.
  - Nonsignificance is never read as equivalence. The headings say "null; not equivalence", and "What the source does not establish" excludes equivalence.
  - The authors' interpretation is quoted and separated from the findings.
- **K40 directions:**
  - DES-1 and ALT-1 `Cannot distinguish (indirect; weak)` follow the cards and are consistent with batches 7–8.
  - K40 differs from those batches in that it measures DES-1's intermediate link (dependencies and coupling) as well as output, and it finds no detectable rise. In `AGENTS.md` terms that is closer to an absent trigger than to an observed trigger with an absent endpoint. It limits where DES-1 could apply over six months without weakening its effort claim, and the Why text and the comparison ("narrows the size of any early structural effect without deciding between the two") convey this.
  - ALT-3, ALT-5 and DEBT-1 `Context` are justified.
- **K40 strength:**
  - The design class is quasi-experimental, as the rubric names staggered DiD.
  - Selection `Major` is correct (the authors' "most serious concern").
  - Confounding, Measurement, Precision and Transparency `Minor` are defensible and consistent with earlier DiD and paired-design briefs.
- **K64 completeness and balance:**
  - Favourable results, the 22/40 strict failures, the localization limit, boundary-caused failures, the advisory nature of the contract, the unreported protected-artifact edits and the undefined "Acceptable" row are all reported.
  - "Twice as often" (18/9) and "more than half … failed" (22/40) are exact.
- **K64 directions:** DES-2 `Cannot distinguish (indirect; weak)` is consistent with the batch 7–8 rule for proxies. DES-1, ALT-1 and ALT-5 `Context` are justified.
- **K64 design class:** I agree with `quasi-experimental`. The paper describes "a within-task controlled comparison" in which the researchers vary only the contract (§4.3). That is a comparison, so `descriptive, survey or case study` does not fit, and it matches the Tufano (K18) precedent. With five major concerns the derived strength is `Weak` either way.
- **K64 major concerns:** all five are correct under the rubric. Conflict of interest `Major` follows item 6 plus the unstated rule: company authors evaluate their own method, and whether the firm sells it is unstated.
- **States and scope:**
  - `Reviewed brief` / `In progress` / `—`, with `Current use` = `REFERENCES.md`, in both briefs and both registry rows.
  - No report, protocol, verdict, matrix or `Verified` change.
  - The work record's surfaces and changelog decision are consistent with the diff.
  - The prior-use search result is as stated, and all three checks pass.

## Limits of this review

- **Not read or checked:**
  - The K40 replication package.
  - Plotted values that are not printed: the K40 Figure 2 per-type intervals and the Figure 3–4 curves.
  - The image content of K64 Figure 1.
  - The SEAA and JAWS 2 published versions.
  - The content of `agent-context.json`, beyond the RI `verify` result.
- **Read only as text:** the He et al. (P-2025-12) figures used in N1 were taken from the registered P-2025-12 brief, not from its original.
- **Version currency:** this rests on the abstract pages supplied on disk. I did not use the network.
- **Not run:** the unit tests and the Repository Gate.
- **Possible shared blind spots:** I am a Claude-family model launched from the author's parent session, so I may share blind spots with the author. This round includes no model-diversity check.
