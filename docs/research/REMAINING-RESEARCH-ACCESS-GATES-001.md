# Remaining Research Access Gates and Execution Protocol

**Date:** 2026-12-07  
**Status:** Open items that cannot honestly be marked complete from the sources and access available in this research pass.

## 1. Why this document exists

The repository now contains a final desk-based M1 synthesis. It would be inaccurate to label the complete M1 research gate finished: some remaining tasks require institutional subscriptions, licensed vendor materials, installed runtimes, multi-party review or physical experiments. This document turns those dependencies into executable work packages rather than hiding them as generic “future research.”

## 2. Academic database review

### Required databases
- Scopus
- Web of Science Core Collection
- ACM Digital Library
- IEEE Xplore
- Supplementary: SpringerLink, ScienceDirect, Wiley, arXiv, institutional repositories, Google Scholar for discovery only.

### Search concept blocks
A. Simulation model/state:
- simulation AND (checkpoint OR snapshot OR restore OR restart OR rollback)
- co-simulation AND (state capture OR checkpoint OR save OR restore)
- federated simulation AND (consistent snapshot OR rollback OR checkpoint)
- FMI AND (FMU state OR serialization OR restore OR rollback)
- HLA AND (federation save OR federation restore OR checkpoint OR rollback)

B. Model composition/interoperability:
- heterogeneous simulation AND (composition OR orchestration OR interoperability)
- simulation system packaging AND (SSP OR FMI OR model exchange)
- digital twin AND (model composition OR simulation orchestration OR interoperability)
- simulation model AND (semantic compatibility OR type system OR unit consistency)

C. Branching/reproducibility:
- simulation AND (scenario branching OR experiment lineage OR reproducibility)
- stochastic simulation AND (random state OR random stream OR replay)
- simulation experiment AND (provenance OR workflow run crate OR RO-Crate)
- simulation AND (version compatibility OR state migration OR checkpoint portability)

D. Exact candidate contribution:
- “checkpoint conformance” simulation
- “simulation checkpoint compatibility”
- “heterogeneous runtime restore”
- “simulation experiment artifact”
- “cross-runtime checkpoint”
- “co-simulation save restart diverse simulators”

### Procedure
1. Freeze and version the exact query strings per database.
2. Record database, interface, query, date/time, filters, result count and export file.
3. Export full metadata and abstracts in RIS/BibTeX/CSV as available.
4. Deduplicate by DOI, title, authors and year; retain a duplicate-resolution log.
5. Screen titles/abstracts using predefined criteria.
6. Retrieve full text for all included and uncertain records.
7. Record exclusion reasons at full-text stage.
8. Conduct backward and forward citation chaining from foundational DEVS, FMI, SSP, HLA, checkpoint/recovery, workflow provenance and digital-twin composition sources.
9. Have a second reviewer screen a sample or all records; document disagreements/adjudication.
10. Complete PRISMA 2020 flow with real counts only. Do not estimate or invent counts.

### Inclusion criteria
Peer-reviewed or normative material that defines or implements one or more of: simulation state capture/restore, co-simulation orchestration, global consistent snapshots, model-system packaging, runtime compatibility, experiment branching/replay, scientific workflow provenance, digital-twin model composition or conformance validation.

### Exclusion criteria
Marketing pages without technical detail; unrelated digital twin applications; general workflow systems with no relevant simulation or state semantics; papers without enough accessible metadata to establish relevance (retain as “unverified” if potentially important); duplicate publications unless they add materially different content.

## 3. Foundational DEVS source audit

Acquire and read complete versions of:
- Zeigler, 1976, Theory of Modeling and Simulation.
- Zeigler, 1984, foundational formalism article(s).
- Zeigler, 1987, modularity/hierarchy work.
- Chow, 1996, Parallel DEVS.
- Zeigler, Praehofer and Kim, 2000, Theory of Modeling and Simulation, second edition.
- Later DEVS variants and interoperability work.

For each, record exact edition/pages, definitions, assumptions, formal results, proof obligations, and later corrections/variants. Distinguish full-text reading from abstract or bibliographic inspection.

## 4. Standards/profile audit

### SSP
- Download the complete 2.0.1 specification, schemas and all relevant layered standards.
- Enumerate every field relevant to system structure, variants, traceability, metadata, resource references and execution setup.
- Test real SSP packages from at least two independent tools.
- Determine whether checkpoint-related metadata can be expressed in a third-party layered standard without changing core SSP.

### WRROC/CWLProv/RO-Crate
- Audit each normative profile requirement and JSON-LD context.
- Build minimal Process, Workflow and Provenance Run Crates.
- Add linked native checkpoint payloads and candidate extension vocabulary.
- Validate with existing validators and record unsupported terms.
- Separate crate validity from runtime restore validity.

### FMI/HLA
- Complete clause-level audit of FMI 3.0.2 state functions and HLA 1516.1-2025 save/restore/time management.
- Acquire vendor manuals for exact RTI versions.
- Confirm product capability by version, API binding, RTI/federate build and actual execution test.

## 5. Patent landscape

### Public search sources
- USPTO Patent Public Search.
- WIPO PATENTSCOPE.
- EPO Espacenet.
- Google Patents for discovery, not legal status determination.

### Search terms and classes
Search combinations of simulation checkpoint, co-simulation save/restart, simulator state restore, federated simulation checkpoint, digital twin model composition, simulation branch, model state migration, runtime checkpoint compatibility. Expand by CPC/IPC classifications discovered from the IBM publication and relevant families. Search citations and family members in each database.

### Required output
- Patent family table, jurisdiction, publication/grant status, priority date, assignee, inventors, claims, citations and legal events.
- Claim charts against any proposed technical contribution.
- Separate patent novelty from academic novelty.
- Qualified counsel review for patentability and freedom to operate.

Do not treat Google Patents' automated status as a legal conclusion.

## 6. Empirical evaluation

### Minimum runtime pair
Select two independently implemented runtimes with accessible state APIs. Candidate combinations may include:
- two FMI 3.0.2-capable environments with distinct importer/master implementations;
- FMI/SSP co-simulation plus an HLA federation;
- mosaik/HELICS plus a native simulator adapter.

The choice must be driven by accessible checkpoint support and reproducible fixtures, not product preference.

### Required tests
1. Local checkpoint and restore.
2. Coordinated multi-participant checkpoint.
3. Missing participant state.
4. Missing scheduler or pending-message state.
5. Inconsistent logical-time cut.
6. Changed executable/runtime/schema/FOM/package.
7. Changed external input or dependency.
8. RNG state/stream restoration and branch independence.
9. Two sibling branches and immutable parent.
10. Provenance-valid but restore-invalid checkpoint.
11. Cross-platform restore attempt, if supported by vendor guarantees.
12. Fault during multi-participant save/restore.

### Reporting
Publish exact versions, operating system, hardware, configuration, test data, seeds/RNG state, raw output, logs, failed attempts and deviations from protocol. Use at least 30 performance repetitions where feasible; report median, IQR and confidence intervals. For stochastic outputs, preregister statistical tests, equivalence margins and sample sizes. Do not treat a successful one-off run as proof.

## 7. Independent review

Obtain review from:
- a DEVS/discrete-event simulation researcher;
- a distributed systems/checkpoint-recovery researcher;
- an FMI/Modelica/HLA practitioner;
- a workflow provenance/RO-Crate expert;
- patent counsel if commercialization or patent filing is contemplated.

Record names, affiliations, review scope, conflicts and responses. Do not claim independent review until it occurs.

## 8. Exit conditions for M1

M1 may close only when:
- database searches and screening are reproducible;
- foundational primary sources have been read and recorded;
- SSP/WRROC/FMI/HLA relevant normative clauses are audited;
- patent landscape is sufficiently searched and legal limitations documented;
- exact candidate gap survives comparison against the strongest baseline;
- formal requirements are stable and testable;
- either a clear no-go is justified or a two-runtime experiment validates a concrete research direction.

If the strongest baseline already meets the requirements, record a no-go and do not implement a duplicate system.
