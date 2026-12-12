# Governance, Licensing and Publication Readiness Framework 001

**Date:** 2026-12-12  
**Status:** Decision framework; no final license, ownership, governance or publication decision is made.

## 1. Purpose

The current open-core direction is provisional. This document separates the legal and operational decisions that must not be conflated. It is a preparation framework, not legal advice.

## 2. Separate decisions

1. **Source-code license:** rights and obligations for code.
2. **Documentation/content license:** rights for prose, diagrams, schemas and research materials.
3. **Third-party dependency licenses:** obligations inherited from included or linked dependencies.
4. **Standards/specification terms:** access, copyright, patent policy, redistribution and implementation constraints.
5. **Contributor rights:** ownership, licence grants, attribution and contribution provenance.
6. **Trademark:** use of SOMNIA name/logo and project identity.
7. **Patent policy:** disclosure, licensing and treatment of contributor inventions.
8. **Governance:** authority over roadmap, releases, security and acceptance.
9. **Open-core boundary:** which capabilities are open, hosted, commercial or withheld.
10. **Publication and commercialization:** timing, disclosure, patent filing and research integrity.

A provisional Apache-2.0 file in the repository is not a completed decision for all these categories.

## 3. Options to evaluate, not automatic recommendations

### Code licensing
Evaluate permissive, weak-copyleft and strong-copyleft models against intended adoption, integration, patent grant needs, dependency compatibility and commercialization. Do not select based solely on popularity.

### Documentation licensing
Consider whether documentation should use a distinct content license. Ensure examples, copied standards excerpts and third-party figures are treated according to their source terms.

### Contributor process
Compare Developer Certificate of Origin and Contributor License Agreement models. Record:
- who owns contributions;
- whether contributors grant copyright/patent licenses;
- how employer-owned contributions are handled;
- whether relicensing is permitted;
- how attribution and provenance are preserved.

### Governance
Define maintainers, decision rights, release authority, security response, code of conduct, dispute resolution and succession. Governance must match the actual open-core boundary.

### Trademark
Search relevant jurisdictions and classes before public brand investment. Domain availability is not trademark clearance.

## 4. Dependency and standards inventory template

| Component/material | Version | Source | License/terms | Copyright holder | Modification | Distribution method | Patent notice/policy | Review status |
|---|---|---|---|---|---|---|---|---|
| Dependency TBD | — | — | — | — | — | — | — | Not assessed |

For each dependency:
- preserve exact license text and version;
- record transitive dependencies;
- identify notices/attribution obligations;
- record source-code availability obligations;
- record patent grants/termination clauses where relevant;
- verify license compatibility with proposed distribution;
- record whether dependency is runtime, test-only, build-only or documentation-only.

For standards:
- distinguish implementation from redistribution of the specification text;
- record access restrictions and patent policy;
- do not copy normative text into project documentation without permission.

## 5. Open-core boundary worksheet

| Capability/category | Open research artifact? | Open implementation? | Hosted/commercial service? | Rationale | Legal review |
|---|---|---|---|---|---|
| Research specifications | To decide | N/A | N/A | Research reproducibility | Pending |
| Conformance test definitions | To decide | To decide | Possible service | Community validation | Pending |
| Adapters/integrations | To decide | To decide | Possible support | Adoption and maintenance | Pending |
| Hosted artifact registry | To decide | To decide | Possible service | Operations and sustainability | Pending |
| Enterprise support | N/A | N/A | To decide | Commercial model | Pending |

No boundary should be finalized before the research contribution and ownership are clear.

## 6. Publication integrity and claims control

For every proposed publication claim, record:
- exact claim wording;
- evidence source and access depth;
- whether result is observed, inferred or proposed;
- baseline and comparator;
- limitations and threats to validity;
- independent review status;
- whether the claim has patent/public-disclosure implications.

Do not publish a claim of novelty, portability, completeness or performance that exceeds its evidence. Coordinate public disclosure with patent counsel if a filing is being considered; do not assume a grace period applies in every jurisdiction.

## 7. Publication claims matrix

| Candidate statement | Evidence available | Allowed wording now | Prohibited overstatement |
|---|---|---|---|
| Two runtime-native checkpoint tests passed | CI records for Mesa and SerializableSimpy exact versions/workloads | “Initial same-runtime checkpoint/restore tests passed for two Python simulation frameworks.” | “Cross-runtime checkpointing is solved.” |
| Branch isolation tests passed | Six cases in second CI matrix | “Initial branch-isolation cases passed under tested setup.” | “Universal branch isolation is guaranteed.” |
| Repeated microbenchmarks completed | Two 30-trial-per-runtime CI runs | “Two exploratory hosted-runner benchmark executions were recorded.” | “SOMNIA is faster than existing simulators.” |
| Candidate research gap | Desk research and partial standards review | “A candidate standards-first conformance gap is under investigation.” | “A novel research gap is proven.” |
| Patent screen | Public targeted screen | “A preliminary public patent screen identified relevant publications.” | “The invention is patent-cleared.” |
| Independent review | No report | “Independent review remains outstanding.” | “Experts validated the design.” |

## 8. Open questions requiring owner or professional decisions

- Which jurisdictions are relevant to ownership, trademark and commercialization?
- Will the project publish research specifications independently of implementation?
- What open-core boundary, if any, is justified by the surviving research contribution?
- Which contributors/employers may hold rights?
- Is patent filing contemplated, and if so, what disclosure freeze is required?
- Which governance model is appropriate for a research-first project?

## 9. Current status

No final license, CLA/DCO policy, governance model, trademark clearance, open-core boundary or publication strategy is approved by this framework.
