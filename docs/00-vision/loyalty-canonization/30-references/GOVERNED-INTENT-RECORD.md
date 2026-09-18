---
arc: loyalty-accrual-architecture-discovery
phase: 1
agent_role: governed-intent
evidence_class: A
date: 2026-09-17
status: working-evidence (FIB §8.1 — not a constitutional act)
worktree: /home/diepulp/projects/pt-2/trees/feat/org-graph @ ecc31747 (feat/org-graph)
authority: ../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md §6 (Class A), §7.1–§7.2, §9, §14 Phase 1, §18
brief: ../10-requirements/PHASE-1-RECON-BRIEF.md
---

# Governed Intent Record — what the harness says the system has already decided or constrained about Loyalty accrual

**Summary (5 lines).**
1. The live `semantic_mediation("stabilize loyalty accrual", seam_id="e3")` envelope is **byte-for-byte identical in content** to the H-1 freeze envelope (23/23 fields, 0 differing leaves); every validator is GREEN (golden 12/12, governance 0 err / 0 trig / 9 review, graph 17 organs / 22 E-numbered edges (34 total, 10 constitutional) / 8 fractures); the real Lane 2 case is still `suspended_for_human_gate`, 0 grants.
2. Governance has decided exactly one thing about accrual theo and withheld exactly one thing: ADR-039 D3 (materialize `computed_theo_cents` at close, `approved_conditional`) is the sole governing decision bound to `e3`, and the authoritative site for `loyalty-accrual-theo-basis` is `null` / `contested` with three human-decision triggers standing; the ratified Steward ruling names no site and forbids naming one downstream.
3. The graph's Loyalty representation is thin at the implementation layer: of the 12 accrual surfaces the FIB asks about, **6 have no node, edge, label or anchor at all** (`rpc_accrue_on_close` by name, `evaluate_session_reward_suggestion`, `rpc_get_player_ledger`, `rpc_snapshot_loyalty_liability`, `player_loyalty.current_balance`, the shift-report PDF liability section), 3 appear only inside free-text control-gap or claim strings (`lib/theo.ts`, `calculate_theo_from_snapshot`, `rpc_close_rating_slip`), and the SRM itself names **three** close-time materialization sites where the graph records one.
4. Every one of the 31 evidence anchors the graph carries on the Loyalty seam was checked in this worktree: 29 VERIFIED, 2 VERIFIED-WITH-DRIFT (the diagnosis `§5 (L-03)` anchor points at the disposition section while L-03 lives in §2; `player360-dashboard-service` is `declared / planned` while `services/player360-dashboard/` exists); 0 MISSING. HF-001 re-confirmed: `mint_points_rpc` appears in 0 code files and 59 governance files.
5. Governance is **silent** in three places that matter to this arc: the SRL contains zero loyalty/theo/accrual/points terms; the graph's `get_downstream_consumers(loyalty-service)` returns `[]` (Player 360 and the Measurement Layer are `derives` edges, not `consumes`); and no organ, edge, or invariant represents a balance projection, an outbox consumer, or a reporting consumer of loyalty facts — the three deferred slices are the only placeholders.

---

## A.0 Method and run provenance (Class A)

| Item | Value |
|---|---|
| Worktree HEAD | `ecc31747974aaaba6b64f2592b646381ecea4704` on `feat/org-graph` (uncommitted: ADR-068 draft, H-2 analysis, this arc's folder) |
| Interpreter | `tools/organism-graph/.venv/bin/python` (worktree-local venv; `README` §Lane 2 runtime) |
| Graph artifact | `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml` (`validate_graph.py:56-58`), `graph_version 0.1.0`, git blob `3276334b…`, sha256 `d0af404f…` — both digests match the steward ruling's `graph_artifact_sha` and the freeze record §2 L28 respectively (same file, two algorithms) |
| Loader | `tools/organism-graph/load_graph.py:47-104` — validate fail-closed, build frozen `nx.MultiDiGraph`, 47 nodes / 34 edges (10 constitutional) |
| Live SGSL call | `sgsl.assembler.semantic_mediation("stabilize loyalty accrual", seam_id="e3")`, serialized via `dataclasses.asdict()` (the shape `test_sgsl_assembler.py:268` uses) to scratchpad `e3-sgsl-envelope-live-2026-09-17.json` |
| Steward run | `.venv/bin/python steward_report.py` (default curated request) → scratchpad `steward_ruling_live.yaml`, 161 lines, exit 0 |
| Validators | `run_golden.py`, `validate_governance.py`, `validate_graph.py`, `load_graph.py` — all read-only, all exit 0 |
| Lane 2 read | `.venv/bin/python -m lane2.cli list-pending-gates` (read-only; no `grant-gate` / `deny-gate` / `emit_execution_intent` / `hand_off` invoked) |
| GitNexus (ELEVATED, brief rule 6 as rewritten 2026-09-17) | repo `pt-2`, index of `main` @ `6b8d9372` (2026-06-22; 49,340 nodes / 65,903 edges; reports "9 commits behind"). Coordinator-verified: the only application-code delta vs this worktree is loyalty-**printing** files; accrual / measurement / ledger / Player 360 / reporting / rating-slip TS is identical. Used: `context()` ×16, `cypher()` ×1 (IMPORTS of `lib/theo.ts`). **Every** result carried `epistemic: lower-bound` with the same two boundaries ("scope-extraction completeness was not recorded for this index"; "index predates convexEndpointFactory") and all six `causes` counters at 0 — i.e. no *known* missed callers, but completeness is unproven. SQL functions are not symbols and `.rpc('name')` calls are not edges; those stay grep-verified (A.5, A.6). See A.6a |
| Mutation | none — no graph edit, no Lane 2 write, no repository edit other than this file |

---

## A.1 Live SGSL semantic mediation vs the H-1 freeze envelope (Class A)

**Diff result:** live vs `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/00-authority/e3-sgsl-envelope-at-freeze.json` (sha256 `50ec7e5d…`, re-hashed 2026-09-17 and matching freeze record §3): **23 keys each, key sets equal, 0 differing leaves** (recursive dict/list comparison, order-insensitive). Expected none; none found. The freeze record's dated call (2026-09-14) and today's call (2026-09-17) return the same governed intent.

### The 23 envelope fields, governed value, plain meaning

| # | Field | Governed value (live = freeze) | What it means in plain language |
|---|---|---|---|
| 1 | `subject` | `stabilize loyalty accrual` | The curated v0 request label; the only subject the assembler maps to `e3` (`request_mapping: curated_v0`). |
| 2 | `seam_id` | `e3` | The one constitutional edge under examination: LoyaltyService consumes RatingSlipService. |
| 3 | `status` | `contested` | Top-level verdict of the briefing: authority over the meaning is not decided. |
| 4 | `affected_organs` | `[rating-slip-service, loyalty-service]` | Exactly two bounded contexts are in scope; no third organ is implicated. |
| 5 | `affected_edges` | `e3` (`consumes`, constitutional, arrow: consumer→producer, data flows RS→Loyalty) | The direction of intended fact flow is RatingSlip → Loyalty. |
| 6 | `affected_meanings` | `meaning-accrual-basis`, authors `[loyalty-service, rating-slip-service]`, `contested: true`, `classification: split_brain_fracture` | Two organs claim to author the same meaning; the graph classes this as a fracture, not legitimate dual authorship. |
| 7 | `implicated_invariants` | `[inv-01, inv-09]` | "one authored meaning has one owner" and "recovery ownership exists for every critical obligation" are the constitutional invariants violated. |
| 8 | `authority_state` | `authoritative_site: null`, `authority_status: contested`, `observation_status: ratified`; `authority_site_facts` = meaning `meaning-accrual-basis`, scope `loyalty-accrual-theo-basis`, 2 observed competing sites (`rpc_close_rating_slip` @ `20260307114918…:114-124`; `mint_points_rpc` @ `20260318131945…:270-276`), provenance RCA §5/§7, `ratified_by: null`, `superseded_by: null` | The *observation* that two sites exist is ratified (2026-08-12); the *authority* is not. No site is named; ADR-065 forbids inferring one. |
| 9 | `governance_state.governing_decisions` | one entry: `ADR-039`, anchor `§D3 — computed_theo_cents Materialized at Slip Close`, `normalized_effect: theo_materialized_at_close`, `lifecycle: approved_conditional` (verbatim `Approved (conditional — see Approval Conditions)`), `implementation_posture: [implemented @ 20260307114918:114-124, bypassed @ 20260318131945:270-276]` | The only decision governing this seam says "materialize theo at close"; it is implemented at close and bypassed at mint; it is not `Accepted` because its own Approval Condition 3 withholds that until SRM registration. |
| 9a | `governance_state.temporal_posture` | `live estimate -> settled movement` | The seam carries a forward-looking estimate that becomes a settled ledger movement (diagnosis L-07). |
| 9b | `governance_state.obligation_status` | `absent` | No declared obligation binds close to accrual. |
| 9c | `governance_state.failure_visibility` | `incomplete` | A failed accrual is not reliably visible. |
| 9d | `governance_state.recovery_owner` | `null` | Nobody owns recovery when accrual fails (violates `inv-09`). |
| 10 | `control_coverage` | 3 invariants: `inv-one-theo-authority` (2 required controls, 0 bound evidence, 2 gaps), `inv-durable-close-to-accrual-obligation` (4 required, 0 bound, 4 gaps), `inv-ledger-balance-conservation` (2 required, 1 bound [append-only RLS `20251213003000:224-236`], 2 gaps) | The three governance-level invariants for accrual and what would satisfy them; today only ledger immutability has any evidence bound, and it protects immutability, not conservation. |
| 11 | `constraint_findings` | one `note` from `ac3_authority_pin`: "authoritative_site is null — authority unresolved, as ADR-065 expects" | The validator confirms the null site is the *expected* state, not a defect. |
| 12 | `findings` | 7 typed findings: 3 `control_coverage` (2 `insufficient_evidence`, 1 `non_conformant`), 2 `implementation_posture` (`implemented` → `conformant`, `bypassed` → `non_conformant`), 2 `observed_competing_sites` (both `conformant` as observations) | The 7-state governed-uncertainty taxonomy applied: the mint-side bypass is the one non-conformant *implementation* posture; balance conservation is the one non-conformant *control*. |
| 13 | `boundary_limitations.known_fractures` | `[f-1, f-2]` | The two graph fractures attached to the seam (authority contested + regulation missing; gates A–E FAIL / `requires_architecture_decision`). |
| 14 | `boundary_limitations.observed_sibling_hazards` | `[e7, e10, e13, e17, e18]` | Five other edges with null `recovery_owner`; recorded as observations, explicitly *not* admitted as scope. |
| 15 | `human_decision_requirement` | `required: true`, `reason: requires_skill_judgment`, triggers `[contested_or_unratified_authority, frozen_decision_conflict, ownership_or_semantics_unestablished]` | A human must decide; all three ADR-064 triggers fire; the briefing names no expert route (HF-003). |
| 16 | `permitted_sdlc_routes` | `[ADR, investigation]` | The mechanically derived route *set*. `PRD` is never derived while authority is contested. |
| 17 | `required_sdlc_artifact` | `null` | Judgment-tier; the briefing cannot select. (The ratified Steward ruling selected `ADR`.) |
| 18 | `selected_route_reason` | `null` | Judgment-tier; deliberately empty. |
| 19 | `admissibility_decision` | `null` | Judgment-tier; deliberately empty. |
| 20 | `next_capability` | `null` | Advisory-only; nothing is scheduled. |
| 21 | `evidence` | 11 traversal strings (e3 consumes; two `authors` edges; `e3 -[fractures]-> f-1`; `f-1` violates `inv-01`, `inv-09`; loyalty fractures f-1, f-2; three `deferred_to` slices) | The exact graph walk that produced the briefing; verbatim from `query_governance`. |
| 22 | `derivation_provenance` | `capability: query_governance`, `graph_version 0.1.0`, `ruling_schema_version 0.1.0`, `request_mapping curated_v0` | Which primitive produced the source ruling and on what basis. |
| 23 | `derivation_record` | `capability_invoked: semantic_mediation`, `derivation_rule_id: DEC-094-4`, `rule_version 0.1.0`, `graph_version 0.1.0` | The assembler's own provenance stamp: facts read directly off the frozen `e3` block, no query-catalog wrapper. |
| — | `governance_axis` | `null` | Reserved field; not populated for this subject. |

**Interpretation for this arc (Class A):** the envelope constrains, it does not architect. It says: two organs, one contested meaning, one governing decision (ADR-039 D3) that is implemented on one side and bypassed on the other, three unmet invariants, a required human decision, and two lawful routes. It names no owner, no target shape, and no consumer beyond the deferred slices.

---

## A.2 Steward mechanical tier — live `steward_report.py` (Class A)

Ruling contract v0.1.0 (`STEWARD-RULING-SCHEMA-v0.yaml`, blob `06bfbfb5…` — matches the ruling's `ruling_schema_sha`). Tamper-evidence digests all reproduce in this worktree:

| Digest field | Emitted | Re-derived 2026-09-17 |
|---|---|---|
| `graph_artifact_sha` | `3276334b…` | `git hash-object D3LT-ORGANISM-GRAPH-v0.yaml` = `3276334b…` VERIFIED |
| `ruling_schema_sha` | `06bfbfb5…` | `git hash-object STEWARD-RULING-SCHEMA-v0.yaml` = `06bfbfb5…` VERIFIED |
| `oracle_rca_revision` | `466eaa2e…` | `git hash-object LOYALTY-DECAY-GENEALOGY-RCA.md` = `466eaa2e…` VERIFIED |
| `oracle_base_revision` | `43c9a4e4…` | `git hash-object SPLIT-BRAIN-DIAGNOSIS-loyalty.md` = `43c9a4e4…` VERIFIED |
| `governance_binding_sha` | `d419f610…` | computed by `validate_governance.py:185` against the live binding; validator GREEN |

### Mechanical facts (graph-sourced, identical to the envelope's relocated fields)

| Category | Governed value |
|---|---|
| Governing decisions | `ADR-039` §D3 only — `theo_materialized_at_close`, `approved_conditional`, posture `implemented` (close) / `bypassed` (mint) |
| Authority conflicts | `authority_status: contested`; `authoritative_site: null`; `observed_competing_sites: [rpc_close_rating_slip, mint_points_rpc]`; `find_meanings_with_multiple_authors` → exactly one meaning, `meaning-accrual-basis` |
| Sibling hazards | `e7` (Finance→MTL), `e10` (Player→Visit), `e13` (Measurement Layer), `e17` (finance_outbox), `e18` (loyalty_outbox) — the set of `find_edges_without_recovery_owner` minus `e3` itself |
| Human judgment sentinels (`requires_skill_judgment`) | 8 fields: `human_decision_reason`, `required_sdlc_artifact`, `selected_route_reason`, `admissibility.{decision, admitted_scope, explicit_exclusions, containment}`, `next_artifact` — all left as sentinels by the CLI, as designed |
| `human_decision_required` / `human_decision_trigger` | `true` / all three ADR-064 triggers |
| Control coverage | as envelope field 10 (three invariants; only `inv-ledger-balance-conservation` has bound evidence) |
| Evidence anchors | 2 migration anchors (`20260307114918:114-124`, `20260318131945:270-276`), 1 RLS anchor (`20251213003000:224-236`), RCA §4/§5/§7/Appendix, ADR-039 L4 + §D3 + Approval Condition 3 — verification in A.5 |
| Regulation scalars | `temporal_posture: live estimate -> settled movement`; `obligation_status: absent`; `failure_visibility: incomplete`; `recovery_owner: null` |

### Ratified judgment tier (the human-accepted governance ruling, 2026-08-13)

`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml:149-229`. Recorded here because it is the only place the containment boundaries are *decided* rather than sentinel'd:

| Field | Ratified value |
|---|---|
| `required_sdlc_artifact` | `ADR` (chosen from `[ADR, investigation]`) |
| `admissibility.decision` | `admit_with_containment` |
| `admitted_scope` (L198-204) | the `e3` / `meaning-accrual-basis` governance exemplar ONLY, as a diagnostic slice; "Admits no remediation of the fracture, no producer expansion, no consumer or surface migration, and no generalization" |
| `explicit_exclusions` (L205-209) | `player360-dashboard-service`, `deferred-issuance`, `deferred-liability`, `deferred-balance-projection` |
| `containment` (L210-225) | (1) no consumer connected to `loyalty_outbox` until the envelope is canonical (L-06); (2) no surface that recomputes point value client-side; (3) no third balance representation; (4) do not resolve contested authorship inside the Steward and name no site downstream (FIB §15; ADR-065:55); (5) fixture-scoped authority never serialized into the real graph (ADR-065:59); (6) sibling hazards are not prerequisites and no licence to widen; (7) no retrofit-FIB §13 expansion item on the strength of this ruling |
| `next_artifact` | `[ADR]` |

**Standing of these containments for this arc:** the successor FIB (§13) treats the `e3` framing as superseded for *site selection*, but this record makes no claim about which containments survive — that is a Phase 2/5 question (see "Observations"). They are reproduced verbatim so nobody has to re-read the ruling.

### Validators (read-only, all exit 0)

| Tool | Result |
|---|---|
| `run_golden.py` | **12/12** golden questions pass; read-only proof pass (no writers; frozen graph rejects mutation) |
| `validate_governance.py` | **GREEN: 0 error(s), 0 human trigger(s), 9 standing review obligation(s)** — all nine are C2.4 "semantic support cannot be mechanically established" reviews on the ADR-039 and RCA anchors, routed to the WS8 human review; none is a defect |
| `validate_graph.py` | **GREEN**: 17 organs, 22 E-numbered edges (e1–e22; the loader sees 34 edges, 10 constitutional), 8 fractures, Tier A + Tier B; note: `e18`, `e3` are *authority-ineligible* constitutional edges (confidence `unknown` / `disputed`; retained, not authority) |
| `load_graph.py` | GREEN: 47 nodes, 34 edges, frozen |

Checks the governance validator actually runs (`validate_governance.py:352-736`): lifecycle normalization (C2.x), `ac3_authority_pin`, digest-algorithm agreement, C6 digests, C9 oracle revisions, AC-4 route contract. It does **not** check that an anchor's *content* still says what the claim says — that is what A.5 below does by hand.

---

## A.3 Lane 2 case state (read-only; Class A)

`case-e3-2026-09-15T01:36:27+00:00`, seam `e3`, `case_status: suspended_for_human_gate`, `human_gate_decisions: []`, `prior_gate_decisions: 0`, `bound_checkpoint_id 1f1b0a5d-…`, basis `graph 0.1.0 / ruling schema 0.1.0`, `revalidation_acts: 1`, `divergence_at_last_act: false`, `invalidation_marks: []`. Required human claims: `decision, granted_by, rationale, selected_route`. One `ContradictionMark` over `theo_computation_site` between `site_observer@rpc_close_rating_slip` and `site_observer@mint_points_rpc`. `evidence_locator` reports **"no evidence cited"** for `inv-one-theo-authority` and `inv-durable-close-to-accrual-obligation`, and "present" for the ledger-RLS anchor and the four site/posture anchors.

This matches the freeze record §4 and the closure record §2 row 4: the case was neither granted nor advanced by the fail-close. It remains the only dynamic harness surface, and nothing in this arc has touched it.

---

## A.4 Organism-graph extraction — every Loyalty-seam node and edge (Class A)

Keyword filter (loyalty | accru | theo | rating slip | ledger | points | player360 | measurement | e3 | mint | snapshot | balance) over ids, labels and attributes matched 23/47 nodes and 30/34 edges; the tables below keep only those that carry accrual-relevant governance (organs whose only match was an unrelated word, e.g. `mtl-service`'s "optional rating_slip anchors", are listed once in the last row).

### Nodes

| id | type | owner / bounded context (SRM identity) | status / confidence | authority statement the graph makes | invariants / controls | evidence anchor |
|---|---|---|---|---|---|---|
| `rating-slip-service` | organ | Telemetry Context | `exercised` / explicit | authors `computed_theo_cents`, rating slip telemetry, pause intervals; **forbidden**: reward balances/points, monetary ledger, own player_id; temporal postures `open (live)`, `closed (settled telemetry)`; owns `rating_slip`, `rating_slip_pause`, `pit_cash_observation` | fractures `f-1` | SRM `L376-445` |
| `loyalty-service` | organ | Reward Context | **`fractured`** / explicit | authors loyalty movement, accrual settlement, redemption, promo issuance, valuation policy, liability snapshot; **forbidden**: gameplay telemetry, visit lifecycle, financial ledger fact; `prohibited_writers: recognition-service direct ledger mutation`; preserved memory `loyalty_ledger`, `player_loyalty`, `loyalty_liability_snapshot`; temporal postures live estimate / settled movement / current position; settlement boundaries base accrual, redemption; `failure_detection: incomplete`, `recovery_actions: incomplete` | fractures `f-1`, `f-2` | SRM `L449-491`; diagnosis §5 |
| `meaning-accrual-basis` | authored_meaning | (contested: both organs) | `disputed` | label "loyalty accrual basis / current balance"; `contested: true`; `l_codes [L-03]`; note: "authorship CONTESTED at the settlement boundary (not legitimate dual authorship)" | violated: `inv-01`, `inv-09` (via f-1) | diagnosis `§5 (L-03 …)` — see A.5 drift note |
| `store-loyalty-ledger` | memory_store | LoyaltyService | explicit | `loyalty_ledger (append-only)`; preserved by `loyalty-service`; regulated by `mech-loyalty-idempotency-key` ("the one live regulator on e3") | `inv-ledger-balance-conservation` (binding on e3) | SRM `L463-467`, `L465`, `L451` |
| `mech-loyalty-idempotency-key` | regulatory_mechanism | LoyaltyService | explicit | `loyalty_ledger.idempotency_key (partial unique)` | — | SRM `L465` |
| `mech-staff-auth` | regulatory_mechanism + actor | CasinoService (staff table) | explicit | `set_rls_context_from_staff` on every mutation boundary; authors no domain meaning | e19 `proven` | `20251229154020_adr024_loyalty_rpcs.sql` |
| `deferred-balance-projection` | deferred_slice | LoyaltyService | explicit | "balance projection" — a placeholder, no organ, no authority | explicit exclusion in ruling | diagnosis §5 |
| `deferred-issuance` | deferred_slice | LoyaltyService | explicit | "reward / promo issuance" | explicit exclusion | SRM `L449-491` |
| `deferred-liability` | deferred_slice | LoyaltyService | explicit | "loyalty liability snapshot" | explicit exclusion | SRM `L449-491` |
| `loyalty-service-promo` | suborgan | LoyaltyService | explicit | promo tables live inside Loyalty; "no separate service" | f-5 (vocabulary) | SRM `L449-491` |
| `player360-dashboard-service` | organ | Analytics (aggregation) | **`declared`** / explicit | read-only aggregation across Loyalty (+ promo); owns no tables; accepts `loyalty_ledger`, `promo_coupon`; **forbidden: all authorship**; note "declared / planned (PRD-052)" | f-5, f-6 | SRM `L119 ftn 7` — see A.5 drift note |
| `player-timeline-service` | organ | Analytics | `declared` | reads `loyalty_ledger` among all organs; forbidden: any source-fact authorship; "viability_unknown" | f-6 | SRM `L282-331` |
| `measurement-layer` | organ | Cross-Cutting Read Models (ADR-039) | `implemented` | authors correlation lineage view, rating coverage view; accepts `rating_slip`, `loyalty_ledger`; forbidden: authorship of any source fact; "not owned by any single service" | f-7; `inv-05` | SRM `L1095-1137` |
| `visit-service` | organ | Operational Session | `exercised` | authors `visit_kind` (accrual eligibility input via e4); forbidden: rewards | — | SRM `L335-373` |
| `casino-service` | organ | Foundational | `exercised` | policy/settings incl. `game_settings`; forbidden: reward ledger | f-7 | SRM `L140-186` |
| `inv-01` | invariant | — | explicit | "one authored meaning has one owner" | violated by f-1 | SRM `L1167-1187` |
| `inv-09` | invariant | — | explicit | "recovery ownership exists for every critical obligation" | violated by f-1 | SRM `L1167-1187` |
| `inv-05` | invariant | — | explicit | "derived surfaces retain provenance and completeness" | violated by f-3, f-7 | SRM `L1095-1137` |
| `f-1` | fracture | e3 / loyalty / rating-slip | explicit | "RS->Loyalty accrual: authority contested at settlement boundary; failure detection + recovery incomplete"; type "authority ambiguity + missing regulation"; `L-03, L-06, L-07` | inv-01, inv-09 | diagnosis §5 |
| `f-2` | fracture | loyalty-service | explicit | "Loyalty accrual gates A-E FAIL; verdict requires_architecture_decision"; note: "the 2026-06-26 audit does not exist and is NOT cited" | — | diagnosis §5 |
| `f-5`, `f-6` | fracture | player360 / timeline | explicit / inferred | PromoService vocabulary overload; latent provenance concentration once the read models are built | — | SRM ftn 7; `L282-331, L119` |
| matched but not accrual-bearing | `table-context-service`, `player-financial-service`, `mtl-service`, `shift-intelligence-service`, `mech-temporal-authority`, `d3lt`, `f-4`, `f-7`, `f-8`, `inv-06` | — | — | none of these mention loyalty, theo, points or the ledger in any authority statement; `shift-intelligence-service` lists no loyalty fact among `accepted_facts` | — | — |

### Edges

| id | from → to | type / constitutional | confidence | regulation (as the graph states it) | fractures | anchor |
|---|---|---|---|---|---|---|
| `e3` | loyalty-service → rating-slip-service | consumes / **yes** | **disputed** | `status: absent`; `authority_owner: contested`; `exchanged_meaning: rated-play telemetry (basis for theo-derived points)`; `recovery_owner: null`; transport `rating_slip_id FK + telemetry DTO; rpc at close`; idempotency `loyalty_ledger.idempotency_key`; `failure_detection: incomplete`; `recovery_mechanism: incomplete`; `ordering: accrual after close settlement`; `completion_condition: ledger movement written idempotently (failure-visibility unproven)`; plus the full `governance_binding` block (A.1 fields 8–10) | f-1, f-2 | SRM `L432-455, L482-488`; diagnosis §5; `20251229154020…` "ADR-024 accrual rpc" |
| `loyalty-service--authors-->meaning-accrual-basis` | — | authors / no | disputed | "Loyalty claims the accrual basis (reward side) — CONTESTED" | — | diagnosis §5 (L-03) |
| `rating-slip-service--authors-->meaning-accrual-basis` | — | authors / no | disputed | "RatingSlip claims the accrual basis (telemetry side) — CONTESTED" | — | diagnosis §5 (L-03) |
| `e4` | loyalty-service → visit-service | consumes / no | explicit | "visit_kind accrual eligibility | authority VisitService | DTO check | proven" | — | SRM `L335-373 (E4)` |
| `e18` | loyalty-service → d3lt | propagates / **yes** | **unknown** | `status: implemented_unproven`; `authority_owner: loyalty-service`; `exchanged_meaning: reward side effects`; `recovery_owner: null`; transport `outbox` | — | SRM `L449-491 (E18)` |
| `e21` | player360-dashboard-service → loyalty-service | **derives** / no | inferred | "reward history | authority LoyaltyService | read aggregation | DECLARED (planned)" | f-5, f-6 | SRM `L119 (E21, planned)` |
| `e13` | measurement-layer → d3lt | derives / yes | explicit | `status: partial`; `authority_owner: source organs`; `recovery_owner: null`; transport `security_invoker views` | f-7 | SRM `L1095-1137` |
| `e22` | player-timeline-service → d3lt | derives / no | inferred | UNION ALL view, planned | f-6 | SRM `L282-331` |
| `loyalty-service--preserves-->store-loyalty-ledger` | — | preserves / no | explicit | — | — | SRM `L451` |
| `mech-loyalty-idempotency-key--regulates-->store-loyalty-ledger` | — | regulates / no | explicit | "idempotency_key regulates ledger integrity (the one live regulator on e3)" | — | SRM `L465` |
| `loyalty-service--deferred_to-->{balance-projection, issuance, liability}` | — | deferred_to ×3 / no | explicit | placeholders only | — | SRM `L449-491`; diagnosis §5 |
| `f-1--violates-->inv-01`, `f-1--violates-->inv-09` | — | violates / no | explicit | "contested authorship violates 'one authored meaning has one owner'"; "null recovery-owner violates 'recovery ownership exists…'" | — | diagnosis §5 / §5 (L-06) |
| `e6`, `e8`, `e2` | finance / table-context / rating-slip ← rating-slip / visit | consumes / no | explicit / inferred | RatingSlip as producer to Finance (narrow `table_id` lookup, ADR-057) and TableContext (open-slip guard) | — | SRM `L376-445` |
| `e19` | mech-staff-auth → d3lt | regulates / yes | explicit | `proven`; `set_rls_context_from_staff()` via SET LOCAL | — | `20251229154020…` |

**Canned traversals run (Class A, `queries.py`):** `find_meanings_with_multiple_authors` → only `meaning-accrual-basis`; `get_downstream_consumers("loyalty-service")` → **`[]`**; `get_downstream_consumers("rating-slip-service")` → `[loyalty-service, player-financial-service, table-context-service]`; `find_edges_without_recovery_owner` → `[e10, e13, e17, e18, e3, e7]`; `get_deferred_slices("loyalty-service")` → the three deferred slices; `get_surfaces_rendering("meaning-accrual-basis")` → `[]` with the note "no surface nodes projected in v0 — known limitation, not a defect".

---

## A.5 Evidence-anchor verification (every anchor the graph carries on the seam)

Method: `sed -n` / `grep -n` in this worktree, 2026-09-17. "VERIFIED" = the anchor exists and its content says what the graph claims.

| Anchor (as the graph writes it) | Used by | Result | Note |
|---|---|---|---|
| `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:114-124` | competing site `rpc_close_rating_slip`; posture `implemented` | **VERIFIED** | L118 `v_theo := calculate_theo_from_snapshot(v_result, v_loyalty_snapshot)`; L119 `v_computed_theo_cents := GREATEST((v_theo * 100)::bigint, 0)`; L120-122 exception → `0`; L125 the discrepancy query written as a comment (the "articulated and not implemented" control gap) |
| `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276` | competing site `mint_points_rpc`; posture `bypassed` | **VERIFIED** (HF-001 shape) | L182 defines `public.rpc_accrue_on_close(`; L270 `v_theo := public.calculate_theo_from_snapshot(v_slip, v_loyalty_snapshot)`; L272-277 rounding from snapshot. `grep -rl mint_points supabase services app hooks lib components types` → **0 files**; `docs tools` → 59 files. Label = semantic identity; anchor = implementation referent |
| `supabase/migrations/20251229154020_adr024_loyalty_rpcs.sql` "ADR-024 accrual rpc" / "set_rls_context_from_staff" | e3, e19, mech-staff-auth | **VERIFIED** | L40 `CREATE OR REPLACE FUNCTION rpc_accrue_on_close(`; L70 `PERFORM set_rls_context_from_staff();` (and in `rpc_redeem` L319, `rpc_manual_credit` L511, `rpc_apply_promotion` L684, `rpc_reconcile_loyalty_balance` L840). Note: this is not the *latest* definition of `rpc_accrue_on_close` (that is `20260318131945:182`); the graph uses it as an ADR-024 provenance anchor, which still holds |
| `20251213003000:224-236` (append-only ledger RLS) | `inv-ledger-balance-conservation` bound evidence | **VERIFIED** | `20251213003000_prd004_loyalty_service_schema.sql` L225-235: `loyalty_ledger_deny_update` / `loyalty_ledger_deny_delete` `USING (false)` |
| `docs/80-adrs/ADR-039-measurement-layer.md` L4 frontmatter status | `decision_binding.lifecycle_source` | **VERIFIED** | L4 `status: "Approved (conditional — see Approval Conditions)"` — verbatim match (GF-001's C2.5 tamper check) |
| ADR-039 `§D3 — computed_theo_cents Materialized at Slip Close` | governing decision anchor | **VERIFIED** | L199 `### D3 — computed_theo_cents Materialized at Slip Close`; L44 decision list |
| ADR-039 Approval Condition 3 | normalization note | **VERIFIED** | L351 "ADR-039 status must not advance to "Accepted" until SRM registration is complete"; L294 same |
| `LOYALTY-DECAY-GENEALOGY-RCA.md` §4 / §5 / §7 / Appendix / Ratification Record (2026-08-12) | authority_site provenance, gap_source, observed_by | **VERIFIED** | L11 `## Ratification Record (2026-08-12)`; L100 §4 deep RCA; L137 §5 root cause; L157 §7 missing control class; L169 Appendix; L173 "Deep RCA: materialization `20260307114918:114-124,375-382`; mint-still-recomputes `20260318131945:270-276`" |
| `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` `§5 (L-03 current-balance multiple authors)` / `§5 (L-06)` / `§5` | meaning node, authors edges, f-1, f-2, violates edges, deferred-balance-projection | **VERIFIED WITH DRIFT** | §5 (L99 "Disposition (SIGP outputs)") *references* L-03/L-04, L-06, L-07 at L102 as containment items; the L-03 / L-06 / L-07 *definitions* are in §2 "Consolidated fracture register" at L55, L58, L59. The anchor resolves to a section that cites the codes, not the one that defines them. Content claim (dual authorship, S3, contained) holds |
| SRM `L376-445` (RatingSlip) · `L449-491` (Loyalty) · `L451` (Owns) · `L463-467`, `L465` (ledger columns / idempotency) · `L432-455, L482-488` (e3) · `L455` canonical stance · `L335-373` (Visit) · `L1095-1137`, `L1119-1123` (Measurement, Blocked) · `L282-331` (Timeline) · `L1167-1187` (cross-context rules) | organs, edges, invariants | **VERIFIED** (SRM v4.27.0, L4) | L376 `## RatingSlipService (Telemetry Context)`; L449 `## LoyaltyService (Reward Context)`; L451 `**Owns**: player_loyalty, loyalty_ledger, loyalty_outbox, promo_program, promo_coupon, loyalty_valuation_policy, loyalty_liabil…`; L465 `idempotency_key | UNIQUE (partial) | Prevents double-spend`; L455 "Loyalty is the sole source of truth for rewards. RatingSlip stores telemetry only."; L482 visit-kind filter; L1171 row `LoyaltyService | RatingSlipService | rating_slip_id FK, telemetry DTOs`; L1183 `Measurement Layer | LoyaltyService | loyalty_ledger via measurement_audit_event_correlation_v` |
| SRM `L119 ftn 7` (Player360Dashboard) | organ, e21 | **VERIFIED WITH DRIFT** | L119 row exists, "read-only aggregation across LoyaltyService + PromoService". Graph status `declared / planned (PRD-052)`; the worktree has `services/player360-dashboard/{crud,dtos,index,keys,mappers,schemas}.ts` reading `player_loyalty` (crud.ts:118) and `loyalty_ledger` (crud.ts:354, 406) and importing `calculateTheoFromDuration` from `@/lib/theo` (crud.ts:21). The graph's *status* lags implementation reality; its *authority statement* (forbidden: all authorship) is unaffected. Implementation detail belongs to the downstream agent |
| SRM `L449-491 (E18)` loyalty_outbox | e18 | **VERIFIED** | L451 lists `loyalty_outbox` among owned tables |
| graph sidecar L691-707 (`authoritative_site: null`, two `site:` lines at L694, L703) | HF-001 re-derivation | **VERIFIED** | as HF-001 states |

Totals: 31 anchors examined (counting each distinct `path:anchor` once) — **29 VERIFIED, 2 VERIFIED WITH DRIFT, 0 STALE-content, 0 MISSING.**

---

## A.6 Coverage gaps — implementation surfaces the graph does not represent (FIB §7.2: missing representation is itself evidence)

All 12 surfaces confirmed to exist in the worktree by grep before listing. "Graph" = any node id, edge id, label, attribute, or governance-binding string in `D3LT-ORGANISM-GRAPH-v0.yaml`; "SRM" = any mention in `SERVICE_RESPONSIBILITY_MATRIX.md` v4.27.0.

| # | Surface (exists at) | In graph as a node/edge? | Named anywhere in the graph? | In SRM? | Governed-intent status |
|---|---|---|---|---|---|
| 1 | `lib/theo.ts` (exports `calculateTheo`, `calculateTheoFromDuration`, `calculateTheoPerHour`, `calculatePointsFromTheo`, `calculateSessionRewards`; L67-204) | **no** | only in a control-gap string: "No shared golden vectors bind lib/theo.ts to calculate_theo_from_snapshot" (sidecar L646) | **no** | Governance knows it as a *control gap*, not as a site, producer, or consumer. E-01 (freeze record §13) ruled it "disclosed" for the closed experiment |
| 2 | `calculate_theo_from_snapshot` (latest `20251227170840_harden_accrual_json_casting.sql`; search_path fix `20260403202628`) | **no** | in claim strings (sidecar L606, L621, L646, L708) as the shared function both sites call | yes, L404 ("Deterministic theo in cents via `calculate_theo_from_snapshot`") | Governance treats it as a mechanism both sites use; it has no authority statement of its own |
| 3 | `rpc_close_rating_slip` → `computed_theo_cents` (latest `20260307114918…`) | **no node**; appears as competing-site *label* and posture anchor | yes (sidecar L606, L694); `computed_theo_cents` is an authored meaning of `rating-slip-service` (L148) | yes, L404-405, L420, **L1114**: "Materialized at close by `rpc_close_rating_slip`, **`rpc_move_player`, `rpc_start_or_resume_visit`**. Immutable post-close." | **SRM names three materialization sites; the graph records one.** Graph and SRM are both Class A and they disagree on the count of close-time producers |
| 4 | `rpc_accrue_on_close` (latest `20260318131945…:182`) | **no node**; present only as the anchor behind the label `mint_points_rpc` | **never by name** (0 hits) | **no** (0 hits) | HF-001. Neither Class A artifact names the function that mints points |
| 5 | `loyalty_ledger` (`types/database.types.ts:1176`) | **yes** — `store-loyalty-ledger` | yes | yes, L451, L463-467 | Represented; governed as append-only memory preserved by Loyalty, regulated by the idempotency key; balance-conservation control non-conformant |
| 6 | `player_loyalty.current_balance` (`types/database.types.ts:2122`; column `current_balance: number`) — name verified | **no** (`player_loyalty` appears once, sidecar L172, as `preserved_memory`; `current_balance` 0 hits) | the meaning node's *label* says "…/ current balance"; `deferred-balance-projection` is a placeholder | no (`current_balance` 0 hits; `player_loyalty` owned, L451) | The cached balance — diagnosis L-03, register `loyalty_balance_cache: aggregate_split_brain` — has **no governed representation** beyond a deferred slice and a label fragment |
| 7 | `rpc_snapshot_loyalty_liability` (`20260307115101…`; schema `20260307114452…`) | **no**; `deferred-liability` slice + `loyalty_liability_snapshot` in `preserved_memory` | no (0 hits) | yes, L480, L1117 | Governance: explicit exclusion of the ruling; SRM registers it as Loyalty-owned idempotent UPSERT (ADR-039) |
| 8 | `loyalty_outbox` (`20251109214028…`; `types:1317`) | **yes** — edge `e18` (`implemented_unproven`, confidence `unknown`, authority-ineligible per `validate_graph`) | yes (sidecar L879, L884) | yes, L451 | Represented as propagation with **null recovery owner**; ruling containment (1): no consumer until the envelope is canonical |
| 9 | `evaluate_session_reward_suggestion` (`20251213010000_prd004_loyalty_rpcs.sql`; `services/loyalty/crud.ts`, `mappers.ts`) | **no** | no | **no** | Entirely ungoverned by graph and SRM |
| 10 | `rpc_get_player_ledger` (`services/loyalty/crud.ts`, `mappers.ts`; integration test `services/security/__tests__/rls-context.integration.test.ts`) | **no** | no | **no** | Entirely ungoverned by graph and SRM |
| 11 | Player 360 loyalty read path (`services/player360-dashboard/crud.ts:21,118,354,406`) | **organ exists** (`player360-dashboard-service`, `declared`) + `e21` `derives` (planned) | yes, as a *planned* read aggregation | yes, L119 (footnote 7) | Represented, but as *declared/planned* and as `derives`, so it is invisible to `get_downstream_consumers`; explicit exclusion of the ruling; `f-5` PromoService vocabulary |
| 12 | Shift-report PDF loyalty liability (`services/reporting/shift-report/pdf/sections/loyalty-liability.tsx`; `components/reports/shift-report/sections/loyalty-liability.tsx`; `components/measurement/measurement-reports-dashboard.tsx`) | **no**; `shift-intelligence-service` lists no loyalty fact; no reporting organ | no | SRM mentions shift reports only as an *email delivery* concern (L936, L950, L959-960, EmailService) | **No Class A artifact says a report renders loyalty liability.** Unrepresented consumer |

**Also unrepresented (found while verifying):** the Reward-row tables `reward_catalog`, `reward_price_points`, `reward_entitlement_tier`, `reward_limits`, `loyalty_valuation_policy` (SRM L115, L451) have no graph node or attribute; the five other loyalty RPCs in `20251229154020…` (`rpc_redeem`, `rpc_manual_credit`, `rpc_apply_promotion`, `rpc_reconcile_loyalty_balance`, `rpc_issue_mid_session_reward` per SRM L432) have no graph mention; the register's `producer_mid_session: dead_candidate` and `loyalty_reversal_rpc: absent` have no graph counterpart.

**Summary of the gap shape:** the graph is a *constitution mirror* (its own header L6: "FULL-CONSTITUTION MIRROR, not the RS->Loyalty slice") — it represents organs, meanings, invariants and one bound edge, and by design projects **no surface nodes** (`get_surfaces_rendering` note). Everything at the RPC / TypeScript / projection / report layer is either an anchor string or absent. For this arc that means the graph can tell Phase 2 *who may author what* and *which invariants bind*, and cannot tell it *who consumes what today*.

### A.6a Actual TypeScript callers of each surface (GitNexus `context()`, elevated per brief rule 6; Class B evidence cited inside a Class A record for the coverage comparison only)

Read this table as: *what the organism graph says* (left) vs *who actually calls the surface in TS* (right). Every GitNexus row is `epistemic: lower-bound` (boundaries as in A.0; `causes` all 0). Where GitNexus's incoming set is empty at a `services/*/index.ts` factory wrapper, the next hop was taken by `grep -n` in this worktree and is marked `[grep]`; those `service.x(...)` calls through the factory object are **not** CALLS edges in the index.

| Surface | Graph representation | GitNexus symbol (uid) | Incoming callers (GitNexus, `lower-bound`) | Next hop `[grep]` where GitNexus stops |
|---|---|---|---|---|
| `lib/theo.ts` | control-gap string only | `Function:lib/theo.ts:calculateTheoFromDuration` (L101-114) | `lib/theo.ts:calculateSessionRewards`; **`services/player360-dashboard/crud.ts:getPlayerSummary`** | — |
| | | `Function:lib/theo.ts:calculateTheo` (L67-80) | `calculateTheoFromDuration` only | — |
| | | `Function:lib/theo.ts:calculatePointsFromTheo` (L158-190) | `calculateSessionRewards` only | — |
| | | `Function:lib/theo.ts:calculateTheoPerHour` (L123-131) | `calculateSessionRewards` only | — |
| | | `Function:lib/theo.ts:calculateSessionRewards` (L204-219) | **none** (`incoming: {}`) | `[grep]` `calculateSessionRewards` outside `lib/theo.ts` in `app components hooks services lib` → **0 hits**. The only production caller of anything in `lib/theo.ts` is Player 360's `getPlayerSummary` |
| | | Cypher `IMPORTS -> File lib/theo.ts` | **exactly one importer: `services/player360-dashboard/crud.ts`** (row_count 1) | — |
| `rpc_accrue_on_close` (label `mint_points_rpc`) | anchor only | `Function:services/loyalty/crud.ts:accrueOnClose` (L212-244; wraps `supabase.rpc('rpc_accrue_on_close')` at L217) | `services/loyalty/index.ts:accrueOnClose` (L247) → its own incoming is `{}` | `[grep]` `app/api/v1/loyalty/accrue/route.ts:49` (`service.accrueOnClose(input)`); HTTP client `services/loyalty/http.ts` `accrueOnClose` used by `hooks/loyalty/use-loyalty-mutations.ts:62` and `hooks/rating-slip-modal/use-close-with-financial.ts:134` (pre-ADR recon §3 also names `use-move-player.ts:289`; not re-grepped here) |
| `rpc_close_rating_slip` | competing-site label | `Function:services/rating-slip/crud.ts:close` (L284-313; `supabase.rpc('rpc_close_rating_slip')` at L289) | **`services/rating-slip/crud.ts:move`** (the move path calls close in TS); `services/rating-slip/index.ts:close` (L303) → incoming `{}` | `[grep]` `app/api/v1/rating-slips/[id]/close/route.ts:68` (`service.close`); `services/rating-slip/http.ts:158 closeRatingSlip` used by `hooks/rating-slip-modal/use-close-with-financial.ts:124` and `hooks/rating-slip/use-rating-slip-mutations.ts:137` |
| `evaluate_session_reward_suggestion` | absent | `Function:services/loyalty/crud.ts:evaluateSuggestion` (L404-439) | `services/loyalty/index.ts:evaluateSuggestion` (L251-252) → `{}` | `[grep]` `app/api/v1/loyalty/suggestion/route.ts:43`; `app/api/v1/rating-slips/[id]/modal-data/route.ts:82` (`.catch(() => null)`) |
| `rpc_get_player_ledger` | absent | `Function:services/loyalty/crud.ts:getLedger` (L515-560; rpc at L532) | `services/loyalty/index.ts:getLedger` (L255) → `{}` | `[grep]` `app/api/v1/loyalty/ledger/route.ts:43` |
| `player_loyalty.current_balance` read | deferred slice + label fragment | `Function:services/loyalty/crud.ts:getBalance` (L452-503) | **`services/loyalty/crud.ts:issueComp`**; `services/loyalty/index.ts:getBalance` (L253-254) → `{}` | `[grep]` `app/api/v1/loyalty/balances/route.ts:47`; `app/api/v1/players/[playerId]/loyalty/route.ts:47`; `app/api/v1/rating-slips/[id]/modal-data/route.ts:80` |
| Player 360 loyalty read path | organ `declared`, `e21` planned | `Function:services/player360-dashboard/crud.ts:getPlayerSummary` (L85-302) | `hooks/player-360/use-player-summary.ts:queryFn`; `hooks/player-360/use-player-eligibility.ts:queryFn`. Outgoing includes `lib/theo.ts:calculateTheoFromDuration`, `mappers.ts:extractTheoSettings`, `parseLoyaltyData`, `mapToRewardsEligibility`, `mapToSessionValue` | — |
| | | `Function:services/player360-dashboard/crud.ts:getWeeklySeries` (L316-383; reads `loyalty_ledger` at crud L354) | `hooks/player-360/use-player-weekly-series.ts:queryFn` | — |
| | | `Function:services/player360-dashboard/crud.ts:getRewardHistory` (L395-495; reads `loyalty_ledger` L406, `promo_coupon` L424) | **none** (`incoming: {}`) | `[grep]` only re-exported at `services/player360-dashboard/index.ts:67`; no route or hook caller found in `app hooks services` |
| Shift-report loyalty liability | absent | `Function:services/reporting/shift-report/pdf/sections/loyalty-liability.tsx:LoyaltyLiabilityPdf` (L19-68) | `services/reporting/shift-report/pdf/template.tsx:ShiftReportPdf` | — (data comes via `services/reporting/shift-report/assembler.ts` / `dtos.ts`, which mention `loyalty_liability` `[grep]`; the SQL side is for the downstream agent) |
| | | `Function:components/reports/shift-report/sections/loyalty-liability.tsx:LoyaltyLiability` (L21-102) | `components/reports/shift-report/shift-report-document.tsx:ShiftReportDocument` | — |

**What the caller enumeration adds to the Class A comparison (facts, no judgment):**
- The graph's `player360-dashboard-service` (status `declared`, `e21` "DECLARED (planned)") has, in the index and the worktree, two hook callers, three service functions, and the **sole** import of `lib/theo.ts` — the drift noted in A.5 is not cosmetic; it is the one place a TS theo computation reaches a user surface.
- Three of the five `lib/theo.ts` exports (`calculateSessionRewards`, `calculatePointsFromTheo`, `calculateTheoPerHour`) have **no caller outside the file** (GitNexus `lower-bound` + grep 0). The envelope's control gap names the *file*; the callable surface actually reached is one function, `calculateTheoFromDuration`, via `getPlayerSummary`.
- `rpc_close_rating_slip` is reached in TS from **two** service paths (`close` and `move`), consistent with SRM L1114's multi-site materialization statement (HO-4) and inconsistent with the graph's single-site record.
- `getRewardHistory` — the function that reads `loyalty_ledger` for reward history, the very thing `e21` describes — has no route or hook caller in the index or worktree. Governance describes a planned consumer; the code has an unreached one.
- The two surfaces governance is silent on (`evaluate_session_reward_suggestion`, `rpc_get_player_ledger`) each have live route handlers (`/api/v1/loyalty/suggestion`, `/api/v1/loyalty/ledger`) plus, for suggestion, a swallowed-error call in the rating-slip modal-data route.

---

## A.7 Where governance is silent (Class A — silence as evidence)

| Silence | Evidence | Why it matters to Phase 2 |
|---|---|---|
| **SRL has no loyalty terms.** | `grep -ci "theo\|accru\|loyalty\|points" docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` → **0** (file is 328 lines; Rule 4 "No consumer re-derivation" at L144). | The term "theo", "accrual basis", "points", "balance" have never been semantically admitted. ADR-068 draft lists "SRL admission of the theo basis term" as a deferred obligation. Any responsibility model Phase 2 derives has no SRL vocabulary to inherit |
| **No downstream consumer of Loyalty is a `consumes` edge.** | `get_downstream_consumers("loyalty-service")` → `[]`; e21 (Player 360) and e13 (Measurement) are `derives`; e18 is `propagates` to the organism | The graph cannot answer "who depends on accrual facts" — the consumer map is entirely Class B work |
| **No graph representation of the balance cache, the outbox consumer side, or any report.** | A.6 rows 6, 8, 12 | The three FIB §9 "downstream" concerns (balance derivation, event/outbox consumers, reporting) are ungoverned |
| **`e3.regulation.recovery_owner: null`, `obligation_status: absent`.** | envelope field 9b-9d; `find_edges_without_recovery_owner` includes e3 | Governance has *not* said who recovers a closed-unaccrued slip; `inv-09` is violated on the record |
| **No decision beyond ADR-039 D3 is bound to the seam.** | `governing_decisions` has one entry; ADR-019 D1/D2 are cited only inside RPC comments (pre-ADR recon §5) and are not in the binding | ADR-019's "deterministic accrual from policy snapshot" is governed *intent by citation*, not a graph-bound decision; the adr-corpus agent should record its standing |
| **`f-2` says the accrual audit "does not exist".** | sidecar node `f-2` note: "the 2026-06-26 audit does not exist and is NOT cited"; `find docs -name "LOYALTY-ACCRUAL-AUTHORITY-AUDIT*"` → none; `git log --all --diff-filter=A -- '*LOYALTY-ACCRUAL-AUTHORITY-AUDIT*'` → no commit ever added it | The brief (§7), the freeze record §5, and the closure record §5 all cite "accrual audit (L-16..L-21)" as if it were a file. **It is not in the worktree or in git history.** Its findings survive only as the agent-memory summary and as `f-2`'s label ("gates A-E FAIL; verdict requires_architecture_decision"). Class A claim about it: unverifiable |

---

## A.8 Harness field findings carried in (from `E3-EXEC-EXPERIMENT/90-status/HARNESS-FIELD-FINDINGS.md`)

| id | One-line finding | Why it matters to THIS arc |
|---|---|---|
| HF-001 | Graph site labels are semantic identity chosen at ratification; the evidence anchor carries the implementation referent (`mint_points_rpc` → `rpc_accrue_on_close` at `20260318131945:270-276`). | Every graph consumer in Phases 1–5 must resolve sites by anchor, not label. Re-verified today (A.5). Also implies the graph cannot be grepped for function names to find governed sites |
| HF-002 | Gate density exceeded authority density: assurance activities (baseline, recon) were treated as human authority transitions. | The successor FIB §8 is built on this: Phase 1 has no human gate; assurance is automated. This record is an assurance artifact, not an authority act |
| HF-003 | The harness detects a human decision but neither routes it (`next_capability: null`) nor records it (no field for the decided owner; contradiction adjudicated by *any* grant; `ExecutionIntent.scope` carries no ADR ref). | Re-observed live today: envelope field 15/20. When Phase 5's human ratifies a target architecture, nothing in SGSL/Lane 2 can hold that decision until a graph delta — the ratification will live in prose |
| HF-004 | Graph/ADR temporal mismatch: a decision can be ratified while the graph still says `contested` until a Phase 4-style delta. | Any Phase 2–5 reader of `authority_status` must know it is a *lagging* field; it must not be used as a pass predicate for the arc's own progress |
| HF-005 | `lead-architect` intake is not harness-aware (defaults conflict with decision-only ADRs on governed seams; per-invocation brief needed; permanent integration reverted `f01259c7` → `19f65d39`). | FIB §7.5 makes the Lead Architect the synthesizer of the target architecture; the same intake gap applies and the same bounded-brief workaround is the only ratified remedy |
| GF-001 | `validate_governance.py` C2.5 requires ADR-039's *verbatim* status string; back-annotating a partial supersession turns the `e3` binding RED. | If Phase 5 reclassifies or supersedes ADR-039 D3, the supersession must be recorded in the new ADR's text, with ADR-039 back-annotation deferred to the graph-delta step, or the harness will report a false failure |

Preserved experimental event: **E-01** (freeze record §13) — `lib/theo.ts` was disclosed by the frozen envelope; ruled "accept as disclosed". For this arc it is simply a fact: the envelope names the file only in a control-gap string.

## New harness observations (feeds FIB §15.2 "Harness findings")

| id (provisional) | Observation | Class of harness behaviour |
|---|---|---|
| HO-1 | **Envelope stability across a direction change.** The live envelope is content-identical to the 2026-09-14 freeze despite three days of governance activity (H-2 analysis, ADR-068 draft, arc fail-close, new FIB). This is correct by design (static authority; graph untouched) and is the strongest available evidence that no Class C artifact leaked into Class A during the closed experiment. | helped — separation held |
| HO-2 | **The graph is a constitution mirror, not a system map, and says so** (sidecar L6; `get_surfaces_rendering` note). Six of twelve accrual surfaces are absent and three appear only as free-text strings inside `control_gaps` / `claim`. A consumer that wants "what depends on accrual" gets `[]`. The FIB §9 downstream survey cannot be seeded from the harness at all. | lacked coverage — by design, but the gap is now load-bearing |
| HO-3 | **Free-text carriage of implementation names.** `lib/theo.ts` and `calculate_theo_from_snapshot` reach the envelope only through prose fields (`control_gaps[1]`, `claim`). E-01 shows this can leak a measurable fact; A.6 shows it also means those surfaces have no type, owner, or posture — they are neither governed nor ungoverned, just mentioned. | preserved semantics ambiguously |
| HO-4 | **Graph vs SRM disagreement on producer count.** SRM L1114 names `rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit` as materializers of `computed_theo_cents`; the graph's `observed_competing_sites` names only `rpc_close_rating_slip`. Both are Class A. The graph mirrors the *constitution* (SRM v4.x at 2026-07-07) but not this SRM row; `validate_governance` cannot detect it because it validates anchors, not coverage. | lacked coverage / stale-relative-to-SRM |
| HO-5 | **`derives` edges are invisible to the consumer traversal.** `get_downstream_consumers` walks only `consumes`; Player 360 (`e21`) and Measurement (`e13`) are `derives`. The graph *does* know two Loyalty readers and the canned query hides them. Cheap to note; not a fix request. | over-constrained query semantics |
| HO-6 | **The accrual audit is cited as a file by four governance-adjacent documents and exists in none of git.** `f-2`'s own note is the only Class A text that says so. The harness carried the *absence* correctly; the surrounding documents did not. | helped — the graph was the honest record |
| HO-7 | **Validator review obligations are stable and non-blocking (9/9 C2.4).** All nine are "human must confirm anchor X supports claim Y". This record performed that confirmation by hand for the seam (A.5). The harness has no channel to *record* that a review obligation was discharged, so the count will remain 9 regardless. | lacked a closure path for assurance work |
| HO-8 | **Steward mechanical run reproduces all five digests from the worktree.** Tamper-evidence on graph, schema, binding, and both oracles is live and correct at HEAD `ecc31747`. | helped |
| HO-9 | **GitNexus (elevated) stops at the service-factory boundary.** Every `services/*/index.ts` wrapper (`accrueOnClose`, `getLedger`, `evaluateSuggestion`, `getBalance`, `close`) reports `incoming: {}`; the real callers are route handlers and hooks invoking `service.x(...)` on a factory-returned object, which the index does not resolve as CALLS edges (all `causes` counters 0, so the index does not *know* it missed them). Combined with the SQL-not-a-symbol rule, the seam's most important hop — HTTP route → service factory → `.rpc('rpc_accrue_on_close')` → SQL — is invisible to the index at both ends. Grep remains load-bearing for exactly the accrual path this arc is about. Recorded as a tooling boundary, not a defect; the coordinator's elevation ruling already excludes SQL. | lacked coverage at the factory + RPC hops |

---

## A.9 Prior-evidence re-verification (brief §7)

| Prior doc / claim | Cited as | Status 2026-09-17 |
|---|---|---|
| `E3-PRE-ADR-RECONNAISSANCE.md` §1 two producer sites; §3 callers; §4 invariants; §5 prior decisions; §6 what the human must decide | `[prior: E3-PRE-ADR-RECON §1–§6]` | §1 sites and anchors **VERIFIED** (A.5). §3 callers **VERIFIED 2026-09-17** for `services/rating-slip/crud.ts:289`, `services/loyalty/crud.ts:217`, `app/api/v1/loyalty/accrue/route.ts:49`, `hooks/loyalty/use-loyalty-mutations.ts:62`, `hooks/rating-slip-modal/use-close-with-financial.ts:134` (A.6a; GitNexus + grep); `use-move-player.ts:289` and the mapper/index line numbers **NOT RE-VERIFIED (not re-grepped)**. §4 `chk_closed_slip_has_theo` — **NOT RE-VERIFIED (Class B; upstream agent's scope)**. §5 "The Steward refused to name a site; routed to ADR" **VERIFIED** (ruling L163, L196-229) |
| `E3-BASELINE-FREEZE.md` §3 envelope sha `50ec7e5d…`, `status contested`, routes `[ADR, investigation]`; §4 case state; §5 contradiction; §8 containment | `[prior: E3-BASELINE-FREEZE §3–§8]` | **VERIFIED** — sha re-hashed; envelope diff 0; case still suspended; containment text matches ruling L210-225. §5's "L-16..L-21 (accrual audit)" — **NOT RE-VERIFIED (file absent, A.7)** |
| `H-2-AUTHORITY-CANDIDATE-ANALYSIS.md` (Candidates A / B / Shape C) and `ADR-068` draft (`status: Proposed`, `authority.authoritative_site: null`, retained "as non-ratified evidence of a superseded framing") | `[prior: H-2 analysis §3; ADR-068 §Status]` | **VERIFIED as evidence only** — ADR-068 L1-24 frontmatter and status block read; decision section blank; FIB §13 forbids it constraining the target. Not used to classify anything below |
| `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` L-03 (balance cache S3), L-06 (outbox S4), L-07 (theo snapshot S3), §5 containment | `[prior: DIAGNOSIS §2, §5]` | **VERIFIED** at L55, L58, L59, L99-104 (blob `43c9a4e4…` = `oracle_base_revision`) |
| `LOYALTY-DECAY-GENEALOGY-RCA.md` §4 Fracture A/B, §5 root cause, §7 missing control class, Appendix anchors, Ratification Record 2026-08-12 | `[prior: RCA §4, §5, §7, App.]` | **VERIFIED** (blob `466eaa2e…` = `oracle_rca_revision`) |
| `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` loyalty rows: `producer_accrual` (`rpc_accrue_on_close`, `ledger_only`, disposition `emit_outbox_same_txn`, S4), `loyalty_ledger` (`canonical`), `loyalty_balance_cache` (`aggregate_split_brain`, S3), `producer_mid_session` (`dead_candidate`), `loyalty_reversal_rpc` (`absent`) | `[prior: REGISTER L140-147]` | **VERIFIED** as the register's *statements*; none of these dispositions is bound into the graph or the ruling (A.7) |
| SRM Loyalty / RatingSlip / Player360 sections | `[prior: SRM v4.27.0]` | **VERIFIED** at the lines in A.5; SRM is `4.27.0` (L4, L38) |
| `agentic-harness-authority` skill claims used here: (a) "the live graph is still `0.1.0`" — **VERIFIED** (`load_graph.py` output); (b) "standing harness `run_golden.py` 12/12, `validate_governance.py` 0 err / 0 trig / 9 review" — **VERIFIED**; (c) "Lane 2 case `case-e3-2026-09-15T01:36:27+00:00` … Not granted" — **VERIFIED**; (d) "ADR-068 is drafted only after the human decides" — **STALE** (the draft exists, `Proposed`, drafted 2026-09-16 under the H-2 directive; HF-005 already records this skill statement as superseded); (e) "the assembled envelope (23 fields)" — **VERIFIED** (23 keys) | `[skill: agentic-harness-authority]` | 4 verified, 1 stale, as noted |

---

## Provisional classification table (FIB §9 taxonomy; Class A reasons only)

"Class A reason" means the classification is derived from what governance *states*; where governance states nothing, the class is `unknown — requires adjudication` and the reason says so. Phase 5 may reclassify.

| Surface | Location anchor (worktree) | Provisional class | Reason (one sentence, from governance) | Prior-doc cross-ref |
|---|---|---|---|---|
| `rpc_close_rating_slip` → `computed_theo_cents` | `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:114-124`; SRM L404, L1114 | `unknown — requires adjudication` | Graph: observed competing site under a `contested` authority with `authoritative_site: null`; ADR-039 D3 governs it as *materialized for measurement*, not as the accrual basis; SRM L1114 adds two more materializers. | RCA §4 Fracture A; pre-ADR recon §2.1; H-2 Candidate A (evidence only) |
| `mint_points_rpc` label → `rpc_accrue_on_close` | `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:182,270-276` | `unknown — requires adjudication` | Graph: the other observed competing site; posture `bypassed` against ADR-039 D3; not named by SRM or graph; authority withheld (ADR-065). | HF-001; RCA §4; H-2 Candidate B (evidence only); register `producer_accrual` |
| `calculate_theo_from_snapshot` | `20251227170840_harden_accrual_json_casting.sql` (latest def.); SRM L404 | `subordinate computation` | Governance names it only as the shared mechanism both sites call and as one leg of a missing golden-vector control; it carries no authority statement and no organ authors it as a meaning. | pre-ADR recon §1; H-2 Shape C (evidence only) |
| `lib/theo.ts` | `lib/theo.ts:67-204` | `unknown — requires adjudication` | Governance knows it solely as a control gap ("no shared golden vectors bind lib/theo.ts to calculate_theo_from_snapshot"); no organ, edge, SRM row, or SRL term says what it is. | E-01; HO-3 |
| `computed_theo_cents` (column) | `types/database.types.ts:2595`; SRM L404-405, L1114 | `unknown — requires adjudication` | Graph lists it as an authored meaning of `rating-slip-service` ("deterministic theo at close"), yet the meaning that consumes it is `contested`; SRM calls it "set once at close, immutable" with a `NOT VALID` check — governed as a column, not as the accrual basis. | ADR-039 D3; pre-ADR recon §4 |
| `loyalty_ledger` | `types/database.types.ts:1176`; `20251213003000…:224-236`; SRM L451, L463-467 | `authoritative producer` | SRM L455 "Loyalty is the sole source of truth for rewards"; graph `store-loyalty-ledger` preserved by Loyalty, append-only, regulated by the idempotency key; register `loyalty_ledger: canonical` — with the caveat that the "sole balance authority" is a *required control* not yet bound. | RCA App. Baseline; register L146 |
| `player_loyalty.current_balance` | `types/database.types.ts:2122`; SRM L451 | `projection` | Governance intends balance as a derived surface — graph `deferred-balance-projection`, ruling containment (3) "no third balance representation", required control "balance = SUM(ledger)"; the control is `non_conformant`, so the class is what governance *intends*, not what the code does. | DIAGNOSIS L-03; register `loyalty_balance_cache` |
| `loyalty_liability_snapshot` / `rpc_snapshot_loyalty_liability` | `20260307115101…`; SRM L472-480, L1117 | `projection` | SRM: Loyalty-owned idempotent UPSERT under ADR-039 (measurement); graph: `deferred-liability` slice and an explicit exclusion of the ruling — a derived, dated aggregate, not a source fact. | ADR-039; ruling L207 |
| `loyalty_outbox` (edge `e18`) | `20251109214028…`; `types:1317`; SRM L451 | `unknown — requires adjudication` | Graph: constitutional `propagates` edge, `implemented_unproven`, confidence `unknown`, authority-ineligible, `recovery_owner: null`; ruling containment (1) forbids any consumer; DIAGNOSIS L-06 calls it pre-Wave-2 with no consumer — governance has not decided whether it is live propagation or legacy. | DIAGNOSIS L-06; register `producer_accrual: ledger_only` |
| `evaluate_session_reward_suggestion` | `20251213010000_prd004_loyalty_rpcs.sql`; `services/loyalty/crud.ts` | `unknown — requires adjudication` | No graph node, edge, label, SRM row, or SRL term mentions it; governance is silent. | — (register has no row) |
| `rpc_get_player_ledger` | `services/loyalty/crud.ts`, `mappers.ts` | `consumer` (provisional, governance-silent) | No governance mention; classified by its SRM-implied role as a Loyalty-owned read of Loyalty's own memory, which authors nothing — the class is a placeholder, not a governed statement. | — |
| Player 360 loyalty read path | `services/player360-dashboard/crud.ts:21,118,354,406`; graph `player360-dashboard-service`, `e21`; SRM L119 | `consumer` | Graph: "read-only aggregation … forbidden_authority: all authorship", `e21` `derives` reward history with authority LoyaltyService; explicit exclusion of the ruling; status lag noted (A.5). | SRM ftn 7; f-5, f-6 |
| Shift-report PDF loyalty liability section | `services/reporting/shift-report/pdf/sections/loyalty-liability.tsx`; `components/reports/shift-report/sections/loyalty-liability.tsx` | `unknown — requires adjudication` | No graph organ, edge, or SRM row states that a report consumes loyalty liability; SRM knows shift reports only as email delivery (L936-960). Silence, not a classification, is the governed fact. | — |
| Measurement Layer views over `loyalty_ledger` / `rating_slip` | SRM L1095-1137, L1181-1183; graph `measurement-layer`, `e13` | `control / verification surface` | ADR-039 / SRM: governed read models with provenance registry, "authorship of any source fact" forbidden; graph `e13` partial, `recovery_owner: null`. | ADR-039; f-7 |
| `mech-loyalty-idempotency-key` (`loyalty_ledger.idempotency_key`) | SRM L465; graph node + edge | `control / verification surface` | Graph: "the one live regulator on e3"; SRM: partial unique, prevents double-spend. | e3.regulation.idempotency |
| `e3` itself (RatingSlip → Loyalty consumption) | graph `e3`; SRM L1171 | `unknown — requires adjudication` | Constitutional, `regulation.status: absent`, `authority_owner: contested`, `recovery_owner: null`, confidence `disputed`; the seam is governed as *unresolved*. | f-1, f-2 |

---

## Stop-condition / hard-gate sightings (FIB §18, §8.3)

Reported, not acted on (coordinator halts).

| FIB §18 condition | Sighting | Evidence |
|---|---|---|
| "discovers two genuinely different meanings currently sharing one label" | **Possible sighting — for Phase 2 to confirm, not this agent.** The graph meaning node is labelled `loyalty accrual basis / current balance` (two nouns, one node) and its `l_codes` is `[L-03]` (the *balance cache* fracture), while `e3`'s `authority_scope` is `loyalty-accrual-theo-basis` (the *theo* fracture) and its `exchanged_meaning` is "rated-play telemetry (basis for theo-derived points)". Three Class A strings — accrual basis, current balance, theo basis — sit on one `meaning-accrual-basis` id. Whether these are one meaning or two is exactly the FIB §18 question; this record only notes that the governed artifacts do not say. | sidecar `meaning-accrual-basis` (label, `l_codes`); `e3.governance_binding.authority_site.authority_scope`; `e3.regulation.exchanged_meaning` |
| "cannot distinguish governed intent from implementation accident" | **Not sighted at Class A.** Governed intent is unambiguous and small (ADR-039 D3 + three invariants + null site). What is *accidental* is a Class B question. | A.1, A.2 |
| "requires a constitutional authority change before architecture analysis can continue" | **Not sighted.** Phase 1 needed no authority change; `authority_status: contested` is a lagging field (HF-004) and Phase 2 can proceed without resolving it. | A.3, HF-004 |
| §8.3 hard gate 1 (change constitutional semantic authority) | **Not triggered by this record.** No site named, no authority asserted. | containment (4) honoured |
| Other §18 conditions | none sighted | — |

---

## Observations and questions for Phase 2

Questions only (brief rule 2). No architecture is proposed.

1. Does Phase 2 treat `meaning-accrual-basis` as one meaning or split it into "theo value at settlement" and "current balance"? The graph label carries both, `l_codes` points at balance (L-03), and `authority_scope` points at theo — which one does the FIB §4 semantic-definition set intend?
2. The graph says `exchanged_meaning` on `e3` is *telemetry* ("rated-play telemetry (basis for theo-derived points)"), while ADR-039 D3 materializes a *derived* value (`computed_theo_cents`) on the RatingSlip side. Is the thing that crosses the seam intended to be raw telemetry, a derived theo, or both? Governance currently says both without saying which is the published fact.
3. SRM L1114 names three close-time materializers (`rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit`); the graph names one. Does Phase 2 model "close" as one responsibility with several entry points, and which Class A artifact should the arc treat as the count of record?
4. Which of the seven ratified containments (A.2) does the successor FIB consider still binding on the *discovery* arc, given FIB §13 supersedes the e3 *site-selection* framing but the ruling's containments were written about outbox consumers, client-side recomputation, and balance representations — none of which is site selection?
5. `e3.regulation.recovery_owner` is `null` and `obligation_status` is `absent`. Does the responsibility model need to name a recovery owner as a *responsibility* before Phase 3 candidates can satisfy `inv-durable-close-to-accrual-obligation`, or is recovery ownership itself a candidate-level choice?
6. The SRL contains no loyalty vocabulary. Should Phase 2's responsibility model be written so that its terms are SRL-admissible under `SEMANTIC_RESPONSIBILITY_LAYER.md` §9 from the start, or is SRL admission deferred to the later implementation FIB as ADR-068's draft assumed?
7. The graph knows two Loyalty readers (`e21` Player 360, `e13` Measurement) and both are `derives`; the downstream agent will presumably find more. Is "derives" (read model that authors nothing) the responsibility class Phase 2 wants for *all* consumers, or does a consumer that re-computes theo client-side (the ruling's containment (2)) need a distinct class?
8. ADR-019 D1/D2 (deterministic accrual from the pinned policy snapshot) is cited by the accrual RPC comments and by the pre-ADR recon but is not bound to `e3` in the graph. Is ADR-019 a governing decision for this arc (adr-corpus agent to confirm its status), and if so why did the EXEC-094 binding omit it?
9. The accrual audit (L-16…L-21) is cited by four documents and exists in none. Does Phase 2 need those findings re-derived, or is `f-2`'s one-line summary ("gates A–E FAIL; requires_architecture_decision") sufficient as the governed residue?
10. HF-003 remains live: when the human ratifies Phase 5's target architecture, where does that decision get *recorded* so that a later `semantic_mediation(e3)` can see it? If the answer is "only a graph delta", does the arc need to name the delta's obligation now (as ADR-068's draft did) so it is not lost?

---

## Not covered

- **Class B verification of caller lines, transaction boundaries, and failure behaviour** named in the pre-ADR recon §2–§4 (e.g. `services/loyalty/crud.ts:217`, `chk_closed_slip_has_theo` at `20260307114918:657-663`, the hooks' swallowed catches). Deliberately left to the upstream / accrual-core / downstream agents; this record only confirmed file existence and graph-named anchors.
- **What the shift-report PDF section actually renders** — only its existence and governance silence are recorded.
- **`get_evidence` claim-type lookups** were not exercised individually; the envelope's `evidence` field (verbatim `traversal_evidence`) and the Lane 2 `evidence_locator` output covered the same anchors.
- **GitNexus** was used only for TS caller enumeration (A.6a) after the coordinator's 2026-09-17 elevation; `impact()`, `trace()` and process resources were not exercised, and no GitNexus claim about SQL functions or `.rpc()` edges was made (they are not in the index).
- **`validate_governance.py --negative` / `validate_graph.py --negative` fixtures** were not run; only the live artifacts were validated.

Scratchpad artifacts (not committed): `e3-sgsl-envelope-live-2026-09-17.json`, `sm_diff.txt`, `steward_ruling_live.yaml`, `run_golden.txt`, `validate_governance.txt`, `validate_graph.txt`, `graph_extract.yaml`, `lane2_pending.txt` under `/tmp/claude-1000/-home-diepulp-projects-pt-2-trees-feat-org-graph/b9d8259c-da71-4650-bb0f-06e87b78d106/scratchpad/`.
