# Issue #146 (C1) final verification — implementation record

Date: 2026-11-30. Owning issue: [#146](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/146).
Live plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Branch: `issue-146-c1-final-verification`, from `main` at `84d32ed` (merge of PR #161).
Primary flow: Flow D final verification, the separate final verification PR path
(`AGENTS.md`, PR and implementation rules; [status model](../status-model.md#same-pr-final-verification)),
for the seventeen sources that PR #159 merged at `Needs re-verification` / —:
D-2025-11, P-2023-03, P-2024-03, P-2025-10, P-2025-11, P-2025-12, P-2025-13,
P-2025-14, P-2026-07, P-2026-08, P-2026-09, P-2026-10, P-2026-12, P-2026-13,
P-2026-14, P-2026-15, P-2026-16.

This is the author's record. It is not an independent review. The independent
review of this head is to be recorded at
`governance/reviews/issue-146-2026-11-30-final-verification-review.md`.

## Why a separate PR

PR #159 (#146 C1) added `report/appendices/mechanism-hypotheses.md` to `Current
use` for these seventeen sources. Their previous `Last verified` was already
2026-11-29 (#153), and the evidence-state transition gate lets a changed verified
surface stay `Verified` only with a strictly later date, so #159 reset them to
`Needs re-verification` / — and left the final transition to a later change
([C1 implementation record](issue-146-2026-11-29-c1-implementation.md), section
"State proposed in this commit, and one deviation from the plan"). The
cluster-end claim-to-source trace for all 26 matrix sources is in that record
("Claim-to-source trace") and was part of head `1e81a98`, which review 3
([record](issue-146-2026-11-29-c1-review-3.md)) confirmed. Review 3 states that
it "does not confirm the seventeen `Needs re-verification` sources as verified".
This PR asks for that confirmation against current `main`.

## Base state checked

- `git fetch origin` on 2026-11-30: `origin/main` = `84d32ed737882f995d46938fe476870e671d726a`;
  the branch is 0 commits behind.
- Merge commits since #159 that carry `Verified` transitions have two parents and
  `HEAD^{tree}` = `HEAD^2^{tree}`: `a5c5725` (#159) tree `fc1409f1…`, `c56bd54`
  (#160) tree `234c4862…`, `84d32ed` (#161) tree `ee16146e…`. None of the
  seventeen changed state in those merges.

## Changes on `main` since #159 that touch these sources' uses

`git log --oneline a5c5725..84d32ed` lists PR #160 and PR #161 (#158, Flow C for
P-2025-02 METR task horizon and P-2026-04 Chen–Stratton). `git diff a5c5725
84d32ed -- report README.md REFERENCES.md evidence` changes `README.md`,
`REFERENCES.md`, `evidence/SOURCES.md`, the two Flow C briefs,
`evidence/primary/README.md`, `report/01_the_illusion.md`,
`report/02_broken_mechanics.md` and the register.

| Check | Result |
| --- | --- |
| Changed lines naming any of the seventeen (Source ID, author, study name or distinctive figure), in `report/`, `README.md`, `REFERENCES.md`, `evidence/` | One: the REV-1 mechanism-and-consequences paragraph of the #146 Review assessment. The diff line holds the end of the changed METR clause ("arXiv v1, unchanged in the current v4, Appendix C.2; [version note]") followed, on the same wrapped line, by the unchanged start of the Kaufman et al. sentence. |
| That Kaufman et al. sentence | Unchanged text: "Kaufman et al. find that programmers accepted about half of incorrect LLM-generated postconditions without any overload, so a quality gap can arise without the demand mechanism." Brief §6.1: 49.0% accuracy on incorrect assertions in a controlled single-function task; no overload manipulation. Still supported; matches the #146 trace row. The METR change beside it does not alter the sentence's meaning. |
| The next REV-2 sentence group ("... small batches as DORA moderators, Linux Foundation policies and self-reported review time savings, and GitHub's 'roughly a third' claim, which has no stated basis. METR's scoring counterexample bounds effort claims (arXiv v1, unchanged in the current v4 ...)") | Only the METR parenthesis changed. The DORA, Linux Foundation and GitHub clauses are unchanged and still match their briefs and the #146 trace. |
| The new "Assessment after #158" and "Assessment after #158 (part 2)" paragraphs in the Code and Review cards | Name only Chen–Stratton, METR and NBER; none of the seventeen. They retain every matrix row, including the seventeen's. |
| Matrix rows naming the seventeen | 43 rows, byte-identical between `a5c5725` and `84d32ed` (diff of every table row matching the seventeen IDs). |
| `REFERENCES.md` lines naming the seventeen | Identical between `a5c5725` and `84d32ed`. |
| `TERMINOLOGY_AND_ATTRIBUTION.md` (a `Current use` path of P-2025-10 and P-2025-11) | Unchanged since `a5c5725`. |
| Briefs of the seventeen, their registry rows, `evidence/primary/README.md` and `evidence/documentary/README.md` entries | Unchanged since `a5c5725`. |
| Faros brief's comparison with Chen–Stratton (a Chen–Stratton navigation use, re-audited in #158 part 2) | "Chen–Stratton (firm telemetry, also longer review elapsed time)" stays true for the 19 November 2026 edition (submission-to-merge +56.1% at month 12). It is a use of P-2026-04, not of P-2025-11; no change. |

## Per-source audit against `main` at `84d32ed`

"Uses" are from `grep` of the Source ID across the repository (excluding
`governance/` and `CHANGELOG.md`), plus a name and figure search of
`README.md`, `report/01`–`03`, `protocols/`, `GLOSSARY.md`, `DOCTRINE.md`,
`TERMINOLOGY_AND_ATTRIBUTION.md` and `evidence/README.md`. That name search
found no reader-facing mention outside `Current use` (the only hits were
"Faros" in `TERMINOLOGY_AND_ATTRIBUTION.md`, a P-2025-11 `Current use` path,
and "Vasilescu" and "Cursor" in `report/01_the_illusion.md`, which belong to
P-2026-02 and P-2025-01). Version checks were made on 2026-11-30 through
WebFetch (helper-model text conversion; arXiv abstract pages unsuffixed, so
"This version" is the latest), and by direct `curl` for the two
cloud.google.com posts. Register rows and sentences are those traced in the
#146 record; spot checks of the quoted figures against the briefs were rerun
(Cihan 73.8%, "five hours 52" to 8h20m; Faros 98%, 91%, 154%; He et al.
0.347, 0.354, 0.181, 0.202, p = 0.78, 84%; Crupi 447, 43%, 56%; Du 94–98%,
0.75–0.88, 90%; Armesto 5,850 and 3,200; Linux Foundation 64%, 55%, 46%, 44%;
Kaufman 49%; Chen et al. 25%): each appears in the brief.

| Source | Current use (registry = brief) | Register rows | Other mentions | Version check, 2026-11-30 | State proposed |
| --- | --- | --- | --- | --- | --- |
| D-2025-11 GitHub (Shwer) | `REFERENCES.md`; register | 2 | documentary index | Live post: Elle Shwer, displayed 14 July 2025, metadata modified 2025-07-14 (two seconds after publication); "AI changes none of that; it only moves the bottlenecks", "by roughly a third", "PR threads are team classrooms" present. Unchanged. | Verified / 2026-11-30 |
| P-2023-03 Kazemitabaar et al. | `REFERENCES.md`; register | 1 | primary index; Batch B review-record pointers in six briefs | arXiv 2302.07427: current v2 (21 February 2023), submitted 15 February 2023; DOI 10.1145/3544548.3580919 (ACM version, not checked, as the brief says). Unchanged. | Verified / 2026-11-30 |
| P-2024-03 Cihan et al. | `REFERENCES.md`; register | 2 | primary index | arXiv 2412.18531: v1 24 December 2024, v2 28 December 2024 only; ICSE 2025 SEIP comment; no journal reference. Unchanged. | Verified / 2026-11-30 |
| P-2025-10 DORA 2025 | `TERMINOLOGY_AND_ATTRIBUTION.md`; `REFERENCES.md`; register | 4 | primary index; DORA 2024 brief (P-2024-02) same-programme dependence note | PDF stamp v. 2025.2; DORA errata page (last updated 24 November 2025) names v. 2025.2 the latest (printed v. 2025.2.p); its v. 2025.2 erratum within pp. 1–51 is a corrected Figure 32 caption on p. 51 ("A clear and communicated AI stance determines AI's impact on organizational performance"), consistent with the brief's p. 51 AI-stance statement; no register use rests on it. Announcement `datePublished` 2025-09-23 and companion post 2025-12-10 (curl). Unchanged version; the errata check is now recorded in the brief's first section. | Verified / 2026-11-30 |
| P-2025-11 Faros | `TERMINOLOGY_AND_ATTRIBUTION.md`; `REFERENCES.md`; register | 4 | primary index | Report page 23 July 2025, no update date; "merge 98% more pull requests", "PR review time increases 91%", "over 10,000 developers", "1,255 teams" present. The page also promotes separately titled later reports (*AI Engineering Report 2026: The Acceleration Whiplash*, 22,000 developers, 4,000 teams; *AI Engineering Report Q3 2026: The Speed Trap*) without presenting them as revisions of this report. They are separate evidence objects (precedent: DORA 2024 and 2025 are P-2024-02 and P-2025-10), not a newer version; see observation O-1. | Verified / 2026-11-30 |
| P-2025-12 He et al., Cursor | `REFERENCES.md`; register | 3 | primary index; P-2026-12 brief dependence note | arXiv 2511.04427: v1 6 November 2025, v2 13 November 2025, v3 26 January 2026 only; MSR '26 journal reference. Matches the brief. | Verified / 2026-11-30 |
| P-2025-13 Chen et al. | `REFERENCES.md`; register | 1 | primary index; Batch B pointers; P-2026-14 shared-author note | arXiv 2507.08149: current v2 (13 September 2025), submitted 10 July 2025. Unchanged. | Verified / 2026-11-30 |
| P-2025-14 Stray et al. | `REFERENCES.md`; register | 1 | primary index; Batch B pointers | arXiv 2509.20353: v1 24 September 2025, v2 28 January 2026 only; HICSS-59 journal reference pp. 7413–7422, as the brief records. | Verified / 2026-11-30 |
| P-2026-07 Du et al. | `REFERENCES.md`; register | 2 | primary index; Batch B pointers | arXiv 2601.18844: current v1 (26 January 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-08 Crupi et al. | `REFERENCES.md`; register | 1 | primary index | arXiv 2602.11925: current v1 (12 February 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-09 Armesto and Kolb | `REFERENCES.md`; register | 4 | primary index | arXiv 2603.20028: v1 (20 March 2026) only. Unchanged. | Verified / 2026-11-30 |
| P-2026-10 Gardella et al. | `REFERENCES.md`; register | 1 | primary index; Batch B pointers | arXiv 2604.18538: v1 (20 April 2026) only. Unchanged. | Verified / 2026-11-30 |
| P-2026-12 He et al., enterprise | `REFERENCES.md`; register | 5 | primary index | arXiv 2607.01904: current v3 (11 November 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-13 Kaufman et al. | `REFERENCES.md`; register | 4 | primary index | arXiv 2607.08885: current v1 (9 July 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-14 Balepur et al. | `REFERENCES.md`; register | 3 | primary index; P-2025-13 shared-author note | arXiv 2607.26375: current v1 (29 July 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-15 Bergh et al. | `REFERENCES.md`; register | 2 | primary index | arXiv 2609.21194: current v1 (18 September 2026). Unchanged. | Verified / 2026-11-30 |
| P-2026-16 Linux Foundation | `REFERENCES.md`; register | 3 | primary index; Batch B review-record pointers in five briefs | Report page: same title, authors, DOI 10.70828/BUHS3754 and PDF link; no version or revision note. Unchanged. | Verified / 2026-11-30 |

The 43 register rows total the matrix count recorded for these sources in #146.
The mentions in other briefs are dependence notes and review-record pointers
that existed when #153 confirmed these sources with the same `Current use`
sets; they make no claim that rests on the source's findings, except the DORA
2024 brief's ALT-2 context line ("DORA 2025 ... reports the throughput sign
reversed"), which P-2024-02's own review owns (that brief is `Brief in
progress`). They are not added to `Current use`, as in #153 and #146.

No source is held back: no newer version and no brief, registry or use defect
was found.

## Changes in this PR

- `evidence/SOURCES.md`: the seventeen rows move from `Needs re-verification` /
  — to `Verified` / 2026-11-30. Citation, brief link, support limits and
  `Current use` are unchanged.
- Seventeen briefs: front matter `integration_audit = "Verified"`,
  `last_verified = "2026-11-30"`; `independent_review = "Confirmed"` kept, as the
  same-PR rule requires on the head under review. The first section,
  "Cluster-end Flow D state — 2026-11-29, #146 (C1)", becomes "Final
  verification proposal — 2026-11-30, #146 (C1)": the #146 use paragraph is kept;
  the reset paragraph is replaced by the proposal, this record, the version-check
  result and the future review record; it names the #153 sections and bullets as
  history. Under *Repository integration audit* a dated 2026-11-30 search bullet
  is added and the *Integration status* bullet states the proposal and its
  history. *Independent review* gains a 2026-11-30 bullet naming the future
  review record. Dated design and denominator notes (P-2026-12, P-2026-16) are
  unchanged.
- This record; work record
  `governance/work-records/2026-11-30-issue-146-c1-final-verification.toml`;
  `CHANGELOG.md`; `governance/memory.md`; regenerated Repository Intelligence.
- No report, README, `REFERENCES.md`, protocol, index or register text changes.

## Observations (not blocking)

- **O-1 Faros later reports.** The Faros page promotes *AI Engineering Report
  2026: The Acceleration Whiplash* and *AI Engineering Report Q3 2026: The Speed
  Trap*. They are not in the registry or any candidate register (`grep` for
  "Whiplash" and "Speed Trap" finds nothing). They may bear on COD-1 and REV-1 and
  are candidates for a Flow E freshness search, then Flow A; this PR does not
  read or adopt them.
- **O-2 DORA errata.** The brief did not record the DORA errata page; the one
  v. 2025.2 erratum within the pages read agrees with the brief. Recorded now in
  the brief's first section.
- **O-3 Stale #153 text.** The #153 *Current state* and *Independent review*
  sections of the seventeen briefs still describe the #153 proposal state as it
  was before review. They are now explicitly named as history in the first
  section, rather than rewritten.
- **O-4 Rate limit.** A second round of arXiv checks (requesting the next version
  number, for example `v3` of 2302.07427) was refused by rate limiting. The
  unsuffixed abstract page already reports the latest version, so the check
  stands on that page alone.

## Checklist (integration-audit completion checklist)

- [x] Current `AGENTS.md`, status model and integration-audit playbook read.
- [x] Source versions checked against the live pages on 2026-11-30 (table above); none changed.
- [x] Reviewed, indexed briefs exist for all seventeen.
- [x] Every repository mention searched; uses are the `Current use` paths, the evidence indexes and dependence or review-record pointers (above).
- [x] Claim-to-source trace exists for every material use: #153 records for the earlier uses, the #146 C1 record for the register; no use changed since (above).
- [x] Figures quoted in the register spot-checked against the briefs.
- [x] Claim strength and source hypothesis comparisons unchanged since the confirmed #146 head.
- [x] Report, README and neighbouring text assessed: only the METR clause beside the Kaufman sentence changed.
- [x] Protocol outcome: **No protocol change** for every source.
- [x] No substantive change needing human approval: state and date only.
- [x] `Current use` records actual locations.
- [x] Brief and registry match (`evidence_state_check`).
- [ ] Independent review `Confirmed` — pending; to be recorded at `governance/reviews/issue-146-2026-11-30-final-verification-review.md`.
- [ ] No unresolved correction remains — pending that review.

**Expected checks on this head.** Every check passes except the Repository
Gate, which is expected to fail only because the work record is not `Confirmed`
while seventeen sources carry a new `Last verified` date. After a `Confirmed`
review, the next commit is record-only (review record, work record value,
regenerated Repository Intelligence); the PR must be up to date with `main` and
merged with a merge commit so that the post-merge tree check can compare the
trees.

## Correction round 1 (2026-11-30)

A Codex P1 finding on PR #164 (comment 4736521708) pointed out that the DORA 2024 brief's ALT-2 row relies on P-2025-10, so it is a use whatever the containing brief's own review status. Leaving it out of `Current use` was wrong.

- `evidence/primary/2024-dora-accelerate-state-of-devops.md` is added to P-2025-10's `Current use` in the registry and the brief front matter.
- The P-2025-10 brief's "Repository locations" section traces it. The ALT-2 claim ("throughput sign reversed") is supported by the brief's p. 42 statement ("has turned from negative to positive" relative to 2024).
- P-2025-10 keeps the proposed `Verified` / 2026-11-30. The previous `Last verified` on `main` is —, so the changed surface is allowed under the same-PR rule once it is reviewed.

A second Codex P1 finding (comment 4736521695) is that the first review checked nine sources' register claims against briefs rather than originals, contrary to `governance/independent-review.md`. The repeat review must open the originals for those claims.

Next: independent review of this head, covering the corrected P-2025-10 surface and the original-source checks for all 17 sources; then a record-only commit.

## Correction round 2 (2026-11-30)

The repeat independent review of head `df087c3`
([record](issue-146-2026-11-30-final-verification-rereview.md), Claude Fable 5.2)
returned **Corrections required** with two findings. It found no discrepancy for
the other fifteen sources and confirmed the corrected P-2025-10 surface.

- **F-1 (P-2025-13, Chen et al.): an unlisted use.** The Balepur et al. brief's
  Dependence paragraph states that P-2025-13 "found a correctness gain for an agent
  over a copilot". Fix, following the P-2025-10 pattern of round 1:
  `evidence/primary/2026-balepur-agent-comprehension.md` is added to P-2025-13's
  `Current use` in `evidence/SOURCES.md` and the brief front matter, and the brief's
  "Repository locations" section traces it (§4.1, 25% copilot versus 60% agent,
  p = 0.02; Chen is first author). P-2025-13 keeps the proposed `Verified` /
  2026-11-30. Observation O-4 is also taken: the registry's "Can support" cell now
  says the paper's printed order is ambiguous and is read as the stated increase
  requires. The citation cell is unchanged.
- **F-2 (P-2026-09, Armesto and Kolb): version labels.** The source calls only V1
  "tool-centric"; V2 is "CLI-orchestrated delivery pipelines", with longer
  validation and a higher issue load than the baseline (8.17 versus 8.03). Fix:
  - register COD-2: "the tool-centric ones (V1, V2) had higher load" → "V1
    (tool-centric agent use) and V2 (CLI-orchestrated pipelines) had higher load";
  - register REV-1: "longer validation under tool-centric use" → "longer validation
    in V1 and V2, the tool-centric and CLI-orchestrated configurations";
  - register TST-1: "higher validation-stage issue load under tool-centric agent
    use" → "higher validation-stage issue load in V1 (tool-centric agent use) and V2
    (CLI-orchestrated pipelines)";
  - registry support limit: "tool-centric agent use lengthened validation;
    orchestrated versions shorter with fewer issues" → "V1 (tool-centric) and V2
    (CLI-orchestrated) lengthened validation with higher issue load; V3 and V4
    shorter with fewer issues";
  - brief: title, the "Adverse results" heading, the repository interpretation and
    the H0-R row no longer group V1 and V2 as tool-centric; a dated correction note
    is added to its first section. The front matter is unchanged.
  No figure, matrix direction or strength changes: all four P-2026-09 rows stay
  `Cannot distinguish` / `Weak`. The registry citation cell is unchanged.
- Consequent edits: `CHANGELOG.md` records the round; the work record no longer
  lists `report` as non-applicable, because three register sentences change, and it
  keeps `independent_review = "Corrections required"`. Observations O-1 to O-3 are
  not acted on in this round.

Next: independent review of this delta; then a record-only commit.

Addendum to round 2: the `REFERENCES.md` note for P-2026-09 ("the tool-centric validation result") now reads "the longer validation in V1 (tool-centric) and V2 (CLI-orchestrated)", so it matches F-2.

## Correction round 3 (2026-11-30)

Review 3 (`issue-146-2026-11-30-final-verification-review-3.md`, head 04d963b) resolved F-1 and F-2 and found N-1 in the work record. `[synchronization.non_applicable].references` claimed that `REFERENCES.md` was unchanged, and `human_decision` said that only states and dates change. The `references` entry is removed, because `REFERENCES.md` line 161 changed. The last sentence of `human_decision` now lists the review corrections this PR makes.

Next: independent review of this delta; then a record-only commit.
