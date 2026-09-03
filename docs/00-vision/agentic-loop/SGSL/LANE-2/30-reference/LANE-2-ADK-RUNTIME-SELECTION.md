# Lane 2 Coordination Plane Runtime Selection — Google ADK

> ⚠ **SUPERSEDED (technology direction only) — 2026-09-01.** Comparative research against the E3-R1..R8 admission-test criteria defined below found LangGraph OSS a closer fit for a control-plane-only Lane 2, specifically on E3-R3 (fan-out/join) and E3-R6 (partial reopening), and found the "avoid binding Lane 2 to a separate commercial control plane" concern in §7 below inapplicable once LangGraph is embedded directly (MIT-licensed core library) rather than via LangGraph Platform/Server. The current runtime direction is `LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md`. This document is retained as the rejected-alternative record and because its E3-R1..R8 criteria and failure-criterion framing (§8–9) remain the shared admission-test standard both runtimes were evaluated against. Google ADK 2.0 remains a live strategic alternative for future agent/tool composition, MCP, and A2A concerns — a Lane 3 question, not Lane 2, under current scoping.

**Status:** Provisional architectural selection  
**Date:** 2026-09-01  
**Scope:** Lane 2 coordination-plane runtime for the Loyalty / RS→Loyalty `e3` exemplar  
**Consumes:** Lane 1 Software Governance Semantic Layer (SGSL) and the provisional Lane 2 Coordination Plane / Case Graph direction  
**Decision posture:** Adopt Google Agent Development Kit (ADK) 2.0 as the presumptive single Lane 2 runtime; do not build a native PT-2 graph engine; retain LangGraph as a behavioral benchmark and fallback only.

---

## 1. Decision

Lane 2 should use **Google Agent Development Kit (ADK) 2.0** as the presumptive runtime for the Loyalty `e3` coordination-plane exemplar.

ADK should provide the generic coordination machinery required to execute the Lane 2 case protocol:

- graph-based workflow execution;
- deterministic routing;
- bounded agent / tool / function composition;
- fan-out and join;
- human-input suspension and resume where supported;
- session and workflow state;
- execution events;
- runtime lifecycle and observability hooks.

PT-2 should **not** implement a bespoke graph runtime unless the `e3` exemplar demonstrates a concrete ADK deficiency that cannot be resolved through a thin adapter without compromising the Lane 1 / Lane 2 / Lane 3 architecture.

The selected boundary is:

```text
LANE 1 — SGSL
governed semantic meaning
        ↓
PT-2 LANE 2 DOMAIN MODEL
CaseState
capability contracts
eligibility rules
authority boundaries
human-gate semantics
convergence rules
partial-reopening rules
        ↓
GOOGLE ADK 2.0
graph execution
routing
fan-out / join
agent / tool invocation
session / event lifecycle
interrupt / resume mechanics where applicable
        ↓
SPECIALISTS / HUMAN / EXISTING BUILD PIPELINE
```

The framework executes the coordination protocol.

PT-2 owns the meaning of that protocol.

---

## 2. Why ADK Is the Preferred Runtime

The Lane 2 problem is not simply agent orchestration.

It is the coordination of bounded capabilities against a governed, typed case state supplied in part by SGSL.

The provisional Lane 2 direction already establishes the governing separation:

```text
SGSL       → deterministic meaning
Lane 2     → eligibility / routing / convergence
Specialist → bounded reasoning
Human      → authority / judgment
Build      → deterministic execution
```

ADK is a strong fit because its current workflow model supports composition of deterministic functions, tools, agents, graph routes, parallel paths, joins, session state, and human-input patterns without requiring the workflow itself to become a reasoning authority.

This allows Lane 2 to remain a **governed state-transition system** rather than an autonomous super-agent.

---

## 3. What PT-2 Must Own

ADK must not become the owner of Lane 2 semantics.

The following remain PT-2-specific and must be defined independently of the runtime:

### 3.1 Case state

The durable `CaseState` contract, including the minimum required projections of:

- SGSL semantic state;
- implementation evidence;
- contradictions and findings;
- remediation obligations;
- pending investigations;
- human judgment gates;
- capability eligibility;
- convergence status;
- reopened / invalidated branches.

### 3.2 Capability contracts

Each Lane 2 capability must declare:

- what case-state fields it consumes;
- what fields it may produce or mutate;
- its eligibility conditions;
- its blocking conditions;
- whether its result is deterministic, specialist judgment, or human judgment;
- what evidence and provenance it must preserve.

### 3.3 Eligibility rules

Lane 2 routing must be defined by PT-2 predicates over governed case state.

Examples:

```text
authority_status = contested
    → human authority resolution eligible
    → build blocked

implementation evidence incomplete
    → topology / blast-radius capability eligible

semantic obligations satisfied
AND remediation surface bounded
AND no pending judgment gate
    → convergence evaluation eligible
```

ADK executes these routes.

It does not define them.

### 3.4 Convergence

Convergence must be a PT-2 predicate over state, not graph exhaustion.

Conceptually:

```text
converged =
    semantic obligations satisfied
AND blocking contradictions resolved
AND evidence requirements satisfied
AND remediation surface bounded
AND blast-radius disposition complete
AND no pending human gate
AND adversarial review passed
```

### 3.5 Partial reopening

A post-build or post-proof failure must invalidate only the affected reasoning dependency where possible.

PT-2 must define:

- what state is invalidated;
- which dependent conclusions become stale;
- which previously completed capabilities remain lawful;
- what becomes eligible again.

The runtime may help execute the reopened path, but the dependency semantics remain PT-2-owned.

---

## 4. What ADK Should Own

ADK should supply generic runtime behavior rather than PT-2 recreating it.

Expected ADK responsibilities:

```text
graph construction
node invocation
conditional routing
cycles
parallel branch execution
join behavior
agent / tool / function composition
workflow session lifecycle
workflow event lifecycle
runtime dispatch
human-input suspension / continuation where applicable
runtime observability hooks
```

These are commodity workflow concerns.

They are not differentiating PT-2 architecture.

---

## 5. Native Graph Engine Is Explicitly Deferred

The Loyalty `e3` exemplar must not introduce PT-2-native equivalents of:

```text
GraphEngine
WorkflowScheduler
CheckpointManager
ParallelExecutor
InterruptRuntime
AgentScheduler
ReplayEngine
GenericWorkflowPersistence
```

Building these components before ADK has been tested against the exemplar would prematurely turn Lane 2 into infrastructure development.

That would violate the same exemplar-first discipline already adopted elsewhere in PT-2:

> prove the smallest representative mechanism end-to-end before generalizing the infrastructure around it.

The Lane 2 exemplar should therefore prove the coordination semantics first, using an existing runtime.

---

## 6. LangGraph Position

LangGraph remains highly relevant, but it is **not part of the selected runtime topology**.

It should be retained as:

- a behavioral reference for typed shared state;
- a benchmark for checkpoint persistence;
- a benchmark for interrupt / resume;
- a benchmark for state history and replay;
- a benchmark for selective / partial reopening;
- a fallback runtime if ADK cannot satisfy the exemplar without substantial bespoke infrastructure.

The architecture is therefore **not**:

```text
ADK + LangGraph
```

It is:

```text
ADK
```

with LangGraph used as an external comparison standard.

The selection test is:

> Can ADK reproduce the required `e3` case protocol with a thin PT-2 semantic adapter, without PT-2 rebuilding LangGraph-like workflow infrastructure?

If yes, ADK remains selected.

If no, the runtime decision may be revisited.

---

## 7. Why Not Select LangGraph as the Primary Runtime

LangGraph remains technically strong, especially in:

- persisted graph state;
- interrupts;
- checkpoint history;
- replay;
- state forking;
- partial recovery.

However, ADK is favored strategically for Lane 2 because it provides a broader agent-runtime direction aligned with the longer harness evolution:

```text
today
local ADK graph coordination
        ↓
bounded specialists / tools
        ↓
future MCP capability boundaries where useful
        ↓
future A2A specialist separation where justified
        ↓
durable execution integration only when Lane 3 requires it
```

This trajectory fits the existing three-lane model without requiring MCP, A2A, or durable distributed execution in v0.

The preference for ADK is therefore not based on a claim that LangGraph is technically inadequate.

It is based on:

- sufficient task fit;
- open-source runtime availability;
- broader long-term agent ecosystem alignment;
- first-class agent / tool composition;
- future A2A compatibility;
- reduced incentive to bind Lane 2 operations to a separate commercial control plane;
- avoidance of a framework split across coordination and agent execution.

---

## 8. Exemplar Admission Test

ADK selection remains provisional until the Loyalty `e3` spike proves the following minimum behavior.

### E3-R1 — Typed case state

ADK can carry the required `CaseState` without reducing the coordination contract to conversational transcript state.

### E3-R2 — Deterministic routing

PT-2 predicates can determine capability eligibility and route execution without delegating control decisions to an LLM.

### E3-R3 — Fan-out and join

At least one real independent investigation can fan out and rejoin through typed state rather than prose concatenation.

### E3-R4 — Human gate

A judgment-required case can suspend with the pending gate represented durably enough to resume against the same case.

### E3-R5 — Restart / resume

The exemplar can survive process interruption and continue without reconstructing the case from agent conversation history.

### E3-R6 — Partial reopening

A later invalidation can reopen one affected reasoning branch without requiring the entire lawful case path to rerun.

### E3-R7 — Authority preservation

ADK routing never promotes coordinator output into semantic or architectural authority.

### E3-R8 — Build boundary preservation

Convergence produces bounded execution intent and hands it to the existing deterministic build machinery rather than expanding ADK into a generalized Lane 3 execution engine.

---

## 9. Failure Criterion

ADK should be rejected for Lane 2 if satisfying the exemplar requires PT-2 to build substantial substitutes for the workflow infrastructure the framework was selected to provide.

Examples of disqualifying outcomes:

- a custom checkpoint engine is required;
- a custom graph scheduler is required;
- human suspension / resume requires a second orchestration system;
- partial reopening requires reconstructing the entire runtime;
- graph state cannot remain cleanly separated from agent conversation state;
- deterministic PT-2 routing cannot be expressed without delegating control to an LLM;
- the adapter becomes large enough to constitute a bespoke workflow engine in practice.

If one of these conditions is demonstrated, LangGraph becomes the primary fallback candidate.

---

## 10. Durability Boundary

ADK adoption does not authorize Lane 2 to construct Lane 3 prematurely.

The `e3` exemplar should implement only the durability required to demonstrate:

```text
persist case
persist sufficient workflow state
suspend
restart
restore
resume
reopen affected branch
```

It should not introduce:

- distributed worker scheduling;
- generalized durable side-effect execution;
- infrastructure-wide retry semantics;
- durable HTTP orchestration;
- cross-service workflow execution;
- multi-case scheduling;
- generalized execution journaling.

ADK + Restate remains a future reference for stronger durable execution if Lane 3 eventually requires those capabilities.

It is not a Lane 2 v0 requirement.

---

## 11. Implementation Shape

The preferred implementation shape is:

```text
PT-2 coordination domain
│
├── CaseState
├── CapabilityDefinition
├── EligibilityRule
├── HumanGate
├── ConvergenceRule
├── InvalidationRule
└── EvidenceRef
        │
        ▼
thin ADK adapter
        │
        ▼
ADK graph workflow
        │
        ├── SGSL capability
        ├── topology / blast-radius capability
        ├── domain authority capability
        ├── architecture / PRD capability
        ├── adversarial review capability
        └── human input gate
                │
                ▼
        convergence predicate
                │
                ▼
        existing build pipeline
```

The PT-2 coordination domain should remain as framework-independent as practical.

ADK should be replaceable without redefining:

- what a case is;
- what a capability is;
- what a human gate means;
- what constitutes convergence;
- what evidence is valid;
- what reopening means.

---

## 12. Decision Summary

Lane 2 requires bespoke **coordination semantics**, not bespoke **coordination infrastructure**.

The existence of SGSL makes the coordination plane more codifiable, not less reusable: governed semantic state can be projected into typed case state and evaluated through deterministic eligibility and convergence predicates.

ADK is selected because it can provide the generic graph and agent-runtime machinery around those PT-2-owned rules while preserving a plausible long-term path toward richer agent capability composition.

LangGraph remains the reference standard for the persistence, interrupt, replay, and reopening behavior that ADK must demonstrate during the `e3` spike.

A native PT-2 graph engine remains explicitly deferred.

---

## Architectural Maxim

> **Own the governance semantics and case protocol. Use ADK as the single Lane 2 coordination runtime. Benchmark its behavior against LangGraph. Build native workflow infrastructure only if the exemplar proves that the framework boundary is insufficient.**
