---
id: SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0
title: "Feature Scaffold: Constitutional Graph Steward Skill v0"
owner: Architecture / Agentic Harness
status: Draft
date: 2026-07-08
scope_authority: "FIB-H Constitutional Graph Steward (00-authority/FIB-constitutional-graph-steward.md)"
governing_docs:
  sequencing: docs/00-vision/agentic-loop/agentic-harness/00-authority/ORG-GRAPH-PHASE-LEDGER-001.md   # Phase 4
  scaffold_directive: docs/00-vision/agentic-loop/agentic-harness/90-status/phase-4-feature-scaffold-directive.md
  ruling_substance: docs/00-vision/agentic-loop/agentic-harness/20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md
  ruling_shape_origin: docs/00-vision/agentic-loop/agentic-harness/00-authority/static-dynamic-graph-directive.md   # §4.4
  compass: docs/00-vision/agentic-loop/agentic-harness/30-reference/RESEARCH-graph-harness-industry-alignment.md
packaging_decision:
  chosen: option_1_skill                 # manually-invoked harness skill
  backend: option_2_cli_reporter         # steward_report.py over the Phase-3 query layer
  deferred: [option_3_agent, option_4_feature_pipeline_gate, option_5_mcp_or_service]
governance_posture:
  runs_outside: product_feature_pipeline   # owns no table / RLS / DTO — CLS/transport/RLS blocks N/A
  runs_inside: FIB -> PRD -> EXEC -> build_verification
  runtime: manual_invocation
  graph_access: read_only
---

# Feature Scaffold: Constitutional Graph Steward Skill v0

> Timebox: 30–60 minutes. If it's longer, it's drifting into a design doc.
> This scaffold **freezes intent** for Phase 4 before the build expands it. It does
> not change the constitution, the graph, or the query layer.

**Feature name:** Constitutional Graph Steward Skill v0
**Owner / driver:** Architecture / Agentic Harness
**Stakeholders (reviewers):** human architect (final authority on organism identity)
**Status:** Draft
**Last updated:** 2026-07-08

---

## 0) Governance posture (why this is not a product feature scaffold)

The Steward owns **no table, no RLS policy, no DTO, no route**. It is harness
tooling (Python under `tools/organism-graph/` + a skill under `.claude/skills/`),
sibling to `scripts/semantic/`. The product feature-pipeline's Phase-0 ownership
sentence — *"this feature belongs to {OwnerService} and may only touch {Writes}"* —
is unwritable here, so the product **Feature Classification / Transport-Selection /
RLS** blocks are **N/A** (per `ARC-constitutional-graph-steward-v0.md` line 8). This
scaffold borrows the TEMPLATE spine and the phase-gate discipline; it does **not**
borrow the product classification machinery. Durable repo tooling still earns its
way through `FIB → PRD → EXEC → build verification`, which is why this scaffold sits
behind the FIB and the Phase Ledger.

---

## 1) Intent (what outcome changes?)

- **User story:** As a human architect (or agentic session lead) facing a proposed
  development request that looks likely to touch cross-context meaning, authority,
  temporal posture, or a regulatory obligation, I invoke one skill that interprets
  the request as a *proposed mutation to the organism graph*, consults the read-only
  graph, and hands me a bounded **admission ruling** — before any FIB/PRD/ADR worker
  is delegated.
- **Primary actor:** `human_architect_or_agentic_session_lead` (manual invocation).
- **Success looks like (the terminal proof):** invoking the skill on the request
  *"stabilize loyalty accrual"* yields a ruling that identifies `rating-slip-service`
  + `loyalty-service`, classifies close/accrual as a cross-context settlement
  obligation, flags the no-recovery-owner settlement (e3) and the live-vs-settled
  distinction, **admits only the accrual exemplar**, **excludes** Player 360 /
  issuance / liability / balance projection, and **routes the contested-authorship
  question to human decision** — and that admit/exclude verdict **reconciles with
  `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5**. That comparison *is* the proof (FIB §13).

**Framing (blunt, per the directive):** we are packaging graph-informed stewardship
as a **manually invoked skill** and proving **one** useful ruling. We are **not**
building the agent, the platform, or the pipeline gate. Those are earned later.

---

## 2) Steward Anatomy (the design)

The Steward v0 is **five parts**, three of which already exist (Phase 0–3) and two
of which Phase 4 adds. The reasoning lives in the skill; the determinism lives in the
backend; authority stays in the graph.

```text
                    ┌──────────────────────────────────────────────┐
  feature request → │  A. SKILL  (.claude/skills/…/SKILL.md)        │  ← NEW (P4)
  "stabilize        │     reasoning layer:                          │
   loyalty accrual" │     • interpret intent → affected organs      │
                    │     • choose which canned queries to run       │
                    │     • assemble ruling; make admissibility call │
                    │     • FIB §15 escalation (never invent owner)  │
                    └───────────────┬──────────────────────────────┘
                                    │ invokes (read-only)
                    ┌───────────────▼──────────────────────────────┐
  B. BACKEND        │  steward_report.py  (tools/organism-graph/)   │  ← NEW (P4)
  deterministic     │     • calls Phase-3 queries.py traversals      │
  evidence + the    │     • emits mechanically-derived ruling fields │
  mechanical fields │       + traversal_evidence + graph_version     │
                    └───────────────┬──────────────────────────────┘
                                    │ pure reads
   ┌────────────────────────────────▼─────────────────────────────┐
   │  C. QUERY LAYER   queries.py (12 traversals)      [Phase 3 ✅] │
   │  D. GRAPH         load_graph.py → frozen MultiDiGraph [P3 ✅]  │
   │  E. SOURCE OF TRUTH  40-deliverables/*.yaml/.json  [P0–P2 ✅]  │
   └──────────────────────────────────────────────────────────────┘
```

**Division of labor (the load-bearing design decision).** The ruling has two field
tiers:

| Tier | Produced by | Fields (e3 exemplar) | Why here |
|---|---|---|---|
| **Mechanical** | B. backend (deterministic) | `affected_organs`, `affected_edges`, `affected_meanings`, `implicated_invariants`, `known_fractures`, `authority_status`, `temporal_posture`, `obligation_status`, `failure_visibility`, `recovery_owner`, `traversal_evidence`, `graph_version` | straight lookups over the frozen graph — no judgment; `e3` regulation block already carries `status: absent`, `authority_owner: contested`, `recovery_owner: null`, `failure_detection: incomplete` |
| **Judgment** | A. skill (reasoning) | `admissibility.decision`, `admitted_scope`, `explicit_exclusions`, `next_artifact`, and the FIB §15 escalation of contested authorship | interpreting intent and ruling on admissibility require reasoning; **the skill never resolves a constitutional-identity question — it routes it to a human** |

This is why option_2 (CLI) is the *backend* and option_1 (skill) is the *product*:
the CLI "cannot interpret feature intent by itself" (directive), and the skill must
not silently invent authority (FIB §15). Neither can be the whole Steward alone.

---

## 3) Constraints (hard walls)

- **Read-only, always.** No writers anywhere in the path; the graph is a frozen
  `MultiDiGraph`; a mutation attempt must fail (Phase-3 guarantee, `directive §12`).
- **No agent owns organism identity.** On any "which organ owns this meaning / is a
  new fact class / may one context write another's state" question, the skill
  **pauses and escalates to a human** (FIB §15). The contested authorship of
  `meaning-accrual-basis` is exactly such a question and must be *routed*, not
  *resolved*.
- **As-built namespace only** (`MAPPING-001 §1`): `loyalty-service`,
  `rating-slip-service`, `e3`, `meaning-accrual-basis`,
  `player360-dashboard-service`. `get_downstream_consumers` takes an **organ**. No
  pre-freeze slugs except as annotated deprecated aliases (see P4 brief §4).
- **Evidence = repo paths + traversal paths.** No RAG, no embeddings, no vector
  store (research R7; FIB §16 "deleted, not deferred"). Provenance is the traversal
  path (the path *is* the justification) plus `graph_version` pinning.
- **Proof source is on-disk.** Reconcile against
  `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 — **not** the
  misattributed "2026-06-26 audit" (binding correction, P4 brief §6).
- **Terminal boundary.** The arc STOPS at the accepted ruling. Nothing in this
  scaffold opens a FIB §16 item.
- **No tooling expansion unless this scaffold admits it.** The skill *calls* the
  existing traversal tooling; Phase 4 adds only `steward_report.py`. It does not
  extend `queries.py` / the schema / the sidecar.

---

## 4) Non-goals (what we refuse to do in this iteration)

Per the directive (and FIB §17 platform-bootstrap-drift risk):

- no autonomous agent runtime (option_3 — deferred)
- no LangGraph / workflow runtime
- no MCP server (option_5 — expansion gate only)
- no CI gate / fitness-function wiring (research R4 — §16)
- no feature-pipeline integration / admission gate (option_4 — after multiple good rulings)
- no graph mutation / delta-application pipeline
- no canon-register re-key (§16; target namespace already pinned)
- no GitNexus drift detection / topology reconciliation (research R5 — anchored read-only only)
- no RAG / embeddings / ingestion
- no loyalty remediation (the Steward *rules*; it does not fix the fracture)
- no new organism facts (no nodes/edges added for "completeness"; deferred slices stay deferred)

---

## 5) Inputs / Outputs (thin interface, not design)

- **Inputs:**
  - a proposed development request (free text, e.g. `"stabilize loyalty accrual"`);
  - read-only access to the ratified graph (`40-deliverables/`) via `queries.py`;
  - read-only evidence corpus (SRM, migrations, `services/loyalty`, the split-brain
    diagnosis) as repo paths;
  - **GitNexus posture:** existing implementation overlay, used as *anchored,
    read-only, non-authoritative* evidence only. Drift detection / CI enforcement /
    topology reconciliation are expansion-deferred.
- **Outputs:**
  - one `steward_ruling` YAML (the admission ruling), carrying `traversal_evidence`
    + `graph_version`;
  - no side effects; no writes to the graph or the repo beyond the ruling artifact.
- **Canonical contract:** `STEWARD-RULING-SCHEMA-v0.yaml` (this scaffold's deliverable) —
  the frozen shape every ruling validates against.

---

## 6) Ruling shape (v0) — adopt the directive's operational form

Phase 4 adopts the **directive's flatter, operational ruling shape**, which is a
bounded refinement of `directive §4.4` / `FIB §12` — it decomposes the vague §4.4
risk fields into concrete fields that map 1:1 onto the `e3` regulation block, and
adds `next_artifact` (the routing output). The heavier §4.4 fields that imply agent
capability are **deferred to FIB §16** (see crosswalk).

```yaml
steward_ruling:
  request:
  graph_version:            # git SHA of the graph artifact (FIB §12) + sidecar semver
  traversal_evidence:       # the paths that justify the ruling
  affected_organs:
  affected_edges:
  affected_meanings:
  implicated_invariants:
  known_fractures:
  authority_status:         # e3.regulation.authority_owner  → "contested"
  temporal_posture:         # e3.regulation.temporal_posture → "live estimate -> settled movement"
  obligation_status:        # e3.regulation.status           → "absent"
  failure_visibility:       # e3.regulation.failure_detection → "incomplete"
  recovery_owner:           # e3.regulation.recovery_owner   → null
  admissibility:
    decision: admit | admit_with_containment | requires_decision | defer
    admitted_scope:
    explicit_exclusions:
  next_artifact: [FIB | scaffold | ADR | PRD | no_action]
```

**Crosswalk to §4.4 / FIB §12 (so nothing is silently dropped):**

| §4.4 field | v0 disposition |
|---|---|
| affected_organs / affected_relationships / authored_meanings / invariants_implicated / known_fractures | kept (renamed `affected_edges`, `implicated_invariants`) |
| authority_conflicts / temporal_posture_risks / unregulated_obligations | **decomposed** into `authority_status` / `temporal_posture` / `obligation_status` / `failure_visibility` / `recovery_owner` |
| admissibility / required_prework / admitted_scope / explicit_exclusions | folded into nested `admissibility{}` + `next_artifact` |
| surfaces_at_risk | omitted in v0 — no `surface` nodes projected (known limitation); re-add when surfaces exist |
| zachman_gaps | optional in v0; interrogative-completeness scoring is FIB §16 |
| worker_delegation_sequence / certification_requirements / graph_updates_after_completion | **deferred (FIB §16)** — these imply agent/mutation capability the v0 skill does not have |

The **field→query wiring** from the P4 brief §5 still governs which traversal feeds
each mechanical field; only the envelope is reshaped.

---

## 7) Options (packaging — from the directive, condensed)

| # | Option | Verdict |
|---|---|---|
| **1** | **Constitutional Graph Steward Skill** — instructions + inputs + allowed queries + ruling schema + non-goals + one golden request | **CHOSEN NOW** (best Phase-4 target; small, no new runtime, auditable, manually invoked, honest about not being autonomous) |
| **2** | **Graph Query CLI / Report Generator** (`steward_report.py`) — loads sidecar, runs fixed queries, emits YAML/markdown | **CHOSEN as the skill's backend** (deterministic, testable; cannot interpret intent alone) |
| 3 | Steward **Agent** — persistent process, tool routing, worker delegation | Deferred — too much architecture; risks platform bootstrap drift |
| 4 | Organism **Admission Gate** in the feature-pipeline | Deferred — until the skill has produced multiple good rulings |
| 5 | Graph Steward **Service / MCP server** | Explicitly not now — infrastructure before proof; expansion gate only |

---

## 8) Decision to make (explicit)

- **Decision 1 — packaging:** skill (option 1) + CLI backend (option 2); defer 3/4/5.
  *Resolved* (directive recommendation + FIB §17). Recorded in frontmatter.
- **Decision 2 — ruling shape:** adopt the directive's operational shape as the v0
  contract, reconciled to §4.4 via the §6 crosswalk. *Resolved here; formalized in
  `STEWARD-RULING-SCHEMA-v0.yaml`.*
- **Decision 3 — mechanical/judgment split:** backend emits mechanical fields; skill
  makes the admissibility call and the FIB §15 escalation. *Resolved (§2 anatomy).*
- **Decision 4 — CLI/skill emission boundary:** `steward_report.py` emits a
  *complete* ruling for the fixed exemplar — **mechanical fields populated**, and the
  judgment fields (`admissibility.decision`, `admitted_scope`, `explicit_exclusions`,
  `next_artifact`) emitted with the sentinel value **`requires_skill_judgment`** for
  the skill to overwrite. This keeps the CLI independently testable and makes the
  skill's job a bounded overwrite. *Resolved 2026-07-08 (reviewer).* The ruling schema
  must accept `requires_skill_judgment` as a valid pre-adjudication placeholder on
  those fields.

---

## 9) Deliverables (paths reconciled to as-built structure)

The directive's `docs/00-constitution/…` paths are stale (that dir was never used;
the as-built lives under the harness tree). Reconciled targets:

| Deliverable | Path | Notes |
|---|---|---|
| This scaffold | `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md` | house scaffold convention |
| Skill definition | `.claude/skills/constitutional-graph-steward/SKILL.md` | per `.claude/skills/agent-skill-spec.md` |
| CLI backend | `tools/organism-graph/steward_report.py` | the P4 brief deliverable (backend) |
| Ruling schema | `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` | canonical output contract |
| Golden ruling example | `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml` | the terminal-proof artifact |

The skill may **call or instruct use of** the existing traversal tooling; it must
**not** expand that tooling beyond adding `steward_report.py`.

---

## 10) Dependencies

| Dependency | Type | Status |
|---|---|---|
| Phase 0–3 stack (constitution, schema, mapping, sidecar, `queries.py`, `load_graph.py`) | Required | **Implemented** — gates passed; `run_golden.py` 11/11 GREEN |
| P4 brief (`ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001`) — ruling substance + field→query wiring | Required | Done |
| `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 — the proof baseline | Required (read-only) | Implemented (on disk) |
| `.claude/skills/agent-skill-spec.md` — skill authoring format | Required | Exists |
| GitNexus MCP overlay | Optional | Anchored read-only; drift/CI deferred (§16) |

---

## 11) Risks / Open questions

| Risk / Question | Impact | Mitigation / Learning plan |
|---|---|---|
| **Platform bootstrap drift** (FIB §17 #1) — skill wiring invites CI/MCP/gate | High | Non-goals §4 are hard walls; terminal-stop DoD; §16 items need proof + separate authorization |
| **Skill resolves contested authorship** instead of escalating (FIB §15 breach) | High | Anatomy §2 judgment tier + Constraint §3 make escalation a MUST; golden ruling must show `requires_decision` on the authorship question, not a picked owner |
| **Ruling-shape divergence** (directive shape vs §4.4) re-opens debate | Med | §6 crosswalk freezes the v0 shape as a §4.4 refinement; schema deliverable ratifies it |
| **CLI/skill boundary ambiguity** (who emits the ruling) | Med | Decision 3 + Decision-2 open item; resolve at build (recommend full-ruling-with-placeholder-judgment) |
| **Deliverable-path staleness** (directive's `docs/00-constitution/`) | Low | §9 reconciles paths to the as-built harness tree |

---

## 12) Definition of Done (thin — packaging gate, not the ruling proof)

- [ ] Scaffold reviewed; packaging decision (skill + CLI backend) accepted
- [ ] `STEWARD-RULING-SCHEMA-v0.yaml` freezes the §6 shape (validates the exemplar ruling)
- [ ] `.claude/skills/constitutional-graph-steward/SKILL.md` authored: inputs, allowed queries, mechanical/judgment split, FIB §15 escalation rule, non-goals, one golden request
- [ ] `steward_report.py` emits the mechanical tier + `traversal_evidence` + `graph_version` for the exemplar (backend testable independently)
- [ ] One golden ruling (`steward-ruling-loyalty-accrual-v0.yaml`) produced and **reconciled against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5** — verdicts agree (the terminal proof)
- [ ] Read-only proven; no §16 item opened
- [ ] Human review accepts → FIB §16 expansion gate opens → the arc ends

---

## Links

- **Scope authority (FIB):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-constitutional-graph-steward.md`
- **Scaffold directive:** `docs/00-vision/agentic-loop/agentic-harness/90-status/phase-4-feature-scaffold-directive.md`
- **Phase ledger (Phase 4):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/ORG-GRAPH-PHASE-LEDGER-001.md`
- **Ruling substance + field→query wiring:** `docs/00-vision/agentic-loop/agentic-harness/20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md`
- **Ruling shape origin (§4.4) + invariant (§12):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/static-dynamic-graph-directive.md`
- **Compass (non-authoritative):** `docs/00-vision/agentic-loop/agentic-harness/30-reference/RESEARCH-graph-harness-industry-alignment.md`
- **Proof baseline:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (§5)
- **Template:** `docs/01-scaffolds/TEMPLATE.md`
