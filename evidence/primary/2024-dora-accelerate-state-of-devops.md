+++
source_ids = ["P-2024-02"]
evidence_review = "Brief in progress"
integration_audit = "Not started"
last_verified = "—"
independent_review = "Corrections required"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "REFERENCES.md"]
+++

# DORA 2024: announced AI-adoption estimates; report not yet read

## Current state — 2026-11-29, #153

Registered under Flow A in [#153](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/153)
(R0 candidate C01 from [#145](https://github.com/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis/issues/145)).
**Evidence review stays `Brief in progress`** and **integration audit `Not started`**:
the report itself could not be opened, so its method, sample, model and
uncertainty cannot be reviewed. This brief records only what the first-party
announcement states. The front-matter value `Corrections required` is a schema
placeholder; no independent review has taken place. Completion needs the report
PDF read by another route; see the
[implementation record](../../governance/reviews/issue-153-2026-11-29-implementation.md).

## Citation, version and access

DORA / Google Cloud, *Accelerate State of DevOps Report 2024*. Authors listed by
Google Research: Derek DeBellis, Kevin Storer, Amanda Lewis, Ben Good, Daniella
Villalba, Eric Maxwell, Kim Castillo, Michelle Irvine and Nathen Harvey. The
[DORA errata page](https://dora.dev/research/2024/errata/) (last updated
8 October 2024) lists versions v.2024.1, v.2024.2 and v.2024.3 (latest), with
corrections to figures, medians and wording. Announcement: Nathen Harvey and
Derek DeBellis,
[*Announcing the 2024 DORA report*](https://cloud.google.com/blog/products/devops-sre/announcing-the-2024-dora-report),
Google Cloud Blog, **22 October 2024** (byline and `datePublished`).

**P-2024-02; primary empirical research (survey).** Not peer reviewed.
**Access:** the announcement was retrieved as raw HTML and parsed by script; its
quotes are byte-checked. Every report PDF route tried on 2026-11-29 failed:
`services.google.com` (egress proxy refused; WebFetch client error), the dora.dev
English and Spanish PDFs (WebFetch client error). The errata and Google Research
pages were read through WebFetch. **The report text, including its methods and
the v.2024.3 values, is unread.** R0 had the same gap.

## What the announcement states (byte-checked)

- More than 75% of respondents rely on AI for at least one daily professional
  responsibility; more than one third report moderate to extreme productivity
  increases due to AI; 39% report little to no trust in AI-generated code.
- "A 25% increase in AI adoption is associated with" a 7.5% increase in
  documentation quality, 3.4% in code quality and 3.1% in code review speed.
- "As AI adoption increased, it was accompanied by an estimated decrease in
  delivery throughput by 1.5%, and an estimated reduction in delivery stability
  by 7.2%." (The page has a non-breaking space plus a space after "estimated"; normalized to one space.)
- "Our data suggest that improving the development process does not
  automatically improve software delivery", without basics "like small batch
  sizes and robust testing mechanisms".

## Pending review items

Sample size, fielding period, definition of "AI adoption", estimation model
(the phrase "25% increase" suggests a simulated contrast), intervals, whether the
announced numbers equal those in v.2024.3, sponsors and funding. Until these are
read, no number above may be used as a repository finding.

## Hypothesis cards this source may bear on (AC-2, provisional)

Provisional, from the announcement only; to be confirmed when the report is read.

| Card | Direction | Why |
| --- | --- | --- |
| H0-A | Mixed | Associations: better documentation/code quality and review speed, lower throughput and stability. |
| H0-B | Supports (weak, provisional) | Lower estimated throughput and stability with higher adoption; cross-sectional. |
| REV-1 | Weakens (weak, provisional) | Code review speed associated with an increase, not overload; self-reported. |
| DEP-1 / OPS-1 | Supports (weak, provisional) | Lower stability with adoption. |
| ALT-2 | Context | DORA 2025 ([P-2025-10](2025-dora-ai-assisted-development.md)) reports the throughput sign reversed; same programme, separate samples. |

Same entity and method as P-2025-10: **one independence family**.

## What the source does not establish (so far)

Anything about method or uncertainty; causal effects; generalization beyond the
respondents. The announcement's numbers are not adopted.

## Limitations, conflicts and external validity

Google Cloud research programme; Google sells AI coding tools; the report page
lists sponsors. Survey, self-report, 2024 tools.

## Repository locations using the source

- `REFERENCES.md`: bibliography entry added in #153, marked as not fully reviewed.
- `TERMINOLOGY_AND_ATTRIBUTION.md`: names DORA among organizations located by R0
  (organization-level; the DORA 2025 report also supports that mention). Since
  F-3 (as corrected in correction round 1) the same sentence also names P-2024-02
  as registered with its brief in progress; the path and the `Current use` set
  are unchanged.

## Repository integration audit

- Integration status: **Not started**. Search for uses was run on 2026-11-29 to
  establish `Current use` only (see the implementation record); the audit starts
  after the brief is complete. Last verified: —.
- Protocol outcome: not assessed.

## Independent review

- Not yet requested for this object. Outcome: none (schema placeholder).
