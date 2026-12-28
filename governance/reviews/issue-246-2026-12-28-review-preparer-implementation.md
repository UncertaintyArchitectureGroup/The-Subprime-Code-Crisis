# Issue #246: the `review-preparer` role — implementation record

Date: 2026-12-28. Author: Claude (`claude-opus-5-6`). Base: `main` `066d32d`.

## Human decision

- **Current position:** `AGENTS.md` (*Human approval and substantive-change gate*) says what a proposal presents. No role turned that into a request the maintainer can decide from; `decision-digest` gives one line per decision.
- **Trigger:** the maintainer, 2026-12-28, 15:07 UTC, in words (paraphrase from Ukrainian): the decision cards are not informative; add to the orchestration an agent that prepares all materials for human review; describe what needs approval and why, in what context, and how it affects the results or the artifacts; a second model must read the work.
- **Classification:** missing step.
- **Change:** role `review-preparer`, skill `approval-request`, step `before_maintainer` in the workflow (not a stage: a hypothesis is never "in" it), a line in the PR template; the digest, the steward and `CLAUDE.md` point to them.
- **Alternatives:** widen `decision-digest` (rejected: it is a one-screen list on a small model, and one decision needs the diff and the records read); a template only (rejected: the session that did the work would still write the text, which is how the effects came to be left out); no change.
- **Not decided by the maintainer:** the wording of the role and skill, the model (`opus`), and what happens to a text no second model has read. "A second model must read" was said about PR #245. The author's reading for other texts is: arrange the reading first, and disclose it at the top of the request if there was none. It is not a gate. The first version blocked such requests; independent review 1 found that this was a new gate without a decision.
- **`AGENTS.md`:** the role applies the existing gate and the existing rule that a PR without a `Confirmed` review is not described as ready for merge. It adds no approval, gate or source state. That every session uses the role is the maintainer's own instruction (below). At first it stood only in supporting files. On 2026-12-28 (16:32 UTC) the maintainer chose "Додати речення" (add the sentence) on a decision card that quoted the sentence in full, over leaving `AGENTS.md` as it was. The sentence was added word for word after reviews 1 and 2 and is read in review 3.

- **Second instruction, the same day, 15:14 UTC** (paraphrase): make sure this agent is called every time something is shown for review; show the design of the role; the architecture document is updated too (that part is done in the maintainer's thread on #242, so that two branches do not edit it at once; the division was made by the coordinating session, not by the maintainer).
- **How "every time" is held:** the sentence in `AGENTS.md`, the instruction in `CLAUDE.md`, the workflow entry, the digest's mark `request not prepared`, for merges and for decisions, and the PR template line. These make a skipped request visible for PRs. They do not technically block a session from posting a card without one.

## Trial

The role ran twice (`claude-opus-5-6`, clean session) on a real open decision: the three wording repairs of [comment 8127270138](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/236#issuecomment-8127270138) in #236. The request was not posted as a request for a decision.

- **What it returned:** run 1 returned a full request and noted that no model other than the author's had read the final wording (draft 2); only draft 1 had been read. Run 2 was asked for one `Not ready` line and then the full request, as a trial of the form; the calling session edited it lightly and saved it in the maintainer's project folder with a note that it is not ready for an answer. Used for real, the role returns one or the other.
- **It worked out effects the proposal does not state:** no verdict moves today; one HUM-3 row is touched by repair 1; if nothing changes, evidence from three sources could fall from `Moderate` to `Weak` under one reading. That last effect is the role's own derivation and has not been checked.
- **Changes made after run 1:** a request may hold a few small items of one kind; `Not ready` covers texts as well as merges; the meaning comes first and the exact wording at the end; parts 4 to 6 may be one table; a length target; the scope of reading is what the decision can move; the preparer's own derivations are marked; "what happens without an answer" is in part 2.
- **After run 2:** the role file points to the skill's scope definition and its exception for small items, and a point against the recommended option is never cut for length. After review 1: `Not ready` output carries no options or reply line, and an unread text is disclosed, not blocked. None of these later edits was tried in a third run. The source list of run 1 was not saved.

## Limits

- Whether requests in this form are good enough is for the maintainer to say (AC-4).
- The role runs on the same model family as the authors and does not replace independent review or the model-diversity check.
- `.claude/README.md`, `research/workflow.yaml`, `CHANGELOG.md`, `governance/memory.md` and the generated Repository Intelligence file were also changed by PR #245, which merged first (`5db0f8a`). This branch then took `main` in: both changelog and memory entries are kept, and Repository Intelligence is rebuilt.
