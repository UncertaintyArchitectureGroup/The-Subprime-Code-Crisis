# Issue #153 phase 1, Batch A — Flow A implementation record

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch `issue-153-phase1-flow-a`, base `origin/main` `1aa652e`.
R0 inputs: [discovery report](issue-145-2026-11-28-discovery-report.md),
[candidates](issue-145-2026-11-28-candidates.json),
[continuation](issue-145-2026-11-28-candidates-continuation.json).

This is the author's record, written before independent review. It does not
state that anything is reviewed, verified, merged or ready for merge.

## Start-of-work declaration

- Active issue and live master plan: #153; #143.
- Maintainer approval of this issue's scope/acceptance: maintainer decision of
  2026-11-29 on #143 ([comment](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143#issuecomment-7255882585)):
  phase 1 is #153, the nine R0-accepted objects first. Prerequisites #150, #151, #152 are merged (`1aa652e`).
- Selected primary flow: **Flow A — Add source**, for nine objects.
- Files in scope: nine new briefs; `evidence/SOURCES.md`; `evidence/primary/README.md`,
  `evidence/secondary/README.md`, `evidence/documentary/README.md`; `REFERENCES.md`;
  `CHANGELOG.md`; `governance/memory.md`; this record; the work record; RI output.
- Source IDs in scope: S-2023-01, P-2024-02, P-2024-03, D-2025-11, P-2025-11,
  S-2025-06, P-2025-10, S-2025-07, P-2025-12.
- Evidence review required: Yes. Integration audit required: Yes (repository-wide).
- Content synchronization assessment required: Yes (registry, briefs, indexes, bibliography).
- Independent reviewer available: not in this session; to be arranged (a different
  model in a clean session without these notes qualifies).
- Substantive-change discussion potentially required: Yes, if an audit finding
  touched a report claim, verdict, protocol or map. None did (see below), with one
  attribution-text item flagged for the final step.
- Mandatory playbooks read: `AGENTS.md`, status model, evidence review, integration
  audit, independent review, templates, content synchronization, PR process,
  hypothesis evaluation; `evidence/README.md`, `evidence/SOURCES.md`, `REFERENCES.md`.

Out of scope, as #153 states: the DORA 2025 value stream management chapter
(held), R01 Kersten (held) and the 14 #111 candidates (Batch B). No hypothesis
card, verdict, evidence matrix, report claim, protocol or map is changed.

## Access method and its limits (applies to every source)

- `curl` through the egress proxy reached only `cloud.google.com` (and GitHub's
  API). For the two DORA/Google Cloud blog posts and the DORA 2024 announcement,
  raw HTML was saved and parsed by script; quotes from them are **byte-checked**.
- Every other host (thoughtworks.com, github.blog, arxiv.org, faros.ai, bain.com,
  aws.amazon.com, dora.dev, services.google.com) refused a direct connection
  (HTTP 403 from the proxy). These originals were read with **WebFetch**, which
  converts a page or PDF to text and answers through a helper model. Each quote
  in the briefs was confirmed with an exact-string prompt ("does this string
  appear exactly?") against that conversion. This is a stronger check than R0's
  free extraction, but it is **not a byte-level comparison**, and WebFetch refuses
  quotes over 125 characters, so long sentences are quoted in part and marked so.
- No browser was connected. No form was submitted, nothing was downloaded beyond
  the three Google Cloud HTML pages, and no account was used.

## Per-source record

| R0 ID | Source ID, file | Version reviewed | Access depth | Verified verbatim | States set |
| --- | --- | --- | --- | --- | --- |
| R02 | S-2023-01, `evidence/secondary/2023-boeckeler-genai-delivery.md` | Live page dated 2023-11-29 | Full page (WebFetch) | Pitfall heading; "fill the backlog faster"; "more maintenance and technical debt"; "the value of all of those features"; team-system sentence; "Measure outcomes over outputs"; 30% sentence | Reviewed brief / In progress / — |
| C01 | P-2024-02, `evidence/primary/2024-dora-accelerate-state-of-devops.md` | Report v.2024.3 (per errata); announcement 2024-10-22 | Announcement only (raw HTML); errata and Google Research pages (WebFetch); **report PDF unread** (all routes refused) | Announcement sentences on the 25% adoption contrast, −1.5% throughput, −7.2% stability, process/delivery sentence | **Brief in progress / Not started / —** |
| R12 | P-2024-03, `evidence/primary/2024-cihan-automated-code-review.md` | arXiv v2, 2024-12-28 | Abstract page and v2 PDF text (WebFetch); figures not seen | Four abstract strings; Beko affiliation sentence; cost statement | Reviewed brief / In progress / — |
| R11 | D-2025-11, `evidence/documentary/2025-github-code-review-ownership.md` | Live page dated 2025-07-14 | Full page (WebFetch); alias paths not re-checked | Seven strings incl. heading, "team classrooms", "only moves the bottlenecks", "roughly a third" | Reviewed brief / In progress / — |
| C05 | P-2025-11, `evidence/primary/2025-faros-ai-productivity-paradox.md` | Report page dated 2025-07-23 (data June 2025) | Report page (WebFetch); full report landing page has no text; onward page unreachable; no form used | Five strings; one with a non-breaking hyphen, quoted in part | Reviewed brief / In progress / — |
| C29 | S-2025-06, `evidence/secondary/2025-bain-pilots-to-payoff.md` | English page, 2025-09-23 (R0 read a locale copy) | Full page (WebFetch); figure images unread | Six strings | Reviewed brief / In progress / — |
| C03+C04 | P-2025-10, `evidence/primary/2025-dora-ai-assisted-development.md` | Report v. 2025.2; posts 2025-09-23 and 2025-12-10 | Posts in full (raw HTML); report pp. 1–51 (WebFetch conversion ends inside p. 51); **unread: p. 52 onward incl. VSM, methodology, appendix** | p. 3 amplifier and "downstream chaos" sentences; p. 35; p. 40 (part); p. 42; p. 5 VSM; blog sentences byte-checked | Reviewed brief / In progress / — |
| C18 | S-2025-07, `evidence/secondary/2025-patzak-ai-assistant-measurement.md` | Live page, displayed 2025-10-29, modified 2025-11-05 | Full page (WebFetch) | Five strings | Reviewed brief / In progress / — |
| C54 | P-2025-12, `evidence/primary/2025-he-cursor-velocity-quality.md` | arXiv v3, 2026-01-26 (R0 read v2) | Abstract page and v3 PDF text (WebFetch); replication package not opened | Three abstract strings; Table 2 rows; §5.1.2 and §5.2 complexity sentences | Reviewed brief / In progress / — |

### Differences from the R0 record found in this review

- C04 post: displayed date and `datePublished` are **2025-12-10**, not 2025-12-09.
- C18: page metadata shows a modification on **2025-11-05**.
- R12: current version is **v2**; its acknowledgements name **ITEA4 GENIUS** support,
  while R0 recorded no funding statement in v1 (not reconciled; v1 not reopened).
  The paper names two different GPT-4 variants (§I versus §III-A).
- C54: current version is **v3** with an MSR '26 journal reference; the paper's
  §5.1.2/§5.2 cite a 25% complexity increase that conflicts with Table 2 (41.64%).
  Shyam Agarwal, Hao He and Bogdan Vasilescu are also the authors of P-2026-02.
- C29: R0 read a locale copy and inferred the English URL; the English URL was read here.
- C03: the report's own trust figure on p. 31 refers to AI-generated output, while
  p. 4 and the blog say code.

## Decisions and judgment calls

1. **C03 + C04 as one object (P-2025-10).** The companion post reports the
   capabilities model "From the same set of respondents", adds no data and
   summarizes the report's own capabilities chapter. Registry precedent: a study
   and its first-party author report form one object (P-2025-01); a new study
   forms a new object (P-2026-03). R0 routed them as one object. The separate
   "DORA AI Capabilities Model report" PDF linked from the post was not read and
   is not part of this registration.
2. **P-2024-02 left at `Brief in progress / Not started`.** The evidence-review
   checklist requires the correct original to be read. Only the announcement was
   accessible; the report's method, sample and uncertainty are unread. The brief
   records the announcement and lists the pending items. Completing it needs the
   report PDF by another route; then the remaining Flow A steps apply.
3. **P-2025-10 reviewed with a partial read.** The maintainer's #153 scope holds the
   VSM chapter separately while keeping C03 in Batch A. The brief is bounded to
   pp. 1–51 and the two posts; it states the methodology chapter is unread and
   adopts no magnitude. A reviewer may judge this insufficient for `Reviewed brief`;
   the alternative is the P-2024-02 treatment.
4. **Faros reviewed from the report page.** Precedent S-2025-05 (accessible
   introduction only) allows a reviewed brief bounded to what was read. The full
   report was not read and the brief claims nothing from it.
5. **Classification.** Primary empirical: DORA 2024 and 2025 (survey, as P-2024-01),
   Faros (vendor telemetry, as P-2025-04 GitClear), Cihan (case study), He (DiD).
   Documentary: GitHub post, as D-2022-01. Secondary: Böckeler, Bain, Patzak
   (practitioner and consultancy analyses, as S-2026-01/02). IDs take the year of
   first publication (as P-2025-03).
6. **Current use.** `TERMINOLOGY_AND_ATTRIBUTION.md` names Thoughtworks, Faros AI,
   Bain, AWS and DORA in its prior-statements section, citing the R0 record. That
   is an organization-level, uncited use of R02, C05, C29, C18 and the DORA
   reports, so it is listed in their `Current use`. R11, R12 and C54 have no reader
   use other than `REFERENCES.md`.
7. **Pre-review states.** Flow A step 4 (audit started) is the furthest state this
   commit can honestly carry: integration `In progress`, `Last verified = —`. The
   audit found no defect, so `Corrections required` is not used as an
   integration state.
8. **Placeholder review outcome.** The brief front matter and work record must hold
   one of four outcomes. No review has happened, so none is true. This commit uses
   `Corrections required`, as instructed for the pre-review work record, because it
   blocks any `Verified` transition and implies no confirmation. Each brief says it
   records no reviewer finding. `Review unavailable` was rejected because a
   reviewer is expected, not unavailable.
9. **Hypothesis directions (AC-2)** use supports / weakens / mixed / context,
   qualified by strength in words. They are inputs for the C1–C4 matrices; no
   matrix or verdict is written. Dependence noted: the two DORA reports are one
   family; P-2025-12 and P-2026-02 are one family.

## Repository-wide search and claim-to-source trace

Search on 2026-11-29 over all tracked files for each ID, author, organization,
title fragment, distinctive phrase and attributed number (including "Böckeler",
"Thoughtworks", "DORA", "Faros", "Bain", "Patzak", "AWS", "Shwer", "Cihan",
"2412.18531", "2511.04427", "Cursor", "91%", "98%", "154%", "1.5%", "7.2%",
"10% to 15%", "amplifier", "Capabilities Model"). Inspected: `report/` (all
files), `README.md`, `protocols/`, `REFERENCES.md`, `evidence/SOURCES.md`,
evidence indexes and briefs, `TERMINOLOGY_AND_ATTRIBUTION.md`, `GLOSSARY.md`,
`DOCTRINE.md`. Governance review records (#53, #61, #65, #86, #111, #144, #145)
mention some of these sources as history; they are records, not uses.

| Claim ID | Repository text | Location | Source result | Relationship | Action |
| --- | --- | --- | --- | --- | --- |
| T153-1 | Public statements "include Planview, Thoughtworks, Faros AI, Bain, AWS and DORA"; "cited from the R0 record until they complete Flow A" | `TERMINOLOGY_AND_ATTRIBUTION.md`, Prior statements | R02, C05, C29, C18, C01/C03 state the argument (briefs, "Documented statements") | Synthesis (search result, organization level) | Keep now; see final-step item F-3 |
| T153-2 | "No … unreviewed Faros/Harness/DORA quantitative result is adopted" | `REFERENCES.md`, S-2025-04 entry | No Faros/DORA number is adopted anywhere | Direct (non-adoption) | Keep; still true |
| T153-3 | Faros, Harness and DORA originals held outside retained evidence; 91% example as the article's claim | `evidence/secondary/2025-softwareseni-review-synthesis.md` | Faros page reports +91% review time | Mention, not use | Keep; historical brief text, still accurate |
| T153-4 | GitClear paper's cited DORA studies not adopted | `evidence/primary/2025-gitclear-code-quality.md` | Not a use of these objects | Mention | Keep |
| T153-5 | New bibliography entries | `REFERENCES.md` | Each brief | Direct | Added in this commit |

No report chapter, README table, Evidence Map, Crisis Map, hypothesis card or
protocol uses any of the nine. **Protocol outcome for all nine: No protocol change.**

### Numbers recomputed (script)

Script `/tmp/scripts153/numbers.py` (not committed; inputs are the reported values):

```python
import math
def mins(h,m): return h*60+m
def pct(a,b): return (b-a)/a*100
print(pct(mins(5,52),mins(8,20)))   # Cihan overall closure: 42.0
print(pct(mins(2,48),mins(4,38)), pct(mins(6,6),mins(3,7)), pct(mins(20,22),mins(30,51)))  # 65.5 -48.9 51.5
print(pct(0.31,0.28), 1568/4335*100)  # -9.7 36.2
print((math.exp(0.3481)-1)*100, (math.exp(0.2644)-1)*100)  # 41.64 30.26 (He, Table 2)
print(1380/806)  # 1.71
```

Faros, Bain, Patzak and both DORA sources report percentages without
denominators; nothing could be recomputed for them, and no such number is adopted.

## Content synchronization assessment

- Canonical change: register and brief nine Flow A objects; add bibliography and index entries.
- Surfaces assessed: all twelve matrix surfaces.
- Artifacts updated: nine briefs; `evidence/SOURCES.md`; three evidence indexes;
  `REFERENCES.md`; `CHANGELOG.md`; `governance/memory.md` (stale "not registered"
  line and handoff); this record; work record; RI output.
- Not applicable: report, protocols, README, maps (no use; no claim changed);
  doctrine and glossary (no term or claim class changed;
  `TERMINOLOGY_AND_ATTRIBUTION.md` stays accurate in the pre-review state, see F-3);
  repository architecture (existing layers); contributor guidance (no rule changed).
- Changelog: Updated.
- Validation: see the work record and the commands below.
- Unresolved drift or maintainer decision: F-3 below.
- Assessment record status: Completed for this pre-review commit.

## What must happen before the final `Verified` state (V1)

The same-PR rule ([status model](../status-model.md#same-pr-final-verification))
requires the **head under review** to already carry the proposed `Verified` state,
its date and `independent_review = "Confirmed"` in each brief; the record-only
commit after review may change only the review record, the work record's
`independent_review` value and RI. So the final state cannot be set by the
record-only commit. The sequence for the eight `Reviewed brief` objects
(S-2023-01, P-2024-03, D-2025-11, P-2025-11, S-2025-06, P-2025-10, S-2025-07,
P-2025-12) is:

- **F-1, verification-proposal commit (author, before review).** Bring the branch
  up to date with `main`. For each of the eight: in `evidence/SOURCES.md` set
  `Integration audit = Verified` and `Last verified = D`; in the brief front matter
  set `integration_audit = "Verified"`, `last_verified = "D"`,
  `independent_review = "Confirmed"`; update each brief's "Current state",
  "Repository integration audit" and "Independent review" prose to the proposed
  state and date. D is the date on which the reviewer is expected to confirm. Keep
  P-2024-02 at `Brief in progress / Not started / —`. Leave the work record at a
  non-`Confirmed` value; the Repository Gate is then expected to fail on this head
  by design, and every other check must pass.
- **F-2, independent review** of that exact head by a reviewer who did not write it,
  opening the originals and recomputing numbers. If the outcome is not `Confirmed`,
  or the confirmation date differs from D, change state or date in a new commit and
  repeat the review.
- **F-3, attribution clause.** `TERMINOLOGY_AND_ATTRIBUTION.md` says the sources
  "are cited from the R0 record until they complete Flow A". Once five of them are
  `Verified`, that clause no longer describes the repository. Proposed change, in
  F-1 so that the reviewer sees it: replace it with "these are cited from the R0
  record; the ones registered in #153 have evidence briefs in the
  `[Source Registry](evidence/SOURCES.md)` (S-2023-01, P-2025-11, S-2025-06,
  S-2025-07, P-2025-10)" (link relative to the repository root). This edits an attribution surface. The author considers it
  exact synchronization of an approved condition, but the maintainer should confirm
  or choose to leave the clause; adding the path also leaves the five `Current use`
  sets unchanged.
- **F-4, record-only commit after Confirmed.** Add the review record under
  `governance/reviews/`, set the work record to `independent_review = "Confirmed"`,
  rebuild RI, run `git diff --name-only <reviewed head> HEAD` and record the result.
  Rerun all checks; all must pass.
- **F-5, merge** with a merge commit, so that the post-merge tree check can compare
  trees. Otherwise use the two-PR path.

AC status at this commit: AC-1 met for eight objects, not for P-2024-02; AC-2 met
(provisional for P-2024-02); AC-3 and AC-4 open.

## Verification proposal (F-1, F-3)

Added on 2026-11-29 in the verification-proposal commit, before independent
review. D = **2026-11-29**. Nothing in this section states that a review has
taken place or that any source is verified; it lists the proposed state that the
named review is asked to confirm.

**Branch currency.** `git fetch origin` on 2026-11-29: `origin/main` is still
`1aa652e`, an ancestor of this branch (0 commits behind). No merge was needed.

**F-1, exactly what changed** (the eight `Reviewed brief` sources S-2023-01,
P-2024-03, D-2025-11, P-2025-11, S-2025-06, P-2025-10, S-2025-07, P-2025-12):

- `evidence/SOURCES.md`: each of the eight rows changes `Integration audit` from
  `In progress` to `Verified` and `Last verified` from `—` to `2026-11-29`. No
  other column changes; `Current use` sets are unchanged.
- Each of the eight briefs, front matter: `integration_audit = "Verified"`,
  `last_verified = "2026-11-29"`, `independent_review = "Confirmed"`. The
  `current_use` arrays are unchanged.
- Each of the eight briefs, prose: "Current state" states the proposed
  `Verified / 2026-11-29` state, that no independent review has yet taken place
  and that the values stand only if the review confirms this exact head on
  2026-11-29; "Repository integration audit" states the integration status as
  proposed `Verified`, Last verified 2026-11-29, not yet confirmed; "Independent
  review" names the proposed reviewer (Claude Fable 5.2, clean session without
  the author's notes), the proposed outcome as pending, and the future record path
  `governance/reviews/issue-153-2026-11-29-independent-review.md`, with review
  date `—` (pending).
- The five briefs whose `Current use` includes `TERMINOLOGY_AND_ATTRIBUTION.md`
  (S-2023-01, P-2025-11, S-2025-06, P-2025-10, S-2025-07) add one sentence to
  "Repository locations using the source" saying that after F-3 the same
  sentence also names that ID and links the Source Registry.
- **Unchanged:** P-2024-02 stays `Brief in progress / Not started / —` in the
  registry and its brief. The work record keeps
  `independent_review = "Corrections required"` (pre-review placeholder), with a
  comment explaining that the Repository Gate is expected to fail on this head.

**F-3, exactly what changed.** In `TERMINOLOGY_AND_ATTRIBUTION.md`, "Prior
statements of the thesis and mechanism", the clause "the sources are cited from
the R0 record until they complete Flow A." is replaced by "these are cited from
the R0 record; the ones registered in #153 have evidence briefs in the
[Source Registry](evidence/SOURCES.md) (S-2023-01, P-2025-11, S-2025-06,
S-2025-07, P-2025-10)." (link relative to the repository root, as proposed above).
**Corrected in correction round 1** (below): the sentence now reads "These are
search results, not empirical evidence for the thesis. They are cited from the R0
record; five were registered in #153 with reviewed evidence briefs in the
[Source Registry](evidence/SOURCES.md) (S-2023-01, P-2025-11, S-2025-06,
S-2025-07, P-2025-10), and the DORA 2024 report (P-2024-02) is registered with
its brief in progress."

- **Classification: synchronization.** The maintainer approved the W2 text in
  #145 ([decision](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145#issuecomment-7253014917)).
  Its closing clause described a condition ("until they complete Flow A") that
  this commit proposes to satisfy for five of the cited sources; leaving it
  would make the attribution surface describe a state the repository no longer
  has. The replacement records the new registry state only. It changes no term,
  claim class, claim boundary, organization list or contribution wording, and
  adds no finding or number from any source. This is the "exact synchronization
  of already-approved text or metadata" case in `AGENTS.md`; the reviewer is
  asked to check that classification.
- **Observation for the reviewer.** P-2024-02 (DORA 2024) is also registered in
  #153 and has a brief, at `Brief in progress`; the new sentence lists only the
  five `Reviewed brief` sources it cites. DORA remains covered at organization
  level by P-2025-10. The wording is applied as proposed; a reviewer may ask for
  "reviewed evidence briefs" or for P-2024-02 to be named.
- **Synchronization records.** Work record: `doctrine` moves from
  non-applicable to applicable (comment gives the reason above);
  `reader-navigation` reason updated for the new link; changelog reason updated.
  `CHANGELOG.md` #153 entry: the "no source is `Verified`" bullet is replaced by
  the proposed-state bullet and an F-3 bullet. `GLOSSARY.md`, `DOCTRINE.md`,
  report, protocols and maps are unchanged.
- Content synchronization assessment status: updated for this commit.

**Expected checks on this head.** Every check passes except the Repository Gate,
which is expected to fail only with the Verified-without-`Confirmed` message for
the eight IDs (status model, "Automated consistency checks"). Results are in the
commit report; F-2 (independent review of this exact head) is next.

## Correction round 1

Added on 2026-11-29 after the
[independent review](issue-153-2026-11-29-independent-review.md) of head
`8e48c5c` returned `Corrections required` with five corrections. The review
record is committed unchanged in this commit. Each correction was checked
against the original by the author before editing (WebFetch; report PDF text,
announcement post, Faros page, Cihan et al. v2 PDF). Only the five corrections
and observation 7 are applied; nothing else changed. The proposed
`Verified / 2026-11-29` state is kept, for a repeat review of the new head on
2026-11-29; if that review does not confirm on that day, state or date changes in
a new commit. The work record keeps `independent_review = "Corrections required"`.

1. **P-2025-10, p. 40 bullet** (`evidence/primary/2025-dora-ai-assisted-development.md`).
   Reworded to its Friction context: the change-volume phrase is offered as a
   reason why AI adoption shows no relationship with friction ("could increase
   verification and coordination costs"), followed by "However, we don't believe
   the story of friction is purely systemic."; marked as DORA's conjecture and as
   context for REV-1 only. The change-volume-to-instability statement is added as
   a separate bullet quoted from the announcement post ("Without robust control
   systems, … an increase in change volume leads to instability.") and labelled
   as the post. Repository-interpretation paragraph: now says only the AI-stance
   capability has a moderation result in the pages read and that the
   change-volume account of instability is the post's. H0-B and DEP-1 / OPS-1
   rows: directions unchanged (they rest on the pp. 38–42 associations and p. 3,
   now cited); the DEP-1 / OPS-1 row states that the change-volume explanation is
   the post's.
2. **P-2025-10, ALT-1 row** (same file). Changed from `Supports (conditional)` to
   `Context`, stating that within pp. 1–51 only the AI-stance capability has a
   moderation result (p. 51) and that platforms, small batches and version
   control as moderators rest on the two posts and the p. 50 summary sentence
   ("shown to amplify the benefits of AI adoption"), with the chapter unread. The
   remedy `Context` row (REV-2 / INTG-2 / DEP-2 / BAL-1) reworded the same way.
3. **P-2025-11, "Directly observed findings"**
   (`evidence/primary/2025-faros-ai-productivity-paradox.md`). The "(per team)"
   and "(per developer)" labels are removed. The findings now quote the page's
   subjects: "Developers on teams with high AI adoption complete 21% more tasks
   and merge 98% more pull requests"; "PR review time increases 91%" (no further
   unit on the page); "Developers on teams with high AI adoption touch 9% more
   tasks and 47% more pull requests per day", under "Engineers juggle more
   workstreams per day", stated as pull requests touched (context switching),
   not produced. The team comparison rule is kept and attributed to the method
   summary. Card rows unchanged.
4. **P-2024-03, survey count** (`evidence/primary/2024-cihan-automated-code-review.md`).
   "a general survey (23 responses)" becomes 22 respondents used (23 received,
   one without consent to inclusion in published results, §IV-B; the abstract
   says 22).
5. **F-3 sentence** (`TERMINOLOGY_AND_ATTRIBUTION.md`). Replaced with the
   review record's example wording (quoted under "F-3, exactly what changed"
   above): two sentences, no double "these", "reviewed evidence briefs" for the
   five, and P-2024-02 named as registered with its brief in progress. Aligned:
   the `CHANGELOG.md` #153 F-3 bullet; the F-3 text in this record; the
   "Repository locations using the source" sentence in the five briefs
   (S-2023-01, P-2025-11, S-2025-06, S-2025-07, P-2025-10) and in the P-2024-02
   brief. `Current use` sets and P-2024-02's state (`Brief in progress` /
   `Not started` / `—`) are unchanged. The maintainer's confirmation of the F-3
   edit is still not recorded; it remains an open maintainer decision.

Observation 7: `governance/memory.md`, #153 line, now states the proposed
`Verified / 2026-11-29` state, the `Corrections required` outcome and the
pending repeat review, in place of "`Reviewed brief / In progress`, awaiting
independent review". Observations 1–6 and 8 are not applied in this round.

Next: repeat independent review of the new head (may be limited to the delta
`8e48c5c..HEAD`).

## Correction round 2 (Codex P1)

Added on 2026-11-29 after the [repeat review](issue-153-2026-11-29-rereview.md)
confirmed head `bf92f4d` and the record-only commit `63b8744` set the work record
to `Confirmed`. An automated Codex review (priority P1) on PR #155 reported that
the P-2025-12 brief kept only the adverse GMM estimates of §4.2 and omitted the
null and codebase-size results that limit an increased-volume-to-debt reading,
especially the H0-D `Supports` row (`AGENTS.md`: limiting evidence remains
visible). This is a content change after review, so the record-only exception no
longer applies: the work record returns to `independent_review = "Corrections required"`
and the delta `63b8744..HEAD` needs a repeat independent review.

**Check against the original.** arXiv v3 HTML, §4.2 "Velocity & Quality
Interactions" and Table 3, read on 2026-11-29 through WebFetch (direct download
refused by the egress proxy; helper-model conversion; each quote and table value
confirmed as exact by an exact-string prompt). Every part of the finding holds:

- "An increase in development velocity does not produce a significant effect on
  static analysis warnings and code complexity." Table 3 main effects: L → W
  −0.000 (0.015), L → C −0.006 (0.016), no stars.
- "Cursor adoption does not have a significant effect on static analysis
  warnings." Table 3: Cursor in L → W −0.011 (0.033), no stars.
- "Notably, increases in codebase size are a major determinant of increases in
  static analysis warnings and code complexity, and absorb most variance in the
  two outcome variables." Table 3: lines of code 0.845\*\*\* (0.073) and
  0.852\*\*\* (0.059).
- Also recorded, as it qualifies the finding: "However, even with strong
  controls for codebase size dynamics, the adoption of Cursor still has a
  significant effect on code complexity, leading to a 9% baseline increase on
  average compared to projects in similar dynamics but not using Cursor."
  Table 3: Cursor in L → C 0.086\*\* (0.030); exp(0.086) − 1 = 8.98% (script).

The 64.5% / 50.3% sentence and the ∼5x / ∼3x sentence were re-confirmed
verbatim. The 64.5% and 50.3% figures could not be reproduced from the printed
coefficients (−0.718, −0.588) with 1 − 2^β or 1 − e^β; §4.2 does not state the
transformation, so the brief quotes them and says they were not recomputed.

**What changed** (only `evidence/primary/2025-he-cursor-velocity-quality.md`;
no other brief):

- "Directly observed and model-estimated findings": the GMM bullet now quotes the
  slowdown sentences and gives the Table 3 main effects; a new bullet records the
  null and control results above with Table 3 values, observations and Sargan /
  AR(2) p-values; the §4.2 summary sentence is quoted.
- "Derived calculations": the 8.98% recomputation, the non-reproduced 64.5% /
  50.3%, and a note that the Table 2 averages and Table 3 adoption coefficients
  come from different models and are not directly comparable.
- "Repository interpretation": a paragraph stating that velocity has no
  significant effect on either proxy, that size absorbs most variance, that the
  warnings rise has no significant direct adoption effect with size controlled,
  that only complexity keeps a ~9% direct effect, and that the source does not
  separate how much size growth is due to adoption.
- Card rows: COD-1 `Supports` → `Mixed (bounded)`; DEBT-1 `Supports (proxy)` →
  `Mixed (proxy, model-dependent)`; H0-D `Supports (proxy, model-dependent)` →
  `Context (proxy, model-dependent)`, because the downstream cost is a modelled
  velocity loss from proxies that are mostly tied to codebase size; ALT-3
  `Cannot distinguish` → `Partly consistent (warnings)`; ALT-2 (direction
  unchanged) and ALT-5 (unchanged) gain the size-control note. H0-A and
  TST-1 / REV-1 are unchanged.
- "What the source does not establish": adds that velocity raising either proxy,
  and adoption raising warnings beyond codebase growth, are not established.
- "Current state", "Repository integration audit" and "Independent review":
  now state the review history (first review `Corrections required` at
  `8e48c5c`, repeat review `Confirmed` at `bf92f4d`), that this brief changed
  afterwards, and that the proposed `Verified / 2026-11-29` stands only if a
  repeat review confirms the new head on 2026-11-29.

**Unchanged, with reasons.** Front matter (the proposed state, date and
`independent_review = "Confirmed"` stay, as the same-PR rule requires of the head
under review). `evidence/SOURCES.md` row (its summary "GMM-estimated later
slowdown" remains accurate). `CHANGELOG.md`: the #153 entry does not describe
this source's findings or card directions, so nothing in it is wrong; no hypothesis
card, verdict, matrix, report claim, protocol or map changes. The other eight
briefs are untouched; their "Current state" wording is outside this round.

Next: repeat independent review of the delta `63b8744..HEAD`. If it confirms on
2026-11-29, a record-only commit sets the work record to `Confirmed`; otherwise
state or date changes in a new commit.

## Correction round 3 (review 3, C-1)

Source: `issue-153-2026-11-29-review-3.md` at `a08513e`, Corrections required, one item.

- C-1: the He et al. brief omitted the §4.2 result favourable to adoption. Added the
  verbatim sentence "The adoption of Cursor results in a 1.84x baseline increase in
  lines added post adoption." with the Table 3 Cursor coefficients in the two
  velocity models (1.044\*\*\* and 1.048\*\*\*, SE 0.124), the recomputation
  (exp(β) − 1 = 1.84 to 1.85) and a note that this GMM estimate is not reconciled
  with the DiD monthly estimates. The repository-interpretation paragraph and the
  H0-A row now name it. No card direction changes.
- Observation applied: the access line now says §4.2 and Table 3 were re-read from
  the v3 HTML page in round 2.
- Next: a repeat independent review of `a08513e..HEAD` on 2026-11-29; if
  Confirmed, a record-only commit sets the work record to Confirmed.
