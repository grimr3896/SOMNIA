# FMI 3.0 and HLA Federation Checkpoint Interoperability

**Date:** 2026-12-07  
**Status:** Standards-level integration analysis; no integrated HLA/FMI test executed.

## Executive finding

FMI 3.0.2 and HLA solve complementary parts of a heterogeneous co-simulation checkpoint.

- HLA federation save coordinates federates and requires the RTI to persist undelivered RTI-managed messages.
- FMI 3.0.2 can capture and restore an FMU's internal state when the FMU advertises the relevant capabilities.
- The HLA federate hosting the FMU must save its own scheduler, master algorithm, communication buffers, logical-time mapping, FMU identity and serialized FMU state.
- Neither standard by itself defines an atomic transaction that simultaneously checkpoints an HLA RTI, a federate process, an FMI master algorithm and every FMU.

The integration point is therefore the HLA federate's save/restore callback plus its application-defined checkpoint implementation.

## FMI 3.0.2 state facilities

The relevant C API functions are:
- `fmi3GetFMUState`
- `fmi3SetFMUState`
- `fmi3FreeFMUState`
- `fmi3SerializedFMUStateSize`
- `fmi3SerializeFMUState`
- `fmi3DeserializeFMUState`

The model description capability flags include `canGetAndSetFMUState` and `canSerializeFMUState`; serialization capability depends on get/set state capability. The serialized state is required to be deserializable for the same FMU on the same execution platform. Cross-platform and cross-version compatibility is implementation-dependent, and cannot be assumed.

FMI state is more than visible variable values: the state must contain what the FMU needs to continue without additional FMI calls. In Co-Simulation this may include solver/internal algorithm state, but the importer/master's own state remains outside the FMU boundary.

## HLA/FMI checkpoint boundary

For a federate hosting one or more FMUs, a complete application checkpoint may need:

1. Each FMU's serialized state (or explicit declaration that state serialization is unsupported).
2. FMU identity, GUID/model identifier, archive digest, modelDescription digest and FMI version.
3. Capability flags and exact state serialization implementation/version.
4. Importer/master algorithm state, including communication point, current time, step size, early-return state and pending iteration.
5. Master-side input/output buffers and values not yet committed to the FMU.
6. Inter-FMU communication graph and coupling configuration.
7. Event/clock scheduling and pending clock activations.
8. Numerical solver/integrator state owned by the importer or external solver.
9. HLA logical time, lookahead, time-management policy and mapping to FMI time.
10. HLA object ownership/publication/subscription and federate application state.
11. Pending application messages and any queues not owned by the RTI.
12. RNG state, external input cursor, file/database state and side-effect policy.

The RTI is responsible for its own saved state and undelivered RTI messages under the standard. The federate is responsible for its FMUs and other application-owned state. A checkpoint orchestrator must not duplicate or omit ownership boundaries.

## Proposed save sequence

This is a design sequence, not normative HLA/FMI text:

1. Request an HLA federation save at a defined logical-time boundary.
2. On the HLA initiate-save callback, stop advancing the co-simulation master at the required safe point.
3. Ensure all FMUs are at a defined communication point; resolve or record early returns and pending event/clock work.
4. Call `fmi3GetFMUState` for each capable FMU; serialize only when the capability flags permit.
5. Persist the importer/master state and every application-owned queue, buffer, scheduler and time mapping.
6. Persist manifests and payload digests atomically or through a staging/commit protocol.
7. Report HLA federate save complete only after all required application checkpoint components are durable.
8. If any mandatory component fails, report save-not-complete; do not publish a checkpoint as complete.

## Proposed restore sequence

1. Request HLA federation restore using the saved label.
2. On each federate restore callback, verify the federate type and checkpoint compatibility manifest.
3. Instantiate compatible FMUs and check exact model identity and capabilities.
4. Deserialize and set FMU states where allowed; restore importer/master, scheduler, solver and buffer state.
5. Reconstitute HLA federate application state and external inputs.
6. Report restore complete only after local checks pass.
7. Wait for federation-restored confirmation before resuming.
8. Run post-restore invariants and a continuation check before marking the experiment branch valid.

A local FMU restore success is not sufficient to declare the HLA federation restored; federation-level success must include all federates and RTI state.

## Rollback versus restart

FMI's get/set state can support reject-and-repeat communication steps and iterative algebraic-loop solving. It is a local state mechanism, not a complete distributed rollback protocol. The co-simulation algorithm is explicitly outside the FMI standard.

HLA's message retraction and time-management services are not a generic undo log for all application state. A federate must implement its own local rollback or use an RTI/federation framework with such capability. Combining FMI state restore with HLA federation restore can create a coordinated restart; optimistic rollback additionally requires causality detection, rollback boundaries, cancellation/replay of messages and side-effect control.

## Failure and atomicity cases

- One FMU lacks get/set state: checkpoint must be partial/non-restorable or use another documented model-specific capture.
- FMU supports in-memory state but not serialization: can restore within live process but not durable cross-process restart.
- FMU bytes are valid only for same platform/build: reject other environments unless vendor explicitly guarantees broader support.
- Master state omitted: FMUs may restore but next co-simulation step diverges.
- HLA RTI state restore fails: abort the federation restore.
- One federate restores but another fails: federation must not resume as though restore succeeded.
- External side effect already committed: replay may duplicate or contradict it; use idempotency keys, transactional outbox/inbox, compensating actions or declare non-replayable boundary.
- Different logical time grids: define exact mapping and tolerance; do not silently round time.

## Research implication

A profile could describe these ownership and capability boundaries and attach opaque vendor-specific checkpoint blobs. It should not pretend to normalize FMU/RTI checkpoint bytes into one portable format. The hard problem is complete coordinated restore and validation, not inventing another serialization syntax.

## Sources
- FMI 3.0.2 specification: https://fmi-standard.org/docs/3.0.2/
- FMI co-simulation section: https://fmi-standard.org/docs/3.0/
- FMI Implementers' Guide: https://modelica.github.io/fmi-guides/main/fmi-guide/
- IEEE 1516.1-2025: https://standards.ieee.org/ieee/1516.1/6688/
- NASA TrickHLA: https://github.com/nasa/TrickHLA/releases
- INTO-CPS Foundations for FMI Co-Modelling (rollback monitor and FMI state): https://into-cps.org/fileadmin/into-cps.org/Filer/D2.2d_Foundations_for_FMI_CoModelling.pdf

## Review status
Standards integration analysis completed. No end-to-end FMI/HLA implementation was installed, run or tested.
