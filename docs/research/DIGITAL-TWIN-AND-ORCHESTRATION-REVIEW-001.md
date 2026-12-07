# Digital Twin and Simulation Orchestration Prior-Art Review

**Date:** 2026-12-07  
**Status:** Targeted desk review; not a systematic review.

## 1. Executive finding

“Digital twin platform” covers several different families. Operational IoT twin middleware, industrial asset models, simulation/co-simulation environments, 3D scene systems and experiment tracking solve different problems. SOMNIA's original broad feature set overlaps heavily with this ecosystem.

The strongest new findings are:
- SSP 2.0.1 already packages tool-independent hierarchical simulation systems, FMUs and Modelica models, parameterization, variants, metadata, signatures, traceability and extension mechanisms.
- mosaik, HELICS, OMSimulator and Ptolemy II are established simulation orchestration/composition systems.
- Eclipse Ditto, AWS IoT TwinMaker and AAS/BaSyx cover operational digital-twin state, data connectivity and asset semantics, but are not interchangeable with scientific simulation runtimes.
- OpenUSD/Omniverse covers layered 3D scene composition and simulation-ready worlds.
- A 2025 IBM patent publication specifically describes coordinated save/restart of diverse cycle-based and event-based simulators.

No evidence supports a new general-purpose simulation platform or computing category. A narrow cross-standard conformance study remains a hypothesis only.

## 2. Operational digital twin systems

### Eclipse Ditto
Ditto represents devices as JSON-based Things. It provides HTTP, WebSocket, server-sent events and message-broker connectivity, with reported/desired/current state, synchronization, change notifications and fine-grained access control. Its documentation explicitly describes it as IoT twin middleware, not an end-to-end IoT platform or general simulation engine.

Sources: https://eclipse.dev/ditto/ ; https://eclipse.dev/ditto/intro-overview.html ; https://eclipse.dev/ditto/httpapi-overview.html

### AWS IoT TwinMaker
TwinMaker models equipment, spaces and processes as entities/relationships in a knowledge graph, connects data stores through built-in/custom connectors, and composes 3D scenes with sensor/video overlays. It integrates external simulation and ML services. The reviewed documentation does not define a universal simulator execution or checkpoint contract.

Sources: https://docs.aws.amazon.com/iot-twinmaker/latest/guide/ ; https://aws.amazon.com/documentation-overview/iot-twinmaker/

### Eclipse BaSyx and Asset Administration Shell
BaSyx implements AAS repositories, registries, Submodels and APIs. An AAS identifies an asset and references Submodels; registries advertise descriptors/endpoints while repositories store actual content. Submodel operations can be invoked. This is industrial asset information/service interoperability, not a universal solver or simulator snapshot.

Sources: https://wiki.basyx.org/en/latest/ ; https://wiki.basyx.org/en/latest/content/user_documentation/basyx_components/go/aas_repository/index.html ; https://industrialdigitaltwin.org/en/content-hub/aasspecifications

### FIWARE / NGSI-LD
FIWARE and NGSI-LD are relevant to context data, entity relationships and context interoperability. They should be treated as context infrastructure rather than inherently as simulation runtimes. A deeper normative review of NGSI-LD and Smart Data Models remains open.

Sources: https://www.fiware.org/ ; https://ngsi-ld.org/ ; https://smartdatamodels.org/

## 3. Simulation and co-simulation systems

### mosaik
mosaik is a smart-grid co-simulation framework that composes existing simulators, coordinates them across processes and provides simulator APIs, scheduling, tiered time, measurements and events. Prior SOMNIA review of its 3.7.1 scenario API did not find a generic reset-to-initial-state or checkpoint contract. This is limited to the pages reviewed and is not proof that no extensions exist.

Sources: https://mosaik.readthedocs.io/en/latest/ ; https://mosaik.readthedocs.io/en/latest/mosaik-api/index.html ; https://mosaik.readthedocs.io/en/latest/api_reference/mosaik.html

### HELICS
HELICS coordinates federates through message/value interfaces and time management. This is established federated co-simulation prior art. The public pages examined in this pass did not establish a universal portable cross-federate checkpoint interchange format or generic restore guarantee.

Sources: https://helics.org/ ; https://docs.helics.org/en/main/user-guide/fundamental_topics/federates.html

### OpenModelica OMSimulator
OMSimulator is an FMI- and SSP-based co-simulation environment for connected FMUs, supports system composition and parameterization, exports composite systems as SSP, and provides CLI, C-library and Python interfaces. This is direct prior art for model composition and execution over standards-based FMUs.

Sources: https://openmodelica.org/useresresources/tools/omsimulator/ ; https://openmodelica.org/doc/OpenModelicaUsersGuide/latest/omsimulator.html ; https://github.com/OpenModelica/OMSimulator

### Ptolemy II
Ptolemy II uses actors and directors. Directors implement different models of computation, including discrete event, continuous time, synchronous/reactive, dataflow and process networks. Distinct directors can be composed hierarchically. This is strong prior art for heterogeneous model-of-computation composition.

Sources: https://ptolemy.berkeley.edu/ptolemyII/index.htm ; https://ptolemy.berkeley.edu/publications/semantics.html

## 4. 3D simulation worlds

NVIDIA Omniverse is built on OpenUSD and supplies libraries, SDKs and workflows for physics, rendering and simulation applications. OpenUSD provides a formal layered scene-description and composition model, including references, variants, time-sampled values and conformance provisions. It is relevant to simulation-ready worlds, but is not a general scientific run-provenance or runtime-checkpoint format.

Sources: https://docs.nvidia.com/omniverse/ ; https://aousd.org/usd-core-specification/ ; https://developer.nvidia.com/openusd

## 5. Academic evidence

The 2024 open-source digital-twin framework survey analyzed 14 frameworks across ten dimensions and distinguished data-centric twins from co-simulation/model-based twins. It reports that many frameworks do not include an out-of-the-box simulation engine, while model-based environments such as INTO-CPS provide stronger simulation integration.

A 2025 systematic review of runtime composition in dynamic systems-of-systems examined 80 studies from 2019–2024 and identified heterogeneity, orchestration, semantic interoperability, formal methods and co-simulation as major challenge themes. A 2025 expert survey reports missing standardized interfaces, manual adaptation effort and limited model reuse across lifecycle phases.

Sources:
- Bors et al. (2024), Survey on open-source digital twin frameworks – A case study approach. https://doi.org/10.1002/spe.3305
- Runtime composition in dynamic system of systems (2025). https://doi.org/10.1016/j.jss.2025.112661
- Reif et al. (2025), An Expert Survey on Models and Digital Twins. https://arxiv.org/abs/2506.17313
- NISTIR 8620 (2026), Digital Twins Workshops Summary Report. https://doi.org/10.6028/NIST.IR.8620

## 6. Comparison

| System | Primary role | Simulation execution | Composition | State/checkpoint | Provenance |
|---|---|---|---|---|---|
| Ditto | Operational IoT twin | Not a general simulator | APIs/connectors | Operational twin state | Change events |
| AWS TwinMaker | Industrial twin graph/visualization | Integrates external services | Entity graph/3D scenes | Operational data state | Deployment-specific |
| AAS/BaSyx | Asset/submodel semantics | Not a general simulator | AAS/Submodels | Asset data state | Asset metadata |
| FIWARE | Context data | Not inherently | Context entities | Context state | Deployment-specific |
| Omniverse/OpenUSD | 3D world composition/simulation apps | Through ecosystem apps | Layered scenes/references/variants | Scene state | Asset workflow-specific |
| mosaik | Co-simulation | Yes | Simulator APIs/scheduler | Generic checkpoint not established in reviewed API | Application-dependent |
| HELICS | Federated co-simulation | Yes | Federates/time coordination | No universal portable format established in reviewed docs | Federate-dependent |
| OMSimulator/FMI/SSP | Model composition/execution | Yes | FMUs/SSP | FMU state where supported; master state separate | SSP metadata/traceability |
| Ptolemy II | Heterogeneous computation models | Yes | Hierarchical directors | Runtime-specific | Tool-specific |

## 7. Updated gap statement

Prior art already covers operational twins, asset/submodel semantics, heterogeneous simulation orchestration, model packaging/composition, native state capture, HLA federation save/restore, workflow provenance, experiment tracking and 3D scene composition.

The remaining question is whether a narrowly defined cross-standard conformance contract can machine-check that a packaged multi-runtime experiment is restorable under declared compatibility and consistency assumptions, and link successful restore evidence to branch lineage and provenance. SSP layered standards, HLA, the IBM patent publication and WRROC/PROV all narrow this potential gap. It remains unproven.

## 8. Limitations

Targeted desk review only. No commercial systems installed or benchmarked; no code audits of HELICS, mosaik, Omniverse, BaSyx or FIWARE. Academic papers were examined through accessible metadata/abstract and selected passages, not all end-to-end. Absence claims are limited to reviewed documentation.
