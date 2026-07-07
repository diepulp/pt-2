# PRD-H — Constitutional Graph Steward v0 (Harness Tooling PRD)

## 1. Overview

- **Owner:** Vladimir Ivanov (harness / governance infrastructure)
- **Status:** Draft
- **Class:** Harness Tooling PRD — durable repo tooling, **not** a product bounded context. Runs outside the *product* feature-pipeline (no OwnerService / RLS / DTO surface) but **remains inside** `FIB → PRD → EXEC → build verification`.
- **Scope Authority:** `FIB-H Constitutional Graph Steward` (`FIB-constitutional-graph-steward.md`)
- **Implementation sequencing appendix:** `ARC-constitutional-graph-steward-v0.md` (reference material only — this PRD, not the ARC, is the requirements & acceptance authority; the EXEC the build pipeline generates owns the file-level plan)
- **Summary:** Build a v0 Constitutional Graph Steward: a static organism-graph sidecar **mirroring the full ratified constitution** (17 organs, 22 edges, regulatory topology, 8-fracture overlay), a read-only Python traversal layer, local validation with golden questions, and a first steward *admission ruling* **scoped to the Rating Slip → Loyalty accrual slice**. The Steward is for the agentic harness itself — before a feature request is delegated to an implementation worker, it is interpreted as a proposed mutation to an organism graph and receives an admit/exclude ruling. v0 exists to prove **exactly one ruling** — on the request *"stabilize loyalty accrual"* — and nothing more. Everything with its own build surface (CI, MCP, skill wiring, drift detection) is parked behind the FIB §16 expansion gate.
- **Amendment — 2026-07-07 (ALIGN-001, sidecar scope).** The original draft scoped the sidecar to *RS→Loyalty-slice-only*. Phase 0 then delivered the **full 17-organ** constitution (per `ORG-CONSTITUTION-DRAFT-001`), leaving the sidecar plan out of step with its own source. This amendment corrects the drift: the **sidecar mirrors the full ratified constitution** (per directive §4.2 — the graph artifact *is* the machine-readable representation of the constitution), while the **admission ruling stays singular** on the RS→Loyalty slice. Sidecar-scope (full projection), traversal-scope (P3), and ruling-scope (one ruling, P4) are three independent axes; only the projection widened. A slice-only sidecar would have dropped fractures **F-3…F-8** and edges **E1, E2, E4…E22** that the constitution ratifies — a projection contradicting its source, which is the split-brain this program exists to prevent. The lines below are amended in place; where a line still reads "slice only" as a *ruling* boundary that is intentional.

---

## 2. Problem & Goals

### 2.1 Problem

The agentic harness has accumulated governance value (SRM ownership, feature pipeline, ADRs, exemplar discipline, split-brain diagnoses) yet still repeatedly drifts: a feature request gets locally contained, a hidden cross-context fracture forms, an over-scoped remediation follows, a new split-brain appears. The FIB diagnoses the root cause as the harness lacking a *persistent organism-level model* of the application against which a request can be judged before work begins. The **#1 risk (FIB §17) is platform bootstrap drift** — building CI gates, an MCP server, drift detection, and skill wiring *before* a single ruling is proven. This PRD exists to prove one ruling and hold that line.

### 2.2 Goals

- **Materialize a static organism-graph sidecar** that mirrors the full ratified constitution (17 organs, 22 edges, regulatory topology, 8-fracture overlay) at the constitution's own resolution — deep relationship cards where the constitution is deep (E3/E17/E19), compact where it is compact — every node/edge carrying evidence (real repo paths), confidence, and temporal fields.
- **Provide a read-only Python traversal layer** (canned queries) that answers organism-level questions from the graph without mutating it.
- **Validate the graph locally** — schema + referential integrity + evidence-presence + a golden-question set — with no CI and no network.
- **Produce one steward admission ruling** for *"stabilize loyalty accrual"* that admits the accrual exemplar only and excludes Player 360, reward issuance, liability, and balance projection.
- **Prove the ruling** by reconciling it against the on-disk loyalty split-brain diagnosis §5 disposition — the comparison IS the proof.

### 2.3 Non-Goals

Explicitly out of scope for v0 (each is FIB §16 backlog, unlocked only by a proven ruling **plus** explicit human authorization):

- **No CI** — no GitHub Actions gate, no `actions/setup-python` step.
- **No MCP** — no read-only graph MCP server.
- **No RAG / embeddings** — evidence-as-repo-paths + Read/Grep is the retrieval layer (deleted, not deferred).
- **No `/organism` skill wiring** into the harness.
- **No GitNexus wiring**, `implementation_anchors`, or drift detection.
- **No autonomous graph mutation** — the graph is authored by humans and queried by agents; agents never write it.
- **No graph DB (Neo4j) / LinkML / temporal query tooling / worker-graph generation / canon-register re-keying.**
- **No expansion beyond the ratified constitution.** The sidecar mirrors exactly what `D3LT-ORGANISM-CONSTITUTION-v0.md` ratifies — no organ, edge, or fracture is invented for "completeness," and no code-archaeology adds nodes the constitution did not declare. Planned organs (PlayerTimeline, Player360) are mirrored as `status: declared`, not promoted. **The seed boundary is the constitution, not the RS→Loyalty slice** (that boundary now governs the *ruling*, see below).
- **No expansion of the ruling beyond the RS → Loyalty slice** — the single admission ruling admits the accrual exemplar only and excludes Player 360, reward issuance, liability, and balance projection. Sidecar breadth does not widen the ruling.

---

## 3. Users & Use Cases

- **Primary users:** The agentic harness operator (human) and, downstream, the meta-skill orchestration layer that will one day call the Steward before delegating implementation work. For v0 there is one human-in-the-loop consumer.

**Top Jobs:**

- As a harness operator, I need to run one command that turns a feature request into an admission ruling, so that I can see whether the harness correctly scopes it before any worker touches code.
- As a harness operator, I need the ruling to cite the exact graph traversals and repo evidence behind its verdict, so that the admit/exclude decision is auditable rather than asserted.
- As a harness operator, I need to confirm the ruling agrees with the existing loyalty split-brain diagnosis, so that I trust the graph model reflects reality before authorizing any §16 expansion.

---

## 4. Scope & Feature List

- Pydantic node/edge ontology (`schema.py`) with guardrail fields: stable slug `id`, `confidence` (explicit|inferred|disputed|unknown), `evidence` (repo paths), temporal/provenance fields per the frozen schema (`asserted_at`, `valid_from`, `valid_to`, `superseded_by` — the FIB §7.1 `ratified_by/invalidated_by` naming is superseded, ALIGN-001).
- Human-readable organism map (`D3LT-ORGANISM-CONSTITUTION-v0.md`) — RS and Loyalty organ cards only, readable in one sitting.
- Machine sidecar (`D3LT-ORGANISM-GRAPH-v0.yaml`) mirroring the full ratified constitution — all 17 organ cards, the 22-edge relationship register (§3.1), the regulatory topology (§4), and the 8-fracture overlay (F-1…F-8, §5), plus declared/planned organs and `deferred_slice` sub-scopes — every element evidence-cited. Depth follows the constitution: full relationship cards for E3/E17/E19, compact register entries for the rest. RS→Loyalty (E3) is the deep validation exemplar (contested authority, L-01..L-07 fracture cross-refs) because the constitution already carded it deepest.
- YAML → NetworkX loader (`load_graph.py`).
- Canned read-only traversals (`queries.py`) as an argparse CLI with `--format yaml|json`, nonzero exit on failure — including `get_downstream_consumers`, `find_meanings_with_multiple_authors`, `find_edges_without_recovery_owner`, `get_known_fractures`, `get_regulatory_status`.
- Validator (`validate_graph.py`): schema + referential integrity + evidence-presence + no `unknown`-confidence edge treated as authority + runs golden questions.
- Golden-question set (`golden-questions.yaml`) with must-include / must-exclude assertions.
- Steward ruling generator (`steward_report.py --request "..."`) emitting a `steward_ruling` YAML carrying `graph_version` (git SHA of the graph artifact) and `traversal_evidence`.
- Local pytest suite (`conftest.py`, `test_*.py`) and loose-pinned `requirements.txt`.

All tooling lives greenfield under `tools/organism-graph/`, sibling to `scripts/semantic/`. Model/CLI/test idioms are reused from existing repo exemplars (`scripts/semantic/srl_intake_lint.py`, `lib/context/models.py`, `__tests__/lib/conftest.py`, `lib/memori/requirements.txt`) — details are in the ARC and belong to the generated EXEC, not this PRD.

---

## 5. Requirements

### 5.1 Functional Requirements

- The graph can be loaded, schema-validated, and referential-integrity-checked from a single local command with a nonzero exit on failure.
- Every seed node and edge carries ≥1 evidence path, an explicit confidence, and temporal fields; the validator rejects a deliberately malformed edge (negative test).
- The traversal CLI answers the canned organism questions correctly against the seed, in both YAML and JSON.
- `steward_report.py` produces a ruling for *"stabilize loyalty accrual"* that admits only the accrual exemplar and explicitly excludes Player 360, reward issuance, liability, and balance projection, and carries `graph_version` + `traversal_evidence`.

### 5.2 Non-Functional Requirements

- **Static-authority / dynamic-access:** the graph is queried, never mutated by an agent.
- **Local-only:** no CI, no network, no external services in v0.
- **Evidence-bound:** verdicts trace to real repo paths; no `unknown`-confidence edge may be treated as authority.
- **Boundary integrity:** the *sidecar* boundary is the ratified constitution (no invented nodes/edges); the *ruling* boundary is the RS → Loyalty slice. Deferred and planned hazards are recorded at their constitution-declared status, never converted into ruling prerequisites.

> Architecture, file layout, toolchain rationale (R6: Python + PyYAML + Pydantic + NetworkX + pytest), and command-level detail live in the ARC and the generated EXEC, not here.

---

## 6. UX / Flow Overview

Author graph (human) → `python tools/organism-graph/validate_graph.py` (green: schema + evidence + golden questions) → `python tools/organism-graph/queries.py <traversal>` (spot-check downstream/authors/recovery-owner) → `python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"` (ruling) → **human diffs the ruling's admit/exclude verdict against the split-brain diagnosis §5** → accept → FIB §16 gate opens, arc ends.

---

## 7. Dependencies & Risks

### 7.1 Dependencies

- On-disk proof baseline: `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (L-01..L-15, §5 disposition) and the B5894ED8 ledger investigation.
- Read-only evidence corpus: SRM (RatingSlip line 376, Loyalty line 449), `supabase/migrations/20251229154020_adr024_loyalty_rpcs.sql`, `services/loyalty/crud.ts`.
- Local Python toolchain (Python + PyYAML + Pydantic + NetworkX + pytest), precedented by existing `scripts/*.py` and pytest suites.

### 7.2 Risks & Open Questions

- **Proof-baseline correction (binding).** The FIB names a "2026-06-26 loyalty-accrual authority audit" that is **not materialized in this worktree**. That reference is misattributed. The authoritative proof source for v0 is the on-disk `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 disposition (plus the B5894ED8 ledger investigation). **The EXEC must not chase the missing audit artifact.** — *Addressed here so it is fixed before build; also mirrored in §8 Acceptance.*
- **Platform bootstrap drift (FIB §17, #1 risk).** Temptation to build CI / MCP / skill wiring before the ruling is proven. *Addressed by:* §2.3 non-goals + the terminal-stop DoD; §16 items require a proven ruling AND explicit human authorization.
- **Seed over-reach.** Temptation to add Player 360 / liability / reward-issuance nodes for "completeness." *Addressed by:* boundary-integrity NFR; they remain in `deferred_slice`.

---

## 8. Definition of Done (DoD)

The release is considered **Done** when the terminal ruling is produced and accepted — the arc stops here.

**Functionality**
- `steward_report.py --request "stabilize loyalty accrual"` produces a ruling that identifies `organ:rating-slip` + `organ:loyalty` as affected, classifies close/accrual as a cross-context settlement obligation, flags the fire-and-forget/no-recovery-owner settlement (L-06) and the live-estimate-vs-settled distinction (L-07), **admits only the accrual exemplar**, and **excludes Player 360, reward issuance, liability, and balance projection**.
- The ruling records deferred hazards without converting them into prerequisites, and carries `graph_version` + `traversal_evidence`.

**Data & Integrity**
- Graph validates green: every seed node/edge has ≥1 evidence path, a confidence, and temporal fields; a deliberately malformed edge is rejected (negative test).
- The sidecar mirrors the ratified constitution 1:1 — all 22 edges (E1…E22) and all 8 fractures (F-1…F-8) present, no invented nodes/edges; planned organs carry `status: declared`; sub-scopes the constitution defers remain `deferred_slice`. The **ruling** still admits only the RS → Loyalty accrual exemplar and excludes Player 360 / reward-issuance / liability / balance-projection.

**Testing**
- Golden questions green (`get_downstream_consumers(meaning:loyalty_accrual_basis)` includes `organ:loyalty`, excludes `organ:player-360`; `find_meanings_with_multiple_authors()` surfaces `meaning:current_balance` (L-03); `find_edges_without_recovery_owner()` surfaces the RS→Loyalty accrual edge (L-06)).

> **ID-namespace correction (2026-07-07, binding on any Phase-4 re-scope).** The slugs
> in this DoD are pre-build guesses that predate the frozen mapping. The **as-built**
> namespace (`ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1, now the sole federation join-key
> authority — see FIB §Map federation) is what Phase 3 delivered and golden-tests:
> `organ:loyalty`→`loyalty-service`, `organ:rating-slip`→`rating-slip-service`,
> `organ:player-360`→`player360-dashboard-service`, the RS→Loyalty accrual edge→`e3`.
> Two meanings were **consolidated**, not renamed: `meaning:current_balance` and
> `meaning:loyalty_accrual_basis` are one node, `meaning-accrual-basis` (per diagnosis §5).
> Signature drift too: the shipped `get_downstream_consumers` takes an **organ**
> (`get_downstream_consumers(rating-slip-service)` → includes `loyalty-service`), not a
> meaning. The *intent* of these golden checks is met and passing in
> `tools/organism-graph/golden_questions.yaml` (11/11 GREEN); a Phase-4 brief must
> restate them in the as-built namespace, not this one.
- ≥8 canned queries answer correctly; `pytest tools/organism-graph` green. **Runs locally only — no CI.**

**Acceptance (terminal proof — binding)**
- The ruling's admit/exclude verdict is **manually reconciled against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 disposition and containment rule, and the verdicts agree** — this comparison IS the proof (FIB §13).
- **Proof-source correction is honored:** the proof compares against the on-disk split-brain diagnosis, not the unmaterialized "2026-06-26 audit." The EXEC does not reference or depend on that missing artifact.
- Human review accepts the ruling → the FIB §16 expansion gate opens. No §16 item (CI, MCP, `/organism` skill, canon-register federation, GitNexus/drift, temporal tooling, worker-graph) is in scope for this PRD; each requires this proof to pass **and** separate explicit authorization.

**Documentation**
- The scaffold (`STEWARD-V0-SCAFFOLD.md`) cites the FIB scope authority, lists ≥5 non-goals consistent with FIB exclusions, and defines the terminal proof.
- Known limitations and the §16 boundary are documented.

---

## 9. Related Documents

- **Scope Authority (FIB):** `FIB-constitutional-graph-steward.md`
- **Implementation sequencing appendix (ARC):** `ARC-constitutional-graph-steward-v0.md`
- **Background rationale (compass only, not scope):** `RESEARCH-graph-harness-industry-alignment.md`, `static-dynamic-graph-directive.md`, `ORG-CONSTITUTION-DRAFT-001.md`
- **Proof baseline:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (§5 disposition)
- **PRD standard:** `docs/10-prd/PRD-STD-001_PRD_STANDARD.md`
- **Next step:** build pipeline generates EXEC from this PRD → implementation stops at the Phase 2 terminal proof.
