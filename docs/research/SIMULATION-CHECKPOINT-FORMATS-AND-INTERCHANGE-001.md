# Simulation Checkpoint and Restart Formats: Interchange Survey

**Date:** 2026-12-07  
**Status:** Survey of representative formats and mechanisms; not an exhaustive standards inventory.

## Executive finding

There is no single general simulation checkpoint interchange format evident in the sources reviewed. Existing formats are generally runtime-, solver-, application-, process- or workflow-specific. They solve different layers and should not be compared as though all are portable simulator-state formats.

## Representative mechanisms

| System/format | Captured state | Interchange/portability | Important limitation |
|---|---|---|---|
| HLA federation save | RTI state, undelivered RTI messages, plus each federate's application-defined state | Federation-level save/restore; RTI-to-RTI restore not required | Not a common checkpoint byte format; application and RTI state formats remain implementation-specific |
| FMI 3 FMU serialized state | FMU-internal state | Same FMU and same execution platform required; wider compatibility implementation-dependent | Does not include importer/master scheduler or whole coupled system |
| AnyLogic snapshots | Model state through platform snapshot/serialization facilities | AnyLogic runtime/project dependent | Not a cross-simulator interchange format; non-serializable/external resources complicate capture |
| Simulink operating point/final state | Model operating point and selected logged state | MATLAB/Simulink model/toolchain specific | Does not create a general heterogeneous federation checkpoint |
| OpenFOAM time directories/restart fields | Field values and simulation state written at time steps | OpenFOAM case/version/solver/config dependent | Restart is solver/case-specific; not a universal interchange format |
| Cirrus/ECLIPSE restart files | Reservoir simulation state at selected times | Simulator-specific; format options and grid restrictions apply | Binary/HDF5 restart data do not imply semantic portability |
| DMTCP .dmtcp images | Process memory, threads and intercepted process/library state across coordinated processes | DMTCP runtime/version/environment dependent; 4.0.0 introduced a breaking checkpoint-image format | Process-level checkpoint, not scientific model-level schema; external resources and unsupported system calls matter |
| CRIU images | Linux process tree, memory and kernel-exposed resources | Kernel, architecture, namespaces, resource and feature constraints | Process restore is not simulation semantic interchange |
| Trick/TrickHLA checkpoint hooks | Trick simulation variables/state via framework checkpoint facilities, coordinated with HLA save/restore | Trick/TrickHLA build and configured checkpoint implementation dependent | Framework integration, not generic cross-runtime format |
| CWLProv/WRROC/RO-Crate | Workflow/run files, metadata, logs and provenance | Interoperable research package and metadata | May package checkpoint bytes, but does not define their restore semantics |

## Key distinctions

### Application/model checkpoint
Captures model-owned state using a simulator's own serialization or restart facility. It may include numerical variables and solver state, but often omits external process/RTI queues.

### Process checkpoint
Captures OS process state (memory, threads, descriptors and related kernel resources). It can restart a process but does not necessarily make the scientific model portable or explain what the state means.

### Federation/distributed checkpoint
Coordinates multiple participants and captures communication state needed for a consistent global continuation. HLA and distributed snapshot/recovery protocols address this layer.

### Provenance package
Describes the run, inputs, outputs, code, environment and relationships. WRROC/CWLProv can package opaque checkpoint files, but provenance and checksum validation are not proof of successful restoration.

## Format evolution is itself a compatibility risk

DMTCP 4.0.0 release notes explicitly state that its new checkpoint-image format is breaking and images are not compatible with older releases. DMTCP's quick-start docs describe .dmtcp files and a restart script, and explain that included libraries can aid some migration scenarios. This is evidence that even mature checkpoint systems need explicit format-version and compatibility policy.

CRIU requires kernel features and supported architectures; its own check commands distinguish base support from additional features required by a process's resources. Thus a checkpoint format label alone is not enough to establish restore compatibility.

## Candidate checkpoint envelope for SOMNIA

Do not create a new opaque binary checkpoint format. If a narrow SOMNIA layer survives the research gate, define a manifest/envelope that references runtime-native payloads:

- Checkpoint identifier and schema version.
- Snapshot class: restart, rollback point, consistent snapshot, or provenance-only record.
- Global logical time and time policy.
- Participant roster, participant type and runtime identity.
- Per-participant checkpoint payload URI, size, media type and digest.
- State owner and coverage declaration (model, scheduler, solver, communication, RTI, FMU, process, external resources).
- Consistency method and cut/epoch/barrier identifier.
- Pending-message and event-queue coverage.
- Build/runtime/platform/dependency compatibility predicates.
- RNG algorithm, state/stream identifier and position.
- External input cursors and side-effect/replay policy.
- Parent checkpoint/branch identifier and interventions.
- Restore procedure identifier and tested compatibility claims.
- Validation evidence and explicit omissions.

The envelope should not embed vendor bytes in a claimed universal format; payloads remain opaque and adapter-owned.

## Sources
- FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/
- IEEE 1516.1-2025: https://standards.ieee.org/ieee/1516.1/6688/
- DMTCP quick start: https://dmtcp.github.io/quick-start.html
- DMTCP release notes: https://dmtcp.github.io/news.html
- CRIU checkpoint/restore architecture: https://github.com/checkpoint-restore/criu/blob/criu-dev/Documentation/under-the-hood/checkpointrestore.md
- CRIU architecture support: https://criu.org/Supported_architectures
- AnyLogic snapshots: https://anylogic.help/anylogic/running/snapshots.html
- Simulink save state: https://www.mathworks.com/help/simulink/ug/save-state-information.html
- Cirrus checkpoint/restart: https://docs.opengosim.com/cirrus/reference/checkpoint.html
- NASA TrickHLA: https://github.com/nasa/TrickHLA/releases
- CWLProv: https://github.com/common-workflow-language/cwlprov
- WRROC: https://www.researchobject.org/workflow-run-crate/

## Review status
Representative-format survey completed. No file-format parser, conversion tool or cross-platform restore test was implemented.
