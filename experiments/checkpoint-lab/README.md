# SOMNIA checkpoint lab — initial two-runtime harness

**Status:** Built and executed once in GitHub Actions run 47944346680; both runtime-specific smoke tests passed. No benchmark or cross-runtime portability claim is made.  
**Purpose:** Test runtime-specific save/restore in two distinct simulation frameworks before attempting any cross-runtime claim.

## Runtimes

- **Mesa 3.5.4** — agent-based modelling.
- **SerializableSimpy 0.0.3** — discrete-event simulation with an explicitly serializable execution design.

The two frameworks are independent runtimes and use different model/execution abstractions. This first experiment tests each runtime's own checkpoint round trip. It does **not** serialize a Mesa state into SerializableSimpy or vice versa.

Mesa documentation notes that model pickling is possible provided the model avoids lambda functions in relevant reporter configuration: https://mesa.readthedocs.io/stable/mesa.html

SerializableSimpy's paper and project documentation describe full environment serialization and demonstrate pickle-based restore: https://www.theoj.org/joss-papers/joss.08502/10.21105.joss.08502.pdf and https://gitlab.com/uniluxembourg/hpc/research/cadom/serializable-simpy

## Build and run

From this directory on a Docker-capable host with PyPI access:

```bash
docker build --pull -t somnia-checkpoint-lab:0.1 .
docker run --rm somnia-checkpoint-lab:0.1
```

Record the resolved base-image digest, OS details, Python version, pip freeze, package wheel hashes, Docker version, CPU architecture and run logs. The tag `python:3.13-slim-bookworm` is not itself an immutable image reference; pin its digest in the final experiment record after pulling it.

## Smoke-test design and observed result

`checkpoint_smoke.py` runs a deterministic baseline to a fixed terminal time, separately runs each model to an intermediate checkpoint, serializes the runtime/model object graph, restores it, continues to the same terminal time, and compares the final state/trace with the uninterrupted baseline.

Observed in CI run 47944346680:
1. Mesa: agent state and model-owned PRNG state matched after continuation.
2. SerializableSimpy: scheduled clock trace matched after continuation.

This is one successful functional smoke run, not repeated performance evidence. Preserve failures and document justified harness corrections.

## Important limitations

- Python pickle is executable deserialization. Only restore artifacts created by the trusted experiment. Never unpickle external/untrusted files.
- Same-version same-environment round-trip is not cross-version, cross-platform or cross-runtime portability.
- This harness does not test global distributed cuts, in-flight inter-runtime messages, external I/O, solver state, FMI or HLA.
- A pass does not establish scientific reproducibility or a SOMNIA research contribution.
- No benchmark is produced by this smoke test. Use `docs/research/BENCHMARK-PROTOCOL-001.md` for measured trials, repetitions, uncertainty and reporting.

## Environment files

- `Dockerfile` — Python 3.13 container.
- `requirements.txt` — exact direct package pins.
- `checkpoint_smoke.py` — two runtime-specific round-trip tests.


## Repeated exploratory benchmark

`checkpoint_benchmark.py` compares uninterrupted execution against the runtime-native checkpoint path for the same fixed workloads. It performs five warm-ups and at least 30 measured trials per runtime, validates output equality on every trial, and writes raw CSV rows with baseline time, full checkpoint-path time, calculated overhead, and checkpoint payload size.

CI invokes this benchmark and uploads the raw CSV as a workflow artifact. Measurements from shared hosted runners are exploratory: they are not controlled hardware benchmarks and must not be generalized across platforms. The current script does not measure peak memory, distributed rollback, FMI/HLA integration, cross-runtime interchange, or scientific-model validity. Report medians and dispersion from the raw file; do not report a single run as a stable performance claim.


## Checkpoint-time and branch-isolation matrix

`checkpoint_matrix.py` exercises three checkpoint positions per runtime (25%, 50% and 75% of the fixed run), restores two independent branches from one serialized checkpoint, mutates one branch to check isolation from the sibling and parent, re-serializes the unaffected branch, then resumes it and compares its final state/trace with the uninterrupted baseline. CI runs all six cases before the repeated microbenchmark. This is a same-runtime object-graph test; it does not prove distributed branch isolation or cross-runtime interchange.
