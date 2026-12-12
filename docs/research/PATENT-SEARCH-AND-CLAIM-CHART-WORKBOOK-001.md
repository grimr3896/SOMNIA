# Patent Search and Claim Chart Workbook 001

**Date:** 2026-12-12  
**Status:** Internal research worksheet; not legal advice, patentability opinion or freedom-to-operate opinion.

## 1. Purpose and limitations

This workbook structures further patent prior-art work around the narrow candidate conformance hypothesis. The existing public patent screen is discovery evidence only. It is not exhaustive and does not establish family membership, current legal status, claim scope, ownership or infringement.

All legal interpretations must be made by appropriately qualified counsel for relevant jurisdictions.

## 2. Search coverage log

| Search ID | Database/register | Jurisdiction | Query / CPC / IPC | Search date | Filters | Result count | Export/archive ID | Searcher | Notes |
|---|---|---|---|---|---|---:|---|---|---|
| PAT-Q-001 | USPTO Patent Public Search | US | To be executed | — | — | — | — | — | Not yet executed in authenticated search session |
| PAT-Q-002 | WIPO PATENTSCOPE | International/PCT | To be executed | — | — | — | — | — | — |
| PAT-Q-003 | EPO Espacenet | EP/international | To be executed | — | — | — | — | — | — |
| PAT-Q-004 | Google Patents | Multi-jurisdiction | Seed patents and citation expansion | Historical public screen | — | — | Existing evidence register | — | Discovery only; not official register verification |
| PAT-Q-005 | KIPI register | Kenya | Patent-agent status / national register checks | Historical check recorded | — | — | Existing KIPI source | — | Current agent status must be reconfirmed |

## 3. Search concept families

Search and expand synonyms separately; do not rely on one broad query.

### A. Simulation state capture and restart
- simulation checkpoint; save state; restore state; restart simulation; reverse execution;
- discrete-event simulation save/restart;
- co-simulation checkpoint; FMU state serialization;
- simulator federation save/restore;
- heterogeneous simulator checkpoint;
- state migration between executable builds.

### B. Distributed/federated state
- distributed consistent snapshot; global snapshot; in-flight message state;
- federation save; federation restore; RTI checkpoint;
- distributed rollback; optimistic rollback; Time Warp;
- federate state compatibility; FOM version compatibility.

### C. Compatibility and conformance
- checkpoint compatibility validation;
- checkpoint schema/version migration;
- runtime capability declaration;
- checkpoint completeness validation;
- restore precondition validation;
- conformance test for simulation state.

### D. Experiment lineage and provenance
- simulation branch lineage; experiment fork; scenario branch;
- checkpoint provenance; run artifact; execution lineage;
- workflow provenance with restart state;
- reproducible simulation experiment package.

### E. Classification expansion
Search CPC/IPC classes associated with simulation, data processing, fault recovery, distributed systems, workflow orchestration and model-based engineering. Record exact classification title and why relevant. Do not assign codes from memory; retrieve them from official classification tools or counsel's search report.

## 4. Patent-family verification worksheet

| Family ID | Earliest priority | PCT/publication | National members | Inventors | Applicants/assignees | Continuations/divisionals | Legal status checked where | Last verified date |
|---|---|---|---|---|---|---|---|---|
| FAMILY-TBD-001 | — | — | — | — | — | — | — | — |

Rules:
- Do not equate a search-engine family with an official legal family determination.
- Verify priority chain and national-stage entries.
- Check assignments and ownership changes in official registers.
- Record expired, lapsed, pending, granted, opposed, revoked or unknown status separately.
- Record each jurisdiction; one national grant does not establish global coverage.

## 5. Claim chart worksheet

| SOMNIA candidate feature | Patent publication / grant | Claim number | Exact claim element (paraphrase) | Relevant description/figure | Priority date | Jurisdiction/status | Feature mapping | Counsel question |
|---|---|---|---|---|---|---|---|---|
| Checkpoint completeness declaration | — | — | — | — | — | — | — | Does claim cover this element or only narrower implementation? |
| Coordinated checkpoint boundary | — | — | — | — | — | — | — | Is claim directed to global consistency or merely local save/restart? |
| Runtime compatibility declaration | — | — | — | — | — | — | — | Which compatibility dimensions are actually claimed? |
| Restore outcome validation | — | — | — | — | — | — | — | Is validation an independent claim element? |
| Branch lineage/provenance | — | — | — | — | — | — | — | Is lineage claimed or only recorded as metadata? |
| Standards-based adapter/conformance layer | — | — | — | — | — | — | — | Are standard APIs/metadata recited in claims? |

Do not write “infringes” or “does not infringe” in this worksheet. Use neutral mapping language and reserve legal conclusions for counsel.

## 6. Patent prior-art seed set already recorded

The repository's earlier public screen includes:
- US8296119B2 — saving and restarting discrete-event simulations.
- US8397220B1 / US8856756B2 — simulation control techniques.
- JP2015121847A — distributed simulation system.
- WO2020146011A1 — software checkpoint-restoration between distinctly compiled executables.
- US20250068813A1 — co-simulation supporting save and restart of diverse simulators.
- US8276127B2 — reverse execution of a simulation.
- Additional family members were identified in the prior screen; verify exact family membership and legal status in official registers.

This list is a search seed, not a complete landscape. Consult PATENT-LANDSCAPE-SCREEN-002.md and the evidence register for exact historical scope and source details.

## 7. Counsel work-order questions

Request a written scope covering:
1. jurisdictions and databases searched;
2. date and search strategy, including CPC/IPC;
3. family and priority verification;
4. independent/dependent claim analysis;
5. prosecution history and cited prior art;
6. patentability/novelty and inventive step, if filing is contemplated;
7. freedom to operate, separately and only for defined products/markets;
8. assignments, ownership and inventorship;
9. relevant standard-essential patent declarations/licensing policies;
10. assumptions, exclusions, confidence and limitations.

## 8. Qualification and conflict record

| Candidate | Official registration source | Registration number/status | Relevant technical experience | Conflict check | Engagement accepted | Written opinion received |
|---|---|---|---|---|---|---|
| FOIPA / Fredrick Omukubi Otswong'o | KIPI register previously checked | 2024 register showed Active, code 311; reconfirm current status | To verify | Not done | No | No |
| Other candidates | — | — | — | — | No | No |

A directory listing is not a recommendation or confirmation of current availability. Verify active standing directly with the relevant regulator before engagement.

## 9. Stop rules

- No legal conclusion from keyword overlap alone.
- No family assertion without priority/member verification.
- No freedom-to-operate conclusion from a patentability search.
- No claim that a patent is expired or enforceable without current official status.
- No public disclosure of unpublished inventions or confidential materials without owner/counsel approval.
