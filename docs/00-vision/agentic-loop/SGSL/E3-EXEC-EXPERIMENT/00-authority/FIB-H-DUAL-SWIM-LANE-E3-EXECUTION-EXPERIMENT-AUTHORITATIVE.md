# FIB — Dual-Swim-Lane Execution Model Experiment for `e3` Remediation

**Status:** RATIFIED 2026-09-14 (H-0) by the human scope authority, together with its two addenda, after the pre-H-0 amendments recorded in §25. This document is now the scope authority for the `e3` dual-swim-lane execution experiment. Prior status: PROVISIONAL / NOT RATIFIED.  
**Working title:** Post-Lane-2 Execution-Model Experiment  
**Subject:** `e3` loyalty split-brain remediation  
**Purpose:** Empirically determine how much execution prescription remains load-bearing before freezing the shape of Lane 3.

---

## 1. Intent

Lane 2 is complete and accepted. The harness can now:

- derive governed semantic state through Lane 1 / SGSL;
- open and durably coordinate a governed `e3` case through Lane 2;
- preserve contradiction;
- suspend for human authority;
- survive process death;
- revalidate semantic currency;
- emit bounded execution intent;
- accept execution result;
- require post-build proof;
- reopen selectively;
- close only when governance confirms resolution.

The `e3` seam itself remains unresolved.

The next arc will use the real `e3` remediation as an **empirical execution-model experiment**.

Two isolated execution swim lanes will receive the same governed remediation problem and will be evaluated against the same frozen acceptance standard:

```text
                    SAME GOVERNED e3 CASE
                           │
                 SAME FROZEN ORACLE
                           │
             ┌─────────────┴─────────────┐
             │                           │
             ▼                           ▼
      SWIM LANE A                 SWIM LANE B
   conventional EXEC            thin execution contract
   detailed prescription        autonomous planning
   isolated worktree            isolated worktree
             │                           │
             └─────────────┬─────────────┘
                           ▼
                 independent comparison
                           ↓
              human architectural ruling
                           ↓
                Lane 3 prototype shape
```

The result is not only an `e3` remediation candidate.

The result must also include:

- reconnaissance;
- execution heuristics;
- observed model failure modes;
- recovery behavior;
- intervention burden;
- specification churn;
- proof quality;
- empirical evidence informing Lane 3.

---

## 2. Governing Question

The experiment asks:

> **How much of the current detailed EXEC specification remains load-bearing for a stronger autonomous execution model once governance, coordination, authority, and external proof are already encoded by Lane 1 and Lane 2?**

A second question follows:

> **Should Lane 3 coordinate a detailed pre-authored execution graph, a thin execution contract around an autonomous executor, or a hybrid of the two?**

The experiment must answer these questions from observed behavior, not preference.

---

## 3. North Star

The north star is:

> **Simplicity must arise from complexity.**

Lane 1 and Lane 2 were intentionally expensive foundational work.

That cost is justified only if the resulting substrate permits later execution to become materially simpler while preserving or improving:

- correctness;
- governance;
- authority boundaries;
- provenance;
- evidence quality;
- failure visibility;
- recoverability.

This principle is part of the Definition of Done.

A successful remediation alone does not satisfy this FIB.

The experiment must determine whether the prior complexity actually purchased a simpler execution surface.

---

## 4. Experimental Hypotheses

### H1 — Thin execution contract is sufficient

A frontier autonomous executor supplied with:

- the governed `e3` case;
- current SGSL output;
- repository access;
- blast-radius requirements;
- explicit authority boundaries;
- forbidden states;
- human-gate locations;
- bounded remediation intent;
- frozen acceptance criteria;
- external proof requirements;

can investigate, plan, revise, implement, recover, and produce admissible evidence **without a detailed pre-authored EXEC workstream graph**.

If H1 holds, detailed implementation choreography is no longer fully load-bearing.

### H0 — Detailed EXEC remains load-bearing

Without detailed execution decomposition, the autonomous executor materially:

- violates architecture;
- misses necessary work;
- expands scope;
- loses provenance;
- requires more human correction;
- produces more defects;
- fails the oracle;
- introduces unneeded generality;
- or becomes less efficient overall.

If H0 holds, Lane 3 should retain stronger prescribed execution structure.

### H2 — Hybrid macro/micro model

A third outcome is admissible:

```text
fixed macro graph
        +
autonomous micro-planning inside nodes
```

For example:

```text
investigate
→ adjudicate
→ execute
→ prove
→ reconcile
```

may remain fixed, while the executor independently plans the implementation inside those macro stages.

This is not a compromise by default; it is a legitimate empirical result.

---

## 5. Experimental Subject

The experiment MUST use the real `e3` loyalty split-brain seam.

The seam currently exposes two competing theo authority sites:

```text
rpc_close_rating_slip
        ↘
         "theo computed here"

mint_points_rpc
        ↗
         "theo computed here"
```

The subject is suitable because it already contains:

- real governance ambiguity;
- two competing implementation authority sites;
- downstream consumers;
- blast-radius risk;
- human adjudication requirements;
- SGSL semantic mediation;
- Lane 2 durable case semantics;
- a bounded execution handoff.

A synthetic task is insufficient.

---

## 6. Common Frozen Baseline

Both swim lanes MUST begin from the same baseline.

At experiment start, freeze and record:

- repository commit;
- worktree source commit;
- graph artifact/version;
- SGSL output;
- Lane 2 case state;
- applicable FIB/ADR authority;
- `e3` contradiction state;
- known fractures;
- permitted routes;
- blast-radius starting assumptions;
- acceptance criteria;
- oracle;
- human authority boundaries;
- containment boundaries.

No lane may receive a materially different problem definition.

Any baseline correction discovered after execution begins must be recorded as an experimental event and handled symmetrically where applicable.

---

## 7. Experimental Isolation

The two lanes MUST run in isolated worktrees.

### Lane isolation requirements

Each lane receives:

- its own worktree;
- its own branch;
- its own execution artifacts;
- its own checkpoints/logs;
- its own candidate remediation.

During execution:

- Lane A MUST NOT consume Lane B's plan, failures, code, reviewer feedback, or artifacts.
- Lane B MUST NOT consume Lane A's plan, failures, code, reviewer feedback, or artifacts.
- shared canonical governance inputs remain read-only unless explicitly cloned for experiment-local mutation;
- one lane must not alter the semantic basis observed by the other.

### Environment isolation requirements (amendment 2026-09-14)

Two cross-contamination channels exist in the actual execution environment beyond git worktrees and branches. Both are FIB-level invariants; their mechanics (project identifiers, port offsets, reset procedure, memory-index guard) belong to the execution plan.

- **Mutable database / runtime environment.** Each lane MUST execute against an isolated mutable database/runtime environment, **or** the lanes MUST execute sequentially with a verified reset between runs and the ordering recorded as a confound. A lane MUST NOT apply candidate migrations to, or run tests against, an environment the other lane can reach.
- **Shared assistant/session memory.** Shared assistant/session memory MUST NOT be used as an execution coordination surface. Lane-specific observations, plans, failures, and findings MUST remain in the lane's worktree-local experimental artifacts until the comparison gate.

Cross-lane comparison begins only after the designated comparison gate.

---

## 8. Swim Lane A — Conventional EXEC Control

Lane A represents the current execution model.

Lane A receives the **same frozen common execution contract as Lane B** (§9). It does not receive a pre-authored EXEC specification. Inside Lane A's isolated worktree, and only after bifurcation, the conventional `/build` execution path derives a detailed EXEC specification from that contract. The generated EXEC may contain what the current execution model normally produces:

- workstreams;
- dependencies;
- prescribed sequencing;
- phase gates;
- implementation expectations;
- mechanism choices where currently standard;
- validator choreography;
- explicit execution handoff structure.

This ordering is load-bearing experimental authority, not wording: the common contract is authored **before** any EXEC exists, so Lane B's packet cannot be a subset of a previously visible decomposition, and every line of Lane A's EXEC — and every amendment to it — is attributable to Lane A alone (§16.2).

Lane A is the control condition.

Its purpose is not to guarantee victory.

Its purpose is to establish the performance, churn, and failure profile of the current execution model on the same remediation.

---

## 9. Swim Lane B — Thin Execution Contract Candidate

Lane B receives the same governed problem but does NOT receive a detailed implementation screenplay.

It receives only the load-bearing execution contract:

- problem statement;
- governing decisions;
- current SGSL envelope;
- Lane 2 case;
- repository access;
- blast-radius requirement;
- authority boundaries;
- forbidden states;
- human-gate locations;
- acceptance criteria;
- frozen oracle;
- evidence obligations;
- containment limits.

Lane B MUST NOT be given, unless required by a later human ruling:

- exact workstream decomposition;
- exact implementation order;
- exact module ownership;
- detailed dependency topology;
- a prescribed repair mechanism;
- detailed intermediate-state choreography;
- a predicted implementation graph.

The executor owns its plan.

Its plan may be revised, abandoned, or replaced.

The acceptance contract may not.

---

## 10. Model Assignment and Confounding

If the two swim lanes use different execution models, the experiment MUST state plainly that the result compares **whole execution systems**, not only specification styles.

For example:

```text
Lane A = conventional EXEC + Model A
Lane B = thin contract + Model B
```

cannot prove that any observed advantage was caused by the specification shape alone.

Possible conclusions are therefore:

### If the same execution model can be used in both lanes

This is the preferred design for isolating the specification variable.

### If different models are used

The experiment remains valid, but the conclusion MUST be framed as:

> Which execution system produced the stronger governed outcome?

not:

> Which specification style alone was superior?

The final Lane 3 ruling must preserve this distinction.

---

## 11. Reconnaissance and Blast Radius

Both lanes MUST perform implementation-reality reconnaissance before destructive remediation.

Required reconnaissance includes, at minimum:

- both competing producer sites;
- direct callers;
- downstream consumers;
- affected tests;
- API surfaces;
- database effects;
- outbox/event propagation;
- ledger effects;
- loyalty accrual dependencies;
- rating-slip dependencies;
- Player 360/reporting dependencies where applicable;
- any implementation site that assumes either producer is authoritative.

Repository analysis tooling such as GitNexus mayf and should be used.

The governing distinction is:

```text
SGSL
"What should govern?"

Implementation reconnaissance
"What actually exists and depends on it?"
```

Neither view substitutes for the other.

Blast-radius coverage is part of the final comparison.

---

## 12. Human Authority

Neither execution lane may choose governance truth.

Human-only decisions remain human-only.

Both lanes MUST preserve:

- explicit human route adjudication where required;
- decision basis;
- decision provenance;
- stale-decision invalidation;
- Lane 2 authority semantics.

Human interventions MUST be logged as experimental data.

The log should distinguish:

- clarification;
- authority ruling;
- correction of model error;
- correction of spec error;
- scope enforcement;
- execution recovery;
- architectural intervention.

Human effort is a comparison metric.

---

## 13. Failure as Experimental Data

Failure is an expected output of this arc.

The experiment MUST NOT optimize for two green lanes.

A failed implementation, abandoned plan, oracle violation, mistaken assumption, human correction, or inability to proceed may be more informative than a superficially successful execution.

Failure MUST be preserved and classified.

Suggested taxonomy:

```text
execution_failure
specification_failure
model_reasoning_failure
tool_or_runtime_failure
governance_boundary_violation
oracle_failure
blast_radius_miss
human_intervention_required
productive_self_correction
unnecessary_generality
```

For each meaningful failure, record:

- what failed;
- where it originated;
- how it was detected;
- whether the lane detected it itself;
- whether a human detected it;
- whether the oracle detected it;
- whether recovery occurred;
- recovery cost;
- whether the same class of failure appeared in the other lane.

A lane that fails, detects the failure correctly, and recovers with little intervention may outperform a lane that succeeds only after silent wandering.

---

## 14. External Evaluation

The executor MUST NOT own the final definition of success.

Both lanes are judged by the same external acceptance standard.

Evaluation should inspect, where applicable:

- repository state;
- blast-radius coverage;
- code changes;
- test behavior;
- architectural boundaries;
- forbidden constructs;
- execution artifacts;
- Lane 2 state;
- evidence package;
- post-build proof;
- SGSL output after remediation;
- graph/code convergence.

Where practical, the evaluation harness should answer:

> **Can this proof fail?**

Negative mutation remains admissible and encouraged where it materially strengthens confidence.

Reducing execution prescription MUST NOT reduce verification rigor.

---

## 15. Required Outputs

Each lane MUST produce three categories of output.

### 15.1 Product output

- candidate `e3` remediation;
- changed files;
- tests;
- migration or compatibility work if required;
- execution result;
- post-build evidence.

### 15.2 Experimental output

- initial plan;
- plan revisions;
- discarded approaches;
- reconnaissance;
- blast-radius map;
- interventions;
- failures;
- recovery events;
- specification amendments;
- validator friction;
- rework;
- oracle results;
- smallness/generalization observations.

### 15.3 Architecture output

After both lanes complete or terminate, produce:

- comparative analysis;
- execution heuristics;
- failure heuristics;
- identified load-bearing constraints;
- identified removable scaffolding;
- recommendation for Lane 3 shape.

---

## 16. Comparison Metrics

### 16.1 Human intervention

Record:

- number of human corrections;
- number of authority rulings;
- number of clarifications;
- number of execution-plan amendments;
- severity of each intervention.

### 16.2 Specification churn

Record:

- dependency corrections;
- workstream restructuring;
- validator/schema changes caused by predicted execution choreography;
- spec amendments required because repository reality contradicted the plan;
- time/effort spent maintaining execution-spec consistency.

This is a primary metric because EXEC validation churn is the bottleneck under investigation.

### 16.3 Implementation quality

Record:

- implementation defects;
- architecture violations;
- missed consumers;
- regression count;
- unauthorized generalization;
- stale assumptions;
- defects found only by external proof.

### 16.4 Execution efficiency

Record:

- number of major execution phases;
- abandoned paths;
- repeated work;
- human review cycles;
- execution restarts;
- recovery cost.

Tool-call or token volume may be recorded but MUST NOT dominate the decision.

### 16.5 Proof quality

Record:

- oracle predicates discharged;
- evidence strength;
- reproducibility;
- mutation sensitivity;
- unsupported claims;
- unverified runtime assumptions.

### 16.6 Smallness

Record:

- implementation constructs added;
- generic machinery introduced;
- unused abstractions;
- routing/policy infrastructure created without exemplar need;
- code required only to satisfy predicted execution choreography.

---

## 17. Graph Mutation Boundary

The experiment may expose the need for governed graph mutation.

That capability does not yet exist.

Neither lane may silently introduce a general graph editor.

If remediation requires governance-graph reconciliation, the smallest admissible next capability is:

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

Any graph mutation capability discovered to be necessary becomes a separately governed output of the experiment.

Lane 2 may coordinate such a mutation.

Lane 2 does not thereby acquire authority to define governance truth.

---

## 18. Canonical Remediation Selection

Both lanes may produce candidate remediations.

Neither candidate becomes canonical automatically.

After comparison:

1. evaluate both against the frozen oracle;
2. evaluate implementation quality and blast radius;
3. review failures and interventions;
4. select the canonical remediation path by human architectural ruling;
5. reconcile graph state only after canonical selection;
6. merge only the selected/corrected canonical result.

The comparison gate decides what the experiment means.

Neither executor does.

---

## 19. Lane 3 Consequences

### Outcome A — Thin contract succeeds

If Lane B preserves governance and proof quality while materially reducing spec churn and intervention burden, Lane 3 should be shaped around:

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

Lane 3 would own durable execution mechanics, not an implementation screenplay.

### Outcome B — Detailed EXEC remains load-bearing

If the thin contract materially degrades correctness, authority preservation, evidence, or efficiency, Lane 3 should retain stronger predeclared execution structure:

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

### Outcome C — Hybrid wins

If the evidence supports a macro/micro split:

```text
investigate
→ adjudicate
→ execute
→ prove
→ reconcile
```

may remain structurally fixed while autonomous executors own planning within each stage.

This result is fully admissible.

---

## 20. Definition of Done

This FIB is complete only when all of the following are true:

### Experiment integrity

- both lanes begin from the same recorded baseline;
- both run in isolated worktrees;
- cross-lane leakage is prevented until comparison;
- authority boundaries are equivalent;
- acceptance criteria and oracle are frozen before execution;
- any model/spec confounding is explicitly recorded.

### Remediation evidence

- each lane either produces a candidate remediation or terminates with a classified failure;
- blast radius is derived;
- failures and recoveries are preserved;
- human interventions are logged;
- proof is external to the executor.

### Comparative evidence

- specification churn is measured;
- intervention burden is measured;
- implementation quality is compared;
- proof quality is compared;
- smallness/generalization is compared;
- recon and heuristic findings are recorded.

### North-star criterion

The terminal review MUST explicitly answer:

> **Did simplicity arise from complexity?**

Specifically:

> Did the established Lane 1 and Lane 2 substrate permit a materially simpler execution contract without reducing correctness, governance, authority preservation, or proof quality?

A valid answer may be:

- YES — thin-contract execution is supported;
- NO — detailed EXEC remains load-bearing;
- PARTIALLY — a hybrid macro/micro execution model is supported.

No answer may be inferred from preference.

### Lane 3 consequence

- one of the three execution-model outcomes is recommended;
- the recommendation is tied to empirical evidence from this experiment;
- Lane 3 architecture is not frozen before this ruling.

### Product consequence

- one canonical `e3` remediation path is selected or the experiment records why no remediation is yet admissible;
- graph reconciliation requirements are identified;
- any required governed mutation mechanism is bounded for the next arc.

---

## 21. Non-Goals

This FIB does NOT authorize:

- a reusable general execution framework;
- Lane 3 implementation;
- distributed coordinators;
- cross-case scheduling;
- autonomous governance adjudication;
- unrestricted graph mutation;
- a policy DSL;
- a routing engine;
- a general remediation framework;
- automatic selection of one execution model before evidence exists.

---

## 22. Stop Conditions

A swim lane MUST stop and surface a human gate if it:

- encounters an authority question not already granted;
- requires constitutional graph mutation not already authorized;
- discovers materially different baseline facts;
- would need to weaken the frozen oracle;
- requires scope expansion beyond `e3`;
- cannot preserve the experimental isolation;
- would contaminate the other lane;
- requires an architectural decision that would predetermine the Lane 3 outcome.

Failure to finish is not itself a failed experiment.

Silent boundary violation is.

---

## 23. Provisional Sequence

```text
0. Freeze common governed baseline
1. Open/confirm real Lane 2 e3 case and suspend at human gate
2. Perform bounded neutral reconnaissance sufficient for authority
   adjudication — deliberately short of an execution plan
3. Human adjudicates canonical theo authority through the authorized
   ADR route
4. Grant Lane 2 route and emit common bounded ExecutionIntent
5. Freeze shared acceptance criteria, oracle, and common execution
   contract
6. Create isolated worktrees

7A. Lane A
    → derive conventional detailed EXEC from common contract
    → execute / fail / recover
    → preserve evidence

7B. Lane B
    → consume common thin execution contract directly
    → autonomous recon + planning
    → execute / fail / recover
    → preserve evidence

8. External proof of both candidate outcomes
9. Compare remediation quality
10. Compare spec churn, intervention, failure, recovery, smallness
11. Human architectural ruling:
       detailed / thin / hybrid
12. Select canonical e3 remediation
13. Bound any required graph-mutation follow-up
14. Use experiment result as authority input for Lane 3 FIB
```

Steps 1–4 are fixed in this order because neither execution lane may choose governance truth (§12). The neutral reconnaissance in step 2 exists so the ADR is informed by implementation reality without either lane being handed its execution plan; step 5 follows step 4 so the oracle and contract are authored against the granted intent and before any EXEC exists (§8).

---

## 24. Provisional Thesis

> **Run the same governed `e3` remediation through two isolated execution systems, preserve failure and recovery as first-class evidence, and determine empirically how much execution prescription remains load-bearing before freezing Lane 3.**

The arc succeeds when it produces trustworthy evidence about execution architecture.

The arc does not require both swim lanes to succeed.

The arc does require that their successes, failures, corrections, and proof outcomes remain visible enough to teach the next system what to keep and what to remove.

---

## 25. Amendment Record

**2026-09-14 — pre-H-0 review by the human scope authority. Disposition: AMEND THEN RATIFY.** Source: `../20-plans-briefs/amendments.md`; execution plan: `../20-plans-briefs/E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md` (approved with amendments the same day).

| # | Blocker | Amendment applied |
|---|---|---|
| 1 | §8 described Lane A as *receiving* a detailed EXEC, contradicting the approved plan in which both lanes receive the same common contract and Lane A derives its EXEC inside its worktree after bifurcation. | §8 rewritten. |
| 2 | §7 lacked the two isolation channels found during planning: shared local database/runtime state and shared assistant/session memory. | §7 "Environment isolation requirements" added (invariants only; mechanics stay in the plan). |
| 3 | §23 jumped from "open Lane 2 case" to "freeze oracle" and omitted the neutral reconnaissance → human ADR adjudication → grant → intent sequence the plan established. | §23 rewritten (steps 0–14) with the ordering rationale. |
| 4 | Known pre-experiment findings (HF-001 / baseline anomaly B-5) could mechanically trigger the addendum's Emergent Architecture Gate. | Applied in `FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST.md` §2.4 and §3.1, not in this document. |

Not applied by this amendment (pending a separate ruling): the reference-artifact posture and project-skill roster proposed in `../20-plans-briefs/FIB-D1-AMENDMENT-DRAFT.md` §B–§C.

Ratification of this FIB, the Emergent Architecture / Harness Field-Test addendum, and the Execution-Spec Compression addendum is a single act (H-0). The Compression addendum was verified unchanged since its committed revision (`f978954f`) on 2026-09-14 and carries no amendment from this review.
