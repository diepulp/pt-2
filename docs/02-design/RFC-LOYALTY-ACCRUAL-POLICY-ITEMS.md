---
id: RFC-LOYALTY-ACCRUAL-POLICY-ITEMS
title: "Design Brief: Loyalty Accrual Policy Items (Phase 6 gate H-4, items 1–11)"
owner: coordinator (Loyalty Accrual Architecture Discovery arc)
status: Partially accepted — item 4 + containment rule ruled 2026-09-18 (see docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md); items 1–3, 5–11 pending
date: 2026-09-18
affects:
  - RatingSlipService (pin constructors, settlement)
  - LoyaltyService (mint, suggestion, mid-session reward, corrections)
  - ADR-019 (D1 rounding, D2 pin fields), ADR-045 (earn knob), ADR-033 (non-goals), ADR-014 (re-accrual)
gate: H-4 of docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13
constrained_by: H-6, H-3, H-2, H-1 rulings (docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
---

# Design Brief / RFC: The Eleven Accrual Policy Items

> Purpose: put each §8.3(2) policy item to the human with its evidence and its constraints.
> **This RFC does not invent business policy (S-10, FIB §18).** Where a prior ruling or ratified text already fixes an item, it says so and recommends. Where only product intent can decide, it lists options and today's effective behaviour (the no-change default), and **makes no recommendation**.
> §7 lists the rulings.

## 1) Context

- H-4's items bind A and B identically. Several are now narrowed:
  - H-3 sends `abandoned` to item 4 and retro-minting to item 11.
  - H-6 ties completeness to item 6.
  - H-1 makes corrections distinct ledger fact kinds (item 9) and registers the mid-session RPC as a second-author gap (item 10).
- **H-5 depends on H-4.** Items 1, 2 and 5 decide what the ADR-019 D1/D2 reconciliation must say. H-1 set the order: H-4, then H-5, then the SRL records.

**Method (S3 handoff §3a):**
- The touch sets come from plpgsql_check dependencies and a body search of the live catalog.
- The rollover pin constructor is `rpc_resolve_current_slip_context` (`supabase/migrations/20260117170000_fix_resolve_slip_context_policy_snapshot.sql:8`). It is RatingSlip-side: its only caller is `services/rating-slip-modal/rpc.ts`, it writes only `rating_slip`, and the SRM does not register it. Touching it stays inside the §3.1 boundary.
- Local data: 13 slips, all pinned `loyalty_points_v1`, none missing pin keys. `game_settings` seeds carry multipliers 1.0–2.5.
- Evidence rows are cited by register id (CD-nn), not re-narrated.

## 2) Summary

| # | Item | Class | Proposed | Touch set (live functions) |
|---|---|---|---|---|
| 1 | Rounding | **Constrained** by recorded product intent | `floor`; ADR-019 D1 text reconciled at H-5 | mint, suggestion, modal BFF, 3 pin constructors |
| 2 | Missing-pin defaults | **Constrained** by ADR-019 D2 + H-3 totality | no evaluation-time defaults; missing key → `not_computable` | body, mint, modal BFF, 3 constructors |
| 3 | Unit and precision | **Constrained** by Wave-1 + H-2 | integer cents; LA converts from cents (accept the margin effect) | close, move, mint |
| 4 | Abandoned play | **Constrained by containment** (§3.1) | non-operator settlement → no settled theo, no accrual (today's behaviour); the earn question is deferred to a Visit/Exclusion lifecycle arc | settlement routine only (the H-3 seam) |
| 5 | `point_multiplier` | **Constrained** by ADR-045 D1, ADR-033 non-goal, ADR-019 Path 2, H-1 | retire from base accrual | 3 constructors (mint never read it) |
| 6 | Pause treatment | **Constrained** by SRM duration rule | pause-excluded on every path | close, move, duration RPC, modal BFF |
| 7 | Bet of record | **Open (business)** | — (options §4.7) | close, move, pin constructors (dead key) |
| 8 | Historical value posture | **Constrained** by ADR-033 non-goal + P3-1 | keep as stored, labelled `historical_theo`; no recompute | none (no data rewrite) |
| 9 | Correction path | **Partly fixed** by H-1, H-2, ADR-019 Path 4 | Loyalty `adjustment`/`reversal` only for pilot; no re-settlement fact | new LA correction entry (none exists today) |
| 10 | Mid-session reward | **Constrained** by ADR-019 P7 + D3 | retire | `rpc_issue_mid_session_reward`, route, builder |
| 11 | Retro-accrual horizon | **Open (business)**, floor set by H-3 + ADR-014 | — (options §4.11); the no-change default is none | none, or one supervised act |

## 3) Proposed Direction

- **Adopt the eight constrained proposals (items 1, 2, 3, 5, 6, 8, 9, 10).** Each follows from text already ratified or ruled.
- **Rule items 7 and 11 as product decisions.** The arc brings them evidence and today's behaviour. It does not choose.
- **Answer item 4 by containment** (§3.1). It cannot be answered as policy without crossing the boundary.

### 3.1 Containment rule (blast radius)

- The Visit lifecycle is fractured, and so is the rating-slip lifecycle outside settlement. Remediating either is out of scope. If accrual remediation crosses service boundaries, the blast radius grows with every context it touches.
- The arc's only reach into VisitService and PlayerService is the **single seam H-3 accepted**: their RPCs invoke PM's settlement routine, passing a `settle_path`.
- Everything upstream of that call is **input, taken as given**:
  - when and why a slip is closed;
  - the lazy stale-rollover trigger;
  - `end_time` semantics;
  - the visit and slip status model;
  - exclusion enforcement.
- **Test for every H-4 answer:** it must be satisfiable using only (1) PM's settlement routine, (2) LA's accrual boundary, and (3) data the upstream paths already hand over. An answer that needs upstream data that doesn't exist today, or a change to upstream behaviour, is out of bounds. It is recorded as an out-of-arc finding, not decided here.
- Items 1–3 and 5–11 pass this test. They live inside RatingSlipService settlement or LoyaltyService. Item 4's options (b) and (c) fail it.

## 4) Detailed Design (per item)

### 4.1 Rounding (C-2, CD-13, CD-15)
- **Conflict:**
  - ADR-019 D1 says `round(theo × rate)` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:43`).
  - The mint applies `floor`, pinned as `rounding_policy`.
  - A recorded pilot decision chose `floor`: "casino industry standard (conservative, never over-award)", difference ≤ 0.999 points per slip (`docs/00-vision/loyalty-service-extension/LOYALTY-EARN-CONFIG-WIRING-CONTEXT.md:96`, D3 `:114-116`).
- **Proposal:** `floor`, pinned per version. The ADR-019 D1 text is reconciled at H-5.
- **Two defects to retire under control 2:**
  - Old pins without the key are `COALESCE`d to `floor`, so a v1 pin minted under a rule it never pinned (`supabase/migrations/20260318131945_snapshot_rounding_policy.sql:1-30`).
  - The move constructor writes no `rounding_policy` (CD-17).
- **Suggested points use the same rule** (item 1 binds P2/P3, CD-13).

### 4.2 Missing-pin defaults (CD-02, CD-33)
- **Constraints:**
  - ADR-019 D2: `points_conversion_rate` "defaults only if explicitly set here", i.e. in the pin (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57`).
  - H-3 totality: a missing precondition resolves at settlement into `not_computable`, never into a guessed value.
  - ADR-045 D6: "bootstrap default is data, not code".
- A `loyalty` slip without a pin is already impossible (CHECK: `accrual_kind <> 'loyalty' OR policy_snapshot ? 'loyalty'`). The live risk is missing *keys*.
- **Proposal:** the pin constructor fills keys from `game_settings` (data). Evaluation applies **no defaults**. A missing key → `not_computable`. That retires the three default sets (1.5/70/10, 0/60/0, rate 10.0).

### 4.3 Unit and precision of settled theo (CD-06)
- **Constraints:**
  - The column is `bigint` cents, and the governed label is cents (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93`).
  - H-6 renders it under the financial surface contract.
- **Proposal:** integer cents.
- **Consequence of H-2, to accept explicitly:**
  - Today the mint computes points from full-precision dollar theo.
  - Under A, LA consumes stored cents: `points = floor(cents / 100 × rate)`.
  - Cents are rounded at settlement (`(v_theo * 100)::bigint`), so a slip within ½ cent of a points boundary can differ by 1 point from today's mint.
  - The difference is bounded and deterministic. The alternative, storing numeric dollars, reopens CD-06.

### 4.4 Abandoned play (CD-08, S-07): answered by containment
- **Today:** "abandoned" is not a system concept. No status, column or reason carries it; it appears only in two SQL comments. Two upstream paths close a slip without an operator ending play:
  - **Stale gaming-day rollover** (VisitService, `supabase/migrations/20260310004409_player_exclusion_enforcement.sql:159-181`). It fires lazily, only when the same player next checks in on a later gaming day. `end_time` is the time of that return, not the end of play.
  - **Forced close on `hard_block` exclusion** (PlayerService, `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:746-775`). `end_time` is accurate.
  - Both set `status = 'closed'` (no distinct status) and `computed_theo_cents = 0`, and neither freezes bet or duration. Neither reaches accrual.
- **Options (b) and (c) fail containment (§3.1).** Rollover has no true end of play, and neither path freezes a bet. Measuring theo would require changing Visit and Exclusion behaviour.
- **Proposal (contained):** a settlement with `settle_path` ∈ {`rollover`, `exclusion`} publishes `abandoned`, with no settled theo. LA's disposition is not `accrued`. This is today's effective behaviour, now made explicit instead of hidden behind `0`.
- **Deferred, out of arc:** whether forced-exclusion play should earn, and the rollover end-of-play problem. Both need a Visit/Exclusion lifecycle arc. They are recorded as findings, not decided here.

### 4.5 `point_multiplier` (CD-14)
- **Today:** captured into every pin and applied by no SQL. Seeds carry 1.5–2.5, so applying it would multiply points for those games. No operator UI exposes it.
- **Constraints:**
  - ADR-045 D1 names **one** earn knob and forbids others: "No other table, constant, or configuration may independently define a conversion rate" (`docs/80-adrs/ADR-045-point-conversion-two-knob-model.md:44`).
  - The column comment calls it "Promotional multiplier" (`supabase/migrations/20251126131051_game_settings_theo_fields.sql:58`).
  - Promotions are ADR-019 Path 2, a separate additive credit (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`).
  - H-1: promotion is a distinct ledger fact kind.
  - ADR-033 lists "per-game/table dynamic multipliers" as a non-goal, next to recompute pipelines (`docs/80-adrs/ADR-033-LOYALTY-REWARD-DOMAIN-MODEL-SCAFFOLDING-MVP.md:44`).
- **Proposal:** retire it from base accrual and drop it from the pin. Promotional use belongs to Path 2. Applying it would need an ADR-045 amendment *and* would fold a promotion into `base_accrual`, against H-1.

### 4.6 Pause treatment (CD-26, S-02)
- **Constraint:** the SRM fixes `duration_seconds = (end − start) − SUM(pause_intervals)` as server-authoritative (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:418`). Close complies; move uses `now() − start_time` (pause-included).
- **Proposal:** pause-excluded on every settle path. *Which* pause store is authoritative (`pause_intervals` vs `rating_slip_pause`, which no RPC writes) is PRD scope.
- **Reporting delta:** theo on moved slips falls wherever a pause occurred (TARGET §11 risk 4).

### 4.7 Bet of record (CD-27, CD-28) — OPEN
- **Today:**
  - Close freezes `COALESCE(p_average_bet, average_bet)`: the operator's final bet if entered, else the last live bet.
  - Move freezes the same way into a different column.
  - The pin's `avg_bet` key is never written, so the branch that reads it is dead.
- **Already fixed:** *that* the bet freezes into the settled record (F1). The dead key goes.
- **Options:**
  - **(a) operator final, else last live.** This is today's behaviour.
  - **(b) always last live.**
  - **(c) operator final required at settlement.** Missing → `not_computable`.

### 4.8 Historical value posture (CD-04, HG-2, P3-1)
- **Constraints:**
  - ADR-033 lists "retroactive re-rating / recomputation pipelines" as a non-goal (`docs/80-adrs/ADR-033-LOYALTY-REWARD-DOMAIN-MODEL-SCAFFOLDING-MVP.md:45`).
  - The P3-1 refutation: pre-target values are not reproducible, because pins were rewritten (`supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`).
- **Proposal:** keep pre-target values as stored, labelled `historical_theo` (H-1 candidate term). Do not recompute and do not rewrite data.
- **Sub-question for the human:** do pre-target `0` rows stay ambiguous, or are they marked `not_computable`? This proposes **leave as stored**: the true cause of each zero is not recoverable.

### 4.9 Correction path (CD-39)
- **Already fixed:**
  - Corrections are ledger `adjustment`/`reversal` rows, never edits (TARGET §5).
  - They are not authors of `accrued_points` (H-1).
  - A measurement correction, if one exists, is PM-owned (H-2).
  - ADR-019 Path 4 authorizes admin adjustments and reversals (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:36`); the enum has both values, but no RPC writes either.
- **Proposal:** for the pilot, one LA-owned `adjustment`/`reversal` entry (role per ADR-019 `:105`) with a mandatory note. **No re-settlement fact:** that is new PM machinery, fails FIB §11 Q9 for now, and ADR-033 declines recompute.
- This entry is also the repair path for anything the retired `rpc_accrue_on_close` client use used to do (H-3 §4.6).

### 4.10 Mid-session reward (CD-43)
- **Constraints:**
  - ADR-019 P7 chose "suggestion helper output, **no minting**" (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:131-132`).
  - D3: "Deterministic RPCs do not accept computed points" (`:65`).
  - The RPC mints caller-supplied points, has no caller, and its route returns 501.
  - It is H-1's second-author gap.
  - Manual credit already covers discretionary awards.
- **Proposal:** **retire** it. That closes one of the two H-1 second-author paths. The direct-insert policy remains PRD scope.

### 4.11 Retro-accrual horizon (CD-41) — OPEN
- **Already fixed:**
  - No automatic retro-mint (H-3).
  - No automatic re-accrual on later association (`docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:244`).
  - No recompute pipelines (ADR-033).
- **The business question:** players whose closes never accrued (every `ActiveSlipsPanel` close, the server close route, rollover and exclusion) lost points.
- **Options:**
  - **(a) none.** This is today's behaviour and the default.
  - **(b) one supervised make-good**, as item-9 `adjustment` rows (not `base_accrual`), within a named horizon.
  - **(c) a retro `base_accrual` run** through the accrual boundary within a horizon. It cannot use the target's settled theo for pre-target rows (item 8).
- The scale must come from production data, which this arc cannot observe.

## 5) Cross-Cutting Concerns

- **Reporting deltas:**
  - Item 6 lowers theo on paused moved slips.
  - Item 3 moves boundary slips by ±1 point.
  - Item 11 changes point totals only if (b) or (c) is chosen. Item 4 changes none.
  - Item 5 changes nothing observable, since it was never applied.
- **ADR text created for H-5:**
  - ADR-019 D1 (`round` → `floor`, item 1);
  - D2 (defaults, item 2; multiplier removed from the pin, item 5);
  - P7/SRM `:479` (mid-session contract retired, item 10).
- **Security:** item 10 retires one client-callable SECURITY INVOKER minting entry.

## 6) Alternatives Considered

- **Decide items 7 and 11 in the RFC.** Rejected: that is inventing business policy (S-10, FIB §18).
- **Split item 4 by path and repair the upstream data** (a last-activity end bound; freezing bet on forced close). Rejected: it crosses into VisitService and PlayerService lifecycle remediation (§3.1).
- **Keep evaluation-time defaults** (item 2). Rejected: it hides unknown inputs as values, which is exactly the CD-08 sentinel pattern H-3 and H-6 removed.
- **Store settled theo as numeric dollars** (item 3). Rejected: it reopens the two-representations defect (CD-06) and contradicts the governed unit.
- **Apply `point_multiplier`** (item 5). Rejected: it breaks ADR-045 D1 and makes promotion a hidden author of `base_accrual` (H-1).

## 7) Decisions Required

1. **Rounding:** `floor`, pinned per version; ADR-019 D1 reconciled at H-5?
2. **Defaults:** no evaluation-time defaults; the constructor fills from `game_settings`; a missing key → `not_computable`?
3. **Unit:** integer cents, with LA converting from cents and the ±1-point boundary effect accepted?
4. ~~Abandoned play~~ → **CONTAINED** (frozen).
   - `settle_path` is the cause, not the state.
   - `abandoned` = insufficient inputs on an upstream-forced settlement.
   - `not_computable` = the same on an operator settlement.
   - Wording: "preserves today's effective outcome while removing the zero sentinel". §4.4's "today's behaviour" overstated it.
   - ~~Containment rule~~ → adopted as the standing test, and as a migration-boundary "must not change". Boundary item 1 is narrowed.

5. **Multiplier:** retire from base accrual and from the pin?
6. **Pause:** pause-excluded on every settle path?
7. **Bet of record:** (a), (b) or (c)?
8. **Historical posture:** keep as stored, labelled `historical_theo`; pre-target `0` rows left as stored?
9. **Corrections:** one LA `adjustment`/`reversal` entry for the pilot; no re-settlement fact?
10. **Mid-session reward:** retire?
11. **Retro horizon:** (a), (b) or (c); if (b) or (c), what horizon?

## 8) Open Questions (not H-4)

- The authoritative pause store (item 6) and the correction entry's role gate (item 9) are PRD scope.
- Item 11 (b)/(c) needs a production count of closed, eligible slips with no `base_accrual` row. This arc cannot observe production.
- The touch sets in §2 come from a body-search heuristic. plpgsql_check shows use, not read/write (LH-12). Re-confirm at PRD entry.

## Links

- Terminal §9, §11, §13: `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md`
- Rulings: `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`
- Register: `docs/00-vision/loyalty-canonization/30-references/COMPLEXITY-DUPLICATION-REGISTER.md`
- Defect note: `docs/issues/loyalty-ledger/ISSUE-LOYALTY-LEDGER-BASE-ACCRUAL-SECOND-AUTHOR.md`
