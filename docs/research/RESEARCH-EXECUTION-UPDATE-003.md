# SOMNIA — Research Execution Update 003

**Date:** 2026-12-07  
**Status:** Partial execution progress; M1 remains open.  
**Scope:** User-requested outstanding requirements 1–7. No SOMNIA product, runtime, language, or adapter has been built.

## Executive result

A material change occurred in requirement 5: the existing two-runtime experiment harness has now successfully executed in GitHub Actions. Mesa 3.5.4 and SerializableSimpy 0.0.3 each passed a runtime-specific checkpoint/restore continuation test against an uninterrupted baseline. This is the first observed experimental result in the repository.

This does **not** demonstrate cross-runtime checkpoint interchange, distributed consistent-cut restoration, cross-version portability, cross-platform portability, scientific reproducibility, or a SOMNIA contribution. It is a single smoke-test run, not a benchmark.

The other requirements remain partially or wholly blocked by access or human-participant dependencies. Public-source research was extended, but authenticated bibliographic searches, professional legal review, and independent expert review cannot honestly be self-certified.

## 1. Authenticated academic database searches

### Work performed in this update
- Checked the connected browser context for existing authenticated institutional sessions. Browser access returned: “Browser access requires the originating browser context.” No logged-in Scopus, Web of Science, IEEE Xplore, or ACM DL session was available.
- Rechecked official/vendor help pages for Scopus advanced search/export and Web of Science Core Collection field tags.
- Located current IEEE Xplore and ACM Digital Library export instructions through university library guides.
- Frozen query blocks and required export metadata remain in `DATABASE-SEARCH-EXECUTION-LOG-002.md` and `DEPENDENCY-EXECUTION-KIT-001.md`.

### Status
**Not completed.** No authenticated query was run, no database-specific result counts or export files were produced, and no deduplication or PRISMA screening was performed. Public web search is not a substitute for these licensed database searches.

### Sources checked
- Scopus advanced search guidance: https://www.elsevier.support/scopus/answer/how-can-i-best-use-the-advanced-search
- Scopus export guidance: https://www.elsevier.support/scopus/answer/how-do-i-export-documents-from-scopus
- Web of Science Core Collection field tags: https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags
- IEEE Xplore results/export help: https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-results-page
- IEEE Xplore export guide: https://library-guides.ucl.ac.uk/IEEE-Xplore/exporting-saving
- ACM DL export guide: https://library-guides.ucl.ac.uk/ACM-Digital-Library/exporting-and-saving-results

## 2. Foundational DEVS literature

### Additional source discovery
- Located an accessible indexed PDF copy of Zeigler, Praehofer and Kim (2000), *Theory of Modeling and Simulation*, second edition. Its full table of contents is extractable and identifies the primary DEVS, coupled-system, simulator, multiformalism, stochastic, dynamic-structure, and parallel/distributed simulation chapters (especially Chapters 4, 6–11, 15 and 17).
- The PDF text extraction available in this environment exposed bibliographic/front matter and contents, not the full chapter text. It therefore does **not** count as a full reading.
- Reconfirmed Zeigler (1984), “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames,” DOI 10.1080/03081078408934871; publisher full text remains access-controlled.
- Reconfirmed Zeigler (1987), “Hierarchical, modular discrete-event modelling in an object-oriented environment,” DOI 10.1177/003754978704900506; publisher full text remains access-controlled.
- The 1976 book still lacks an accessible lawful full text in the current environment.

### Status
The full-text readings of Kim & Zeigler (1987 WSC), Concepcion & Zeigler (1988), and Chow (1996) remain valid. The 2000 book has been located but not fully read. The 1976 book, 1984 article and 1987 Simulation article remain unread in full. Citation chaining is still partial, not closed.

### Source
- 2000 second-edition book PDF discovery: https://static.aminer.org/pdf/PDF/000/003/706/theory_of_modeling_and_simulation.pdf
- 2000 publisher contents record: https://www.educate.elsevier.com/book/details/9780080519098
- 1984 article: https://doi.org/10.1080/03081078408934871
- 1987 article: https://doi.org/10.1177/003754978704900506

## 3. Standards audits

### Additional normative checks
- Rechecked IEEE SA's current public status records: IEEE 1516-2025 is active and supersedes 1516-2010; IEEE 1516.1-2025 is active and supersedes 1516.1-2010. The 2025 texts are subscription/purchase gated, so a full clause-by-clause normative audit cannot be claimed.
- Re-examined the official FMI 3.0.2 text for `fmi3GetFMUState`, `fmi3SetFMUState`, `fmi3FreeFMUState`, and serialization/deserialization. The FMU capability flags `canGetAndSetFMUState` and `canSerializeFMUState` are explicit prerequisites; serialization is conditional, not universal.
- Rechecked WRROC 0.6 Process Run Crate and Workflow Run Crate requirements. These require a declared profile conformance reference and describe tools/actions/provenance; they do not define simulation checkpoint byte semantics, global scheduler cuts, or restore correctness.
- Rechecked CWLProv's authoritative repository statement: it is an informal provenance profile with BagIt, Research Object and PROV components; it does not itself certify checkpoint semantics.

### Status
**Partially completed.** The accessible public text is audited to the extent recorded in prior addenda. Full IEEE 1516-2025/1516.1-2025 normative text and additional version-specific RTI implementation audits remain blocked. SSP and workflow provenance audits are substantial but not exhaustive.

### Sources
- IEEE 1516-2025: https://standards.ieee.org/ieee/1516/6687/
- IEEE 1516.1-2025: https://standards.ieee.org/ieee/1516.1/6688/
- FMI 3.0.2: https://fmi-standard.org/docs/3.0.2/
- WRROC Process Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/0.6/process_run_crate/
- WRROC Workflow Run Crate 0.6: https://www.researchobject.org/workflow-run-crate/profiles/0.6/workflow_run_crate/
- CWLProv: https://github.com/common-workflow-language/cwlprov

## 4. Patent investigation

### Additional public claim/family review
- US8296119B2, “Saving and restarting discrete event simulations”: claim 1 addresses checkpointing process/application-thread state and saving it for later restart. The record identifies US application 11/935,308 and a stated 2007-11-05 priority date.
- US8397220B1 / US8856756B2, “Simulation control techniques”: family records connect the related US filings; the disclosure addresses SystemC simulation checkpoint/restore with peer processes and user-code modules.
- JP2015121847A, “Distributed Simulation System”: public abstract describes restoring federate and RTI using checkpoint-time storage data and periodic simulation logs. Japanese original-language claim and prosecution review remains necessary.
- WO2020146011A1, “Software checkpoint-restoration between distinctly compiled executables”: claim 1 expressly addresses restart using a second distinctly compiled executable; the public family page lists US11429379B2, EP3891613B1 and CN113454606B. Google Patents' family/legal status fields are discovery aids, not official legal conclusions.
- US20250068813A1, “Co-simulation supporting save and restart of diverse simulators”: claim 1 expressly covers coordinated restart of cycle-based and event-based simulators from their respective native checkpoint/snapshot via communicator processes and IPC. The current public family record lists one US application only.
- US8276127B2, “Devices, methods and computer program products for reverse execution of a simulation”: claims address restoring prior checkpoints and replaying recorded events for reverse execution.

### Status
**Expanded targeted screen, not an exhaustive international search.** No official-register family reconciliation, CPC/IPC search, complete prosecution-history review, validity opinion, patentability opinion or freedom-to-operate opinion was performed. Qualified patent counsel has not been engaged.

### Sources
- https://patents.google.com/patent/US8296119B2/en
- https://patents.google.com/patent/US8397220B1/en
- https://patents.google.com/patent/US8856756B2/en
- https://patents.google.com/patent/JP2015121847A/en
- https://patents.google.com/patent/WO2020146011A1/en
- https://patents.google.com/patent/US20250068813A1/en
- https://patents.google.com/patent/US8276127B2/en
- WIPO PATENTSCOPE: https://www.wipo.int/en/web/patentscope
- EPO Espacenet: https://www.epo.org/en/searching-for-patents/technical/espacenet

## 5. Actual two-runtime checkpoint/restore experiment

### Observed execution
GitHub Actions workflow run:
- Run ID: `47944346680`
- Workflow: `Checkpoint lab smoke tests`
- Job: `checkpoint-lab`
- Trigger commit: `6b43d0dca201f934f12bf9d06112eccfaa5666dd`
- Result: **completed / success**
- Runner: Ubuntu 26.04.1 LTS, x86_64
- Python: 3.13.18
- Docker Engine: 29.4.2
- Mesa: 3.5.4
- SerializableSimpy: 0.0.3
- Resolved dependencies included NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, python-dateutil 4.0.0, tqdm 4.70.1 and tzdata 2026.6.

Observed test output:
- `PASS Mesa: checkpoint/restore continuation matches uninterrupted run`
- `PASS SerializableSimpy: checkpoint/restore continuation matches uninterrupted run`
- `Both runtime-specific smoke tests passed.`

### What was actually tested
- Mesa: a deterministic 20-step baseline was compared with a 7-step checkpoint, pickle round-trip, then 13-step continuation. The final agent counter and model-owned PRNG state matched.
- SerializableSimpy: a clock process was run to time 20 as baseline; a separate run was checkpointed at time 7, serialized/restored, then continued to time 20. The recorded tick trace matched.

### Interpretation and limitations
This is a real, observed two-runtime experiment, but each runtime was tested independently using its own Python object serialization. It does not test transfer of a Mesa checkpoint into SerializableSimpy or vice versa. It does not test cross-version, cross-platform, distributed, FMI/HLA, external-I/O, or scheduler-wide heterogeneous restoration. It does not establish a general SOMNIA checkpoint format.

The run was a single smoke-test pass, not a benchmark. It contains no 30-run latency distribution, checkpoint-size comparison, memory overhead, throughput, CPU profile, or comparison with simulator-native alternatives. No benchmark claim should be made from this run.

Security: Python pickle can execute code during deserialization. The test payloads were created and restored inside the trusted test job; never load untrusted checkpoint files.

### Source of experimental evidence
- Workflow run: https://github.com/grimr3896/SOMNIA/actions/runs/47944346680
- Workflow file: https://github.com/grimr3896/SOMNIA/blob/main/.github/workflows/checkpoint-lab.yml
- Test harness: https://github.com/grimr3896/SOMNIA/blob/main/experiments/checkpoint-lab/checkpoint_smoke.py

## 6. Benchmarks

**Not completed.** The successful smoke test establishes functional continuation equality for two narrowly defined test cases. It does not measure performance. The benchmark protocol in `BENCHMARK-PROTOCOL-001.md` remains the governing protocol. A valid benchmark still requires defined baseline implementations, repeated trials, checkpoint/restore timings, payload sizes, memory and runtime overhead, controlled environments, confidence intervals or robust dispersion statistics, and archived raw measurements.

No new benchmark code or product implementation was created in this update.

## 7. Independent technical review and qualified legal review

**Not completed.** No external researcher or patent counsel was contacted or engaged in this update. No reviewer has supplied a written assessment. No attorney or registered patent agent has issued a legal opinion. Candidate contacts and the scope of review remain in `INDEPENDENT-EXPERT-AND-LEGAL-REVIEW-PROTOCOL-001.md` and `DEPENDENCY-EXECUTION-KIT-001.md`.

A reviewer invitation is not an independent review; an initial counsel inquiry is not a legal opinion. Fee-bearing engagement, conflicts checks and confidential disclosure require explicit user authorization and agreed terms.

## Overall gate assessment

| Requirement | Status after this update |
|---|---|
| 1. Authenticated database searches | Blocked — no institutional login/session or exports |
| 2. Foundational DEVS literature | Partial — three core papers full-read; major primary sources remain unread; 2000 full PDF located but not read |
| 3. Standards audits | Partial — accessible normative text reviewed; full 2025 IEEE text and additional implementation audits remain |
| 4. Patent investigation | Partial — targeted international/public screen expanded; exhaustive official family and counsel review absent |
| 5. Actual experiments | Initial pass — Mesa and SerializableSimpy runtime-specific restore tests passed once |
| 6. Benchmarks | Not done — no measured comparative benchmark |
| 7. Independent review | Not done — no external written assessment or legal opinion |

**Conclusion:** This update moves requirement 5 from “prepared only” to “initial experiment passed.” It does not close M1. No product, new runtime, language, adapter, or SOMNIA implementation was built.
