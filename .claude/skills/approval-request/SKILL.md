---
name: approval-request
description: How to write a request for the maintainer's approval that can be decided without opening GitHub - what needs approval, why it needs them, the context, the effect of each option on results and artifacts, and who has checked it.
source: original for this repository; written from the maintainer's request of 2026-12-28 and the human approval gate in AGENTS.md
adapted: false
---

# Approval request

`AGENTS.md` (*Human approval and substantive-change gate*) says what a proposal must present. This skill says how to put it so that the maintainer can decide from the text alone. It adds no approval and removes none. The hard rules of the role file `.claude/agents/review-preparer.md` apply also when a session follows this skill without the role.

## Before you write
- **What is asked?** Usually a decision. When a design or draft is shown for comments, part 1 says what to look at and which kind of answer helps, and part 6 lists the open choices in it.
- **Is a decision needed at all?** Routine corrections, reviews and checks inside an approved scope are not asked again. If the answer cannot change what happens next, return `Not ready: no decision needed`.
- **Is it one decision?** Independent choices become separate requests. A few small items of one kind (three wording repairs of one rule) may share a request when each can be answered on its own.
- **Has a second model read it?** Find the last review record and the version it read. Compare it with what the maintainer would approve: the current head of a PR, or the final wording of a text. A text changed after its last reading is unread.
- **What is in scope?** The scope of a request is what the decision can move: the passages, rows, verdicts and files it changes, and the briefs those rows rest on. List it first; the reading minimum follows from it.

## The parts, in this order

Open with a summary of two or three sentences: what to approve, what it changes in the study, and what you recommend.

| Part | Answers | Must contain |
| --- | --- | --- |
| 1. What needs approval | What exactly do I say yes to? | One sentence with the action. Then the object in plain words: what the text or value says now and what it would say, or what the PR changes. Exact old and new wording goes in full at the end of the request |
| 2. Why it needs you | Why can the agents not settle this? | The kind of choice (a rule, a judgment, a risk, a merge), what raised it, what waits for the answer, and what happens if there is none |
| 3. Context | Where in the study are we? | Two to four sentences: the question being studied, the step, what was decided before. An example from the study's own material when the choice is abstract |
| 4. Effect on the results | What changes in what the study says? | For each option: which hypotheses, verdicts, certainty, numbers or report statements move, from what to what. "No verdict changes" only with how that was checked |
| 5. Effect on the artifacts | What gets changed or redone? | For each option: which cards, matrices, rules or chapters change, what has to be repeated, and whether it can be undone |
| 6. Options and recommendation | What would you do, and what does it cost? | Two to four options, with keeping the present state among them when it is possible; the main gain and the main cost of each; the recommended one and the reason |
| 7. What was checked | Can I trust this? | Which model wrote it, whether the author's own session wrote this request, which other model read it and up to which version, what the review found, and what nobody has checked |

Parts 4 to 6 may be one table with a row per option when they would repeat each other. Parts 4 and 5 are the ones most often missing. "It improves consistency" is not an effect. "Two readers can now label the same row differently, and 13 rows are about to be labelled" is one.

## Wording
- Write in the language the maintainer uses in the conversation. Quote rule text in the original and give its meaning beside it. Repository records stay in English.
- Explain every ID, rule number, code and term at first use, in the same sentence: "HUM-3, the hypothesis that people take in less than AI produces". A sentence that only makes sense after opening a link is rewritten.
- Give the meaning first and the link after it. Links are evidence, not explanation.
- Keep facts, the author's judgment and open doubt apart, each named as such. An effect you worked out yourself and nobody has checked is marked so in the text, not only in the source list.

## Length and where it goes
Aim at 450 words or fewer, without the exact wording at the end. Leave out details that would not change the answer; they belong in the source list. A point against the recommended option always stays, even past the limit.

The request goes wherever the maintainer answers: a decision card, a message or an issue comment. If the place is short, it carries parts 1, 2, 4 and the options in full sentences and the rest follows in the linked text. Never shorten by dropping the effect on the results. If even those do not fit, use a longer place, not a thinner request.

## Check before returning it
Read the request as someone who saw nothing else today. They must be able to say what they approve, why it is theirs to decide, what changes in the study under each option, and what happens if they do nothing. If any answer needs another file, the request is not finished.
