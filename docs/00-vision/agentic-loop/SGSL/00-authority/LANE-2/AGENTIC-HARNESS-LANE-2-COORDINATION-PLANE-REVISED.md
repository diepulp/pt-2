# Agentic Harness Lane 2 — Coordination Plane / Case Graph Direction

**Status:** Provisional architectural direction / exemplar hypothesis  
**Date:** 2026-08-31  
**Scope:** Lane 2 coordination-plane upgrade for the PT-2 agentic remediation harness, using Loyalty / RS→Loyalty `e3` as the first bounded case-graph exemplar  
**Consumes:** Lane 1 Software Governance Semantic Layer (SGSL) and its typed semantic contract  
**Not this document:** authorization to replace the existing feature/build pipeline, create a generalized execution engine, expand SGSL/org-graph coverage, introduce an autonomous agent swarm, or reopen Lane 1 semantics

---

## 1. Problem Statement

The harness already contains substantial specialized intelligence:

- feature intake and classification;
- PRD and architecture authorities;
- SIGP / split-brain diagnosis;
- domain-specific canon authorities;
- system-canon propagation oversight;
- SGSL / constitutional graph semantic evaluation;
- adversarial review;
- deterministic build execution and proof.

Lane 1 changes the starting point materially.

The former Steward prototype no longer needs to exist as a first-class coordination node whose terminal prose ruling is passed downstream. Its deterministic governance capability is being exposed as the **Software Governance Semantic Layer (SGSL)**:

```text
constitutional / org graph
        ↓
deterministic governance mechanics
        ↓
SGSL
 ├── query_governance(...)
 ├── evaluate_seam(...)
 └── get_evidence(...)
        ↓
typed, machine-readable governed result
```

The remaining problem is therefore **coordination among capabilities**, not access to governance meaning.

The existing harness is still predominantly staged:

```text
diagnose
   ↓
domain authority
   ↓
architecture / PRD
   ↓
build
   ↓
verification
   ↓
possible return to an earlier stage
```

This model remains vulnerable when:

- authority is contested;
- implementation evidence is incomplete;
- blast radius is not yet known;
- specialist findings contradict each other;
- a later observation invalidates only part of an earlier conclusion;
- human judgment is required;
- post-build evidence should reopen only an affected reasoning path;
- a failure may reveal a model gap rather than an ordinary nonconformance.

The Lane 2 problem is therefore:

> **How should the harness maintain one durable case state, consume SGSL semantic results, activate the right bounded capabilities, suspend for judgment when required, and converge into the existing deterministic delivery machinery without turning coordination into a new source of authority?**

---

## 2. Three-Lane Architecture

The current direction is explicitly three-layered.

```text
LANE 1 — MEANING
Software Governance Semantic Layer
"What is known?"
"What follows deterministically?"
"What evidence supports it?"
"What remains contested or unresolved?"

                ↓ typed semantic contract

LANE 2 — COORDINATION
Coordination Plane / Case Graph
"What capability is eligible next?"
"What is blocked?"
"What evidence is still required?"
"What human/judgment gate must be satisfied?"
"When has the case converged?"

                ↓ converged execution intent

LANE 3 — EXECUTION
Execution Graph / deterministic dispatch machinery
"Invoke the selected work."
"Persist execution."
"Retry / resume."
"Execute the frozen build path."
```

Lane 2 may use graph semantics internally, but it is **not** authorized by this direction to become the generalized execution engine.

Lane 1 resolves meaning.

Lane 2 coordinates case progression.

Lane 3 executes work.

These responsibilities must remain distinct.

---

## 3. Core Direction

> **Evolve the remediation harness from artifact-sequenced handoffs into a durable coordination plane in which specialized capabilities operate against a shared, typed case state; SGSL supplies governed meaning, the coordination plane determines eligibility and sequencing, and existing deterministic build machinery continues to execute converged intent.**

The coordination plane does not replace the constitutional graph.

It does not replace SGSL.

It does not replace the build pipeline.

It introduces a distinct case-scoped graph:

```text
CONSTITUTIONAL / ORG GRAPH
persistent architectural ontology

        ↓ exposed through

SGSL
governed semantic interface

        ↓ consumed by

LANE 2 CASE GRAPH
durable coordination state

        ↓ converges into

EXISTING BUILD PIPELINE
deterministic delivery
```

---

## 4. Design Thesis

The coordination-plane direction rests on seven propositions.

### P1 — Shared state matters more than universal shared context

Agents do not need every artifact or every other agent's transcript.

They need the relevant projection of the **same durable case state**.

### P2 — SGSL is the semantic authority interface

Lane 2 does not reconstruct governance meaning from raw graph topology, Steward prose, or scattered ADRs.

It consumes SGSL results.

### P3 — Artifact handoffs remain durable records, but are not the coordination substrate

FIBs, ADRs, PRDs, EXEC-SPECs, rulings, evidence artifacts, and risk registers remain institutional records.

Case progression should not depend on parsing them as conversational handoffs.

### P4 — Routing follows state, not stage number

Examples:

```text
authority_status = contested
    → authorized judgment / human gate

status = insufficient_evidence
    → evidence-acquisition capability

status = unsupported_scope
    → fail / scope escalation
      NOT ontology expansion

status = non_conformant
    → remediation reasoning

status = conformant
    → convergence candidate
```

### P5 — Coordination may choose capabilities, not governance outcomes

Lane 2 may determine:

```text
which capability is eligible next
which prerequisite is missing
which case branch must reopen
which human gate must be activated
```

Lane 2 may not determine:

```text
which governance-permitted alternative is correct
which authoritative site should exist
whether a contested authority becomes ratified
whether a candidate model gap becomes constitutional knowledge
```

Those remain judgment/authority responsibilities.

### P6 — Determinism increases as uncertainty decreases

```text
DISCOVERY / GOVERNANCE
conditional, iterative, graph-shaped
             ↓
       convergence gate
             ↓
DELIVERY
bounded, sequential, checkpointed
```

### P7 — Failure may change the case model, not automatically the constitution

Failure may indicate:

1. nonconformance with sufficient existing knowledge; or
2. evidence that existing governance cannot adequately represent the problem.

Lane 2 must route these differently.

Neither outcome authorizes automatic constitutional mutation.

---

## 5. Architectural Pattern

Lane 2 combines:

- **case-state graph** — conditional edges over typed state;
- **blackboard coordination** — specialists contribute bounded findings;
- **capability routing** — existing skills/tools remain bounded;
- **SGSL semantic consumption** — governance state comes from Lane 1;
- **human interrupt/resume** — judgment and ratification are explicit gates;
- **durable checkpoints** — case state survives interruption;
- **partial reopening** — failed proof reactivates only affected reasoning paths;
- **deterministic delivery handoff** — converged intent enters existing build machinery.

Target shape:

```text
                        HUMAN / JUDGMENT
                              ▲
                              │
                        explicit gate
                              │
                    ┌─────────┴─────────┐
                    │  LANE 2 CONTROL   │
                    │      PLANE        │
                    │ eligible / block  │
                    │ persist / resume  │
                    └─────────┬─────────┘
                              │
                        CASE BLACKBOARD
                              │
          ┌───────────────────┼───────────────────┐
          │                   │                   │
          ▼                   ▼                   ▼
        SGSL              SIGP / DIAGNOSIS    CODE TOPOLOGY
 governed meaning        fracture analysis    blast radius /
 evidence / status                           implementation facts
          │                   │                   │
          └────────────┬──────┴────────────┬─────┘
                       │                   │
                       ▼                   ▼
                DOMAIN AUTHORITIES      ARCHITECT /
                canon / invariants      PRD / design
                       │                   │
                       └─────────┬─────────┘
                                 ▼
                          DEVIL'S ADVOCATE
                                 │
                                 ▼
                         CONVERGENCE GATE
                                 │
                                 ▼
                       EXISTING BUILD PIPELINE
                                 │
                                 ▼
                             QA / PROOF
                                 │
                                 ▼
                      POST-BUILD SGSL CHECK
                                 │
                ┌────────────────┴────────────────┐
                ▼                                 ▼
           conformant                    unresolved / failed
              close                          affected branch
```

---

## 6. Lane 1 Consumption Contract

Lane 2 should treat SGSL as a bounded semantic dependency.

Expected capability families:

```text
query_governance(...)
evaluate_seam(...)
get_evidence(...)
```

Lane 2 does not need to know:

- NetworkX;
- `MultiDiGraph`;
- raw traversal mechanics;
- Steward-report internals;
- raw constitutional graph topology.

A Lane 2 node may consume a typed SGSL result containing, where applicable:

```text
subject / focus
governance state
authority state
findings
evidence
derivation provenance
human-decision requirement
permitted routes / obligations
uncertainty / boundary status
```

Lane 2 may project this information into case state.

It must not silently reinterpret or mutate it.

---

## 7. The Case Blackboard

The central Lane 2 primitive is a typed, durable **case blackboard**.

It is not a transcript.

It is not a replacement ontology.

It is not an alternate governance database.

It records current coordination state for one active case.

Provisional shape:

```yaml
case:
  id: loyalty-e3-remediation
  subject: meaning-accrual-basis
  lifecycle: active

semantic_state:
  sgsl_result_ref: null
  schema_version: null
  focus_ref: null
  observation_status: null
  authority_status: null
  human_decision_required: false
  permitted_routes: []
  required_artifacts: []
  evidence_refs: []
  derivation_refs: []
  limitations: []

implementation_state:
  observed_sites: []
  direct_dependencies: []
  transitive_dependencies: []
  competing_sites: []
  unknown_sites: []

findings:
  confirmed: []
  hypotheses: []
  contradictions: []
  unresolved_questions: []

remediation:
  must_change: []
  must_verify: []
  expected_breakage: []
  must_not_change: []
  unknown_requires_investigation: []

epistemic:
  existing_rule_violation: []
  candidate_model_gaps: []
  canonization_candidates: []

coordination:
  eligible_capabilities: []
  blocked_capabilities: []
  completed_capabilities: []
  pending_human_gates: []
  checkpoints: []
```

### Mutation rule

Every field must have one of:

- authoritative source;
- permitted producer;
- deterministic derivation rule;
- human-only mutation rule.

No node may rewrite the entire blackboard.

### SGSL projection rule

Values copied from SGSL remain semantically owned by Lane 1.

Lane 2 records:

```text
value
source result
schema/version
evidence reference
derivation reference
```

It does not promote a projection into a new governance fact.

---

## 8. Evidence, Authority, and Case-State Planes

Preserve three planes.

### Plane A — Constitutional authority

Contains:

- ratified ADRs;
- canon ownership;
- ubiquitous language;
- governing invariants;
- accepted human decisions.

Lane 2 cannot mutate this plane.

### Plane B — Observed implementation reality

Contains:

- code topology;
- callers/callees;
- producer/consumer relations;
- DTO/API propagation;
- tests;
- operator surfaces;
- observed bypasses;
- recomputation sites.

This is evidence, not authority.

### Plane C — Case coordination state

Contains:

- hypotheses;
- contradictions;
- open questions;
- remediation dispositions;
- eligibility state;
- pending human gates;
- convergence state;
- candidate epistemic findings.

The invariant remains:

```text
implementation topology ≠ architectural authority
case hypothesis         ≠ ratified fact
ratified observation    ≠ ratified authority
SGSL projection         ≠ Lane 2-owned governance fact
```

---

## 9. Findings and Event Contract

Lane 2 should not default to free-form agent-to-agent conversation.

The normal coordination transport should be typed state transitions or events.

Every material finding/event should preserve Lane 1 evidence discipline:

```yaml
event:
  id: event-042
  type: authority_conflict
  producer_capability: sgsl
  focus_ref: edge:e3
  evidence_refs: [...]
  derivation_ref: ...
  requested_capability: human_authority_resolution
```

```yaml
event:
  id: event-043
  type: dependency_analysis_request
  producer_capability: remediation_planner
  focus_ref: edge:e3
  roots:
    - rpc_close_rating_slip
    - mint_points_rpc
  requested_outputs:
    - direct_consumers
    - transitive_consumers
    - operator_surfaces
    - tests
```

```yaml
event:
  id: event-044
  type: semantic_challenge
  producer_capability: financial_model_authority
  target_finding_ref: finding:042
  focus_ref: meaning:accrual-basis
  evidence_refs: [...]
  reason: >
    Proposed remediation treats an observed projection as authority.
  requested_capability: reconsideration
```

Conversation remains available as an escalation mechanism when typed evidence and existing authority cannot resolve a contradiction.

Conversation is not the system bus.

---

## 10. Thin Coordination-Plane Contract

Lane 2 is deliberately weak.

### It may

- inspect typed case state;
- evaluate deterministic eligibility predicates;
- invoke or request SGSL capabilities;
- activate specialist reasoning capabilities;
- fan out independent evidence acquisition;
- join results;
- enforce prerequisites;
- suspend for human/judgment decisions;
- persist checkpoints;
- resume interrupted cases;
- reopen affected reasoning branches after failed verification;
- hand converged intent into existing deterministic delivery machinery.

### It must not

- decide domain truth;
- derive governance meaning independently of SGSL where SGSL covers the question;
- choose among governance-permitted alternatives when that choice belongs to judgment;
- assign an authoritative site;
- reinterpret an ADR;
- collapse contradictory specialist findings into fabricated consensus;
- mutate constitutional authority;
- expand remediation scope because code is reachable;
- decide that a candidate epistemic finding deserves canonization;
- execute generalized work on its own.

> **The coordination plane selects capabilities, not truth.**

---

## 11. Capability Classes

Lane 2 should begin with a small capability registry.

### 11.1 Semantic capabilities

Lane 1 SGSL:

```text
query_governance
evaluate_seam
get_evidence
```

### 11.2 Deterministic coordination capabilities

Examples:

- predicate evaluation;
- prerequisite checks;
- artifact presence;
- case-state validation;
- convergence evaluation;
- checkpoint persistence.

### 11.3 Specialist reasoning capabilities

Examples:

- split-brain authority diagnosis;
- domain canon review;
- lead architecture;
- Devil's Advocate;
- remediation planning.

These are not automatically allowed to mutate governance state.

### 11.4 Observation/tool capabilities

Examples:

- code-graph traversal;
- GitNexus/code-topology analysis;
- test inventory;
- DTO/API propagation scan;
- repository search;
- runtime/database evidence acquisition.

These acquire evidence.

They do not establish authority.

### 11.5 Judgment / human capabilities

Activated when:

- SGSL reports `human_decision_required`;
- authority remains contested;
- multiple governance-permitted alternatives remain and selection is not mechanically authorized;
- a constitutional distinction is proposed;
- a new authoritative site would need ratification.

### 11.6 Delivery handoff capability

Lane 2 may hand a converged, frozen case into the existing feature/build machinery.

The build machinery remains outside Lane 2's semantic authority.

---

## 12. Conditional Edge Semantics

Edges encode predicates over typed state.

Example:

```text
SGSL evaluation
     │
     ├── status = contested
     │          ↓
     │    JUDGMENT / HUMAN GATE
     │
     ├── status = insufficient_evidence
     │          ↓
     │    EVIDENCE ACQUISITION
     │
     ├── status = unsupported_scope
     │          ↓
     │    STOP / SCOPE ESCALATION
     │
     ├── status = internal_failure
     │          ↓
     │    FAIL CLOSED
     │
     └── deterministic obligations satisfied
                ↓
          NEXT ELIGIBLE CAPABILITY
```

Post-build:

```text
verification
     │
     ▼
post-build SGSL evaluation
     │
     ├── conformant
     │       ↓
     │   closure candidate
     │
     ├── known nonconformance
     │       ↓
     │   reopen affected remediation branch
     │
     └── unexplained / insufficient model
             ↓
        epistemic assessment
```

Cycles are permitted when they represent bounded refinement.

Unbounded cycles are failure and require:

- iteration ceilings;
- repeated-state detection;
- or human escalation.

---

## 13. Judgment Boundary

Lane 2 must inherit ADR-066's boundary.

SGSL may return:

```text
permitted alternatives
authority status
human-decision requirement
evidence
constraints
```

Lane 2 may route that result.

Lane 2 may **not** convert:

```text
permitted alternatives
```

into:

```text
selected governance answer
```

unless a separately-authorized judgment capability performs that act.

Therefore:

```text
SGSL
  ↓
permitted semantic space
  ↓
Lane 2 routing
  ↓
authorized judgment node
  ↓
recorded selection
```

The coordinator does not become a hidden Steward replacement.

---

## 14. Convergence Gate

The original provisional convergence shape over-prescribed one governance outcome by requiring:

```text
governing_authority_resolved = true
authoritative_site_named = true
```

Lane 2 should instead converge on **satisfied semantic obligations**, not a predetermined governance shape.

Provisional gate:

```yaml
convergence:
  fracture_characterized: true

  sgsl_evaluation_complete: true
  blocking_semantic_statuses_resolved_or_contained: true
  required_human_decisions_satisfied: true
  required_governance_artifacts_present: true

  competing_sites_identified: true
  blast_radius_classified: true
  unresolved_high_severity_unknowns: 0

  remediation_boundary_frozen: true
  must_not_change_boundary_declared: true

  adversarial_review_complete: true
  delivery_handoff_ready: true
```

The governing principle:

> **Convergence means that the obligations returned by Lane 1 and the case's evidence requirements have been satisfied or explicitly contained—not that Lane 2 has forced authority into a preferred shape.**

---

## 15. Deterministic Delivery Remains Outside the Exploratory Graph

After convergence:

```text
frozen remediation intent
        ↓
PRD / EXEC-SPEC
        ↓
bounded workstreams
        ↓
implementation
        ↓
tests / proof
        ↓
post-build SGSL evaluation
```

This remains desirable.

Lane 2 makes the reasoning/coordination phase graph-shaped.

It does not turn implementation into an autonomous swarm.

Generalized execution-graph machinery belongs to Lane 3 if later justified.

---

## 16. Failure as an Epistemic Transition

Lane 2 must distinguish:

```text
KNOWN-RULE FAILURE
implementation contradicts
existing sufficient authority
        ↓
repair
        ↓
no governance expansion
```

from:

```text
MODEL-INSUFFICIENCY FAILURE
observed reality cannot be
adequately represented or contained
by existing authority
        ↓
investigation
        ↓
candidate architectural distinction
        ↓
human-reviewed canonization
```

SGSL may expose that:

- evidence is insufficient;
- authority is contested;
- scope is unsupported;
- deterministic conformance failed.

Lane 2 coordinates the next capability.

Neither SGSL nor Lane 2 ratifies a new constitutional distinction.

### Governance Accretion Guardrail

A candidate model gap may advance only if:

1. remediation demonstrates the distinction under real conditions;
2. existing authority cannot adequately express it;
3. the distinction is reusable beyond the defective callsite;
4. it materially improves future classification, containment, or governance;
5. authorized human governance accepts it.

A bug is not automatically a new invariant.

A newly discovered dependency is not automatically a constitutional node.

A historical accident is not automatically architecture.

---

## 17. Context Management

Use four context layers.

### L1 — Constitutional context

Persistent authoritative source, exposed selectively through SGSL.

### L2 — Implementation context

Current topology/evidence, regenerable from code and runtime sources.

### L3 — Case context

Durable Lane 2 blackboard state.

### L4 — Capability working context

Minimum projection of L1–L3 required for one capability invocation.

Lane 2 should prefer SGSL projections and typed case-state references over loading entire governance artifacts into every reasoning node.

Every admitted context item should record why it is present.

---

## 18. Durability and Resume Semantics

Every meaningful coordination transition should be checkpointed.

Minimum durable state:

- case opened;
- capability activated;
- capability completed;
- SGSL result recorded;
- evidence emitted;
- finding accepted/challenged;
- human/judgment gate pending;
- human/judgment decision recorded;
- convergence achieved;
- delivery handoff created;
- verification failed;
- branch reopened;
- case closed.

A model/session restart must not require reconstructing the case from prose.

Artifacts remain durable institutional records.

Lane 2 checkpoints remain the durable **coordination record**.

Lane 3, if later built, owns durable generalized execution semantics.

---

## 19. Parallelism

Parallelism is allowed only where current case dependencies show independence.

Example:

```text
                 case fracture
                      │
          ┌───────────┴───────────┐
          ▼                       ▼
       SGSL query            code topology
          │                       │
          └───────────┬───────────┘
                      ▼
                     join
```

Do not parallelize unresolved dependent decisions merely because agents are available.

Concurrency is a property of dependency structure, not a throughput goal.

---

## 20. Loyalty `e3` as the First Coordination-Plane Exemplar

The first implementation remains bounded to the already-authorized Loyalty `e3` seam.

It should not generalize SGSL coverage.

It should not generalize the org graph.

It should not build a generic execution engine.

The experiment asks:

> **Can the existing specialist roster operate against one durable case state, consume SGSL semantic results directly, route only the necessary capabilities, preserve judgment/authority boundaries, and converge into the existing deterministic build pipeline more coherently than the current artifact-only handoff model?**

Candidate case graph:

```text
[CASE OPEN: e3]
       │
       ├───────────────┐
       ▼               ▼
   [SGSL QUERY]   [CODE TOPOLOGY]
       │               │
       └───────┬───────┘
               ▼
       [CASE STATE JOIN]
               │
               ▼
      judgment required?
          │           │
         yes          no
          │           │
          ▼           │
 [AUTHORIZED JUDGMENT]│
          │           │
          └─────┬─────┘
                ▼
       [BLAST-RADIUS CLASSIFY]
                │
        ┌───────┴────────┐
        ▼                ▼
 [DOMAIN REVIEW]    [DEVIL'S ADVOCATE]
        │                │
        └───────┬────────┘
                ▼
        [CONVERGENCE GATE]
                │
                ▼
        [PRD / EXEC HANDOFF]
                │
                ▼
      [EXISTING BUILD PIPELINE]
                │
                ▼
           [QA / PROOF]
                │
                ▼
      [POST-BUILD SGSL CHECK]
                │
       ┌────────┴─────────┐
       ▼                  ▼
 [CONFORMANT]       [NONCONFORMANT /
       │            UNEXPLAINED]
       ▼                  │
 [KNOWLEDGE              ▼
  CLOSURE]        [AFFECTED BRANCH /
                   EPISTEMIC ASSESSMENT]
       │                  │
       └──────────┬───────┘
                  ▼
               [CLOSE]
```

---

## 21. Exemplar Evaluation Criteria

### Coordination

- Did all capabilities operate against one current case state?
- Were stale artifact handoffs reduced?
- Could a capability challenge an earlier assumption without restarting the entire case?
- Were independent investigations safely joined?
- Did Lane 2 select capabilities without becoming a truth authority?

### Lane 1 integration

- Did Lane 2 consume SGSL typed results directly?
- Did it avoid raw graph traversal?
- Were SGSL evidence and derivation references preserved?
- Were uncertainty states routed appropriately?
- Were SGSL-owned semantic values treated as read-only projections?

### Governance

- Did implementation evidence remain distinct from authority?
- Did human/judgment-only decisions remain outside SGSL and Lane 2?
- Did Lane 2 avoid route-selection drift?
- Did case state avoid becoming a shadow governance database?

### Containment

- Was blast radius explicit before implementation?
- Were `must_change`, `must_verify`, `expected_breakage`, `must_not_change`, and `unknown_requires_investigation` preserved?
- Did code reachability avoid becoming remediation authority?

### Delivery

- Did convergence produce frozen enough intent for the existing pipeline?
- Did deterministic execution remain deterministic?
- Could post-build failure reopen only the affected reasoning branch?

### Learning

- Could the system distinguish ordinary nonconformance from model insufficiency?
- Did it avoid governance accretion?
- If a new distinction emerged, was it demonstrated before canonization was proposed?

---

## 22. Anti-Patterns

### AP-L2-01 — Steward-as-Mandatory-Node

Lane 2 invokes the historical Steward report whenever it needs governance state.

**Correction:** consume SGSL directly. A human-readable Steward-style report may remain a presentation adapter, not a coordination dependency.

### AP-L2-02 — Graph-Washed Pipeline

Existing stages are redrawn as nodes without shared state, conditional routing, challenge paths, or partial reopening.

**Correction:** graph semantics must change coordination behavior.

### AP-L2-03 — Super-Agent Coordinator

The coordinator summarizes specialists and decides what is true.

**Correction:** Lane 2 selects capabilities; semantic/judgment authorities decide.

### AP-L2-04 — Shared-Chat Blackboard

All agents share one growing transcript.

**Correction:** typed case state is canonical; conversation is escalation.

### AP-L2-05 — Reachability Equals Scope

Every transitive dependency becomes remediation work.

**Correction:** remediation surface = implementation reachability constrained by governed remediation intent.

### AP-L2-06 — Coordination-as-Judgment

Lane 2 chooses one governance-permitted alternative because it must "route" somewhere.

**Correction:** route to an authorized judgment capability.

### AP-L2-07 — Autonomous Constitutional Mutation

Case state writes back into constitutional authority.

**Correction:** authority transitions use existing authorized governance mechanisms.

### AP-L2-08 — Permanent Discovery

Capabilities continue exploring after sufficient convergence.

**Correction:** explicit convergence gate.

### AP-L2-09 — Governance Accretion

Every failure generates a permanent rule.

**Correction:** epistemic/canonization gate.

### AP-L2-10 — Premature Lane 3

Lane 2 builds generalized durable execution machinery before the coordination case is proven.

**Correction:** use the existing build pipeline after convergence; general execution-graph machinery remains Lane 3.

---

## 23. Industry Pattern Posture

The relevant industry patterns remain useful:

- executable/state graphs;
- blackboard coordination;
- human interrupt/resume;
- durable case state;
- conditional edges;
- fan-out/join;
- mixed deterministic/agentic systems;
- capability specialization;
- bounded context projection.

Lane 1 research adds two important constraints:

1. **semantic substrate first** — agents should consume governed semantic capabilities rather than raw graph mechanics;
2. **typed evidence provenance** — each finding/event should carry its own subject/evidence/derivation binding.

No framework selection is authorized by this direction.

---

## 24. Technology Posture

A future Lane 2 spike may compare only the smallest technologies needed for:

- typed case state;
- deterministic eligibility predicates;
- conditional edges;
- cycles;
- fan-out / join;
- human interrupts;
- checkpoint/resume;
- node/capability observability;
- bounded context projection;
- explicit authority controls.

Candidate references may include:

- a minimal in-house case-state machine;
- LangGraph-style state graphs;
- Google ADK workflow graphs;
- Microsoft Agent Framework workflow patterns.

A durable workflow engine or generalized execution runtime belongs to Lane 3 unless Lane 2 proves it is strictly required for the exemplar.

Do not choose a framework because it advertises "multi-agent."

---

## 25. Non-Goals

This direction does not authorize:

- replacing SGSL;
- recreating Steward governance logic in Lane 2;
- requiring the historical Steward report as a coordination dependency;
- replacing the feature pipeline;
- replacing the build pipeline;
- generalized autonomous software development;
- unrestricted agent peer chat;
- automatic governance mutation;
- generalized SGSL/org-graph coverage;
- repository-wide code-graph ingestion;
- removal of ADR/FIB/PRD/EXEC artifacts;
- removal of human architectural authority;
- dynamic creation of specialist agents;
- generalized execution-graph machinery;
- a new distributed-systems platform before the Loyalty exemplar proves the need.

---

## 26. Proposed First Slice

Build only enough Lane 2 machinery to coordinate the Loyalty `e3` case.

Minimum capabilities:

1. typed `case_state`;
2. SGSL result ingestion/projection;
3. capability registry for the bounded specialist roster;
4. deterministic eligibility predicates;
5. typed findings/challenges with `focus_ref`, evidence, and derivation references;
6. safe fan-out/join for independent evidence acquisition;
7. human/judgment interrupt;
8. blast-radius disposition state;
9. convergence predicate derived from semantic obligations;
10. handoff into the existing deterministic feature/build machinery;
11. post-build SGSL re-evaluation;
12. partial branch reopening;
13. knowledge-closure / governance-accretion gate;
14. durable case checkpoint/resume.

Explicitly deferred:

```text
generalized execution engine
generic agent scheduler
cross-case workflow platform
MCP transport requirement
automatic capability generation
generalized ontology tooling
```

---

## 27. Success Claim

The first slice should not claim:

> "The harness is now graph-based."

It should demonstrate:

> **For one known architectural fracture, bounded specialist capabilities operated against a durable shared case state; SGSL supplied governed meaning through a typed machine interface; Lane 2 selected eligible capabilities without selecting governance truth; human judgment remained explicit; blast radius and remediation boundaries converged into the existing deterministic build pipeline; post-build SGSL evaluation could reopen only the affected reasoning branch; and any architectural learning remained distinct from ordinary defect repair and gated against governance accretion.**

If demonstrated, a broader coordination-plane retrofit becomes evidence-based.

If Lane 2 merely reproduces the old pipeline with another state container, the experiment should be rejected.

---

## 28. Governing Maxims

```text
Lane 1 resolves meaning.
Lane 2 coordinates capability.
Lane 3 executes work.

The ontology describes the system.
SGSL exposes governed meaning.
The case graph coordinates inquiry.
Specialists contribute bounded judgment.
The coordinator schedules, but does not rule.
Humans ratify authority.
The build pipeline executes converged intent.
Failure may reopen the case graph.
Failure does not automatically rewrite the constitution.
```
