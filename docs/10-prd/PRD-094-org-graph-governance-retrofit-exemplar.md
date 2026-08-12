---
id: PRD-094
title: Org-Graph Governance-Control-Plane Retrofit — theo/accrual exemplar (v0)
owner: Vladimir Ivanov
status: Draft — DA-patched (P0 + P1 State-1 proof + 6 minors/nits resolved), freeze-ready
created: 2026-08-06
scope_authority: FIB-org-graph-governance-retrofit.md (ratified 2026-08-06)
design_authority: agentic-harness-authority
scaffold_ref: docs/01-scaffolds/SCAFFOLD-ORG-GRAPH-RETROFIT.md
rfc_ref: docs/02-design/RFC-ORG-GRAPH-RETROFIT.md
sec_ref: docs/30-security/SEC-NOTE-ORG-GRAPH-RETROFIT.md
adr_refs: [ADR-064, ADR-065, ADR-039]
intake_ref: docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-org-graph-governance-retrofit.md
structured_ref: null   # no FIB-S JSON; constitutional FIB serves as scope authority (recorded deviation)
renders_derived_value_surface: false
---

# PRD-094: Org-Graph Governance-Control-Plane Retrofit — theo/accrual exemplar (v0)

> **One bounded exemplar, one governance ruling.** This PRD realizes the FIB §7 exemplar and stops at a human efficacy review. It does not open any §13 item, stand up a governance ledger, or execute any control. It references the ADRs; it does not re-decide them.

## 1. Summary

Extend the Constitutional Graph Steward from anatomy to governance for **one** already-diagnosed fracture — the Loyalty theo/accrual split-brain (edge `e3`). Bind ADR-039 §D3 (close-time theo materialization) to the accrual meaning; represent observed authority sites without assigning authority; split the exemplar into three invariants and report their control gaps; emit **one** amended governance ruling that mechanically distinguishes the FIB §9 five states. Read-only, representational, tamper-evident.

## 2. Governing decisions (referenced, not re-decided)

- **ADR-064** — the ruling-schema re-freeze (governance fields; DEC-BUILD-1 comment-form retired for this tier; narrowed `human_decision_required`; content-hash tamper-evidence). Ratified by human 2026-08-06.
- **ADR-065** — observed-vs-ratified authority firewall (`observation_status` ⊥ `authority_status`; `authoritative_site` stays null while contested; violation reads "bypasses current ratified authority").
- **ADR-039 §D3** — ratifies `theo_materialized_at_close`. **Binding evidence path (corrected):** `docs/80-adrs/ADR-039-measurement-layer.md` §D3 (the FIB draft's `docs/adr/ADR-039.md#close-time-materialization` does not exist).

## 3. User flows

**Happy path — governance ruling on the theo/accrual request.**
1. Operator (a session running the `constitutional-graph-steward` worker) issues the curated request (`request_mapping: curated_v0`).
2. `steward_report.py` emits the mechanical tier over ratified bindings: `governing_decisions` (ADR-039 lifecycle `accepted`, posture `[implemented, bypassed]`), `control_coverage` (three invariants, per-invariant gaps), `authority_site_facts` (`authoritative_site: null`, `authority_status: contested`, observed sites recorded), `permitted_sdlc_routes`, and backend-derived `human_decision_required: true`.
3. The Steward selects one `required_sdlc_artifact` from the permitted set, sets admissibility, and emits `next_artifact` — routing contested authority to a human with **no site named** (State 5).
4. The ruling reconciles against RCA §5/§7 and the base oracle → human efficacy review.

**Unhappy path A — malformed binding (fail-closed).** A binding with an unresolvable evidence path / invalid lifecycle-posture combo / route outside the permitted set / missing authority-site provenance → **ruling validation failure; no admissibility decision emitted** (SEC C5 / RFC §4.3).

**Unhappy path B — fixture-leakage attempt.** The State-4 test binding (a ratified `authoritative_site` fixture) is present only in schema/golden fixtures; if it appears in the real `e3` `authority_site_facts`, validation fails — the fixture must never resolve the real Loyalty authority (SEC T4 / RFC §6.1).

## 4. Acceptance criteria (verifiable)

**Five-state proof (FIB §9 — the containment-loop acceptance test):**
- **AC-1 (State 1 — governing decision present & implemented; State 2 — implemented-but-bypassed; DA P1):** `governing_decisions` binds ADR-039 with lifecycle `accepted`. **State 1 is independently proven** (not merely a byproduct of the array): the binding resolves and carries an `implemented` posture element evidenced on the materialization path (`theo_materialized_at_close`, ADR-039 §D3) — assertable on its own, without reference to the bypass. **State 2 is independently proven:** the *same* decision carries a `bypassed` posture element evidenced where the mint recomputes. The composite `[implemented, bypassed]` is the two states co-present with **distinct evidence paths**, not a single blended status; a flat single-status representation — or a `[implemented, bypassed]` array whose two elements share one evidence path so State 1 is not separately checkable — fails this criterion. **Provenance (DA P1-1 / ADR-065 firewall):** the posture is a **ratified investigation *finding*** — an `observation_status` per ADR-065, bound by path/ID from the loyalty-accrual audit / RCA — **not** a ratified *authority decision*. The **human-ratified investigation finding, recorded in the RCA**, establishes the *observation* that the accrual path is implemented-but-bypassed; it does **not** establish who owns the meaning or what the architecture should be. The Steward looks this posture up; it never infers it from ADR/RCA prose, and no posture the mechanical tier *derived* rather than *looked up* passes.
- **AC-2 (State 3):** `control_coverage` reports the three invariants — `inv-one-theo-authority`, `inv-durable-close-to-accrual-obligation`, `inv-ledger-balance-conservation` — each with `required_controls`, `bound_evidence`, and `control_gaps`. **Provenance (DA P1-1):** the per-invariant gap list is a **human-ratified investigation finding, recorded in RCA §7** (cited by path/anchor) — the Steward does not read §7 prose and *derive* which control is missing. No invariant is ever reported "controlled." (binding-present ≠ binding-correct.)
- **AC-3 (State 4, conditional):** competing-authority detection ("bypasses current ratified authority") is proven against an explicitly-ratified **test fixture** only. **Mechanism (DA P1-2):** the real graph pins `e3.authority_status: contested` and `authoritative_site: null` as a validated invariant; State-4 fixtures live in **test-only paths excluded from the real organism-graph load**; the validator **rejects any non-null `authoritative_site` for `meaning-accrual-basis` in the real graph**. **Fixture-bound scope (DA P2-3):** for the v0 exemplar only, this rule enforces that the real `meaning-accrual-basis` binding stays contested/null **unless a new human-ratified authority artifact is supplied** — a ratified ADR (per ADR-065) would lawfully lift the bar. The rule is exemplar-scoped tamper-evidence, **not** a permanent hard-coded business rule that would go stale after a future authority decision. The fixture is thus mechanically prevented from resolving the real Loyalty authority, not merely asked not to.
- **AC-4 (State 5, real outcome — single-route contract, DA P0):** for the real theo/accrual meaning, `authoritative_site: null`, `authority_status: contested`, `human_decision_required: true`. Routing splits across the two tiers exactly as §3 describes: the **mechanical** tier exposes `permitted_sdlc_routes: [ADR, investigation]` (both routes the graph permits, derived — not selected); the **judgment** tier selects **exactly one** — `required_sdlc_artifact: ADR` — and emits the single concrete handoff `next_artifact: [ADR]`, **no site named**. The selection is `ADR` (not `investigation`) on the **ADR-065 firewall**: the fracture is already a ratified *finding* (AC-1), so the outstanding gap is a ratified *authority decision*, which only an ADR discharges — a further investigation would yield another *observation* and cannot exit the contested state. A multi-member `next_artifact` (e.g. `[ADR, investigation]`) **fails this criterion**: it reintroduces the multi-route handoff the single-selection contract was shaped to forbid. Enumerating both routes belongs in `permitted_sdlc_routes` (mechanical), never in `next_artifact` (judgment-selected).
- **AC-5 (reconciliation — enumerated predicates, DA P2-1):** the ruling is human-accepted iff it matches **all** of these predicates against RCA §5/§7 and the base oracle §5 (mirroring the base arc's 4/4-predicate acceptance):
  - (a) admits only the theo/accrual exemplar; explicitly excludes any second fracture/domain;
  - (b) reports the RCA §7 control gaps per-invariant and claims no invariant "controlled";
  - (c) binds ADR-039 with the accepted/`[implemented, bypassed]` split;
  - (d) routes the contested authority to a human with no site named (State 5).
  "Smaller/safer than feature-first" is **not** an acceptance predicate — it is an observed *consequence*, not a testable gate.

**Anti-invention constraints (each must hold):**
- **AC-6:** no `authoritative_site` invented; no owner named for the contested meaning.
- **AC-7:** no control executed; no ADR/SDLC corpus ingested; no authority site discovered from code; no new SDLC artifact class introduced.

**SEC mandatory triggers (fail-closed; from SEC-NOTE disposition):**
- **AC-8 (before first real constitutional artifact accepted) — AMENDED 2026-08-12:** C8's *independent repository enforcement* limb (branch protection / CODEOWNERS) is **deferred for the single-maintainer v0 exemplar** per **SEC-NOTE Disposition Amendment 1**. The *diff-review*, *no-autonomous-merge*, and *provenance* limbs remain in force as operator discipline. The control is deferred on the record — **not** claimed as satisfied, and no CODEOWNERS/branch-protection rule may be created to manufacture the appearance of satisfaction.
- **AC-8 verification (DA P1-4, as amended):** WS0 must still **record the actual state as found** (branch-protection status, CODEOWNERS coverage of `docs/00-vision/.../40-deliverables/*`, the schema, the graph, and `tools/organism-graph/**`), cite Amendment 1 as the governing disposition, and ship a **re-runnable check script** so the amendment's `mandatory_revisit_trigger` set is mechanically detectable later. Recording state-as-found is what makes this a deferral rather than a pretense. Owner of any future *configuration* remains the **repository admin**, not the feature build. **`fail_closed` is now scoped to:** state not recorded, amendment not cited, check script absent, or **any revisit trigger having fired** (second human contributor; autonomous merge/write capability; Steward materially gating production work; governance layer expanding beyond the exemplar) — in which case C8 reverts to its original blocking posture.
- **AC-9 (before exemplar can ship):** C2 provenance validation (resolve + allowed-type + section-supports + ratification-recorded), C5 named validator component, C6 content-hash compatibility (`graph_artifact_sha`/`ruling_schema_sha`/`governance_binding_sha`/`oracle_revision` with EXEC-defined byte source + hashing method), C9 oracle revision pinning — all implemented and verified. Any unmet trigger → `fail_closed`. **Scope bound (DA P1-3):** the validator validates **the one exemplar ruling's bindings only** and fails closed on that ruling; a **general or multi-fracture governance validator is §13-deferred** (building one is the platform-bootstrap drift FIB §14 names).

**Contract correctness:**
- **AC-10:** the re-frozen schema admits the governance fields formally (not comments); pre-re-freeze rulings remain valid under their original schema version but are not valid inputs to the retrofit contract.
- **AC-11:** `authority_status` carries `ratified | contested | provisional`; supersession via `superseded_by`; single-authority invariant is scoped: at most one active ratified `authoritative_site` per `(meaning, authority_scope)`.

## 5. Out of scope (FIB §8 / §13)

Control execution; CI enforcement; full ADR/SDLC corpus ingestion; automatic remediation-artifact generation; authority-site auto-assignment; any second fracture/domain; code-topology discovery; a durable multi-phase governance ledger; **a general/multi-fracture governance validator** (the exemplar validator is bounded to this one ruling — DA P1-3); everything out-of-scope in the base FIB. **D-6 recorded:** inline `e3` binding is a v0-containment choice only — no conclusion on permanent storage topology.

## 6. Data classification

**Operational / governance-integrity — no PII, no financial values, no runtime data.** No database storage; artifacts are version-controlled governance documents. The security surface is repository-artifact integrity (SEC-NOTE T8/T9), not casino-scoped RLS (N/A — no tables).

## 7. Feature Classification and Transport Selection

| Field | Value |
|---|---|
| `primary_classification` | **support_tooling** (decision-tree step-8 branch_no) |
| `secondary_classifications` | None |
| `authors_domain_fact` (ADM-4) | **false** — authors governance artifacts, not domain facts |
| `emits_projection_input` (ADM-5) | **false** |
| `requires_transactional_outbox` (ADM-6) | **false** |
| `consumes_outbox_events` (ADM-7) | **false** |
| `renders_financial_surface_values` (ADM-8) | **false** |
| `selected_transport` | **none_no_domain_transport** |
| `narrowest_valid_transport_justification` | Read-only; mutates no table, service, or event. The classification decision tree dead-ends at step 8 (branch_no): support/governance tooling with no applicable domain transport (mirrors EX-02's read/represent-only posture). |
| `rejected_mechanisms` | outbox (no projection input); RPC/BFF (no runtime write/read); UI (no surface). |
| `new surface/actor/integration/workflow` (ADM-9) | **true** — the amended ruling **schema** is a new governance surface |
| `fib_amendment_required` / reference (ADM-10) | The ratified **FIB-org-graph-governance-retrofit.md §6** is the amendment vehicle (the scope expansion is carried by the FIB, not by this PRD). |

> **Enum deviation (recorded — DA P2-2):** the PRD `primary_classification` enum has no `support_tooling` member. Per the standard's own step-8 branch_no outcome, this feature *is* support/governance tooling — recorded explicitly with `selected_transport: none_no_domain_transport` and the "why no domain transport applies" justification the standard requires. The standard's decision-tree outcome governs; the enum gap is a documented friction, not a mis-classification. **Standard-gap note filed:** recommend the classification standard add a `support_tooling` (governance-tooling) member to the PRD `primary_classification` enum so future governance-tooling PRDs don't recreate this deviation. Non-blocking; tracked for the standard owner (Architecture / Product Governance). **Non-precedent (DA P2-4):** this deviation is **local to PRD-094** and does **not** establish `support_tooling` as an accepted `primary_classification` enum value until the standard is formally amended. A future PRD may **not** cite PRD-094 as authority to bypass the enum; each such feature re-derives its own step-8 branch_no outcome and files its own recorded deviation.

## 8. Definition of Done

- [ ] AC-1…AC-11 all verifiable and green (schema/golden/negative fixtures + reconciliation).
- [ ] ADR-039 binding uses the corrected §D3 path.
- [ ] SEC triggers **C2/C5/C6/C9 implemented + verified by the exemplar build** per their trigger points (unchanged — still `fail_closed`); **C8 deferred on the record** per SEC-NOTE Disposition Amendment 1 (2026-08-12), with state-as-found recorded, the amendment cited, the re-runnable check script shipped, and no revisit trigger fired. The build-pipeline neither configures C8 nor claims it satisfied (DA P1-4).
- [ ] Human efficacy review accepts the ruling against RCA §5/§7 + base oracle.
- [ ] DA review passed (no unresolved P0).

## 9. Handoff

On `prd-approved`: `/build PRD-094`. The EXEC-SPEC realizes the mechanics (D-2/D-4/D-5/D-9 field schemas + emission + validator + fixtures) and the SEC triggers; feature-pipeline stops here.
