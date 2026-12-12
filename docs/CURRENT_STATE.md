# SOMNIA — Current Project State

**Last updated:** 2026-12-12  
**State version:** 0.7.0  
**Milestone:** M1 — Formalization and prior-art assessment (substantive partial completion; gate remains open)

## Project direction
SOMNIA investigates whether a simulation-specific artifact and conformance layer can improve reproducibility, coordinated snapshot/branch lineage and provenance across heterogeneous simulation runtimes. “Possibility Computing” remains provisional branding, not a validated new category.

## Decisions
- Academic research; AI-independent core.
- Open-core direction; governance/licensing unresolved.
- No broad novelty/category claim (D-009).
- PO-002 and FORMAL-SEMANTICS-001 are proposals, not proven or implemented semantics.
- Rust/Python unselected; Living City deferred; SPL deferred.
- D-012: no-go on a new general-purpose modelling language/runtime/category; conditional go on a narrow artifact/interoperability/conformance prototype only after remaining prior-art audit.
- D-013: HLA, distributed snapshot/rollback and WRROC/CWLProv are established prior art; only a narrower simulation-specific checkpoint conformance/lineage profile remains under investigation.
- GitHub is source of truth.

## Research completed in the 2026-12-07 extended session
- Accessible full-text DEVS formalism review; 1976 book/1984 article metadata and citation trail.
- FMI 3.0.2 state, serialization capability flags, lifecycle and compatibility analysis.
- Full accessible OMEGAC paper review and causal/probabilistic comparison.
- RO-Crate, WRROC, CWL and CWLProv review.
- Content-addressing, Merkle DAG, Git, IPFS, Nix, Bazel and reproducible-build review.
- Platform comparisons: AnyLogic, Repast Simphony, SimPy, Simulink, OpenModelica and Ptolemy II.
- Candidate formal semantics for artifacts, runs, snapshots, branches, replay, provenance and composition.
- Benchmark/pre-registration protocol.
- Structured search log and partial backward/forward citation tracing.
- Provisional novelty/feasibility assessment.
- HLA 1516.1-2025 federation save/restore, time management and rollback review.
- Chandy–Lamport consistent distributed snapshots and rollback-recovery taxonomy review.
- Profile-level comparison of WRROC 0.6 Process/Workflow/Provenance Run Crates and CWLProv BagIt/RO/PROV.
- Expanded evidence register and bibliography.

## Main finding
The proposed individual capabilities are largely covered by prior art. The only plausible remaining direction is a simulation-specific profile for coordinated global snapshots and branch lineage across heterogeneous runtime participants, including scheduler cuts, checkpoint capabilities, external inputs, RNG policy, interventions, compatibility checks and PROV/RO-Crate export. This gap is unproven.

## New documents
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

Updated: research/EVIDENCE_REGISTER.md, research/bibliography.md, docs/DECISIONS.md, docs/PROGRESS_LOG.md and README.md.

## Work not completed
- No authenticated Scopus, Web of Science, ACM DL or IEEE Xplore search export; no completed PRISMA review.
- No complete forward/backward citation graph.
- Full primary DEVS 1976/1984/1987/1996 sources remain to be read.
- HLA distributed checkpoint/rollback and federation state synchronization not fully audited.
- WRROC/CWLProv normative profile clauses not fully audited.
- Repast/SimPy/Ptolemy checkpoint details not code-audited.
- No patent search, hands-on experiments, benchmarks, formal proofs, implementation or independent peer review.
- No final novelty verdict suitable for academic publication.

## Next actions
1. Audit HLA federation save/restore, rollback and distributed checkpointing.
2. Complete primary DEVS reading and citation chaining.
3. Audit WRROC/CWLProv profiles in detail.
4. Obtain institutional database access and execute reproducible database searches.
5. Refine requirements and document the gap.
6. Only then implement a minimal adapter spike.
7. Run benchmark protocol against strong baselines.

- docs/research/HLA-CHECKPOINT-ROLLBACK-REVIEW-001.md\n- docs/research/DISTRIBUTED-SNAPSHOT-ROLLBACK-REVIEW-001.md\n- docs/research/WRROC-CWLPROV-COMPARISON-001.md\n\nUpdated: research/EVIDENCE_REGISTER.md, research/bibliography.md, docs/DECISIONS.md, docs/PROGRESS_LOG.md.\n\n**Integrity:** M1 remains open. The current assessment is provisional; no benchmark result, proof, implementation or novelty validation is claimed.


## Historical research handoff commit
`bb0f0d186c633f8ac7291016223be911ec61d7be` — prior handoff before the later research sessions; subsequent commits are recorded in PROGRESS_LOG.


## Research completed in the 2026-12-07 RTI/checkpoint interoperability pass
- Public RTI product audit: MAK RTI 5.0.1, Portico IEEE 1516-2010 Java interface, OpenRTI and NASA TrickHLA; Pitch pRTI and CERTI remain unverified.
- Federate build compatibility analysis across federate type, executable, state schema, FOM, RTI, platform, dependencies and scientific semantics.
- FMI 3.0.2/HLA save integration analysis, including importer/master state, solver, scheduler, clock/event, RNG and external I/O ownership.
- Distributed co-simulation rollback boundary review using FMI co-simulation documentation, INTO-CPS rollback monitor and Mosaik lifecycle documentation.
- Representative checkpoint format survey: HLA federation saves, FMI state bytes, AnyLogic/Simulink/OpenFOAM/Cirrus restart, TrickHLA, DMTCP and CRIU.
- WRROC fit analysis: RO-Crate/WRROC can carry checkpoint and branch metadata via linked files and custom JSON-LD terms; a new profile is not needed just to store metadata.
- Added five research documents: RTI-PRODUCT-CHECKPOINT-COMPATIBILITY-001, HLA-FEDERATE-BUILD-COMPATIBILITY-001, FMI-HLA-COSIM-CHECKPOINT-INTEROPERABILITY-001, SIMULATION-CHECKPOINT-FORMATS-AND-INTERCHANGE-001 and WRROC-CHECKPOINT-BRANCH-METADATA-FIT-001.
- Added evidence E-064 through E-072 and bibliography sources 69–88.
- Added D-014: reuse WRROC/RO-Crate extension mechanisms; defer a new profile until independent implementations show a need.

## Updated assessment
There is no universal simulation checkpoint interchange format in the representative sources reviewed. Actual HLA RTI capability varies: API edition support does not establish save/restore support. FMI local state and HLA federation save are composable in principle, but the HLA federate must checkpoint importer/master and all application-owned scheduling/communication state. WRROC can carry the resulting payloads and lineage metadata; its extension system is adequate for a prototype. A new profile is not yet justified.

## Remaining work and limitations
- Obtain MAK RTI 5.0.1 and Pitch pRTI manuals/support matrices; verify CERTI and Portico C++ save/restore source/API.
- No commercial RTI or HLA/FMI co-simulation stack installed or tested.
- No cross-build/cross-platform restore tests; no new vocabulary/context or SHACL shapes.
- No authenticated Scopus/Web of Science/ACM DL/IEEE Xplore exports, complete PRISMA workflow, patent search, benchmark, proof or final novelty verdict.
- M1 remains open; no implementation go decision yet.

## Next concrete actions
1. Acquire vendor manuals and build an RTI save/restore compatibility test matrix.
2. Prototype HLA federate + FMI 3 FMU with complete master/scheduler checkpoint.
3. Package payloads in WRROC/RO-Crate with extension terms and separately validate restore.
4. Reassess whether common fields are stable enough for a formal profile after two runtime adapters.
5. Continue foundational DEVS reading and database search work.

## Latest research handoff — 2026-12-07

### New work completed
- Digital-twin and simulation-orchestration review covering Ditto, TwinMaker, AAS/BaSyx, FIWARE/NGSI-LD, Omniverse/OpenUSD, mosaik, HELICS, OMSimulator and Ptolemy II.
- Detailed SSP 2.0.1 prior-art review; identified strong overlap in system packaging, hierarchy, components, parameterization, units, variants, traceability, metadata, signatures and layered extensions.
- Targeted Modelica 3.6, SysML v2/KerML, AAS and OpenUSD standards review.
- Experiment management review covering DVC Experiments and MLflow Tracking.
- Patent prior-art screen of IBM publication US20250068813A1, which discloses coordinated save/restart of diverse cycle-based and event-based simulators.
- Drafted candidate conformance-layer SRS and logical architecture.
- Added final desk-based M1 synthesis: docs/research/FINAL-M1-RESEARCH-ASSESSMENT-001.md.
- Added evidence E-073–E-082 and bibliography entries 89–107.
- Added D-015 and D-016.

### Current conclusion
No-go on a new computing category, general-purpose simulator, new modeling language, new universal package format or universal checkpoint format. Broad heterogeneous checkpoint coordination is not a defensible novelty claim. If SOMNIA continues, the only conditional research direction is a standards-first conformance/adapter/validator over SSP, FMI/HLA/native runtime APIs and WRROC/PROV, testing completeness, consistency, compatibility, actual restore outcomes and branch lineage. This remains unproven; no implementation is authorized.

### M1 status
M1 is NOT closed. The final desk-based synthesis is complete for the work actually performed, but the full research gate still requires:
1. Authenticated Scopus, Web of Science, ACM DL and IEEE Xplore searches, exports, deduplication and PRISMA screening.
2. Full foundational DEVS primary-source reading and complete citation chaining.
3. Exhaustive SSP layered-standard and WRROC/CWLProv normative audits.
4. Version-specific code/API audits and access to commercial RTI manuals where relevant.
5. Multi-jurisdictional patent family/CPC/IPC landscape and qualified legal review.
6. At least two-runtime checkpoint/restore experiments, conformance tests and benchmarks.
7. Independent review by domain experts.

### Final M1 assessment document commit
e2b0aa4a2d295720eb3995f09eeeb04b89fa8510 — final M1 desk-based assessment. The current repository HEAD is the latest state update; consult GitHub/PROGRESS_LOG for the full verified commit chain.

- Added docs/research/REMAINING-RESEARCH-ACCESS-GATES-001.md with exact academic database queries, screening procedure, primary-source audit list, standards audit, patent search plan, two-runtime experiment plan and M1 exit conditions.

The latest completed research artifacts are the final desk-based assessment and the access-gate execution protocol. M1 remains open for the reasons stated above.

## 2026-12-07 follow-up research execution status

### Additional work completed
- Read full Kim & Zeigler 1987 WSC, Concepcion & Zeigler 1988 IEEE TSE and Chow 1996 P-DEVS papers; exact reading limitations recorded.
- Prepared database-specific search syntax and frozen query blocks for Scopus, Web of Science, IEEE Xplore and ACM DL.
- Audited accessible SSP 2.0.1 normative clauses on extension, layered standards, content addressing, packaging and execution-setting boundaries.
- Audited accessible RO-Crate 1.2 extension guidance and WRROC 0.6 profile collection.
- Verified IEEE 1516-2025 family status from IEEE SA public record; full text is paywalled/subscription-gated.
- Expanded patent screen to US8296119B2, US8397220B1, US8856756B2, JP2015121847A, WO2020146011A1 and US8276127B2, in addition to IBM US20250068813A1.
- Inspected local experiment environment and attempted runtime installation. No compatible simulation packages were preinstalled and package installation failed due network/DNS unavailability.
- Added documents: DEVS-FOUNDATIONAL-READING-ADDENDUM-002.md, DATABASE-SEARCH-EXECUTION-LOG-002.md, NORMATIVE-STANDARDS-AUDIT-ADDENDUM-002.md, PATENT-LANDSCAPE-SCREEN-002.md and CHECKPOINT-EXPERIMENT-READINESS-REPORT-002.md.
- Added evidence E-083–E-101 and bibliography entries 108–131.

### Explicitly not completed
- No authenticated searches in Scopus, WoS, IEEE Xplore or ACM DL; no database exports, counts or PRISMA flow.
- Zeigler 1976 book, 1984 journal paper, 1987 Simulation article and full 2000 book remain unread in full.
- Full IEEE 1516-2025/1516.1-2025 normative text remains inaccessible.
- No exhaustive international patent-family/CPC/IPC search, prosecution-history review or qualified legal opinion.
- No two-independent-runtime checkpoint/restore experiment and no benchmark.
- No independent expert review.

### Required next inputs/resources
1. Authenticated institutional database sessions or user-provided RIS/BibTeX/CSV exports (do not share passwords).
2. Lawful full-text copies or library access for remaining DEVS primary sources.
3. IEEE 1516-2025 and 1516.1-2025 licensed text.
4. Pre-provisioned execution environment with at least two independent simulation runtimes and documented checkpoint support.
5. Qualified patent counsel and independent technical reviewers.

M1 remains open. Do not claim the requested tasks are complete until their evidence and deliverables are recorded.

- Added docs/research/INDEPENDENT-EXPERT-AND-LEGAL-REVIEW-PROTOCOL-001.md defining reviewer qualifications, review questions, conflicts, written evidence and patent-counsel scope. No external review has been obtained.

### Latest verified research handoff commit
`8d87c01fdd79c30032bf80bdafe5931850eed16e` — expert/legal review protocol and current progress handoff. The final state-file commit follows this entry.


## 2026-12-07 — Practical dependency execution kit

### Work prepared
- Added `docs/research/DEPENDENCY-EXECUTION-KIT-001.md` with exact authenticated database export handoff instructions, processing plan, a two-runtime environment proposal, and named technical-review/patent-counsel leads with scopes.
- Added `experiments/checkpoint-lab/` containing a pinned Python container recipe (Mesa 3.5.4 and SerializableSimpy 0.0.3), runtime-specific checkpoint/restore smoke tests, and explicit safety/validity limitations.
- Verified the current public institutional contact profiles for three technical-review candidates: Gabriel Wainer (Carleton), Hessam Sarjoughian (Arizona State) and Hans Vangheluwe (Antwerp).
- Identified Nairobi patent/IP practice leads from public ARIPO and firm materials; they are candidates for conflict checks and qualification verification, not endorsed counsel.

### Current status of the three dependencies
1. **Academic access — prepared, not obtained.** Frozen Q1–Q6 searches and export instructions are ready. Authenticated sessions and raw Scopus/WoS/IEEE/ACM exports remain outstanding.
2. **Experiment environment — recipe prepared, not provisioned or run.** A Dockerfile and two runtime-specific smoke tests are in the repository. This host has no Docker/Podman and package-index access failed in the prior attempt. No package installation, image build, restore test or benchmark is claimed.
3. **Independent review — candidate shortlist and work scope prepared, not engaged.** No invitations have been sent, no reviewer has accepted, and no legal opinion exists. Patent counsel must pass registration/standing checks and conflict checks before receiving confidential materials.

### Research implications / constraints
- Mesa model pickling and SerializableSimpy environment serialization provide a plausible first pair for independent runtime-specific checkpoint tests. They do not establish cross-runtime checkpoint interchange or universal portability.
- Python pickle is unsafe for untrusted payloads; only trusted experiment artifacts may be restored.
- No external outreach was sent because the appropriate first-contact messages and disclosure boundaries should be approved before sending. No access, machine, engagement or fee has been booked.
- M1 remains open; D-012 through D-016 remain in force. No new product/runtime/language implementation is authorized by this experiment harness.

### Next actions
1. Obtain the four authenticated database export sets and metadata file using the execution kit.
2. Run the Docker build on a Docker-capable host/CI runner with PyPI access; preserve build logs, image digest, package hashes and test failures.
3. Approve and send separate technical-review and patent-counsel first-contact invitations; record replies and conflicts.
4. After technical review/counsel accept, share the scoped research pack under agreed confidentiality terms.

### Latest verified commits
- Dependency execution kit: `7e8ac7a7c32ec7154b5f188ded86d9db527e56b5`
- Experiment requirements: `a5127ac6ad09e66fef60a01ec8ae426c1901deaa`
- Experiment Dockerfile: `aaab13b6144fec44ea45cfb5503d4c69e1f1c8cf`
- Experiment smoke tests: `eeaf03f51f9cbab5768fe11b53cda643a529aa10`
- Experiment README: `1e066d67e0316eb0cb6744efe33553fa32c7f0df`


### CI runner update
- Added `.github/workflows/checkpoint-lab.yml` to build and run the checkpoint lab on an ephemeral GitHub-hosted Ubuntu runner.
- Checked GitHub Actions run records after commit `6b43d0dca201f934f12bf9d06112eccfaa5666dd`; the repository currently reports zero workflow runs. No hosted execution is verified yet.
- Updated `DEPENDENCY-EXECUTION-KIT-001.md` to state this accurately. The CI workflow is configured but is not evidence of a built image or passing experiment.

- Latest verified progress-log commit before this state refresh: `86cbec670ca2a64775caee5fd0bd33bc8b51e2d0`.


## Research execution update — 2026-12-07 (Update 003)

- Added `docs/research/RESEARCH-EXECUTION-UPDATE-003.md`, a consolidated status report against all seven outstanding M1 requirements.
- Requirement 5 has moved from preparation to an initial observed experiment: GitHub Actions run `47944346680` completed successfully on Ubuntu 26.04.1 / Python 3.13.18. Mesa 3.5.4 and SerializableSimpy 0.0.3 each passed a separate runtime-specific checkpoint/restore continuation comparison against an uninterrupted baseline.
- Mesa test: 7-step checkpoint plus 13-step continuation matched the 20-step baseline in final counter and model-owned PRNG state.
- SerializableSimpy test: checkpoint at simulation time 7 and restore/continuation to time 20 matched the uninterrupted tick trace.
- These are single-run functional smoke tests using each runtime's own pickle serialization. They do not establish cross-runtime checkpoint exchange, cross-version/platform portability, distributed consistent cuts or scientific reproducibility.
- The successful run is not a benchmark. No comparative performance results or repeated-trial statistics exist.
- Extended public patent claim/family screen and normative source verification; see Update 003 for details and exact limitations.
- Authenticated Scopus/WoS/IEEE Xplore/ACM DL searches remain unexecuted because the connected browser context was unavailable and no exports were provided.
- Foundational DEVS reading remains partial. A full PDF copy of the 2000 second edition was located, but the accessible extraction exposed contents rather than chapter text; it is not counted as read.
- No patent counsel or independent simulation researcher was engaged. No legal opinion or independent review exists.
- No SOMNIA product, runtime, language, adapter or implementation was built. M1 remains open.

**Latest verified repository commit at time of this update:** `3e57cde66a718e0bd554a593e88be47bb8025d90` (execution update report). Subsequent state/log commits must be verified live.


### Repository follow-through for execution update 003
- Added evidence E-102–E-111 to `research/EVIDENCE_REGISTER.md`.
- Added bibliography entries 132–152 to `research/bibliography.md`.
- Corrected the checkpoint-lab README and harness header so they no longer say the smoke tests have never run.
- The README/harness documentation commits triggered a second GitHub Actions run (`47945566321`); at the last check it was still in progress. The first completed run `47944346680` remains the verified passing experiment.


## 2026-12-07 — Latest execution state (Update 004 supersedes earlier access assumptions)

### New progress
- Identified Zetech University's published MyLOFT access route and subscribed-resource catalogue. IEEE, Wiley Online Library, Taylor & Francis and SAGE are listed. Access remains conditional on the user's active institutional eligibility and title-level entitlements. No credentials or database exports were obtained.
- Mapped Zeigler (1984) to Taylor & Francis and Zeigler (1987) to SAGE; both are possible institutional access routes, not yet full-text readings. The 1976 book has catalogue/limited-preview records only; lawful full-text access is still required.
- KIPI's linked 2024 register lists Fredrick Omukubi Otswong'o / FOIPA as Active patent agent code 311. Reconfirm current status directly with KIPI before engagement. No counsel has been engaged and no legal opinion exists.
- Added a 30-trial-per-runtime exploratory checkpoint microbenchmark harness and extended CI to run it and upload raw CSV results. The new benchmark has not yet produced a verified CI run or measurements. The earlier one-run Mesa/SerializableSimpy smoke test remains the only verified experimental result.

### Current requirement status
1. Authenticated database exports: not obtained. Zetech MyLOFT is a lawful potential route if the user remains eligible; Scopus/WoS/ACM and IEEE standards entitlement must be confirmed.
2. Remaining foundational DEVS texts: access routes mapped for the 1984 and 1987 articles; 1976 book and full 2000 book still require lawful access. No new full reading claimed.
3. Normative/implementation audits: partial. Full IEEE 1516-2025 and 1516.1-2025 texts remain gated; further version-specific implementation audits remain.
4. Patent: public screen remains non-exhaustive; KIPI register candidate identified; no official international family/prosecution audit or legal opinion.
5. Experiments: one successful two-runtime smoke run; expanded 30-trial harness committed but not executed/verified.
6. Benchmarks: no measured repeated results yet.
7. Independent review: no external review or written assessment.

### New documents and files
- docs/research/RESEARCH-EXECUTION-UPDATE-004.md
- experiments/checkpoint-lab/checkpoint_benchmark.py
- Updated .github/workflows/checkpoint-lab.yml and experiments/checkpoint-lab/README.md
- Evidence register E-112–E-115; bibliography entries 153–163.

### Verified latest documentation commit before this state refresh
00dd1110fd598eae4900ab7df07c74f7d117d5f1 (progress log). The state file is being updated after this commit. See docs/PROGRESS_LOG.md for the full commit list.

**M1 remains open.** No product, runtime, language, adapter or new SOMNIA implementation was built. No authenticated search, complete normative audit, exhaustive patent opinion, repeated benchmark result or independent review is claimed.


## 2026-12-08 UTC — Verified benchmark result (local date 2026-12-07)

The repeated benchmark harness has now run successfully. GitHub Actions run 47954697269 completed on source commit 675a15887b937ee4cc1f4a9957f23a1af9dffbc4. Both smoke tests passed again, and 30 measured trials per runtime after five warm-ups completed with all 60 checkpoint continuation outputs matching their uninterrupted baselines.

- Mesa 3.5.4: baseline median 14.9924 ms; checkpoint-path median 15.4774 ms; median added time 0.4710 ms (3.15%); median checkpoint size 8,861 bytes.
- SerializableSimpy 0.0.3: baseline median 1.5005 ms; checkpoint-path median 1.6275 ms; median added time 0.1223 ms (8.13%); median checkpoint size 2,157 bytes.
- Full IQRs, bootstrap intervals, environment, checksums and limitations: docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md.
- Raw CSV artifact ID 16120072242, expires 2027-03-08; run URL https://github.com/grimr3896/SOMNIA/actions/runs/47954697269.

This is one hosted-runner execution of two small fixed workloads and runtime-native pickle paths. It is initial empirical benchmarking, not a broad simulator comparison, controlled multi-host replication, cross-runtime interoperability, or distributed rollback proof.

### Updated status
1. Database exports: still blocked on institutional authentication and export files; Zetech MyLOFT access route identified but user eligibility/subscriptions not verified.
2. Remaining DEVS texts: publisher access routes mapped for the 1984 Taylor & Francis and 1987 SAGE articles; lawful full text and reading outstanding; 1976 book requires library/ILL access.
3. Normative/implementation audits: partial; IEEE 2025 standards full text remains gated.
4. Patent: KIPI 2024 register lists FOIPA as active agent code 311; exhaustive international search and legal opinion outstanding.
5. Experiments: successful two-runtime smoke tests plus 30 trial continuation-equality comparisons per runtime; broader matrix and controlled replications outstanding.
6. Benchmarks: initial repeated microbenchmark completed; broader baselines and independent hardware replication outstanding.
7. Independent review: no written external review; no reviewer or counsel engaged.

New result document: docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md. Update 004 includes a post-run addendum. M1 remains open; no product/runtime/language/adapter implementation has been built.

**Latest progress log commit:** 0e689fc87efe54bcd9116f3380a16d5fc85aea58. This state refresh follows it.


## 2026-12-08 UTC — Second checkpoint experiment and benchmark replication

GitHub Actions run 47955110827 completed successfully on source commit 9feee8f69139075f9c952b35c281c6edf8d1863f.

- The original Mesa and SerializableSimpy smoke tests passed again.
- The new six-case matrix passed: three checkpoint positions (25%, 50%, 75%) for each runtime; two sibling restores; mutation of one branch; parent/sibling isolation; re-serialization and continuation equality.
- A second 30-trial benchmark per runtime passed all 60 result comparisons.
- Second-run medians: Mesa baseline 8.1378 ms, checkpoint path 8.4656 ms, added time 0.3328 ms (4.11%), payload 8,861 B. SerializableSimpy baseline 0.8237 ms, checkpoint path 0.8924 ms, added time 0.0678 ms (8.19%), payload 2,157 B.
- Absolute timings varied materially between hosted-runner instances; relative overhead was more stable. Two CI runs are exploratory, not controlled hardware evidence.
- Full results and both raw artifact checksums: docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md. Run 47955110827 artifact 16121376105 expires 2027-03-08.

### Updated gate status
- Requirement 5: initial multi-checkpoint and same-runtime branch-isolation experiments passed for two independent simulation frameworks. HLA/FMI, distributed, cross-runtime, cross-version and external-I/O restoration remain untested.
- Requirement 6: two successful 30-trial-per-runtime hosted-runner benchmark executions are recorded. Broader native-baseline comparisons, controlled hardware and more workloads remain outstanding.
- Requirements 1–4 and 7 remain partial/blocked as described in RESEARCH-EXECUTION-UPDATE-004.md.

New experiment file: experiments/checkpoint-lab/checkpoint_matrix.py. Updated workflow and README. Evidence E-117–E-118. Bibliography entries 166–167.

**Latest progress log commit:** 3b1e54c52b4be0667321a8203587fea9260ff1df. This state refresh follows it.


## 2026-12-12 — Documentation-only M1 consolidation

This section supersedes older “next action” lists where they conflict with the current documentation workplan. It does not supersede prior experimental facts or claim external dependencies have been completed.

### Documentation created
- docs/research/M1-DOCUMENTATION-WORKPLAN-001.md — work packages, acceptance evidence, dependencies, status vocabulary and closure rule.
- docs/specifications/FORMAL-REQUIREMENTS-AND-CONFORMANCE-CRITERIA-001.md — 20 candidate requirements with assurance levels, evidence methods and prior-art caveats.
- docs/research/STANDARDS-AUDIT-MATRIX-001.md — standards/implementation register, evidence classes, clause-level audit fields and stop rules.
- docs/research/CHECKPOINT-EXPERIMENT-AND-FAILURE-MATRIX-002.md — 26 checkpoint, restore, consistency, compatibility, branch and failure scenarios, with current status and test oracles.
- docs/research/BENCHMARK-ANALYSIS-PLAN-002.md — estimands, baseline hierarchy, workload families, replication and statistical reporting rules.
- docs/research/NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md — 12 claims classified by prior art, evidence status, falsifiers and permitted wording.
- docs/research/PATENT-SEARCH-AND-CLAIM-CHART-WORKBOOK-001.md — patent search coverage log, family verification worksheet, neutral claim chart and counsel work-order.
- docs/research/INDEPENDENT-REVIEW-PACKAGE-001.md — frozen-dossier manifest, discipline-specific questions, conflict record and response template.
- docs/research/M1-CLOSURE-DECISION-RECORD-TEMPLATE-001.md — GO / CONDITIONAL GO / REDESIGN / NO-GO closure record.
- docs/research/SYSTEMATIC-REVIEW-SCREENING-AND-EXTRACTION-PROTOCOL-002.md — research questions, inclusion/exclusion, screening codes, deduplication, extraction, quality appraisal and PRISMA accounting.
- docs/research/GOVERNANCE-LICENSING-AND-PUBLICATION-READINESS-001.md — open-core, licensing, contributor, trademark, governance and publication-claims framework.

### Interpretation
These are documentation and research-control deliverables. They make the remaining work more testable and auditable; they do not complete the underlying external research, licensed standards audit, legal review, experiments or independent review.

### Current M1 position
- Academic database searches/exports and PRISMA: still blocked on authenticated access and source exports.
- Foundational DEVS reading: partial; full lawful access and reading of the remaining primary sources outstanding.
- Standards audits: partial; licensed IEEE 2025 texts and version-specific implementation evidence outstanding.
- Patent landscape/legal opinion: partial public screen only; exhaustive family search and qualified written opinion outstanding.
- Experiments: initial two-runtime local restore and branch-isolation matrix passed; HLA/FMI, distributed, cross-platform, external-state and negative compatibility tests outstanding.
- Benchmarks: two exploratory 30-trial-per-runtime hosted CI runs recorded; controlled hardware, broader workloads and strong native baselines outstanding.
- Independent review: no external written technical assessment or legal opinion.
- Formal requirements, audit matrices, research protocols and closure templates: documentation prepared; technical validation and independent review outstanding.
- Novelty: broad category/runtime/language claims remain no-go; narrow standards-first conformance hypothesis remains unproven.

### No implementation
No SOMNIA product, runtime, language, adapter, UI or prototype implementation was created in this documentation-only pass. No code-generation task was performed.

### Latest documentation commits before this state refresh
- M1 workplan: 28346148d2abfb3e125eed3bee9fb9358a38746c
- Formal requirements: 6e28ca3ccf262340f682142ca61977563597ec0b
- Standards audit matrix: 66df02808ca3bf3472beeb06bea9f09908a9d7bb
- Checkpoint experiment matrix: fab4ba9c834a21f9945c17e54608b3448984dfeb
- Benchmark analysis plan: 2053ceebfe815f9ccc9dfec6d274bec3f575a008
- Novelty claims matrix: 6204ba22eff42a8b08f53113ab829b0d82899004
- Patent workbook: 606dd0c701568b85072f8d7b8be693bd2d7e5659
- Independent review package: 0ac9f38879dc2083bcfc6a554823fa9b56488366
- M1 closure template: bc89bb281dc4637a207d883b9e432adb5507d306
- Systematic review protocol: 844d7790b29faf3dec5a48b9da34df47128aa865
- Governance/publication framework: 5a5edca12812fd2a96ef28400680a3e36297c907

**M1 remains open.**


### Final documentation-session handoff
- Latest verified progress-log commit before this state refresh: 79edfa7ef934926e28b81277e8da3063fe8386cc.
- All eleven new documentation artifacts and both handoff files were fetched from the live default branch after writing; their contents and blob identities were verified.
- Latest verified CURRENT_STATE update commit: a5476210417263691c1e4f0a986974552fa6643c.


## 2026-12-12 UTC — M1 research execution update 005

New research report: [RESEARCH-EXECUTION-UPDATE-005.md](research/RESEARCH-EXECUTION-UPDATE-005.md).

### Material new findings
- Rechecked official Scopus, Web of Science and IEEE Xplore export guidance and ACM advanced-search guidance. No authenticated sessions or exports were obtained.
- Rechecked lawful full-text access status for Zeigler 1976, 1984, 1987 and 2000 sources. The 1976 catalogue edition is Preview Only; the 1984 and 1987 publisher full texts are access-controlled; the 2000 Elsevier book is purchase/reading-gated. No new full-text reading is claimed.
- Rechecked IEEE 1516-2025 and 1516.1-2025 official access pages. Both remain purchase/subscription gated. An indexed copy with another institution's licensed-use notice was not used as a lawful substitute.
- Audited the public MicroRTI HLA 4 implementation, including its engine docs and self-authored compliance matrix. It describes full federation snapshots, time-management queues, callback hold queues, snapshot format versioning, CRC checking and optional persistent file storage. It reports about 1,800 tests and third-party Federate Protocol interoperability, but explicitly says no recognized-authority formal conformance test has been run and it is not certified. Its test scope has stated limits.
- Rechecked MAK RTI, OpenRTI and NASA TrickHLA implementation evidence. Support is product/version-specific; OpenRTI's reviewed source says save/restore is not implemented; TrickHLA's checkpoint hooks are framework-level support.
- Re-examined the patent disclosures US20250068813A1, US8296119B2, WO2020146011A1 and JP2015121847A. This reinforces substantial prior art for heterogeneous co-simulation restart, discrete-event checkpointing, executable-version restart and HLA distributed simulation recovery. No official legal status or legal opinion is claimed.
- Reconciled the two existing 30-trial-per-runtime CI benchmark runs and six-case branch-isolation matrix. No new experiment was run.

### Research direction implication
MicroRTI materially weakens any suggestion that HLA federation save/restore, scheduler-state capture, queued-message preservation, snapshot versioning or checkpoint integrity checking are absent from contemporary implementations. The candidate gap, if any, must be tested at the boundaries between HLA RTI state, federate-owned application state, FMI FMU state, importer/master/solver state and external inputs. Do not infer cross-RTI snapshot portability from Federate Protocol interoperability.

### Gate status after update 005
1. Authenticated database searches: BLOCKED; no exports or PRISMA screening.
2. Remaining DEVS primary sources: PARTIAL; access routes rechecked, full texts still unavailable.
3. Standards audits: PARTIAL; substantial new HLA 4 implementation audit, but licensed IEEE 2025 normative text and independent reproduction remain outstanding.
4. Patent investigation: PARTIAL; public claims/family screen expanded, official global family/prosecution review and counsel opinion outstanding.
5. Experiments: initial two-runtime local tests remain passed; no actual MicroRTI HLA, FMI or distributed test run.
6. Benchmarks: two existing exploratory hosted-runner benchmark executions remain; controlled hardware and stronger baselines outstanding.
7. Independent review: NOT DONE; no accepted reviewer or written report.

### New records
- docs/research/RESEARCH-EXECUTION-UPDATE-005.md
- Evidence register E-119 to E-126
- Bibliography entries 168 to 198
- No new decision entry; D-012 through D-016 remain unchanged pending review of new evidence.
- No code or SOMNIA product implementation was generated.

**M1 remains open.**


### Follow-up document cross-links
- Updated docs/research/STANDARDS-AUDIT-MATRIX-001.md with the MicroRTI HLA 4 implementation audit (commit 15e25497dd54c17f0f228e8e17bccf77f8768bbc).
- Updated docs/research/NOVELTY-CLAIMS-AND-EVIDENCE-MATRIX-001.md with the revised prior-art impact and narrower candidate research question (commit 91a845637a33acdf9eb719d52a89b40bdbfbc398).
- Research Execution Update 005 verified from live repository; evidence register and bibliography updates also verified.
