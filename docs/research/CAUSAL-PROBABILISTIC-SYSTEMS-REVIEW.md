# Causal and Probabilistic Systems Review

**Date:** 2026-12-07 | **Status:** OMEGAC full paper inspected; selected related systems reviewed at overview level.

## 1. Distinguish the concepts

- Scenario: execute a model with alternative parameters or inputs.
- Intervention: replace a variable assignment or structural mechanism under declared causal semantics.
- Conditioning: update a probability distribution using observed evidence.
- Counterfactual: ask what would have happened under an intervention, conditional on evidence in the factual world, preserving appropriate shared background uncertainty.
- Uncertainty quantification: measure how uncertain inputs, parameters or model form affect outputs; not automatically causal inference.

## 2. OMEGAC full-paper review

Tavares, Koppel, Zhang, Das and Solar-Lezama, “A Language for Counterfactual Generative Models,” ICML 2021, PMLR 139:10173–10182. The accessible PDF was inspected across its introduction, deterministic semantics, probabilistic extension, intervention constructs, examples, limitations and references.

OMEGAC addresses the fact that conditioning alone cannot answer “given evidence E, what would Y have been had X been different?” It introduces a do operator. In its deterministic fragment, an expression t1 | do(x → t2) evaluates t1 under a modified environment where bindings for x, including bindings captured in closures, are recursively changed. This permits intervention on dependencies that are not simply direct top-level inputs.

Counterfactual queries combine intervention and conditioning in a particular nesting order: evidence conditions the factual model, then intervention is applied to the evidence-updated uncertainty. This preserves dependence between factual and counterfactual worlds through shared background random variables.

The probabilistic fragment treats random variables as functions over a sample space. Operators lift pointwise over random variables; independent draws are distinguished from reuse of the same random variable. This shared-noise structure is essential for meaningful counterfactuals.

Examples include traffic collision/occlusion, dynamic systems using an Euler-style trajectory, population migration with a hypothetical border, and but-for causation with intervention optimization.

The paper notes a limitation: interventions rely on variable bindings. Values internal to functions or expressions not bound to a variable can be difficult to intervene on; automatically exposing these requires more expressive mechanisms.

**Implication:** SOMNIA branch creation is not OMEGAC-style counterfactual inference. A branch changes a run's inputs or parameters; causal counterfactual inference additionally conditions on factual evidence and preserves the structural causal model's exogenous uncertainty.

## 3. Other systems and foundations

### Structural causal models
SCMs represent variables through structural assignments driven by parent variables and exogenous disturbances. Intervention replaces an assignment/mechanism; counterfactual inference combines observed evidence and alternative intervention. Causal questions require an estimand, target population, causal assumptions, confounding assumptions, identification method and uncertainty analysis. A simulator can encode an SCM, but not every simulator is an SCM.

### Gen
Gen is a general-purpose probabilistic programming system with generative-function interfaces and programmable inference. It supports flexible models and custom inference algorithms. It is a potential probabilistic backend, not a complete branch/provenance artifact protocol.

### Stan
Stan specifies probabilistic statistical models and inference, including Bayesian sampling, optimization and posterior prediction. It is not a native general-purpose causal counterfactual semantics. Causal assumptions and estimands must be specified in the model/analysis.

### Pyro
Pyro offers probabilistic programming and inference including stochastic variational inference. It is a probabilistic modelling/inference substrate; causal identification and counterfactual semantics are not automatically supplied by using Pyro.

### Causal graph libraries
pgmpy and DoWhy are candidates for causal graph and causal analysis adapters. Their specific estimands, identification assumptions and inference methods must be audited before selection.

## 4. Comparison

| System | Core abstraction | Main semantics | Counterfactuals |
|---|---|---|---|
| OMEGAC | Probabilistic program with do | Formal intervention + conditioning | Explicitly supported |
| Gen | Generative functions | Programmable inference | Requires explicit causal model |
| Stan | Statistical program/log density | Bayesian inference/optimization | Not native general counterfactual semantics |
| Pyro | Probabilistic program | SVI and other inference | Model/analysis-dependent |
| SCM/Pearl | Structural equations/causal graph | Intervention and counterfactual calculus | Core focus |
| Simulation Monte Carlo | Repeated runs | Parameter/randomness sampling | Not inherently causal |

## 5. Recommended SOMNIA boundary

Core may represent uncertainty declarations, RNG streams, scenario branches, event/parameter interventions, run lineage and analysis provenance. Causal inference should be an optional typed adapter or extension with explicit SCM/equivalent semantics. Do not make causal counterfactuals a core feature without a demonstrated use case and formal specification.

## Sources
- OMEGAC full paper: https://proceedings.mlr.press/v139/tavares21a/tavares21a.pdf
- Gen technical report: https://dspace.mit.edu/entities/publication/6538d5bf-2254-4c05-aaae-c687926cf2f6
- Gen PLDI DOI: https://doi.org/10.1145/3314221.3314642
- Stan paper: https://www.jstatsoft.org/article/view/v076i01
- Stan manual: https://mc-stan.org/docs/reference-manual/index.html
- Pyro inference docs: https://docs.pyro.ai/en/stable/inference.html
- Pearl causal inference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2836213/
- Stanford Encyclopedia causal models: https://plato.stanford.edu/entries/causal-models/

**Limits:** OMEGAC full PDF inspected. Gen abstract/metadata, Stan article/official manual overview and Pyro inference documentation inspected. No implementations or benchmark comparisons were run.
