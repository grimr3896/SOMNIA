# Checkpoint/Restore Experiment Readiness and Execution Report

**Date:** 2026-12-07  
**Status:** No valid two-runtime experiment executed. Environment access blocker documented.

## 1. Requested experiment

The required experiment is a real checkpoint/restore test across at least two independently implemented simulation runtimes, ideally with a shared model or co-simulation fixture. It must demonstrate continuation equivalence, branch isolation, failure detection and portability boundaries.

A toy event loop or two serializers wrapped around one home-built engine would not satisfy this requirement and must not be represented as two independent simulation runtimes.

## 2. Environment inspection performed

The active Python/container environment was inspected:
- Python 3.13.5 is available.
- NumPy and SciPy are installed.
- SimPy, salabim, Mesa, PyPDEVS, xDEVS, FMPy, PyFMI and OMSimulator Python bindings were not installed.
- An attempt to install SimPy and salabim with pip failed because the environment could not resolve the package index host (network/DNS unavailable).

No runtime installation or source checkout was completed. No checkpoint API was invoked. No save/restore output, benchmark, timing or compatibility result exists.

## 3. Why this matters

A scientifically meaningful experiment must use the actual runtime's own model scheduler and state facilities. Serializing a user-defined object graph is not evidence that the runtime's pending event queue, generator/process state, numerical integrator, random stream, external input cursor, message channels or coordinator state were correctly captured.

SimPy environment state and generator processes, DEVS simulators' coordinator queues, FMI FMU state and HLA RTI federation state are different state models. An experiment must not treat a successful pickle of user data as an engine-level checkpoint.

## 4. Candidate runtime pairs

Select only after installation and version/capability verification:
- xDEVS + PyPDEVS (both DEVS-family runtimes; test actual native checkpoint facilities, not assumed serialization).
- Two FMI 3.0.2 importer/master stacks with FMUs advertising get/set and serialize state.
- One FMI/SSP system plus an independent HLA federation/RTI where federation save/restore is supported.
- SimPy plus a second discrete-event runtime only if both expose a valid, documented checkpoint boundary; otherwise use them as replay baselines, not checkpoint-capable runtimes.

No candidate has yet been confirmed as a usable pair with native state support.

## 5. Required fixture and protocol

### Workload
Use a deterministic event model with:
- at least two interacting components;
- events at equal simulation times;
- a pending future event at checkpoint time;
- a random stream in a second stochastic test;
- an external input stream in a third test.

### Test cases
1. Run uninterrupted to final time and store reference event trace and state digest.
2. Run to a selected checkpoint boundary; save native state and all coordinator/importer state the runtime requires.
3. Terminate process; start a fresh process and restore from saved state.
4. Continue to final time; compare state and event trace to uninterrupted baseline.
5. Repeat with an intervention/branch; verify parent and sibling isolation.
6. Corrupt or omit one state element and verify restore fails closed.
7. Change runtime version/build or model schema and record exact compatibility outcome.
8. If stochastic, restore RNG state and verify continuation; then intentionally alter RNG stream to quantify divergence.
9. Repeat across a second runtime implementation only where model semantics are comparable and mapping is explicit.

### Metrics
- Exact continuation equality for deterministic workload.
- State/trace equivalence under declared numerical tolerance for floating-point systems.
- Statistical equivalence with preregistered tests for stochastic workload.
- Save/restore wall time, checkpoint size, memory overhead and run overhead.
- Failure detection and false-accept rate.
- Adapter and integration effort.

No numerical values are reported because the experiment has not been run.

## 6. What is required to proceed

The experiment environment needs:
- a machine/container with outbound package access or pre-provisioned installers;
- selected runtime versions and license entitlements;
- official model and checkpoint documentation;
- source code for a minimal fixture;
- permission to run and publish benchmark results;
- reproducible operating-system, architecture and runtime environment.

If the current session's execution environment remains network-isolated, the user must provide a pre-provisioned development environment, installable runtime archives, or test output from a machine under their control. No passwords or license keys should be shared in chat.

## 7. Current result

**Result:** BLOCKED before execution. No actual two-runtime checkpoint/restore experiment and no benchmark can be claimed. The next valid action is to provision two independent runtimes with documented checkpoint facilities, then execute the protocol above.
