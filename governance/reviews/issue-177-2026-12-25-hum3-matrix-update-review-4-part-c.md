# Issue #177 (HUM-3): matrix update, independent review against the originals, part C

**Outcome: `Confirmed`.** This covers part C only: P-2026-39, P-2026-41, P-2026-42, P-2026-10 and P-2026-11. All five originals were opened, and their matrix rows and card sentences are confirmed against them on head aadf050. I found no material findings and offer four non-material points.

- **Reviewer:** independent reviewer, model `claude-sonnet-5-6`, 2026-12-25. This is the same model as reviews 1 to 3 and blind rater A, which limits independence. I am not `claude-fable-5-2`.
- **Author:** `claude-fable-5-2` (as stated in the task). The briefs were written by opus-model sessions (as stated in the task).
- **Reviewed head:** `aadf050c7610b694a55d996d9c82f55a45a1d539`, branch `issue-177-hum3-matrix-update`. **Base:** `5253ad9`.
- This report carries no user authority.

## Start-of-work declaration

| Item | Declaration |
| --- | --- |
| Role | Independent reviewer, role-scoped reading (`AGENTS.md`, *Agent roles and harness*) |
| Issue and plan | Active issue #177 (AC-6); live plan #143. Neither was opened on GitHub |
| Scope approval | Taken from the task; not verified |
| Flow | Additional independent review of a hypothesis assessment update |
| Files and Source IDs | HUM-3 card and matrices, five briefs and the listed records; P-2026-39, -41, -42, -10, -11 |
| New evidence review | No |
| Integration audit | No new state introduced by this review |
| Content sync assessment | Not needed: read-only, changes nothing |
| Substantive-change discussion | Not triggered by this review |

## Read in full (first line to last)

- `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `evidence/SOURCES.md`.
- `.claude/agents/independent-reviewer.md`, `.claude/skills/independent-review/SKILL.md`, `governance/independent-review.md`.
- The pre-registration record, the implementation record and the review 1 report.
- The HUM-3 `card.md`, `matrix-premise.md`, `matrix-mechanism.md`, `matrix-remedy.md` and `state.toml`.
- The briefs of all five sources. Three long ones were read in two overlapping passes.
- The five originals, in their text conversion.

Named parts only, as the task required: the *Hypothesis register rows* paragraph of `governance/integration-audit.md`, and the *Evidence matrix*, *Direction and certainty* and *Source strength rubric* sections of `governance/hypothesis-evaluation.md`. No mandatory item was read only in part.

## Originals

Each was fetched with one `curl -sL` (HTTP 200) into `/tmp/rvC_orig_x7`.

| Source | URL | PDF sha256 | Text sha256 (default `pdftotext`) | Against brief |
| --- | --- | --- | --- | --- |
| P-2026-39 | https://arxiv.org/pdf/2403.02491v1 (15 pp.) | `1e1da9d4c8e03c159e8985834a79c366668bd1be5eb77630875a2c28c83ac21b` | `5f4b7fc64d4909ba1300141f94512fff38e5d633d49aa78f78d504133bbd4bc5` | both match |
| P-2026-41 | https://arxiv.org/pdf/2411.11401v3 (13 pp.) | `893d91254e035f791cf48b16b249a84aac8e8caddd178bb2202ace0b0733e8e4` | `bbaad405dd95ad5c7e20c211af961b7f56c4e0581be30a112b3a7fe05931aeb2` | both match |
| P-2026-42 | https://arxiv.org/pdf/2507.13499v1 (14 pp.) | `bdab0a6561429b615886c25d2ff9af50ac521210d5a979bb8432f0c2868c71d7` | `f6c6f3c64613f66e2efdf46be041e6804d6c6fdc2a69225dcee77d1ffd1254f9` | both match |
| P-2026-10 | https://arxiv.org/pdf/2604.18538v1 (22 pp.) | `8ed0fe3361656d014d953626e3358504bd515bbf456af5d01d722727d7bab2b0` | `7a293fe521bd45b7964186d1e53a79bc9830024acb201641d568e18a7dae32c4` | brief records none (read via HTML) |
| P-2026-11 | https://arxiv.org/pdf/2604.19931v1 (12 pp.) | `37173a2a4ba86bd236bc3ede9099ff6eb4872e7f1479e3df36d10cf36f3dbaa0` | `c7b91788da08cffd7e1ed069b8d8c50e4f1859ee8f6860d79881739f3ec65d7a` | brief records none |

No host refused a request.

## Commands and results

These ran in a fresh clone, `/tmp/rvC_clone_x7/repo`, at aadf050.

- `python3 -m tools.repository_validator` gave "Repository contract passed."
- `python3 tools/claim_check.py <brief> --source <text copy>`, default-mode text:

| Source | Quotes found / not found | Numbers found / not found | What the misses are |
| --- | --- | --- | --- |
| P-2026-39 | 33 / 0 | 161 / 4 | 77%, 95%, 89% are figure readings; 181 is an issue number |
| P-2026-41 | 35 / 0 | 179 / 6 | 86%, 640, 680, 2,110, 2,030, 2,600 are figure readings |
| P-2026-42 | 35 / 0 | 153 / 2 | 181 and 177 are issue numbers |
| P-2026-10 | 6 / 1 | 61 / 1 | Quote is split by a page header (confirmed by hand); the paper prints ".99" for 0.99 |
| P-2026-11 | 7 / 1 | 82 / 0 | The β̂=1.096 quote is an extraction artefact (confirmed by hand) |

- With `-layout` text, quote matching breaks on the two-column pages (found / not found: 6/27, 15/20, 13/22, 6/1, 0/8 in table order). Number counts are unchanged.
- The worktree and clone stayed clean; the worktree HEAD is still aadf050.

## Per source

All ten rows of these sources are `Cannot distinguish`. I agree with every direction and every deciding strength mark.

| Source and rows | Check of direction and strength against the original | Card sentences |
| --- | --- | --- |
| **P-2026-39**: mechanism, remedy; `Weak` | Order is counterbalanced (§5.3.2) and random assignment is not stated. The measurement concern holds (§5.3.3). Only F and p are reported and the fit is indirect. The comparator already includes an AI explainer (§5.2), and intake time with later understanding is not measured. Nothing supports another direction. | Confirmed |
| **P-2026-41**: premise, mechanism, remedy; `Weak` | No random assignment is stated, and allocation and order are not described, so the confounding and measurement concerns hold. Tables III to V and the §III-C time statement support no time saving and no gain on injected issues detected. | Confirmed, including 11.8 against 7.7 (Table III: 11.862, SD 2.836 sits in the sentences column as the brief has it) |
| **P-2026-42**: premise, mechanism, remedy; `Weak` | Randomised (§4.2, §7.1). Selection and transparency concerns hold: units and numbers are not stated, and §1 says the data cannot be released. p-values only, indirect fit, E3 cap. Table 4: first trial 5.5% (p = .029), 6.7% (p ≪ .001), 3.0% (p = .095); second trial 0.42% (.86), 1.24% (.66), 0.26% (.67). §7.1 text does say 5.5% for reviewers looking at the diff. | Confirmed |
| **P-2026-10**: mechanism; `Moderate` | Quasi-experimental, counterbalanced within subjects (§3.4). Table 2 gives CIs: change -18.88 [-32.87, -5.01], p .015, adjusted .054; absolute -4.79 [-16.86, 7.46], p .397, adjusted .529; first session 14.09 [6.46, 22.89]. No major concern and indirect fit. | Confirmed in both the 2026-12-17 and 2026-12-25 text; "mostly because ..." matches §4.2 |
| **P-2026-11**: mechanism; `Weak` | Students were randomly assigned. The selection concern holds (35 missing post-tests). Post-test p = .18 only, indirect fit. Matched means 5.70, 4.75, 5.67 (n = 20, 20, 15). | Confirmed; see N3 |

## Findings

**Material:** none.

**Non-material (optional).** All are in `research/hypotheses/HUM-3/card.md`.

**N1, lines 384-385, wording.** Yan fixes the tasks, but the amount of generated code is not reported. The explanation text differed between arms (§5.3.3), and Tufano adds a ready-made review to what the reviewer reads (§II-B). The conclusion still holds. P-2026-36 is not one of my sources.

Present:
```
- Three experiments hold the volume fixed (P-2026-36, P-2026-39 and
  P-2026-41), so they cannot show a response to volume.
```
Replacement:
```
- Three experiments do not vary the amount of code under study (P-2026-36,
  P-2026-39 and P-2026-41), so they cannot show a response to volume.
```

**N2, lines 428-429, completeness.** The Maddila bullet leaves out that the second trial, with patches collapsed, detected no difference in page time or time in review (Table 4).

Present:
```
  close in either trial (3.0%, p = .095; 0.26%,
  p = .67).
```
Replacement:
```
  close in either trial (3.0%, p = .095; 0.26%,
  p = .67). With the patches collapsed for reviewers (second trial) no
  difference was detected in page time (1.24%, p = .66) or time in review
  (0.42%, p = .86).
```

**N3, line 244, analysed sample.** The quoted means and p = .18 come from the 55 students left after propensity matching (§4, Table 2).

Present:
```
without AI), with 35 of 97 post-tests missing.
```
Replacement:
```
without AI), with 35 of 97 post-tests missing and 55 students analysed after matching.
```

**N4, observations recorded in neither the brief nor the card.** None changes a row, a verdict or a strength mark, so I propose no replacement text.
- **Gardella (§5.2, §5.5):** with Copilot, participants finished faster and had spare time to study passively, while human pairs sometimes had little time. This bears on available time and is consistent with `Cannot distinguish`.
- **Singh (§4):** students in both AI conditions struggled to find mistakes that the GPT hint had not identified, which the authors read as potential over-reliance. No count or test is given.
- **Singh, remedy matrix:** a mistake-coverage result (Level 1, Deferred against Baseline, p = .03) was not considered for the remedy matrix. It comes from a learning exercise, not a delivery handoff, and a `Cannot distinguish` row would change no verdict.
- **Tufano (§III-A, §IV):** lower variability in the issue types reviewers identified, and possible time constraints.
- **Maddila (§1.4, §4.2.2):** the paper describes TimeSpent as active looking at or examining the diff. This is consistent with the card's "in the direction of more active checking time".

## Limits

- I used the same model as reviews 1 to 3 and rater A, and the author is also a Claude model.
- I read text only and rendered no figures, so values that appear only in figures are not checked.
- I opened the arXiv versions only, not publisher versions, supplements or replication packages.
- Maintainer decisions and scope approval are unverified; I did not open GitHub or the issue threads.
- The other sources of this update belong to parts A and B and are not covered here.
- I did not run the unit tests, `evidence_state_check`, repository intelligence verification, the repository gate or the register build.
- I did not read `CONTRIBUTING.md`, since no PR was opened, and assign no hypothesis verdict.

## Outcome

`Confirmed`: the matrix rows and card sentences for P-2026-39, P-2026-41, P-2026-42, P-2026-10 and P-2026-11 are confirmed against the originals on head aadf050. N1 to N4 are optional.
