# Candidate Software Requirements Specification: Simulation Experiment Conformance Layer

**Date:** 2026-12-07  
**Status:** Research draft; not an approved implementation baseline.

## 1. Purpose and boundary

This specification translates the remaining research hypothesis into testable requirements. It does not authorize implementation. The candidate is not a new simulator, modelling language, digital-twin platform, or replacement for FMI, SSP, HLA, WRROC or PROV.

Working descriptor: **Simulation Experiment Conformance Layer (SECL)**. This is descriptive terminology only.

The candidate would inspect SSP/system packages, discover runtime-specific state capabilities, coordinate adapters where native save/restore exists, record checkpoint scope/consistency/compatibility, record scenario branch lineage and export RO-Crate/WRROC/PROV provenance.

It would not implement arbitrary simulator state capture, guarantee portable opaque runtime state, infer causality from scenario changes, prove scientific validity from metadata, replace an RTI/FMI master/solver/scheduler, or claim general semantic equivalence.

## 2. Actors

Model author; runtime adapter; experiment operator; validator; provenance consumer; reviewer/auditor.

## 3. Functional requirements

| ID | Requirement | Priority | Verification |
|---|---|---|---|
| FR-001 | Import SSP packages and validate referenced resources without mutation. | Must | Valid/invalid fixtures |
| FR-002 | Record digests for package files/dependencies with declared algorithm and canonicalization. | Must | Digest/round-trip tests |
| FR-003 | Record adapter identity, runtime version/build and declared capabilities. | Must | Adapter conformance |
| FR-004 | Represent checkpoint as manifest plus native payload references, not a universal opaque SOMNIA state blob. | Must | Schema tests |
| FR-005 | Declare scope: participant-local, coordinated federation, process-level or system-level. | Must | Schema fixtures |
| FR-006 | Declare consistency model and logical time/cut for coordinated snapshots. | Must | Inconsistent-cut test |
| FR-007 | Record pending events/messages and communication state, or explicitly declare unavailable/out of scope. | Must | Missing-state test |
| FR-008 | Record model/runtime/schema/FOM/system-package/platform/dependency compatibility identifiers. | Must | Compatibility matrix |
| FR-009 | Report exact-match, verified-compatible, migration-available, unsupported or unknown. | Must | Decision-table tests |
| FR-010 | Do not claim restore success until native restore is attempted and reports outcome. | Must | Fault injection |
| FR-011 | Separate exogenous inputs from generated internal events. | Must | Replay fixture |
| FR-012 | Record RNG algorithm/state/stream and branch policy where relevant. | Must | Stochastic fixture |
| FR-013 | Link child branch to parent run/snapshot and explicit delta. | Must | Lineage test |
| FR-014 | Preserve parent/sibling immutability. | Must | Isolation tests |
| FR-015 | Export RO-Crate/WRROC/PROV-compatible run and lineage records. | Must | Independent validation |
| FR-016 | Separate provenance validation from checkpoint restore validation. | Must | Independent pass/fail tests |
| FR-017 | Report missing/unknown capabilities without silently upgrading guarantees. | Must | Negative tests |
| FR-018 | Support a documented extension vocabulary without forking base standards. | Should | JSON-LD/schema validation |
| FR-019 | Map standard experiment metadata from DVC/MLflow where practical. | Could | Mapping tests |

## 4. Non-functional requirements

- Every claim is versioned and evidence-linked.
- No silent state migration or assumed compatibility.
- Adapter failure is atomic or explicitly reports uncertain partial state.
- Validation is deterministic for identical inputs and validator versions.
- No secrets or personal data in public provenance.
- Treat untrusted archives and runtime plugins as hostile: defend against path traversal, XML entity expansion, unsafe extraction, executable payloads and uncontrolled network dereferencing.
- Hash equality proves integrity, not authenticity.
- Measure overhead and storage costs.
- Bound reproducibility and security claims by tests.

## 5. Candidate records

System package reference; execution record; participant record; checkpoint record; branch record; validation record; restore-test record. Each links native payloads and versioned semantics. These are proposed schema concepts, not normative data types.

## 6. Acceptance criteria for a future prototype

1. Import a multi-component SSP system.
2. Record run identity and dependency closure.
3. Support at least two distinct runtime adapters.
4. Checkpoint and restore participants using native mechanisms.
5. Detect an intentionally inconsistent or incomplete global checkpoint.
6. Reject an intentionally incompatible build/schema/runtime.
7. Create two child branches and prove parent/sibling isolation.
8. Export provenance independently inspectable by a third-party validator.
9. Compare against SSP + FMI/HLA/native state + WRROC without SOMNIA.
10. Publish fixtures, exact versions, configuration, failures and raw measurements.

A single-runtime demo is not evidence of cross-runtime interoperability.

## 7. Excluded guarantees

No universal cross-platform restore, bit-identical floating-point replay, arbitrary model equivalence, causal counterfactual validity or scientific validation is implied.

## 8. Open questions

Is an SSP layered standard the right extension point? Is a validator sufficient without a runtime service? Which two runtimes expose useful native state APIs? Can a consistent-cut check be performed without owning each scheduler? Does the patent landscape constrain candidate implementations? Which constraints belong in JSON Schema, SHACL, SSP annotations or executable adapter tests?
