# RESEARCH-METHOD-001 — Prior-Art and Novelty Assessment Protocol

**Status:** Proposed protocol | **Version:** 0.1 | **Date:** 2026-12-07

## Purpose
Determine whether SOMNIA has a defensible research contribution, define its scope and test technical/scientific feasibility.

## Required coverage
Digital twins and systems of systems; FMI/co-simulation; DEVS; Modelica/hybrid modelling; agent-based platforms; HLA/distributed simulation; counterfactual and probabilistic programming; event sourcing/snapshots/replay; persistent data structures/version graphs/content-addressed storage; formal methods/model checking; provenance and scientific workflow provenance; semantic interoperability/ontologies/types/units; VVUQ; experiment tracking/reproducible builds; executable artifact security.

## Search strategy
Search ACM Digital Library, IEEE Xplore, Scopus/Web of Science where available, SpringerLink, ScienceDirect, PMLR/JMLR, arXiv, institutional repositories, standards bodies and official project documentation.

Query families:
- simulation model AND (branching OR versioning OR snapshot OR replay)
- co-simulation AND (provenance OR reproducibility OR state serialization)
- digital twin AND (composition OR federation OR interoperability OR versioning)
- model composition AND (semantic compatibility OR contracts OR type systems)
- counterfactual AND (simulation OR programming language OR intervention)
- event sourcing AND (simulation OR what-if OR replay)
- persistent data structures AND (simulation OR branching OR version graph)
- scientific workflow AND (provenance OR reproducibility OR artifact)
- simulation experiment AND (reproducibility OR lineage OR audit)
- heterogeneous simulation AND (formal semantics OR composition OR interoperability)

For central works inspect references, forward citations, standards references and implementation reports.

## Inclusion criteria
Include sources defining formal models/semantics; specifying model packaging/runtime/state; implementing replay/checkpoint/branch/intervention; addressing semantic composition/interoperability; providing provenance/conformance/validation; or reporting empirical benchmarks/formal guarantees.

## Exclusion/label rules
Exclude or separately label marketing-only claims, duplicate editions, unsupported assertions, irrelevant AI-generated-world systems and inaccessible snippets. Retain historically influential but unmaintained systems as historical evidence.

## Extraction fields
Full citation, DOI/URL, access date, version, source type, peer-review status, problem, formal model, representation, execution semantics, runtime assumptions, identity/versioning, state serialization, event/replay, branching/intervention, randomness/UQ, composition, types/units, provenance, validation, security, performance, limitations, SOMNIA overlap and evidence quality.

## Evidence quality
A: normative specification or peer-reviewed full paper directly inspected. B: official technical documentation or full institutional report inspected. C: publisher/institutional abstract or metadata only. D: secondary commentary/discovery source. E: unverified assertion. Do not promote abstract-only sources to A/B.

## Novelty test
A feature list is not a contribution. Test whether one system already provides the essential combination; whether standards can be integrated with routine adapters; whether the contribution is a formal abstraction, semantics, implementation, benchmark or integration; whether improvement is measurable; whether it generalizes; and whether its value justifies added complexity.

## Completion rule
Do not call the review complete until search logs/date ranges are preserved, major adjacent domains represented, citation chaining performed, strongest competitors examined, contradictory evidence recorded, candidate wording searched, and the review explains why strongest baselines do not already solve the scoped problem.

## Required outputs
Search log; included/excluded source table; evidence register; detailed prior-art reviews; comparison matrix; threats to validity; candidate contribution and counterarguments; go/no-go/narrow recommendation.