# Experiment Management and Computational Reproducibility Prior-Art Review

**Date:** 2026-12-07  
**Status:** Targeted official-documentation review; no hands-on evaluation.

## 1. Executive finding

Experiment tracking, run comparison, artifact storage, parameter variation and lineage are established. DVC Experiments and MLflow Tracking demonstrate mature approaches outside simulation. CWLProv/RO-Crate/WRROC capture workflow inputs, outputs, software identity, execution activities and provenance. Simulation platforms add native experiment and state features.

SOMNIA cannot claim novelty for experiment records, run lineage, branch comparison, parameters/metrics, artifacts or generic reproducibility metadata. A possible research question must concern the gap between workflow-level provenance and runtime-specific simulation state restoration, with a measurable conformance benefit over a baseline composed of existing standards.

## 2. DVC Experiments

DVC records experiment variations as Git-based references linked to a parent/baseline commit. It tracks dependencies, code, parameters, metrics, plots and artifacts; supports queuing, comparing and applying experiments; and can share experiments. These are direct prior art for experiment lineage and comparison.

DVC does not thereby guarantee that an arbitrary simulator can resume from an exact internal runtime checkpoint.

Sources:
- https://doc.dvc.org/user-guide/experiment-management
- https://doc.dvc.org/user-guide/experiment-management/comparing-experiments
- https://doc.dvc.org/example-scenarios/experiment-tracking

## 3. MLflow Tracking

MLflow organizes experiments and runs. A run records parameters, metrics, times and artifacts. APIs and a tracking server support logging and querying. This is prior art for run identity, metadata, metrics, artifact storage and experiment organization. It is not a universal simulator checkpoint or state-restore format.

Sources:
- https://mlflow.org/docs/latest/tracking/
- https://mlflow.org/docs/latest/ml/tracking/tracking-api

## 4. Workflow provenance

CWLProv packages workflow runs as Research Objects using BagIt, manifests and W3C PROV traces. WRROC profiles model process, workflow and provenance runs using RO-Crate. W3C PROV supplies the generic entity/activity/agent model. These are established provenance structures; do not invent a general provenance graph.

Sources:
- https://github.com/common-workflow-language/cwlprov
- https://www.researchobject.org/workflow-run-crate/
- https://www.w3.org/TR/prov-o/

## 5. Reproducibility assurance levels

SOMNIA should avoid the unqualified word “reproducible.” Distinguish:
1. **Artifact integrity:** hashes verify retrieved bytes.
2. **Environment reconstruction:** declared dependencies/environment can be provisioned again.
3. **Input replay:** the same exogenous inputs and parameters are supplied.
4. **State restoration:** a runtime restores a checkpoint under declared compatibility.
5. **Strict replay:** output is bit-identical within a declared execution envelope.
6. **Semantic replay:** outputs satisfy an explicit equivalence relation/tolerance.
7. **Statistical reproducibility:** repeated stochastic runs satisfy preregistered statistical criteria.

A valid provenance crate, matching hash or restored FMU does not prove scientific validity or cross-platform equivalence.

## 6. Candidate requirements for any remaining conformance layer

A validator would need to report, not assume:
- model-system and dependency identity;
- runtime/adapter identity and capabilities;
- snapshot scope and state ownership;
- scheduler/time coordinator state;
- pending events/messages and in-flight communication state, or explicit omission;
- external inputs, side effects and environment dependencies;
- RNG algorithm, state/stream identity and branch policy;
- runtime/schema/FOM/system-package/platform compatibility;
- parent run/snapshot and explicit intervention/input/parameter delta;
- actual restore test result, separated from provenance validity.

This is a candidate list, not proof that no existing platform implements each field.

## 7. Recommendation

Reuse Git/DVC/MLflow for experiment identity where suitable; SSP for simulation-system packaging; FMI/HLA/native APIs for state; and RO-Crate/WRROC/PROV for provenance. Only build an adapter/validator if two-runtime experiments reveal a missing cross-standard contract.

## 8. Limitations

Only official docs and prior SOMNIA reviews were examined. No DVC/MLflow experiment was executed and no integration or restoration benchmark was run.
