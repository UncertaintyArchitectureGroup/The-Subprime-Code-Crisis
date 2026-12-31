+++
source_ids = ["P-2025-13"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-11-30"
independent_review = "Confirmed"
current_use = ["REFERENCES.md", "report/appendices/mechanism-hypotheses.md", "evidence/primary/2026-balepur-agent-comprehension.md"]
+++

# Chen et al.: a coding agent versus a copilot in a 20-person study

## Final verification proposal — 2026-11-30, #146 (C1)

Use added in #146: under [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146) (C1) the Code, Review and Test cards of the
[hypothesis register](../../report/appendices/mechanism-hypotheses.md) gain V4 evidence matrices and a dated "Assessment
after #146 (C1), 2026-11-29". This source appears in these matrix rows: COD-1 `Cannot distinguish` / `Weak` (`openhands-agent-study`);
the assessment sentences that name it are traced in the
[C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md) (section "Flow D integration audit (cluster
end, same PR)"). `report/appendices/mechanism-hypotheses.md` is added to
`Current use` here and in the [Source Registry](../SOURCES.md). Source, version
and findings are unchanged; evidence review stays **Reviewed brief**.

Integration audit is proposed as **Verified / 2026-11-30** in the separate
final verification PR for #146 (verification-proposal commit of 2026-11-30). PR
#159 merged the #146 use with this source at `Needs re-verification` / —,
because its previous `Last verified` (2026-11-29, #153) left no strictly later
date on that day. The cluster-end audit of the #146 use, in the C1
implementation record, was part of the head that the #146 review 3
([record](../../governance/reviews/issue-146-2026-11-29-c1-review-3.md))
confirmed; that review did not verify this source. The final audit against
`main` at `84d32ed` (after PRs #160 and #161) is in the
[final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md):
every use, this brief, the registry row and `Current use` are unchanged since
#159, and no sentence that names this source changed on `main` after #159.
Version check on 2026-11-30 (WebFetch, helper-model reading): the arXiv abstract page gives v2 (13 September 2025) as the current version; no later version.

As the [same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, this head already carries the proposed state, the proposed date and
`independent_review = "Confirmed"` in the front matter. **No independent review
of this final verification has taken place yet**: these values are a proposal
for the review to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`, not its
result. They stand only if that review confirms this exact head on 2026-11-30;
any other outcome or date changes the state or date in a new commit and the
review is repeated. The #153 sections and bullets below (*Current state*, the
dated #153 search and the *Integration status* history under *Repository
integration audit*, and *Independent review*) are history: the #153
reviews confirmed this source and its earlier use with `Verified /
2026-11-29`, which #146 reset; this section supersedes them as the current
state.

## Current state — 2026-11-29, #153 Batch B

Registered and briefed under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
Batch B (#111 candidate D20, routed "Accept for Flow A" in the
[#111 Candidate Register](../../governance/reviews/issue-111-2026-10-23-candidates.json)).
Evidence review is **Reviewed brief**; integration audit is proposed as
**Verified / 2026-11-29** in this verification-proposal commit (implementation
record item F-1). As the
[same-PR final verification rule](../../governance/status-model.md#same-pr-final-verification)
requires, the head under review already carries the proposed state, the proposed
date and `independent_review = "Confirmed"` in the front matter. **No independent
review has taken place yet**: these values are a proposal for the named review
below (F-2), not its result. They stand only if that review confirms this exact
head on 2026-11-29; any other outcome or date changes the state or date in a new
commit and the review is repeated. The work record keeps a non-`Confirmed` value
until the record-only commit (F-4). See the
[Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).

## Citation, version and access

Valerie Chen, Ameet Talwalkar, Robert Brennan and Graham Neubig. *Code with Me or
for Me? How Increasing AI Automation Transforms Developer Workflows*.
[arXiv:2507.08149v2](https://arxiv.org/abs/2507.08149v2), 13 September 2025 (first
submitted 10 July 2025). No comment, journal reference or venue; preprint.

**P-2025-13; primary empirical research; within-participant user study.** Reviewed
object: arXiv **v2** (the version #111 screened). Read on 2026-11-29 through
WebFetch (abstract page and v2 HTML, two passes; quotes confirmed by exact-string
prompts; figures not inspected).

## Research question, design and population

RQ1: do agents help users complete more tasks than a widely used copilot? RQ2:
how do they compare in perceived experience? RQ3 (exploratory): how do developers
interact with each? Participants: **20** students recruited through university
mailing lists, all regular GitHub Copilot users; 60% reported 3–5 years of
professional experience, 25% 0–2 and 15% 6–10; none had used coding agents.
Within-participant, randomized order; 40 minutes per condition; April–May 2025.
Copilot condition: GitHub Copilot with a participant-chosen chat model (GPT-4o,
Claude Sonnet 3.7, Gemini 2.5 Pro or o3-mini). Agent condition: OpenHands web app
with Claude Sonnet 3.7. Six tasks in three types (GAIA-derived data analysis,
SWE-Bench bug fixes, matplotlib features), chosen where OpenHands could not fully
solve them alone; each participant did one task type in both conditions. Effort:
Copilot = total time; agent = time spent writing instructions (an asymmetric
measure the paper acknowledges).

## Directly observed findings

Every summary result of §4–§5:

- **Correctness (favourable to the agent).** §4.1 (verbatim): "we observe a 35%
  increase in task correctness when users have access to agents as compared to
  copilots" followed by "( $\mu = 25\%$ , SE = 10% compared to $\mu = 60\%$ , SE =
  11% respectively)." As printed, "respectively" would assign 25% to agents; the
  claimed increase, the 35-point gap and the rest of the paper imply copilots 25%
  and agents 60%. Reported p = 0.02 (as extracted).
- **User effort (favourable, with a caveat).** "We find a significant difference in
  user effort between the time spent using copilots and agents (p=0.01)": 25.1 min
  (SE 6.22) for copilots versus 12.5 min (SE 2.8) for agents. Effort covers correct
  solutions only: Figure 4 caption (verbatim, in parts) "user effort spent to build
  a correct solution" "(i.e., excluding incomplete or incorrect solutions)." With
  25% and 60% correct, the two means come from different, small subsets of the 20
  participants' sessions. Including the agent's
  own action time, "the total amount would be comparable—on average 27.9 minutes."
  §5.2: this "did not necessarily translate into reduced total completion
  time—only reduced user effort" (partial quote).
- **Experience (mixed, Table 2).** Agents preferred for accomplishing new tasks
  (p = 0.0013) and lower cognitive load (p = 0.0006); no clear difference for speed
  (p = 0.09), flow (p = 0.39) and satisfaction (p = 0.26); understanding of outputs
  leaned toward the copilot, not significant (p = 0.07). "Agents were
  significantly preferred over copilots in only 2 out of 6 comparisons" (partial
  quote). A participant: "OpenHands felt a little hard to control".
- **Future use and competence (§5.1, Table 3; mixed).** §5.1 (verbatim, in
  parts): "OpenHands is perceived as being significantly more competent than other
  human programmers" "(F1; p = 0.002)", while "study participants would still often
  prefer to use GitHub Copilot (F2; p = 0.04)." The F2 item is worded in opposite
  directions in Table 3 ("Moving forward, I would continue to use OpenHands over
  Github Copilot") and Appendix C.2 ("… Github Copilot over OpenHands"); the prose
  gives the reading used here (a preference for the copilot, adverse to the agent).
- **Interaction (RQ3).** "Agentic workflows are more AI-driven than copilot
  workflows" (partial quote), with human effort largely spent overseeing agent
  actions in debugging; agents also handled environment setup.

## Derived calculations

60% − 25% = **35 percentage points**; as a relative change this is +140%, so the
paper's "35% increase" is a percentage-point difference. The 25.1 versus 12.5
minute effort means are conditional on a correct solution (25% versus 60% of
sessions), so their ratio is not an effort effect over all sessions. Counts per condition are
not reported. User-effort and total-time comparisons use different measures and
are not combined.

## Source-author interpretation

Agents raised correctness and lowered user effort, but transparency, control and
understanding of agent output limit adoption; agents call for new multitasking
workflows and more transparent, appropriately proactive designs.

## Repository interpretation

A small, short study on selected tasks: an agent let novice agent users complete
more tasks correctly than a copilot and, among correct solutions only, took less
of their own time, while total elapsed time was similar and understanding of
outputs leaned the other way. Participants rated the agent more competent than a
human programmer yet would still often prefer to keep using the copilot
(p = 0.04). It is
a favourable bounded result for automation of implementation work; it does not
measure review, verification effort by others, retained understanding or later
maintenance. Three of four authors are affiliated with All Hands AI, which develops
OpenHands.

## Hypothesis cards this source bears on (AC-2)

| Card | Direction | Why |
| --- | --- | --- |
| COD-1 | Context (favourable local result) | Correct completion 25% → 60% with the agent (35 points) on six selected tasks; correctness here is the task outcome, not a delivery endpoint, so the card's activity-versus-useful-change gap is not tested. |
| ALT-1 | Supports (weak, bounded) | The agent supplied implementation, setup and some debugging functions with less user effort among correct solutions (effort measured only for correct solutions, 25% versus 60% of sessions); verification by others and retained understanding were not observed. |
| HUM-1 | Context | Only perceived understanding of outputs (leaning to the copilot, p = 0.07) and a stated preference to keep using the copilot (F2, p = 0.04, item wording reversed between Table 3 and Appendix C); no learning or retention test. |
| ALT-6a | Context | No cost or value outcome beyond user minutes; total elapsed time comparable. |
| ALT-5 | Context | 20 students, novice agent users, tasks selected to be unsolvable by the agent alone, tool-developer affiliation. |

**Source hypothesis comparison.** ALT-1 predicts that a tool can supply a function
adequately; the thesis warns that local gains need not preserve understanding or
downstream outcomes. The source shows a local correctness gain and lower user
effort, which fits ALT-1 for the measured function, and gives only a
non-significant hint on understanding. Strength if used: weak.

## Source strength

- Source kind: study (arXiv v2 preprint; no venue).
- Design (studies): randomised. Within-participant comparison with randomized
  condition order, 40 minutes per condition, each participant doing one task
  type in both conditions (Research question, design and population).
- Selection: Minor concern. 20 students recruited through university mailing
  lists, all regular GitHub Copilot users and none with coding-agent
  experience; the six tasks were chosen where OpenHands could not fully solve
  them alone (Research question, design and population; §3.3). Dropouts are
  not mentioned.
- Confounding: Minor concern. Condition order is randomized, but the copilot
  side used a participant-chosen chat model (§5.3), and each participant did
  one task type in both conditions.
- Measurement validity: Minor concern. Correctness is the task outcome on six
  short tasks; the effort measure is asymmetric (total time with the copilot,
  instruction-writing time with the agent) and covers correct solutions only
  (Figure 4 caption; §5.3), so the effort comparison is not an effort effect
  over all sessions (Derived calculations); experience outcomes are
  self-reported Likert ratings (Table 2).
- Precision and reported uncertainty: Minor concern. Correctness 25% (SE 10%)
  against 60% (SE 11%), p = 0.02, and effort 25.1 min (SE 6.22) against 12.5
  min (SE 2.8), p = 0.01 (§4.1): standard errors reported and wide for 20
  participants; the experience and future-use results carry p-values only
  (Table 2, Table 3). Marks per result: correctness and effort, `Minor
  concern` (standard errors, wide); experience and future-use results, `Minor
  concern` (p-values only).
- Conflict of interest: Minor concern. No funding or conflict-of-interest
  statement appears; the acknowledgements thank participants and colleagues.
  Three of four authors (Chen, Brennan, Neubig) list All Hands AI as an
  affiliation (title page); the paper does not say what the company does, and
  the brief's statement that it develops OpenHands, the agent studied, is not
  in the paper (Limitations, conflicts and external validity; Repository
  interpretation). A company link is visible, but neither
  the paper nor a registered source says what All Hands AI sells, so no
  product or judgment is recorded here: the product question is open, and the
  mark stays at the rule's default.
- Transparency of data, method or code: Minor concern. Analysis scripts are
  public on GitHub (read in the original on 2026-12-17, v2 PDF, §4.1 footnote
  1, p. 9; not recorded elsewhere in this brief); whether the participant data
  can be inspected is not stated.
- Grey literature only: Not applicable.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): randomised; no major
  concerns for any named result.

## What the source does not establish

Effects on review or integration burden; retained developer understanding;
production or long-horizon outcomes; generalization to experienced agent users or
other agents and copilots; lifecycle cost.

## Limitations, conflicts and external validity

§5.3: one copilot and one agent; uncontrolled model choice on the copilot side;
20 students new to agents; six short tasks; tools of April–May 2025; asymmetric
effort metric. Affiliations: Carnegie Mellon University and All Hands AI (Chen,
Brennan and Neubig list All Hands AI). No funding or conflict-of-interest statement
appears; the acknowledgements thank participants and colleagues. The tool-developer
affiliation is a disclosed relationship, not alleged influence.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153 Batch B. No README, map, protocol or attribution use.
- `report/appendices/mechanism-hypotheses.md` (new in #146 C1, 2026-11-29): rows in the
  Code, Review and Test evidence matrices (COD-1 `Cannot distinguish` / `Weak` (`openhands-agent-study`)) and the
  assessment sentences that name this source; see the
  [C1 implementation record](../../governance/reviews/issue-146-2026-11-29-c1-implementation.md).

- `evidence/primary/2026-balepur-agent-comprehension.md` (added to `Current use`
  2026-11-30, PR #164 correction round 2, after the repeat independent review's F-1):
  the Balepur et al. brief's Dependence paragraph says Valerie Chen is first author of
  this source, "which found a correctness gain for an agent over a copilot". This
  matches §4.1 (25% correct with the copilot versus 60% with the agent, p = 0.02, read
  as described above) and the author list, on which Chen is first author.

**COD-1 on 2026-12-31,** after every row of its two matrices was labelled again (#236,
step 6;
[labelling record](../../governance/reviews/issue-236-2026-12-31-cod1-labelling.md)):
correct accepted useful change, `Not informative` (`no-measure`) / `Moderate`. The
matrices hold the current labels, and what this brief says elsewhere of its COD-1 rows
is history. The register is a non-resetting `Current use` path.

## Repository integration audit

- Source ID and exact version: P-2025-13, arXiv v2 (2025-09-13), read 2026-11-29.
- Search on 2026-11-29: ID, "2507.08149", "Neubig", "OpenHands", "All Hands", title
  fragments across `report/`, `README.md`, `protocols/`, `REFERENCES.md`,
  `evidence/`, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`.
  Only the #111 review records mention it.
- Dependence: Valerie Chen is also a co-author of [P-2026-14](2026-balepur-agent-comprehension.md).
- Trace and script: [Batch B implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
- Protocol outcome: **No protocol change**.
- Search on 2026-11-30 (#146 final verification): Source ID across the
  repository on `main` at `84d32ed`; the uses found are the `Current use` paths,
  including the register's matrix rows and assessment sentences, plus the
  evidence index entry and, dependence notes or review-record pointers in other
  briefs; trace in the
  [final verification implementation record](../../governance/reviews/issue-146-2026-11-30-final-verification-implementation.md).
- Integration status: proposed **Verified**, Last verified 2026-11-30, pending
  the #146 final verification review named in the first section; not yet
  confirmed. History: #153 proposed and its reviews confirmed `Verified` /
  2026-11-29; #146 reset it to `Needs re-verification` / — for the new
  register use.

## Independent review

- Primary agent: #153 Batch B implementer (Claude, this session).
- Proposed independent reviewer: Claude Fable 5.2, in a clean session without the
  author's notes, opening the originals and recomputing numbers (item F-2).
- Proposed outcome under review: `Confirmed` on 2026-11-29 for the corrected head
  (correction round 1) under repeat review, the value the front matter carries. This is a
  proposal pending that review, not a review result.
- Review records: the first independent review (Claude Fable 5.2, 2026-11-29,
  head `37153f9`) is recorded in two parts, [part 1](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-1.md`, the seven
  sources P-2023-03, P-2025-13, P-2025-14 and P-2026-07 to P-2026-10, which include
  this one); the other six sources are in [part 2](../../governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md)
  (`governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md`). Its outcome was `Corrections
  required`; the corrections are applied in correction round 1 of the
  [implementation record](../../governance/reviews/issue-153-2026-11-29-batch-b-implementation.md).
  The repeat review of the corrected head is to be recorded at
  `governance/reviews/issue-153-2026-11-29-batch-b-rereview.md` (not yet written).
- Review date: — (repeat review pending; the first review on 2026-11-29 did not
  confirm head `37153f9`).
- Final verification, 2026-11-30 (#146): the bullets above are #153 history.
  The proposed `Verified` / 2026-11-30 is for the independent review to be
  recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`
  (not yet written); see the first section.
