# Checkpoint Experiment and Failure Matrix 002

**Date:** 2026-12-12  
**Status:** Research protocol; no new experiments are asserted by this document.  
**Implementation boundary:** Documentation only. No new SOMNIA implementation is authorized.

## 1. Purpose

This document extends the checkpoint-lab results into a full experiment plan. Two successful hosted-CI runs establish limited same-runtime checkpoint/restore and branch-isolation behavior for Mesa 3.5.4 and SerializableSimpy 0.0.3. They do not establish cross-runtime transfer, distributed consistency, FMI/HLA interoperability, external-state completeness or cross-platform portability.

## 2. Existing verified baseline

- Mesa 3.5.4 and SerializableSimpy 0.0.3 passed runtime-native pickle checkpoint/restore continuation comparisons.
- A second run tested checkpoint positions at 25%, 50% and 75%, restored sibling branches, mutated one branch and checked parent/sibling isolation.
- Each of two CI runs completed 30 measured trials per runtime; every continuation matched its uninterrupted baseline.
- Hosted-runner absolute timing varied materially between runs.
- Pickle payloads are trusted test artifacts only; untrusted pickle deserialization is unsafe.

See CHECKPOINT-BENCHMARK-RESULTS-001.md and linked workflow records. This is a bounded summary, not a new test result.

## 3. Test result vocabulary

- **PASS:** observed result satisfies the predeclared oracle for exact tested setup.
- **FAIL:** observed result violates the oracle.
- **UNSUPPORTED:** target API/product explicitly does not support operation.
- **NOT RUN:** no execution evidence.
- **INCONCLUSIVE:** evidence insufficient or test oracle invalid.
- **DEGRADED:** operation succeeds but only a lower assurance level is justified.
- **BLOCKED:** required artifact, licensed documentation, runtime, RTI, FMU or access unavailable.

Never convert UNSUPPORTED, NOT RUN, INCONCLUSIVE or BLOCKED into PASS.

## 4. Expanded experiment matrix

| ID | Scenario | Setup / fault | Required observation | Failure condition | Status |
|---|---|---|---|---|---|
| CK-001 | Same-runtime local restore | Existing Mesa and SerializableSimpy deterministic workloads | Restored continuation matches baseline under declared oracle | Unexplained state/trace divergence | PASS for tested versions/workloads |
| CK-002 | Checkpoint-position sweep | 25/50/75% positions in both runtimes | Every position restores and continuation matches | Position-dependent mismatch | PASS for six recorded cases |
| CK-003 | Branch isolation | Restore two children, mutate one, preserve parent and sibling | Parent/sibling unchanged; unaffected child resumes equivalently | Cross-branch mutation | PASS for tested cases |
| CK-004 | Re-serialization | Restore unaffected branch, serialize again, continue | Re-serialized child preserves continuation | Divergence or state loss | PASS for tested cases |
| CK-005 | Missing participant state | Multi-participant run with one participant omitted from checkpoint manifest | Validator rejects or explicitly downgrades assurance | Silent “complete” acceptance | NOT RUN |
| CK-006 | Missing scheduler state | Omit pending events/messages/clock state | Validator rejects or runtime restore demonstrably fails | Silent restore claim | NOT RUN |
| CK-007 | In-flight message consistency | Send/receive across checkpoint cut with message in transit | Cut records message consistently or rejects cut | Receive represented without send, or message lost/duplicated | NOT RUN |
| CK-008 | Logical-time skew | Capture participants at inconsistent logical times | Detect inconsistency or use proven coordination protocol | Naïve local snapshots accepted as global snapshot | NOT RUN |
| CK-009 | FMI FMU state | Use FMU advertising required state capabilities | Capture, serialize, deserialize and restore per FMI lifecycle | Claim exceeds FMU capability or continuation mismatch | BLOCKED / NOT RUN |
| CK-010 | FMI importer/master state | Capture master scheduler, communication point, step size, buffers, clocks and external state | Coordinated continuation matches reference | FMU restored while master state diverges | NOT RUN |
| CK-011 | HLA federation save/restore | RTI with documented supported save/restore services | Federation and federate state restore with RTI state | API unsupported or federation diverges | BLOCKED / NOT RUN |
| CK-012 | HLA/FMI combined restore | HLA federate owns FMI importer/master and FMU state | All layers restore at one valid coordinated boundary | Any layer missing or inconsistent | BLOCKED / NOT RUN |
| CK-013 | Changed runtime build | Restore payload with changed runtime build | Explicit compatibility result; no silent false success | Incompatible payload accepted without qualification | NOT RUN |
| CK-014 | Changed model/FMU/FOM schema | Change model digest, FMU or FOM version | Reject or document validated migration | Old state accepted under incompatible semantics | NOT RUN |
| CK-015 | Changed platform/architecture | Restore across OS/CPU/ABI boundary | Qualified result for exact pair | Portability claim without evidence | NOT RUN |
| CK-016 | Missing/corrupt dependency | Remove or mutate declared dependency | Digest/dependency verification detects issue | Invalid dependency silently used | NOT RUN |
| CK-017 | RNG continuation | Capture RNG algorithm/state/streams and restore | Declared strict/semantic/statistical oracle passes | Hidden stream divergence | PARTIAL; existing tests cover limited model-owned PRNG state |
| CK-018 | RNG branch policy | Clone/split/continue branches per declared policy | Observed streams match policy | Undeclared stream coupling or duplication | NOT RUN |
| CK-019 | External input replay | External response captured versus omitted | Captured case replays; uncaptured case marked incomplete | Hidden external dependency ignored | NOT RUN |
| CK-020 | External side effect | File/database/network-like side effect at boundary | Idempotency, compensation or explicit non-replayability recorded | Duplicate/lost irreversible effect | NOT RUN |
| CK-021 | Provenance-valid invalid payload | Valid RO-Crate/WRROC metadata points to corrupt/incompatible checkpoint | Provenance validation and restore validation reported separately | Package validity mistaken for restore validity | NOT RUN |
| CK-022 | Failure during coordinated save | Inject failure after some participants save | Atomic recovery or explicit incomplete transaction | Partial set labelled complete | NOT RUN |
| CK-023 | Failure during coordinated restore | Inject participant restore failure | Parent/valid checkpoint remains intact; outcome explicit | Partial restore silently treated as running state | NOT RUN |
| CK-024 | Cross-runtime payload transfer | Attempt restore in different runtime family | Explicitly reject unless defined interchange semantics exist | Unjustified portability claim | NOT RUN; no interchange format proposed |
| CK-025 | Long-duration continuation | Restore after longer run and larger state | Continuation oracle and resource behavior recorded | State truncation or drift | NOT RUN |
| CK-026 | Concurrent branch load | Multiple branches restore/execute concurrently | Isolation and deterministic resource accounting | Shared mutable state leaks | NOT RUN |

## 5. Required per-test record

Each experiment report must record:
1. Test ID and protocol version.
2. Research hypothesis.
3. Exact runtime, RTI, FMU, FOM and tool versions.
4. Source commit, artifact digests and dependency lock state.
5. OS, CPU, architecture, container/image digest and environment.
6. Model/workload size, input identity and RNG policy.
7. Checkpoint boundary and participant roster.
8. State ownership table, including scheduler/master/solver/clock/event queue/external dependencies.
9. Capture and restore API sequence, with exact documentation reference.
10. Expected oracle and tolerance.
11. Raw logs, traces, snapshot metadata and checksums.
12. Outcome and failure classification.
13. Deviations and threats to validity.
14. Whether result supports A0–A4 assurance and why.

## 6. Distributed checkpoint correctness checklist

A global checkpoint must answer:
- Which participants are in the checkpoint roster?
- What is each participant's logical time and state boundary?
- Which messages/events are in flight?
- How are undelivered messages represented?
- Are message sends/receives consistent with the cut?
- Which participant owns scheduler, federation time, master algorithm and communication buffers?
- Are clock activations, event queues and pending callbacks captured?
- Are external inputs and side effects frozen, captured or compensated?
- Is checkpoint operation coordinated and failure-atomic?
- What happens if one participant cannot save or restore?

A list of local files with matching wall-clock timestamps is not proof of a consistent distributed snapshot.

## 7. FMI-specific checklist

For an FMI co-simulation experiment, record:
- FMU model identifier and digest.
- FMI version and interface type.
- Values of state capture and serialization capability flags.
- Exact lifecycle state at capture.
- FMU state capture/serialization API sequence.
- Importer/master communication point and step-size state.
- Solver and event/clock state owned outside the FMU.
- Input/output communication buffers and causality.
- RNG and external resource state.
- Restore compatibility scope and vendor-specific limitations.

FMU state alone must not be assumed to contain importer/master state.

## 8. HLA-specific checklist

For an HLA experiment, record:
- IEEE 1516 edition and service binding.
- RTI product, version, build and language binding.
- Federation execution identity and FOM digest/version.
- Save/restore services implemented and tested.
- Federate roster, type, executable/build and state schema.
- Save initiation/completion synchronization.
- RTI-managed state and undelivered messages.
- Federate-owned application/model/scheduler state.
- Logical-time policy and pending timestamped messages.
- Failure/rejoin behavior and compatibility constraints.

Federate type compatibility is not proof that a different executable or state schema can consume a previous checkpoint.

## 9. Stop and interpretation rules

- If RTI/runtime does not support required operation, record UNSUPPORTED; do not substitute unrelated local serialization.
- If a coordinated cut cannot be demonstrated, do not call result a global checkpoint.
- If external dependency cannot be captured or virtualized, lower replay assurance.
- If package validates but payload cannot restore, record provenance and restore outcomes separately.
- Same-runtime restore cannot support cross-runtime portability claim.
- Passing toy deterministic models cannot establish scientific validity.

## 10. Highest-value next experiments

The next most valuable experiments are not more repetitions of the existing toy workload. They are negative and ownership-boundary tests: missing scheduler state, external inputs, FMI master state, HLA federation save/restore and a coordinated global cut. These discriminate a meaningful conformance question from ordinary runtime-native serialization.
