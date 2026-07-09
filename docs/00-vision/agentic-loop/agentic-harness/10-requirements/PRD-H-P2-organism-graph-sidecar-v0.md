# PRD-H (Phase 2) — Organism Graph Sidecar + Validator

## 1. Overview

- **Owner:** Vladimir Ivanov (harness / governance infrastructure)
- **Status:** Draft
- **Class:** Harness Tooling PRD — **phase-execution brief**, subordinate to the v0 program PRD-H. Not a product bounded context (no OwnerService / RLS / DTO). Stays inside `FIB → PRD → EXEC → build verification`.
- **Parent PRD-H (authority):** `PRD-H-constitutional-graph-steward-v0.md` — the whole-v0 requirements & acceptance authority. **This brief does not re-derive requirements; it CARVES the parent's scope to Phase 2 and pins Phase-2 acceptance.** Where this brief narrows or supersedes a parent line, it says so explicitly; on anything unstated, the parent governs.
- **Scope Authority (primary):** `D3LT-ORGANISM-CONSTITUTION-v0.md` (ratified content) + `ORG-CONSTITUTION-DRAFT-001.md` (constitution mandate) + `static-dynamic-graph-directive.md` (§4.2 static-authority / dynamic-access boundary).
- **Scope Authority (supporting only):** `FIB-constitutional-graph-steward.md` — the FIB drifted toward Steward-proof framing; it informs but does not set sidecar scope. On any conflict, the constitution + directive win.
- **Sequenced by:** `ORG-GRAPH-PHASE-LEDGER-001` Phase 2 (`current_actionable_phase`)
- **Phase inputs (done):** `organism.schema.json` + `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md` (Phase 1); `D3LT-ORGANISM-CONSTITUTION-v0.md` (Phase 0, ratified 2026-07-07).
- **Summary:** Produce the machine-readable projection of the ratified constitution — `D3LT-ORGANISM-GRAPH-v0.yaml`, **mirroring the full constitution** (all 17 organs, the 22-edge register §3.1, the regulatory topology §4, and the 8-fracture overlay §5), derived from the ratified markdown via the Phase 1 mapping rules — plus `validate_graph.py`, the local gate that makes the sidecar trustworthy. The **RS→Loyalty (E3) slice is the deep validation exemplar**, not the sidecar's boundary. **No traversal, no ruling** — those are Phases 3–4.
- **Amendment note (ALIGN-001, 2026-07-07):** This brief was revised from *RS→Loyalty-slice-only* to *full-constitution mirror* to reconcile with the parent PRD-H amendment and the full-17-organ constitution delivered in Phase 0. A slice-only sidecar would drop 6 of 8 ratified fractures and 20 of 22 edges — a projection contradicting its source. Ruling scope stays singular (P4); only the projection widened.

---

## 2. Phase 2 scope (carved from parent §4)

### 2.1 In scope

| Deliverable | Notes |
|---|---|
| `D3LT-ORGANISM-GRAPH-v0.yaml` | The sidecar. **Full-constitution mirror** — all 17 organs, the 22-edge register (E1…E22), the regulatory topology (§4), the 8-fracture overlay (F-1…F-8), plus `declared`/planned organs. Depth follows the constitution: full relationship cards for E3/E17/E19, compact entries for the rest. Derived from the ratified markdown via `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` rules §1–§3. Every node/edge evidence-cited (real repo paths), with confidence + provenance. See §4 for the RS→Loyalty deep-exemplar requirements. |
| `validate_graph.py` | Local validator. Uses the `jsonschema` library against `organism.schema.json` + the semantic checks the schema can't express (below). Nonzero exit on failure. |
| `requirements.txt` | Loose-pinned: `pyyaml`, `jsonschema`. (No `networkx` yet — that arrives with traversal in P3.) |
| `tools/organism-graph/` scaffold | Greenfield dir, sibling to `scripts/semantic/`; idioms reused from `scripts/semantic/srl_intake_lint.py`. |

### 2.2 Superseded parent lines (explicit)

- **Schema form — JSON Schema is the sole source.** Parent §4 lists a Pydantic `schema.py`. This brief supersedes that: `organism.schema.json` (frozen in Phase 1, valid Draft 2020-12) is the single schema representation. `validate_graph.py` validates against it via `jsonschema`. **No `schema.py` is created** — a second schema representation would itself be a split-brain, which this program exists to prevent.
- **Sidecar scope — full mirror (ALIGN-001, supersedes the original slice-only line).** The original brief projected "only the RS→Loyalty portion." That is reversed. Phase 0 delivered the **full 17-organ** constitution (mandated by `ORG-CONSTITUTION-DRAFT-001`), and per directive §4.2 the graph artifact **is** the machine-readable representation of *that* constitution — so the sidecar mirrors it in full. Projecting only one slice would make the machine artifact disagree with its ratified source on F-3…F-8 and E1…E22, which is the split-brain this program exists to prevent. RS→Loyalty remains the **deep validation exemplar** (§4), not the projection boundary. The parent PRD-H has been amended to match.

### 2.3 Deferred to later phases (out of scope here)

- `load_graph.py`, `queries.py` (NetworkX traversal) → **Phase 3** (`ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001`).
- `golden-questions.yaml` **runner** + `run_golden.py` → **Phase 3** (golden questions require traversal to execute; see §5.3).
- `steward_report.py` + the admission ruling → **Phase 4** (the terminal proof).
- All FIB §16 items (CI, MCP, GitNexus, Pydantic toolchain, temporal query tooling, worker-graph). Untouched.

---

## 3. Requirements

### 3.1 Functional

- **FR-1** The sidecar loads and validates from a single local command with a nonzero exit on failure: `python tools/organism-graph/validate_graph.py`.
- **FR-2** Every seed node and edge carries ≥1 evidence path, an explicit `confidence`, and a `provenance` block (per the frozen schema's fields).
- **FR-3** `validate_graph.py` enforces the checks JSON Schema cannot:
  - **referential integrity** — every `edge.from` / `edge.to` / `fractures[]` id resolves to an existing node;
  - **no orphan authority** — every node/edge traces to a card in the ratified markdown (spot-checked via evidence anchors; no node without an evidence entry);
  - **constitutional-edge completeness** — every edge with `constitutional: true` carries a full `regulation` block. `constitutional: true` is assigned by the Phase 1 mapping rules only to edges the constitution's §4 topology classifies (the load-bearing seams); circulation/register edges the constitution lists compactly without a regulatory obligation are `constitutional: false` and are exempt from the regulation-block requirement — so the mirror stays complete without fabricating regulation blocks the constitution never asserted;
  - **evidence-path existence** — every `evidence[].path` resolves to a real file on disk (the check that already caught the phantom 2026-06-26 audit);
  - **no unknown-confidence *authority*** — an edge at `confidence: unknown` or `disputed` **must exist** in the mirror if the constitution records it (the organism's honest state includes unregulated/unproven seams — e.g. E18, E7). Non-authority is **derived from `confidence`**, not stored: per the schema's `confidence` `$def` and directive §6, only `explicit` and reviewed-`inferred` may be treated as Steward authority, so `unknown`/`disputed` edges are automatically authority-ineligible. **No `authoritative` field is added** — the frozen schema sets `additionalProperties: false` on edges; inventing a flag would be a schema-doc split-brain. The confidence gate bites at authority *use* (the P4 ruling), not at existence; the validator retains the edge and does **not** reject it. (This reverses the original slice-era "reject on existence" rule, which would block the honest full mirror.)
- **FR-4** A **negative test**: a deliberately malformed edge (dangling `to`, or `constitutional: true` with no `regulation` block) is rejected with a clear message.

### 3.2 Non-Functional (inherited from parent §5.2)

- **Static-authority / dynamic-access:** the sidecar is authored (derived) by humans, never mutated by an agent.
- **Local-only:** no CI, no network, no external services.
- **Evidence-bound:** every node/edge traces to real repo paths.
- **Boundary integrity:** the sidecar boundary is the ratified constitution — no invented organ, edge, or fracture beyond what the markdown declares, and no code-archaeology. Planned organs carry `status: declared`; constitution-deferred sub-scopes stay `deferred_slice`. The RS→Loyalty *ruling* boundary is a P4 concern, not a P2 projection limit.

---

## 4. Sidecar content requirements (the load-bearing detail)

The sidecar is not "any valid graph" — it has two obligations that a schema-green artifact can silently fail. **Tier A (mirror completeness)** guarantees the projection matches its ratified source. **Tier B (deep exemplar)** guarantees the RS→Loyalty slice carries the specific structure Phases 3–4 will assert on. Both are acceptance items, not recommendations.

### Tier A — mirror completeness (the projection must equal its source)

- **SC-M1 — all organs present.** Every one of the 17 organ cards in the constitution (§2.1–2.17) is a node. Planned organs (PlayerTimeline §2.14, Player360 §2.15) carry `status: declared`, not `deferred_slice`.
- **SC-M2 — all 22 edges present.** Every edge E1…E22 in the register (§3.1) is an edge node, carrying its constitution-declared `authority_owner`, `transport`, and `status`. The three fully-carded edges (E3, E17, E19, §3.2) carry their full Zachman relationship cards; the rest carry compact register attributes.
- **SC-M3 — full regulatory topology.** The §4 topology (atomicity / durable-propagation / idempotent-receipt / replayability / failure-visibility / recovery-owner) is projected onto the edges it classifies, at the constitution's stated status vocabulary (`proven`/`impl_unproven`/`partial`/`absent`/`unknown`).
- **SC-M4 — all 8 fractures present.** F-1…F-8 (§5) are fracture nodes attached to their declared organs/edges — **including the six outside the RS→Loyalty slice** (F-3 TIA, F-4 finance outbox, F-5 promo vocabulary, F-6 analytics provenance, F-7 audit_log, F-8 exclusion). A sidecar missing any of these contradicts the constitution and fails Tier A.
- **SC-M5 — no invention.** No node, edge, or fracture exists that the constitution does not declare (directive §8: no code-archaeology in v0).

### Tier B — RS→Loyalty deep exemplar (the validation slice)

RS→Loyalty (E3) is the one edge the constitution carded deepest and the one backed by an on-disk diagnosis; it is Phase 3/4's proof target. Its projection must carry:

- **SC-1 — the contested meaning modeled as *disputed*, not clean co-authorship.** The accrual-basis / current-balance meaning the on-disk diagnosis §5 identifies (computed in two places) is an `authored_meaning` node whose competing authorship is modeled as **disputed**, using only frozen-taxonomy mechanisms: two `authors` edges each at `confidence: disputed` (authority-ineligible by derivation), and/or a `violates` edge, with the meaning node's `attributes.contested: true` and its `f-1` fracture attached. (`author_claim` is **not** an available edge type — the taxonomy is frozen; do not invent it.) It must **not** be two clean high-confidence `authors` edges that read as legitimate dual constitutional authority; the constitution itself stamps E3 authority "**CONTESTED**" (§3.1) and F-1 as "authority ambiguity" (§5), and the E3 `regulation` block carries `contested: true` / `authority_owner: contested`. Phase 3's `find_meanings_with_multiple_authors()` must still fire on it — but as a detected fracture, not accepted canon.
- **SC-2 — the unregulated / no-recovery-owner edge.** E3 carries `constitutional: true`, `regulation.status: absent`, `recovery_owner: null` (§4 topology: failure-visibility `absent`, recovery-owner `UNASSIGNED`), `authority_owner: contested`. This is what `find_unregulated_edges()` and `find_edges_without_recovery_owner()` surface in P3.
- **SC-3 — fracture cross-referencing.** The E3 fracture nodes (`f-1`, `f-2`) cross-reference the diagnosis' `L-**` codes (`L-03` multiple authors, `L-06` no recovery owner, `L-07` live-estimate vs settled) in `attributes` / evidence anchors — because the P4 proof reconciles against the diagnosis, whose golden questions speak in `L-**`.
- **SC-4 — constitution-deferred sub-scopes.** Sub-scopes the constitution explicitly defers *within* the slice (reward issuance, liability, balance projection as Loyalty sub-organs; cf. F-5 promo-as-suborgan) stay `deferred_slice` with `deferred_to` edges — recorded, not promoted to prerequisites. (Note: Player360 and PlayerTimeline are **not** here — they are first-class `declared` organs under SC-M1.)

---

## 5. Acceptance / Definition of Done (Phase 2 gate)

Mirrors `ORG-GRAPH-PHASE-LEDGER-001` §3 Phase 2 + the specifics above. The Phase 2 gate is passed — and the phase ends — when:

### 5.1 Sidecar & validation
- `validate_graph.py` exits green: schema-valid against `organism.schema.json`, referential integrity holds, every node/edge has evidence + confidence + provenance, every evidence path exists on disk, every `constitutional: true` edge (per the mapping rules) has a `regulation` block, and every `unknown`/`disputed`-confidence edge is retained but authority-ineligible by confidence-derivation (existence allowed, authority-use denied — no `authoritative` field added; frozen schema).
- The negative test (FR-4) rejects a malformed edge.

### 5.2 Content & boundary — Tier A (mirror completeness)
- Sidecar mirrors the ratified constitution: **all 17 organs** (SC-M1), **all 22 edges E1…E22** (SC-M2), the **full §4 regulatory topology** (SC-M3), and **all 8 fractures F-1…F-8 including the six outside the slice** (SC-M4). No invented nodes/edges (SC-M5).
- Planned organs (PlayerTimeline, Player360) carry `status: declared`; constitution-deferred sub-scopes carry `deferred_slice`.
- Every node/edge carries ≥1 on-disk evidence path (no orphan authority — the validator checks presence + existence, not that the anchor is a constitution card). Inventory equality with the constitution is enforced in two layers, not by a live markdown↔sidecar parse: (a) `validate_graph.py` diffs the sidecar's {organs, edges, fractures} **bidirectionally** against an independent transcription of the ratified inventory (`EXPECTED_*` constants) — missing *and* invented both fail (SC-M5); (b) `validate_graph.py --self-test` reconciles those constants against the constitution's §2/§3.1/§5 tables at amendment time, so the transcription cannot silently drift from its source.

### 5.3 Content — Tier B (RS→Loyalty deep exemplar)
- SC-1 satisfied: the contested accrual-basis meaning is modeled as **disputed / violation**, not clean dual authorship (backed by §3.1 "CONTESTED" + F-1); `find_meanings_with_multiple_authors()` fires on it as a fracture.
- SC-2 satisfied: `e3` carries `constitutional: true`, absent-regulation, null recovery-owner, contested authority-owner.
- SC-3 satisfied: E3 fractures cross-referenced to the diagnosis' `L-**` codes.
- SC-4 satisfied: constitution-deferred sub-scopes (reward-issuance / liability / balance-projection) remain `deferred_slice`.

### 5.4 Explicit phase boundary (not required here)
- **Golden questions are NOT run in Phase 2** — they require traversal (`queries.py`), which is Phase 3. Phase 2 only guarantees the sidecar *contains the material* the golden questions will later assert on (SC-1/SC-2). Phase 2 does **not** produce `queries.py`, `load_graph.py`, `steward_report.py`, or any ruling.

---

## 6. Dependencies & Risks

### 6.1 Dependencies
- **Phase 1 (done):** `organism.schema.json` (contract), `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md` (derivation rules).
- **Phase 0 (done):** `D3LT-ORGANISM-CONSTITUTION-v0.md` (ratified source).
- **Proof-adjacent evidence corpus** (read-only): `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (§5, L-01..L-15); SRM (RatingSlip §L376, Loyalty §L449); `supabase/migrations/*adr024_loyalty_rpcs.sql`; `services/loyalty/crud.ts`.
- **Toolchain:** Python + PyYAML + jsonschema, precedented by `scripts/*.py`.

### 6.2 Risks & held items
- **Provenance field names — RESOLVED (ALIGN-001, 2026-07-07).** The FIB §7.1 / parent-draft names (`ratified_by / valid_from / superseded_by / invalidated_by`) are **superseded** by the frozen schema's `asserted_at / valid_from / valid_to / superseded_by`. Rationale: `organism.schema.json` is the frozen contract `validate_graph.py` enforces mechanically, and the FIB is supporting-only (does not set structure). **No schema bump.** Phase 2 authors the sidecar directly against the frozen field names. This item is no longer held.
- **Mirror over-reach (invention).** Under the full mirror the risk inverts: not "adding 360" (it is now a legitimate `declared` organ) but *inventing* organs/edges/fractures the constitution never ratified, or back-filling them via code-archaeology. *Mitigation:* SC-M5 + boundary-integrity NFR + the **bidirectional** Tier-A diff in `validate_graph.py` (sidecar {organs, edges, fractures} must equal the ratified inventory, no more *and* no less — the invention direction is enforced, not just the omission direction), backed by the `--self-test` drift detector that keeps the `EXPECTED_*` transcription reconciled to the constitution.
- **Silent-green sidecar (two failure modes).** (a) A structurally valid sidecar that omits Tier-B SC-1/SC-2 passes yet dooms Phase 3's exemplar proof. (b) A sidecar that omits Tier-A fractures F-3…F-8 or edges E1…E22 passes schema yet silently contradicts the constitution and blinds the future Steward to 6 of 8 known fractures. *Mitigation:* Tier A (SC-M1…M5) and Tier B (SC-1…SC-4) are both explicit acceptance items (§5.2/§5.3), plus the empty-diff completeness check.
- **Proof-baseline (inherited, binding):** the on-disk diagnosis §5 is the proof source; the "2026-06-26 audit" does not exist and must not be referenced by the EXEC.

---

## 7. Related Documents & Handoff

- **Parent authority:** `PRD-H-constitutional-graph-steward-v0.md` (amended by ALIGN-001)
- **Scope authority (primary):** `D3LT-ORGANISM-CONSTITUTION-v0.md` + `ORG-CONSTITUTION-DRAFT-001.md` + `static-dynamic-graph-directive.md`
- **Scope authority (supporting only):** `FIB-constitutional-graph-steward.md` — informs, does not bound sidecar scope; constitution + directive win on conflict.
- **Phase inputs:** `organism.schema.json`, `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md`, `D3LT-ORGANISM-CONSTITUTION-v0.md`
- **Ledger:** `ORG-GRAPH-PHASE-LEDGER-001` (Phase 2)
- **Next phase seed:** `ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001.md`
- **Next step:** build-pipeline generates the Phase-2 EXEC from this brief (against the parent PRD-H) → build stops at the Phase 2 gate (§5). Phase 3 (traversal) is a separate brief after this gate passes.
```
