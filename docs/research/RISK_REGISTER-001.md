# RISK-REGISTER-001 — Research and Engineering Risks

**Status:** Initial register | **Date:** 2026-12-07

| ID | Risk | Likelihood | Impact | Mitigation / evidence required | Status |
|---|---|---:|---:|---|---|
| R-01 | No defensible novelty beyond existing standards/platforms | High | Critical | Systematic review, baseline comparison, narrow or stop claim | Open |
| R-02 | Scope expands into general simulator, language and studio before contribution proven | High | High | Evidence gates; minimum prototype; defer SPL/UI/distributed runtime | Open |
| R-03 | PO conflates model definition, execution, snapshot and experiment | High | High | Separate immutable artifact and execution records (PO-002 proposal) | Proposed mitigation |
| R-04 | Replay fails due to unrecorded inputs, side effects or nondeterminism | High | Critical | Replay envelope, profiles and adversarial tests | Open |
| R-05 | Cross-platform bitwise determinism is overstated | High | High | Limit strict profile; semantic/statistical alternatives | Open |
| R-06 | Composition requires domain semantics that cannot be inferred automatically | High | Critical | Explicit mappings, tiered checks and human review | Open |
| R-07 | Branching confused with causal counterfactual inference | Medium | High | Separate scenario forks, replay variants, interventions and counterfactuals | Proposed mitigation |
| R-08 | New language adds cost without unique benefit | High | High | SPL decision experiment; default no-SPL absent advantage | Open |
| R-09 | Existing FMI/HLA/DEVS/Modelica components cannot share one runtime safely | Medium | High | Adapter feasibility spikes; support declared domains only | Open |
| R-10 | Malicious model package executes unsafe code or exhausts resources | Medium | Critical | Restricted IR, sandbox, quotas, dependency policy and signatures | Open |
| R-11 | Snapshots/events consume excessive storage | Medium | Medium | Benchmark copy-on-write, checkpoint frequency and compression | Open |
| R-12 | Provenance duplicates PROV and harms interoperability | Medium | Medium | PROV mapping/extension and round-trip tests | Open |
| R-13 | Validation creates false confidence in scientific validity | Medium | Critical | Separate schema, contracts, verification, validation and UQ | Open |
| R-14 | Benchmarks are unrepresentative or baselines weak | Medium | High | Pre-register workloads; strong baselines; raw results | Open |
| R-15 | Standards/papers misquoted or incorrectly versioned | Medium | High | Evidence register and normative source checks | Partly mitigated |
| R-16 | Open-core licensing/governance incoherent | Medium | High | Legal review and explicit open/proprietary boundary | Open |
| R-17 | Claims exceed what prototype demonstrates | High | High | Claims-to-evidence matrix and status discipline | Open |

A design document alone does not resolve a critical risk. Resolution requires evidence and, where appropriate, tests or independent review.