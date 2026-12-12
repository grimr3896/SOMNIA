# M1 Research Execution Update 005

**Date:** 2026-12-12  
**Scope:** Follow-up execution across the seven remaining M1 dependencies.  
**Constraint:** Research, public-source audits and documentation only. No SOMNIA code or product implementation was generated.  
**Status:** Additional research completed; external access, legal opinion and independent review remain open.

## Executive summary

This pass went beyond preparing documentation. It rechecked lawful access routes, audited additional public implementation material, examined new HLA 4 implementation evidence, expanded the public patent review and re-evaluated the narrow novelty hypothesis.

The most consequential new finding is the public open-source **MicroRTI** HLA 4 implementation. Its project documentation describes a federation-wide state snapshot, save/restore state machine, scheduler/time-management state, queued messages, hold queues, persistent snapshot files and checksums. It also publishes a detailed self-authored conformance matrix and explicitly states that it has not undergone formal recognized-authority conformance certification. Its own documentation records open interpretations and deviations. This is strong implementation prior art against any claim that federation-level HLA checkpointing or a detailed state/restore implementation is absent. It does not establish cross-RTI checkpoint portability, FMI/HLA coordination, external application-state completeness, or a universal runtime-neutral checkpoint interchange.

No authenticated Scopus, Web of Science, IEEE Xplore or ACM DL session was available. No institutional credentials were used or requested. Full lawful access to the remaining Zeigler texts was not obtained. IEEE's official 2025 HLA pages continue to gate the normative standards behind purchase/subscription. A publicly indexed copy bearing a third-party institution's licensed-use notice was not used as a substitute for lawful access.

## 1. Authenticated academic database searches

### Work completed
- Rechecked official Scopus support guidance: export requires authentication; CSV, RIS, BibTeX and other formats are supported, with documented export limits.
- Rechecked official Web of Science support guidance: export options include RIS, BibTeX, Excel and tab-delimited formats; access to records is limited by institutional subscription.
- Rechecked IEEE Xplore citation-download guidance: citation-only or citation-plus-abstract export is available in Plain Text, BibTeX, RefWorks and RIS.
- Rechecked Zetech University Library's official access route. Its library site lists MyLOFT for off-campus subscribed-resource access and gives library contact addresses. The university handbook describes library access as a service for active students. The user's active eligibility and the institution's subscriptions to all four requested databases are not verified.
- Preserved the distinction between public web discovery and authenticated database searching.

### What was not done
No authenticated search was run in Scopus, Web of Science Core Collection, IEEE Xplore or ACM Digital Library. No official result counts, raw database exports, search-session metadata, deduplication, title/abstract screening or PRISMA flow counts exist from this pass. Web search results and publisher pages are not substitutes for those exports.

### Exact current conclusion
**Blocked on institutional authentication and raw exports.** A lawful access path is identified through the university library/MyLOFT, but this does not prove eligibility or subscription coverage. The library's public contact addresses are listed in the source log below.

## 2. Foundational DEVS literature

### Work completed
- Rechecked the 1976 Zeigler book record. Open Library identifies the 435-page Wiley 1976 edition and marks the accessible edition as Preview Only; the catalogue record links to Internet Archive and WorldCat records. This is not a lawful full-text copy available for complete examination.
- Rechecked Zeigler's 1984 article, “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames,” DOI 10.1080/03081078408934871. Taylor & Francis exposes the abstract and bibliographic details and routes the full PDF through an access-controlled endpoint.
- Rechecked Zeigler's 1987 article, “Hierarchical, modular discrete-event modelling in an object-oriented environment,” DOI 10.1177/003754978704900506. SAGE identifies it as restricted access and exposes the abstract, references and purchase/access route.
- Rechecked the second edition of Theory of Modeling and Simulation (Zeigler, Praehofer and Kim, 2000). Elsevier lists the 510-page book and purchase/reading route; no lawful full text was available to inspect in this pass.
- The already recorded full-text reading of Kim & Zeigler (1987), Concepcion & Zeigler (1988), and Chow (1996) remains valid and unchanged.

### What was not done
The 1976 book, 1984 article, 1987 SAGE article and full 2000 book were not read in full. A preview, abstract, table of contents or bibliographic record is not counted as full-text reading.

### Exact current conclusion
**Partial.** The remaining source list and lawful routes are now revalidated, but no access gate was bypassed and no full-text completion is claimed.

## 3. Normative standards and implementation audits

### Official standards access
- IEEE's official pages identify IEEE 1516-2025 and IEEE 1516.1-2025 as active standards superseding their 2010 predecessors. IEEE 1516.1-2025 defines the HLA RTI services and interfaces.
- The official IEEE pages state purchase/subscription access. The indexed preview copy encountered in search carried a named institution's licensed-use restriction and an express copyright notice; it was not used as an authorized full-text source.
- FMI 3.0.2 remains publicly available as a full normative HTML specification. It defines complete FMU state capture and restore, with capability flags canGetAndSetFMUState and canSerializeFMUState; serialized state must be deserializable for the same FMU and execution platform, while broader portability is implementation-dependent.
- OpenModelica's current user guide lists FMI 3.0.2 support as experimental. This is a version-specific implementation statement, not a general FMI ecosystem conclusion.
- SSP 2.0.1, RO-Crate, WRROC and CWLProv reviews remain as recorded in earlier updates. The accessible workflow/provenance material does not define simulation runtime checkpoint byte semantics or certify restoration.

### New HLA 4 implementation audit: MicroRTI

Public project documentation and the microrti-engine 0.5.1 docs.rs crate were inspected.

**Project scope and implementation evidence**
- MicroRTI describes itself as an open-source Rust implementation of HLA 4: IEEE 1516-2025, 1516.1-2025 and 1516.2-2025.
- The engine documentation states that it has handlers for all 178 Federate Protocol request alternatives in clauses 4–10. It explicitly warns that a handler's existence is not itself a conformance claim.
- Its published compliance matrix is a mechanical source-tree/text-search view. The project states that it is not a certificate.
- The project reports approximately 1,800 tests, engine and server tests over four transports, and interoperability scenarios with third-party Java and C++ Federate Protocol clients. It says no formal recognized-authority conformance test has been run.
- Its published interop scope is limited: the Java client scenarios use at most two federates and omit several service groups/cases; against the other RTI, several transport, multi-federate and authorization scenarios were not tried.
- The project reports that its Rust client passed a 24-step scenario against MicroRTI and one other RTI implementation. This is useful interoperation evidence, not evidence that a saved federation image can be moved between RTI implementations.

**Checkpoint and state design disclosed by the implementation**
- The engine documentation says a snapshot serializes the whole Federation state using postcard, excluding the coordination state machine itself; state that must survive restore is held in serializable Federation or Federate fields.
- The listed state includes federation identity, FDD, federate table, object and attribute state, DDM regions and subscriptions, ownership negotiation, time-management state, receive-order and timestamp-order queues, retraction records, synchronization/coordination, callback hold queues, MOM state and counters.
- The time-management description explicitly discusses save initiation, constrained-federate logical-time conditions, queued messages and hold/release behavior.
- The snapshot format is versioned. The current documented format is 8; older formats 1–7 are rejected and no migration is provided.
- A CRC-32 is checked before decoding; damaged snapshots are refused.
- The server supports persistent file snapshots when save_directory is configured. Without it, snapshots remain in memory and are lost when the RTI process stops.
- The server documentation states that a snapshot file from another snapshot format version is refused; there is no migration.
- The project explicitly states that no formal conformance test has been run and that it is not certified.

**Self-disclosed interpretation points and limitations**
- MicroRTI documents ambiguities in the HLA 2025 Management Object Model and lists the choices it made.
- It lists nonconforming or implementation-choice behavior in service reporting and host identity, among other points.
- It supports only HLAinteger64Time and HLAfloat64Time; it does not permit a federation to supply a custom logical-time implementation.
- It reports a single-lock engine architecture and an approximately 6,500-interaction-per-second result for a 20-federate load test on a laptop. This is the project's own workload result and is not a comparative benchmark.

**Interpretation for SOMNIA**
This is material prior art for:
- HLA federation-wide save/restore;
- serializable federation state;
- scheduler/time-management state capture;
- queued/in-flight message preservation;
- save/restore coordination and hold queues;
- persistent checkpoint storage, integrity checking and version gating;
- service-level compliance matrices and test evidence.

It weakens any claim that these concepts or mechanisms are absent from contemporary HLA implementations.

It does not establish:
- checkpoint interchange between different RTI vendors;
- migration between incompatible snapshot formats;
- portability across platforms or RTI versions;
- capture of application-specific simulation state outside HLA's federate save callbacks;
- coordinated capture of FMI FMUs plus the external importer/master/solver state;
- a cross-runtime simulation conformance framework spanning HLA, FMI and non-HLA engines.

The project's public documentation is self-reported implementation evidence. It has not been independently audited by SOMNIA, and its stated test counts are not a substitute for reproducing tests.

### Additional RTI implementation evidence
- MAK RTI's public capability page lists support for HLA 1.3, IEEE 1516-2000, IEEE 1516-2010 and IEEE 1516-2025. It reports historical verification against earlier editions and says HLA 4 verification has not yet been scheduled. Its public material does not provide a complete, version-specific checkpoint payload compatibility matrix.
- OpenRTI's public README lists Federation Management Save/Restore as unavailable; its source methods throw “Save/Restore not implemented.” This is direct implementation evidence for that OpenRTI codebase/version, not a claim about all RTIs.
- Portico's earlier reviewed API evidence remains version/binding-specific; do not generalize it to every Portico release or every language binding.
- NASA TrickHLA release notes show generic checkpoint/restore hooks and refactored HLA save/restore service support in framework versions. This is framework-level support and must be distinguished from the RTI's own federation snapshot implementation.

### Exact current conclusion
**Standards audit remains partial, but implementation evidence has materially improved.** HLA 4 now has an inspectable public implementation with substantial save/restore and test documentation. Full normative IEEE text remains lawfully access-gated; no full clause-by-clause 2025 normative audit or independently reproduced RTI audit is claimed.

## 4. Patent investigation

### New public-source review
- Re-examined US20250068813A1, “Co-simulation supporting save and restart of diverse simulators.” The published independent claim describes a coordinated restart involving cycle-based and event-based simulators, per-unit communicator processes, inter-process coordination and each simulator's native checkpoint/snapshot. The public record identifies IBM as assignee, 21 August 2023 priority and a pending US application. Google Patents itself warns that legal-status and assignee fields are not legal conclusions.
- Re-examined US8296119B2, “Saving and restarting discrete event simulations.” The public record identifies a granted US patent, Cadence as assignee, and an active status according to Google Patents. The independent claim concerns a process/thread checkpoint capturing discrete-event simulation state and saving files for later restart. Official USPTO status and claim history still require verification.
- Re-examined WO2020146011A1 and its listed national/regional members: US11429379B2, EP3891613B1 and CN113454606B. The publication page shows the PCT application as ceased and lists the US, EP and CN family members as active in its discovery data. This is not an official register conclusion; each member and prosecution history must be checked in its own official register.
- Re-examined JP2015121847A, “Distributed Simulation System.” Its translated description explicitly discusses HLA federation save/restore, saving RTI and federate state, log-based replay from checkpoints, and rollback/recovery for optimistic time management. It is highly relevant prior art for distributed simulation recovery. The Japanese original claims and official J-PlatPat status remain to be reviewed.
- Reconfirmed official search resources: USPTO Patent Public Search, WIPO PATENTSCOPE, EPO European Patent Register and KIPI's patent-agent register. USPTO announced that Patent Public Search requires a USPTO account beginning 4 December 2026.

### Interpretation
The prior-art risk for broad claims about distributed simulation checkpoint/restart, HLA state save/restore, heterogeneous co-simulation restart and executable-version checkpoint migration remains substantial. The candidate must be defined by a much narrower, demonstrable conformance/compatibility/assurance gap, if any.

### What was not done
No exhaustive CPC/IPC search, full global family reconciliation, official register review for every family member, prosecution-history audit, claim construction, validity opinion, patentability opinion or freedom-to-operate opinion was completed. No qualified patent counsel has issued an opinion. No patent is declared cleared or infringed.

### Exact current conclusion
**Expanded public prior-art screen only.** A qualified written legal opinion remains outstanding.

## 5. Distributed checkpoint experiments

### Work completed
- Reconciled the latest repository evidence for the existing two-runtime experiment suite: Mesa 3.5.4 and SerializableSimpy 0.0.3 each passed same-runtime restore continuation tests.
- Two successful hosted CI executions recorded 30 paired trials per runtime, with continuation equality in every recorded trial.
- The second execution also passed six checkpoint-position/branch-isolation cases across the two runtimes, including checkpoint positions at 25%, 50% and 75%, sibling restoration, mutation isolation, re-serialization and continuation comparison.
- These are independent runtime-specific Python pickle paths. They do not transfer a checkpoint from Mesa to SerializableSimpy or vice versa.
- MicroRTI's published implementation documentation now provides a concrete HLA 4 candidate for future federation-save/restore experiments.

### What was not done
No MicroRTI RTI was deployed or run by SOMNIA in this pass. No actual HLA federation save/restore experiment, no FMI FMU state experiment, no FMI importer/master checkpoint, no HLA/FMI combined checkpoint, no cross-RTI snapshot transfer and no distributed failure-injection experiment was executed.

### Exact current conclusion
**Initial two-runtime local experiments remain passed; distributed HLA/FMI experiments remain not run.** The new MicroRTI source makes a realistic HLA 4 experiment target more concrete, but an actual deployment and reproducible run are still required.

## 6. Repeated, measured comparative benchmarks

### Work completed
- Rechecked both existing 30-trial-per-runtime benchmark executions and their archived raw CSV digests.
- Confirmed that the two runs use small fixed workloads and the runtimes' own pickle paths.
- Confirmed material absolute timing variation between hosted-runner instances. Relative overhead estimates were more stable but are based on only two hosted-runner executions.
- MicroRTI reports a 20-federate load test reaching approximately 6,500 interactions/second on a laptop, but this is not comparable with the Mesa/SerializableSimpy checkpoint microbenchmarks and is not independently reproduced.

### What was not done
No controlled-hardware replication, additional representative workloads, native checkpoint baseline comparison, memory profiling, CPU profiling, throughput/latency comparison or cross-system benchmark was executed.

### Exact current conclusion
**Initial repeated microbenchmark evidence exists; publication-grade comparative benchmarking remains incomplete.** No claim that SOMNIA or one simulator is faster is supported.

## 7. Independent technical review

### Work completed
- Identified MicroRTI as a new, relevant independent implementation source to include in a frozen review dossier.
- Revalidated public institutional profiles and contact information for three technical-review candidates:
  - Gabriel A. Wainer — DEVS, real-time and distributed simulation.
  - Hessam S. Sarjoughian — composable heterogeneous systems and simulation frameworks.
  - Hans Vangheluwe — DEVS, Modelica, cyber-physical modelling and model transformation.
- Revalidated that a qualified Kenyan patent-agent register is maintained by KIPI and that KIPI states eligibility/annual-maintenance requirements for registered patent agents.

### What was not done
No reviewer has accepted an engagement, no conflict check has been completed, no written independent review exists, and no patent counsel has supplied a legal opinion. A public profile is evidence of research relevance, not acceptance, availability or independence.

### Exact current conclusion
**Not completed.** Independent review requires a real external reviewer and a written report. The project cannot self-issue an independent review.

## 8. M1 gate table after this pass

| Requirement | Status | New movement | Still required |
|---|---|---|---|
| 1. Authenticated academic searches | BLOCKED | Official export/access guidance rechecked; Zetech MyLOFT route identified | Authenticated sessions, actual exports, result counts, deduplication and screening |
| 2. Foundational DEVS reading | PARTIAL | Full-text access status rechecked for four remaining primary sources | Lawful full text and complete reading ledger |
| 3. Normative/implementation audits | PARTIAL | Substantial new public MicroRTI HLA 4 implementation audit; MAK, OpenRTI and TrickHLA evidence rechecked | Lawful IEEE 2025 full text, more RTI versions, independent reproduction and remaining clause audits |
| 4. Patent investigation | PARTIAL | Claim/family and Japanese distributed-simulation prior art re-examined | Official global family/prosecution search and qualified legal opinion |
| 5. Actual experiments | PARTIAL / INITIAL PASS | Existing two-runtime tests remain passed; MicroRTI provides a concrete new HLA test target | Actual HLA/FMI/distributed experiments and negative cases |
| 6. Benchmarks | PARTIAL | Existing two 30-trial/runtime runs rechecked; MicroRTI's non-comparable load claim recorded | Controlled hardware, native baselines, representative workloads, memory/CPU and independent replication |
| 7. Independent review | NOT DONE | Reviewer qualifications/contact routes revalidated | Accepted independent reviewer and written report |

## 9. Research direction update

The MicroRTI discovery changes the evidence base. HLA 4's save/restore behavior is not merely a standard clause on paper: at least one public implementation describes a detailed federation snapshot architecture, test suite, external client interoperability and explicit limitations.

Therefore:
- Do not claim that a HLA federation checkpoint implementation is missing.
- Do not claim that scheduler state, queued messages, hold queues or snapshot checksums are absent from existing implementations.
- Do not equate MicroRTI's self-authored compliance matrix with formal certification.
- Do not infer cross-RTI snapshot portability from Federate Protocol interoperability.
- The only remaining candidate research question should focus on a measurable gap across different runtime families and state owners (for example, HLA RTI + federate-owned application state + FMI importer/master + FMU state + external inputs), and must be tested against existing native mechanisms and SSP/PROV/WRROC packaging.
- D-012 through D-016 remain unchanged pending a formal review of this new evidence. No new architecture or implementation is authorized.

## 10. Sources inspected in this update

### Academic access and DEVS
- Scopus export guidance: https://www.elsevier.support/scopus/answer/how-do-i-export-documents-from-scopus
- Scopus advanced search guidance: https://service.elsevier.com/app/answers/detail/a_id/11365/supporthub/scopus/~/how-can-i-best-use-the-advanced-search%3F/
- Web of Science results/export guidance: https://webofscience.zendesk.com/hc/en-us/articles/20135124532113-Search-Results
- IEEE Xplore citation export: https://ieeexplore.ieee.org/assets/html/download_citations-v2.html
- ACM Digital Library advanced search guide: https://library-guides.ucl.ac.uk/ACM-Digital-Library/advanced-search
- Zetech University Library: https://www.library.zetech.ac.ke/
- Zeigler 1976 Open Library record: https://openlibrary.org/books/OL5210962M/Theory_of_modelling_and_simulation
- Zeigler 1984 Taylor & Francis record: https://www.tandfonline.com/doi/abs/10.1080/03081078408934871
- Zeigler 1987 SAGE record: https://journals.sagepub.com/doi/10.1177/003754978704900506
- Zeigler, Praehofer and Kim 2000 Elsevier record: https://www.educate.elsevier.com/book/details/9780080519098

### Standards and implementation
- IEEE 1516-2025 official record: https://standards.ieee.org/ieee/1516/6687/
- IEEE 1516.1-2025 official record: https://standards.ieee.org/ieee/1516.1/6688/
- FMI 3.0.2 normative text: https://fmi-standard.org/docs/3.0.2/
- OpenModelica user guide: https://openmodelica.org/doc/OpenModelicaUsersGuide/OpenModelicaUsersGuide-latest.pdf
- MicroRTI public repository: https://github.com/microrti/microrti
- MicroRTI conformance matrix: https://github.com/microrti/microrti/blob/main/docs/COMPLIANCE.md
- MicroRTI engine documentation: https://docs.rs/crate/microrti-engine/latest
- MicroRTI Python client package: https://pypi.org/project/microrti/
- MAK RTI capabilities: https://www.mak.com/mak-one/tools/mak-rti/capabilities
- OpenRTI README: https://github.com/onox/OpenRTI/blob/master/README
- TrickHLA releases: https://github.com/nasa/TrickHLA/releases

### Patent sources and official registers
- US20250068813A1: https://patents.google.com/patent/US20250068813A1/en
- US8296119B2: https://patents.google.com/patent/US8296119B2/en
- WO2020146011A1: https://patents.google.com/patent/WO2020146011A1/en
- JP2015121847A: https://patents.google.com/patent/JP2015121847A/en
- USPTO Patent Public Search: https://www.uspto.gov/patents/search/patent-public-search
- WIPO PATENTSCOPE: https://www.wipo.int/en/web/patentscope/
- EPO European Patent Register: https://www.epo.org/en/searching-for-patents/legal/register
- KIPI Patent Agents Register: https://www.kipi.go.ke/patent-agents

### Independent reviewer profiles
- Gabriel Wainer: https://www.sce.carleton.ca/faculty/wainer/
- Hessam Sarjoughian: https://search.asu.edu/profile/333046
- Hans Vangheluwe: https://www.uantwerpen.be/en/staff/hans-vangheluwe/

## Overall conclusion

This pass produced meaningful additional public-source research, especially a new HLA 4 implementation audit that narrows the candidate novelty claim. It did not and cannot honestly complete requirements that depend on institutional authentication, gated full-text access, official legal registers/professional legal advice, an actual HLA/FMI environment, controlled hardware or external independent reviewers.

**M1 remains open. No SOMNIA product, runtime, language, adapter or prototype was built.**
