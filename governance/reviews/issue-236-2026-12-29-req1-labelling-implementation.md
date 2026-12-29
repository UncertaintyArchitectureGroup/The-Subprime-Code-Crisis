# Issue #236, step 5: the method tried on REQ-1 — implementation record

Author: `claude-opus-5-6` (session of #236, `hypothesis-steward` role). Date: 2026-12-29. Base: `main` at `68ddfc7`.

## Approval

- Step 5 of [#236](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236) asks for this trial: "A trial on REQ-1, a matrix that was not used to write the rules, before any other matrix is labelled; its record goes to the maintainer." The maintainer set the order of the steps on 2026-12-28.
- No new approval is used, and no rule text is changed.

## What changed

| File | Change |
| --- | --- |
| `research/hypotheses/REQ-1/matrix-main.md` | New labels with the column *Reason*, the assessment `Open` / `Not assessed`, the coherence line |
| `research/hypotheses/REQ-1/state.toml` | `next_action` |
| `research/hypotheses/nodes/REQ.md` | A dated section on this labelling, a pointer to it at the assessment of 2026-12-16, the test type, the paragraph on missing measures, the verdict by function and the sentence above the detection metrics |
| `research/hypotheses/register.md` | The support cell of the link Requirements → Code, the list of what may be stale in the system model, the C2 summary of findings, the C2 gap map and the paragraph under it |
| `research/hypotheses/HUM-3/card.md` | One sentence of *Next* |
| `report/appendices/mechanism-hypotheses.md` | Built from the files above |
| Eleven briefs under `evidence/primary/` | A dated sentence with the label of the source's REQ-1 row; in the brief of P-2026-19 also a note that its row for REQ-1 records the earlier reading |
| `governance/reviews/issue-147-2026-12-16-c2-preregistration.md` | The dated entry on REQ-1, written before the labelling |
| `governance/reviews/` | The [labelling record](issue-236-2026-12-29-req1-labelling.md) with its three files, the [rating record](issue-236-2026-12-29-req1-strength-rating.md) and this record |

**Not changed.** No finding, quotation, locator, class or mark of a brief; no source state, `Last verified` date or registry row; no row or verdict of another hypothesis; no rule, template, role file, tool or test. `report/01_the_illusion.md` points to the card for REQ-1 and says that neither Requirements hypothesis has been tested in delivery settings, which stays true.

**Source states.** The edited lines of the briefs are in *Repository locations using the source* and in one note that names the current label. The register is a non-resetting `Current use` path, so the sources stay as they are, as on 2026-12-26 and 2026-12-28. The independent review of this change covers these edits.

## What a reader should know

- **The verdict falls because the rules changed and not because a new result came in.** The evidence is that of 2026-12-16. The rules of that day did not ask whether a source measures the exposure that the hypothesis names.
- **The text of the link Requirements → Code is left as it is.** It describes what P-2026-19 observed, which stands. Its support cell now says `Open`, and the list under the model names the link for the `system-analyst` role.
- **REQ-1 has no test from public evidence.** The gap map now says so and keeps its route, a new study or primary data. No data collection is planned.

## What is not settled

- The question on exposures with several parts, in the labelling record, with the five questions of the HUM-3 record. They go to the maintainer before another matrix is labelled.
- The brief of P-2026-19 keeps `Supports` for REQ-1 and for REQ-2 in its table of hypothesis cards, with a note at each that the register no longer reads it so. The table is corrected when the source next passes Flow C.

## Independent review

The change goes to an `independent-reviewer` session on a model that did not write it. Its report is filed beside this record, and the work record gives the outcome.

## Next

After the merge: the thread that prepares the system analyst's pass is told that the verdict of REQ-1 moved, and #236 goes on with the questions to the maintainer and then with its step 6, the order of the remaining matrices.
