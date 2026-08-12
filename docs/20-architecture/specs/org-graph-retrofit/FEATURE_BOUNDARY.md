# Feature Boundary: Org-Graph Governance-Control-Plane Retrofit (v0 exemplar)

> **Scope Authority:** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-org-graph-governance-retrofit.md` (ratified 2026-08-06). Extends, does not supersede, `FIB-constitutional-graph-steward.md`.

> **Ownership Sentence:** This feature belongs to the **Constitutional Graph Steward tooling** (org-graph harness — a non-runtime, read-only governance artifact set) and may only touch **the org-graph deliverables** — the graph artifact's `e3` binding fields, the frozen steward-ruling schema, `steward_report.py`, and the one exemplar ruling; it writes to **zero SRM-owned tables and zero runtime services**; cross-context needs are met by **binding external authorities (ADR-039, the loyalty-accrual audit finding, the SDLC taxonomy) by stable path/ID/status/effect only — never by copying their prose** (map-federation, FIB §12).

---

## Bounded Context

This is a **meta / governance-infrastructure** feature. It has **no PT-2 bounded-context owner** in the SRM sense — a grep of the SRM (v4.27.0) for `org-graph`, `steward`, `governance-control`, `agentic-harness` returns zero entries, which is correct: the graph *represents* bounded contexts; it is not one. The defining boundary is that it mutates **no database table and no runtime service** (FIB §7: read-only, representational).

- **Owner (non-runtime):**
  - **Constitutional Graph Steward tooling** — the org-graph harness that binds SRM anatomy + ratified decisions + SDLC routing as read-only connective tissue, and the Steward that *cites* those bindings.

- **Writes (artifacts only — NOT database tables):**
  - `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml` — new `e3` binding fields (`governed_by`, `decision_binding` with the lifecycle/posture split, `required_controls`, `control_evidence`, `authority_site`) as descriptive metadata the Steward cites (FIB §5, §7 near-zero-cost guardrail).
  - `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` — the feature may **prepare a candidate schema amendment** adding `governing_decisions`, `control_coverage`, `authority_site_facts`, `permitted_sdlc_routes`, `required_sdlc_artifact` to the `additionalProperties: false` contract. **The candidate schema does NOT become authoritative until the explicit human re-freeze gate is passed** (FIB §6). Firewall: *may modify candidate schema* ≠ *may ratify schema*. Re-freezing the ruling shape is a constitutional act reserved to the human; this feature never self-authorizes it.
  - `tools/organism-graph/steward_report.py` — mechanical emission of the new mechanical-tier fields.
  - `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-*-v0.yaml` — the one amended governance ruling (the deliverable).
  - `tools/organism-graph/test_steward_report.py` / `run_golden.py` — coverage for the new fields.

- **Writes (database tables): NONE.** This is the invariant that defines the feature. No migration, no RPC, no RLS policy.

- **Reads (by binding — stable path/ID/status/effect, never ingested):**
  - `docs/80-adrs/ADR-039-measurement-layer.md` — §D3 "`computed_theo_cents` Materialized at Slip Close" is the ratifying artifact for the `theo_materialized_at_close` normalized effect. **Binding evidence path (corrected from FIB draft):** the FIB cites `docs/adr/ADR-039.md#close-time-materialization`; the real, resolvable path is `docs/80-adrs/ADR-039-measurement-layer.md` §D3. See Open Questions.
  - Loyalty-accrual audit finding — ratified provenance for the theo authoritative-site (FIB §5.3, PATCH-2; sites enter as ratified findings, never code-discovered).
  - `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5 (root cause) / §7 (missing-control class) — the acceptance oracle.
  - SDLC taxonomy — route-set derivation, by reference only (no ingestion).

- **Cross-context contracts:**
  - **No DTO contract** (no runtime data crosses a context).
  - The governing "contract" is the **amended `steward_ruling` shape** (FIB §6) plus the **bind-by-stable-path rule** (map federation, FIB §12). The graph reports *binding-present*, never *binding-correct* (FIB §4).

---

## Downstream obligations flagged now

> **Phase-label scope note.** "Phase 4" and "Phase 5" below refer to the **existing feature-pipeline lifecycle** (Phase 4 = ADR gate, Phase 5 = PRD gate) — **not** a new org-graph governance phase ledger. The patched FIB deliberately *removed* the multi-phase governance ledger (FIB §15 / PATCH-8): the v0 path is `FIB → one bounded exemplar PRD → EXEC → one ruling → human efficacy review`. Nothing here reintroduces the phased platform structure the FIB deferred behind §13.

- **Semantic posture — this is a semantic extension of the harness ontology.**
  - `semantic_extension_pending: not_applicable_to_runtime_srl` — the new vocabulary (`governing_decisions`, `control_coverage`, `control_gap`, `authority_site`, `decision_lifecycle`, `implementation_posture`, `permitted_sdlc_routes`) never appears in a DTO, migration, API contract, or UI label, so `SEMANTIC_RESPONSIBILITY_LAYER.md` §9 admission is not formally triggered.
  - `governance_vocabulary_review_required: true` — but these terms **are** machine-readable governance vocabulary, so this is still a semantic extension of the harness ontology and must not be treated as a no-op. The FIB §6 schema re-freeze *is* the vocabulary-admission gate for this domain and is **human-ratified**. Calling the posture simply `false` would hide that vocabulary admission is one of the most consequential changes in this feature.
- **Multi-decision hazard (feature-pipeline Phase 4 = ADR gate).** FIB §6 (schema re-freeze) and §11 carry multiple constitutional-identity decisions (whether ratified decisions become first-class binding facts; what an "authority site" is and who asserts it; what "control coverage" resolves to). Per standing feedback and the FIB, the ADR phase will **HARD STOP** and surface a manifest for user sequencing — no auto-decompose, no parallel ADR agents.

---

## Open Questions (carried to the PRD phase / feature-pipeline Phase 5)

1. **ADR-039 binding path correction.** Exemplar PRD must bind `theo_materialized_at_close` to `docs/80-adrs/ADR-039-measurement-layer.md` §D3 (not the FIB's placeholder `docs/adr/ADR-039.md#close-time-materialization`). Substantively valid — ADR-039 D3 genuinely ratifies close-time materialization; only the path/anchor need correcting.
2. **Which artifact ratifies the theo authoritative-site?** FIB §5.3/§9 names "the loyalty-accrual audit finding" as provenance. The exact ratified document path must be pinned before the ruling asserts an `authoritative_site` (else → §11 human route, unratified authority). *Terminology: `authoritative_site` (ratified authority), not `canonical_author` — see ADR-065.*

---

## Gate: `srm-ownership`

**Table ownership (necessary, not sufficient):** the ownership sentence is writable and validated — this feature owns no other service's tables because it owns **no tables at all**.

**Artifact authority (the real risk profile of this feature):** the meaningful ownership here is over *governance artifacts and the ruling schema*, not tables. Validated:

- **Graph artifact (`D3LT-ORGANISM-GRAPH-v0.yaml`) may be amended by this feature** — the new `e3` binding fields are descriptive metadata the Steward cites (FIB §7 near-zero-cost guardrail).
- **Schema amendment requires the human re-freeze gate** — the feature prepares a *candidate* `STEWARD-RULING-SCHEMA-v0.yaml`; it does not become authoritative until the human passes the re-freeze (FIB §6). *Modify candidate ≠ ratify.*
- **Normalized effects require ratified provenance** — `normalized_effects[]` (e.g. `theo_materialized_at_close`) enter only via a ratifying artifact (ADR-039 §D3); never inferred from prose (FIB §5.1, PATCH-3).
- **Authority-site facts require ratified investigation evidence** — `authoritative_site` / `permitted_consumers` / competing sites enter only from a human-ratified investigation or accepted review; never code-discovered (FIB §5.3, PATCH-2).

Gate condition met: runtime containment (zero tables/services) **and** artifact authority (amend candidates, never self-ratify constitutional acts) are both explicit.
