# BENCHMARK-PROTOCOL-001 — Reproducibility, Branching and Composition Evaluation

**Status:** Proposed pre-registration protocol; no measurements have been run.  
**Date:** 2026-12-07

## 1. Research objective

Test whether SOMNIA's proposed artifact/conformance layer improves reproducibility, branch isolation, provenance completeness and cross-runtime composition relative to strong existing baselines, without unacceptable performance or complexity overhead.

## 2. Baselines

B0: application-specific manual run scripts + event log.  
B1: simulator-native snapshot/experiment features (AnyLogic where available; Simulink operating points; Repast batch runs; SimPy event stepping).  
B2: FMI 3.0.2 state-capable FMU + importer/master logging.  
B3: CWL/WRROC/RO-Crate + W3C PROV + pinned containers/digests.  
B4: proposed SOMNIA adapter/artifact layer integrating selected B2/B3 capabilities.

A fair baseline must be competently configured. Do not intentionally omit metadata from the baseline to make SOMNIA appear superior.

## 3. Workloads

W1 deterministic discrete-event queue: fixed arrival/service streams; 10^3, 10^4 and 10^5 events.
W2 stochastic agent-based population: 10^3, 10^4 and 10^5 agents; fixed and forked RNG streams.
W3 coupled heterogeneous system: discrete-event subsystem plus FMI 3.0.2 FMU; synchronized master scheduler.
W4 parameter intervention: branch from snapshot at 25%, 50%, 75% of run; alter one declared input/parameter.
W5 negative compatibility: restore state against altered FMU version/platform/runtime; expect explicit rejection or documented degraded guarantee.
W6 provenance reconstruction: delete/mutate a dependency or alter config; expect digest/provenance verification failure.
W7 composition faults: inject wrong unit, type, missing port, incompatible time base, event-order mismatch and invalid constraint.
W8 external side effects: use file/database/network-like inputs; test captured response vs uncaptured dependency behavior.

## 4. Metrics

Correctness:
- replay exact-match rate;
- semantic equivalence pass rate;
- false accept/reject rate for incompatible snapshots;
- branch parent/sibling mutation count;
- lineage completeness;
- composition fault precision/recall;
- dependency closure verification rate.

Performance:
- snapshot capture/restore latency;
- branch creation latency;
- replay wall-clock time;
- snapshot and event-log storage;
- deduplication ratio;
- memory overhead;
- CPU overhead;
- scaling with event count, object size, branches and components.

Engineering:
- adapter lines of code;
- configuration fields required;
- manual steps;
- time-to-integrate;
- unsupported capability count;
- recovery effort;
- diagnostic quality scored by blinded reviewers if possible.

Scientific:
- stochastic output distribution and confidence intervals;
- numerical tolerance;
- sensitivity to scheduler/RNG changes;
- model validation metrics where ground truth exists.

## 5. Protocol

1. Publish source/model digests, tool versions, OS/CPU, memory, runtime configs and benchmark scripts.
2. Pre-register workload parameters, warmup, repetitions, random seed policy and acceptance criteria.
3. Run each condition at least 30 times for performance where feasible; report median, IQR and confidence intervals.
4. For stochastic outputs, use independent replication sets and predeclared statistical tests; control family-wise error or false discovery rate when multiple comparisons are made.
5. Test negative cases; include deliberately corrupted artifacts, missing dependencies and incompatible snapshots.
6. Repeat cross-platform tests on at least two operating systems/architectures if portability is claimed.
7. Preserve raw machine-readable outputs and complete run crates.
8. Separate implementation bugs from model semantic mismatch.
9. Report all failures and unsupported features.
10. Use a second independent implementation/reviewer for conformance-critical claims.

## 6. Candidate acceptance thresholds (provisional, revise before execution)

- Branch parent/sibling isolation: zero violations across 10,000 randomized branch operations.
- Deterministic replay: 100% exact match within a declared strict profile.
- Missing/corrupt dependency: 100% detected before claiming valid replay.
- Compatibility negative tests: zero silent incompatible restores.
- Composition injected-fault detection: ≥95% for the explicitly supported static fault classes; no claim beyond tested classes.
- Provenance closure: 100% of output artifacts trace to model, runtime, config and input identities.
- Performance: overhead target ≤20% on metadata/logging-only path; report separately if stronger capture materially costs more.
- Branch storage: show measured storage ratio against full-copy baseline; no fixed pass threshold until representative workload selected.

Thresholds are hypotheses, not results. The 30-run count and numerical targets should be justified by pilot variance and power analysis before formal publication.

## 7. Threats to validity

- Synthetic workloads may not represent industrial/scientific models.
- Strong baselines may differ in license/edition.
- Simulator APIs expose different checkpoint capabilities.
- Exact replay can be platform- and compiler-specific.
- Statistical tests may miss subtle differences.
- Benchmarking one FMU/vendor does not establish broad FMI behavior.
- Integration overhead may dominate runtime cost.
- Manual integration time is hard to measure reliably.
- Cross-runtime semantics may be inherently non-equivalent.

## 8. Required outputs

Benchmark harness, workload definitions, environment lockfiles, raw results, analysis scripts, plots/tables, deviations from protocol, and a claims-to-evidence matrix. No performance claim until measured.
