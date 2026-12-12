# Novelty Claims and Evidence Matrix 001

**Date:** 2026-12-12  
**Status:** Research-control document; not a novelty opinion or legal assessment.

## 1. Purpose

This matrix prevents SOMNIA from making a broad novelty claim based on combining familiar features or absence from a limited search. Each claim is evaluated independently against known prior art, evidence coverage and explicit falsifiers.

## 2. Claim status vocabulary

- **Contradicted by identified prior art:** relevant system/standard already demonstrates core capability.
- **Not novel on current evidence:** known prior art covers general claim; narrower differences may remain.
- **Unproven gap:** insufficient evidence establishes either novelty or complete prior-art coverage.
- **Not assessed:** search/access insufficient.
- **Rejected:** project explicitly decided not to pursue claim.
- **Potentially distinguishable:** research hypothesis only; requires systematic search, experiments and independent review.

## 3. Claim matrix

| ID | Candidate claim | Known prior art already identified | Current position | Falsifier / next evidence |
|---|---|---|---|---|
| NOV-001 | A first-class executable model/artifact object is new | DEVS, Modelica, FMI, AnyLogic, Ptolemy and native simulator model objects | Not novel as broad claim | Complete systematic review may identify a narrow unaddressed contract; otherwise reject. |
| NOV-002 | A universal model description and composition layer is new | DEVS coupling, Modelica, FMI, SSP, Ptolemy and HLA | Broad claim contradicted | Full SSP layered audit and independent package tests. |
| NOV-003 | Simulation checkpoint/restore is new | FMI state API, HLA federation save/restore, simulator-native snapshots | Rejected | No broad novelty route; only precise conformance gap may remain. |
| NOV-004 | Heterogeneous simulator save/restart is new | HLA, FMI/native APIs and US20250068813A1 among identified prior art | Rejected as broad claim | Claims-aware patent and systematic literature search may refine scope but cannot revive broad wording without evidence. |
| NOV-005 | Branching from saved simulation state is new | Simulator experiments, snapshots, event sourcing and persistent-state techniques | Not novel as broad claim | Narrow assurance/lineage property needs exact differentiating evidence. |
| NOV-006 | Scenario branching is causal counterfactual inference | OMEGAC and structural causal models distinguish interventions/counterfactuals | Rejected; conceptually invalid conflation | Causal claim needs explicit SCM/causal semantics and validation. |
| NOV-007 | Provenance packaging for model runs is new | W3C PROV, RO-Crate, WRROC, CWLProv and workflow systems | Not novel | Test only whether simulation-specific restore assurance is outside their scope. |
| NOV-008 | Content-addressed simulation artifacts are new | Git, IPFS, Nix, Bazel and reproducible-build ecosystems | Not novel as broad claim | No further pursuit absent concrete unique requirement. |
| NOV-009 | New general-purpose simulation language/runtime/category is justified | Existing formalisms and platforms cover major proposed capabilities | No-go under D-012/D-015 | Reopen only with compelling systematic evidence and independent review. |
| NOV-010 | Simulation-specific conformance process validates checkpoint completeness, consistency, compatibility and branch lineage across runtime participants | Partial coverage distributed among FMI/HLA/native APIs, SSP and provenance standards; exact integrated gap unproven | Potentially distinguishable hypothesis only | Complete standards/literature/patent review; tests on at least two independent runtime families including negative cases; independent review. |
| NOV-011 | Provenance-valid package can be distinguished from restorable checkpoint | WRROC/RO-Crate represent provenance/package structure; runtime restore is separate | Useful testable distinction, novelty unproven | Adversarial package experiment and standards audit; determine whether existing validators/extensions already solve it. |
| NOV-012 | Capability declarations can be linked to observed restore conformance | Runtime capability flags and vendor support matrices exist | Unproven gap | Compare exact FMI/HLA/native declarations, test results and conformance frameworks. |

## 4. Candidate research question

Can a standards-first, simulation-specific conformance process detect when a checkpoint package is incomplete, inconsistent, incompatible or not actually restorable, while preserving experiment branch lineage across heterogeneous runtime participants?

This is narrower than “Possibility Computing.” It is not yet a justified novelty claim.

## 5. Evidence required before any positive novelty statement

1. Authenticated academic database exports and reproducible screening.
2. Complete relevant DEVS primary-source reading and citation chaining.
3. Full normative audits of FMI, HLA, SSP, RO-Crate/WRROC/CWLProv and relevant layered standards.
4. Version-specific implementation audits and observed behavior.
5. Exhaustive-enough international patent-family search and professional legal review.
6. Experiments across at least two runtime families with negative compatibility/completeness cases.
7. Fair comparative baselines.
8. Independent written technical assessment.

## 6. No-go conditions

Recommend no-go or redesign if:
- SSP/HLA/FMI/native products already expose required declarations and validation behavior;
- provenance validators and runtime-native APIs meet requirements without a separate conformance layer;
- consistent global checkpoint cannot be observed or reliably determined for target runtime families;
- candidate requires universal semantic equivalence or cross-runtime state translation;
- performance/integration cost outweighs demonstrated benefit;
- patent landscape or counsel identifies material legal barriers;
- independent reviewers find no distinct contribution.

## 7. Claims language permitted at present

Permitted:
- “SOMNIA is investigating a standards-first conformance approach.”
- “A candidate gap is being evaluated.”
- “Initial same-runtime checkpoint/restore tests passed for two Python simulation frameworks.”
- “Two exploratory hosted-runner benchmark executions have been recorded for the exact tested workloads.”

Not permitted:
- “SOMNIA invented checkpointing, branching or Possibility Computing.”
- “SOMNIA provides universal or portable checkpoints.”
- “SOMNIA guarantees distributed rollback.”
- “SOMNIA is faster than existing simulators.”
- “The research gap is proven.”
- “The patents have been cleared.”
