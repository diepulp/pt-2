# Lane 1 Directive — Software Governance Semantic Layer

> **Redaction / identity correction — 2026-08-17:** This directive supersedes the earlier Lane 1
> “Neurosymbolic Mediation Layer” formulation. The target is now the **Software Governance
> Semantic Layer (SGSL)** — an **ontology-based semantic layer for software-governance agents**.
> “Neurosymbolic” is retained only as architectural lineage: LLM reasoning may consume this
> symbolic substrate, but Lane 1 itself is not defined as an autonomous neural reasoner.


**Status:** Proposed direction / pre-FIB authority seed  
**Date:** 2026-08-17  
**Lane:** 1 — semantic mediation  
**Working replacement for:** Constitutional Graph Steward / Steward  
**Target:** d3lt agentic harness  

---


## Corrected Architectural Identity

Lane 1 does **not** turn the existing Steward report generator into a generalized agent.

It extracts and stabilizes the semantic capability underneath the Steward as a reusable software-governance substrate:

```text
software-governance agent / Steward consumer
                 │
                 │ semantic request
                 ▼
     SOFTWARE GOVERNANCE SEMANTIC LAYER
                 │
        ┌────────┼────────┐
        ▼        ▼        ▼
      Query   Evaluate  Evidence
        │        │        │
        └────────┼────────┘
                 ▼
     constitutional / org graph
     + deterministic governance rules
     + admitted implementation evidence
```

The existing Steward-style ruling becomes **one consumer or composition surface** over the SGSL. It is no longer the architectural substrate itself.

The governing distinction is:

```text
Steward-style ruling
    = governance consumer / report composition

SGSL
    = reusable ontology-backed semantic capability

MultiDiGraph
    = current internal symbolic implementation substrate
```

The SGSL should initially be mostly symbolic and deterministic. The consuming agent supplies open-ended reasoning. This keeps the semantic boundary reproducible, testable, and independent of any particular LLM or coordination engine.


## 1. Directive

Evolve the current **Steward** into a **Software Governance Semantic Layer (SGSL)**: a bounded semantic control plane that mediates between human intent, ratified system meaning, implementation evidence, and downstream agent execution.

The SGSL is not a larger reviewer and not an autonomous architect. It is the system boundary through which ambiguous development intent becomes a **grounded, typed, evidence-bearing semantic contract** that execution machinery can safely consume.

The architectural split is:

```text
human / agent intent
        │
        ▼
┌──────────────────────────────────────┐
│   SOFTWARE GOVERNANCE SEMANTIC LAYER      │
│                                      │
│  neural interpretation               │
│        +                             │
│  symbolic constitutional reasoning  │
│        +                             │
│  evidence / authority boundaries    │
└──────────────────────────────────────┘
        │
        │ semantic API / ruling contract
        ▼
   coordination plane
        │
        ▼
 minimal execution graph
        │
        ▼
 existing specialist agents / tools
```

**Lane 1 builds only the mediation layer.** The coordination plane and execution graph are successor lanes and must not be smuggled into this work.

---

## 2. Why the Steward Name Is No Longer Sufficient

The Steward prototype proved a narrower proposition: a consumer can query the organism graph, reason over grounded answers, preserve traversal evidence, distinguish observation from authority, and escape to human decision rather than fabricate ownership.

That remains the kernel. But **Steward** describes a role; it does not adequately describe the architectural boundary now intended.

The evolved component mediates between different epistemic forms:

- natural-language intent;
- symbolic organism identity and relationships;
- ratified ADR / canon authority;
- implementation observations;
- uncertainty and contested authority;
- executable downstream work.

The new name should therefore describe the function rather than anthropomorphize the component.

**Working canonical term:** `Software Governance Semantic Layer`  
**Working shorthand:** `SGSL`

The old terms `Steward`, `Constitutional Graph Steward`, and `steward_ruling` remain historical aliases until a later migration decision explicitly renames schemas, skills, files, and commands.

---

## 3. Architectural Identity

The SGSL is simultaneously three things.

### 3.1 Neurosymbolic agent

It uses model reasoning where interpretation and judgment are required, while grounding those judgments in deterministic symbolic structures and bounded query operations.

The neural side may:

- interpret a proposed change;
- identify likely semantic concerns;
- reconcile evidence;
- explain conflicts;
- classify ambiguity;
- formulate a bounded recommendation.

The symbolic side must:

- identify organs, meanings, edges, invariants, decisions, fractures, and exclusions;
- traverse known relationships deterministically;
- expose provenance and graph version;
- enforce authority-state distinctions;
- reject impossible or unauthorized claims;
- preserve fail-closed boundaries.

Neither side is sufficient alone.

### 3.2 Semantic boundary

The SGSL is the boundary between **intent** and **execution**.

Raw prompts should not directly become execution topology when the requested work touches governed meaning, cross-context relationships, authority, lifecycle, or known fractures.

The mediation boundary converts an underspecified request into a machine-consumable semantic contract or refuses to do so when the system lacks sufficient authority.

### 3.3 Semantic API

The SGSL exposes meaning, not workflow implementation.

Its contract answers questions such as:

```text
What is being changed?
Which governed meanings are implicated?
Which organs and relationships participate?
What authority governs them?
What evidence supports that conclusion?
Where is authority contested or absent?
What must be preserved?
What must be excluded?
What human decision is required, if any?
What downstream capability is admissible next?
```

The consumer should not need to understand the internals of graph traversal, ADR lifecycle reconciliation, or evidence gathering. Those are hidden behind the semantic boundary.

---

## 4. Preserved Constitutional Invariant

The rename does **not** relax the original invariant:

```text
The constitution is static authority.
The graph engine is dynamic access.
The mediation layer is a consumer and reasoner.
No agent owns organism identity.
```

The SGSL may interpret, query, reconcile, and recommend.

It may not make an unresolved constitutional claim true merely by asserting it.

When authority is contested, absent, or requires a new product/architecture choice, the lawful output is an explicit human-decision requirement — not probabilistic invention.

---

## 5. Lane 1 Goal

Establish the smallest generalized SGSL that can mediate more than the original Loyalty exemplar **without becoming a workflow platform**.

Lane 1 succeeds when the system has a stable semantic boundary that can accept a bounded change request and return a reproducible mediation result grounded in the existing organism/governance substrate.

The goal is **not** autonomous development.

The goal is to make downstream autonomy safer by ensuring execution receives a semantically resolved contract instead of a raw prompt.

---

## 6. Lane 1 Exemplar Discipline

Apply vertical-collapse discipline.

Do not generalize the entire harness at once. Prove the SGSL against the smallest representative pair of request classes that exercise materially different mediation behavior.

Recommended exemplar pair:

1. **Contested-authority request** — the existing RS→Loyalty accrual seam, where the correct outcome requires human decision rather than invented authority.
2. **Settled-authority request** — one already-canonized, mechanically decidable seam where the SGSL can return a bounded admissible contract without reopening architecture.

The pair must prove that the mediation layer can distinguish:

```text
known + governed + admissible
            from
known fracture + unresolved authority + requires decision
```

One happy-path exemplar alone is insufficient.

---

## 7. Required Capability Surface

Lane 1 should deliver only the capabilities necessary to prove the mediation boundary.

### 7.1 Intent normalization

Accept a bounded natural-language change request and derive a typed request representation sufficient for symbolic resolution.

This is not unrestricted prompt-to-plan generation. Ambiguous mappings must remain visible and may require investigation or human clarification.

### 7.2 Symbolic grounding

Resolve the normalized request against the organism/governance graph using deterministic queries and frozen identifiers.

Every material mechanical claim must retain traversal/evidence provenance.

### 7.3 Authority reconciliation

Distinguish at minimum:

- observed fact;
- ratified observation;
- governing decision;
- decision lifecycle/status;
- implemented posture;
- bypassed posture;
- contested authority;
- missing authority.

Implementation prevalence must never substitute for semantic authority.

### 7.4 Boundary synthesis

Produce a bounded semantic contract naming, where applicable:

- implicated meanings;
- affected organs / relationships;
- governing decisions;
- known fractures;
- invariants to preserve;
- explicit exclusions;
- containment obligations;
- evidence references;
- unresolved questions;
- human decision requirement;
- admissible next capability/action class.

### 7.5 Fail-closed escalation

The SGSL must be able to say, in machine-readable form:

```text
insufficient_evidence
requires_investigation
requires_human_decision
not_admissible
```

Uncertainty is an output state, not an error to be hidden by model confidence.

### 7.6 Reproducibility

A mediation result must pin the relevant authority/graph version and evidence so that the mechanical portion can be re-derived later.

---

## 8. Semantic Contract Direction

Do not freeze the final schema in this directive, but the Lane 1 output should evolve from `steward_ruling` toward a neutral mediation contract, provisionally:

```yaml
semantic_mediation:
  request:
    raw_intent: ...
    normalized_intent: ...

  grounding:
    graph_version: ...
    implicated_meanings: []
    affected_organs: []
    affected_relationships: []
    governing_decisions: []
    known_fractures: []
    traversal_evidence: []

  authority:
    status: settled | contested | absent
    authoritative_site: ... | null
    human_decision_required: true | false
    human_decision_reason: ... | null

  boundary:
    invariants: []
    containment: []
    explicit_exclusions: []
    unresolved: []

  disposition:
    outcome: admissible | admissible_with_containment | requires_investigation | requires_decision | reject
    next_capability: ... | null
```

The exact field set belongs to downstream specification. The load-bearing property is that **grounded facts, authority state, boundary, and disposition remain separate**.

---

## 9. Evidence-Plane Separation

Lane 1 must preserve the distinction already established by the prototype:

```text
constitutional / semantic graph  → what the system says things mean
implementation-reality graph     → what the code currently does
```

Implementation evidence may strengthen, contradict, or reveal bypass of a governed claim. It may not silently mutate constitutional identity.

If a code graph or repository analysis discovers a new implementation site, that site enters mediation as an **observation** until its semantic relevance is established.

Do not merge code topology and constitutional authority into one undifferentiated graph.

---

## 10. Hard Boundaries

Lane 1 must **not** build:

- the coordination plane;
- an agent scheduler;
- a generic workflow engine;
- a LangGraph-style orchestration platform;
- autonomous task decomposition and dispatch;
- autonomous code modification;
- autonomous graph mutation;
- automatic ADR approval;
- CI-wide enforcement;
- continuous repository surveillance;
- generalized RAG infrastructure;
- a new graph database;
- a generic multi-agent message bus;
- remediation execution;
- a replacement for FIB / ADR / PRD / EXEC authority.

The SGSL may identify the lawful next capability. It does not execute that capability in Lane 1.

---

## 11. Relationship to Existing Pipeline Authority

The SGSL does not replace the feature pipeline or artifact hierarchy.

Its role is to provide a semantic precondition and mediation contract when a request crosses boundaries where raw feature intent is insufficient.

Conceptually:

```text
request
  ↓
SGSL semantic mediation
  ↓
resolved / bounded semantic contract
  ↓
existing human-governed artifact pipeline
  ↓
future coordination plane
  ↓
minimal execution graph
```

Where a FIB is the human scope authority for **what feature is wanted**, the SGSL supplies machine-readable context for **what that request means inside the organism and what semantic constraints govern it**.

Neither should absorb the other.

---

## 12. Lane 1 Success Criteria

Lane 1 is complete when all of the following are demonstrated against real repository state:

1. A natural-language request can be normalized into a bounded semantic query without manually selecting the final graph traversal.
2. Mechanical claims are derived from symbolic sources and carry reproducible evidence.
3. Neural judgment and symbolic facts are distinguishable in the output contract.
4. The contested-authority exemplar routes to human decision without inventing an owner.
5. The settled-authority exemplar produces an admissible bounded contract without unnecessary human escalation.
6. The same mediation contract shape represents both exemplars.
7. The organism graph remains read-only throughout mediation.
8. Implementation evidence cannot upgrade itself into constitutional authority.
9. The result names explicit containment/exclusions sufficient for a downstream coordinator to avoid obvious scope expansion.
10. No coordination or execution machinery is required to prove the above.

---

## 13. Expansion Gate

Only after Lane 1 passes may Lane 2 define the **coordination plane** that consumes the semantic API and chooses/arranges specialist capabilities.

Lane 2 must treat the Lane 1 contract as input; it must not re-derive or override semantic authority opportunistically.

Only after coordination semantics are proven should a later lane construct the **minimal execution graph** that sequences actual agents/tools.

The intended progression is therefore:

```text
Lane 1 — meaning
    Software Governance Semantic Layer
            ↓
Lane 2 — coordination
    capability selection / dependency ordering
            ↓
Lane 3 — execution
    minimal execution graph
```

This sequencing is deliberate:

> **Meaning before coordination before execution.**

Do not build orchestration to compensate for unresolved semantics.

---

## 14. Naming / Migration Rule

Do not perform a repository-wide rename as the first act.

The Steward artifacts are proven historical substrate. Lane 1 should first establish the replacement concept and contract, then explicitly decide which identifiers are migrated.

Until that decision:

- `Steward` = historical prototype role;
- `steward_ruling` = historical prototype contract;
- `Software Governance Semantic Layer` = target architecture;
- `semantic_mediation` = provisional target contract name.

Compatibility aliases may exist during transition, but new architecture prose should use the SGSL terminology.

---

## 15. Overengineering Guardrail

The principal Lane 1 risk is turning semantic mediation into a generalized agent platform before its value is proven.

Reject any proposed work whose primary justification is:

- future multi-agent scale;
- generic orchestration reuse;
- arbitrary workflow support;
- dynamic plugin ecosystems;
- autonomous self-modification;
- broad knowledge ingestion;
- enterprise policy engines;
- runtime graph infrastructure unrelated to the exemplar pair.

The smallest useful SGSL is a **semantic boundary with two proof cases**, not a platform.

---

## 16. Final Directive

Retire the Steward as the target abstraction, but preserve what it proved.

Build Lane 1 as a **Software Governance Semantic Layer** that combines model interpretation with deterministic constitutional grounding and exposes the result through a bounded semantic API.

It must know the difference between:

```text
what was requested,
what exists,
what is observed,
what is ratified,
what is authoritative,
what remains contested,
and what may lawfully happen next.
```

Then stop.

Do not coordinate agents yet.  
Do not build the execution graph yet.  
Do not let the mediator become the authority it mediates.

### One-line invariant

> **The SGSL resolves meaning for execution; it does not execute, and it does not own the meaning it resolves.**

---

## Redaction Clarifications

The following interpretations supersede any residual ambiguity inherited from the original Lane 1 wording.

### 1. Semantic API, not raw graph API

The public contract should expose governed capabilities such as:

```python
query_governance(...)
evaluate_seam(...)
get_evidence(...)
trace_authority(...)
check_conformance(...)
```

It must not expose unrestricted `MultiDiGraph`, NetworkX traversal, or storage-specific operations to consuming agents.

### 2. Query / Evaluate / Evidence are the primary v0 capability families

- **Query** answers what is known under current governance.
- **Evaluate** applies deterministic constraints to admitted facts and observations.
- **Evidence** exposes inspectable support for material conclusions.
- A `next_capability` or equivalent field may identify what kind of capability is required next, but it is advisory semantic output, not orchestration.

### 3. Structured result is the machine contract

Lane 1 must not merely wrap prose in JSON. Material conclusions should be represented as typed fields: authority state, observation state, conformance state, findings, violated constraints, evidence references, limitations, human-decision requirements, and supported next capability.

Prose may remain as a human-facing rendering of the same structured result.

### 4. Lane 1 does not coordinate execution

The SGSL does not select or schedule agents, checkpoint a case, manage concurrency, or execute remediation. Those responsibilities belong to Lane 2's minimal coordination plane / execution graph.

### 5. Authority firewall remains unchanged

```text
ratified observation ≠ ratified authority
implementation topology ≠ semantic authority
graph reachability ≠ remediation scope
agent confidence ≠ governance ratification
```

Programmatic reachability must not weaken these boundaries.

### 6. v0 remains exemplar-bounded

A broader semantic API does not imply broader governance coverage. Lane 1 v0 should preserve the existing Loyalty `e3` exemplar and prove semantic parity with the current Steward result before generalizing coverage.

### 7. Storage technology remains replaceable

NetworkX `MultiDiGraph` is the current symbolic engine, not the consumer contract. The SGSL should remain stable if the internal representation later moves to another graph, rule, or ontology technology.

---

## Revised Lane 1 Governing Maxim

> **Agents reason over governed software meaning through the SGSL; they do not infer governance directly from raw graph topology.**

And:

> **The SGSL resolves software-governance meaning for consumers. It does not execute work, schedule agents, ratify authority, or own the meaning it resolves.**

