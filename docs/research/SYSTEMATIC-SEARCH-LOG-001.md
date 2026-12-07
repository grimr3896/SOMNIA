# SYSTEMATIC-SEARCH-LOG-001 — Literature Search and Citation Tracing

**Search date:** 2026-12-07  
**Status:** Preliminary multi-source structured search; NOT a completed systematic review/PRISMA study.

## 1. Important access limitation

The active research environment can search indexed web sources and open many public publisher/standard pages. It did not provide authenticated direct querying of Scopus, Web of Science, ACM Digital Library or IEEE Xplore institutional databases. Therefore no claim is made that those databases were exhaustively searched. Search results are discovery records, not a reproducible database export. A formal review requires institutional access, preserved queries, result counts and screening decisions.

## 2. Source classes actually searched

- Official standards and project documentation: FMI, Modelica, W3C PROV/SHACL, IEEE HLA, RO-Crate, CWL, IPFS, Nix, Bazel, SimPy, Repast, AnyLogic, Simulink, OpenModelica, Ptolemy II.
- Peer-reviewed publishers/repositories: PMLR/ICML, Wiley, Cambridge University Press, MDPI, PLOS ONE, Journal of Statistical Software, ScienceDirect.
- Institutional sources: NIST, MIT DSpace, university-hosted DEVS PDFs.
- Bibliographic discovery: Google Books and publisher metadata pages.

## 3. Search strings and themes

1. DEVS: "DEVS formalism" atomic coupled model transition time advance; "Zeigler modularity hierarchy experimental frames"; "Parallel DEVS confluent transition"; xDEVS interoperability.
2. FMI: "FMI 3.0.2 GetFMUState SerializeFMUState compatibility platform version"; "FMI state serialization importer master checkpoint"; "FMI 3.0 implementers guide compatibility".
3. Causal/probabilistic: "OMEGAC counterfactual generative models"; "probabilistic programming counterfactual inference do operator"; "Gen programmable inference"; "Stan probabilistic programming"; "Pyro inference"; "structural causal models counterfactual".
4. Provenance/workflows: "RO-Crate workflow run provenance"; "CWLProv W3C PROV"; "Common Workflow Language portability"; "research object reproducible workflow provenance".
5. Storage/build: "content addressed storage Merkle DAG"; "IPFS CID Merkle DAG"; "Nix derivation reproducible build"; "Bazel hermetic remote cache"; "reproducible builds timestamp randomness environment".
6. Platform comparisons: AnyLogic snapshot restore experiment Monte Carlo; Repast Simphony batch parameter randomSeed; SimPy environment step event tracing; Simulink save final operating point; OpenModelica FMI state; Ptolemy II heterogeneous MoC composition formal semantics.
7. Broad prior-art: "simulation experiment artifact provenance reproducibility branching snapshot"; "co-simulation state serialization provenance replay"; "heterogeneous simulation composition semantic compatibility".

## 4. Screening approach used in this session

Prefer official normative specification for standard behavior; peer-reviewed full text for research claims; official documentation for implemented features. Mark abstract-only/metadata-only sources as lower evidence. Exclude unsupported product marketing claims when technical docs exist. Preserve a limitation when documentation does not mention a feature rather than inferring it is absent.

## 5. Backward/forward citation tracing performed

### DEVS
Backward: Zeigler 1976; Zeigler 1984; Zeigler 1987; Chow 1996; Zeigler, Praehofer and Kim 2000.
Forward/related: Goldstein, Wainer and Khan 2013; xDEVS paper DOI 10.1002/spe.3168; Zeigler, Kewley and Wainer 2025 closure paper DOI 10.3390/computers14120514.
The 1976/1984/1987/1996 full texts remain to be acquired.

### OMEGAC
Backward references and related-work names extracted from the full PDF include Pearl twin-network/counterfactual construction, Ibeling and Icard computable structural equation models, Ness et al. Markov process models/interventions, pgmpy and ggdag. The paper discusses prior causal graph libraries and limitations.
Forward tracing to subsequent OMEGAC citations was not completed through a scholarly cited-by database.

### Workflow provenance
Backward/adjacent: W3C PROV, BagIt, Research Objects, CWL, RO-Bundle, workflow provenance models.
Forward: Leo et al. 2024 WRROC and community profile ecosystem; tool implementations listed by the WRROC community (runcrate, cwl2rocrate, roc-validator, nf-prov).
Formal citation graph remains incomplete.

### FMI
Followed FMI 3.0.2 official state clauses to FMI Implementers' Guide and OpenModelica support documentation. No complete scholarly citation graph for FMI state checkpointing was available.

## 6. Search outcome

The search surfaced strong direct overlap in:
- model state/transition/composition (DEVS, Modelica, Ptolemy II);
- model package/state capture (FMI);
- experiment snapshots and Monte Carlo (AnyLogic, Simulink);
- workflow execution provenance and artifact packaging (WRROC, CWLProv, RO-Crate, PROV);
- content-addressed versioning/build identity (Git, IPFS, Nix, Bazel);
- causal counterfactual semantics (OMEGAC/SCM literature).

This weakens the broad thesis and makes the narrow artifact/conformance integration claim the only plausible remaining candidate.

## 7. What a complete systematic review still requires

- Institutional searches in Scopus, Web of Science, IEEE Xplore and ACM DL.
- Export and deduplicate results; save database query syntax/date/results.
- Apply inclusion/exclusion criteria with two reviewers or documented adjudication.
- Forward/backward citation chaining from seminal sources.
- Search patents, standards catalogues, theses, technical reports and implementation repositories.
- Inspect full texts of every included source.
- Record PRISMA flow and reasons for exclusion.
- Search exact candidate contribution phrases and synonyms.
- Update review for new standards and versions before submission.
