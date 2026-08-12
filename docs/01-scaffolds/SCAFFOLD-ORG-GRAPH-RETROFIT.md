---
id: SCAFFOLD-ORG-GRAPH-RETROFIT
title: "Feature Scaffold: Org-Graph Governance-Control-Plane Retrofit (v0 exemplar)"
owner: Vladimir Ivanov
status: Draft
date: 2026-08-06
scope_authority: "FIB-org-graph-governance-retrofit.md v(ratified 2026-08-06)"
feature_boundary: docs/20-architecture/specs/org-graph-retrofit/FEATURE_BOUNDARY.md
feature_classification:
  primary_classification: support_tooling        # decision-tree step-8 branch_no outcome; PRD enum has no domain match
  secondary_classifications: None
  qualifier: null
  selected_transport: none_no_domain_transport   # read-only governance artifacts; no UI/BFF/RPC/outbox path
  no_domain_transport_justification: >
    The feature mutates no database table and no runtime service. It authors governance
    ARTIFACTS (graph binding metadata, a candidate ruling-schema amendment, one steward ruling)
    and BINDS external authorities by stable path/ID/status. No domain fact is created, no
    projection emitted, no surface value rendered, no external system contacted. Per the
    classification decision tree step 8 (branch_no), this is support/governance tooling with
    no applicable domain transport (mirrors EX-02 posture: reads/represents, does not emit).
  scope_expansion_check:
    result: no_trigger_fires_within_exemplar
    detail: >
      The constitution-scope expansion is already carried by the RATIFIED FIB (the amendment
      vehicle). Within the exemplar: no new actor/operator-workflow/user-visible-surface/
      automation-path/external-integration/projection-consumer/event-category/outbox-producer/
      reconciliation-implication. `new_authority_claim` does NOT fire — the graph REPRESENTS
      ratified authority, it never CREATES an authority claim (represent-vs-decide firewall, FIB §5).
    adm_9: yes            # new governance-schema surface (amended ruling shape) is introduced
    adm_10_reference: "FIB-org-graph-governance-retrofit.md §6 (ratified) is the amendment vehicle"
---

# Feature Scaffold: Org-Graph Governance-Control-Plane Retrofit (v0 exemplar)

> Timebox: 30–60 minutes. Scope Authority: **FIB-org-graph-governance-retrofit.md** (ratified 2026-08-06). This scaffold pins the *one bounded theo/accrual exemplar* only — everything with its own build surface is FIB §13-deferred.

**Feature name:** Org-Graph Governance-Control-Plane Retrofit (v0 exemplar)
**Owner / driver:** Vladimir Ivanov
**Stakeholders (reviewers):** agentic-harness-authority (boundary), split-brain-authority (fracture naming), human (constitutional acts §11)
**Status:** Draft
**Last updated:** 2026-08-06

## 1) Intent (what outcome changes?)

- **User story:** As the Constitutional Graph Steward, when a development request touches the Loyalty theo/accrual fracture, I can cite *which ratified decision governs it, whether that decision is implemented or bypassed, which invariants lack bound control evidence, and the one SDLC route that follows* — so admission routing is grounded in machine-readable governance bindings instead of prose an agent must re-interpret.
- **Primary actor:** The Constitutional Graph Steward (worker skill) consuming the graph; the human as the authority for every constitutional act (§11).
- **Success looks like:** One amended governance ruling on the theo/accrual fracture that mechanically distinguishes the FIB §9 five states and reconciles — human-accepted — against `LOYALTY-DECAY-GENEALOGY-RCA.md` §5 (root cause) and §7 (missing-control class), producing a **smaller, safer** remediation scope than feature-first analysis. (Measurable: reconciliation predicate-match ≥ the base-arc bar; no owner invented; no control claimed controlled.)

## 2) Constraints (hard walls)

- **Read-only / representational.** Binds external authorities by stable path/ID/status/effect only. No control execution, no corpus ingestion, no code-topology discovery of authority sites (FIB §7).
- **Represent-vs-decide firewall.** The graph represents ratified governance decisions and detects deviations; it never *decides* a governance question (FIB §5).
- **No self-ratification.** The feature may prepare a candidate schema amendment; it does **not** become authoritative until the human re-freeze gate passes (FIB §6). Modify candidate ≠ ratify.
- **Provenance-gated facts.** `normalized_effects[]` and `authority_site_facts` enter only via a ratifying artifact / human-ratified investigation — never prose-inferred, never code-discovered (FIB §5.1/§5.3, PATCH-2/3).
- **Binding-present ≠ binding-correct.** A populated `required_controls` list is a claim, not a control; unbound evidence is a visible CONTROL GAP, never a satisfied control (FIB §4).
- **Map federation.** ADRs, SRM, SDLC taxonomy remain their own single sources of truth; the graph binds, never duplicates — no governance split-brain (FIB §12).

## 3) Non-goals (what we refuse to do in this iteration — from FIB §8/§13)

1. Ingest the full ADR corpus or SDLC taxonomy as nodes (bind by path/ID/status only).
2. **Execute** any control — run contract tests, integrity checks, or fitness functions (coverage map, not test runner; §13).
3. CI enforcement of control coverage or governance rulings on PRs (§13).
4. Automatic ADR amendment, superseding-decision authoring, or remediation-artifact generation.
5. Any authority-site auto-assignment or ownership adjudication (→ human, §11).
6. Expansion beyond the one theo/accrual exemplar — no second fracture, second domain, or full register.
7. Turn the graph into a code-topology or document-search engine (no embeddings, no GitNexus import).
8. Stand up a durable multi-phase `ORG-GRAPH-GOVERNANCE-LEDGER` — deferred until the exemplar proves out (FIB §15 / PATCH-8).

## 4) Inputs / Outputs (thin interface, not design)

- **Inputs (bound, not ingested):** ADR-039 §D3 (ratified close-time theo materialization); the loyalty-accrual audit finding (ratified authority-site provenance); RCA §5/§7 (acceptance oracle); SDLC taxonomy (route-set derivation, by reference).
- **Outputs:** new `e3` binding metadata on the graph artifact; a **candidate** amended `STEWARD-RULING-SCHEMA-v0.yaml` (awaiting human re-freeze); mechanical emission of the new fields in `steward_report.py`; **one** amended governance ruling for the theo/accrual request.
- **Canonical contract(s):** the amended `steward_ruling` shape (FIB §6) + the bind-by-stable-path rule (§12). Report `binding-present`, never `binding-correct`.

## 5) Options (force tradeoffs)

### Option A: Inline `e3` binding fields + formal candidate schema re-freeze + `steward_report` emission (FIB-directed)
- **Pros:** Near-zero-cost guardrail addition to the existing graph artifact (FIB §7); bindings live next to the meanings they govern; single source per node; matches the base-arc artifact topology.
- **Cons / risks:** Couples binding provenance to the graph file; a malformed inline block could imply the graph *authored* the effect (mitigated by provenance-gating, §5.1).
- **Cost / complexity:** Low. Additive fields on existing nodes + schema-candidate fields + emission code + tests.
- **Security posture impact:** None runtime (no tables, no RLS). Governance-integrity only.
- **Exit ramp:** If inline proves noisy, lift bindings into a separate registry (Option B) without changing the ruling shape.

### Option B: Separate decision-binding registry file the graph cross-references
- **Pros:** Clean separation of "anatomy" (graph) from "constitutional memory" (registry); the FIB §5.1 explicitly names "a human-approved decision-binding registry" as a valid provenance path; easier human ratification of the registry as one artifact.
- **Cons / risks:** A second file to keep in sync → reintroduces split-brain risk the arc exists to prevent (§12) if the registry drifts from graph node IDs; more moving parts for a one-fracture exemplar.
- **Cost / complexity:** Medium. New file + cross-reference resolution + dual validation.
- **Security posture impact:** None runtime.
- **Exit ramp:** Collapse back inline if the registry adds no value at exemplar scale.

### Option C (rejected by FIB §6): Comment-form provenance (DEC-BUILD-1 precedent), no schema change
- **Pros:** Zero schema churn; reuses the base-arc workaround where the frozen `additionalProperties: false` schema could not be amended in-EXEC.
- **Cons / risks:** FIB §6 explicitly forbids this for the retrofit: the new fields "must be added to the schema **formally** — a re-freeze, not a comment." Comment-form cannot be validated by the schema and cannot carry the mechanical tier reliably.
- **Disposition:** **Rejected.** Recorded for audit trail; the FIB resolves it in favor of a formal (human-ratified) re-freeze.

## 6) Decision to make (explicit)

- **Decision 1 (Phase 2/4):** Inline `e3` bindings (Option A) vs separate binding registry (Option B). *Driver:* split-brain avoidance (§12) vs artifact-locality. *Leaning:* A for exemplar scale; revisit at expansion.
- **Decision 2 (Phase 4, HUMAN):** The schema re-freeze itself (§6) — a constitutional act. Not agent-authorable; surfaced at the Phase-4 manifest.
- **Decision 3 (Phase 5):** Which ratified artifact pins the theo authoritative-site (the loyalty-accrual audit finding — exact path). If none resolves it → §11 human route.

## 7) Dependencies

| Dependency | Type | Status |
|------------|------|--------|
| FIB-org-graph-governance-retrofit.md (ratified) | Required | Ratified 2026-08-06 |
| Base arc: `D3LT-ORGANISM-GRAPH-v0.yaml`, `STEWARD-RULING-SCHEMA-v0.yaml`, `steward_report.py` | Required | Delivered (base arc gate-passed) |
| ADR-039 §D3 (close-time theo materialization) | Required | Accepted / implemented |
| Loyalty-accrual audit finding (authority-site provenance) | Required | Ratified finding — exact path to pin (Open Q) |
| RCA §5/§7 + base oracle (SPLIT-BRAIN-DIAGNOSIS §5) | Required (acceptance test) | Exists |

## 8) Risks / Open questions

| Risk / Question | Impact | Mitigation / Learning Plan |
|-----------------|--------|---------------------------|
| ADR-039 binding path in FIB is a placeholder (`docs/adr/…`) | Med | Corrected to `docs/80-adrs/ADR-039-measurement-layer.md` §D3 in the boundary; PRD binds the real path. |
| Exact ratified artifact for the theo authority-site not yet pinned | High | Phase 5 pins the path; if unresolved → §11 human (unratified authority route). |
| Multiple constitutional decisions collide at Phase 4 (§6 re-freeze + §11) | High | HARD STOP at Phase 4; surface manifest; no auto-decompose (standing feedback). |
| "False control" recursion — claiming controlled because represented | High | §4 governance surface: binding-present ≠ binding-correct; gaps visible; effectiveness cited, never concluded. |
| Platform-bootstrap drift (build the control plane) | High | One exemplar only; anything with a build surface is §13; ledger deferred (§15). |

## 9) Definition of Done (thin)

- [ ] Decision 1 recorded; Decision 2/3 surfaced to human at their gates
- [ ] Acceptance criteria = FIB §9 five-state reconciliation against RCA §5/§7 + base oracle
- [ ] Implementation delegated to build-pipeline via one exemplar PRD (TERMINAL handoff)

## Links

- Feature Boundary: `docs/20-architecture/specs/org-graph-retrofit/FEATURE_BOUNDARY.md`
- Scope Authority (FIB): `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-org-graph-governance-retrofit.md`
- RCA (motivation): `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md`
- RFC: _(Phase 2)_
- ADR(s): _(Phase 4)_
- PRD: _(Phase 5)_
