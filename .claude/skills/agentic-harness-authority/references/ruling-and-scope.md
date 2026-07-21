# The Ruling Model, Scope, and the §16 Gate

The ruling shape is **frozen and validated** (schema ↔ golden GREEN, commit `09cf561f`) as the directive **operational form** — a flatter refinement of directive §4.4, with the agent-implying §4.4 fields moved behind FIB §16.

- Contract: `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` (JSON Schema Draft 2020-12 in YAML).
- Golden: `40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml` (the fully-adjudicated terminal-proof target).
- **Accepted terminal ruling (Phase-4 output):** `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml` — `admit_with_containment`, produced by an **independent** worker run (the golden was never an input), reconciled on all four predicates and human-accepted 2026-07-09.

## Two-tier emission (scaffold §8 Decision 4)

`steward_report.py` emits the mechanical tier concrete and the judgment tier as a sentinel the skill overwrites. The `requires_skill_judgment` sentinel is **accepted on judgment fields only, rejected on mechanical fields**, and never present in a final adjudicated ruling.

### Mechanical tier — CONCRETE, graph-sourced, evidence-bound

| Field | Source |
|---|---|
| `request` / `request_mapping` | free-text label; `request_mapping: curated_v0` (no NL/RAG inference — inference is §16) |
| `graph_version`, `graph_artifact_sha` | sidecar tag; 40-hex git blob SHA of the graph YAML at ruling time (read-only git call) |
| `traversal_evidence` | the path strings returned verbatim by each query |
| `affected_organs`, `affected_edges`, `affected_meanings` | as-built node/edge ids with stored direction |
| `implicated_invariants`, `known_fractures`, `observed_sibling_hazards` | graph lookups; sibling hazards are **recorded, never converted to prerequisites, never dropped** |
| Five regulation scalars: `authority_status`, `temporal_posture`, `obligation_status`, `failure_visibility`, `recovery_owner` | read 1:1 off the `e3` regulation block |
| `human_decision_required` | **derived** `true` iff `authority_status == contested`; backend-enforced so the FIB §15 escalation can't be forgotten |

`obligation_status` enum: `proven / implemented_unproven / partial / absent / unknown`. For `e3` it is `absent` — do **not** coin "unregulated" as a value even though the query is `find_unregulated_edges`.

### Judgment tier — sentinel-able; the skill reasons and overwrites

`human_decision_reason`, `admissibility.decision`, `admissibility.admitted_scope`, `admissibility.explicit_exclusions`, `admissibility.containment`, `next_artifact`.

`admissibility.decision` enum: `admit / admit_with_containment / requires_decision / defer`. The brief's fifth value `requires-investigation` is **not adopted in v0**. `next_artifact` enum: `FIB / scaffold / ADR / PRD / no_action`.

## The distinction to keep straight: `explicit_exclusions` vs `containment`

- **`explicit_exclusions`** = deferred **scope boundaries** — declared organs/slices not admitted (e.g. `player360-dashboard-service`, `deferred-issuance`, `deferred-liability`, `deferred-balance-projection`).
- **`containment`** = dangerous actions forbidden **inside** the admitted exemplar (e.g. `loyalty_outbox` connection, client-side point-value surface, a third balance representation). This is where terminal-proof predicate #2 is satisfied — *not* `explicit_exclusions`.

## The one v0 proof (single terminal proof — PASSED 2026-07-09)

Request `"stabilize loyalty accrual"` →
- admit **only** the accrual exemplar; exclude Player 360, reward issuance, liability, balance projection;
- `known_fractures == {f-1, f-2}`;
- contested authorship (`meaning-accrual-basis`) routed to a human — `human_decision_required: true`, `next_artifact: [ADR]`, **never a named owner**.

**The proof is the reconciliation** of this ruling against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 on all four predicates (admits only the exemplar / forbids the three dangerous connections in `containment` / fractures == {f-1,f-2} / ownership routed to human). That comparison *is* the acceptance test — **run and human-accepted 2026-07-09**. The recorded output is `steward-ruling-loyalty-accrual-final-v0.yaml`; acceptance harness `test_steward_report.py` is 6/6 GREEN and `run_golden.py` 11/11 GREEN. On this acceptance the arc **ended** and the FIB §16 expansion gate **opened**.

## Frozen build decision — D1 = Option A

Regulation-scalar wiring reads `temporal_posture` / `failure_detection` **directly off the frozen `e3` block** with `direct_graph_evidence` — **no `queries.py` change** (PRD-H-P4 v0.3, Appendix C). Option B (extend the query) was rejected. If an EXEC-spec proposes touching `queries.py` for this, that contradicts the freeze.

**DEC-BUILD-1 (build-time refinement):** the frozen ruling schema is `additionalProperties: false` and admits no `direct_graph_evidence` key, so that provenance is carried as **inline YAML comments** on the `temporal_posture` / `failure_visibility` lines — the parsed document stays schema-shaped. A schema amendment to add the key was inadmissible (EXEC Out-of-Scope).

## The §16 expansion gate — what is DEFERRED, not v0

References to these are allowed **only as explicit exclusions**. None may be opened, scaffolded, or authorized here. The gate **opened** on the proven, human-accepted ruling (2026-07-09) — but "open" means *eligible for a new directive*, not authorized: each item still enters only through its own PRD/EXEC, never spun up from this skill.

- CI enforcement gates (during-design / at-PR / at-merge fitness functions — only *before-generation* admission is v0)
- MCP server / GitNexus implementation overlay + drift detection (R5)
- Canon-register re-keying (target is decision-free, but the work is deferred — R1)
- LinkML schema graduation (R6); temporal query tooling (R2)
- Worker-graph generation and any agent-implying §4.4 fields
- NL/RAG request→node inference (deleted from v0, not merely deferred — R7)

## The human-authority boundary (FIB §15 — never resolved here)

Classify and route to a human; never invent an organ or authority chain:
- which organ owns a meaning;
- whether a new fact class exists;
- whether one context may write another's state;
- whether durability/atomicity is required;
- whether a deferred organ is pulled forward.
