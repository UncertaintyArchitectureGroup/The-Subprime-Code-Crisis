# Issue #147, C2 intake batch 13 — independent review 1

- **Date:** 2026-12-15
- **Reviewer model:** Claude Opus 5.5 (`claude-opus-5-5`), in a clean subagent session. I don't have a session ID of my own; the calling session can record it. The author model is Claude Fable 5.2, as the brief states.
- **Author notes:** none seen. I read only the committed files of the change.
- **Reviewed head:** `52b2079`. **Base:** `b25cb86`. Flow A, P-2025-21 (K61).
- **Originals opened:** `/tmp/rev13/k61/paper.pdf`, 78 pages. Its sha256 is `bf8b55b4221818675eaac77c743be4a0e6c35058b639f337f924f223900c3555`, which matches the prefix `bf8b55b422181867`. PDF creation date: 3 September 2025. I also used `k61.txt` and `k61.flow.txt`.
- **Read in full:** §1, §3 to §6, Tables 1 to 9, Internet Appendix A.1 to A.3, Table IA1 to Table IA7.
- **Figures rendered and read:** Figure 3 (PDF p. 41), Figure 4 (p. 42, also at 300 dpi with cropped panels) and Figure IA1 (p. 67, also at 300 dpi).
- **Not opened or not checked:**
  - §2 and Appendix A: read for statements only; derivations not checked.
  - Internet Appendix B: not read.
  - Not opened: the companion paper (Emery, Lim and Ye, 2024), the "Latest Version" link, the server's last-modified date and issue #147 on GitHub. I had no network.
- **Rules read:** `governance/independent-review.md`, `governance/evidence-review.md`, `.claude/agents/independent-reviewer.md` and `.claude/skills/independent-review/SKILL.md`. Also these sections of `governance/hypothesis-evaluation.md`: Compare explanations, Evidence matrix, Source strength rubric and the assessment rules. Also `governance/templates.md` (the Source strength checklist and the comparison and matrix templates), and the INT-1, ALT-1, ALT-3, ALT-5 and HUM-1 cards in `report/appendices/mechanism-hypotheses.md`. I checked the K61 entry in the C2 Candidate Register, and the INT-1 and ALT-3 directions in the P-2025-20, P-2024-05 and P-2026 Kim briefs as precedent. I did not read `AGENTS.md` in full.
- **Scripts:** `/tmp/rev13/scripts/quotes.py` matches quotations after NFKC normalisation and whitespace and hyphen joining. `/tmp/rev13/scripts/nums.py` recomputes the numbers. Both were run with `python3 -I`.

## Outcome

**Corrections required**

## Material findings

### M1 — Figure IA1 was not read. One absence statement is wrong, and pre-launch movement behind a reported finding is left out

**Locations**
- Brief line 59: "the other figures were read for captions only".
- Brief lines 152–156: the bullet "Quality proxies per unit of activity …".
- Brief lines 293–297, Confounding item: "No event study or prior-trend check is shown for project starts, stars or value".
- Implementation record, *Differences* section, *Prior trend* (line 107): "No event study is shown for starts, stars or value". Decision 6 rests on the same point.

**What the original says**
- §5.2: "Table 4 reports the regression results, while Figure IA1 visualizes the event study estimates."
- Figure IA1, "Quality Change After Copilot Launch" (PDF p. 67): a monthly event study with 95% intervals for four outcomes: ln(1+stars), ln(1+issues opened), log cumulative stars per push and log cumulative issues opened per star.
- My reading of the 300 dpi render (approximate values):
  - **Star and issue counts:** pre-launch estimates lie within about ±0.02, and their intervals include zero. This favours Table 4, panel (a).
  - **Issues per star:** pre-launch estimates are about +0.01 to +0.017 for months −7+ to −2. The intervals at months −3 and −2 lie above zero; for month −2, about 0.010 with an interval of about 0.003 to 0.015. The series reaches zero at the reference month −1 and keeps falling to about −0.045 at 13+. The decline starts before the launch.
  - **Stars per push:** pre-launch estimates are about −0.008 to −0.012 for months −7+ to −3. They rise to zero by −1 and keep rising afterwards.

**Why it matters**
- The brief presents "fewer issues opened per star" (Table 4b: −0.0287, t = −2.81) as an observed finding. It does not mention the pre-launch decline in the paper's own event study.
- The brief treats Figure 4 sceptically but does not check Figure IA1, which is asymmetric.
- The checklist's absence statement is wrong for stars attributed to developers' work.
- The favourable flat pre-periods for star and issue counts are also left out.
- This affects the Confounding rating text and any later C1 routing.

**Exact replacements**
- **Brief, lines 58–59:** "Figures 4 and IA1 were rendered and read; the other figures were read for captions only."
- **Brief, lines 152–156:**

  > - **Quality proxies per unit of activity: no significant change in stars per push; fewer issues opened per star, with a decline that begins before the launch.** Locator: §5.2, Table 4, panel (b), and Figure IA1. Stars per push: 0.0141 (t = 1.46). Issues opened per star: −0.0287 (t = −2.81). Counts of both stars and issues rise (0.0473 and 0.0211; Table 4, panel (a)), and in Figure IA1 their pre-launch estimates are close to zero. For issues opened per star, Figure IA1 shows pre-launch estimates of about +0.01 to +0.02, several with intervals above zero, falling to zero at the reference month and continuing to fall afterwards; for stars per push, pre-launch estimates of about −0.01 rise to zero before the launch. These values are read off the figure and are approximate.
- **Brief, Confounding item.** Replace "No event study or prior-trend check is shown for project starts, stars or value;" with:

  > "No event study or prior-trend check is shown for project starts or for the stars and value of new projects; Figure IA1, for stars and issues attributed to developers' work, shows flat pre-launch estimates for the counts and pre-launch movement in issues opened per star and stars per push;"
- **Implementation record, line 107.** Replace "No event study is shown for starts, stars or value." with:

  > "No event study is shown for project starts or for the stars and value of new projects; Figure IA1 (developer-level stars and issues) was not read before review and is added in correction round 1."

### M2 — Nonsignificant results are described as established nulls

**Locations**
- Brief lines 99–100, heading: "(null, with point estimates below zero)".
- Brief lines 105–106, heading: "senior ones show no change".
- Brief lines 209–211: "the paper's first relevant result is a null: developers … did not start more firm-owned public projects".
- Brief line 218: "Two things qualify the null."
- Brief line 256, INT-1 row: "which do not rise".
- Brief lines 265–266, comparison: "The source finds no rise in starts".
- Registry row P-2025-21: "a significant fall for junior developers (−0.0065) and none for senior ones".

**What the original says**
- Table 6, col. 1: −0.0021 (−1.42).
- Table 6, col. 3: −0.0012 (−0.39).
- Table 6, col. 2: Total Effect (Senior) 0.0006 (0.32).

**Why it matters.** `governance/hypothesis-evaluation.md`, step 3 of Compare explanations, says: "A statistically nonsignificant result alone does not show that two outcomes are equivalent." The text after line 209 adds the right hedge, but the headings and the registry row still state the result categorically.

**Exact replacements**
- **Heading, lines 99–100:** "**No significant change in starting new firm-owned projects (not significant; point estimates below zero).**"
- **Heading, lines 105–106:** "**Junior developers with high exposure start fewer projects (significant); for senior ones the total is not significant.**"
- **Lines 209–211:** "the paper's first relevant result is not significant: developers more exposed to AI coding tools did not start significantly more firm-owned public projects after Copilot became generally available."
- **Line 218:** "Two things qualify this result."
- **INT-1 row:** "which do not rise significantly".
- **Comparison:** "The source finds no significant rise in starts of firm-owned public projects".
- **Registry row:** "a significant fall for junior developers (−0.0065, t = −2.66) and no significant change for senior ones (total 0.0006, t = 0.32)".

## Non-material findings

### N1 — The description of Figure 4 picks out the adverse features only

**Locations:** brief lines 146–151 and 238–240; the CHANGELOG entry ("does not match its own figure").

**What I read from my render (approximate)**
- **Quarterly panel, before the launch:**
  - Quarters −5, −3 and −2 are about 0.067, 0.070 and 0.049, and their intervals lie above zero.
  - Quarter −4 is about 0.03 and quarter −6+ about −0.02; both intervals include zero.
- **Quarterly panel, after the launch:**
  - Quarters 0 to 4 are about 0.072, 0.096, 0.088, 0.081 and 0.064; the interval for quarter 4 includes zero.
  - The binned quarter 5+ is about 0.19, with an interval of about 0.11 to 0.27.
- **Monthly panel, before the launch:**
  - The −7+ bin is about 0.027 with an interval above zero, and month −6 about 0.019 with an interval touching zero.
  - Months −5 to −2 are about −0.01 to +0.006, and their intervals include zero.
- **Monthly panel, after the launch:** estimates are about 0.01 to 0.05.

The brief's statements are true, but they leave out the flat monthly pre-period near the launch and the 5+ estimate. "About 0.07 to 0.10" understates the range for quarters 0 to 4.

**Replacements**
- **Brief, lines 146–151:**

  > "In the rendered Figure 4, three of five pre-launch estimates in the quarterly panel (quarters −5, −3 and −2) are about 0.05 to 0.07 with 95% intervals above zero, against about 0.06 to 0.10 for quarters 0 to 4 after the launch (the interval for quarter 4 includes zero) and about 0.19 for the binned quarter 5 and later. In the monthly panel the binned earliest estimate (month −7 and before) is about 0.03 with an interval above zero and month −6 about 0.02 with an interval touching zero; months −5 to −2 lie between about −0.01 and +0.01 with intervals including zero, against about 0.01 to 0.05 after the launch. These values are read off the figure and are approximate."
- **Lines 238–240:** "where pre-launch estimates for the quantity of coding in quarters −5 to −2 are of similar size to those in the first five quarters after the launch; the monthly panel is flat in the four months before the launch but not earlier."
- **CHANGELOG:** "the paper's claim of no prior trend does not match its own figure for the quantity of coding activity".

### N2 — The registry row drops the significance level of the value result

The row reads "a higher stock-reaction value of about 8% (0.0796, t = 1.68; …)". The index line, REFERENCES.md and CHANGELOG all carry "weakly" or "10% level"; the registry row does not.

**Replacement:** "a higher stock-reaction value of about 8% at the 10% level (0.0796, t = 1.68; 0.0747, t = 1.64, not significant, with a repository control)".

### N3 — Pre-event differences in the project models are reported asymmetrically

**Original:**
- Table 7a: Innovator AI Expo 0.0636 (0.24), i.e. no pre-event difference in stars.
- Table 7a, col. 4: Post×Innovator AI Expo 0.7181 (1.09), not significant.
- Table 7b, col. 3: Innovator AI Expo 0.0557 (1.40), not significant.

The brief reports only the significant pre-event difference in value (0.0523, t = 2.06).

**Replacements**
- **Stars bullet, add:** "Before the event, projects by high-exposure innovators do not differ significantly in stars (0.0636, t = 0.24). In the seniority column the coefficient for a team with no senior members is 0.7181 (t = 1.09), not significant."
- **Value bullet, after "(0.0523, t = 2.06)", add:** "; with repository exposure added the pre-event difference is 0.0557 (t = 1.40), not significant."
- **Confounding item, change "already differ in value before the event" to:** "already have a higher value before the event in one specification (0.0523, t = 2.06; 0.0557, t = 1.40 with repository exposure)".

### N4 — Other results left out or generalised in bullet headings

**(a) Coding by seniority.** Table 3, col. 2: Post×AI×Senior 0.0139 (1.39). The difference between senior and junior developers in the probability of coding is not significant; only the quantity difference is (0.0942, t = 2.09).

Add to the coding bullet: "The difference between senior and junior developers is significant for quantity (0.0942, t = 2.09) but not for the probability of coding (0.0139, t = 1.39)."

**(b) Job changes.** Table 8a, col. 1: any job change 0.0025 (0.74), not significant.

Add: "Job changes of any kind, within or across firms, show no significant change (0.0025, t = 0.74)."

**(c) Stock returns.** The heading generalises from the 20-day window. Table 9a:
- 10-day and 30-day AI Exposure: −4.9531 (−1.94) and −8.5442 (−1.94), both at the 10% level.
- Day-0 interaction: −2.6533 (−1.67).
- Panel (b): the alignment effect is concentrated in non-innovative firms (N = 96; 20-day interaction 21.9545, t = 2.17). It is not significant among innovative firms (N = 95; 7.8709, t = 0.94).

Replace the heading with "**Over 10 to 30 trading days after the Copilot launch, abnormal returns are lower for exposed firms without the paper's "alignment" and higher where exposure and alignment coincide (5% or 1% level at 20 days; 10% level for exposure at 10 and 30 days).**" Then add the panel (b) sentence above.

### N5 — An inconsistency in the paper that bears on INT-1 is missing from the brief's list

Footnote 26 says: "This pattern further implies that junior developers reallocate effort toward new projects launched after GenAI's introduction, consistent with their increased investment in innovative activities." But Table 6, col. 2 shows junior high-exposure developers less likely to start projects (−0.0065, t = −2.66). The brief's account of the author's view ("who therefore turn to starting projects") repeats this tension without flagging it.

**Add to "Internal inconsistencies":**

> "footnote 26 says junior developers 'reallocate effort toward new projects launched after GenAI's introduction', while Table 6, column 2 shows junior high-exposure developers less likely to start firm-owned projects (−0.0065, t = −2.66)."

### N6 — The measurement of the exposure score is understated

The heading of Internet Appendix A.3 is "Prompt for Language AI Exposure Score With GPT-4 in April 2024". The language scores were therefore produced after the sample period ended. §4.2 and Table IA4 offer as support that pre-launch shares of exposed languages predict post-launch coding. That support uses the outcome itself.

**Replace** "with no reported validation" with:

> "obtained from GPT-4 in April 2024 (Internet Appendix A.3), after the sample period; no validation against tool performance or use is reported, and the author's support (Table IA4) is that exposure predicts post-launch coding activity, which is the outcome itself."

### N7 — An unreported measure is missing from the Transparency item

Table IA1 defines "Novelty: A LLM-based novelty score of the repository between 0 and 1 … GPT-4o". No table or text in the paper reports results for it.

**Add to Transparency:** "Table IA1 defines a repository novelty score from GPT-4o that no reported table uses."

### N8 — The ALT-1 paraphrase and its direction do not match the card or the table

The comparison says "ALT-1 predicts that capable use raises value" and "runs … with ALT-1", but the table gives ALT-1 `Context`. The ALT-1 card predicts that "useful delivery improves while quality, demonstrated understanding and recovery capability remain adequate at acceptable total cost".

**Replace** with:

> "ALT-1 predicts that useful delivery improves while quality, understanding and recovery capability stay adequate at acceptable total cost … On its proxies that runs against INT-1's admission prediction; the stars and value results are compatible with ALT-1 but do not test it, since capacity, quality of delivered changes and cost are not measured."

### N9 — Quotation case, and a wrong statement in the implementation record

- **Brief line 40.** The quotation "latest version" is not verbatim; the title page reads "Link to the Latest Version". **Replace** with: carries a link labelled "Link to the Latest Version".
- **Implementation record line 186.** It says the strings not found are only repository phrases. That is incomplete: the lower-case "latest version" and the search term "aivalue" also do not match. **Replace** with: "the strings not found are repository phrases (the register's routing wording and the placeholder value), the search term "aivalue" and the title-page label, which was quoted in lower case and is corrected in round 1."

### N10 — The Precision item says the paper gives no intervals

Figures 4 and IA1 show 95% intervals.

**Replace** with: "Table coefficients carry t-statistics and significance marks without intervals; the event-study figures (Figures 4 and IA1) show 95% intervals."

## Checked and found correct

**Quotations.** All 26 quotations from the paper in the brief are verbatim in the original at the stated locators (script). They include:
- the sample sentence (§4.1.1);
- the exposure sentence (§4.2);
- "Overall, the introduction of GenAI does not affect…" and "If anything, junior developers…" (§5.3);
- "I find no evidence…" (§5.3);
- "though the difference is not statistically significant." (§5.3);
- "those contributed by innovators … valued 8% higher." (§5.3);
- "The pre-launch coefficients confirm…" (§5.2);
- "On the day of Copilot's launch, there is little market reaction" (§5.4);
- the abstract sentence;
- footnote 22;
- "the value is calculated…" (§4.1.3);
- "increase in AI-related, Python-based projects" (§5.3);
- "lacks statistical significance due to a smaller sample size" (§5.4);
- "above median", "in the fourth quartile" (Table IA1), "ChatGPT's suggestions" and "developers at firms with high AI exposure";
- the Erasmus Trustfonds acknowledgement.

Exception: "latest version" (N9). The registry row and the index line contain no quotations from the source.

**Numbers recomputed against the tables**
- **Table 1:** Python 1.0; lowest listed 0.4.
- **Table 2:** mean 0.81, SD 0.13.
- **Sample:** 1,281, 3,314, 168,085, 26,026 and 12,858.
- **Table 3:** 0.0116 (2.39), 0.0574 (2.63), 0.0028 (0.35), −0.0018 (−0.05), 0.0167 (2.71), 0.0924 (3.35).
- **Table 4:** 0.0141 (1.46), −0.0287 (−2.81), 0.0473, 0.0211.
- **Table 5:** 0.0041 (1.58), 0.0012 (1.06), 0.0109 (2.02).
- **Table 6:** −0.0021 (−1.42), −0.0012 (−0.39), −0.0065 (−2.66), 0.0006 (0.32), 0.0002, −0.0019; N 194,973.
- **Table 7:** 0.4382 (2.21), 0.5481 (2.18), 0.0357, −0.0028, −0.3603 (−0.39), 0.0796 (1.68), 0.0747 (1.64, unmarked), 0.0523 (2.06), 0.3012 (2.30), −0.4256 (−2.27); N 1,995 and 1,666.
- **Table 8:** 0.0064 (2.45), 0.0122 (2.79), −0.0090 (−2.04), and the description of the promotion results in panel (b).
- **Table 9a:** −8.9922 (−2.98), −9.0036 (−2.28), 16.3546 (2.50); N 191.
- **Table IA3:** 0.0167 (4.60), 0.0263 (3.03).

**Derived values:**
- exp(0.0796)−1 = 8.29%; exp(0.0747)−1 = 7.76%; exp(0.4382)−1 = 54.99%; exp(0.3012)−1 = 35.15%.
- 0.3012−0.4256 = −0.1244; 0.4256/5 = 0.0851; 12,858/26,026 = 49.40%.
- Implied SE 0.00148 gives an interval of −0.0050 to +0.0008. This holds across rounding of the t-statistic and the coefficient: upper bound 0.00077 to 0.00083.
- Implied SE 0.00308 gives an interval of −0.0072 to +0.0048.

**Other statements checked**
- **Absence statements:** the paper has no limitations section, no data or code availability statement and no conflict statement (full-text search). The baseline rate of project starts is not reported: Table 2 has no such row, and the 0.17 in Table IA7 is the share of LinkedIn-matched developer-quarters held by prior initiators, not a quarterly rate. How the 1,995 repositories were derived is not stated.
- **Seniority:** above the median in the text and Tables 2 to 8, and the fourth quartile in Table IA1.
- **Exposure source:** ChatGPT in §4.2, GPT-4 in Table IA1 and A.3.
- **Dates:** event on 21 June 2022, with Post from July 2022 / 2022Q3; ChatGPT on 30 November 2022; exposure window June 2019 to June 2021.
- **Dependence note:** the paper cites Yeverechyahu et al. (2024) and not Xu et al.
- **Source strength checklist:**
  - Design class `quasi-experimental` is correct for difference-in-differences under rubric item 1.
  - Selection, Confounding, Measurement and Transparency are each justified as `Major concern` by the original, and the count of four is correct.
  - Precision `Minor concern` is reasonable.
  - Conflict of interest `No concern` fits the rubric's definition: the producer sells no product the result promotes. Affiliation and funding are stated. The open question about unstated conflict statements is correctly left to the maintainer.
- **Directions:** INT-1 and ALT-3 `Cannot distinguish (indirect; weak)` and ALT-1, ALT-5 and HUM-1 `Context` are consistent with the card texts, with the rule that unmeasured endpoints give an indirect label, and with the intake's precedent (the P-2025-20 and P-2024-05 briefs). No matrix row is written. Apart from N8, "What the source does not establish" and the comparison are supported.
- **Reader-facing entries:** the index line, the REFERENCES.md entry and the CHANGELOG entry carry the main caveats (exposure not use, exits, public repositories only, weak value result), apart from N1 and N2.
- **Implementation record:** its account of the register matches the K61 entry in the C2 Candidate Register: direction wording, the funding sentence, "about 8% at the 10% level", "−0.0065, 1% level". Its statements are otherwise supported, apart from M1 and N9.

## Limits of this review

- Figure values were read by eye from 110 and 300 dpi renders and are approximate.
- I did not open the later version, the companion paper on the value method, or the conference listings. I did not check the server's last-modified date.
- I did not verify the derivations in Appendix A and did not read Internet Appendix B.
- I did not read `AGENTS.md` in full or issue #147. I did not run the repository's validators, tests or the Repository Intelligence (RI) verify step.
- The change has one source and no matrix rows, so I checked every use rather than a sample.
- The author and I are both Claude models, so this review does not satisfy the model-diversity check in `governance/independent-review.md`.
