# Agentic Harness Coordination Model --- Execution Graph Upgrade

**Status:** Provisional architectural direction / exemplar hypothesis\
**Date:** 2026-08-17\
**Scope:** Upgrade path for the PT-2 agentic remediation harness, using
Loyalty / RS→Loyalty `e3` as the first bounded execution-graph exemplar\
**Derived from:** `AGENTIC-HARNESS-TOPOLOGY.md`, Post Org-Graph Loyalty
remediation direction, Constitutional Graph Steward retrofit, and
current industry agent-orchestration patterns\
**Not this document:** authorization to replace the existing
feature/build pipeline, generalize the Steward, expand org-graph
coverage, or introduce an autonomous agent swarm

------------------------------------------------------------------------

## 1. Problem Statement

The current remediation harness contains substantial specialized
intelligence:

-   feature intake and classification;
-   PRD and architecture authorities;
-   SIGP / split-brain diagnosis;
-   domain-specific canon authorities;
-   system-canon propagation oversight;
-   Constitutional Graph Steward governance binding;
-   adversarial review;
-   deterministic build execution and proof.

The weakness is no longer primarily the sophistication of the individual
agents. It is the **coordination model between them**.

The existing topology remains predominantly a staged handoff system:

``` text
diagnose
   ↓
domain authority
   ↓
propagation oversight
   ↓
PRD / architecture
   ↓
build
   ↓
verification
   ↓
possible return to an earlier stage
```

The org-graph retrofit introduced a new governance capability into this
topology, but it entered as another insertion point in the same broad
routing chain. The harness therefore gained a graph-shaped model of
architectural authority without gaining a correspondingly graph-shaped
execution model.

This matters because the remediation problems now being addressed are
not reliably linear. They contain:

-   unresolved authority;
-   competing semantic interpretations;
-   implementation facts discovered after planning begins;
-   transitive blast-radius questions;
-   cross-domain constraints;
-   human decision gates;
-   findings that can invalidate only part of an earlier conclusion;
-   manifested failures that may expose missing constitutional
    knowledge.

A linear pipeline can remain locally correct while its participants
operate on stale or incomplete views of the global problem. The existing
topology has already exhibited this class of coordination drift: skills
were individually well-defined while some remained unaware of governance
state established elsewhere in the harness.

The proposed upgrade therefore targets **coordination**, not wholesale
replacement of the specialist skills.

------------------------------------------------------------------------

## 2. Core Direction

> **Evolve the remediation harness from artifact-sequenced specialist
> handoffs into a durable, stateful execution graph in which specialized
> agents collaborate through a shared, typed problem state while
> preserving their existing authority boundaries.**

The execution graph does not replace the constitutional graph.

It introduces a second graph with a different purpose:

``` text
CONSTITUTIONAL / ORG GRAPH
    describes what the system means,
    what governs it, and where authority lies

EXECUTION GRAPH
    describes what reasoning or work is eligible
    to happen next for the current case
```

The constitutional graph is persistent architectural ontology.

The execution graph is a durable but case-scoped process operating
against that ontology.

They must not be collapsed.

------------------------------------------------------------------------

## 3. Design Thesis

The upgrade rests on six propositions.

### P1 --- Shared state is more important than universal shared context

Agents do not need every artifact or every other agent's conversation.

They need access to the relevant portion of the **same evolving case
state**.

### P2 --- Artifact handoffs remain necessary but are insufficient

ADRs, FIBs, PRDs, EXEC-SPECs, rulings, and risk registers remain durable
evidence and authority records.

They should cease being the only coordination substrate.

### P3 --- Routing should follow state, not only stage number

A finding such as `authority_status = contested` should activate a human
authority node.

A newly discovered downstream consumer should activate blast-radius
analysis.

A post-build conformance failure should reopen the affected reasoning
subgraph rather than restart the entire pipeline.

### P4 --- Determinism should increase as uncertainty decreases

Discovery and governance are naturally graph-shaped.

Execution after convergence should remain strongly deterministic.

``` text
DISCOVERY / GOVERNANCE
graph-shaped, iterative, conditional
             ↓
       convergence gate
             ↓
EXECUTION / DELIVERY
bounded, sequential, checkpointed
```

### P5 --- Specialists retain authority

The graph orchestrator schedules work. It does not become a super-agent
that interprets every domain.

Domain authorities, the Steward, SIGP, human decision makers, and the
build pipeline retain their existing decision boundaries.

### P6 --- Failure may change the model

A manifested failure can be:

1.  nonconformance with knowledge the system already possesses; or
2.  evidence that the constitutional model lacks a necessary
    distinction.

The execution graph must support both outcomes without automatically
turning every defect into new governance.

------------------------------------------------------------------------

## 4. Architectural Pattern

The proposed coordination model is a hybrid of:

-   **executable state graph** --- nodes and conditional edges determine
    eligible work;
-   **blackboard architecture** --- specialists contribute typed
    findings to shared case state;
-   **specialist-agent topology** --- existing skills retain bounded
    expertise;
-   **human-in-the-loop state transitions** --- authority decisions are
    explicit graph nodes;
-   **durable workflow/checkpoint semantics** --- reasoning survives
    interruption and resumes from known state;
-   **deterministic delivery pipeline** --- frozen work enters the
    existing build machinery rather than remaining an open-ended agent
    conversation.

The desired shape is:

``` text
                         HUMAN AUTHORITY
                               ▲
                               │
                         explicit gate
                               │
                      ┌────────┴────────┐
                      │ THIN ORCHESTRATOR│
                      │ schedule / gate │
                      │ persist / resume│
                      └────────┬────────┘
                               │
                         CASE BLACKBOARD
                               │
          ┌────────────────────┼────────────────────┐
          │                    │                    │
          ▼                    ▼                    ▼
        SIGP               STEWARD            CODE TOPOLOGY
     diagnosis /          governance /        implementation /
     classification       authority state     blast radius
          │                    │                    │
          └────────────┬───────┴────────────┬──────┘
                       │                    │
                       ▼                    ▼
                DOMAIN AUTHORITIES      ARCHITECT /
                canon / invariants      PRD / design
                       │                    │
                       └─────────┬──────────┘
                                 ▼
                           DEVIL'S ADVOCATE
                                 │
                                 ▼
                          CONVERGENCE GATE
                                 │
                                 ▼
                           BUILD PIPELINE
                                 │
                                 ▼
                             QA / PROOF
                                 │
                                 ▼
                       POST-BUILD STEWARD
                                 │
                ┌────────────────┴────────────────┐
                ▼                                 ▼
           conformant                    epistemic finding /
              close                       affected subgraph
```

------------------------------------------------------------------------

## 5. The Blackboard: Shared Case State

The central new primitive is a typed, durable **case blackboard**.

It is not a transcript and not a dumping ground for documents.

It records the current state of the problem in machine-readable form.

A provisional shape:

``` yaml
case:
  id: loyalty-e3-remediation
  subject: meaning-accrual-basis
  lifecycle: active

governance:
  governing_artifacts: []
  observation_status: ratified
  authority_status: contested
  authoritative_site: null
  human_decision_required: true

implementation:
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

execution:
  eligible_nodes: []
  blocked_nodes: []
  completed_nodes: []
  checkpoints: []
```

Every field requires a declared owner or mutation rule.

No agent may freely rewrite the entire blackboard.

------------------------------------------------------------------------

## 6. Evidence and Authority Planes

The execution graph should preserve three distinct planes.

### Plane A --- Constitutional authority

Contains:

-   ADR lifecycle and decisions;
-   canon ownership;
-   ubiquitous language;
-   governing invariants;
-   ratified human decisions.

Only authorized governance acts may change this plane.

### Plane B --- Observed implementation reality

Contains:

-   code topology;
-   callers/callees;
-   producer/consumer relationships;
-   DTO propagation;
-   tests;
-   operator surfaces;
-   observed bypasses and recomputation sites.

This plane is evidence, not authority.

It should be regenerable from current implementation.

### Plane C --- Case reasoning state

Contains:

-   hypotheses;
-   contradictions;
-   open questions;
-   requested investigations;
-   remediation dispositions;
-   convergence status;
-   candidate epistemic findings.

This is where agent collaboration occurs.

The governing invariant is:

``` text
implementation topology ≠ architectural authority
case hypothesis         ≠ ratified fact
ratified observation    ≠ ratified authority
```

------------------------------------------------------------------------

## 7. Agent Communication Contract

Agent-to-agent communication should not default to unrestricted
conversation.

The normal transport should be typed graph events.

Examples:

``` yaml
event:
  type: authority_conflict
  subject: meaning-accrual-basis
  producer: constitutional-graph-steward
  evidence_refs: [...]
  requested_capability: human_authority_resolution
```

``` yaml
event:
  type: dependency_analysis_request
  producer: remediation-planner
  roots:
    - rpc_close_rating_slip
    - mint_points_rpc
  requested_outputs:
    - direct_consumers
    - transitive_consumers
    - operator_surfaces
    - tests
```

``` yaml
event:
  type: semantic_challenge
  producer: financial-model-authority
  target_finding: finding-042
  reason: >
    Proposed remediation treats a projection as an authority fact.
  disposition_requested: reconsider
```

Conversational multi-agent deliberation remains available as an
**escalation mode** when a contradiction cannot be resolved through
typed evidence and existing authority.

Conversation is therefore a tool of synthesis, not the default system
bus.

------------------------------------------------------------------------

## 8. Thin Orchestrator Contract

The orchestrator is deliberately weak.

### It may:

-   inspect case state;
-   evaluate deterministic eligibility predicates;
-   activate specialist nodes;
-   fan out independent investigations;
-   join their results;
-   enforce prerequisites;
-   suspend for human decisions;
-   persist checkpoints;
-   resume interrupted cases;
-   route a failed verification back to the affected subgraph.

### It must not:

-   decide domain truth;
-   choose an authoritative site;
-   reinterpret an ADR;
-   collapse contradictory specialist findings into a fabricated
    consensus;
-   mutate constitutional authority;
-   expand remediation scope merely because implementation nodes are
    reachable;
-   decide that a candidate epistemic finding deserves canonization.

The orchestrator is a **scheduler and state-machine executor, not a
chief architect**.

------------------------------------------------------------------------

## 9. Node Classes

The initial execution graph should use a small number of node classes.

### 9.1 Deterministic nodes

Used where the transition can be mechanically evaluated.

Examples:

-   artifact exists / does not exist;
-   ADR lifecycle is accepted / conditional / superseded;
-   required evidence field is populated;
-   authority status is contested;
-   all required blast-radius dispositions exist;
-   build gates passed.

### 9.2 Specialist reasoning nodes

Existing agent skills perform bounded analysis.

Examples:

-   `split-brain-authority`;
-   `constitutional-graph-steward`;
-   domain canon authorities;
-   `lead-architect`;
-   `devils-advocate`.

### 9.3 Observation/tool nodes

Acquire implementation reality without deciding meaning.

Examples:

-   code-graph traversal;
-   test inventory;
-   DTO/API propagation scan;
-   repository search;
-   runtime or database evidence acquisition.

### 9.4 Human authority nodes

Required when the graph reaches a decision no agent is authorized to
make.

The node suspends execution until the human decision is recorded.

### 9.5 Deterministic execution nodes

Invoke the existing build pipeline only after convergence.

------------------------------------------------------------------------

## 10. Conditional Edge Semantics

Edges should encode predicates rather than narrative routing.

Example:

``` text
Steward ruling
     │
     ├── authority_status = contested
     │          ↓
     │     HUMAN ADR NODE
     │
     ├── implementation_evidence = insufficient
     │          ↓
     │     CODE TOPOLOGY NODE
     │
     └── authority ratified + impact map complete
                ↓
         REMEDIATION DESIGN
```

Another:

``` text
post-build verification
        │
        ├── conformant
        │      ↓
        │    close
        │
        ├── known invariant violated
        │      ↓
        │ reopen affected remediation node
        │
        └── unexplained failure
               ↓
          epistemic assessment
```

The graph should permit cycles.

A cycle is not failure when it represents legitimate refinement.

Unbounded cycles are failure and require iteration limits or human
escalation.

------------------------------------------------------------------------

## 11. Convergence Gate

The collaborative graph must not remain permanently exploratory.

Before execution, it must satisfy an explicit convergence predicate.

For the Loyalty exemplar, a provisional gate is:

``` yaml
convergence:
  fracture_characterized: true
  governing_authority_resolved: true
  authoritative_site_named: true
  competing_sites_identified: true
  blast_radius_classified: true
  unresolved_high_severity_unknowns: 0
  remediation_boundary_frozen: true
  must_not_change_boundary_declared: true
  adversarial_review_complete: true
  human_approval_present: true
```

Only then does the case enter deterministic delivery.

This preserves one of the strongest properties of the existing pipeline:
once the work is frozen, the build agent is not asked to redesign it
while implementing it.

------------------------------------------------------------------------

## 12. Deterministic Delivery Remains Linear

The execution-graph upgrade should **not** eliminate linear pipelines
where ordering is intrinsic.

After convergence:

``` text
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
post-build conformance
```

This is desirable.

The upgrade moves graph-shaped reasoning **before and around**
deterministic execution; it does not turn implementation into an
autonomous swarm.

------------------------------------------------------------------------

## 13. Failure as an Epistemic Transition

The graph must distinguish:

``` text
KNOWN-RULE FAILURE
implementation contradicts
existing sufficient authority
        ↓
repair
        ↓
no governance expansion
```

from:

``` text
MODEL-INSUFFICIENCY FAILURE
observed reality cannot be
adequately represented or contained
by existing authority
        ↓
repair / investigation
        ↓
candidate architectural distinction
        ↓
human-reviewed canonization
```

The Steward may identify the second possibility.

It may not ratify it.

### Governance Accretion Guardrail

A candidate model gap may advance toward canonization only if:

1.  remediation demonstrates the distinction under running conditions;
2.  existing authority cannot adequately express it;
3.  the distinction is reusable beyond the defective callsite;
4.  it materially improves future classification, containment, or
    governance;
5.  human authority accepts it.

A bug is not automatically a new invariant.

A newly discovered dependency is not automatically a new graph node.

A historical accident is not automatically constitutional knowledge.

------------------------------------------------------------------------

## 14. Context Management

A collaborative harness must avoid replacing linear drift with context
explosion.

Use four context layers.

### L1 --- Constitutional context

Persistent, authoritative, selectively retrieved.

### L2 --- Implementation context

Current topology and evidence, regenerable from code.

### L3 --- Case context

Durable state for the active remediation.

### L4 --- Agent working context

Only the minimum projection of L1--L3 needed for the current node.

Agents should receive **context projections**, not the entire repository
of governance artifacts.

The execution graph should record why each context item was admitted.

------------------------------------------------------------------------

## 15. Durability and Resume Semantics

Every meaningful transition should be checkpointed.

Minimum durable state:

-   node started;
-   node completed;
-   evidence emitted;
-   finding accepted/challenged;
-   human decision pending;
-   human decision recorded;
-   convergence achieved;
-   build started;
-   verification failed;
-   subgraph reopened;
-   case closed.

A model/session restart must not require reconstructing the reasoning
history from prose artifacts.

Artifacts remain the durable institutional record; graph checkpoints
remain the durable **execution record**.

------------------------------------------------------------------------

## 16. Parallelism

Parallelism is allowed only where nodes are independent relative to
current case state.

Example:

``` text
                  fracture
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
 governance analysis      code topology analysis
          │                     │
          └──────────┬──────────┘
                     ▼
                   join
```

Do not parallelize decisions with unresolved dependency relationships
merely because multiple agents are available.

The graph should make concurrency a property of dependency structure,
not a throughput optimization applied indiscriminately.

------------------------------------------------------------------------

## 17. Loyalty as the First Executable-Graph Exemplar

The first implementation should remain bounded to the already-authorized
Loyalty `e3` seam.

It should not generalize the org-graph.

The exemplar asks whether the existing specialist roster can operate
against one shared case state more coherently than through artifact-only
sequential handoffs.

### Candidate Loyalty graph

``` text
[CASE OPEN: e3]
       │
       ├───────────────┐
       ▼               ▼
[SIGP evidence]   [Steward ruling]
       │               │
       └───────┬───────┘
               ▼
      authority contested?
          │           │
         yes          no
          │           │
          ▼           │
     [HUMAN ADR]      │
          │           │
          └─────┬─────┘
                ▼
       [CODE TOPOLOGY MAP]
                │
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
          [PRD / EXEC]
                │
                ▼
         [BUILD PIPELINE]
                │
                ▼
           [QA / PROOF]
                │
                ▼
        [STEWARD RE-CHECK]
                │
       ┌────────┴─────────┐
       ▼                  ▼
 [CONFORMANT]      [NEW / UNEXPLAINED
       │              FAILURE]
       ▼                  │
 [KNOWLEDGE              ▼
  CLOSURE]        [EPISTEMIC ASSESSMENT]
       │                  │
       └──────────┬───────┘
                  ▼
               [CLOSE]
```

The exemplar succeeds only if the graph improves coordination without
weakening authority boundaries.

------------------------------------------------------------------------

## 18. Exemplar Evaluation Criteria

Compare the execution graph with the existing remediation route.

### Coordination

-   Did specialists operate against a common current problem state?
-   Were stale handoffs reduced?
-   Could a specialist challenge an upstream assumption without
    restarting the case?
-   Were parallel investigations safely joined?

### Governance

-   Did implementation evidence remain distinct from authority?
-   Did human-only decisions remain human-only?
-   Did the Steward avoid graph mutation and self-ratification?
-   Did the execution graph respect existing skill boundaries?

### Containment

-   Was the blast radius explicit before implementation?
-   Were `must_change`, `must_verify`, `expected_breakage`,
    `must_not_change`, and `unknown_requires_investigation` preserved?
-   Did code reachability avoid becoming automatic scope authority?

### Delivery

-   Did convergence produce a sufficiently frozen input for the existing
    build pipeline?
-   Did deterministic execution remain deterministic?
-   Could post-build failure reopen only the affected subgraph?

### Learning

-   Could the system distinguish ordinary nonconformance from model
    insufficiency?
-   Did it avoid governance accretion?
-   If a new distinction emerged, was it demonstrated before being
    proposed for canonization?

------------------------------------------------------------------------

## 19. Anti-Patterns

### AP-EG-01 --- Graph-Washed Pipeline

Representing the existing linear sequence as nodes and arrows without
introducing shared state, conditional activation, challenge paths, or
partial reopening.

**Correction:** The graph must change execution semantics, not diagram
style.

### AP-EG-02 --- Super-Agent Orchestrator

A coordinator summarizes every specialist output and decides what is
true.

**Correction:** Orchestrator schedules; authorities judge.

### AP-EG-03 --- Shared-Chat Blackboard

All agents share one ever-growing conversation.

**Correction:** Typed case state is canonical coordination substrate;
conversation is escalation.

### AP-EG-04 --- Reachability Equals Scope

Every transitive code dependency becomes remediation work.

**Correction:** permitted remediation surface = implementation
reachability ∩ governed remediation intent.

### AP-EG-05 --- Autonomous Constitutional Mutation

The graph updates architectural authority because several agents agree.

**Correction:** authority transitions require the existing authorized
governance mechanism and human decision where required.

### AP-EG-06 --- Permanent Discovery

Agents continue debating after sufficient convergence.

**Correction:** explicit convergence gate freezes the remediation
boundary.

### AP-EG-07 --- Governance Accretion

Every failure produces another permanent rule.

**Correction:** apply the epistemic/canonization gate.

### AP-EG-08 --- Agentic Everything

Deterministic checks and build steps are delegated to LLM judgment.

**Correction:** deterministic where possible, agentic where necessary.

------------------------------------------------------------------------

## 20. Industry Pattern Alignment

This direction is consistent with several converging industry design
patterns, but no external framework should become architecture by
default.

### Executable graphs

Modern agent frameworks increasingly model workflows as state plus nodes
plus conditional edges, supporting branches, loops, parallelism,
interruption, and resumption rather than only sequential chains.

### Blackboard / shared-state coordination

Specialists can collaborate by reading and contributing to a common
structured problem state rather than relying exclusively on direct
conversational handoffs.

### Human-in-the-loop workflow states

Human decisions are represented as suspend/resume points in execution
rather than informal exceptions to automation.

### Durable execution

Long-running workflows persist execution state so process or
model-session failure does not erase progress.

### Mixed deterministic and agentic orchestration

Sequential workflows remain appropriate for stable, ordered operations;
graph routing is most valuable where uncertainty, branching,
collaboration, or iterative discovery exists.

### Multi-agent specialization without authority collapse

Specialists remain bounded and a coordinator routes work without
becoming the source of domain truth.

The architectural lesson is therefore not "adopt framework X."

It is:

> **Adopt the execution semantics that match the problem, then select
> the smallest technology capable of implementing them.**

------------------------------------------------------------------------

## 21. Technology Posture

No framework selection is authorized by this direction.

A future spike may compare:

-   a minimal in-house state machine / DAG executor;
-   LangGraph-style state graph execution;
-   Google ADK graph workflows;
-   Microsoft Agent Framework workflow patterns;
-   a durable workflow engine beneath agent nodes where execution
    longevity justifies it.

The comparison should be driven by required semantics:

-   typed shared state;
-   conditional edges;
-   cycles;
-   fan-out / join;
-   human interrupts;
-   durable checkpoints;
-   partial replay;
-   node-level observability;
-   deterministic gates;
-   bounded context projection;
-   explicit authority controls.

Do not choose a framework because it supports "multi-agent."

------------------------------------------------------------------------

## 22. Non-Goals

This direction does not authorize:

-   replacing the existing feature pipeline;
-   replacing the build pipeline;
-   generalized autonomous software development;
-   agent swarms;
-   unrestricted peer-to-peer agent chat;
-   automatic governance mutation;
-   generalized Steward coverage beyond the current gate;
-   repository-wide code-graph ingestion;
-   removal of ADR/FIB/PRD/EXEC artifacts;
-   removal of human architectural authority;
-   dynamic self-creation of specialist agents;
-   a new distributed-systems platform before the Loyalty exemplar
    proves the need.

------------------------------------------------------------------------

## 23. Proposed First Slice

Build only enough execution-graph machinery to model the Loyalty
remediation case.

Minimum capabilities:

1.  typed `case_state`;
2.  node registry for existing relevant specialists;
3.  deterministic conditional routing;
4.  parallel governance + implementation-evidence acquisition where
    safe;
5.  typed findings and challenges;
6.  human authority interrupt;
7.  blast-radius disposition state;
8.  convergence predicate;
9.  handoff into the existing deterministic build pipeline;
10. post-build Steward re-check;
11. partial subgraph reopening;
12. knowledge-closure / governance-accretion gate;
13. durable checkpoint/resume.

Everything else remains deferred.

------------------------------------------------------------------------

## 24. Success Claim

The first slice should not claim:

> "The agentic harness is now graph-based."

It should be able to demonstrate:

> **For one known architectural fracture, specialized agents operated
> against a durable shared problem state; execution followed evidence
> and authority rather than a fixed stage sequence; human authority
> remained explicit; remediation converged into the existing
> deterministic build pipeline; post-build failure could reopen only the
> affected reasoning path; and any architectural learning was separated
> from ordinary defect repair and gated against governance accretion.**

If that claim is demonstrated under the Loyalty exemplar, a broader
harness retrofit becomes evidence-based.

If the graph merely reproduces the current pipeline with more
infrastructure, the experiment should be rejected.

------------------------------------------------------------------------

## 25. Governing Maxim

``` text
The ontology describes the system.
The execution graph coordinates inquiry.
Specialists contribute bounded judgment.
The orchestrator schedules, but does not rule.
Humans ratify authority.
The build pipeline executes converged intent.
Failure may reopen the graph.
Failure does not automatically rewrite the constitution.
```
