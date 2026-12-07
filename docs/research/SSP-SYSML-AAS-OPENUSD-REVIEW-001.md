# Simulation-System and Systems-Engineering Standards Review

**Date:** 2026-12-07  
**Status:** Targeted official-specification review.

## 1. Executive finding

The System Structure and Parameterization (SSP) 2.0.1 standard is a major prior-art discovery. It already provides a tool-independent XML/ZIP format for complete or partial simulation systems, hierarchical components, FMUs and Modelica models, signal connections, parameterization, units, variants, resource references, traceability metadata, digital signatures and layered extensions.

SSP does not, in the reviewed core clauses, define a universal execution snapshot, a consistent distributed cut or a cross-runtime restore-compatibility protocol. But it has extension mechanisms designed for layered standards. Any future SOMNIA proposal should be evaluated as an SSP layered standard or conformance tool before creating a new package format.

## 2. SSP 2.0.1 — detailed overlap

The current official specification describes SSP as a tool-independent format to describe, package and exchange complete systems consisting of interconnected component models and their parameterization. FMI describes a single simulation model; SSP describes systems of multiple connected models, including hierarchies and parameterization.

Documented features include:
- hierarchical systems and connected components;
- FMUs, nested SSP/SSD, Modelica models and extensible component types;
- connectors, signal connections and signal dictionaries;
- parameter sets, bindings and mappings;
- units and automatic conversion/checking;
- multiple system-structure variants in one package;
- ZIP packaging of system descriptions, FMUs, parameter files and other resources;
- URI references to local/remote resources;
- metadata, digital signatures and traceability;
- annotations, extra files, MIME-type dispatch and layered standards.

SSP 2.0 added FMI 3.0 features including Scheduled Execution, clocks, arrays and structural parameters, plus Modelica components and traceability metadata. The official current page reports 2.0.1 dated 2026-05-05.

Primary source: https://ssp-standard.org/docs/main/ ; release: https://ssp-standard.org/docs/2.0.1/

## 3. SSP boundaries

The specification explicitly leaves execution-specific solver/master settings outside the core system description, with the possibility of layered standards. Its content-addressing section defines URI-based references and dependency locations; URI addressing is not itself proof of cryptographic integrity or semantic equivalence.

The reviewed core clauses do not define:
- a universal multi-runtime checkpoint payload schema;
- a consistent distributed cut including all in-flight messages and scheduler queues;
- portable opaque runtime state across different builds/platforms;
- causal semantics for interventions;
- universal branch replay or scientific equivalence guarantees.

These are limits of the clauses reviewed, not proof that no implementation-specific or layered extension addresses them.

SSP has extension mechanisms through XML annotations, extra files under a namespace and MIME-type-based dispatch. Layered standards can be third-party or maintained by the Modelica Association. Therefore a future simulation-specific extension should first be evaluated within SSP's existing extension model.

## 4. Modelica 3.6

Modelica is an object-oriented language for heterogeneous multi-domain models described by differential, algebraic and discrete equations. Its specification defines connectors, equations, events, synchronous language elements, state machines and unit expressions. Its synchronous data-flow and event semantics demonstrate why one generic discrete transition function cannot safely represent every model runtime.

Sources:
- https://specification.modelica.org/maint/3.6/
- https://specification.modelica.org/maint/3.6/equations.html

## 5. SysML v2 and KerML

SysML v2 defines formal systems-modeling syntax/semantics and API/services; KerML is its foundational semantic modeling kernel. The OMG specification family includes language, transformation, API/services and machine-readable interchange artifacts. This weakens broad claims about a new universal systems model or model API.

SysML v2 is not itself a universal simulator execution/checkpoint runtime.

Sources:
- https://www.omg.org/spec/SysML
- https://sysml.org/sysml-v2/specs/

## 6. Asset Administration Shell

AAS defines a standardized digital representation of assets, Submodels and APIs. BaSyx implements AAS repositories, registries and Submodel operations. AAS asset properties and Submodels should not be conflated with the full internal state of a numerical solver, discrete-event scheduler or co-simulation master.

Sources:
- https://industrialdigitaltwin.org/en/content-hub/aasspecifications
- https://wiki.basyx.org/en/latest/content/user_documentation/basyx_components/go/aas_repository/index.html

## 7. OpenUSD

OpenUSD specifies a layered compositional scene-description model with references, variants, time-sampled values and extensible metadata. It is strong prior art for simulation-ready 3D worlds, but not a general scientific runtime checkpoint or provenance protocol.

Sources:
- https://aousd.org/usd-core-specification/
- https://docs.nvidia.com/omniverse/

## 8. Standards comparison

| Standard | Model/system structure | Composition | Parameters/units | Metadata/provenance | Runtime checkpoint |
|---|---|---|---|---|---|
| FMI 3.0.2 | Single FMU interface | ME/CS/SE interfaces | Variables/units | FMU metadata | State APIs if capability flags permit |
| SSP 2.0.1 | Complete/partial simulation system | Hierarchical FMU/Modelica/other components | Parameter sets/mappings/unit handling | Metadata, signatures, traceability, extensions | No universal state restore schema in reviewed core |
| Modelica 3.6 | Equation-based model language | Connectors/classes/equations | Types/units | Tool/language metadata | Runtime-specific solver state |
| SysML v2/KerML | Systems engineering semantics | System decomposition | Semantic types/libraries | APIs and transformations | Not a general simulation checkpoint format |
| AAS | Asset/submodel information model | Asset/Submodel references | Semantic data specifications | Asset metadata | Asset data, not solver/federation state |
| OpenUSD | Layered scene description | References/variants/composition | Typed attributes/time samples | Scene metadata | Scene state, not generic simulator state |

## 9. Recommendation

Do not design a SOMNIA model package, system composition language or general simulation ontology. Test whether SSP 2.0.1 + FMI 3.0.2 + runtime-native state APIs + WRROC/PROV can satisfy the use case. Only add semantics demonstrably absent from that stack. Prefer an SSP layered extension or validator over a new core standard.

## 10. Limitations

SSP overview, use cases, features, extension mechanisms, versioning, content addressing, package and traceability clauses were examined. A full audit of all SSP schemas and every layered standard was not completed. SysML v2, AAS and OpenUSD were reviewed at official overview/specification-entry level, not by full implementation audit.
