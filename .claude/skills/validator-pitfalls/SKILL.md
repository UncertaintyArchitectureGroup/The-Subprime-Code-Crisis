---
name: validator-pitfalls
description: Known behaviours of this repository's validator and gate that cause failed checks or extra review rounds, and how to write so they pass. Read before editing the hypothesis register, briefs or governance files.
source: original for this repository; collected from #176 handoff notes (2026-12-12) and governance/hypothesis-evaluation.md (What the validator checks)
adapted: false
---

# Validator pitfalls

## Hypothesis register
- `report/appendices/mechanism-hypotheses.md` is generated. Edit `research/hypotheses/` (cards, statements, matrix files, node prose in `nodes/`, the rest in `register.md`) and run `python3 tools/hypothesis_register.py build`; an edit made only in the register fails the validator (`hypothesis-register-stale`). Validator line numbers point into the built register: find the text there, then fix it in the file that holds it.
- System model (`### System model` in `register.md`): every Mermaid link needs a table row `From → To` with the same node labels, and the reverse; a bidirectional link (`<-->`, `<==>`, `<-.->`) needs a row for each direction, and a link table whose diagram is missing or not fenced as `mermaid` fails as `system-model-diagram-missing`. A support cell names an ID or says `inferred`. When it cites `<ID> (<part>), <verdict>` (or ` is `, ` has `, `: `), the part must be an existing matrix part and the verdict its current one, so update the table whenever a verdict changes. Unusual Mermaid syntax fails as `system-model-diagram-line`; the supported subset is in `tools/repository_validator/system_model.py`.
- A new hypothesis needs its folder, a `state.toml` and an include line in `register.md` or a node file; a file that no include names, or two includes of one file, fail the build.
- Any card text naming `Plausible — triangulated` (any dash, any case) needs, in the same card, a matrix with that verdict for the hypothesis ID named in that sentence. A negated mention ("no `Plausible — triangulated` verdict") fails too: name the ID in the sentence, or write such text outside the cards.
- An ID named only for contrast in the verdict sentence takes the mention. Write each verdict with its own ID.
- A colon ends a sentence: "COD-1: Open. COD-2: Plausible — triangulated." attributes the mention to every ID in the paragraph.
- When one hypothesis has a matrix with a part label, every matrix of that hypothesis needs a part label, e.g. `COD-1 (correct accepted useful change)`. Never mix labelled and unlabelled matrices for one ID; never repeat a part.
- Each matrix needs its assessment line as the first non-blank line after the table, and exactly one row in its cluster's summary of findings; `Supporting families` must equal the distinct families among `Supports` rows.
- A Source ID appears at most once per matrix and must be registered.
- If a verdict changes, every phrase that repeats it (card text, system model row, assessment history, summary row, CHANGELOG, PR body) changes with it.

## States and records
- `Verified` needs `Reviewed brief`, `independent_review = Confirmed` and a valid date; non-`Verified` briefs carry `Last verified = —` and no `verification_id`.
- Exactly one new `governance/work-records/*.toml` per PR; never edit a merged one. Its surfaces must include every surface the classifier requires for the changed paths.
- Rebuild RI in the same commit whenever a file under `governance/` is added or changed: `python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json build`, then `verify`.

## Gate
The trusted gate runs with the base branch's policy. A PR that adds a new kind of path needs the classifier pattern merged first.

## Run before every push (repository root)
```
python3 -m unittest discover -s tests -p 'test_*.py'
python3 -m tools.repository_validator
python3 -m tools.evidence_state_check
python3 tools/hypothesis_register.py check
python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json build
python3 tools/repository_intelligence.py --config governance/repository-intelligence-config.json verify
python3 tools/repository_gate.py --policy-root . --candidate-root . --repo . --base <main sha> --head HEAD
```
