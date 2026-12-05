# SOMNIA

**Research programme for Possibility Computing**

SOMNIA investigates whether executable models of possible worlds can be represented as first-class, versioned, branchable, replayable, comparable and composable computational objects while preserving declared semantics, constraints, uncertainty and provenance.

> **Working thesis:** Can independently developed executable worlds be created, evolved, branched, replayed and composed while preserving formal semantics, reproducibility, constraints, uncertainty and provenance?

**Status:** Foundational research / pre-implementation  
**Specification:** 0.1.0 (draft)  
**Research direction:** Academic  
**Ownership direction:** Open-core (proposed; licensing boundary not settled)  
**AI dependency:** None in the core architecture

## Start here

1. [Current state](docs/CURRENT_STATE.md) — authoritative handoff.
2. [Decisions](docs/DECISIONS.md) — decisions and rationale.
3. [Session protocol](docs/SESSION_PROTOCOL.md) — continuity rules.
4. [Research thesis](docs/research/THESIS-001.md).
5. [Prior-art plan](docs/research/PRIOR_ART_PLAN.md).
6. [Possibility Object specification](docs/specifications/PO-001.md).
7. [Architecture decision record](docs/architecture/ADR-001.md).
8. [Roadmap](docs/ROADMAP.md).
9. [Bibliography](research/bibliography.md).

## Important research caveat

Possibility Computing is a proposal, not an established or proven new computing category. Novelty and utility must be assessed against existing standards, programming languages, simulation systems and research. SOMNIA will not claim originality until a systematic prior-art review supports a precise, defensible contribution.

## Proposed concepts

- **Possibility Computing:** the computational framework under investigation.
- **Possibility Object (PO):** a proposed first-class representation of an executable model/world, including state, mechanisms, constraints, uncertainty, interfaces, history and provenance.
- **SPL:** proposed SOMNIA Possibility Language; its necessity is not established.
- **Branching:** creation of an alternative execution lineage from a recorded snapshot.
- **Composition:** integration of models through explicit interfaces and mappings.

## Current milestone

**M1 — Formalization and prior-art assessment.** Do not begin a large implementation until the review identifies a defensible gap and the formal model is coherent.
