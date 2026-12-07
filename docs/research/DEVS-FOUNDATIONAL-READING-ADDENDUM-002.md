# DEVS Foundational Literature — Full-Text Reading Addendum

**Date:** 2026-12-07  
**Status:** Partial primary-source audit; foundational-literature closure remains open.

## 1. Scope and evidence standard

This addendum distinguishes full text actually read from bibliographic records, abstracts and later summaries. It does not treat an abstract or a later retrospective as a substitute for a foundational paper.

## 2. Primary works read in full during this pass

### 2.1 Kim and Zeigler (1987), “The DEVS Formalism: Hierarchical, Modular Systems Specification in an Object Oriented Framework”
- Venue: Proceedings of the 1987 Winter Simulation Conference, pp. 559–564.
- Full 6-page paper examined.
- Describes DEVS-Scheme, a PC-Scheme/SCOOPS object-oriented realization.
- Separates model classes from processor classes: atomic/coupled model objects and simulator/coordinator/root-coordinator objects.
- Atomic model variables correspond to internal transition, external transition, output and time-advance functions.
- Coupled models are built from component models and communication links; recursive specification relies on closure under coupling.
- Kernel-model subclasses include broadcast, hypercube and cellular patterns; supports fixed and variable structure cell spaces.
- Isomorphism is defined structurally for atomic models (state variables and transition/output functions) and coupled models (component correspondence and coupling correspondence).
- Relevance: executable model objects, hierarchical composition, runtime/model separation, reusable model classes and structural equivalence are established prior art by 1987.
- Limitation: this is an implementation paper, not a complete treatment of the 1984 formal theory or 1976 foundational book.

### 2.2 Concepcion and Zeigler (1988), “DEVS Formalism: A Framework for Hierarchical Model Development”
- Venue: IEEE Transactions on Software Engineering 14(2), pp. 228–241. DOI 10.1109/32.4640.
- Full 14-page paper examined.
- Presents a distributed simulation methodology: formalize the model, transform to abstract simulators, design synchronization/intercommunication, then map to distributed hardware.
- Formalizes atomic component state including sequential state and elapsed time; internal and external transitions; output function; time advance.
- Introduces generic components for synchronizer, delay, abstractor, projector, selector and replicator to model timing and event collection/distribution.
- Defines extended multicomponent DEVS with component set, generic-component set, inputs, outputs and selection/tie-breaking.
- Gives coupling classifications and establishes that the extended components/couplings remain within the DEVS framework.
- Relevance: interface/coupling specification, distributed synchronization, hierarchical model composition and abstract-simulator architecture are long-established. The paper explicitly treats omitted I/O relationships as a source of implementation errors.
- Limitation: the paper extends and applies the theory; it does not replace Zeigler's primary 1976/1984 theory sources.

### 2.3 Chow (1996), “Parallel DEVS: A Parallel, Hierarchical, Modular Modeling Formalism and its Distributed Simulator”
- Venue: Transactions of the Society for Computer Simulation International 13(2), pp. 55–67 (June 1996).
- Full 13-page paper examined.
- Reviews Classic DEVS and the select-function/tie-breaking issue for simultaneous internal events and internal/external collisions.
- Introduces Parallel DEVS with a confluent transition function and bags of simultaneous inputs.
- Defines INT, EXT, CONF and UN component classes at a transition instant; outputs are generated before associated transitions; external event bags are collected before state updates.
- Demonstrates closure under coupling and hierarchical consistency; constructs a parallel abstract simulator using simulators, coordinators, messages, event counts and synchronization.
- Shows a two-pipe collision example where sequential tie-breaking can lose a job, while confluent semantics resolve the collision without an extra transitory state.
- Discusses distributed mappings, processor assignment and dynamically partitioned large cellular/ecosystem models.
- Relevance: simultaneous-event semantics, distributed scheduling, closure and hierarchical consistency are established. Any SOMNIA event ordering or checkpoint model must preserve runtime event bags, imminent set, elapsed times, pending messages and coordinator state.
- Limitation: this does not specify a portable cross-runtime checkpoint interchange format.

## 3. Primary works not read in full

### 3.1 Zeigler (1976), Theory of Modelling and Simulation
- Bibliographic metadata and table of contents verified: Wiley, 1976, 435 pages, ISBN 0-471-98152-4.
- Google Books indicates preview-only access; Open Library identifies preview-only availability and an Internet Archive record, but archive retrieval did not yield book text in this environment.
- The full book has NOT been read. In particular, chapters on discrete-event models, hierarchy of system specifications, preservation relations and the modeling/simulation framework require a lawful full-text copy.

### 3.2 Zeigler (1984), “Theory of Discrete Event Specified Models: Modularity, Hierarchy, Experimental Frames”
- Verified metadata: International Journal of General Systems 10(1), pp. 57–84; DOI 10.1080/03081078408934871.
- Publisher page provides abstract and references; full PDF endpoint was inaccessible.
- A ResearchGate page labelled with this title returned a different 2019 book-chapter PDF (“Framework for Modeling and Simulation”), not the 1984 article. It was rejected as a misattributed/non-matching full text.
- The article has NOT been read in full. It must be acquired from Taylor & Francis, a university library or the author.

### 3.3 Zeigler (1987), “Hierarchical, modular discrete-event modelling in an object-oriented environment”
- Verified metadata: Simulation 49(5), pp. 219–230; DOI 10.1177/003754978704900506.
- Publisher page provides abstract and references but marks the article restricted.
- This journal article has NOT been read in full. Do not confuse it with Kim and Zeigler's fully read 1987 Winter Simulation Conference paper.

### 3.4 Zeigler, Praehofer and Kim (2000), Theory of Modeling and Simulation, 2nd edition
- Contents and bibliographic metadata verified; selected later DEVS formalism chapters have been used as secondary/contextual references in prior review.
- The complete book has NOT been read in full during this pass.

## 4. Corrected reading conclusion

The full-text works read here strengthen the prior-art finding: hierarchical modular executable models, model/simulator separation, formal coupling, distributed scheduling, event collision semantics and reusable object-oriented model classes all predate SOMNIA by decades.

The requested complete reading of remaining foundational DEVS literature is not complete. The blockers are lawful full-text access to the 1976 book, 1984 journal article, 1987 Simulation article and the complete 2000 edition. No claims of full foundational coverage should be made until these are obtained and read.

## 5. Sources
- Kim & Zeigler 1987 WSC proceedings: https://repository.lib.ncsu.edu/bitstreams/91ce2cbe-12bc-454f-ac0f-6a5ee5a9c7b9/download
- Concepcion & Zeigler 1988 DOI: https://doi.org/10.1109/32.4640
- Chow 1996 PDF: https://www.bgc-jena.mpg.de/~twutz/devsbridge/pub/chow96_parallelDEVS.pdf
- Zeigler 1976 book record: https://openlibrary.org/books/OL5210962M/Theory_of_modelling_and_simulation
- Zeigler 1984 publisher record: https://doi.org/10.1080/03081078408934871
- Zeigler 1987 journal record: https://doi.org/10.1177/003754978704900506
