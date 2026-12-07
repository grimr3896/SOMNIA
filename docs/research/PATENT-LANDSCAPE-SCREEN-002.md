# International Patent Landscape — Targeted Public Search Screen

**Date:** 2026-12-07  
**Status:** Targeted public search only; not exhaustive, not a legal opinion, not a freedom-to-operate analysis.

## 1. Search method and limitations

Public web-indexed patent records were searched using combinations of simulation, discrete-event simulation, co-simulation, checkpoint, snapshot, restore, restart, distributed simulation, HLA/RTI and cross-build recovery. The EPO Espacenet and WIPO PATENTSCOPE resources were identified as global patent search systems, but no exhaustive structured query, CPC/IPC classification search, full family reconciliation or file-wrapper examination was completed in those systems.

Google Patents provides useful discovery records but explicitly warns that legal status, assignee and priority data may be assumptions and are not legal conclusions.

## 2. High-relevance patent families/publications identified

### P-001 — Saving and restarting discrete event simulations
- US publication/grant: US8296119B2
- Application: US11/935,308
- Priority/filing: 2007-11-05
- Title: “Saving and restarting discrete event simulations”
- Technical disclosure: save the process and application-thread state at a selected point; persist process/thread state to files; restart the discrete-event simulation from the saved point. Describes both programmatic variable-state save and process checkpoint approaches.
- Relevance: directly overlaps generic simulation checkpoint/restart and process-level capture. It predates SOMNIA by many years.
- Public record: https://patents.google.com/patent/US8296119B2/en
- Legal status shown by Google Patents is not independently verified here.

### P-002 — Simulation control techniques
- US grant/publication family: US8397220B1 and US8856756B2; application family includes US12/030,192 and US13/791,905.
- Priority: 2007-02-12.
- Assignee shown: Synopsys.
- Technical disclosure: checkpoint/restart of SystemC simulation with peer processes, user-code modules, IPC channels, debugger/visualization connections and restoration of associated resources.
- Relevance: simulation-specific checkpoint protocol with peer processes and external connectivity; important for any claimed checkpoint orchestration or external-interface restoration.
- Public records: https://patents.google.com/patent/US8397220B1/en and https://patents.google.com/patent/US8856756B2/en

### P-003 — Distributed Simulation System
- Japan publication: JP2015121847A
- Priority/filing: 2013-12-20
- Assignee shown: Mitsubishi Electric Corporation.
- Technical disclosure: distributed simulation federates and RTI are restarted/restored using federate/RTI checkpoint data and periodic simulation logs to restore to a selected destination time.
- Relevance: directly overlaps distributed/federated simulation checkpoint and RTI restoration. Important prior art against a broad HLA/global checkpoint contribution.
- Public record: https://patents.google.com/patent/JP2015121847A/en
- The Japanese source should be reviewed in original language or verified translation and family/legal status checked in J-PlatPat/Espacenet.

### P-004 — Software checkpoint-restoration between distinctly compiled executables
- PCT publication: WO2020146011A1
- PCT application: PCT/US2019/048537
- Priority: 2019-01-10
- Related national/regional publications include US11429379B2, EP3891613B1 and CN113454606B.
- Technical disclosure: checkpoint a first compiled build and restart at least partly using a different compiled build/version, with switching logic.
- Relevance: state compatibility across executable builds is prior art in software checkpoint recovery. The patent's specific claims and implementation differ from simulation-level semantic compatibility; claim scope needs counsel review.
- Public record: https://patents.google.com/patent/WO2020146011A1/en

### P-005 — Co-simulation supporting save and restart of diverse simulators
- US publication: US20250068813A1
- Application: US18/453,060
- Priority: 2023-08-21; published 2025-02-27.
- Assignee shown: IBM.
- Technical disclosure: coordinate restart of cycle-based and event-based simulators from respective native checkpoints/snapshots, using co-simulation communicator processes and IPC, with a co-simulation interval/snapshot.
- Relevance: directly overlaps heterogeneous co-simulation save/restart. Claim 1 covers coordinated restart of cycle-based and event-based simulators from their respective native states. It does not establish a universal interchange payload or general scientific provenance profile.
- Public record: https://patents.google.com/patent/US20250068813A1/en
- Current status and family must be verified in USPTO Patent Center and other official registers.

### P-006 — Reverse execution of a simulation
- US grant: US8276127B2
- Technical disclosure: restore a preceding checkpoint, replay forward while recording break/watchpoints, and restore a previous simulation position.
- Relevance: checkpoint-based reverse execution and event replay are prior art adjacent to simulation branching/debugging.
- Public record: https://patents.google.com/patent/US8276127B2/en

## 3. Implications for SOMNIA

The patent search materially strengthens the no-go against broad claims that SOMNIA invents:
- simulation checkpoint/restart;
- distributed/federated simulation checkpoint and RTI restoration;
- coordinated heterogeneous simulator save/restart;
- process/peer checkpoint protocols;
- checkpoint replay/reverse execution;
- cross-build checkpoint restoration.

Potentially distinguishable work, if it exists, would need a carefully scoped technical claim around standards-based conformance evidence and semantic restore validation, not the underlying checkpoint operation. Even that may be constrained by existing patent claims and must be evaluated by qualified counsel.

## 4. Required professional patent work

A qualified patent attorney/patent agent should:
1. Search USPTO Patent Public Search, WIPO PATENTSCOPE, EPO Espacenet, J-PlatPat, CNIPA and other relevant national registers.
2. Search by keywords, inventor/assignee, citations, CPC/IPC classes and patent families.
3. Review prosecution histories, office actions, amendments, granted claims, priority chains, continuations, national phase entries and legal events.
4. Create claim charts for each contemplated SOMNIA feature.
5. Separate novelty, inventive step/non-obviousness, validity and freedom to operate.
6. Give jurisdiction-specific advice before commercialization or patent filing.

This AI-assisted public screen is not a substitute for that legal work.

## 5. Patent search resources
- EPO Espacenet: https://www.epo.org/en/searching-for-patents/technical/espacenet
- WIPO PATENTSCOPE: https://www.wipo.int/en/web/patentscope
- USPTO Patent Public Search: https://www.uspto.gov/patents/search/patent-public-search/
