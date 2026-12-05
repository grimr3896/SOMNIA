# SOMNIA Research and Development Roadmap

Progression is evidence-gated. A milestone may be paused or rejected.

| Milestone | Purpose | Exit condition |
|---|---|---|
| M0 — Foundational proposal | Assemble question, concepts and initial hypotheses | Initial documents recorded |
| M1 — Formalization/prior art | Literature review, comparison matrix, PO semantics, novelty assessment | Defensible gap and coherent minimal formal model |
| M2 — Object model prototype | Schema, validation, identity/versioning | Round-trip and validation tests |
| M3 — Minimal execution kernel | Deterministic transitions and event scheduling | Reproducible reference tests |
| M4 — Branching/composition | Snapshots, branch isolation, replay and restricted composition | Invariants and incompatibility tests |
| M5 — Uncertainty/validation | Declared stochastic inputs and evaluation methodology | Explicitly bounded guarantees |
| M6 — SPL decision | Decide whether a language is justified | Evidence-based go/no-go |
| M7 — Living City demonstrator | Integrated example domain | Demonstrates a measured advantage |
| M8 — Studio/release | Visualization, tooling and release process | Usable, documented release |

## Research hypotheses

- H1: A formally defined PO can be a reusable computational abstraction with explicit state, behaviour, constraints and provenance.
- H2: Persistent branching can reduce cost versus full duplication for suitable workloads.
- H3: Semantic contracts can identify a useful class of incompatibilities before composition.
- H4: Integrated provenance can improve reproducibility and auditability.
- H5: A common object model can support multiple execution paradigms without forcing identical mathematical models.

These are hypotheses, not findings.

## Initial experiments

1. Create, validate, execute, save and reload a minimal world.
2. Branch twice from a snapshot, apply interventions, replay, and verify parent isolation.
3. Attempt composition of monthly and yearly models; require an explicit temporal adapter.
4. Inject a mapping error and verify the validator catches it.
5. Compare full duplication, snapshots, copy-on-write and event-log reconstruction for storage, branch latency and replay cost.

Suggested scale targets (1,000 entities, 10,000 transitions, 100 branches, 10 components) are planning examples, not acceptance thresholds. Set benchmarks after workload analysis.

## Stop/go criteria

Do not proceed to a large implementation if prior art already supplies the intended abstraction with equivalent guarantees, the formal model is incoherent, composition adds no measurable value, reproducibility claims cannot be tested, or the use case has no demonstrated advantage.
