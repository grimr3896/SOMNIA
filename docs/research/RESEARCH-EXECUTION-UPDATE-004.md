# Research Execution Update 004 — Access Routes and Expanded Checkpoint Benchmark

**Date:** 2026-12-07  
**Scope:** Follow-up to the seven outstanding M1 requirements. This update records new lawful access routes, a repeated benchmark harness, and the remaining external dependencies. It does not claim those dependencies are complete.

## Executive result

The outstanding work cannot honestly be marked complete yet. Several dependencies require an authenticated institutional account, licensed standards, lawful full-text delivery, a qualified professional, or independent researchers. Those cannot be substituted with public abstracts, guesses, or an assistant-written opinion.

Two useful advances were made:

1. A concrete lawful institutional access route has been identified through Zetech University's published library e-resource catalogue and MyLOFT service. The catalogue lists IEEE, Wiley Online Library, Taylor & Francis, and SAGE resources. This is potentially useful for IEEE Xplore and the two remaining DEVS journal articles, but the user's current eligibility and exact title/backfile entitlements have not been verified.
2. A 30-trial-per-runtime comparative microbenchmark harness has been added to the checkpoint lab, and the GitHub Actions workflow has been extended to run it and upload raw CSV data. No execution result for this new benchmark is verified yet.

No SOMNIA product, language, runtime, adapter, or general implementation was built.

## 1. Authenticated academic database searches

### Newly identified lawful access route

Zetech University's library currently publishes an e-resource catalogue that lists subscribed resources including IEEE, Wiley Online Library, Taylor & Francis, and SAGE Journals. Its library describes MyLOFT as the route for authenticated off-campus access. The published catalogue says these subscriptions are for Zetech students, faculty and researchers.

- Library e-resources: https://www.library.zetech.ac.ke/e-resources/
- Library/MyLOFT access page: https://library.zetech.ac.ke/
- Older database catalogue: https://library.zetech.ac.ke/index.php/databases-catalogue

This is a promising route if the user's Zetech affiliation remains active. It does not prove that Scopus, Web of Science, or ACM Digital Library are subscribed. The public catalogue lists IEEE, but the exact IEEE Xplore entitlement and export allowance must be checked after sign-in. The library should be asked whether Scopus, Web of Science and ACM DL are available through another consortium or partner subscription.

### Status

Still not completed:
- No authenticated session was opened.
- No search was run inside Scopus, Web of Science, IEEE Xplore or ACM DL.
- No official result counts, RIS/BibTeX/CSV exports, deduplication, or PRISMA screening exist.

The authenticated Gmail connector also required account approval/login, which was declined in this session. No credentials were requested or handled. The connected browser did not expose an authenticated institutional session.

### Required evidence to close

For each platform: exact frozen query, search date/time, database/collection, all filters, result count, export format and batch ranges, raw export file, and a checksum. Only after those exports exist can the deduplication and screening flow be performed and documented.

## 2. Lawful access to remaining foundational DEVS texts

### New access mapping

- Zeigler (1984), “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames,” is published by Taylor & Francis. Zetech's public catalogue lists Taylor & Francis resources. The publisher page remains access-controlled in public view. The article's presence in the institution's licensed backfile must be confirmed after MyLOFT sign-in.
- Zeigler (1987), “Hierarchical, modular discrete-event modelling in an object-oriented environment,” is published by SAGE. Zetech's catalogue lists SAGE Journals. The publisher page remains restricted in public view. Exact journal/backfile entitlement must be checked.
- Zeigler (1976), *Theory of Modelling and Simulation*, has a Google Books bibliographic/limited-preview record and an Open Library catalogue record with nearby-library discovery. Neither is evidence of lawful full-text access. The likely lawful route is a physical library copy, interlibrary loan, or licensed library digitization where permitted.
- Zeigler, Praehofer and Kim (2000), second edition, should be checked in the Zetech catalogue and ProQuest Ebook Central entitlement; no title-level subscription match has yet been confirmed.

Sources:
- 1984 publisher record: https://www.tandfonline.com/doi/abs/10.1080/03081078408934871
- 1987 publisher record: https://journals.sagepub.com/doi/10.1177/003754978704900506
- 1976 Open Library catalogue: https://openlibrary.org/books/OL5210962M/Theory_of_modelling_and_simulation
- 1976 Google Books record: https://books.google.com/books?printsec=frontcover&vid=ISBN0471981524

### Status

No remaining source is counted as fully read. The full-text readings of Kim & Zeigler (1987 WSC), Concepcion & Zeigler (1988), and Chow (1996) remain the only complete primary-source readings in this sequence. Lawful access route identified; access and reading still outstanding.

## 3. Full normative standards and implementation audits

The IEEE SA records confirm IEEE 1516-2025 and IEEE 1516.1-2025 are active, supersede their 2010 editions, and offer purchase/subscription access. The public records provide summaries and status, not the full normative clauses. The 2025 texts must be obtained through a library subscription or licensed purchase before a complete clause-by-clause audit can be done.

- IEEE 1516-2025: https://standards.ieee.org/ieee/1516/6687/
- IEEE 1516.1-2025: https://standards.ieee.org/ieee/1516.1/6688/

The Zetech catalogue's IEEE subscription may provide IEEE Xplore articles, but must not be assumed to include standards products. Ask the library specifically about IEEE Standards access and the two exact standard numbers.

Other audits remain partial where vendor manuals, licensed normative text, or source-level implementation access are required. No audit should be labelled complete based only on abstracts, product pages, or standards summaries.

## 4. Exhaustive patent-family investigation and qualified legal opinion

### New verification of Kenyan patent-agent status

KIPI publishes a register of patent agents and states that the register records persons admitted to practice before the Institute. Its linked 2024 register lists Fredrick Omukubi Otswong'o / Fred Otswong'o & Intellectual Property Associates (FOIPA) as **Active** (agent code 311). This is stronger qualification evidence than a general firm website or an ARIPO directory listing, but the current status should still be reconfirmed directly with KIPI before engagement.

- KIPI patent-agent register and admission criteria: https://www.kipi.go.ke/patent-agents
- KIPI linked 2024 register PDF: https://www.kipi.go.ke/sites/default/files/2025-09/PATENT%20AGENT%202024%20EXCEL....3.pdf

KIPI says admission requires Kenyan residence/citizenship and either a practising Kenyan advocate or a science/technical degree holder conversant with industrial property matters. The KIPI register is the appropriate first verification source.

### Status

Still not completed:
- No exhaustive CPC/IPC landscape or multi-jurisdictional family search.
- No reconciliation against official national/regional patent registers.
- No full prosecution histories, claim charts, priority analysis, ownership/assignment analysis, lapse/renewal verification, or legal-status opinion.
- No novelty, validity, infringement, or freedom-to-operate opinion.
- No qualified counsel has been engaged and no written legal opinion exists.

A public patent screen is not a substitute for legal advice. The legal task requires a scoped engagement with a verified active patent agent/qualified patent attorney and a written opinion that states jurisdictions, claims, search date, assumptions, and limitations.

## 5. More extensive checkpoint experiments

The prior successful CI run 47944346680 remains valid evidence that Mesa 3.5.4 and SerializableSimpy 0.0.3 each passed one runtime-specific checkpoint/restore continuation smoke test.

A new research-only benchmark harness has now been committed:

- `experiments/checkpoint-lab/checkpoint_benchmark.py`
- Five warm-ups and at least 30 measured trials per runtime.
- Each trial compares uninterrupted execution with the runtime-native checkpoint/restore path.
- Every measured checkpoint continuation must equal the baseline result.
- Raw CSV records baseline time, complete checkpoint-path time, calculated time overhead, checkpoint byte size, and result-match status.
- CI workflow now invokes the benchmark and uploads the raw CSV artifact.

This remains a microbenchmark of two runtime-native pickle paths, not a universal checkpoint benchmark. It does not test cross-runtime payload interchange, HLA/FMI coordination, distributed consistent cuts, cross-version/platform restoration, external side effects, peak memory, or scientific-model validity. Shared hosted runners are noisy and exploratory; independent controlled hardware is required for publication-grade results.

### Execution status

**Harness committed; new repeated benchmark run not yet verified.** The GitHub Actions connector returned no run associated with the latest workflow commit at the time of this update. No benchmark numbers are reported. The first smoke-test pass is not misrepresented as a repeated benchmark.

## 6. Repeated, measured comparative benchmarks

The harness now provides a first reproducible measurement mechanism, but the requirement remains open until:
- CI completes successfully and the raw CSV artifact is retrieved.
- All 30 trials per runtime are valid and result-equivalent.
- Medians, IQRs and suitable confidence intervals are calculated from raw data.
- At least one simulator-native checkpoint baseline and a non-checkpoint execution baseline are compared under matched workloads.
- Environment identity, image digest, CPU architecture, package hashes, and runner variance are recorded.
- Additional controlled runs on stable hardware are performed before making performance claims.

The current benchmark only compares uninterrupted execution with the complete runtime-native checkpoint path. It is an initial comparative microbenchmark, not a broad baseline survey or final benchmark result.

## 7. Written independent technical review

No independent reviewer has yet supplied a written assessment. No reviewer invitation was sent in this session. A written review requires an actual qualified researcher to accept the scope, examine the evidence, disclose conflicts, and provide a signed or attributable assessment. It cannot be generated by the project team and labelled independent.

No external email was sent. The user must explicitly authorize the selected recipients and the exact scope of material to disclose before outreach. No fee, appointment, or engagement is approved.

## Current status against the seven requirements

| Requirement | Status |
|---|---|
| 1. Authenticated database exports | Access route identified; searches and exports still blocked pending active institutional login and confirmation of subscriptions. |
| 2. Remaining foundational DEVS texts | Lawful institutional access routes identified for 1984 and 1987 articles; full access and reading outstanding. 1976 book still requires physical/ILL or licensed access. |
| 3. Full normative/implementation audits | Partial; licensed IEEE 2025 text and version-specific implementation evidence remain outstanding. |
| 4. Exhaustive patent investigation/legal opinion | Partial public screen; KIPI register verifies one active candidate agent; exhaustive search and legal opinion outstanding. |
| 5. More extensive experiments | Initial two-runtime smoke test passed once; expanded 30-trial benchmark harness committed; execution and broader test matrix outstanding. |
| 6. Repeated comparative benchmarks | Harness prepared; no new measurements verified. |
| 7. Independent written review | Not done; no external reviewer contacted or engaged. |

## What is needed to proceed without compromising the evidence

1. If the user's Zetech affiliation is still active, sign in to MyLOFT through the official library portal and provide the lawful exported database files or open the authenticated browser session. Do not share passwords, cookies, or MFA codes.
2. Ask Zetech Library to confirm access to Scopus, Web of Science, ACM DL, IEEE Xplore, and IEEE Standards (1516-2025 and 1516.1-2025), plus title-level access to the 1984 Taylor & Francis and 1987 SAGE articles.
3. Obtain the 1976 book through the library catalogue, physical collection, or interlibrary loan.
4. Authorize the specific no-cost first-contact emails to the shortlisted researcher and the KIPI-registered patent-agent candidate. No paid engagement or confidential disclosure should occur without separate approval.
5. Trigger and verify the new GitHub Actions benchmark run, retrieve the CSV artifact, and repeat on controlled hardware.

**Integrity statement:** M1 remains open. No new novelty claim, legal conclusion, independent review, authenticated database result, full-text reading, or benchmark measurement is asserted by this update.


## Post-run addendum — repeated benchmark completed

**This addendum supersedes the benchmark execution status above.** GitHub Actions run 47954697269 completed successfully on source commit 675a15887b937ee4cc1f4a9957f23a1af9dffbc4. The job built the Docker image, reran both smoke tests, executed 30 measured trials per runtime after five warm-ups, and uploaded the raw CSV artifact.

Observed results:
- Mesa 3.5.4: baseline median 14.9924 ms; complete checkpoint-path median 15.4774 ms; median paired added time 0.4710 ms (3.15%); median payload 8,861 bytes. All 30 results matched.
- SerializableSimpy 0.0.3: baseline median 1.5005 ms; complete checkpoint-path median 1.6275 ms; median paired added time 0.1223 ms (8.13%); median payload 2,157 bytes. All 30 results matched.

The 95% percentile-bootstrap intervals, IQRs, full environment, raw artifact ID and checksums are recorded in docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md. The artifact contains 60 raw trial rows; all have result_match=True.

This upgrades requirement 6 from “no measurements” to **initial repeated microbenchmark completed**. It remains partial: this is one CI runner, two fixed small workloads, runtime-native pickle paths, and a single environment execution. It is not a controlled multi-host benchmark, not a full native-checkpoint baseline survey, and not evidence for cross-runtime/distributed portability. More extensive experiments and benchmarks remain outstanding.

Workflow run: https://github.com/grimr3896/SOMNIA/actions/runs/47954697269
Raw artifact: https://github.com/grimr3896/SOMNIA/actions/runs/47954697269/artifacts/16120072242
Results document: https://github.com/grimr3896/SOMNIA/blob/main/docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md

**Updated gate:** Requirement 5 has an initial successful two-runtime test plus 30-trial continuation-equality runs for each runtime. Requirement 6 has its first repeated comparative microbenchmark, but remains partial pending independent controlled replication and broader baselines.


## Second experimental execution — multi-checkpoint and branch-isolation matrix passed

A second CI run, 47955110827, completed successfully on commit 9feee8f69139075f9c952b35c281c6edf8d1863f. It reran the two smoke tests, executed the newly added checkpoint matrix, and repeated the 30-trial benchmark.

The six matrix cases passed: Mesa at checkpoint steps 500, 1,000 and 1,500; SerializableSimpy at simulation times 500, 1,000 and 1,500. Each test restored two sibling copies, mutated one, verified the parent and other sibling were unaffected, re-serialized the unaffected branch, resumed it, and matched the uninterrupted baseline.

The second 30-trial benchmark also passed all 60 result comparisons:
- Mesa: baseline median 8.1378 ms; checkpoint-path median 8.4656 ms; paired added-time median 0.3328 ms (4.11%); payload 8,861 bytes.
- SerializableSimpy: baseline median 0.8237 ms; checkpoint-path median 0.8924 ms; paired added-time median 0.0678 ms (8.19%); payload 2,157 bytes.

Absolute times differed materially between hosted-runner executions, demonstrating runner-instance variation. Relative overhead was more stable but still exploratory. Full statistics, second artifact checksums and limitations are in docs/research/CHECKPOINT-BENCHMARK-RESULTS-001.md.

This upgrades requirement 5 to **initial multi-checkpoint and branch-isolation experiment matrix passed on two runtimes** and requirement 6 to **two successful 30-trial hosted-runner benchmark executions**. Both remain partial: no cross-runtime/cross-version/distributed restore, FMI/HLA integration, external side effects, controlled hardware, broad simulator-native baselines, or independent scientific-model workloads have been tested.

- Workflow: https://github.com/grimr3896/SOMNIA/actions/runs/47955110827
- Raw artifact: https://github.com/grimr3896/SOMNIA/actions/runs/47955110827/artifacts/16121376105
