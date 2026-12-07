# PO-002 — Revised Artifact and Execution Model (Research Draft)

**Status:** Proposed refinement; not yet accepted as normative  
**Date:** 2026-12-07

## 1. Design correction

PO-001 combines immutable model definition, mutable execution state, event history, branch identity and experiment metadata. These have different lifecycles. Separate them, while allowing an umbrella PO package to reference them.

## 2. Candidate entities

### Model Artifact (MA)
An immutable, content-addressed model package. It includes stable identity/version, canonical manifest/digest, domain schema, behaviour representation, input/output interfaces, temporal contract, constraints, uncertainty, dependency closure, provenance and required runtime/security capabilities.

### Execution Record (ER)
An immutable record of one run: run identity, model digest, runtime digest, configuration digest, captured inputs, random-stream specification, environment, status, outputs and provenance.

### State Snapshot (SS)
A serialized state at a declared consistency boundary: snapshot/run identity, logical time, event position, state and payload digests, compatibility contract and provenance. Portability is only promised where the compatibility contract allows it.

### Event Record (EV)
An immutable input, command, transition record or external event: identity, logical time, ordering key, event type, payload, source, schema version and causal parents. Distinguish exogenous inputs, model-generated events, user interventions, runtime events and observations. A model-generated event must not automatically be replayed as an exogenous input.

### Branch Record (BR)
A child execution lineage referencing parent run/snapshot, explicit intervention set/input delta, model/runtime digests, random-stream policy and provenance. A branch is not automatically a causal counterfactual.

### Composition Record (CR)
A declared composition of component digests, interface bindings, adapters, time coordination, constraints, execution plan and provenance. All nontrivial mappings are explicit and versioned.

### Experiment Record (XR)
A research grouping of runs, branches, parameter sweeps and analyses, including question, protocol, baselines, metrics, analysis artifacts and provenance.

## 3. Identity and immutability

- Logical names are not content identity.
- Each artifact version has a cryptographic digest over canonical content and referenced dependency identities.
- Canonical serialization must be specified before hashing.
- Mutating a model creates a new version.
- Execution and branch records are append-only.
- Snapshots are immutable blobs referenced by digest.
- Parent and sibling state cannot be mutated by a child.
- A digest proves byte integrity/identity under the chosen algorithm, not semantic equivalence or trustworthiness.
- Signatures/trust policy are separate from content addressing.

## 4. Replay envelope

Capture, where relevant: model digest and dependency closure; runtime/engine build digest; compiler/interpreter and library versions; configuration and initial-state digests; ordered exogenous inputs; RNG algorithm, stream partitioning and seed/state; scheduler/tie-breaking policy; logical clock representation/resolution; floating-point mode and numerical libraries; hardware; external I/O captures and side-effect policy; relevant environment variables/locale/timezone; snapshot format/version and event position.

A seed alone cannot guarantee deterministic replay. Strict replay must be narrowly scoped; semantic/statistical profiles require explicit equivalence and test protocols.

## 5. Branch semantics

Branch(parent_run, snapshot, input_delta, parameter_delta, policy) creates a child run.

Required invariants:
1. Parent snapshot immutable.
2. Child begins from decoded snapshot state under declared compatibility.
3. Branch delta explicit and ordered.
4. Parent and siblings unchanged.
5. Provenance links child to parent, snapshot and intervention.
6. Incompatible model/runtime restore fails rather than silently reinterpreting state.
7. RNG streams shared, forked or resampled only under declared policy.

## 6. Composition semantics

Composition requires interface identity/version, input/output types, units/conversions, semantic meaning/scope, time model/resolution, event ordering/causality, initialization/shutdown, failure/back-pressure behaviour, cross-component constraints, uncertainty assumptions, runtime compatibility and trust boundaries.

Validation tiers:
- T0 syntax/schema.
- T1 structural interface checks.
- T2 type/unit/time compatibility.
- T3 declared constraint checks.
- T4 execution conformance tests.
- T5 domain semantic review.

T0–T3 may be partly automated; T4 requires execution; T5 often requires domain expertise. Do not claim general semantic equivalence.

## 7. Counterfactual terminology

- Scenario fork: new run from snapshot with changed inputs/parameters.
- Replay variant: replay captured history with a declared event/input edit.
- Intervention: explicit causal or non-causal change with stated semantics.
- Causal counterfactual: inference about alternative outcome conditioned on evidence, requiring a causal model and counterfactual semantics.

A scenario fork is not proof of causal effect.

## 8. Candidate lifecycle states

Model artifact: Draft -> Validated -> Published -> Deprecated (published versions immutable).

Execution: Created -> Configured -> Running -> Paused? -> Completed | Failed | Cancelled.

Snapshot: Created -> Verified | Rejected -> Archived.

Branch: Proposed -> Validated -> Created -> Running -> Completed | Failed.

Composition: Draft -> StructurallyValidated -> ContractValidated -> Executable -> Retired.

Exact transition contracts remain to be formalized.

## 9. Minimum prototype proposal

1. Immutable model manifest with content digest.
2. Deterministic discrete-event model.
3. Execution record and append-only input log.
4. Snapshot at event boundary.
5. Branch from snapshot with explicit input delta.
6. Parent/sibling isolation tests.
7. Replay comparison and provenance graph export.
8. Second adapter to an existing modelling framework only after the core passes tests.

## 10. Acceptance criteria

Canonical model package yields stable digest; changed content changes digest; dependency closure is recorded/verifiable; execution captures inputs/configuration required by replay profile; replay detects changed/missing dependencies; branch begins from correct snapshot; parent/sibling state remains immutable; lineage is queryable/exportable; unrecorded external I/O rejects replay or downgrades its guarantee; composition validator emits structured, explainable failures.

## 11. Open formal questions

Canonical hashing; snapshot compatibility; simultaneous/concurrent event ordering; pure versus opaque runtime state; external side-effect virtualization; RNG stream correlation/forking; numerical nondeterminism; restricted semantic equivalence; whether this should be an ontology, artifact protocol or linked records.