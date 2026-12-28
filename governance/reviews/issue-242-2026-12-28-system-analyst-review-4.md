# Issue #242, Phase A: independent review 4

- Primary agent: Claude (`claude-opus-5-6`). Independent reviewer: Claude (`claude-sonnet-5-6`), the subagent session of reviews 1 to 3, called by the author's session (https://claude.ai/code/session_01K7YjAzCihTzsV1igdZexGX); no access to the author's notes beyond the implementation record.
- Flow: governance change procedure.
- Reviewed: commit `978cbf4` against `main` `148c3af` (before it was pushed), the author's first answer to the Codex finding on PR #248 (discussion_r5077873030). Date: 2026-12-28.
- Originals opened: the Codex finding; the approved texts in #242. Numbers recomputed: none.
- Outcome: **Unresolved disagreement**. Human decision required: yes, on whether the analyst may open originals.

**The point.** The role file said "Do not open an original". Codex holds that this contradicts `AGENTS.md` ("Read the original source whenever accessible"). The reviewer finds Codex right in part: the sentence is unscoped, the role-scoped reading rule lifts no duty to read originals, a supporting file cannot create an exception, and principle 1 says that repository text is no substitute. Codex would go too far if it meant that the analyst may not build on reviewed briefs. The author's narrower reading is arguable but is an interpretation of canonical text. Reviews 1 to 3 missed this: they compared the sentence with the approved draft, not with `AGENTS.md`.

**The two ways the reviewer named.** Keep the ban with an approved sentence in `AGENTS.md`; or, recommended, drop the ban and let the analyst open a registered original to check a doubt, with nothing stated from it until the source flow has done the re-read. The second departs from the approved design and needs the maintainer's yes.

| # | Severity | Finding on the wording at `978cbf4` | What was done |
| --- | --- | --- | --- |
| 1 | Material | "Never state for yourself what a source reports" contradicts the output, since the model's cells describe findings | "State what a source reports only as its brief records it, with the brief and location" |
| 2 | Not material | Marking a link `inferred` for one doubtful delay discards its support | The affected cell is marked `re-read requested`; the link only if its support depends on the answer |

After this review the author applied the recommended way, because `AGENTS.md` wins over a role file. The maintainer is asked to confirm the departure together with the merge.
