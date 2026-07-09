# Direction Alignment Directive — Static Constitution and Dynamic Graph Access Layer

**Directive ID:** `ORG-GRAPH-DIRECTION-ALIGNMENT-001`
**Status:** Proposed
**Applies to:** Constitutional Graph Steward, organism constitution map, agentic harness improvement, future graph-backed RAG work
**Purpose:** Clarify the intended relationship between the static organism constitution, the machine-readable graph artifact, the Python traversal layer, and the Steward skill/agent.
status: active_alignment_directive
authority_scope: static_dynamic_map_boundary
**not_authoritative_for:**
  - constitution_content
  - implementation_exec
  - remediation_scope

  **authoritative_for:**
  - static constitution vs dynamic access separation
  - graph artifact authority rules
  - read-only traversal posture
  - Steward as consumer, not owner
  - no agent-owned organism identity

---

## 1. Direction Statement

d3lt will introduce an organism-level graph map in two coordinated forms:

```text
Git-versioned YAML/JSON = constitutional authority
Python graph = traversal/query engine
Steward skill/agent = consumer of graph answers
```

The map is not merely another static governance document, and it is not an autonomous runtime authority.

The intended architecture is:

```text
human-ratified constitution
→ machine-readable graph artifact
→ read-only traversal/query layer
→ Steward admission ruling
→ certified graph delta
→ human-ratified constitution update
```

The static map preserves authority.
The dynamic graph layer provides access.
The Steward consumes graph answers but does not own the constitution.

---

## 2. Problem Being Clarified

The organism-graph proposal risks collapsing into one of two failure modes.

### Failure Mode A — Static Governance Only

The constitution exists only as prose.

Consequences:

* agents must repeatedly reread long documents;
* feature intake still depends on memory and manual grep;
* organism relationships remain hard to traverse;
* hidden cross-context fractures are still discovered late;
* the Steward cannot reliably answer impact questions.

This repeats the current pattern:

```text
feature request
→ local containment
→ hidden organism-level fracture
→ new governance patch
```

### Failure Mode B — Dynamic Runtime Authority

The graph becomes a live autonomous database or agent-owned memory.

Consequences:

* graph state can drift from approved governance;
* agents may infer authority from weak evidence;
* the graph becomes a second source of truth;
* constitutional changes bypass human ratification;
* governance becomes harder to audit than the feature pipeline it is meant to protect.

This would violate the purpose of the organism constitution: to make the system visible and governable before development proceeds.

---

## 3. Chosen Direction

The system will use a **static-authority / dynamic-access** model.

```yaml
constitutional_authority:
  form:
    - markdown constitution
    - git-versioned YAML or JSON graph artifact

  mutation:
    - human reviewed
    - evidence backed
    - committed through git
    - amended only after certified work or explicit constitutional decision

dynamic_access:
  form:
    - Python graph loader
    - NetworkX or equivalent traversal library
    - canned Steward queries
    - read-only access during feature admission

steward_usage:
  role:
    - interpret proposed feature as organism mutation
    - locate affected organs and relationships
    - detect authority conflicts
    - surface Zachman gaps
    - identify known fractures
    - produce admission ruling

  prohibited:
    - direct graph mutation
    - autonomous constitutional rewriting
    - inventing organs or authority chains without evidence
```

The graph may be dynamic in use, but static in authority.

---

## 4. Layer Responsibilities

### 4.1 Markdown Constitution

The markdown constitution is the human-readable organism map.

It exists to describe:

* every SRM bounded context as an organ;
* each organ’s existential function;
* authored meanings;
* consumed inputs;
* emitted outputs;
* preserved memory;
* regulatory mechanisms;
* temporal posture;
* known fractures;
* constitutional relationships.

The constitution remains the primary review surface for humans.

It must stay readable in one sitting.

---

### 4.2 YAML/JSON Graph Artifact

The graph artifact is the machine-readable representation of the ratified constitution.

It exists to make the constitution queryable by tools and agents.

Example artifact names:

```text
D3LT-ORGANISM-CONSTITUTION-v0.md
D3LT-ORGANISM-GRAPH-v0.yaml
organism.schema.json
```

The graph artifact may include:

```yaml
nodes:
  - organism
  - organ
  - suborgan
  - actor
  - authored_meaning
  - accepted_input
  - emitted_output
  - memory_store
  - regulatory_mechanism
  - surface
  - relationship
  - invariant
  - fracture
  - exemplar
  - deferred_slice

edges:
  - owns
  - authors
  - consumes
  - emits
  - preserves
  - derives
  - renders
  - settles
  - propagates
  - regulates
  - detects_failure
  - recovers
  - violates
  - depends_on
  - deferred_to
```

The graph artifact must not model every table, DTO, route, component, migration, test, commit, or file in v0.

Those belong to a later implementation-topology overlay, not the constitutional graph.

---

### 4.3 Python Graph Traversal Layer

The Python layer loads the YAML/JSON graph and exposes graph traversal algorithms.

It exists to answer organism-level questions that are difficult to answer through prose search.

Initial supported queries should include:

```text
get_organ(name)
get_authored_meaning(term)
get_relationship(from, to)
get_downstream_consumers(organ_or_meaning)
get_surfaces_rendering(meaning)
get_known_fractures(organ_or_relationship)
get_regulatory_status(relationship)
get_invariants(organ_or_relationship)
get_deferred_slices(organ_or_relationship)
find_unregulated_edges()
find_edges_without_recovery_owner()
find_meanings_with_multiple_authors()
```

The Python layer is read-only during normal Steward operation.

It may generate reports, traversal results, and proposed graph deltas, but it must not directly modify the ratified graph.

---

### 4.4 Steward Skill / Agent

The Steward consumes graph answers.

Its job is not to become the graph.

Its job is to produce an admission ruling before feature work proceeds.

The Steward asks:

```text
What part of the organism is this request trying to change?
Which organs are affected?
Which authored meanings are affected?
Which surfaces may render the affected meaning?
Which relationships are traversed?
Which invariants are implicated?
Which known fractures are nearby?
Is the relationship regulated?
Is recovery durable, detectable, and owned?
Which Zachman dimensions are unanswered?
Is the feature developmentally admissible?
```

The Steward output should remain structured:

```yaml
steward_ruling:
  request:
  affected_organs:
  affected_relationships:
  authored_meanings:
  surfaces_at_risk:
  invariants_implicated:
  known_fractures:
  zachman_gaps:
  authority_conflicts:
  temporal_posture_risks:
  unregulated_obligations:
  admissibility:
  required_prework:
  admitted_scope:
  explicit_exclusions:
  worker_delegation_sequence:
  certification_requirements:
  graph_updates_after_completion:
```

---

## 5. Authority and Mutation Rules

### 5.1 Source of Truth

The Git-versioned constitution and graph artifact are the source of truth.

```yaml
source_of_truth:
  - D3LT-ORGANISM-CONSTITUTION-v0.md
  - D3LT-ORGANISM-GRAPH-v0.yaml
  - organism.schema.json
```

The Python graph is derived.

The Steward output is advisory until approved.

RAG evidence is supporting material, not authority.

---

### 5.2 Graph Mutation

Direct agent mutation is forbidden.

Allowed mutation path:

```text
certified implementation or constitutional decision
→ proposed graph delta
→ evidence attached
→ human/architecture review
→ graph artifact updated
→ committed to git
→ Python graph reloads updated artifact
```

A graph delta must include:

```yaml
graph_delta:
  change_type:
    - add_node
    - add_edge
    - amend_node
    - amend_edge
    - mark_fracture
    - resolve_fracture
    - defer_slice

  rationale:
  evidence:
  affected_organs:
  affected_relationships:
  authority_impact:
  temporal_impact:
  recovery_impact:
  approval:
```

---

## 6. Evidence Discipline

Every node and edge must carry evidence.

Allowed evidence sources include:

* SRM;
* ADR;
* FIB;
* PRD;
* SEC note;
* exemplar directive;
* rollout map;
* semantic drift diagnosis;
* implementation précis;
* certified test/proof artifact.

Each node or edge should carry confidence:

```yaml
confidence:
  - explicit
  - inferred
  - disputed
  - unknown
```

Rules:

```text
explicit   = directly stated in approved artifact
inferred   = derived from multiple approved artifacts, requires review
disputed   = conflicting artifacts or runtime behavior exists
unknown    = not enough evidence
```

Only `explicit` and reviewed `inferred` claims may be treated as Steward authority.

---

## 7. Relationship to RAG

RAG is not the graph.

RAG retrieves evidence.

The graph represents ratified constitutional structure.

Correct layering:

```text
graph query:
  What does the organism currently believe?

RAG query:
  Which documents support, dispute, or explain that belief?

Steward ruling:
  Is the proposed mutation admissible?
```

RAG may support:

* evidence lookup;
* citation retrieval;
* contradiction discovery;
* draft graph-delta preparation.

RAG must not independently create authority.

---

## 8. Relationship to Git / Code Topology

Git topology is not the constitutional graph.

A future Git Nexus or code graph may be added as an implementation overlay.

It may answer:

* which files implement an organ;
* which routes expose a surface;
* which tests cover a relationship;
* which commits introduced a behavior;
* which PR changed a boundary.

It must not answer by itself:

* which organ owns meaning;
* which relationship is constitutional;
* which authority is valid;
* which invariant governs a feature;
* whether a feature is admissible.

Code proves implementation.
The constitution governs meaning.

**Map federation.** The code-topology overlay is one of several sibling maps
(SRM prose, `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` maturity overlay, GitNexus
code overlay). Their authority relationship and the single shared join-key
namespace are declared in `FIB-constitutional-graph-steward` §Map federation — the
organism graph is the super-map, the others overlay it by referencing organism-graph
ids (`ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1), never by duplicating a constitutional
fact. This directive does not restate that block (one fact, one file); it defers to
the FIB as the authority for federation.

---

## 9. Initial Prototype Scope

The first prototype must remain small.

### In scope

```text
RatingSlipService → LoyaltyService accrual relationship
```

Model only:

* RatingSlipService organ;
* LoyaltyService organ;
* loyalty accrual basis;
* rating-slip close-time settlement;
* loyalty ledger movement;
* known split-brain / settlement fracture;
* relevant surfaces;
* regulatory mechanism status;
* deferred slices.

### Out of scope

* full Neo4j implementation;
* full repository ingestion;
* all bounded contexts;
* autonomous graph mutation;
* graph visualization;
* LangGraph runtime;
* full RAG ingestion;
* automatic PRD generation;
* automatic ADR writing;
* code modification.

---

## 10. Implementation Direction

Recommended file layout:

```text
docs/00-constitution/
  D3LT-ORGANISM-CONSTITUTION-v0.md
  D3LT-ORGANISM-GRAPH-v0.yaml
  organism.schema.json

tools/organism-graph/
  load_graph.py
  queries.py
  validate_graph.py
  steward_report.py
```

Recommended first technical stack:

```yaml
graph_source: YAML
schema_validation: JSON Schema or Pydantic
traversal_engine: NetworkX
runtime_mode: read_only
output_format:
  - yaml
  - markdown
```

Recommended command examples:

```bash
python tools/organism-graph/validate_graph.py
python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
python tools/organism-graph/queries.py fractures --organ LoyaltyService
python tools/organism-graph/queries.py downstream --meaning loyalty_accrual_basis
```

---

## 11. Completion Criteria for v0

The static/dynamic map direction is considered aligned when:

* the constitutional ontology is preserved as v0;
* the markdown constitution exists;
* the YAML/JSON graph sidecar exists;
* graph schema validation passes;
* Python can load the graph;
* Python can answer at least 8 canned traversal queries;
* the Steward can consume traversal output;
* the Steward can produce one admission ruling for the Rating Slip → Loyalty fracture;
* no agent can directly mutate the graph;
* graph deltas require evidence and review;
* RAG is treated as evidence retrieval, not authority;
* Git/code topology remains an overlay, not the constitution.

---

## 12. Non-Negotiable Invariant

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```

This invariant must govern all future work on the Constitutional Graph Steward.

