# SOMNIA Research Dossier and Final M1 Desk-Based Assessment

**Document ID:** SOMNIA-FINAL-M1-001  
**Date:** 2026-12-07  
**Status:** Final synthesis of the research completed and accessible in this repository as of this date. This is not a claim that every possible literature source, commercial product, patent family or empirical experiment has been exhausted.  
**Research phase:** M1 — formalization and prior art  
**Implementation status:** No implementation authorized or performed in this research pass.

---

## 1. Executive decision

### 1.1 Decision summary

The original broad SOMNIA concept is **not supported as a novel computing category, general-purpose simulation runtime, modelling language or universal simulation artifact**.

The project has already accumulated substantial prior art evidence across DEVS, Modelica, FMI, SSP, HLA, Ptolemy II, causal/probabilistic systems, digital-twin frameworks, simulation orchestration, workflow provenance, content-addressed systems, experiment management and a directly relevant patent publication.

The most important new finding is that **SSP 2.0.1 already standardizes much of the proposed simulation-system package and composition layer**, including hierarchical components, FMUs, Modelica models, parameterization, units, variants, metadata, signatures, traceability and extension mechanisms. In addition, **US20250068813A1** describes coordinated save/restart of diverse cycle-based and event-based simulators. This weakens the earlier candidate novelty claim around heterogeneous checkpoint coordination.

### 1.2 Current go/no-go

| Proposal | Assessment |
|---|---|
| Claim a new “Possibility Computing” category | **NO-GO** |
| Build a new general-purpose simulation engine | **NO-GO** |
| Create a new general-purpose modelling language (SPL) | **NO-GO / defer** |
| Create a new universal simulation model/package format | **NO-GO** |
| Create a universal opaque checkpoint binary format | **NO-GO** |
| Build a broad digital-twin platform | **NO-GO** |
| Build a thin validator/adapter over SSP, FMI/HLA/native APIs and WRROC/PROV | **CONDITIONAL RESEARCH OPTION** |
| Claim academic novelty for that thin layer | **NOT ESTABLISHED** |
| Continue as a comparative interoperability/conformance research project | **CONDITIONAL GO** |

### 1.3 Recommended research framing

If SOMNIA continues, the most defensible working research question is:

> Can a standards-first conformance layer detect and explain invalid or unsupported restore claims for multi-runtime simulation experiments, while linking native checkpoint payloads, system-package identity, compatibility evidence, branch lineage and workflow provenance using existing standards?

This is a research question, not a claim of novelty. The answer may be “no meaningful contribution exists.” The research must compare against SSP 2.0.1 + FMI 3.0.2 + HLA/native checkpoint mechanisms + RO-Crate/WRROC/PROV, and against relevant implementations and patent claims.

---

## 2. Project intent and scope retained

The repository records the following as the project's research direction:
- Academic research first.
- Open-core direction, with licensing/governance unresolved.
- No AI in the core runtime.
- Possibility Object (PO) retained as a research hypothesis, not a proven novel abstraction.
- SOMNIA Possibility Language (SPL) deferred unless evidence shows a concrete advantage over existing languages and formats.
- Rust runtime and Python tooling are provisional candidates only.
- Living City remains a possible demonstrator domain, not the research contribution.
- Research before implementation; no product/UI development in this phase.

The repository remains the source of truth for decisions and history.

---

## 3. Research areas examined

### 3.1 DEVS and formal simulation semantics

Research examined accessible DEVS formalism literature, atomic/coupled models, transition functions, time advance, output functions, closure under coupling, abstract simulators and Parallel DEVS collision semantics. P-DEVS explicitly addresses simultaneous event and transition collisions and provides a formal basis for parallel/distributed execution.

**Finding:** Executable model definitions, formal state transitions, modularity and hierarchical composition are established prior art. SOMNIA must not claim those capabilities as novel.

**Still limited:** Full primary-source reading of Zeigler 1976, 1984, 1987 and all relevant foundational works was not completed. Some works were reviewed through metadata, abstracts, excerpts or accessible chapters rather than end-to-end full text.

Key repository document: docs/research/DEVS-FULL-REVIEW-001.md.

### 3.2 FMI 3.0.2

The official FMI 3.0.2 state API was examined. An FMU may expose complete internal state get/set and serialization, subject to capability flags. The documented state includes continuous states, iteration variables, parameters, inputs, delay buffers, file identifiers and internal status. Serialization portability is constrained; same-FMU/same-platform is the safe baseline, while cross-platform/version behavior depends on implementation.

FMI co-simulation does not prescribe the complete master/importer algorithm. The importer must manage its own scheduler, communication point, step sizes, buffers, time mapping, clocks/events, solver state, RNG and external inputs.

**Finding:** Local model state capture/restore is established, but it does not by itself solve a global distributed co-simulation snapshot.

Key repository documents:
- docs/research/FMI-3.0.2-STATE-COMPATIBILITY-REVIEW.md
- docs/research/FMI-HLA-COSIM-CHECKPOINT-INTEROPERABILITY-001.md

### 3.3 Modelica, SSP and systems engineering standards

Modelica 3.6 defines heterogeneous equation-based models, connectors, events, synchronous semantics, state machines and units.

SSP 2.0.1 is the strongest new overlap finding. It defines tool-independent system structure and parameterization, packages interconnected simulation components, supports FMUs and Modelica, hierarchical composition, parameters, units, variants, URI resource references, metadata, signatures, traceability and layered extensions. SSP explicitly leaves some execution-specific solver/master settings to layered standards.

SysML v2/KerML provide formal systems-modeling semantics and APIs. AAS provides asset/submodel semantics and APIs. OpenUSD provides layered 3D scene composition and variants.

**Finding:** Do not invent a new general model package, system composition language, asset model or scene/world description. SSP should be the baseline for simulation-system structure.

Key repository document: docs/research/SSP-SYSML-AAS-OPENUSD-REVIEW-001.md.

### 3.4 HLA, RTIs and distributed snapshots

The research examined IEEE 1516-2025 family material, HLA federation save/restore, RTI product documentation, distributed consistent snapshots and Time Warp rollback. HLA defines federation save/restore services; the distributed snapshot literature defines global-state consistency; optimistic simulation rollback is established.

RTI capabilities differ. Portico's reviewed IEEE 1516-2010 Java API marks key federation save/restore methods unsupported; OpenRTI marks save/restore unavailable; MAK lists multiple HLA editions but the reviewed public pages did not provide a save-payload compatibility matrix; NASA TrickHLA has application checkpoint hooks. These claims are version/interface-specific and no product tests were performed.

**Finding:** HLA save/restore and distributed rollback are established. RTI edition support does not imply a working, portable restore implementation.

Key repository documents:
- docs/research/HLA-CHECKPOINT-ROLLBACK-REVIEW-001.md
- docs/research/DISTRIBUTED-SNAPSHOT-ROLLBACK-REVIEW-001.md
- docs/research/RTI-PRODUCT-CHECKPOINT-COMPATIBILITY-001.md
- docs/research/HLA-FEDERATE-BUILD-COMPATIBILITY-001.md

### 3.5 Heterogeneous co-simulation and checkpoint interoperability

The research examined FMI/HLA integration boundaries, native checkpoint payload formats, process-level checkpointing, solver restart and RTI products. FMI local state, HLA federation state and simulator-native state are not interchangeable. A global checkpoint must include a consistent cut and all state owned by the coordinator, participants, scheduler, queues, communication channels and external interfaces.

A new direct prior-art disclosure was identified: US20250068813A1, “Co-simulation supporting save and restart of diverse simulators.” It describes coordinated save/restart of cycle-based and event-based simulators from coordinated checkpoint/snapshot states.

**Finding:** “Heterogeneous simulator checkpoint coordination” is not a defensible novelty claim on its own. A potential contribution must be more specific and empirically differentiated.

Key repository documents:
- docs/research/SIMULATION-CHECKPOINT-FORMATS-AND-INTERCHANGE-001.md
- docs/research/PATENT-PRIOR-ART-SCREEN-001.md

### 3.6 Digital twins and simulation orchestration

The review distinguished operational twin middleware (Ditto, AWS TwinMaker), asset information (AAS/BaSyx), context data (FIWARE/NGSI-LD), 3D scene systems (OpenUSD/Omniverse), and simulation orchestration (mosaik, HELICS, OMSimulator, Ptolemy II).

The 2024 open-source digital-twin survey and 2025 runtime-composition literature show a fragmented ecosystem: not every digital-twin platform includes an execution engine, and model integration, semantic interoperability, orchestration and reuse remain challenges. However, these challenges are already actively researched and implemented by existing frameworks.

**Finding:** A digital-twin platform is not an appropriate novelty framing. SOMNIA must target a narrow, measurable conformance issue if one remains.

Key repository document: docs/research/DIGITAL-TWIN-AND-ORCHESTRATION-REVIEW-001.md.

### 3.7 Causal and probabilistic programming

OMEGAC and adjacent structural causal model/probabilistic programming literature were examined. Causal interventions and counterfactual inference have formal semantics in prior art. A scenario fork or branch is not automatically a causal counterfactual.

**Finding:** SOMNIA should use precise language: scenario fork, replay variant, intervention, and causal counterfactual are distinct.

Key repository document: docs/research/CAUSAL-PROBABILISTIC-SYSTEMS-REVIEW.md.

### 3.8 Workflow provenance and research artifact packaging

RO-Crate, WRROC, CWL, CWLProv and W3C PROV were examined. These already provide workflow/run provenance, entities, activities, agents, inputs, outputs, software, files, logs and package structure. RO-Crate allows extension vocabularies. WRROC profiles cover process, workflow and provenance run crates.

**Finding:** A new generic provenance format is not justified. Use existing profiles and add a small extension vocabulary only if multiple implementations need common mandatory semantics.

Key repository documents:
- docs/research/WORKFLOW-PROVENANCE-REVIEW.md
- docs/research/WRROC-CWLPROV-COMPARISON-001.md
- docs/research/WRROC-CHECKPOINT-BRANCH-METADATA-FIT-001.md

### 3.9 Content addressing and reproducible builds

Git, IPFS/Merkle DAGs, Nix, Bazel and Reproducible Builds were reviewed. Immutable content identity, dependency closure, hermetic build concepts and reproducible build controls are established.

**Finding:** A hash/digest or immutable identifier is not a novel feature. Integrity, authenticity, semantic equivalence and reproducibility must remain separate concepts.

Key repository document: docs/research/CONTENT-ADDRESSING-REPRODUCIBLE-BUILDS-REVIEW.md.

### 3.10 Experiment management

DVC Experiments and MLflow Tracking provide run/experiment identity, parent baselines, parameter and metric capture, artifact tracking, experiment comparison and restoration of project changes. These systems are strong baselines for experiment management, though they do not automatically guarantee simulator runtime state restoration.

**Finding:** Do not claim novelty for generic run records, branch lineage, experiment comparison or artifact management.

Key repository document: docs/research/EXPERIMENT-REPRODUCIBILITY-REVIEW-001.md.

---

## 4. Prior-art comparison and claim disposition

| Proposed SOMNIA claim | Strong prior art | Disposition |
|---|---|---|
| First-class executable model object | Modelica, FMI, DEVS, AnyLogic, Ptolemy | Not novel |
| Formal transition semantics | DEVS, Modelica, Ptolemy | Not novel |
| Hierarchical modular composition | DEVS, Ptolemy, FMI, SSP | Not novel |
| Tool-independent simulation system package | SSP 2.0.1 | Not novel |
| Model/asset digital twin | Ditto, TwinMaker, AAS, FIWARE | Not novel |
| 3D world/scene composition | OpenUSD/Omniverse | Not novel |
| Local model state save/restore | FMI 3.0.2 and native simulators | Not novel |
| Federation save/restore | HLA | Not novel |
| Distributed consistent snapshots | Chandy–Lamport and rollback recovery literature | Not novel |
| Heterogeneous simulator save/restart | IBM US20250068813A1 and co-simulation literature | Not novel as a broad concept |
| Scenario branches/experiment variations | DVC, AnyLogic, event sourcing, OMEGAC | Not novel as a broad concept |
| Causal counterfactuals | SCM and OMEGAC | Not novel |
| Workflow/run provenance | PROV, RO-Crate, WRROC, CWLProv | Not novel |
| Content-addressed artifacts | Git, IPFS, Nix, Bazel | Not novel |
| Experiment tracking and metrics | DVC, MLflow and simulation platforms | Not novel |
| Cross-standard conformance checks for restore completeness/compatibility/lineage | Adjacent standards exist; exact integrated gap not yet tested | Unproven |
| A new computing category | No defensible evidence | Reject |

---

## 5. Formal model status

The repository contains a proposed PO model and a more refined separation into:
- Model Artifact;
- Execution Record;
- State Snapshot;
- Event Record;
- Branch Record;
- Composition Record;
- Experiment Record.

This separation is conceptually useful because definitions, executions, immutable snapshots and derived branches have different identities and lifecycles. However, the model remains a proposal. It has not been proven necessary or superior to a direct mapping onto SSP + runtime-specific records + PROV.

A proposed execution state includes runtime-specific state, time, event queues, random state and logs. It must not be treated as a universal mathematical state tuple across all simulation paradigms. Continuous-time/hybrid systems, DEVS, process networks and federations have different execution semantics.

Reproducibility must be expressed in bounded levels: artifact integrity, environment reconstruction, input replay, state restoration, strict replay, semantic replay and statistical reproducibility.

---

## 6. Candidate conformance requirements

The newly drafted SRS proposes a standards-first layer that:
- imports SSP system packages;
- records digests and dependency identity;
- discovers adapter/runtime capabilities;
- references native checkpoint payloads;
- declares checkpoint scope, logical time and consistency model;
- records scheduler/message/external-I/O state or explicitly reports omissions;
- records compatibility identifiers and restore outcome;
- records branch parent/snapshot/delta/RNG policy;
- exports RO-Crate/WRROC/PROV;
- separates provenance validation from restore validation.

The architecture proposes a local CLI/library, pluggable adapters and a validator. It explicitly rejects a new simulator, universal opaque checkpoint binary, broad model language, cloud control plane and AI agent at this stage.

These are research specifications, not an implementation authorization.

---

## 7. Evaluation plan

A valid evaluation must compare the proposed layer against the strongest baseline:

**Baseline:** SSP 2.0.1 + FMI 3.0.2/native state APIs + HLA or another orchestration mechanism + WRROC/RO-Crate/PROV + DVC/MLflow where useful.

Candidate workloads:
1. single-runtime deterministic discrete-event model;
2. stochastic agent-based model with explicit RNG state;
3. heterogeneous FMI system packaged in SSP;
4. HLA federation save/restore;
5. multi-runtime coordinated checkpoint with scheduler and in-flight message state;
6. incompatible binary/schema/FOM/runtime restore attempt;
7. missing external input/dependency;
8. branch creation and parent/sibling isolation;
9. replay with changed numerical library/platform;
10. provenance-valid but checkpoint-invalid case.

Metrics:
- restore correctness;
- detection rate for incomplete/incompatible snapshots;
- false rejection/acceptance;
- replay equivalence;
- branch isolation;
- provenance completeness;
- runtime and storage overhead;
- adapter implementation effort;
- diagnostics quality;
- portability across exact runtime versions/platforms.

No measurements have been taken. The existing benchmark protocol remains a plan, not a result. A two-runtime demonstration is the minimum evidence for a cross-runtime claim; independent implementations are needed before proposing a formal profile.

---

## 8. Systematic review status

A structured search plan and log exist. Sources actually examined include official standards/project documentation, accessible peer-reviewed publisher/repository pages, university/institutional sources and selected full-text PDFs.

The following have **not** been completed:
- authenticated Scopus, Web of Science, ACM Digital Library and IEEE Xplore searches;
- saved result exports, deduplication and screening audit trail;
- a complete PRISMA flow with counts and exclusion reasons;
- exhaustive forward/backward citation tracing;
- full-text examination of every foundational DEVS source;
- complete normative audit of all SSP layered standards and all WRROC/CWLProv clauses;
- complete code/API audit of all candidate platforms;
- exhaustive patent-family/CPC/IPC searches across jurisdictions;
- expert review by simulation, distributed-systems, standards and patent specialists.

Therefore this report is a **final desk-based synthesis of work performed**, not a completed PRISMA systematic review or final publishable novelty opinion.

---

## 9. Legal, governance and publication status

The repository's open-core direction is not yet a legal/governance decision. The starter Apache-2.0 license is provisional. Remaining legal work includes:
- verify all dependencies and standard/specification license compatibility;
- decide contributor license agreement or developer certificate of origin policy;
- define ownership of contributions and research outputs;
- establish governance and open-core boundaries;
- review trademark/name availability;
- obtain professional patent landscape and freedom-to-operate advice before commercialization;
- distinguish patent novelty from academic novelty and engineering value.

No legal advice is provided by this report.

Academic publication should not begin with a claim that SOMNIA is a new computing category. If a narrow contribution survives the systematic review and prototype, write a paper around the exact research question, baseline, method, measurements and limitations. If not, publish a negative/landscape study only if it meets the relevant scholarly standard and contributes useful synthesis.

---

## 10. Final recommendation

1. Preserve the broad Possibility Computing thesis as rejected on current evidence.
2. Do not start a new general-purpose simulator or language.
3. Treat SSP 2.0.1 as the primary system-package baseline.
4. Treat the IBM patent publication as directly relevant prior art; do not make legal conclusions from its Google Patents record.
5. Complete institutional database searches and the formal patent landscape before claiming the review is exhaustive.
6. If research continues, test the narrow SECL hypothesis with two real runtimes and a strong baseline.
7. If no measurable gap remains, close the project as a research proposal or reframe it as an interoperability/benchmarking study rather than forcing novelty.

**Bottom line:** SOMNIA is not yet justified as a new simulation paradigm or platform. The only responsible path is a tightly bounded standards-first conformance experiment, and even that remains conditional. The possibility that the correct final result is “do not build SOMNIA as originally conceived” must remain open.

---

## 11. Repository documents added or updated in this research pass

New:
- docs/research/DIGITAL-TWIN-AND-ORCHESTRATION-REVIEW-001.md
- docs/research/SSP-SYSML-AAS-OPENUSD-REVIEW-001.md
- docs/research/EXPERIMENT-REPRODUCIBILITY-REVIEW-001.md
- docs/research/PATENT-PRIOR-ART-SCREEN-001.md
- docs/specifications/SRS-001-CANDIDATE-CONFORMANCE-LAYER.md
- docs/architecture/LOGICAL-ARCHITECTURE-001.md

Earlier research documents remain listed in docs/CURRENT_STATE.md and the research bibliography.

## 12. Final status statement

M1 is **not fully closed** because the authenticated database review, complete foundational-source audit, exhaustive patent landscape, independent expert review and empirical tests remain outstanding. This report is the final desk-based synthesis of accessible research completed to date. It must not be represented as proof of novelty, patentability, implementation feasibility or scientific validation.
