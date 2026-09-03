# Feature Boundary: Lane 2 Coordination Plane — Loyalty / RS→Loyalty `e3` Exemplar

> **Scope Authority:** `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE.md` — **ratified 2026-09-02** (§A0.1, §L). Ratification opened `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13's **Lane 2 subsection only**; Lane 3's subsection remains closed. Consumes, does not supersede, `FIB-constitutional-graph-steward`, `FIB-org-graph-governance-retrofit`, and the SGSL FIB.

> **Ownership Sentence:** This feature belongs to the **agentic-harness Lane 2 coordination plane** (Constitutional Graph Steward tooling — a non-runtime governance harness owning **zero SRM tables and zero runtime services**) and may only touch **a new Lane-2 coordination module holding PT-2-owned `CaseState`, field-mutation authority, eligibility predicates, convergence predicate, human-gate semantics and invalidation rules, plus a new non-SRM durable checkpoint store, all scoped to the single Loyalty / RS→Loyalty `e3` case**; cross-context needs go through exactly **two typed boundaries — `semantic_mediation(...)` → `SemanticMediationResult` inbound from Lane 1, and a bounded `ExecutionIntent` / `ExecutionResult` pair reached through a thin, replaceable adapter to the existing deterministic build pipeline outbound.**

---

## Bounded Context

This is a **meta / governance-infrastructure** feature — the third in its family (`org-graph-retrofit`, `sgsl-e3-exemplar`, now `lane-2-control-plane`). A grep of `SERVICE_RESPONSIBILITY_MATRIX.md` for `organism`, `steward`, `agentic`, `coordination plane`, `case_state`, `lane 2`, `langgraph` returns **zero entries**, which is correct: the harness *reasons about* bounded contexts; it is not one.

### The boundary fact that is new in this arc

Both predecessors were **zero-write, zero-persistence**. This feature is still zero-SRM-table, but it is the **first in the family to introduce durable state** — a checkpoint store holding governance-derived case state across process restarts (FIB §E.1, §E.7, §F, §J item 3). That single change is why the SEC note is REQUIRED here where `sgsl-e3-exemplar` was allowed to skip it, and it is the source of the sharpest threat in §J item 3: *checkpoint-as-shadow-governance-database*.

- **Owner (non-runtime):**
  - **Agentic-harness Lane 2** — a new coordination identity over the same substrate, not a new owner. Lane 1 (SGSL) retains semantic authority; Lane 2 coordinates case progression only (FIB §P).

- **Writes — new artifacts (NOT database tables, NOT existing modules):**
  - A new Lane-2 coordination module (exact path/package is an EXEC decision, §L Q9 — not frozen here) owning: `CaseState`, its field-mutation authority matrix, deterministic eligibility predicates, merge/reducer rules, the convergence predicate, human-gate semantics, and semantic-invalidation rules.
  - A durable checkpoint store for the single `e3` case (placement deferred to EXEC per §L Q4 — but see the containment rule below).
  - A thin, replaceable adapter emitting `ExecutionIntent` to, and receiving `ExecutionResult` from, the existing deterministic build pipeline (§J item 2(f)).
  - An embedded LangGraph OSS runtime dependency, **pinned to an exact version** as the evidentiary baseline for any later insufficiency finding (§J item 2(c)).

- **Writes — persistence containment rule (Phase 0 constraint, narrower than §L Q4's deferral):**
  §L Q4 defers checkpoint *placement and lifecycle* to EXEC. Phase 0 records the *containment*: the checkpoint store **may not be created inside the PT-2 Supabase application database**. Doing so would require an SRM entry, a migration, and RLS policy — none of which this FIB authorizes, and all of which would convert a governance-harness artifact into a runtime bounded-context asset. Deferring placement is not deferring whether the SRM boundary may be crossed; it may not be. Any downstream proposal to place it there is a §K expansion trigger, not an EXEC detail.

- **Writes — existing modules: NONE.**
  `tools/organism-graph/sgsl/{contract,service,evidence,derivation,assembler}.py`, `validate_governance.py`, and the canonical test runners are **read and imported, never modified**. Specifically, `assert_exemplar_scope()` — which refuses any edge but `e3` at runtime — is a scope guard, not an obstacle: widening the exemplar means opening a gate, never editing this function (FIB §R, §K).

- **Writes — database tables: NONE.** Same invariant as both predecessors.

- **Reads (by binding — stable path/ID/contract, never re-derived):**
  - `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` — the ratified `SemanticMediationResult` contract (Gate H9, re-ratified once).
  - `sgsl/assembler.py` `semantic_mediation()` — accepted 2026-09-02 (EXEC-096 `GATE_COMPLETION` signed PASS). **Downstream artifacts must verify FIB §E step 2 and §N Q1–2 against the accepted assembler shape, not against this FIB's 2026-09-01 description of it** (FIB §I.1 re-check obligation).
  - `ADR-064` — ruling contract is **v0.1.0** (31 required fields). Any `CaseState` projecting ruling fields targets v0.1.0, never the archived v0.0.
  - `ADR-065` — `observation_status` ⟂ `authority_status`; no site invention or ranking.
  - `ADR-066` — CHECKING vs SELECTING judgment boundary.
  - `AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md` — architectural basis (§21 evaluation criteria and §27 success claim are the candidate §Q oracle basis).
  - `LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` — technology direction, **unpinned and version-relative**; its claims become facts only once re-verified against the pinned runtime.
  - `LANE-3-DIRECTION-PROVISIONAL.md` — **mandatory to apply** at the Lane 2 / Lane 3 seam, **non-authoritative as a document**.
  - `LANE-2-CONTROL-PLANE-EVIDENCE.md` — evidence only; decides nothing.

- **Cross-context contracts:**
  - **No DTO contract** — no runtime data crosses a PT-2 bounded context; this is not an SRM-facing feature.
  - **Inbound (Lane 1):** `semantic_mediation(...)` is the **sole** SGSL consumer boundary. Lane 2 may not orchestrate `query_governance` / `evaluate_seam` / `get_evidence` directly — doing so would make Lane 2 an accidental second SGSL (assembler directive §9).
  - **Outbound (Lane 3):** a bounded typed `ExecutionIntent` / `ExecutionResult` pair through a thin adapter. **Execution success alone does not close a governed case** (§J item 2(f), §Q).

---

## Structural exclusions — enforced in the schema, not in prose

FIB §G converts three governance rules into **structural** requirements on `CaseState`. These are Phase 0 boundary facts because they constrain what the schema may contain, not merely what the code may do:

1. **No `CaseState` field capable of holding a Lane-2-selected governance route** — "not a null one, not a validated-empty one." The absence must be structural, inherited from `evaluate_seam`'s shipped result type. Downstream ADR/PRD must state where this is enforced.
2. **No ranking, ordering, scoring, or tie-breaking of `observed_competing_sites`**, and no inference of an `authoritative_site` from topology, call counts, recency, prose, or model judgment. Ratifying an `authoritative_site` is a separate human act reserved to `FIB-org-graph-governance-retrofit` §13 — **not this FIB's gate**.
3. **No collapse of `observation_status` and `authority_status`** into a single "is it settled?" value anywhere in `CaseState` (ADR-065 — independent dimensions).

And unconditionally: **no LLM-selected governance routing.** Where deterministic eligibility cannot decide, the only lawful routes are a **human judgment gate** or the **`constitutional-graph-steward` worker skill** — never an LLM inside the coordinator. The FIB corrected an earlier draft whose trailing clause implied a carve-out; ADR-066 admits none.

---

## Pipeline hygiene: FIB section-letter collision (recorded, not a defect in the FIB)

The feature-pipeline's FIB Context Load expects `§P` = *Exemplar Scope*, `§L` = *Deferred Decisions*, `§K` = *Expansion Triggers*. This FIB's lettering only partly matches:

| Pipeline expects | This FIB's letter | Where the content actually lives |
|---|---|---|
| §K Expansion triggers | §K **Expansion trigger rule** | ✅ direct match |
| §L Deferred decisions | §L **Scope authority block** | ✅ functional match — the 12-row open-questions table with GATING/deferrable dispositions |
| §P Exemplar scope | §P is **Governing Principle** | ⚠️ **collision** — exemplar scope lives in §A (feature identity), §C (pilot fit), §G (exclusions), §O (success boundary) |

Extraction followed content, not letters. Recording this prevents a later reader — or a re-run of the pipeline — from concluding that "§P was extracted" means the exemplar boundary came from a Governing-Principle section.

---

## Downstream obligations flagged now

> **Phase-label scope note.** "Phase 2/3/4/5" below are **feature-pipeline lifecycle** phases, not a Lane-2-internal phase ledger — same convention as both predecessor boundary docs.

- **The ADR is pre-fired and REQUIRED, not conditional (§J).** The generic Phase 4 "ADR (if needed)" soft gate **already failed once inside this same sub-arc**: PRD-095 drifted past ADR formalization straight to PRD, caught only by human intervention (`LANE-2-FEATURE-PIPELINE-ADR-FAILURE-INSIGHT.md`). §J pre-fires the trigger; it may not be re-litigated downstream as "not needed."
- **Multi-decision hard stop is expected at Phase 4.** §J item 2 enumerates **six** decision components — (a) field-mutation authority, (b) the ADR-066 Lane 2 extension, (c) control-plane/runtime boundary + admissible product surface + documentation-authority rule + pinned version, (d) reopening semantics incl. non-destructiveness, (e) the E3-R6 re-evaluation trigger, (f) the Lane 2 / Lane 3 execution seam. Under the pipeline's own scope-overflow heuristics that is >1 independent decision. Per standing project practice, the pipeline must **hard stop and surface the manifest** rather than auto-decompose or collapse.
- **§Q proof oracle has no home in the generic pipeline and must be added as a tracked artifact.** §J item 3b requires it be drafted **concurrently with the ADR** and frozen **before PRD drafting begins** — deliberately, so the PRD cannot design its own success test once the implementation shape is visible. It does not block the ADR.
- **Test-runner rule (inherited defect, binding).** SGSL test modules `return` a failure list instead of asserting, so `pytest` reports **false green**. Only `python3 test_*.py` checked by **exit code** is authoritative. Any Lane 2 PRD/EXEC gate MUST specify the script runner and exit code, never a pytest pass count.
- **Semantic posture.** New vocabulary (`CaseState`, eligibility predicate, convergence predicate, semantic invalidation, `ExecutionIntent`/`ExecutionResult`) is **harness-internal** — never in a DTO, migration, API contract, or UI label — so `SEMANTIC_RESPONSIBILITY_LAYER.md` §9 is not formally triggered. Same posture as both predecessors. It is still vocabulary admission at the coordination interface and must be named explicitly in the ADR/PRD, not treated as a no-op.

---

## Open questions carried forward (FIB §L — dispositions are the FIB's, not this document's)

**GATING — must close before the PRD is drafted:**

| # | Question | Routed to |
|---|---|---|
| 2 | Which fields are projected from SGSL vs. semantically owned by Lane 1 | ADR (the ADR-066/065 boundary in concrete form) |
| 3 | Ownership / mutation matrix per case-state field | ADR — constitutional-identity-adjacent; FIB §15 routes to a human |
| 5 | Whether semantic invalidation alone satisfies `e3` reopening, or checkpoint fork/replay is required | **Highest priority** — this is the E3-R6 criterion that selected LangGraph over ADK. A "yes, invalidation suffices" answer materially weakens the runtime rationale and forces revisiting technology direction *before* the PRD |
| 7 | Convergence predicate fields and failure disposition | ADR — convergence is a decision, not a requirement |
| 11 | Immutable semantic-snapshot identity a persisted case must preserve | ADR — a resumed case needs a defensible answer to *"what governed state was this reasoning based on?"* |

**Deferrable:** #1 (CaseState field schema → PRD), #4 (checkpoint placement/lifecycle → EXEC, SEC-constrained), #6 (human-gate operator surface → PRD/EXEC), #8 (post-build re-evaluation ↔ branch invalidation → PRD), #9 (runtime integration boundary → EXEC), #10 (`SemanticMediationResult` sufficiency → PRD; **a negative finding routes back to Lane 1, never filled in locally**), #12 (`ExecutionIntent`/`ExecutionResult` field shapes → PRD).

---

## Gate: `srm-ownership`

**Table ownership (necessary, not sufficient):** validated — the ownership sentence is writable, and this feature owns no other service's tables because it owns **no tables at all**. SRM grep for `organism|steward|agentic|coordination plane|case_state|lane 2|langgraph` → zero entries.

**Persistence containment (new in this arc):** validated — durable checkpoint state is authorized *as a governance-harness artifact*, and is explicitly barred from the PT-2 application database. Placement within that bar is EXEC-deferred; the bar itself is not.

**Artifact authority (the real risk profile):** validated —

- **Lane 1 semantic authority is not absorbed.** `semantic_mediation(...)` is the sole intake; Lane 2 does not orchestrate SGSL primitives and does not reconstruct governance meaning from graph topology, scattered artifacts, or model interpretation.
- **No governance route may be selected by Lane 2** — structurally, not conventionally.
- **No `authoritative_site` may be inferred or ranked** — that act belongs to a different FIB's gate.
- **No existing `tools/organism-graph/` module is amended**, including the `assert_exemplar_scope()` guard.
- **Lane 3 responsibilities are not absorbed** — convergence emits bounded intent through a replaceable adapter; execution success alone does not close a governed case.
- **Runtime is embedded machinery, never authority** — the pinned OSS library may supply graph execution, edges, reducers, checkpoints, interrupt/resume, history and fork mechanics; it may not own governance truth, authority resolution, convergence meaning, semantic invalidation, or build authorization.

Gate condition met: runtime containment (zero tables/services), existing-module containment (zero edits to the proven substrate), persistence containment (no application-database placement), and artifact authority (no route selection, no site ratification, no Lane 3 absorption) are all explicit.
