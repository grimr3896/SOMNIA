# DEVS-FULL-REVIEW-001 — Foundational DEVS Literature Review

**Date:** 2026-12-07 | **Status:** Accessible foundational/tutorial full texts reviewed; primary 1976 monograph and several seminal articles remain to be acquired.

## Finding

DEVS already formalizes state, transitions, time advance, outputs, event execution, coupled models, hierarchy, model/simulator separation and experimental context. SOMNIA cannot claim these as new.

## Historical sources examined

- Zeigler, *Theory of Modelling and Simulation* (Wiley, 1976): bibliographic record and contents inspected; full book not available.
- Zeigler, “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames,” *International Journal of General Systems* 10(1), 1984, 57–84, DOI 10.1080/03081078408934871: publisher record/abstract.
- Vangheluwe, “The Discrete Event System Specification (DEVS) Formalism”: accessible full text inspected through atomic, coupled, closure and Parallel DEVS sections.
- Goldstein, Wainer and Khan, “The DEVS Formalism” (2013): accessible chapter PDF inspected; explains 1976 origin and develops a worked model.
- Zeigler, Praehofer and Kim, *Theory of Modeling and Simulation*, 2nd ed. (2000): publisher contents inspected.
- Zeigler, Muzy and Kofman, *Theory of Modeling and Simulation*, 3rd ed. (2018): publisher contents inspected.
- xDEVS toolkit paper, DOI 10.1002/spe.3168: full publisher page inspected.
- Zeigler, Kewley and Wainer, 2025 DEVS closure paper, DOI 10.3390/computers14120514: full article page/abstract inspected.

## Classic atomic DEVS

A deterministic atomic model is commonly written:

M = (X, Y, S, δ_int, δ_ext, λ, ta)

X input event set; Y output event set; S sequential state set; δ_int internal transition; δ_ext external transition (state and elapsed-time dependent); λ output function; ta time advance into nonnegative time or infinity.

The model remains in a state until an internal event becomes imminent or an external input arrives. The time advance may be zero, which permits instantaneous transitions and creates a risk of zero-time loops; infinity represents a passive state. An internal event emits output from the pre-transition state and then changes state. External transitions incorporate elapsed time and the input event.

The exact external-transition signature depends on the DEVS variant and convention; SOMNIA must pin a variant rather than write one vague universal transition function.

## Coupled DEVS and closure

A coupled model defines components, their component models, influence sets, output-to-input translation functions, external interfaces and a select function. Connections and translation functions define actual coupling semantics, not merely a visual wiring diagram. Coupled models can contain other coupled models, providing hierarchy.

Closure under coupling means a coupled model can be transformed into an equivalent atomic DEVS. This is a direct formal precedent for compositional simulation. Classic DEVS resolves simultaneous imminent transitions with select. Parallel DEVS instead permits bags of simultaneous outputs and uses a confluent transition function to define simultaneous internal/external event handling.

## Model/simulator separation and experimental frame

DEVS separates the model's state and transition functions from the abstract simulator that schedules time advance, sends events and invokes transitions. Zeigler's experimental-frame concept places the model in a context of use, including inputs, observations and experiment conditions. Both concepts strongly overlap SOMNIA's proposed model/execution split and experiment record.

## Mapping to SOMNIA

| SOMNIA idea | DEVS precedent | Consequence |
|---|---|---|
| State and transition rules | Atomic DEVS tuple | Not novel |
| Time advancement | ta | Not novel |
| Event execution | Abstract simulator | Not novel |
| Model composition | Coupled DEVS | Not novel |
| Hierarchical models | Coupled model nesting | Not novel |
| Simultaneous-event policy | select / P-DEVS confluent transition | Must declare exact semantics |
| Model/runtime separation | DEVS model/simulator | Strong precedent |
| Experiment context | Experimental frame | Strong precedent |
| Content-addressed artifact identity | Not a core DEVS formalism concern | Possible infrastructure layer |
| Cross-platform snapshot compatibility | Not a core DEVS guarantee | Possible adapter/protocol issue |
| Branch provenance and RO-Crate export | Not central to DEVS | Existing PROV/WRROC may cover much |
| Cross-paradigm execution | Multiformalism research exists | High prior-art burden |

## Citation trail

Backward references found in the reviewed DEVS texts include Zeigler 1976, Zeigler 1984, Zeigler 1987 hierarchical modular DEVS, Chow 1996 Parallel DEVS, and Zeigler, Praehofer and Kim 2000. Forward/related works include Goldstein et al. 2013, xDEVS and the 2025 closure paper. This is a partial citation chain, not a complete cited-by graph.

## Assessment

DEVS is a decisive prior-art baseline for formal event simulation and composition. It does not itself standardize a generic content-addressed experiment package, provenance interchange or cross-version portable checkpoint. But those concerns are adjacent to RO-Crate, WRROC, PROV, FMI and reproducible workflow standards. The remaining gap is therefore integration-specific and unproven.

## Sources

- 1976 book record: https://books.google.com/books?printsec=frontcover&vid=ISBN0471981524
- 1984 article: https://www.tandfonline.com/doi/abs/10.1080/03081078408934871
- Vangheluwe full text: https://www.cs.mcgill.ca/~hv/articles/DiscreteEvent/DEVS/devs.pdf
- Goldstein et al. full text: https://cell-devs.sce.carleton.ca/publications/2013/GWK13/DEVSintro.pdf
- 2nd edition: https://www.educate.elsevier.com/book/details/9780080519098
- 3rd edition: https://shop.elsevier.com/books/theory-of-modeling-and-simulation/zeigler/978-0-12-813370-5
- xDEVS: https://onlinelibrary.wiley.com/doi/full/10.1002/spe.3168
- 2025 closure paper: https://www.mdpi.com/2073-431X/14/12/514

**Outstanding:** acquire full 1976 monograph, 1984 and 1987 articles, Chow 1996 paper and textbook chapters; examine all formal variants and simulator protocol implementations; complete forward citation tracing.
