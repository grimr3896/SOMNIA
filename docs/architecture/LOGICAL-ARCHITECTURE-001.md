# Candidate Logical Architecture: Standards-First Simulation Experiment Conformance

**Date:** 2026-12-07  
**Status:** Conceptual architecture; no implementation decision.

## 1. Principle

SOMNIA, if continued, should be a thin conformance/evidence layer over existing standards and runtime-native mechanisms, not a new simulation runtime or universal state format.

## 2. Components

1. **Package reader:** reads SSP 2.0.1 and validates referenced resources; other formats require adapters.
2. **Identity/dependency resolver:** calculates declared digests and resolves dependencies under explicit trust policy.
3. **Capability registry:** records adapter capabilities, runtime versions, checkpoint scope and restore limits.
4. **Execution coordinator adapter:** delegates to FMI importer/master, HLA RTI/federation or another orchestrator; does not replace their scheduling semantics.
5. **Checkpoint manifest manager:** references native payloads and declares scope, logical time, consistency, participant inventory and compatibility envelope.
6. **Branch manager:** creates child experiment records with explicit deltas and parent lineage; does not presume causal counterfactual semantics.
7. **Conformance validator:** evaluates schema, dependency closure, compatibility declarations, completeness claims and adapter test outcomes.
8. **Provenance exporter:** emits RO-Crate/WRROC/PROV entities and activities, adding a small extension vocabulary only if required.
9. **Evidence/test harness:** runs positive, negative and fault-injection fixtures.

## 3. Data flow

Import SSP; verify resources; identify dependencies and adapter capabilities; start a run through the native coordinator; request participant and coordinator state saves; record native payloads, scheduler state, communication state, exogenous inputs, RNG and consistency model; validate scope; verify compatibility before restore; call native restore operations; record restore outcome/divergence; create explicit scenario branches; export provenance and validation reports.

If required state is missing, reject the checkpoint claim or explicitly downgrade it. Never report a valid provenance crate as proof of valid checkpoint restoration.

## 4. Trust boundaries

- SSP/FMUs may be untrusted archives.
- Remote URIs must not be dereferenced without policy.
- Adapters execute third-party code and may access files/network/secrets.
- Checkpoints may contain proprietary or sensitive state; secure payload references.
- Hashes prove byte integrity, not identity trust; signatures are separate.
- Restore may cause external side effects; use staging/atomic commit where possible.

## 5. Failure taxonomy

Invalid package; missing dependency; capability undeclared; adapter method unsupported; participant save failure; scheduler state missing; communication state missing; inconsistent global cut; compatibility unknown/rejected; restore failure; restore success with replay divergence; provenance export failure; provenance valid but checkpoint invalid.

Do not collapse these into one boolean.

## 6. Alternatives

| Option | Strength | Weakness | Assessment |
|---|---|---|---|
| New simulator/runtime | Full control | Duplicates mature runtimes; very high scope | Reject |
| New model language/package | Unified syntax | Duplicates Modelica/DEVS/SSP/SysML | Reject/defer |
| Universal checkpoint binary | Superficially portable | Opaque runtime state is not semantically portable | Reject |
| SSP layered extension + adapters + WRROC/PROV | Reuses existing model/provenance standards | Must prove a conformance gap | Preferred research option |
| Standalone validator/CLI | Narrow and testable | Cannot solve missing native checkpoint APIs | Viable minimum |

## 7. Deployment and technology

Start, if approved, as a local CLI/library with file-based manifests and pluggable adapters. No cloud service, database, GUI or AI agent is justified yet. Rust could suit a portable validator; Python could suit adapters and experiments. Both remain provisional. No SPL is justified.

## 8. Decision gates

Show SSP + FMI/HLA + WRROC cannot meet a specific requirement; obtain two runtime adapters; define a testable consistency contract; show the validator catches failures missed by the baseline; measure overhead/integration effort; only then decide whether a standard extension is warranted.
