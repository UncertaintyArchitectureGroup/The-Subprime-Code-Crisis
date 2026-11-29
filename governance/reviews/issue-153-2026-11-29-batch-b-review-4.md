# Issue #153 phase 1, Batch B — independent review of the correction-round-2 delta (P-2026-15 decay wording)

Date: 2026-11-29. Owning issue: [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153).
Owner plan: [#143](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/143).
Candidate: branch `issue-153-phase1-batch-b`, head `ad1f91b95ec9efe83c3b8db36a1e4b116e1e9a5c`,
base `origin/main` `e1cff0db7616068b53e948dc7a973799ba8e3d6a` (`git ls-remote origin refs/heads/main`
returned this commit at review time; the head contains it).

**Scope of this record.** Only the delta `git diff 95b9e58 ad1f91b` (7 files). It
answers a Codex P1 finding on PR #156: the brief for P-2026-15 (Bergh et al.,
arXiv 2609.21194v1) and three summary lines described the non-significant
group × time interaction as "equal decay". Everything outside this delta was
reviewed in [part 1](issue-153-2026-11-29-batch-b-review-part-1.md),
[part 2](issue-153-2026-11-29-batch-b-review-part-2.md) and the
[repeat review](issue-153-2026-11-29-batch-b-rereview.md) and is not reviewed
again here.

This is a pre-merge candidate review. It does not state that anything is merged or
canonical. Adding this record makes Repository Intelligence stale until it is
rebuilt in the record-only commit.

## Independent review

- **Primary agent or reviewer:** the author of commit `ad1f91b` ("Bound the Bergh et al. decay result to what was tested (#153)").
- **Independent reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), separately launched clean-context agent; did not write the change.
- **Reviewer model ID and session:** `claude-fable-5-2`. The agent context started with no earlier conversation. Disclosure: this reviewer's attribution names the umbrella session `session_01K7YjAy8yhFUUMo9CiazAm9`, which earlier Batch B records also name. Part 2 and the repeat review were written by the same model in other contexts; this reviewer did not see those contexts.
- **Access to the author's notes or session:** None. Inputs: (1) the launching brief, which named the head, the delta, the Codex finding, the four checks and the two commands; (2) the committed repeat-review record, read for format; (3) the committed implementation record, "Correction round 2", as part of the delta. Every finding rests on the original opened and commands run by this reviewer.
- **Flow reviewed:** Flow A — Add source; delta review of one source, P-2026-15.
- **Materials independently checked:** every hunk of `git diff 95b9e58 ad1f91b`; the whole P-2026-15 brief at `ad1f91b`; a repository-wide search for residual wording (below).
- **Originals opened by the reviewer (exact version and location; unopened originals):** arXiv 2609.21194v1 — abstract page (`arxiv.org/abs/2609.21194v1`), HTML (`arxiv.org/html/2609.21194v1`) and PDF (`arxiv.org/pdf/2609.21194v1`), all on 2026-11-29 through WebFetch. Same limit as earlier records: the page is converted to text and answered by a helper model that quotes about 125 characters at a time; "exact" means an exact-string question against that conversion, not a byte comparison. No figure was seen. No other source was opened (none is in the delta).
- **Numbers recomputed (script or method; where not possible, why):** recall change from the reported means, by hand: No AI 0.53 → 0.52 (−0.01), AI-Assisted 0.41 → 0.39 (−0.02). The ANOVA cannot be re-run (no microdata).
- **Applicable rival selection, predictions/results and diagnostic conclusions checked:** Yes, for the one changed card row (HUM-1). Direction unchanged.
- **Outcome:** `Confirmed`
- **Discrepancies found:** None that is material. Four observations, none blocking, under [Observations](#observations).
- **Corrections completed:** None by the reviewer. The reviewer edited no file other than this record.
- **Human decision required:** None for the state. Observation 4 notes that the delta narrows a repository-interpretation sentence; the maintainer may wish to acknowledge it on PR #156.
- **Review date:** 2026-11-29.

## What the outcome covers

`Confirmed` applies to the exact head `ad1f91b` for the delta `95b9e58..ad1f91b`.
Together with the two parts and the repeat review it covers
`origin/main..ad1f91b`; this reviewer relies on those records for all content
outside the delta. The proposed state the head carries for P-2026-15
(`Reviewed brief` / `Verified` / `Last verified` 2026-11-29, brief front matter
`independent_review = "Confirmed"`) is not changed by this delta and stands on
the same date. The same-PR conditions still remain: a record-only commit, all
gates passing on the final head, and a merge commit.

## Check 1 — the source

| Point | Source (v1) | Result |
| --- | --- | --- |
| Group × time interaction | §4.2.1, mixed ANOVA: group F(1, 53) = 8.14, p = .006, partial η² = 0.13; time p = .169; group × time p = .391. No F or df is printed for time or the interaction. | Matches the brief exactly. |
| Abstract quote | "There was no significant difference in the loss of recall information over 48 hours between the groups." | Exact (PDF and HTML). |
| §5.1 quote | "This indicates that both groups forgot at the same rate over those 48 hours" followed by ", but the AI-Assisted group did not retain as much information during the tasks." | The quoted string is exact; it is the first clause of a longer sentence (observation 1). Located in §5.1 as the brief says. |
| §4.2.1 wording | The section concludes that there is no difference in the rate of forgetting between the groups, from the non-significant interaction. | The brief does not quote this; its "Authors' reading" label is accurate for §4.2.1 and §5.1 alike. |
| Equivalence test | No TOST, Bayes factor, equivalence bound, smallest effect size of interest or confidence interval for the interaction anywhere in the paper; no power discussion for the interaction; §6 does not raise it. | "no equivalence test is reported" is supported. |
| Recall values | Immediate 0.53 (SD 0.15) versus 0.41 (0.17), t(53.0) = 2.68, p = .010, g = 0.71; 48 hours 0.52 versus 0.39, t(52.9) = 2.91, p = .005, g = 0.77; Holm p = .011 for both. | Matches the brief and the HUM-1 row. |

## Check 2 — every changed sentence, and residual wording

| Location | New text | Finding |
| --- | --- | --- |
| Brief, "Decay (null)" bullet | "(Authors' reading of a non-significant interaction; no equivalence test is reported.)" | Supported. The §5.1 sentence is the authors' inference from p = .391. |
| Brief, repository interpretation | Interaction not significant (p = .391); "no statistically detected difference in forgetting over 48 hours, not an equivalence test"; "does not rule out a difference in later loss"; the authors read it as "at the same rate"; reduced encoding "a plausible interpretation, not an established mechanism". | Supported and correctly bounded. The inner quote is an exact fragment. The encoding reading is labelled repository interpretation; the paper's own clause ("did not retain as much information during the tasks") points the same way and is not presented as a finding. |
| Brief, HUM-1 row | "No statistically detected difference in decay over 48 hours (interaction p = .391; not an equivalence test), so the evidence bears on acquisition and does not demonstrate later loss". | Supported. See check 3. |
| `evidence/SOURCES.md`, P-2026-15 key finding | "no detected difference in decay (p = .391, not an equivalence test)" | Supported. No status, date or `Current use` cell changed. |
| `REFERENCES.md` | "no statistically detected difference in decay over 48 hours" | Supported. |
| `evidence/primary/README.md` | "no detected difference in decay" | Supported. |
| `agent-context.json` | Digest, five input hashes and the P-2026-15 `can_support` string | Generated; the string equals the registry cell. |
| Implementation record, "Correction round 2" | Describes the four edits and that the direction is unchanged. | Accurate against the diff. |
| Work record | `independent_review` `"Confirmed"` → `"Corrections required"` | Correct for a head that awaits review; to be set by the record-only commit. The comment block above it is unchanged and does not mention round 2 (observation 3). |

Residual search at `ad1f91b` (`grep -rni` for "equal decay", "same rate",
"equal rate", "decay", "forgot", "forgetting", "Bergh", "P-2026-15",
"2609.21194", excluding `.git`):

- No current registry, index, bibliography, brief, report, protocol or map text
  states equal or equivalent forgetting. The only "same rate" strings in the
  brief are the two attributed quotes.
- Brief, "Derived calculations": "consistent with the null interaction" —
  accurate, not an equivalence claim.
- `governance/reviews/issue-111-2026-10-23-candidates.json` (D05): "no
  significant between-group difference in decay rate" — already bounded.
- `governance/reviews/issue-153-2026-11-29-batch-b-review-part-2.md` lines
  252–257: "the equal-decay result". This is the dated record of an earlier
  review of head `37153f9` and is not a current repository claim; it is not to be
  rewritten. Observation 2.
- `CHANGELOG.md`, the #111 search and rerun records and the repeat-review record
  name the source without any decay wording.
- `report/`, `protocols/`, `README.md`, the maps and the attribution files do not
  use the source.

## Check 3 — HUM-1 direction and new claims

- Direction is unchanged: `Supports (immediate individual component, bounded)`.
  It rests on lower recall at both time points (g 0.71 and 0.77) with higher
  coding scores, which the delta does not touch.
- The previous rationale said "Decay rates do not differ, so this is reduced
  acquisition, not demonstrated later loss". The new one drops the positive
  assertion of equal rates and of an established mechanism and keeps the limit
  ("does not demonstrate later loss"). The change narrows the claim; the
  direction and the bound are consistent with it.
- The unchanged "Source hypothesis comparison" paragraph ("fits HUM-1's
  immediate-acquisition component … cannot test persistence beyond 48 hours")
  and "What the source does not establish" agree with the new wording.
- The wording is consistent with the neighbouring Batch B brief for P-2023-03,
  whose HUM-1 row already says "nonsignificance is not equivalence".
- No new number, quote, source or claim is introduced other than the statement
  that no equivalence test is reported, which check 1 supports.

## Check 4 — commands

Run with `PYTHONDONTWRITEBYTECODE=1` on the clean tree at `ad1f91b`, before this
record was written.

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | `Repository contract passed.` (exit 0) |
| `python3 -m tools.evidence_state_check` | `Evidence-state integrity passed.` (exit 0) |
| `git status` | clean; branch up to date with `origin/issue-153-phase1-batch-b` |
| `git diff --stat 95b9e58 ad1f91b` | 7 files: `REFERENCES.md`, `evidence/SOURCES.md`, the P-2026-15 brief, `evidence/primary/README.md`, `agent-context.json`, the Batch B implementation record, the Batch B work record |
| `git merge-base --is-ancestor origin/main ad1f91b` | true |

The Repository Gate was not run; with the work record at `Corrections required`
it is expected to fail on this head by design. A passing check does not establish
review or verification.

## Corrections required

None.

## Observations

1. **§5.1 quote is a clause, not the whole sentence.** The brief labels it
   "(verbatim)"; the string is exact but the sentence continues ", but the
   AI-Assisted group did not retain as much information during the tasks." The
   continuation is the authors' own encoding reading. A later edit could mark the
   quote as partial, as the brief does elsewhere, and record that clause under
   source-author interpretation. Unchanged by this delta.
2. **Part 2 says "equal-decay result".** That record accepted the earlier wording
   and found no material discrepancy for P-2026-15. The Codex finding and this
   delta supersede that judgment on this one point; the earlier record stays as
   written.
3. **Stale process text, outside the delta.** The brief's "Current state" and
   "Independent review" sections still say that no independent review has taken
   place, that the repeat review is "not yet written" and give no review date;
   they do not mention correction round 2 or this record. The work record's
   comment block likewise stops at round 1. The repeat review noted the same kind
   of staleness and did not treat it as affecting the state; neither does this
   reviewer. Updating those lines would be a content change to the brief and
   would need a further delta check.
4. **Classification of the change.** The delta narrows a repository-interpretation
   sentence and a card rationale. It strengthens no claim, changes no direction,
   status or use, and stays inside the Flow A scope already approved for Batch B.
   This reviewer saw no separate maintainer statement on it; the maintainer may
   wish to acknowledge the Codex finding and this correction on PR #156.

Access limit, as in earlier records: no byte comparison and no figure seen. The
interaction is reported in text, so no figure is needed for this delta.

## After this record

The author adds the record-only commit: this record, the work record's
`independent_review = "Confirmed"`, and regenerated Repository Intelligence;
nothing else. Then every required check is rerun on the final head, including the
Repository Gate, and `git diff --name-only ad1f91b HEAD` is recorded. If any other
file changes, or `main` moves and the branch is updated, this confirmation no
longer applies and the review is repeated.
