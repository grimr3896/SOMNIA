# Can WRROC Represent Simulation Checkpoint and Branch Metadata?

**Date:** 2026-12-07  
**Status:** Profile-fit analysis; no new profile proposed as necessary.

## Executive finding

**Yes. WRROC can already carry the proposed checkpoint and branch metadata as an RO-Crate extension, linked resources and custom JSON-LD vocabulary.** A new profile is not technically necessary merely to store or link the information.

However, there is a difference between:
1. carrying data in an extensible crate;
2. defining a shared vocabulary;
3. defining a profile with mandatory properties and validation;
4. defining simulation checkpoint semantics and restore conformance.

WRROC/RO-Crate provides the first capability and the extension mechanisms for the second and third. It does not currently prescribe the simulation-specific semantics in the fourth category.

## What existing WRROC entities can represent

| Simulation concept | Existing RO-Crate/WRROC representation | Remaining simulation-specific meaning |
|---|---|---|
| Experiment execution | Workflow Run / CreateAction | Simulation time and experiment semantics |
| Federate/FMU/process tool | SoftwareApplication / SoftwareSourceCode / instrument | Participant role, runtime type and state ownership |
| Checkpoint payload | File/DataEntity linked as result or hasPart | Payload format, capture scope, state coverage |
| Checkpoint event | CreateAction or linked custom entity | Whether it is a consistent snapshot/restart/rollback point |
| Input dataset | FormalParameter/input object | External stream offset and temporal semantics |
| Output/result | FormalParameter/result entity | Model-specific interpretation |
| Branch/fork | Separate run/action with explicit relation to parent artifact/run | Standardized branch relation and intervention semantics |
| Intervention | FormalParameter/input, Action object or custom entity | Causal meaning versus ordinary scenario override |
| Runtime build | SoftwareApplication, version and linked files | Exact binary digest, ABI and compatibility policy |
| Environment | FormalParameter and environment values | Full platform/runtime/solver compatibility predicate |
| Restore attempt | CreateAction with status/error/result | Restore phases, participant-level result and atomic success rule |
| Resource use | Provenance Run Crate PropertyValue | Simulation-specific timing/solver counters |
| Step lineage | Provenance Run Crate step-level actions | Logical-time causality and distributed cut |

## RO-Crate extension mechanism

RO-Crate's JSON-LD rules explicitly allow extension with terms from other vocabularies and ad hoc terms, provided external terms are added to `@context`, resolve to stable URIs, and are documented. The specification also describes grouping repeated extension terms into a dedicated RO-Crate profile and declaring conformance through `conformsTo`.

This means SOMNIA could publish a vocabulary and example crate without immediately creating a new WRROC profile. A local extension context can introduce terms such as:
- `checkpointKind`
- `checkpointScope`
- `consistencyModel`
- `logicalTime`
- `participantState`
- `communicationState`
- `restoreCompatibility`
- `branchParent`
- `interventionSet`
- `restoreValidation`

These are illustrative candidate names, not approved vocabulary terms.

## Does WRROC already capture branch lineage?

WRROC captures workflow activities, inputs, outputs, agents, software and step relationships. A branch can be represented as another execution activity with a link to its parent run or checkpoint. PROV can represent derivation and usage/generation relationships.

But the reviewed WRROC profile does not prescribe a canonical simulation branch model, branch-point snapshot semantics, intervention-set schema, or a rule for distinguishing a causal counterfactual from a parameterized alternative run. Those semantics would need to be specified by SOMNIA or another domain profile.

## Proposed layering

Preferred minimum stack:

1. **RO-Crate 1.3** as the artifact/package container.
2. **WRROC 0.6** as run provenance profile (Process, Workflow or Provenance Run Crate according to granularity).
3. **W3C PROV-O/PROV-N** for activity/entity/agent lineage.
4. **SOMNIA checkpoint vocabulary** only if the research gap survives, to describe state scope, consistency, compatibility and branch semantics.
5. **SHACL or another validator** for structural constraints, if needed.
6. Runtime-native checkpoint files (HLA RTI state, federate payloads, FMI serialized state, solver snapshots) remain opaque linked payloads with digests and explicit restore requirements.

CWLProv should remain an export/import path for CWL runs, not the core model for non-CWL simulation federations.

## Is a new WRROC profile needed?

Not yet.

A new profile is justified only if:
- multiple independent implementers need the same mandatory simulation-specific fields;
- generic RO-Crate custom terms are insufficient for interoperable validation;
- a stable set of required properties and constraints emerges from real adapter implementations;
- the profile can be tested against at least two independent runtime combinations;
- it provides measurable interoperability or restore-validation benefits over ordinary WRROC + extension vocabulary.

If only one prototype exists, a documented vocabulary/context and example crate are lower-cost and more honest than claiming a community profile.

## Important boundary

A WRROC crate may be structurally valid while the attached checkpoint is unrestorable. A BagIt checksum or content digest proves file integrity relative to a manifest, not that:
- the checkpoint represents a consistent distributed cut;
- every state owner was captured;
- the RTI can restore its internal state;
- an FMU accepts the serialized state;
- the executable build is compatible;
- replay has no duplicated external side effects.

The metadata should state these as separate conformance dimensions.

## Sources
- WRROC overview and profiles: https://www.researchobject.org/workflow-run-crate/
- RO-Crate JSON-LD extension guidance: https://www.researchobject.org/ro-crate/specification/1.2/appendix/jsonld
- WRROC 2024 paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC11386446/
- CWLProv repository: https://github.com/common-workflow-language/cwlprov
- W3C PROV-O: https://www.w3.org/TR/prov-o/
- SHACL: https://www.w3.org/TR/shacl/

## Review status
Profile-fit analysis completed. No new WRROC profile or formal SOMNIA vocabulary has been created. The decision is to reuse existing profiles and defer any extension until an interoperability prototype demonstrates a need.
