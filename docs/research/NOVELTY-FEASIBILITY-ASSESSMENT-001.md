# NOVELTY-FEASIBILITY-ASSESSMENT-001 — Provisional Research Gate Decision

**Date:** 2026-12-07  
**Status:** Provisional assessment based on accessible evidence; not a final systematic-review verdict or peer-reviewed novelty determination.

## 1. Executive verdict

**Do not claim “Possibility Computing” is a new computing category. Do not proceed with a new general-purpose simulation language/runtime at this stage.**

The original concept's core features are strongly covered by prior art:
- DEVS: state, transitions, time advance, event execution, coupled/hierarchical composition and experimental frames.
- FMI: packaged executable models, interfaces, internal state capture and conditional serialization.
- Modelica/Ptolemy II: heterogeneous modelling and compositional semantics.
- AnyLogic/Simulink: experiment management, state snapshots/operating points and repeated/Monte Carlo experiments.
- RO-Crate/WRROC/CWLProv/PROV: workflow/run artifacts, input/output packaging and provenance.
- Git/IPFS/Nix/Bazel: content-addressed identity, dependency graphs and reproducible build infrastructure.
- OMEGAC/SCMs: formal causal intervention and counterfactual inference.

A combination of known standards can sometimes be an engineering contribution, but not automatically a scientific novelty. The integration must solve a demonstrated problem and outperform a strong integrated baseline.

## 2. Candidate narrow contribution

Potentially defensible research question:

Can a simulation-specific artifact/conformance profile coordinate snapshots and branch lineage across heterogeneous runtime participants, recording the global scheduler cut, each component's checkpoint capability and compatibility, external inputs, random-stream policy, interventions and PROV/RO-Crate provenance, and detect invalid or non-portable restores before execution?

This is narrower than “Possibility Computing”. It is an interoperability and conformance problem, not a new general computing paradigm.

## 3. Preliminary novelty matrix

| Claim | Prior-art evidence | Verdict |
|---|---|---|
| First-class executable model object | Modelica, FMI, DEVS, AnyLogic, Ptolemy | Not novel |
| Formal transition semantics | DEVS, Modelica, Ptolemy | Not novel |
| Modular model composition | DEVS closure, Ptolemy MoCs, FMI/HLA | Not novel |
| State snapshot/restore | FMI 3.0.2, AnyLogic, Simulink | Not novel |
| Branch/scenario what-if | AnyLogic experiments, event sourcing, OMEGAC | Not novel as a broad concept |
| Causal counterfactual | OMEGAC and SCM literature | Not novel |
| Provenance/lineage | W3C PROV, CWLProv, WRROC | Not novel |
| Research artifact packaging | RO-Crate | Not novel |
| Content-addressed immutable artifacts | Git, IPFS, Nix | Not novel |
| Generic cross-runtime experiment conformance profile | Adjacent pieces exist; exact integrated scope not yet fully audited | Unproven |
| Coordinated global snapshot/branch across heterogeneous simulators with explicit conformance | Strong potential engineering problem; HLA/distributed checkpoint and workflow systems need further audit | Unproven |
| New computing category | No defensible evidence | Reject claim |

## 4. Feasibility

### High feasibility
- Manifest and digest layer.
- RO-Crate export and PROV/WRROC mapping.
- CWL workflow wrapper.
- FMI capability inspection and state adapter.
- Experiment/run metadata, event-log and branch lineage.
- Validation of declared compatibility and missing dependencies.

### Medium feasibility
- Cross-runtime checkpoint coordination.
- Global consistent snapshots across asynchronous/distributed simulation participants.
- RNG stream splitting/correlation policy.
- Semantic replay comparison across solver/runtime versions.
- Composition validation across time bases, units and event semantics.

### Low/uncertain feasibility
- General automatic semantic equivalence across arbitrary models.
- Universal portable snapshot of opaque runtime state.
- Cross-platform bit-identical numerical simulation.
- Universal causal counterfactual semantics over arbitrary simulation code.
- A single execution semantics covering all modelling paradigms.

## 5. Recommended project reframe

Research SOMNIA as a **Simulation Experiment Interoperability and Conformance Layer** (working descriptor only; naming is not a final decision).

Core should likely be:
1. versioned artifact manifest;
2. adapters to existing simulation runtimes/standards;
3. run and environment capture;
4. coordinated snapshot protocol where supported;
5. scenario branch/intervention lineage;
6. replay assurance profiles;
7. RO-Crate/PROV export;
8. conformance suite and diagnostics.

Do not create a new simulator or language until a demonstrated gap requires it. Rust may be useful for a small validator/CLI, but no language selection is justified yet.

## 6. Go/no-go decision

- New computing category: **NO-GO on current evidence.**
- New general-purpose modelling language: **NO-GO pending evidence.**
- New general-purpose simulation runtime: **NO-GO pending evidence.**
- Narrow adapter/artifact/conformance prototype: **CONDITIONAL GO**, after a complete audit of HLA/distributed checkpointing and WRROC/CWLProv plus a written requirements gap.
- Academic novelty claim: **NOT YET JUSTIFIED.**
- Engineering prototype: **Plausible and testable**, but value remains unproven.

## 7. What would change this assessment

A full review finds no existing system or standards combination that supports the scoped global checkpoint/branch/provenance/conformance requirements; prototype demonstrates lower failure rate, better portability or lower integration cost than strong baselines; at least two distinct runtimes are supported; independent users can reproduce results; and the semantics are precise enough for conformance testing.

## 8. Threats to this assessment

Search access was not institutional/exhaustive; some platform features are edition-specific; no HLA checkpoint/rollback full audit; no full WRROC/CWLProv profile audit; no patent search; no hands-on platform benchmark; no formal proof; and no independent expert review. The verdict is intentionally conservative.
