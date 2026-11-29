# Issue #146 (C1) implementation record — Code, Review and Test matrices and verdicts

Date: 2026-11-29. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146)
(sub-issues #92 COD-1/2, #93 REV-1/2, #94 TST-1/2). Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-146-c1-matrices`, from `main` at `abd9428` (merge of PR #156).
Primary flow: Flow D (changed repository use) under the per-cluster rule, with
Flow C for P-2026-04 (changed source edition, found in the first independent
review) and P-2025-02 (later arXiv versions, found in the repeat independent
review). Commits: `671a70f` (matrices and verdicts), `7b45e1e` (Flow D audit and
verification proposal, F-1), `a8cd7dd` (correction round 1, see
[Correction round 1](#correction-round-1-2026-11-29)) and the correction round 2
commit (see [Correction round 2](#correction-round-2-2026-11-29)).

This is the author's record. It is not an independent review. The first
independent review of head `7b45e1e`
([record](issue-146-2026-11-29-c1-independent-review.md)) and the repeat review
of head `a8cd7dd` ([record](issue-146-2026-11-29-c1-rereview.md)) each returned
`Corrections required`; the work record carries that outcome.

## What changed

Describes the head after correction round 2.

- `report/appendices/mechanism-hypotheses.md`: the Code, Review and Test cards
  each gain a dated "Assessment after #146 (C1), 2026-11-29" and V4 evidence
  matrices (seven matrices, 60 rows; REV-1 keeps its split with one matrix per
  part). Every earlier verdict in these cards is retained. Synchronization edits
  outside the cards: the *Assessment history* paragraph names the #146
  assessment and says it assigns no triangulated verdict; the E-CHEN-STRATTON
  entry points to the Review card for the current verdict and gains a dated
  edition note (4 August 2026 edition, superseded by an unreviewed 19 November
  2026 edition, pending Flow C re-review). Four register sentences corrected
  against the briefs in `7b45e1e` (R-1 to R-4 below) and the round 1 corrections.
- `evidence/SOURCES.md` and 26 source briefs: Flow D state for the 26 matrix
  sources (seven proposed `Verified / 2026-11-29`; seventeen gain the register in
  `Current use` and are reset to `Needs re-verification` / —); P-2026-04 and
  P-2025-02 set to `Needs re-review` / `Needs re-verification` / — under Flow C,
  with citation cells naming the unreviewed 19 November edition and the
  unreviewed arXiv v2–v4 respectively. Round 1 also adds dated notes to
  the P-2026-12 (design of the load figures) and P-2026-16 (denominators) briefs
  and changes the REV-2 strength listed in the P-2026-13 brief. Round 2 adds a
  Flow C note to the P-2025-02 brief and corrects a section locator in the
  P-2026-12 brief.
- `CHANGELOG.md`: one entry.
- `governance/memory.md`: one dated handoff line.
- `governance/work-records/2026-11-29-issue-146-c1-matrices.toml`: work record.
- `governance/reviews/issue-146-2026-11-29-c1-independent-review.md`: first
  independent review record, added unchanged in round 1.
- `governance/reviews/issue-146-2026-11-29-c1-rereview.md`: repeat independent
  review record, added unchanged in round 2.
- `governance/repository-intelligence/agent-context.json`: regenerated.
- This record.

No chapter 1–17 text, README, protocol, rule or other cluster's card changed.

## Verdicts before and after

| Hypothesis / part | Before | After | Matrix rows | Reason |
| --- | --- | --- | --- | --- |
| COD-1 | Provisional support | Provisional support (retained) | 18 | Three independent Supports families (NBER, Chen–Stratton, Faros weak), but none measures correct, accepted useful change; releases and Jira resolution are later-stage proxies, and #92 AC-2 forbids upgrading proxies. He et al.'s merged-PR re-estimate is contrary at the merge boundary. |
| COD-2 | Open | Open (retained) | 4 | No source evaluates task selection or a constrained change-size intervention; PR-size growth and DORA moderators are descriptive. |
| REV-1 (review-process component) | Provisional support | Provisional support (retained) | 6 | Review elapsed time is the only measure both moderate families share (Chen–Stratton submission-to-merge days; He et al. per-PR review lead and cycle time for AI-labelled PRs, a non-randomized label). Per-reviewer load is He et al. alone, as a descriptive organization-level series; Chen–Stratton measures the share of workers reviewing, not load per reviewer. Chen–Stratton's merge-latency, change-request and participation plots show pre-period movement with no pretrend test; +3.45 days has an approximate 95% interval of +0.31 to +6.59 days (brief); and the cited edition is superseded by an unreviewed one (Flow C). Faros and the Linux Foundation survey agree weakly. A later upgrade limited to elapsed time could be considered after the Flow C re-review of Chen–Stratton. |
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
  retrospective redefinition. REV-2 keeps a single `Open` verdict. A split REV-2
  verdict is a possible future refinement, not a pending decision.
- **TST-2, `Provisional support`.** One company's data, the authors' own technique,
  recall below the firm's own threshold and unmeasured human effort: the card's
  weakening condition ("worse relevant detection") is met in part.
- **REV-1 review-process component, an upgrade to the triangulated verdict.**
  Proposed in `671a70f` and withdrawn in correction round 1 (independent review,
  finding 2; the author's decision not to upgrade, the conservative default, which needs no maintainer approval). Not assigned: the two moderate
  families share only review elapsed time; per-reviewer load is one family's
  descriptive series; Chen–Stratton measures share of workers reviewing; the
  pre-period movement on Chen–Stratton's outcome plots limits attribution; and
  the Chen–Stratton edition cited is superseded by an unreviewed one. A later
  upgrade limited to review elapsed time could be considered after the Flow C
  re-review of Chen–Stratton.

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

- One Flow C re-review issue for both superseded sources, to be opened and
  linked on #146 / #143 so the escalation reaches the maintainer:
  - P-2026-04 (Chen–Stratton) against the 19 November 2026 edition: new brief
    version, then a complete re-audit of every use (`README.md`, first the
    undated line 19 sentence; `report/01_the_illusion.md`,
    `report/02_broken_mechanics.md`, the register's E-CHEN-STRATTON entry,
    comparison C2 and the #146 matrix rows and sentences, `REFERENCES.md`).
    Until then the register marks the August figures as superseded and no
    verdict is raised on them.
  - P-2025-02 (METR task horizon) against arXiv v4 (with v2 and v3 noted):
    new brief version (including whether v1's internal count differences
    remain), then a complete re-audit of every use (`README.md`,
    `report/02_broken_mechanics.md` Ch5, the register's E-METR-Horizon entry,
    comparison C8 and the #146 matrix rows and sentences, `REFERENCES.md`).
    Until then the register marks these uses as resting on v1 and no verdict
    rests on them.
- #143's statement that the register "still has no Plausible / triangulated
  verdict" stays true; no update needed.
- Brief notes, no change made: P-2026-12's 0.3- versus 0.5-point
  fix-minus-placebo discrepancy is already disclosed; P-2025-10's capabilities
  chapter is unread, so the small-batch moderator rows stay `Cannot distinguish`.
  No brief error was found that blocks a row.
- #92/#93/#94 AC-1 (node inventory with actual baseline) is not changed here; the
  inventories in the cards still record U for local delivery.
- Edition 1 needs H0–H5 verdicts, which C1 does not set.

## Flow D integration audit (cluster end, same PR)

Added on 2026-11-29 in the verification-proposal commit (item F-1), before
independent review. This is the author's audit. Nothing in this section states
that a review has taken place or that any source is verified; it lists the
proposed state and the trace that the review is asked to check. It replaces the
*Flow D state* section above as the current state.

**Branch currency.** `git fetch origin` on 2026-11-29: `origin/main` is still
`abd9428`, the parent of `671a70f` (0 commits behind). No merge was needed.

**Scope.** The 26 Source IDs in the seven matrices, checked by parsing every
matrix row of the register (26 IDs, 60 rows): D-2025-11, P-2023-01, P-2023-03,
P-2024-03, P-2025-01, P-2025-02, P-2025-03, P-2025-10, P-2025-11, P-2025-12,
P-2025-13, P-2025-14, P-2026-01, P-2026-02, P-2026-03, P-2026-04, P-2026-05,
P-2026-07, P-2026-08, P-2026-09, P-2026-10, P-2026-12, P-2026-13, P-2026-14,
P-2026-15, P-2026-16. Every assessment sentence that names one of them (by
author, study or Source ID) was traced; no source outside the matrices is named
in the new text. The audit covers every use changed during the cluster; #146 has
no earlier chapter merge, so the changed uses are those of `671a70f` plus this
commit's register corrections.

### State proposed in this commit, and one deviation from the plan

- **Nine register sources** (P-2023-01, P-2025-01, P-2025-02, P-2025-03,
  P-2026-01, P-2026-02, P-2026-03, P-2026-04, P-2026-05; P-2026-04's proposal is
  withdrawn in correction round 1, Flow C, and P-2025-02's in correction round 2,
  Flow C, so seven remain): `Current use` already
  lists the register and is unchanged. Proposed `Integration audit = Verified`,
  `Last verified = 2026-11-29` (from 2026-10-23 or 2026-10-24) in the registry and
  brief; brief `independent_review = "Confirmed"`, as the
  [same-PR rule](../status-model.md#same-pr-final-verification) requires of the
  head under review. Each brief gains a "Cluster-end Flow D proposal" section.
- **Seventeen sources** (D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11,
  P-2025-12, P-2025-13, P-2025-14, P-2026-07, P-2026-08, P-2026-09, P-2026-10,
  P-2026-12, P-2026-13, P-2026-14, P-2026-15, P-2026-16): `Current use` gains
  `report/appendices/mechanism-hypotheses.md` in the registry and the brief, and
  each brief's "Repository locations using the source" lists the new use (its
  "No report ... use" wording is corrected). **Deviation:** the plan was to
  propose `Verified / 2026-11-29` for these too. That is not possible in this
  PR. Their previous `Last verified` is already 2026-11-29 (#153), and the
  evidence-state transition gate (`validate_transition`) lets a changed verified
  integration surface stay `Verified` only with a strictly later date. A trial
  on this head (P-2026-07 with the path added and the date kept) failed with
  "changed verified integration surface requires Integration audit = Needs
  re-verification" and "... requires Last verified = —". The seventeen are
  therefore set to `Integration audit = Needs re-verification`, `Last verified
  = —`, the Flow D reset, with `Evidence review = Reviewed brief` kept. The brief
  `independent_review` stays `Confirmed`, the #153 outcome for the source and
  its earlier use, as for other `Needs re-verification` briefs (for example
  M-1984-01, S-2025-01); each brief's new "Cluster-end Flow D state" section
  says it is not a review of the #146 use. Their final `Verified` transition
  needs this audit to be independently confirmed and a date after 2026-11-29,
  so it belongs in a later change (a separate final verification PR, or a
  repeat of the same-PR path on a later date). Proposing
  `Last verified = 2026-11-30` here was considered and not adopted, because it
  would need the review to confirm on that date.

### Register corrections made in this commit

| # | Location | Before | After | Reason |
| --- | --- | --- | --- | --- |
| R-1 | COD-2 assessment, Armesto and Kolb | "later platform configurations coincide with more granular backlogs and lower validation issue load" | all agentic configurations have more granular backlogs (5,850 versus 3,200 tasks); only V3/V4 coincide with lower issue load, V1/V2 had higher load | Brief: tasks 5,850 for each of V1–V4 versus 3,200; §6 "Agentic configurations produce more granular backlogs than the traditional baseline"; issue load per 100 tasks 8.63/8.17 (V1/V2) versus 8.03 baseline, 4.19/2.09 (V3/V4). The old sentence tied granularity to the later versions only, which overstated a smaller-change association. |
| R-2 | REV-1 process component, Chen–Stratton limit | "earlier assistant estimates do not show the same significant increases" | assistant estimates show no significant change in merge elapsed time, formal change requests or comments per PR; only reviewer participation rises, modestly | Brief table: assistants' elapsed days −0.38 (0.97), change requests +0.94 pp (0.55), comments +0.05 (0.07), but workers reviewing +1.76 pp (0.61), about +8.4%, which excludes zero. The old wording implied no significant increase at all. |
| R-3 | REV-1 process component, Linux Foundation | "the Linux Foundation maintainer survey" | "the Linux Foundation survey's maintainer reports" | The survey covers contributors and maintainers (n = 234; 206 identify as contributors and 134 as maintainers, overlapping). The source words the review-time result as maintainers' reports. Figure 1's note gives 174 respondents for a cross-tabulation (Q39 × Q28 × Q29); 174 exceeds the 134 maintainers and is not a maintainer count; the report does not explain it. (Corrected in round 1, finding 7.) |
| R-4 | COD, REV and TST assessment openings | "sources that are `Verified` ... on this date" | "were `Verified`"; the COD opening adds that this was before the #146 Flow D reset and that the registry shows current states | Seventeen of the sources are reset to `Needs re-verification` by this commit; the date-bound statement stays true only in the past tense. |

No matrix row (direction, strength or family) needed a change.

### Claim-to-source trace

"Brief" means the source's evidence brief, section named. Directions differing
from the brief's card table are explained under *Sources considered* above.

| Source | Matrix rows | Register statements traced | Brief support | Result |
| --- | --- | --- | --- | --- |
| P-2026-01 NBER | COD-1 Supports/Moderate; REV-1 mech. CD/Weak | Commits far more than releases, headline about +240% versus +30%, positive releases; releases of recently contributed-to repositories as a later-stage proxy; outcome populations differ; describes the mechanism without measuring capacity | Figure 1 headlines "30%, 180%, 240% more commits", "30% more releases" (September revision); release definition (Appendix C4); comparison table "outcome populations differ"; complementarity calibration "not a direct estimate of review staffing" | Supported. "Headline" correctly signals the cumulative display, not a compounded estimate. |
| P-2026-04 Chen–Stratton | COD-1 Supports/Moderate; REV-1 proc. Supports/Moderate; REV-1 mech. CD/Moderate; REV-2 CD/Weak | +23% PRs per active worker-month; +3% resolved issues (about −6% to +12%); no formal test of the difference; 3.45 extra elapsed days on 7.03; more change requests and comments, broader reviewer participation; assistant estimates (R-2); pre-period movements; near-80% AI review take-up; E-CHEN-STRATTON now points to the Review card | Outcome table (+1.22 on 5.34 = 22.8%; +0.12 (0.17) on 3.67, derived −5.8% to +12.4%; +3.45 (1.60) on 7.03; change requests +11.84 pp; comments +0.58; reviewing +4.14 pp); "not a statistical test of their difference"; visual diagnostic on pre-period movement; Figure 14 near-80% take-up, "not a controlled evaluation" | Supported after R-2 **against the 4 August 2026 edition only**. Round 1: the canonical URL serves a 19 November 2026 edition with different figures (independent review, finding 1); the source is `Needs re-review` under Flow C, the register marks the August figures as superseded, the REV-1 process sentence now states the interval and the pre-period movement, and no verdict is raised on this source. |
| P-2025-11 Faros | COD-1 Supports/Weak; COD-2 CD/Weak; REV-1 proc. Supports/Weak; REV-1 mech. CD/Weak | +98% merged PRs within teams; no significant company-level correlation for throughput, DORA metrics or quality KPIs; review time +91%; average PR size +154%; vendor, descriptive | Directly observed findings (verbatim quotes); card table COD-1 "Supports (weak)", REV-1 "Supports (review-process component)"; capacity not measured | Supported. |
| P-2026-12 He et al., enterprise | COD-1 Weakens/Weak; COD-2 CD/Weak; REV-1 proc. Supports/Moderate; REV-1 mech. CD/Moderate; REV-2 CD/Weak | Merged-PR re-estimate +0.347 versus +0.354, merge rate 91% to 85%, correctness unmeasured, gate changed; median PR size 35 to 61 lines; one enterprise, proprietary data; PR volume 3.1×, reviewer pool 1.5×, load about 2.0× (round 1: labelled as descriptive organization-level series over a January–April 2025 baseline; Table IV as per-PR estimates on a non-randomized label); post-mandate review lead +0.181, cycle +0.202 (about +20%, +22%); substantive human review about 39% to 21%; P90 cycle time peaked and receded; no significant effect on rounds or coverage; reverts fell; fix-minus-placebo null, p = 0.78; automated review about 19% to 84% | Footnote 6; "Is it real work?"; design section; §IV-C review load; Table IV; App. C-D; App. E-D; derived exp(0.181) − 1 = 19.8%, exp(0.202) − 1 = 22.4%; strength "moderate for the review-load and coverage observations" | Supported after round 1 (finding 3: the earlier "staggered DiD" attribution of the load figures was wrong; the brief gains a design note). The 0.3- versus 0.5-point discrepancy stays disclosed in the brief; the register quotes only the reported p. |
| P-2025-12 He et al., Cursor | COD-1 CD/Weak; REV-1 mech. CD/Weak; TST-1 CD/Weak | Activity and static-structure proxies without an accepted-change endpoint; describes the mechanism without measuring capacity; "quality assurance as a major bottleneck" is the authors' interpretation, testing not measured | Abstract quote; card table COD-1 "correct useful change is not measured", TST-1/REV-1 "Context ... testing and review were not measured" | Supported. |
| P-2026-02 Agarwal et al. | COD-1 CD/Weak | One author family with the enterprise study; activity and structure proxies | Dependence note in P-2025-12 and P-2026-12 briefs; structural metric table | Supported. |
| P-2025-03 Xu et al. | COD-1 CD/Weak; REV-1 proc. CD/Weak; REV-1 mech. CD/Weak | Activity, rework proxies without accepted change; core review-count estimate uncertain (p = .086); describes without measuring capacity | Design table (rework = follow-up commits); Table 11 core reviews .0628 (.0366), p = .086; "does not identify review work as the cause" | Supported. |
| P-2025-10 DORA 2025 | COD-1, COD-2, REV-1 mech., REV-2: all CD/Weak | Adoption associated with higher self-reported throughput and code quality and higher instability; no activity-to-accepted-change contrast; no relationship with friction; verification-cost reading is the authors' conjecture; small batches as moderator, capabilities chapter unread | Directly observed findings (pp. 38–42); p. 40 friction quote "context for REV-1 (verification cost) only"; ALT-1 and REV-2 rows "capabilities chapter unread" | Supported. "Names small batches" rests on the posts and the p. 50 summary, as the brief records. |
| P-2023-01 Peng et al. | COD-1 CD/Weak | Task experiment with a favourable local task-time result; no candidate-versus-accepted-change comparison | Findings table: completion time 71.17 versus 160.89 minutes; success-rate difference inconclusive | Supported. |
| P-2025-01 METR 2025 | COD-1 CD/Weak | Task trial with an adverse local result; no accepted-change endpoint | Findings table: adjusted +19% task time with AI allowed (CI +2 to +39%), familiar open-source repositories | Supported. |
| P-2026-03 METR 2026 update | COD-1 CD/Weak | Uncertain local result; same METR programme as P-2025-01 (one family) | Findings table: −18% and −4% raw time estimates, both intervals cross zero; 10 returning developers | Supported. |
| P-2025-02 METR horizon | REV-1 mech. Weakens/Weak; REV-2 CD/Weak | Internal scoring exercise faster than implementation weakens equating checking time with doing time; bounds effort claims | Appendix B2 "Time to score": 3.5 and 8 minutes, all issues faster to score than to complete; "not a representative estimate of production ... review" | Supported **against arXiv v1 only**. Round 2: arXiv lists v2–v4 (repeat review, N-1); the source is `Needs re-review` under Flow C, the register marks its uses as resting on v1, and no verdict rests on it. The reviewer reports the scoring finding in v4 Appendix C.2; not yet re-reviewed. |
| P-2026-05 Shen–Tamkin | COD-1 CD/Weak; REV-1 mech. CD/Weak | Local learning result; individual comprehension adjacent to the ownership gate, no team ownership | Findings table: lower immediate quiz score (d = 0.738), uncertain task time, favourable completion | Supported. |
| P-2025-13 Chen et al. | COD-1 CD/Weak | Task experiment, local correctness result; no accepted-change endpoint | Card table COD-1 "Context (favourable local result)", 25% → 60% on six tasks | Supported. |
| P-2026-14 Balepur et al. | COD-1 CD/Weak; REV-1 mech. CD/Weak; REV-2 CD/Weak | Local result; individual comprehension adjacent to ownership; exploratory association of file-by-file acceptance with comprehension (n = 7 versus 6) suggests but does not test a practice | Card table COD-1 and REV-2 rows; HUM-1 row (comprehension, self-rated ownership, no team measure) | Supported. The REV-1 row is the card-prose judgment stated in the register ("adjacent ... measure no team ownership"). |
| P-2026-15 Bergh et al. | COD-1 CD/Weak; REV-1 mech. CD/Weak | Local learning result; individual comprehension adjacent to ownership, no team ownership | Card table COD-1 "Context"; HUM-1 row; "not durable or team ownership" (registry) | Supported, same judgment as P-2026-14. |
| P-2026-10 Gardella et al. | COD-1 CD/Weak | Local result on task performance and retention; no delivery endpoint | Card table COD-1 "Context ... no delivery endpoint" | Supported. |
| P-2023-03 Kazemitabaar et al. | COD-1 CD/Weak | Local result on authoring and learning; no delivery endpoint | Card table COD-1 "Context ... no delivery endpoint" | Supported. |
| P-2025-14 Stray et al. | COD-1 CD/Weak | No significant commit change at NAV: an absent trigger, not a test | Card table H0-A and COD-1 "Context", "No significant commit-activity change" | Supported. |
| P-2026-09 Armesto and Kolb | COD-2, REV-1 mech., TST-1, TST-2: all CD/Weak | R-1 sentence; longer validation under tool-centric use; higher validation-stage issue load, how tests were produced not stated; acceptance-criteria validation coinciding with lower issue load in cumulative, non-ablated versions; retrospective, vendor-authored | Tables 3 and 6–9; V3 adds acceptance-criteria validation; "not ablations", provenance not stated; authors lead the platform developer | Supported after R-1. The brief records no test-production data, which is what the TST-1 sentence says. |
| P-2024-03 Cihan et al. | REV-1 proc. CD/Weak; REV-2 Weakens/Weak | 73.8% of automated comments resolved; average closure 5h52m to 8h20m; one of three projects faster; follows an AI reviewer, not AI-generated demand | Verbatim checks; per-project 6h06m → 3h07m; REV-1 row "not the REV-1 exposure"; REV-2 "weakens a 'lower cost' reading only for elapsed time" | Supported. The weak `Weakens` row is bounded to elapsed time in the register sentence. |
| P-2026-08 Crupi et al. | REV-2 Weakens/Moderate | ChatGPT-4 Turbo matched 10% of 447 (23% with partial); about 43% of sampled extra comments meaningful; 56% no-issue approvals with fuller context; authors expect higher review cost; complementary role left open | Directly observed findings; derived 45/447, 103/447, 115/269 = 42.8%; §4.2 quote; strength "moderate for the overlap result" | Supported. "56% of changes" is 56% of the 155 PRs that fit the fuller-context prompt. |
| P-2026-13 Kaufman et al. | REV-1 mech. CD/Weak; REV-2 Weakens/Weak (round 1, finding 5; was Moderate); TST-1 CD/Weak; TST-2 CD/Weak | About half of incorrect postconditions accepted, controlled single-function task, without overload; comments no overall benefit, longer responses, under-specified comments raised confidence; human checks of generated oracles only indirect for TST-2 | §6.1 49.0% accuracy on incorrect; comment results; response times 94.3 s versus 105.3–114.5 s; confidence 4.25 versus 3.99 against no comment; REV-1/TST-1 rows "Context"; strength "moderate within the task ..., weak for production review" | Supported after round 1; REV-2 is a production review remedy, so `Weak`. TST-2 is not in the brief's card table; the inclusion is the stated register judgment ("only indirectly"). |
| P-2026-07 Du et al. | REV-2 CD/Weak; TST-2 Supports/Weak | 94–98% of false alarms eliminated by LLM4PFA, the authors' own technique, at low machine cost; recall 0.75–0.88 below the firm's 90% threshold; human effort unmeasured; one company | Table 2 values; §5.1.1 quote; Table 4 cost; "LLM4PFA is the authors' own earlier technique"; TST-2 row "Supports (narrow, bounded)"; strength "weak for labour or lifecycle value" | Supported. |
| P-2026-16 Linux Foundation | REV-1 proc. Supports/Weak; REV-1 mech. CD/Weak; REV-2 CD/Weak | Increased review time reported by 64%, 55%, 46% of maintainers (large, medium, small); self-reported; solo maintainers' reduced review time approaches or exceeds an increase; policies and self-reported review time savings are adoption, not evaluation | Directly observed findings (text; Figure 1 note n = 174, a cross-tabulation count above the 134 self-identified maintainers, unexplained in the report; role quote); time savings 44% for code review and feedback (n = 96); REV-1 row "Supports (weak, self-reported)"; REV-2 "Context" | Supported after R-3 as corrected in round 1 (finding 7); the brief records the 134 / 206 counts. |
| D-2025-11 GitHub | REV-1 mech. CD/Weak; REV-2 CD/Weak | Vendor commentary asserting the mechanism without measuring capacity; "roughly a third" claim for AI pre-review with no stated basis (round 1, finding 6; was "unquantified claim") | Documented content ("roughly a third", no measure); REV-1 and REV-2 rows "Context"; strength "weak context" | Supported. |

CD = `Cannot distinguish`. Independence families were checked against each
brief's dependence notes: the three Vasilescu-group studies share one family
(P-2025-12 and P-2026-12 briefs), the two METR productivity studies share one,
P-2025-13 and P-2026-14 share an author but not data and never both carry
`Supports`, and every other source has its own data. The REV-1 process
component's two `Supports`/`Moderate` families (jellyfish-firm-telemetry,
cmu-vasilescu-group) are distinct; after round 1 no triangulated verdict rests on
them.

### Other surfaces checked

- `README.md`, `REFERENCES.md`, `evidence/README.md`, `report/01`–`03`,
  `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`, `DOCTRINE.md`: searched for
  COD-1/2, REV-1/2, TST-1/2, "Provisional", "triangulated" and "verdict". No
  reader-facing summary lists these verdicts. `report/02_broken_mechanics.md`
  ("the REV-1/REV-2 assessment separates the supported process component from
  those causal and capability questions") stays accurate under the retained
  `Provisional support`.
  The register's own summaries (*Assessment history*, "No full-chain
  Plausible — triangulated verdict", the #87 comparison table) were checked; the
  full-chain statement stays true. No change.
- `governance/memory.md` "Reason for the replan ... no triangulated verdicts" is
  dated history of 2026-11-28 and stays; a dated #146 line is added.
- `REFERENCES.md` entries for the 26 sources: unchanged and still accurate; no
  bibliography text depends on a verdict.
- Protocol implications: **No protocol change** for every source; no protocol
  uses these verdicts.

### Checklist (integration-audit completion checklist)

Met on this head, for independent review: current rules read; source versions
unchanged from the reviewed briefs (not met for P-2026-04, found changed in the
first independent review; P-2026-04 is withdrawn from the proposal and reset
under Flow C in round 1; not met for P-2025-02, whose later arXiv versions were
found in the repeat review; it is withdrawn and reset under Flow C in round 2); reviewed briefs exist; every changed use
searched and traced (above); numbers, units and populations checked against
the briefs; strength and fit checked row by row; source hypothesis comparisons
match the briefs or the stated deviations; neighbouring report and README text
assessed; protocol outcome recorded; `Current use` records actual locations for
all 26; brief and registry match (`evidence_state_check`). Open: independent
review (`Confirmed` required); for the seventeen, the final `Verified`
transition; for P-2026-04 and P-2025-02, the Flow C re-review. After round 1 no human decision
is pending for REV-1 or REV-2: both verdicts are retained.

**Expected checks on this head.** Every check passes except the Repository
Gate, which is expected to fail only because the work record is not
`Confirmed` while seven register sources carry a new `Last verified` date
(corrected in round 2, finding N-2). Independent review of this exact head is
next.

## Correction round 1 (2026-11-29)

Added on 2026-11-29 after the first independent review of head `7b45e1e`
(Claude Fable 5.2, separate clean-context session), recorded at
[issue-146-2026-11-29-c1-independent-review.md](issue-146-2026-11-29-c1-independent-review.md),
outcome `Corrections required`. This round adds that record unchanged and applies
every numbered finding in one commit that is not record-only. Decisions taken by
the author before this round (decisions are the conservative default; no
maintainer approval needed): do not upgrade REV-1's review-process component;
keep a single `Open` REV-2 verdict; treat the new Chen–Stratton edition as a
Flow C trigger in this PR. No figure from the 19 November 2026 Chen–Stratton
edition is imported into any matrix row, sentence or verdict; the figures in the
brief's dated note are the reviewer's observations, recorded only to identify
the change. No original was reopened by the author in this round.

State after this round: P-2023-01, P-2025-01, P-2025-02, P-2025-03, P-2026-01,
P-2026-02, P-2026-03 and P-2026-05 keep the proposed `Reviewed brief` /
`Verified` / 2026-11-29 with brief `independent_review = "Confirmed"`, for the
repeat review of the new head. P-2026-04 is `Needs re-review` /
`Needs re-verification` / —. The seventeen stay `Needs re-verification` / —.
The work record stays `Corrections required`, so the Repository Gate is still
expected to fail only with the Verified-without-`Confirmed` message. Every
hypothesis verdict in the Code, Review and Test cards is the one held before
#146; no maintainer decision is pending for REV-1 or REV-2.

| Finding | Location | Fix |
| --- | --- | --- |
| 1 — Chen–Stratton (P-2026-04) has a newer edition | `evidence/SOURCES.md` P-2026-04; brief front matter and first section; register COD-1, REV-1 process and REV-2 sentences and E-CHEN-STRATTON; this record (trace row, checklist, follow-ups) | Flow C per the [status model](../status-model.md#flow-c--changed-or-superseded-source): `Evidence review = Needs re-review`, `Integration audit = Needs re-verification`, `Last verified = —` in registry and brief; the `Verified` / 2026-11-29 proposal is withdrawn. The registry citation names the 4 August edition as the reviewed one and the 19 November edition as not yet reviewed. The brief's "Cluster-end Flow D proposal" section is replaced by a dated "Flow C state" note: the 19 November 2026 edition at the same URL (655 firms, 720,542 workers, data to August 2026; PRs +35.7%, issues +13.7% "borderline significant", epics +18.0%, submission-to-merge +56.1%), not yet reviewed; its "unchanged" statement withdrawn. The register keeps the four P-2026-04 matrix rows, which describe the reviewed 4 August edition; E-CHEN-STRATTON gains an edition note, and every Chen–Stratton figure in the COD-1, REV-1 and REV-2 assessments is marked as from the 4 August 2026 edition, superseded by the 19 November edition pending Flow C re-review. Follow-up recorded: Flow C re-review of P-2026-04 and re-audit of all its uses. The validator accepts a `Needs re-review` source in a matrix (it checks only that the Source ID is registered); no tool change. |
| 2 — REV-1 upgrade scoped beyond two families | Register REV-1 assessment heading, process paragraph and matrix label; *Assessment history*; `CHANGELOG.md`; `governance/memory.md`; this record (verdict table, verdicts considered); work record | Not upgraded: `Provisional support` restored everywhere. Rationale rewritten to the reviewer's narrower reading: elapsed time is the only measure both moderate families share; per-reviewer load is He et al. alone (descriptive series); Chen–Stratton measures the share of workers reviewing, not load per reviewer; the pre-period movement on Chen–Stratton's merge-latency, change-request and participation plots (no pretrend test) is stated at the claim; the +3.45-day estimate is given with the approximate 95% interval the brief records (+0.31 to +6.59 days); the relation is written as an association in the observed settings. The paragraph notes that a later upgrade limited to review elapsed time could be considered after the Flow C re-review of Chen–Stratton. |
| 3 — He et al. load and coverage figures attributed to the wrong design | Register REV-1 process paragraph; P-2026-12 brief; this record (trace row) | The register now labels PR volume 3.1×, reviewer pool 1.5×, load about 2.0× and the substantive-review share as descriptive organization-level series over a January–April 2025 baseline, quoting the authors ("report them descriptively rather than model them"), with PR volume as total volume; Table IV is described as a per-PR regression on a non-randomized label. "staggered difference-in-differences" is removed from that sentence. The P-2026-12 brief (reset in this PR) gains a dated design note stating the same and reading its "moderate for the review-load and coverage observations" strength note accordingly: the register's `Moderate` row rests on the Table IV estimates. |
| 4 — open maintainer decision | This record (verdicts considered, follow-ups, checklist, 2026-11-30 alternative); work record `human_decision` | Both verdicts are retained (REV-1 process `Provisional support`; REV-2 a single `Open`), so no decision is pending. Wording that left the REV-1 upgrade, the REV-2 split or the 2026-11-30 date "to the maintainer" is removed. The REV-2 split is recorded in the register and here as a possible future refinement, not a pending decision. |
| 5 — P-2026-13 strength in REV-2 | Register REV-2 matrix and prose; P-2026-13 brief matrix-row lists; this record (trace row) | Row set to `Weakens` / `Weak`; the REV-2 prose says the task is a controlled single-function task and so weak for production review, as the brief's strength note says. |
| 6 — "GitHub's unquantified claim" | Register REV-2 paragraph; this record (D-2025-11 trace row) | Now "GitHub's 'roughly a third' claim, which has no stated basis". |
| 7 — R-3 denominator | This record (R-3, P-2026-16 trace row); P-2026-16 brief | R-3 and the trace row now say that the source words the result as maintainers' reports, the report counts 134 maintainers and 206 contributors (overlapping) among 234, and Figure 1's note gives 174 respondents for a cross-tabulation (Q39 × Q28 × Q29), more than the 134 maintainers, unexplained. The P-2026-16 brief (reset in this PR) gains a dated denominator note with the 134 / 206 counts and this ambiguity. The register sentence is unchanged, as the review allows. |
| 8 — "What changed" contradicts the head | This record, opening lines and "What changed" | Opening lines and "What changed" rewritten to describe the head after this round (register, registry and 26 briefs, changelog, memory line, work record, review record, regenerated Repository Intelligence context, this record). |

Observations in the review needing no correction were not acted on, except that
the REV-2 prose now says the tested aids did not deliver as tested (the
reviewer's caution on the non-split).

Next: independent review of this delta; then a record-only commit.

## Correction round 2 (2026-11-29)

Added on 2026-11-29 after the repeat independent review of head `a8cd7dd`
(Claude Fable 5.2, separate clean-context session), recorded at
[issue-146-2026-11-29-c1-rereview.md](issue-146-2026-11-29-c1-rereview.md),
outcome `Corrections required`. This round adds that record unchanged and applies
N-1 to N-3 in one commit that is not record-only. The decision to reset
P-2025-02 under Flow C, rather than keep the pinned v1 with a dated decision, was
taken by the author (decisions are the conservative default; no maintainer
approval needed); it mirrors round 1's treatment of P-2026-04. Originals opened
by the author in this round: the arXiv abstract page of 2503.14499 (version
history) and the v3 HTML of 2607.01904 (section of one quote), both through a
helper-model reading. No figure from arXiv v2–v4 of P-2025-02 is imported into
any matrix row, sentence or verdict.

State after this round: P-2023-01, P-2025-01, P-2025-03, P-2026-01, P-2026-02,
P-2026-03 and P-2026-05 keep the proposed `Reviewed brief` / `Verified` /
2026-11-29 with brief `independent_review = "Confirmed"`, for review of the new
head. P-2026-04 and P-2025-02 are `Needs re-review` / `Needs re-verification` /
—. The seventeen stay `Needs re-verification` / —. The work record stays
`Corrections required`, so the Repository Gate is still expected to fail only
with the Verified-without-`Confirmed` message. Every hypothesis verdict in the
Code, Review and Test cards is the one held before #146. No matrix row changed.

| Finding | Location | Fix |
| --- | --- | --- |
| N-1 — P-2025-02 (METR task horizon) has later arXiv versions | `evidence/SOURCES.md` P-2025-02; brief front matter and first section; register E-METR-Horizon and the two #146 REV-1 mechanism and REV-2 sentences that cite it; this record (opening, "What changed", state section, trace row, checklist, follow-ups); `CHANGELOG.md`; `governance/memory.md`; work record | Flow C per the [status model](../status-model.md#flow-c--changed-or-superseded-source): `Evidence review = Needs re-review`, `Integration audit = Needs re-verification`, `Last verified = —` in registry and brief; the `Verified` / 2026-11-29 proposal is withdrawn. Version history checked by the author on the [arXiv abstract page](https://arxiv.org/abs/2503.14499) on 2026-11-29: v1 18 March 2025, v2 30 March 2025, v3 25 February 2026, v4 10 July 2026 (comment: adds Chris Painter as author). The registry citation names v1 as the reviewed version, still served at its own URL, and v2–v4 as not yet reviewed. The brief's "Cluster-end Flow D proposal" section is replaced by a dated "Flow C state" note recording v2–v4, that v1 remains served at its own URL, and that the finding the #146 rows use (scoring 3.5 and 8 minutes per run, faster than implementing) is reported by the reviewer as still present in v4 Appendix C.2 but not yet re-reviewed; its "unchanged" statement is withdrawn. The register keeps the two matrix rows unchanged; E-METR-Horizon gains a version note, and the two #146 sentences citing the source are marked as resting on v1, pending Flow C re-review. Follow-up: one Flow C re-review issue for P-2026-04 and P-2025-02 (see *Follow-ups*). |
| N-2 — stale count in "Expected checks on this head" | This record | "the nine register sources" corrected to seven, the count proposed `Verified` on this head. |
| N-3 — section locator of the He et al. quote | P-2026-12 brief, design note | The author checked the [v3 HTML](https://arxiv.org/html/2607.01904v3) on 2026-11-29: the sentence "… so we report them descriptively rather than model them" is in §III-C "Analysis Approach" (paragraph "Downstream models"), not §IV-C. Locator corrected to §III-C; the note says the figures themselves are in §IV-C. |

Observations taken up where cheap: `CHANGELOG.md` no longer says the matrices are
"from 26 `Verified` sources" but that the sources were `Verified` when the
matrices were written (observation 3); "PR owner" wording is replaced by "the
author (decisions are the conservative default; no maintainer approval needed)"
in this record and the work record (observation 1). The stale "No independent
review ... yet" wording in the seven remaining proposal briefs is left unchanged
(observation 2), as is the heading of the *Flow D state* section (observation 4).
The escalation of P-2026-04 and P-2025-02 to the maintainer on #146 or #143,
with an owning Flow C re-review issue, is a follow-up outside this commit.

Next: independent review of this delta; then a record-only commit.
