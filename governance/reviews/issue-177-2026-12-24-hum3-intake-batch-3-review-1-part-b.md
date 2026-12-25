# Issue #177 AC-6, HUM-3 intake batch 3: independent review 1, part B (P-2026-41, P-2026-42)

- Reviewer model ID: claude-sonnet-5-6
- Authors: claude-opus-5-6 (the two briefs) and claude-fable-5-2 (registry rows, indexes, bibliography, changelog, implementation record, index sentences), as stated in the task
- Date: 2026-12-24
- Reviewed head: d5d9268 (`d5d92683c84efc36482d4f015a54885b8f4eec2b`), base 8b861aa
- Worktree: `/tmp/rv177k1`, read-only and clean after the review. Nothing was edited, committed, pushed or commented.
- **Outcome: `Corrections required`** (2 material findings, 4 non-material)

This report carries no user authority. I cannot see the project thread. Statements in the records about the maintainer's approval or decisions are the author's unverified statements.

## Start-of-work declaration (role-scoped reading)

- Active issue: #177 AC-6; master plan #143.
- Role: independent-reviewer.
- Approval: recorded by the author only; not verified by me.
- Flow: review of a Flow A intake, part B.
- Source IDs: P-2026-41, P-2026-42.
- Files in scope: the two briefs, their registry rows, primary index, `REFERENCES.md` and `CHANGELOG.md` entries, and the statements about them in the implementation record.
- Evidence review required: yes. Integration audit: yes; it stays `In progress` and this review does not support `Verified`.
- Content synchronization assessment: yes, as part of the change.
- Substantive-change discussion: none.
- Mandatory playbooks: status model, evidence review, integration audit, independent review, content synchronization, brief and checklist templates, source strength rubric.

## What I read

Read from disk, in full:
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`, `evidence/primary/README.md`, `REFERENCES.md`, `CHANGELOG.md`
- `.claude/agents/independent-reviewer.md` and the skills `independent-review`, `flow-a-intake`, `validator-pitfalls`
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`, `content-synchronization.md`
- `research/hypotheses/HUM-3/card.md`
- the implementation record and both briefs
- both originals, all pages (13 and 14), including tables and footnotes, with the pages carrying figures and numbers rendered

Read as the named sections only, as the task specifies:
- `governance/templates.md`, lines 1-135
- `governance/hypothesis-evaluation.md`, the source strength rubric with Concerns and Caps (lines 454-660)

Not read: `governance/repository-intelligence/agent-context.json`. It cites the two IDs but is a generated projection, and I checked its freshness with RI `verify`. It is not on the task's mandatory list.

## Originals opened

I fetched my own copies into new directories outside the worktree, one try per URL. All fetches succeeded and no refused host was contacted. All four hashes match the implementation record and the briefs.

| Source | URL | PDF sha256 | Text sha256 |
| --- | --- | --- | --- |
| P-2026-41 | https://arxiv.org/pdf/2411.11401v3 | `893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4` | `bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2` |
| P-2026-42 | https://arxiv.org/pdf/2507.13499v1 | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | `f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9` |

The abstract pages show these version histories:
- 2411.11401: v1 18 November, v2 20 November, v3 29 November 2024; no comments, journal reference or DOI.
- 2507.13499: v1 17 July 2025 only; none of those fields.

## Commands and results

Run in a copy of the worktree in my own `/tmp` directory:

| Check | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | "Repository contract passed." |
| `python3 -m tools.evidence_state_check` | "Evidence-state integrity passed." |
| Repository Intelligence `verify` | "Repository Intelligence context is fresh." |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| Gate | not run, as instructed |

`claim_check` (default pdftotext copies) matches the implementation record's table:

| Source | Quotes found / not found | Numbers found / not found |
| --- | --- | --- |
| P-2026-41 | 35 / 0 | 181 / 6 (86% at line 161; 640 and 680 at line 181; 2,110, 2,030 and 2,600 at line 184) |
| P-2026-42 | 35 / 0 | 151 / 1 (181 at line 399, which is the issue number #181) |

The tool does not check the derived, repository-interpretation, HUM-3 or screening sections.

Hand checks:
- **Numbers the tool did not find.** It found only 6 and 1, so I checked all of them, plus numbers in unchecked sections. The "about" values read from Fig. 5 and Fig. 6 of P-2026-41 are correct, as are the Fig. 3 Venn sums (484, 371, 407).
- **Numbers the tool did find.** I checked more than 15 per brief that the HUM-3 sections rest on. These covered Tables I and III-V and pages 6, 8 and 9 of P-2026-41, and Tables 1, 3, 4 and 5 and page 10 of P-2026-42. All match.
- **Derived values.** I recomputed them by script and all reproduce: the odds ratios and intervals, time ratios, kept shares and line shares for P-2026-41, and the intervals, differences, z and p values, standard errors and gains for P-2026-42.
- **Locators.** Page locators in both briefs are consistent with per-page text.
- **Screening differences.** More than five entries checked against `candidates.json`; they are accurate.
- **Duplicates.** No other registered version of either work was found.

## Findings

### Material

**M1. A source strength statement is not supported by the original.**

File `evidence/primary/2024-tufano-deep-learning-code-reviews.md`, *Source strength*, "Measurement validity" item (starts at line 331).

Present text:
> Time comes from editor logs with possible interruptions, 13 of 72 points were removed by judgment, and "time reviewing" is defined differently in Table II (page 5, without writing) and in §III-C (page 8, without running the program or tests).

The original does not differ between the two places:
- Table II, page 5: "The time spent on the actual code to review (i.e., excluding the time spent writing the review, or running the program)". §II-D on page 6 says the same.
- §III-C, page 8: "the time spent on the code to review (i.e., not including running the program or the tests)", with writing listed as a separate third measure.

Both therefore exclude writing and running.

Exact replacement for the whole item (the mark stays Major and the counts are unchanged):
> - Measurement validity: Major concern. Time comes from editor logs with possible interruptions, and 13 of 72 points were removed by judgment. "High-severity" means injected by the authors, and rater agreement on severity is 0.315. "Valid" means kept. Focus on provided locations is not measured per reviewer. Identification of a known injected issue, inspected by two authors, is the soundest measure.

**M2. A rival explanation is favoured on non-significant results.**

Same file, paragraph "**Source hypothesis comparison.**" (lines 298-308). It contradicts the table row at line 296, which gives ALT-6b `Cannot distinguish`.

Present text:
> The source finds, for one tool given to the receiver, no detected change in time or in injected issues found and more reported issues of lower average rated severity. This leans towards ALT-6b for this tool in this setting, but the intervals and missing estimates leave room for a useful gain or a loss.

Exact replacement:
> The source finds, for one tool given to the receiver, no detected change in time or in injected issues found, and more reported issues; the additional issues ChatGPT recommended were rated less severe on average than the injected ones. This is compatible with ALT-6b for this tool in this setting and does not decide it: the differences in time and injected issues are non-significant, and the interval for detection and the missing time estimates leave room for a useful gain or a loss.

### Non-material

**N1.** `evidence/primary/2025-maddila-ai-assisted-fixes-review-comments.md`, line 302, HUM-3 table, "Prediction 4" row. The direction cell is `Cannot distinguish`, while the row's own reason says "the gradient is not tested". Other briefs with no contrast use `Not applicable`. Replace the cell `Cannot distinguish` with `Not applicable (not measured)`; the reason text can stay.

**N2.** Same file, line 196, inconsistency item 4. Page 10 lists three p-values without naming their measures.
- Present: "4. TimeSpent in Experiment 2: p = .66 (Table 4) and p = 0.67 (page 10)."
- Replace with: "4. TimeSpent in Experiment 2: p = .66 in Table 4; page 10 lists three p-values without naming their measures, and the second is p = 0.67."

**N3.** `CHANGELOG.md`, line 6. The wording can be read as a comparison of shown against collapsed, which was not tested.
- Present: "and AI-generated fixes for review comments shown or collapsed for reviewers (P-2026-42)."
- Replace with: "and AI-generated fixes for review comments, shown to or collapsed for reviewers, each against no AI fixes (P-2026-42)."

**N4.** `governance/reviews/issue-177-2026-12-24-hum3-intake-batch-3-implementation.md`, *Duplicate and version check against the registry* (starts at line 49). It omits P-2026-08, which shares authors and the grant and matters for independence. The brief does record it.
- Present: "P-2026-41 shares three authors (Tufano, Martin-Lopez, Bavota) and one grant (Swiss National Science Foundation 219294) with the registered P-2026-38; they are different studies."
- Replace with: "P-2026-41 shares three authors (Tufano, Martin-Lopez, Bavota) and one grant (Swiss National Science Foundation 219294) with the registered P-2026-38, and two authors (Tufano, Bavota) and the same grant with the registered P-2026-08; they are different studies."

### Optional observations (not findings)

- The P-2026-41 brief omits the authors' statement about lower variability in issue types between reviewers, and that adding severity to the logistic model changed nothing.
- P-2026-42 has further small internal inconsistencies that the brief does not list: §5.2 "3.5pp", §1.2 "4 pp and 1.25 pp", §9 "19%" and "28%", and "9pp" in the abstract against "~8" in §5.3.

## Judgment calls in the implementation record

I concur with these:
- **P-2026-41 design class.** Quasi-experimental is right, because random assignment is not stated.
- **Selection marks.** Major for P-2026-42 is right. Minor for P-2026-41 is acceptable, and changing it would not change the derived strength.
- **P-2026-42 conflict-of-interest mark.** Minor is consistent with the rubric and with the P-2026-33 brief: the paper names no product, and no cited page shows Meta selling tools of this kind. The E3 cap question stays with the maintainer.
- **P-2026-42 part 2 and prediction 1.** `Cannot distinguish` is right.
- **Other marks.** Confounding, transparency, measurement, precision and per-result counts for P-2026-42 are consistent.
- **Derived values.** All reproduce.

The ALT-5 `Cannot distinguish` row for P-2026-42 is acceptable. I found no direction in either brief that is too weak.

States (`Reviewed brief`, integration audit `In progress`, `Last verified` empty, placeholder `independent_review`) are allowed, match earlier intakes and pass the evidence-state check. Apart from the findings above, the registry rows, index entries, bibliography entries, changelog statements and implementation record statements about these two sources match the briefs and originals.

## Limits

- The maintainer decisions and approvals recorded in the change are unverified, and I did not read the issue thread on GitHub.
- I did not open the replication package.
- I did not check conference pages, so publication venues remain unconfirmed.
- Part A of the batch (P-2026-39, P-2026-40) was not reviewed here.
- Authors and reviewer are all Claude models, so this is not a check by a non-Claude model or a human.
- No verdict on the hypothesis is assigned.

## Outcome

`Corrections required`: M1 and M2 are material. N1 to N4 are non-material.
