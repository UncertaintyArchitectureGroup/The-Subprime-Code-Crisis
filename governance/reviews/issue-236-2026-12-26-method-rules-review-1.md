# Issue #236: Consistent / Not informative, coherence line and occurrence parts - independent review 1

- **Reviewer:** `claude-sonnet-5-6`, a Claude-family model, independent-reviewer role, in a session with no access to the author's notes.
- **Author:** `claude-fable-5-2`, also Claude-family. The red team was `claude-opus-5-6`.
- **Date:** 2026-12-26.
- **Head / base:** `f79b491fbb9aa63b4106ef20e294e69edf073fa1` / `eb692469d638fe2259ce6816e6d2c95a4125e1cf`, in `/tmp/rv236m1`. The worktree was clean at the end. I edited, committed and posted nothing. Scratch files are in `/tmp/rv236work`.

**Start-of-work declaration.** Role: independent-reviewer. Issue #236 (plan #143), approved for options A, B and C with HUM-3 as pilot. Flow: review of an approved method change. No source IDs change use or status, so neither evidence review nor integration audit applies, and I opened no source originals. Content synchronization: the author's assessment was checked. No new substantive change is proposed beyond the fixes below.

**Outcome: Corrections required.**

## Read
- Bootstrap: `AGENTS.md`, `DOCTRINE.md`, `GLOSSARY.md`, `evidence/README.md`, `CONTRIBUTING.md`, the role file and both skills, `governance/independent-review.md`, `status-model.md`, `hypothesis-evaluation.md` (whole, at head), the named sections of `templates.md`, and the edition release check.
- The diff without `agent-context.json`, the implementation record, the work record, the four validator modules, `tools/rating_compare.py` and the new tests.
- Issue #236 body and comments 8091200546 (opening only), 8091200781, 8091201004 and 8097085493. I read version 2 and the red-team report in full.

**Approval limit:** I cannot see the maintainer's decision cards. The approvals rest on the author's account (the issue text and comment 8097085493).

## Commands and results

| Command | Result |
| --- | --- |
| `python3 -m tools.repository_validator` | passed |
| `python3 -m tools.evidence_state_check` | passed |
| RI `verify` | fresh |
| `tools/hypothesis_register.py check` | register matches the cards |
| `tools/hypothesis_register.py status` | ran; no occurrence parts |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | 337 tests, OK |
| `tools/repository_gate.py --base eb69246 --head HEAD` | passed |

- Scratch scripts in `/tmp/rv236work/s/`: `t.py` and `u.py` (invented matrices), `d.py` (base against head), `a.py` (anchors).
- Claim check (E7): not checked, because no brief or source number changed.

## Material findings

### F1. The occurrence firewall depends on the exact lower-case spelling
**Where:** `evidence_matrix.py:357-360`, `system_model.py:179` and `:205`, `hypothesis_cards.py:128`.

**Failing input:** label `**Evidence matrix — COD-1 (Occurrence: PRs per reviewer; one firm) — verdict: Provisional support**`, a `Supports` row, a row in the ordinary `Summary of findings` table, and prose "COD-1 review load rose because of AI use." The result is no issue at all. The same happens with `OCCURRENCE:`, `occurrence :`, `occurrence —` and `the occurrence:`.

**Consequences:** the part is treated as a causal hypothesis verdict. The separate table, the start cap, the material-row rule, the wording check and the system-model rejection are all off, and `status` lists it among hypothesis verdicts. This reopens red-team O1.

**System model, same gate:**
- `COD-1 occurrence part, Provisional support` passes.
- `COD-1 (occurrence), Provisional support` passes when only occurrence matrices exist.
- A bare `COD-1, Provisional support` passes when the only COD-1 matrix is an occurrence part.

**Fix:**
1. `is_occurrence` returns true for any part that contains `occurrence`, ignoring case.
2. A new issue `occurrence-label` rejects such a part unless it starts exactly with `occurrence: `. The other occurrence guards still apply to it.
3. `system_model.py` flags any support cell that contains "occurrence" (any case) as `system-model-occurrence`.
4. It also flags a citation of an ID whose only matrices are occurrence parts.
5. `system_model.py:179` and `hypothesis_cards.py:128` use the same predicate.
6. Add a test for each input above.

### F2. The attribution check misses wrapped sentences and other sections of the card
**Where:** `_card_sentences`, `evidence_matrix.py:1050-1071` (splits one source line at a time), used at `:1187`.

**Failing input:**
- `The COD-1 occurrence part records a rise driven by AI adoption.` is rejected.
- The same sentence with a line break after "rise" passes.
- `COD-1 review load, in the` / `occurrence part, rose because of AI use.` also passes.

The register's cards are hard-wrapped (HUM-3 `card.md` averages about 82 characters per non-empty line), so in real use the check will miss most sentences. It also reads only the heading section that holds the matrix. A causal sentence naming the part in a section of the card above a `####` sub-heading passes.

The rule text says the validator checks "the wording list in sentences that name the part". The only listed limits are unnamed sentences and colon splits.

**Fix:**
- For the attribution check, join lines into paragraphs and list items (as `_text_units` does) before splitting into sentences.
- Run it over every such unit in the register, leaving out tables, labels and assessment, record and coherence lines.
- Apply the hypothesis-ID-plus-"occurrence" test to each sentence.
- Add tests for a wrapped sentence and for a sentence in another section.
- If the whole-register scope is not wanted, state the section limit in the cannot-check list.

(E8 has the same line limit. It predates this change and is out of scope.)

### F3. Occurrence strength and start contradict the general rules, and the blind rater never reads them
**Where:** *Occurrence parts* rules 6 and 7, against:
- the *Source strength rubric* derivation, where "A descriptive or survey design without a comparison is `Weak`";
- the *Strength* bullet (about line 340), "derived from the source strength rubric";
- the **Start** bullet (line 283), where descriptive is `Very low`;
- `AGENTS.md:156`, "Matrix `Strength` follows the source strength rubric";
- `.claude/agents/strength-rater.md`, whose reading list names only the rubric, E3 and E6, and whose step 2 says to apply "the derivation".

**Concrete effect:** in the pilot, a rater following the role file rates the P-2026-12 occurrence row by the causal derivation (`Weak`). Rule 6 can give `Moderate`, which decides whether `Supported within scope` is reachable.

**Fix (no `AGENTS.md` edit needed):**
1. At the top of *Source strength rubric* add: "An occurrence row ([Occurrence parts](#occurrence-parts)) takes its strength from rule 6 there, which is its form of this rubric, in place of the derivation below; the *Concerns* rules and the E3 caps apply to it."
2. Add to the *Strength* bullet: "(for an occurrence row, rule 6 of [Occurrence parts](#occurrence-parts))."
3. Add to the **Start** bullet: "An [occurrence part](#occurrence-parts) starts as its rule 7 sets."
4. In `strength-rater.md`, add *Occurrence parts* rule 6 and *Consistent and Not informative* to the reading list. In step 2 add: "for a pair on an occurrence part, apply rule 6 instead of the derivation".

### F4. An approved review duty was dropped, and the record says it is in the rule text
**Where:**
- Version 2, part C, says: "Independent review checks the citing rule in prose." The merged *Coherence line* section (lines 531-552) has no such sentence.
- The cannot-check paragraph (lines 649-668) does not mention it.
- The implementation record, line 52, says it is "Stated in the rule text and left to independent review: ... the citing rule for the coherence line in prose". This is false.
- Line 62 repeats "prose is for review".

This is the review half of the O5 guard, and the difference is not among the nine listed. The banned words also apply to "text that cites it", but only the line itself is checked.

The same paragraph omits two other unchecked rules:
- rule 9, "A paragraph that cites an occurrence verdict also gives the verdicts of the card's causal parts" (my input `The COD-1 occurrence part is Provisional support.` passes);
- rule 7's choice of start (an undefined denominator started at `Moderate` is not detected).

**Fix:**
- After the citing example add: "The validator checks the line itself. Independent review checks text that cites it, for the banned words and this citing rule."
- Add to the cannot-check list: "the banned words and the citing rule in prose that cites a coherence line; the 'consistent with' wording; that a paragraph citing an occurrence verdict gives the causal parts' verdicts; that the start follows rule 7".
- The record's line 52 is then true.

## Item-by-item checks

**1. Against version 2.** All its rules are present except the sentence in F4. Substantive differences the record does not list:
- (a) the dropped review sentence (F4);
- (b) rule 6 adds "and E6 rates the strength twice, blind" (consistent with E6);
- (c) rule 5 says "Only `neighbour` and the measurement rivals", where version 2 said only measurement rivals (matches O6);
- (d) rule 10 adds "names no hypothesis ID" (see N2);
- (e) `rating_compare.py` also ranks `Consistent` over `Supports` and `Contradicts` over `Weakens` (cautious).

Listed differences 1-9 are as described. "None loosens a guard" is slightly generous for difference 1: prose before the matrix can now discuss the occurrence part ahead of the disclaimer. I do not treat that as material. None of (b)-(e) loosens a guard.

**2. O1-O9.** Each is answered in the rule text as the record's table says, apart from the review assignment for O5 (F4). Code support for O1 is bypassable (F1) and for O9 is largely ineffective (F2).

**3. Consistency.** See F3 and N2. All 18 new relative links and anchors resolve. The `AGENTS.md` sentence, release-check step 3, *Node output* and *System links* agree with rule 1.

**4. Code and tests.**

| Input | Result |
| --- | --- |
| Only `Consistent` rows labelled `Provisional support` | rejected |
| Old and new values mixed | rejected |
| `Consistent` with reason `—` | rejected |
| Occurrence start `High` | rejected |
| Occurrence `Weak` row, `Moderate`, `Supported within scope` | rejected, except with an override (N3) |
| Occurrence part in the ordinary summary table | rejected |
| Occurrence `triangulated: yes` | rejected |
| Wrong coherence count | rejected |
| One-line causal sentence | rejected |
| System link citing the exact part | rejected |
| Five columns without `derived: yes` | rejected |
| Four-cell contrary row in a five-column table | rejected (assessment missing) |
| Odd reason spacing, `ALT-3,neighbour` | accepted, correctly |
| `ALT-3,` or `Neighbour` | rejected |

Every validator check the text claims has code. Missing tests: the `Triangulation` line on an occurrence part, and the flag with `Consistent` rows. The banned-words branch cannot fire without the exact-line mismatch also firing.

**5. Regression.** The head validator and system-model check gave the same codes and lines as base on the real register and on 200 mutated variants (0 differences). `derive_verdict` is unchanged when `occurrence` is false.

**6. Records.** The work record passes the gate and its fields match the diff; `independent_review` is the expected placeholder. The CHANGELOG and `memory.md` entries are true (66 lines; premise 13, mechanism 23, remedy 13 rows). The test counts (34, 5, 337/298) are right. The one false statement is in the implementation record (F4).

## Non-material points
- **N1.** The record should list differences (b)-(e) above.
- **N2.** `templates.md:247` heads the table `Occurrence, not cause — <cluster or card>`, but rule 10 says the heading names no hypothesis ID. The validator accepts `Occurrence, not cause — COD-1`. Change the placeholder to `<cluster> (<nodes>)`.
- **N3.** A `Verdict override` lets an occurrence part with only a `Weak` row read `Supported within scope`, and it passes. Either say "except a recorded maintainer override" in rule 8 and the checks paragraph, or reject that override.
- **N4.** `rating_compare.py --direction` ignores `Reason`, so `neighbour, ALT-3` against `neighbour` counts as agreement; the new test relies on this. Before the pilot, report reason and code differences. A rule for them (for example, the union of blocking reasons until resolved) needs the maintainer.
- **N5.** The pre-registration template has no fields for an occurrence part (sibling measures, comparison period, AI-use indicator, measurement rivals), although AC-3 names pre-registration fields. Filing a record file after the numbers were seen avoids the `risk of bias` rule. The HUM-3 pilot should say `retrospective`, since the P-2026-12 figures are already known.
- **N6.** For occurrence rows, "finds no change" is `Weakens`, but an imprecise null is `Not informative`. Say which wins. Version 2 has the same ambiguity.
- **N7.** The approved word list misses "causes", "owing to" and "attributable to". Adding words is for the maintainer to decide.
- **N8.** `Reason` accepts any ID with a card, including the hypothesis's own (`COD-1`) and a non-existent suffix (`ALT-3z`).

## Limits
- I did not check source originals, briefs or existing row labels, none of which changed.
- I did not check the times or wording of the maintainer's decisions.
- The reviewer and author are both Claude-family. This review is not a model-diversity check, and no verdict changes here.
- A repeat review can be limited to F1-F4 and what their fixes touch.

**Outcome: Corrections required.**
