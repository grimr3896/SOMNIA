# Checkpoint Benchmark Results 001

**Execution:** GitHub Actions run 47954697269  
**Completed:** 2026-12-08 00:33 UTC (2026-12-07 local Pacific date)  
**Source commit tested:** 675a15887b937ee4cc1f4a9957f23a1af9dffbc4  
**Benchmark script:** experiments/checkpoint-lab/checkpoint_benchmark.py  
**Workflow:** .github/workflows/checkpoint-lab.yml

## Executive result

The 30-trial exploratory benchmark completed successfully for both Mesa 3.5.4 and SerializableSimpy 0.0.3. All 60 checkpoint/restore continuations matched their corresponding uninterrupted baseline outputs.

| Runtime | Trials | Baseline median | Checkpoint-path median | Median added time | Median relative overhead | Median checkpoint size |
|---|---:|---:|---:|---:|---:|---:|
| Mesa 3.5.4 | 30 | 14.9924 ms | 15.4774 ms | 0.4710 ms | 3.15% | 8,861 bytes |
| SerializableSimpy 0.0.3 | 30 | 1.5005 ms | 1.6275 ms | 0.1223 ms | 8.13% | 2,157 bytes |

These are runtime-specific results from one GitHub-hosted Ubuntu runner and one fixed workload per runtime. They are not a comparison of the intrinsic speed of the two simulation frameworks. The models and workloads differ.

## Measurement details

### Mesa 3.5.4

- Baseline: instantiate the model and execute 2,000 steps.
- Checkpoint path: instantiate, execute 700 steps, pickle the model, unpickle it, then execute the remaining 1,300 steps.
- State equality: final agent counter and model-owned PRNG state.
- Baseline time: median 14.9924 ms; IQR 14.9512–15.1052 ms.
- Full checkpoint path: median 15.4774 ms; IQR 15.4282–15.5653 ms.
- Paired added time: median 0.4710 ms; IQR 0.3770–0.5394 ms.
- Relative overhead: median 3.15%; IQR 2.49–3.61%.
- Exploratory 95% percentile-bootstrap interval for median added time: 0.4259–0.5349 ms.
- Exploratory 95% percentile-bootstrap interval for median relative overhead: 2.86–3.58%.
- Payload size: 8,859–8,861 bytes (median 8,861).

One of the 30 paired trials recorded a slightly negative measured overhead. This is consistent with timing noise at this scale; the median remains positive. It is not evidence that checkpointing accelerates execution.

### SerializableSimpy 0.0.3

- Baseline: instantiate the environment/process and execute to simulation time 2,000.
- Checkpoint path: instantiate, execute to time 700, pickle environment and process, unpickle, then continue to time 2,000.
- State equality: full scheduled clock trace.
- Baseline time: median 1.5005 ms; IQR 1.4922–1.5153 ms.
- Full checkpoint path: median 1.6275 ms; IQR 1.6186–1.6356 ms.
- Paired added time: median 0.1223 ms; IQR 0.1068–0.1356 ms.
- Relative overhead: median 8.13%; IQR 7.07–9.06%.
- Exploratory 95% percentile-bootstrap interval for median added time: 0.1118–0.1337 ms.
- Exploratory 95% percentile-bootstrap interval for median relative overhead: 7.41–8.92%.
- Payload size: 2,157 bytes for every trial.

The percentile-bootstrap intervals use 20,000 resamples with a fixed random seed. They describe sampling uncertainty within this one run, not variability across runner instances or environments.

## Execution environment

- GitHub-hosted runner: Ubuntu 26.04.1 LTS, x86_64.
- Docker Engine: 29.4.2.
- Python: 3.13.18.
- Mesa: 3.5.4.
- SerializableSimpy: 0.0.3.
- Resolved packages: NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, python-dateutil 4.0.0, tqdm 4.70.1, tzdata 2026.6.
- Docker base image resolved in this run: python:3.13-slim-bookworm at sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3.

## Raw data and integrity

- Workflow run: https://github.com/grimr3896/SOMNIA/actions/runs/47954697269
- Artifact ID: 16120072242
- Artifact name: checkpoint-benchmark-675a15887b937ee4cc1f4a9957f23a1af9dffbc4
- Artifact ZIP SHA-256: 2ae21e0d1e79558150fe1ca6c5dff3479a23e12191c418e5cf0b0621b9b90958
- Extracted CSV SHA-256: 440a95008c1af348ddb5b16c0c89c952ac613cb767be30bf6902898b637e3d0a
- CSV rows: 60 data rows (30 per runtime); every row has result_match=True.
- GitHub artifact expiry: 2027-03-08 (verify availability before relying on it).

## Interpretation and limits

This is a valid initial repeated microbenchmark for the exact fixed workloads and runtime versions tested. It demonstrates that, in this CI environment, each runtime's own pickle-based checkpoint/restore path produced equivalent continuation results with measurable additional wall-clock time and small checkpoint payloads.

It does **not** establish:
- cross-runtime checkpoint interchange;
- cross-version or cross-platform portability;
- distributed consistent snapshots, HLA federation save/restore, or FMI/HLA coordination;
- external I/O, solver-owned, or third-party state completeness;
- peak memory or CPU overhead;
- a comparison against all simulator-native checkpoint alternatives;
- general performance characteristics for other models or workloads;
- scientific validity or reproducibility beyond the two equality checks.

A publication-grade benchmark still needs independent controlled hardware, multiple fresh runner/environment repetitions, more representative model sizes and workload classes, baseline/native checkpoint alternatives, memory/CPU measurements, and preregistered analysis. No SOMNIA architecture or product claim follows from these measurements.

## Status

Requirement 5: the two runtime-specific functional smoke tests pass, and this 30-trial continuation-equality microbenchmark passed for each runtime.

Requirement 6: partially completed. The first repeated comparative measurements are now recorded, but the broader comparative benchmark protocol and controlled replication remain outstanding.
