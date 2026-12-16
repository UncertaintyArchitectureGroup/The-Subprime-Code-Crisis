# Issue #147 (C2 matrices): independent review of the chapter-sentence edit

- Reviewer model ID: claude-sonnet-5-5 (Sonnet 5.5). Author model: claude-fable-5-2. They differ.
- Date: 2026-12-16
- Reviewed head: 3b38425 (branch issue-147-c2-matrices, detached read-only worktree /tmp/rvmx3). Base main is 7bceea9. Delta reviewed: 7885389..3b38425.
- Authority: this report carries no user authority. I did not edit, commit, push or comment.

## Outcome: Confirmed

There is no material finding. Four non-material findings are listed below.

## What I read

In full:
- `.claude/agents/independent-reviewer.md`
- `.claude/skills/independent-review/SKILL.md`
- the validator-pitfalls skill, as supplied in the task
- `AGENTS.md`
- `DOCTRINE.md`
- `GLOSSARY.md`
- `evidence/README.md`
- `evidence/SOURCES.md` (both pages, to line 164)
- `governance/independent-review.md`
- `governance/status-model.md`
- `governance/integration-audit.md`
- `evidence/primary/2026-onagh-specification-explicitness.md` (the P-2026-19 brief)
- `research/hypotheses/nodes/REQ.md`
- `research/hypotheses/REQ-1/{statement,matrix-main,state}` and `research/hypotheses/REQ-2/{statement,matrix-main}`
- the full `git diff 7885389 3b38425` and the full `git diff 7bceea9 3b38425 -- report/01_the_illusion.md`

In part:
- `report/01_the_illusion.md`: lines 160 to 225 and 278 to 284 read directly. The rest of the chapter, `README.md`, `protocols/` and `REFERENCES.md` were checked only by grep.
- The implementation record: item 8, lines 198 to 210 and the new last section.
- The second review's part B, lines 170 to 185.

Not read or not run:
- The original paper (arXiv 2611.20195). The delta changes no source use, so I relied on the brief. `tools/claim_check.py` (E7) was not run; not checked, because no source text was in scope.
- `CONTRIBUTING.md`, the unit-test suite and the Repository Gate.
- PR #203 and its automated comment. `gh pr view` returned HTTP 403 because GraphQL is unavailable here. The author's account of the comment is therefore unverified; it does not affect the outcome.

## Commands run

- `git -C /tmp/rvmx3 diff 7885389 3b38425`
- `git diff 7bceea9 3b38425 -- report/01_the_illusion.md`
- `grep -rnE "REQ-[12]|requirements card|P-2026-19|Onagh|Nayebi|explicitness|hidden test" README.md report/*.md protocols/*.md REFERENCES.md ARTIFACT_MODEL.md`
- `grep -n "^### Requirements — REQ-1 and REQ-2" report/appendices/mechanism-hypotheses.md` (one match, line 1311)
- `grep` for stale phrases across `governance/work-records`, `governance/memory.md` and the C2 review records

Check results:
- `python3 -m tools.repository_validator`: passed ("Repository contract passed").
- `python3 -m tools.evidence_state_check`: passed.
- `python3 tools/hypothesis_register.py check`: passed (register matches `research/hypotheses/`).
- `python3 tools/repository_intelligence.py ... verify`: fresh.

The delta touches exactly four files: `CHANGELOG.md`, `agent-context.json` (RI), the implementation record and `report/01_the_illusion.md`.

## Answers to the four questions

**1. Accuracy and calibration of the new sentence and the two after it.**

- "The current verdicts … are recorded in the requirements card, and this chapter does not restate them" is true. The card, `research/hypotheses/nodes/REQ.md`, carries REQ-1 `Provisional support` at `Very low` certainty (assessment line: direction Supports, start High, downgrades indirectness and imprecision). It carries REQ-2 `Open` with certainty `Not assessed`. The 2026-10-22 "Starting verdict: Open" in the card is explicitly dated history.
- "Neither hypothesis has been tested in delivery settings" matches the card. The REQ-1 text says "semantic rework and delivery settings were not measured" and "None measures unresolved assumptions together with later semantic rework". The REQ-2 text says "No `Verified` source tests the card's remedy". The sentence is no stronger than the card, and it is cautious.
- "Neither the example nor the card gives the incidence of that failure or a measured benefit of independent acceptance checks" is accurate. The card says the study "cannot say how often real requirements do" contain such ambiguities. It also says the independently grounded practice "has no test". Onagh's roughly halved failures come from self-written obligations, and Tufano's contract is the agent's own, so neither is independent checking.
- The anchor `appendices/mechanism-hypotheses.md#requirements--req-1-and-req-2` resolves. There is exactly one `### Requirements — REQ-1 and REQ-2` heading, at line 1311, and the slug matches the two earlier links at lines 209 and 213.
- The wording is calibrated.

**2. Does the chapter still rely on P-2026-19, so that Flow D or a chapter path in `Current use` would be needed?**

No, I judge it does not.
- The chapter's Requirements section does not name P-2026-19, Onagh or Nayebi. It carries no figure from the study (21.54, 11.38, 23 points, IRR) and no paraphrase of its design or result. The grep over `README.md`, `report/` and `protocols/` finds none. The recovery-policy material is explicitly hypothetical.
- The verdict wording that rested on that source (Provisional support, "one narrow part observed in one controlled task") is gone from the chapter.
- Relative to main, the only change is one sentence. Main said both hypotheses "remain Open", a verdict statement. The new sentence is a pointer plus an absence statement ("not tested in delivery settings") that follows the card as a whole, not any single source. That absence statement says nothing positive about any source's finding.
- This fits `governance/status-model.md` (Flow D, "Hypothesis register uses"). Register rows do not trigger Flow D. A material chapter change relying on a source does. This chapter change relies on none.
- `integration-audit.md` step 3 asks for uncited paraphrases and implicit dependencies. I found none. The pre-existing "establishes neither incidence nor a measured benefit" wording was already on main and used no source.
- The P-2026-19 brief's `current_use` is `REFERENCES.md` and the register, which still matches actual use.
- No other registered source gains a chapter reliance from this edit.

**3. Is the reader misled by a chapter that no longer states the verdict?**

No. I searched `README.md`, `report/*.md`, `protocols/*.md`, `REFERENCES.md` and `ARTIFACT_MODEL.md`. Nothing says REQ-1 is Open.
- The only REQ mentions outside the register and governance records are the three links in `report/01_the_illusion.md` (lines 209, 213, 217).
- The stale "Open" statements that remain are correct ones: INT-1/INT-2 (line 162) and DES-1/DES-2 (line 280) are still Open.
- The register's own "Starting verdict, 2026-10-22: REQ-1 Open" is labelled historical and followed by the dated assessment.
- `governance/memory.md` line 29, the CHANGELOG and the register summary rows all say REQ-1 `Provisional support`.

**4. Are the CHANGELOG sentence and the implementation-record additions accurate?**

Yes, with the non-material points below.
- The CHANGELOG sentence ("One report sentence on the Requirements verdicts now points to the requirements card instead of restating them") describes the diff exactly. The other CHANGELOG lines (REQ-1 `Provisional support`; the others Open) match the register.
- Item 8 of the implementation record now carries a "Superseded on the same day" note that matches the final sentence.
- The new last section describes the edit correctly. Its claim that Flow D applies to a material chapter change relying on a source matches `status-model.md`.

## Findings

All four are non-material.

1. **Non-material. The implementation record points to a record "below" that does not exist.**
   - File: `governance/reviews/issue-147-2026-12-16-c2-matrices-implementation.md`, last section, last sentence: "it was sent to a separate review of that edit alone, recorded below."
   - Nothing follows it (the file ends with an extra blank line). Written on this head, the sentence is also a forward claim about a review that had not yet been filed.
   - Fix: replace the clause with "recorded in `governance/reviews/<file-stem of this review's record>.md`" once the record is filed, or with "recorded in a separate review record". Delete the trailing blank line. If this changes the file under `governance/`, rebuild RI and verify again.

2. **Non-material. The sentence mixes two senses of "incidence".**
   - File and line: `report/01_the_illusion.md` line 217: "Neither the example nor the card gives the incidence of that failure".
   - The card does report failure rates, in a designed task (21.54 of 33 hidden tests failed on average). The intended meaning is incidence in practice.
   - Fix (optional): "Neither the example nor the card gives the incidence of that failure in practice or a measured benefit of independent acceptance checks."

3. **Non-material. The sentence meta-comments on itself, and the chapter is now inconsistent in style.**
   - File and line: `report/01_the_illusion.md` line 217 ("and this chapter does not restate them"). The INT and DES boundary sentences (lines 162 and 280) state "Open".
   - A reader must follow the link to learn the REQ-1 verdict. The AGENTS.md edition criterion expects a claim to map to a verdict of at least `Provisional support` or to be "explicitly labelled open". The REQ-2 remedy is no longer labelled Open in the chapter.
   - A statement that REQ-2 remains Open relies on no source, as the INT and DES sentences show. The author may add "REQ-2 remains **Open**" without a Flow D consequence, but only if it names no source and no REQ-1 evidence. This is a style and edition-criterion point, not a defect under the playbooks.
   - Fix (optional): "…are recorded in the requirements card; REQ-2 remains **Open**, and neither hypothesis has been tested in delivery settings."

4. **Non-material. The review comment's source is not verified here.**
   - The record attributes the change to an automated comment on "PR #203". I could not open it. The substance of the point (status-model Flow D) I did verify against the playbooks.
   - Fix: none required. If the PR number is wrong, correct it in the record.

## Conclusion

The edit is accurate against the register and the card, and calibrated. The anchor resolves. The chapter no longer rests on P-2026-19, explicitly or by uncited paraphrase, so Flow D is not triggered and no source state or `Current use` change is needed. No other place says REQ-1 is Open. The CHANGELOG and implementation-record additions are accurate. I completed the mandatory reading, apart from the not-read items listed above, and found no material finding.

**Outcome: Confirmed**
