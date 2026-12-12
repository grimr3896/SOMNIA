# Benchmark Analysis Plan 002

**Date:** 2026-12-12  
**Status:** Proposed protocol extension; no new measurements are claimed.

## 1. Purpose

This plan addresses the limits observed in the two hosted-runner benchmark executions documented in CHECKPOINT-BENCHMARK-RESULTS-001.md. Current measurements are valid for exact tested workloads but cannot support broad simulator comparisons or general performance claims.

## 2. Questions and estimands

Predefine the primary estimand for each workload:
- checkpoint capture latency;
- checkpoint serialization latency;
- restore/deserialization latency;
- continuation latency after restore;
- total checkpoint-path wall-clock time;
- paired added time relative to uninterrupted execution;
- relative overhead;
- checkpoint payload bytes;
- peak resident memory and incremental memory;
- CPU time;
- storage amplification across branch count.

Do not combine these into one opaque checkpoint-overhead number. Report component and end-to-end measurements separately.

## 3. Baseline hierarchy

- **B0 — Uninterrupted execution:** reference cost and output oracle.
- **B1 — Runtime-native checkpoint:** native supported capture/restore path, configured according to vendor guidance.
- **B2 — Workflow/provenance packaging:** WRROC/RO-Crate/CWLProv/PROV packaging around unchanged runtime checkpoint.
- **B3 — Existing system packaging/integration:** SSP/FMI/HLA/native facilities where applicable.
- **B4 — Candidate SOMNIA conformance procedure:** only if a later M1 decision authorizes an experiment; this document does not authorize implementation.

A baseline may be inapplicable. Record why rather than forcing an unfair comparison. Do not compare Mesa absolute runtime speed to SerializableSimpy as though models were equivalent.

## 4. Workload families

1. Deterministic discrete-event model at multiple event counts.
2. Agent-based model at multiple population sizes and state sizes.
3. Stochastic model with independent and branched RNG streams.
4. Multi-participant co-simulation with explicit communication boundaries.
5. FMI FMU plus importer/master state.
6. HLA federation with in-flight messages and save/restore services.
7. Provenance packaging with varying input/output and checkpoint sizes.
8. Negative compatibility and failure-injection workloads.

For each workload, freeze model version, parameters, inputs, random policy and output oracle.

## 5. Experimental design

- Use at least five independent fresh environment executions per condition as an initial replication target; justify final count using pilot variance/power analysis.
- Within each environment, use paired baseline/checkpoint-path trials where feasible.
- Warm-up separately from measured trials.
- Randomize or alternate condition order to reduce thermal/load/order effects.
- Do not silently pool observations from different runner types or architectures.
- Record concurrent host load where accessible.
- Pin runtime versions, dependencies and container image digests.
- Record raw per-trial data, not only medians.
- Preserve failed and timed-out trials with explicit reason codes.
- Use predeclared exclusion rules; do not remove inconvenient outliers after seeing results.

## 6. Statistical analysis

For each condition:
- report n, median, mean where informative, IQR, minimum/maximum and distribution plots;
- calculate paired differences and paired relative overhead;
- report confidence intervals and effect sizes;
- distinguish within-run trial variability from between-runner variability;
- use hierarchical or stratified analysis if multiple hosts/runs are pooled;
- report workload and environment interaction rather than one grand average;
- correct for multiple comparisons when many workloads/metrics are tested;
- report missing data and exclusions.

Bootstrap intervals from one runner characterize within-run sampling under that run's conditions; they do not estimate between-machine variation.

## 7. Correctness gate before performance interpretation

A performance trial is valid only if:
- restored continuation passes declared correctness oracle;
- checkpoint payload digest verifies;
- runtime and model identities match test manifest;
- no unreported degraded capability occurred;
- raw timing boundaries are consistent across conditions.

If correctness fails, preserve performance record but exclude it from successful-restore overhead summaries and report failure rate separately.

## 8. Reporting tables

| Workload | Runtime/baseline | Host/run | n | Capture median | Restore median | End-to-end median | Paired overhead | Payload | Peak memory | Correctness rate |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|

| Workload | Runtime | Number of hosts/runs | Between-run median range | Between-run variance | Environment differences |
|---|---|---:|---:|---:|---|

| Test | Attempts | Successful | Failed | Unsupported | Inconclusive | Failure causes |
|---|---:|---:|---:|---:|---:|---|

## 9. Threats to validity

- Hosted CI runners may vary in CPU allocation, contention, virtualization and cache state.
- Very short workloads magnify timer and scheduler noise.
- Pickle serialization cost is not representative of all native checkpoint APIs.
- Toy models may not reflect large scientific models or memory-heavy state.
- Different runtime workloads are not directly comparable.
- Faster checkpoint path may capture less state and provide a weaker guarantee.
- Packaging cost and runtime state-capture cost must be measured separately.
- Benchmark success does not establish model validity, portability or novelty.

## 10. Current results interpretation

The two current runs show that, for tested deterministic toy workloads and exact runtime versions, runtime-native pickle checkpoint/restore added measurable wall-clock time and produced continuation-equivalent outputs. Medians varied between CI runs, while relative overhead was more stable. This is exploratory evidence only.

No claim is supported that one runtime is faster than the other, SOMNIA is faster than existing systems, a universal checkpoint abstraction has low overhead, results generalize to scientific workloads, or checkpoints are distributed, portable or complete for external state.

## 11. Pre-registration record

Before the next formal benchmark, freeze:
- protocol version;
- hypotheses and primary outcomes;
- workload definitions and digests;
- runtime/baseline versions;
- host selection and replication count;
- warm-up and timing boundaries;
- correctness oracle;
- statistical method;
- exclusion and failure rules;
- publication table/figure plan.

Any deviation must be recorded before interpreting outcome.
