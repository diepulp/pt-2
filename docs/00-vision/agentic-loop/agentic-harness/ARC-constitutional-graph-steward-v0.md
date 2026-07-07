# Implementation Arc — Constitutional Graph Steward (v0)

**Status:** Draft — pending harness PRD (`PRD-H Constitutional Graph Steward v0`)
**Artifact type:** Implementation arc / execution sequencing (implementation-sequence reference; **not** build authority)
**Scope Authority:** `FIB-H Constitutional Graph Steward` (`FIB-constitutional-graph-steward.md`)
**Requirements & acceptance authority:** `PRD-H Constitutional Graph Steward v0` (`PRD-H-constitutional-graph-steward-v0.md`)
**Related:** `ORG-CONSTITUTION-DRAFT-001.md`, `static-dynamic-graph-directive.md` (background rationale only), `RESEARCH-graph-harness-industry-alignment.md`
**Runs outside:** the *product* bounded-context feature-pipeline (the Steward owns no table, RLS, or DTO, so the OwnerService/RLS/DTO gates do not fit). **Remains inside:** `FIB → PRD → EXEC → build verification`. It borrows the product pipeline's scaffold + phase-gate concepts only; it does not bypass the requirement that durable repo tooling earn a PRD before build execution.

> **ID-namespace note (2026-07-07).** The inline id examples below (`organ:loyalty`,
> `rel:rating-slip.accrual->loyalty`, `meaning:current_balance`, …) predate the frozen
> mapping and are **not** the built namespace. The single authority is
> `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1 (`loyalty-service`, `e3`, `meaning-accrual-basis`;
> `current_balance`/`accrual_basis` consolidated into one meaning). This ARC is not build
> authority, so its slugs are illustrative only — do not re-seed them into build artifacts.

> **Role in the pipeline.** This ARC is an *implementation-sequence reference*, not build authority. Requirements and acceptance criteria are owned by the PRD; the file-level build plan is owned by the EXEC the build pipeline generates from that PRD. The concrete files, commands, Python modules, graph contents, and gates below (Phases S–2) are sequencing material — they inform the PRD's implementation-constraints / acceptance sections and the generated EXEC, and are not themselves the approved plan of record.

---

## Context

**Why this work exists.** The agentic harness has accumulated governance value (SRM, feature pipeline, ADRs, exemplar discipline, split-brain diagnoses) yet still repeatedly drifts: a feature request gets locally contained, a hidden cross-context fracture forms, an over-scoped remediation follows, a new split-brain appears. The FIB diagnoses the root cause as the harness lacking a *persistent organism-level model* of the application. The **Constitutional Graph Steward** is a meta-skill that, before any implementation worker is delegated, interprets a feature request as a proposed mutation to an organism graph and issues an **admission ruling** (admit / admit-with-containment / requires-investigation / requires-decision / defer).

**What v0 must prove — and nothing more.** Per FIB §11/§13, v0 succeeds if, given the request *"stabilize loyalty accrual,"* the Steward can correctly rule: *"this is not a UI feature; it touches a cross-context settlement obligation; admit only the accrual exemplar; exclude Player 360, reward issuance, liability, and balance projection."* The FIB is emphatic (§17) that the **#1 risk is platform bootstrap drift** — building CI gates, an MCP server, drift detection, and skill wiring *before* one ruling is proven. Everything with its own build surface is parked behind the §16 expansion gate, which opens only on a proven ruling.

**Why the feature-pipeline does not fit (and what we borrow instead).** The feature-pipeline (`.claude/skills/feature-pipeline/`) is a design-time SDLC for a *product bounded context* that owns tables, RLS, and DTOs: its Phase 0 gate demands an ownership sentence — *"this feature belongs to {OwnerService} and may only touch {Writes}"* — then RFC → SEC → ADR → PRD → `/build`. The Steward owns **no table, no RLS, no service**; it is harness tooling (Python under `tools/`, sibling to `scripts/semantic/srl_intake_lint.py`). That Phase 0 ownership sentence is unwritable here, so the *product* feature-pipeline can't run. That does **not** exempt the work from governance: durable repo tooling still passes through `FIB → PRD → EXEC → build verification`, which is why this arc sits behind `PRD-H Constitutional Graph Steward v0`. Two of the product pipeline's concepts are additionally worth borrowing to sequence the implementation soundly:

1. **The scaffold** (`docs/01-scaffolds/TEMPLATE.md`) — a disposable, timeboxed intent/constraints/**5+ non-goals**/options/thin-DoD doc that cites its Scope Authority. We use it once, up front, to pin the v0 boundary.
2. **Phase-gate discipline** — exactly one gate per phase, each with an explicit pass criterion and one shippable artifact, state advancing only on gate pass. We apply this to *implementation* phases (schema → queries → ruling), not design phases.

**Ratified decisions.**
- **Proof baseline:** the FIB's named "2026-06-26 loyalty-accrual authority audit" is **not materialized in this worktree**. The terminal proof compares the ruling against the on-disk **`docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md`** (2026-06-21, findings L-01..L-15, disposition §5) plus the B5894ED8 ledger investigation. Treat the FIB's audit reference as misattributed. **This proof-source substitution is folded into `PRD-H` §Acceptance as a binding correction** so the generated EXEC does not chase the missing audit artifact.
- **Arc boundary:** **strict FIB v0** — stop at the first proven ruling. CI gate, `/organism` skill, MCP server remain a sequenced-but-unauthorized §16 backlog.
- **Toolchain:** **Python + PyYAML + Pydantic + NetworkX + pytest**, in `tools/organism-graph/` (ratified per RESEARCH R6; precedented by `scripts/*.py`, `lib/context` Pydantic, existing pytest suites).

---

## The Arc

Five phases. Phase S is the borrowed scaffold; Phases 0–2 are the FIB v0 (RESEARCH §4 P0–P2). The arc **stops** at the Phase 2 terminal gate. P3 (CI) and P4 (skill wiring) are explicitly out of this arc.

### Phase S — Scaffold (borrowed intake)
**Artifact:** `docs/00-constitution/STEWARD-V0-SCAFFOLD.md`
Adapt `docs/01-scaffolds/TEMPLATE.md`. Populate:
- **Intent:** prove one Steward ruling on Rating Slip → Loyalty accrual (FIB §11 proof statement, verbatim).
- **Constraints:** static-authority / dynamic-access (graph is queried, never mutated by an agent); evidence = repo paths (no RAG); guardrails from FIB §7.1/§12.
- **Non-goals (5+, lifted from FIB §11 out-of-scope):** no Neo4j/graph DB; no RAG/embeddings; no CI gate; no MCP server; no GitNexus wiring; no canon-register re-keying; no LinkML; no temporal query tooling; no worker-graph generation; no autonomous graph mutation.
- **Options (already decided, recorded with exit ramps):** toolchain (Python/NetworkX, TS alternative considered+declined per R6); proof baseline (split-brain diagnosis); location (`tools/organism-graph/`).
- **Scope Authority:** `FIB-H Constitutional Graph Steward`.
- **Thin DoD:** the Phase 2 terminal gate below.

**Gate S:** scaffold cites FIB scope authority, lists ≥5 non-goals consistent with FIB exclusions, and defines the terminal proof. (Human review; 30–60 min, disposable.)

### Phase 0 — Schema + seed slice
**Artifacts:**
- `tools/organism-graph/schema.py` — Pydantic models for the node/edge ontology (FIB §7), with **guardrail fields**: `id` (stable slug, e.g. `organ:loyalty`, `rel:rating-slip.accrual->loyalty`), `confidence` (explicit|inferred|disputed|unknown), `evidence` (list of repo paths with anchors), temporal fields (`ratified_by`, `valid_from`, `superseded_by`, `invalidated_by`), optional `implementation_anchors` and `ddd_pattern`. Model style follows `lib/context/models.py`.
- `docs/00-constitution/organism.schema.json` — JSON Schema (hand-written or generated from Pydantic).
- `docs/00-constitution/D3LT-ORGANISM-CONSTITUTION-v0.md` — human map: **only the RS and Loyalty organ cards** (six-interrogative form from ORG-CONSTITUTION-DRAFT-001 §4), readable in one sitting.
- `docs/00-constitution/D3LT-ORGANISM-GRAPH-v0.yaml` — machine sidecar seeded **only** with the RS→Loyalty slice:
  - **organs:** `organ:rating-slip`, `organ:loyalty`
  - **meanings:** `meaning:loyalty_accrual_basis` (theo-derived), `meaning:settled_movement`, `meaning:current_balance`
  - **memory:** `memory:loyalty_ledger`; **regulation:** idempotency (`ux_loyalty_ledger_base_accrual`), append-only RLS
  - **surfaces:** `surface:session_reward_estimate` (live), `surface:shift_report_liability` (settled)
  - **invariants:** *settled facts not recomputed from mutable live inputs*; *one authored meaning, one owner*
  - **fractures:** L-01/L-02 (valuation re-price), L-03/L-04 (balance cache split-brain), L-06 (fire-and-forget outbox, no recovery owner), L-07 (theo avg_bet snapshot dead)
  - **deferred_slice:** `player-360`, `reward-issuance`, `liability`, `outbox-consumer`
  - **edges:** `rating-slip -emits-> settled_movement`, `settled_movement -consumed_by-> loyalty`, `loyalty -authors-> loyalty_accrual_basis`, `loyalty -preserves-> loyalty_ledger`, fracture `violates`/`depends_on` edges.
  - Every node/edge carries `evidence:` citing real paths: SRM lines 376/449; diagnosis L-01..L-15 anchors; `supabase/migrations/20251229154020_adr024_loyalty_rpcs.sql:40` (accrue_on_close); `services/loyalty/crud.ts:212,532`.

**Gate 0:** `validate_graph.py` (schema + referential integrity) passes on the seed; every node/edge has ≥1 evidence path, a confidence, and temporal fields.

### Phase 1 — Queries + validation + golden set
**Artifacts:**
- `tools/organism-graph/load_graph.py` — YAML → NetworkX `MultiDiGraph`.
- `tools/organism-graph/queries.py` — the ~12 canned traversals (directive §4.3) as an argparse CLI with `--format yaml|json`, modeled on `scripts/semantic/srl_intake_lint.py` (nonzero exit on failure). Includes `get_downstream_consumers`, `find_meanings_with_multiple_authors`, `find_edges_without_recovery_owner`, `get_known_fractures`, `get_regulatory_status`.
- `tools/organism-graph/validate_graph.py` — schema + referential integrity + **evidence-presence** + **no `unknown`-confidence edge treated as authority** + runs golden questions.
- `tools/organism-graph/golden-questions.yaml` — e.g. `get_downstream_consumers(meaning:loyalty_accrual_basis)` must_include `organ:loyalty`, must_exclude `organ:player-360`; `find_meanings_with_multiple_authors()` must_include `meaning:current_balance` (L-03); `find_edges_without_recovery_owner()` must_include `rel:rating-slip.accrual->loyalty` (L-06).
- `tools/organism-graph/requirements.txt` (loose pins, like `lib/memori/requirements.txt`); `conftest.py` + `test_*.py` (local pytest, like `__tests__/lib/conftest.py`).

**Gate 1:** `validate_graph.py` green; golden questions green; ≥8 canned queries answer correctly. **Runs locally only — no CI.**

### Phase 2 — First ruling (TERMINAL)
**Artifact:** `tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"` → a `steward_ruling` YAML (FIB §12 shape) carrying **`graph_version`** (git SHA of the graph artifact) and **`traversal_evidence`** (the paths that justify the verdict).

**Gate 2 (terminal proof — arc stops here):** the ruling must
- identify `organ:rating-slip` + `organ:loyalty` as affected;
- classify close/accrual as a cross-context settlement obligation;
- flag the fire-and-forget/no-recovery-owner settlement (L-06) and the live-estimate-vs-settled distinction (L-07);
- **admit** only the accrual exemplar; **exclude** Player 360, reward issuance, liability, and balance projection;
- record deferred hazards without converting them into prerequisites;
- carry `graph_version` + `traversal_evidence`;
- **reconcile with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 disposition and containment rule** — the comparison IS the proof (FIB §13).

Human review accepts → the §16 expansion gate opens. **The arc ends.**

---

## §16 Expansion Backlog — NOT authorized by this arc

Sequenced for later; each requires the Phase 2 proof to pass **and** explicit human authorization first. Listed so the arc's boundary is legible, not so it's executed:
1. CI validation gate (RESEARCH P3) — path-scoped GitHub Actions workflow modeled on `.github/workflows/check-srm-links.yml`; introduces the first `actions/setup-python` step.
2. `/organism` query skill + read-only graph MCP server (P4) — skill authored per `.claude/skills/agent-skill-spec.md`.
3. Canon-register federation — re-key `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` to organism-graph IDs.
4. GitNexus `implementation_anchors` + drift detection; temporal query tooling; worker-graph generation.
- **Deleted, not deferred:** graph-backed RAG (evidence-as-repo-paths + Read/Grep is the retrieval layer).

---

## Files

**Create — docs:**
- `docs/00-constitution/STEWARD-V0-SCAFFOLD.md` (Phase S)
- `docs/00-constitution/D3LT-ORGANISM-CONSTITUTION-v0.md` (Phase 0)
- `docs/00-constitution/D3LT-ORGANISM-GRAPH-v0.yaml` (Phase 0)
- `docs/00-constitution/organism.schema.json` (Phase 0)

**Create — tooling (`tools/organism-graph/`, greenfield):**
- `schema.py`, `load_graph.py`, `queries.py`, `validate_graph.py`, `steward_report.py`
- `golden-questions.yaml`, `requirements.txt`, `conftest.py`, `test_*.py`

**Reuse / model on (do not reinvent):**
- CLI shape (argparse, `--format yaml|json`, nonzero exit): `scripts/semantic/srl_intake_lint.py`
- Pydantic model idiom: `lib/context/models.py`
- pytest local config: `__tests__/lib/conftest.py`
- loose requirements pins: `lib/memori/requirements.txt`
- npm entry-point convention (optional): `memori:*` scripts in `package.json`

**Evidence corpus to cite (read-only inputs, never modified):**
- `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md` (RatingSlip line 376, Loyalty line 449)
- `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (L-01..L-15 + §5 disposition — proof baseline)
- `supabase/migrations/20251229154020_adr024_loyalty_rpcs.sql` (accrue_on_close:40, get_player_ledger:938)
- `services/loyalty/crud.ts` (accrueOnClose:212, ledger read:532)

---

## Verification (end-to-end, local)

Run from the worktree root. No CI, no network.

- **Phase 0:** `python tools/organism-graph/validate_graph.py` → exits 0; reports every seed node/edge has evidence + confidence + temporal fields. Schema rejects a deliberately malformed edge (negative test).
- **Phase 1:**
  - `python tools/organism-graph/validate_graph.py` → golden questions green.
  - `python tools/organism-graph/queries.py downstream --meaning meaning:loyalty_accrual_basis` → includes `organ:loyalty`, excludes `organ:player-360`.
  - `python tools/organism-graph/queries.py meanings-multiple-authors` → surfaces `meaning:current_balance` (L-03 split-brain).
  - `python tools/organism-graph/queries.py edges-without-recovery-owner` → surfaces `rel:rating-slip.accrual->loyalty` (L-06).
  - `pytest tools/organism-graph` → green.
- **Phase 2 (terminal proof):** `python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"` → ruling admits the accrual exemplar and explicitly excludes Player 360 / reward issuance / liability / balance projection; carries `graph_version` + `traversal_evidence`. **Manually diff the ruling's admit/exclude verdict against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5** — verdicts must agree. Human review is the final gate; on accept, the arc is complete and the §16 gate opens.
