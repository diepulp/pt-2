# Lane 1 Research Directive — Neo4j Semantic-Layer Pattern Extraction

**Status:** Research directive — non-authoritative  
**Date:** 2026-08-28  
**Lane:** 1 — Software Governance Semantic Layer (SGSL)  
**Purpose:** Extract only the Neo4j patterns that can materially inform SGSL design without reopening the Lane 1 architectural direction, replacing the Constitutional / Org Graph substrate, or drifting into generic GraphRAG research.

---

## 1. Research Objective

Conduct one bounded Neo4j pattern-extraction pass focused on the ontology-based semantic-layer model and adjacent graph-grounded agent patterns.

The research question is:

> **Which Neo4j semantic-layer patterns can SGSL reuse for governed context projection, bounded graph retrieval, evidence/provenance, semantic API design, and separation of agent reasoning from ontology-backed meaning?**

The goal is not to determine whether Neo4j should replace the current `MultiDiGraph` substrate.

The goal is to identify reusable architectural patterns that complement the Palantir OSDK / Ontology MCP research already completed for Lane 1.

---

## 2. Why This Research Exists

Palantir OSDK and Ontology MCP provide strong precedent for:

- typed ontology access;
- bounded capability exposure;
- ontology abstraction from consuming agents;
- allowlisted agent-facing tools;
- schema-derived SDK patterns;
- structured validation contracts.

Neo4j appears to provide a complementary precedent focused more directly on:

- ontology-based semantic layers;
- graph-grounded context projection;
- semantic retrieval over relationships;
- agent / substrate separation;
- knowledge-layer architecture;
- graph-backed evidence and traceability.

The research should therefore answer a different question from the Palantir pass.

```text
Palantir OSDK / Ontology MCP
        ↓
How should agents PROGRAMMATICALLY
access ontology capabilities?

Neo4j semantic / knowledge layer
        ↓
How should ontology-backed knowledge
be selected, grounded, traversed,
and presented to agents?

SGSL
        ↓
How should those reusable patterns
be specialized for software-governance
semantics and authority constraints?
```

---

## 3. Primary Source Set

The research team should prioritize the following sources.

### P1 — The Knowledge Layer for Enterprise AI

**URL:**  
https://neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/

**Priority:** Highest

**Extract:**

- responsibilities assigned to the semantic / knowledge layer;
- what belongs in the substrate versus the agent;
- how ontology, data, policy, memory, and traceability are separated;
- how the layer constrains or enriches agent behavior;
- whether the semantic layer is treated as passive retrieval, active interpretation, or both;
- how governance is represented;
- implications for the SGSL principle: thinner agents over a smarter governed substrate.

---

### P2 — How a Neo4j Semantic Layer Makes Your Text-to-SQL Agent Smarter and Cheaper

**URL:**  
https://neo4j.com/blog/agentic-ai/how-a-neo4j-semantic-layer-makes-your-text-to-sql-agent-smarter-and-cheaper/

**Priority:** Highest

**Extract:**

- how the system selects only relevant schema/context rather than exposing everything;
- semantic-search + graph-traversal composition;
- bounded context projection;
- shortest-path or neighborhood-selection patterns;
- how glossary / ontology concepts constrain retrieval;
- how graph-specific operations remain behind an agent-facing capability;
- any explicit refusal, bounding, or result-size discipline relevant to SGSL.

**Primary SGSL mapping:** `query_governance(...)`, `get_evidence(...)`, context projection.

---

### P3 — The Payload: The Semantic Layer, Memory, and the Loop That Fills It

**URL:**  
https://neo4j.com/blog/genai/the-payload-the-semantic-layer-memory-and-the-loop-that-fills-it/

**Priority:** High

**Extract:**

- what information crosses the boundary between agent and semantic layer;
- persistent semantic state versus transient reasoning state;
- evidence / trace payload structure;
- what is written back and by whom;
- how agent learning or memory is prevented from contaminating governed semantic state;
- which parts would be unsafe or premature for SGSL Lane 1 v0.

**Important caveat:**  
Do not import Neo4j memory/self-learning patterns automatically. SGSL constitutional authority remains read-only in Lane 1 v0.

---

### P4 — GraphRAG in Action: From Commercial Contracts to a Dynamic Q&A Agent

**URL:**  
https://neo4j.com/blog/developer/graphrag-in-action/

**Priority:** High

**Extract:**

- graph construction → retrieval function → agent separation;
- how graph capabilities are packaged into bounded retrieval tools;
- what context the agent sees versus what remains internal;
- evidence grounding;
- path / relationship explanation;
- reusable patterns for `get_evidence(...)`.

**Research stance:**  
Treat GraphRAG as an implementation-pattern reference only. SGSL is not being redefined as a RAG system.

---

## 4. Secondary Source Set

Use these only where they answer a specific gap left by the primary sources.

### S1 — Get Started with Neo4j GraphRAG Python Package

**URL:**  
https://neo4j.com/blog/developer/get-started-graphrag-python-package/

**Extract only:**

- Python abstraction boundaries;
- retriever packaging;
- storage/query abstraction;
- how Cypher/graph operations are hidden behind reusable components.

Do not investigate GraphRAG product features unrelated to Lane 1.

---

### S2 — Get Started with GraphRAG: Neo4j's Ecosystem Tools

**URL:**  
https://neo4j.com/blog/news/graphrag-ecosystem-tools/

**Extract only:**

- existing graph-agent tooling that could prevent reinventing generic retrieval plumbing;
- reusable abstractions;
- relevant SDK / package boundaries.

---

### S3 — What Is Agentic RAG? A Developer's Guide

**URL:**  
https://neo4j.com/blog/agentic-ai/what-is-agentic-rag/

**Extract only:**

- agent reasoning loop versus retrieval substrate;
- conditional retrieval patterns;
- separation between orchestration and semantic retrieval.

**Boundary:**  
Do not use this source to reopen Lane 2 architecture.

---

### S4 — A Knowledge Layer for Your Agentic Systems on Google Cloud

**URL:**  
https://neo4j.com/blog/news/knowledge-layer-agentic-systems-google-cloud/

**Extract only:**

- how knowledge-layer capabilities are exposed to external agents;
- MCP/tool exposure patterns;
- whether the graph substrate remains hidden;
- comparison with Palantir Ontology MCP.

---

### S5 — This Week in Neo4j: Ontologies, Agent Memory, GraphRAG and More

**URL:**  
https://neo4j.com/blog/twin4j/this-week-in-neo4j-ontology-agent-memory-graphrag-visualisation-and-more/

**Purpose:** Context/index only.

Use it to identify the ontology-based semantic-layer talk and adjacent references if needed.

Do not treat this roundup as primary architectural evidence where a first-party source exists.

---

## 5. Core Research Questions

The final research artifact must answer these questions explicitly.

### Q1 — Semantic substrate responsibility

What responsibilities does Neo4j place in the ontology / semantic layer that SGSL currently places in:

- the Constitutional Graph;
- semantic services;
- governance rules;
- evidence composition?

Identify alignment and divergence.

### Q2 — Agent/substrate boundary

What does the agent receive?

What remains inside the semantic substrate?

Does Neo4j expose:

- raw graph traversal;
- curated tools;
- context projections;
- semantic objects;
- evidence paths;
- query DSLs?

Compare this directly with SGSL's rule:

> agents consume semantic capabilities, not raw graph topology.

### Q3 — Context projection

How does Neo4j prevent an agent from ingesting the entire graph/schema?

Extract concrete mechanisms for:

- relevance selection;
- bounded traversal;
- neighborhood extraction;
- path selection;
- semantic filtering;
- result ceilings;
- refusal / failure behavior.

Map these to:

```text
query_governance(...)
trace_authority(...)
get_evidence(...)
```

### Q4 — Evidence and explainability

How are graph-derived answers grounded?

Look for:

- relationship paths;
- citations/provenance;
- source nodes;
- supporting subgraphs;
- trace IDs;
- confidence or limitation indicators.

Determine which patterns improve SGSL's structured evidence contract.

### Q5 — Ontology versus memory

How does Neo4j separate:

- stable ontology/schema;
- current knowledge;
- agent memory;
- learned observations;
- conversation state?

Identify any pattern that helps SGSL preserve:

```text
observation ≠ authority
case state ≠ constitutional state
agent memory ≠ ontology mutation
```

Do not assume Neo4j's writeback model is safe for SGSL.

### Q6 — Semantic services versus orchestration

Which Neo4j components answer semantic questions, and which coordinate agents/workflows?

This question is specifically intended to protect the Lane 1 / Lane 2 boundary.

Expected SGSL posture:

```text
Lane 1:
what is known?
what follows?
what evidence supports it?

Lane 2:
what runs next?
how is case state advanced?
when has the workflow converged?
```

Flag any Neo4j architecture that appears to collapse these responsibilities.

### Q7 — API/tool boundary

Compare Neo4j's agent-facing interfaces with Palantir Ontology MCP / OSDK.

Determine whether Neo4j offers any additional reusable pattern for:

- capability allowlisting;
- semantic tool contracts;
- context payloads;
- graph abstraction;
- MCP exposure;
- query result schemas.

### Q8 — What SGSL should explicitly NOT copy

For every relevant Neo4j pattern, classify whether it introduces unacceptable Lane 1 behavior such as:

- autonomous ontology mutation;
- free-form graph exploration;
- uncontrolled memory writeback;
- RAG-centric semantics replacing governance evaluation;
- probabilistic conclusions where deterministic constraints are available;
- coordination logic leaking into the semantic layer.

---

## 6. Required Classification Framework

Every extracted pattern must use the same anti-reinvention classification used in the Palantir research.

For each pattern record:

```text
PATTERN
What is the reusable mechanism?

SOURCE
Where is it documented?

CLASSIFICATION
- generic semantic-layer plumbing
- reusable semantic-layer policy pattern
- SGSL-specific / no direct analogue
- false friend / not applicable

RECOMMENDATION
- adopt
- adapt
- adopt intent only
- defer
- reject

LANE 1 CONCERN
Which SGSL component does it inform?
```

---

## 7. Required Comparison Matrix

The final artifact must include a consolidated matrix with at least these columns:

| Pattern | Neo4j mechanism | Palantir analogue | SGSL classification | Recommendation | SGSL target |
|---|---|---|---|---|---|

Target SGSL areas should include where applicable:

- `query_governance`;
- `evaluate_seam`;
- `get_evidence`;
- `trace_authority`;
- structured finding schema;
- context projection;
- result bounds;
- evidence/provenance;
- public capability allowlist;
- storage abstraction;
- Lane 1 / Lane 2 boundary.

---

## 8. Explicit Anti-Drift Rules

This research does **not** authorize:

- migrating from NetworkX `MultiDiGraph` to Neo4j;
- adopting Neo4j GraphRAG;
- introducing embeddings/vector search into Lane 1;
- adding RAG as a requirement;
- embedding an LLM inside SGSL;
- building a memory subsystem;
- allowing automatic ontology mutation;
- changing the `e3` exemplar scope;
- expanding SGSL into Lane 2 coordination;
- replacing existing Palantir pattern extraction;
- designing production infrastructure.

If a source suggests one of these directions, record it only as:

```text
adjacent pattern — out of Lane 1 v0 scope
```

unless it directly demonstrates a reusable architectural principle.

---

## 9. Research Stopping Rule

Stop the Neo4j investigation when the team can answer:

1. What semantic-layer responsibilities can be reused?
2. What bounded-context projection mechanisms are useful?
3. What evidence/provenance patterns improve SGSL?
4. What does Neo4j add beyond the completed Palantir research?
5. What SGSL responsibilities remain genuinely specific to software governance?

Do not continue general Neo4j research after these questions are answered.

This is intended to be the final broad external-pattern pass before SGSL v0 contract design.

---

## 10. Expected Deliverable

Produce:

```text
LANE-1-NEO4J-SEMANTIC-LAYER-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md
```

**Standing:** non-authoritative reference / compass.

Recommended sections:

1. Method and source-confidence notes
2. Neo4j pattern catalog
3. Palantir ↔ Neo4j ↔ SGSL comparison
4. Consolidated reuse matrix
5. Recommended Lane 1 contract adjustments
6. Confirmed anti-patterns / false friends
7. Open gaps
8. Final implementation implications

The artifact should be locally durable and contain citations to the source URLs used.

Do not require live web access during later PRD/EXEC authoring to recover the research judgment.

---

## 11. Success Criterion

The research succeeds if it makes the following boundary clearer:

```text
PALANTIR
teaches us how ontology capabilities
can be typed and exposed safely.

NEO4J
teaches us how ontology-backed meaning
can select and ground relevant context.

SGSL
adds the software-governance semantics
and authority discipline specific to d3lt.
```

The research fails if it merely produces a survey of Neo4j features.

---

## Governing Question

> **What can SGSL borrow from Neo4j's ontology-based semantic-layer architecture so that agents receive the smallest governed, evidence-backed context necessary to reason correctly — without exposing raw graph mechanics or moving coordination into Lane 1?**
