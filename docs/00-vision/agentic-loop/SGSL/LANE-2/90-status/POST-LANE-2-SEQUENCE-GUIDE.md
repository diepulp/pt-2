# Post-Lane-2 Sequence Guide

## Purpose

Lane 2 is complete. The harness has proven a small, durable, governed coordination path for the `e3` exemplar, but the seam itself is still unresolved.

This guide defines the immediate sequence after Lane 2. Its purpose is to move from **governed coordination** to **actual remediation** without prematurely opening another architecture arc.

The governing validation question is:

> **Does simplicity arise from complexity?**

Lane 2 is validated only if the next real remediation becomes materially simpler by reusing the substrate already built. If the next seam requires another EXEC-097-sized constitutional effort, that is evidence of overengineering or an abstraction that failed to earn its cost.

---

## Current Harness Capability

The harness now has three realized layers of functionality.

### Lane 1 — Semantic Truth

SGSL can evaluate the governed state of the seam through `semantic_mediation()`.

It can expose, in typed form:

- competing authority sites;
- governing obligations;
- known fractures;
- evidence;
- unresolved contradictions;
- human-decision requirements;
- the current semantic basis.

Lane 1 remains read-oriented. It does not remediate the seam or mutate the constitutional graph.

### Lane 2 — Durable Governed Coordination

Lane 2 can now carry one governed `e3` case across time and process boundaries.

It can:

- open a durable case;
- fan out independent evidence capabilities;
- preserve contradictory findings rather than flatten them;
- compute deterministic eligibility and named blocking predicates;
- suspend for human authority;
- survive process death;
- bind a human decision to the exact semantic basis presented;
- re-run semantic mediation before governance-dependent progression;
- invalidate stale downstream state when the basis moves;
- converge on obligations rather than execution success;
- emit a bounded `ExecutionIntent`;
- accept an `ExecutionResult`;
- require post-build proof;
- selectively and non-destructively reopen affected paths;
- close only when current governance confirms resolution.

Lane 2 coordinates. It still does not decide governance truth.

### Current Execution Surface — `/build`

The realized execution path remains:

```text
Lane 2
  ↓
ExecutionIntent
  ↓
existing /build pipeline
  ↓
ExecutionResult
  ↓
post-build proof
  ↓
fresh SGSL re-evaluation
  ↓
close or reopen
```

This is intentionally replaceable. A richer Lane 3 execution graph has not yet been built.

---

## What Is Still Missing

Three major capabilities remain outside the realized harness.

### 1. The `e3` split-brain seam is not yet rectified

The harness has proven that it can observe and coordinate around the contradiction between the competing theo authority sites.

It has not yet resolved the implementation split brain.

### 2. The governance graph is still effectively immutable

The harness can detect that the semantic basis changed, but it does not yet provide a governed mechanism for changing the graph itself.

The next required capability is **not a generic graph editor**.

It is a narrowly scoped governed mutation path with:

- explicit authority;
- provenance;
- validation;
- blast-radius awareness;
- human ratification where required;
- post-mutation semantic re-evaluation.

### 3. Lane 3 remains aspirational

The current execution adapter hands work to `/build`.

A true execution graph — capable of coordinating remediation subflows, durable execution, structured proof collection, retries, and replacement execution mechanisms — should remain deferred until a real remediation demonstrates that the existing `/build` handoff is insufficient.

---

# Post-Lane-2 Sequence

## Step 1 — Re-open `e3` as the Real Remediation Case

Use the existing harness against the actual unresolved split brain.

The initial governed state should preserve the contradiction:

```text
rpc_close_rating_slip
        ↘
         "theo computed here"

mint_points_rpc
        ↗
         "theo computed here"
```

Do not begin with code edits.

Begin with the current governed statement of the problem.

---

## Step 2 — Derive the Implementation-Reality and Blast-Radius Map

Pair the SGSL governance view with implementation-reality analysis.

Use repository analysis tooling such as GitNexus to map:

- both competing producer sites;
- direct callers;
- downstream consumers;
- tests;
- API surfaces;
- database effects;
- outbox/event propagation;
- ledger behavior;
- loyalty accrual dependencies;
- rating-slip dependencies;
- Player 360 or reporting dependencies;
- any other code that assumes either producer is authoritative.

The two views serve different purposes:

```text
SGSL
"What should govern?"

Implementation analysis
"What actually exists and depends on it?"
```

The remediation plan should be based on both.

This blast-radius map is mandatory before removing or changing either side of the split brain.

---

## Step 3 — Human Adjudication of the Remediation Route

Once the competing sites and downstream effects are visible, present the governed case to the appropriate human authority.

Lane 2 already provides the required mechanics:

- exact semantic basis;
- contradiction in view;
- evidence;
- affected obligations;
- explicit human route choice;
- decision bound to the checkpoint presented.

The coordinator must not select the canonical authority site by itself.

The human decision should authorize a bounded remediation route.

---

## Step 4 — Emit a Bounded Remediation `ExecutionIntent`

The resulting `ExecutionIntent` should describe only what execution is authorized to accomplish.

Conceptually:

```text
ExecutionIntent
  scope: e3
  route_authorization: <human decision>
  obligations:
    - establish one canonical theo producer
    - remove or demote the duplicate producer
    - migrate affected consumers
    - preserve required outbox/event behavior
    - preserve ledger and loyalty invariants
    - preserve rating-slip / Player 360 behavior
    - produce evidence for post-build proof
```

The exact obligations must be derived from the current governed case and blast-radius analysis rather than invented as generic remediation policy.

---

## Step 5 — Execute Through the Existing `/build` Adapter

Do not build Lane 3 yet merely because Lane 2 is finished.

Use the already proven handoff:

```text
ExecutionIntent
  ↓
/build
  ↓
implementation remediation
  ↓
ExecutionResult
```

The execution work may include:

- changing the canonical producer;
- removing duplicate computation;
- migrating consumers;
- modifying event or outbox behavior;
- adjusting tests;
- repairing affected vertical-slice behavior.

Execution success is still not governed resolution.

---

## Step 6 — Perform Post-Build Proof Against Both Realities

After execution, verify both:

### Implementation reality

Did the code actually converge?

Examples:

- only the intended producer remains authoritative;
- consumers now depend on the intended source;
- no stale duplicate path remains;
- expected tests and behavioral invariants hold;
- the blast-radius map has been reconciled.

### Governance reality

Does fresh `semantic_mediation(e3)` describe the intended resolved state?

If the code is fixed but the graph still describes competing authority, the case stays open.

If the graph says the seam is settled but implementation reality still contains competing producers, the case stays open.

Closure requires convergence of both.

---

## Step 7 — Introduce the Smallest Governed Graph-Mutation Mechanism

The remediation will likely expose the next missing architectural capability.

The desired flow is:

```text
observed split brain
        ↓
human adjudication
        ↓
implementation remediation
        ↓
post-build evidence
        ↓
proposed graph delta
        ↓
schema + relation validation
        ↓
human ratification where required
        ↓
apply mutation
        ↓
fresh semantic_mediation()
        ↓
close or reopen
```

Important boundary:

> Lane 2 may coordinate graph mutation, but it should not silently acquire authority to mutate governance truth.

The mutation mechanism should therefore be introduced as an explicit authority boundary, not as a convenience write API.

Do not generalize beyond the smallest mutation needed to reconcile the `e3` exemplar.

---

## Step 8 — Close Only When Code and Governance Converge

The resolved condition is not:

```text
build succeeded
```

It is:

```text
implementation reality
        +
governance graph reality
        +
current obligations
        +
post-build proof
        ↓
conformant
```

Only then should Lane 2 close the case.

---

# Lane 3 — Later, Only If the Remediation Earns It

A future Lane 3 could eventually replace the thin `/build` handoff with an execution graph such as:

```text
ExecutionIntent
    ↓
Execution Graph
    ├─ inspect implementation reality
    ├─ patch producer
    ├─ migrate consumers
    ├─ run database proofs
    ├─ run application proofs
    ├─ prepare governance delta
    ├─ collect evidence
    └─ return structured ExecutionResult
```

But Lane 3 should not be opened simply because it exists in the conceptual architecture.

Open it only if the real split-brain remediation shows that:

- `/build` is too coarse;
- execution needs durable subflow coordination;
- execution needs resumability independent of Lane 2;
- multiple remediation workers need structured coordination;
- proof collection cannot remain an adapter responsibility.

Until then, Lane 3 remains aspirational.

---

# Validation Criterion for the Completed Lane 2 Arc

The next remediation is the real efficacy test.

```text
If Lane 2 yields:

diagnose
→ adjudicate
→ emit bounded intent
→ execute
→ verify
→ mutate governance safely
→ close

with little new architecture,

then the complexity paid for itself.
```

Conversely:

```text
If the next seam requires:

another large constitutional arc
+ another bespoke coordination model
+ another new invalidation system
+ another EXEC-097-scale proof apparatus,

then the abstraction did not simplify the next problem.
```

The post-Lane-2 principle is therefore:

> **The seam remediation should be the proving ground for the architecture, not another architecture exercise.**

---

## Immediate Direction

```text
CURRENT
Lane 1 → semantic truth
Lane 2 → durable governed coordination
/build → execution adapter

NEXT
1. Apply the harness to the actual e3 split brain
2. Derive implementation-reality and blast-radius map
3. Obtain human remediation adjudication
4. Emit bounded ExecutionIntent
5. Remediate through existing /build
6. Perform post-build proof
7. Add the smallest governed graph-mutation mechanism required
8. Re-run SGSL and close only on code + graph convergence

LATER — only if demonstrated necessary
9. Open Lane 3 and replace /build with a true execution graph
```
