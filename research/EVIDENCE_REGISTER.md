# SOMNIA Evidence Register — Initial Review

**Review date:** 2026-12-07  
**Status:** Initial verified-source register; not exhaustive.

| ID | Source | Metadata | Material examined | Evidence and limitation |
|---|---|---|---|---|
| E-001 | FMI 3.0 Specification | Modelica Association, 2022-05-10 | Official specification contents and interface/state sections | ME/CS/SE, time, units, state machine and state get/set/serialization. Full 3.0.2 clause audit pending. |
| E-002 | FMI 3.0.2 | Modelica Association, 2024-11-27 | Official version page | Version metadata verified; normative clause audit pending. |
| E-003 | Modelica Language Specification 3.6 | Modelica Association, 2023-03-09 | Official specification preface and contents | Heterogeneous equation-based language; connectors, units and state machines. Not read end-to-end. |
| E-004 | PROV-DM | W3C Recommendation, 2013-04-30 | Official abstract and model page | Entities, activities, agents, derivations, bundles and collections. |
| E-005 | PROV Overview | W3C Note, 2013-04-30 | Official overview | PROV family and document roles. |
| E-006 | PROV-O | W3C Recommendation, 2013-04-30 | Official abstract | OWL2 ontology encoding of PROV-DM. |
| E-007 | PROV-CONSTRAINTS | W3C Recommendation, 2013-04-30 | Official abstract/validity summary | Valid histories, event ordering, typing, normalization and equivalence. |
| E-008 | SHACL | W3C Recommendation, 2017-07-20 | Official abstract and validation sections | RDF graph validation against shapes and reports. |
| E-009 | OMEGAC | Tavares et al., ICML 2021, PMLR 139:10173–10182 | Publisher abstract and citation record | Probabilistic language with formal counterfactual intervention operator; full paper still to read. |
| E-010 | NIST digital-twin interoperability | David et al., ISoLA 2024 | NIST record and PDF landing/abstract | Interconnected twins and interoperability challenges; panel-discussion paper. |
| E-011 | IEEE HLA 1516-2025 | IEEE SA, published 2025-05-14 | Official standard page | Framework/rules for federates/federations; normative text not inspected. |
| E-012 | IEEE HLA 1516.1-2025 | IEEE SA, published 2025-08-21 | Official standard page | RTI services and federate interfaces; abstract/metadata only. |
| E-013 | IEEE HLA 1516.2-2025 | IEEE SA, published 2025-08-01 | Official standard page | Object Model Template format/syntax; abstract/metadata only. |
| E-014 | xDEVS user's manual | xDEVS project documentation | Formalism description | Parallel DEVS, atomic/coupled models and transition/time functions. Foundational source audit pending. |
| E-015 | Mesa stable docs | Project Mesa | Getting-started guide | Agents, activation, scheduling, space, data collection and parameter sweeps. |
| E-016 | NetLogo 7.0.4 docs | NetLogo project | Official landing page | Mature programmable simulation environment; detailed feature audit pending. |
| E-017 | Event sourcing pattern | AWS Prescriptive Guidance | Official pattern page | Event history, audit, point-in-time reconstruction and what-if replay; engineering guidance. |
| E-018 | Event sourcing pattern | Microsoft Azure Architecture Center | Official pattern page | Replay, snapshots and event versioning; engineering guidance. |
| E-019 | Persistent data structures | Driscoll, Sarnak, Sleator & Tarjan, JCSS 38(1), 1989, pp. 86–124; DOI 10.1016/0022-0000(89)90034-2 | Publisher abstract and reprint opening | Historical versions and persistent structures; detailed algorithms/proofs pending. |
| E-020 | Ptolemy II actor-oriented composition | Liu et al., IEEE Transactions on Control Systems Technology | Publisher abstract | Heterogeneous actors/frameworks and hierarchical composition; full paper pending. |
| E-021 | ASME VVUQ | ASME standards overview | Official standards page | Verification/validation/UQ distinctions and relevant standards list; individual standards not acquired. |
| E-022 | Runtime composition in dynamic SoS | 2025 systematic review | Publisher abstract only | Reports 80 selected studies from 1,774 screened and identifies composition/interoperability challenges; abstract only. |
| E-023 | Systems of Digital Twins | Digital Engineering, May 2026, DOI 10.1016/j.dte.2026.100100 | Search-result abstract only | Review and formal framework; full paper pending. |
| E-024 | Digital Twins Across Domains | Wooley, Dimson & Bitencourt, Systems Engineering 29(4), 2026, 766–788; DOI 10.1002/sys.70049 | Search-result abstract only | Umbrella review of 79 systematic reviews; full paper pending. |

## Integrity notes

Official normative sources were preferred where accessible. IEEE pages establish authoritative scope and metadata, but full normative text was not available. Abstract-only sources are explicitly marked and must not be represented as fully reviewed. This is an evidence inventory, not a PRISMA systematic-review record or quality ranking.

## 2026-12-07 extended review additions

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-025 | Zeigler, *Theory of Modelling and Simulation* (1976) | Google Books metadata and contents | Foundational book identity/contents confirmed; full book not read. |
| E-026 | Zeigler, “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames” (1984), DOI 10.1080/03081078408934871 | Publisher record/abstract | Seminal formalism scope and bibliographic metadata. |
| E-027 | Vangheluwe, “The DEVS Formalism” | Full accessible PDF sections: atomic, coupled, closure, abstract simulator, P-DEVS | Detailed secondary formal exposition read; not primary 1976 source. |
| E-028 | Goldstein, Wainer & Khan, “The DEVS Formalism” (2013) | Full accessible chapter opening and formal overview | DEVS origin and worked-example exposition. |
| E-029 | Chow, “Parallel DEVS” (1996) | Accessible PDF excerpts | Simultaneous event/confluence motivation; full article review incomplete. |
| E-030 | Zeigler, Kewley & Wainer, Computers 14(12), 514 (2025), DOI 10.3390/computers14120514 | Full article page sections/abstract | Modern DEVS interoperability and FMI/HLA relationship; conflicts of interest disclosed by authors. |
| E-031 | FMI 3.0.2 normative specification | Full official HTML opened; state API, capabilities, lifecycle and compatibility sections inspected | Same FMU/same platform guarantee; cross-platform/version state portability implementation-dependent. |
| E-032 | OMEGAC, Tavares et al. ICML 2021 | Full 10-page accessible PDF inspected across semantics, probabilistic constructs, examples, limits and refs | Formal do semantics and conditioning/intervention order; variable-binding limitation. |
| E-033 | RO-Crate 1.2/1.3 | Official introduction/metadata/version navigation | JSON-LD research artifact packaging; no simulator semantics. |
| E-034 | Workflow Run RO-Crate | Official profile overview/requirements and Leo et al. 2024 publication abstract | Workflow run provenance across systems; full article/profile clause audit incomplete. |
| E-035 | CWL | Official specification landing page and 2022 CACM citation | Portable command-line workflow descriptions; not model dynamics. |
| E-036 | CWLProv | Official profile repository and PubMed publication abstract | BagIt + Research Object + W3C PROV workflow provenance. |
| E-037 | IPFS Merkle DAG/CID docs | Official docs | Content-derived identifiers and immutable Merkle DAG structure. |
| E-038 | Nix derivations/building | Official manual pages | Declared build inputs/outputs, content-addressed store and determinism focus. |
| E-039 | Bazel hermeticity/remote cache | Official docs | Declared action inputs/outputs/environment and cache model. |
| E-040 | Reproducible Builds/SOURCE_DATE_EPOCH | Official docs/specification | Timestamps, randomness and environment as nondeterminism sources. |
| E-041 | AnyLogic snapshot docs | Official documentation, serialization/caveat sections | Professional snapshots, Java serialization, static/external-resource limitations. |
| E-042 | AnyLogic experiment docs | Official docs | Parameter variation, Monte Carlo, replications, optimization. |
| E-043 | Repast Simphony Reference Manual | Official batch-run/parameter-sweep section | Batch sweeps and randomSeed behavior. |
| E-044 | SimPy 4.1.2 environments/monitoring | Official docs | run/peek/step and event tracing; no generic checkpoint API established from reviewed pages. |
| E-045 | Simulink Save State Information | Official R2026b doc | State logging, final states and operating-point initial state. |
| E-046 | OpenModelica User Guide | Official guide capability table | FMI 3.0 state serialization capabilities listed; 3.0.2 support surfaced as experimental in guide. |
| E-047 | Ptolemy II | Official project overview and Cambridge formal semantics abstract | Heterogeneous directors/MoCs and hierarchical composition. |
| E-048 | Gen | MIT technical report metadata/abstract and PLDI bibliographic record | Programmable inference; full technical report not read in this session. |
| E-049 | Stan | JSS article record and official reference manual overview | Statistical probabilistic programming and Bayesian inference; not native general counterfactual semantics. |
| E-050 | Pyro | Official inference documentation | SVI and inference framework; overview only. |
| E-051 | Pearl, “An Introduction to Causal Inference” | PMC article discovery/abstract/sections | SCM and counterfactual framework; full mathematical derivations not reviewed here. |

Evidence levels remain source-specific: full PDF/spec sections read do not imply every cited work or implementation was fully audited.


## 2026-12-07 — HLA, distributed snapshots and provenance profile audit

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-052 | IEEE 1516.1-2025 HLA Federate Interface Specification | Accessible full-text copy inspected around federation save/restore, state machine, time management, Flush Queue, optimistic logical time and retraction services; official IEEE catalogue verified edition/scope | HLA federation-wide save/restore coordinates federates and preserves undelivered RTI messages; restore requires same count per federate type; cross-RTI restore is not required. Technical copy was hosted outside IEEE; licensed official text should be checked before thesis quotation. |
| E-053 | IEEE 1516-2025 HLA Framework and Rules | Official IEEE SA catalogue page | Current framework/rules edition and HLA scope verified; full normative text not inspected. |
| E-054 | Chandy and Lamport, “Distributed Snapshots” (1985), DOI 10.1145/214451.214456 | Accessible full paper inspected across assumptions, process/channel state, marker protocol and recorded-state properties | FIFO/error-free finite-delay channels; snapshot includes process and in-transit channel state; paper explicitly identifies checkpointing as an application. |
| E-055 | Elnozahy et al., “A Survey of Rollback-Recovery Protocols in Message-Passing Systems” (2002), DOI 10.1145/568522.568525 | Abstract and accessible opening/summary | Taxonomy of coordinated, uncoordinated, communication-induced checkpointing and pessimistic/optimistic/causal logging; not read end-to-end. |
| E-056 | Jefferson, “Virtual Time” (1985), DOI 10.1145/3916.3988 | Accessible full-text excerpts and bibliographic record | Time Warp, optimistic event execution, rollback and antimessages; not a complete reproduction of all proofs/implementation details. |
| E-057 | Santoro and Quaglia, “Transparent State Management for Optimistic Synchronization in the HLA” (2006), DOI 10.1177/0037549706065350 | Publisher abstract and technical summary | MASM RTI-side checkpoint/recovery architecture; abstract reviewed, full paper not acquired. |
| E-058 | WRROC Process Run Crate 0.6 | Official profile page, requirements and examples | Process-level provenance, software identity, CreateAction, inputs/outputs, timing/status. |
| E-059 | WRROC Workflow Run Crate 0.6 | Official profile page, requirements and examples | Workflow entity, run action, FormalParameter, environment variables, logs and workflow inputs/outputs. |
| E-060 | WRROC Provenance Run Crate 0.6 | Official profile page, requirements and examples | Step-level CreateAction/ControlAction/HowToStep, nested workflows, resource-usage PropertyValue and failure semantics. |
| E-061 | CWLProv repository | README, BagIt, Research Object and PROV profile documents | BagIt packaging, checksums, RO manifest, arcp identifiers, primary PROV-N trace, workflow/step activities and content-addressable payload recommendation. |
| E-062 | Leo et al. (2024), “Recording provenance of workflow runs with RO-Crate,” PLOS ONE 19(9), e0309210 | Official WRROC citation and companion crate metadata; full paper not read in this pass | Publication and mapping companion identified; profile review is based on normative/current project pages. |
| E-063 | Khan et al. (2019), “Sharing interoperable workflow provenance,” GigaScience 8(11), giz095 | CWLProv repository citation and bibliographic record | Publication identified; full paper not read in this pass. |



## 2026-12-07 — RTI products, build compatibility, FMI/HLA and checkpoint interchange

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-064 | MAK RTI 5.0.1 specifications and capabilities | Official product/release page and capability page; HLA editions, compatibility claims and service scope | 5.0.1 lists HLA 1.3, IEEE 1516, HLA Evolved and HLA 4; vendor claims full service support, but public material reviewed does not give an explicit save/restore payload compatibility matrix. Do not claim tested checkpoint compatibility. |
| E-065 | Portico IEEE 1516-2010 Java API status | Official Portico API support matrix and service-level table | Explicitly marks Request Federation Save/Restore and several save/restore RTI Ambassador methods unsupported, while some federate callbacks are supported. Direct negative evidence for this specific interface; not generalized to every build/binding. |
| E-066 | OpenRTI | Public project README feature matrix | Federation Management Save/Restore explicitly marked unavailable. |
| E-067 | NASA TrickHLA | Release notes v3.2.0–3.3.0 | v3.2.2 added generic checkpoint/restore hooks and refactored HLA save/restore services; framework-level evidence, not RTI state portability. |
| E-068 | FMI 3.0.2 + FMI Co-Simulation | Official FMI 3.0.2 state API and co-simulation docs; INTO-CPS foundations paper | FMU state get/set/serialization; same FMU/same platform baseline; importer co-simulation algorithm is outside FMI. FMI state supports reject/repeat and local rollback, not whole distributed federation checkpointing. |
| E-069 | DMTCP, CRIU and simulation restart documentation | Official DMTCP quick start/news, CRIU architecture/support docs, Cirrus checkpoint docs | Process-level and solver/application-level checkpoint formats are runtime-specific; DMTCP 4.0.0 introduced breaking checkpoint-image format; CRIU restore depends on kernel/resources/architecture. |
| E-070 | RO-Crate 1.2 JSON-LD extension guidance | Official specification sections on external terms, @context and profile grouping | RO-Crate explicitly supports custom vocabulary terms and grouping them into profiles. WRROC can carry checkpoint/branch metadata without a new profile; a profile is needed only for standardized mandatory semantics/conformance. |
| E-071 | Mosaik simulator API and scenario docs | Official 3.7.1 docs, including simulator API and scenario lifecycle | Scenario API states simulators cannot be reset to initial state through that method and run can only be called once; no generic checkpoint/restore contract established in reviewed pages. |
| E-072 | OpenRTI / Portico / MAK product comparison | Official public feature matrices and product pages | Demonstrates divergence between HLA API edition support and end-to-end federation save/restore support. No hands-on product test. |

Evidence levels remain source-specific. No RTI or co-simulation stack was installed or exercised; all product capability claims are limited to the public docs and exact interface/version examined.

## 2026-12-07 — Digital twins, SSP, experiment management and patent screen

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-073 | SSP 2.0.1 | Official current specification: overview, use cases, features, extension mechanisms, versioning, content addressing, package, traceability and metadata | SSP packages hierarchical multi-component simulation systems, FMUs/Modelica, parameters, units, variants, resources, metadata, signatures and layered extensions. Does not establish universal runtime snapshot/restore in the core clauses reviewed. |
| E-074 | Modelica Language Specification 3.6 | Official specification overview and equation/event semantics | Modelica defines heterogeneous equation-based models, events, synchronous semantics, state machines and units; strong prior art for general modeling semantics. |
| E-075 | SysML v2 / KerML | Official OMG specification entry and formal document overview | Formal system modeling language/kernel and API/services are established; not a general simulator checkpoint format. |
| E-076 | AAS / Eclipse BaSyx | Official AAS specifications and BaSyx repository/registry documentation | Asset/Submodel semantics, APIs, repositories, registries and operations are established; not a universal numerical solver/federation state format. |
| E-077 | OpenUSD / NVIDIA Omniverse | Alliance for OpenUSD core specification and NVIDIA documentation | Layered scene composition, references, variants, time-sampled attributes and simulation-ready workflows are established; not general scientific run provenance/checkpoint semantics. |
| E-078 | Digital-twin and runtime composition literature | Bors et al. 2024 open-source DT framework survey; 2025 runtime composition SLR DOI 10.1016/j.jss.2025.112661; Reif et al. 2025 expert survey; NISTIR 8620 | Distinguishes data-centric twin platforms from simulation/co-simulation frameworks; identifies interoperability, integration and validation gaps. Some sources reviewed via accessible abstract/selected text, not end-to-end. |
| E-079 | DVC Experiments and MLflow Tracking | Official documentation | Experiment lineage, parent baselines, parameters, metrics, artifacts, run tracking and comparisons are established. Does not automatically guarantee simulator runtime state restoration. |
| E-080 | IBM US20250068813A1, “Co-simulation supporting save and restart of diverse simulators” | Public patent publication, abstract, description and claims 1–18 | Directly discloses coordinated save/restart of cycle-based and event-based simulators from coordinated checkpoint/snapshot states. Google Patents status says pending but disclaims legal-status certainty. Not a legal opinion or FTO assessment. |
| E-081 | USPTO Patent Public Search and WIPO PATENTSCOPE | Official search resource pages and search guidance | Identified as patent search resources. No exhaustive patent family or CPC/IPC search completed. |
| E-082 | PRISMA 2020 | Official statement/checklist overview | Reporting framework identified; SOMNIA has not completed a PRISMA flow or authenticated database searches. |

Evidence levels remain source-specific. No commercial system was installed or benchmarked. No institutional database export or exhaustive patent landscape was produced.

## 2026-12-07 — Additional foundational DEVS, standards, database-access and patent work

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-083 | Kim & Zeigler (1987), “The DEVS Formalism: Hierarchical, Modular Systems Specification in an Object Oriented Framework” | Full 1987 Winter Simulation Conference paper, pp. 559–564 | DEVS-Scheme class architecture, atomic/coupled models, simulator/coordinator processors, kernel models, hierarchy, closure under coupling and isomorphism examined in full. |
| E-084 | Concepcion & Zeigler (1988), “DEVS Formalism: A Framework for Hierarchical Model Development” | Full 14-page IEEE TSE paper | Extended DEVS component model, elapsed-time state, transition functions, generic synchronizer/delay/abstractor/projector/selector/replicator components, coupling and distributed simulation methodology examined. |
| E-085 | Chow (1996), “Parallel DEVS: A Parallel, Hierarchical, Modular Modeling Formalism and its Distributed Simulator” | Full 13-page Transactions of the SCS paper | P-DEVS confluent transition, bags, simultaneous events, INT/EXT/CONF/UN sets, closure under coupling and distributed abstract simulator examined. |
| E-086 | Zeigler (1976), Theory of Modelling and Simulation | Google Books/Open Library metadata and preview status | Full 435-page book not available in current environment; not read in full. |
| E-087 | Zeigler (1984), “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames” | Publisher metadata/abstract and access check | Full article inaccessible. A misattributed ResearchGate PDF was rejected after verifying it was a 2019 book chapter, not the 1984 article. |
| E-088 | Zeigler (1987), “Hierarchical, modular discrete-event modelling in an object-oriented environment” | Publisher metadata/abstract and references | Full article restricted; not read. Do not confuse with Kim & Zeigler 1987 WSC paper. |
| E-089 | SSP 2.0.1 | Official normative clauses 1.2.4, 1.3, 2.1, 2.2, 2.3, 3, 5.1.1 | Confirms core SSP excludes solver/master execution-specific settings; layered standards and annotation/extra-file extension mechanisms; URI references, content addressing and system package. No core universal checkpoint protocol. |
| E-090 | IEEE 1516-2025 family | IEEE SA public standard record | Current 1516-2025 active, supersedes 1516-2010; 1516.1-2025 specifies RTI interfaces. Full normative text is subscription/purchase gated and was not audited clause-by-clause. |
| E-091 | RO-Crate 1.2 Profiles and JSON-LD extension | Official normative pages | Profile vocabulary extensions and JSON-LD contexts are supported; stable versioned URIs and custom DefinedTerm/rdfs:Class/rdf:Property patterns documented. |
| E-092 | WRROC 0.6 profile collection | Official Process Run, Workflow Run and Provenance Run profiles | Confirms three profile granularities and provenance coverage; no runtime checkpoint payload semantics or restore validation contract. |
| E-093 | US8296119B2, “Saving and restarting discrete event simulations” | Public patent abstract, description and claims | Direct prior art for saving process/application-thread state and restarting discrete-event simulations from checkpoint files. |
| E-094 | US8397220B1 / US8856756B2, “Simulation control techniques” | Public patent records and claims/description | SystemC simulation checkpoint with peer processes, user code modules, IPC channels, debugger/visualization connections and resource restoration. |
| E-095 | JP2015121847A, “Distributed Simulation System” | Public patent record and abstract/description | Distributed federate and RTI checkpoint/log restore to a selected destination time; original-language and family legal review remain. |
| E-096 | WO2020146011A1 / US11429379B2 / EP3891613B1 / CN113454606B | Public patent family record and claims | Checkpoint recovery between different compiled executable versions; family has several jurisdictions. Legal scope not assessed. |
| E-097 | US20250068813A1, “Co-simulation supporting save and restart of diverse simulators” | Public patent abstract, description and claims 1–18 | Coordinated restart of cycle-based and event-based simulators from respective native checkpoints/snapshots. Not a universal scientific provenance/checkpoint interchange standard. |
| E-098 | US8276127B2, reverse execution of a simulation | Public patent abstract and claims | Restore prior simulation checkpoint, replay forward and restore prior break/watch point; adjacent prior art for replay/debugging. |
| E-099 | EPO Espacenet and WIPO PATENTSCOPE | Official resource documentation | Global patent search systems and CPC/IPC/keyword/family resources identified. No exhaustive classification/family search executed. |
| E-100 | Runtime experiment environment | Python/container inspection and pip attempt | No SimPy, salabim, Mesa, PyPDEVS, xDEVS, FMPy, PyFMI or OMSimulator bindings preinstalled. pip install SimPy/salabim failed due DNS/package-index network failure. No runtime experiment executed. |
| E-101 | Scopus/WoS/IEEE/ACM search access | Official help/API syntax documentation and browser access attempt | Search syntax documented, but no authenticated institutional session, IEEE API key or export access; no authenticated database query/results claimed. |

Evidence levels remain source-specific. No patent legal opinion, independent expert review, database export or actual two-runtime checkpoint benchmark was produced.


## 2026-12-07 — Research execution update 003

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-102 | GitHub Actions run 47944346680, SOMNIA checkpoint lab | Full workflow job steps and execution log | Docker image built successfully; Python 3.13.18, Mesa 3.5.4 and SerializableSimpy 0.0.3 installed. Both runtime-specific continuation comparisons passed. Single smoke-test run only; not a benchmark or cross-runtime transfer test. |
| E-103 | Mesa 3.5.4 checkpoint smoke test | Actual CI test output and harness | 20-step uninterrupted deterministic baseline matched 7-step checkpoint + restore + 13-step continuation in final agent counter and model-owned PRNG state. Pickle-based same-runtime test. |
| E-104 | SerializableSimpy 0.0.3 checkpoint smoke test | Actual CI test output and harness | Uninterrupted clock trace to time 20 matched checkpoint at time 7 + restore + continuation to time 20. Pickle-based same-runtime test. |
| E-105 | Zeigler, Praehofer and Kim (2000), Theory of Modeling and Simulation, 2nd ed. | Indexed PDF front matter and full table of contents | Full book PDF located; text extraction exposed contents, not chapter text. Not counted as full reading. Contents identify DEVS chapters 4, 6–11, 15 and 17 for targeted reading. |
| E-106 | IEEE SA, IEEE 1516-2025 and IEEE 1516.1-2025 records | Official standard status and summaries | Both active; supersede 2010 editions. 1516.1-2025 describes RTI services/interfaces. Full normative text remains gated and was not audited clause-by-clause. |
| E-107 | FMI 3.0.2 official specification | State and serialization functions/capability flags | Confirms state capture/restore and byte serialization APIs are capability-gated; serialization requires both canGetAndSetFMUState and canSerializeFMUState. |
| E-108 | WRROC 0.6 Process Run and Workflow Run Crate profiles; CWLProv repository | Profile requirements, extension references, scope statements | Confirms provenance profile conformance and workflow/process activity representation; does not define checkpoint byte semantics, global simulation consistency or restore validation. |
| E-109 | Patent family/claim records: WO2020146011A1 and US20250068813A1 | Public claims, family tables and status metadata | WO family lists US11429379B2, EP3891613B1 and CN113454606B. IBM US publication claim 1 covers coordinated restart of cycle-based and event-based simulators from native states. Public aggregators are not legal registers/opinions. |
| E-110 | Scopus, Web of Science, IEEE Xplore and ACM DL help pages | Search syntax and export workflow guidance | Revalidated query/export procedures. No authenticated sessions, result counts, exports, deduplication or PRISMA screening. |
| E-111 | Patent family screen: US8296119B2, US8397220B1/US8856756B2, JP2015121847A, US8276127B2 | Public abstracts, claims and family data | Further confirms prior art around DES restart, SystemC peer-process restoration, distributed federate/RTI restoration and checkpoint-based reverse execution. No official family/prosecution audit or legal opinion. |

Evidence level: E-102–E-104 are observed experimental evidence limited to the stated smoke tests. E-105 is source discovery only. E-106–E-111 are public-source desk research, not full normative or legal review.


## 2026-12-07 — Research execution update 004

| ID | Source | Material examined | Evidence / limitation |
|---|---|---|---|
| E-112 | Zetech University Library e-resources and MyLOFT pages | Current public catalogue and off-campus access instructions | Lists institutional resources including IEEE, Wiley Online Library, Taylor & Francis and SAGE Journals; MyLOFT is the off-campus access route. Does not establish current user eligibility, Scopus/WoS/ACM DL access, IEEE Standards entitlement, or title-level backfile access. |
| E-113 | KIPI, Register of Patent Agents and linked 2024 register | Admission criteria and register row for agent code 311 | Lists Fredrick Omukubi Otswong'o / FOIPA as Active in the 2024 register. Reconfirm current status and scope directly with KIPI before engagement. Not a legal opinion. |
| E-114 | SOMNIA checkpoint benchmark harness and workflow commits | Source code and workflow configuration | Adds five warm-ups and at least 30 measured trials per runtime, output-equality assertions, raw CSV timing/size rows, and artifact upload. Harness has not yet produced a verified run or benchmark dataset; not evidence of performance. |
| E-115 | Google Books and Open Library catalogue records for Zeigler (1976) | Bibliographic record and limited-preview/library-discovery metadata | Confirms catalogue/preview discovery only. Does not provide verified lawful full-text access. |

Evidence level: E-112, E-113 and E-115 are public access/catalogue/register records; E-114 is an inspected experimental design artifact, not an observed experiment result.

| E-116 | GitHub Actions run 47954697269 and uploaded raw benchmark artifact 16120072242 | Full successful CI job log and 60-row CSV; 30 trials/runtime | Mesa 3.5.4 and SerializableSimpy 0.0.3 each passed 30 continuation equality comparisons. Mesa median paired added time 0.4710 ms (3.15%), median payload 8,861 B; SerializableSimpy 0.1223 ms (8.13%), 2,157 B. Single hosted runner and fixed small workloads; exploratory only, not cross-runtime or general performance evidence. CSV SHA-256 440a95008c1af348ddb5b16c0c89c952ac613cb767be30bf6902898b637e3d0a. |

| E-117 | GitHub Actions run 47955110827 and checkpoint_matrix.py | Full successful job log; six matrix case outputs | Mesa and SerializableSimpy each passed checkpoint-position tests at 25%, 50% and 75% of the fixed run, including sibling/parent isolation, re-serialization and continuation equality. Same-runtime object-graph isolation only; not distributed or cross-runtime isolation. |
| E-118 | GitHub Actions run 47955110827 and raw artifact 16121376105 | Second successful 30-trial benchmark execution and 60-row CSV | All 60 continuation comparisons passed. Mesa median paired added time 0.3328 ms (4.11%), payload 8,861 B; SerializableSimpy 0.0678 ms (8.19%), payload 2,157 B. Hosted-runner absolute timings differed from the first run; only two hosted executions, exploratory. CSV SHA-256 de494d7d8e9f6d8398817defd12b76260f2cf80bbfb21a4c2d115b79b61d8371. |


| E-119 | Elsevier Scopus Support Center, “How do I export documents from Scopus?” (updated 2026-10-16) | Official export instructions | Scopus export requires authentication; CSV, RIS and BibTeX options and export limits are documented. This confirms process requirements, not that SOMNIA ran an authenticated search. |
| E-120 | Web of Science Support, “Search Results” (updated 2026-08-27) | Official product help | WoS export options include RIS, BibTeX, Excel and tab-delimited formats; record access is subscription-limited. No SOMNIA database export is evidenced. |
| E-121 | Zetech University Library official site and MyLOFT information | Institutional library access route | Zetech lists MyLOFT for off-campus access to subscribed e-resources and library contact addresses. User eligibility and subscription coverage for Scopus/WoS/IEEE/ACM are unverified. |
| E-122 | MicroRTI public repository README and microrti-engine 0.5.1 docs.rs documentation | Public implementation documentation and self-authored compliance matrix | MicroRTI describes HLA 4 implementation, whole-federation snapshot state, time-management queues, hold queues, snapshot format/versioning, CRC check, optional persistent file store and interop tests. Project explicitly says no recognized-authority formal conformance test has been run and it is not certified. Self-reported evidence; not independently reproduced. |
| E-123 | MicroRTI docs/COMPLIANCE.md | Self-authored mechanical service/test matrix | The matrix reports all 240 alternatives implemented/emitted and test evidence, but explicitly characterizes itself as mechanical source-tree/text search, not a certificate. It lists HLA save/restore services and test counts. |
| E-124 | MAK RTI public capabilities; OpenRTI README/source; NASA TrickHLA release notes | Version-specific vendor/project implementation statements | MAK publicly lists HLA 4 support but no scheduled HLA 4 verification; OpenRTI public source marks save/restore unimplemented; TrickHLA has framework-level checkpoint hooks and HLA save/restore integration. Do not generalize across releases/products. |
| E-125 | Public patent records: US20250068813A1, US8296119B2, WO2020146011A1 and JP2015121847A | Patent publication/claim and family discovery records | Re-examination confirms prior art concerning heterogeneous co-simulation restart, discrete-event process/thread checkpointing, checkpoint restoration across compiled executable versions, and HLA distributed simulation recovery/replay. Public discovery data is not an official legal opinion or complete family-status verification. |
| E-126 | Official IEEE SA records for IEEE 1516-2025 and IEEE 1516.1-2025; official FMI 3.0.2 and OpenModelica user guide | Standards access and implementation status | IEEE 2025 HLA standards remain purchase/subscription gated. FMI 3.0.2 full normative HTML is public; OpenModelica currently labels FMI 3.0.2 support experimental. |
