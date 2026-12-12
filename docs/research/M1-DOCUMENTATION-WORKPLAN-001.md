# M1 Documentation Workplan 001

**Date:** 2026-12-12  
**Status:** Active planning and evidence-control document  
**Scope:** Documentation and research administration only. No product, runtime, adapter, language or prototype implementation is authorized.

## 1. Purpose

This workplan converts outstanding M1 requirements into auditable work packages, acceptance evidence, dependencies and closure rules. It is a planning/control document, not evidence that an external dependency has been satisfied.

## 2. Current baseline

The repository records:
- Prior-art and feasibility synthesis; no broad new-category or general-purpose runtime claim is supported.
- Candidate formal semantics for artifacts, executions, snapshots, branches, replay, provenance and composition.
- Accessible reviews of DEVS, FMI, HLA, SSP, RO-Crate, WRROC, CWLProv, causal/probabilistic systems, simulation platforms and reproducible-build systems.
- Public patent screening, explicitly non-exhaustive and not a legal opinion.
- Two simulation frameworks passed runtime-native checkpoint/restore and branch-isolation experiments in hosted CI.
- Two 30-trial-per-runtime exploratory benchmark runs are recorded.
- No authenticated database exports, full licensed IEEE 2025 text audit, exhaustive patent opinion or independent written technical review is recorded.

See CURRENT_STATE.md, PROGRESS_LOG.md, RESEARCH-EXECUTION-UPDATE-004.md and CHECKPOINT-BENCHMARK-RESULTS-001.md for underlying evidence and limits.

## 3. Work packages and acceptance evidence

### WP-M1-01 — Systematic academic search
**Status:** Blocked on authenticated database access and exports.

Internal documentation work:
- Freeze research questions and concept blocks.
- Maintain database-specific query versions and syntax notes.
- Finalize inclusion/exclusion rules and screening decision codes.
- Define deduplication fields and conflict-resolution rules.
- Prepare extraction schema, quality appraisal fields and PRISMA accounting rules.
- Maintain an access/coverage register so absent subscriptions are not confused with zero results.

External evidence required:
- Authenticated Scopus, Web of Science, IEEE Xplore and ACM DL search execution.
- Original exports and search-history records, including query, date, filters and result counts.
- Full-text screening decisions and lawful full texts.

Acceptance:
- Each database has a dated reproducible search record and preserved raw export.
- Deduplication is reproducible from raw records.
- Every full-text exclusion has a reason.
- PRISMA counts reconcile from identification through inclusion.
- Search limitations and unavailable collections are disclosed.

### WP-M1-02 — Foundational DEVS reading
**Status:** Partial; several primary texts remain inaccessible in full.

Internal documentation work:
- Maintain a source-by-source reading ledger with access depth.
- Record formal definitions, assumptions, execution semantics, limitations and antecedents only when directly inspected.
- Prepare comparison matrix for atomic/coupled models, closure under coupling, simulators, confluence, parallelism, hierarchy and interoperability.
- Record citation-chain candidates separately from verified full-text readings.

External evidence required:
- Lawful full text of Zeigler (1976), Zeigler (1984), Zeigler (1987) and complete 2000 second edition.
- Further primary sources selected by citation chaining.

Acceptance:
- Edition and bibliographic identity verified.
- Reading depth and exact page ranges recorded.
- Contents pages, abstracts and citation records are not counted as full readings.
- Synthesis statements trace to page-level source records.

### WP-M1-03 — Standards and implementation audits
**Status:** Partial.

Internal documentation work:
- Use STANDARDS-AUDIT-MATRIX-001.md.
- Maintain separate normative-text, official-guidance, implementation-documentation and observed-test evidence classes.
- Map requirements to runtime responsibilities and candidate conformance assertions.
- Record unresolved clauses rather than inferring meaning.

External evidence required:
- Licensed IEEE 1516-2025 and IEEE 1516.1-2025 normative text.
- Version-specific vendor manuals/support matrices where not publicly available.
- Actual package artifacts and independent implementation access for interoperability observations.

Acceptance:
- Every in-scope normative requirement has exact edition, clause, source location, interpretation, implementation evidence and status.
- Conflicts between standards and implementation behavior are recorded.
- An audit is not marked complete from abstracts, marketing pages or summaries.

### WP-M1-04 — Patent landscape and legal review
**Status:** Partial public screening; professional opinion absent.

Internal documentation work:
- Use PATENT-SEARCH-AND-CLAIM-CHART-WORKBOOK-001.md.
- Maintain query, classification, jurisdiction and family-expansion logs.
- Separate publication-level discovery from verified family membership and current legal status.
- Build neutral feature-to-claim comparison tables without legal conclusions.
- Record search coverage and blind spots.

External evidence required:
- Professional search through relevant national and regional registers and patent databases.
- Official family, priority, assignment, prosecution and legal-status verification.
- Written opinion by qualified counsel/registered agent for relevant jurisdictions and questions.

Acceptance:
- Search date, databases, query logic, classifications and jurisdiction coverage stated.
- Families deduplicated by priority/family identifiers and cross-checked in official registers.
- Claim charts cite claim numbers and exact source locations.
- Counsel opinion identifies assumptions, jurisdiction, date, scope and limitations.
- No internal document is labelled a legal opinion.

### WP-M1-05 — Checkpoint and restore experiments
**Status:** Initial two-runtime functional and branch-isolation results passed; broader matrix outstanding.

Internal documentation work:
- Use CHECKPOINT-EXPERIMENT-AND-FAILURE-MATRIX-002.md.
- Define system boundary, participant state ownership, checkpoint boundary and expected failure behavior.
- Record capabilities as declared, observed, unsupported or not tested.
- Distinguish same-runtime restore from cross-runtime portability and global distributed consistency.
- Define evidence bundles and failure-report format before running tests.

External/technical resources required:
- FMI 3 FMUs and importer/master capable of state capture.
- HLA federation/RTI environment with documented save/restore support.
- Coordinated heterogeneous federation/co-simulation setup.
- Cross-platform and cross-version environments.

Acceptance:
- Each test has reproducible setup, declared hypothesis, oracle, raw log and result.
- Negative tests demonstrate explicit rejection or documented downgrade; silent acceptance is failure.
- Distributed tests prove a consistent cut, not merely simultaneous local saves.
- Failed and unsupported cases are preserved.

### WP-M1-06 — Comparative benchmarks
**Status:** Two exploratory 30-trial-per-runtime CI executions completed; controlled and strong-baseline comparisons outstanding.

Internal documentation work:
- Use BENCHMARK-ANALYSIS-PLAN-002.md.
- Predefine estimands, workloads, warm-up, repetitions, environment controls and exclusion rules.
- Separate functional correctness from performance.
- Define paired analysis and between-runner variability reporting.
- Maintain claims-to-evidence table for every performance statement.

External/technical resources required:
- Controlled hardware or repeatable dedicated runners.
- Strong native simulator/FMI baselines and representative workloads.
- Memory/CPU instrumentation if those metrics are claimed.

Acceptance:
- Raw data, environment manifest, exact source revision and checksums preserved.
- Every exclusion documented.
- Comparisons use matched workloads and competent baselines.
- Variability across hosts/runs is not hidden by pooling.
- Confidence intervals and effect sizes accompany point estimates.

### WP-M1-07 — Independent technical review
**Status:** No written external review obtained.

Internal documentation work:
- Prepare reviewer pack, scoped questions, evidence index and response log.
- Maintain qualification and conflict-check fields.
- Define review independence and permitted attribution.
- Prepare author response and disposition templates.

External evidence required:
- Reviewer acceptance, conflict disclosure, actual review of a frozen dossier and attributable written assessment.
- Separate patent counsel engagement and written legal opinion.

Acceptance:
- Reviewer identity, qualifications, review date, document version and conflict statement recorded.
- Original comments and project responses retained.
- No automated or internal assessment represented as independent.

### WP-M1-08 — Formal requirements and conformance model
**Status:** Candidate semantics drafted; requirements not yet validated.

Internal documentation work:
- Use FORMAL-REQUIREMENTS-AND-CONFORMANCE-CRITERIA-001.md.
- Assign stable requirement IDs.
- Define preconditions, observable outcomes, assurance levels and failure states.
- Map every requirement to evidence method and known prior-art source.
- Mark undecidable/general semantic claims out of scope.

Acceptance:
- Each normative candidate requirement is testable or explicitly classified as a non-testable research principle.
- Every requirement has rationale, evidence class, validation method and limitation.
- No proof is claimed until proof artifacts exist and are reviewed.

### WP-M1-09 — Novelty and feasibility decision
**Status:** Provisional no-go on broad claims; narrow standards-first conformance hypothesis unproven.

Internal documentation work:
- Use NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md.
- Evaluate each claim separately.
- Distinguish known prior art, apparent gap, unsearched area and legal question.
- Define explicit falsifiers and no-go conditions.
- Maintain decision record with evidence cut-off date.

Acceptance:
- No novelty claim exceeds evidence coverage.
- Strongest competing standards and implementations are considered.
- A no-go outcome is recorded as a valid M1 result if no distinct contribution survives.

### WP-M1-10 — Governance, licensing and publication readiness
**Status:** Open; no final legal or governance decision.

Internal documentation work:
- Prepare dependency/license inventory template.
- Separate code licensing, documentation licensing, trademark, contributor rights, patent policy and governance.
- Prepare publication claims/evidence/limitations matrix.
- Record questions requiring legal or institutional advice.

External evidence required:
- Current dependency license texts and provenance.
- Qualified legal review of ownership, trademark and license compatibility where required.
- Final owner decisions on governance and commercialization.

Acceptance:
- Every distributed dependency and incorporated specification has recorded license/source.
- Open-core boundaries and contribution rules are explicit.
- Publication claims trace to reproducible evidence.
- Legal uncertainty is not resolved by assumption.

## 4. Priority order for documentation-only work

1. Stabilize requirement IDs and evidence taxonomy.
2. Complete formal requirements and conformance criteria.
3. Complete standards audit matrix and unresolved-clause register.
4. Complete checkpoint experiment/failure matrix and benchmark analysis plan.
5. Complete systematic-review screening/extraction protocol.
6. Complete patent search/claim-chart workbook.
7. Complete independent-review package and response templates.
8. Complete novelty claims/evidence matrix.
9. Complete M1 closure decision record and publication claims matrix.

## 5. M1 status vocabulary

- **Not started:** no substantive work recorded.
- **Prepared:** plan, template or protocol exists; execution has not occurred.
- **Researching:** source examination is active.
- **Partial:** some required evidence exists, but acceptance conditions are unmet.
- **Blocked:** necessary external access, resource or professional dependency is unavailable.
- **Tested:** a specific test was executed; scope is stated.
- **Verified:** result is independently reproducible or supported by required evidence.
- **Complete:** all defined acceptance criteria for the work package are met.
- **Deferred/rejected:** explicitly decided, with rationale and consequences.

A document/template can be complete while the research work package it governs remains partial or blocked.

## 6. M1 closure rule

M1 closes only after the final decision dossier reconciles:
- systematic search and source-access limitations;
- foundational DEVS reading;
- normative and implementation audits;
- patent landscape and legal advice status;
- experiment and benchmark evidence;
- independent review;
- formal requirements;
- novelty/feasibility conclusion;
- governance and publication implications.

The gate may conclude GO, CONDITIONAL GO, REDESIGN or NO-GO. M1 is not a commitment to implement. The decision must state which claims are supported, rejected and what evidence would change the result.

## 7. Explicit non-claims

This workplan does not assert authenticated database searches, inaccessible full-text readings, exhaustive patent search, legal opinion, unrun experiments, generalized benchmark results, independent review, proven novelty or implementation authorization.
