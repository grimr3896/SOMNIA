# SOMNIA Progress Log

This is the chronological record of project work. It distinguishes decisions, planning, research performed and implementation verified. Never record planned work as completed work.

## 2026-12-05 — Master programme established

### Session objective
Organize the complete research/documentation programme and the proposed engineering build sequence from project foundation through production release.

### Work completed
1. Re-read the repository's CURRENT_STATE.md, SESSION_PROTOCOL.md, MASTER_PLAN.md and DECISIONS.md before making changes.
2. Reconfirmed the project is at M0 — Foundational proposal assembled; M1 — Formalization and prior-art assessment is next.
3. Reviewed the existing thesis, prior-art plan, PO specification, architecture proposal and seed bibliography.
4. Established a comprehensive ordered programme covering:
   - Research foundation and methodology.
   - Systematic prior-art investigation.
   - Novelty, gap and feasibility assessment.
   - Formal Possibility Object specification.
   - Execution, event, time, branching, replay and composition semantics.
   - Architecture, security, storage, APIs and verification specifications.
   - Conditional SPL language and compiler work.
   - Runtime, object model, developer tools and SOMNIA Studio.
   - Living City demonstrator.
   - Production readiness, release and independent evaluation.
5. Defined evidence gates so implementation scope can be revised or stopped based on research findings.
6. Added docs/MASTER_PLAN.md as the ordered programme.
7. Updated docs/CURRENT_STATE.md to point to the master plan and describe the project state.

### Decisions / clarifications recorded
- The master plan is a proposed sequence, not a commitment that every listed feature must be built.
- Research and formalization precede large-scale implementation.
- The first implementation target, if supported by research, is a minimal PO that can be created, validated, saved, loaded and inspected.
- Execution kernel follows the PO foundation; branching/replay and composition follow execution.
- SPL is conditional: build only if research demonstrates a real advantage over existing languages and structured formats.
- Living City is a demonstration/evaluation domain, not itself the claimed research contribution.
- Prior-art review must support any novelty or new-category claim.

### Work NOT completed
- No systematic literature review was performed in this session.
- No bibliography entry was independently verified in this session.
- No novelty assessment or go/no-go decision was completed.
- No formal PO semantics were finalized.
- No source code, runtime, parser, compiler, UI or Living City model was implemented.
- No benchmark, proof or conformance test was run.

### Current project position
- Milestone: M0 proposal assembled.
- Next milestone: M1 prior-art assessment and formalization.
- Immediate task: verify primary sources and conduct structured prior-art review; build an evidence-backed comparison matrix; then refine PO-001 and its minimum formal semantics.

### Repository records
- Master plan initially added in commit: `d3df1a41365da5715ea1d2425388c79ffc8fadb4`.
- CURRENT_STATE handoff refreshed in commit: `983408b520be0061639d5433939c7e0a5a558e72`.
- Progress log created in commit: `e5487a774a2167a7831f4736f1022a56ed706f91`.
- Session protocol progress-log requirement committed in: `23820a383f6fb0fd552da26f0bc26f3d5dc15b49`.
- CURRENT_STATE handoff refresh committed in: `6db0aa502e585ff19ec298641ea447a4448457aa`.
- Final progress-log refresh is committed separately; verify the resulting commit and files before reporting.

---

## Progress record template

For every future session, append a dated entry containing:

1. Session objective.
2. Documents and sources read.
3. Research actually performed, including search method and evidence.
4. Work completed.
5. Decisions made, with rationale and decision-register references.
6. Experiments/tests run and their results.
7. Work not completed or claims not yet verified.
8. Open questions and risks.
9. Next concrete actions.
10. GitHub commit SHA(s) verified for the session.

Use explicit status labels such as proposed, researching, specified, implemented, tested, verified, deferred or rejected. A code artifact is not complete until its acceptance criteria have been tested.


## 2026-12-07 — Initial evidence-based prior-art review and PO refinement

### Objective
Perform as much primary-source research and documentation as possible in the active session; record findings, limitations and next research steps in GitHub.

### Repository context read
Re-read README.md, CURRENT_STATE.md, DECISIONS.md, PROGRESS_LOG.md, SESSION_PROTOCOL.md, MASTER_PLAN.md, THESIS-001.md, PRIOR_ART_PLAN.md, PO-001.md, ADR-001.md and the seed bibliography.

### Research performed
- Searched official standards, institutional sources, publisher records and project documentation for FMI, Modelica, DEVS, HLA, digital twins, OMEGAC, event sourcing, persistent data structures, provenance, SHACL, agent-based modelling, Ptolemy II and VVUQ.
- Opened and inspected official FMI 3.0, Modelica 3.6, W3C PROV-DM, SHACL, OMEGAC publisher record, NIST digital-twin interoperability record, IEEE HLA 2025, Mesa stable docs, AWS event-sourcing guidance and W3C PROV-CONSTRAINTS.
- Checked official FMI 3.0.2 version metadata and IEEE HLA 1516-2025 family publication metadata.
- Consulted DEVS formal descriptions and xDEVS documentation; full foundational literature review remains pending.
- Distinguished direct inspection from abstract/metadata-only discovery in the evidence register.

### Work completed
1. Added docs/research/PRIOR_ART_REVIEW-001.md with area-by-area overlap analysis, comparison matrix, contradicted novelty claims, candidate gap and explicit limitations.
2. Added research/EVIDENCE_REGISTER.md with 24 evidence entries and inspection-depth labels.
3. Added docs/research/RESEARCH-METHOD-001.md with search, inclusion/exclusion, extraction, quality and stopping protocols.
4. Added docs/research/RESEARCH_QUESTIONS-001.md with research questions, falsifiable hypotheses, operational definitions, baselines and experiment principles.
5. Added docs/research/RISK_REGISTER-001.md with 17 research/engineering risks.
6. Added docs/specifications/PO-002-ARTIFACT-AND-EXECUTION-MODEL.md proposing separation of immutable model artifacts, execution records, snapshots, events, branches, compositions and experiments.
7. Expanded research/bibliography.md with official standards, systems, papers and candidate sources.
8. Updated docs/DECISIONS.md with D-009 (no broad novelty/category claim), D-010 (proposed separation of artifact/execution entities) and D-011 (defer SPL absent measured advantage).
9. Updated CURRENT_STATE.md and README.md to reflect the narrower candidate research direction and current evidence.

### Provisional conclusions
- Current evidence contradicts broad claims that executable model objects, formal execution semantics, model composition, state save/restore, event replay, persistent versions, provenance or graph validation are individually new.
- A possible contribution remains an integrated, portable simulation experiment-artifact and conformance layer; this is not established as novel.
- The original PO tuple likely conflates objects with different lifecycles; PO-002 is a proposal, not an accepted normative specification.
- Scenario branching must not be confused with causal counterfactual inference.
- SPL should remain deferred pending evidence of a measurable advantage.

### Work not completed
No exhaustive database-based systematic review, PRISMA process, full citation chaining, complete full-text review, clause-by-clause FMI/HLA audit, formal proof, implementation, benchmark, conformance test or independent peer review was completed. Some entries are abstract/metadata-only and are labelled accordingly. No final go/no-go decision was made.

### New/updated repository commits
- Prior-art review added: 0500ea492ad831c7bb5f8aa782132106b8c41f81
- Evidence register added: ec81ed38829f2cc825d9bba64758d7868b71b38a
- PO-002 proposal added: 25c2dc62647db669289fdcb2566b523469e6ac97
- Research method added: 4ba943b8262f3ba526387807d381b3f65c9fdbaa
- Research questions/hypotheses added: e7138973ca397f3e5e7a0e5c6a32bd3c4b481322
- Risk register added: 873cb6486ce9764c96f5cb3761b3b40a6212f36d
- Bibliography updated: 328ee041e1f7d3b6e5b6f71d10b269c59fc375bc
- Decision register updated: 636e489f8346ab219d08c69149f61b3aef61e198
- Current state updated: 2a59cafae89152c240eadf538c000a9e5ded72fc
- README updated: f6b8cd5a8a3a57cfc6ca2b41d1fac31aca01f767

### Next actions
1. Continue full-text reading and citation chaining for the highest-overlap standards/papers.
2. Review RO-Crate, CWL, workflow provenance, reproducible builds, content-addressed storage and Merkle DAGs.
3. Audit FMI 3.0.2 snapshot compatibility clauses and HLA federation semantics.
4. Examine strong simulation baselines and checkpoint/branch support.
5. Refine PO-002 into a formal protocol only if the gap survives.
6. Define a minimum two-runtime experiment and pre-registered metrics.


## 2026-12-07 — Extended research, formal semantics and provisional feasibility gate

### User objective
Complete as much as possible of the requested DEVS, FMI 3.0.2, causal/probabilistic programming, workflow provenance, content-addressing, simulation-platform, citation tracing, systematic search, formal semantics, benchmark and novelty/feasibility research.

### Repository sources read
Read CURRENT_STATE, DECISIONS, SESSION_PROTOCOL, MASTER_PLAN, PROGRESS_LOG, PO-002, RESEARCH-METHOD-001, RESEARCH_QUESTIONS-001 and EVIDENCE_REGISTER.

### Web research actually performed
- DEVS: inspected accessible full Vangheluwe formalism PDF through atomic/coupled definitions, closure, abstract simulator and P-DEVS; inspected Goldstein/Wainer/Khan chapter, 2025 closure paper, 1976 book metadata, 1984 article metadata and Chow 1996 PDF excerpts.
- FMI: opened official FMI 3.0.2 specification and examined state capture/restore/serialization functions, capability flags, state machine, clocks, model description and version compatibility principles.
- Causal/probabilistic: read accessible full OMEGAC paper PDF across semantics, random variables, interventions, examples, limitations and references; searched Gen, Stan, Pyro and SCM literature.
- Workflow provenance: inspected RO-Crate specification navigation/introduction, WRROC overview/requirements, CWL specification, CWLProv profile and Leo et al. 2024 publication abstract.
- Content addressing/builds: inspected IPFS Merkle DAG/CID docs, Nix derivation/build docs, Bazel hermeticity/cache docs and Reproducible Builds/SOURCE_DATE_EPOCH documentation.
- Platform comparisons: reviewed official AnyLogic snapshots/experiments, Repast batch reference, SimPy environment/monitoring, Simulink state logging, OpenModelica FMI guide and Ptolemy II overview/formal semantics.
- Citation chaining: extracted backward/related DEVS references and OMEGAC related-work references; followed WRROC implementation/community links. Complete forward citation graph not available.
- Systematic search: performed structured multi-query searches across indexed publisher, standards, institutional and official-project sources. Authenticated Scopus, Web of Science, ACM DL and IEEE Xplore result exports were not available; no PRISMA review is claimed.

### New documentation
- DEVS-FULL-REVIEW-001.md
- FMI-3.0.2-STATE-COMPATIBILITY-REVIEW.md
- CAUSAL-PROBABILISTIC-SYSTEMS-REVIEW.md
- WORKFLOW-PROVENANCE-REVIEW.md
- CONTENT-ADDRESSING-REPRODUCIBLE-BUILDS-REVIEW.md
- SIMULATION-PLATFORM-COMPARISON-001.md
- FORMAL-SEMANTICS-001.md
- BENCHMARK-PROTOCOL-001.md
- SYSTEMATIC-SEARCH-LOG-001.md
- NOVELTY-FEASIBILITY-ASSESSMENT-001.md

Updated evidence register and bibliography; added D-012 provisional research gate recommendation.

### Key findings
1. DEVS already formalizes state, transition, time, event scheduling, hierarchy, coupling, closure, model/simulator separation and experimental frames.
2. FMI 3.0.2 supports complete FMU state capture/restore and optional byte serialization when capability flags are set; general serialized-state compatibility is same FMU/same execution platform. Cross-platform and cross-version portability is implementation-dependent.
3. OMEGAC formalizes causal counterfactuals through a do operator and evidence conditioning; a SOMNIA scenario fork is not automatically a causal counterfactual.
4. RO-Crate/WRROC/CWLProv/PROV cover research packaging and workflow-run provenance; CWL covers portable workflow descriptions.
5. Git/IPFS/Nix/Bazel cover content addressing, dependency graphs and reproducible build infrastructure.
6. AnyLogic, Simulink and FMI/OpenModelica already offer important state/snapshot capabilities; Ptolemy II is strong prior art for heterogeneous composition.
7. Broad Possibility Computing category claim and new general-purpose runtime/language are no-go on current evidence. A narrow simulation artifact/conformance layer remains a conditional research hypothesis, especially around coordinated global snapshots/branches and explicit compatibility/provenance across heterogeneous runtime participants.

### Work not completed
No authenticated academic database export or complete PRISMA workflow; no full primary DEVS 1976/1984/1987/1996 text review; no full HLA distributed checkpoint/rollback audit; no full WRROC/CWLProv normative clause audit; no full code-level Repast/SimPy/Ptolemy checkpoint audit; no patent search; no implementation, benchmark run, formal proof or independent review.

### Next actions
1. Audit HLA federation save/restore/rollback and distributed checkpointing.
2. Complete full DEVS primary-source reading and citation chaining.
3. Complete WRROC/CWLProv profile-level audit.
4. Obtain institutional database access and run reproducible database searches/export/screening.
5. Refine scoped requirement gap before prototype.
6. Run benchmark only after baseline adapter exists; no results are claimed.


### Verified GitHub commits for the extended research session
- DEVS review: 10b9ce1b8a45a756bc70c4c9a588cb08e335024b
- FMI review: 16acfc43c47ee76775c21845f9ac33a817b0d452
- Causal/probabilistic review: 85fe004859562e34eeddd2e0cbd764331f6e4604
- Workflow provenance review: 92f899775c4bc94c04609da958f2f4ec560a599e
- Content-addressing review: 0c71d90f9df6aac1172f896572d85c996eb8c47a
- Platform comparison: 40f17b8b979e17ba81195ab27908775bbf8af585
- Formal semantics: b1ca09e558e9fac0386d2ad2da133b9e138b840b
- Benchmark protocol: c9c8c6291d338622b511f0b5e3015c384bec3076
- Systematic search log: 57eb261e4e6202d1da2ea592a34f11ed31a1924c
- Novelty/feasibility assessment: 409421640321ef113a31d22b4c1732a050899ffb
- Evidence register: 75ff0305f68885d0ea4debb7c5bcdfaa3ed21666
- Bibliography: ac40e99c79a2505811bae3cd59af0069d9a36e7a
- Decision register: 7a989893ec051b8fbcfe537bf27678ed053fc3ca
- Consolidated current state: 5b19d4daf940f2fb8c08e124cae42bb22a8f51fb
- Consolidated README: e5130f1db4a723e93477fa91cba54bc84d78c3d7

All listed files were fetched after writing and verified to contain content. Latest commit verified at this point: e5130f1db4a723e93477fa91cba54bc84d78c3d7.


## 2026-12-07 — HLA checkpointing, distributed snapshots and WRROC/CWLProv audit

### Objective
Investigate HLA federation checkpointing and rollback, distributed consistent snapshots and complete profile-level differences between WRROC and CWLProv, then record implications for the SOMNIA research gate.

### Repository context
At session start, read CURRENT_STATE.md, DECISIONS.md, PROGRESS_LOG.md and SESSION_PROTOCOL.md. Verified repository head: bb0f0d186c633f8ac7291016223be911ec61d7be.

### Research performed
- HLA: inspected accessible IEEE 1516.1-2025 text around federation save/restore, federate state machine, queued-message persistence, restore compatibility, time management, optimistic logical time, Flush Queue and message retraction. Verified 1516-2025 and 1516.1-2025 edition/scope against official IEEE SA catalogue pages.
- Distributed snapshots: inspected Chandy–Lamport (1985) accessible full paper across assumptions, process/channel model, marker-sending/receiving rules and recorded global-state properties.
- Rollback recovery: reviewed Elnozahy et al. (2002) survey abstract and accessible summary taxonomy; inspected Jefferson (1985) Time Warp full-text excerpts; reviewed Santoro and Quaglia (2006) HLA transparent state-management paper abstract.
- WRROC: inspected profile collection and Process Run Crate 0.6, Workflow Run Crate 0.6 and Provenance Run Crate 0.6 pages, including profile inheritance, required structures, parameters, environment, logs, step lineage, resource usage and failure status.
- CWLProv: inspected repository README, BagIt, Research Object and PROV profile documents through GitHub connector. Reviewed package layout, checksum manifests, content-addressable path recommendation, arcp identifiers, conformance/versioning, primary PROV-N trace, workflow/step activities and data usage/generation.

### Work completed
1. Added docs/research/HLA-CHECKPOINT-ROLLBACK-REVIEW-001.md.
2. Added docs/research/DISTRIBUTED-SNAPSHOT-ROLLBACK-REVIEW-001.md.
3. Added docs/research/WRROC-CWLPROV-COMPARISON-001.md.
4. Added evidence entries E-052 through E-063.
5. Added bibliography entries for IEEE HLA 2025, Chandy–Lamport, Time Warp, rollback recovery, WRROC profiles and CWLProv.
6. Added D-013 to record the narrowed research conclusion.

### Key findings
1. HLA is direct prior art for federation-wide save/restore. RTI-managed undelivered messages are saved; federate state is saved by the federates; restore may use different instances but must preserve federate-type counts. Cross-RTI restore is not required by the standard.
2. HLA optimistic time-management/retraction services do not by themselves guarantee generic rollback of arbitrary application state. Time Warp and HLA RTI-side state-manager research already address rollback/checkpointing.
3. Chandy–Lamport captures local process and in-flight channel state to form a consistent global snapshot under FIFO/error-free channel assumptions. It is not a universal serialization/restore format.
4. Rollback recovery already has established coordinated, uncoordinated and communication-induced checkpointing, message logging and optimistic/causal logging taxonomies.
5. WRROC 0.6 provides general process, workflow and step-level provenance profiles. CWLProv provides BagIt packaging, Research Object relationships and PROV execution traces, with a required primary PROV-N trace.
6. Neither reviewed WRROC nor CWLProv profile defines simulation checkpoint semantics, consistent distributed cuts, portable restore or rollback/branch behavior. Both are extensible and can carry custom simulation records; absence of a dedicated profile is not proof of novelty.
7. D-013 narrows the candidate gap to explicit checkpoint completeness/consistency/compatibility and experiment-branch lineage across heterogeneous runtimes, reusing HLA/FMI and WRROC/PROV rather than replacing them.

### Limitations
- The accessible 1516.1-2025 technical copy was hosted outside IEEE; official IEEE catalogue metadata was verified, but licensed normative text should be obtained before thesis-level clause citations.
- No actual commercial RTI implementation or source code was audited.
- Rollback-recovery survey and MASM paper were not read in full.
- WRROC and CWLProv peer-reviewed papers were bibliographically identified but not both read in full; current profile specifications/repository docs were inspected.
- No Scopus/Web of Science/ACM DL/IEEE Xplore institutional search exports, PRISMA review, proof, prototype, conformance test or benchmark were completed.

### Decisions
- D-013: broad checkpointing, consistent snapshots, Time Warp rollback and workflow provenance are prior art. Preserve only the narrower, unproven conformance-profile hypothesis pending further evidence.

### Next actions
1. Audit actual RTI save/restore capabilities and vendor compatibility behavior.
2. Compare HLA and FMI state mechanisms with distributed co-simulation rollback and other simulation checkpoint formats.
3. Search digital-twin orchestration and simulation checkpoint interchange profiles.
4. Test whether WRROC plus custom metadata already suffices before defining a new profile.
5. If a gap remains, build a two-runtime adapter spike with one deliberate restore-compatibility failure.
6. Continue primary DEVS review and institutional database searches.

### Verified commits for this session
- HLA review: 31608127fd9c6d6a4689bdefa1ad35afd8d4f164
- Distributed snapshot review: 5ecb02d31c68024bb59c7e82fad7d92fb7c9bf99
- WRROC/CWLProv comparison: f4a59a18a842399e6f4bbee88152226d0b60ef60
- Remaining repository updates and final handoff commits to be verified after this entry is committed.


## 2026-12-07 — RTI product audit, federate-build compatibility and checkpoint interchange

### Objective
Continue from the verified HLA/WRROC research and examine actual RTI product save/restore support, federate build compatibility, FMI/HLA checkpoint integration, co-simulation rollback, checkpoint formats and WRROC extension sufficiency.

### Repository context read
At session start, re-read:
- docs/CURRENT_STATE.md
- docs/DECISIONS.md
- docs/PROGRESS_LOG.md
- docs/SESSION_PROTOCOL.md
Then read the existing HLA checkpoint review, WRROC/CWLProv comparison, FMI 3.0.2 state review, distributed snapshot review, evidence register and bibliography. The repository head was inspected; current head before this work was a33dda1e5b79330969b06525be5ee13afb9d0c8d. The repository state records D-013 and keeps M1 open.

### Research performed
- MAK RTI: official MAK RTI specifications page and capability page, including current product/release listing, HLA edition support, API/wire interoperability claims, full-service statement and platform scope.
- Portico: official interface-specific API status pages; inspected IEEE 1516-2010 Java RTI Ambassador save/restore methods and Federate Ambassador callbacks.
- OpenRTI: project README feature matrix, including explicit Save/Restore unavailable status.
- TrickHLA: NASA release history, including checkpoint hooks in v3.2.2 and HLA 4 support in v3.2.0.
- Pitch pRTI and CERTI: searched public sources; no sufficiently authoritative version-specific save/restore matrix was verified. Both remain open rather than inferred.
- HLA build compatibility: analyzed federate-type count and replacement semantics against binary, schema, FOM, runtime, platform, external-resource and scientific-semantic compatibility layers.
- FMI/HLA: rechecked official FMI 3.0.2 state API/capability guarantees and FMI co-simulation algorithm boundary; reviewed FMI implementers' guide and INTO-CPS rollback monitor using FMU state.
- Distributed co-simulation: reviewed Mosaik 3.7.1 simulator/scenario API lifecycle; no generic reset/checkpoint contract identified in the reviewed API pages.
- Checkpoint formats: examined DMTCP checkpoint/restart workflow and 4.0.0 breaking image-format release note, CRIU process-tree checkpoint architecture and platform/kernel constraints, and Cirrus solver restart documentation.
- WRROC fit: inspected RO-Crate JSON-LD extension, ad hoc vocabulary and profile grouping provisions. Confirmed a custom vocabulary can be included in @context and a profile can be declared with conformsTo.

### New documentation added
1. docs/research/RTI-PRODUCT-CHECKPOINT-COMPATIBILITY-001.md
2. docs/research/HLA-FEDERATE-BUILD-COMPATIBILITY-001.md
3. docs/research/FMI-HLA-COSIM-CHECKPOINT-INTEROPERABILITY-001.md
4. docs/research/SIMULATION-CHECKPOINT-FORMATS-AND-INTERCHANGE-001.md
5. docs/research/WRROC-CHECKPOINT-BRANCH-METADATA-FIT-001.md

### Findings
1. RTI HLA edition/API support does not prove end-to-end save/restore support. Portico's reviewed IEEE 1516-2010 Java interface explicitly marks key request/save/restore RTI Ambassador methods unsupported; OpenRTI marks Save/Restore unavailable. MAK 5.0.1 lists HLA 1.3/1516/Evolved/HLA 4 and claims full service support, but public pages reviewed do not provide a save/restore payload compatibility matrix. Pitch pRTI and CERTI remain unverified.
2. NASA TrickHLA v3.2.2 provides application checkpoint hooks integrated with HLA save/restore services. This is concrete integration prior art, not a universal cross-RTI checkpoint interchange format.
3. HLA federate-type matching is a roster/type compatibility assertion, not a guarantee that arbitrary new executable builds, schemas, FOM versions or platforms can restore old payloads. A robust restore contract needs binary/runtime identity, state schema version, FOM digests, dependency/platform identity and tested compatibility evidence.
4. FMI 3.0.2 captures FMU-owned state, but the co-simulation algorithm is outside FMI. HLA's federate save callback is a natural integration point; the federate must additionally capture importer/master state, scheduler, buffers, time mapping, solver-owned state, clocks/events, RNG and external inputs.
5. FMI get/set state supports local reject/repeat and rollback for suitable FMUs; it does not provide a global distributed rollback protocol.
6. No single general simulation checkpoint interchange format was identified in this representative survey. HLA federation saves, FMI state bytes, simulator-native restart files, DMTCP images and CRIU images address different layers and have different compatibility envelopes.
7. DMTCP 4.0.0 introduced a breaking checkpoint-image format; CRIU restore depends on kernel features, architecture and process resources. Process checkpointing is not the same as scientific-model state interchange.
8. WRROC can already carry checkpoint files and branch metadata through linked resources and custom JSON-LD vocabulary. RO-Crate explicitly supports extension terms and profile grouping. A new WRROC profile is not necessary just to carry fields; it may become useful only for shared mandatory semantics and validation across independent implementations.

### Decision
Added D-014: reuse WRROC/RO-Crate extension mechanisms and runtime-native checkpoint payloads; defer a new profile until independent implementations demonstrate the need.

### Work not completed
- No licensed MAK RTI 5.0.1 reference manual reviewed; no product tests.
- Pitch pRTI and CERTI save/restore behavior remains unknown.
- Portico negative evidence is for its reviewed IEEE 1516-2010 Java API page; no blanket claim about every language binding/build.
- No source-level audit of CERTI, Portico C++ or pRTI.
- No HLA+FMI integration prototype or two-runtime restore test.
- No cross-platform or cross-version checkpoint interchange experiment.
- No formal vocabulary, JSON-LD context, SHACL shapes or WRROC extension published.
- No authenticated academic database exports, full PRISMA review, benchmark, formal proof or final novelty verdict.

### Updated next actions
1. Obtain MAK 5.0.1 and Pitch pRTI manuals/support matrices; audit CERTI source/API.
2. Run an RTI save/restore conformance matrix across exact product versions and builds.
3. Implement a minimal HLA federate that checkpoints an FMI 3 FMU plus master/scheduler state; test successful restore and deliberate incompatibility.
4. Compare native checkpoint payloads under a WRROC 0.6 crate with a small custom JSON-LD vocabulary; validate provenance separately from restore success.
5. Only draft a formal SOMNIA checkpoint profile if two independent runtime adapters expose stable common requirements.
6. Continue primary DEVS source review and institutional database searches.

### Verified commits for this session
- RTI product audit: e5cb8f1301c25b66de97770c15bb777d7724cfa4
- Federate build compatibility: e49b6a72dc268f246be5c6055d6f2a551e9a6fe2
- FMI/HLA interoperability: 5628ea5f565aa4e3445284fae8200e27c056d093
- Checkpoint format survey: ceade41d84d599428336eee0aad2daed58c217c8
- WRROC metadata fit: 955184f97c0554c9fcb0a0d046c205fa8185ece8
- Evidence, bibliography, decision, progress and final handoff commits to be recorded after verification.

## 2026-12-07 — Digital twin, standards, experiment management and final M1 synthesis

### Objective
Continue SOMNIA research/documentation, examine remaining digital-twin and orchestration prior art, standards, experiment tracking and patents, and prepare a consolidated final M1 desk-based assessment.

### Repository context
At session start, re-read CURRENT_STATE, DECISIONS, PROGRESS_LOG, SESSION_PROTOCOL, MASTER_PLAN, ROADMAP, evidence register, bibliography, systematic search log, PO-002, novelty assessment and prior-art review. Live main branch head before this pass was 993cbab5a172a9c63a51c26f2544c16cbcdaebfd.

### Research performed
- Reviewed official SSP 2.0.1 current specification, especially scope, hierarchical system composition, FMU/Modelica components, parameterization, units, variants, traceability metadata, signatures, URI/content addressing and layered-standard extension mechanisms.
- Reviewed Modelica 3.6 official specification overview and equation/event semantics.
- Examined official SysML v2/KerML specification entry, AAS specifications and BaSyx repository/registry documentation, OpenUSD core specification and NVIDIA Omniverse documentation.
- Examined Eclipse Ditto, AWS IoT TwinMaker, FIWARE/NGSI-LD discovery pages, mosaik, HELICS, OMSimulator and Ptolemy II documentation.
- Examined digital-twin literature: Bors et al. 2024 survey DOI 10.1002/spe.3305; 2025 runtime composition review DOI 10.1016/j.jss.2025.112661; Reif et al. 2025 expert survey; NISTIR 8620.
- Reviewed DVC experiment management/comparison and MLflow tracking documentation.
- Screened public patent records and examined US20250068813A1 description and claims 1–18. The publication discloses coordinated save/restart of cycle-based and event-based simulators from a co-simulation snapshot/interval.
- Identified PRISMA 2020 reporting resources and USPTO/WIPO patent search systems. No authenticated database export or exhaustive patent-family search was completed.

### New documents
- docs/research/DIGITAL-TWIN-AND-ORCHESTRATION-REVIEW-001.md
- docs/research/SSP-SYSML-AAS-OPENUSD-REVIEW-001.md
- docs/research/EXPERIMENT-REPRODUCIBILITY-REVIEW-001.md
- docs/research/PATENT-PRIOR-ART-SCREEN-001.md
- docs/specifications/SRS-001-CANDIDATE-CONFORMANCE-LAYER.md
- docs/architecture/LOGICAL-ARCHITECTURE-001.md
- docs/research/FINAL-M1-RESEARCH-ASSESSMENT-001.md

### Main findings
1. SSP 2.0.1 is major prior art for tool-independent simulation-system packaging, hierarchical composition, FMUs/Modelica, parameterization, units, variants, metadata, signatures, traceability and layered extensions.
2. The reviewed SSP core does not define a universal runtime checkpoint/restore contract, but any extension must be assessed within its existing layered-standard mechanism.
3. Operational twin middleware (Ditto/TwinMaker/AAS) is distinct from simulation runtimes; mosaik/HELICS/OMSimulator/Ptolemy are existing orchestration/composition systems.
4. DVC and MLflow establish general experiment tracking, lineage, parameters, metrics and artifacts; workflow provenance standards cover run metadata.
5. US20250068813A1 directly discloses coordinated save/restart of diverse cycle-based/event-based simulators. Broad heterogeneous checkpoint coordination cannot be claimed as novel.
6. The remaining potential contribution is a narrow standards-first conformance validator/adapter that tests checkpoint completeness, consistency, compatibility, restore outcomes and branch lineage across existing standards. This is unproven.
7. No new computing category, general-purpose simulator, model language or universal checkpoint format is justified.

### Decisions
- Added D-015: reject broad heterogeneous checkpoint coordination as a standalone novelty claim.
- Added D-016: standards-first conformance/adapter layer is a conditional research direction only; no implementation authorization.

### Work not completed
- No authenticated Scopus, Web of Science, ACM DL or IEEE Xplore searches or result exports.
- No completed PRISMA flow, deduplication or two-reviewer screening.
- No full foundational DEVS 1976/1984/1987 reading.
- No exhaustive SSP layered-standard/schema audit or complete SysML/AAS/OpenUSD implementation audit.
- No exhaustive patent family/CPC/IPC search or legal review.
- No commercial runtime installation, code audit, two-runtime test, benchmark or formal proof.
- No independent expert review.

### Final assessment
Added docs/research/FINAL-M1-RESEARCH-ASSESSMENT-001.md. This is the final desk-based synthesis of work performed, not a completed systematic review or final academic novelty opinion. M1 remains open pending access-dependent searches, source audits and empirical evaluation.

### Verified commits
- Digital twin review: a207f0a4ac82591815d6bb3a87bd35e3fa92ceb1
- SSP/systems standards review: f65cefa1c2d6f8878b4b79bca696a0018f8e734f
- Experiment reproducibility review: d6a2bbb0e948511e0edc84ab664b3dad948bbcc2
- Patent prior-art screen: c8687429f1b2b04a2ed252b4538eea2844da5e99
- Candidate SRS: 149e78077bf1689624a8554255ff1ceabe75b5cf
- Logical architecture: 870cfab68b05c1f56856b82fffb698bb6da53f98
- Final M1 assessment: e2b0aa4a2d295720eb3995f09eeeb04b89fa8510

- Added docs/research/REMAINING-RESEARCH-ACCESS-GATES-001.md to make every remaining access-dependent research task executable and auditable. It records database search blocks, screening rules, foundational DEVS sources, SSP/WRROC/FMI/HLA audit steps, patent search sources, multi-runtime test cases and M1 exit conditions.
- Access-gates document commit: b0ee9e2b404838cc7e2f0815a97e1fc897f8861c.

### Post-documentation repository updates
- Evidence register update: 2c6a9b607c3be64ea1bbed7d0e583387ea140a22
- Bibliography update: 9f77cef62e17bfeb8372635247ff8181af072190
- Decisions D-015/D-016: 6e24121ade31fbc624acc8a09ab458dc56c22403
- Research progress log: 8bcd0bbfef3a2c512764d2836906b9bf806b0a31
- Current state update: 69df81fde7b7b0605c10fc1f9be80d6069504f46
- Remaining research access gates: b0ee9e2b404838cc7e2f0815a97e1fc897f8861c
- Final current state refresh: 4d004342cbb3067941389f4b6746a87182ac91de
- Final progress-log refresh: 9f63d6f6081b07a8f5df8edf0ede4de1fe988dc7

## 2026-12-07 — Follow-up execution of outstanding M1 research tasks

### Objective
Attempt the user's remaining M1 work: authenticated scholarly database searches, remaining foundational DEVS reading, normative standards audits, international patent search, two-runtime checkpoint/restore experiments, benchmarks and independent expert review.

### Repository context
Read the live main-branch current state, decisions, progress log, session protocol, access-gate plan, DEVS review, systematic search log, RTI audit, FMI/HLA interoperability analysis and final M1 assessment. Repository HEAD at session start was 749ded140e6dab917656042f8e1ba0a358ab9014.

### Work actually performed
1. Confirmed the connected browser context was unavailable; authenticated institutional sessions for Scopus, Web of Science, IEEE Xplore and ACM Digital Library were not available. No credentials were requested or handled.
2. Researched and recorded official database query syntax/help for Scopus, WoS, IEEE Xplore and ACM DL. Prepared frozen database query blocks in DATABASE-SEARCH-EXECUTION-LOG-002.md. No authenticated database searches, result counts, exports, deduplication or PRISMA screening are claimed.
3. Read the full Kim & Zeigler 1987 WSC paper, Concepcion & Zeigler 1988 IEEE TSE paper and Chow 1996 Parallel DEVS paper. The 1976 book, Zeigler 1984 article, Zeigler 1987 Simulation article and complete 2000 edition remain unavailable in full. A misattributed ResearchGate PDF was rejected after inspection; it was a 2019 book chapter, not the 1984 article.
4. Examined the official SSP 2.0.1 normative text, including execution-settings boundary, DefaultExperiment, annotations, extra files, extension namespaces, layered standards, version mixing, content addressing and package structure.
5. Examined IEEE SA's current public record for IEEE 1516-2025/1516.1-2025; full standard text is subscription/purchase gated, so no full clause-level 2025 audit is claimed.
6. Examined RO-Crate 1.2 profile and JSON-LD extension guidance and WRROC 0.6 Process/Workflow/Provenance Run Crate profiles. They support extension vocabularies and run provenance but do not define checkpoint byte semantics, global consistent-cut correctness or restore validity.
7. Expanded public patent discovery beyond IBM US20250068813A1 to include US8296119B2, US8397220B1/US8856756B2, JP2015121847A, WO2020146011A1 and US8276127B2. This is a targeted public screen, not exhaustive family/CPC/IPC research or legal analysis.
8. Inspected the execution environment. Python 3.13.5 was available; NumPy/SciPy were installed, but SimPy, salabim, Mesa, PyPDEVS, xDEVS, FMPy, PyFMI and OMSimulator bindings were not. Attempted pip install of SimPy and salabim; it failed due unavailable DNS/package index. No runtime checkpoint API was invoked and no actual experiment or benchmark was performed.
9. Independent experts and qualified patent counsel were not available as participants in this session. No independent review or legal opinion is claimed.

### New documents
- docs/research/DEVS-FOUNDATIONAL-READING-ADDENDUM-002.md
- docs/research/DATABASE-SEARCH-EXECUTION-LOG-002.md
- docs/research/NORMATIVE-STANDARDS-AUDIT-ADDENDUM-002.md
- docs/research/PATENT-LANDSCAPE-SCREEN-002.md
- docs/research/CHECKPOINT-EXPERIMENT-READINESS-REPORT-002.md

### Evidence and bibliography
- Added E-083–E-101 to research/EVIDENCE_REGISTER.md.
- Added bibliography entries 108–131 to research/bibliography.md.

### Main research consequences
- Full-text DEVS reading confirms that hierarchical executable models, model/simulator separation, formal coupling, distributed scheduling, confluent transitions and closure under coupling are established prior art.
- SSP 2.0.1's layered-standard extension model is the preferred standards route if checkpoint metadata needs formal common semantics; a new package format is not warranted.
- Patent records disclose prior art for DES checkpoint/restart, SystemC peer-process checkpointing, distributed federation/RTI checkpoint restoration, cross-build checkpoint recovery, heterogeneous co-simulation save/restart and reverse simulation execution. Broad checkpoint novelty claims are further weakened.
- No evidence currently supports a universal cross-runtime restore mechanism.
- The required authenticated database search, complete primary-source DEVS audit, full IEEE normative audit, exhaustive patent landscape, two-runtime experiment, benchmark and independent review remain open.

### Decisions
No new implementation decision. The existing no-go on a new computing category/runtime/language remains. The narrow conformance hypothesis remains unproven and no implementation was authorized.

### Verified commits
- DEVS reading addendum: 0bf435ea8f9eeada564398aa9d64c3535bf1a70f
- Database search execution log: 2c53205b945ecbfe0116fa19dff816fc8911940e
- Normative standards audit addendum: eaada21dd49d46cd5ad4851246fce59cb3eeb915
- Patent landscape screen: 2a00932f2c0914f555f3c436acd7bab5e55d9680
- Checkpoint experiment readiness report: 6c464f9be4d63616760ebea18cca5d06fc19709a
- Evidence register update: 439e57b270a79673b3762b03916365037cd7f932
- Bibliography update: 39b3938ce4c0babc1da424428a14e4b7cc867a76

### Outstanding dependencies
- User/institution provides authenticated database exports or access path.
- Lawful copies of Zeigler 1976, 1984, 1987 and 2000 full texts.
- IEEE standards subscription or purchased copies.
- Pre-provisioned runtime environment with at least two independent checkpoint-capable runtimes.
- Qualified patent attorney/patent agent.
- Independent reviewers with simulation, distributed-systems and workflow-provenance expertise.

- Added docs/research/INDEPENDENT-EXPERT-AND-LEGAL-REVIEW-PROTOCOL-001.md. This defines the independent technical review and qualified patent counsel work orders. No external reviewer or counsel has yet been engaged.
- Expert/legal review protocol commit: 7274a348e5fd488f9a34063f5de70edc7cc54650.


## 2026-12-07 — Practical dependency execution kit prepared

### Objective
Act on the three remaining practical dependencies: authenticated academic database exports, a two-runtime checkpoint experiment environment, and independent technical/legal review.

### Repository context
Read `docs/CURRENT_STATE.md`, `docs/DECISIONS.md`, `docs/PROGRESS_LOG.md`, `docs/SESSION_PROTOCOL.md` and the existing `DATABASE-SEARCH-EXECUTION-LOG-002.md`. Verified repository HEAD before writing.

### Research and preparation performed
- Confirmed official Scopus export guidance and export fields; checked Web of Science export formats, IEEE Xplore CSV/RIS/BibTeX export steps and ACM Digital Library citation export steps.
- Reviewed Mesa's official documentation on model pickling, including the warning about lambda functions in reporter configuration.
- Reviewed SerializableSimpy's published paper and project documentation describing pickle-based full environment checkpoint/restore; confirmed current PyPI version 0.0.3.
- Checked current Mesa PyPI release and selected stable Mesa 3.5.4 for a pinned first experiment environment.
- Verified official university profiles and public contact information for Gabriel Wainer (Carleton), Hessam Sarjoughian (ASU) and Hans Vangheluwe (Antwerp).
- Checked ARIPO's public IP-agent directory and Nairobi IP firm materials to identify counsel leads for later registration, standing and conflict checks.

### Work completed
- Added `docs/research/DEPENDENCY-EXECUTION-KIT-001.md` with database-by-database export instructions, naming conventions, metadata requirements, post-export processing, two-runtime experiment design, expert shortlist and claims-aware legal scope.
- Added `experiments/checkpoint-lab/Dockerfile`, pinned `requirements.txt`, `checkpoint_smoke.py` and README. The test harness compares uninterrupted and checkpoint-restored continuation for Mesa and SerializableSimpy separately.
- Updated CURRENT_STATE with the three dependency statuses, limitations and next actions.

### Important limitations
- No institutional credentials or authenticated database sessions were available; no searches or exports were executed.
- No Docker/Podman executable exists on this host. Earlier package-index access failed due network/DNS restrictions. The Docker image was not built, dependencies were not installed and smoke tests were not run.
- The test harness is a first proposed test, not a verified working experiment. API adaptation may be required after a real build.
- No reviewer/counsel invitation was sent. No one has accepted an engagement; no independent review or legal opinion exists.
- No remote machine, cloud compute or institutional database access has been provisioned.
- The candidate reviewer and law-firm names are public leads only; current availability, conflicts, qualifications for the specific engagement, fee and willingness are unverified.
- Python pickle is executable deserialization; test payloads must remain trusted and local.
- Runtime-specific checkpoint success, if later achieved, will not establish cross-runtime portability.

### Decisions
No new research or architecture decision. D-012 through D-016 remain unchanged. The environment harness is experimental preparation only and does not authorize product implementation. M1 remains open.

### Verified commits
- Dependency execution kit: `7e8ac7a7c32ec7154b5f188ded86d9db527e56b5`
- Experiment requirements: `a5127ac6ad09e66fef60a01ec8ae426c1901deaa`
- Experiment Dockerfile: `aaab13b6144fec44ea45cfb5503d4c69e1f1c8cf`
- Experiment smoke tests: `eeaf03f51f9cbab5768fe11b53cda643a529aa10`
- Experiment README: `1e066d67e0316eb0cb6744efe33553fa32c7f0df`
- CURRENT_STATE update: `e1348c0680224570f0cf3c74cfed6f30efee48e0`

### Next actions
1. User/institution supplies Q1–Q6 exports and SEARCH-METADATA.md; no passwords.
2. Build and run the checkpoint-lab container on a Docker-capable host with network access.
3. Approve first-contact messages, then invite technical reviewers and patent counsel separately.
4. Verify credentials/registration and conflicts; obtain written scope, terms and timeline before sharing non-public materials.


### CI runner follow-up
- Added `.github/workflows/checkpoint-lab.yml` to build and execute the checkpoint-lab Docker image on an ephemeral GitHub-hosted Ubuntu runner when the relevant paths change or workflow dispatch is invoked.
- Queried repository workflow runs after the workflow commit; GitHub returned zero runs. The workflow is committed but no run has been observed. No image build, package installation or smoke-test result is claimed.
- Updated the dependency execution kit to reflect the zero-run status.
- Workflow commit: `6b43d0dca201f934f12bf9d06112eccfaa5666dd`.
- Dependency-kit CI-status update: `fbbe135f0e83fed6575cf00fc2a560c48391da1a`.


## 2026-12-07 — Research execution update 003

### Objective
Execute as much as possible of the seven remaining M1 requirements without beginning SOMNIA product implementation.

### Repository and environment checks
- Verified live `main` HEAD before the update: `956baa1b9d942d884921e9a7a70eb8ee15f85a03`.
- Read the current state, decision register, progress log, experiment harness, DEVS addendum, patent screen and dependency execution kit.
- Attempted to inspect the connected browser context for authenticated institutional database sessions. Browser connector rejected access because this chat did not originate from the connected browser context. No credentials were requested or handled.

### Research performed
- Rechecked official Scopus advanced-search and export guidance, Web of Science Core Collection field tags, IEEE Xplore export guidance and ACM Digital Library citation-export guidance. No authenticated database searches or exports were possible.
- Located the full indexed PDF of Zeigler, Praehofer and Kim (2000), second edition. The text extraction returned front matter and table of contents, not full chapter text; this was recorded as located but unread. Reconfirmed the 1984 and 1987 publisher records and access restrictions.
- Rechecked official IEEE SA records for IEEE 1516-2025 and IEEE 1516.1-2025, FMI 3.0.2 state/serialization clauses, WRROC 0.6 Process/Workflow Run Crate profiles and CWLProv's authoritative repository.
- Expanded public patent claim/family examination for US8296119B2, US8397220B1/US8856756B2, JP2015121847A, WO2020146011A1, US20250068813A1 and US8276127B2. This remains a targeted public screen, not an official-register exhaustive search or legal opinion.

### Actual experiment result — requirement 5
GitHub Actions run `47944346680` (workflow `Checkpoint lab smoke tests`) completed successfully:
- Runner: Ubuntu 26.04.1 LTS, x86_64.
- Python 3.13.18; Docker Engine 29.4.2.
- Mesa 3.5.4 and SerializableSimpy 0.0.3.
- Mesa deterministic continuation: 20-step uninterrupted baseline matched a 7-step checkpoint + restore + 13-step continuation in final counter and model-owned PRNG state.
- SerializableSimpy deterministic continuation: uninterrupted tick trace to time 20 matched checkpoint at time 7 + restore + continuation to time 20.
- CI log explicitly reported PASS for both tests and successful completion.

This is the first observed two-runtime experiment result. Each runtime used its own pickle-based checkpoint/restore path. It is not a cross-runtime transfer test, distributed checkpoint test, portability test or scientific reproducibility proof. The test ran once and has no performance metrics.

### Benchmark status — requirement 6
No benchmark was performed. The smoke test is functional only. No repeated-trial timing distributions, storage measurements, memory overhead, throughput, CPU cost or comparison to native baselines were recorded. No benchmark implementation was added.

### External review — requirement 7
No external researcher or patent counsel was contacted or engaged. No independent report or legal opinion exists. Fees, conflicts, availability and professional scope remain to be agreed.

### Documentation written
- Added `docs/research/RESEARCH-EXECUTION-UPDATE-003.md` with status, source links, experiment details and explicit non-claims.
- Updated `docs/CURRENT_STATE.md` and this progress log.
- No product/runtime/language/adapter implementation or new experiment software was built.

### Verified commits
- Execution update report: `3e57cde66a718e0bd554a593e88be47bb8025d90`.


### Repository follow-through
- Evidence register update: `115da52cadef80ab567da0e3c2dac4e2042334dc`.
- Bibliography update: `276cf7a80a0b8d0edba35b94901073e5fde90dd9`.
- Experiment README status correction: `f7fb159ac7437ae7f2a5340f0d6ad2f6c103a7de`.
- Experiment harness header correction: `fd549defd52c470f4086641709bec21097073ae3`.
- The documentation-only harness change triggered a second CI run `47945566321`; it was still in progress at the last status check. No second result is claimed.


## 2026-12-07 — Research execution update 004

### Objective
Continue the seven outstanding M1 requirements without building a SOMNIA product, runtime, language, adapter, or general implementation.

### New access research
- Inspected Zetech University's current public library e-resource catalogue and MyLOFT access information. It lists institutional resources including IEEE, Wiley Online Library, Taylor & Francis and SAGE Journals, with MyLOFT for off-campus access. This is a lawful route to test if the user's institutional eligibility remains active; it does not prove Scopus, Web of Science, ACM DL, IEEE Standards, or title-level journal backfile entitlements.
- Mapped the remaining DEVS papers to institutional publisher routes: Zeigler (1984) is Taylor & Francis; Zeigler (1987) is SAGE. The 1976 book has Google Books limited-preview and Open Library library-discovery records only, not verified full-text access.
- Inspected KIPI's official patent-agent register page and linked 2024 register. Fredrick Omukubi Otswong'o / FOIPA appears as Active, agent code 311, in that register. Current status must be reconfirmed directly with KIPI before engagement; this is not an attorney-client engagement or legal opinion.

### Benchmark harness added
- Added experiments/checkpoint-lab/checkpoint_benchmark.py with five warm-ups and at least 30 measured trials per runtime. It compares uninterrupted execution to the runtime-native checkpoint/restore path, checks result equality each trial, and writes raw CSV rows containing baseline time, checkpoint-path time, overhead and payload size.
- Extended .github/workflows/checkpoint-lab.yml to run the benchmark and upload the raw CSV artifact.
- Corrected the shell line continuations in the workflow and corrected the smoke-test header so it reflects the prior successful one-run experiment.
- The new benchmark workflow has not yet produced a verified run in this session. The GitHub Actions connector returned no run for the latest workflow commit. No timing data, benchmark conclusion or comparative performance claim is recorded.
- The prior successful one-run smoke test 47944346680 remains the only verified experimental execution. It tested each runtime's own pickle restore, not cross-runtime exchange or distributed rollback.

### External access and review
- No authenticated Scopus/WoS/IEEE Xplore/ACM DL search or export was obtained.
- No remaining DEVS full text was newly accessed or counted as read.
- Full IEEE 1516-2025 and 1516.1-2025 normative texts remain licensed/subscription-gated.
- Public patent screen is not exhaustive; no official family/prosecution audit or qualified legal opinion exists.
- No independent researcher or patent agent was contacted; no written independent review exists.
- Gmail connector access required login/approval and was declined. No outreach email was sent, no passwords/cookies were requested, and no fee or engagement was accepted.

### New documentation
- docs/research/RESEARCH-EXECUTION-UPDATE-004.md
- Evidence register E-112–E-115.
- Bibliography entries 153–163.
- Updated checkpoint lab benchmark harness, workflow and README.

### Verified commits
- Benchmark harness: cfb831e0eb551a14f7917601ab53a15ad6558e9f
- Initial workflow benchmark integration: 97c50ebb728b8ae4dcfba5cec5f776152ef6fade
- Workflow path correction: 0d6abc07f25e79dc70df1d371546b1bb5af7f32a
- Smoke test status header correction: 683400d8d57a98bd452a449675b9353d1df5fbdf
- README benchmark documentation: 1391c8b6f51e8c47bd33e40de7d260112b291282
- Workflow shell continuation correction: 2244c42625a91080300a3caa819c0db6e45538a7, then 675a15887b937ee4cc1f4a9957f23a1af9dffbc4
- Research execution report: 13db593554ab4f9b45fe48d66e5b58c0b4af74c2
- Evidence register: f2afc754ec813ed8b1f78bd7ddd16b2123b6e20b
- Bibliography: d9c78d8f4b561a5a9299fc18ec74ef1bb3bd92f1

**State:** M1 remains open. The next critical dependency is the user's lawful institutional MyLOFT access and the export of raw database results; external review and legal opinion require explicit outreach authorization and professional acceptance.


### Post-update-004 benchmark execution — 2026-12-08 UTC

The new repeated benchmark was executed successfully by GitHub Actions run 47954697269 on commit 675a15887b937ee4cc1f4a9957f23a1af9dffbc4.

- Runner: Ubuntu 26.04.1 LTS, x86_64; Docker Engine 29.4.2; Python 3.13.18.
- Packages: Mesa 3.5.4, SerializableSimpy 0.0.3, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, python-dateutil 4.0.0, tqdm 4.70.1, tzdata 2026.6.
- Both runtime-specific smoke tests passed again.
- 30 measured trials per runtime after five warm-ups; all 60 result comparisons passed.
- Mesa: baseline median 14.9924 ms; checkpoint path median 15.4774 ms; paired added-time median 0.4710 ms (3.15%); median checkpoint 8,861 bytes.
- SerializableSimpy: baseline median 1.5005 ms; checkpoint path median 1.6275 ms; paired added-time median 0.1223 ms (8.13%); median checkpoint 2,157 bytes.
- Full IQRs and exploratory 95% percentile-bootstrap intervals are in docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md.
- Artifact ID 16120072242; artifact ZIP SHA-256 2ae21e0d1e79558150fe1ca6c5dff3479a23e12191c418e5cf0b0621b9b90958; extracted CSV SHA-256 440a95008c1af348ddb5b16c0c89c952ac613cb767be30bf6902898b637e3d0a. The artifact contains 60 data rows and expires 2027-03-08.
- This is one hosted-runner execution of two small fixed workloads. It is an initial repeated microbenchmark, not a publication-grade comparative benchmark, not a cross-runtime test, and not distributed rollback evidence.

### New benchmark record
- Added docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md.
- Appended the verified run and interpretation to docs/research/RESEARCH-EXECUTION-UPDATE-004.md.
- Added evidence E-116 and bibliography entries 164–165.

### Verified commits for benchmark result record
- Results report: 66374a2c4579159ed748060c85f17f0e7f58aaae
- Update 004 addendum: de8fe5a95238593281c1fd0c27bd4a90a6d4c939
- Evidence register: 71ac9cdcc55fdfa86381179c42fd6c58d897e2a4
- Bibliography: 4ac46bed7b4332eb15edbc659a98b75a5d1869a6

M1 remains open. Requirements 5 and 6 now have initial empirical evidence but need broader, independently replicated experiments. Requirements 1–4 and 7 remain blocked or partial as detailed in Update 004.


### Second experiment expansion and replication — 2026-12-08 UTC

- Added experiments/checkpoint-lab/checkpoint_matrix.py. It tests checkpoint points at 25%, 50% and 75% of the fixed workload for each runtime, restores sibling branches, mutates one branch, verifies parent/sibling isolation, re-serializes the unaffected branch and checks continuation against the uninterrupted baseline.
- Extended CI to execute the six-case matrix before the benchmark.
- GitHub Actions run 47955110827 completed successfully on commit 9feee8f69139075f9c952b35c281c6edf8d1863f. All six matrix cases passed; both original smoke tests passed; the 30-trial benchmark ran again for each runtime and all 60 comparisons matched.
- Second-run medians: Mesa baseline 8.1378 ms, checkpoint path 8.4656 ms, paired overhead 0.3328 ms / 4.11%, payload 8,861 bytes. SerializableSimpy baseline 0.8237 ms, checkpoint path 0.8924 ms, paired overhead 0.0678 ms / 8.19%, payload 2,157 bytes.
- Absolute times differed substantially from first CI run, evidencing hosted-runner variability; relative overhead was more stable. Two CI runs do not replace controlled-hardware replication.
- Downloaded and inspected second raw CSV artifact 16121376105. It contains 60 rows; every result_match is True. CSV SHA-256 de494d7d8e9f6d8398817defd12b76260f2cf80bbfb21a4c2d115b79b61d8371; ZIP digest 48fce5da4ad0fae6e661e494153515c25283dccae95058c5564254bdb567566a.
- Expanded docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md with second-run data and limits; appended the second run to RESEARCH-EXECUTION-UPDATE-004.md; added evidence E-117/E-118 and bibliography 166–167.

Verified commits:
- Checkpoint matrix: 6ea68596d982c40c52de36bd34207c6929108487
- Workflow matrix step: 9feee8f69139075f9c952b35c281c6edf8d1863f
- README matrix notes: 41ce6d571fad3a509b8de771e323fa50aa6208f5
- Benchmark results second-run update: cf61a15408d053a0d80610d8486de5e2232772d1
- Update 004 second-run addendum: c12543cb3ee0f3ed2aed8cd22722dfb0943073f9
- Evidence register: d56aab98142cf7dc7739380d7c662ac85a060485
- Bibliography: ead9641d3a2d1ac3e37c636540b68245e454468b

M1 remains open. The empirical checkpoint work is materially stronger but still limited to same-runtime Python pickle checkpoints and toy deterministic models. No HLA/FMI, distributed federation or external I/O checkpoint has been tested.


## 2026-12-12 — Documentation-only M1 consolidation

### Objective
Advance every M1 documentation task that can be completed without user-provided credentials/files, licensed standards access, external professional engagement or independent reviewer participation. User explicitly prohibited code generation; this session was documentation-only.

### Repository context read
- Read live CURRENT_STATE.md, DECISIONS.md, PROGRESS_LOG.md and SESSION_PROTOCOL.md.
- Read the M1 access-gates protocol, final M1 assessment, formal semantics, benchmark protocol, independent expert/legal review protocol and latest benchmark results.
- Reconciled the existing two-runtime CI results and the earlier incomplete status notes. No new experiment or benchmark was run in this session.

### Documentation completed
1. Added docs/research/M1-DOCUMENTATION-WORKPLAN-001.md with ten work packages, acceptance evidence, dependency boundaries, status vocabulary and M1 closure rule.
2. Added docs/specifications/FORMAL-REQUIREMENTS-AND-CONFORMANCE-CRITERIA-001.md with 20 candidate requirements, assurance levels A0–A4, verification evidence and explicit non-claims.
3. Added docs/research/STANDARDS-AUDIT-MATRIX-001.md with the relevant standards/implementation inventory, evidence classes, clause-level audit record schema, cross-standard responsibility map and audit stop rules.
4. Added docs/research/CHECKPOINT-EXPERIMENT-AND-FAILURE-MATRIX-002.md with 26 test scenarios, expected oracles, failure conditions, current evidence status and FMI/HLA-specific checklists.
5. Added docs/research/BENCHMARK-ANALYSIS-PLAN-002.md with benchmark estimands, baseline hierarchy, workload families, replication design, statistical analysis and reporting requirements.
6. Added docs/research/NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md with 12 candidate claims, known prior art, current classification, falsifiers, no-go conditions and permitted wording.
7. Added docs/research/PATENT-SEARCH-AND-CLAIM-CHART-WORKBOOK-001.md with patent search coverage, family verification, neutral claim-chart worksheets, counsel scope and qualification/conflict fields.
8. Added docs/research/INDEPENDENT-REVIEW-PACKAGE-001.md with reviewer dossier manifest, discipline-specific questions, independence/conflict checks, report template and author-response log.
9. Added docs/research/M1-CLOSURE-DECISION-RECORD-TEMPLATE-001.md for evidence-based GO / CONDITIONAL GO / REDESIGN / NO-GO decision.
10. Added docs/research/SYSTEMATIC-REVIEW-SCREENING-AND-EXTRACTION-PROTOCOL-002.md with review questions, inclusion/exclusion, screening codes, deduplication, extraction, quality appraisal, PRISMA accounting and citation chaining.
11. Added docs/research/GOVERNANCE-LICENSING-AND-PUBLICATION-READINESS-001.md covering source/documentation/dependency licenses, contributor rights, standards terms, trademark, governance, open-core boundary and publication claims.
12. Updated docs/CURRENT_STATE.md to version 0.7.0 and recorded this documentation-only pass.

### Research interpretation and decisions
- No new technical or architectural decision was made. D-009 and D-012 through D-016 remain unchanged.
- The formal requirements and conformance criteria are candidate research requirements, not approved product requirements, implementation or proof.
- The standards matrix is an audit instrument, not evidence that licensed IEEE 2025 clauses or all implementation APIs have been audited.
- The experiment matrix records existing PASS results only for the exact Mesa/SerializableSimpy tests previously run; all new distributed, FMI/HLA, cross-platform and negative cases remain NOT RUN or BLOCKED.
- Patent workbook and reviewer package are prepared documents only. No patent counsel or reviewer was contacted or engaged.
- Systematic-review protocol does not imply that authenticated database searches, exports, screening or PRISMA counts have occurred.
- M1 remains open. No product, runtime, language, adapter, UI or prototype was built; no code was generated.

### Verified commits
- M1 workplan: 28346148d2abfb3e125eed3bee9fb9358a38746c
- Formal requirements: 6e28ca3ccf262340f682142ca61977563597ec0b
- Standards audit matrix: 66df02808ca3bf3472beeb06bea9f09908a9d7bb
- Checkpoint experiment matrix: fab4ba9c834a21f9945c17e54608b3448984dfeb
- Benchmark analysis plan: 2053ceebfe815f9ccc9dfec6d274bec3f575a008
- Novelty claims matrix: 6204ba22eff42a8b08f53113ab829b0d82899004
- Patent workbook: 606dd0c701568b85072f8d7b8be693bd2d7e5659
- Independent review package: 0ac9f38879dc2083bcfc6a554823fa9b56488366
- M1 closure template: bc89bb281dc4637a207d883b9e432adb5507d306
- Systematic review protocol: 844d7790b29faf3dec5a48b9da34df47128aa865
- Governance/publication framework: 5a5edca12812fd2a96ef28400680a3e36297c907
- CURRENT_STATE refresh: abe910a7e0469cdf3a0b7785bdf28dfd451d7290

### Remaining limitations
- Authenticated database sessions and exports remain unavailable.
- Remaining foundational DEVS full texts remain to be obtained and read.
- Full IEEE 1516-2025 and 1516.1-2025 normative texts remain gated.
- Exhaustive patent-family/prosecution/legal review remains external.
- HLA/FMI and distributed checkpoint experiments remain unrun.
- Controlled-hardware benchmarks and strong native baselines remain outstanding.
- Independent technical review and legal opinion remain outstanding.
- Final governance, licensing and publication decisions remain open.

### Next actions
1. When lawful source access is available, execute the frozen academic database searches and preserve raw exports.
2. Obtain remaining DEVS primary texts and complete page-level reading ledger.
3. Obtain full normative IEEE texts and fill clause-level standards matrix.
4. Conduct HLA/FMI and distributed consistency tests using real supported implementations.
5. Run controlled comparative benchmarks using matched workloads and strong native baselines.
6. Have qualified patent counsel execute official family/claim/legal-status review.
7. Obtain independent written technical review of the frozen dossier.
8. Complete and approve the M1 closure decision record only after the evidence is assembled.

**M1 remains open.**


## 2026-12-12 — M1 research execution update 005

### Objective
Execute all seven outstanding M1 workstreams as far as lawful public-source research and available tools permit. No SOMNIA code or product implementation was generated.

### Research completed
1. Academic access: rechecked official Scopus, Web of Science, IEEE Xplore and ACM Digital Library search/export guidance. Identified and rechecked Zetech University Library's MyLOFT off-campus access route and contact addresses. No authenticated session, raw export, database result count, deduplication or PRISMA screening was performed.
2. DEVS primary texts: rechecked lawful access status for Zeigler 1976, 1984, 1987 and Zeigler/Praehofer/Kim 2000. 1976 remains Preview Only in the catalogue; Taylor & Francis and SAGE full texts are access-controlled; Elsevier 2000 book remains purchase/reading gated. No new full-text reading is claimed.
3. Standards and implementation: rechecked official IEEE 1516-2025 and 1516.1-2025 records and confirmed purchase/subscription gating. Rechecked FMI 3.0.2 and OpenModelica FMI 3.0.2 support status. Performed a substantial public-source audit of MicroRTI's HLA 4 implementation, including the engine documentation and self-authored conformance matrix. Also rechecked MAK RTI, OpenRTI and TrickHLA.
4. Patent landscape: re-examined public disclosures and family discovery records for US20250068813A1, US8296119B2, WO2020146011A1 and JP2015121847A. Reconfirmed official USPTO, WIPO, EPO and KIPI register routes. No exhaustive CPC/IPC search, official family reconciliation, prosecution-history audit or legal opinion was performed.
5. Experiments: rechecked the repository's two existing successful CI executions and six-case checkpoint/branch-isolation matrix. No new HLA/FMI or distributed experiment was executed; MicroRTI is now identified as a concrete HLA 4 target for future reproducible tests.
6. Benchmarks: rechecked both existing 30-trial-per-runtime runs and raw-data checksums. No controlled-hardware run, new workload, native baseline comparison or CPU/memory profiling was performed.
7. Independent review: revalidated public profiles/contact routes for Wainer, Sarjoughian and Vangheluwe. No one was contacted or engaged; no written independent report or legal opinion exists.

### Most important new technical finding
MicroRTI is a public open-source HLA 4 implementation. Its documentation describes whole-federation state snapshots, time-management queues, queued messages, callback hold queues, versioned snapshot format, CRC checking and optional persistent snapshot files. It reports a substantial test suite and third-party Federate Protocol interop, but explicitly states that no recognized-authority formal conformance test has been run and it is not certified. The published matrix is self-described as mechanical source-tree/test evidence, not a certificate. Its docs also list interpretation points, known limitations, no snapshot format migration and no cross-RTI checkpoint portability guarantee.

This materially weakens any claim that HLA federation save/restore, scheduler-state capture, queued-message preservation, snapshot versioning or integrity checks are absent from current implementations. It does not establish cross-RTI snapshot transfer, FMI/HLA combined restoration, external application-state completeness or universal runtime-neutral checkpoint interchange.

### Files updated
- Added docs/research/RESEARCH-EXECUTION-UPDATE-005.md.
- Added evidence register entries E-119 through E-126.
- Added bibliography entries 168 through 198.
- Updated docs/CURRENT_STATE.md with gate status and the MicroRTI finding.

### Decisions
No formal decision was changed. D-012 through D-016 remain unchanged pending a deliberate review of the new evidence. No architecture or implementation was authorized.

### Limitations
- Institutional authentication and database exports remain unavailable.
- Lawful full-text access to remaining DEVS sources remains outstanding.
- Full IEEE 2025 normative text remains gated.
- Exhaustive patent-family/prosecution and qualified legal opinion remain outstanding.
- No actual MicroRTI/HLA, FMI, HLA/FMI or distributed checkpoint test was run.
- Controlled-hardware benchmarks and stronger native baselines remain outstanding.
- No independent reviewer has accepted or delivered a written report.
- No external messages were sent and no paid engagement was accepted.

### Verified commits
- Research Execution Update 005: 71cb3b15567d51f8dd77c279bc364b0c7c8fb10f
- Evidence register: 8f5accb6ce977426652cf5c89dd98632327df8d0
- Bibliography: 4baec0ef96fe66085200acc1be7324fcd89275b8
- CURRENT_STATE: 516d7af3c9d72e3c46f0fff1e533518dbe7f6ca4

### Next actions
1. Obtain an authenticated institutional library session through the user's lawful account and run the frozen database queries, preserving raw exports.
2. Request lawful ILL/library access for Zeigler 1976 and 2000 and purchase/authorized access for the 1984 and 1987 publisher articles if needed.
3. Obtain authorized IEEE 1516-2025/1516.1-2025 full texts and complete clause-level audit.
4. Use official patent registers and qualified counsel for family, prosecution, patentability and FTO review.
5. Execute a real MicroRTI federation save/restore experiment and FMI FMU plus importer/master state tests, including negative and failure cases.
6. Run controlled benchmarks on pinned hardware with strong runtime-native baselines and representative workloads.
7. Obtain written independent technical review of the frozen dossier.

**M1 remains open.**


### Follow-up cross-document updates
- Added MicroRTI HLA 4 implementation audit to docs/research/STANDARDS-AUDIT-MATRIX-001.md. Commit: 15e25497dd54c17f0f228e8e17bccf77f8768bbc.
- Added MicroRTI prior-art impact and narrowed candidate research question to docs/research/NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md. Commit: 91a845637a33acdf9eb719d52a89b40bdbfbc398.
- Cross-linked both addenda in docs/CURRENT_STATE.md. Commit: dd700a5600ee17d464f6fda5478a2f13d013983c.
- Final live fetch confirmed the update report, evidence register, bibliography, standards matrix, novelty matrix, current state and progress log are present on the default branch.

**M1 remains open.**
