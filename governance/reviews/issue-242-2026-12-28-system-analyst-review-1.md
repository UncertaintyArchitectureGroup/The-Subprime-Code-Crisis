# Issue #242, Phase A: independent review 1

- Primary agent: Claude (`claude-opus-5-6`). Independent reviewer: Claude (`claude-sonnet-5-6`), a clean subagent session called by the author's session (https://claude.ai/code/session_01K7YjAzCihTzsV1igdZexGX); no access to the author's notes.
- Flow: governance change procedure.
- Reviewed: commit `f62c5de` against `c9d018f` (before it was pushed). Date: 2026-12-28.
- Originals opened: the body of #242 and its comments 8118068793, 8118111439, 8155152368 and 8157043119; the upstream skill files and the one reference file named in the implementation record, at the pinned commits. Numbers recomputed: none, the change states no number from a source.
- Outcome: **Corrections required**. Human decision required: none.

The findings are condensed by the author's session; the severity is the reviewer's.

| # | Severity | Finding | What was done |
| --- | --- | --- | --- |
| 1 | Material | The sequence diagram of a whole-system pass showed a request after `Corrections required` and after `Not ready` | A correction loop and a `Not ready` branch added |
| 2 | Material | The opening of `.claude/README.md` said that any merged matrix starts a pass | The events are named there as in the role file |
| 3 | Material | "In a partial pass, clear only what you checked" contradicts the approved rule that the next pass clears the list; the choice was not recorded | Every pass checks every item on the list; role file, workflow and README say so; recorded in the implementation record |
| 4 | Material | The README gave the steward's duty only for a changed verdict and left out a matrix that is added or re-labelled | Stated as in the rule |
| 5 | Not material | The independent reviewer's row did not name the whole-system pass | Added |
| 6 | Not material | `control-loop` called every limit at admission feedforward; a chain without a controller was not excluded; the bound on work in progress was called kept | Corrected in all three places |
| 7 | Not material | Two adaptation notes were inexact about their upstreams | Corrected |
| 8 | Not material | The README left out that commits which only file a review do not count as unread | Added |

Confirmed by the reviewer: both rule texts are exactly as approved; no new gate, source state or verdict rule; pinned commits and licence texts match; both tests test what they claim (by reading, not by mutation); 40 harness, system-model and card tests, the repository validator, Repository Intelligence `verify`, the Repository Gate, the evidence-state check and the register check pass. Against PR #245 it found text conflicts in four files and no contradiction of substance.

Not checked by the reviewer: how the diagrams render, the full test suite, that each upstream file was read in full, the upstreams of the older skills, and the `review-preparer` material beyond what this change says about it.
