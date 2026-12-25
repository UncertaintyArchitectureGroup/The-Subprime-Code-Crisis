# Issue #177 (HUM-3): final verification of the intake sources, independent review, part A (P-2026-31, P-2026-32, P-2026-33, P-2026-34)

- Reviewer: `claude-sonnet-5-6`, role independent-reviewer. This is the same model that did intake review 3, so it is not a new model diversity check.
- Authors: `claude-opus-5-5` wrote these four briefs; `claude-fable-5-2` registered the sources, applied the intake review corrections and made this change.
- Review date: 2026-12-25, which matches the proposed `Last verified`.
- Reviewed head `b6c99ef`, base `98fd8dc`.
- `verification_id`: `issue-177-2026-12-25-hum3-final-verification-review`.
- **Outcome: Corrections required.**

## Start-of-work declaration
- Reading: role-scoped.
- Work: issue #177 AC-6 (cross-issue plan #143), the final verification step of Flow A, for P-2026-31 to P-2026-34.
- Files in scope: the four briefs, the registry, the bibliography, the primary index, and the shared files of the diff.
- Evidence review was done at intake. The integration audit is what I tested. Content synchronisation is the author's work.
- I could not see the project thread. Scope approval and every statement about the maintainer's decisions are the author's unverified statements. This report carries no user authority.

## What I read in full
- The brief `/tmp/s177v/rvA.txt`.
- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`.
- `evidence/README.md`, `evidence/SOURCES.md`.
- The role file and the skills `independent-review`, `flow-a-intake` and `validator-pitfalls`.
- `governance/independent-review.md`, `status-model.md`, `evidence-review.md`, `integration-audit.md`.
- The source strength checklist in `governance/templates.md`, and the rubric with concerns and caps in `governance/hypothesis-evaluation.md`.
- The implementation record and the work record of this change.
- The four briefs.
- The last intake review of the batch (`governance/reviews/issue-177-2026-12-21-hum3-intake-batch-1-review-3.md`).

Read only in part, none of them mandatory: the batch 1 implementation record, `REFERENCES.md`, and the diffs of the shared files.

## Originals opened
One try per URL, all HTTP 200, no refusals. The known refused hosts were not requested. All four hashes match the briefs and intake review 3.

| Source | Original | PDF SHA-256 | Text SHA-256 |
| --- | --- | --- | --- |
| P-2026-31 | arXiv 2611.22793v1, 24 pages | `868ce9cb2e7c1aac1add05514b4a82281bfb239057a15727114c579797dad10d` | `a9f118a529eaec8d90a30c4f963097ab81193497510f6de4b1ccfb090d34e536` (`-layout`) |
| P-2026-32 | DROPS LIPIcs.ESEM.2026.67, 13 pages | `342b776c023a75dd9a17cf1b0494e6e264c4358340fa48a6e58cdd5cb545ab0f` | `b9b37a155df0a529e74d837b90994be70904423b9fab51bdb8611ccf16323926` (`-layout`) |
| P-2026-33 | arXiv 2605.30208v2, 11 pages | `d7f6d4efe25fbf53d2ce6da2f3d34947f2c4ce85ae2cd0013f4c25d9c7468153` | `9f335d21690360384bff90435dd2e6bafb64adef34b3e4bc11f6e3f58844e244` (default) |
| P-2026-34 | arXiv 2607.05677v1, 12 pages | `fc6aaa86c4db34e8076e8ae07ca2ffa3dbfde5d7bbd33ff891d404a556829943` | `ebcd0de2da83aeeedca16ebdd1240b5eec0ce72c16249c037b5b506ec39db743` (default) |

Version checks on the abstract and landing pages on 2026-12-25:
- 2611.22793 lists v1 only.
- The Dagstuhl DOI page gives publication 2026-10-05, 13 pages, no later version.
- 2605.30208 lists v1 and v2, with 31 authors.
- 2607.05677 lists v1 only.

Titles and authors agree with the registry and `REFERENCES.md`. The different printed title of P-2026-34 is disclosed.

## Commands and results
Run in my own clone at `/tmp/rvA_run.ZZDnsE/r`, at `b6c99ef`:

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| `tools/repository_intelligence.py ... verify` | context is fresh |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 298 tests, OK |
| `tools/hypothesis_register.py`, check of the generated file | matches |
| `tools/repository_gate.py ... --base 98fd8dc --head HEAD` | failed with exactly one issue, the expected one: the Verified transition for the eleven sources requires `independent_review = "Confirmed"` in the work record |

- `claim_check` found every quote: 50, 49, 71 and 65, none missing and none unchecked.
- Numbers found and not found: 225/20, 234/10, 127/6 and 221/14, the same as intake review 3. Those not found are figure readings, derived values and a DPI setting.
- I checked by rendering: Figure 5 of P-2026-31; Figure 1 and Tables 2 to 5 of P-2026-33; Figure 3 and Table II of P-2026-34. All match the briefs.
- At least ten numbers per brief checked by hand all matched.
- A script recomputed the derived values, and they match.

The worktree `/tmp/rv177v1` is unchanged. The local `origin/main` is `98fd8dc`; I did not fetch.

## Per source

| Source | Ground truth and version | Repository uses and `current_use` | Claim-to-source (registry, index, bibliography) | Corrections of this PR | State fields agree | Findings |
| --- | --- | --- | --- | --- | --- | --- |
| P-2026-31 | correct | record true | supported | N4, true to the original | yes | M1 |
| P-2026-32 | correct | record true | supported | none | yes | M2; note N1 |
| P-2026-33 | correct | record true | supported | none | yes | M2; note N1 |
| P-2026-34 | correct | record true | supported | N2, N3, N7, true to the original | yes | M1, M2 |

The only uses of the four are the registry row, `REFERENCES.md`, the primary index and the own brief. Mentions in other briefs carry no finding. `current_use = ["REFERENCES.md"]` is right. N2, N3, N4 and N7 were applied as intake review 3 proposed them.

## Findings

Both material findings are false statements in record text that lies outside the superseded dated section. Neither changes a finding, number, direction, strength mark, state or date.

### M1 (material): two briefs say review-3 observations are not applied, but this PR applied them

In `/tmp/rv177v1/evidence/primary/2026-ai-reviewer-maintenance-burden.md`, *Independent review*, lines 600-601.

Present text:
```
  Its wording observations on the brief text are not applied, so the text is
  the one it confirmed; the implementation record lists them.
```
Replacement:
```
  Its wording observation on this brief (N4) was not applied at intake; it is
  applied in the #177 final verification change, so that sentence differs from
  the text review 3 confirmed.
```

In `/tmp/rv177v1/evidence/primary/2026-fang-conversation-to-contribution.md`, lines 628-629.

Present text:
```
  Its wording observations on the brief text are not applied, so the text is
  the one it confirmed; the implementation record lists them.
```
Replacement:
```
  Its wording observation on this brief (N3) was not applied at intake; it is
  applied in the #177 final verification change, so that sentence differs from
  the text review 3 confirmed.
```

### M2 (material under this brief's definition): three briefs still say the bibliography entry is to be added

The entries exist, and this PR leaves `REFERENCES.md` unchanged.

In `/tmp/rv177v1/evidence/primary/2026-working-with-ai-agents-code-test-review.md`, *Repository locations*, lines 615-617.

Present text:
```
- `REFERENCES.md`: bibliography entry to be added in #177 intake batch 1 (by
  the calling session). No report, README, map, protocol, hypothesis-register
  or attribution use.
```
Replacement:
```
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 (by
  the calling session). No report, README, map, protocol, hypothesis-register
  or attribution use.
```

In `/tmp/rv177v1/evidence/primary/2026-meta-radar-low-risk-code-review.md`, lines 556-558.

Present text:
```
- `REFERENCES.md`: bibliography entry to be added in this PR by the calling
  session. No report, README, map, protocol, hypothesis-register or attribution
  use.
```
Replacement:
```
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 by the
  calling session. No report, README, map, protocol, hypothesis-register or
  attribution use.
```

Same file, lines 570-571.

Present text:
```
- Claim-to-source trace: no repository claim uses the source yet; the only
  planned use is the `REFERENCES.md` entry.
```
Replacement:
```
- Claim-to-source trace: no report, README, protocol or register claim uses the
  source; the material uses are the registry row, the primary index entry and
  the `REFERENCES.md` entry.
```

In `/tmp/rv177v1/evidence/primary/2026-fang-conversation-to-contribution.md`, lines 593-594.

Present text:
```
- `REFERENCES.md`: bibliography entry to be added in this PR by the calling
  session. No report, README, map, protocol or hypothesis-register use.
```
Replacement:
```
- `REFERENCES.md`: bibliography entry added in #177 intake batch 1 by the
  calling session. No report, README, map, protocol or hypothesis-register use.
```

### N1 (non-material, optional)
The same "wording observations ... are not applied" sentence is in the P-2026-32 brief (lines 651-652) and the P-2026-33 brief (lines 593-594). I found no unapplied review-3 observation on the text of either brief; N5 on P-2026-33 was applied at intake.

Optional replacement for the sentence in both: "Review 3 listed no wording observation on this brief that was left unapplied."

## Shared files and state rules
- The registry rows of P-2026-31 to P-2026-34 differ from base only in the state cells, plus the N2 sentence in the P-2026-34 row. I checked this by script.
- The `In progress` to `Verified` transition by this path is allowed. The work record's `Corrections required` placeholder and the failing gate are as expected.
- The `CHANGELOG.md` entry and the `governance/memory.md` line agree with what I checked.
- P-2026-40 is left `In progress`, and the record, changelog and memory say so consistently. I did not review its brief as a source under this part, and I did not check the later journal version or its extract figures (host refused).

## Limits
- I did not repeat the whole-original reading of intake. I read the P-2026-32 text whole and large ranges of the other three.
- Not opened: replication packages, the other publisher, university and product pages, and the press report on channelinsider.
- I did not verify maintainer statements or the project thread.
- All reviewers and authors here are Claude-family models.
- P-2026-35 to P-2026-42 belong to other parts. I assign no verdict on HUM-3.

## Outcome
**Corrections required.** On head `b6c99ef`, I do not confirm the proposed `Verified` state, `Last verified` 2026-12-25 and `verification_id` for P-2026-31 to P-2026-34 as they stand. The fixes for M1 and M2 are small text edits. They make a new head, which needs a short repeat check, and the date in the state must match that review's date.
