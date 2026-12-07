# SOMNIA — Current Project State

**Last updated:** 2026-12-07  
**State version:** 0.4.0  
**Current milestone:** M1 — Formalization and prior-art assessment (in progress)  
**Next milestone:** M1 completion gate — systematic review, formal scope and feasibility decision  
**Repository:** https://github.com/grimr3896/SOMNIA

This is the authoritative handoff document. Read it at the start of every SOMNIA session.

## 1. Project definition

SOMNIA investigates whether portable, provenance-aware simulation experiment artifacts can make model identity, execution contracts, snapshots, event histories, scenario branches, replay and restricted composition more reproducible and testable across heterogeneous model runtimes.

“Possibility Computing” remains a provisional umbrella term, not an established or proven new computing category. The broad original thesis has been narrowed as a research hypothesis in response to prior art.

## 2. Decisions currently in force

- Academic research direction.
- Open-core ownership direction; licensing/governance unresolved.
- No AI dependency in core architecture/runtime.
- Possibility Object remains a research abstraction, not proven novel.
- Do not claim a new computing category or broad novelty on current evidence (D-009).
- Separate model definition, execution, snapshot, event, branch, composition and experiment records is proposed in PO-002 (D-010 pending).
- Rust/Python remain technology candidates, not selected.
- Living City remains a candidate demonstration, not a contribution.
- SPL is deferred unless a measurable advantage is established (D-011 proposed).
- GitHub is the project source of truth.

## 3. Current research assessment

Initial primary-source/official-document review found substantial prior art:
- FMI 3.0: model packages, ME/CS/SE execution interfaces, units, time and state get/set/serialization capabilities.
- DEVS: explicit discrete-event semantics and hierarchical coupled-model composition.
- Modelica 3.6: object-oriented heterogeneous equation-based modelling language.
- IEEE HLA 1516-2025 family: distributed simulation federation and runtime services.
- OMEGAC: formal probabilistic counterfactual interventions.
- Event sourcing: ordered history, replay, snapshots and what-if event variants.
- Persistent data structures: historical version retention.
- W3C PROV: provenance model and constraints.
- SHACL: declarative graph validation.
- NetLogo/Mesa: established agent-based simulation and experimentation.
- ASME VVUQ: verification, validation and uncertainty are distinct activities.

Current candidate gap (unproven): a portable simulation experiment-artifact and conformance layer that ties model/dependency identity, runtime contract, snapshot, event history, branch lineage, explicit intervention and PROV-compatible provenance together across runtimes.

## 4. Artifact status

| Artifact | Status |
|---|---|
| Foundational thesis | Draft; scope needs revision |
| Prior-art plan | Existing plan |
| Initial prior-art review | Added 2026-12-07; partial, not systematic |
| Evidence register | Added 2026-12-07; source depth labelled |
| Research methodology | Added 2026-12-07 |
| Research questions/hypotheses | Added 2026-12-07 |
| PO-001 | Draft 0.1; original tuple has lifecycle conflation |
| PO-002 | Proposed split artifact/execution model; not normative |
| Risk register | Added 2026-12-07 |
| Bibliography | Expanded; several sources require full-text review |
| Master plan | Proposed; should be revised after M1 |
| Runtime/source code | Not implemented |
| Formal proof/conformance suite/benchmark | Not performed |
| Novelty validation/peer review | Not completed |

## 5. Work completed 2026-12-07

- Re-read current handoff, decision register, progress log, session protocol, master plan, thesis, prior-art plan, PO-001, architecture record and seed bibliography.
- Searched official standards, publisher and institutional sources across FMI, Modelica, PROV, SHACL, OMEGAC, NIST digital-twin interoperability, IEEE HLA, DEVS, Mesa, NetLogo, event sourcing, persistent data structures, Ptolemy II and VVUQ.
- Opened official FMI 3.0, Modelica 3.6, PROV-DM, SHACL, OMEGAC, NIST, IEEE HLA, Mesa, AWS event-sourcing and PROV-CONSTRAINTS pages.
- Added initial prior-art review and comparison matrix.
- Added evidence register with source inspection depth and limitations.
- Added research methodology, questions/hypotheses and risk register.
- Added PO-002 proposal separating artifact, execution, snapshot, event, branch, composition and experiment records.
- Expanded bibliography.
- Recorded the provisional conclusion that broad novelty/category claims are not supported by current evidence.

## 6. What has NOT been completed

- No exhaustive database-based systematic literature review or PRISMA process.
- No complete citation chaining/backward-forward search.
- No full-text review of every paper listed in the evidence register.
- No clause-by-clause FMI 3.0.2 or IEEE HLA normative review.
- No exhaustive DEVS foundational literature review.
- No detailed feature audits of AnyLogic, Repast, SimPy, Simulink, OpenModelica, Dymola, Ptolemy II, HLA implementations or scientific workflow tools.
- No formal PO semantics, proof or conformance tests.
- No code, runtime, benchmark, Living City simulation or independent peer review.
- No final novelty, feasibility, licensing or go/no-go conclusion.

## 7. Open questions

1. Does the candidate experiment-artifact/conformance gap survive full review of FMI, HLA, DEVS, workflow provenance and existing simulation platforms?
2. Is PO an actual abstraction, an artifact protocol, an ontology or simply a bundle of linked records?
3. What exactly must be content-addressed, immutable and portable?
4. Which replay guarantees are meaningful and implementable?
5. How should opaque runtime state be snapshotted and restored?
6. Which composition checks can be soundly automated?
7. How to map simulation lineage to W3C PROV?
8. Is any new runtime needed, or should SOMNIA be an orchestration/metadata layer?
9. Does SPL have any measured advantage?
10. Which open-core boundaries and licenses are compatible with dependencies?

## 8. Next actions

1. Complete systematic search logs and citation chaining.
2. Read full OMEGAC paper and core DEVS sources.
3. Audit FMI 3.0.2 state serialization and compatibility clauses.
4. Review HLA, RO-Crate, CWL, workflow provenance, content-addressed storage and reproducible-build systems.
5. Audit strong simulation platform baselines and their branch/checkpoint support.
6. Refine PO-002 based on evidence; specify exact snapshot/replay/branch invariants.
7. Define a benchmark protocol and minimum two-runtime demonstration.
8. Make a formal narrow/go/no-go decision before implementation.

## 9. Latest verified handoff commit

The complete research session record was committed and verified immediately before this handoff refresh:
- Progress log and research session record: `f97d08c01c42a473d1168ab8b0e4811b7a563208`.

The CURRENT_STATE refresh is the final handoff commit for this session. Verify the latest repository head at the next session start.

# SOMNIA — Current Project State

**Last updated:** 2026-12-07  
**State version:** 0.5.0  
**Current milestone:** M1 — Formalization and prior-art assessment (substantive partial completion; formal gate remains open)  
**Next milestone:** M1 completion — institutional systematic review, HLA/global checkpoint audit and requirements gap decision  
**Repository:** https://github.com/grimr3896/SOMNIA

## 1. Project definition
SOMNIA investigates whether a simulation-specific artifact and conformance layer can improve reproducibility, coordinated snapshot/branch lineage and provenance across heterogeneous simulation runtimes. “Possibility Computing” is provisional branding, not a validated new category.

## 2. Decisions and constraints
- Academic research direction; AI-independent core.
- Open-core direction, license/governance unresolved.
- No broad novelty or new-category claim (D-009).
- PO-002 split artifact/execution records remains a proposal.
- Rust/Python unselected; Living City is a later demonstrator only.
- SPL deferred pending measurable advantage.
- D-012 recommends no-go on a new general-purpose simulator/language/category; conditional go on a narrow artifact/interoperability/conformance prototype after remaining review.
- GitHub is source of truth.

## 3. Research completed in this session
Added:
- DEVS foundational review (accessible full-text exposition; primary monograph/seminal articles still pending).
- FMI 3.0.2 state/compatibility review, including capability flags and same-FMU/same-platform restore boundary.
- OMEGAC full paper review and causal/probabilistic system comparison.
- RO-Crate, WRROC, CWL and CWLProv review.
- Content-addressing, Merkle DAG, Git, IPFS, Nix, Bazel and reproducible-build review.
- Platform comparison: AnyLogic, Repast Simphony, SimPy, Simulink, OpenModelica and Ptolemy II.
- Candidate mathematical semantics for artifacts, runs, snapshots, branches, replay, provenance and composition.
- Benchmark/pre-registration protocol.
- Structured search log and partial backward/forward citation tracing.
- Provisional novelty/feasibility assessment.
- Expanded bibliography and evidence register.

## 4. Current conclusion
Broad features are already covered by strong prior art. The only plausible remaining research direction is a narrow simulation-specific artifact/conformance profile for coordinated global snapshots and branch lineage across heterogeneous runtime participants, including scheduler cuts, component checkpoint capabilities, external inputs, RNG policy, interventions and PROV/RO-Crate export. This is unproven and must be tested against HLA/distributed checkpointing and workflow provenance.

## 5. New documents
- docs/research/DEVS-FULL-REVIEW-001.md
- docs/research/FMI-3.0.2-STATE-COMPATIBILITY-REVIEW.md
- docs/research/CAUSAL-PROBABILISTIC-SYSTEMS-REVIEW.md
- docs/research/WORKFLOW-PROVENANCE-REVIEW.md
- docs/research/CONTENT-ADDRESSING-REPRODUCIBLE-BUILDS-REVIEW.md
- docs/research/SIMULATION-PLATFORM-COMPARISON-001.md
- docs/specifications/FORMAL-SEMANTICS-001.md
- docs/research/BENCHMARK-PROTOCOL-001.md
- docs/research/SYSTEMATIC-SEARCH-LOG-001.md
- docs/research/NOVELTY-FEASIBILITY-ASSESSMENT-001.md

Updated:
- research/EVIDENCE_REGISTER.md
- research/bibliography.md
- docs/DECISIONS.md
- docs/PROGRESS_LOG.md

## 6. Work not completed
- No authenticated Scopus, Web of Science, ACM DL or IEEE Xplore search export; search is structured but not a completed systematic/PRISMA review.
- No complete backward/forward citation graph.
- Full 1976 DEVS book, 1984/1987 seminal articles and Chow 1996 full paper review still incomplete.
- HLA distributed checkpoint/rollback and federation state synchronization not fully audited.
- WRROC/CWLProv normative profile clauses not fully audited.
- Repast/SimPy/Ptolemy checkpoint details not code-audited.
- No patent search, hands-on experiments, benchmark measurements, formal proofs, implementation or independent peer review.
- No final novelty verdict suitable for academic publication.

## 7. Immediate next actions
1. Obtain full DEVS primary sources and finish citation chaining.
2. Audit HLA save/restore, federation synchronization, rollback and distributed checkpoint literature.
3. Inspect WRROC/CWLProv profiles in full and compare with simulation-specific snapshot metadata.
4. Acquire database access and execute documented systematic searches with exports and screening.
5. Refine the candidate problem statement and requirements based on these findings.
6. Implement a minimal adapter spike only after a written gap statement.
7. Run benchmark protocol against strong baselines; do not report results before measurements.

## 8. Evidence gate
M1 remains open. The current assessment is a provisional research judgment, not proof of novelty or feasibility. The benchmark protocol is specified but no measurements have been taken. No source code/runtime has been implemented.
