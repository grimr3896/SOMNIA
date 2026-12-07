# HLA Federation Checkpointing, Restore and Rollback Review

**Date:** 2026-12-07  
**Status:** Research review; normative-text access limitation recorded.

## Executive finding

HLA is decisive prior art for coordinated federation-wide save/restore in distributed simulation. IEEE 1516.1-2025 defines save and restore services, federate callbacks, RTI coordination and persistence of undelivered messages. Restore may use a different set of joined federates, but the number of federates of each federate type must remain the same. The standard does not require a save from one RTI implementation to be restorable by another RTI implementation.

Optimistic rollback is related but distinct. HLA time management includes optimistic logical time and message retraction services; restoring federate application state and undoing speculative effects requires federate logic or an RTI-side rollback facility. Time Warp and HLA rollback-manager research are mature prior art.

## 1. Standard family and sources

The official IEEE catalogue identifies IEEE 1516-2025 (Framework and Rules), IEEE 1516.1-2025 (Federate Interface Specification) and IEEE 1516.2-2025 (Object Model Template Specification). IEEE describes HLA as a common architecture for interconnecting interacting simulations, with 1516.1 defining RTI services and interfaces.

The accessible text of IEEE 1516.1-2025 was inspected around section 4.1.2 (federation save/restore), the federate save/restore state machine, the service catalogue and time-management services including Flush Queue, optimistic logical time, Retract and Request Retraction.

**Access limitation:** the technical copy inspected was hosted outside the IEEE catalogue. The official IEEE catalogue independently verifies the edition, date and scope. Obtain the licensed IEEE Xplore/IEEE SA text before thesis-level quotation or clause-specific normative claims.

## 2. Federation save

A joined federate can initiate a save with Request Federation Save:
- Without a timestamp, the RTI instructs all joined federates, including the requester, to save as soon as possible.
- With a timestamp, time-constrained federates are instructed when their logical time position reaches the requested value; non-time-constrained federates are instructed after the time-constrained federates become eligible.
- Federates capture their own application state and report progress/completion through the save protocol.
- The RTI saves queued messages not yet delivered to their intended federates, including relevant timestamp-order and receive-order messages.
- RTI and federate saved information must be persistent and survive destruction of the original federation execution.

This is not merely a set of independent local file dumps. The RTI coordinates the operation and preserves communication state required to resume the federation. The standard's state machine moves federates through instructed-to-save, saving and waiting-for-federation-to-save states. Normal activity is restricted while save/restore is in progress, subject to permitted save/restore operations.

## 3. Restore compatibility

Saved information can restore a federation to the state at which the save completed and resume execution. The set of joined federates may differ from the original, but the number of federates of each federate type must remain the same. A federate type is effectively a compatibility assertion that one instance can restore state saved by another instance of that type.

The standard explicitly does not require a save made by one RTI implementation to be restorable by another RTI implementation. Thus:
- HLA specifies federation-level save/restore.
- It does not guarantee portable checkpoint bytes across RTI vendors.
- Federate type is a compatibility contract, not proof of arbitrary cross-version/platform portability.
- The standard does not provide a universal semantic serialization of arbitrary application state.

## 4. Optimistic synchronization and rollback

Do not conflate:
1. Federation save/restore: durable coordinated restart from a federation checkpoint.
2. Optimistic rollback: undo speculative local execution after a causality violation and replay events in valid logical-time order.
3. Distributed consistent snapshot: capture local process states and in-flight channel state as one consistent global cut.

The 1516.1-2025 service catalogue includes Time Advance Request variants, Flush Queue Request/Grant, Query GALT/logical time/LITS, lookahead services, Retract and Request Retraction. The standard defines optimistic logical time in relation to Flush Queue Request/Grant. Retract services allow eligible messages to be cancelled; they do not alone reverse application effects that have already been applied.

Jefferson's 1985 Time Warp mechanism is based on speculative event execution, local state checkpoints, rollback when an earlier timestamped event arrives, re-execution and antimessages to cancel invalid speculative outputs. Global Virtual Time bounds the earliest timestamp that may still cause rollback and supports reclamation of obsolete checkpoints.

Santoro and Quaglia (2006), “Transparent State Management for Optimistic Synchronization in the High Level Architecture,” describe MAgic State Manager (MASM), an RTI-side architecture for checkpointing/recovery of federate state. It aims to relieve federate programmers of explicit state-management code and discusses optimistic synchronization for federates originally written for conservative synchronization. This is important prior art, but is a research architecture, not a claim that every production RTI implements transparent rollback.

## 5. Capability matrix

| Capability | HLA evidence | Qualification |
|---|---|---|
| Federation-wide save coordination | Standard save initiation and state machine | Federates implement local capture |
| Time-aligned save | Timestamped save coordinated with logical time | Not arbitrary scheduler-state portability |
| Persistence | RTI and federate state persistent | Format/vendor specific |
| In-flight message capture | RTI saves undelivered queued messages | RTI-managed state |
| Federation restore | Standard restore services | Same count per federate type |
| Different instances on restore | Permitted subject to type/count | Not arbitrary substitution |
| Cross-RTI restore | Not required | Portability cannot be assumed |
| Optimistic execution | OLT/flush-queue support | Rollback machinery is implementation responsibility |
| Message cancellation | Retract/request-retraction | Does not itself rewind application state |
| Branch lineage | Save labels and restore identify saves | No general scientific branch graph/intervention semantics identified in reviewed sections |
| Cross-runtime checkpoint interchange | Not guaranteed | Needs explicit adapters and compatibility rules |

## 6. Consequences for SOMNIA

Reject any claim that SOMNIA invents distributed simulation checkpointing, federation-level save/restore, capture of in-flight messages, optimistic rollback or anti-message cancellation.

A narrower candidate to test is a runtime-neutral conformance profile that records:
- Per-participant checkpoint capabilities and scope.
- Which state is application-, RTI-, solver- or externally owned.
- Participant type/version, RTI version, model/FOM identity and compatibility conditions.
- Logical time, time policy, lookahead and scheduler/event boundary.
- Whether a record is a restart checkpoint, rollback point or provenance-only snapshot.
- Branch parentage, intervention set, external inputs and random-stream policy.
- Restore validation evidence and explicit unsupported-state declarations.
- WRROC/PROV-compatible provenance.

This candidate is not proven absent from HLA extensions, RTI products or digital-twin orchestration systems. It requires implementation-level comparison.

## 7. Open questions

1. Which production RTIs implement 1516.1-2025 save/restore, and what are their persistence constraints?
2. Is saved state portable across different builds of the same federate type?
3. How are external I/O, wall-clock inputs, RNG state and irreversible side effects treated?
4. What happens when restore uses a different executable version or platform?
5. How do HLA save/restore and rollback compare with FMI 3 FMU state and co-simulation rollback?
6. Is there an existing standard representation of a restored checkpoint as a scientific experiment branch?

## Sources

- IEEE SA, [IEEE 1516-2025](https://standards.ieee.org/ieee/1516/6687/).
- IEEE SA, [IEEE 1516.1-2025](https://standards.ieee.org/ieee/1516.1/6688/).
- Jefferson, D. (1985), “Virtual Time,” *ACM TOPLAS* 7(3), 404–425. DOI: https://doi.org/10.1145/3916.3988
- Santoro, A. and Quaglia, F. (2006), “Transparent State Management for Optimistic Synchronization in the High Level Architecture,” *SIMULATION* 82(1). DOI: https://doi.org/10.1177/0037549706065350
- Elnozahy et al. (2002), “A Survey of Rollback-Recovery Protocols in Message-Passing Systems,” *ACM Computing Surveys* 34(3), 375–408. DOI: https://doi.org/10.1145/568522.568525

## Review status

Substantive review completed for this pass. The accessible 1516.1-2025 text and official IEEE catalogue metadata were inspected. This is not a commercial RTI implementation audit, and official licensed normative text must be checked before thesis-level clause citation.
