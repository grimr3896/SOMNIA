# WRROC and CWLProv Comparative Review

**Date:** 2026-12-07  
**Status:** Profile-level review; official profile pages and CWLProv repository documents inspected.

## Executive finding

WRROC and CWLProv are related but not interchangeable.

- WRROC (Workflow Run RO-Crate) is a general RO-Crate/Schema.org profile collection with three levels: process, workflow and detailed provenance.
- CWLProv is an informal workflow-provenance profile combining BagIt packaging, Research Object metadata and W3C PROV traces. It originated in the CWL ecosystem and has a more prescriptive package layout.

Both capture execution provenance, software, inputs, outputs and relationships. Neither defines simulation dynamics, consistent distributed simulation snapshots, portable simulator checkpoint serialization or rollback/branch semantics. They can carry checkpoint files and custom metadata, but carrying a file is not specifying how it restores a heterogeneous simulation.

For SOMNIA, WRROC is the stronger general-purpose provenance base. CWLProv remains useful as a CWL interoperability adapter and detailed packaging precedent.

## 1. Versions and documents examined

WRROC profile versions inspected:
- Process Run Crate 0.6: https://w3id.org/ro/wfrun/process/0.6
- Workflow Run Crate 0.6: https://w3id.org/ro/wfrun/workflow/0.6
- Provenance Run Crate 0.6: https://w3id.org/ro/wfrun/provenance/0.6

These use RO-Crate 1.3 terminology and the workflow-run JSON-LD context/vocabulary. The overview lists support or planned support across systems including runcrate, Galaxy, COMPSs, StreamFlow, WfExS, Sapporo, Autosubmit, Nextflow and Snakemake.

CWLProv repository files inspected: README.md, bagit.md, ro.md and prov.md. The repository calls CWLProv an informal profile with three components: BagIt (package), Research Object (resource relationships) and PROV (execution lineage). It states that the repository is authoritative from version 0.3.0. Its version history includes 0.6.0 and its current major version is 0, so disruptive changes may occur before a stable 1.x series.

## 2. WRROC profile collection

### Process Run Crate 0.6
Describes one or more tools executed in a computation, including an implicit workflow assembled manually, by an embedded script or inside a larger application. A software entity describes the tool; a CreateAction describes an execution. ActivateAction and UpdateAction cover cases without a new result or with in-place updates. The action can link its instrument, agent, consumed objects, produced results, times, status and errors. UUID execution identifiers are recommended.

The profile distinguishes prospective provenance (the plan/tool) from retrospective provenance (the actual execution). A command-line description is informational, not a guaranteed re-executable contract; file paths need not match crate paths.

### Workflow Run Crate 0.6
Combines Process Run Crate with Workflow RO-Crate. It requires a ComputationalWorkflow main entity and CreateAction instances for its execution, with the workflow as instrument. FormalParameter entities can describe input/output slots and link workflow definitions to actual input/output values or files. Environment variables can be represented as formal parameters and values. Logs/reports and engine-generated contextual files are recommended as linked resources.

### Provenance Run Crate 0.6
Extends Workflow Run Crate with step execution and intermediate-output details. It uses:
- CreateAction for tool executions.
- Workflow hasPart links to orchestrated tools.
- HowToStep for step descriptions.
- ControlAction to connect a step description with its tool-run action.
- Recursive representation for nested workflows.
- Action status and error information.
- PropertyValue for resource-usage measurements, with identifiers and units (QUDT is used in examples).

This gives a coarse-to-fine progression: process record → workflow run → detailed step provenance.

## 3. CWLProv structure

### BagIt package
The documented layout includes:
- bagit.txt and bag-info.txt.
- manifest files for payload checksums and tagmanifest files for metadata checksums.
- metadata/manifest.json as a Research Object JSON-LD manifest.
- metadata/logs for engine logs.
- metadata/provenance for PROV traces.
- data for input/output/intermediate data.
- workflow for packed workflow, primary job input and primary output.
- optional snapshot copies of original workflow files.

The BagIt layer supports package integrity verification. It does not prove the workflow can be rerun or that simulator state is complete.

### Content addressing and integrity
CWLProv recommends content-hash-derived payload paths, but consumers must not assume every implementation uses them. UUIDs or other unique filenames are permitted. BagIt manifests verify packaged files; the Research Object manifest provides semantic types and relationships; PROV traces represent execution lineage. These are separate layers.

### Research Object manifest
The JSON-LD manifest records aggregated resources, creator/author information, conformance, workflow definitions and annotations linking a run to provenance files and job/output data. The External-Identifier and arcp URI scheme provide absolute identifiers for resources inside the package.

### PROV trace
The top-level workflow trace must include primary.cwlprov.provn. Additional PROV serializations may be included using matching identifiers. The trace models workflow engine/agents, workflow and step activities, data usage (used), output generation (wasGeneratedBy), workflow plans and nested workflow provenance (prov:has_provenance).

CWLProv documents semantic versioning: major changes may make unsupported major versions unsafe to parse; minor additions should be parseable if handled as optional but parsing does not imply reproduction; patch differences are generally ignorable. Its current major version is 0.

## 4. Side-by-side comparison

| Dimension | WRROC 0.6 | CWLProv |
|---|---|---|
| Purpose | General workflow-run provenance | Workflow provenance package, CWL-originated |
| Base | RO-Crate 1.3, Schema.org, workflow-run vocabulary | BagIt, Research Object, W3C PROV |
| Profile structure | Process, Workflow, Provenance Run Crate | BagIt, RO manifest, PROV trace |
| Granularity | Explicit process-to-step progression | Workflow and nested step-level traces |
| Ecosystem | General workflow systems | CWL ecosystem; repository also discusses Nextflow patterns |
| Packaging | RO-Crate bundle | Prescriptive BagIt folder/manifest layout |
| Inputs/outputs | FormalParameter, object, result | Job/output JSON, RO manifest, PROV used/wasGeneratedBy |
| Step lineage | CreateAction, ControlAction, HowToStep | PROV activities, entities, agents and plans |
| Software identity | Software entities and versions | Workflow files and software/engine agents |
| Configuration | Environment formal parameters; config can be linked | Job/workflow files and metadata |
| Logs | Recommended linked files | metadata/logs |
| Resource usage | Explicit PropertyValue model in Provenance Run Crate | Can be carried as metadata/logs; no equivalent general resource metric model identified in reviewed profile |
| Integrity | RO-Crate package metadata | BagIt payload/tag manifests |
| Content addressing | Not defining mechanism | Recommended path pattern, not assumed by consumers |
| Provenance serialization | JSON-LD graph; PROV mapping available | Primary PROV-N required; other PROV formats permitted |
| Checkpoint/restore | Not specified | Not specified |
| Distributed snapshot consistency | Not specified | Not specified |
| Rollback/branch semantics | Can describe actions but not simulation branch rules | Can record activities but not simulation rollback semantics |
| Simulation state schema | None identified in reviewed profile | None identified in reviewed profile |

## 5. What these profiles already cover

SOMNIA does not need to invent a new general provenance system for software/run identity, execution time, inputs/outputs, agents, tool versions, step lineage, intermediate outputs, failures, logs, package integrity, conformance declarations or PROV-compatible activity/entity/agent relationships. Existing RO-Crate/WRROC/PROV concepts should be reused.

## 6. What neither profile specifies for simulation state

The reviewed profiles do not prescribe:
- Participant-local simulator state or hidden runtime state.
- Logical time and scheduler/future-event queues.
- In-flight RTI/co-simulation messages.
- FMI FMU state handles or serialized-state compatibility.
- Solver integrator and event-iteration state.
- RNG algorithm, internal state and stream position.
- A consistent distributed cut across heterogeneous participants.
- External input streams and irreversible side effects.
- Checkpoint compatibility matrices and restore tests.
- Branch-parent graphs with intervention semantics.
- The distinction between restart checkpoints, optimistic rollback points and provenance-only snapshots.

**Qualification:** both ecosystems are extensible. These items can be included as files, linked entities or custom properties. The finding is that their reviewed profiles do not standardize simulation-specific semantics, not that their formats cannot carry them.

## 7. Recommended SOMNIA approach

1. Do not build a provenance replacement.
2. Use Process Run Crate for a standalone simulator invocation, Workflow Run Crate when a workflow orchestrates simulation tools, and Provenance Run Crate when detailed component/step provenance is needed.
3. Use CWLProv as an adapter/export target for existing CWL provenance archives.
4. If a simulation-specific extension is justified, link it to WRROC entities and define only the missing simulation terms: participant capability, checkpoint scope/consistency, logical time, scheduler state, participant and communication state references, RNG state, external input capture, restore compatibility, branch parent/intervention and completeness report.
5. Preserve stable identifiers across WRROC, PROV, checkpoint manifests and branch records. Avoid duplicate unrelated provenance graphs.
6. Validate profile conformance, PROV structure, checkpoint manifest, digests, completeness declarations, restore compatibility and branch lineage separately. Passing provenance validation is not proof of restorable state or scientific reproducibility.

## 8. Revised novelty assessment

The candidate research direction is now narrower:
> A simulation-specific, runtime-neutral conformance and provenance profile that makes the completeness, consistency, compatibility and lineage of heterogeneous simulation checkpoints explicit, reusing HLA/FMI participant mechanisms and WRROC/PROV packaging.

This is not proven novel. Before implementation, compare actual RTI save/restore products, FMI state handling and co-simulation rollback, existing simulation checkpoint formats and digital-twin orchestration profiles. Then test at least two heterogeneous runtime adapters and a deliberately failing compatibility case. If WRROC plus custom properties already solves the problem adequately, SOMNIA should not add another profile.

## Sources

- WRROC overview: https://www.researchobject.org/workflow-run-crate/
- WRROC profile collection: https://www.researchobject.org/workflow-run-crate/profiles/
- Process Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/0.6/process_run_crate/
- Workflow Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/0.6/workflow_run_crate/
- Provenance Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/0.6/provenance_run_crate/
- Leo et al. (2024), “Recording provenance of workflow runs with RO-Crate,” *PLOS ONE* 19(9), e0309210. DOI: https://doi.org/10.1371/journal.pone.0309210
- WRROC companion crate and mapping to PROV: https://doi.org/10.5281/zenodo.10368990
- CWLProv repository: https://github.com/common-workflow-language/cwlprov
- CWLProv BagIt: https://github.com/common-workflow-language/cwlprov/blob/main/bagit.md
- CWLProv Research Object: https://github.com/common-workflow-language/cwlprov/blob/main/ro.md
- CWLProv PROV: https://github.com/common-workflow-language/cwlprov/blob/main/prov.md
- Khan et al. (2019), “Sharing interoperable workflow provenance,” *GigaScience* 8(11), giz095. DOI: https://doi.org/10.1093/gigascience/giz095

## Review status

All three WRROC 0.6 profile pages and the profile collection were inspected. CWLProv README, BagIt, Research Object and PROV repository documents were inspected. The peer-reviewed WRROC and CWLProv papers were bibliographically identified but not both read in full in this pass. This is a profile-level review, not an implementation conformance test.
