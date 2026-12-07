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
