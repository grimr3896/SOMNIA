# FORMAL-REQUIREMENTS-AND-CONFORMANCE-CRITERIA-001

**Version:** 0.1  
**Date:** 2026-12-12  
**Status:** Candidate research requirements; not an approved product specification, not implemented and not formally verified.

## 1. Purpose and boundary

This document converts FORMAL-SEMANTICS-001 into traceable, test-oriented requirements for research evaluation. It does not define a new universal simulation runtime or portable checkpoint format.

The candidate scope is a standards-first conformance/adapter/validator layer that evaluates declared checkpoint, restore, branch-lineage and provenance properties while delegating model execution and state serialization to existing runtimes and standards.

A requirement is not evidence of novelty. Each must be compared against DEVS, FMI, HLA, SSP, native simulator facilities, RO-Crate/WRROC/CWLProv and relevant patent claims.

## 2. Normative vocabulary

MUST, MUST NOT, SHOULD, SHOULD NOT and MAY express candidate requirement strength within this proposal only. They do not claim conformance to an external standard.

- Artifact: immutable identity for a model/system definition and declared dependencies.
- Execution: one concrete runtime execution with exact artifact, runtime, configuration and input identities.
- Checkpoint: runtime-native state capture or coordinated set of captures at a declared boundary.
- Restore: runtime operation that reconstructs a prior execution state.
- Branch: child execution derived from a checkpoint with declared intervention and RNG policy.
- Consistency: validity of a checkpoint boundary under local scheduler or distributed communication semantics.
- Completeness: all state required for the claimed restore assurance is captured or explicitly declared unavailable.
- Compatibility: conditions under which a particular runtime can restore a particular payload.
- Provenance: machine-readable lineage among artifacts, executions, checkpoints, branches, inputs and outputs.

## 3. Assurance levels

### A0 — Descriptive
Metadata is recorded, but no restore validity is asserted.

### A1 — Runtime-declared
Runtime/vendor declares a state capture/restore capability. This is not an observed successful restore.

### A2 — Observed local restore
A payload is restored by the same runtime family under the tested version/platform/configuration, and continuation is compared with a baseline.

### A3 — Coordinated restore
All participating runtime/application/scheduler state is restored from a demonstrated consistent global checkpoint.

### A4 — Qualified portability
Restore succeeds across a specifically declared version/platform/build boundary, with semantic equivalence and limitations established by repeated tests.

No universal cross-runtime portability level is defined. An A4 result applies only to the exact compatibility class tested.

## 4. Candidate requirements

| ID | Requirement | Candidate statement | Verification evidence | Current evidence/status |
|---|---|---|---|---|
| SOM-REQ-001 | Immutable identity | Every artifact and checkpoint identifies canonical content or a declared digest algorithm/value. | Digest recomputation and mutation test. | Proposed; content-addressing prior art exists. |
| SOM-REQ-002 | Execution binding | Every execution references exact artifact, runtime build, configuration and declared input identities. | Manifest completeness and tamper test. | Proposed; workflow provenance prior art exists. |
| SOM-REQ-003 | Capability declaration | Checkpoint record distinguishes declared capability from observed successful behavior. | Schema validation and evidence-class audit. | Proposed; compare FMI/HLA/native capability metadata. |
| SOM-REQ-004 | Capture boundary | Every checkpoint declares capture boundary and runtime-defined legal capture condition. | Runtime API audit and boundary tests. | Proposed; runtime-specific semantics required. |
| SOM-REQ-005 | State ownership | Checkpoint record enumerates model, solver, scheduler, queue, clock, RNG, importer/master, application and external state owners relevant to the claim. | State-ownership inventory and omitted-state fault injection. | Proposed; not tested across HLA/FMI. |
| SOM-REQ-006 | Completeness qualification | Checkpoint MUST NOT be labelled complete for a declared assurance level when required state is unknown, omitted or unsupported. | Negative tests and completeness audit. | Proposed; candidate differentiator unproven. |
| SOM-REQ-007 | Distributed consistency | Coordinated checkpoint demonstrates a consistent cut under federation message/time semantics; independent local timestamps are insufficient. | In-flight message and logical-time tests. | Proposed; no coordinated experiment. |
| SOM-REQ-008 | Compatibility declaration | Checkpoint records compatibility dimensions evaluated: runtime, executable/build, schema, platform, dependencies and model/FOM/FMUs where relevant. | Compatibility matrix and negative restore tests. | Proposed; existing runtime-specific rules need audit. |
| SOM-REQ-009 | Restore outcome | Restore record distinguishes attempted, accepted, rejected, failed and completed restore, with runtime/result evidence. | Failure-injection and result-log audit. | Proposed. |
| SOM-REQ-010 | Continuation oracle | Successful restore claim defines and executes equivalence oracle against uninterrupted or justified reference execution. | Trace/state comparison under declared replay profile. | Same-runtime toy tests exist; broader cases absent. |
| SOM-REQ-011 | RNG contract | Branch/replay record states RNG algorithm/version, stream identity, state capture and clone/split/continue policy. | RNG-state and branch-policy tests. | Partially tested; broad policy unverified. |
| SOM-REQ-012 | Branch lineage | Every branch identifies parent execution, checkpoint, intervention, RNG policy and child execution. | Provenance graph validation. | Branch isolation tested; portable lineage profile untested. |
| SOM-REQ-013 | Parent/sibling isolation | Branch operation does not mutate parent checkpoint or sibling branch state. | Repeated mutation and digest tests. | Initial same-runtime matrix passed for two frameworks. |
| SOM-REQ-014 | External influence | External inputs/side effects are captured, virtualized, compensated or declared outside replay assurance. | Dependency removal and replay fault tests. | Not tested. |
| SOM-REQ-015 | Provenance closure | Outputs trace to exact artifact, runtime, config, inputs and execution/branch activity. | PROV/RO-Crate graph completeness validation. | Provenance prior art exists; conformance test absent. |
| SOM-REQ-016 | Failure atomicity | Failed capture, restore or branch leaves parent and previously valid artifacts unchanged. | Fault injection and post-failure integrity checks. | Not tested in multi-participant setting. |
| SOM-REQ-017 | Explicit degradation | If guarantee cannot be met, result reports unsupported dimension and downgraded assurance level. | Incomplete-state and incompatibility tests. | Candidate requirement; independent review needed. |
| SOM-REQ-018 | Composition declarations | Composed system identifies interface mappings, units, time contracts and adapter responsibilities. | Static validation and injected-fault tests. | Strong SSP/FMI/DEVS/Ptolemy prior art; likely reuse. |
| SOM-REQ-019 | Evidence traceability | Every conformance assertion identifies normative source, implementation evidence, test case and observed result. | Audit trail inspection. | Proposed documentation/control requirement. |
| SOM-REQ-020 | Provenance versus validity | Provenance-package validity is not treated as proof checkpoint is complete, consistent, compatible or restorable. | Adversarial package with invalid payload/reference. | Conceptual distinction; experimental demonstration absent. |

## 5. Requirement classes

- Identity and packaging: SOM-REQ-001, 002, 015, 019.
- Capture completeness and consistency: SOM-REQ-003 through 007.
- Compatibility and restore: SOM-REQ-008 through 010, 017.
- Branch/replay: SOM-REQ-011 through 014, 016.
- Composition: SOM-REQ-018.
- Evidence semantics: SOM-REQ-019 and 020.

## 6. Required requirement-to-prior-art mapping

For every requirement, the research record must state:
1. Closest external standard clause or specification.
2. Closest implementation API/behavior.
3. Closest academic publication.
4. Closest known patent claim, if relevant.
5. What is reused without modification.
6. What remains unaddressed by the examined source.
7. Whether the apparent gap is verified, merely not found or inaccessible.

Absence in a limited search must be recorded as “not identified in searched sources,” never “does not exist.”

## 7. Candidate conformance test classes

- Schema and digest validation.
- Capability/evidence-level validation.
- Local checkpoint boundary validation.
- Omitted state-owner detection.
- Distributed consistent-cut validation.
- Compatibility negative tests.
- Restore continuation equivalence.
- RNG stream and branch-policy validation.
- Parent/sibling isolation.
- External input/dependency invalidation.
- Provenance closure.
- Failure atomicity.
- Explicit guarantee downgrade.
- SSP/FMI/HLA/WRROC interoperability boundary tests.

No test class is implemented merely because it appears in this table.

## 8. Out-of-scope claims

This proposal does not promise universal state serialization, arbitrary semantic equivalence, arbitrary cross-runtime checkpoint conversion, exact replay across all platforms, automatic causal counterfactual inference, universal hidden-state detection, scientific validity from technical reproducibility, or replacement of DEVS/FMI/HLA/SSP/Modelica/Ptolemy/PROV/WRROC.

## 9. Review and approval required

Before treating this as a stable research requirements baseline:
- map each requirement against complete standards and literature audit;
- remove requirements already fully met by existing mechanisms unless a distinct integration problem is evidenced;
- obtain review from DEVS, distributed-systems, FMI/HLA and provenance specialists;
- revise acceptance oracles based on actual runtime behavior;
- version and approve a narrowed requirements baseline.

**Status:** Candidate requirements only. No implementation or formal proof is claimed.
