# RESEARCH-QUESTIONS-001 — Questions, Hypotheses and Falsification Plan

**Status:** Draft | **Date:** 2026-12-07

## Primary research question
Can a portable simulation-experiment artifact layer provide materially stronger, testable guarantees for model identity, execution capture, branch lineage, replay and restricted heterogeneous composition than a competently integrated baseline built from existing standards and tools?

## Secondary questions
1. What minimum artifact structure identifies model definition, immutable dependencies, execution contract, snapshot, event history, branch graph and result?
2. Which execution properties can be replayed exactly, semantically or statistically, and under what assumptions?
3. How do scenario branching and causal counterfactual inference differ?
4. Which composition incompatibilities can be detected statically?
5. Which require execution tests, domain knowledge or human judgement?
6. Can simulation lineage extend/map to W3C PROV without duplication?
7. Does the artifact layer reduce integration effort, replay failures or provenance gaps against FMI/HLA/DEVS/Modelica workflows?
8. Can it generalize across discrete-event, agent-based and equation-based models?
9. Is a new language necessary, or are manifests, APIs and host languages sufficient?
10. What security boundary is required for third-party model artifacts?

## Hypotheses and falsification

**H1 — Artifact completeness.** A versioned experiment artifact containing model/dependency identity, runtime contract, inputs, event log, snapshot and provenance reconstructs a declared execution state more reliably than an ad hoc project. Measures: missing dependency/input rate, reconstruction success, audit completeness and portability. Falsifier: no measurable improvement over a well-engineered baseline using standard manifests and workflow provenance.

**H2 — Branch isolation and lineage.** Persistent snapshots plus append-only branch lineage support independent scenario forks while preserving parent/sibling state and provenance. Measures: isolation violations, branch latency, storage amplification and lineage completeness. Falsifier: simpler baseline provides equal guarantees with lower complexity.

**H3 — Replay conformance.** A profile recording external inputs, runtime dependencies, scheduler order and randomness detects replay violations. Measures: replay pass/fail accuracy, false positives/negatives, exact/semantic/statistical match rates. Falsifier: profiles fail to identify nondeterminism or add no value beyond baseline logging.

**H4 — Restricted composition validation.** Explicit interfaces and restricted static checks detect useful incompatibilities before runtime. Measures: precision/recall for injected type, unit, time-base, missing-port and constraint errors. Falsifier: low detection value, excessive false positives, or equivalent existing tooling.

**H5 — Cross-paradigm portability.** A common artifact envelope manages experiments across at least two execution paradigms without forcing one transition semantics. Measures: paradigms supported, adapter complexity, semantic loss and replay results. Falsifier: lossy translation or lowest-common-denominator semantics.

**H6 — Provenance interoperability.** Simulation lineage maps to a compatible W3C PROV extension without losing required branch/execution relations. Measures: round-trip mapping, relation coverage, validation and query expressiveness. Falsifier: ambiguous mapping or no interoperability benefit.

**H7 — Language necessity.** SPL improves correctness, ergonomics or composability enough to justify a new language/compiler. Measures: authoring time, defect rate, static error detection and maintenance against existing formats/languages. Falsifier: no substantial advantage. Default absent positive evidence: no SPL.

## Operational definitions
- Model definition: immutable description/package specifying structure and behaviour.
- Execution: one run under a specified runtime, configuration and input stream.
- Snapshot: serialized state at a declared consistency boundary.
- Branch: new execution lineage from a parent snapshot with explicit input/intervention delta.
- Replay: reconstructing state/output sequence using captured inputs/events under a declared runtime contract.
- Intervention: explicit change to inputs, parameters, event history or causal mechanism.
- Composition: coupling through declared interfaces, mappings and time coordination.
- Provenance: entities, activities, agents and derivations associated with model/experiment.
- Strict replay: bitwise-identical declared outputs within a specified environment.
- Semantic replay: equivalent outputs under a declared equivalence relation/tolerance.
- Statistical replay: output distributions equivalent under a predeclared statistical protocol.

## Baselines
Competently engineered FMI FMU with state serialization; HLA federation where relevant; DEVS coupled models; Modelica tools; event-sourcing plus snapshots; W3C PROV-compatible workflow provenance/reproducible manifests; Mesa/NetLogo or another mature ABM platform.

## Experimental design
Pre-register metrics/workloads/pass criteria; include negative cases; test multiple workload sizes; separate correctness from performance; repeat stochastic trials; report uncertainty intervals and raw machine-readable results; measure adapter code and engineering/operational burden as well as runtime. Never infer general performance from one synthetic example.