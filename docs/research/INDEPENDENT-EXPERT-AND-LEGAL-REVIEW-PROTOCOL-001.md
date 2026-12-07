# Independent Expert and Patent Counsel Review Protocol

**Date:** 2026-12-07  
**Status:** Review required; no reviewer has yet been engaged and no review has been received.

## 1. Purpose

SOMNIA's research conclusions require independent scrutiny. Internal assistant analysis, a literature search and automated summaries do not constitute peer review, expert validation or legal advice.

## 2. Technical reviewers required

At minimum, obtain three independent reviewers, ideally four:

1. **DEVS/discrete-event simulation specialist** — review foundational DEVS interpretation, P-DEVS semantics, model composition, event ordering and whether the candidate requirements duplicate existing formalism/runtime capabilities.
2. **Distributed systems/checkpoint-recovery specialist** — review global consistent cuts, in-flight messages, failure atomicity, rollback/recovery and cross-process state capture.
3. **FMI/Modelica/HLA practitioner** — review FMI 3.0.2 state APIs, SSP 2.0.1 extension route, HLA 1516-2025 save/restore, RTI product limitations and the feasibility of the proposed runtime pair.
4. **Workflow provenance/RO-Crate specialist** — review whether SSP, RO-Crate 1.2, WRROC 0.6, CWLProv and PROV can express the proposed metadata without a new profile.

Reviewers should be independent of the project authors and disclose relevant employment, commercial interests, standards committee roles and conflicts.

## 3. Review package

Provide reviewers with:
- final M1 research assessment;
- prior-art comparison matrix and evidence register;
- DEVS/FMI/HLA/SSP/WRROC audit documents;
- patent public-screen with explicit legal limitations;
- candidate SRS and logical architecture;
- benchmark protocol and proposed test fixtures;
- full source list and access-level annotations.

Do not ask reviewers to validate material they cannot access. Provide lawful copies or institutional access where required.

## 4. Questions reviewers must answer

### Technical
- Is the proposed gap already covered by any known standard, runtime or research system?
- Does the candidate architecture duplicate SSP layered standards, FMI state facilities, HLA save/restore, native checkpoint APIs or workflow provenance?
- Are checkpoint scope, consistent cut, external inputs, random state and scheduler state adequately defined?
- Are proposed conformance checks decidable and implementable?
- Are test baselines fair and sufficiently strong?
- What would falsify the candidate contribution?

### Research methodology
- Are database queries sufficiently sensitive and specific?
- Are inclusion/exclusion rules appropriate?
- Are citation chains complete enough?
- Are the claims proportionate to full-text access and evidence quality?
- Does the proposed experiment isolate a research contribution?

### Legal
Only qualified counsel should answer:
- patentability/novelty and inventive step in target jurisdictions;
- freedom to operate;
- claim interpretation and relevant patent family scope;
- license and standards patent-policy implications.

## 5. Required review record

For each reviewer, record:
- name and professional role;
- institution/organization;
- qualifications and relevant publications/standards experience;
- review date and version of materials;
- conflict-of-interest declaration;
- written comments;
- author response and resulting document changes;
- whether the reviewer approves, conditionally approves or rejects the research framing.

No review should be summarized as “approved” without a written record and reviewer permission.

## 6. Patent counsel work order

Engage a patent attorney or registered patent agent with software, simulation and distributed-systems patent experience. Request:
- global patent family search and CPC/IPC landscape;
- official prosecution-history review;
- claim charts against any proposed SOMNIA feature;
- jurisdiction-specific patentability opinion if filing is considered;
- freedom-to-operate opinion before commercialization;
- review of third-party standard-essential patent declarations and license obligations where relevant.

The public patent screen in the repository is a discovery aid only and must not be treated as a legal opinion.

## 7. Current status

No external expert review has been obtained. No qualified patent attorney has reviewed the project. This remains an explicit M1 exit gate.
