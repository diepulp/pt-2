# Remediation Surface — Where the Disease Still Lives

This reference owns the **system-wide map of remaining split-brain fractures**: two domains remediated, four candidates outstanding, the legacy-artifact grep map, and the prioritized order of attack. Keep each candidate's fractures distinct — they are different diseases in different organs, not one blended problem.

**CONFIRMED** = direct code/doc evidence. **SUSPECTED** = named in governance docs, not yet verified in code.

## Table of Contents
1. Baseline — The Two Remediated Exemplars
2. The Four Candidate Domains
3. Legacy-Artifact Grep Map
4. Prioritized Order of Attack
5. Evidence Quotes

---

## 1. Baseline — The Two Remediated Exemplars (not candidates)

- **Financial Outbox / Wave 2** — closed via PRD-089; reviewed in SIGP-001. The transport spine is **CLEAR** (structurally sound); residual debt is at the render/consumption boundary (SR-001..008), not transport. Owner: `financial-model-authority`.
- **Table Inventory Accounting (TIA)** — reviewed in SIGP-002; canonized via FIB-H-TIA-CANON-001 / SRL-TIA-001 / ADR-059/060/061. The "two win/loss streams" and "drop = three things" fractures are the canonical remediation pattern. Owner: `tia-canon-authority`. *Its four registered fractures (SRR-002-001..004) belong to TIA — do not blend them into the candidates below.*

---

## 2. The Four Candidate Domains (SIGP §14)

### 2.1 Visit vs Rating Slip — CONFIRMED (Aggregate Split-Brain + Lifecycle Ambiguity)

Two stores own overlapping lifecycle state with no cascading closure and two incompatible definitions of "active."

- **Visit** owns player-level lifecycle via `ended_at` ("active" = `ended_at IS NULL`; `services/visit/schemas.ts:120` enum `['active','closed']`).
- **Rating Slip** owns table-segment lifecycle via a 4-state machine ("active" = `status IN ('open','paused')`; `services/rating-slip/dtos.ts:26-39`, schema enum at `services/rating-slip/schemas.ts:35-41` includes both an `'active'` alias and `open/paused/closed/archived`).
- **No cascade (CONFIRMED):** `closeVisit()` sets `visit.ended_at` but does not touch `rating_slip.status`; the only auto-close path is gaming-day rollover (`supabase/migrations/20260116220541_..._start_or_resume_visit.sql:107-127`, "STEP 6: Close rating slips for stale visits"). A visit can be CLOSED with slips still `'open'`, or stay open while slips are force-closed on rollover.
- **Overloaded "active" and "session"** — same word, different cardinality, different store; Visit uses `visit_group_id`, Rating Slip uses `move_group_id` for "session" continuity (different time boundaries).
- **Third lifecycle owner for financial reconstruction:** `getVisitClassACompleteness()` derives complete/partial from `gaming_day_lifecycle`, not visit state (`services/player-financial/crud.ts:212-248`).
- **Cure fit:** single-formula-owner for lifecycle (name the canonical lifecycle owner + forbidden reconstruction paths). **Deepest fracture, but operationally masked** by the rollover safety net → lower acute risk, high remediation cost (touches all `visit_financial_summary` consumers).

### 2.2 Loyalty — CONFIRMED (Propagation Ambiguity + Authority Ambiguity)

Accrual is simultaneously an authority fact, a projection (balance cache), and a liability (promo coupon); the outbox propagates only a subset.

- **Accrual writes ledger + balance cache but emits NO outbox event** (`rpc_accrue_on_close` inserts `loyalty_ledger` + updates `player_loyalty.current_balance`; no `loyalty_outbox` insert).
- **Promo events emit outbox but write NO ledger entry** (`rpc_issue_promo_coupon` / `rpc_void_promo_coupon` emit to `loyalty_outbox`; coupons live in `promo_coupon`; outbox `ledger_id` nullable for promo). **Accrual = ledger-only; promo = outbox-only — a structural propagation split.**
- **Balance cache vs ledger sum non-reconciliation:** balance "MUST equal SUM(loyalty_ledger.points_delta)" enforced only by RPC discipline + on-demand drift-detection MV; it detects drift, does not prevent it.
- **`reversal` reason defined but has NO RPC** (`services/loyalty/dtos.ts:38`) — correction model undefined.
- **Cure fit:** transactional outbox (make accrual emit; unify event taxonomy with ledger reason codes) + single-owner for the balance projection. **Contained today** (drift detectable, promo liability not yet in financial reporting); urgent when loyalty liability enters financial reporting.
- **Post-diagnosis updates (do not treat this section as the current state without reading these):**
  - `LOYALTY-DECAY-GENEALOGY-RCA.md` (2026-07-17, ratified as *observation* 2026-08-12) — a deeper root-cause pass reconciled against this register plus an accrual audit (L-16..L-21) and a consolidation review (M1..M5). Root cause: *point-of-need authority accretion under a missing-control substrate* — every later pressure (instant UI, deterministic minting, analytics, close-must-not-block) was answered by adding a second computation/settlement site instead of reconciling to the existing owner, with no conserving invariant ever placed across the sites. Its deep RCA on the ADR-039 cluster (L-01/L-02/M1) independently confirms these are the *only* already-load-bearing (S4) fractures — consistent with, and sharper than, this file's §4 escalation.
  - An **org-graph governance ruling** (EXEC-094, 2026-08-13, `40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml`) now formally binds ADR-039's *real* lifecycle (`approved_conditional`, not `accepted`) and its implementation posture at two evidenced sites: `implemented` at `rpc_close_rating_slip` (materializes `computed_theo_cents` at close), `bypassed` at the site the graph labels `mint_points_rpc` (recomputes theo from the pinned snapshot instead of consuming the materialized value). **HF-001 rule (recorded 2026-09-14): no symbol named `mint_points_rpc` exists anywhere in code.** The graph's `observed_competing_sites[].site` is a *semantic label chosen at ratification*; the site's **evidence anchor** is the implementation referent, and it resolves exactly — `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276`, the body of `public.rpc_accrue_on_close` (defined at `:182`), which calls `calculate_theo_from_snapshot` and never reads `computed_theo_cents`. Cite the anchor, not the label, whenever this seam meets an executor; an executor that greps for the label stalls. The rule is structural (every site label in the graph can drift from implementation naming) and authorizes editing nothing — not the label, not the schema. A third theo surface, `lib/theo.ts` feeding player360, is *not* a graph site. It records `authority_status: contested`, `authoritative_site: null`, and routes to a **human ADR** as the next required artifact — the same freeze this file's §5.1 disposition already called for, now mechanically re-derived and human-confirmed rather than merely proposed. It does not add a new fracture and does not resolve authority; route questions about its status to `agentic-harness-authority`.
  - The org-graph's own compressed fracture code for this seam (`f-1`) is flagged by the RCA (§6) as **mis-weighted** — it cites L-03/L-06/L-07 rather than the higher-severity L-18/L-20/L-21/M1 cluster the RCA surfaced. That mis-weighting has not been corrected (graph mutation is human-gated; the live graph is still `0.1.0` after EXEC-095/096/097, none of which may edit it) — do not treat `f-1`'s cited L-codes as an authoritative severity ranking; this file's own §4 escalation and the RCA supersede it. The correction path now has a name: the `e3` experiment's **Phase 4 bounded graph delta `0.1.0 → 0.2.0`**, human-ratified through a narrowly scoped governed mutation path that does not yet exist. Not a Lane 1 edit, not a Lane 2 edit, not a fix this skill may make.
  - **Live state (2026-09-15) — the seam is under active remediation.** `FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE` (ratified 2026-09-14) runs the real `e3` remediation through two isolated execution lanes from one governed Lane 2 case (`case-e3-2026-09-15T01:36:27+00:00`, suspended at the human gate with one contradiction mark between the two sites, permitted routes `[ADR, investigation]`). The next act is **ADR-068** — a human's, decision-only, seam-level: which site owns the accrual theo value (`rpc_close_rating_slip`'s materialized value, `rpc_accrue_on_close`'s recompute, or a new single owner) and whether it *conforms to* or *supersedes* ADR-039 D3, with a scope sentence that neither deprecates nor endorses the wider Loyalty architecture. Neither lane may choose that; this skill may lay out the candidates when asked (SKILL.md engagement step 7) and may not pick. Everything in this §2.2 above the post-diagnosis updates remains the fracture *description*; for what is decided, granted, or built, read `SGSL/E3-EXEC-EXPERIMENT/90-status/E3-EXPERIMENT-LEDGER.md` first.

### 2.3 MTL / Compliance — CONFIRMED data-layer separation, CONFIRMED UI-merge + atomicity gap

The fracture is **not** in the data layer (clean) — it is at the UI consumption boundary and the operator-side atomicity contract.

- **Data layer CLEAN:** `mtl_gaming_day_summary` aggregates only `mtl_entry`, never PFT; bridge trigger fires narrowly; isolation rule codified — *"MUST NEVER be aggregated with non-compliance authorities"* (`services/mtl/dtos.ts:15-16`).
- **UI-layer semantic merge (CONFIRMED, HIGH):** the compliance dashboard imports `useCreateFinancialAdjustment` and lets operators create *financial adjustments* (→ PFT) from the *compliance* surface (`components/mtl/compliance-dashboard.tsx:45,104-225`).
- **Bridge atomicity gap (CONFIRMED):** *"No HTTP contract for the compliance side-effect… any future drift (async bridge, fail-open, outbox pattern) silently breaks the compliance guarantee"* (`docs/issues/mtl-rating-slip-glitch/arch-flaw.md:12`). Invariant `INV-MTL-BRIDGE-ATOMICITY`: qualifying buy-in succeeds ⇔ financial_transaction AND mtl_entry both committed. Client spans two HTTP transactions; server spans one DB transaction — atomicity mismatch.
- **Cure fit:** domain-boundary restoration (Domain Boundary Leak) + atomicity contract. **Highest blast radius** — CTR/AML correctness; silent bridge failure breaks a compliance guarantee with no operator signal. Partly scoped already (H1–H4 backlog, PRD-065 deferral).

### 2.4 Operational Intelligence (hold%) — CONFIRMED (Projection Drift + Vocabulary Overload)

The same operational facts computed in two decoupled pipelines, with hold% surfaced in only one.

- **Hold% in two decoupled paths (ISSUE-005):** intelligence path divides `win_loss_inventory_cents / estimated_drop_buyins_cents * 100` (`supabase/migrations/20260323165908_create_shift_baseline_service.sql:172-177`; re-derived in `rpc_get_anomaly_alerts`), surfacing **only** as an anomaly trigger; live-metrics path returns both inputs but never divides — no DTO carries `hold_percent` (`services/table-context/shift-metrics/dtos.ts:66-129`); shift report hardcodes `holdPercent: null`.
- **Win/loss suppressed in DTO, re-derived in mapper** — the seam where OpsIntel still consumes legacy TIA inputs (`dtos.ts:107-110` "suppressed per PRD-090 WS5 / SRL-TIA-001"; `service.ts:224-226` re-sums `estimated_drop_buyins_cents`).
- **Two quality vocabularies:** `telemetry_quality: GOOD/LOW/NONE_COVERAGE` vs `readinessState: ready/stale/missing/insufficient_data/compute_failed` — operators cannot relate them.
- **Cure fit:** single-formula-owner / read-time derivation (ISSUE-005 recommends client-side derivation in the mapper across all three DTO levels — no migration). **Cheapest, clearest win** and the natural continuation of the TIA exemplar.

---

## 3. Legacy-Artifact Grep Map

- **`win_loss_inventory_cents` / `win_loss_estimated_cents` / `estimated_drop_buyins_cents`** — referenced in `services/table-context/shift-metrics/{dtos.ts,service.ts}`, `services/reporting/shift-report/{dtos.ts,assembler.ts}`, `services/shift-intelligence/__tests__/`, `services/player-financial/{crud.ts,mappers.ts,index.ts}`, `services/visit/crud.ts`, `services/rating-slip/mappers.ts`. Mostly suppressed/commented in DTOs (TIA remediation in progress) but **still computed live** in migrations `20260114004336` and `20260323165908`. Only component touch is a test (`components/shift-dashboard-v3/__tests__/metrics-table.test.tsx`).
- **`visit_financial_summary`** — view (`20251213180125`; pit-cash-observation UNION added `20260218203729`); consumed by `services/visit/crud.ts`, `services/rating-slip/mappers.ts`, `services/player-financial/{crud.ts,mappers.ts,index.ts}`. This is the cross-context reconstruction surface binding Visit + Rating Slip + Player-Financial — the shared dependency of the §2.1 fracture.

> These statuses drift as remediation proceeds. Re-grep and confirm against the owning domain skill before acting.

---

## 4. Prioritized Order of Attack

| Rank | Domain | Fracture class | Evidence | Why this rank |
|---|---|---|---|---|
| **1** | **MTL / Compliance** | Domain Boundary Leak + atomicity | CONFIRMED, dedicated issue arc | Regulatory blast radius; silent bridge failure breaks a compliance guarantee; UI already merges compliance + financial writes. Partly scoped (H1–H4, PRD-065). |
| **2** | **OpsIntel (hold%)** | Projection Drift + Vocabulary Overload | CONFIRMED + written ISSUE-005 + low-risk fix | Lowest-cost, highest-clarity win; natural continuation of TIA (same win/loss/drop inputs, PRD-090 WS4 TODO). Ships fast, proves the OpsIntel boundary. |
| **3** | **Loyalty** | Propagation + Authority Ambiguity | CONFIRMED structural split; **ACTIVE remediation (e3 experiment, 2026-09)** | Latent liability; real but contained (drift detectable). Ranked third on cost/clarity, but moved first in practice because its theo/accrual seam is the org-graph harness exemplar — the ranking rationale is unchanged, the sequencing is not. See §2.2. |
| **4** | **Visit vs Rating Slip** | Aggregate + Lifecycle Ambiguity | CONFIRMED, currently inert | Structurally deepest, but masked by gaming-day rollover; highest remediation cost (most surfaces). Best sequenced after cheaper wins establish the pattern. |

**Two readings:** if the goal is **risk reduction**, start with MTL/Compliance. If the goal is a **fast exemplar to extend the proven pattern**, start with OpsIntel hold%.

---

## 5. Evidence Quotes

1. *Visit/Rating-Slip cascade gap* — `supabase/migrations/20260116220541_..._start_or_resume_visit.sql:107`: only auto-close path is `-- STEP 6: Close rating slips for stale visits (INV-6)`.
2. *Loyalty balance is a verified-post-hoc projection* — `supabase/migrations/20251213003000_prd004_loyalty_service_schema.sql:175`: "Balance MUST equal SUM(loyalty_ledger.points_delta) - enforced by RPCs and verified by drift detection."
3. *Loyalty reversal defined but unimplemented* — `services/loyalty/dtos.ts:38`: `| 'reversal'`.
4. *MTL isolation rule* — `services/mtl/dtos.ts:15-16`: "MUST NEVER be aggregated with non-compliance authorities."
5. *MTL bridge atomicity hole* — `docs/issues/mtl-rating-slip-glitch/arch-flaw.md:12`: "No HTTP contract for the compliance side-effect… silently breaks the compliance guarantee and the client has no way to notice."
6. *Hold% computed only in intelligence path* — `supabase/migrations/20260323165908_create_shift_baseline_service.sql:172-177`.
7. *Win/loss suppressed in live DTO* — `services/table-context/shift-metrics/dtos.ts:107`: "Win/Loss (suppressed per PRD-090 WS5 / SRL-TIA-001 legacy_alias_disposition)".
8. *ISSUE-005 diagnosis* — `docs/issues/gaps/financial-data-distribution-standard/issues/ISSUE-005-HOLD-SPLIT-BRAIN.md:8`: "Hold percent lives in two completely decoupled paths."

### Key file references
- SIGP §14 candidate reviews: `docs/70-governance/SIGP/SEMANTIC_INTEGRITY_GOVERNANCE_PROTOCOL.md:705`
- Exemplar reviews: `docs/70-governance/SIGP/reviews/post-wave-2/SIGP-001-post-wave-2-financial-surface-truth.md`, `docs/70-governance/SIGP/reviews/table-lifecycle/SIGP-002-table-inventory-win-loss-split-brain.md`
- Hold% issue: `docs/issues/gaps/financial-data-distribution-standard/issues/ISSUE-005-HOLD-SPLIT-BRAIN.md`
- MTL glitch arc: `docs/issues/mtl-rating-slip-glitch/{arch-flaw.md,HARDENING-BACKLOG.md,PRD-065-DEFERRAL-RATIONALLE.md}`
