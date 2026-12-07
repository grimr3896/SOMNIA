# Distributed Consistent Snapshots and Rollback Recovery Review

**Date:** 2026-12-07  
**Status:** Foundational algorithm and rollback-recovery sources reviewed.

## Executive finding

A distributed checkpoint is not valid merely because every participant saved its local memory. The local states must form a consistent global cut that respects message causality, and messages in transit must be represented. Chandy and Lamport's 1985 algorithm records process state and channel state using marker messages; the paper explicitly identifies checkpointing as an application.

This is direct prior art for consistent global snapshots. It is not a universal checkpoint serialization format, a restore protocol for arbitrary runtimes or a scientific experiment-branching model. Rollback-recovery research adds coordinated, uncoordinated and communication-induced checkpointing, message logging and optimistic rollback such as Time Warp.

## 1. Global state and consistent cuts

A distributed global state comprises:
- Local state of every process.
- State of every communication channel, including messages sent but not yet received.

A cut is consistent when it never includes a message receive without the corresponding send. This is closure under the happened-before relation.

If a sender checkpoint includes a send but the receiver checkpoint precedes the receive, that message is in transit and must be represented in channel state. Omitting it loses a previously sent event on restore. Including a receive without its send creates an impossible state (an orphan receive). Independent local checkpoints do not automatically form a consistent global checkpoint.

## 2. Chandy–Lamport algorithm

### Assumptions
The original presentation assumes FIFO, error-free channels with finite message delay and eventual delivery. It uses infinite buffers for exposition. The classic marker algorithm cannot be copied unchanged into non-FIFO, lossy or unobservable communication paths without additional protocol machinery.

### Marker protocol
1. An initiating process records its local state.
2. It sends a marker on each outgoing channel after recording its state and before sending further application messages on that channel.
3. On receiving its first marker, a process records its own state and records the channel from which that marker arrived as empty.
4. It sends markers on its outgoing channels.
5. For each other incoming channel, it records messages received after its own state was recorded and before the marker arrives on that channel. These messages are that channel's in-transit state.
6. The local and channel records are collected into the global snapshot.

The algorithm captures a meaningful global state while the underlying computation continues; processes need not stop at the same wall-clock instant.

## 3. Mapping to simulation

A conceptual mapping is:
- Process: federate, simulator, FMU wrapper, agent partition or co-simulation component.
- Channel: RTI interaction stream, message queue, coupling edge or event transport.
- Local state: model variables, scheduler state, solver state, RNG state and pending local events.
- Channel state: in-flight timestamped events, queued messages, acknowledgements and ordering metadata.

This mapping is not a ready-made implementation. A simulator may contain opaque runtime state. A future-event list may be local state, while undelivered RTI messages are channel state. Both must be captured exactly once in a consistent cut.

### What Chandy–Lamport does not provide
It does not define serialization of arbitrary simulator internals, cross-platform restore, external database/device/API capture, reversal of irreversible side effects, causal intervention semantics or checkpoint compatibility across software versions.

## 4. Rollback-recovery taxonomy

Elnozahy, Alvisi, Wang and Johnson's 2002 survey classifies rollback-recovery into checkpoint-based and log-based approaches.

| Approach | Mechanism | Advantage | Main risk |
|---|---|---|---|
| Coordinated checkpointing | Processes coordinate to create a consistent global checkpoint | Simpler recovery; avoids domino effect | Coordination and synchronization overhead |
| Uncoordinated checkpointing | Processes checkpoint independently | Local flexibility | Harder to find consistent set; domino effect |
| Communication-induced checkpointing | Local checkpoints plus protocol-induced checkpoints | Can reduce explicit global coordination | More protocol complexity/storage |
| Pessimistic logging | Persist determinants before dependent effects | Strong recovery guarantees | Logging latency |
| Optimistic logging | Delay stable logging | Lower normal-path overhead | Lost work/wider recovery after failure |
| Causal logging | Preserve causal determinant information | Balances some costs | More complex bookkeeping |

The domino effect occurs when recovery forces other processes to roll back to earlier checkpoints to regain consistency, potentially cascading until only the initial state remains.

## 5. Time Warp and speculative rollback

Jefferson's 1985 Time Warp is directly relevant to discrete-event simulation:
- Logical processes execute events speculatively.
- A late event with an earlier timestamp creates a causality violation.
- The affected process restores a prior local checkpoint and re-executes events in timestamp order.
- Outputs from the invalid speculative execution are cancelled with antimessages.
- Global Virtual Time bounds the earliest timestamp that may still cause rollback and enables reclamation of obsolete checkpoints.

This is not the same as a user-requested scenario branch. Rollback repairs speculative execution; branching intentionally explores a different future from a valid checkpoint. Both may reuse checkpoint machinery but require different semantics and provenance.

## 6. Minimum completeness checklist for a simulation snapshot

A snapshot should account for these categories or explicitly declare them unavailable:

1. Participant identity, model/runtime version, executable digest and configuration.
2. Dynamic model state, solver/integrator state and hidden state required to resume.
3. Logical time, future-event queue, priorities and deterministic tie-breaking.
4. In-flight messages, timestamps, ordering and retraction handles.
5. RNG algorithm, internal state, stream/substream assignment and draw position; seed alone is insufficient.
6. Exogenous inputs, external data versions, sensor samples and wall-clock mapping.
7. External side effects, outstanding requests, database/file/device writes and compensation/idempotency policy.
8. Snapshot epoch, participant set, consistent-cut protocol and failure status.
9. Runtime, model, library, platform, RTI and checkpoint-format compatibility.
10. Digests, completeness manifest, durable storage and restore validation.

A system must not silently claim a fully reproducible or restartable snapshot when one of these categories is unavailable.

## 7. Implications for SOMNIA

Reject claims to invent global consistent snapshots, in-flight message capture, coordinated checkpointing, rollback recovery, optimistic event rollback or antimessages.

A possible narrow research question is:

> Can a runtime-neutral profile describe, validate and package a consistent simulation checkpoint across participants whose state-capture mechanisms differ (for example HLA federates, FMI FMUs and standalone simulators), including explicit completeness and restore limitations?

This is a falsifiable interoperability question, not evidence of novelty. SOMNIA should reuse established snapshot/rollback algorithms rather than reimplement them without a measured need.

## Sources

- Chandy, K. M. and Lamport, L. (1985), “Distributed Snapshots: Determining Global States of Distributed Systems,” *ACM TOCS* 3(1), 63–75. DOI: https://doi.org/10.1145/214451.214456. Full text: https://lamport.azurewebsites.net/pubs/chandy.pdf
- Jefferson, D. R. (1985), “Virtual Time,” *ACM TOPLAS* 7(3), 404–425. DOI: https://doi.org/10.1145/3916.3988
- Elnozahy, E. N., Alvisi, L., Wang, Y.-M. and Johnson, D. B. (2002), “A Survey of Rollback-Recovery Protocols in Message-Passing Systems,” *ACM Computing Surveys* 34(3), 375–408. DOI: https://doi.org/10.1145/568522.568525
- Lai, T. H. and Yang, T. H. (1987), “On Distributed Snapshots,” *Information Processing Letters* 25, 153–158. DOI: 10.1016/0020-0190(87)90125-6
- Santoro, A. and Quaglia, F. (2006), “Transparent State Management for Optimistic Synchronization in the High Level Architecture.” DOI: https://doi.org/10.1177/0037549706065350

## Review status

The Chandy–Lamport paper was inspected in accessible full text across assumptions, channel state, marker rules and properties. The rollback-recovery survey was reviewed through abstract and accessible summary/opening material, not end-to-end. Time Warp was inspected in accessible excerpts and bibliographic context. No proofs were reproduced and no experiments were run.
