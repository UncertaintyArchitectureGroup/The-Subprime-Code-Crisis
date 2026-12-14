# Issue #147, C2 intake batch 3 — independent review 1

Recorded by the author from the reviewer's report; findings are the
reviewer's, shortened in wording but not in substance.

- **Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), clean read-only session
  without the author's notes or scripts. **Date:** 2026-12-14.
- **Head reviewed:** `4a1dfc4` on `issue-147-c2-intake-batch-3`, base
  `03cbe3c` (batch 2 head).
- **Flow reviewed:** Flow A — Add source, for P-2026-20.
- **Rules read:** `AGENTS.md` (evidence rules, competing explanations, state
  model), the hypothesis-evaluation playbook with the strength rubric, the
  strength checklist template, cards REQ-1, REQ-2, TST-1 and ALT-6b, register
  entry K19 and the P-2026-19 brief.
- **Originals opened by the reviewer:** the arXiv abstract page and the v5 PDF
  of 2608.25202 (31 pages; sha256 prefix matches), converted with `pdftotext`
  in both modes; sections I to IX, Appendices B and D in full, Table VII of
  Appendix C, the opening of Appendix F and Appendix H; the whole text
  searched for any validation of the LLM judge.
- **Not opened:** versions 1 to 4, the replication package, the dataset.
- **Recomputed:** all 27 quotations by script; all numbers and derived
  calculations; the search claim.

## Outcome

**Corrections required**

## Material findings

- **F1. REQ-2 row and interpretation.** "reported practice lacks the
  independent grounding the card specifies" and "That is not the remedy REQ-2
  describes" are unqualified, while §V-C reports that most participants who
  set or checked acceptance criteria, or reviewed the agent's tests, did not
  raise verification as a challenge, and Appendix H names participants who
  defined behaviour-level tests or built specs from others' requirements. The
  result is omitted. The direction can stay.
- **F2. Independence note.** Vasilescu is also an author of P-2026-02, and all
  three registered briefs name Shyam Agarwal; "whether the same person was not
  checked" can be resolved from the repository.
- **F3. Precision mark.** No interval, standard error or test is reported for
  any share; the rubric and the earlier briefs mark this Major. Three major
  concerns; strength stays weak.
- **F4. Registry row.** "so no effect of the practice" can be read as a
  finding of no effect.

## Non-material observations

- **F5.** Reports bearing on ALT-6b are omitted (no benefit for a few; no
  clear gain over direct prompting; savings as rework avoided; speed credited
  to AI; the authors' plan-first explanation; an unreliable verify command).
- **F6.** The Finding 9 label "adverse" ignores the trade-off in its own quote.
- **F7.** "Specs mostly contain implementation detail" says more than "most
  specs include" it.
- **F8.** TST-1 row: "most" should be "most tool users".
- **F9.** The scope quote is trimmed; the agreement quote is in the §III
  preamble, not §III-B; Reddit had two coders.
- **F10.** Index: "rarely revised" against "Commit counts understate
  revision". Bibliography: "file counts" should be "commit counts".
- **F11.** The statement on judge validation is fair and can be firmer: the
  paper has no comparison with human labels anywhere.
- **F12.** Appendix C lists Gemini CLI for Conductor; the judge is a Gemini
  model.

## Confirmed by the reviewer

Authors, affiliations, version history, page count and hash; all quotations
verbatim and their locators; all numbers and derived calculations; reports
kept apart from measurements; direction vocabulary consistent with batch 2
and allowed by the cards; the register differences; the changelog entry; the
search claim.

## Checks on `4a1dfc4`

- `python3 -m tools.repository_validator`: Repository contract passed.
- `python3 -m tools.evidence_state_check`: Evidence-state integrity passed.
- Repository Intelligence `verify`: context is fresh.

## Human decision required

None for this round. Corrections are recorded in the
[implementation record](issue-147-2026-12-14-c2-intake-batch-3-implementation.md)
and go to a repeat review.
