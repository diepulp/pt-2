# Feature Boundary: Software Governance Semantic Layer — Lane 1 v0 Exemplar

> **Scope Authority:** `docs/00-vision/agentic-loop/SGSL/00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md` (**ratified 2026-08-17** — corrected 2026-08-29 by `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md`; correction does not reopen ratification, does not widen scope past `e3`, does not touch §13). Consumes, does not supersede, `FIB-constitutional-graph-steward.md` and `FIB-org-graph-governance-retrofit.md`.

> **Ownership Sentence:** This feature belongs to the **Constitutional Graph Steward tooling** (org-graph harness — a non-runtime, read-only governance artifact set) and may only touch **a new, wrapping semantic-service module** that extracts, normalizes, and hardens the existing `tools/organism-graph/` machinery (`queries.py`, `steward_report.py`, `validate_governance.py`) behind the `query_governance` / `evaluate_seam` / `get_evidence` contract — it writes to **zero SRM-owned tables and zero runtime services**, and it does **not** amend the frozen `steward_ruling` v0.1.0 schema or any existing organism-graph module; cross-context needs are met by **binding the existing `steward_ruling` contract and the two terminal ruling oracles by stable path/ID only** (map-federation, FIB §12).

---

## Bounded Context

This is a **meta / governance-infrastructure** feature, same class as its predecessor (`org-graph-retrofit`). It has **no PT-2 bounded-context owner** in the SRM sense — a grep of `SERVICE_RESPONSIBILITY_MATRIX.md` for `organism`, `steward`, `agentic-harness`, `governance` (as a domain, not the generic English word) returns zero relevant entries, which is correct: the graph *represents* bounded contexts; it is not one, and SGSL is an access layer over that representation, not a service. The defining boundary is that it mutates **no database table and no runtime service**, and — the new invariant this feature adds relative to its predecessor — it mutates **no existing organism-graph module either** (FIB §14: wrap, don't rename or amend).

- **Owner (non-runtime):**
  - **Constitutional Graph Steward tooling** — same owner as the base arc and the governance retrofit. SGSL is a new interface identity over the same substrate, not a new owner (FIB §3, §14).

- **Writes (new artifacts only — NOT database tables, NOT existing organism-graph modules):**
  - A new semantic-service module (exact path/package name is a PRD/EXEC decision, not frozen here) exposing `query_governance`, `evaluate_seam`, `get_evidence` — required; `trace_authority` — optional (gap map: COMPOSE, trivial); `check_conformance` — optional, gap map disposition is NEW and explicitly does **not** meet the "trivial" bar, so it is expected to be deferred unless the PRD argues otherwise.
  - A **candidate** `semantic_mediation` request/response schema (name provisional, FIB §14) implementing the §6 semantic obligations. **This schema does not become authoritative until a separate human ratification act, parallel to ADR-064** (FIB §6, §11) — *prepare candidate ≠ ratify*, exactly the firewall the retrofit feature already established for its own candidate schema.
  - Deterministic parity tests proving the two exemplars (§9.1: contested-authority, settled-authority-via-admission-dimension) reproduce both existing terminal rulings' material conclusions (§9.2 P1, per-oracle scoped per the FIB's schema-version note).
  - A thin `derivation` field/record at the wrapper layer, populated from information the existing code already carries implicitly in docstrings/structure (correction §2.3 / gap map §2.3, EXTRACT disposition) — this is new emission, not new fact-finding.

- **Writes (existing organism-graph modules): NONE.** `queries.py`, `steward_report.py`, `validate_governance.py`, `load_graph.py`, `validate_graph.py` are read and imported, never modified, per the corrected §3/§5.1a framing ("do not rewrite working graph/query/ruling machinery merely to create a new `sgsl` implementation identity") and the internal anti-reinvention gate (§5.3a).

- **Writes (database tables): NONE.** Same invariant as both prior arcs.

- **Explicitly out of implementation scope for this feature (§5.1a, corrected):** `evaluate_seam`'s *generative* direction — selecting one member of `permitted_sdlc_routes`, writing `selected_route_reason` or `admissibility.*`. That remains exclusively the `constitutional-graph-steward` worker skill's job. This feature may only implement `evaluate_seam`'s *checking* direction (already RETAIN per the gap map — `derive_permitted_sdlc_routes` / `derive_human_decision_triggers` / `validate_governance.py` wrapped, not reimplemented).

- **Reads (by binding — stable path/ID/status/effect, never re-derived):**
  - `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` (v0.1.0) — the contract SGSL wraps, never amends.
  - `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml` and `...-governance-v0.yaml` — the fixed parity oracle (§9.2 P1).
  - `docs/00-vision/agentic-loop/SGSL/40-deliverables/ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md` and `SGSL-CAPABILITY-GAP-MAP.md` — the per-operation `RETAIN/ADAPT/EXTRACT/COMPOSE/NEW/DEFER` classification this feature's implementation architecture must start from (§5.1, §5.1 corrected note), not re-derive from scratch.
  - `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md` — the firewall this feature's authority fields must copy through unmodified.
  - `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md` — the precedent-in-kind for how the eventual `semantic_mediation` ratification act should be structured (a parallel act, not a copy of ADR-064 itself).

- **Cross-context contracts:**
  - **No DTO contract** (no runtime data crosses a context; this is not an SRM-facing feature).
  - The governing contract is the **candidate `semantic_mediation` shape** (FIB §6, §6.9-corrected) wrapping — never replacing or amending — the existing `steward_ruling` v0.1.0 contract.

---

## Downstream obligations flagged now

> **Phase-label scope note.** "Phase 4"/"Phase 5" below are the **feature-pipeline lifecycle** phases (ADR gate, PRD gate), not a new SGSL-internal phase ledger — same convention as the retrofit's boundary doc.

- **Multi-decision hazard, narrowed but not eliminated (feature-pipeline Phase 4 = ADR gate).** The FIB's own §11 already names a separate, ADR-064-parallel ratification act for the eventual `semantic_mediation` schema freeze — that is one likely ADR-class decision. A second is the per-operation `RETAIN/ADAPT/EXTRACT/COMPOSE/NEW/DEFER` architecture commitment (§5.1/§5.3a) the PRD/EXEC must record before implementation freeze. **The corrected FIB has already pre-answered the single largest potential third decision** — whether `evaluate_seam` may select among alternatives — conservatively, at FIB level (§5.1a, §11: "SGSL stops at deterministic evaluation"), so that question does **not** need to be re-litigated as a fresh ADR during this feature's build. Per standing feedback (pipeline multi-ADR hard stop), if PRD/EXEC authoring surfaces more than one genuine decision at Phase 4, the pipeline must hard-stop and present the manifest rather than auto-sequence them.
- **Semantic posture.** The new vocabulary this feature could introduce (`focus_ref`/equivalent, `derivation`, the governed-uncertainty enum members) is harness-internal, same posture as the retrofit (`SEMANTIC_RESPONSIBILITY_LAYER.md` §9 not formally triggered) — but it is still vocabulary admission at the interface layer and should be named explicitly in the PRD, not treated as a no-op.
- **Naming is explicitly deferred.** Per FIB §14, this feature must not perform a repository-wide rename. The new module's package/file name, and whether `semantic_mediation` is the name that ships, are PRD/EXEC decisions — not fixed by this boundary doc.

---

## Open Questions (carried to the PRD phase / feature-pipeline Phase 5)

1. **Module location and naming.** Does the new semantic-service module live under `tools/organism-graph/` (alongside its wrapped substrate) or in a new top-level location? The FIB is silent; PRD must decide and justify against the internal anti-reinvention gate (§5.3a) and the naming rule (§14).
2. **`get_evidence` shape.** Gap map classifies this as NEW plumbing (a retrieval-by-id capability) over an already-mature evidence data model. PRD must define the id scheme (`claim_id`/`seam_id` resolution) without inventing a second evidence model (correction §6/§8 internal-reuse posture).
3. **Uncertainty taxonomy mapping.** Gap map §2.6 classifies the full `conformant/non_conformant/contested/insufficient_evidence/unsupported_scope/invalid_request/internal_failure` taxonomy as NEW — converting today's exception-based failure handling into typed return values is a real design change to the emission path. PRD must specify exactly which existing exceptions/exit-code paths map to which typed state.
4. **`semantic_mediation` ratification sequencing.** Where in the build path does the human ratification act for the candidate schema occur relative to WS/EXEC gates? (Mirrors ADR-064's WS3 sequencing in the retrofit, but is a new contract, not a re-freeze — the PRD should say explicitly whether it treats this as its own ADR or as part of the Phase-4 ADR gate.)

---

## Gate: `srm-ownership`

**Table ownership (necessary, not sufficient):** the ownership sentence is writable and validated — this feature owns no other service's tables because it owns **no tables at all**.

**Artifact authority (the real risk profile of this feature):** validated —

- **No existing organism-graph module may be amended by this feature** — `queries.py`, `steward_report.py`, `validate_governance.py`, `load_graph.py`, `validate_graph.py` are wrapped, imported, and composed, never edited (§5.1a, §5.3a, §14).
- **The frozen `steward_ruling` v0.1.0 schema is not touched** — SGSL sits in front of it as a new, separate, non-amending contract (§14).
- **The new `semantic_mediation` schema is a candidate only** — it requires its own human ratification, parallel to ADR-064, before it is authoritative (§6, §11). *Prepare candidate ≠ ratify.*
- **`evaluate_seam`'s generative/selection direction is out of this feature's implementation scope** — selection stays with the Steward worker skill or a human (§5.1a); building a deterministic selector here would collide with `FIB-constitutional-graph-steward` §10.
- **Per-operation classification must be documented before implementation-architecture freeze** — `RETAIN/ADAPT/EXTRACT/COMPOSE/NEW/DEFER` per §5.1/§5.3a, grounded in `SGSL-CAPABILITY-GAP-MAP.md`, not re-derived ad hoc during the build.

Gate condition met: runtime containment (zero tables/services), existing-module containment (zero edits to `tools/organism-graph/`'s proven substrate), and artifact authority (candidate schema, never self-ratified) are all explicit.

---

## PRD Drafting Constraints — added 2026-08-31 (post-gate; user-directed, does not reopen the FIB or this gate)

Four clarifications for whoever drafts the PRD/EXEC-SPEC, surfaced during pipeline-entry review. None of these change the ownership/scope facts already gated above; they narrow *how* the PRD may interpret ambiguous FIB wording and *what discovery it must do before* specifying tests.

**1. §7's "rename and package" wording is not license to rename implementation modules.** FIB §7 (unmodified by the correction) still literally reads *"rename and package the current Steward's mechanical output path behind the new semantic-layer identity."* Read against the corrected §3/§5.1a/§5.3a framing — which forbids rewriting or renaming working machinery merely to create a new `sgsl` implementation identity — this phrase is better read as *expose/package*, not *rename*. This is not being resolved by reopening the FIB. Drafting constraint for the PRD:

> Existing implementation symbols/modules (`queries.py`, `steward_report.py`, `validate_governance.py`, and their functions) SHALL remain stable unless renaming is independently necessary for reasons unrelated to SGSL. SGSL naming applies to the new public semantic contract, not necessarily to the internal implementation it wraps.

**2. `get_evidence` is the principal NEW item and needs a narrow containment rule, not an evidence subsystem.** The gap map classifies it as "NEW plumbing over an already-mature evidence model" (§1.3) — the risk is scope creep into a second evidence model. Drafting constraint:

```text
existing evidence structures
        ↓
how are they addressed?
        ↓
claim_id / seam_id lookup
        ↓
normalized evidence result
```

No evidence store, ledger, graph duplication, indexing platform, or provenance subsystem may emerge from this workstream unless the PRD demonstrates the current implementation makes one unavoidable — that demonstration itself would be a scope-expansion finding requiring explicit human sign-off, not an implementation detail.

**3. The §9.2 schema-version note needs verification against the actual oracle files before parity tests are specified — treat as an explicit discovery task, not an inherited assertion.** The note states `…-final-v0.yaml` "carries no governance tier at all (no `governing_decisions`, `control_coverage`, `authority_site_facts`, or `authoritative_site` field)" but also that `authority_status: contested` and `human_decision_required: true` "are present in both." These may be consistent (the flatter `authority_status`/`human_decision_required` fields could predate the v0.1.0 governance tier as base-arc v0.0 fields, distinct from the newer `authority_site_facts` block) — but the PRD must **open and inspect both oracle files directly** (`examples/steward-ruling-loyalty-accrual-final-v0.yaml`, `examples/steward-ruling-loyalty-accrual-governance-v0.yaml`) to confirm exactly which fields each version actually carries, before specifying what P1 parity tests check per-oracle. Do not carry the FIB's prose description forward as ground truth for test design.

**4. Governing PRD/EXEC entry model and workstream rule.**

```text
                 SGSL v0
                    │
        ┌───────────┼───────────┐
        │           │           │
      QUERY       EVALUATE    EVIDENCE
        │           │           │
     EXTRACT      RETAIN      thin NEW
     COMPOSE       ADAPT      access layer
        │           │           │
        └───────────┼───────────┘
                    ↓
              typed contract
                    ↓
               e3 parity
```

> **Every workstream begins with the existing symbol that satisfies or partially satisfies the requirement. A workstream beginning from a proposed new SGSL component without that mapping is malformed.**

This operationalizes `SGSL-CAPABILITY-GAP-MAP.md` as a build constraint rather than a document the PRD merely cites.
