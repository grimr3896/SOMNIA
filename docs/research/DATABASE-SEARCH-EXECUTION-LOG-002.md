# Scholarly Database Search Execution Log — Access and Public Discovery Audit

**Date:** 2026-12-07  
**Status:** Public discovery work performed; authenticated Scopus, Web of Science, IEEE Xplore and ACM DL database searches NOT executed.

## 1. Authentication result

The connected research environment did not provide authenticated institutional sessions or API credentials for Scopus, Web of Science, IEEE Xplore or ACM Digital Library. The connected browser could not be read because it requires the originating browser context. No credentials were requested or handled.

Accordingly:
- No authenticated search was run in any of the four databases.
- No official database result counts are claimed.
- No RIS/BibTeX/CSV exports were produced.
- No database-specific deduplication or PRISMA screening can be reported.
- Public web-indexed records below are discovery evidence only and must not be described as Scopus/WoS/IEEE/ACM result sets.

## 2. Database access and query syntax confirmed

### Scopus
Advanced Search supports field tags, Boolean operators and proximity operators. TITLE-ABS-KEY searches title, abstract and keywords. Official support: https://www.elsevier.support/scopus/answer/how-can-i-best-use-the-advanced-search

### Web of Science Core Collection
Topic (TS=) searches title, abstract, author keywords and Keywords Plus. Advanced search supports TS=, TI=, AB=, AK= and Boolean operators.
- https://webofscience.zendesk.com/hc/en-us/articles/26916258216209-Web-of-Science-Core-Collection-Search-Fields
- https://webofscience.zendesk.com/hc/en-us/articles/26916347018257-Web-of-Science-Core-Collection-Advanced-Search-Field-Tags

### IEEE Xplore
Command Search accepts uppercase Boolean operators and fielded expressions such as Document Title, Abstract and Index Terms. The Metadata API requires a registered API key; no API key was available.
- https://ieeexplore.ieee.org/Xplorehelp/searching-ieee-xplore/search-engine
- https://developer.ieee.org/docs/read/Searching_the_IEEE_Xplore_Metadata_API
- https://developer.ieee.org/docs/read/Metadata_API_details

### ACM Digital Library
Advanced Search supports fielded search (Title, Abstract, Author Keywords, Full Text, Anywhere) and uppercase Boolean operators. Advanced Search rows default to AND; title/abstract combinations may require editing generated syntax to OR.
- https://library-guides.ucl.ac.uk/ACM-Digital-Library/advanced-search
- https://libguides.ru.nl/acmdigitallibraryEN/searchtechniques

## 3. Frozen query blocks for authenticated execution

The following master queries must be tested in each authenticated UI and any syntax adjustment recorded verbatim.

### Q1 — DEVS foundational and formal semantics
Scopus:
TITLE-ABS-KEY(("discrete event system specification" OR DEVS OR "parallel DEVS" OR "P-DEVS") AND (formalism OR semantics OR simulator OR coupling OR hierarchy))
WoS:
TS=(("discrete event system specification" OR DEVS OR "parallel DEVS" OR "P-DEVS") AND (formalism OR semantics OR simulator OR coupling OR hierarchy))

### Q2 — Checkpoint and restore in simulation
Scopus:
TITLE-ABS-KEY((simulation OR simulator OR co-simulation OR "discrete event") AND (checkpoint* OR snapshot* OR restore OR restart OR rollback OR "state serialization"))
WoS:
TS=((simulation OR simulator OR co-simulation OR "discrete event") AND (checkpoint* OR snapshot* OR restore OR restart OR rollback OR "state serialization"))

### Q3 — Distributed/global checkpoint correctness
Scopus:
TITLE-ABS-KEY(("distributed simulation" OR "federated simulation" OR "co-simulation") AND ("consistent snapshot" OR "global state" OR checkpoint* OR rollback OR "in-flight message"))
WoS:
TS=(("distributed simulation" OR "federated simulation" OR "co-simulation") AND ("consistent snapshot" OR "global state" OR checkpoint* OR rollback OR "in-flight message"))

### Q4 — FMI/SSP/HLA interoperability and state
Scopus:
TITLE-ABS-KEY((FMI OR FMU OR SSP OR HLA OR RTI) AND (checkpoint* OR snapshot* OR serialization OR restore OR interoperability OR compatibility OR "co-simulation master"))
WoS:
TS=((FMI OR FMU OR SSP OR HLA OR RTI) AND (checkpoint* OR snapshot* OR serialization OR restore OR interoperability OR compatibility OR "co-simulation master"))

### Q5 — Provenance, experiment lineage and reproducibility
Scopus:
TITLE-ABS-KEY((simulation OR co-simulation) AND (provenance OR "workflow run" OR "RO-Crate" OR CWLProv OR reproducibility OR lineage OR branching))
WoS:
TS=((simulation OR co-simulation) AND (provenance OR "workflow run" OR "RO-Crate" OR CWLProv OR reproducibility OR lineage OR branching))

### Q6 — Exact candidate gap
Scopus:
TITLE-ABS-KEY(("checkpoint conformance" OR "checkpoint compatibility" OR "cross-runtime restore" OR "heterogeneous simulator restore" OR "simulation checkpoint interchange") AND (simulation OR co-simulation OR federated))
WoS:
TS=(("checkpoint conformance" OR "checkpoint compatibility" OR "cross-runtime restore" OR "heterogeneous simulator restore" OR "simulation checkpoint interchange") AND (simulation OR co-simulation OR federated))

## 4. Public discovery records identified (not authenticated database results)

- Zeigler 1984 foundational paper, DOI 10.1080/03081078408934871.
- Kim & Zeigler 1987 WSC paper, “The DEVS Formalism: Hierarchical, Modular Systems Specification in an Object Oriented Framework”.
- Concepcion & Zeigler 1988, DOI 10.1109/32.4640.
- Chow 1996 P-DEVS, Transactions of the SCS 13(2), 55–67.
- Kim et al. 1997, “Ordering of simultaneous events in distributed DEVS simulation”, DOI 10.1016/S0928-4869(96)00009-2.
- Later DEVS formalism overview by Vangheluwe et al.; xDEVS and DEVS variants.
- IEEE 1516-2025 HLA family and current standard status.
- SSP 2.0.1 current specification.
- WRROC 0.6 Process, Workflow and Provenance Run Crate profiles.
- Patents listed in PATENT-LANDSCAPE-SCREEN-002.md.

## 5. Required completion workflow

When institutional access is available, run Q1–Q6 separately in all four databases, record interface/version/date/time/filter/result count, export records, deduplicate, screen and produce a PRISMA 2020 flow. Do not merge the public web discovery list into database result counts. A second reviewer should independently screen the inclusion set and adjudicate disagreements.

## 6. Status

The search strategy and database-specific syntax are now more concrete, but authenticated database searches remain blocked by lack of authenticated sessions/API credentials and export access.
