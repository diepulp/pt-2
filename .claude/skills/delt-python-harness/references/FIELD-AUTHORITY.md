# CaseState field authority — 17 fields, 22 assignments

Source of truth: **PRD-096 Appendix C** (`docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md`), governed
by the four frozen classes of **ADR-067-A §1.3**. Read the PRD directly when the answer matters; this file is
a working index, and a discrepancy between the two resolves in the PRD's favour.

## The four frozen classes

| Class | Who writes | Rule |
|---|---|---|
| **SGSL-projected** | the authorized semantic intake **or revalidation** step only | Read-only to every other Lane 2 actor. Carries its derivation record. Never re-shaped, normalized, or re-derived by Lane 2. |
| **Capability-produced** | exactly one named capability | A capability writes only fields it is authorized to produce. Multiply-produced fields need an explicit merge rule that **preserves contradictions** rather than flattening them. |
| **Deterministically derived** | no one directly | Computed by a pure function over other fields. **Writing one directly is a defect, not a shortcut.** |
| **Human-only** | a human, through a gate act | Bound to case identity **and** to the state the decision was granted against. |

The writer of projected fields is intake **or revalidation**, not intake alone — resume re-derives the basis,
and that refresh must be lawful rather than a taxonomy violation.

## The 17 top-level fields

Sixteen are authority-uniform through all their members and are classified whole. `human_gate_decisions[]` is
the sole mixed-authority aggregate and is decomposed below.

| Field | Class | Writer / rule |
|---|---|---|
| `case_id` | derived | Pure function of `(seam_id, opened_at)`; write-once. |
| `seam_id` | derived | Fixed to `"e3"` by `assert_exemplar_scope()`. Fully determined, carries no external information. |
| `opened_at` | **capability-produced** | Case-opening capability. Write-once. **Not derived** — a clock reading is an external input, not a function over state. |
| `sgsl_projection` | **SGSL-projected** | Intake/revalidation step only. Stored verbatim; read-only to every other actor; never re-shaped, normalized, or re-derived. Structurally immutable. |
| `sgsl_basis` | derived | Pure extraction from the immutable projection: `{graph_version, ruling_schema_version}`, **both nullable upstream**. Nothing else. A two-field extraction into a new object *is* a re-shape, which is why this is derived rather than projected — and being derived means it cannot drift from what it summarizes. |
| `revalidation_log[]` | **capability-produced** | Written only by the single semantic boundary. **Append-only.** Each entry: the basis observed at that act, the Lane-2-local `recorded_at`, whether divergence was detected, which invalidations it emitted. Lane 2 metadata *about* SGSL calls — not SGSL content, which is why it is not projected. |
| `capability_findings[]` | **capability-produced** | Exactly one named capability per entry. Merge: **union keyed by `(capability_id, finding_id)`, no cross-capability deduplication.** |
| `contradiction_marks[]` | derived | Computed by the join as a pure function over `capability_findings[]`; **never resolved by Lane 2**. Derived rather than produced because no single capability authors a contradiction — it is a property *of the set*. |
| `human_gate_decisions[]` | *(mixed — classified at its leaves)* | Append-only; one immutable record per gate act, bound to `case_id` **and** to the checkpoint id it was granted against. |
| `eligibility` | derived | Pure function over current state. `eligible` \| `blocked{unsatisfied_predicate}` — a bare `blocked` is a defect. |
| `obligations` | derived | Pure function. `satisfied` \| `unsatisfied`. |
| `convergence` | derived | `{converged, unsatisfied_obligations[]}`. **Signature structurally incapable of accepting `ExecutionResult`.** |
| `invalidation_marks[]` | derived | Pure function over `(post_build_proof, basis_comparison)`. **Additive; never destructive.** |
| `case_status` | derived | `open` \| `suspended_for_human_gate` \| `converged` \| `executing` \| `awaiting_post_build_proof` \| `closed` \| `reopened`. **`closed` requires the post-build governed resolution condition, never execution status.** |
| `execution_intent` | derived | Emitted on convergence. Carries `RouteAuthorization` — never a free route field. |
| `execution_result` | **capability-produced** | Written only by the build adapter. |
| `post_build_proof` | **capability-produced** | Written only by the post-build proof capability. |

## The gate record's six leaves

One record, two authorities. The gate-recording capability is the **atomic assembler** of the record, not the
**author** of the human values — authority follows information provenance, not who executes the write.

```
   human supplies HG-1…HG-4          runtime supplies timestamp + checkpoint id
              │                                        │
              └──────────────┬─────────────────────────┘
                             ▼
              gate-recording capability  ← ATOMIC ASSEMBLER, not author
                             ▼
        append one immutable HumanGateDecision record
```

**Human-only — ratified individually at Gate L2-H1:**

| # | Leaf | Claim |
|---|---|---|
| HG-1 | `decision` | `grant` \| `deny`. A gate outcome is a human authority act. |
| HG-2 | `granted_by` | Operator identity. **Proves attribution, not non-repudiation** — a CLI invocation supplying an operator identity can be supplied by anyone able to run the command. Carry this caveat forward; do not let it be read as stronger than it is. |
| HG-3 | `rationale` | The reasoning is the authority act's substance, not a derivable value. |
| HG-4 | `selected_route` | Constrained to a member of the projected `permitted_sdlc_routes`. **The only lawful way a route is chosen for `e3`** — it is what makes `HumanGateGranted` constructible. |

**Capability-produced — deliberately outside the ratification ask:**

| # | Leaf | Why |
|---|---|---|
| GC-1 | `granted_at` | Machine timestamp = external input, not a pure function over state. Same shape as `opened_at`. |
| GC-2 | `bound_checkpoint_id` | The runtime's own checkpoint id, determined by no case-state field. |

Classifying the aggregate "human-only" while a capability writes two of its members asserts a class the
members do not share — and Gate L2-H1 ratifies precisely this boundary, so it cannot ratify a class the record
does not have.

## Structural absences — these fields do not exist

Not nullable. Not validated-empty. **Absent.**

- `selected_route` — no Lane-2-owned field can hold a Lane-2-selected governance route
- `selected_route_reason` as a Lane 2 field
- any ranking / ordering / scoring / tie-breaking over `observed_competing_sites`
- any merged "is it settled?" value collapsing `observation_status` with `authority_status`

`authoritative_site` is carried inside `sgsl_projection` verbatim and is never written by Lane 2.

## The transitive-scope problem, and why immutability is the real fix

`CaseState.sgsl_projection` is a `SemanticMediationResult`, which **does** carry `required_sdlc_artifact` and
`selected_route_reason` (`sgsl/contract.py:601-603`, labelled `# HISTORICAL/SOURCE ONLY (AC-1a)`). A strict
reading of oracle P6 — *read the `CaseState` type* — therefore finds two route-shaped fields transitively
reachable. This is **not** a Lane 1 defect and must not be fixed by amending the envelope.

Two limbs, and the second is a real implementation obligation:

1. **Scope.** A verbatim Lane 1 *historical* field is not a field capable of holding a *Lane-2-selected*
   route. The check is scoped to Lane-2-owned fields, with the projected subtree excluded by the class
   assignment that makes it read-only. Recorded explicitly so a proof run need not guess.
2. **Immutability.** Limb 1 holds **only** if no Lane 2 actor can write into the projected subtree. If the
   projection is mutable, `selected_route_reason` is exactly the field a coordinator could place a choice
   into — and the type reading would pass while the boundary leaked at runtime.

Because the shipped `SemanticMediationResult` is a **plain mutable dataclass** (zero `frozen=True` in
`sgsl/contract.py`) and no Lane 2 artifact may amend it, the resolution is Lane-2-side: hold the projection
behind a deep-immutable view that **preserves the full typed structure** — every declared field present and
readable under its own name, at every depth — with mutation blocked at every depth and the value replaced
**wholesale** by the boundary. Implemented as `lane2.contract.ImmutableProjection` (WS1).

**Both limbs are required, and P6 passes on the second.** The historical Lane 1 route fields REMAIN VISIBLE
(limb 1: a verbatim Lane 1 *historical* field is not a field capable of holding a *Lane-2-selected* route),
and they are STRUCTURALLY UNWRITABLE (limb 2). **Visible + unwritable = not a Lane-2-selectable route
surface.**

> **REJECTED APPROACH — do not reintroduce it.** An earlier draft serialized the envelope to a deep-frozen
> **opaque mapping** and argued this *"is stronger than the scoping argument… a deep-frozen mapping exposes no
> typed route-shaped field at all, so the transitive reachability disappears rather than being scoped
> around."* **That argument is rejected** (`EXEC-097 DEC-097-1.rejected_alternative`, audit P1). It games the
> oracle by **erasing type detail** instead of proving non-authorability: an opaque mapping still *carries*
> those keys, so the fields are not gone — only unreadable by the check, which turns P6 from *"passes on
> merit"* into *"uninformative"*. It would also degrade oracle **P7**, whose external check requires
> `observation_status` and `authority_status` to be visibly present **as separate fields**.
> **Prove immutability and non-authorability while KEEPING the semantic structure; never prove safety by
> losing information the oracle is trying to read.**

## RouteAuthorization

```
RouteAuthorization  =  HumanGateGranted(route, gate_decision_ref)
```

**Exactly one constructor; there is no second.** Constructible only from a `human_gate_decisions[]` entry
**whose bound semantic basis is still current**.

```
gate decision granted against basis A   →  stays readable as evidence, forever
              ↓  resume, basis moves to B
        authorization goes stale        →  HumanGateGranted NOT constructible from it
              ↓
   new human gate act required if judgment is still needed
```

The currency clause is load-bearing: without it a stale entry still satisfies the constructor, and a decision
granted against a basis that has since moved is a **replay even though nobody replayed it**.

The old decision is **never deleted**. It stops being *authorizing* evidence; it does not stop being evidence.
Enforcement is the constructor's precondition, not a runtime lint — the coordinator has no constructor
available, so it cannot select a route even by accident.

**`DeterministicSingleton` is a named deferred shape and is NOT built.** `e3` projects two permitted routes
(`[ADR, investigation]`) and `human_decision_required: true`, so no `e3` path can reach it — and unexercised
generality falsifies the non-discretionary P11a-ii. The single-constructor union is also *stronger*
containment: for `e3`, a route can only ever originate from a human gate act.

## What "the decision's semantic basis" means

```
bound_checkpoint_id  ──identifies─▶  the historical CaseState at the gate act
                                             │
                                             └──contains─▶  sgsl_projection  (immutable)
```

The basis **is** the immutable SGSL projection inside the checkpoint that `bound_checkpoint_id` identifies. No
separate Lane-2-minted semantic identity is introduced — which is what keeps this congruent with the bar on
minting identity locally, and why closing this gap needed a *definition* rather than a new field.
`ExecutionIntent.basis_ref` denotes the same thing by the same route.

## Handoff types

```
ExecutionIntent = {case_id, basis_ref, route_authorization, scope, obligations_at_convergence}
ExecutionResult = {intent_ref, status, artifacts[], evidence[]}
```

`ExecutionResult`'s evidence must be sufficient for post-build proof to identify which prior **claim**,
**evidence dependency**, or **remediation assumption** is invalidated.
