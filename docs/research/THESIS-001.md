# THESIS-001 — Foundational Research Thesis

**Status:** Working thesis, draft 0.1  
**Field:** Computer science / computational modelling

## 1. Problem statement

Many computational models can be executed, but their definitions, runtime assumptions, state histories, branches, provenance and interfaces are often handled by separate tools and conventions. Integrating models can require bespoke adapters, while replay and reproducibility depend on external discipline.

SOMNIA asks whether a formal first-class object abstraction can make these capabilities explicit and interoperable.

## 2. Working definition

**Possibility Computing** is the proposed framework in which executable models of possible worlds are represented as computational objects that can be created, executed, branched, replayed, compared, composed, validated and exported while preserving declared semantics, constraints, uncertainty and provenance.

This definition is provisional. It may overlap substantially with established work.

## 3. Central research question

Can a common formal object model and runtime provide useful guarantees for execution, branching, replay and composition across independently specified computational models that existing approaches do not provide as effectively?

## 4. Potential contribution

The contribution, if any, may be a precise integration of:
- Executable model/world objects.
- Branch-aware state and execution lineage.
- Declared replay/reproducibility profiles.
- Semantic interfaces and composition contracts.
- Integrated provenance and validation.

A collection of familiar features is not automatically a novel contribution. The review must establish whether the integration solves a real gap.

## 5. Initial hypotheses

H1–H5 are recorded in docs/ROADMAP.md. Each must be operationalized and falsifiable before evaluation.

## 6. Scope boundaries

SOMNIA is not yet:
- A proven new computing category.
- A general-purpose simulator.
- A 3D world-building product.
- An AI system.
- A replacement for every modelling language or standard.

## 7. Evaluation principles

Compare against strong baselines. Measure correctness, reproducibility, compatibility detection, performance and authoring/integration cost. Report limitations and negative results. Avoid cherry-picked examples.
