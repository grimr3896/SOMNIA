# SOMNIA Decision Register

Decisions are preserved as history. Supersede rather than silently rewrite. Proposed decisions are not immutable technical truths.

## D-001 — Academic research direction
**Status:** Accepted  
**Decision:** Treat SOMNIA primarily as an academic research programme.  
**Rationale:** The core claim needs formal definitions, prior-art analysis and falsifiable evaluation before product development.

## D-002 — AI-independent core
**Status:** Accepted  
**Decision:** No AI dependency in the core architecture or execution runtime.  
**Rationale:** The computational abstraction should stand independently of AI tooling.

## D-003 — Open-core ownership direction
**Status:** Accepted as direction; implementation unresolved  
**Decision:** Pursue an open-core model.  
**Rationale:** Enable research scrutiny and community participation while retaining the option of sustainable proprietary services.  
**Open issue:** Define precisely which components are open, governance, trademark, contributor rights and license compatibility. The starter Apache-2.0 file is provisional and not a final legal decision.

## D-004 — Research standard
**Status:** Accepted  
**Decision:** Do not claim novelty without a systematic prior-art comparison. Distinguish hypotheses, proposals and demonstrated results.

## D-005 — Possibility Object as proposed abstraction
**Status:** Accepted as research hypothesis  
**Decision:** Investigate the Possibility Object (PO) as the central first-class abstraction.  
**Rationale:** A common object may unify executable model definition, state, constraints, history, provenance and lifecycle operations.  
**Caveat:** Its distinctiveness and necessity remain unproven.

## D-006 — Rust and Python candidates
**Status:** Provisional  
**Decision:** Evaluate Rust for the runtime and Python for scientific experiments/integrations.  
**Rationale:** Candidate separation of execution kernel and research tooling.  
**Reconsider if:** benchmarks, interoperability or existing runtimes favour alternatives.

## D-007 — Living City demonstration
**Status:** Provisional  
**Decision:** Use a Living City domain covering population, transport, housing, employment and education as an eventual demonstration.  
**Rationale:** It provides interacting subsystems and plausible branch/intervention/composition cases.  
**Caveat:** The demonstration is not the research contribution itself.

## D-008 — Repository continuity protocol
**Status:** Accepted  
**Decision:** GitHub is the source of truth. At each session start, read current state and relevant docs. After each material decision, update docs and commit. Update the handoff before ending.  
**Rationale:** Preserve continuity, rationale and reproducibility across sessions.
