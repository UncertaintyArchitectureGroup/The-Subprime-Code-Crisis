---
name: flow-a-intake
description: Checklist for taking an accepted candidate through Flow A (or a changed source through Flow C) - registration, original read, brief with locators, quotes and the strength checklist, repository-wide audit, states, review.
source: original for this repository; follows governance/status-model.md, evidence-review.md and integration-audit.md
adapted: false
---

# Flow A intake

The playbooks are the procedure; this is the order of work and the details that most often cause review rounds.

## Order
1. **Duplicate check** in `evidence/SOURCES.md` (title, DOI, authors, other versions). A known object goes to Flow B or C, never a second ID.
2. **Register and classify** under `governance/evidence-review.md#registration-and-classification`; initialise states exactly as `governance/status-model.md` says.
3. **Read the original**, the exact version. Record version, date and the URL or file actually read. No original, no review: the source stays `Brief in progress` and the gap is escalated.
4. **Write the brief** (`governance/evidence-review.md#2-create-or-update-the-brief`, TOML front matter first):
   - every finding with an exact locator (page, section, table, figure), as the playbooks require; a short verbatim quote is recommended, and every quote and attributed number is then checked by `tools/claim_check.py` against a plain-text copy of the original kept outside the repository (E7; `governance/evidence-review.md`, *Quotes and numbers check*); fix each quote not found and check each number not found by hand;
   - every number copied exactly with unit, denominator, population, period and uncertainty;
   - findings, the authors' interpretation and repository inference kept apart;
   - the source strength checklist (`governance/templates.md#source-strength-checklist`): each item `No concern`, `Minor concern`, `Major concern` or `Not applicable`; a blank item means `Major concern`, and the rubric's *Concerns* paragraph says how to mark what the source itself leaves unstated (no funding or conflict statement is `Minor concern`; `Major concern` only where a vendor or sponsor link is visible and the company sells tools of the kind the study evaluates).
5. **Integration audit** of every repository use (`governance/integration-audit.md`), with a claim-to-source trace.
6. **Synchronise** registry row, `Current use` paths in backticks, evidence-directory index, `REFERENCES.md`.
7. **Independent review**, then the work record and the PR.

## Checks before push
Run from the repository root: `python3 -m tools.repository_validator`, `python3 -m tools.evidence_state_check`, the RI `build` then `verify`, and `python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base <main sha> --head HEAD`. See skill `validator-pitfalls`.
