# Issue #146 (C1) implementation record — Code, Review and Test matrices and verdicts

Date: 2026-11-29. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)
(sub-issues #92 COD-1/2, #93 REV-1/2, #94 TST-1/2). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-146-c1-matrices`, from `main` at `abd9428` (merge of PR #156).
Primary flow: Flow D (changed repository use) under the per-cluster rule; see
*Flow D state* below for what this commit does not yet do.

This is the author's record. It is not an independent review. No independent
review has taken place; the work record carries `Corrections required` as a
pre-review placeholder.

## What changed

- `report/appendices/mechanism-hypotheses.md`: the Code, Review and Test cards
  each gain a dated "Assessment after #146 (C1), 2026-11-29" and V4 evidence
  matrices (seven matrices; REV-1 keeps its split with one matrix per part).
  Two synchronization edits outside the cards: the *Assessment history*
  paragraph names the #146 assessment and its one triangulated verdict, and the
  E-CHEN-STRATTON entry no longer says "provisional" process support but points
  to the Review card for the current verdict.
- `CHANGELOG.md`: one entry.
- `governance/work-records/2026-11-29-issue-146-c1-matrices.toml`: work record.
- This record.

No source brief, registry state, chapter 1–17 text, protocol or other cluster's
card changed.

## Verdicts before and after

| Hypothesis / part | Before | After | Matrix rows | Reason |
| --- | --- | --- | --- | --- |
| COD-1 | Provisional support | Provisional support (retained) | 18 | Three independent Supports families (NBER, Chen–Stratton, Faros weak), but none measures correct, accepted useful change; releases and Jira resolution are later-stage proxies, and #92 AC-2 forbids upgrading proxies. He et al.'s merged-PR re-estimate is contrary at the merge boundary. |
| COD-2 | Open | Open (retained) | 4 | No source evaluates task selection or a constrained change-size intervention; PR-size growth and DORA moderators are descriptive. |
| REV-1 (review-process component) | Provisional support | **Plausible — triangulated** | 6 | Two independent moderate families with direct process measures converge (Chen–Stratton merge elapsed time and review activity; He et al. per-reviewer load 2.0× and longer review lead time for AI-labelled PRs), with two weak families agreeing (Faros, Linux Foundation). Limiting evidence (receding P90 cycle time, earlier-assistant nulls, pre-period movements, solo-maintainer reports) narrows the scope; none contradicts the association. Scope is elapsed waiting and process load only. |
| REV-1 (demand/capacity mechanism and quality/ownership consequences) | Open | Open (retained) | 15 | No source estimates service demand against competent capacity, active review effort, escaped defects or team ownership; He et al.'s null short-horizon quality proxies cannot separate preserved from not-yet-visible loss. |
| REV-2 | Open | Open (retained) | 11 | Component studies (Crupi, Kaufman, Cihan) weaken the tested AI aids; none evaluates the specified combination against actual practice or measures detection/ownership. Adoption is not counted as evaluation. |
| TST-1 | Open | Open (retained) | 3 | No source observes joint code/test generation against independently grounded checks. |
| TST-2 | Open | Open (retained) | 3 | One narrow supporting result (Du et al., false-alarm triage) with lost true-bug recall and unmeasured effort. |

Part labels: the earlier REV-1 split is "Provisional support for its review-process
component in the observed agent setting; Open for the specified demand/capacity
mechanism and quality/ownership consequences". The matrices name the parts
`review-process component` and `demand/capacity mechanism and quality/ownership consequences`.

## Verdicts considered and not assigned

- **COD-1, a stronger verdict.** Two-family rule is met mechanically (three
  Supports families), but metric fit is not: the scoped endpoint is "correct,
  accepted useful change", and neither moderate family measures it. NBER's outcome
  populations differ; Chen–Stratton gives no formal test of the difference. The
  H0-A comparison row ("Do not promote") points the same way.
- **REV-2, `Weakened / rejected within scope` for an AI-assistance component.**
  Three independent studies point against the tested aids, but the hypothesis is
  a specified combination (AI assistance, risk-based review, smaller batches)
  against actual practice; none tests it, and Crupi et al. leave a complementary
  role open. Narrowing the remedy to a component in order to reject it would be a
  retrospective redefinition. Maintainer may choose otherwise; the alternative is
  a split REV-2 verdict.
- **TST-2, `Provisional support`.** One company's data, the authors' own technique,
  recall below the firm's own threshold and unmeasured human effort: the card's
  weakening condition ("worse relevant detection") is met in part.
- **REV-1 review-process component, alternative: retain Provisional support.**
  The case for retention: both moderate families are observational; Chen–Stratton
  has visible pre-period movements; He et al.'s per-PR label is not randomized;
  He et al. is one firm. The case for the upgrade, adopted here: the part's scope
  is an association of AI-associated volume with review elapsed time and load,
  which both families measure directly in different data, with different authors,
  and the triangulated verdict leaves the mechanism an inference. This is the
  decision the maintainer and independent review should check first.

## Independence families

| Family label | Sources | Basis |
| --- | --- | --- |
| nber-github-cohorts | P-2026-01 | NBER public-GitHub cohorts |
| jellyfish-firm-telemetry | P-2026-04 | Chen–Stratton, Jellyfish firm data |
| faros-vendor-telemetry | P-2025-11 | Vendor analysing its own customers |
| cmu-vasilescu-group | P-2025-12, P-2026-02, P-2026-12 | Shared authors, group and measurement approach; P-2026-12 brief asks for one family |
| linux-foundation-survey | P-2026-16 | Self-selected survey |
| beko-case-study | P-2024-03 | One firm, authors include employees |
| usi-review-comparison | P-2026-08 | Retrospective OSS comparison |
| kaufman-assertion-study | P-2026-13 | Controlled task |
| tencent-alarm-triage | P-2026-07 | Company data, authors' own technique |
| metr-productivity | P-2025-01, P-2026-03 | One programme, returning participants |
| metr-horizon | P-2025-02 | Different design from the productivity studies |
| github-copilot-rct | P-2023-01 | Peng et al.; shares an author with NBER but not data (register *Independence and missing links*) |
| github-vendor-commentary | D-2025-11 | Vendor product-team post |
| xu-oss-did, stray-nav-case, shen-tamkin-rct, bergh-novice-rct, gardella-pairing-study, kazemitabaar-novice-rct, dora-survey, armesto-chiron-vendor | one each | Separate teams and data |
| openhands-agent-study, balepur-comprehension-rct | P-2025-13, P-2026-14 | Share Valerie Chen as author, not data (P-2026-14 brief); they never both carry Supports in one matrix |

Vendor-authored rows are labelled as such (faros, github, armesto-chiron-vendor,
tencent-alarm-triage); DORA is a Google Cloud programme.

## Sources considered

All 58 `Verified` sources were screened against COD/REV/TST; P-2024-02 (DORA 2024,
`Brief in progress`) is excluded as not `Verified`.

**Included (26):** P-2026-01, P-2026-04, P-2023-01, P-2025-01, P-2026-03,
P-2025-02, P-2025-03, P-2026-02, P-2026-05 (the nine register entries); P-2024-03,
P-2025-10, P-2025-11, P-2025-12, P-2023-03, P-2025-13, P-2025-14, P-2026-07,
P-2026-08, P-2026-09, P-2026-10, P-2026-12, P-2026-13, P-2026-14, P-2026-15,
P-2026-16, D-2025-11. Inclusion rule: the brief or the register's evidence entry
names the card, or (P-2025-10 for COD-1/COD-2, P-2026-09 for COD-2/REV-1/TST-1/TST-2,
P-2026-13 for TST-2) the brief's findings bear directly on the card's exposure or
intervention; each such judgment is stated in the card prose.

Rows where the brief's direction differs from the matrix, with reason:

- P-2025-12, COD-1: brief "Mixed (bounded)"; matrix `Cannot distinguish` — no
  accepted-change endpoint, and the quality-proxy rise is not shown per unit of activity.
- P-2026-12, COD-1: brief names H0-A/H0-B; matrix `Weakens` (weak) — merged-PR
  coefficient nearly equals the authored-PR one.
- P-2026-12, REV-1: brief "Mixed"; split across parts — `Supports` for the process
  component (load, waits), `Cannot distinguish` for consequences (null proxies
  that cannot separate preserved from unseen loss).
- P-2024-03, REV-2: brief "Mixed"; matrix `Weakens` (weak) — the remedy's lower-cost
  claim is weakened for elapsed time; detection and ownership unmeasured.
- P-2026-08, REV-2: brief "Mixed (weakens replacement; complement unquantified)";
  matrix `Weakens` (moderate), with the complement role stated in the card.
- P-2025-02, REV-1 mechanism: register "constrains REV-1/2"; matrix `Weakens` (weak)
  for the mechanism, `Cannot distinguish` for REV-2.
- Briefs marked "Context" are entered as `Cannot distinguish`, weak.

**Considered and left out:**

| Source | Reason |
| --- | --- |
| S-2023-01 Böckeler | Non-empirical essay; brief maps only H0-B, MKT-1, BAL-1, HUM-1 |
| S-2025-06 Bain | Consultancy estimates not adopted as findings; no COD/REV/TST card |
| S-2025-07 Patzak/AWS | Vendor essay, no observation; no COD/REV/TST card |
| P-2026-11 Singh | Hint-writing learning study; brief maps HUM-1 and ALT-6b only |
| P-2025-04, P-2025-05 GitClear | Do not identify AI exposure per change; descriptive trends cannot bear on an AI-gain comparison |
| P-2023-02 McKinsey task study | Brief scopes it to H0-C/MKT-1; local task timings without an accepted-change endpoint |
| D-2024-04 Google, D-2025-08 OpenAI | Statements that human review remains; used for H0-C/MKT-1, no measurement |
| D-2019-01 Google engineering practices | Historical practice description; no AI comparison |
| S-2025-04 SoftwareSeni, S-2025-05 Techno Diaries, S-2026-02 Horn and other secondary commentary | Not independent empirical evidence; no Faros or other result adopted through them |
| Financial, adoption and spend sources (P-2025-06 to P-2025-09, P-2024-01, D-2024-01 to D-2024-03, D-2025-07, D-2025-09, D-2025-10, P-2026-06, D-2022-01, D-2026-05 to D-2026-07, S-2025-02, S-2025-03, S-2026-01) | No bearing on the Code, Review or Test propositions |
| P-2024-02 DORA 2024 | Not `Verified` (excluded by rule) |
| D-2025-05, D-2025-06, D-2026-04, S-2025-01, M-1984-01 | Not `Verified` |

## Rivals compared

Each assessment names the applicable ALT questions: ALT-3 and ALT-5 for every
COD-1 supporting row and ALT-1/2 where accepted counts keep pace; ALT-5 as the
REV-1 process component's weakening route; ALT-1/ALT-2 for the REV-1 mechanism;
ALT-6b for REV-2 and TST-2; ALT-1 for TST-2.

## Flow D state (not done in this commit)

The caller's scope excluded registry and brief changes. Under the
[per-cluster Flow D rule](../status-model.md#flow-d--changed-repository-content),
the register is now a changed use for every included source:

- The 17 included sources whose `Current use` does not list the register
  (D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13,
  P-2025-14, P-2026-07, P-2026-08, P-2026-09, P-2026-10, P-2026-12, P-2026-13,
  P-2026-14, P-2026-15, P-2026-16) need `report/appendices/mechanism-hypotheses.md`
  added to `Current use` in the registry and brief front matter, with
  `Integration audit = Needs re-verification` and `Last verified = —` until the
  end-of-cluster audit.
- The nine register sources (P-2026-01, P-2026-04, P-2023-01, P-2025-01, P-2026-03,
  P-2025-02, P-2025-03, P-2026-02, P-2026-05) have a changed use in the same file
  and need the same reset.
- #146 AC-4 owns the reset and the single end audit. Until then the registry's
  `Current use` does not reflect actual locations for the 17.

## Follow-ups

- Maintainer decision: confirm or reject the REV-1 process-component upgrade and
  the REV-2 non-split (above).
- #143 says the register "still has no Plausible / triangulated verdict"; AC-5
  should update it if the REV-1 upgrade stands.
- Brief notes, no change made: P-2026-12's 0.3- versus 0.5-point
  fix-minus-placebo discrepancy is already disclosed; P-2025-10's capabilities
  chapter is unread, so the small-batch moderator rows stay `Cannot distinguish`.
  No brief error was found that blocks a row.
- #92/#93/#94 AC-1 (node inventory with actual baseline) is not changed here; the
  inventories in the cards still record U for local delivery.
- Edition 1 needs H0–H5 verdicts, which C1 does not set.
