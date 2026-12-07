# PRIOR-ART REVIEW 001 — Initial Evidence-Based Landscape Assessment

**Status:** Initial structured review; not exhaustive systematic literature review  
**Review date:** 2026-12-07

## Executive conclusion

Current evidence does **not** justify claiming Possibility Computing is a new computing category or that a Possibility Object (PO) is a wholly new computational abstraction.

Substantial overlap exists:
- FMI standardizes exchangeable executable model packages, multiple execution interfaces, state handling and state serialization capabilities.
- DEVS formalizes discrete-event state, transitions, time advance, atomic/coupled models and hierarchical composition.
- Modelica formalizes object-oriented, equation-based, heterogeneous multi-domain models.
- IEEE HLA standardizes interconnection/federation of interacting simulations.
- OMEGAC defines probabilistic counterfactual intervention semantics.
- Event sourcing supports immutable event histories, point-in-time reconstruction and what-if replay.
- Persistent data structures retain historical versions through structural sharing.
- W3C PROV standardizes provenance; PROV-CONSTRAINTS specifies valid provenance histories.
- SHACL validates graph data against declarative shapes.
- NetLogo and Mesa support agent-based simulation, scheduling and experimentation.

This does not require abandoning SOMNIA. It means individual capabilities cannot be presented as novel. A possible research opportunity is a narrowly defined integration: **portable, versioned simulation experiment artifacts with explicit execution contracts, branch/replay lineage, conformance validation and restricted composition across heterogeneous model runtimes**. This remains a hypothesis; FMI, HLA and scientific workflow systems may already solve much of it.

**Recommendation:** Continue research, narrow the claim, defer SPL and broad category claims. Treat SOMNIA initially as a research specification/prototype for a reproducible simulation-artifact and scenario-management layer unless stronger evidence supports a different direction.

## Findings by area

### FMI
**Sources:** FMI 3.0 official specification (2022-05-10); FMI 3.0.2 official version page (2024-11-27).

FMI defines a standardized container/interface for exchanging dynamic models. It distinguishes Model Exchange (importer supplies solver), Co-Simulation (coupled simulation tools/models) and Scheduled Execution (importer scheduler activates model partitions). It covers variables, units, time advancement, state-machine semantics, complete FMU state get/set and state serialization capabilities.

**Overlap:** executable packages, interfaces, model metadata, units, execution state capture/restore and coupling.

**Possible distinction:** FMI is principally a model-exchange/execution interface, not a general experiment ontology for named branches, interventions, provenance graphs and result lineage. Yet its state APIs can underpin fork-like workflows. It is a mandatory baseline.

**Consequence:** SOMNIA cannot claim executable packaging, state capture or co-simulation as new. Investigate whether a layer above FMI can provide portable branch identity, provenance-complete experiments and replay conformance.

### DEVS
DEVS represents discrete-event systems with input/output/state sets and transition/time functions. Classic atomic models define internal/external transitions, output and time advance; Parallel DEVS adds confluent transition handling. Coupled models connect atomic or coupled components hierarchically.

**Overlap:** formal executable semantics, event scheduling, state transitions, interfaces and composition.

**Possible distinction:** DEVS is a formalism and simulation protocol family, not a universal portable artifact/branch/provenance platform. Nevertheless, it proves rigorous model composition is not new.

**Consequence:** Specify how SOMNIA relates to DEVS; prefer an adapter over a competing discrete-event formalism. Foundational Zeigler works still need full review.

### Modelica
**Source:** Modelica Language Specification 3.6, Modelica Association, 2023-03-09.

Modelica is an object-oriented language for large, complex, heterogeneous systems. It uses differential, algebraic and discrete equations and specifies connectors, units, state machines, packages, functions and language semantics.

**Overlap:** reusable model components, multi-domain composition, units and executable semantics.

**Consequence:** SPL would duplicate substantial language work. Do not build SPL unless a concrete requirement cannot be met by an existing language plus manifest/API.

### Digital twins and systems of systems
**Source:** David et al., “Interoperability of Digital Twins: Challenges, Success Factors, and Future Research Directions,” ISoLA 2024, NIST publication record.

Interconnected, aggregated and hierarchical digital twins raise interoperability challenges. A 2025 systematic review abstract on dynamic system-of-systems composition reports challenges in heterogeneity, orchestration, interoperability and evaluation benchmarks; full paper review remains pending.

**Overlap:** complex-system models, federation, interoperability and composition.

**Consequence:** SOMNIA should not position itself as another digital-twin platform. Synthetic worlds differ from physical twins, but that alone is not novelty.

### IEEE HLA
**Sources:** IEEE SA official pages for IEEE 1516-2025, 1516.1-2025 and 1516.2-2025.

HLA is an integrated architecture for interconnecting interacting simulations. The 2025 framework/rules define federates and federations; 1516.1 defines runtime infrastructure services/interfaces; 1516.2 defines object-model-template format and syntax.

**Consequence:** HLA is a mandatory baseline for claims about independent simulation composition. Investigate adapters rather than reimplementing federation services.

### Counterfactual programming
**Source:** Tavares et al., “A Language for Counterfactual Generative Models,” ICML 2021, PMLR 139:10173–10182.

OMEGAC is a probabilistic programming language with a formally defined intervention operator for counterfactual inference.

**Critical distinction:** a scenario branch is not causal counterfactual inference. A branch reruns a model under changed inputs. A causal counterfactual requires a causal model and semantics for conditioning on evidence and intervening on mechanisms/variables.

**Consequence:** distinguish scenario fork, replay variant, intervention and causal counterfactual. Do not claim counterfactual reasoning without causal semantics.

### Event sourcing
**Sources:** AWS Prescriptive Guidance and Microsoft Azure Architecture Center event-sourcing patterns.

Event sourcing stores ordered state-changing events, enabling audit, point-in-time reconstruction and what-if scenarios by modifying events during replay. Snapshots reduce replay cost but introduce storage, versioning and consistency concerns. External I/O and side effects must be captured or isolated.

**Consequence:** history, replay, snapshots and what-if workflows are not individually novel. SOMNIA needs simulation-specific semantics and a replay envelope, not a new event-log concept.

### Persistent data structures
**Source:** Driscoll, Sarnak, Sleator & Tarjan, “Making Data Structures Persistent,” JCSS 38(1), 1989, pp. 86–124, DOI 10.1016/0022-0000(89)90034-2.

Persistence retains access to old versions after updates. This is an established implementation technique for branching, not a new SOMNIA contribution. Benchmark structural sharing, copy-on-write, snapshots and event reconstruction.

### Provenance
**Sources:** W3C PROV-DM, PROV Overview, PROV-O and PROV-CONSTRAINTS.

PROV models entities, activities, agents, derivations, responsibility, bundles and collections. PROV-O maps the model to OWL2. PROV-CONSTRAINTS defines consistency rules, including typing and event-order constraints, and validity/equivalence checking.

**Consequence:** reuse/map to PROV rather than invent a generic provenance vocabulary. Add only simulation-specific extension terms where necessary.

### SHACL
**Source:** W3C SHACL Recommendation.

SHACL validates RDF graphs against declarative shapes and produces validation reports. It is useful for metadata, graph and structural constraints, but does not establish execution semantics or arbitrary semantic equivalence.

### Agent-based modelling
**Sources:** official NetLogo 7.0.4 documentation and Mesa stable documentation.

NetLogo is a mature programmable simulation environment. Mesa supports agents, activation patterns, event scheduling, space, data collection, visualization, parameter sweeps and scenario comparison.

**Consequence:** use these as Living City baselines or integration candidates. A city simulation is not a differentiating contribution.

### VVUQ
**Source:** ASME official VVUQ standards overview.

Keep separate:
- Verification: does the computational model implement its mathematical description?
- Validation: does it represent the intended real-world application for the stated use?
- Uncertainty quantification: how uncertain inputs/parameters/model forms affect outputs?

Structural validation does not establish scientific validity.

## Comparative matrix (initial and evidence-limited)

| System | Representation / semantics | State and branch support | Composition | Provenance / validation |
|---|---|---|---|---|
| FMI 3.x | FMU package; ME, CS, SE | State get/set and serialization where supported; branch manager not central | Standard interfaces and co-simulation | Metadata, units, capabilities |
| DEVS | Formal atomic/coupled models and transition/time functions | Simulator-dependent checkpointing | Hierarchical coupling intrinsic | Formal semantics; provenance not central |
| Modelica 3.6 | Object-oriented equation-based language | Tool/runtime-specific | Connectors, classes, multi-domain models | Language spec; tool validation |
| IEEE HLA 2025 | Federation object models and federates | Runtime/federate-dependent | Distributed federation | Object-model templates |
| OMEGAC | Probabilistic programs | Program/runtime-specific | Language-level | Formal causal/counterfactual semantics |
| Event sourcing | Event stream and projections | Event log, snapshots, replay | Usually application/service integration | Audit trail; application-defined semantics |
| Persistent structures | Versioned data structures | Historical versions retained | Not model composition | Not a provenance standard |
| W3C PROV | Entities, activities, agents | Describes derivation history | Interchange vocabulary | Provenance constraints |
| W3C SHACL | RDF graphs and shapes | Input graphs immutable during validation | Graph validation | Declarative validation reports |
| NetLogo / Mesa | Agent-based models | Platform/application-specific | Model ecosystem | Data collection/experiment tooling |
| Ptolemy II | Actor-oriented heterogeneous models | Tool-dependent | Hierarchical composition of heterogeneous semantics | Framework-level semantic composition |

A missing feature in this table is not proof of absence. This is not a complete feature audit or benchmark.

## Claims already contradicted by prior art

- First-class executable models are new — contradicted by modelling languages, standards and platforms.
- Formal model execution semantics are new — contradicted by DEVS, Modelica and FMI.
- Independent simulation composition is new — contradicted by DEVS, FMI, HLA and Ptolemy II.
- State save/restore is new — FMI 3.x includes state APIs.
- Alternate histories/what-if replay are new — event sourcing and OMEGAC cover related forms.
- Persistent versions are new — contradicted by persistent data-structure research.
- Generic provenance is new — contradicted by W3C PROV.
- Declarative graph validation is new — contradicted by SHACL.

## Candidate gap (not yet proven)

Can a portable experiment-artifact layer connect immutable model/dependency identity, execution contracts, snapshots, event histories, scenario branches, explicit interventions, result artifacts and PROV-compatible lineage across heterogeneous runtimes, while making replay and composition claims testable?

Candidate contribution statement:

> SOMNIA investigates a portable, provenance-aware simulation experiment artifact and conformance layer connecting model identity, execution contracts, snapshots, event histories, scenario branches and explicit composition mappings across heterogeneous model runtimes.

This remains a hypothesis. It may be narrowed or rejected after systematic review and baseline implementation.

## Remaining work

Not completed: reproducible database searches across ACM/IEEE/Scopus/Web of Science; citation chaining; full foundational DEVS literature review; clause-level FMI 3.0.2 audit; detailed audits of AnyLogic, Repast, SimPy, Simulink, OpenModelica, Dymola, Ptolemy II and HLA implementations; workflow provenance (RO-Crate/CWL/Nextflow/Snakemake); causal/probabilistic programming beyond OMEGAC; content-addressed storage/Merkle DAGs; legal/licensing review; prototype, formal proof, benchmark and independent peer review.