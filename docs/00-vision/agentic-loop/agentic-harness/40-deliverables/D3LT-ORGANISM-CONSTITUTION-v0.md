# D3LT Organism Constitution — v0

**Artifact ID:** `D3LT-ORGANISM-CONSTITUTION-v0`
**Status:** Ratified (v0 — first visibility pass; ratified 2026-07-07 against SRM v4.27.0, schema_sha `efd5cd6d…`)
**Produced under:** `ORG-CONSTITUTION-DRAFT-001`
**Sequenced by:** `ORG-GRAPH-PHASE-LEDGER-001` (Phase 0)
**Baseline authority:** SRM `ARCH-SRM` v4.27.0 (schema_sha `efd5cd6d…`, effective 2026-05-29)
**Scaffold:** Zachman interrogatives (What / How / Where / Who / When / Why)
**Location note:** Placed alongside its governing directives pending the path decision in `ORG-GRAPH-PHASE-LEDGER-001` §6; the ledger's recommended `docs/00-constitution/` home is not yet ratified.

> **Purpose of v0.** Make the organism visible for the first time — what organs
> exist, why, what they own, how they transform meaning, where authority begins
> and ends, who may stimulate them, when facts settle, and which relationships
> lack regulation. **This draft does not judge, repair, or remediate.** Fractures
> are recorded as constitutional findings, not work items.

---

## 0. Organism Identity

```yaml
organism:
  name: d3lt
  kind: casino operational intelligence and accountability system
  existential_function: >
    Preserve a coherent, auditable account of casino floor activity, player
    participation, financial movement, compliance obligations, table operations,
    and earned rewards so operators can act without manufacturing competing
    truths.
  constitutional_invariants:
    - one authored meaning has one owner
    - tenant and casino scope are preserved across every exchange
    - settled facts are not recomputed from mutable live inputs
    - corrections preserve history
    - derived surfaces retain provenance and completeness
    - cross-context obligations are detectable when unfulfilled
    - consumers do not acquire authoring authority through convenience
    - temporal posture remains explicit
    - recovery ownership exists for every critical obligation
```

This header is provisional and may be corrected by later versions.

---

## 1. Pass 1 — Anatomy (Reconciled Inventory)

The directive's seed inventory (`ORG-CONSTITUTION-DRAFT-001` §11) is **not** the
live SRM. Reconciling the seed against SRM v4.27.0 yields the anatomy below.
This is a Pass-1 finding, not a health claim.

### 1.1 Organs (bounded contexts — one card each)

| # | Organ | SRM identity | Status |
|---|---|---|---|
| 1 | **CasinoService** | Foundational | implemented / exercised |
| 2 | **PlayerService** | Identity | implemented (identity ext. declared) |
| 3 | **VisitService** | Operational Session | implemented / exercised |
| 4 | **RatingSlipService** | Telemetry | implemented / exercised |
| 5 | **LoyaltyService** | Reward | implemented / fractured |
| 6 | **TableContextService** | Operational Telemetry (+ TIA subdomain) | implemented; TIA impl. gate OPEN → partial |
| 7 | **FloorLayoutService** | Design & Activation | implemented / pressure_tested (SEC-006) |
| 8 | **PlayerFinancialService** | Finance (+ Wave 2 transport) | implemented; propagation partial |
| 9 | **MTLService** | Compliance | implemented |
| 10 | **PlayerImportService** | Onboarding | implemented |
| 11 | **ShiftIntelligenceService** | Operational (Reporting) | implemented |
| 12 | **EmailService** | Delivery (Pilot) | implemented (pilot) |
| 13 | **PilotContainmentService** | Access Governance (Pilot) | implemented (pilot) |
| 14 | **PlayerTimelineService** | Analytics | **declared / planned** |
| 15 | **Player360DashboardService** | Analytics (aggregation) | **declared / planned** |
| 16 | **Client State Lifecycle** | Platform / Frontend (ADR-035) | implemented (cross-cutting) |
| 17 | **Measurement Layer** | Cross-Cutting Read Models (ADR-039) | implemented; 1 blocked artifact |

### 1.2 Seed items reclassified as non-organs

Per §11's classify rule, the following seed entries are **not** independent SRM
bounded contexts:

| Seed item | Classification | Basis |
|---|---|---|
| **Staff/Auth** | regulatory mechanism + actor | `staff` table owned by CasinoService; context via `set_rls_context_from_staff()` (ADR-024). Stimulates every mutation boundary; authors no domain meaning. |
| **TableInventoryAccounting** | suborgan (of TableContextService) | SRL-TIA-001; ADR-059/060/061. Read-time derived semantic authority; not a standalone context (SRM ftn. 14). |
| **Promo (promo_program/coupon)** | suborgan (of LoyaltyService) | Owned within LoyaltyService table set; no separate service. |
| **RecognitionService** | declared-only (absent from SRM) | Named only as a Loyalty downstream + prohibited writer in the §12 example. `viability_unknown`. |
| **AuditService** | regulatory mechanism | `audit_log` owned by CasinoService; append-only immutability **not yet enforced** (Measurement Layer blocked artifact). |
| **Printing** | effector (under Delivery) | Loyalty receipt printing (PRD-092/093); an output effector, not a context. |
| **OnboardingService** | trigger host (not a context) | Explicit in SRM (FloorLayout §, PRD-068 §2.3): no `services/onboarding/`; phantom context if carded. |
| **TemporalAuthority** | regulatory mechanism | `gaming_day_lifecycle` owned by CasinoService; `compute_gaming_day` close-signal. |

---

## 2. Pass 2 — Constitutional Organ Cards

Cards are deliberately compact: they reveal constitutional role, not every table,
DTO, route, or method. `evidence:` cites SRM sections and ADRs.

### 2.1 CasinoService — Foundational

```yaml
organ:
  name: CasinoService
  srm_identity: Foundational Context
  current_status: implemented / exercised
  why:
    existential_question: >
      What are the operational parameters and policy boundaries of this casino
      property, and which players are enrolled?
    constitutional_function: tenant root; global policy and temporal authority; player enrollment
    organism_invariants_supported:
      - tenant and casino scope preserved across every exchange
      - temporal posture remains explicit (gaming-day authority)
  what:
    authored_meanings: [casino identity, casino policy/settings, staff roster, enrollment (player_casino), gaming-day close signal]
    accepted_facts: []          # foundational; consumes nothing upstream
    preserved_memory: [audit_log, gaming_day_lifecycle, report]
    regulated_variables: [gaming_day_start_time, timezone, promo policy flags, CTR/watchlist thresholds source]
    forbidden_authority: [domain telemetry, monetary ledger, reward ledger]
  how:
    transformations: [derive gaming day from start_time + timezone]
    decisions: [enrollment status, staff role assignment]
    regulatory_mechanisms: [casino_id scoping on all operational tables, audit_log contract, gaming-day close signal]
    failure_detection: partial (audit_log append-only NOT enforced — see fracture F-7)
    recovery_actions: incomplete
  where:
    bounded_context: CasinoService
    owned_stores: [casino, casino_settings, company, staff, game_settings, audit_log, report, player_casino, gaming_day_lifecycle]
    tenant_scope: [casino_id (root)]
  who:
    authorized_actors: [admin, pit_boss (scoped)]
    upstream_organs: []
    downstream_organs: [ALL tenant-scoped organs]
    prohibited_writers: [all others may not write casino/settings/staff directly]
  when:
    lifecycle_events: [casino setup, gaming-day close]
    temporal_postures: [current policy, historical gaming days]
    settlement_boundaries: [gaming_day close]
  known_fractures: [F-7 audit_log immutability unenforced]
  evidence: [SRM §CasinoService (L140-186), ADR-022 D5, ADR-024, GAP-SIGN-OUT]
```

### 2.2 PlayerService — Identity

```yaml
organ:
  name: PlayerService
  srm_identity: Identity Context
  current_status: implemented (player_identity ext. declared/planned)
  why:
    existential_question: Who is this player, where enrolled, verified identity, and are they excluded/restricted?
    constitutional_function: identity source of truth + exclusion/ban/watchlist authority
    organism_invariants_supported: [one authored meaning has one owner (identity), corrections preserve history]
  what:
    authored_meanings: [player identity, exclusion status]
    accepted_facts: [enrollment context from CasinoService]
    preserved_memory: [player, player_exclusion]
    regulated_variables: [exclusion active state]
    forbidden_authority: [enrollment (owned by Casino), rewards, financial facts]
  how:
    transformations: [identity resolution]
    decisions: [exclusion active/inactive]
    regulatory_mechanisms: [is_exclusion_active(), rpc_get_player_exclusion_status (ADR-024), session-var-only writes (ADR-030 D4)]
    failure_detection: enforcement delegated to downstream consumers at their write boundaries
    recovery_actions: incomplete
  where:
    bounded_context: PlayerService
    owned_stores: [player, player_exclusion, player_identity (planned)]
    tenant_scope: [casino_id, player_id]
  who:
    authorized_actors: [pit_boss, admin; cashier read; dealer none]
    upstream_organs: [CasinoService]
    downstream_organs: [VisitService, LoyaltyService, PlayerFinancialService, MTLService, PlayerImportService]
    prohibited_writers: [all except PlayerService and PlayerImportService via SECURITY DEFINER RPC]
  when:
    lifecycle_events: [enrollment, exclusion set/lift]
    temporal_postures: [current identity, current exclusion]
    settlement_boundaries: [n/a]
  known_fractures: [exclusion enforcement is delegated — obligation completeness depends on every consumer honoring it (see F-8)]
  evidence: [SRM §PlayerService (L189-279), ADR-022 v7.1, ADR-042, ADR-030 D4]
```

### 2.3 VisitService — Operational Session

```yaml
organ:
  name: VisitService
  srm_identity: Operational Session Context
  current_status: implemented / exercised
  why:
    existential_question: What is this patron doing at the casino right now?
    constitutional_function: session lifecycle anchor across three archetypes (reward_identified, gaming_identified_rated, gaming_ghost_unrated)
    organism_invariants_supported: [one authored meaning has one owner (session), scope preserved]
  what:
    authored_meanings: [visit session, visit_kind, session lifecycle]
    accepted_facts: [player identity + exclusion (PlayerService)]
    preserved_memory: [visit]
    regulated_variables: [one active visit per identified player per casino]
    forbidden_authority: [gameplay telemetry, rewards, financial facts]
  how:
    transformations: [archetype classification]
    decisions: [visit open/close/resume; ghost vs identified]
    regulatory_mechanisms: [uq_visit_single_active_identified, chk_visit_kind_player_presence]
    failure_detection: partial
    recovery_actions: incomplete
  where:
    bounded_context: VisitService
    owned_stores: [visit]
    tenant_scope: [casino_id, player_id (nullable for ghost)]
  who:
    authorized_actors: [pit_boss, authorized staff]
    upstream_organs: [PlayerService, CasinoService]
    downstream_organs: [RatingSlipService, LoyaltyService, PlayerFinancialService, MTLService]
    prohibited_writers: [all others]
  when:
    lifecycle_events: [visit start, resume, end]
    temporal_postures: [active session, historical visit]
    settlement_boundaries: [visit close]
  known_fractures: []
  evidence: [SRM §VisitService (L335-373), ADR-014]
```

### 2.4 RatingSlipService — Telemetry

```yaml
organ:
  name: RatingSlipService
  srm_identity: Telemetry Context
  current_status: implemented / exercised
  why:
    existential_question: What gameplay activity occurred?
    constitutional_function: gameplay measurement; deterministic theo at close; stores telemetry only
    organism_invariants_supported: [settled facts not recomputed from live inputs (computed_theo immutable at close), one owner per meaning]
  what:
    authored_meanings: [rating slip telemetry, pause intervals, pit cash observation, computed_theo_cents]
    accepted_facts: [visit (identity via visit.player_id), table, casino policy snapshot]
    preserved_memory: [rating_slip, rating_slip_pause, pit_cash_observation]
    regulated_variables: [duration (minus pauses), computed theo]
    forbidden_authority: [reward balances/points (Loyalty is SoT), monetary ledger, its own player_id]
  how:
    transformations: [duration = (end-start) - SUM(pauses); calculate_theo_from_snapshot]
    decisions: [mid-session reward eligibility gate (status=open, visit_kind=gaming_identified_rated)]
    regulatory_mechanisms: [immutable anchors (casino/visit/table/start), chk_closed_slip_has_theo, policy_snapshot at creation]
    failure_detection: partial
    recovery_actions: incomplete
  where:
    bounded_context: RatingSlipService
    owned_stores: [rating_slip, rating_slip_pause, pit_cash_observation]
    tenant_scope: [casino_id, visit_id, table_id]
  who:
    authorized_actors: [pit_boss, authorized staff]
    upstream_organs: [VisitService, TableContextService, CasinoService]
    downstream_organs: [LoyaltyService, PlayerFinancialService (narrow), MTLService, Measurement Layer, TableContextService (open-slip guard)]
    prohibited_writers: [all others]
  when:
    lifecycle_events: [open → (pause/resume)* → close; move]
    temporal_postures: [open (live), closed (settled telemetry), computed_theo pinned at close]
    settlement_boundaries: [slip close (theo materialized, immutable)]
  known_fractures: [F-1 RS→Loyalty accrual authority/settlement split-brain (boundary-level, recorded on the edge)]
  evidence: [SRM §RatingSlipService (L376-445), ADR-039 D3, ADR-057]
```

### 2.5 LoyaltyService — Reward

```yaml
organ:
  name: LoyaltyService
  srm_identity: Reward Context
  current_status: implemented_but_constitutionally_fractured
  why:
    existential_question: What is this gameplay worth in rewards, and what promo instruments were issued?
    constitutional_function: transform eligible play into immutable reward movement; govern spendability; sole reward SoT
    organism_invariants_supported: [settled rewards not recomputed from live policy, reward movement has one owner]
  what:
    authored_meanings: [loyalty movement, accrual settlement, redemption, promo issuance, valuation policy, liability snapshot]
    accepted_facts: [rated-play telemetry (RatingSlip), visit_kind (Visit), casino policy]
    preserved_memory: [loyalty_ledger (append-only), player_loyalty, loyalty_liability_snapshot]
    regulated_variables: [duplicate accrual, spendable points, settlement integrity, one active valuation policy per casino]
    forbidden_authority: [gameplay telemetry, visit lifecycle, financial ledger fact]
  how:
    transformations: [gameplay basis → theo-derived points; points → reward entitlement]
    decisions: [accrual eligibility (visit_kind filter), redemption eligibility]
    regulatory_mechanisms: [idempotency_key (partial unique), append-only ledger, loyalty_outbox]
    failure_detection: incomplete  # constitutional finding, not a drafting gap
    recovery_actions: incomplete   # constitutional finding
  where:
    bounded_context: LoyaltyService
    owned_stores: [loyalty_ledger, player_loyalty, loyalty_outbox, promo_*, reward_*, loyalty_valuation_policy, loyalty_liability_snapshot, loyalty_earn_config]
    tenant_scope: [casino_id, player_id]
  who:
    authorized_actors: [pit_boss, authorized staff]
    upstream_organs: [RatingSlipService, VisitService, CasinoService]
    downstream_organs: [Player360DashboardService, PlayerTimelineService, ShiftIntelligence(read), Delivery/Printing, Measurement Layer]
    prohibited_writers: [RecognitionService direct ledger mutation]
  when:
    lifecycle_events: [rating slip close (accrual), reward redemption, liability snapshot]
    temporal_postures: [live estimate, settled movement, current position]
    settlement_boundaries: [base accrual settlement, redemption settlement]
  known_fractures: [F-1 accrual authority/settlement split-brain, F-2 accrual gates A–E FAIL (audit), incomplete failure_detection/recovery]
  evidence: [SRM §LoyaltyService (L449-491), ADR-024, ADR-031; loyalty-split-brain-diagnosis; loyalty-accrual-authority-audit]
```

### 2.6 TableContextService — Operational Telemetry (+ TIA subdomain)

```yaml
organ:
  name: TableContextService
  srm_identity: Operational Telemetry Context
  current_status: implemented; TableInventoryAccounting subdomain implementation gate OPEN → partial
  why:
    existential_question: What is the operational state and chip custody posture of this gaming table?
    constitutional_function: table lifecycle, operational telemetry, non-monetary chip custody, table-inventory accounting (TIA subdomain)
    organism_invariants_supported: [one owner per meaning, scope preserved, provenance for derived table-result values]
  what:
    authored_meanings: [table state, session lifecycle (OPEN→ACTIVE→RUNDOWN→CLOSED), fills/credits/drops, attestations, TIA drop estimate (read-time derived)]
    accepted_facts: [floor_layout.activated events (FloorLayout), game config templates (Casino), open-slip guard (RatingSlip), table_buyin_telemetry (consumed input)]
    preserved_memory: [gaming_table, table_session, table_fill, table_credit, table_drop_event, table_inventory_snapshot, shift_checkpoint, table_rundown_report, ...]
    regulated_variables: [session phase transitions, unresolved-items gate, reconciliation flag, TIA telemetry_derived_drop_estimate_cents (session-scoped)]
    forbidden_authority: [monetary ledgers (Finance), CTR/SAR thresholds (MTL), reward ledger (Loyalty), floor design (FloorLayout)]
  how:
    transformations: [session state machine; TIA read-time SUM of RATED_BUYIN+GRIND_BUYIN per ADR-061 D2]
    decisions: [availability gate (rpc_open requires status=active), close guardrail, force-close]
    regulatory_mechanisms: [request_id idempotency on fills/credits, assert_table_context_casino(), has_unresolved_items gate]
    failure_detection: partial
    recovery_actions: rpc_force_close_table_session sets requires_reconciliation + audit_log
  where:
    bounded_context: TableContextService
    owned_stores: [gaming_table + 10 operational tables]
    tenant_scope: [casino_id, gaming_table_id]
  who:
    authorized_actors: [pit_boss, admin; cashier (confirmations)]
    upstream_organs: [FloorLayoutService, CasinoService, RatingSlipService]
    downstream_organs: [ShiftIntelligenceService, Measurement Layer, PlayerFinancialService (operational projection consumer)]
    prohibited_writers: [Finance/MTL may write only has_unresolved_items; no write authority over table_buyin_telemetry]
  when:
    lifecycle_events: [session open/activate/rundown/close, drop posted, gaming-day rollover]
    temporal_postures: [live session, closed session, drop_posted_at, crossed_gaming_day provenance]
    settlement_boundaries: [session close, drop post]
  known_fractures: [F-3 TIA canon admitted (SRL) but implementation gate OPEN — derived drop estimate authority not yet fully proven]
  evidence: [SRM §TableContextService (L495-635), ADR-028, PRD-033, PRD-038A, SRL-TIA-001, ADR-059/060/061]
```

### 2.7 FloorLayoutService — Design & Activation

```yaml
organ:
  name: FloorLayoutService
  srm_identity: Design & Activation Context
  current_status: implemented / pressure_tested (SEC-006 full RLS)
  why:
    existential_question: What does the gaming floor look like, and which layout is active?
    constitutional_function: floor design, versioning, and single-active-layout activation authority
    organism_invariants_supported: [exactly one active activation per casino, one owner per meaning]
  what:
    authored_meanings: [floor layout, layout version, pit/slot geometry, activation]
    accepted_facts: [casino scope]
    preserved_memory: [floor_layout, floor_layout_version, floor_pit, floor_table_slot, floor_layout_activation]
    regulated_variables: [active layout uniqueness, version monotonicity]
    forbidden_authority: [table operational state (TableContext owns activation reconciliation)]
  how:
    transformations: [version → activation]
    decisions: [activate layout]
    regulatory_mechanisms: [ux_floor_layout_activation_active_per_casino, activation_request_id idempotency, Template 5/6 RLS]
    failure_detection: partial
    recovery_actions: incomplete
  where:
    bounded_context: FloorLayoutService
    owned_stores: [floor_layout + 4 tables]
    tenant_scope: [casino_id]
  who:
    authorized_actors: [admin (bootstrap), pit_boss]
    upstream_organs: [CasinoService]
    downstream_organs: [TableContextService (consumes floor_layout.activated)]
    prohibited_writers: [all others]
  when:
    lifecycle_events: [layout create, activate; onboarding bootstrap (PRD-068)]
    temporal_postures: [active layout (current), retired versions (historical)]
    settlement_boundaries: [activation]
  known_fractures: []
  evidence: [SRM §FloorLayoutService (L639-696), SEC-006, ADR-018, PRD-068]
```

### 2.8 PlayerFinancialService — Finance (+ Wave 2 transport)

```yaml
organ:
  name: PlayerFinancialService
  srm_identity: Finance Context
  current_status: implemented; Wave 2 internal propagation partial (relay deviation)
  why:
    existential_question: Which monetary authority facts exist, and how do finance-owned Projection Inputs propagate to internal surfaces?
    constitutional_function: monetary ledger source of truth (append-only) + Wave 2 transport/projection substrate
    organism_invariants_supported: [player_financial_transaction is monetary SoT, settled facts not recomputed, provenance via origin_label, consumer idempotency]
  what:
    authored_meanings: [financial transaction (ledger fact), finance projection inputs (finance_outbox envelopes), projection artifacts]
    accepted_facts: [visit (required), narrow RatingSlip table_id lookup (ADR-057), gaming-day close signal (Casino, for completeness)]
    preserved_memory: [player_financial_transaction, finance_outbox, processed_messages, visit_class_a_projection, shift_operational_projection]
    regulated_variables: [idempotency (partial unique), origin_label immutability, projection rebuildability]
    forbidden_authority: [gameplay telemetry, reward ledger, gaming-day lifecycle ownership, operational authoring tables]
  how:
    transformations: [ledger write → finance_outbox Projection Input → projection artifacts (by relay consumer)]
    decisions: [role-gated write capability (ADR-017)]
    regulatory_mechanisms: [rpc_create_financial_txn idempotency, trg_fin_gaming_day, append-only, ADR-052..056 dual-layer classification, processed_messages receipt]
    failure_detection: relay lifecycle columns (delivery_attempts, last_error) — but relay currently down in prod (F-4)
    recovery_actions: replay via event_id ordering; recovery owner ambiguous in prod (F-4)
  where:
    bounded_context: PlayerFinancialService
    owned_stores: [player_financial_transaction, finance_outbox, processed_messages, visit_class_a_projection, shift_operational_projection]
    tenant_scope: [casino_id, player_id, visit_id, table_id]
  who:
    authorized_actors: [admin, cashier (full), pit_boss (table buy-ins only), compliance (read)]
    upstream_organs: [VisitService, RatingSlipService (narrow), CasinoService, TableContextService (operational events)]
    downstream_organs: [MTLService (reconciliation triggers), Measurement Layer, internal projection consumers]
    prohibited_writers: [consumers may write only projection artifacts + processed_messages, never authoring tables]
  when:
    lifecycle_events: [transaction create, outbox emit, relay delivery, projection build]
    temporal_postures: [ledger fact (settled), projection (rebuildable/derived), origin_label pinned]
    settlement_boundaries: [ledger write (authoritative); projection is derived, not settlement]
  known_fractures: [F-4 outbox relay down in prod — durable propagation partial; GHA trigger deviates from ADR-056]
  evidence: [SRM §PlayerFinancialService (L700-778), ADR-017, ADR-031, ADR-052..056, ADR-057; outbox-relay-cron-deviation]
```

### 2.9 MTLService — Compliance

```yaml
organ:
  name: MTLService
  srm_identity: Compliance Context
  current_status: implemented
  why:
    existential_question: What cash/monetary transactions occurred for AML/CTR compliance?
    constitutional_function: append-only compliance record with threshold semantics
    organism_invariants_supported: [write-once compliance facts, corrections preserve history, scope preserved]
  what:
    authored_meanings: [mtl entry, audit note, threshold breach state]
    accepted_facts: [finance reconciliation (triggers), gaming_day_start_time + thresholds (Casino), optional visit/rating_slip anchors]
    preserved_memory: [mtl_entry (write-once), mtl_audit_note]
    regulated_variables: [watchlist >= $3k, CTR >= $10k]
    forbidden_authority: [monetary ledger authority (Finance), player identity]
  how:
    transformations: [threshold evaluation; gaming_day derivation via trigger]
    decisions: [CTR/watchlist classification]
    regulatory_mechanisms: [idempotency_key (partial unique), append-only immutability]
    failure_detection: partial
    recovery_actions: incomplete
  where:
    bounded_context: MTLService
    owned_stores: [mtl_entry, mtl_audit_note]
    tenant_scope: [casino_id, patron_uuid]
  who:
    authorized_actors: [compliance, admin]
    upstream_organs: [PlayerFinancialService, CasinoService]
    downstream_organs: [Measurement Layer]
    prohibited_writers: [all others]
  when:
    lifecycle_events: [cash transaction recorded, threshold crossed]
    temporal_postures: [write-once entry (settled at record)]
    settlement_boundaries: [entry recorded]
  known_fractures: []
  evidence: [SRM §MTLService (L782-806)]
```

### 2.10 PlayerImportService — Onboarding

```yaml
organ:
  name: PlayerImportService
  srm_identity: Onboarding Context
  current_status: implemented
  why:
    existential_question: What vendor CSV data was staged, and what was the merge outcome?
    constitutional_function: staged import + controlled cross-context merge into identity/enrollment
    organism_invariants_supported: [idempotent batches, staging immutability, one owner per meaning]
  what:
    authored_meanings: [import batch, import row, merge outcome]
    accepted_facts: [player reads (PlayerService), player_casino reads (CasinoService)]
    preserved_memory: [import_batch, import_row]
    regulated_variables: [batch idempotency, 10k row cap, execute idempotency]
    forbidden_authority: [player/enrollment authoring except via SECURITY DEFINER RPC]
  how:
    transformations: [stage → execute (create/link/conflict)]
    decisions: [match/create/skip/conflict per row]
    regulatory_mechanisms: [(casino_id, idempotency_key) unique, FOR UPDATE lock, ON CONFLICT DO NOTHING, 120s timeout]
    failure_detection: two-phase error pattern per row
    recovery_actions: re-execute returns existing state (idempotent)
  where:
    bounded_context: PlayerImportService
    owned_stores: [import_batch, import_row]
    tenant_scope: [casino_id]
  who:
    authorized_actors: [admin, pit_boss]
    upstream_organs: [PlayerService, CasinoService]
    downstream_organs: []
    prohibited_writers: [all others]
  when:
    lifecycle_events: [batch create, stage rows, execute]
    temporal_postures: [staging (mutable-by-new-batch-only), executed (settled)]
    settlement_boundaries: [execute completion]
  known_fractures: [cross-context writes to player + player_casino via rpc_import_execute — legitimate but the only sanctioned cross-organ write path; watch for authority drift]
  evidence: [SRM §PlayerImportService (L810-866), ADR-036]
```

### 2.11 ShiftIntelligenceService — Operational (Reporting)

```yaml
organ:
  name: ShiftIntelligenceService
  srm_identity: Operational Context (Reporting / Shift Intelligence)
  current_status: implemented
  why:
    existential_question: Are current shift metrics anomalous vs historical baselines, and are alerts persisted/deduped/acknowledged?
    constitutional_function: anomaly detection, rolling baselines, alert lifecycle + acknowledgment audit
    organism_invariants_supported: [derived surfaces retain provenance, one owner per meaning (alerts), scope preserved]
  what:
    authored_meanings: [rolling baseline, shift alert, acknowledgment, alert-quality telemetry]
    accepted_facts: [table metric RPCs (TableContext), casino_settings (Casino), gaming-day derivation]
    preserved_memory: [table_metric_baseline, shift_alert, alert_acknowledgment]
    regulated_variables: [alert dedup (UPSERT), cooldown suppression, forward-only status]
    forbidden_authority: [source operational/monetary facts — read-only consumer]
  how:
    transformations: [rolling baseline computation; anomaly evaluation]
    decisions: [alert raise/suppress/acknowledge]
    regulatory_mechanisms: [UPSERT dedup on (casino,table,metric,gaming_day), 5-min cooldown floor, role-gated ack]
    failure_detection: alert-quality telemetry (false-positive tracking)
    recovery_actions: idempotent re-ack
  where:
    bounded_context: ShiftIntelligenceService
    owned_stores: [table_metric_baseline, shift_alert, alert_acknowledgment]
    tenant_scope: [casino_id, table]
  who:
    authorized_actors: [pit_boss, admin (ack)]
    upstream_organs: [TableContextService, CasinoService]
    downstream_organs: []
    prohibited_writers: [all others; writes own tables only]
  when:
    lifecycle_events: [baseline compute, alert persist, acknowledge]
    temporal_postures: [rolling window (derived), alert (open→acknowledged→resolved)]
    settlement_boundaries: [alert resolution]
  known_fractures: []
  evidence: [SRM §ShiftIntelligenceService (L870-931), ADR-024]
```

### 2.12 EmailService — Delivery (Pilot)

```yaml
organ:
  name: EmailService
  srm_identity: Operational Context — Pilot (Delivery)
  current_status: implemented (pilot; may be absorbed post-pilot)
  why:
    existential_question: How are business emails (shift reports) delivered and tracked?
    constitutional_function: pilot delivery effector + append-only send-attempt log
    organism_invariants_supported: [provenance/completeness of delivery attempts, scope preserved]
  what:
    authored_meanings: [email send attempt outcome]
    accepted_facts: [casino FK (Casino), shift report content (upstream)]
    preserved_memory: [email_send_attempt (append-only)]
    regulated_variables: [send attempt status]
    forbidden_authority: [report content authorship]
  how:
    transformations: [render + dispatch via provider-agnostic adapter (Resend contained)]
    decisions: [retry / dismiss failed (admin)]
    regulatory_mechanisms: [append-only log, no UPDATE/DELETE policies]
    failure_detection: failed-attempt listing
    recovery_actions: retryShiftReportAction (admin)
  where:
    bounded_context: EmailService
    owned_stores: [email_send_attempt]
    tenant_scope: [casino_id]
  who:
    authorized_actors: [admin]
    upstream_organs: [CasinoService, ShiftIntelligenceService/Reporting (content)]
    downstream_organs: []
    prohibited_writers: [all others]
  when:
    lifecycle_events: [send, retry, dismiss]
    temporal_postures: [attempt log (historical)]
    settlement_boundaries: [send success/failure recorded]
  known_fractures: [pilot-scoped; Printing (PRD-092/093) is a sibling delivery effector not yet a distinct SRM context]
  evidence: [SRM §EmailService (L934-986), PRD-062]
```

### 2.13 PilotContainmentService — Access Governance (Pilot)

```yaml
organ:
  name: PilotContainmentService
  srm_identity: Access Governance Context — Pilot
  current_status: implemented (pilot containment primitive)
  why:
    existential_question: Who is authorized to access the pilot, and how is it enforced before/after auth?
    constitutional_function: allowlist-gated magic-link authorization (fail-closed)
    organism_invariants_supported: [consumers do not acquire authority through convenience, scope preserved]
  what:
    authored_meanings: [pilot access request state, allowlist entry state]
    accepted_facts: []  # standalone containment tables
    preserved_memory: [pilot_access_requests, approved_email_allowlist]
    regulated_variables: [allowlist active/revoked, request pending/approved/rejected]
    forbidden_authority: [admin platform functions beyond approve/reject/revoke/list (FIB-S RULE-9)]
  how:
    transformations: [allowlist check → signInWithOtp (never signUp)]
    decisions: [approve/reject/revoke; magic-link issuance gate]
    regulatory_mechanisms: [canonical-email CHECK, partial unique on pending, service-role-only reads, PILOT_ADMIN_EMAILS gate]
    failure_detection: fail-closed on non-approved
    recovery_actions: revoke blocks future issuance
  where:
    bounded_context: PilotContainmentService
    owned_stores: [pilot_access_requests, approved_email_allowlist]
    tenant_scope: [email (pre-tenant)]
  who:
    authorized_actors: [admin (PILOT_ADMIN_EMAILS), anon (request only)]
    upstream_organs: []
    downstream_organs: [/start gateway, sendMagicLinkAction, registerCompanyAction/bootstrapAction guards]
    prohibited_writers: [client-side never; service_role only]
  when:
    lifecycle_events: [request, approve/reject, revoke, magic-link issue]
    temporal_postures: [current allowlist state]
    settlement_boundaries: [approval/revocation]
  known_fractures: [expires_at stored but not enforced (DEC-3)]
  evidence: [SRM §PilotContainmentService (L989-1055), PRD-083, FIB-S RULE-9]
```

### 2.14 PlayerTimelineService — Analytics (PLANNED / declared)

```yaml
organ:
  name: PlayerTimelineService
  srm_identity: Analytics Context
  current_status: declared / planned (ADR-029)
  why:
    existential_question: What is the complete history of interactions for this player?
    constitutional_function: unified read-only timeline across all organs (no cross-service writes)
  what:
    authored_meanings: [player_note, player_tag (owned); timeline is a projection]
    accepted_facts: [reads from visit, rating_slip, loyalty_ledger, PFT, mtl_entry, pit_cash_observation, promo_coupon, player_casino, player_identity]
    preserved_memory: [player_note, player_tag]
    forbidden_authority: [any source-fact authorship]
  how:
    transformations: [UNION ALL timeline via rpc_get_player_timeline, keyset pagination]
    failure_detection: n/a (planned)
    recovery_actions: n/a (planned)
  where:
    bounded_context: PlayerTimelineService
    owned_stores: [player_note, player_tag]
    tenant_scope: [casino_id, player_id]
  who:
    upstream_organs: [ALL organs (read)]
    downstream_organs: [Player360DashboardService]
    prohibited_writers: [reads only; writes no other organ]
  when:
    temporal_postures: [historical read model]
  known_fractures: [viability_unknown — not implemented; a read model spanning all organs concentrates provenance risk once built]
  evidence: [SRM §PlayerTimelineService (L282-331), ADR-029]
```

### 2.15 Player360DashboardService — Analytics aggregation (PLANNED / declared)

```yaml
organ:
  name: Player360DashboardService
  srm_identity: Analytics Context (aggregation)
  current_status: declared / planned (PRD-052)
  why:
    existential_question: What is the consolidated 360° view of a player's rewards and activity?
    constitutional_function: read-only aggregation across LoyaltyService (+ promo suborgan); owns no tables
  what:
    authored_meanings: []  # owns nothing
    accepted_facts: [loyalty_ledger, promo_coupon (LoyaltyService)]
    preserved_memory: []
    forbidden_authority: [all authorship]
  how:
    transformations: [aggregation for dashboard display]
  where:
    bounded_context: Player360DashboardService
    owned_stores: []
    tenant_scope: [casino_id, player_id]
  who:
    upstream_organs: [LoyaltyService]
    downstream_organs: []
    prohibited_writers: [reads only]
  when:
    temporal_postures: [current-position read model]
  known_fractures: [viability_unknown — planned; note SRM references "PromoService" which is not a distinct context (promo is a Loyalty suborgan) → vocabulary drift risk]
  evidence: [SRM Overview (L119, ftn 7), PRD-052]
```

### 2.16 Client State Lifecycle — Platform / Frontend (cross-cutting)

```yaml
organ:
  name: Client State Lifecycle
  srm_identity: Platform / Frontend (ADR-035)
  current_status: implemented (cross-cutting boundary, not a service)
  why:
    existential_question: What client-side state persists across auth transitions, and how is it governed?
    constitutional_function: session reset contract — the client counterpart to server auth hardening (ADR-030)
    organism_invariants_supported: [scope preserved across auth boundary, no stale cross-session leakage of PII]
  what:
    authored_meanings: [client session-scoped store state, reset obligation]
    accepted_facts: [auth state transitions]
    preserved_memory: [Zustand stores (session vs app scope), localStorage recent-players]
    regulated_variables: [full reset on auth-end for session stores; PII removal]
    forbidden_authority: [server-side domain authority]
  how:
    transformations: [resetSessionState() atomic reset]
    decisions: [session vs app store classification]
    regulatory_mechanisms: [store registration contract test (INV-035-4), defensive selected-ID validation (INV-035-3)]
    failure_detection: contract test on barrel-export completeness
    recovery_actions: reset on all auth-ending paths (INV-035-2)
  where:
    bounded_context: Platform / Frontend (client runtime)
    owned_stores: [pitDashboardStore, playerDashboardStore, shiftDashboardStore, ratingSlipModalStore, lockStore, uiStore, player-360-recent-players]
    tenant_scope: [browser session]
  who:
    authorized_actors: [client runtime]
    upstream_organs: [Staff/Auth (regulatory mechanism)]
    downstream_organs: [all frontend surfaces]
    prohibited_writers: [n/a]
  when:
    lifecycle_events: [sign-out (normal/fallback), onAuthStateChange SIGNED_OUT]
    temporal_postures: [live session state → cleared at auth-end]
    settlement_boundaries: [auth-end]
  known_fractures: []
  evidence: [SRM §Client State Lifecycle (L1058-1091), ADR-035, ADR-030]
```

### 2.17 Measurement Layer — Cross-Cutting Read Models (cross-cutting)

```yaml
organ:
  name: Measurement Layer
  srm_identity: Cross-Cutting Read Models (ADR-039)
  current_status: implemented; not owned by any single service; 1 blocked artifact
  why:
    existential_question: How are cross-context truth-bearing values observed with provenance and single-derivation-path guarantees?
    constitutional_function: governed read models spanning organ boundaries; provenance + completeness registry
    organism_invariants_supported: [derived surfaces retain provenance and completeness, single derivation path per metric]
  what:
    authored_meanings: [correlation lineage view, rating coverage view; registered invariants]
    accepted_facts: [rating_slip, PFT, mtl_entry, loyalty_ledger, table_session (via security_invoker views)]
    preserved_memory: []  # views, not stores
    regulated_variables: [metric provenance/truth-class, freshness, reconciliation (Metric Provenance Matrix v2)]
    forbidden_authority: [authorship of any source fact]
  how:
    transformations: [security_invoker views; caller Pattern C RLS applies]
    decisions: [surface classification compliance]
    regulatory_mechanisms: [Surface Classification Standard, Metric Provenance Matrix, Slice-2 audits]
    failure_detection: audit artifacts (consistency audit, single-derivation-path check)
    recovery_actions: incomplete
  where:
    bounded_context: Measurement Layer (SRM-governed, no service owner)
    owned_stores: []
    tenant_scope: [casino_id via caller RLS]
  who:
    authorized_actors: [authenticated (GRANT SELECT)]
    upstream_organs: [RatingSlipService, PlayerFinancialService, MTLService, LoyaltyService, TableContextService]
    downstream_organs: [dashboards/surfaces]
    prohibited_writers: [read-only]
  when:
    lifecycle_events: [view query]
    temporal_postures: [current derived read]
    settlement_boundaries: [n/a]
  known_fractures: [F-7 audit-enriched correlation view BLOCKED — audit_log append-only immutability not yet enforced]
  evidence: [SRM §Measurement Layer (L1095-1137), ADR-039, ADR-041, Metric Provenance Matrix]
```

---

## 3. Pass 3 — Relationship Register (Constitutional Circulation)

Governance-declared cross-context edges only (per the patched completion gate:
**SRM/governance-known relationships, no code archaeology**). Sources: SRM
Cross-Context Consumption Rules (L1167-1187) and per-organ consumption tables.

### 3.1 Full edge register (compact)

| # | Edge (from → to) | Exchanged meaning | Authority owner | Transport | Status |
|---|---|---|---|---|---|
| E1 | CasinoService → ALL | policy/settings, staff roster, gaming-day signal | CasinoService | DTOs/RPCs | proven |
| E2 | VisitService → RatingSlipService | visit anchor + identity | VisitService | `visit_id` FK, DTO | proven |
| E3 | **RatingSlipService → LoyaltyService** | rated-play telemetry → accrual basis | RatingSlip (telemetry) / Loyalty (reward) — **contested** | `rating_slip_id` FK, DTO | **fractured** |
| E4 | VisitService → LoyaltyService | visit_kind accrual eligibility | VisitService | DTO check | proven |
| E5 | VisitService → PlayerFinancialService | visit anchor (required) | VisitService | `visit_id` FK | proven |
| E6 | RatingSlipService → PlayerFinancialService | narrow producer-eligibility lookup (table_id only) | RatingSlip | ADR-057 lookup | implemented_unproven |
| E7 | PlayerFinancialService → MTLService | reconciliation | Finance (fact) / MTL (compliance) | triggers | implemented_unproven |
| E8 | RatingSlipService → TableContextService | open-slip guard | RatingSlip | `hasOpenSlipsForTable` published query | proven |
| E9 | FloorLayoutService → TableContextService | active-layout signal | FloorLayout | `floor_layout.activated` event | implemented_unproven |
| E10 | PlayerService → VisitService | identity + exclusion status | PlayerService | DTO / rpc_get_player_exclusion_status | partial (enforcement delegated) |
| E11 | PlayerImportService → PlayerService | identity reads + INSERT | PlayerService | reads + SECURITY DEFINER RPC | proven |
| E12 | PlayerImportService → CasinoService | enrollment reads + INSERT | CasinoService | reads + SECURITY DEFINER RPC | proven |
| E13 | {RatingSlip, Finance, MTL, Loyalty, TableContext} → Measurement Layer | lineage/coverage | source organs | security_invoker views | partial (1 blocked) |
| E14 | TableContextService → ShiftIntelligenceService | source metrics | TableContext | metric RPCs | proven |
| E15 | CasinoService → ShiftIntelligenceService | operational config | CasinoService | `casino_settings` | proven |
| E16 | table_buyin_telemetry → TableContextService.TIA | drop estimate input | (consumed input; no owner write) | read-time SUM | partial (impl gate open) |
| E17 | PlayerFinancialService.finance_outbox → {visit_class_a_projection, shift_operational_projection} | Projection Inputs → artifacts | Finance | outbox relay + processed_messages | **partial (relay down in prod)** |
| E18 | LoyaltyService.loyalty_outbox → downstream side effects | reward side effects | Loyalty | outbox | implemented_unproven |
| E19 | Staff/Auth → ALL mutation boundaries | authoritative actor/casino context | (regulatory mechanism) | `set_rls_context_from_staff` | proven |
| E20 | PilotContainmentService → auth entry points | allowlist gate | PilotContainment | server actions / guards | proven |
| E21 | LoyaltyService → Player360DashboardService | reward history | LoyaltyService | read aggregation | declared (planned) |
| E22 | ALL → PlayerTimelineService | interaction events | source organs | UNION ALL view | declared (planned) |

### 3.2 Full relationship cards — constitutionally significant edges

Full Zachman cards for the edges where obligation, failure detection, or
recovery is load-bearing. (Others are captured compactly above.)

```yaml
relationship:
  id: E3
  name: RatingSlip → Loyalty accrual
  from: RatingSlipService
  to: LoyaltyService
  why:
    organism_purpose: convert measured play into earned reward
    obligation_created: Loyalty must settle accrual exactly once per eligible closed slip
  what:
    exchanged_meaning: rated-play telemetry (basis for theo-derived points)
    authority_owner: CONTESTED — RatingSlip authors telemetry; Loyalty authors reward movement; the accrual formula/settlement boundary is where the split-brain lives
    preserved_provenance: rating_slip_id on ledger; policy_snapshot at slip creation
  how:
    transport: rating_slip_id FK + telemetry DTO; rpc at close
    validation: visit_kind = gaming_identified_rated
    idempotency: loyalty_ledger.idempotency_key (partial unique)
    failure_detection: incomplete (constitutional finding)
    recovery_mechanism: incomplete (constitutional finding)
  where:
    source_boundary: RatingSlipService (close)
    destination_boundary: LoyaltyService (ledger)
    scope_anchors: [casino_id, player_id (via visit), visit_id]
  who:
    producer: RatingSlipService
    consumer: LoyaltyService
    recovery_owner: UNASSIGNED
  when:
    trigger_event: rating slip close
    temporal_posture: live estimate → settled movement
    ordering: accrual after close settlement
    completion_condition: ledger movement written idempotently (but failure-visibility unproven)
  current_status: fractured
  known_fractures: [F-1, F-2]
  evidence: [SRM L432-455, L482-488; loyalty-accrual-authority-audit (gates A–E FAIL); loyalty-split-brain-diagnosis]
```

```yaml
relationship:
  id: E17
  name: Finance outbox → projections
  from: PlayerFinancialService (finance_outbox)
  to: PlayerFinancialService projection artifacts (+ consumers)
  why:
    organism_purpose: propagate finance-owned Projection Inputs to internal surfaces without a second source of truth
    obligation_created: relay must deliver each envelope exactly once and build rebuildable projections
  what:
    exchanged_meaning: immutable semantic envelopes (ledger vs operational fact classes)
    authority_owner: PlayerFinancialService (origin_label immutable; no downstream upgrade)
    preserved_provenance: event_id (UUIDv7 ordering), origin_label, fact_class
  how:
    transport: finance_outbox → relay worker → projection stores
    validation: fact_class + origin_label CHECK constraints
    idempotency: processed_messages (message_id = event_id), single-consumer
    failure_detection: delivery_attempts / last_error columns
    recovery_mechanism: replay by event_id ordering
  where:
    source_boundary: finance_outbox (authoring)
    destination_boundary: visit_class_a_projection / shift_operational_projection
    scope_anchors: [casino_id, table_id, visit_id]
  who:
    producer: PlayerFinancialService authoring boundary
    consumer: relay worker
    recovery_owner: AMBIGUOUS in prod (relay currently down; GHA trigger deviates from ADR-056)
  when:
    trigger_event: ledger/operational fact authored
    temporal_posture: authoritative fact settled; projection derived/rebuildable
    ordering: event_id monotonic
    completion_condition: processed_messages receipt + projection write share one durable boundary
  current_status: partial (relay down in prod)
  known_fractures: [F-4]
  evidence: [SRM L740-766, ftn 1/10/12/13; ADR-052..056; outbox-relay-cron-deviation]
```

```yaml
relationship:
  id: E19
  name: Staff/Auth context injection
  from: Staff/Auth (regulatory mechanism)
  to: ALL mutation boundaries
  why:
    organism_purpose: every write carries an authoritative, non-spoofable actor + casino context
    obligation_created: context set before any write; validated staff must be active
  what:
    exchanged_meaning: app.actor_id, app.casino_id, app.staff_role
    authority_owner: derived (JWT staff_id claim + staff table), never caller-provided
    preserved_provenance: created_by attribution (ADR-024 INV-8; ADR-040 provenance rule)
  how:
    transport: set_rls_context_from_staff() via SET LOCAL (pooler-safe)
    validation: staff.status = active; auth.uid() IS NOT NULL
    idempotency: n/a (per-transaction)
    failure_detection: RLS denial on missing context
    recovery_mechanism: n/a
  where:
    source_boundary: JWT + staff table
    destination_boundary: every SECURITY DEFINER RPC / write path
    scope_anchors: [casino_id]
  who:
    producer: auth pipeline
    consumer: all write-path RPCs
    recovery_owner: platform
  when:
    trigger_event: any mutation
    temporal_posture: per-transaction (SET LOCAL)
    ordering: context before write
    completion_condition: context present + valid for the write
  current_status: proven (ADR-030 hardening; 86% self-injection compliance ADR-015 1A)
  known_fractures: []
  evidence: [ADR-015, ADR-024, ADR-030, ADR-040]
```

---

## 4. Pass 4 — Regulatory Topology

Each cross-context obligation classified by regulatory mechanism. Legend:
`proven` / `impl_unproven` / `partial` / `absent` / `unknown`.

| Edge | Transactional atomicity | Durable propagation | Idempotent receipt | Replayability | Failure visibility | Recovery owner |
|---|---|---|---|---|---|---|
| E1 Casino→ALL | proven | n/a | n/a | n/a | proven | CasinoService |
| E3 RS→Loyalty | impl_unproven | absent (in-band) | proven (idem key) | absent | **absent** | **UNASSIGNED** |
| E7 Finance→MTL | impl_unproven | partial (triggers) | unknown | unknown | partial | unclear |
| E9 Floor→Table | impl_unproven | partial (event) | unknown | unknown | partial | TableContext |
| E10 Player→Visit (exclusion) | n/a | n/a | n/a | n/a | partial (delegated) | consumers |
| E13 →Measurement | n/a (views) | n/a | n/a | n/a | partial (1 blocked) | none |
| E16 telemetry→TIA | n/a (read-time) | n/a | n/a | n/a | partial | TableContext (gate open) |
| E17 finance_outbox→proj | proven (shared boundary design) | **partial (relay down)** | proven (processed_messages) | proven (event_id) | partial | **ambiguous in prod** |
| E18 loyalty_outbox | impl_unproven | impl_unproven | unknown | unknown | unknown | unclear |
| E19 Staff/Auth→writes | proven | n/a | n/a | n/a | proven | platform |

**Reading:** the organism's best-regulated seams are auth context (E19) and the
*designed* finance outbox (E17, design proven but operationally degraded). Its
weakest regulated seam is E3 (RS→Loyalty): idempotency exists, but durable
propagation, replay, failure visibility, and recovery ownership are absent —
this is why it is the alignment directive's prototype target.

---

## 5. Pass 5 — Fracture Overlay

Recorded, not remediated. Attached to organs/edges.

| ID | Fracture | Type | Attached to | Evidence |
|---|---|---|---|---|
| **F-1** | RS→Loyalty accrual: authority contested at settlement boundary; failure detection + recovery incomplete | authority ambiguity + missing regulation | E3, LoyaltyService, RatingSlipService | §12 example; loyalty-split-brain-diagnosis |
| **F-2** | Loyalty accrual gates A–E FAIL; verdict `requires_architecture_decision` | unresolved authority decision | LoyaltyService, E3 | loyalty-accrual-authority-audit |
| **F-3** | TableInventoryAccounting: SRL-TIA-001 admitted but implementation gate OPEN; derived drop-estimate authority not fully proven | projection drift risk | TableContextService (TIA), E16 | SRL-TIA-001; ADR-059/060/061 |
| **F-4** | Finance outbox relay down in prod; GHA trigger deviates from ADR-056 (Vercel cron) | durable-propagation degradation; recovery owner ambiguous | E17, PlayerFinancialService | outbox-relay-cron-deviation |
| **F-5** | Player360Dashboard references "PromoService" (not a distinct context; promo is a Loyalty suborgan) | vocabulary overload | Player360DashboardService | SRM ftn 7 |
| **F-6** | Two planned analytics read models (Timeline, 360) will span nearly all organs — provenance concentration once built | propagation/provenance risk (latent) | PlayerTimelineService, Player360DashboardService | SRM L282-331, L119 |
| **F-7** | `audit_log` append-only immutability not enforced → audit-enriched correlation view BLOCKED | regulation absent | CasinoService (audit_log), Measurement Layer | SRM L1119-1123 |
| **F-8** | Exclusion enforcement delegated to every downstream consumer's write boundary — obligation completeness is distributed, not centrally detectable | reconciliation/enforcement leak | PlayerService, E10 | SRM L257; ADR-042 |

**Stop.** No remediation, prioritization, or roadmap is produced in v0
(`ORG-CONSTITUTION-DRAFT-001` §1 Explicit Non-Goals).

---

## 6. Completion Gate Self-Check (`ORG-CONSTITUTION-DRAFT-001` §9)

| Gate criterion | Status |
|---|---|
| Every SRM bounded context has one organ card | ✅ 15 services + 2 cross-cutting = 17 cards |
| Every card addresses all six Zachman interrogatives | ✅ (planned organs compressed but complete) |
| Every governance-known cross-context edge has a relationship card | ✅ 22 edges registered; significant ones fully carded |
| Every edge identifies exchanged meaning + authority owner | ✅ (E3 authority explicitly marked contested) |
| Temporal posture visible | ✅ per card + edge |
| Unregulated obligations visible | ✅ Pass 4 topology + F-1/F-4/F-8 |
| Fractures attached to organs/relationships | ✅ 8 fractures mapped |
| Unknowns explicit | ✅ (viability_unknown, impl_unproven, ambiguous recovery) |
| No new architecture proposed | ✅ |
| No feature roadmap generated | ✅ |
| Readable in one sitting | ⚠️ long but single-pass; compact cards keep it navigable |
| Scope: SRM/governance-known only, no code tracing | ✅ (patched gate honored) |
| No tooling artifacts / no Steward ruling / no remediation | ✅ (Phase 0 boundary honored) |

---

## 7. Handoff

Per `ORG-GRAPH-PHASE-LEDGER-001`, v0 completion unblocks **Phase 1** (freeze
`organism.schema.json` + card→graph mapping) — **only after human ratification
of this markdown.** The RatingSlip → Loyalty edge (E3 / fractures F-1, F-2) is
the alignment directive's designated first prototype target and is drafted here
with its authority contest made explicit for that downstream work.

> **This is v0. Its purpose was to make the organism visible — not correct.**
```
