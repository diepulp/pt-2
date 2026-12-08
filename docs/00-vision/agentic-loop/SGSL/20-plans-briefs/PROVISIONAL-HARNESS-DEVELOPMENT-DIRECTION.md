# Provisional Harness Development Direction — Whole-System Organism Graph

**Status:** PROVISIONAL / FOR REVIEW — amended by `HARNESS-DIRECTION-AMENDMENT-01-ORG-GRAPH-RETROFIT-PLAN.md` (2026-09-18; AM-1…AM-10) and `HARNESS-DIRECTION-AMENDMENT-02-GOVERNANCE-EXECUTION-PLANE.md` (2026-09-19; AM-11…AM-18)  
**Purpose:** Correct agenda drift in the agentic harness and restore the original whole-system reasoning objective of the organism graph.  
**Context:** Derived from the Loyalty architecture-recovery arc and the observed limits of the current ADR-centric SGSL / Steward / Lane 2 harness.

---

## 1. Direction

The harness should return to its original purpose:

> **Provide agents with a coherent, queryable model of the application as a whole so they can reason across governance, domain responsibility, implementation reality, dependencies, and change impact.**

The current prototype proved that ADRs, Steward rulings, governance invariants, and authority state can be represented and queried through SGSL.

That proof was useful.

It is not yet the intended organism graph.

The Loyalty arc exposed the gap: the harness could describe the governed `e3` contradiction, but it could not see enough of the implementation topology to derive the architecture that produced it.

The next harness direction therefore prioritizes **semantic coverage of the running system** over additional execution choreography.

---

## 2. Agenda Correction

The harness drifted from:

```text
whole-system reasoning
        ↓
governance + implementation + domain semantics
        ↓
architectural understanding
        ↓
safer change
```

toward:

```text
known seam
        ↓
governance lookup
        ↓
human gate
        ↓
remediation coordination
```

The latter remains useful for governed execution.

It must not become the definition of the harness.

The organism graph should not exist primarily to govern already-known seams.

It should help expose:

- seams that are not yet represented;
- duplicated authority;
- ungoverned implementation;
- governed behavior that is not implemented;
- hidden producers and consumers;
- cross-context re-derivation;
- stale architectural assumptions;
- blast radius;
- implementation topology inconsistent with domain responsibility.

---

## 3. Findings Driving This Direction

The Loyalty architecture arc produced the following provisional conclusions.

### 3.1 SGSL / organism graph

Direct architectural value was limited.

The graph accurately represented governed facts where those facts had been modeled, but material Loyalty implementation surfaces were absent or incompletely connected.

Observed gaps included:

- live computation surfaces missing from the graph;
- disagreement between graph and SRM producer counts;
- incomplete downstream traversal;
- `derives` relationships not participating in expected consumer discovery;
- limited representation of SQL / RPC implementation reality.

Its strongest contribution was therefore:

> **showing where governance coverage stopped.**

### 3.2 Steward

The Steward successfully constrained authority and exposed unresolved governance.

Repeated execution against unchanged graph state added little value.

Its role remains useful as a governance / judgment layer, but it should not be mistaken for a whole-system architectural model.

### 3.3 Lane 2

Lane 2 contributed effectively to governed remediation mechanics, but almost nothing to an architecture-discovery arc that explicitly prohibited remediation.

This is not a failure of Lane 2.

It establishes a boundary:

> **coordination machinery should be invoked when durable execution coordination is needed, not by default for every architectural inquiry.**

### 3.4 GitNexus

GitNexus materially improved TypeScript reconnaissance.

It identified dependencies that grep missed and cheaply resolved importer questions.

Its coverage remained bounded:

- SQL functions were effectively opaque;
- `.rpc()` boundaries were not modeled;
- factory / runtime wiring produced incomplete impact graphs;
- context results were lower-bound rather than exhaustive.

It is useful implementation evidence, not a complete organism model.

### 3.5 Repository-first agents

The strongest architectural evidence came from multiple independent agents:

- reading code directly;
- reading ADRs directly;
- citing exact anchors;
- re-verifying historical claims;
- comparing findings across passes.

This currently provides the most reliable bridge between governance intent and implementation reality.

That capability should be absorbed into the organism-graph architecture rather than remain an external manual reconstruction step.

### 3.6 Governance process execution (added by Amendment 02)

Findings 3.1–3.5 are all *coverage* findings: the harness could not see enough of the system.

Phase 6 of the loyalty arc then failed for a different reason, and it is the sharper one:

> The controls that should have prevented the Phase-6 semantic failure **already existed in writing and
> had already been exercised twice**. They were not run, and nothing in the harness could report that.

SIGP (`docs/70-governance/SIGP/SEMANTIC_INTEGRITY_GOVERNANCE_PROTOCOL.md`) declares mandatory triggers
(§4.1), diagnostic passes (§7) that ask exactly the questions the post-hoc sweep answered, and a fracture
taxonomy (§8) already containing every category that sweep produced. `EXEMPLAR_SLICE_DISCIPLINE.md:232`
(status **Adopted**) requires that review to *precede* exemplar selection. None ran. The domain was also
never inducted into the SRL, whose Rule 8 preflight is the one deterministic semantic gate the project has
built — and whose implementation covers a single domain.

Measured corroboration (2026-09-19): 76 ADRs on disk against 11 cited in the constitution graph; four
`regulatory_mechanism` nodes, all runtime/DB, none a process control; `bound_evidence: []` on every
invariant, with the graph's own comment noting the vocabulary has no value for "controlled"; 8 pre-commit
hooks and 7 CI workflows demonstrating that the repo *can* bind controls, to which neither protocol was
wired.

The transferable concepts — protocol, trigger condition, required output, enforcing artifact, discharge
record, status lifecycle — are generic, and the same mechanism is already visible outside loyalty (the
constitution graph records ADR-039's discrepancy query written as a SQL comment and never built as a gate).

Full forensic record: `docs/00-vision/loyalty-canonization/90-status/PROTOCOL-COMPLIANCE-CORRECTION-PHASE-6.md`.
Consequences for this direction: Amendment 02, AM-11…AM-18.

---

## 4. Target Harness Model

The organism graph should evolve from an ADR-centric governance graph into a **multi-layer software ontology**.

Conceptually:

```text
                 GOVERNANCE
          ADRs / invariants / rulings
                    │
                    │ governs
                    ▼
DOMAIN ───── owns / means / publishes ───── IMPLEMENTATION
contexts                                     services
meanings                                     modules
responsibilities                             functions
facts                                         SQL / RPC
policies                                      tables / columns
                    │                        APIs
                    │ flows through           events
                    ▼                        projections
                 RUNTIME / DATA
            persistence / propagation
            producers / consumers
            reads / writes / emits
                    │
                    ▼
               DEPENDENCY GRAPH
         calls / derives / consumes /
         depends-on / affects / tests
```

No single layer is authoritative for every question.

Whole-system reasoning comes from their relationships.

---

## 5. Core Ontology Layers

### 5.1 Governance layer

Retain and strengthen the current SGSL strengths:

- ADRs;
- authority state;
- invariants;
- Steward rulings;
- required controls;
- containment;
- human-only decisions;
- supersession;
- provenance.

This layer answers:

> **What has the system decided?**

### 5.2 Domain-semantic layer

Add explicit representation of:

- bounded contexts;
- responsibilities;
- domain meanings;
- canonical facts;
- policies;
- ownership;
- producer / consumer semantics;
- semantic equivalence and distinction.

This layer answers:

> **What does the system mean?**

A code symbol must not automatically become a semantic identity.

A semantic identity must be traceable to implementation evidence.

### 5.3 Implementation layer

Represent real repository structures, including at minimum:

- TypeScript / JavaScript functions and modules;
- services;
- React / application consumers where architecturally relevant;
- SQL functions;
- Postgres RPCs;
- migrations;
- tables;
- materialized fields;
- constraints;
- triggers;
- APIs / routes;
- event producers and consumers;
- projections;
- tests.

This layer answers:

> **What actually exists?**

### 5.4 Data-flow / propagation layer

Represent how facts move:

- reads;
- writes;
- derives;
- consumes;
- emits;
- projects;
- materializes;
- republishes;
- caches;
- reconciles.

This layer answers:

> **How does a fact move through the system?**

### 5.5 Runtime / dependency layer

Where evidence is available, represent:

- call relationships;
- RPC boundaries;
- transaction boundaries;
- asynchronous propagation;
- dependency impact;
- test coverage;
- runtime ownership.

This layer answers:

> **What depends on what, and what changes if this moves?**

---

## 6. Required Cross-Layer Relationships

The value of the ontology comes from cross-layer edges.

Priority relationships include:

```text
governed_by
implements
owns
publishes
consumes
derives
re_derives
reads
writes
calls
invokes_rpc
emits
projects
materializes
reconciles
constrained_by
tested_by
supersedes
evidence_anchor
```

The graph should support queries such as:

> Which implementation surfaces realize this governed meaning?

> Which live implementation surfaces have no governance representation?

> Which meanings have multiple producers?

> Which consumers re-derive a meaning instead of consuming its owner?

> Which ADR asserts an invariant that no executable control enforces?

> Which graph edge is supported only by prose and not by implementation evidence?

> What is the blast radius of moving ownership of this fact?

> Which runtime consumers would break if this duplicate representation disappeared?

---

## 7. Neo4j Direction

Neo4j remains a credible target because the problem is fundamentally relational.

The value is not "move the existing YAML graph into Neo4j."

The value is:

> **make governance, implementation, semantic ownership, data flow, and dependency structure queryable in one connected ontology.**

A Neo4j migration should therefore not be treated as a storage-porting exercise.

Before migration, define:

- node classes;
- edge semantics;
- provenance model;
- evidence-anchor model;
- confidence / observation status;
- authority status;
- versioning / temporal posture;
- graph update authority.

The graph should distinguish:

```text
observed
governed
inferred
ratified
derived
stale
contested
```

These states must not collapse into one another.

---

## 8. Implementation Ingestion Priority

The highest-value next capability is **implementation-semantic ingestion**.

Priority order:

### P1 — SQL / Postgres

The Loyalty arc showed that the most important architectural behavior can live in migrations and RPC bodies.

Ingest at minimum:

- function definitions;
- RPC names;
- table reads / writes;
- column reads / writes;
- constraints;
- triggers;
- function-to-function calls;
- transaction-sensitive relationships.

### P2 — TypeScript / application graph

Leverage existing tooling where useful, but normalize results into the organism ontology:

- imports;
- callers;
- service dependencies;
- API calls;
- Supabase `.rpc()` invocation;
- queries;
- hooks / UI consumers where domain-relevant.

### P3 — Cross-language binding

Explicitly bridge:

```text
TypeScript .rpc("foo")
        ↓
Postgres function public.foo(...)
```

and similar boundaries.

Without this, whole-system traversal remains fragmented.

### P4 — Event / outbox flow

Represent:

- producer;
- event type;
- outbox authoring site;
- relay;
- consumer;
- projection;
- idempotency / replay controls.

### P5 — Tests as architectural evidence

Represent which executable tests prove:

- invariants;
- producer / consumer contracts;
- replay;
- reconciliation;
- authority assumptions.

Tests are evidence.

They are not governance truth.

---

## 9. Provenance and Confidence

Every implementation-derived graph fact should carry provenance.

Minimum provenance:

- repository revision;
- source path;
- source range or symbol;
- extractor / capability;
- observation timestamp;
- evidence class.

Where inference is involved, distinguish:

```text
directly_observed
statically_inferred
runtime_observed
governance_asserted
human_ratified
```

The graph must not silently promote an inferred call path into an authoritative architectural fact.

---

## 10. Architecture Reasoning Capability

Once coverage exists, SGSL should evolve from primarily governance mediation toward **cross-layer architectural queries**.

Candidate capabilities:

### `query_meaning(name)`

Returns:

- semantic owner;
- governance;
- implementation producers;
- consumers;
- representations;
- known re-derivations;
- confidence / evidence.

### `trace_fact(name)`

Returns:

```text
origin
→ transformations
→ persistence
→ propagation
→ consumers
```

### `evaluate_authority(name)`

Detects:

- zero owners;
- multiple owners;
- duplicate derivation;
- competing representations;
- implementation / governance disagreement.

### `impact_of(change)`

Returns evidence-backed affected:

- meanings;
- implementation surfaces;
- consumers;
- tests;
- governed invariants.

### `find_ungoverned_implementation()`

Surfaces implementation with material architectural behavior but no corresponding governance / semantic representation.

### `find_unimplemented_governance()`

Surfaces governed claims not supported by current repository reality.

### `find_unexecuted_protocol(act)`  *(Amendment 02, AM-16)*

The dual of `find_unimplemented_governance()`. Surfaces protocols whose **trigger conditions fired** for an
act under way and whose **required outputs do not exist** — including a claimed Review ID with no registry
entry. Output is a finding, never a block.

### `find_stalled_authority()`  *(Amendment 02, AM-17)*

Surfaces artifacts parked in a non-terminal status (`Proposed`, `Draft`, `candidate`) past a horizon with no
named owner. Measured: 9 `Proposed` ADRs; SIGP itself `Proposed` since 2026-05-17 and wired into no gate.

> **Sequencing note (AM-14).** A deterministic **governed-term index**, extracted from ratified ADR prose and
> existing SRL hard-fail lists, should precede embedding/vector retrieval. The reserved status of *settled*
> was already written down in three ADRs; the measured failure was precision, not recall, and a governed-term
> set is precisely a precision filter.

These are candidate directions, not frozen APIs.

---

## 11. Role of the Lead Architect

The Lead Architect should become a first-class consumer of the organism graph.

Its future intake should include:

- governed constraints;
- semantic ownership;
- implementation reality;
- contradictions;
- blast radius;
- confidence / provenance;
- known coverage gaps.

The Lead Architect should use the graph to synthesize architecture.

It should not reconstruct the system from ADRs alone.

The expected relationship becomes:

```text
organism graph
      +
repository evidence
      +
domain experts
      ↓
Lead Architect
      ↓
target architecture proposal
      ↓
human authority where genuinely required
```

---

## 12. Human Governance

Do not repeat the gate proliferation exposed by the `e3` experiment.

Default posture:

> **agency inside a bounded task; human interruption at genuine authority boundaries.**

Human approval should normally be reserved for:

- constitutional semantic ownership changes;
- new business-policy decisions;
- system-wide boundary changes;
- destructive or irreversible migration authority;
- unresolved material architectural tradeoffs;
- terminal ratification of architecture where appropriate.

Do not require human approval for:

- graph reconnaissance;
- evidence ingestion;
- implementation classification;
- dependency tracing;
- intermediate architecture drafts;
- ordinary assurance;
- artifact completeness.

Automated assurance should replace human certification wherever the decision is mechanical.

---

## 13. Lane 2 Position

Lane 2 should remain available, but it should not become the universal entry point to the harness.

Use Lane 2 when the task requires:

- durable case state;
- human interruption and resume;
- execution intent;
- post-build proof;
- governed closure / reopen semantics.

Do not invoke Lane 2 merely because a graph query or architecture investigation exists.

The architecture layer should be usable independently.

---

## 14. Steward Position

The Steward remains useful for:

- governance interpretation;
- authority conflict;
- containment;
- human-only judgment detection;
- governing-route selection.

Its future value increases if it can reason over richer organism evidence.

It should not become the repository crawler.

Implementation facts should be supplied by implementation-ingestion capabilities with explicit provenance.

---

## 15. Avoid Another Retrofit Trap

The next iteration MUST NOT become:

> "add whatever nodes Loyalty needs."

Loyalty is evidence of a systemic coverage problem.

The ontology extension should be derived from reusable software-system concepts:

- function;
- service;
- table;
- fact;
- event;
- context;
- owner;
- producer;
- consumer;
- call;
- read;
- write;
- derivation;
- propagation;
- governance;
- evidence.

The Loyalty architecture should then become a validation exemplar for the richer organism graph.

---

## 16. Proposed Development Sequence

### Phase A — Coverage model

Define the minimum reusable ontology required to represent:

- governance;
- domain semantics;
- SQL;
- TypeScript;
- data flow;
- producer / consumer relationships;
- evidence provenance.

No orchestration work.

### Phase B — Implementation ingestion exemplar

Use the Loyalty accrual area as a bounded exemplar.

Ingest enough current implementation reality that the graph can independently surface the already-known major findings:

- duplicate theo evaluation;
- close → accrual discontinuity;
- balance cache authority;
- policy capture / application drift;
- real downstream consumers.

The exemplar passes only if the graph derives these from repository evidence rather than receiving them as fixtures.

### Phase C — Cross-layer reasoning

Add queries that combine:

```text
governance
+
semantics
+
implementation
+
dependency
```

Validate using questions already answered manually by the Loyalty arc.

### Phase D — Architect integration

Make Lead Architect consume structured organism findings.

Test whether it can produce a materially better architecture brief with less repository archaeology and less prose re-narration.

### Phase E — Broader validation

Apply the model to at least one unrelated domain / seam.

The graph is not a whole-system ontology if it works only for Loyalty.

---

## 17. Success Criteria

The next harness arc succeeds when the organism graph can answer, with evidence:

1. **What does this meaning represent?**
2. **Who owns it?**
3. **Where is it implemented?**
4. **How many implementation sites produce or derive it?**
5. **Who consumes it?**
6. **Which consumers recompute it?**
7. **What governance constrains it?**
8. **Where do governance and implementation disagree?**
9. **What is the blast radius of changing it?**
10. **Which claims are unsupported because graph coverage is incomplete?**
11. **Which required protocol was triggered by this act and never executed?** *(Amendment 02, AM-16)*
12. **Which governed control is merely articulated rather than bound to something that runs?** *(AM-12)*

For the Loyalty exemplar specifically, the enriched graph should be able to recover the principal architecture findings without being manually told the answer.

---

## 18. Non-Goals

This direction does NOT authorize:

- another Loyalty remediation arc;
- Lane 3 implementation;
- additional orchestration merely for orchestration's sake;
- generic autonomous software modification;
- an unrestricted graph editor;
- automatic architectural ratification;
- replacing repository evidence with graph assertions;
- modeling every source-code symbol indiscriminately;
- porting the existing graph to Neo4j without first improving its ontology.

---

## 19. Primary Risk

The primary risk is repeating the same agenda drift at a larger scale:

```text
whole-system ontology
        ↓
one exemplar
        ↓
exemplar-specific machinery
        ↓
more governance around the machinery
        ↓
whole-system objective lost again
```

Every proposed capability should therefore answer:

> **Does this improve reusable whole-system reasoning, or only make the current exemplar easier to govern?**

If the answer is only the latter, it should not enter the organism core.

### 19.1 The governance form of the same drift (Amendment 02, AM-18)

There is a second drift path, and the loyalty arc has now walked it:

```text
a correct diagnostic protocol
        ↓
never bound to anything that runs
        ↓
skipped at the point of need
        ↓
its findings rediscovered afterwards, at cost
```

This direction currently ends in **queries** proven against an **oracle** — the same shape as a protocol
proven by review. Every proposed capability should therefore also answer:

> **Does this get run by something other than a human remembering to run it?**

Per AM-18, the exemplar should ship at least one control moved from *articulated* to *bound*, or the
program risks reproducing SIGP's failure one abstraction higher.

---

## 20. Provisional Thesis

> **The ADR-centric SGSL prototype validated machine-readable governance, but whole-system reasoning requires the organism graph to incorporate implementation semantics, domain ownership, data flow, and cross-language dependency evidence. The next harness iteration should expand semantic coverage before expanding coordination machinery.**

The goal is not a larger harness.

The goal is a more truthful model of the application.

If successful, architectural agents should spend less time reconstructing the system from prose and grep results, and more time reasoning over an evidence-backed representation of what the system actually is.
