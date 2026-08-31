# Lane 1 Reference Architecture — Ontology-Based Semantic Layer for Software-Governance Agents

**Status:** Provisional reference architecture / pattern survey  
**Date:** 2026-08-17  
**Lane:** 1 — Semantic mediation  
**Working identity:** Ontology-Based Semantic Layer for Software-Governance Agents  
**Predecessor:** Constitutional Graph Steward / org-graph prototype  
**Purpose:** Translate the Steward prototype into a bounded, programmatically invocable semantic layer without broadening its governance authority or coupling it to the future execution-graph coordination plane.

---

## 1. Identity Adjustment

The original "neurosymbolic mediation layer" framing is directionally useful but too broad for the immediate engineering problem.

The narrower and more accurate identity is:

> **An ontology-based semantic layer for software-governance agents.**

The layer mediates between:

- agent reasoning;
- the constitutional / org graph;
- deterministic governance rules;
- current implementation evidence;
- machine-readable governance conclusions.

It does **not** need to contain an LLM internally.

The "neural" reasoning can remain in the consuming agent. Lane 1 itself should initially be a mostly symbolic, deterministic semantic substrate with a bounded programmatic interface.

The architecture therefore becomes:

```text
software-governance agent
        │
        │ semantic request
        ▼
ONTOLOGY-BASED SEMANTIC LAYER
        │
        ├── governed query
        ├── deterministic evaluation
        ├── evidence trace
        └── bounded recommendation
        │
        ▼
constitutional / org graph
+ governance rules
+ admitted implementation observations
```

This naming avoids prematurely implying a generalized hybrid-AI architecture while preserving the essential mediation role.

---

## 2. Problem Being Solved

The current Steward prototype has useful symbolic machinery but weak integration characteristics.

Its effective flow is:

```text
MultiDiGraph
    ↓
steward_report.py
    ↓
terminal output
    ↓
static prose artifact
```

The resulting ruling is useful to a human reader, but its capability is barricaded behind a reporting surface.

Other agents cannot reliably:

- query governance state on demand;
- request evidence for a claim;
- ask for a seam evaluation;
- challenge a ruling with newly admitted evidence;
- inspect why a result was reached through a stable machine contract;
- use the output as execution state;
- invoke the capability repeatedly inside a larger coordination workflow.

Lane 1 exists to make the semantic substrate **programmatically reachable** while preserving the Steward's existing governance boundaries.

---

## 3. Reference Pattern A — Ontology-Based Semantic Layer

### Industry precedent

Neo4j's recent "knowledge layer" / ontology-driven semantic-layer work describes a governed substrate that provides agents and applications with a consistent map from raw data and systems to the domain concepts and relationships they represent.

The reusable principle is:

> **Move meaning and relationship structure into an explicit semantic substrate instead of requiring each agent to reconstruct meaning independently.**

For Lane 1, the equivalent is not enterprise customer/product semantics. It is software-governance semantics:

```text
ADR ──governs──► meaning
bounded context ──owns──► fact
producer ──authors──► fact
consumer ──depends_on──► meaning
implementation site ──implements / bypasses──► decision
control ──enforces──► invariant
```

### Design requirements derived from the pattern

1. The semantic layer must present **canonical concepts**, not raw graph mechanics.
2. Agent-facing queries should use governance vocabulary.
3. Context retrieval should be relationship-aware rather than document-list retrieval.
4. Semantic meaning should remain stable even if the underlying graph technology changes.
5. The graph should be treated as a governed substrate, not merely as agent memory.

### Lane 1 implication

The semantic API should expose questions such as:

```text
What governs this seam?
What authority is ratified?
Which implementation site conforms?
What evidence supports that conclusion?
Which controls are absent?
```

It should not primarily expose:

```text
neighbors(node)
edges(node)
descendants(node)
raw networkx traversal
```

---

## 4. Reference Pattern B — Ontology as a Tool Surface

### Industry precedent

Palantir's Ontology MCP pattern exposes ontology resources, query functions, and predefined actions as tools that agents can discover and invoke.

The reusable principle is:

> **Agents should interact with semantic resources through bounded capabilities rather than unrestricted storage access.**

This is directly applicable to the current MultiDiGraph concern.

### Recommended Lane 1 surface

A minimal API family:

```python
query_governance(subject, scope=None)
evaluate_seam(seam_id, evidence_refs=None)
get_evidence(claim_id=None, seam_id=None)
trace_authority(subject)
check_conformance(subject, implementation_ref=None)
```

Possible later additions:

```python
list_applicable_invariants(subject)
explain_ruling(ruling_id)
request_required_evidence(question)
```

### Anti-pattern

Do not expose this as the public agent contract:

```python
graph.nodes
graph.edges
nx.descendants(...)
nx.shortest_path(...)
```

Raw graph traversal remains internal implementation machinery.

### Why

Unrestricted graph access would allow consuming agents to:

- invent their own traversal semantics;
- mistake topology for authority;
- infer governance from path frequency or proximity;
- bypass lifecycle rules;
- couple themselves to NetworkX / MultiDiGraph;
- make future graph-engine replacement unnecessarily breaking.

The semantic layer must remain the mediation boundary.

---

## 5. Reference Pattern C — SHACL-Style Constraint Validation

### Industry precedent

W3C SHACL separates:

```text
data graph
+
shapes / constraints graph
↓
validation
↓
structured validation report
```

SHACL's exact RDF technology is not required for Lane 1.

The reusable design pattern is the separation of:

1. facts being evaluated;
2. rules / constraints;
3. deterministic validation;
4. structured results.

### Lane 1 analogue

```text
constitutional graph
+
implementation observations
+
governance constraints
↓
semantic evaluation
↓
structured governance report
```

### Recommended report semantics

A seam evaluation should resemble a validation result more than prose:

```yaml
evaluation:
  subject: e3
  conforms: false

  findings:
    - rule: authoritative_site_must_be_ratified
      severity: blocking
      status: violated
      evidence_refs:
        - adr-039
        - edge-e3
      conclusion: authority remains contested

    - rule: single_canonical_computation
      severity: blocking
      status: violated
      evidence_refs:
        - rpc_close_rating_slip
        - mint_points_rpc
      conclusion: competing computation path remains

  human_decision_required: true
  next_capability: authority_resolution
```

### Key lesson

The output should distinguish:

- **fact**;
- **constraint**;
- **violation**;
- **evidence**;
- **permitted conclusion**.

This structure is stronger than one prose paragraph that blends all five.

---

## 6. Reference Pattern D — Ontology-Derived API Abstraction

### Industry precedent

OBA (Ontology-Based APIs) demonstrates an architectural pattern in which ontology-backed knowledge is exposed through conventional API contracts such as REST/OpenAPI/JSON so consumers do not need to understand RDF or SPARQL.

The reusable principle is:

> **Ontology technology should not leak into consumer contracts.**

### Lane 1 implication

The first implementation may remain a Python module.

The semantic contract should nevertheless be transport-neutral.

For example:

```python
result = semantic_layer.evaluate_seam("e3")
```

could later become:

```text
MCP tool
REST endpoint
local RPC
workflow node
CLI invocation
```

without changing the semantic result model.

### Design requirement

Define schemas independently from Python object internals.

Use machine-readable DTOs / JSON schemas for:

- requests;
- evidence references;
- findings;
- rulings;
- errors;
- unsupported questions.

---

## 7. Reference Pattern E — Ontology-to-Tools Compilation

### Industry precedent

Recent research on ontology-to-tools compilation explores generating constrained executable tool interfaces from ontology semantics so that agents must operate through semantically valid actions rather than relying on post-hoc correction.

This is relevant but **not an entry-slice requirement**.

### Reusable long-term idea

Future Lane 1 evolution might derive agent-visible tools from governance vocabulary:

```text
ontology concept:
  authority decision

generated capability:
  query_authority(subject)

ontology relation:
  governed_by

generated capability:
  trace_governance(subject)
```

### Containment

Do not build automatic ontology-to-tool compilation in Lane 1 v0.

The initial semantic tool surface should be manually curated around the Loyalty exemplar.

This reference is valuable as confirmation that the abstraction has a broader precedent, not as permission to generalize immediately.

---

## 8. Core Architectural Separation

Lane 1 should distinguish five components.

```text
┌─────────────────────────────────────────────┐
│ 1. AGENT-FACING SEMANTIC API                │
│    stable concepts / typed contracts        │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ 2. SEMANTIC SERVICES                         │
│    governance queries                       │
│    seam evaluation                          │
│    conformance checks                       │
│    evidence trace composition               │
└──────────────────────┬──────────────────────┘
                       ▼
┌─────────────────────────────────────────────┐
│ 3. GOVERNANCE RULE / CONSTRAINT ENGINE       │
│    lifecycle rules                          │
│    authority firewall                       │
│    permitted inference rules                │
│    validation predicates                    │
└─────────────┬───────────────────┬───────────┘
              ▼                   ▼
┌──────────────────────┐  ┌──────────────────────┐
│ 4. CONSTITUTIONAL    │  │ 5. IMPLEMENTATION   │
│    GRAPH             │  │    OBSERVATIONS      │
│    MultiDiGraph      │  │    admitted evidence │
└──────────────────────┘  └──────────────────────┘
```

The agent-facing API must not know whether component 4 is implemented in:

- NetworkX;
- Neo4j;
- RDF;
- a relational graph representation;
- another graph engine.

That is an internal decision.

---

## 9. Semantic API Families

The public semantic surface should be divided by intent.

### 9.1 Query — "What is known?"

Examples:

```python
query_governance(subject)
trace_authority(subject)
get_evidence(...)
```

These operations retrieve governed facts and paths.

They do not make a remediation decision.

---

### 9.2 Evaluate — "What follows under current rules?"

Examples:

```python
evaluate_seam(seam_id)
check_conformance(subject, implementation_ref)
```

These apply deterministic governance constraints to admitted evidence.

They may return:

```text
conformant
non_conformant
contested
insufficient_evidence
unsupported_scope
```

---

### 9.3 Recommend / Route — "What capability is legitimately needed next?"

Examples:

```text
human_authority_resolution
implementation_evidence_required
domain_authority_review
no_further_action
```

This family must remain **advisory**.

Lane 1 identifies the required capability.

Lane 2's coordination plane decides how to schedule it.

---

## 10. Proposed Minimal Request Contract

```yaml
request_id: uuid
case_id: loyalty-e3-remediation

operation:
  type: evaluate_seam

subject:
  seam_id: e3

scope:
  graph_version: current
  authority_as_of: current

evidence_refs:
  - optional-admitted-evidence-id

caller:
  capability: coordination-plane
```

The caller should not be allowed to override:

- authority lifecycle state;
- governing rules;
- canonical graph facts;
- Steward/NML authority firewall.

---

## 11. Proposed Minimal Response Contract

```yaml
request_id: uuid
evaluation_id: uuid

subject:
  seam_id: e3

status:
  evaluation: non_conformant
  observation_status: ratified
  authority_status: contested

authority:
  authoritative_site: null
  human_decision_required: true
  human_decision_reason: >
    Current governing artifacts do not ratify a single authoritative site.

findings:
  - finding_id: f-001
    type: competing_implementation
    severity: blocking
    rule: single_canonical_computation
    evidence_refs: []

evidence:
  traversal_evidence: []
  governance_evidence: []
  implementation_evidence: []

control_coverage:
  present: []
  absent: []

next_capability:
  type: human_authority_resolution

limitations:
  - only seam e3 is currently supported
```

The exact schema is a future design decision.

The important property is that another agent can consume it **without parsing prose**.

---

## 12. Evidence Must Remain First-Class

The semantic layer must never return a conclusion without inspectable evidence.

Every material conclusion should be traceable to one or more of:

- graph nodes / edges;
- governing artifact identity;
- artifact lifecycle state;
- deterministic traversal;
- admitted implementation observation;
- explicit constraint or rule.

Recommended shape:

```yaml
claim:
  id: claim-42
  text: authority is contested

supported_by:
  - evidence_id: ev-1
    kind: governance_artifact
    ref: ADR-039
    field: status
    value: approved_conditional

  - evidence_id: ev-2
    kind: graph_state
    ref: e3
    field: authoritative_site
    value: null
```

This preserves explainability without forcing consumers to parse a narrative ruling.

---

## 13. Authority Firewall

The current Steward's most important invariant must survive the identity change.

```text
ratified observation
        ≠
ratified authority
```

Similarly:

```text
implementation prevalence
        ≠
semantic authority

graph reachability
        ≠
remediation scope

agent confidence
        ≠
governance ratification
```

The semantic layer can report these states.

It cannot collapse them.

---

## 14. Read/Write Posture for Lane 1 v0

Lane 1 v0 should be effectively **read-only with respect to constitutional authority**.

Allowed:

- read graph state;
- traverse governed relations;
- read admitted implementation evidence;
- evaluate constraints;
- generate structured findings;
- generate evidence traces;
- request another capability.

Forbidden:

- mutate constitutional graph authority;
- ratify an authoritative site;
- amend an ADR;
- create governance facts from agent inference;
- absorb arbitrary code-graph observations automatically;
- execute remediation;
- schedule agents.

Any future write capability requires a separate governance decision.

---

## 15. MultiDiGraph Role

NetworkX `MultiDiGraph` remains a valid v0 symbolic substrate.

Its role should be explicitly downgraded from **public architecture** to **internal implementation detail**.

```text
agent
   X── raw MultiDiGraph

agent
   ↓
semantic API
   ↓
semantic service
   ↓
MultiDiGraph
```

This gives Lane 1 freedom to evolve storage later without requiring consumers to change.

---

## 16. Error and Unknown Semantics

A semantic API must model uncertainty explicitly.

Do not coerce every request into an answer.

Recommended result classes:

```text
SUPPORTED + CONFORMANT
SUPPORTED + NON_CONFORMANT
SUPPORTED + CONTESTED
SUPPORTED + INSUFFICIENT_EVIDENCE
UNSUPPORTED_SCOPE
INVALID_REQUEST
INTERNAL_FAILURE
```

Example:

```yaml
status: unsupported_scope
reason: >
  Lane 1 v0 supports only the Loyalty e3 seam.
```

This is preferable to general-purpose graph traversal that returns structurally valid but semantically unsupported results.

---

## 17. Programmatic Queryability Does Not Mean Generalized Discovery

The semantic layer should be queryable.

That does **not** mean it becomes a repository-wide architectural discovery engine.

Lane 1 v0 may expose multiple semantic operations while still supporting only one governed exemplar seam.

This distinction is load-bearing:

```text
broader interface capability
        ≠
broader governance coverage
```

---

## 18. Lane 1 / Lane 2 Boundary

Lane 1 answers:

```text
What is known?
What governs this?
What follows under current constraints?
What evidence supports it?
What capability is needed next?
```

Lane 2 answers:

```text
Which agent or tool should run next?
Can these investigations run concurrently?
When should execution suspend?
How is state checkpointed?
When has the case converged?
```

Lane 1 must not absorb Lane 2 merely because it can return `next_capability`.

`next_capability` is semantic routing information, not execution.

### 18.1 Orthogonal Lane — Coordination Plane

Lane 2 is a separately governed effort to provide the minimal execution-graph machinery required to coordinate software-governance agents and consume Lane 1 semantic capabilities.

Lane 1 may expose typed semantic outputs such as `next_capability`. It does not:

```text
schedule agents
manage case execution
checkpoint workflows
determine execution order
```

Lane 1 and Lane 2 share an integration boundary. Neither lane is authorized to design or absorb the other's responsibilities.

> **Lane 2 remains in scope for the broader harness evolution, but it is not a deliverable of this Lane 1 effort.**

Lane 2 must be visible from Lane 1 — referenced as the eventual consumer of `next_capability` and other routing signals — but it is not reachable as Lane 1 implementation scope. No Lane 1 artifact, API, or workstream may take on Lane 2 responsibilities on the justification that Lane 1 already emits routing information.

### 18.2 Reciprocal Binding for a Future Lane 2 Directive

When Lane 2 receives its own directive, that directive must treat this semantic layer (SGSL) as an **external semantic capability / provider**, not as something Lane 2 is permitted to redesign.

```text
Lane 2 may:
  invoke SGSL semantic operations
  consume typed SGSL outputs (e.g. next_capability)
  treat SGSL as a bounded external dependency

Lane 2 may not:
  redesign SGSL's semantic API
  reinterpret SGSL's evidence or findings model
  absorb SGSL's governance / rule engine
  bypass SGSL to query the constitutional graph directly
```

This binds the seam in both directions: Lane 1 may not become a coordinator (AP-L1-03), and Lane 2 may not become a semantic-layer redesigner. The request/response contracts in §10–§11 are the shared integration seam both lanes are building toward — not a boundary either lane may unilaterally move.

---

## 19. Minimal Lane 1 v0 Slice

The first slice should implement only enough to make the existing Steward programmatically useful.

### Required

- rename and package the current Steward behind the new semantic-layer identity;
- stable semantic service module;
- machine-readable request/response schemas;
- `query_governance`;
- `evaluate_seam`;
- `get_evidence`;
- current `e3` governance evaluation preserved;
- authority firewall preserved;
- structured constraint findings;
- explicit unsupported-scope response;
- deterministic tests proving parity with the existing Steward ruling;
- adapter suitable for future Lane 2 node invocation.

### Optional only if trivial

- `trace_authority`;
- `check_conformance`;
- CLI wrapper over the same API.

### Deferred

- MCP server;
- REST service;
- generalized seam coverage;
- write actions;
- automated graph ingestion;
- ontology-to-tool generation;
- generic SHACL/RDF migration;
- graph database migration;
- LLM embedded inside Lane 1;
- direct agent-to-agent communication;
- coordination scheduling.

---

## 20. Proof Obligations

Lane 1 v0 is successful only if it proves the following.

### P1 — Semantic parity

For the existing Loyalty exemplar, the API returns the same material governance conclusions as the current Steward ruling.

### P2 — Machine consumability

No downstream caller must parse prose to determine:

- authority status;
- human-decision requirement;
- key findings;
- evidence references;
- required next capability.

### P3 — Evidence traceability

Every blocking conclusion exposes structured supporting evidence.

### P4 — Boundary preservation

The API cannot ratify authority, mutate the graph, or widen supported governance coverage.

### P5 — Storage abstraction

A caller does not need NetworkX / MultiDiGraph knowledge.

### P6 — Repeatable invocation

The same admitted graph state and evidence produce deterministic semantic results.

---

## 21. Anti-Patterns

### AP-L1-01 — Raw Graph as API

Agents receive unrestricted MultiDiGraph access.

**Reject because:** graph topology becomes confused with semantic authority.

---

### AP-L1-02 — Prose Wrapped in JSON

The API returns one large `analysis` string inside a JSON object.

**Reject because:** machine-readable transport without machine-readable semantics does not solve the integration problem.

---

### AP-L1-03 — Semantic Layer as Coordinator

Lane 1 begins scheduling skills or controlling case execution.

**Reject because:** this collapses Lane 1 and Lane 2.

---

### AP-L1-04 — Premature Ontology Platform

The prototype is migrated to RDF/OWL/Neo4j merely because ontology tooling exists.

**Reject because:** the problem is interface and semantic mediation, not graph-store insufficiency.

---

### AP-L1-05 — LLM Inside the Boundary by Default

The semantic layer adds a reasoning model before deterministic graph/rule capabilities are exhausted.

**Reject because:** this makes results less reproducible and blurs the symbolic boundary.

---

### AP-L1-06 — Automatic Graph Mutation

Agent evidence automatically creates or ratifies graph facts.

**Reject because:** observation and authority lifecycle are separate.

---

### AP-L1-07 — Generalize Before Exemplar Proof

The API becomes generic across all seams before `e3` parity and usefulness are proven.

**Reject because:** interface generality must not outrun governance evidence.

---

## 22. Pattern Adoption Matrix

| External pattern | Adopt now | Adapt | Defer / reject for v0 |
|---|---:|---|---|
| Ontology-driven semantic layer | Yes | Apply to software-governance meaning rather than enterprise business data | — |
| Knowledge layer as governed substrate | Yes | Constitutional graph is the governed substrate | Broad enterprise memory/data integration |
| Ontology MCP bounded tools | Yes, conceptually | Begin as Python semantic API; keep transport-neutral | Full MCP server |
| SHACL validation reports | Yes, structurally | Reuse constraint + evidence + result pattern without requiring RDF | SHACL engine migration |
| Ontology-derived REST/OpenAPI | Yes, as interface principle | Typed schemas independent of graph internals | HTTP service unless Lane 2 needs it |
| Ontology-to-tools compilation | No | Retain as future design option | Automatic generation in v0 |
| Raw knowledge-graph query exposure | No | — | Reject |
| Agent-owned ontology mutation | No | — | Reject |

---

## 23. Reference Sources and What They Contribute

### Neo4j — Enterprise Knowledge Layer / ontology-driven semantic layer

**Contribution:** semantic meaning belongs in a governed shared substrate that agents and applications query rather than reconstruct independently.

**Lane 1 takeaway:** constitutional software-governance knowledge should become a callable semantic substrate.

---

### Palantir — Ontology MCP

**Contribution:** ontology resources and authored query functions can be exposed as bounded agent tools.

**Lane 1 takeaway:** expose semantic capabilities, not raw graph access.

---

### W3C — SHACL

**Contribution:** clean separation among data graph, constraint graph, validation process, and structured validation report.

**Lane 1 takeaway:** Steward rulings should evolve into structured constraint/evidence results.

---

### OBA — Ontology-Based APIs

**Contribution:** ontology-backed knowledge can be hidden behind conventional API contracts so consumers need not understand the underlying semantic technology.

**Lane 1 takeaway:** MultiDiGraph must remain behind the semantic API.

---

### Ontology-to-tools compilation research

**Contribution:** formal semantic models can eventually drive executable tool interfaces that constrain LLM behavior.

**Lane 1 takeaway:** validates the long-term direction, but should not be implemented before the manually curated exemplar proves the interface.

---

## 24. Naming Recommendation

Recommended external identity:

> **Software Governance Semantic Layer**

Recommended descriptive form:

> **An ontology-based semantic layer for software-governance agents.**

Possible internal package identity:

```text
governance_semantic_layer
```

or:

```text
software_governance_semantic_layer
```

Avoid making "neurosymbolic" the primary product/architecture label for Lane 1.

It describes a broader theoretical family but obscures the immediately testable engineering responsibility.

The architecture can still be understood as participating in a neurosymbolic system:

```text
LLM agent reasoning
        +
ontology-backed semantic layer
```

but the layer itself need not claim that identity.

---

## 25. Governing Invariant

> **Agents reason over governed meaning through the semantic layer; they do not infer governance directly from raw graph topology.**

Supporting invariants:

```text
ontology is not execution
topology is not authority
observation is not ratification
machine-readable is not permission to mutate
semantic routing is not orchestration
```

---

## 26. Recommended Next Step

Use this reference architecture to revise the Lane 1 directive before producing implementation artifacts.

The first implementation design should answer only:

1. What is the exact v0 semantic API?
2. Which parts of `steward_report.py` become reusable semantic services?
3. Which current prose outputs become typed result fields?
4. Which governance constraints become explicit deterministic rules?
5. How is parity with the existing `e3` Steward ruling proven?
6. What adapter contract will Lane 2 eventually invoke?

Do not choose a new graph technology or orchestration framework during this step.

The immediate objective is smaller:

> **Turn the existing Steward's trapped semantic capability into a stable, bounded, inspectable software-governance semantic service.**
