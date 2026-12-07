# Patent Prior-Art Screen: Heterogeneous Co-Simulation Save and Restart

**Date:** 2026-12-07  
**Status:** Preliminary public-record screen; not legal advice, patentability opinion or freedom-to-operate analysis.

## 1. Key discovery

**US20250068813A1 — “Co-simulation supporting save and restart of diverse simulators”** was identified.

- Original assignee shown: International Business Machines Corporation.
- Inventors: Ronald Cash, Walter Peter Kowalski III, Nitin Pundir and Wolfgang Roesner.
- Application: US18/453,060.
- Priority/filing date shown: 2023-08-21.
- Publication date: 2025-02-27.
- Google Patents status field: Pending. Its own disclaimer says legal status is an assumption and not a legal conclusion.

Primary record: https://patents.google.com/patent/US20250068813A1/en

## 2. Technical disclosure inspected

The publication concerns co-simulation of integrated-circuit models using diverse simulators, including cycle-based and event-based simulators. It describes coordinated save and restart from a co-simulation snapshot. Separate communicator processes are used for the main and client co-simulation units; the cycle-based simulator saves a checkpoint, the event-based simulator saves a snapshot, and a co-simulation interval is used to coordinate restart. The communication network is established separately so restart need not replace it.

Claim 1 recites restarting coordinated execution of cycle-based and event-based simulators from their respective checkpoint/snapshot states through the main and client communicator processes. Dependent claims address interval determination, save requests and coordinated participant saves.

This is direct documentary prior art against a broad assertion that coordinating save/restart of diverse simulators is itself new. It materially narrows SOMNIA's former candidate gap.

## 3. What this screen does not establish

It does not determine the application's present prosecution status, final claim scope, validity, enforceability, implementation/deployment, infringement, or patentability of any proposed SOMNIA design. It does not establish the same legal effect in every jurisdiction. Google Patents disclaims legal-status certainty. Qualified patent counsel must review the official file wrapper, claims, family and relevant jurisdictions.

## 4. Research impact

The previous candidate gap—coordinated global snapshots across heterogeneous runtimes—is no longer a defensible novelty claim by itself. HLA federation save/restore, distributed snapshots, rollback protocols and this patent publication are relevant prior art.

Potential distinctions would have to go beyond coordination itself, such as a tested cross-vendor conformance contract, explicit completeness/consistency declarations, compatibility negotiation, standardized links between SSP system descriptions, native runtime payloads and WRROC/PROV branches, and independent adapters that demonstrate validation. These are hypotheses only.

## 5. Search method and limitations

A targeted web search used combinations of simulation checkpoint, co-simulation save/restart, diverse simulators and federation restore. USPTO Patent Public Search, WIPO PATENTSCOPE and Espacenet were identified as authoritative search resources, but no exhaustive multi-jurisdictional patent-family or CPC/IPC classification search was completed.

Resources:
- https://www.uspto.gov/patents/search/patent-public-search/
- https://www.wipo.int/en/web/patentscope/
- https://www.uspto.gov/patents/search

## 6. Recommendation

Before commercialization, patent filing or an asserted invention, obtain professional patent landscape and freedom-to-operate advice. For academic novelty, treat this publication as strong prior art and revise the question. This document is not a legal opinion.
