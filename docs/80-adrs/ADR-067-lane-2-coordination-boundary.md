---
id: ADR-067
title: Lane 2 Coordination Boundary
status: Accepted
date: 2026-09-02
owner: Human (FIB §15 — two sections carry constitutional-identity questions reserved to a human)
candidate_id: [D-A, D-B, D-C, D-D, D-E, D-F, D-G]
scope_authority: docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md
proof_oracle: docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md (FROZEN 2026-09-02)
decision_scope: >
  The durable boundary of a Lane 2 coordination plane for one bounded governed case
  (Loyalty / RS→Loyalty `e3`): who may write which case-state fact; where CHECKING ends
  and SELECTING begins at the coordination layer; what an embedded runtime may and may
  not own; how a case reopens without destroying its prior lawful path; how convergence
  hands bounded intent to execution without absorbing execution's responsibilities; and
  what semantic identity a persisted case must preserve to know its governed basis is
  still current. Defines no schema, no field list, no persistence placement, no package
  layout — those remain PRD/EXEC content.
triggered_by: >
  FIB §J pre-fires this ADR as REQUIRED rather than conditional, because the generic
  pipeline's judgment-triggered "ADR (if needed)" gate already failed once inside this
  same sub-arc: PRD-095 drifted past ADR formalization straight to PRD, and the miss was
  caught only by human intervention. Lane 2 carries decision-shaped items that are
  constitutional-identity-adjacent, and it is the first arc in this family to write
  durable state — which converts several previously-theoretical boundaries into
  enforceable ones.
---

# ADR-067: Lane 2 Coordination Boundary

## Status

**Accepted 2026-09-02.** Both FIB §15 human rulings granted — ADR-067-A §1.5 (taxonomy + per-field rule ratified) and ADR-067-D §4.5 (mandatory re-evaluation on resume). Four decision sections, carrying stable internal identifiers **ADR-067-A** (Coordination Authority), **ADR-067-B** (Runtime and Reopening), **ADR-067-C** (Execution Boundary), and **ADR-067-D** (Durable Semantic Identity), so downstream artifacts can cite a decision without citing a section number that may move. Sections 1 and 4 carry questions FIB §15 routes to a human; this ADR **frames** them for ruling and does not resolve them — the same posture ADR-064 took, where the human ratifies and the ADR records the act.

## Context

Lane 1 changed the harness's starting condition: governed meaning no longer arrives as Steward prose but as a typed result, assembled by `semantic_mediation` and validated against a ratified contract. The next unresolved problem is coordination — how one governed remediation case progresses when multiple bounded capabilities, implementation evidence, human authority, and post-build proof must interact **without turning the coordinator into a new source of architectural truth.**

Three facts shape every decision below.

**This is the first arc in the family to persist state.** Both predecessors were zero-persistence. A durable store of governance-derived conclusions can go stale, be written by the wrong actor, be replayed, or — the dominant risk — quietly begin to be consulted *as authority*.

**The runtime's product surface is reachable by accident.** Asking a live documentation index how to fork from a prior checkpoint returned the denied Server/Platform client API as the top result; the same question against in-process documentation returned the correct pattern. The determining variable was *which documentation surface was queried*, not how the question was phrased. An implementer working unsupervised from retrieval can wire Lane 2 to the denied surface without seeing a warning.

**The technology evidence is unpinned.** The evidence packet carries zero version pins and zero commit SHAs while every substantive claim is version-relative, and the library has since reached a major release. FIB §N Q13 — *"what evidence would demonstrate the runtime is insufficient"* — is unanswerable without a baseline.

---

## Decision

### ADR-067-A — Coordination Authority *(candidates D-A, D-B; closes §L Q2 and frames §L Q3)*

**`allowed_scope_summary`:** defines, for the `e3` case only, the classes of write authority over case state and the structural boundary between checking and selecting at the coordination layer. Defines no field list and no schema.

**1.1 — ADR-066 extends to the coordination layer (D-B).** A coordination plane may **expose, compose, order, and bound** governance facts. It may **never choose, ratify, reinterpret, invent, promote, or mutate** them. Where deterministic eligibility cannot decide, the only lawful routes are an **authorized specialist judgment capability** or a **human judgment gate** — never a model inside the coordinator, and not conditionally on whether a deterministic alternative happens to exist.

The current Steward worker skill may satisfy the specialist role, but the architecture does not depend on that packaging. Naming one historical skill as the sole non-human route would freeze today's packaging into the boundary; the scope authority's own containment loop already speaks in terms of *bounded specialist capabilities*, and this decision keeps that generality. **Recorded for the avoidance of doubt:** the scope authority's exclusion list names the Steward worker skill specifically. This is a generalization of the *class*, anchored in the containment loop's own vocabulary, not the admission of a new route — no model-driven selection becomes lawful by it.

**1.2 — The no-selected-route rule is structural, not conventional.** Case state must have **no field capable of holding a coordinator-selected governance route** — not a nullable one, not a validated-empty one. Lane 1 set this bar by shipping a result type with nowhere to put a choice even by accident, which is a stronger proof than any runtime check. **Enforcement point:** the case-state type definition itself. Downstream artifacts must state where that enforcement lives; a prose promise does not discharge this.

**1.3 — Four classes of write authority (D-A).** Every case-state field belongs to exactly one:

| Class | Who writes | Rule |
|---|---|---|
| **SGSL-projected** | the authorized semantic intake/revalidation step only | **Read-only to every other Lane 2 actor.** Carries its derivation record. Never re-shaped, normalized, or re-derived by Lane 2. |
| **Capability-produced** | exactly one named capability | A capability may write only fields it is authorized to produce. Multiply-produced fields require an explicit merge rule that preserves contradictions rather than flattening them. |
| **Deterministically derived** | no one directly | Computed by a pure function over other fields. Writing one directly is a defect, not a shortcut. |
| **Human-only** | a human, through a gate act | Bound to case identity **and** to the state the decision was granted against. |

The writer is the intake **or revalidation** step, not intake alone, because ADR-067-D's recommended resume model re-derives the semantic basis. A resume must be able to lawfully refresh the projection — persisted projection → resume → `semantic_mediation` → compare or refresh per the identity rule — without that refresh being a taxonomy violation.

**1.4 — §L Q2 is answered: all SGSL-sourced meaning remains semantically owned by Lane 1.** Lane 2 holds it as a read-only projection. Lane 2 owns only *coordination* state — eligibility, obligations, gate status, execution intent and result, and invalidation marks. Lane 2 owns no governance meaning at all.

**1.5 — §L Q3: RATIFIED 2026-09-02 by the human scope authority.**

*Which* fields are human-only is constitutional-identity-adjacent — it decides who may write a governance-derived fact — and FIB §15 reserves it to a human. **The ruling ratifies the four-class taxonomy in §1.3 and the rule that each human-only claim is ratified individually when the PRD names fields.**

This is also how §L Q3 closes without circularity. Q3 (per-field mutation matrix) is GATING and must close before the PRD; Q1 (case-state field schema) is deferrable *to* the PRD. A per-field matrix cannot precede the field list. **Q3 therefore closes at the level of classes and the assignment rule, not per-field enumeration** — the classes and the rule are frozen here, and the PRD's field-level human-only claims are ratified *against* this frozen rule rather than invented alongside the schema.

Ranking, ordering, scoring, or tie-breaking competing authority sites is forbidden to every class, and ratifying an `authoritative_site` is reserved to a different FIB's gate entirely.

---

### ADR-067-B — Runtime and Reopening *(candidates D-C, D-D, D-E; closes §L Q5)*

**`allowed_scope_summary`:** fixes what the embedded runtime may own, which of its product surfaces are admissible, which documentation surface governs a runtime claim, that an exact version is pinned as the evidentiary baseline, how a case reopens, and what forces the selection to be re-examined. Selects no persistence mechanism and specifies no package layout.

**2.1 — The runtime is mechanics beneath PT-2-owned semantics (D-C).** It may provide graph execution, conditional edges, fan-out and fan-in, field reducers, checkpoint persistence, interrupt and resume, state history, and selective replay or fork. It may **not** own governance truth, authority resolution, constitutional mutation, convergence meaning, semantic invalidation rules, or build authorization.

**2.2 — Admissible product surface.** Only the **embedded, in-process OSS library** is admissible. Denied, and not merely discouraged: the Platform/Server product, its client SDK and any remote-client construction, hosted control-plane dependencies, and mandatory tracing-SaaS coupling. This is the distinction ratification explicitly accepted — *embedding the library as bounded mechanics for one exemplar* is authorized; *adopting a platform* remains deferred and is an expansion trigger.

**2.3 — Documentation-authority rule.** A claim about runtime behavior is admissible **only** when sourced from the in-process OSS documentation surface. A claim sourced from the Platform/Server surface is inadmissible **even when factually true of that product**, because it describes a surface this ADR denies. This rule exists because retrieval demonstrably returns the denied surface first for exactly the question the runtime was selected on.

**2.4 — An exact version is pinned as the evidentiary baseline.** Insufficiency findings are meaningless against a moving target. The evidence packet's claims become facts only once re-verified against the pinned version; until then they are direction, not warrant.

**2.5 — Reopening is a semantic operation; fork is supporting machinery (D-D).** Reopening is **semantic invalidation** — marking dependent case state stale so deterministic eligibility reactivates only the affected reasoning path. Runtime replay or fork is machinery that may *serve* that operation; it is never the operation itself.

**2.6 — Reopening must be non-destructive.** The superseded lawful path stays readable as evidence. **This property is authoritative regardless of what any library actually does.**

Current evidence indicates the selected runtime can satisfy it through branch-preserving checkpoint mechanics — its state-update mechanism appears to branch from a checkpoint rather than roll back the original history. **That mechanism claim remains subject to §2.4 pin verification** and is direction, not warrant, until then. An earlier evidence note described the same mechanism as an overwrite; the distinction decides whether selective reopening destroys or preserves the prior lawful audit trail, which is why the requirement is stated independently of the mechanism that may serve it.

**2.7 — §L Q5 is answered, with its consequence made explicit.** **Semantic invalidation alone is sufficient as the governance operation.** The exemplar must nonetheless demonstrate **one** non-destructive reopening. Whether that demonstration requires runtime fork, or is achievable by appending invalidation marks to a single lineage, is an EXEC-level determination — and **if it proves achievable without fork, §2.8 fires.** This keeps the answer falsifiable instead of protecting the selection.

**2.8 — Re-evaluation trigger (D-E).** *Frozen verbatim:*

> If the exemplar demonstrates that **E3-R6 is not load-bearing**, the runtime selection MUST be re-evaluated against the remaining **E3-R1..R8** criteria **before EXEC**. The existing selection **may survive** that re-evaluation; it **may not silently persist without it.**

E3-R6 is not singly dispositive and this trigger does not treat it as such: the selection record names **two** co-dispositive criteria — fan-out/join and partial reopening — and the runtime carried further advantages on typed state and reducers, human-gate maturity, checkpointing and resume, and state history. Removing one criterion mandates a comparative re-examination, not a presumption of collapse.

---

### ADR-067-C — Execution Boundary *(candidate D-F; closes §L Q7)*

**`allowed_scope_summary`:** fixes that a convergence predicate exists, what it is a predicate *over*, that the handoff is bounded and typed and reached through a replaceable adapter, and that execution success is not resolution. Specifies no field shapes for the handoff types.

**3.1 — Convergence is a predicate over case state and obligations** — not "all nodes executed," and not the execution result. Its failure disposition is part of the predicate: a case that cannot converge must say *which* obligation is unsatisfied, not merely that it is not done.

**3.2 — The handoff is bounded, typed, and reached through a thin, replaceable adapter.** Coordination semantics must not couple to the internals of today's build mechanism. Replaceability is the test: substituting the adapter must require no change to coordination logic.

**3.3 — The return path is typed and carries evidence sufficient for post-build proof** to identify which prior claim, evidence dependency, or remediation assumption is invalidated.

**3.4 — Execution success alone does not close a governed case.** `ExecutionResult` is input to **post-build proof and semantic re-evaluation**, *not* to the pre-execution convergence predicate. **Case closure requires the post-build governed resolution condition to be satisfied.**

This distinction is load-bearing, and collapsing it is easy: convergence has already fired *before* execution exists, so an execution result cannot be an input to it. The two conditions are distinct gates on a single path:

```text
CaseState
   ↓
PRE-EXECUTION CONVERGENCE          ← predicate over case state and obligations (§3.1)
   ↓
ExecutionIntent
   ↓
execution
   ↓
ExecutionResult
   ↓
POST-BUILD PROOF / SGSL RE-EVALUATION   ← where ExecutionResult is consumed
   ↓
close  or  reopen                   ← governed resolution, never execution status
```

The frozen proof oracle **checks** the closure boundary with a negative-case run rather than accepting it as an assertion.

**3.5 — Lane 3's gate stays shut.** Ratification opened the Lane 2 subsection only. This section designs the seam **from Lane 2's side**: it selects no execution runtime, schedules no execution-layer work, and opens nothing. The provisional Lane 3 direction is mandatory to apply at this seam and remains non-authoritative as a document.

---

### ADR-067-D — Durable Semantic Identity *(candidate D-G; frames §L Q11)*

**`allowed_scope_summary`:** fixes that a persisted case must be able to establish the governed basis it reasoned from, and names the two lawful mechanisms. Selects neither; that selection is reserved to a human.

**4.1 — The problem, stated concretely.** The ratified envelope carries `graph_version` and `ruling_schema_version` as **version strings only** — no content digest of any kind — while the steward ruling it derives from carries five. A resumed case therefore **cannot detect that the underlying artifact moved while the version string stayed the same.** This is immaterial for a live in-process call and material the instant state is persisted, which is exactly what this feature does.

**4.2 — A persisted case must be able to answer *"what governed state was this reasoning based on?"*** Without that, every conclusion downstream of a resume is unfalsifiable — and three of the frozen oracle's fourteen checks cannot be evaluated at all.

**4.3 — Two currently admissible mechanisms are identified for the exemplar.**

| Mechanism | Cost | Constraint |
|---|---|---|
| **Mandatory re-evaluation on resume** | Available today; needs no new Lane 1 field | Trades detection for recomputation — the case learns its basis is current by rebuilding it |
| **Ratified snapshot-identity mechanism** | Requires Lane 1 **re-ratification** of the envelope contract | Cheaper at resume; a governance act, not an engineering task |

This is the admissible set *as identified today*, not a closed constitutional list. A later design that achieves equivalent identity while preserving Lane 1 authority and avoiding local minting should not require overturning this ADR merely because nobody imagined it in 2026. What is durable is §4.4's constraint, not the enumeration.

**4.4 — Lane 2 may not manufacture snapshot identity locally.** Minting digests inside the coordination plane is forbidden. A finding that absent mechanical facts or identity are required **returns to the Lane 1 re-ratification authority**; any change to the envelope's shape is a ratification act, for which there is direct precedent — that contract was already re-ratified once after an independent congruence check found facts a build required but no typed field carried.

**4.5 — §L Q11: RULED 2026-09-02 by the human scope authority.** Selecting between §4.3's mechanisms is constitutional-identity-adjacent: it decides what a persisted governance conclusion must carry to remain accountable. FIB §15 routes it to a human. The ruling, verbatim:

> For the Lane 2 `e3` exemplar, a resumed case **MUST re-run `semantic_mediation(...)` before governance-dependent progression resumes.** The resulting semantic basis must be **compared against the persisted projection** and any **affected downstream state invalidated according to the case rules.** **No new Lane 1 snapshot-identity field is required for v0.**

Three consequences follow directly.

**Re-evaluation is a precondition of progression, not a background refresh.** The obligation attaches *before* governance-dependent progression resumes — a resumed case that advances on a stale basis has violated the rule even if it later re-derives the same values.

**Divergence feeds the existing invalidation path rather than a new one.** Comparison failure invalidates affected downstream state under ADR-067-B §2.5's semantic-invalidation semantics. No parallel staleness mechanism is created, and §2.6's non-destructiveness governs the result: the superseded path stays readable.

**The Lane 1 re-ratification question is closed for v0, not forever.** No envelope change is requested, so §4.4's constraint is satisfied without a governance act. "For v0" is load-bearing — a later arc that persists across longer horizons may still find the digest route warranted, and §4.3 is deliberately not a closed list.

**Oracle effect:** unlocks **P5** (compare against the identified basis, detect and handle divergence), **P8** (persisted values are not authoritative past a freshness point), and **P12** (a resume can state its basis and whether it is current) — three of the frozen oracle's fourteen checks.

---

## Consequences

- Coordination progression becomes deterministic where state permits, and explicitly blocked where it does not. Nothing routes through model judgment.
- The coordinator cannot select a governance route, because there is nowhere to put one — the same structural containment Lane 1 proved.
- Contradictions, missing evidence, and competing authority sites survive joins instead of being flattened into synthesis.
- Persisted state is a cache with a stated basis, not an authority. Durability is preserved; shadow-governance is not permitted.
- A failed post-build proof reopens only the affected reasoning path, and the superseded path stays readable.
- The runtime is replaceable in principle and pinned in fact: an insufficiency finding has a baseline to be measured against.
- The technology selection remains falsifiable — §2.8 makes removing a selection criterion force a comparative re-examination rather than a silent persistence.
- **Both reserved decisions are ruled.** ADR-067-A §1.5 and ADR-067-D §4.5 were the two questions FIB §15 reserved to a human; both were granted 2026-09-02, and the ADR records rather than makes them.
- Resume carries a hard precondition: `semantic_mediation(...)` re-runs before governance-dependent progression, so a durable case can never advance on a basis it has not re-established.

## Non-Goals

Derived from each constrained candidate's `forbidden_form`. None of the following is authorized by this ADR, and several are expansion triggers requiring an amendment to the scope authority:

- **No coordinator write authority over `authoritative_site`**, and no inference, ranking, ordering, scoring, or tie-breaking of competing authority sites. Ratifying an authority site belongs to a different FIB's gate, open and unconsumed. *(D-A)*
- **No collapse of observation status and authority status** into a single settled-value, anywhere in case state. *(D-A, D-B)*
- **No generalization of the mutation-authority matrix beyond the `e3` case.** *(D-A)*
- **No adoption of the runtime's Platform or Server product**, its client SDK, remote-client construction, hosted control plane, or mandatory tracing SaaS. *(D-C)*
- **No generalized replay engine, workflow scheduler, multi-case scheduler, or native graph engine.** *(D-D)*
- **No selection of a Lane 3 runtime, no scheduling of Lane 3 work, and no coupling to build-mechanism internals.** *(D-F)*
- **No local minting of digests or snapshot identity inside Lane 2**, and no amendment of the Lane 1 envelope contract by any Lane 2 artifact. *(D-G)*
- **No second remediation case, no reusable coordination framework, no distributed agent execution, no cross-case scheduling.** *(scope authority §K)*
- **No resolution of any question the scope authority defers** — case-state field schema, checkpoint placement and lifecycle, human-gate operator surface, package integration boundary, and handoff field shapes are all PRD or EXEC content and are not settled here.
