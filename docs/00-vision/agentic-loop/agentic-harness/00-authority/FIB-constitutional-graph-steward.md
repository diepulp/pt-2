# FIB-H — Constitutional Graph Steward for Agentic Development Harness

**Status:** Provisional
**Artifact type:** Feature Intake Brief — high-level / future-session seed
**Intended pipeline posture:** Pre-scaffold concept brief
**Feature class:** Agentic harness improvement / governance infrastructure
**Scope horizon:** Exploration → bounded prototype
**Primary concern:** Prevent feature-first development from bypassing organism-level identity, authority, and relationship constraints.
**Related:** `static-dynamic-graph-directive.md` (ORG-GRAPH-DIRECTION-ALIGNMENT-001), `ORG-CONSTITUTION-DRAFT-001.md`, `RESEARCH-graph-harness-industry-alignment.md`

**Revision note (2026-07-07):** Industry-alignment research folded in. The research is the architectural compass; it is not v0 scope. v0 exists to prove **one Steward ruling**, not to establish the Steward platform. Research items enter this FIB in exactly two ways: adopted as v0 guardrails (§7.1, §12) or parked behind the expansion gate (§16). Anything that smells like "build the graph harness" before the first ruling is proven belongs in §16.

---

## 1. Feature Name

**Constitutional Graph Steward**

Alternative working names:

* Organism Constitution Steward
* Organism Graph Meta-Skill
* Constitutional Development Agent
* Relational Organism Steward
* Agentic Harness Meta-Governor

Preferred provisional name:

```text
Constitutional Graph Steward
```

---

## 2. Problem Statement

The current agentic development harness has accumulated substantial value:

* SRM ownership boundaries;
* feature pipeline discipline;
* ADRs and PRDs;
* transactional outbox patterns;
* Table Inventory Accounting exemplar;
* semantic drift detection;
* Zachman interrogatives;
* service topology maps;
* specialized agent roles;
* governance and scope-containment artifacts.

Despite this, the system still repeatedly drifts into chaos:

```text
feature request
→ local containment
→ implementation planning
→ hidden cross-context fracture
→ semantic drift
→ new governance patch
→ more documents
→ more local containment
```

The failure is not lack of LLM output or lack of planning.

The failure is that the harness lacks a persistent organism-level model of the application.

The system is currently governed as a collection of features, services, and documents. It is not yet governed as a relational organism whose organs, meanings, flows, obligations, memories, and regulatory loops must remain coherent while it develops.

---

## 3. Core Thesis

d3lt should be modeled as an interconnected relational organism.

Each SRM bounded context is an organ.

Each cross-context dependency is a physiological relation.

Each canonical fact is authored by one organ.

Each event or propagation path is a signal.

Each ledger is memory.

Each projection is a derived surface.

Each outbox is regulated circulation.

Each audit trail is organism-level accountability.

Each feature request is a proposed mutation.

The agentic harness needs a meta-skill whose sole responsibility is to preserve and evolve this organism-level constitution before specialized workers are delegated implementation tasks.

### Prior art anchor

This is not an idiosyncratic construction. Each pillar has named industry precedent (full mapping in `RESEARCH-graph-harness-industry-alignment.md`):

* **constitution consulted before work is admitted** — GitHub Spec Kit `constitution.md` (non-negotiable principles read at every plan gate);
* **Git-versioned YAML as authority, runtime graph as derived cache** — Backstage Software Catalog posture ("Git is the source of truth; the catalog is a cache");
* **provenance, confidence, and supersession-not-deletion** — Zep/Graphiti bi-temporal knowledge graph memory;
* **admission gating as policy** — policy-as-code / architecture fitness functions.

What has no off-the-shelf equivalent is the composite: a *graph-shaped* constitution issuing *admission rulings* with per-edge obligation, failure-detection, and recovery status. That composite is the thing v0 must prove.

---

## 4. Proposed Capability

Introduce a **Constitutional Graph Steward** into the agentic development harness.

The Steward maintains and consults a constitutional knowledge graph of the product organism.

It does not replace feature workers, ADR writers, PRD writers, auditors, or implementation agents.

It sits above them.

Its job is to answer:

```text
What part of the organism is this request trying to change?
Which organs, meanings, relationships, and invariants are affected?
Does the organism already have the required authority chain?
Is the requested feature developmentally admissible?
Which workers should be delegated, in what sequence, and under which constraints?
What must be updated in the organism graph after the work is certified?
```

---

## 5. First Principle

No feature may be developed from desired behavior alone.

Every feature must first be interpreted as a proposed mutation to the organism graph.

```text
feature request
→ organism graph interpretation
→ affected organs and relations
→ authority and temporal posture check
→ developmental admissibility ruling
→ bounded worker delegation
```

---

## 6. Baseline Inputs

The first version of the Steward should use existing project artifacts, not invent a new ontology from scratch.

Required baseline sources:

* SRM / service ownership map;
* bounded context inventory;
* service blueprints;
* Zachman interrogative artifacts;
* feature intake briefs;
* ADRs;
* PRDs;
* SEC notes;
* exemplar directives;
* transactional outbox canon;
* Table Inventory Accounting exemplar;
* semantic drift / split-brain diagnoses;
* system canon propagation register;
* implementation précis artifacts;
* known fracture registers.

The SRM is the anatomical baseline.

The organism constitution is the interpretive layer over the SRM.

---

## 7. Constitutional Graph Model

The first graph does not need to model every function, table, DTO, and route.

It should model only constitutional entities.

### Node types

```yaml
node_types:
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
```

### Edge types

```yaml
edge_types:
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

### 7.1 Graph hygiene rules (adopted v0 guardrails)

These four rules are adopted from the industry-alignment research. They cost almost nothing at authoring time and prevent known failure modes from forming; they are guardrails, not platform features.

**Stable identity.** Every node and edge carries a stable slug ID, per the frozen
convention in `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1 (the single authority for
the ID namespace):

```text
loyalty-service            # organ = kebab of the service name
meaning-accrual-basis      # authored_meaning = meaning-<canonical-term>
e3                         # constitutional relationship = the register id, lowercased
```

IDs are the join keys for every future overlay. No overlay may duplicate a constitutional fact; it references the ID.

**Map federation (one fact, one file).** The system already has sibling machine-readable maps. Their relationship is declared now so a governance split-brain cannot form:

```yaml
map_federation:
  organism_graph: constitutional super-map (organs, meanings, relationships, invariants, fractures)
  canon_register: maturity overlay — SYSTEM-CANON-PROPAGATION-REGISTER.yaml, keyed to organism-graph IDs
  srm:            prose ownership authority; graph carries srm_identity back-references,
                  never contradicts SRM without a marked fracture
  code_topology:  implementation overlay (GitNexus), never authoritative
  id_namespace:   ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1 — the ONE join-key vocabulary.
                  Register `domain:` slugs re-key to organ ids deterministically
                  (kebab + `-service`; `player_360` → `player360-dashboard-service`).
```

In v0 this is a declared rule plus the ID convention only. Actually re-keying the
canon register is deferred (§16) — but the target namespace is now pinned, so that
re-key is mechanical, not a fresh decision. The join keys are the *as-built* graph
ids (`loyalty-service`, `e3`), not any prefixed variant; the graph is frozen and
golden-tested against them, and ledger invariant #6 forbids re-keying it backward.

**Bi-temporal supersession.** The graph must honor the organism's own invariant — *corrections preserve history*. Resolving a fracture or re-ratifying authority never deletes the edge:

```yaml
temporal_fields:   # on every node and edge
  ratified_by:     # ADR / certified-work reference that made it constitutional
  valid_from:      # world time
  superseded_by:   # replacing node/edge ID, or null
  invalidated_by:  # decision that ended it, or null
```

Superseded facts are invalidated and remain queryable. Git commit history supplies transaction time for free; these fields supply world time. (Temporal *query tooling* — "constitution as of SHA" — is deferred; only the fields ship in v0.)

**Evidence is repo paths, not RAG.** The `evidence:` field holds repo-relative paths with anchors (`docs/adr/ADR-024.md#inv-8`). Read/Grep over the repository is the v0 retrieval layer. No embeddings, no ingestion pipeline, no vector store — RAG is deleted from v0 scope, not deferred within it.

### Constitutional organ card

Each SRM bounded context should be represented using Zachman interrogatives:

```yaml
organ:
  name:
  srm_identity:
  current_status:

  why:
    existential_question:
    constitutional_function:
    organism_invariants_supported:

  what:
    authored_meanings:
    accepted_facts:
    preserved_memory:
    regulated_variables:
    forbidden_authority:

  how:
    transformations:
    decisions:
    regulatory_mechanisms:
    failure_detection:
    recovery_actions:

  where:
    bounded_context:
    owned_stores:
    runtime_boundaries:
    tenant_scope:

  who:
    authorized_actors:
    upstream_organs:
    downstream_organs:
    prohibited_writers:

  when:
    lifecycle_events:
    temporal_postures:
    settlement_boundaries:
    ordering_requirements:

  known_fractures:
  evidence:
```

---

## 8. Zachman Utilization

Zachman interrogatives must be used as the Steward’s orientation mechanism.

They are not documentation garnish.

They are the minimum completeness test before a feature request is admitted.

For each proposed change, the Steward asks:

### What

What facts, meanings, stores, DTOs, events, or projections are affected?

### How

How is meaning transformed, derived, propagated, settled, or corrected?

### Where

Where does authority begin and end across bounded contexts?

### Who

Who may author, mutate, observe, consume, or recover the meaning?

### When

When is the value live, estimated, pinned, settled, historical, corrected, or replayed?

### Why

Why does this relationship exist, and which organism invariant does it preserve?

If one of these dimensions is materially unanswered, the request is not ready for normal feature execution.

---

## 9. Steward Operating Loop

The Steward’s first operating loop should be small:

```text
1. Receive proposed feature or remediation request.
2. Locate affected organs in the organism graph.
3. Locate affected relationships and authored meanings.
4. Run Zachman completeness check.
5. Classify the change:
   - local feature
   - exemplar formation
   - propagation
   - constitutional ambiguity
   - fracture remediation
   - deferred slice
6. Determine whether the organism has the required authority chain.
7. Produce an admission ruling:
   - admit
   - admit with containment
   - requires investigation
   - requires constitutional decision
   - defer
8. Delegate to specialized workers only after ruling.
9. Require certification evidence.
10. Update the organism graph after completion.
```

---

## 10. Relationship to Agent Graphs

The organism graph is not merely documentation.

It should eventually generate or constrain executable agent graphs.

Conceptual distinction:

```text
constitutional knowledge graph:
  what the organism is

developmental execution graph:
  how the harness should act on a proposed change
```

The Steward’s role is to translate:

```text
organism graph + proposed mutation
→ bounded developmental workflow
```

Example:

```text
request: stabilize loyalty accrual

Steward locates:
  RatingSlipService
  LoyaltyService
  loyalty policy snapshot
  theo calculation
  settlement lifecycle
  ledger movement
  rating-slip surface

Steward detects:
  duplicated formula
  fire-and-forget settlement
  unregulated obligation
  current_balance split-brain

Steward rules:
  admit rating-slip accrual only
  exclude Player 360
  exclude reward issuance
  exclude liability
  prohibit balance projection
```

This prevents a local feature request from bypassing organism-level meaning.

---

## 11. First Prototype Scope

The first prototype must be intentionally small.

**v0 proof statement.** v0 succeeds if, given the request "stabilize loyalty accrual," the Steward can correctly say:

> "This is not a UI feature; this touches a cross-context settlement obligation; admit only the accrual exemplar; exclude Player 360, reward issuance, liability, and balance projection."

Nothing else earns v0 credit. The concept earns expansion (§16) only after this ruling is produced and judged useful against the existing human loyalty-accrual authority audit — that comparison *is* the prototype's proof.

### In scope

Use one known fracture case:

```text
Rating Slip → Loyalty accrual
```

Model only:

* RatingSlipService organ;
* LoyaltyService organ;
* policy snapshot;
* theo-derived formula;
* close-time settlement;
* loyalty ledger;
* rating-slip settled movement consumer;
* known fractures around estimate, settlement, and balance.

Also in scope, because it makes the proof durable at near-zero cost:

* a **golden-question eval file** committed next to the graph — the canned queries with expected inclusions/exclusions (e.g. `get_downstream_consumers(rating-slip-service)` must include `loyalty-service`, must exclude `visit-service`), runnable locally via the validation script.

The prototype should prove that the Steward can:

1. detect affected organs;
2. detect authority relations;
3. identify missing regulation;
4. reject over-broad scope;
5. produce a bounded FIB admission ruling.

### Out of scope

* full Neo4j implementation;
* full code graph import;
* autonomous implementation planning;
* **any RAG/embedding layer** (deleted, not deferred — evidence fields hold repo paths; Read/Grep is the retrieval layer);
* all bounded contexts;
* live CI integration / CI enforcement gates (golden questions run locally in v0);
* graph visualization;
* full ADK-style runtime;
* automatic PRD generation;
* autonomous ADR writing;
* automatic code mutation;
* GitNexus drift detection and `implementation_anchors` wiring;
* read-only graph MCP server;
* canon-register re-keying (federation is a declared rule + ID convention only in v0);
* LinkML or any schema-toolchain graduation (plain JSON Schema + Pydantic in v0);
* temporal query tooling (only the temporal *fields* ship in v0);
* worker-graph generation.

---

## 12. Expected Output of Prototype

For one proposed request, the Steward should produce:

```yaml
steward_ruling:
  request:
  graph_version:            # git SHA of the graph artifact this ruling was issued against
  affected_organs:
  affected_relationships:
  authored_meanings:
  traversal_evidence:       # the paths that justify the ruling, e.g.
    # - "loyalty-service -[authors]-> meaning-accrual-basis <-[authors]- rating-slip-service"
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

Two fields are non-optional provenance guardrails (adopted from the alignment research):

* `graph_version` pins the ruling to the exact graph state it reasoned over, making every ruling reproducible and stale rulings mechanically detectable once the graph changes;
* `traversal_evidence` cites the *paths*, not just the endpoints — the path is the justification.

This output becomes the pre-FIB admission layer.

---

## 13. Success Criteria

The prototype succeeds if it prevents the known failure pattern:

```text
local containment
→ hidden organism-level fracture
→ over-scoped remediation
→ new split-brain
```

Specific success criteria:

* It identifies Rating Slip and Loyalty as affected organs.
* It identifies close/accrual as a cross-context obligation.
* It detects that fire-and-forget settlement is unregulated.
* It distinguishes live estimate from settled movement.
* It prohibits balance projection in the first slice.
* It excludes Player 360 and reward issuance from the first slice.
* It admits only the rating-slip accrual exemplar.
* It records deferred hazards without converting all of them into prerequisites.
* It produces a smaller and safer FIB than direct feature-first analysis.
* The golden-question eval file passes against the seeded graph.
* The ruling carries `graph_version` and `traversal_evidence`, and its scope verdict matches the existing human loyalty-accrual authority audit (2026-06-26) — the comparison against that audit is the proof.

---

## 14. Non-Goals

This feature does not aim to:

* build a complete autonomous architect;
* replace human constitutional decisions;
* generate all project artifacts automatically;
* infer business policy without approval;
* convert every document into graph nodes immediately;
* model the entire application at function-level granularity;
* create another governance bottleneck;
* require every future feature to wait on full organism completion.

The Steward is a governor of developmental admissibility, not a universal oracle.

---

## 15. Human Authority Boundary

The Steward may classify ambiguity.

It may not resolve constitutional ambiguity by invention.

It must pause or escalate when a proposed change asks:

* which organ owns a meaning;
* whether a new fact class exists;
* whether a field has active business semantics;
* whether one bounded context may write another’s state;
* whether durability or atomicity is required;
* whether a deferred organ should be pulled forward.

Human decision remains the authority for organism identity.

The Steward preserves and applies those decisions once made.

---

## 16. Deferred Future Capabilities

**Expansion gate:** nothing in this section may begin until the v0 proof statement (§11) is met — one Steward ruling produced, judged useful against the human loyalty-accrual audit, and accepted by human review. The alignment research (`RESEARCH-graph-harness-industry-alignment.md`) is the architectural compass for this section; it is not license to start.

### Deferred until after the first proven ruling

* CI enforcement gates (graph validation + golden questions on PRs touching constitution files; graph-delta check);
* GitNexus drift detection and `implementation_anchors` wiring (declared authority vs observed cross-context imports);
* read-only graph MCP server (uniform query surface for all skills/agents);
* full canon-register federation (re-keying `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` to organism-graph IDs);
* temporal query tooling ("constitution as of SHA", stale-ruling detection);
* LinkML schema-toolchain graduation;
* worker-graph generation (ruling → constrained delegation sequence — only after ≥3 rulings have been consumed manually and their shape has stabilized).

### Deferred further out (each gated on demonstrated need)

* full SRM-to-organism graph import;
* Zachman/interrogative completeness scoring;
* fracture propagation analysis (reachability from a fractured edge through derive/render chains);
* agent runtime integration;
* human-in-the-loop decision nodes;
* certification graph updates;
* visual organism maps;
* integration with the feature pipeline beyond the admission ruling.

### Deleted, not deferred

* graph-backed RAG retrieval — at constitutional-graph scale, evidence-as-repo-paths plus Read/Grep covers the retrieval role; embeddings/ingestion add operational surface with no payoff and carry the field's primary failure mode (preprocessing cost and staleness). Reopen only with a concrete demonstration that evidence lookup fails without it.

---

## 17. Risks

### Risk: Meta-governance metastasis

The Steward could become another large planning layer that blocks work without improving outcomes.

Mitigation:

* start with one relationship;
* require useful admission rulings;
* measure against known failure cases.

### Risk: Platform bootstrap drift

The strongest identified drift vector is implementation appetite, not thesis error: the surrounding architecture (CI gates, overlays, MCP wrappers, drift detection, schema toolchains) is individually sensible and collectively pulls the effort into "build the graph harness" before the Steward has issued one useful ruling.

Mitigation:

* the §11 proof statement is the only v0 deliverable;
* research items enter v0 only as near-zero-cost guardrails (§7.1, §12) — anything with its own build surface goes behind the §16 expansion gate;
* the gate opens on a proven ruling, not on completed infrastructure.

### Risk: Metaphor overreach

The organism model could become poetic instead of operational.

Mitigation:

* every organ card must answer Zachman questions;
* every relationship must name exchanged meaning, authority, obligation, failure detection, and recovery owner.

### Risk: Graph over-modeling

The graph could grow too detailed too early.

Mitigation:

* model constitutional entities only;
* avoid function-level import in prototype.

### Risk: False authority

The Steward could appear more authoritative than the evidence supports.

Mitigation:

* every graph claim requires evidence;
* unknowns remain explicit;
* human constitutional decisions remain required.

---

## 18. First Development Session Prompt

Use this prompt to resume the feature later:

```text
We are developing the Constitutional Graph Steward, a meta-skill for the agentic development harness.

Its purpose is to prevent feature-first development from bypassing organism-level identity, authority, and relationship constraints.

Use the SRM as the anatomical baseline and Zachman interrogatives as the completeness scaffold.

Start with the Rating Slip → Loyalty accrual relationship only.

Do not build a full graph platform yet.

Produce a prototype-level model that can:
1. identify affected organs;
2. classify the proposed change as a mutation to the organism graph;
3. detect missing authority, temporal posture, obligation, failure visibility, and recovery ownership;
4. admit only the bounded rating-slip accrual slice;
5. reject Player 360, reward issuance, liability, outbox, and balance projection as first-slice scope;
6. produce a pre-FIB stewardship ruling.

Honor the adopted guardrails (FIB §7.1, §12): stable slug IDs on every node/edge;
bi-temporal supersession fields (never delete, invalidate); evidence = repo paths,
no RAG; ruling carries graph_version and traversal_evidence; commit a golden-question
eval file alongside the graph.

Do NOT build: CI gates, MCP server, GitNexus wiring, canon-register re-keying,
LinkML, temporal query tooling, worker-graph generation. All of that is behind
the §16 expansion gate, which opens only on a proven ruling.

Keep the output operational and small. v0 proves one ruling, not a platform.
```

---

## 19. Final Intake Statement

The Constitutional Graph Steward is a proposed meta-skill for the agentic development harness.

It treats d3lt as a relational organism rather than a collection of features.

Its first responsibility is to preserve organism identity under change.

Its first prototype should model one relationship, Rating Slip → Loyalty accrual, and prove that graph-informed stewardship produces a safer development ruling than feature-first containment.

If successful, the Steward becomes the layer that deterministically applies the project’s accumulated patterns — SRM, Zachman, semantic canon, exemplar discipline, transactional outbox, topology maps, and governance artifacts — before implementation workers are delegated.

```
```
