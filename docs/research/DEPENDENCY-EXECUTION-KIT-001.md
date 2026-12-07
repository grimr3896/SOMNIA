# SOMNIA — Practical Dependency Execution Kit 001

**Prepared:** 2026-12-07  
**Status:** Execution-ready package prepared; external access, infrastructure provisioning and independent engagement remain pending.  
**Repository:** `grimr3896/SOMNIA`

This document turns the three blocking dependencies into concrete handoffs. It does not claim that external database access, a cloud machine, or independent reviewers have been obtained.

## 1. Academic database access and exports

### What is needed
Run the six frozen queries Q1–Q6 in `DATABASE-SEARCH-EXECUTION-LOG-002.md` separately in:
1. Scopus
2. Web of Science Core Collection
3. IEEE Xplore
4. ACM Digital Library

Do not substitute Google Scholar or public web search for these database runs.

### Export instructions

**Scopus**
- Open Advanced Search and run each query separately.
- Record the exact query after any syntax correction, database date/time, selected content coverage, filters and result count.
- Select all results (in batches if the UI imposes a limit), choose Export, and select CSV.
- Include citation information, bibliographic information, abstracts and keywords, funding details where available, and references where the export UI permits.
- Also export RIS or BibTeX for citation-manager interoperability.
- Scopus export guidance: https://www.elsevier.support/scopus/answer/how-do-i-export-documents-from-scopus

**Web of Science Core Collection**
- Run each TS query separately in the Core Collection (record the edition/indexes selected).
- Record query, search date/time, timespan, document types, language filters and result count.
- Export Full Record and Cited References where the subscription/export interface permits. Use tab-delimited/Excel for extraction and RIS or BibTeX for reference management.
- If the export limit requires batches, preserve the batch boundaries and record ranges.
- Export options: https://webofscience.zendesk.com/hc/en-us/articles/20135124532113-Search-Results

**IEEE Xplore**
- Run the Q1–Q6 equivalents in Command Search. Record the exact UI query and fields.
- Select results and export CSV from the Results tab.
- Also export citations with abstracts in RIS or BibTeX from the Citations tab.
- Preserve each query's own result file and count.
- Export guide: https://library-guides.ucl.ac.uk/IEEE-Xplore/exporting-saving

**ACM Digital Library**
- Run each query using Advanced Search. Map terms to Title, Abstract and Author Keywords; use Full Text only as a separately labelled supplementary pass.
- Record the exact query, selected fields, date range, filters and result count.
- Select all results (batch if needed), choose Export Citations, and export BibTeX and/or EndNote. Keep ACM Ref text if it is the only available export for a result set.
- Export guide: https://library-guides.ucl.ac.uk/ACM-Digital-Library/exporting-and-saving-results

### Required file naming and delivery
Use one file per database/query/export format, for example:
- `scopus_Q1_2026-12-07.csv`
- `wos_Q1_2026-12-07.txt`
- `ieeexplore_Q1_2026-12-07.ris`
- `acmdl_Q1_2026-12-07.bib`

Include a plain-text `SEARCH-METADATA.md` containing the exact query string, date/time and timezone, database/index, filters, total results, export format, batch ranges, and any warnings. Upload the exports here in ChatGPT or provide them as files in the SOMNIA repository. Do not send passwords, session cookies, API keys or institutional login details.

**Minimum useful handoff:** all four database exports for Q1–Q6 plus search metadata. If export limits prevent a complete set, send every batch and its metadata. Do not send only a screenshot or a manually copied list.

### Processing after receipt
The next research pass will:
1. Preserve raw exports unchanged and compute SHA-256 checksums.
2. Normalize RIS/BibTeX/CSV records into one screening table.
3. Deduplicate by DOI, normalized title, author/year and database identifiers; retain all source-database provenance.
4. Produce a deduplication log and PRISMA 2020 flow.
5. Apply predeclared inclusion/exclusion criteria and record full-text access status.
6. Have a second reviewer independently screen a sample or the full set, with disagreements logged.
7. Update the evidence register and bibliography only after record-level verification.

Metadata exports are not full-text access. Full texts must be obtained through lawful institutional/library access or open-access copies.

## 2. Two-runtime checkpoint experiment environment

### Proposed first environment
A reproducible Python container is specified in `experiments/checkpoint-lab/`:
- Python 3.13 slim base image (container image digest must be recorded at actual build time).
- Mesa 3.5.4 — agent-based modelling runtime.
- SerializableSimpy 0.0.3 — discrete-event simulation runtime designed for serializable execution state.
- Pinned direct dependencies and two independent smoke tests.

Why this pair:
- Mesa is an established ABM framework; its documentation explicitly discusses pickling models and warns against lambda-based reporters when pickling.
- SerializableSimpy is a distinct DES engine whose published paper and project documentation explicitly demonstrate serializing and restoring the environment with pickle.
- This is a deliberately modest first experiment, not proof of general cross-runtime checkpoint interoperability. The checkpoint formats remain runtime-specific Python pickle payloads.

### Required experiment
For each runtime independently:
1. Run a deterministic model to a declared checkpoint boundary.
2. Serialize the full supported runtime/model state.
3. Continue the original run to the terminal logical time and record the trace.
4. Restore the checkpoint into a fresh process/container using the same pinned environment.
5. Continue to the same terminal logical time.
6. Compare event/output traces and final state.
7. Repeat with changed code/version and a deliberately missing dependency as negative compatibility tests.
8. Record serialization size, save/load time, continuation time, environment digests, package versions and failures.

A successful round trip within one runtime does **not** demonstrate portability between Mesa and SerializableSimpy, between different package versions, or across operating systems. The benchmark protocol remains the governing evaluation document.

### What is provisioned and what is not
The repository contains the environment recipe, smoke-test scripts and a GitHub Actions workflow at `.github/workflows/checkpoint-lab.yml` intended to build and run the container on an ephemeral Ubuntu runner. The workflow file is committed, but GitHub currently reports zero workflow runs for the repository; no CI execution has been observed. The interactive execution host has no Docker or Podman executable, and the earlier package installation attempt failed because package-index DNS/network access was unavailable. Therefore the container has **not** been built, the packages have **not** been installed here, and no checkpoint experiment has been run. The CI workflow must first be observed running successfully, or a Docker-capable Linux host with PyPI access must be supplied.

### Security
Python pickle can execute code during deserialization. Only restore payloads generated by the trusted test run; never unpickle user-supplied or otherwise untrusted artifacts. Checksums detect accidental alteration but do not make pickle safe.

## 3. Independent research and legal review

### Technical reviewers — first-contact shortlist
These are research-fit candidates, not confirmed reviewers or endorsements. Availability, conflicts, fee expectations and willingness to review are unknown.

1. **Prof. Gabriel A. Wainer — Carleton University, Canada.** Strong fit for DEVS, discrete-event modelling, real-time and parallel/distributed simulation. Public university contact: Gabriel.Wainer@sce.carleton.ca. Faculty profile: https://www.sce.carleton.ca/faculty/wainer/
2. **Prof. Hessam S. Sarjoughian — Arizona State University, USA.** Strong fit for composable heterogeneous models, DEVS, hybrid simulation and simulation frameworks. Public university profile/contact: https://search.asu.edu/profile/333046
3. **Prof. Hans Vangheluwe — University of Antwerp, Belgium.** Strong fit for DEVS, Modelica, cyber-physical modelling, model transformation and modelling-language engineering. University research profile: https://www.uantwerpen.be/en/staff/hans-vangheluwe/research/

Suggested review format: paid or formally agreed independent review of the current M1 evidence pack, not a request to endorse SOMNIA. Ask reviewers to identify prior art, false novelty claims, missing standards, flaws in the proposed experiment and whether the narrow conformance hypothesis is worth pursuing. Request a short written report with citations and a conflict-of-interest statement.

### Patent counsel / patent-agent first-contact shortlist
These are leads for due diligence, not a legal recommendation. Verify current registration, professional standing, relevant technical-patent experience, jurisdictional coverage, conflicts and engagement terms before sharing confidential information.

1. **Fred Otswong’o & IP Associates (FOIPA), Nairobi.** ARIPO's public IP-agent directory lists the practice; the firm's own profile describes patent drafting and IP audit services and representation in Kenya/ARIPO/PCT-related work. Contact published by the firm: +254 722 874 069; info@foipal.com. Website: https://foipa.co.ke/about-us/who-are-we.html
2. **Muthoni Advocates, Nairobi.** The firm's website lists patent searches, filing and prosecution among its services. Contact published by the firm: +254 722 785 709; ctheuri@muthonilaw.com. Website: https://www.muthonilaw.com/
3. **Gikera & Vadgama Advocates, Nairobi.** Listed in ARIPO's public IP-agent directory. Contact shown there: info@gvalawfirm.com; +254 20 3740262/3. Firm website: https://www.gvalawfirm.com/

ARIPO public agent directory: https://www.aripo.org/public/ip-agents

### Required legal scope
Ask counsel to provide a written, claims-aware preliminary opinion covering:
- Patentability and novelty/inventive-step issues, separately from freedom-to-operate.
- Claim charts against the closest cited patents and patent families already identified in `PATENT-LANDSCAPE-SCREEN-002.md`.
- Family members, priority chains, legal status, prosecution histories, continuations/divisionals and relevant CPC/IPC classes.
- Search strategy and databases/jurisdictions actually searched (at minimum Kenya, ARIPO, PCT/WIPO, EPO and USPTO; expand to Japan/China where the claim scope justifies it).
- Whether the current public disclosures create any filing-timing or prior-disclosure concern.
- Ownership/inventorship, open-source licensing, publication strategy and confidentiality.
- Explicit limitations, assumptions, costs and recommended next legal steps.

Do not ask counsel to certify novelty based on the current desk search. Ask for a scoped engagement proposal first. A formal patentability opinion and FTO opinion are different deliverables.

## 4. Outreach sequence

1. Send the academic-access export request to the relevant institutional librarian/research office or a collaborator with database access.
2. Contact the technical reviewers individually with the same bounded review brief and ask whether they are available, whether they have conflicts, and what fee/timeline they require.
3. Contact patent counsel separately with a non-confidential one-page project summary and request a conflict check and scoped fee proposal.
4. Share the full research pack only after conflict/confidentiality arrangements are agreed.
5. Record all responses and reviewer identities/credentials in the project evidence log. An invitation is not a review; a quotation is not an engagement; an engagement is not a legal opinion.

## 5. Gate status

| Dependency | Prepared in this repository | Still required before it counts as complete |
|---|---|---|
| Academic access | Frozen query set, export instructions, metadata requirements | Authenticated database runs and complete raw exports |
| Experiment environment | Pinned container recipe and runtime-specific smoke tests | Docker-capable host/CI, successful build, actual tests and benchmark logs |
| Independent review | Candidate shortlist, review scope and outreach brief | Accepted engagement, completed written independent review |
| Patent counsel | Candidate firms and claims-aware legal scope | Conflict check, qualified counsel engagement and written opinion |

**M1 remains open.** No authenticated database search, pre-provisioned remote machine, actual two-runtime experiment, independent technical review or legal opinion is claimed.
