# Phase 4 Steward Ruling — Implementation Brief

**Brief ID:** `ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001`
**Status:** Proposed — pre-implementation brief for Phase 4
**Produced under:** `ORG-GRAPH-PHASE-LEDGER-001` Phase 4 (`current_actionable_phase: phase_4_steward_ruling`)
**Consumes:** `queries.py` (Phase 3, 12 traversals), `D3LT-ORGANISM-GRAPH-v0.yaml` (Phase 2), `load_graph.py`
**Produces:** `tools/organism-graph/steward_report.py` + one `steward_ruling` YAML for the RatingSlip→Loyalty accrual fracture (`e3`)
**Terminal:** the arc STOPS at the accepted ruling; §16 expansion items are neither opened nor scoped here.

> **Why this brief exists.** Two planning documents describe this build with
> incompatible phase numbers and divergent scope/namespace. This brief pins the
> **single authority chain** for Phase 4 and restates the ruling's acceptance
> checks in the **as-built** namespace, so no stale slug is re-seeded into the
> final artifact. It is *implementation constraint*, not new authority — it does
> not change the constitution, the graph, or the query layer.

---

## 1. Authority precedence (binding)

> **Supersession scope (binding limit on this brief's own authority).** This brief
> may supersede stale **identifiers, signatures, and proof-source references** only;
> it does **not** amend scope, graph facts, organism identity, or admission policy.
> Where "binding" appears below, it binds the *implementation* to the as-built
> namespace and the corrected proof source — it does not elevate this brief above
> the FIB or PRD-H on anything substantive.

For Phase 4, when documents conflict, this order wins:

```text
0. FIB-constitutional-graph-steward (FIB-H)  — ROOT SCOPE AUTHORITY. Owns v0 in/out
   scope (§11), the steward_ruling shape origin (§12), the adopted v0 guardrails
   (§7.1), the human-authority boundary (§15), and the §16 expansion gate.
   ── STALE CARVE-OUT: §13 + §16 name the "2026-06-26 loyalty-accrual authority
      audit" as the proof source; that artifact is misattributed / not in this
      worktree. SUPERSEDED by PRD-H §7.2/§8 → on-disk SPLIT-BRAIN-DIAGNOSIS §5
      (see §6). The FIB governs scope/shape; it does NOT govern the proof source.
1. ORG-GRAPH-PHASE-LEDGER-001      — sequencing authority (this is Phase 4, ready_to_start)
2. PRD-H Constitutional Graph Steward v0 — requirements & acceptance authority
   (its §8 DoD slugs are STALE — superseded by §4 of this brief per its own
    2026-07-07 ID-namespace correction note; its proof-source correction is BINDING
    and overrides FIB §13/§16)
3. static-dynamic-graph-directive §4.4   — the steward_ruling SHAPE (mirror of FIB §12)
4. ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001 §5 — the field→query wiring contract
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1    — the frozen join-key namespace
```

**On `graph_version` (FIB §12 settles it):** FIB §12 line 520 defines
`graph_version` as *"git SHA of the graph artifact."* So the FIB's reproducibility
pin **is** the git SHA — satisfied by `graph_artifact_sha` in §5. The sidecar's
internal `graph_version: 0.1.0` is a supplementary semantic tag; emit both, named
distinctly, so neither meaning is lost.

**Reference-only, NOT build authority (do not build from these):**
`ARC-constitutional-graph-steward-v0.md` — its phase numbers, its 2-node seed
scope, its Pydantic `schema.py` / pytest toolchain, and its `docs/00-constitution/`
file paths are all overtaken by the as-built. Use it only for the *concept of the
Steward* (line 23) and the *Gate-2 ruling requirements* (lines 84–95), both
restated below in current terms.

**Compass-only (design rationale, NOT scope or plan):**
`RESEARCH-graph-harness-industry-alignment.md` — the industry-alignment sweep. The
FIB is its downstream consumer: its cheap guardrails were adopted into FIB §7.1/§12,
its platform ambitions parked behind FIB §16. Treat it as *why the design is shaped
this way*, never as *what to build*. It carries the **same two stale traps as the
FIB** — (a) it names the misattributed "2026-06-26 loyalty-accrual authority audit"
as the proof source (research §4 P0/P2 — in fact the origin of that framing;
superseded per §6 of this brief → SPLIT-BRAIN-DIAGNOSIS §5), and (b) it prescribes a
**2-node RS→Loyalty seed** (research §4 P0; the as-built sidecar is the full 17-organ
mirror). Its body also uses pre-freeze slugs (`organ:loyalty`, `meaning:current_balance`)
and a Pydantic/pytest toolchain the build dropped — all self-flagged in its own R1
status note. An implementer who followed the research as a plan would chase the
missing audit and re-seed a 2-node graph; do neither.

**Design philosophy — preserved intact across every layer.** The one thing that is
NOT stale in any of these documents is the core invariant. It is byte-consistent
from research §6 → directive §12 → FIB core → ledger §2 → this brief:

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```

Everything that drifted (namespace, proof source, seed scope, toolchain, phase
numbers) is *mechanical*; the philosophy did not move. Phase 4 must honor it
literally: `steward_report.py` only *reads* the graph (dynamic access), *consumes*
query answers to *reason* (consumer/reasoner), and **escapes to human decision on
any constitutional-identity question** rather than resolving it (no agent owns
identity — see §4.1, FIB §15). If an implementation choice appears to require
writing to the graph, inventing an authority owner, or treating a ruling as
constitutional truth, it violates the philosophy and is wrong by construction —
regardless of what any stale slug or scope note seems to permit.

**Phase-number reconciliation (the collision, resolved):**

| Deliverable | ARC calls it | Ledger calls it (authority) |
|---|---|---|
| Constitution markdown | Phase 0 (bundled) | Phase 0 |
| Schema + mapping | Phase 0 (bundled) | Phase 1 |
| YAML sidecar (full mirror) | Phase 0 (bundled, **2-node slice — WRONG**) | Phase 2 |
| Query layer | Phase 1 | Phase 3 |
| **The ruling (this brief)** | **Phase 2 (terminal)** | **Phase 4 (terminal)** |

---

## 2. What the Steward is (one paragraph)

The Steward is a **meta-skill / admission gate**, not a product service — it owns
no table, RLS, or DTO. Before a feature request is delegated to an implementation
worker, the Steward interprets the request as a *proposed mutation to the organism
graph*, calls the Phase-3 read-only queries, and emits a structured **admission
ruling** — `admit` / `admit-with-containment` / `requires-investigation` /
`requires-decision` / `defer`. It **reasons over graph answers; it never owns or
mutates the constitution** (directive §12). v0 proves exactly one ruling. All
wiring (CI, `/organism` skill, MCP) is §16-deferred.

---

## 3. Deliverable & command

**File:** `tools/organism-graph/steward_report.py` — a *consumer* of `queries.py`,
not a new engine. Read-only; emits YAML (and optionally markdown). No graph writes.

```bash
python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
```

Emits one `steward_ruling` in the directive §4.4 shape, carrying `graph_version`
and `traversal_evidence`.

---

## 4. As-built namespace (NORMATIVE) — restated Gate-2 checks

All Phase-4 artifacts MUST speak the frozen namespace
(`ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1). The pre-build slugs in PRD-H §8 and the
ARC are **deprecated aliases** and may appear only as annotated aliases, never as
live ids.

| Deprecated alias (PRD-H §8 / ARC) | **As-built id (USE THIS)** | Note |
|---|---|---|
| `organ:loyalty` | `loyalty-service` | |
| `organ:rating-slip` | `rating-slip-service` | |
| `organ:player-360` | `player360-dashboard-service` | a *declared* organ, not deferred |
| `rel:rating-slip.accrual->loyalty` | `e3` | the constitutional consumes-edge |
| `meaning:loyalty_accrual_basis` + `meaning:current_balance` | `meaning-accrual-basis` | **consolidated into ONE node** (diagnosis §5) |

**Signature drift (binding):** `get_downstream_consumers` takes an **organ**, not a
meaning. Call `get_downstream_consumers(rating-slip-service)` →
`[loyalty-service, player-financial-service, table-context-service]`. The PRD-H DoD
phrasing `get_downstream_consumers(meaning:loyalty_accrual_basis)` is stale — do not
implement it.

### 4.1 The ruling MUST (as-built restatement of ARC Gate 2 / PRD-H DoD)

- identify **`rating-slip-service`** and **`loyalty-service`** as affected organs;
- classify close/accrual as a **cross-context settlement obligation** (edge `e3`,
  `type: consumes`, `constitutional: true`);
- flag the **fire-and-forget / no-recovery-owner settlement** (`e3` →
  `recovery_owner: null`, `failure_detection: incomplete` — this is L-06 / fracture
  `f-1`) and the **live-estimate-vs-settled distinction** (`e3.temporal_posture:
  live estimate -> settled movement` — L-07);
- surface the **split-brain**: `meaning-accrual-basis` is dual-authored by
  `loyalty-service` **and** `rating-slip-service`, `contested: true`,
  `classification: split_brain_fracture` — reported as a fracture, never as
  legitimate co-authorship;
- **respect the FIB §15 human-authority boundary:** the contested authorship of
  `meaning-accrual-basis` ("which organ owns this meaning") is a constitutional-
  identity question the Steward **may classify but MUST NOT resolve by invention.**
  The ruling records it under `authority_conflicts` and routes it to human decision
  (`admissibility` reflects this — e.g. admit the accrual exemplar *scope* while the
  ownership question is `requires-decision`); it does not silently pick an owner;
- **admit ONLY the accrual exemplar**;
- **explicitly exclude** Player 360 (`player360-dashboard-service`), reward
  issuance (`deferred-issuance`), liability (`deferred-liability`), and balance
  projection (`deferred-balance-projection`);
- record deferred hazards **without** converting them into prerequisites;
- carry `graph_version` and `traversal_evidence`.

---

## 5. Field → query wiring (from P3 plan §5; verified against the live engine)

Every value below is the **actual** return computed from the built sidecar today
(`graph_version 0.1.0`), not a guess.

| `steward_ruling` field | Source query | Live as-built result |
|---|---|---|
| `request` | (the `--request` arg) | `"stabilize loyalty accrual"` |
| `affected_organs` | `get_organ` + relationship endpoints | `rating-slip-service`, `loyalty-service` |
| `affected_relationships` | `get_relationship(loyalty-service, rating-slip-service)` | `e3` (+ full regulation block) |
| `authored_meanings` | `get_authored_meaning(meaning-accrual-basis)` | dual-authored, `split_brain: true` |
| `surfaces_at_risk` | `get_surfaces_rendering(meaning-accrual-basis)` | `[]` — **known v0 limitation** (no surface nodes); state honestly, do not fake |
| `invariants_implicated` | `get_invariants(e3)` | `inv-01`, `inv-09` |
| `known_fractures` | `get_known_fractures(loyalty-service)` | `f-1`, `f-2` |
| `unregulated_obligations` | `find_unregulated_edges` + `find_edges_without_recovery_owner` | `e3` unregulated; no-recovery-owner set `[e3, e7, e10, e13, e17, e18]` (e3 is the exemplar within it) |
| `explicit_exclusions` | `get_deferred_slices(loyalty-service)` | `deferred-balance-projection`, `deferred-issuance`, `deferred-liability` (+ Player 360 by boundary) |
| `admissibility` / `admitted_scope` | assembled by the Steward | admit accrual exemplar only |
| `traversal_evidence` | each query's `traversal_evidence` | the path strings verbatim (the path IS the justification) |
| `graph_version` | loaded sidecar `graph.graph["graph_version"]` | `0.1.0` |

Remaining §4.4 fields (`zachman_gaps`, `authority_conflicts`,
`temporal_posture_risks`, `required_prework`, `worker_delegation_sequence`,
`certification_requirements`, `graph_updates_after_completion`) are assembled by
the Steward from the above; `authority_conflicts` is driven by
`e3.authority_owner: contested`, `temporal_posture_risks` by
`e3.temporal_posture: live estimate -> settled movement`.

> **`graph_version` note.** The sidecar's internal `graph_version` is `0.1.0`. PRD-H
> §DoD additionally asks the ruling to carry the **git SHA of the graph artifact**.
> Emit both: `graph_version: 0.1.0` (semantic, from the sidecar) plus a
> `graph_artifact_sha` (git blob/commit SHA of `D3LT-ORGANISM-GRAPH-v0.yaml`) so a
> ruling is reproducible and staleness is detectable. Reading the SHA is a
> read-only `git` call on the artifact path — no graph mutation.

---

## 6. Terminal proof (the whole point — FIB §13)

The ruling's **admit/exclude verdict is manually reconciled against
`docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 disposition
and its containment rule** (line 106: *"do not connect any consumer to
`loyalty_outbox` … Surface the fracture; do not worship it"*). The verdicts must
agree. That comparison IS the proof.

**Proof-source correction (binding):** compare against the **on-disk diagnosis**,
NOT the FIB-named "2026-06-26 loyalty-accrual authority audit" — that artifact is
**not materialized in this worktree** and is misattributed. The Steward must not
reference or depend on it.

Human review accepts → the FIB §16 expansion gate opens → **the arc ends.** No §16
item (CI gate, `/organism` skill, MCP server, canon-register federation,
GitNexus/drift, temporal tooling, worker-graph) is in scope; each requires this
proof to pass **and** separate explicit authorization.

---

## 7. Phase-4 pre-flight (MUST pass before implementation is accepted)

```yaml
phase_4_preflight:
  require:
    - golden checks use as-built IDs:
        organ: loyalty-service
        edge: e3
        meaning: meaning-accrual-basis
    - traversal signatures match Phase-3 implementation
        # get_downstream_consumers takes an ORGAN (rating-slip-service), not a meaning
    - no references to organ:loyalty / rel:rating-slip.accrual->loyalty /
      meaning:loyalty_accrual_basis except as deprecated aliases
    - parent PRD-H stale DoD does not override Phase-4 brief
        # authority precedence: ledger > PRD-H requirements, but PRD-H §8 slugs
        # are superseded by §4 of this brief per PRD-H's own 2026-07-07 correction
```

**Verification of each pre-flight clause:**

| Clause | How it is checked | Status at brief time |
|---|---|---|
| As-built ids in golden checks | `golden_questions.yaml` already uses `loyalty-service` / `e3` / `meaning-accrual-basis`; `run_golden.py` 11/11 GREEN | ✅ already true |
| Traversal signatures match Phase-3 | `steward_report.py` imports `queries.py` and calls the exact functions in §5; `get_downstream_consumers(rating-slip-service)` | ⏳ enforced at build |
| No live use of deprecated slugs | grep `steward_report.py` + ruling output for `organ:loyalty`, `rel:rating-slip.accrual->loyalty`, `meaning:loyalty_accrual_basis` → only inside an annotated alias table, if at all | ⏳ enforced at build |
| PRD-H stale DoD does not override | this brief's §1 precedence + §4 alias table are cited in the ruling header | ⏳ enforced at build |

---

## 8. Read-only & scope invariants (do not violate)

- `steward_report.py` reads via `queries.py` / `load_graph.py` only; **no writers**,
  no graph mutation (directive §5.2 / §12). A `git` SHA read on the artifact is
  read-only and permitted.
- Output is YAML/markdown only.
- Do NOT add Player 360 / liability / issuance / balance-projection **nodes** for
  "completeness" — they remain `deferred_slice`; the ruling *excludes* them, it does
  not model them.
- Do NOT open, scaffold, or reference any §16 item.

---

## 9. Acceptance (Phase 4 gate = ledger Phase 4 gate = PRD-H DoD, as-built)

- `steward_report.py --request "stabilize loyalty accrual"` produces a ruling that
  satisfies every §4.1 MUST above, in the §4.4 shape, carrying `graph_version` +
  `graph_artifact_sha` + `traversal_evidence`;
- all §7 pre-flight clauses pass;
- the ruling's admit/exclude verdict reconciles with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md`
  §5 and the two verdicts agree (the terminal proof);
- read-only proven (no writers; graph unchanged after a report run);
- human review accepts → §16 gate opens → **arc ends.**
</content>
</invoke>
