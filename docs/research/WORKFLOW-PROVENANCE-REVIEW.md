# Workflow Provenance Review — RO-Crate, CWL, CWLProv and WRROC

**Date:** 2026-12-07 | **Status:** Specification/official documentation and publication-level review.

## RO-Crate
RO-Crate aggregates and describes data for distribution, reuse, publication, preservation and archiving. Its core metadata document is JSON-LD, describing data entities and contextual entities including authorship, license, provenance, software, workflow, instruments, funding and reuse. It can package local files and reference URI-addressable resources.

RO-Crate is not a simulation engine; it does not define model transition semantics, scheduler state or deterministic replay. It is a strong packaging standard. The current specification website offers 1.3 as newest and also exposes 1.2. SOMNIA should pin a versioned profile.

## Workflow Run RO-Crate (WRROC)
WRROC extends RO-Crate and Schema.org to capture workflow execution provenance at different granularities and bundle inputs, outputs, code, workflow definitions and execution context. The 2024 PLOS ONE article describes the community-maintained profile collection. This overlaps substantially with SOMNIA's Execution Record, Experiment Record and provenance packaging.

## Common Workflow Language (CWL)
CWL is an open standard for describing command-line tools and connecting them into portable workflows. CWL documents can be executed by compatible workflow engines on laptops, clusters, clouds and HPC environments. A simulator can be a CWL tool or workflow step. CWL orchestrates tools; it does not define internal simulator dynamics, snapshots or causal interventions.

## CWLProv
CWLProv combines BagIt packaging, Research Object packaging/relationships and W3C PROV traces for workflow runs. Its peer-reviewed publication describes a hierarchical provenance framework and reusable/re-executable workflow artifacts demonstrated on real-life genomic workflows.

## Mapping

| SOMNIA concept | Existing mapping |
|---|---|
| Model artifact | RO-Crate root + software/workflow entities + checksums |
| Execution record | WRROC process/provenance run |
| Experiment record | RO-Crate metadata and workflow-run groupings |
| Inputs/outputs | RO-Crate data entities; CWL parameters |
| Derivation lineage | W3C PROV / WRROC |
| Workflow orchestration | CWL |
| Runtime checkpoint payload | FMI or simulator-specific state blob |
| Branch graph | PROV derivations plus explicit branch profile |
| Replay contract | CWL requirements/container metadata plus runtime-specific contract |
| Simulation coupling | FMI/HLA/DEVS/Ptolemy, not RO-Crate |

## Recommendation
Do not invent a general research object packaging standard. If a gap survives comparison, define a simulation-specific RO-Crate profile mapping to PROV/WRROC and embedding/reference FMUs, snapshots, event logs, scheduler state, RNG stream state, branch/intervention type, compatibility envelope and conformance results.

## Sources
- RO-Crate 1.2: https://www.researchobject.org/ro-crate/specification/1.2/introduction.html
- RO-Crate 1.3: https://www.researchobject.org/ro-crate/specification/1.3/
- WRROC: https://www.researchobject.org/workflow-run-crate/
- WRROC requirements: https://www.researchobject.org/workflow-run-crate/requirements
- Leo et al. 2024 PLOS ONE: https://doi.org/10.1371/journal.pone.0309210
- CWL specification: https://www.commonwl.org/specification/
- CWL paper DOI: https://doi.org/10.1145/3486897
- CWLProv paper: https://pubmed.ncbi.nlm.nih.gov/31675414/
- CWLProv profile: https://github.com/common-workflow-language/cwlprov
- W3C PROV: https://www.w3.org/TR/prov-dm/

**Limits:** RO-Crate specification introduction/metadata and current version navigation, WRROC overview/requirements, CWL official spec page, CWLProv profile and publication abstract inspected. Not all profile clauses or the full CWLProv paper were audited.
