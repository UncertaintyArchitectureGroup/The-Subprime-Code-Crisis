# Issue #236: what the briefs of P-2026-16 left out, report 11 of 11 (2026-12-31)

Owning issue: [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236). This is the one-time look that the maintainer approved on 2026-12-31 for the sources of HUM-3 and REQ-1 (rule *What a brief leaves out*). A session of `claude-sonnet-5-6` wrote the report to a file; it wrote none of the rows of these sources and worked from copies without the labels ([task texts, copies and passages](issue-236-2026-12-31-look-tasks.md)). No line of the report was changed. The [implementation record](issue-236-2026-12-31-look-implementation.md) says what was taken over from it. Paths that begin with `/tmp/` or `/home/` name working directories of that session's machine.

# The report (`claude-sonnet-5-6`)

# P-2026-16

## 1. What was opened and searched

- Original: `/mnt/project-files/source-originals/P-2026-16-linux-foundation-2026-10.pdf`, 37 pages. PDF page numbers match the printed page numbers.
- Read the `pdftotext -layout` text from first page to last, and looked at every page as an image (pp. 1-37; pp. 9-11 again at 170 dpi; pp. 3, 5, 7, 29, 36, 37 as one montage). This covers Figures 1-35, Table 1, footnotes 1-11, the methodology table and the back matter. There is no appendix and no questionnaire.
- Link annotations listed with `pdfinfo -url`. No link was opened.
- Not opened or not readable: the Zenodo community and all other external links. Response counts and remainder categories that the report does not print.
- Brief: `evidence/primary/2026-linux-foundation-oss-genai-survey.md` (copy in `/tmp/look236r12-11`), read in full before the original.

No result on the report's pages has a test or a subgroup interval. The only stated uncertainty is the ±6.41% for n = 234 (p. 29). Percentages marked "derived" are my sums or differences and are not printed.

## 2. Not in the brief

| Part and field | What the original says (exact words or numbers) | Where | What the brief says now |
| --- | --- | --- | --- |
| Premise: neighbour elapsed review time. Mechanism: neighbours elapsed review time without active time, self-reported review burden | "impact of AI-assisted contributions on average review time", increased / reduced: All maintainers 52% / 17%; Large 64 / 7; Small 46 / 21; Medium 55 / 20; Co 57 / 13; Solo 23 / 32; Lead 61 / 29. n = 174. The remainder is not shown (derived: 31% for all maintainers) | p. 9, Figure 1 | Only 64, 46 and 55 (increased) by size, and role statements in words. "The all-maintainers share and every reduced-review-time share are chart-only ... and are not recorded" |
| Mechanism: share covered by human and automated checks; a substitute for the checking function. Also a remedy-type practice (AI tools for the receiving role) | Maintainers' use of AI "to vet AI-generated contributions": LLMs to explain/summarize complex logic 58%; check logic bugs or edge cases via AI chat/IDE 48%; automated vulnerability scanning 39%; generate test cases 38%; no AI tools 23%. n = 92, 193 responses. Text: "a partial counterweight against the added review burden" (the authors' reading; no effect is measured) | pp. 11-12, Figure 4 | Nothing |
| Mechanism: share covered by human and automated checks; "stronger where machine checking is thinner" | By project size, large / medium / small: trust-based 53/38/48; manual vetting ("maintainer inspects personally") 56/50/38; attestation requirements 41/31/20; no current verification 15/19/33; automated scanning tools 9/8/20. These are shares of projects, not of content. n = 131 | p. 14, Figure 7 and text | Pooled only: trust 47%, manual 44%, none 26%. No size split, attestation or automated scanning |
| Premise: self-reported volume. Occurrence: N3 | By size, increased / no change / decreased: Large 69/27/4; Small 57/40/3; Medium 52/43/5. n = 111. The question is framed as change "in contribution volume due to generative AI use"; the text says "since the rise of genAI". No dated baseline period or per-maintainer count is given | p. 11, Figure 3 and text; p. 2 | Only "59% of maintainers report increased contribution volume, 4% decreased" |
| Premise: self-reported volume. Occurrence: N3 (size of the change) | Small projects: "40% report no change at all alongside 21% seeing growth of more than 50%". This is the only magnitude printed | p. 11, text | Nothing |
| Premise and occurrence: incoming volume of another unit (third-party statement, one project) | The curl lead reported being "overwhelmed by AI slop in vulnerability reports" (2025), and by April 2026 had "stopped getting AI slop security reports" and was getting "an ever-increasing amount of really good security reports, almost all done with the help of AI". These are vulnerability reports, not pull requests, and not a survey result | p. 10, text, footnotes 2-3 | Nothing |
| Mechanism: neighbours time to review against time to write, self-reported review burden (maintainers' review time, in the direction of less time) | Reduction in "Code review & feedback" task time with genAI: maintainers 46%, contributors 40%. Authoring code: maintainers 49%, contributors 58%. n = 96, no n per role | p. 24, Figure 20 | By role: proposals, technical discussion and authoring only. The code-review split is absent |
| Mechanism: neighbour time to review against time to write | Estimated time per task, before / after genAI: authoring code 4 h 18 min / 2 h 6 min; code review & feedback 2 h 30 min / 1 h 24 min. It is self-recall by genAI users, not time per change received. n = 96 | p. 23, Figure 19 | Percentages only (52%, 44%) |
| Premise: exposure (AI use upstream). Occurrence: indicator of AI use | Use of genAI at all: OSS development 59%, other software 49%, other tasks 58%, none 20% (n = 234). Frequency: daily 52%, nearly every day 23%, weekly 20%, monthly 3%, less 2% (n = 187). These are respondents' own levels at one time, not the authors of the changes a given maintainer receives | p. 34, Figures 31-32 | No measure of AI use is recorded |
| Occurrence: indicator of AI use "which rose" | How long respondents have used genAI: under 6 months 16%, 6-12 months 27%, 1-2 years 29%, over 2 years 28% (n = 187). Derived: 43% began within the year before fielding. This is not a measured rise in any project | p. 34, Figure 33 | Nothing |
| Premise: exposure. Mechanism: self-check, and AI use by the receiving side | Contributors' use for OSS: new features 83%, debugging/testing 78%, refactoring 71%, documentation 69%, "Project management (e.g., code review, issue tagging)" 41% (n = 139). Tools: chatbots 76%, IDE 59%, autonomous agents 52% (n = 139). Daily or nearly daily: chat 76%, completion 65%, agentic 53% (n = 139) | pp. 17, 19-20, Figures 10, 13, 14 | Nothing |
| Premise: volume (indirect, contribution to unfamiliar projects) | Willingness to contribute to unfamiliar projects with genAI: significant increase 43%, slight increase 28%, no change 26%, slight decrease 2%, significant decrease 1% (n = 136). This is willingness, not volume | pp. 18-19, Figure 12 | Nothing |
| Mechanism: self-check (depth of checking before handoff) | The other answers beside 61%: "High-level functional testing only" 34%, minimal review 4%, no review 1% (n = 137) | p. 21, Figure 16 | Only the 61% |
| Mechanism: self-reported review burden (top concerns, incl. volume) | Full Table 1. Small: quality 51%, security 40%, contribution volume 35%. Medium: quality 50%, technical debt 35%, burnout 35%. Large: burnout 63%, quality 60%, contribution volume 43%. n = 133 | p. 8, Table 1 | Only the first concern of each size |
| Mechanism: self-reported burden (maintenance, not review alone); maintainers' view of quality | Disagree / neutral / agree (derived sums): "Lower maintenance burden" 45/15/39; "Improved code quality" 43/23/33; "Improved security" 36/30/34. Printed cells for burden: 29, 16, 15, 20, 19. n = 118 | p. 15, Figure 8 | "their values are chart-only and were not read" |
| Mechanism: exposure element "checking time available" (context only) | Hours per week on OSS: under 2: 7%; 2-5: 21%; 5-10: 17%; 10-15: 11%; 15-20: 11%; 20-30: 10%; 30-40: 15%; over 40: 8% (n = 138). All activity, not by role, not checking time | p. 33, Figure 29 | Nothing |
| Mechanism: active checking time taken from other work or hours (context only) | Reinvestment of saved time also includes quality assurance 53% and "Reducing time spent working on open source overall" 16% (n = 139) | p. 26, Figure 22 | Only 66% technical debt |
| Mechanism: machine-checking thickness, human checks | Practices used: CI/CD 73%, "Automated testing with strong coverage" 68%, peer review by other collaborators 56% (n = 139). Self-report, not tied to AI-assisted changes | p. 33, Figure 30 | Nothing |
| Mechanism: checking returned to the author (substitute) | Among projects with policies: contributor responsibility to review 76%, disclosure 76%, explicit ban 19% (n = 54). Text asserts, without a measure, that formal policies "reduce some review overhead for maintainers" | pp. 12-13, Figures 5-6 and text | Policy status only (Figure 5), no features or assertion |
| Premise and occurrence: exposure / N3 context (share of incoming PRs) | Mean share "low-quality and/or AI-generated" by role: co 29%, solo 24%, lead 23% | pp. 9-10, Figure 2 and text | By project size only |

## 3. Wrong or imprecise in the brief

| Part and field | What the original says | Where | What the brief says now |
| --- | --- | --- | --- |
| All parts: completeness of the record | The text also states: 69/57/52% volume increase by size and 21% growth of more than 50% (p. 11); AI vetting use 58%, 48%, 23% (p. 11); attestation 20% to 41% and no verification 33% in small projects (p. 14); co-maintainers 29% slop share (p. 9) | pp. 9, 11, 14 | "Every key finding stated in text, with its denominator" |
| Mechanism / premise: elapsed review time, solo maintainers | Figure 1 shows reduced above increased for solo maintainers: 32% against 23% | p. 9, Figure 1 | Quotes "approaches or exceeds"; the direction is left open |
| Premise / occurrence: locator of the AI-use figure (minor) | "1 in 4 incoming contributions are AI slop" is on the infographic page. The cover (p. 1) has no such text | p. 2 | "Cover: ..." and "while the cover calls it 'AI slop'" |

## 4. Data or code that the source links

- `https://zenodo.org/communities/linux-foundation-research` (p. 29, "DATA ACCESS"). It is a community page, not a named dataset or version. The brief says it was not opened. I did not open it. If the survey's data are there, they would probably show: the Q39 no-change share and counts behind Figure 1; the magnitude bands of Q37 (only ">50%" for small projects is printed) and pooled no-change; the Q38 distribution with "AI-generated" and "low-quality" as asked; maintainer-only results for Q23 code review with n per role; and counts allowing intervals for subgroups. Whether they allow a link between a respondent's AI use and the review or volume answers cannot be told from the report. No item seen in the report records reviewers per project or changes per reviewer.
- No code is linked.
- The other links are cited works or organisation pages, not this study's data (curl blog and LinkedIn post, Catanzaro blog, Kaggle and Claude pages, LF guidance, ASF and kernel documents, Kwa et al. on arXiv, the OSPO report). None was opened.

# 5. What I could not decide

- Whether Figure 20's 46% (maintainers, "Code review & feedback") is review of others' contributions, or also includes feedback received as a contributor. Roles overlap (Figure 23) and the figure's source is "Q2, Q23".
- How Figure 1 (increased review time, self-report on AI-assisted contributions) and Figure 20 (less time per review task with genAI use) fit together. The report does not reconcile them, and they ask about different AI use (contributors' against the respondent's own).
- Whether "Lower maintenance burden" is near enough to "self-reported review burden".
- Whether Figures 31-33 or the question framing of Figure 3 count as the registered exposure or indicator. I record them without deciding.
- The base of Figure 1 (n = 174 against 134 maintainers), already noted in the brief, and the bases of its subgroups.
- Outside the fields: p. 36 names the four sponsors in text ("sponsored this study: Red Hat, Futurewei, OpenSSF, LF AI & Data"), while the brief says the PDF names sponsors only as logos. This concerns the conflict-of-interest and transparency record, not a field of these parts.

# 6. What I could see of earlier judgments

- Occurrence pre-registration record, *Sibling measures* item 7: places P-2026-16 under neighbour N3 and gives 59%/4% and the 25% item. *Registered sources* and *Rows* list it as a row source.
- The same record says that the rule text's example of a label carries a verdict for this occurrence part; I saw that example's form in the rule text. It also names `claude-sonnet-5-6` (my model) as an earlier labeller. This session saw none of that labelling.
- Brief: "Source strength" (descriptive; five major concerns), "Repository interpretation", and notes that the source has rows in Code, Review, Test and HUM-3 matrices, with labels removed ("[passage removed]").
- No direction label, reason code or row strength for P-2026-16 was seen. The background given to me mentions a decision on an unrelated card; it says nothing about these rows.

Model ID: claude-sonnet-5-6
