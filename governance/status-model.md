# Source status model

This playbook is a mandatory procedural extension of [`AGENTS.md`](../AGENTS.md) for Flows A–D. `AGENTS.md` is canonical and has precedence; resolve conflicts in its favor. Read it in full before this playbook.

## Independent dimensions

Every source has two independent states in `evidence/SOURCES.md`. Evidence review determines whether the source itself has been understood and documented accurately. Integration audit determines whether every repository use is accurate and synchronized. Neither state implies the other.

### Allowed Evidence review statuses

- `Registered`
- `Brief in progress`
- `Reviewed brief`
- `Needs re-review`

### Allowed Integration audit statuses

- `Not started`
- `In progress`
- `Corrections required`
- `Verified`
- `Needs re-verification`

No other values are allowed.

## Last verified

`Last verified` contains `YYYY-MM-DD` only when `Integration audit = Verified`. For every other integration status it must be `—`. The brief and registry must show the same final status and date. A `Verified` brief records the identifier of its latest verification in `verification_id`, preferably the file stem of the confirming review record; a non-`Verified` brief has no `verification_id` (#163, M1).

## Same-PR final verification

The final `Integration audit = Verified` transition and its `Last verified` date may be made inside the content PR. This holds only when the reviewed head tree becomes the merge tree, apart from the record-only commit in condition 3:

1. Every correction is in the PR head, and every completion gate passes on that head.
2. The head under review already carries the proposed `Verified` state and its proposed `Last verified` date in the registry and the brief. Independent review is `Confirmed` for that exact head commit, including that state and date. If the review reaches another outcome, or confirms on a date other than the one in the head, the state or date is changed in a new commit and the review is repeated on the new head.
3. The head is up to date with `main` when review confirms it. After the review, only one kind of commit may be added: a record-only commit that adds the review record under `governance/reviews/`, sets the work record's `independent_review` value and regenerates Repository Intelligence. Before merge, recheck that the diff from the reviewed head to the final head contains nothing else (`git diff --name-only <reviewed head> HEAD`) and record the result, as was done for #123. Any other change, including a merge or rebase from `main`, requires a repeated review.
4. The PR is merged with a merge commit, so the merge tree equals the final head tree.

On every push to `main`, the Main health workflow runs `tools/merge_tree_check.py`. For a merge commit with two parents, it compares `HEAD^{tree}` with `HEAD^2^{tree}`. The check applies to every merge commit that introduces a `Verified` transition, whether the transition was made in the content PR or in a separate final verification PR. A separate final verification PR must therefore also be up to date with `main` when it is merged. If the trees differ, the transition does not stand. The next PR must revert each listed source to `Integration audit = Needs re-verification` and `Last verified = —` in the registry and brief. It is then verified again by either path.

**One-parent merges.** A squash, rebase or fast-forward merge, or a direct push, leaves one parent. The check cannot compare the trees; it only warns. A same-PR `Verified` transition carried by such a commit does not stand, and the next PR reverts it exactly as after a failed check. Use the two-PR path when the merge will not be a merge commit: merge the content with the source still unverified, then set `Verified` in a separate final verification PR after `main` holds the confirmed state.

**Automated consistency checks.** The evidence-state transition gate accepts a changed verified integration surface that stays `Verified` only when the new `Last verified` is a valid date on or after the previous one. The same date is allowed: the date records when a verification happened and is not a version number (#163, M1). Every verification event must also set a new `verification_id` in the brief front matter, different from the one at the base; the transition gate rejects a missing or reused identifier, and a `Verified` date that moves earlier. The reuse check compares only with the base: it does not see identifiers removed by an earlier reset, an unreadable base brief, or an identifier edit with no registry change. The review record of each verification therefore names its `verification_id`. The trusted Repository Gate fails a PR that introduces a `Verified` transition, meaning a verification event (a new `Verified` state, a new `Last verified` date, or a changed integration surface on a source that stays `Verified`), unless its work record declares `independent_review = "Confirmed"`. The post-merge tree check treats the same events as transitions. Paths listed in `registry.non_resetting_current_use` of the repository contract (today the hypothesis register) are not part of the integration surface, so a new evidence-matrix row there neither resets the source nor counts as a verification event (#163, M2); the owning cluster's independent review checks those rows. On the head under review that record cannot yet say `Confirmed`, so the Repository Gate is expected to fail there by design; this is the one exception to "every completion gate passes" in condition 1. The brief's front matter must already say `Confirmed` on that head, or the evidence-state check fails. After the record-only commit, rerun every required check on the final head; all must pass before merge. These are consistency checks, not proof of review: the PR author writes the date, the brief's front matter and the work record.

A passing check does not establish review, verification or completion. It cannot tell whether the review itself was adequate. A failed check, or a merge that the check cannot compare, means that a same-PR transition does not stand.

## Transition rules

In each flow below, "merged" also covers the [same-PR final verification](#same-pr-final-verification) case.

### Flow A — new source

1. Registration: `Evidence review = Registered`; `Integration audit = Not started`; `Last verified = —`.
2. Start evidence review: `Evidence review = Brief in progress`; integration remains `Not started`; date remains `—`.
3. Complete evidence review: `Evidence review = Reviewed brief`; this does not complete integration.
4. Start audit: `Integration audit = In progress`; date remains `—`.
5. Defects remaining: `Integration audit = Corrections required`; date remains `—`.
6. Only after corrections are merged, all completion checks pass, and independent review is `Confirmed`: `Integration audit = Verified`; populate `Last verified`.

### Flow B — legacy registered source

Confirm identity and existing states without creating a duplicate. If no current reviewed brief exists, follow the evidence-review transitions above. Keep integration `Not started` until the audit begins, then use the audit transitions above. Do not preserve or invent a verification date for an unverified state.

### Flow C — changed or superseded source

Immediately set `Evidence review = Needs re-review`, `Integration audit = Needs re-verification`, and `Last verified = —`; record the new version and preserve version history. When re-review starts, use `Brief in progress` while integration remains `Needs re-verification`. After the brief is complete, set `Reviewed brief`; when the complete re-audit starts, set integration to `In progress`. Restore `Verified` and its date only after the new version is fully processed, all corrections are merged, and independent review is `Confirmed`.

### Flow D — changed repository content

When the source is unchanged but relying repository content changes materially, keep `Evidence review = Reviewed brief` unless the brief is inadequate; set `Integration audit = Needs re-verification` and `Last verified = —`. If the brief is inadequate, route its evidence-review state through the applicable re-review work rather than assuming adequacy. Start the affected-source audit with `In progress`; use `Corrections required` for unresolved defects; restore `Verified` only after changed repository state is checked, merged, synchronized, and independently `Confirmed`.

**Hypothesis register uses.** Adding a source to an evidence matrix or verdict rationale in the hypothesis register does not, by itself, trigger Flow D for that source. The register path is a non-resetting `Current use` path (see the automated consistency checks above). The owning research cluster's independent review checks every matrix row and verdict that cites the source. A material change to a report chapter, README, protocol or brief text that relies on the source still triggers Flow D.

**Source strength checklist.** Adding the [source strength checklist](templates.md#source-strength-checklist) to a `Verified` brief that was written before the checklist existed, or aligning an existing checklist with a changed rubric rule, does not by itself trigger Flow D, provided that no finding, quote, number, locator, interpretation or state in the brief changes (#208). The checklist appraises the source; no report, README or protocol text relies on it. Blind strength rating (E6) takes its marks from the checklist, and matrix strength is derived per hypothesis in the register: a checklist change that changes a derived row strength is checked by the owning cluster's review of that row (E6). The owning issue's independent review checks every checklist item against the brief and, where the brief is silent, the original. A fact that the checklist takes from the original and that the brief did not record is named as such in the item, with its location and the date it was read. A checklist change that shows a finding in the brief to be wrong or incomplete is a correction and follows Flow D. The maintainer approved the rule that adding a strength checklist to a `Verified` brief, with nothing else changed, does not reset its verified status, on a decision card on 2026-12-17 ("Approve all four", #208) and the paragraph on a further decision card on 2026-12-17, shown with two explanatory sentences left out ("Approve the full paragraph", #208).

**Per cluster or edition.** A research cluster or edition issue may reset a source once at its start and verify it once at its end, instead of once per chapter. At the start, the issue lists the Source IDs and resets each one as above. A source first affected later in the cluster is reset then and joins the same end audit. Chapters inside the cluster do not reset or verify those sources again. Until the end audit is `Confirmed`, each source keeps a non-`Verified` state and `Last verified = —`. The end audit covers every use changed during the cluster, as set out in the [integration audit](integration-audit.md#cluster-or-edition-audit).

## Prohibition on inferred verification

A citation, reviewed brief, corrected paragraph, completed or merged PR, prior verification, plausible result, or status in another artifact does not establish `Verified`. `Verified` is prohibited unless the applicable flow and audit completion conditions pass and independent review is `Confirmed`. `Review unavailable` and `Unresolved disagreement` never equal `Confirmed`.
