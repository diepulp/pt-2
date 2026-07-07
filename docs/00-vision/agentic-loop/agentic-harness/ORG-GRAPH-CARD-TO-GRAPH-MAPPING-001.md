# Card → Graph Mapping Note

**Note ID:** `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001`
**Status:** Proposed (Phase 1 deliverable)
**Produced under:** `ORG-GRAPH-PHASE-LEDGER-001` Phase 1
**Pairs with:** `organism.schema.json` (frozen v0 schema)
**Source of truth:** `D3LT-ORGANISM-CONSTITUTION-v0.md` (ratified 2026-07-07)

> **Purpose.** Define the **deterministic** transform from the ratified
> constitution's cards (organ cards, relationship register, fracture overlay)
> into `nodes[]` / `edges[]` that validate against `organism.schema.json`. Same
> ratified markdown in → same graph YAML out. This eliminates Failure Mode B
> (silent drift between the two representations) named in
> `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §2.

## 0. Authority posture

The markdown constitution is authoritative; the graph is **derived**
(`ORG-GRAPH-DIRECTION-ALIGNMENT-001` §5.1). This note is a *projection spec*,
not a second source of truth. If the graph and the markdown disagree, the
markdown wins and the graph is regenerated. Nothing here introduces an organ,
edge, or fact the constitution does not already state (ledger §2 invariant 6).

---

## 1. Deterministic ID rules

All ids are stable, kebab-case, never renamed (amend via `provenance.superseded_by`).

| Node kind | ID rule | Example |
|---|---|---|
| organism | `d3lt` (fixed) | `d3lt` |
| organ | kebab of the service name | `LoyaltyService` → `loyalty-service` |
| suborgan | `<parent-organ>-<name>` kebab (single hyphen join) | `table-context-service-tia` |
| actor | `actor-<name>` | `actor-pit-boss` |
| regulatory_mechanism | `mech-<name>` | `mech-set-rls-context-from-staff` |
| authored_meaning | `meaning-<term>` | `meaning-loyalty-movement` |
| memory_store | `store-<table>` | `store-loyalty-ledger` |
| surface | `surface-<name>` | `surface-player-360` |
| invariant | `inv-<nn>` (organism) / `inv-<organ>-<nn>` | `inv-01` |
| fracture | the constitution's fracture id, lowercased | `F-1` → `f-1` |
| deferred_slice | `deferred-<name>` | `deferred-issuance` |

| Edge kind | ID rule | Example |
|---|---|---|
| constitutional relationship | the register id, lowercased | `E3` → `e3` |
| structural edge | `<from>--<type>-->​<to>` | `loyalty-service--authors-->meaning-loyalty-movement` |

**Meaning-term canonicalization (determinism guard):** a meaning term is
lowercased, trimmed, spaces and `/` → `-`, parentheticals dropped. `"accrual
settlement"` → `meaning-accrual-settlement`. This is what lets
`find_meanings_with_multiple_authors()` detect a single meaning authored by two
organs even when the two cards phrase it differently — the canonical slug
collides. (Where two cards use genuinely different words for the same meaning,
that is a **vocabulary fracture** the constitution must record, not something the
mapper silently merges.)

**Federation join-key namespace (authority).** These §1 IDs are *the* join-key
vocabulary for map federation (`FIB-constitutional-graph-steward` §Map federation
→ `id_namespace`). The organism graph owns structure; the canon register
(`SYSTEM-CANON-PROPAGATION-REGISTER.yaml`) overlays maturity and — when re-keyed
(FIB §16-deferred) — references *these* ids, not a prefixed variant. The register's
current `domain:` slugs crosswalk deterministically, so the deferred re-key carries
no fresh decision:

| register `domain:` | organism organ id |
|---|---|
| `loyalty` | `loyalty-service` |
| `rating_slip` | `rating-slip-service` |
| `player_financial` | `player-financial-service` |
| `table_context` | `table-context-service` |
| `mtl` | `mtl-service` |
| `visit` | `visit-service` |
| `player_360` | `player360-dashboard-service` |

Rule: `kebab(domain) + "-service"`, except `player_360 → player360-dashboard-service`.
The register is **not** re-keyed here (that is §16); only the target is pinned.

---

## 2. Node emission rules

### 2.1 Organism header (§0) → 1 organism node + N invariant nodes

- One `organism` node `d3lt`; `attributes` carries `kind` + `existential_function`.
- Each `constitutional_invariants[]` entry → one `invariant` node `inv-01..inv-NN`
  in list order.
- `confidence: explicit`, evidence → the constitution path, `anchor: "§0"`.

### 2.2 Each organ card (§2.x) → 1 organ node (+ exploded entity nodes/edges)

For an organ card:

1. Emit one `organ` node. `id` per §1. Set `srm_identity`, `status`
   (from `current_status`, normalized to the `organ_status` enum — e.g.
   `"implemented_but_constitutionally_fractured"` → `fractured`), and the compact
   `zachman` block (copy why/what/how/where/who/when as structured attributes).
2. **Explode into queryable entities** (this is what makes the graph answer §4.3):
   - `what.authored_meanings[]` → `authored_meaning` node (dedup by slug) + `authors` edge `organ → meaning`.
   - `what.preserved_memory[]` → `memory_store` node + `preserves` edge `organ → store`.
   - `what.accepted_facts[]` → `consumes` edge `organ → meaning/store` **owned by another organ** (resolve target by slug; if the producer is not yet a node, still emit the meaning node so the consuming edge is not dangling — but it must resolve to a real authored_meaning once its owner card is processed).
   - `who.upstream_organs[]` → `depends_on` edge `organ → upstream-organ`.
   - `who.downstream_organs[]` → **no edge** (the downstream organ's own card emits the reciprocal `depends_on`/`consumes`; avoids double-encoding).
   - `known_fractures[]` → add fracture id to node `fractures[]`.
3. **Kept as attributes, not edges** (deviation D-2): `forbidden_authority`,
   `regulated_variables`, `tenant_scope`, `temporal_postures`,
   `settlement_boundaries`, `lifecycle_events`. These are prohibitions/scoping,
   not physiological connections, and inventing edge types for them would exceed
   the frozen taxonomy.

### 2.3 Non-organs (§1.2) → typed nodes

Each reclassified seed item → a node of its classification: `regulatory_mechanism`
(Staff/Auth, Audit, TemporalAuthority), `suborgan` (TIA, Promo), `actor` (staff),
`emitted_output`/effector (Printing → modeled as `emitted_output`),
`deferred_slice`/declared (Recognition → `authored_meaning`? no — Recognition is
declared-only: emit an `organ` node with `status: declared` **only if** it is to
be tracked; otherwise omit from v0 slice). OnboardingService is a trigger host →
**not emitted** (a phantom-context guard).

### 2.4 Fracture overlay (§5) → fracture nodes + violates edges

- Each fracture row → one `fracture` node (`f-1..f-8`); `attributes.type` = the
  fracture type; `attributes.summary` = the description.
- If the fracture contests an invariant or authority, emit a `violates` edge
  `fracture → invariant` (or `fracture → organ`).
- The fracture is also referenced from the affected organ's/edge's `fractures[]`.

### 2.5 Deferred slices → deferred_slice nodes + deferred_to edges

Each excluded/deferred slice → `deferred_slice` node + `deferred_to` edge
`organ → deferred_slice`.

---

## 3. Edge emission rules

### 3.1 Relationship register (§3) → constitutional edges

Each register row / relationship card → **one** edge:

- `constitutional: true`; `id` = register id lowercased (`e3`).
- Edge `type` chosen from the exchange verb: consumer-pull → `consumes`
  (`to`-organ → `from`-organ producer); producer-push via outbox/event →
  `propagates`/`emits`; derived read model → `derives`; render → `renders`;
  settlement → `settles`. **Default for a plain cross-context data dependency:
  `consumes`, directed consumer → producer.**
- Populate the **required** `regulation` block: `status` (from Pass 4 topology),
  `authority_owner` (set `contested: true` + `authority_owner: "contested"` when
  the card marks a dispute), `exchanged_meaning`, and `recovery_owner`
  (**`null` when UNASSIGNED** — this is what `find_edges_without_recovery_owner()`
  keys on).
- `fractures[]` from the card's `known_fractures`.

### 3.2 Structural edges (from §2.2 explosion) are non-constitutional

`authors`, `preserves`, `consumes`(intra-derivation), `depends_on`,
`deferred_to`, `violates` emitted above carry `constitutional: false` and **no**
regulation block. `validate_graph.py` (Phase 2) only requires the regulation
block when `constitutional: true`.

---

## 4. Deviations from `ORG-GRAPH-DIRECTION-ALIGNMENT-001` (explicit)

| ID | Deviation | Rationale |
|---|---|---|
| **D-1** | The directive §4.2 lists `relationship` as a node type; v0 models relationships as **edges**, not nodes. | Edges with a `regulation` block round-trip the relationship cards losslessly and answer §4.3 directly. Reifying relationships as nodes adds a hop with no v0 benefit. Revisit if a relationship must itself be a subject of another relationship. |
| **D-2** | `forbidden_authority`, `regulated_variables`, scoping, temporal lists are node **attributes**, not edges. | Staying within the frozen edge taxonomy; these are prohibitions/scoping, not connections. |
| **D-3** | Evidence = repo path (+ anchor), never a RAG doc id; §7 RAG layer is **deleted**. | Ratified v0 posture (evidence = repo paths + grep). |
| **D-4** | Overlays (`canon_register`, `code_overlay`) are non-authoritative federation refs. | Map-federation rule: organism graph is the super-map; canon register = maturity overlay; GitNexus = code overlay, never authority. |
| **D-5** | Suborgan id joins parent+name with a **single** hyphen (`table-context-service-tia`), not `.`→`--`. | Phase-2 carried finding, reconciled in Phase 3: `--` produces a double hyphen the frozen node-id regex `^[a-z0-9]+(-[a-z0-9]+)*$` rejects. The YAML conformed to single-hyphen and validates GREEN; the rule now matches the schema rather than re-freezing/bumping it. Structural **edge** ids keep `-->` (looser edge-id pattern). |

These deviations are recorded so a reviewer can see they are intentional, not drift.

---

## 5. Round-trip demonstration — the §12 Loyalty card (Phase 1 gate)

The Phase 1 gate requires the schema to **round-trip the worked Loyalty example
without loss**. Below, the constitution's `LoyaltyService` card is projected to
graph fragments. Every source field lands somewhere; nothing is invented.

```yaml
# ---- nodes ----
- id: loyalty-service
  type: organ
  label: LoyaltyService
  srm_identity: Reward Context
  status: fractured                       # from current_status "implemented_but_constitutionally_fractured"
  confidence: explicit
  evidence:
    - { source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L449-491" }
  provenance: { asserted_at: 2026-07-07, valid_from: 2026-07-07, valid_to: null, superseded_by: null }
  zachman:
    why:
      existential_question: "What is this gameplay worth in rewards, and what promo instruments were issued?"
      constitutional_function: "transform eligible play into immutable reward movement; govern spendability; sole reward SoT"
    what:
      authored_meanings: [loyalty movement, accrual settlement, redemption, promo issuance, valuation policy, liability snapshot]
      accepted_facts: [rated-play telemetry, visit_kind, casino policy]
      preserved_memory: [loyalty_ledger, player_loyalty, loyalty_liability_snapshot]
    how:
      transformations: ["gameplay basis → theo-derived points", "points → reward entitlement"]
      failure_detection: incomplete
      recovery_actions: incomplete
    who:
      upstream_organs: [RatingSlipService, VisitService, CasinoService]
      downstream_organs: [Player360DashboardService, PlayerTimelineService, Delivery, Measurement Layer]
  attributes:
    regulated_variables: [duplicate accrual, spendable points, settlement integrity, one active valuation policy per casino]
    forbidden_authority: [gameplay telemetry, visit lifecycle, financial ledger fact]   # D-2: attribute, not edge
    prohibited_writers: [recognition-service direct ledger mutation]
    temporal_postures: [live estimate, settled movement, current position]
    settlement_boundaries: [base accrual settlement, redemption settlement]
  fractures: [f-1, f-2]

# authored_meaning nodes (deduped by canonical slug) + authors edges
- { id: meaning-loyalty-movement, type: authored_meaning, label: "loyalty movement", confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L455" }],
    provenance: { asserted_at: 2026-07-07 } }
- { id: meaning-accrual-settlement, type: authored_meaning, label: "accrual settlement", confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L482-488" }],
    provenance: { asserted_at: 2026-07-07 } }

# memory_store nodes
- { id: store-loyalty-ledger, type: memory_store, label: loyalty_ledger, confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L463-467" }],
    provenance: { asserted_at: 2026-07-07 } }

# regulatory_mechanism nodes
- { id: mech-loyalty-idempotency-key, type: regulatory_mechanism, label: "idempotency_key (partial unique)", confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L465" }],
    provenance: { asserted_at: 2026-07-07 } }

# fracture nodes
- { id: f-1, type: fracture, label: "RS→Loyalty accrual authority/settlement split-brain",
    attributes: { type: "authority ambiguity + missing regulation" }, confidence: explicit,
    evidence: [{ source_type: drift_diagnosis, path: docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md, anchor: "§5" }],
    provenance: { asserted_at: 2026-07-07 } }

# deferred_slice nodes (from the ratified v0 Steward scope exclusions)
- { id: deferred-issuance, type: deferred_slice, label: "promo issuance", confidence: explicit,
    evidence: [{ source_type: fib, path: docs/00-vision/agentic-loop/agentic-harness/FIB-constitutional-graph-steward.md, anchor: "§v0-scope" }],
    provenance: { asserted_at: 2026-07-07 } }

# ---- edges ----
# structural (constitutional:false, no regulation block)
- { id: "loyalty-service--authors-->meaning-loyalty-movement", type: authors, from: loyalty-service, to: meaning-loyalty-movement,
    constitutional: false, confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L455" }],
    provenance: { asserted_at: 2026-07-07 } }
- { id: "loyalty-service--preserves-->store-loyalty-ledger", type: preserves, from: loyalty-service, to: store-loyalty-ledger,
    constitutional: false, confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L451" }],
    provenance: { asserted_at: 2026-07-07 } }
- { id: "mech-loyalty-idempotency-key--regulates-->e3", type: regulates, from: mech-loyalty-idempotency-key, to: e3,
    constitutional: false, confidence: explicit,
    evidence: [{ source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L465" }],
    provenance: { asserted_at: 2026-07-07 } }
- { id: "loyalty-service--deferred_to-->deferred-issuance", type: deferred_to, from: loyalty-service, to: deferred-issuance,
    constitutional: false, confidence: explicit,
    evidence: [{ source_type: fib, path: docs/00-vision/agentic-loop/agentic-harness/FIB-constitutional-graph-steward.md, anchor: "§v0-scope" }],
    provenance: { asserted_at: 2026-07-07 } }
- { id: "f-1--violates-->inv-01", type: violates, from: f-1, to: inv-01, constitutional: false, confidence: explicit,
    evidence: [{ source_type: drift_diagnosis, path: docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md, anchor: "§5" }],
    provenance: { asserted_at: 2026-07-07 } }

# constitutional relationship edge E3 (RS → Loyalty), directed consumer → producer
- id: e3
  type: consumes
  from: loyalty-service
  to: rating-slip-service
  label: "RatingSlip → Loyalty accrual"
  constitutional: true
  confidence: explicit
  evidence:
    - { source_type: srm, path: docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md, anchor: "L432-455" }
    - { source_type: drift_diagnosis, path: docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md, anchor: "§5" }
  provenance: { asserted_at: 2026-07-07, valid_from: 2026-07-07, valid_to: null, superseded_by: null }
  regulation:
    status: absent                       # weakest regulated seam (Pass 4)
    authority_owner: contested
    contested: true
    exchanged_meaning: "rated-play telemetry (basis for theo-derived points)"
    recovery_owner: null                 # UNASSIGNED → findable by find_edges_without_recovery_owner()
    transport: "rating_slip_id FK + telemetry DTO; rpc at close"
    idempotency: "loyalty_ledger.idempotency_key (partial unique)"
    failure_detection: incomplete
    recovery_mechanism: incomplete
    temporal_posture: "live estimate → settled movement"
    ordering: "accrual after close settlement"
    completion_condition: "ledger movement written idempotently (failure-visibility unproven)"
  fractures: [f-1, f-2]
```

### 5.1 Loss check (field-by-field)

| §12 card field | Landed as | Lossless? |
|---|---|---|
| name / srm_identity / current_status | organ node id / srm_identity / status | ✅ |
| why.* / how.* / who.* | `zachman` block | ✅ |
| authored_meanings | meaning nodes + `authors` edges | ✅ |
| preserved_memory | store nodes + `preserves` edges | ✅ |
| accepted_facts | `consumes` edge E3 (+ others) | ✅ |
| regulated_variables / forbidden_authority / prohibited_writers | node `attributes` (D-2) | ✅ |
| regulatory_mechanisms (idempotency key, append-only) | `regulatory_mechanism` node + `regulates` edge | ✅ |
| failure_detection / recovery_actions = incomplete | `zachman.how` + E3 regulation block (`incomplete`, recovery_owner null) | ✅ (finding preserved, not smoothed) |
| settlement_boundaries / temporal_postures | node `attributes` | ✅ |
| known_fractures | node `fractures[]` + fracture nodes + `violates` edge | ✅ |
| evidence | `evidence[]` on every node/edge | ✅ |

No field is dropped; no field is invented. The "incomplete" regulatory findings
survive as explicit `absent`/`null`/`incomplete` values (they are queryable, not
cosmetically resolved).

---

## 6. Determinism & reversibility guarantees

1. **Deterministic:** every id is a pure function of the card's text via §1;
   re-running the mapper on the same ratified markdown yields byte-identical
   node/edge sets (modulo YAML key order, which the mapper emits in a fixed order).
2. **Reversible enough:** the `zachman` block + `attributes` retain the card's
   prose, so a human can read a node and reconstruct the organ card without the
   markdown. The graph is a projection, not a lossy summary.
3. **No back-filling:** the mapper emits only what a card states. A node/edge with
   no card is a validation error in Phase 2 (`no orphan authority`).
4. **Amendment path:** future changes set `valid_to` + `superseded_by` and bump
   `graph_version`; the mapper never mutates the ratified markdown.

---

## 7. Phase 1 gate self-check (`ORG-GRAPH-PHASE-LEDGER-001` §3)

| Gate criterion | Status |
|---|---|
| Node/edge taxonomies frozen (no "may include" ambiguity) | ✅ `organism.schema.json` enums frozen; deviations D-1..D-4 recorded |
| Every field carries a required/optional marker | ✅ schema `required[]` per `$def` |
| `confidence` + `evidence` defined (§6) | ✅ enum + evidence_item; RAG deleted (D-3) |
| Card→graph mapping deterministic and reviewed | ✅ §1–§3 rules; §6 guarantees |
| Schema round-trips the §12 Loyalty example without loss | ✅ §5 + §5.1 loss check |

**Handoff:** Phase 2 builds `D3LT-ORGANISM-GRAPH-v0.yaml` as a **full mirror of the
ratified constitution** (all 17 organs, the 22-edge register, the §4 regulatory
topology, and the 8-fracture overlay) via these rules + `validate_graph.py`, routed
through PRD-H → EXEC → build-pipeline. The §5 worked example above (RS→Loyalty / E3)
is the **deep validation exemplar** — the one edge judged against the on-disk loyalty
diagnosis §5 — not the artifact's scope boundary. (Scope corrected per ALIGN-001,
2026-07-07; the mapping rules §1–§3 are already whole-organism and unchanged — line
102 emits all `f-1..f-8`, §2.4 emits every register edge.)
