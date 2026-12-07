# Simulation Platform Comparison 001

**Date:** 2026-12-07 | **Status:** Comparative documentation review; version- and edition-specific feature audit incomplete.

## Summary
AnyLogic is the strongest direct competitor for multimethod simulation, experiments and snapshots. Simulink supports state logging and operating-point capture. OpenModelica exports FMI state-capable FMUs. Repast and SimPy are practical open-source agent/event simulation baselines. Ptolemy II is a major prior-art system for heterogeneous models of computation and hierarchical composition.

No inspected platform page establishes exactly the integrated portable cross-runtime experiment artifact proposed in PO-002. But standards and tools (FMI/HLA/RO-Crate/WRROC/CWL/PROV) can be combined to cover much of it. Absence from docs is not proof of absence.

## AnyLogic
Multimethod platform: agent-based, discrete-event, system dynamics and dynamic systems. Experiment types include simulation, parameter variation, Monte Carlo, optimization and sensitivity/calibration depending on edition. Professional edition supports full model snapshot save/restore during runtime. Snapshot implementation uses Java serialization and requires serializable model elements; compatibility check and custom serialization hooks are available. Static fields, open files and database connections have caveats. Git/SVN model versioning appears in edition comparisons.
**Assessment:** strong overlap with experiment management and snapshots; not a universal cross-version snapshot guarantee.

## Repast Simphony
Agent-based modelling environment with batch runs and parameter sweeps. Parameter sweep supports constants, lists and numeric ranges; randomSeed can be declared. If absent, default seed uses current milliseconds. Documentation says a configured seed is used across batch runs.
**Assessment:** strong ABM and batch experiment baseline. No general portable branch/snapshot API was established from reviewed docs; this is not proof that extensions do not exist.

## SimPy
Python process-based discrete-event framework. Environment manages time and event queue; run, peek and step enable controlled/event-by-event execution and event tracing. The official environment guide inspected did not establish a supported generic process/environment checkpoint serialization API. Generator state and live references make generic safe checkpointing nontrivial.
**Assessment:** accessible event engine baseline; no built-in checkpoint claim made.

## Simulink
Supports block-state logging at each step, final-state snapshots and saving a complete model operating point as the initial state of another simulation. Strong numerical/control/hybrid simulation and solver integration.
**Assessment:** direct prior art for state capture/continuation; operating points are not a universal cross-tool experiment package.

## OpenModelica
Modelica environment and FMI export/import. The current user guide surfaced FMI 3.0 get/set and serialized FMU state support for ME/CS/SE in its capability table; another surfaced guide labels FMI 3.0.2 support experimental. Pin exact OpenModelica version/build and verify actual exported FMU capability flags.
**Assessment:** strong route into FMI; FMU is a model package, not a complete run lineage/branch package.

## Ptolemy II
Open-source actor-oriented framework. Actors communicate via ports; directors implement models of computation. Supports process networks, discrete events, synchronous dataflow, synchronous/reactive, rendezvous, continuous-time and other domains. Distinct directors may be composed hierarchically. Published modular formal semantics treat actors and compositions uniformly.
**Assessment:** very strong prior art for heterogeneous modelling and composition. SOMNIA cannot claim general cross-paradigm composition as novel.

## Matrix

| Capability | AnyLogic | Repast | SimPy | Simulink | OpenModelica | Ptolemy II |
|---|---|---|---|---|---|---|
| Paradigm | Multimethod | Agent-based | Discrete-event process | Continuous/control/hybrid | Equation-based | Heterogeneous actor/MoC |
| Parameter experiments | Strong | Batch sweeps | User-coded | Tool-dependent | Tool-dependent | User/framework-dependent |
| Monte Carlo | Yes, edition-dependent | Seeded batch | User-coded | Tool/model-dependent | Tool/model-dependent | Model-dependent |
| Event/step control | Yes | Framework-specific | Yes | Solver control | Solver control | Director-specific |
| State capture | Native Professional snapshots | Not established in reviewed docs | Not established in reviewed docs | State/operating point | FMI state capabilities | Not established as generic artifact |
| Portability of snapshot | Java serialization caveats | Unknown | No generic API found | Tool-specific | FMI platform/FM U bounded | Tool-specific |
| Branch lineage | Experiments/versioning, no general lineage claim | Batch runs | User-coded | Tool workflow | FMI does not manage branch graph | Not central |
| Composition | Multimethod | Agent/context composition | Process/event composition | Block diagrams | Modelica/FMI | Very strong hierarchical MoC |
| Research artifact | Not established as RO-Crate profile | Not established | User-coded | Tool-specific | FMU package | Model/tool-specific |

## Recommendation
Do not build a general simulator yet. Prototype a metadata/conformance/adapter layer around existing runtimes. Baseline AnyLogic snapshot/experiment, FMI/OpenModelica state, Ptolemy II composition, plus open-source SimPy/Repast. Benchmark against native capabilities rather than a weak manual script.

## Sources
- AnyLogic snapshots: https://anylogic.help/anylogic/running/snapshots.html
- AnyLogic experiments: https://anylogic.help/online/anylogic/experiments/about.html
- AnyLogic editions: https://www.anylogic.com/downloads/
- Repast reference: https://repast.github.io/docs/RepastReference/RepastReference.html
- Repast batch runs: https://repast.github.io/docs/RepastBatchRunsGettingStarted.pdf
- SimPy environment: https://simpy.readthedocs.io/en/stable/topical_guides/environments.html
- SimPy monitoring: https://simpy.readthedocs.io/en/stable/topical_guides/monitoring.html
- Simulink state: https://www.mathworks.com/help/simulink/ug/save-state-information.html
- OpenModelica guide: https://openmodelica.org/doc/OpenModelicaUsersGuide/OpenModelicaUsersGuide-latest.pdf
- Ptolemy II: https://ptolemy.berkeley.edu/ptolemyII/index.htm
- Ptolemy formal semantics: https://www.cambridge.org/core/journals/mathematical-structures-in-computer-science/article/abs/modular-formal-semantics-for-ptolemy/C35B97F38A3D660B66C686D6782C2224

**Limits:** Repast/SimPy/Ptolemy checkpoint details require code/API inspection and hands-on tests. Edition/version details vary. No software execution was performed.
