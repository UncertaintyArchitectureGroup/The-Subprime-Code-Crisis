# Issue #236: what the briefs of P-2026-12 left out for REV-1 and TST-2, report 1 of 8 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the look at the originals that the rule *What a brief leaves out* of `governance/hypothesis-evaluation.md` asks for before a matrix is labelled, here for the rows of TST-2 and of the two parts of REV-1. A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-tst2-rev1-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-tst2-rev1-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-12

## 1. What was opened and searched

- Records: AGENTS.md; the section "Consistent and Not informative" and "What a brief leaves out" of governance/hypothesis-evaluation.md; the REV-1 and TST-2 pre-registration records; the brief. All from /tmp/look236r13-1.
- Original: arXiv 2607.01904v4, 19 pages (SHA-256 3a72cd95..., the hash the brief gives). Text extracted with `pdftotext -layout` and read from page 1 to page 19, appendices A to F included (reference pages 11 to 13 only skimmed). Pages 3 to 9 and 14 to 19 opened as images; Figures 6, 7 (with inset), 8, 9, 10 and 12 also enlarged. Tables I to XIII and footnotes 1 to 6 checked.
- Code: the clone at /home/user/cmustrudel/2x-mandate (head eb56575), read as text: README.md (from the paper-to-script table on), R/data_layer.R, R/figure_data.R, R/03_rq3.R, the review and overview-figure parts of R/04_figures.R, and the title-style part of R/05_supplement.R. Nothing was run.
- Not opened: the other R scripts in full, reproduce.Rmd, earlier versions of the paper.
- Values read off figures are approximate. No finding below rests on one.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| REV-1 second part, neighbour N1 (share of human review); also comparator AI-labelled vs other PRs | By the code, the "Human Review Coverage" outcome of Table IV (-0.016 pooled, -0.002 post-mandate) counts any event that is not from a flagged account as human: `human = !is_automated` and `human_rev = any(human & identity != pr_author)`. Templated events are not excluded, although the paper marks an event as automated also when "its body matches a templated-tool pattern" (p. 4). | Code: R/data_layer.R section 2; R/03_rq3.R sections (1) and (4). Paper: p. 4, Table IV (p. 9) | Says that the comment counts of Table IV include templated events. Says nothing of the kind about the coverage row. |
| REV-1 second part, outcome (b) and neighbour N2 (later fixes; reverts) | Table XI, counts per developer by type, with calendar-month effects ("+Mo. FE"): bug fix +0.22** (baseline model +0.48***); revert +0.06, no mark (baseline model +0.23**). So the rise in bug-fix PRs is detected under month effects and the rise in revert PRs is not. | Table XI, p. 18 | Gives bug fixes 2.6x and revert PRs "1.4x against 1.8x" (values at April 2026 usage). Does not give either month-effects coefficient, or say that the revert rise is not detected with them. |
| REV-1 second part, neighbour N2 (later fixes, as a stand-in) | "Within author and month, AI-labeled PRs are 10 percentage points more likely to have a classifiable title (78% versus 63%)". "Among classifiable titles, however, AI-labeled PRs remain 8 percentage points more likely to be fixes post-mandate". For PRs without the label, the fix share is "15% in both the first half of 2024 and the first half of 2026". No test is printed. This is the share of PRs that are fixes; the source does not say that the fixes repair AI-authored changes. | Suppl. E-B, p. 18 | Not recorded. The strength section quotes only that AI tools "write more regular titles than developers do". |
| REV-1 second part, outcome (a) rework; ALT-3 and ALT-5 reading of the longer times | "The delay does not appear to reflect rework or evasion: buggier PRs would go through more review rounds, and PRs merged with less scrutiny would draw less human review, yet review rounds are flat and AI-authored PRs are no less likely to receive a human review (Table IV)." | p. 9, section IV-C b | Gives the two null results, and the authors' reading of comments without rounds as "more reviewer engagement". Does not record the authors' statement about rework behind the delay, or their reasoning. |
| REV-1 first part, outcome (review elapsed time) | "We interpret beta1 as the total effect of a developer's adoption, including the changes in that developer's work that follow from it, such as larger PRs that take longer to review (Table I)." (symbol transliterated) | p. 5, section III-C | Gives the Table I coefficient (+0.111*). Does not record that the authors read it as part of the effect of adoption, through larger PRs. |
| REV-1 first part, outcome (robustness of the per-PR times) | Review lead and total cycle effects "are larger and more stable across model variants than the comment effect". The variants are not shown in v4. | p. 9, section IV-C b | Not recorded. |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| TST-2 exposure (element 3, automation of checking); REV-1 second part, N1 and the capacity question (ALT-1: did checks do the rest) | The paper calls the series "automated AI review" (about 19% to about 84%), and Figure 6 "AI review bots". By the published code the series is the share of PRs with any automated review or comment event: `is_auto = is_automated OR is_templated`, `share_auto = mean(has_auto)`, with no filter for AI reviewers. The paper's own list of bots in the review rows is "AI reviewers and deploy, coverage, and policy bots" (about 38% of review rows). The "82% of PRs received an automated review" figure is computed the same way (`auto_rev = any(!human)`). So by the code neither number is shown to be a share with AI review. | Code: R/figure_data.R (rev_raw, pr_flags, monthly_metrics); R/03_rq3.R sections (1) and end. Paper: pp. 3, 5, 9; Figure 6, p. 8 | Repeats "automated AI review" rose from about 19% to about 84%, and the 82% figure. The list of paper-code differences does not include this one. The 38% is given without the kinds of bot. |
| REV-1 second part, neighbour N2 (reverts) and N1 (merge and revert series) | The text says the revert share declined "company-wide (Figure 8)". By the code Figure 8 is drawn from the estimation-sample frame (`make_overview(fig_ov, ...)`, where `fig_ov` holds only PRs of authors with at least 3 active months), as Figures 6, 10 and 12 are. Footnote 5 also says that the "other overview figures" are computed on the estimation sample. | p. 9 text; footnote 5, p. 6; Figure 8, p. 9. Code: R/04_figures.R (make_overview); R/figure_data.R (fig_ov) | *Further results* heads the row "Reverts and merges, company-wide". The section on the frames of the other series does not give a frame for Figure 8 (merge and revert rates). |

## 4. Data or code that the source links

- **Code:** https://github.com/CMUSTRUDEL/2x-mandate (Data Availability, p. 11). The brief says that it was opened: read on 2026-12-27 at commit eb565755, nothing run. It holds no data and no output, so it can show no value on review time, waiting, quality, checking effort or detection that the paper does not print. It does show how series are built (section 3 above). It computes, without giving values, a company-wide cross-check of review shares, merge rate and revert rate (R/03_rq3.R section 2); with the data this would show whether the Figure 8 decline holds company-wide.
- **Supplement:** "the extended version on arXiv", https://arxiv.org/abs/2607.01904. It is inside the PDF read here (pp. 14 to 19). The brief records the v4 PDF as read.
- **Data:** none. "The data analyzed in this study are proprietary and cannot be shared." The brief says so.

# 5. What I could not decide

- **Revert coefficient against revert rate.** Table IV prints -0.059*** (pooled) and -0.067*** (post-mandate) for P(is a revert) in a linear probability model, that is 6 to 7 percentage points. Figure 8 puts the overall revert share at about 1.5% to 3.6% a month from January 2025, and Table XI gives 0.7 revert PRs against 21.2 PRs per developer-month (about 3%). With AI-labelled PRs at 30.2% of all PRs, a simple difference of that size would need a higher overall share than these. A within-author, within-month estimate on merged PRs is not a simple difference, so I cannot say that it is an error. The source does not explain it, and the brief records the coefficients without this note. It bears on neighbour N2.
- **Whether the automated share is mostly AI review in fact.** Section 3 says only what the published code does. The code is a simplified rendering, and the input export may have held other flags.
- **The Table XI and title-check results as N2.** A count or share of bug-fix PRs is a type mix. Whether it is a "later fix" in the record's sense is for the labellers.

# 6. What I could see of earlier judgments

- The REV-1 record names P-2026-12 among sources "which have a row" in both parts; the TST-2 record says that its brief gives no judgment for TST-2. No direction, code or strength.
- Brief, "Hypothesis cards this source bears on" and the integration-audit sections: say that rows exist in HUM-3, COD-1, COD-2, REV-1 and REV-2 (counts of rows) and that one dated HUM-3 entry names this source's remedy row. No labels seen.
- Brief, "Source strength": marks and design class per named result, not per row.
- Brief, "Repository interpretation": interpretive sentences on load, thinner review, waiting and quality.
- AGENTS.md, the rules section and the records: general rules; no label for this source.
- From background: nothing about how any row of this source was labelled.
- Note: my model ID is the one the records name for the red team that read drafts of both pre-registration records, and the one the brief names for some reviews. I have no memory of that work.

Model ID: claude-sonnet-5-6
