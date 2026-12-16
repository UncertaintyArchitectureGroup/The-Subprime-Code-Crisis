# Issue #147 (C2): evidence matrices for Intent, Requirements and Design — implementation record

Date: 2026-12-16. Owning issue: [#147](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/147)
(sub-issues #89 INT, #90 REQ, #91 DES). Live plan:
[#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-147-c2-matrices`, from `main` at `7bceea9`.
Primary flow: hypothesis assessment under `governance/hypothesis-evaluation.md`
(*Evidence matrix*, *Direction and certainty*, *Derived verdicts* E1 to E8,
*Mechanism, test type and system links*, *Node output for the playbook*), in the
pipeline order of `research/workflow.yaml` (preregister, rate, assess, review).
No source changes state.

This is the author's record (Claude Fable 5.2, `claude-fable-5-2`, in the
hypothesis-steward role). The role's assigned model is `opus`; the session that
ran the C2 intake continued as steward, so the roles that check this work ran on
other models (raters: sonnet and opus; reviewer: sonnet). It is not an
independent review.

## What changed

1. **Six matrices**, all `derived: yes`: `research/hypotheses/{INT-1,INT-2,REQ-1,REQ-2,DES-1,DES-2}/matrix-main.md`, 40 rows.
2. **Verdicts.** REQ-1 and REQ-2 move from `Open` to `Provisional support` at
   `Very low` certainty, each from one `Supports` row (P-2026-19). INT-1, INT-2,
   DES-1 and DES-2 stay `Open` with their rows visible.
3. **Node text** in `research/hypotheses/nodes/{INT,REQ,DES}.md`: dated
   assessment, method fields (context, mechanism, outcome, test type, system
   links), measures lacking, verdicts by function, detection metrics and
   intervention candidates.
4. **Register skeleton** `research/hypotheses/register.md`: three nodes and four
   links added to the system model, a C2 summary of findings and a C2 evidence
   gap map. `report/appendices/mechanism-hypotheses.md` is rebuilt from these
   files.
5. **Records:** the retrospective
   [pre-registration](issue-147-2026-12-16-c2-preregistration.md) and the
   [strength-rating record](issue-147-2026-12-16-strength-rating.md).
6. **E3 cap.** `governance/hypothesis-evaluation.md` names P-2024-07 (Hoffmann et
   al.) beside P-2026-04, by maintainer decision of 2026-12-16 in the project
   thread ("згоден з послабленням доказів", in answer to the question whether the
   cap should apply as for Chen–Stratton). The rule names this one further
   decided case and creates no general class.
7. **Uses.** The 26 C2 sources gain the register path in `current_use`, in their
   registry row and in their brief's *Repository locations* list. The register
   is a non-resetting `Current use` path (`governance/status-model.md`), so no
   state, date or `verification_id` changes. P-2026-02 and P-2025-12 already
   list the register.
8. **Report.** One sentence in `report/01_the_illusion.md` (Requirements,
   *Evidence boundary*) said that REQ-1 and REQ-2 remain `Open`; it now states
   the two verdicts with their certainty and scope. It names no source. The
   Intent and Design boundary sentences already say `Open` and are unchanged.

## How rows were chosen

- **Sources considered:** the 26 sources of the C2 intake, all `Verified` on
  2026-12-16 (PR #202), and every earlier registered source whose brief names an
  INT, REQ or DES hypothesis (none does). Two earlier `Verified` sources were
  added to DES-1 because they measure structure after adoption and the Design
  card already points to one of them: P-2026-02 (Agarwal et al.) and P-2025-12
  (He et al.). Other C1 sources were not searched again for C2 bearings; that
  is a limit of this change.
- **Bearing to row.** Each brief's section *Hypothesis cards this source bears
  on* gives a direction for each card. A `Supports` or `Cannot distinguish`
  bearing is entered as written. A `Context` bearing is entered as
  `Cannot distinguish`: the matrix has four directions and no `Context` value,
  and the C1 matrices did the same (for example P-2026-13 in TST-1). 20 of the
  40 rows come from `Context` bearings: Li et al. in INT-1; both INT-2 rows;
  all ten `Cannot distinguish` rows of REQ-1 (the briefs give `Context` for
  every REQ-1 row other than P-2026-19); P-2024-04,
  P-2025-17, P-2026-18 and P-2026-22 in REQ-2; P-2026-29 in DES-1; P-2026-30
  and P-2026-26 in DES-2. P-2026-02 and P-2025-12 have no DES bearing in their
  briefs; their rows are this record's judgement, checked by review.
- **No row from a register hint.** Several Candidate Register notes said "may
  support" or "may weaken". The briefs did not adopt them as directions, and
  the matrices follow the briefs.
- **Nearest contrary and favourable results that are not entered as such.** For
  INT-1, Ye (P-2025-21) points against the prediction on proxies, and the two
  Product Hunt studies point with it on proxies. For REQ-2, Hill (P-2026-21)
  finds no reduction and a higher within-author rework rate, for a treatment
  that is a ticket reference, not the card's remedy. For DES-1, Borg et al.
  (P-2025-19) find no significant later-effort difference on a small system,
  and Xia and Miller (P-2026-26) and the two structure studies point with the
  card on proxies. Each is stated in the node text, so favourable, null and
  contrary evidence stays visible (#147 AC-3).

## Independence families

Shared labels: `product-hunt-launches` (P-2025-20, P-2026-23: one platform, as
both briefs note); `aidev-agent-prs` (P-2026-24 and P-2026-25, same authors and
cohort, and P-2026-27, a different team on the same AIDev dataset, which its
brief says is not an independent sample of projects); `cmu-vasilescu-group`
(P-2026-02, P-2025-12 and P-2026-20, the label the C1 matrices use; P-2026-02
also draws on AIDev, and keeps the author-family label it already has). Xia and
Miller (P-2026-26) use a different dataset; Courtney Miller is also a co-author
of P-2025-12, a link by name that the brief records; the row keeps its own
label, and no verdict depends on it because DES-1 and DES-2 have no `Supports`
row. Each matrix with a `Supports` row has one supporting family.

## Strength (E6) and caps (E3)

Every row was rated twice, blind, by `strength-rater` on claude-sonnet-5-5 and
claude-opus-5-5: 39 of 40 agree
([record](issue-147-2026-12-16-strength-rating.md)). The one disagreement,
P-2026-19 against REQ-1 (`Moderate` and `Weak`), carries `Weak` until the
independent reviewer or the maintainer resolves it. P-2025-12 against DES-1 is
`Moderate` by both raters. The E3 cap for P-2024-07 does not change its value:
both raters derive `Weak` without it.

## Assessment lines

- **REQ-1 and REQ-2:** direction `Supports`; start `High`, because the one
  `Supports` row is a randomised experiment; downgrades `indirectness` (two
  levels: a designed task with the LLM always present, hidden tests that encode
  the authors' intended rules, no delivery setting, no rework or effort measure,
  and for REQ-2 self-written obligations with no comparison with actual
  checking) and `imprecision` (one level: 24 participants per condition, the
  adjusted contrast not significant after the paper's correction); certainty
  `Very low`; `triangulated: no`. Three levels for two reasons lies within the
  validator's bounds. No disconfirmation line is needed at `Provisional
  support` (E4); the C2 Flow E search of 2026-12-01 looked for contrary and
  null items, and those accepted are among the rows.
- **INT-1, INT-2, DES-1, DES-2:** `Open`, `Not assessed`, with no
  pre-registration line, as the workflow says for an `Open` matrix.
- **Pre-registration:** `retrospective`, dated 2026-12-16, `post hoc: none`.

One departure from the pre-registration's expectation, which is not a criterion:
it expected a controlled hand-off experiment to be a hoop for DES-1. The node
text records the DES-1 test type as a straw in the wind, because Borg et al. had
power for large effects only on a system too small for architectural effects,
and the card states no effect size.

## Checks

- `python3 tools/hypothesis_register.py build` and `check`: the register matches
  the cards.
- Repository validator, evidence-state check, repository intelligence, the
  Repository Gate and the test suite: results are in the PR body.
- E7: no brief quote or number changed in this change, so `claim_check.py` was
  not re-run; the figures in the node text were copied from the briefs and
  spot-checked against them.

## Open items for the maintainer

1. **Resolution of the one rating disagreement**, if the independent reviewer
   does not resolve it.
2. **Unstated conflict-of-interest items.** Several C2 briefs mark the item
   `No concern` for university authors with no funding or conflict statement;
   the rubric's literal rule counts an unstated item as a major concern. No row
   value depends on it today. The briefs are not edited here.
3. **E3 beyond the decided cases:** P-2026-18 (Google authors, Google's model
   and code) and P-2025-17 (Microsoft authors, Microsoft respondents). Their
   rows are `Weak` by derivation.
4. **Model diversity.** Author, raters and reviewer are Claude-family models.
   The once-per-cluster check by a human or a model outside that family is not
   provided.
5. **Carried from the final verification reviews** (non-material wording points
   in single briefs) and the stale bearings of P-2026-04: unchanged here.
6. **#147 AC-1** (node inventories with the actual baseline in #89, #90, #91)
   is not addressed by this change.
