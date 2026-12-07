# SOMNIA

**Research programme investigating reproducible simulation experiment artifacts**

SOMNIA investigates whether portable, provenance-aware simulation experiment artifacts can make model identity, execution contracts, snapshots, event histories, scenario branches, replay and restricted composition more reproducible and testable across heterogeneous model runtimes.

**Possibility Computing** remains a provisional umbrella term, not an established or proven new computing category.

## Status

- Research direction: academic.
- Core architecture: AI-independent.
- Ownership direction: open-core (licensing boundary unresolved).
- Implementation: pre-implementation.
- Novelty: not established.
- Current milestone: M1 — formalization and prior-art assessment.

## Start here

1. [Current state](docs/CURRENT_STATE.md)
2. [Decision register](docs/DECISIONS.md)
3. [Session protocol](docs/SESSION_PROTOCOL.md)
4. [Master plan](docs/MASTER_PLAN.md)
5. [Initial prior-art review](docs/research/PRIOR_ART_REVIEW-001.md)
6. [Evidence register](research/EVIDENCE_REGISTER.md)
7. [Research method](docs/research/RESEARCH-METHOD-001.md)
8. [Research questions and hypotheses](docs/research/RESEARCH_QUESTIONS-001.md)
9. [Risk register](docs/research/RISK_REGISTER-001.md)
10. [PO-001 initial specification](docs/specifications/PO-001.md)
11. [PO-002 artifact/execution proposal](docs/specifications/PO-002-ARTIFACT-AND-EXECUTION-MODEL.md)
12. [Bibliography](research/bibliography.md)

## Research integrity

The initial review found substantial prior art in FMI, DEVS, Modelica, HLA, counterfactual programming, event sourcing, persistent data structures, provenance and graph validation. The project will not claim novelty until a reproducible systematic review and comparative evidence support a precise contribution.

## Working principles

- Formalize before implementing.
- Reuse existing standards where appropriate.
- Separate proposals from verified results.
- Treat model packages as untrusted inputs.
- Do not promise deterministic replay without declaring and testing its environmental assumptions.
- Do not equate scenario branching with causal counterfactual inference.
- SPL is conditional and deferred unless it demonstrates a measurable advantage.

# SOMNIA

**Research programme for simulation experiment interoperability and conformance**

SOMNIA is investigating whether a simulation-specific artifact and conformance layer can improve reproducibility, coordinated snapshots, scenario-branch lineage and provenance across heterogeneous simulation runtimes.

“Possibility Computing” remains a provisional umbrella term, not an established new computing category.

## Status
- Academic research; AI-independent core.
- Open-core direction; governance/licensing unresolved.
- Pre-implementation.
- Broad novelty claims rejected on current evidence.
- Current milestone: M1 — prior-art assessment and formalization.

## Start here
1. [Current state](docs/CURRENT_STATE.md)
2. [Decisions](docs/DECISIONS.md)
3. [Progress log](docs/PROGRESS_LOG.md)
4. [Master plan](docs/MASTER_PLAN.md)
5. [Prior-art review](docs/research/PRIOR_ART_REVIEW-001.md)
6. [DEVS review](docs/research/DEVS-FULL-REVIEW-001.md)
7. [FMI 3.0.2 review](docs/research/FMI-3.0.2-STATE-COMPATIBILITY-REVIEW.md)
8. [Causal/probabilistic systems review](docs/research/CAUSAL-PROBABILISTIC-SYSTEMS-REVIEW.md)
9. [Workflow provenance review](docs/research/WORKFLOW-PROVENANCE-REVIEW.md)
10. [Content addressing/reproducible builds](docs/research/CONTENT-ADDRESSING-REPRODUCIBLE-BUILDS-REVIEW.md)
11. [Simulation platform comparison](docs/research/SIMULATION-PLATFORM-COMPARISON-001.md)
12. [Formal semantics proposal](docs/specifications/FORMAL-SEMANTICS-001.md)
13. [Benchmark protocol](docs/research/BENCHMARK-PROTOCOL-001.md)
14. [Systematic search log](docs/research/SYSTEMATIC-SEARCH-LOG-001.md)
15. [Novelty and feasibility assessment](docs/research/NOVELTY-FEASIBILITY-ASSESSMENT-001.md)
16. [Evidence register](research/EVIDENCE_REGISTER.md)
17. [Bibliography](research/bibliography.md)

## Research integrity
DEVS, FMI, Modelica, Ptolemy II, AnyLogic, Simulink, RO-Crate/WRROC/CWLProv, PROV, content-addressed build systems and OMEGAC/SCMs cover much of the original feature set. SOMNIA will not claim a new category or broad novelty until a reproducible systematic review and measured comparison establish a precise contribution.

No runtime, proof or benchmark has yet been completed.
