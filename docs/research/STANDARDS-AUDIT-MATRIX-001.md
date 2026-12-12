# Standards and Implementation Audit Matrix 001

**Date:** 2026-12-12  
**Status:** Audit-control document; not a claim that listed standards have been fully audited.

## 1. Purpose

This matrix provides a common evidence record for standards and implementations relevant to SOMNIA M1. It prevents normative requirements, official explanatory documentation, vendor capability claims, source-code observations and experiments from being treated as equivalent evidence.

Exact clause numbers and normative quotations must be added only after the authoritative edition is available and inspected. No clause number is invented here.

## 2. Evidence classes

- **N — Normative:** exact text from authoritative standard edition.
- **G — Official guidance:** official user guide or implementation guide; not necessarily normative.
- **I — Implementation:** source code, API declaration, product manual or version-specific support statement.
- **O — Observation:** behavior observed in a reproducible experiment.
- **S — Secondary:** peer-reviewed analysis or other secondary source.
- **M — Metadata only:** bibliographic record, abstract, catalogue entry or version listing.

Every audit row identifies class, source version, access date and exact location.

## 3. Standards and implementation register

| Area | Baseline/source | Edition/version | Current evidence position | Remaining audit work |
|---|---|---|---|---|
| FMI | FMI specification | FMI 3.0.2 | Official specification and state/serialization sections examined; see FMI review. | Finish clause-level traceability; test actual FMUs and importer/master-owned state; inspect implementation support by version. |
| SSP | SSP specification | SSP 2.0.1 | Normative text examined in selected areas; significant overlap in packaging, hierarchy, variants, metadata and extensions identified. | Complete all in-scope clauses and layered-standard dependencies; inspect independent generated packages; validate extension use. |
| HLA | IEEE 1516 family | IEEE 1516-2025 | Public IEEE record confirms edition/status; full normative text unavailable in this review. | Obtain licensed text; clause-level audit of federation save/restore, time management, synchronization and compatibility. |
| HLA RTI services | IEEE 1516.1 | IEEE 1516.1-2025 | Public record and prior-edition/product evidence reviewed; full 2025 text gated. | Full normative audit and version-specific RTI support matrix. |
| HLA object model | IEEE 1516.2 | Applicable current edition | Not comprehensively audited. | Audit FOM/SOM schema/versioning and restore compatibility implications. |
| RO-Crate | RO-Crate specification | 1.2 and current guidance | Core structure and extension guidance examined. | Verify exact normative profile constraints and package validation. |
| WRROC | WRROC | 0.6 profiles | Process Run, Workflow Run and Provenance Run concepts examined; no simulation restore semantics identified in reviewed profiles. | Profile requirement trace; JSON-LD context and validator audit; test custom terms and linked payloads. |
| CWL | Common Workflow Language | v1.2.0 | Official specification examined at high level. | Full relevant normative audit for workflow execution and input/output identity. |
| CWLProv | CWLProv | Applicable profile/version | BagIt/Research Object/PROV packaging approach reviewed. | Exact profile and serialization constraints; validator and interoperability tests. |
| W3C PROV | PROV-DM / PROV-O | Relevant W3C Recommendations | Core entities, activities, agents and relations reviewed. | Map branch/checkpoint lifecycle to exact constraints; do not claim PROV proves payload validity. |
| JSON-LD | JSON-LD | 1.1 | Used by RO-Crate/WRROC; detailed audit incomplete. | Context processing, term expansion, remote context pinning and validation/security implications. |
| Modelica | Modelica Language Specification | 3.6 | Targeted semantic review performed. | Clause-level audit only if relevant to retained requirement; avoid duplicating Modelica semantics. |
| Ptolemy II | Actor semantics/directors | Version-specific | Actor model and heterogeneous directors reviewed conceptually. | Code/API audit for state, scheduler, director and checkpoint behavior. |
| AnyLogic | Product documentation | Exact version needed | Snapshot/experiment features reviewed from public documentation. | Obtain exact version/manual and test serialization boundaries. |
| Simulink | State/operating point docs | Exact release needed | State logging/operating point reviewed conceptually. | Exact release audit and restore experiment. |
| Repast / SimPy / Mesa | Runtime APIs | Exact tested versions | Public API comparison and Mesa/SerializableSimpy experiments. | Source/API inspection of state ownership and checkpoint behavior; expand workloads. |
| OpenRTI / Portico / MAK RTI / CERTI / Pitch pRTI | RTI implementations | Exact product versions/bindings | Selected public docs/API status reviewed; support varies and some products remain unverified. | Versioned manual/source audit and observed federation save/restore tests. |

## 4. Required clause-level audit record

For each normative clause, create one row with:

| Field | Meaning |
|---|---|
| Audit ID | Stable identifier, e.g. FMI-STATE-001 |
| Standard and edition | Exact title, edition, version and publication date |
| Clause/annex | Exact clause identifier; never infer |
| Requirement text | Short paraphrase or permitted quotation with precise location |
| Normative strength | SHALL/MUST/SHOULD/MAY as defined by standard |
| Scope | Model, runtime, importer, master, RTI, federate, package or workflow |
| Preconditions | Conditions/capability flags required |
| Required behavior | What conforming implementation must do |
| Error/failure behavior | Required failure or undefined behavior |
| Compatibility rule | Version, platform, binary, schema or implementation scope |
| Evidence class | N/G/I/O/S/M |
| Implementation evidence | Exact product, version, API, source path or manual section |
| Observed test | Test ID and raw result, if run |
| SOMNIA relevance | Reuse, adapter responsibility, candidate gap or irrelevant |
| Confidence | High/medium/low with reason |
| Open issue | Unresolved ambiguity or missing evidence |

## 5. Cross-standard responsibility map

| Responsibility | Primary owner today | SOMNIA research question |
|---|---|---|
| Model semantics | DEVS, Modelica, FMI model description, Ptolemy MoC, native simulator | Is semantic translation required, or should SOMNIA only record identity/capability? |
| Component/system packaging | SSP and related model-description standards | Can existing packages describe all participants and dependencies needed for a run? |
| Local state capture | FMI state API or native runtime API | Which state domains are inside versus outside the FMU/runtime? |
| Federation save/restore | HLA services and RTI implementation | Which products actually support the service and under what restrictions? |
| Distributed consistency | HLA synchronization/time semantics; distributed snapshot/rollback algorithms | Is saved federation state a valid consistent cut, including messages and participant-owned state? |
| Workflow provenance | CWL, WRROC, CWLProv | Can run activities, inputs and outputs be packaged without a new provenance system? |
| Research object packaging | RO-Crate | Can payloads, metadata, profiles and extension vocabularies be packaged and validated? |
| Provenance relations | W3C PROV | Can derivation/branch lineage be expressed? This does not establish restore validity. |
| Runtime-specific restore | Native runtime/RTI/FMU implementation | What compatibility checks and guarantees are actually enforced? |

## 6. Audit stop rules

Do not mark an area complete when:
- full normative text is inaccessible;
- only a summary or abstract has been inspected;
- implementation version is unspecified;
- capability is claimed by vendor but not verified in relevant API/manual;
- method is present in API but unsupported by implementation;
- successful local restore is used to infer distributed or cross-version portability;
- provenance metadata is used as proof of payload correctness.

## 7. Priority audit sequence

1. FMI 3.0.2 state ownership and importer/master boundary.
2. IEEE 1516-2025 and 1516.1-2025 save/restore, time management and compatibility.
3. SSP 2.0.1 full in-scope normative and layered-standard map.
4. WRROC 0.6 profiles, RO-Crate extension and JSON-LD validation.
5. CWLProv and PROV mapping for execution/branch lineage.
6. Version-specific RTI implementation matrix.
7. Independent simulator package generation and restore observations.

## 8. Completion record

An audit package is complete only when it contains exact source edition/access status, clause-level traceability, implementation evidence for named versions, observed tests or explanation why no test is possible, unresolved issues/confidence, and independent review disposition where required.

**Current conclusion:** This matrix improves audit completeness and traceability but does not close licensed-text or implementation-access gaps.


## Addendum — 2026-12-12: HLA 4 implementation evidence (MicroRTI)

New public implementation examined: MicroRTI, an open-source Rust HLA 4 RTI/client for IEEE 1516-2025, 1516.1-2025 and 1516.2-2025.

| Audit dimension | Public implementation evidence | Evidence class | Limitation / follow-up |
|---|---|---|---|
| HLA edition | Project states HLA 4 implementation; Rust engine and Federate Protocol client/server | Project documentation/source | No recognized-authority conformance certification reported |
| Service coverage | Engine docs state handlers for all 178 Federate Protocol request alternatives in clauses 4–10; public matrix reports implementation/emission coverage | Self-authored source/test matrix | Project explicitly says handler existence is not a conformance claim |
| Save/restore protocol | State machines for federation save/restore and associated callbacks/services | Implementation documentation and matrix | Reproduce against a real running RTI and compare with licensed normative clauses |
| State ownership | Whole Federation state is serialized; includes federation, federate, objects, DDM, ownership, time, queues, retractions, coordination, hold queues and MOM | Implementation architecture docs | Application/federate model state is still saved by the federate; external resources are not automatically captured |
| Time and pending messages | Time manager state, receive-order and timestamp-order queues, retraction records, sent regions and hold queues are described as snapshot state | Implementation architecture docs | Need adversarial test of in-flight messages and a full independent consistency review |
| Snapshot encoding | Postcard snapshot, version 8; CRC-32 checked before decode | Implementation docs | No snapshot migration; prior formats rejected |
| Persistence | Optional FileSnapshotStore / save_directory persists snapshots beyond RTI process lifetime; otherwise memory-only | Server docs | Persistence and crash durability require actual fault-injection tests |
| Compatibility | Snapshot format is versioned and incompatible formats rejected; no migration | Implementation docs | No cross-RTI portability claim; standard does not require RTI-to-RTI save-image interchange |
| Test evidence | Project reports about 1,800 tests, third-party Java/C++ Federate Protocol scenarios and 24-step interop scenario against one other RTI | Project-reported tests | Two federates maximum in the Java scenarios; several services/scenarios omitted; no formal conformance test |
| Open issues | Project documents MOM ambiguities, implementation choices, unsupported custom logical-time types and other limitations | Self-disclosed | Must be considered in any compatibility test matrix |

### Audit conclusion
MicroRTI is a concrete contemporary HLA 4 implementation of federation save/restore and state capture. It materially expands the implementation prior-art baseline. It does not prove cross-RTI checkpoint interchange, nor does it solve the separate state ownership problem spanning a federate's application model, FMI FMU, importer/master/solver and external inputs.

Sources:
- https://github.com/microrti/microrti
- https://github.com/microrti/microrti/blob/main/docs/COMPLIANCE.md
- https://docs.rs/crate/microrti-engine/latest

This is a public-source desk audit, not an independently reproduced implementation audit or formal conformance certification.
