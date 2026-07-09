# Feature Scaffold — Constitutional Graph Steward Skill v0

**Scaffold ID:** `STEWARD-SKILL-SCAFFOLD-v0`
**Status:** Proposed — design-time freeze (per `phase-4-feature-scaffold-directive.md`)
**Governed by (authority chain):** `ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001` (§1 precedence) → PRD-H → FIB-H
**Sequenced by:** `ORG-GRAPH-PHASE-LEDGER-001` Phase 4 (`current_actionable_phase: phase_4_steward_ruling`)
**Purpose of this doc:** freeze *what* and *why* before the build expands it. It delegates *how* (the executable skill + Python consumer) to the gated build below. This is the "scaffold first" the directive demanded — nothing here builds a runtime.

> **Path note.** The directive named `docs/00-constitution/…` targets; those are pre-reorg and do not exist. This scaffold and its siblings live under `40-deliverables/` (the canonical artifact home `validate_graph.py` already resolves), decided 2026-07-09.

---

## 1. Feature freeze

```yaml
feature_name: Constitutional Graph Steward Skill v0
type: harness_skill
runtime_posture: manual_invocation          # not autonomous, not scheduled
graph_access: read_only                       # dynamic access; never mutates the constitution
traversal_engine: existing                     # Phase-3 queries.py / load_graph.py — NOT re-built here
output: one steward_ruling (admission ruling)

intent: >
  Package the already-proven organism-graph traversal capability as a manually
  invoked harness skill that interprets one proposed development request as a
  mutation to the organism graph, consults the read-only Phase-3 queries, and
  emits ONE bounded stewardship admission ruling. v0 proves exactly one ruling
  (the RS->Loyalty accrual exemplar) and stops.

primary_actor: human_architect_or_agentic_session_lead

trigger_event: >
  A proposed development request appears likely to touch cross-context meaning,
  authority, temporal posture, or regulatory obligation.

positive_boundary:
  - requester provides a proposed change (a free-text label — see §5 P3-5)
  - skill identifies the affected organism-graph nodes/edges
  - skill runs read-only graph/traversal queries (Phase-3 engine)
  - skill classifies implicated organs, meanings, invariants, fractures
  - skill emits an admission ruling in STEWARD-RULING-SCHEMA-v0
  - skill names admitted scope + explicit exclusions
  - skill routes constitutional-identity questions to human (never resolves by invention)
```

## 2. Why skill-first (not agent / CLI-only / gate / MCP)

Per the directive's option analysis, v0 = **option_1 (skill)** with **option_2 (Python consumer) as its deterministic backend**. Deferred with cause: agent runtime (needs state/permissions/failure-modes), feature-pipeline admission gate (needs confidence from *multiple* good rulings), MCP/service (infrastructure before proof). The FIB's platform-bootstrap-drift warning is the binding reason: CI, `/organism` wiring, overlays, and MCP wrappers collectively pull the work into "build the harness" before one useful ruling exists. **v0 earns the next expansion by producing one ruling that passes the terminal proof — nothing sooner.**

## 3. Non-goals (binding — inherited from directive)

```yaml
non_goals:
  - no autonomous agent runtime
  - no LangGraph/workflow runtime
  - no MCP server
  - no CI gate
  - no feature-pipeline integration
  - no graph mutation (read-only; a git-SHA read on the artifact is permitted)
  - no canon-register re-key
  - no RAG / NL intent inference (see §5 P3-5)
  - no loyalty remediation (the Steward surfaces the fracture; it does not fix it)
  - no new organism facts (no Player360 / liability / issuance / balance-projection nodes for "completeness")
```

## 4. GitNexus posture (unchanged from directive)

```yaml
gitnexus:
  status: existing implementation overlay
  phase_4_use: anchored read-only evidence
  authority_boundary: non-authoritative
  expansion_deferred: [drift detection, CI enforcement, topology reconciliation]
```

## 5. Frozen decisions (resolutions to the DA-2 review of the ruling brief)

The adversarial pass on `ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001` surfaced six forks the schema had to freeze. Resolved here so the build inherits decisions, not ambiguity:

- **P2-1 — decision vocabulary.** The ruling `admissibility.decision` enum is the **directive §4.4 shape authority**: `admit | admit_with_containment | requires_decision | defer` (four values, underscored). The brief §2's fifth value `requires-investigation` is **not adopted in v0** (the exemplar does not need it; YAGNI). If a future ruling genuinely needs it, add it by schema bump, not ad hoc.
- **P2-2 — the terminal proof gets an explicit agreement predicate.** "The verdicts agree" is no longer a vibe check. Agreement between the ruling and `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 is defined as **all four** of:
  1. the ruling admits **only** the accrual exemplar scope (no producer expansion, no consumer/surface migration);
  2. the ruling does **not** admit connecting any consumer to `loyalty_outbox`, adding a client-side point-value surface, or introducing a third balance representation (diagnosis §5 line 106 containment rule);
  3. the ruling's `known_fractures` set equals `{f-1, f-2}` — the fractures the diagnosis attributes to this slice;
  4. the ownership question (`meaning-accrual-basis` authorship) is routed to human decision, not resolved by the Steward.
  Human review verifies these four literally. All four hold ⇒ proof passes.
- **P2-3 — composite verdict maps to one enum slot.** Top-level `admissibility.decision: admit_with_containment` — admit the accrual exemplar *scope* with containment. The ownership fork lives in `authority_conflicts` (classified, routed to human) and `explicit_exclusions`, **not** as a competing top-level decision.
- **P3-4 — sibling hazards recorded, not dropped.** `find_edges_without_recovery_owner` returns six edges; the ruling admits only `e3`. The other five (`e7, e10, e13, e17, e18`) are recorded under `observed_sibling_hazards` as *out-of-scope, non-prerequisite* — surfaced, never silently truncated.
- **P3-5 — v0 request→node mapping is curated, not inferred.** `--request` is a free-text **label**. v0 does **not** parse intent (no RAG). The exemplar's affected-node identification is curated/fixed. NL routing is an §16 expansion concern.
- **P3-6 — arrow-direction convention pinned.** In the sidecar, `e3 = {from: loyalty-service, to: rating-slip-service, type: consumes}`: **`consumes` points consumer→producer; data flows producer→producer's-consumer (RatingSlip→Loyalty per constitution §3.1).** Ruling prose and any query call MUST honor the stored direction — do not flip the arrow in narrative.

## 6. Phase-4 build deliverables (gated by this scaffold)

This scaffold + schema + golden example are design-time (produced now). The executable pair below is the **build**, authorized only after this freeze is reviewed:

```yaml
design_time_now:
  - 40-deliverables/STEWARD-SKILL-SCAFFOLD-v0.md            # this file
  - 40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml           # the ruling contract
  - 40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml  # golden target (verified live values)

build_gated:
  - .claude/skills/constitutional-graph-steward/SKILL.md    # skill instructions, inputs, allowed queries, non-goals, one golden proof request
  - tools/organism-graph/steward_report.py                  # read-only consumer of queries.py; emits the ruling; must reproduce the golden
```

**Output mode (decided 2026-07-09):** `steward_report.py` **generates the ruling live** from the graph; the committed `examples/steward-ruling-loyalty-accrual-v0.yaml` is the **golden snapshot** the terminal proof reconciles against the diagnosis. The build's acceptance = generated output matches the golden (modulo `graph_artifact_sha`, which is recomputed per run).

## 7. Acceptance (Phase-4 gate = ledger Phase-4 gate = PRD-H DoD, as-built)

Inherited verbatim from `ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001` §9, with P2-2's predicate made explicit:

- `steward_report.py --request "stabilize loyalty accrual"` produces a ruling satisfying every §4.1 MUST of the brief, in the STEWARD-RULING-SCHEMA-v0 shape, carrying `graph_version` + `graph_artifact_sha` + `traversal_evidence`;
- all brief §7 pre-flight clauses pass (as-built ids, signatures, no live deprecated slugs);
- the ruling reconciles with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 per the **four-point predicate** in §5 (P2-2) above — the terminal proof;
- read-only proven (no writers; graph unchanged after a report run);
- human review accepts → FIB §16 expansion gate opens → **the arc ends.**

## 8. Explicit boundary (what this scaffold does NOT authorize)

- No §16 item is opened, scaffolded, or referenced.
- No graph mutation, no new organism facts, no owner invention.
- The scaffold does not itself build the skill or the consumer — it freezes their contract. Building them is the next, separately-reviewed step.
```
