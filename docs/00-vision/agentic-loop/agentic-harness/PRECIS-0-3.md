## Précis — Constitutional Graph Steward, Phases 0–3 → Phase 4

**Where it stands:** Phases 0–3 are gate-passed (all 2026-07-07). The system now holds a human-ratified organism model, a machine-readable mirror of it, and a read-only engine that answers organism-level questions with evidence. Phase 4 — the Steward ruling — is the first phase that *reasons* rather than *represents*.

### What each phase produced, and the capability it added

| Phase                       | Deliverable                                                                                   | Capability the system gained                                                                                                                                                                                                                                                                                                       |
| --------------------------- | --------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **0 — Constitution**        | `D3LT-ORGANISM-CONSTITUTION-v0.md` (17 organs, 22-edge register, 8 fractures), human-ratified | A single **organism-level model** of the app — the thing the FIB said the harness lacked. Fractures are recorded as findings, not smoothed away.                                                                                                                                                                                   |
| **1 — Schema + mapping**    | `organism.schema.json` (frozen taxonomy) + `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001`              | A **deterministic card→graph transform** and a frozen ID namespace — so the prose and the machine form cannot silently drift.                                                                                                                                                                                                      |
| **2 — Sidecar + validator** | `D3LT-ORGANISM-GRAPH-v0.yaml` (47 nodes / 34 edges) + `validate_graph.py`                     | A **machine-readable mirror** with fail-closed validation: Tier A proves completeness (no dropped organ/edge/fracture), Tier B proves the RS→Loyalty exemplar shape (e3 absent-regulation, null recovery-owner, contested authorship as *disputed*).                                                                               |
| **3 — Traversal engine**    | `load_graph.py` + `queries.py` (12 traversals) + `golden_questions.yaml` + `run_golden.py`    | **Dynamic read-only access.** The organism can now be *queried*, not just read: split-brain detection, unregulated-edge and missing-recovery-owner finders, downstream consumers, deferred slices — each returning `result` **plus `traversal_evidence`** (the path *is* the justification). 11/11 golden GREEN; read-only proven. |

**Cross-cutting gain (governance):** the three-maps federation split-brain was closed — organism graph = super-map, canon register = maturity overlay, SRM = prose authority, GitNexus = non-authoritative overlay, all pinned to **one join-key namespace** (`MAPPING-001 §1`). The maps can now be joined without competing vocabularies.

### The arc in one line

> Phases 0–2 built **static authority** (a ratified, validated constitution). Phase 3 built **dynamic access** (a queryable engine over it). Phase 4 builds the **consumer/reasoner** that turns access into a decision.

This *is* the FIB's non-negotiable invariant, materialized in sequence: *static authority → dynamic access → consumer Steward → no agent owns identity.*

### How this sets up Phase 4 — the Steward ruling

Phase 4 (`steward_report.py`) is **not another graph engine** — it's a consumer that calls the Phase-3 queries and assembles one `steward_ruling` YAML for the RatingSlip→Loyalty accrual fracture (e3). Phases 0–3 hand it three things it can rely on:

1. **A machine-consumable contract (Phase 3, §5).** Every query already returns the shape the ruling needs, with a field→query mapping designed in: `affected_organs` ← `get_organ`/relationship endpoints; `authored_meanings` ← `get_authored_meaning`; `unregulated_obligations` ← `find_unregulated_edges` + `find_edges_without_recovery_owner`; `explicit_exclusions` ← `get_deferred_slices`; `traversal_evidence` ← each query's evidence; `graph_version` ← the loaded sidecar. **No Phase-4 rewrite of the query layer is needed** — that was the point of designing the return shapes now.

2. **A proven substrate.** The ruling's substance is already computable and tested: the split-brain (`meaning-accrual-basis`, dual-authored + contested), the missing recovery owner on e3, the deferred slices to exclude (issuance/liability/balance-projection, *not* Player360/Timeline). The Steward assembles a decision; it doesn't have to re-derive the facts.

3. **A reproducibility spine.** Rulings pin `graph_version` and cite `traversal_evidence`, so a ruling is reproducible and staleness is detectable when the graph changes.

**Phase 4's job, precisely:** run the request "stabilize loyalty accrual" through the queries, and emit a ruling that **admits only the accrual exemplar** and **excludes Player 360 / issuance / liability / balance projection** — then compare that against the on-disk loyalty split-brain diagnosis §5. *That comparison is the prototype's proof.*

**One carry-in flag:** the parent PRD-H's Phase-4 acceptance criteria are stale (old `organ:loyalty` namespace + a wrong `get_downstream_consumers` signature). A Phase-4 brief must restate its golden checks in the as-built namespace — already noted in-place, but it's the first thing to fix when scoping Phase 4.