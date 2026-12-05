# SOMNIA — Current Project State

**Last updated:** 2026-12-05  
**State version:** 0.2.0  
**Current milestone:** M0 — Foundational proposal assembled  
**Next milestone:** M1 — Formalization and prior-art assessment  
**Repository:** https://github.com/grimr3896/SOMNIA

This is the authoritative handoff document. Read it at the start of every SOMNIA session.

## 1. Project definition

SOMNIA is an academic research and engineering project investigating **Possibility Computing**: a proposed framework for representing executable models of possible worlds as first-class objects that can be created, executed, branched, replayed, compared, composed, validated and exported.

The central question is whether a coherent abstraction can support these operations while preserving semantics, reproducibility, constraints, uncertainty and provenance. This is a proposal; novelty is not established.

## 2. Decisions currently in force

- Project name: SOMNIA.
- Direction: academic research.
- Ownership direction: open-core; exact licensing and governance remain open.
- AI: no AI dependency in the core architecture or execution runtime.
- Proposed core abstraction: Possibility Object (PO).
- Proposed language: SOMNIA Possibility Language (SPL), not yet justified.
- Technology candidates: Rust for runtime; Python for scientific experiments/integrations. Provisional.
- Demonstration domain: Living City (population, transport, housing, employment and education). Provisional.
- Build sequence: formalize object model and execution kernel before committing to a full language or studio.
- GitHub is the project source of truth.
- Master research/build sequence is recorded in docs/MASTER_PLAN.md. It is a proposed plan and may change in response to evidence.

## 3. Artifact status

| Artifact | Status |
|---|---|
| Foundational thesis | Draft 0.1 |
| Prior-art plan | Draft 0.1; review not completed |
| PO specification | Draft 0.1; not formally validated |
| Architecture direction | Proposed |
| Bibliography | Seed list; metadata/relevance need verification |
| Master research/build plan | Proposed sequence, added 2026-12-05 |
| SPL grammar | Not specified |
| Runtime | Not implemented |
| Benchmarks/proofs | Not performed |
| Novelty assessment | Not established |
| Peer review | Not started |

## 4. Work completed to date

- Selected research direction, AI-independence and open-core preference.
- Formulated the central research question and initial hypotheses.
- Identified adjacent areas: digital twins, FMI, DEVS, Modelica, agent-based modelling, counterfactual programming, event sourcing, provenance, formal methods, probabilistic programming and model composition.
- Drafted a nine-part PO tuple and candidate lifecycle operations.
- Outlined an AI-independent modular architecture and initial experiments.
- Created the GitHub repository as the documentation source of truth.
- Added docs/MASTER_PLAN.md, which orders the research/documentation programme and the proposed engineering work from foundation through release.
- Reconciled this handoff with the latest verified repository commit.

No systematic literature review, implementation, benchmark, formal proof or novelty validation has been completed.

## 5. Open questions

1. What distinguishes a PO from FMI packages, DEVS models, digital twins, simulation projects and versioned model artifacts?
2. Is Possibility Computing a useful category or a synthesis of existing techniques?
3. What is the minimum sufficient formal PO model?
4. What are the precise semantics of branching, replay and intervention?
5. Which composition properties are machine-checkable, and which require declared mappings or human judgement?
6. What reproducibility guarantees are realistic across platforms?
7. Does SPL provide enough value to justify a new language?
8. Which execution paradigms belong in the first prototype?
9. Which parts of the proposed master plan should be narrowed, reordered or rejected after prior-art review?

## 6. Immediate next actions

1. Verify and expand the bibliography using primary sources.
2. Conduct a structured prior-art review and comparison matrix.
3. Analyse FMI, DEVS, Modelica, counterfactual programming, provenance and constraint standards.
4. Refine PO requirements and separate mandatory core from extensions.
5. Define minimal execution, branch, snapshot and replay semantics.
6. Define a restricted composition contract and explicit failure cases.
7. Turn proposed contributions into falsifiable experiments.
8. Make a documented novelty/gap and feasibility assessment before large-scale implementation.

## 7. Latest verified repository state

- Master plan added in commit: `d3df1a41365da5715ea1d2425388c79ffc8fadb4`.
- This CURRENT_STATE update is being committed after that master-plan addition. The session must fetch this file and inspect the latest commit to verify the resulting state before reporting completion.

## 8. Handoff rule

At every session start, read this file, DECISIONS.md and SESSION_PROTOCOL.md, then inspect relevant documents and the latest repository state. After every material decision, update the relevant document and this file. Never report an unverified commit as successful.
