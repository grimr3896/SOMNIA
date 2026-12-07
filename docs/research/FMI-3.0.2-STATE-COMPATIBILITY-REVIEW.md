# FMI 3.0.2 — State and Compatibility Review

**Normative source:** FMI 3.0.2, 2024-11-27. **Status:** Detailed review of state, lifecycle and compatibility sections; not a clause-by-clause review of the entire standard.

## 1. FMI package and interfaces

An FMU is a ZIP package containing modelDescription.xml, platform binaries and/or source, documentation and resources. FMI provides a C API used by an importer. Model Exchange (ME) exposes model equations to an importer solver; Co-Simulation (CS) typically packages its own solver/scheduler; Scheduled Execution (SE) exposes model partitions activated by an importer scheduler.

FMI 3 adds clocks, clocked variables, arrays, structural parameters, binary variables, additional numeric types, terminals/icons, Scheduled Execution and improved Co-Simulation event/early-return facilities.

## 2. Complete FMU state

FMI 3.0.2 §2.2.7.4 states that internal state includes, in particular, continuous states, iteration variables, parameters, inputs, delay buffers, file identifiers and FMU status information. The complete state may include information not exposed through normal variable get/set functions.

Functions:
- fmi3GetFMUState copies the current internal state to an FMUState handle.
- fmi3SetFMUState restores a supplied state. The FMU must not alter the supplied state, allowing repeated restores.
- fmi3FreeFMUState releases resources associated with the handle.
- fmi3SerializedFMUStateSize obtains the byte-vector size.
- fmi3SerializeFMUState writes the state to importer-provided bytes.
- fmi3DeserializeFMUState reconstructs a state from those bytes.

Capability flags:
- canGetAndSetFMUState must be true for get/set/free.
- canSerializeFMUState must be true for serialization and implies canGetAndSetFMUState=true.
The importer must inspect flags; FMI 3.0.2 does not mean every FMU supports serialization.

## 3. Compatibility limits

The normative guarantee is bounded: serialized state must deserialize into a valid state for the same FMU and the same execution platform. Whether it works on another platform for the same FMU, or across different versions of the same FMU, is implementation-dependent. The importer/user cannot generally assume it will work or that failure will be detected. An FMU vendor may document broader guarantees, but these are outside the general guarantee.

Do not conflate:
1. FMI standard version compatibility;
2. FMU binary platform/architecture compatibility;
3. FMU model/version compatibility;
4. serialized-state compatibility.

FMI minor-version features are optional/ignorable within a major version as described in its guiding principles. There is no general cross-major-version FMU compatibility. This does not make state blobs portable across versions.

## 4. Lifecycle and consistency boundaries

FMI has explicit states/modes including Instantiated, Initialization Mode, Event Mode, Configuration Mode, Reconfiguration Mode, Terminated and interface-specific modes such as Continuous-Time Mode. Legal API calls depend on the state machine.

A snapshot must therefore occur at a valid boundary and capture the importer/master's corresponding state. FMI clocks synchronize specific events/partitions at precise instants, potentially independent of continuous-time calls. For a coupled simulation, independently capturing each FMU at unrelated times does not create a consistent global checkpoint.

## 5. What one FMU state does not capture

A single FMU state does not automatically capture:
- importer/co-simulation master algorithm state;
- other connected FMUs;
- global event queues and communication-point ordering;
- exogenous event streams/input data;
- external database/file/network state;
- operating system/environment configuration;
- random generator state unless it is internal and included;
- dependency/runtime binary identity;
- branch graph, intervention, experiment rationale or analysis provenance.

Coordinated checkpointing requires a global snapshot protocol across all participants and the master algorithm.

## 6. Identity and adapter requirements

Record exact FMU ZIP digest, modelDescription digest, FMI version, interface type, capability flags, platform/architecture, resources/dependencies, vendor/tool version, importer/master version, runtime config, and any vendor-specific state compatibility statement.

The instantiationToken helps check that the XML description matches the FMU implementation; it is not a cryptographic digest or trust attestation.

An FMI adapter should inspect capabilities, instantiate under declared interface, capture state only when supported, serialize only when both flags allow it, restore only under compatible FMU/platform identity, record importer state and external inputs, and report unsupported checkpointing explicitly.

If serialization is absent, options are: restart from initial conditions and replay recorded inputs; use vendor-specific checkpoint support; or declare branching/checkpoint restore unsupported. Never silently serialize arbitrary process memory.

## 7. SOMNIA implications

FMI already implements internal state save/restore for capable FMUs. SOMNIA cannot claim snapshotting or branching itself as new. A possible contribution would be coordinated multi-runtime checkpointing, a compatibility envelope, captured master scheduler/external input state, branch lineage and provenance packaging. This still needs comparison against HLA, WRROC and existing workflow tools.

## Sources
- FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/
- FMI Implementers' Guide: https://modelica.github.io/fmi-guides/main/fmi-guide/
- OpenModelica guide: https://openmodelica.org/doc/OpenModelicaUsersGuide/OpenModelicaUsersGuide-latest.pdf

**Inspection limitation:** official full HTML opened; state API, lifecycle, capability flags, description metadata and compatibility principles inspected. Not every clause of the 5,000+ line document or layered FMI standards was audited.
