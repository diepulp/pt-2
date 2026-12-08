# Architectural Research Directive — Semantic Substrate & Harness Augmentation

**Status:** Research directive / pre-architecture inquiry  
**Purpose:** Map the existing d3lt semantic-governance and agentic harness onto established industry patterns, identify reuse opportunities, and recommend the smallest evidence-backed augmentation path.  
**Posture:** Research before architecture. Reuse before invention. No implementation authorization.

## 1. Intellectual Core

Recent e3 / Loyalty Phase-6 failure forensics indicate that the immediate problem is not merely an under-informed remediation seam. The current workflow can reach **local semantic and architectural coherence while remaining globally inconsistent with adjacent and orthogonal bounded contexts**. Semantic collisions, ownership creep, sideways/downstream scope movement, and writer-versus-author evidence conflation were discovered only after substantial local governance had already formed.

The working hypothesis is therefore:

> **The harness lacks a sufficiently normalized, machine-accessible semantic substrate against which global coherence can be checked before governance is frozen.**

Do **not** assume that this requires a new knowledge-graph platform. d3lt already contains machinery that may represent substantial portions of the needed architecture: SIGP, SRL, the organism/constitutional graph, SGSL, the EXEC-095/096 semantic mediation work, Lane 2 coordination, provenance/evidence contracts, and implementation-analysis tooling.

The research task is to determine whether these are fragments of one architecture that should now be consolidated and augmented using established industry patterns.

The domain-specific problem should remain narrow:

> **How do SIGP discoveries become governed, structured semantic declarations, and how are those declarations reconciled with observed implementation reality without confusing either one for the other?**

Everything downstream—graph storage, constraint validation, code indexing, temporal knowledge representation, hybrid retrieval, GraphRAG, generated SDKs—should be treated as a reuse candidate before custom machinery is proposed.

---

## 2. Why This Inquiry Exists

The Phase-6 integrity hold established that the current single-agent/local-evidence workflow cannot reliably prove that a locally coherent ruling is globally coherent with the application's existing semantic and service graph.

The failure corpus includes, among others:

- canonical vocabulary collisions (`settled`, `projection`, `eligibility`, `complete`);
- viewpoint-relative terminology (`abandoned`, `upstream`, `operator`, `final`);
- accidental transfer of semantic ownership across bounded contexts;
- sideways effects on sibling writers and shared persistence policy;
- downstream consumer redesign escaping the declared seam;
- conflation of physical table writers with semantic authors;
- semantic dependencies reaching Visit, Rating Slip, Casino, Finance, consumers, and other contexts outside the nominal Loyalty seam.

The adopted exemplar discipline already makes SIGP semantic integrity a precondition for cross-context exemplars. The observed failures therefore raise a more fundamental question than how to repair one exemplar:

> **Do we possess a coherent semantic model from which a trustworthy exemplar boundary can be cut?**

The research must test this proposition rather than presuppose it.

---

## 3. Existing d3lt Machinery to Assess

Review the current repository and supplied artifacts before recommending new architecture. At minimum map:

### Semantic discovery and canon
- SIGP and its actual current capabilities;
- SRL / `SEMANTIC_RESPONSIBILITY_LAYER`;
- Service Responsibility Matrix / service ownership canon;
- relevant ADR/PRD/RFC semantic authority artifacts;
- exemplar-slice discipline and its SIGP precondition.

### Graph and semantic mediation
- organism / constitutional graph;
- SGSL Lane 1;
- PRD/EXEC-095 semantic mediation operations;
- EXEC-096 assembler / `semantic_mediation(subject, seam_id)` and its typed result envelope;
- provenance, evidence, authority-status, contested-state, and human-decision semantics;
- known graph mutation gap and the rule that execution/coordination does not implicitly acquire authority to mutate governance truth.

### Agentic coordination
- Lane 2 execution graph and independent evidence lanes;
- contradiction preservation;
- human interrupt / adjudication boundaries;
- proof external to executor;
- e3 dual-swim-lane experiment and its blast-radius requirements.

### Failure fixtures
- Phase-6 semantic-and-scope integrity audit;
- Phase-6 fail-hold disposition;
- the frozen integrity fixture/oracle derived from those failures;
- ADR-068/e3 forensic findings and any later failure reports supplied to the research team.

### Implementation reality
- GitNexus or equivalent repository topology tooling already present/considered;
- static-analysis capabilities;
- DB/catalog introspection;
- event/outbox topology;
- RPC/service/API relationships;
- current provenance from implementation facts to repository revision.

Do not infer capabilities from artifact names. Distinguish **implemented**, **specified**, **prototyped**, **planned**, and **historical** machinery.

---

## 4. External Patterns and Technologies to Review

The following are starting references, not mandated selections.

### Palantir Ontology / OSDK
- Ontology architecture: https://www.palantir.com/docs/foundry/architecture-center/ontology-system
- Ontology SDK: https://www.palantir.com/docs/foundry/ontology-sdk

Investigate especially:
- ontology as an operational semantic layer rather than a glossary;
- separation of ontology language, engine, and toolchain;
- ontology-as-code / generated typed interfaces;
- applications and agents consuming ontology through stable APIs rather than graph internals.

### W3C OWL and SHACL
- OWL 2 Primer: https://www.w3.org/TR/owl2-primer/
- SHACL: https://www.w3.org/TR/shacl/

Investigate especially:
- ontology/schema versus instance/data graph;
- machine-reasonable semantic relationships;
- deterministic graph constraints and validation reports;
- whether SHACL-like constraint semantics can inform d3lt gates without requiring adoption of RDF/OWL infrastructure.

### OpenSPG / KAG
- OpenSPG: https://github.com/OpenSPG/openspg

Investigate especially:
- domain-model-constrained knowledge construction;
- explicit semantic modeling before graph population;
- rule/inference mechanisms;
- whether its pattern maps to SIGP → structured semantic canon → governed graph construction.

### Graphiti
- Graphiti: https://github.com/getzep/graphiti

Investigate especially:
- temporal facts and validity intervals;
- provenance/episode linkage;
- incremental graph updates;
- prescribed ontology/schema;
- separation of current, historical, and superseded knowledge.

### Sourcegraph / SCIP
- Precise Code Navigation: https://sourcegraph.com/docs/code-navigation/precise-code-navigation
- SCIP project/specification: https://github.com/sourcegraph/scip

Investigate especially:
- compiler/language-derived implementation relationships;
- definitions, references, dependency and impact analysis;
- using deterministic code intelligence rather than LLM inference for implementation topology.

### Code-Graph-RAG
- Repository: https://github.com/vitali87/code-graph-rag

Investigate especially:
- repository → AST/static analysis → code graph → agent query pattern;
- static versus runtime relationships;
- what can be reused conceptually instead of building custom repository graph extraction.

### Microsoft GraphRAG
- Overview: https://microsoft.github.io/graphrag/
- Architecture: https://microsoft.github.io/graphrag/index/architecture/
- Bring Your Own Graph: https://microsoft.github.io/graphrag/index/byog/
- Query overview: https://microsoft.github.io/graphrag/query/overview/

Investigate especially:
- GraphRAG as **downstream retrieval over an established graph**, not authority for canonical semantic extraction;
- BYOG integration;
- local/global/DRIFT retrieval;
- community summaries as derived, non-authoritative knowledge.

### Neo4j GraphRAG
- GraphRAG Python: https://neo4j.com/docs/neo4j-graphrag-python/current/
- Knowledge Graph Builder: https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_kg_builder.html

Investigate especially:
- schema-constrained KG construction;
- vector/full-text/graph hybrid retrieval;
- Neo4j as possible infrastructure rather than architectural authority.

Search beyond these references where necessary. Prefer standards, primary documentation, maintained OSS repositories, and peer-reviewed or technically authoritative material over vendor marketing summaries.

---

## 5. Questions the Research Must Answer

### A. Diagnose the actual missing layer

1. Do the Phase-6 failures primarily demonstrate:
   - incomplete ontology;
   - adequate semantics but inadequate retrieval;
   - incomplete implementation topology;
   - defective governance procedure;
   - insufficient global constraint validation;
   - or a combination?

Map each known failure to the capability that would have prevented or surfaced it earlier.

2. Could better retrieval over existing canon have caught the failures without introducing a richer ontology?

3. Are we mistaking contradictory application architecture for inadequate semantic representation? Identify cases where no representation improvement can substitute for an actual architectural ruling.

### B. Determine what d3lt has already built

4. Is the organism graph already an ontology, a partial ontology, a constitutional projection, or something else? Use an explicit ontology definition and identify missing properties rather than reasoning from the word `graph`.

5. Was EXEC-096 directionally the correct machine-access boundary? Could its typed semantic mediation pattern remain the consumer-facing API over a richer substrate, or is it inherently governance-specific?

6. Does SIGP already constitute an ontology-induction protocol? What does it actually discover today versus what we are now asking it to discover?

7. What is SRL today: prose canon, semantic schema, governance registry, lint vocabulary, or a mixture? Which responsibilities should survive?

### C. Evaluate structured semantic canon

8. Should SRL evolve toward an **ontology-as-code / structured semantic declaration format** from which some or all of the following are generated or projected?
   - human-readable SRL documentation;
   - ontology graph nodes and edges;
   - deterministic semantic constraints;
   - SGSL types/interfaces;
   - lint rules;
   - aliases and forbidden terminology;
   - provenance/authority metadata.

Compare this against keeping prose authoritative and projecting it into a graph. Explicitly analyze dual-authority and synchronization failure modes.

9. What should constitute semantic authority? There must not be several independently authoritative representations of the same meaning.

### D. Determine the graph architecture

10. What is the minimum ontology/semantic graph schema capable of detecting the frozen Phase-6 failure corpus before human ratification?

Work backward from the fixture rather than designing a generic enterprise ontology.

11. Should semantic canon and implementation reality occupy:
   - one graph with typed/authority-separated relations;
   - separate linked graphs;
   - an authoritative ontology graph with derived implementation projections;
   - another architecture?

12. How should canonical semantic identity map to code, tables, RPCs, events, documents, tests, and bounded contexts?

13. How should temporal validity work? Semantic truth changes through governed supersession; implementation truth changes through commits/deployments. Determine whether temporal/provenance patterns such as Graphiti's are required now or merely anticipated.

### E. Determine validation and mutation semantics

14. Can Phase-6 integrity checks be represented as deterministic graph constraints in a SHACL-like model? Identify which checks are mechanical and which remain judgment-tier.

15. Define a machine-testable notion of **semantic closure**. Avoid requiring an impossible globally perfect ontology. Consider unresolved references, contested nodes, unknown ownership, class ambiguity, provenance gaps, and explicitly open frontiers.

16. Does every bounded context require SIGP/SRL induction, or can induction proceed by semantic dependency frontier until closure? Test rather than assume.

17. What is the lawful mutation path?

```text
finding
→ evidence
→ contradiction / proposed semantic change
→ human adjudication where required
→ authoritative mutation
→ dependent invalidation
→ graph/projection regeneration
→ SGSL reevaluation
→ downstream reconciliation
```

Identify which existing machinery can implement each transition and where new capability is actually required.

### F. Bound GraphRAG correctly

18. After a governed ontology exists, what work remains for GraphRAG?

Separate:
- exact deterministic graph queries;
- semantic/vector retrieval;
- implementation dependency traversal;
- documentary evidence retrieval;
- global/community discovery;
- generative synthesis.

19. Which GraphRAG capabilities can consume a Bring-Your-Own-Graph model so d3lt does not delegate semantic authority to LLM extraction?

20. What information may be derived/inferred by retrieval machinery, and how must derived knowledge be marked so it cannot silently become canon?

### G. Challenge the entire proposition

21. Could a structured SRL compiler + deterministic linter solve most of the observed problem without a graph database?

22. Could the existing organism graph simply be expanded rather than introducing another semantic graph?

23. What evidence would falsify the ontology-substrate hypothesis?

24. Are we at risk of encoding today's architectural defects into a highly structured graph? What admission process prevents that?

25. What is the smallest next experiment that distinguishes the credible architecture alternatives?

---

## 6. Required Research Posture

### Reuse before invention

Assume existing machinery is reusable until evidence shows otherwise. Assume established standards and OSS patterns are preferable to custom infrastructure when they satisfy the authority and integrity requirements.

### Authority preservation

Retrieval, extraction, inference, embeddings, community summaries, and LLM-generated relationships do not become canonical merely because they are represented in a graph.

### Evidence before recommendation

Every architecture recommendation must trace to:
1. an observed d3lt failure or requirement;
2. an existing d3lt capability that does or does not address it;
3. an external pattern/technology that has demonstrably solved the corresponding mechanism.

### No architecture by analogy alone

Palantir, OWL/SHACL, OpenSPG, Graphiti, SCIP, Neo4j, Microsoft GraphRAG, and other systems are reference patterns. Their existence is not evidence that their full architecture belongs in d3lt.

### Keep the semantic and implementation planes distinguishable

A code site existing does not make it semantically authoritative. A semantic declaration does not prove that implementation conforms to it.

### Preserve contested truth

The system must be capable of representing unresolved contradiction without prematurely collapsing it into one canonical fact.

---

## 7. Required Deliverables

### Deliverable 1 — Current-State Architecture Map

Map existing machinery and actual information flow:

```text
SIGP
SRL
organism graph
SGSL
EXEC-095/096
Lane 2
implementation analysis
failure fixtures
agents
```

For every component state:
- responsibility;
- knowledge represented;
- source of authority;
- machine accessibility;
- mutation model;
- provenance model;
- current implementation status;
- overlap with other components.

### Deliverable 2 — Failure-to-Capability Matrix

For every frozen Phase-6 failure:

```text
failure
→ root failure class
→ capability that should detect it
→ existing d3lt mechanism
→ gap
→ industry pattern available for reuse
```

This is the primary anti-overengineering artifact.

### Deliverable 3 — Pattern-Reuse Matrix

For each external architecture/technology reviewed:

```text
mechanism solved
fit to d3lt
existing equivalent
reuse candidate
integration cost
new authority introduced?
risks
recommendation: reuse / borrow pattern / reject / defer
```

### Deliverable 4 — Architecture Alternatives

Produce at least three credible alternatives, including:

- expand the existing organism graph;
- structured ontology source + constitutional projection + implementation graph;
- unified typed knowledge graph with authority-separated relation classes;
- any materially simpler alternative discovered during research.

For each compare:
- semantic authority;
- duplication of truth;
- mutation path;
- temporal/provenance behavior;
- SGSL compatibility;
- Lane 2 compatibility;
- Phase-6 detection capability;
- operational complexity;
- migration cost.

Do **not** rank alternatives by intuition. State evidence, tradeoffs, and falsifying tests.

### Deliverable 5 — Minimum Next Experiment

Design the smallest falsifiable experiment capable of distinguishing the leading alternatives.

The frozen Phase-6 corpus should be treated as an adversarial oracle. The candidate substrate must receive pre-audit artifacts and independently surface the known semantic collisions, ownership violations, category conflations, and scope crossings without being seeded with the answers.

The experiment must identify what would count as failure of the semantic-substrate hypothesis.

### Deliverable 6 — Phase-6 Resume Criterion

Recommend the minimum demonstrated capability required before the Loyalty Phase-6 governance hold can safely be reconsidered.

Do not require a complete enterprise ontology unless the evidence demonstrates that dependency-frontier induction cannot reach sufficient closure.

---

## 8. Explicit Non-Goals

This research does **not** authorize:

- standing up Neo4j or another graph database;
- adopting OWL/RDF/SHACL wholesale;
- implementing GraphRAG;
- replacing SRL;
- expanding the organism graph;
- rewriting SGSL/EXEC-096;
- implementing a new agent framework;
- mass-inducting every service into a new ontology;
- resuming Phase 6;
- resolving the frozen semantic findings.

Those are possible consequences of the research, not assumptions embedded in it.

---

## 9. Working Architecture Hypothesis — To Be Falsified

The current hypothesis is:

```text
Human governance
      │
      ▼
SIGP semantic induction
      │
      ▼
Structured semantic declarations
      │
      ├──────────────► human-readable SRL projection
      │
      ▼
Governed ontology graph
      │
      ├──────────────► deterministic semantic constraints
      │
      ├──────────────► constitutional / organism projection
      │                       │
      │                       ▼
      │                     SGSL
      │                       │
      │                       ▼
      │              semantic_mediation()
      │
      └──────── identity mapping ────────┐
                                         ▼
                                Implementation Graph
                               code / DB / RPC / event
                                         │
                     ┌───────────────────┴───────────────────┐
                     ▼                                       ▼
              deterministic traversal                GraphRAG/retrieval
                     │                                       │
                     └───────────────────┬───────────────────┘
                                         ▼
                                      agents
                                         │
                                         ▼
                                  Lane 2 coordination
```

This is **not the target architecture**. It is a research hypothesis.

The expert team must actively attempt to disprove it, simplify it, or demonstrate that existing machinery already implements enough of it that only a narrow augmentation is required.

---

## 10. Decision Principle

The inquiry succeeds if it narrows the next architectural move—not if it produces the most sophisticated ontology design.

The desired outcome is the smallest coherent answer to:

> **What must d3lt add, restructure, or expose so that agents can reason against a governed, machine-accessible semantic model and reliably compare that model with implementation reality before local decisions become globally inconsistent?**

The system should build only the d3lt-specific semantic governance that cannot be borrowed. Everything else should be reused, projected, generated, or integrated where practical.
