# Systematic Review Screening and Extraction Protocol 002

**Date:** 2026-12-12  
**Status:** Protocol refinement; no new database search or screening is claimed.

## 1. Review objective

Identify and characterize prior work on simulation checkpointing, restoration, distributed consistency, co-simulation state, runtime compatibility, branching, reproducibility, provenance and standards-based conformance. The purpose is to test a narrow research-gap hypothesis, not to validate a preferred SOMNIA design.

## 2. Review questions

- RQ1: Which simulation formalisms and platforms define executable model identity, state and execution semantics?
- RQ2: Which standards and implementations capture, serialize, restore or migrate simulation state?
- RQ3: How do distributed/federated simulators represent consistent snapshots, in-flight messages and rollback?
- RQ4: How are runtime, executable, schema, FOM/FMUs, platform and dependency compatibility represented or enforced?
- RQ5: How are experiment branches, interventions, random streams and lineage recorded?
- RQ6: What do RO-Crate, WRROC, CWLProv and PROV express, and what do they not validate?
- RQ7: Which candidate requirements are already met by standards, products, academic methods or patent claims?

## 3. Search sources and coverage

Primary planned sources:
- Scopus.
- Web of Science Core Collection.
- IEEE Xplore.
- ACM Digital Library.

Supplementary discovery:
- SpringerLink, ScienceDirect, Wiley, publisher repositories, institutional repositories, arXiv, official standards/project sites and Google Scholar.

Supplementary discovery must be labelled separately from authenticated database searches. It does not substitute for unavailable database exports.

## 4. Search concept groups

Search each concept group separately and preserve database-specific syntax.

A. Checkpoint/restore:
simulation, co-simulation, discrete-event, agent-based, system dynamics, checkpoint, snapshot, save state, restore, restart, rollback, reverse execution.

B. Distributed/federated consistency:
HLA, federation save/restore, distributed snapshot, consistent cut, in-flight message, rollback recovery, Time Warp, optimistic simulation, synchronization.

C. FMI and model exchange:
FMI, FMU state, serialization, importer, master algorithm, communication point, solver state, clock, event mode.

D. Compatibility and migration:
runtime compatibility, executable build, schema evolution, state migration, checkpoint portability, cross-platform restore, version compatibility.

E. Experiment branching and reproducibility:
branch, fork, scenario, intervention, random stream, replay, reproducible simulation, experiment lineage.

F. Workflow and provenance:
RO-Crate, WRROC, CWLProv, W3C PROV, workflow run, research object, artifact provenance.

G. Candidate conformance:
checkpoint completeness, checkpoint conformance, restore validation, capability declaration, compatibility validation, simulation state interchange.

## 5. Inclusion criteria

Include a record when it:
- defines, implements, evaluates or standardizes simulation model state, checkpoint/restore, rollback, federation save/restore or co-simulation;
- addresses runtime/build/schema/platform compatibility of persisted state;
- defines simulation experiment branching, replay, provenance or reproducibility relevant to the candidate requirements;
- specifies a relevant standard or a concrete implementation/API;
- contains claims that could directly support or contradict a candidate requirement.

## 6. Exclusion criteria

Exclude from the core synthesis when it:
- concerns generic database backup without a simulation-state connection;
- concerns application checkpointing with no relevant model/runtime semantics;
- is a duplicate record;
- is only a news/marketing item with no technical evidence;
- is inaccessible and contains insufficient abstract/metadata to classify (retain in “awaiting full text” rather than silently discarding);
- is outside the defined date/language scope, if such limits are later set and justified.

Do not exclude a source merely because it contradicts SOMNIA.

## 7. Screening stages and decision codes

### Title/abstract stage
- TA-I: include for full text.
- TA-E: exclude; record one primary reason.
- TA-U: uncertain; retrieve full text or request clarification.
- TA-D: duplicate candidate.

### Full-text stage
- FT-I: include in synthesis.
- FT-E: exclude with reason.
- FT-U: unavailable full text; preserve metadata and access attempts.
- FT-P: partial text only; use only for claims supported by inspected sections.
- FT-M: metadata/abstract only; not treated as full-text evidence.

Primary exclusion reason codes:
- EX01 not simulation-related;
- EX02 no state/checkpoint/restore/replay/provenance relevance;
- EX03 generic infrastructure with no model/runtime relevance;
- EX04 duplicate;
- EX05 insufficient technical content;
- EX06 outside declared scope;
- EX07 superseded edition retained only as historical context.

## 8. Deduplication protocol

Preserve raw exports unchanged. Create a normalized working copy.

Primary matching:
1. DOI exact match.
2. Normalized title + first author + year.
3. ISBN/standard identifier for books/standards.
4. Patent publication number or family identifier in the separate patent corpus.

Manual adjudication:
- retain all edition/version relationships;
- do not merge conference and journal extensions without recording relationship;
- preserve multiple database source tags;
- record the canonical record ID and duplicate IDs;
- keep the most complete metadata record while preserving provenance to all source records.

## 9. Data extraction schema

For every included record, capture:
- corpus ID and database/source;
- full citation and DOI/ISBN/standard/patent identifier;
- publication type, year, venue and version;
- source access depth (full text, partial text, abstract, metadata);
- system/formalism and domain;
- model state representation;
- checkpoint capture boundary;
- state domains captured and omitted;
- serialization and restore mechanism;
- compatibility assumptions;
- distributed consistency and message treatment;
- RNG/stochastic treatment;
- branch/intervention semantics;
- provenance/lineage mechanism;
- validation and benchmark methods;
- key result and limitations;
- candidate SOMNIA requirement IDs addressed;
- supporting and contradicting evidence;
- quality/confidence notes.

## 10. Quality appraisal

Assess each source on:
- primary/authoritative status;
- method transparency;
- implementation/version specificity;
- reproducibility of evaluation;
- coverage of negative cases;
- clarity of compatibility assumptions;
- independent validation;
- applicability to simulation semantics.

Do not reduce source quality to a single opaque score. Preserve criterion-level judgements.

## 11. PRISMA accounting

Record actual counts only:
- records identified per database;
- records identified through other methods;
- duplicates removed;
- records screened;
- records excluded at title/abstract;
- reports sought for retrieval;
- reports not retrieved;
- full texts assessed;
- full texts excluded, by reason;
- studies/standards/patents included in each synthesis class.

PRISMA categories must reconcile. Do not fill unknown counts with estimates. The flow diagram is not complete until exports and screening are complete.

## 12. Citation chaining

For each included foundational or high-relevance source:
- inspect its reference list;
- identify backward citations directly relevant to RQ1–RQ7;
- search forward citations in available indexes;
- record source, direction, date, relevance and access status;
- stop only when successive rounds yield no new high-relevance source under the documented rule.

## 13. Synthesis method

Synthesize by capability, not by author or product marketing category:
1. Model and execution semantics.
2. State ownership and checkpoint capture.
3. Local restore and portability.
4. Distributed consistency and rollback.
5. Compatibility and migration.
6. Branching, RNG and interventions.
7. Provenance and research packaging.
8. Conformance/validation.
9. Performance and integration costs.

For each candidate requirement, state whether it is:
- directly specified;
- implemented and documented;
- empirically demonstrated;
- partially supported;
- not identified in searched sources;
- inaccessible/unassessed.

## 14. Current execution status

This protocol is prepared. No new Scopus, Web of Science, IEEE Xplore or ACM DL search, export, deduplication, screening or PRISMA count is asserted by this document.
