+++
source_ids = ["D-2026-05", "D-2026-06", "D-2026-07"]
evidence_review = "Reviewed brief"
integration_audit = "Verified"
last_verified = "2026-10-21"
independent_review = "Confirmed"
current_use = ["TERMINOLOGY_AND_ATTRIBUTION.md", "README.md", "REFERENCES.md"]
+++

# Project provenance: documentary continuity and creation boundary

## Current review — 2026-10-21

Source IDs D-2026-05/06/07; primary Flow B integration completion. The records
document the project's author and published formulation. They are not independent
empirical validation or a complete reconstruction of intellectual history.
The previous review body and outcome are preserved in the historical section.

## Current source-access ledger

| ID | Exact URL / record | Current result and exact locator | What is not established |
| --- | --- | --- | --- |
| D-2026-05 | https://dou.ua/forums/topic/57244/ | Readable article by Vitalii Oborskyi bearing January 5, 15:30; historical record dates it 2026-01-05. Current article discusses generation/verification and delivery constraints. Author comment anchors display 08.01.2026 10:08, 10:33 and 17:29. | Unchanged text since publication, independent validation of its numerical/causal assertions, phrase coinage or all prior influences |
| D-2026-06 | https://api.github.com/repos/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis | Fresh REST response: `created_at = 2026-02-06T17:16:44Z`; `private = false`, `visibility = public` at this inspection | Public visibility at creation or on any other historical date; a release date; earliest private development |
| D-2026-07 | https://dou.ua/forums/topic/57846/ | Readable article by Vitalii Oborskyi bearing February 10, 08:40; historical record dates it 2026-02-10. Opening refers to January work and reader discussion; current concluding repository invitation links the GitHub report. | When the link was inserted, the repository's historical public opening, independently observed causation or every development influence |

Dates and the GitHub timestamp are the only quantitative provenance claims here.
The displayed DOU header times have no asserted timezone conversion. The GitHub
timestamp is explicitly UTC. No date difference is used as a priority measure.

## Documentary findings and interpretation

The current January-dated text contains a precursor to the project's
generation/verification argument. The inspected January 8 author comments
distinguish local acceleration from delivery-system outcomes (10:08), discuss
Value Stream and Review Cycle Time (10:33), and describe participation in public
discussion without guaranteed influence (17:29). These are records of what the
author argued; their empirical claims are not revalidated or reused by this audit.

The February opening reports that work on the precursor and discussion led to
further investigation. **This is an author-reported continuity account.**
The currently visible link establishes a present publication-to-repository
connection. It does not independently date the link's insertion.

GitHub independently records repository-object creation, not historical
public visibility. The creation date falls between the recorded article dates,
but the combined records do not establish that the repository was public on
February 6 or February 10. No inspected contemporaneous archive establishes
the public-opening time in this bounded review.

The reader-facing provenance note therefore says **repository object created**.
The optional `date-released` in `CITATION.cff` was removed rather than treating
creation metadata as release evidence. Citation title, author, organization,
repository URL, license and living-repository version remain unchanged.

## Scope, limits and conflicts

These are first-party documentary records, with no experimental population,
treatment, comparator or delivery-effect estimate. DOU hosts the author's work;
hosting is not independent validation. Articles/comments have direct authorship
interest and mutable current contents. GitHub metadata is authoritative for
the reported creation field, but its current visibility field is not a history.

The record supports dated author attribution and reported continuity. It does
not establish exclusive originality, a complete lineage, independent development,
influence on other authors, copying, legal priority, or empirical truth of the
delivery-system mechanism. External article titles are preserved exactly.

## Source strength

- Source kind: grey or vendor literature. "These are first-party documentary
  records, with no experimental population, treatment, comparator or
  delivery-effect estimate" (Scope, limits and conflicts). The brief covers
  three records, D-2026-05, D-2026-06 and D-2026-07; items are marked per
  record where they differ.
- Design (studies): Not applicable. No research design; see the
  grey-literature items.
- Selection: Not applicable (grey literature; see "method stated" below).
- Confounding: Not applicable (grey literature; see "method stated" below).
- Measurement validity: Not applicable (grey literature; see "method stated"
  below).
- Precision and reported uncertainty: Not applicable (grey literature; see
  "method stated" below).
- Conflict of interest: Not applicable (grey literature; see "objectivity"
  below).
- Transparency of data, method or code: Not applicable (grey literature; see
  "cites own sources" below).
- Grey literature only:
  - Producer authority and track record: No concern for the facts used, for
    each record. D-2026-05 and D-2026-07 are articles by Vitalii Oborskyi on
    DOU, first-hand for what the author wrote and for the dates DOU
    displays; "DOU hosts the author's work; hosting is not independent
    validation". D-2026-06 is GitHub REST metadata, "authoritative for the
    reported creation field" (Current source-access ledger; Scope, limits
    and conflicts).
  - Method stated: Not applicable for the facts used, for each record:
    authorship, wording, displayed dates and the creation timestamp. The
    articles' empirical claims "are not revalidated or reused by this audit"
    (Documentary findings and interpretation).
  - Objectivity and conflict of interest: D-2026-05 and D-2026-07: Minor
    concern. The project creator wrote them, and "Articles/comments have
    direct authorship interest" (Scope, limits and conflicts); the
    continuity account is "an author-reported continuity account"
    (Documentary findings and interpretation). A funding or conflict
    statement: not stated in the brief; originals not opened on 2026-12-20.
    Product: none recorded in the brief; judgment: the authorship interest
    bears directly on the continuity account the repository uses, which the
    brief keeps labelled as author-reported, but no vendor or sponsor
    selling tools of a kind is shown, so the rule gives `Minor concern`.
    D-2026-06: Minor concern. A platform-generated field, not authored by
    the project; a funding or conflict statement is not stated in the brief.
  - Date and currency: Minor concern for each record. D-2026-05 and
    D-2026-07: displayed DOU header times with no asserted timezone,
    "mutable current contents", and neither unchanged text since
    publication nor the time a link was inserted is established; no
    contemporaneous archive was inspected (Current source-access ledger;
    Documentary findings and interpretation; Scope, limits and conflicts).
    D-2026-06: `created_at` is a fixed UTC timestamp, but "its current
    visibility field is not a history" (Scope, limits and conflicts).
  - Cites own sources: Not applicable for the facts used, for each record.
    First-party and platform records of their own authorship, dates and
    creation need no source for those facts.
- Design class and number of major concerns (strength itself is derived per
  hypothesis, with fit, beside each matrix row): grey or vendor literature,
  first-party documentary records with no stated method; D-2026-05: no
  major concerns; D-2026-06: no major concerns; D-2026-07: no major
  concerns.

## Repository integration audit

- Owner: Sol; primary Flow B, affected-source integration audit.
- Every material occurrence, numeric/date boundary and placement is in the
  [issue #62 occurrence trace](../../governance/reviews/issue-62-2026-10-21-provenance-audit.md).
- Current use: `TERMINOLOGY_AND_ATTRIBUTION.md`, `README.md`,
  `REFERENCES.md`; registry/index and the removed citation date assessed.
- Corrected: public-object/creation conflation, an overstrong chronology arrow,
  unsupported citation release date and insufficiently attributed development
  account. Older observations are preserved below, explicitly superseded.
- Report finding, confidence maps and operational controls: no change.
- **Protocol outcome: No protocol change.**
- Evidence review **Reviewed brief**; integration **Verified**, date
  **2026-10-21**, for the bounded current documentary records after accepted
  correction merge3b8b7f1 and exact-main checks. No frozen article text, empirical
  truth, link-insertion or historical public-opening date is certified. The
  [final verification record](../../governance/reviews/issue-62-2026-10-21-final-verification.md)
  records eligibility and the separate final-state review/publication gates.

## Independent review

Actual first review returned **Corrections required** at1a2bfb7. R62-01/02 were
implemented and independently **Confirmed** atbf8df0f/treeb02dcfbe. The owning
[dated audit](../../governance/reviews/issue-62-2026-10-21-provenance-audit.md)
preserves materials, outcomes, exact refs and corrections. This outcome confirms
the bounded current integration/disposition; it does not verify missing originals
or infer final source state before accepted merge and exact-main checks.

## Historical review preserved — 2026-08-31 record

The following previous brief body is preserved verbatim. Its former public-
repository wording and chronology are superseded by the explicit creation/
visibility and current-content limits above. They are not current assertions.

<details>
<summary>Earlier project provenance review and observations</summary>

# Project provenance: precursor article, repository creation, and Subprime Code publication

## Review scope

This brief records three public documentary records used only to establish the provenance of this project's own inspectable work: a January 2026 precursor article and preserved discussion thread, the GitHub repository creation timestamp, and the February 2026 Subprime Code publication by Vitalii Oborskyi.

These records document the development path of the project's delivery-system synthesis. They do **not** establish coinage of the phrase **Subprime Code Crisis**, independent validation of the thesis, or priority over every related idea.

## Sources reviewed

### D-2026-05 — January DOU precursor article and discussion thread

- **Author:** Vitalii Oborskyi
- **Title:** *Ілюзія економії: чому заміна розробників на AI — це шлях до технічного дефолту*
- **Publisher / host:** DOU
- **Published:** 2026-01-05 15:30, as displayed by DOU
- **Discussion record:** preserved dated comments on the same DOU page, including author comments from 2026-01-08
- **Canonical public page:** https://dou.ua/forums/topic/57244/
- **Publication status:** dated public practitioner/research article and preserved discussion thread authored in part by the project creator; not an independent validation source.

### D-2026-06 — GitHub repository metadata

- **Record:** GitHub REST repository metadata for `UncertaintyArchitectureGroup/The-Subprime-Code-Crisis`
- **Repository owner:** Uncertainty Architecture Group
- **Repository:** `The-Subprime-Code-Crisis`
- **Documented creation timestamp:** `2026-02-06T17:16:44Z`
- **Canonical public record:** https://api.github.com/repos/UncertaintyArchitectureGroup/The-Subprime-Code-Crisis
- **Publication status:** platform metadata for the public repository; establishes the repository object's creation timestamp, not the date on which every underlying idea was first developed.

### D-2026-07 — February DOU Subprime Code publication

- **Author:** Vitalii Oborskyi
- **Title:** *Субпрайм-криза коду: чому AI-асистенти роблять нас повільнішими — і дані це доводять*
- **Publisher / host:** DOU
- **Published:** 2026-02-10 08:40, as displayed by DOU
- **Canonical public page:** https://dou.ua/forums/topic/57846/
- **Publication status:** dated public practitioner/research article authored by the project creator; not an independent validation source.

## Documentary purpose

The sources answer a narrow provenance question: **what public record exists for the development of this project's own delivery-system formulation, and by what dates?**

They are not used as evidence that the Subprime Code Crisis mechanism is empirically true. Empirical and theoretical support for the report remains governed by the other sources in the Evidence Library.

## Documented facts

### 1. The core delivery-system mechanism predates the repository

The 2026-01-05 DOU article already contains, before this repository existed, several ideas that later became central to the repository:

1. AI makes syntax generation unusually cheap while architecture, dependency management, business-logic fit, verification, and maintenance remain costly.
2. Faster generation can increase technical-debt accumulation rather than delivery value.
3. Code-generation capacity and human reading/review capacity become asymmetric.
4. Senior engineers can become overloaded by generated output requiring validation and debugging.
5. Individual output can rise while team delivery speed falls because review becomes a bottleneck.
6. Local activity or perceived productivity should not be equated with Value Stream acceleration.

The January article therefore provides a public precursor formulation of the repository's later delivery-system argument. It does not use the later project title **The Subprime Code Crisis**.

### 2. The January discussion is part of the documented development path

DOU preserves dated author comments under the January article. Representative public author comments include:

- **2026-01-08 10:08:** distinguishes a large individual-level AI boost from industry-level delivery outcomes and discusses increased code generation, churn, and downstream organizational consequences.
- **2026-01-08 10:33:** argues that generating and filtering substantially more code for the same result is not equivalent to productivity improvement because the **Value Stream** may not accelerate; the same comment points to increasing **Review Cycle Time** as a downstream constraint.
- **2026-01-08 17:29:** describes the article and discussion as an attempt to improve the profession's information hygiene by challenging the assumption that organizations can simply remove people and replace them with bots, while explicitly framing the work as contribution to a broader public discourse rather than guaranteed industry influence.

These timestamps and summaries are documentary anchors for the discussion record; they do not imply that every later mechanism was fully specified in those comments.

The later 2026-02-10 article explicitly states that both work on the earlier article and discussions with readers caused the author to examine the available evidence more closely, and describes the new article as a logical continuation of that work.

This establishes a documented author-reported development relationship from the precursor article and its discussion to the later Subprime Code synthesis. It does not reconstruct every influence or establish that every later formulation was present in every January comment.

### 3. The public repository existed before the February DOU publication

GitHub's repository metadata records `created_at = 2026-02-06T17:16:44Z` for `UncertaintyArchitectureGroup/The-Subprime-Code-Crisis`.

The DOU Subprime Code article was published on 2026-02-10. The public chronology is therefore:

```text
2026-01-05  DOU precursor article
      ↓
January 2026 DOU discussion and refinement
      ↓
2026-02-06  public GitHub repository created
      ↓
2026-02-10  DOU Subprime Code article published
```

The GitHub timestamp establishes repository-object creation, not when private drafting or every component idea first existed.

### 4. The February article connects the formulation to the repository

The 2026-02-10 article publicly documents the mature Subprime Code formulation. It:

- frames the problem as a system-level delivery problem rather than merely code-generation quality;
- distinguishes subjective/local coding speed from end-to-end delivery outcomes;
- identifies review as a downstream bottleneck under increased AI-generated change volume;
- describes a mismatch between generation volume and verification capacity;
- presents deferred review, rework, maintainability, and operating cost as the mechanism behind the crisis framing; and
- explicitly identifies the article as an adaptation of the first chapters of the open GitHub report *The Subprime Code Crisis*.

The article therefore provides a dated externally hosted record linking **Vitalii Oborskyi** to *The Subprime Code Crisis* and to the GitHub repository under the **Uncertainty Architecture Group** namespace.

## Formulation fingerprint

For provenance purposes, the public January-to-February development path can be summarized as the following project-authored systems formulation:

```text
lower cost / higher speed of code generation
        ↓
more upstream change volume
        ↓
review and verification capacity does not automatically scale
        ↓
bottleneck migration toward review / debugging / downstream delivery work
        ↓
local coding productivity can diverge from end-to-end delivery throughput
        ↓
deferred rework, maintainability, and operating cost accumulates
```

The January article documents substantial elements of this chain before the repository existed; the February article states the developed synthesis explicitly and ties it to the GitHub report.

This is **repository interpretation / systems formulation** documented by dated public records. The records establish public articulation and provenance, not universal causal validity.

## Repository interpretation

Together, the records support the following bounded provenance statement:

> The repository's attributable delivery-system synthesis has an inspectable public precursor in Vitalii Oborskyi's 2026-01-05 DOU article and ensuing discussion, followed by creation of the public GitHub repository on 2026-02-06 and explicit publication of the Subprime Code synthesis on DOU on 2026-02-10.

This is deliberately different from a claim of phrase ownership. Earlier third-party uses of **Subprime Code** and **The Subprime Code Crisis** remain visible in the separate [terminology-provenance record](terminology-provenance.md). Phrase provenance and analytical provenance are different questions.

## What these sources do not establish

These sources do **not** establish:

- that Vitalii Oborskyi coined **Subprime Code**, **Subprime Code Crisis**, or **The Subprime Code Crisis**;
- that the repository was the first public work to compare AI-generated code with subprime finance or technical debt;
- that no earlier private, deleted, unindexed, or differently worded delivery-system analysis existed;
- that the repository influenced any third-party author or that later overlapping formulations were derived from this project;
- that similarity proves copying or appropriation;
- that a GitHub creation date is the first date on which the underlying ideas existed;
- that DOU independently validated the articles' analytical or empirical claims merely by hosting them;
- that the complete systems mechanism is a directly measured causal chain; or
- trademark ownership or legal priority in a product or service name.

The separate [terminology-provenance brief](terminology-provenance.md) records located third-party terminology uses and their source-specific limitations without turning co-occurrence into evidence of influence.

## Limitations and conflicts

- D-2026-05 and D-2026-07 are authored by the project creator and therefore have a direct authorship interest. They are strong timestamped provenance records but not independent validation.
- The statement that January discussion contributed to the later work is supported by the February article's retrospective author account. It should be treated as documented author provenance, not independently observed intellectual history.
- DOU publication metadata and comment timestamps are platform records and may be reformatted or migrated; the currently inspected pages are the operative public surfaces.
- D-2026-06 establishes repository-object creation, not private intellectual development or first publication of every component idea.
- Search indexes and platform records are not complete historical archives.

## Claim-to-source trace

| Repository statement | Source | Relationship | Boundary |
| --- | --- | --- | --- |
| The delivery-system mechanism had a public precursor before the repository | D-2026-05 | Documentary provenance | Establishes January wording and argument, not phrase coinage |
| Reader discussion contributed to the follow-up investigation | D-2026-07, with the dated DOU comment record in D-2026-05 | Documentary author account | Does not reconstruct every influence |
| Public repository object existed by 2026-02-06T17:16:44Z | D-2026-06 | Platform documentary record | Creation timestamp only |
| Oborskyi publicly documented the explicit Subprime Code formulation by 2026-02-10 | D-2026-07 | Documentary provenance | Public formulation, not independent validation |
| The February publication explicitly links the synthesis to the GitHub report | D-2026-07 | Documentary attribution | Establishes the publication-to-repository relationship only |

## Repository locations using the sources

- `TERMINOLOGY_AND_ATTRIBUTION.md` — project-analysis provenance and chronology boundary.
- `README.md` — concise reader-facing provenance record adjacent to citation guidance.
- `REFERENCES.md` — human-readable documentary bibliography.

No report chapter or operational protocol currently relies on these sources for empirical support.

## Repository integration audit

- **Integration status:** In progress
- **Repository search completed:** Yes — searched author identity, project title, repository creation date, DOU precursor wording, and provenance references.
- **Report mentions checked:** Yes — no report claim requires D-2026-05, D-2026-06, or D-2026-07 as empirical support; no report change proposed.
- **Numeric claims checked:** Yes — only publication dates and the GitHub creation timestamp are introduced by these documentary records.
- **README claims and diagrams checked:** Yes — planned use is limited to provenance/citation guidance; Key Takeaways, Claim confidence map, Evidence Map logic, and Crisis Map semantics remain unchanged.
- **Protocol outcome:** No protocol change.
- **Corrections made:** Added dated discussion anchors; clarified D-2026-05 source identity; replaced named third-party co-occurrence with a generic influence boundary; tightened documentary wording; separated analytical provenance from phrase origin and independent validation.
- **Current-use locations confirmed:** `TERMINOLOGY_AND_ATTRIBUTION.md`, `README.md`, `REFERENCES.md`.
- **Verification date:** —

## Independent review

- **Primary agent or reviewer:** ChatGPT
- **Independent reviewer:** unavailable
- **Flow reviewed:** Flow A — Add source
- **Materials independently checked:** unavailable
- **Outcome:** Review unavailable
- **Discrepancies found:** no independent assessment
- **Corrections completed:** primary review corrections above
- **Human decision required:** maintainer review and merge decision; no `Verified` status may be claimed without independent confirmation.
- **Review date:** 2026-08-31

</details>
