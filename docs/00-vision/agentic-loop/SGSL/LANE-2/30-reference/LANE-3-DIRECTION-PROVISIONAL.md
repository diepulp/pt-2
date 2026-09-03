# Narrow Lane 3 Direction for Lane 2 Development

## Purpose

Lane 3 is the future execution plane downstream of Lane 2.

For the current Lane 2 `e3` exemplar, Lane 3 remains aspirational and is **not** implemented, selected, or generalized.

The Lane 2 team must preserve only the minimum interface needed so the current linear build pipeline can later be replaced or wrapped by a richer execution model without redesigning Lane 2 coordination semantics.

---

## Lane 3 responsibility

Lane 3 will eventually be responsible for executing already-authorized work.

Conceptually:

```text
Lane 2
coordination / convergence
        ↓
ExecutionIntent
        ↓
Lane 3
execution / retry / resume / proof
        ↓
ExecutionResult
        ↓
post-build semantic re-evaluation
```

Lane 3 may eventually own mechanics such as:

* workstream execution;
* dependency ordering;
* parallel execution;
* checkpointing;
* selective retry;
* execution-specific human gates;
* recovery after process failure;
* collection of implementation proof.

Lane 3 does not own:

* governance meaning;
* SGSL interpretation;
* capability eligibility;
* authority resolution;
* Lane 2 convergence;
* constitutional mutation;
* remediation scope expansion.

---

## Required Lane 2 seam

Lane 2 convergence should produce a bounded, typed execution handoff rather than directly encoding assumptions about the current linear build pipeline.

Conceptually:

```text
CaseState
    ↓
convergence
    ↓
ExecutionIntent
```

For the `e3` exemplar, `ExecutionIntent` should contain only what the current build path actually needs.

Its purpose is not to model a future execution engine.

Its purpose is to prevent Lane 2 from coupling its coordination semantics directly to today's execution mechanism.

---

## Execution return seam

The current build path should likewise be treated conceptually as returning an execution result:

```text
ExecutionIntent
    ↓
current build pipeline
    ↓
ExecutionResult
```

`ExecutionResult` should provide enough structured evidence for the post-build proof / SGSL re-evaluation step.

Lane 2 must not treat execution success as proof that the governed fracture is resolved.

The resulting implementation must still be evaluated against the governed semantic state.

---

## Current implementation posture

For the `e3` exemplar:

```text
ExecutionIntent
        ↓
thin adapter
        ↓
existing linear build machinery
```

No Lane 3 runtime is introduced.

The adapter may be trivial.

The exemplar should not add:

* execution subgraphs;
* a new workflow engine;
* distributed execution;
* durable side-effect orchestration;
* generic workstream scheduling;
* execution replay infrastructure;
* LangGraph subgraphs for build execution;
* Restate or equivalent durable execution infrastructure.

---

## Future runtime direction

A future Lane 3 may evaluate richer execution models such as:

* LangGraph subgraphs;
* durable workflow / execution runtimes;
* Restate-class durable execution;
* other explicit workflow engines.

No candidate is selected by the Lane 2 work.

The only requirement imposed now is that the Lane 2 handoff remain compatible with replacing the current linear build adapter later.

---

## Boundary rule

> **Lane 2 decides when the case is ready to execute. Lane 3 eventually decides how authorized work is executed.**

For the current exemplar:

> **Define the seam, use the existing build path, and stop there.**
