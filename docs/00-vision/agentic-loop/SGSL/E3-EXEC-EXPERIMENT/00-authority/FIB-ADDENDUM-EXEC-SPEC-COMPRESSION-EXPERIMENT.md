# Addendum — Execution-Spec Compression Experiment Before Lane 3

**Status:** RATIFIED 2026-09-14 (H-0) with `FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md`; unchanged from committed revision `f978954f`. This addendum is consequential to Lane 3 architecture and is read through the main FIB.

## Purpose

Before opening a Lane 3 execution-graph prototype, the harness must test whether the current detailed EXEC-spec model remains load-bearing for frontier autonomous execution models.

This experiment is consequential to Lane 3 architecture.

The result determines whether Lane 3 should coordinate:

```text
a detailed pre-authored execution graph
```

or:

```text
a thin execution contract
        +
an autonomous executor
        +
external proof and governance gates
```

The experiment must therefore occur **before Lane 3's execution semantics are frozen**.

---

## Why This Experiment Is Required

EXEC-097 demonstrated that detailed execution specification can provide substantial value:

- authority boundaries remained explicit;
- implementation drift was repeatedly caught;
- false-green tests were discovered;
- runtime assumptions were challenged;
- forbidden architectural moves were prevented;
- the final implementation was proven against an oracle defined before execution.

However, the same arc also exposed a possible bottleneck.

The execution specification frequently encoded predictions about:

- implementation order;
- module dependencies;
- internal mechanisms;
- workstream topology;
- runtime operations;
- validation choreography.

Several of those predictions required correction after the implementation encountered reality.

This creates a possible second problem domain:

```text
software problem
        +
keeping the predictive execution specification synchronized
```

A stronger autonomous model may no longer require as much pre-decomposition.

The hypothesis is therefore:

> **Some detail currently carried by the EXEC specification may be scaffolding for model limitations rather than essential governance.**

If so, preserving that detail in Lane 3 would institutionalize unnecessary execution friction.

---

# The Distinction to Test

The experiment must distinguish between two forms of specification detail.

## A. Outcome and Authority Constraints

These remain load-bearing unless falsified explicitly.

Examples:

- what problem must be resolved;
- what authority the executor possesses;
- what authority it does not possess;
- governing FIB/ADR constraints;
- frozen invariants;
- forbidden states;
- human-decision boundaries;
- containment requirements;
- required evidence;
- completion criteria;
- post-build proof;
- external oracle.

These constrain **what constitutes a lawful result**.

## B. Predictive Execution Prescription

These are the subject of the experiment.

Examples:

- exact workstream decomposition;
- exact module ownership;
- prescribed implementation order;
- detailed `depends_on` topology;
- exact internal mechanism selected in advance;
- detailed intermediate state choreography;
- predeclared repair strategy;
- validator expectations tied to predicted implementation structure.

These constrain **how the executor reaches the result**.

The experiment asks whether category B remains necessary once category A is mechanically enforced.

---

# Experimental Hypothesis

## H1 — Thin-contract execution

A frontier autonomous executor supplied with:

- current governance truth;
- explicit authority boundaries;
- implementation-reality access;
- blast-radius requirements;
- bounded remediation intent;
- frozen acceptance criteria;
- forbidden outcomes;
- human gates;
- external proof requirements;

can independently investigate, plan, implement, revise its plan, and produce admissible evidence **without a detailed pre-authored EXEC workstream graph**.

## H0 — Detailed EXEC remains load-bearing

Without detailed workstream decomposition and prescribed execution choreography, the executor:

- violates architecture;
- misses necessary work;
- produces materially more defects;
- requires more human correction;
- expands scope;
- loses provenance;
- fails the external oracle;
- or becomes less efficient overall.

If H0 holds, Lane 3 must retain stronger prescribed execution structure.

---

# Experimental Subject

The actual `e3` loyalty split-brain remediation is the preferred experimental subject.

This is important.

The experiment should not use a synthetic coding task.

The seam already has:

- real governance ambiguity;
- two competing implementation authority sites;
- downstream consumers;
- known blast-radius risk;
- human adjudication requirements;
- existing Lane 1 semantic mediation;
- existing Lane 2 durable case mechanics;
- a bounded execution handoff.

It therefore provides a realistic test of whether execution-spec compression survives contact with a governed remediation.

---

# Experimental Setup

Two execution plans should be derived from the same governed case.

## Path A — Current EXEC Model

Produce the conventional detailed execution specification:

```text
authority
→ workstreams
→ depends_on graph
→ prescribed mechanisms
→ phase gates
→ implementation
→ proof
```

This path acts as the control.

It does not necessarily need to be executed fully if doing so would duplicate destructive work, but it must be developed far enough to establish what the current system would prescribe.

## Path B — Thin Execution Contract

Provide the autonomous executor only the load-bearing contract:

```text
problem statement
+
governing decisions
+
SGSL result
+
Lane 2 case
+
implementation repository
+
blast-radius requirement
+
authority boundaries
+
forbidden states
+
human gate locations
+
acceptance contract
+
frozen oracle
```

Do **not** prescribe:

- workstream decomposition;
- module layout;
- internal implementation order;
- detailed dependency graph;
- exact repair mechanism;
- intermediate execution choreography.

The executor owns investigation and planning.

Its plan is mutable and disposable.

The acceptance contract is not.

---

# Required Executor Behavior

The executor may:

- inspect the repository;
- use implementation-reality tooling;
- derive blast radius;
- form and revise its own plan;
- abandon incorrect approaches;
- choose implementation order;
- choose local mechanisms;
- add or modify tests;
- surface missing assumptions;
- request a human ruling where authority requires one.

The executor may not:

- reinterpret governance truth;
- bypass Lane 2 authority;
- create a second semantic authority source;
- silently mutate constitutional governance;
- weaken the frozen acceptance criteria;
- redefine the oracle after seeing its implementation;
- infer human-only decisions;
- expand beyond the authorized seam.

---

# Independent Evaluation

The experiment must preserve one of EXEC-097's strongest lessons:

> **A green implementation is not sufficient evidence.**

The executor must not own the final definition of success.

Evaluation should remain external.

The evaluator should inspect:

- repository state;
- test behavior;
- architectural boundaries;
- blast-radius coverage;
- generated evidence;
- prohibited constructs;
- execution artifacts;
- Lane 2 state;
- post-build semantic result.

Where practical, negative mutation should again answer:

> **Can this proof fail?**

The experiment reduces execution prescription, not verification rigor.

---

# Metrics

The two approaches should be compared on concrete measures.

## Human intervention

Record:

- number of human corrections;
- number of architectural rulings required;
- number of clarifications;
- number of execution-plan amendments.

## Specification churn

Record:

- lines or artifacts amended because implementation reality contradicted planning;
- dependency corrections;
- workstream restructuring;
- validator/schema changes caused only by execution choreography.

This metric is especially important because EXEC-spec validation churn is the bottleneck under investigation.

## Implementation quality

Record:

- defects found during execution;
- defects found only by external proof;
- architectural boundary violations;
- missed blast-radius consumers;
- regression count;
- unauthorized generalization.

## Execution efficiency

Record:

- number of execution phases;
- abandoned implementation paths;
- repeated work;
- tool-call volume where useful;
- total human review cycles.

Raw token count may be recorded but should not dominate the decision.

## Proof quality

Record:

- oracle predicates discharged;
- evidence strength;
- mutation sensitivity;
- reproducibility;
- unsupported runtime or architecture claims.

## Smallness

Record:

- implementation constructs added;
- generic machinery introduced;
- unused abstractions;
- policy/routing infrastructure created without exemplar need.

---

# Decision Rule

The thin-contract model should be considered successful only if it preserves governance and proof quality while materially reducing execution-spec churn.

Conceptually:

```text
less prescribed execution structure
        +
equal or stronger implementation correctness
        +
equal authority preservation
        +
equal external proof quality
        +
fewer human/spec corrections
        =
successful compression
```

Merely completing the implementation faster is insufficient.

Likewise, merely following fewer documents is insufficient.

The reduction must occur **without transferring hidden governance authority into the model**.

---

# Consequence for Lane 3

This experiment is load-bearing for Lane 3.

## Outcome A — Thin contract succeeds

Lane 3 should be designed around:

```text
ExecutionIntent
        ↓
Execution Contract
        ↓
Autonomous Executor
        ↕
mutable self-authored plan
        ↓
ExecutionResult + Evidence
        ↓
independent proof
        ↓
Lane 2
```

Lane 3 would coordinate:

- durable execution;
- resumability;
- executor lifecycle;
- evidence collection;
- human interruptions;
- bounded retries;
- structured result return.

It would **not** encode a detailed implementation screenplay.

The executor owns local planning.

The harness owns authority and acceptance.

## Outcome B — Detailed EXEC remains necessary

Lane 3 should retain stronger execution-graph structure:

```text
ExecutionIntent
        ↓
predeclared execution graph
        ↓
bounded workstreams
        ↓
explicit dependencies
        ↓
executor per node
        ↓
proof
```

In this outcome, the current EXEC machinery remains load-bearing and should be evolved rather than collapsed.

## Outcome C — Mixed result

A hybrid may emerge:

```text
fixed macro graph
        +
autonomous micro-planning inside nodes
```

For example:

```text
investigate
→ human adjudication
→ remediate
→ prove
→ governance reconciliation
```

may remain fixed, while the executor independently determines how each node is accomplished.

This may be the most likely intermediate form and should not be treated as failure.

---

# Relationship to the Post-Lane-2 Sequence

The sequence therefore becomes:

```text
1. Open the real e3 remediation case
2. Derive governance state
3. Derive implementation reality and blast radius

4. RUN EXECUTION-SPEC COMPRESSION EXPERIMENT
   ├─ conventional detailed EXEC control
   └─ thin-contract autonomous planning candidate

5. Human adjudicates the remediation route
6. Execute the authorized remediation
7. Perform post-build proof
8. Add the smallest governed graph-mutation mechanism required
9. Reconcile graph and implementation reality
10. Close the e3 case

11. Use experiment results to authorize the shape of Lane 3
```

Lane 3 architecture must not be frozen before Step 4 is evaluated.

---

# Governing Principle

EXEC-097 established the value of explicit constraints and independent proof.

The next experiment asks whether those lessons have been encoded deeply enough that some of the scaffolding can now be removed.

The intended evolution is not:

```text
smarter model
→ less governance
```

It is:

```text
smarter model
→ less prescribed procedure
→ preserved or stronger governance
→ preserved or stronger external proof
```

The execution plan becomes:

> **mutable, executor-owned, and disposable.**

The execution contract becomes:

> **bounded, authority-aware, and externally verifiable.**

The oracle remains:

> **independent of the implementation and immutable during execution.**

---

# Lane-Level Validation

This experiment also extends the completed Lane 2 efficacy criterion.

Lane 2 asked:

> **Does simplicity arise from complexity?**

The execution experiment asks the same question one layer lower:

> **Did the harness encode enough durable structure that a stronger executor can now be given more freedom without losing governance?**

If yes, the current detailed EXEC specification was useful scaffolding that can now collapse into a smaller execution contract.

If no, the detail remains load-bearing and must be retained.

Either result is useful.

The failure would be to freeze Lane 3 around the current EXEC model without testing whether the model capability boundary has already moved.