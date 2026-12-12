# Independent Review Package 001

**Date:** 2026-12-12  
**Status:** Prepared for future external review; no reviewer has accepted or supplied a report.

## 1. Purpose

This document prepares a bounded review request for independent specialists. It does not represent that any person has been contacted, has agreed to review or endorses SOMNIA.

## 2. Review scope

Reviewers should assess the research question and evidence, not validate a predetermined product direction.

Candidate research question:

> Can a standards-first, simulation-specific conformance process detect when a checkpoint package is incomplete, inconsistent, incompatible or not actually restorable, while preserving experiment branch lineage across heterogeneous runtime participants?

The question is a hypothesis. Reviewers should be encouraged to reject it if prior art or technical constraints make it untenable.

## 3. Dossier manifest

Provide reviewers with a version-frozen dossier containing:
1. FINAL-M1-RESEARCH-ASSESSMENT-001.md
2. NOVELTY-FEASIBILITY-ASSESSMENT-001.md
3. NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md
4. FORMAL-SEMANTICS-001.md
5. FORMAL-REQUIREMENTS-AND-CONFORMANCE-CRITERIA-001.md
6. DEVS-FULL-REVIEW-001.md and DEVS addenda
7. FMI-3.0.2-STATE-COMPATIBILITY-REVIEW.md
8. HLA, RTI, distributed snapshot and FMI/HLA interoperability reviews
9. SSP, RO-Crate, WRROC and CWLProv reviews
10. EVIDENCE_REGISTER.md and bibliography.md
11. CHECKPOINT-EXPERIMENT-AND-FAILURE-MATRIX-002.md
12. CHECKPOINT-BENCHMARK-RESULTS-001.md
13. BENCHMARK-ANALYSIS-PLAN-002.md
14. PATENT-LANDSCAPE-SCREEN-002.md (public screen only; explicitly not legal advice)
15. REMAINING-RESEARCH-ACCESS-GATES-001.md
16. This package and the response log below.

The final dossier must state exact Git commit and file hashes/version set supplied to each reviewer.

## 4. Reviewer disciplines and questions

### A. DEVS/discrete-event simulation
- Are foundational formalism interpretations accurate?
- Does candidate layer duplicate DEVS/P-DEVS or simulator APIs?
- Are event ordering, confluence, time advance and hierarchical coupling handled without semantic distortion?
- What prior art or variants are missing?

### B. Distributed systems and checkpoint recovery
- Is proposed global checkpoint definition sufficient?
- Are in-flight messages, consistent cuts, failure atomicity and rollback boundaries correctly distinguished?
- Are test oracles valid?
- Is candidate problem already solved by established distributed snapshot/checkpoint systems?

### C. FMI/Modelica/HLA implementation
- Are FMI FMU state and importer/master state boundaries correctly described?
- Are HLA save/restore claims edition- and RTI-specific?
- Are FOM, federate build and runtime compatibility dimensions adequately treated?
- What real implementation pair would falsify the proposed gap?

### D. Provenance and scientific workflow
- Can RO-Crate, WRROC, CWLProv and PROV represent required entities and lineage?
- Which properties are provenance-only versus restore-validity properties?
- Is a new profile or vocabulary unnecessary?
- Are package validation and restore validation properly separated?

### E. Research methods
- Are search strategy and screening criteria adequate?
- Are claims proportionate to access depth?
- Are benchmarks fair and sufficiently powered?
- What negative results are missing?

## 5. Independence and conflicts

Before review, record:
- current/recent employment and funding relevant to simulation vendors or standards;
- standards committee roles;
- commercial products or patents in the field;
- prior collaboration with project contributors;
- any other actual or perceived conflict.

The project must not select only reviewers expected to agree. Disagreement and rejection are valid outcomes.

## 6. Review report template

| Field | Entry |
|---|---|
| Reviewer name | |
| Role/institution | |
| Qualifications/publications | |
| Relevant standards/implementation experience | |
| Conflict statement | |
| Materials version / Git commit | |
| Review date | |
| Scope accepted | |
| Major findings | |
| Missing prior art | |
| Technical errors | |
| Methodological concerns | |
| Required experiments | |
| Recommendation | GO / CONDITIONAL GO / REDESIGN / NO-GO |
| Limitations of review | |
| Attribution permission | |

## 7. Author response and disposition

| Comment ID | Reviewer comment | Severity | Response/evidence | Change made | File/commit | Accepted/rejected/deferred and rationale |
|---|---|---|---|---|---|---|
| REV-COMMENT-TBD-001 | | | | | | |

Do not silently discard critical comments. If project disagrees, preserve comment and provide a reasoned response.

## 8. Current status

- No reviewer has been contacted or engaged in this review cycle.
- No conflict check has been completed.
- No written independent technical review exists.
- No patent counsel opinion exists.
- This document is a prepared review instrument only.
