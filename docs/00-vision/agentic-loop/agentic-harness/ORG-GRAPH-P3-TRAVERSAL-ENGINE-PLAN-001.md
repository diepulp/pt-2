# Phase 3 Traversal Engine — Planning Note

**Note ID:** `ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001`
**Status:** EXECUTED 2026-07-07 — built directly against this plan (option 2); Phase 3 gate passed. See `ORG-GRAPH-PHASE-LEDGER-001` Phase 3. Deliverables: `load_graph.py`, `queries.py` (12 traversals), `golden_questions.yaml` (11 Qs), `run_golden.py` (11/11 GREEN, read-only proven).
**Produced under:** `ORG-GRAPH-PHASE-LEDGER-001` Phase 3
**Consumes:** `D3LT-ORGANISM-GRAPH-v0.yaml` (Phase 2), `organism.schema.json` + `validate_graph.py` (Phase 1/2)
**Feeds:** the Phase 4 Steward ruling (`ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.4, FIB §12)

> **Role of this note.** A design seed for the Phase 3 build so it can later be
> turned into a PRD-H → EXEC → build-pipeline unit. It is **not** build
> authority and does not open any `FIB §16` item. Phase 3 begins only after the
> Phase 2 gate passes.

---

## 1. What Phase 3 is

The **dynamic-access** layer over the **static-authority** sidecar. It loads the
ratified YAML graph and exposes read-only traversal so the Steward can answer
organism-level questions that prose search cannot. It must stay read-only
(`ORG-GRAPH-DIRECTION-ALIGNMENT-001` §12) and answer at least the 8 canned
queries required by §4.3 / §11.

**Scope (ALIGN-001): the FULL mirror.** Phase 2 delivered the whole-organism
sidecar (17 organs, 22 register edges, §4 regulatory topology, 8 fractures), so
Phase 3 queries traverse the **entire organism**, not a 2-node slice. This is a
material upgrade to the plan: organism-level finders now return real,
cross-context results — `find_edges_without_recovery_owner()` surfaces six seams
(e3, e7, e10, e13, e17, e18), `get_known_fractures` spans f-1…f-8. The
**RatingSlip → Loyalty (e3) edge is the golden-question and Phase-4 ruling
target** — the deep exemplar the eval asserts on — but it is no longer the limit
of what the engine can traverse.

---

## 2. Architecture

```
tools/organism-graph/
  requirements.txt        # pyyaml, jsonschema, networkx  (pydantic optional)
  load_graph.py           # YAML → validate → NetworkX MultiDiGraph (read-only)
  queries.py              # pure functions over the loaded graph; return result + traversal_evidence
  golden_questions.yaml    # canned queries + expected includes/excludes (the v0 eval)
  run_golden.py           # local runner: asserts queries.py against golden_questions.yaml
  (validate_graph.py)     # from Phase 2, reused by load_graph
```

### 2.1 Graph structure — NetworkX `MultiDiGraph`

Chosen because the constitution is:

- **directed** — `authors`, `consumes`, `propagates`, `deferred_to`, `violates` have direction;
- **multi-edge** — the taxonomy permits several edge types between the same two
  nodes (a `consumes` register edge alongside a structural `authors`/`regulates`
  edge; and many edges share the `d3lt` organism endpoint — e1/e13/e18/e19/e20/e22).
  MultiDiGraph keeps them distinct rather than collapsing; it is also future-proof
  for Phase-3+ `depends_on`/`authors` explosion the v0 sidecar does not yet emit;
- **attributed** — nodes carry the Zachman block; edges carry the `regulation` block.

No database, no server — matches "static in authority, dynamic in access."
Neo4j, MCP server, and any runtime are `FIB §16`-deferred.

### 2.2 Load path

`load_graph()` → run `validate_graph.py` first (**fail closed** if invalid) →
build the MultiDiGraph with all node/edge attributes attached. Loading is pure
and idempotent. There are **no mutation functions** in the module; read-only is
enforced by (a) absence of writers and (b) a guard test asserting the graph
object is unchanged after a full query sweep.

---

## 3. Query catalog (§4.3 → traversals)

Every query returns a structured result **and** `traversal_evidence` (path
strings). Per FIB §12 the path *is* the justification, and Phase 4's ruling
consumes these paths verbatim.

Expected results below are the **actual** returns computed against the built
`D3LT-ORGANISM-GRAPH-v0.yaml` (real node/edge ids — not illustrative).

| Query | Traversal | Full-mirror expected (from built sidecar) |
|---|---|---|
| `get_organ(name)` | node lookup by id/label | any of the 17 organs, e.g. `loyalty-service` (status `fractured`) |
| `get_authored_meaning(term)` | node + inbound `authors` | `meaning-accrual-basis` → authored by `rating-slip-service` **and** `loyalty-service` |
| `get_relationship(from,to)` | edge(s) between two organs | `get_relationship(loyalty-service, rating-slip-service)` → `e3` + regulation block |
| `get_downstream_consumers(x)` | organ ← `consumes` ← organ | consumers of `rating-slip-service` = `loyalty-service` (e3), `player-financial-service` (e6), `table-context-service` (e8) |
| `get_surfaces_rendering(meaning)` | surface `renders` → meaning | **empty in v0** — no `surface` nodes projected (known limitation, see §7) |
| `get_known_fractures(x)` | node/edge `fractures[]` → fracture nodes | `loyalty-service` → `f-1, f-2`; organism-wide set = `f-1..f-8` |
| `get_regulatory_status(rel)` | edge `regulation.status` | `e3` → `absent`; `e19` → `proven`; `e7/e9/e10/e13/e16/e17` → `partial` |
| `get_invariants(x)` | organ→invariant / fracture→`violates`→invariant | `e3` fractures → `inv-01`, `inv-09` (via f-1 `violates`) |
| `get_deferred_slices(x)` | outbound `deferred_to` | `loyalty-service` → `deferred-issuance, deferred-liability, deferred-balance-projection` (NOT Player360/Timeline — those are `declared` organs) |
| `find_unregulated_edges()` | constitutional edges, status ∈ {absent, unknown} | **`[e3]`** |
| `find_edges_without_recovery_owner()` | constitutional edges, `recovery_owner == null` | **`[e3, e7, e10, e13, e17, e18]`** (six seams — organism-wide, not just e3) |
| `find_meanings_with_multiple_authors()` | authored_meaning w/ >1 inbound `authors` | **`[meaning-accrual-basis]`** — the split-brain detector |

### 3.1 The load-bearing detector

`find_meanings_with_multiple_authors()` is the point of the prototype — and the
Phase 2 sidecar **already delivers what it needs to fire**. The contested meaning
`meaning-accrual-basis` (the accrual-basis / current-balance value shown computed
in two places by `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md
§5`) is present with **two inbound `authors` edges** (`rating-slip-service` and
`loyalty-service`), each at `confidence: disputed`. Critical subtlety Phase 3 must
honor: the detector reports this as a **fracture, not legitimate co-authorship** —
the meaning carries `attributes.contested: true` and the authors edges are
`disputed`, so `queries.py` must surface it as a split-brain finding, never as two
valid owners. (This was verified in Phase 2 by the Tier-B SC-1 check.)

---

## 4. Golden-question eval (in v0 scope, local only)

`FIB §11` puts this in v0 scope; `FIB §13` makes it a success criterion. Runs
**locally**, not in CI (CI enforcement is `FIB §16`-deferred).

```yaml
# golden_questions.yaml — real ids from the built D3LT-ORGANISM-GRAPH-v0.yaml
- query: find_meanings_with_multiple_authors
  must_include: [meaning-accrual-basis]        # the split-brain detector fires
  must_exclude: []                             # no OTHER meaning is dual-authored
- query: find_edges_without_recovery_owner
  must_include: [e3, e7, e10, e13, e17, e18]   # organism-wide, not just e3
  must_exclude: [e1, e9, e16, e19]             # these DO have owners
- query: find_unregulated_edges
  must_include: [e3]
  must_exclude: [e19]                          # e19 (Staff/Auth) is proven
- query: get_regulatory_status
  arg: e3
  expect: absent
- query: get_deferred_slices
  arg: loyalty-service
  must_include: [deferred-issuance, deferred-liability, deferred-balance-projection]
  must_exclude: [player360-dashboard-service, player-timeline-service]  # declared organs, NOT deferred
- query: get_known_fractures
  arg: loyalty-service
  must_include: [f-1, f-2]
  must_exclude: [f-4, f-7]                      # belong to Finance / Casino, not Loyalty
```

The `must_exclude` clauses are load-bearing: on the full mirror, "green" must mean
the finder returned the right cross-context set **and** excluded the seams that are
correctly owned/regulated — otherwise an over-broad finder passes by accident.

`run_golden.py` executes each entry against `queries.py` and asserts. This is the
objective bridge to Phase 4: if the golden questions pass, the traversal engine
demonstrably supports the ruling.

---

## 5. Interface contract for Phase 4 (design in now)

The Steward (Phase 4) is **not** another graph engine — it is a consumer that
calls `queries.py` and assembles the `steward_ruling` YAML (`FIB §12`). Therefore:

- `queries.py` return types must be **machine-consumable** (dataclasses/dicts with
  `result` + `traversal_evidence`), not just printed reports;
- ruling-field → query mapping to honor now:
  - `affected_organs` ← `get_organ` / relationship endpoints
  - `authored_meanings` ← `get_authored_meaning`
  - `affected_relationships` ← `get_relationship`
  - `unregulated_obligations` ← `find_unregulated_edges` + `find_edges_without_recovery_owner`
  - `explicit_exclusions` ← `get_deferred_slices`
  - `traversal_evidence` ← the `traversal_evidence` returned by each query above
  - `graph_version` ← top-level `graph_version` of the loaded sidecar

Designing return shapes for this consumption now avoids a Phase 4 rewrite.

---

## 6. Read-only & determinism guarantees

1. **Read-only:** no mutation functions; `load_graph` is idempotent; a guard test
   asserts no graph change after a full query sweep. Outputs are YAML/markdown
   reports only (`§4.3`).
2. **Deterministic:** query outputs are sorted with stable ordering so
   golden-question comparison is stable across runs.
3. **Fail closed:** `load_graph` refuses to build if `validate_graph.py` fails.

---

## 7. Risks specific to this layer

| Risk | Mitigation |
|---|---|
| **Over-broad finders pass by accident.** On the full mirror the finders return multi-element sets; a buggy finder that returns *everything* would still "include" the expected ids. | Golden questions assert *both* `must_include` and `must_exclude` (§4). "Green" must mean the right set was found AND correctly-owned seams excluded. |
| **`get_surfaces_rendering` returns empty in v0.** The constitution/sidecar did not project `surface` nodes (organ cards describe surfaces in prose, not as nodes). | Accept as a **known v0 limitation**: the query is implemented and returns `[]` correctly; no golden question asserts a surface. Surface-node projection is a Phase-3+/constitution-amendment item, not a Phase-3 blocker. Record it, don't fake it. |
| **Carried Phase-2 finding — suborgan id rule.** Mapping-note §1 says suborgan ids use `--`; the frozen schema node-id regex forbids `--`. Phase 2 conformed to single-hyphen (`table-context-service-tia`). | Phase 3 reconciles the source: either fix mapping-note §1 to single-hyphen, or bump the schema node-id pattern + `graph_version`. Do **not** let `queries.py` hard-code the `--` form. |
| **Read-only drift.** A convenience "annotate the graph" helper would violate §12. | Module discipline (no writers) + guard test asserting the graph is unchanged after a full query sweep. |
| **Python in a TS repo.** | Isolated under `tools/organism-graph/` with its own `requirements.txt`; no coupling to the app build. |
| **Query correctness unverifiable by eye.** | The golden-question file *is* the correctness proof; it is a Phase 3 acceptance criterion. |

---

## 8. Dependencies & routing

- **Stack** (per `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §10): YAML source, JSON
  Schema/Pydantic validation, NetworkX traversal, read-only mode, YAML/markdown
  output.
- **Prerequisite:** Phase 2 gate passed (valid sidecar + `validate_graph.py`).
- **Routing:** separate PRD-H → EXEC → build-pipeline unit after Phase 2.
- **Acceptance criterion:** `run_golden.py` passes against the Phase 2 sidecar.

---

## 9. Phase 3 completion gate (mirrors `ORG-GRAPH-PHASE-LEDGER-001` §3 Phase 3)

- Python loads the ratified YAML sidecar;
- ≥ 8 canned queries return correct results (verified by golden questions);
- the layer performs **no** writes to the ratified graph (read-only proven);
- outputs are YAML/markdown reports only;
- return shapes are machine-consumable for the Phase 4 ruling (§5 contract met).

> **Not in Phase 3:** the Steward ruling itself, `steward_report.py`, Neo4j, MCP
> server, CI gates, visualization, worker-graph generation — all Phase 4 or
> `FIB §16`.
