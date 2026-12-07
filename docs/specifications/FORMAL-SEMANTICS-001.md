# FORMAL-SEMANTICS-001 — Candidate Mathematical Semantics for SOMNIA Artifacts

**Version:** 0.1 | **Status:** Research specification proposal, not yet proven or implemented | **Date:** 2026-12-07

## 1. Scope and semantic separation

SOMNIA must not define one universal transition relation for all model paradigms. The proposed formal layer defines artifact identity, execution records, snapshots, branches, provenance and conformance around a runtime-specific model semantics.

Let:
- A be a Model Artifact;
- R be a Runtime;
- C be an Execution Configuration;
- I be a finite or infinite ordered exogenous input stream;
- E be a runtime environment descriptor;
- K be a reproducibility contract.

A model artifact is:
A = (id, ver, schema, semantics, interfaces, dependencies, constraints, uncertainty, metadata, digest)

The artifact is immutable after publication. A changed semantic field yields a new digest/version.

An execution is:
X = (xid, aid, rid, cid, iid, eid, rng, status, start, end, outputs, provenance)

where aid identifies exact artifact digest; rid exact runtime build; cid canonical config; iid input stream identity; eid environment descriptor; rng random-stream state/policy.

## 2. Runtime configuration semantics

A runtime-specific model state is q in Q. A runtime execution configuration is:
σ = (A, R, C, q, t, Qevt, ρ, L, O)

where:
- q: model state;
- t: logical simulation time;
- Qevt: pending event queue or equivalent scheduler state;
- ρ: randomness state/stream policy;
- L: append-only execution log;
- O: emitted observations/outputs.

A runtime defines a labelled transition relation:
σ --a--> σ'

where action a may be:
- external input;
- internal model transition;
- scheduler action;
- clock/partition activation;
- observation;
- explicit intervention;
- runtime control action.

The relation is runtime-specific. A DEVS adapter uses DEVS functions and simulator protocol; an FMI adapter uses FMI state machine/API; a Ptolemy adapter follows its director/MoC. SOMNIA does not erase these differences.

## 3. Deterministic transition semantics

For a deterministic discrete-event profile, define a total ordering key for scheduled events:
key(e) = (time(e), priority(e), source_id(e), sequence(e))

A pending queue is ordered lexicographically by key. This is one possible SOMNIA profile; DEVS/P-DEVS adapters must preserve their own tie/confluence semantics rather than translate them silently.

A transition is:
Step(σ, e) = σ'

subject to:
1. e is the least pending event under the declared ordering;
2. event time is not earlier than current logical time;
3. the runtime's transition function is defined for current state and event;
4. invariants hold before and after the transition;
5. emitted outputs and new events are appended to L with causal parent identifiers.

For a simple deterministic state-transition profile:
q' = F(q, u, θ, t)
where u is the next declared input and θ is immutable parameter configuration.

For a discrete-event profile, state changes only at events and time advances to the next event according to the profile's scheduler semantics.

## 4. Stochastic semantics

A stochastic model is not deterministic merely because it has a seed. Define a probability kernel:
P(q', o, Qevt' | q, u, θ, t, ρ)

The RNG descriptor ρ includes algorithm, implementation/version, seed or serialized generator state, stream identity, substream/fork policy and draw-order contract. If parallel execution changes draw order, a single global seed is insufficient.

A run may claim:
- strict replay: bit-identical outputs under the same declared compatible execution environment;
- semantic replay: outputs satisfy an explicit equivalence relation ≈ and tolerance;
- statistical replay: independently generated output samples satisfy a pre-registered distributional equivalence test with stated error control.

These are distinct guarantees. A statistical pass is not an exact replay.

## 5. Snapshot semantics

A snapshot is:
S = (sid, xid, aid, rid, cid, t, q, Qevt, ρ, log_cursor, compatibility, digest)

Capture is valid only at a declared consistency boundary B_R of runtime R.

For a single deterministic runtime, Restore(S) is valid iff:
- snapshot digest verifies;
- artifact digest and runtime compatibility predicate hold;
- snapshot schema/version is supported;
- all required dependencies are available;
- runtime accepts restored q, Qevt and ρ;
- the boundary is legal under runtime state machine.

For a distributed composition of n components, a consistent global snapshot requires a cut C across all component states and messages such that no message is received in C without its send event being represented in C. A naïve collection of independently timed local snapshots may be inconsistent.

## 6. Branch semantics

Let parent execution Xp have valid snapshot S at log cursor k. Let Δ be a declared intervention/input/parameter delta and π a branch policy.

Branch(Xp, S, Δ, π) = Xc

Preconditions:
- S belongs to Xp and is valid;
- artifact/runtime compatibility holds;
- Δ is typed, versioned and valid under the model contract;
- RNG policy π is explicit: clone, split/fork, continue shared stream or resample.

Child initialization:
σc,0 = ApplyDelta(Restore(S), Δ, π)

Required invariants:
B1 Parent immutability: Xp and S are unchanged.
B2 Sibling isolation: mutation in Xc cannot alter sibling execution state.
B3 Lineage: provenance records Xc wasDerivedFrom S and wasGeneratedBy branch activity with Δ and π.
B4 Deterministic branch: if the profile and all inputs are deterministic, identical child configuration produces equivalent traces.
B5 Explicit divergence: all changes from parent after cursor k are attributable to Δ or subsequent logged inputs/transitions.
B6 No hidden state: if runtime has uncaptured external state, branch creation fails or marks guarantee degraded.

A branch is a computational scenario, not a causal counterfactual unless causal semantics are separately declared.

## 7. Replay semantics

Replay(S, L[k:n], R, K) reconstructs a trace by applying the recorded ordered exogenous inputs and deterministic runtime actions from a valid snapshot or initial state.

A log must distinguish:
- exogenous input events;
- model-generated internal events;
- observations;
- runtime/scheduler events;
- user interventions;
- external side effects.

Do not replay model-generated events as exogenous input if doing so duplicates their generation. For external services, either capture responses as inputs, virtualize them, or mark replay incomplete.

Replay conformance:
Conforms(trace1, trace2, K) =
- strict: digest(trace1)=digest(trace2);
- semantic: trace1 ≈_K trace2;
- statistical: Test_K(samples1, samples2) accepts pre-registered null/alternative protocol.

## 8. Provenance semantics

Represent entities and activities in W3C PROV-compatible terms:
- model artifact, runtime, config, input dataset, snapshot, output, analysis are entities;
- build, execute, snapshot, branch, compose, validate and analyze are activities;
- people, organizations and services are agents;
- used, wasGeneratedBy, wasDerivedFrom, wasAssociatedWith, wasAttributedTo link them.

A branch node must reference parent execution, snapshot, delta, runtime and child execution. Provenance validity is necessary but does not prove model validity.

## 9. Composition semantics

A composition is:
C = (components, bindings, adapters, time_contract, execution_plan, provenance)

For each binding, declare source and target interface, type, unit, semantic identifier, temporal contract and conversion. Static compatibility is restricted to decidable checks over declared types/units/interfaces/time bases. Arbitrary semantic equivalence of unrestricted programs is not generally decidable.

Validation tiers:
T0 parse/schema; T1 port/interface structure; T2 types/units/time; T3 declared constraints; T4 runtime conformance; T5 domain semantic review.

Composition execution is permitted only when all mandatory tiers for the requested assurance level pass.

## 10. Invariants and proof obligations

- Identity: digest uniquely identifies canonical bytes under collision-resistance assumptions.
- Immutability: published artifacts/snapshots are never updated in place.
- Branch isolation: child writes cannot mutate parent/sibling state.
- Replay completeness: every nondeterministic/external influence is captured or guarantee downgraded.
- Temporal consistency: snapshot cut is valid under runtime scheduler.
- Provenance closure: all generated outputs have a derivation chain to model, inputs and runtime.
- Type safety: every binding passes declared static checks.
- Failure atomicity: failed branch/compose does not corrupt parent artifacts.

These are proof/test obligations, not proven theorems. Formal verification and implementation conformance tests are still required.

## 11. Known limitations

This is not a formal semantics for all simulation formalisms. It is an outer artifact and execution contract. Continuous solvers, hybrid events, parallel DEVS, Ptolemy directors, FMI clock partitions, stochastic processes and distributed simulators each need profiles/adapters. Snapshot compatibility and distributed consistent cuts remain open. No formal proof has been carried out.
