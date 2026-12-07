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

## D-009 — No new-category or broad novelty claim at present
**Status:** Accepted research constraint  
**Date:** 2026-12-07  
**Decision:** SOMNIA must not claim that Possibility Computing is a new computing category or that its proposed feature set is novel on current evidence.  
**Rationale:** Initial review identified direct prior art in FMI, DEVS, Modelica, HLA, OMEGAC, event sourcing, persistent data structures, W3C PROV and SHACL.  
**Reconsider when:** A reproducible systematic review and comparative evidence establish a precise contribution.

## D-010 — Separate model artifacts from executions and branches
**Status:** Proposed; awaiting user confirmation / further formal review  
**Date:** 2026-12-07  
**Decision under consideration:** Separate immutable Model Artifact, Execution Record, State Snapshot, Event Record, Branch Record, Composition Record and Experiment Record rather than treating all as mutable fields of one PO tuple.  
**Rationale:** These entities have different identity, immutability and lifecycle requirements.  
**Evidence:** Proposed in docs/specifications/PO-002-ARTIFACT-AND-EXECUTION-MODEL.md. Not yet implemented or formally proven.

## D-011 — Defer SPL
**Status:** Proposed continuation of existing conditional policy  
**Date:** 2026-12-07  
**Decision:** Do not design or implement SPL until a measured advantage over existing languages plus manifests/APIs is demonstrated.  
**Rationale:** Modelica, DEVS and existing host languages already cover substantial modelling semantics.

## D-012 — Reject broad Possibility Computing category claim; conditional narrow prototype
**Status:** Provisional research gate recommendation  
**Date:** 2026-12-07  
**Decision:** No-go on claiming a new computing category, creating a general-purpose modelling language, or building a new general-purpose simulation runtime on current evidence. Conditional go only for a narrow simulation experiment interoperability/conformance prototype after remaining prior-art gaps (especially HLA/distributed checkpointing and WRROC/CWLProv) are audited.  
**Rationale:** DEVS, FMI, Modelica, Ptolemy II, AnyLogic, Simulink, RO-Crate/WRROC/CWLProv, PROV, Git/IPFS/Nix/Bazel and OMEGAC/SCMs already cover most of the proposed feature set.  
**Reconsider when:** A full systematic review and strong-baseline prototype demonstrate a measurable uncovered problem.  


## D-013 — Narrow the checkpoint/provenance gap after HLA and WRROC/CWLProv review
**Status:** Provisional research conclusion  
**Date:** 2026-12-07  
**Decision:** Treat HLA federation save/restore, distributed consistent snapshots, Time Warp rollback and workflow provenance as established prior art. Do not claim novelty for these capabilities. Continue only the narrower hypothesis of a simulation-specific, runtime-neutral conformance profile for checkpoint completeness, consistency, compatibility and experiment-branch lineage, reusing HLA/FMI mechanisms and WRROC/PROV packaging.  
**Rationale:** IEEE 1516.1-2025 specifies federation save/restore and preservation of undelivered RTI messages; Chandy–Lamport specifies consistent distributed snapshots; Time Warp specifies optimistic rollback; WRROC/CWLProv cover workflow-run packaging and provenance. Their reviewed specifications do not prescribe a common simulation-state schema or portable cross-runtime checkpoint interchange, but this absence is not proof of novelty.  
**Reconsider when:** Actual RTI products, FMI/co-simulation checkpoint behavior, other simulation checkpoint formats and digital-twin orchestration profiles have been audited; a two-runtime prototype demonstrates a concrete unmet requirement.


## D-014 — Reuse WRROC/RO-Crate extensions before proposing a new profile
**Status:** Provisional research decision  
**Date:** 2026-12-07  
**Decision:** Do not create a new WRROC profile or a new provenance package at this stage. Represent experimental checkpoint and branch records using RO-Crate/WRROC entities, linked runtime-native payloads and a documented JSON-LD extension vocabulary. Consider a formal profile only if multiple independent implementations demonstrate that shared mandatory constraints and machine validation are needed.  
**Rationale:** RO-Crate explicitly permits external/ad hoc vocabulary terms in JSON-LD contexts and grouping extensions into profiles. WRROC already captures process/workflow execution, inputs, outputs, agents, software and step provenance. Its current profiles do not define simulation checkpoint completeness, distributed-cut consistency, restore compatibility or branch semantics, but their extensibility can carry those records without replacing WRROC.  
**Reconsider when:** A two-runtime prototype and independent implementers show that ad hoc terms and linked resources are insufficient for interoperable conformance validation.

## D-015 — Reject broad heterogeneous checkpoint coordination as a standalone novelty claim
**Status:** Provisional research conclusion  
**Date:** 2026-12-07  
**Decision:** Do not claim that coordinated save/restart across heterogeneous simulators is novel. Treat HLA federation save/restore, distributed snapshots/rollback, FMI/native state APIs, SSP layered simulation-system packaging and IBM publication US20250068813A1 as directly relevant prior art. Continue only a much narrower standards-first conformance hypothesis if empirical comparison demonstrates a missing, measurable capability.  
**Rationale:** SSP 2.0.1 already covers much of the proposed system package/composition/variant/traceability layer. US20250068813A1 directly discloses coordinated save/restart of cycle-based and event-based simulators. Existing provenance and experiment tools cover run/branch metadata.  
**Reconsider when:** A reproducible systematic review, claims-aware patent landscape and two-runtime prototype establish a distinct gap not already addressed by standards or implementations. This decision is not a legal opinion.

## D-016 — Standards-first candidate architecture; no implementation authorization
**Status:** Proposed research direction  
**Date:** 2026-12-07  
**Decision:** If SOMNIA continues, investigate a thin conformance/adapter/validator layer over SSP, FMI/HLA/native runtime APIs and RO-Crate/WRROC/PROV. Do not create a new simulator, general modeling language, universal checkpoint format, digital-twin platform or generic provenance format.  
**Rationale:** Reuse established model packaging, execution, checkpoint and provenance standards. Limit any contribution to machine-checkable declarations and tests for completeness, consistency, compatibility, restore outcome and branch lineage.  
**Reconsider when:** The standards-first baseline is tested against at least two runtime families and a distinct, measurable unmet requirement is shown.
