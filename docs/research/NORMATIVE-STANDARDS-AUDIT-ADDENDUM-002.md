# Normative Standards Audit Addendum — SSP, HLA and Workflow Provenance

**Date:** 2026-12-07  
**Status:** Public normative text examined where accessible; IEEE HLA full standards and complete implementation conformance remain access-limited.

## 1. SSP 2.0.1 — direct normative text examined

The official SSP 2.0.1 specification (dated 2026-05-05) was examined beyond its overview, including common concepts, extensibility, versioning/layered standards, content addressing, system package, system structure description, parameter values, mappings and signal dictionaries.

### 1.1 Core scope and capabilities
SSP defines a tool-independent XML/ZIP-based format to describe, package and exchange system structures and parameterization. It supports networks of components and signal flow, FMUs, Modelica models, nested SSP/SSD components, parameter bindings, units, signal dictionaries, variants, URI references, metadata and digital signatures.

### 1.2 Execution settings boundary
Section 1.2.4 states that complete ready-to-simulate system instances may be packaged, but solver/master execution settings are execution-system-specific. The core SSP standard does not include those settings; layered standards are expected to cover them. The DefaultExperiment element specifies only start and stop time; solver step size and tolerance are not global SSP fields because they depend on solver/master algorithms.

### 1.3 Extensibility
Section 2.1 supports:
- XML annotations in SSP XML entities, with arbitrary XML content and namespace/schema support;
- arbitrary extra files under a namespace-specific extra/ package path;
- reverse-domain namespace identifiers to avoid collisions;
- MIME-type-based format dispatch.

Section 2.2 establishes layered standards and version mixing. It explicitly allows individual XML documents and referenced resources within a package to conform to different standard versions. This is relevant to future checkpoint metadata: SSP already has a layered extension route, so a separate proprietary package format is not justified.

### 1.4 Content addressing and resources
Section 2.3 uses URIs for references, including relative and absolute URIs and implementation-supported schemes. It provides dependency addressing and integration with repositories/PLM systems. It does not itself define cryptographic integrity of all referenced resources or portable runtime state restoration.

### 1.5 SSP conclusion
SSP is a strong baseline for simulation-system packaging and composition. It does not define a universal runtime checkpoint protocol in the core clauses examined. Any proposed checkpoint metadata should first be prototyped as an SSP layered-standard extension or package extra file and compared against native runtime APIs.

## 2. HLA IEEE 1516-2025 family — accessible official record

The IEEE SA public record confirms:
- IEEE 1516-2025 Framework and Rules is active and supersedes 1516-2010.
- It was board-approved 2025-02-14 and published 2025-05-14.
- IEEE 1516.1-2025 defines standard RTI services and interfaces.
- IEEE 1516.2-2025 defines OMT format and syntax.

The full normative text is subscription/purchase gated. This pass did not perform a clause-by-clause audit of 1516-2025 or 1516.1-2025. Prior HLA save/restore review was based on accessible earlier standard material, product documentation and research literature. A full 2025 normative audit is still required before stating exact current clauses.

## 3. RO-Crate 1.2 / WRROC 0.6

### 3.1 RO-Crate profiles and custom vocabularies
The RO-Crate 1.2 profile specification allows profile crates to declare extension terms and a JSON-LD context. A profile may define terms as DefinedTerm, rdfs:Class or rdf:Property, and provide persistent/versioned context URIs. The JSON-LD appendix says extensions should prefer Schema.org terms where suitable; other terms must be mapped in the JSON-LD context. Custom vocabulary terms can be documented using stable web URIs.

### 3.2 WRROC profiles
The current public WRROC collection describes three profiles at version 0.6:
- Process Run Crate: records execution of one or more tools contributing to a computation.
- Workflow Run Crate: records coordinated execution driven by a computational workflow.
- Provenance Run Crate: extends Workflow Run Crate with more detailed internal-step provenance.

These profiles capture retrospective workflow provenance and associated products. They do not define the semantics or correctness of simulator-native checkpoint bytes, global distributed consistency, RTI restore behavior, solver state migration or cross-runtime compatibility.

### 3.3 Consequence for SOMNIA
Checkpoint and branch records can be linked as crate entities and payload files with a custom vocabulary. This is enough for an experiment, but not a guarantee of interoperability. If independent implementations need shared mandatory semantics and validation, the appropriate path may be a formal profile or SSP layered standard, not a separate generic provenance format.

## 4. FMI 3.0.2 status

The previous FMI 3.0.2 state API audit remains the working basis. This addendum does not claim a new complete clause-by-clause FMI reread. A complete normative audit should cross-reference each state API function, capability flag, lifecycle constraint, serialization guarantee and importer/master responsibility against the official specification and testable implementation behavior.

## 5. Audit gaps
- Full licensed IEEE 1516-2025 and 1516.1-2025 text not available in the current research context.
- SSP XML schemas and all candidate layered standards not validated against real vendor packages.
- WRROC example crates not run through validators in this session.
- CWLProv profile clauses and BagIt packaging not fully re-audited in this pass.
- No two-independent-tool conformance test.

## 6. Sources
- SSP 2.0.1: https://ssp-standard.org/docs/2.0.1/
- IEEE 1516-2025: https://standards.ieee.org/ieee/1516/6687/
- RO-Crate 1.2 profiles: https://www.researchobject.org/ro-crate/specification/1.2/profiles
- RO-Crate JSON-LD extension: https://www.researchobject.org/ro-crate/specification/1.2/appendix/jsonld.html
- WRROC profile collection: https://www.researchobject.org/workflow-run-crate/profiles/
- Process Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/process_run_crate/
- Workflow Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/workflow_run_crate/
- Provenance Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/provenance_run_crate/index.html
