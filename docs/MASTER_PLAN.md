# SOMNIA Master Research, Documentation and Build Plan

**Status:** Proposed master sequence, subject to research and revision  
**Date:** 2026-12-05  
**Authority:** This plan organizes the programme; CURRENT_STATE.md remains the session handoff.

## Governing principle

Plan the full programme, but progress through evidence gates. Research and formalization precede large-scale implementation. A listed feature is a candidate scope item, not a promise that it must survive research. Preserve negative findings and revise the plan when evidence warrants it.

## Part I — Research and documentation, in order

### A. Research foundation
1. Project charter: purpose, scope, goals, exclusions, ownership direction and principles.
2. Foundational thesis and problem statement.
3. Research question register.
4. Falsifiable hypothesis register.
5. Terminology and glossary.
6. Research methodology and source-evaluation protocol.
7. Research ethics, attribution and integrity policy.

### B. Prior-art investigation
8. Digital twins.
9. Systems-of-systems.
10. FMI and co-simulation.
11. DEVS and discrete-event formalisms.
12. Modelica and equation-based modelling.
13. Agent-based modelling systems.
14. Counterfactual programming and causal generative models.
15. Event sourcing, snapshots and deterministic replay.
16. Persistent data structures and copy-on-write.
17. Formal methods, model checking and executable specifications.
18. Provenance standards and lineage.
19. Semantic interoperability, ontologies, types and units.
20. Probabilistic programming and uncertainty propagation.
21. Model composition, federation and orchestration.
22. Existing simulation platforms and practical implementations.

For each source/system record: verified metadata and version; what it does; formal model; state/version identity; execution semantics; branching/snapshot/replay; uncertainty; provenance; composition; validation; security; performance; limitations; relevance; evidence citations.

Outputs: verified bibliography, standards register, technical review notes, comparison matrix, evidence register, overlap/gap analysis and contradictory findings.

### C. Novelty and feasibility decision
23. Evidence-based problem-gap analysis.
24. Novelty assessment against the strongest prior art.
25. Precise contribution statement.
26. Differentiation specification.
27. Technical feasibility and cost assessment.
28. Written go/no-go/narrow/reframe report.

No new-category or originality claim until this stage supports a precise claim. If no defensible gap exists, narrow or abandon the category claim.

### D. Possibility Object formalization
29. PO conceptual model.
30. Mathematical definition and component types.
31. Identity, immutability and versioning.
32. Domain data model: entities, attributes, relationships and units.
33. Behaviour/rule model.
34. Constraints, invariants and validation.
35. Uncertainty and stochastic-input model.
36. Provenance and dependency model.
37. Lifecycle and state machine.
38. Operation contracts: create, validate, execute, branch, compose, compare, export.
39. Serialization and interchange format.
40. Conformance specification and acceptance tests.

### E. Formal execution, branch and composition semantics
41. Execution semantics and transition rules.
42. Event identity, ordering and scheduling.
43. Time semantics and supported paradigms.
44. Intervention semantics.
45. Snapshot semantics and validity.
46. Branch semantics and isolation invariants.
47. Replay semantics and external-input capture.
48. Reproducibility profiles and environment declarations.
49. Comparison semantics.
50. Composition semantics.
51. Restricted semantic compatibility contracts.
52. Failure, conflict and rollback semantics.

### F. Architecture and engineering specifications
53. System requirements specification.
54. Logical and deployment architecture.
55. Component responsibilities and interface specifications.
56. Runtime specification.
57. Intermediate representation specification.
58. Storage, snapshot and event-log specification.
59. Public API specification.
60. Interoperability specification.
61. Threat model and security requirements.
62. Performance and scalability requirements.
63. Test, verification and conformance strategy.
64. Evidence-based technology selection report.

### G. Language, tooling and publication documentation
65. SPL necessity/alternatives report.
66. SPL language specification, only if justified.
67. Compiler and semantic-analysis specification.
68. Standard library specification.
69. Developer tooling specification.
70. Scientific evaluation protocol and baseline plan.
71. Research results report.
72. Academic paper/preprint.
73. User and developer technical reference.
74. Governance, open-core boundaries, contributor rights and licensing policy.

## Part II — Engineering and implementation, in order

### 1. Development foundation
75. Establish repository engineering layout and separate source, tests, examples, benchmarks and docs.
76. Configure build system, formatting, linting, dependency management, CI, versioning, changelog and security scanning.
77. Create reproducible development/test/benchmark environments.
78. Build small technical spikes to validate language, serialization and execution choices.

### 2. Possibility Object foundation
79. Implement PO schema.
80. Implement parser/loader for the selected interchange representation.
81. Implement structural and semantic validator.
82. Implement identity and version manager.
83. Implement serializer and round-trip loading.
84. Implement dependency declaration/resolution.
85. Implement local PO registry.
86. Implement PO lifecycle manager.

Acceptance: create, validate, save, reload and verify an object without semantic loss.

### 3. Execution engine
87. Execution kernel.
88. State manager.
89. Transition engine.
90. Event scheduler.
91. Initial time manager.
92. Constraint/invariant engine.
93. Deterministic execution mode.
94. Declared randomness manager.
95. Execution/event recorder.
96. Structured result and diagnostics manager.

Acceptance: execute a minimal model and demonstrate the exact reproducibility profile claimed.

### 4. Snapshots, branching and replay
97. Snapshot engine.
98. Snapshot storage.
99. Branch creation.
100. Branch and parent/sibling isolation.
101. Intervention engine.
102. Replay engine.
103. Branch lineage/provenance manager.
104. Branch comparison engine.
105. Storage/branch optimization (copy-on-write, persistent structures, event reconstruction).
106. Branch history inspector.

Acceptance: branch from a snapshot, intervene independently, replay and verify lineage and isolation.

### 5. Composition
107. PO interface system.
108. Type compatibility checker.
109. Unit compatibility checker.
110. Restricted semantic compatibility checker.
111. Temporal compatibility checker.
112. Explicit mapping/adapter engine.
113. Composition planner.
114. Composition executor.
115. Composition validator.
116. Composition provenance.
117. Composition failure diagnostics.

Acceptance: reject invalid combinations, accept valid explicit mappings and trace outputs to component objects.

### 6. Uncertainty and scientific validation
118. Uncertainty representation.
119. Justified probability-distribution library.
120. Stochastic execution support.
121. Uncertainty propagation.
122. Sensitivity analysis.
123. Monte Carlo experiment support.
124. Statistical comparison.
125. Verification and validation framework.
126. Experiment manager.
127. Benchmark engine.

### 7. Language decision and optional SPL
128. SPL grammar/syntax, only after a positive decision.
129. Lexer.
130. Parser.
131. Abstract syntax tree.
132. Semantic analyser.
133. Type checker.
134. Compiler.
135. Intermediate representation generation.
136. Diagnostics.
137. Standard library.
138. Module/package system.
139. Debugger support.
140. Language reference and examples.

If an existing language plus a schema/API is more effective, do not build SPL.

### 8. Interfaces and developer tools
141. CLI.
142. Public runtime API.
143. SDK.
144. Python scientific integration.
145. Debugger.
146. Profiler.
147. PO inspector.
148. Branch explorer.
149. Composition inspector.
150. Import/export tools.
151. Restricted extension/plugin interface, only if security and architecture justify it.

### 9. SOMNIA Studio
152. Application shell/navigation.
153. Project manager.
154. Visual PO editor.
155. World structure viewer.
156. Execution controls.
157. Timeline visualizer.
158. Snapshot manager.
159. Visual branch explorer.
160. Side-by-side comparison.
161. Composition canvas.
162. Constraint/validation dashboard.
163. Uncertainty dashboard.
164. Experiment dashboard.
165. Logs and diagnostics.

### 10. Living City demonstrator
166. City geography, zones and infrastructure foundation.
167. Population model.
168. Housing model.
169. Employment/economy model.
170. Transport model.
171. Education model.
172. Public services model.
173. Environmental model.
174. Compose city subsystems through explicit contracts.
175. Run policy and infrastructure branch experiments.
176. Analytics and comparison of outcomes.

The Living City is a demonstration and evaluation domain, not the research contribution itself.

### 11. Production and release
177. Security hardening and adversarial testing.
178. Evidence-led performance optimization.
179. Supported platform compatibility.
180. Schema/data migration and compatibility policy.
181. Documentation portal.
182. Validated example library.
183. PO conformance suite.
184. Release engineering and packaging.
185. Open-core release, governance and license implementation.
186. Independent evaluation and academic publication.
187. Longer-term ecosystem only after the core is stable.

## Evidence gates

- Gate 0: Research question and methodology are clear.
- Gate 1: Prior-art review establishes a defensible gap or a narrower contribution.
- Gate 2: PO and execution semantics are coherent and testable.
- Gate 3: Minimal PO schema and execution kernel pass conformance tests.
- Gate 4: Branching/replay invariants and composition contracts pass tests.
- Gate 5: Uncertainty and scientific evaluation claims are bounded by evidence.
- Gate 6: SPL is approved only if it offers a demonstrable advantage over existing languages/formats.
- Gate 7: Living City demonstrates measurable value against appropriate baselines.
- Gate 8: Security, documentation, compatibility and independent evaluation support release.

## Immediate next work

1. Verify bibliography metadata and primary sources.
2. Conduct the structured prior-art review, starting with FMI, DEVS, Modelica, digital twins, event sourcing/branching, provenance and counterfactual systems.
3. Build the evidence-backed comparison matrix.
4. Refine PO-001 and define the minimum formal semantics.
5. Make the novelty and feasibility decision before committing to a large implementation.
6. Update CURRENT_STATE.md after each substantive work session and record the verified commit.

## Status discipline

Every item must be marked proposed, researching, specified, implemented, tested, verified, deferred or rejected. Do not mark a feature complete because code exists; completion requires its acceptance criteria and tests. Record superseding decisions rather than silently changing prior decisions.
