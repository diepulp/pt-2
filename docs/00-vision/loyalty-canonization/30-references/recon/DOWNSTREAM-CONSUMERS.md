---
arc: loyalty-accrual-architecture-discovery
phase: 1
agent_role: downstream
evidence_class: B (implementation reality)
date: 2026-09-17
status: working-evidence (FIB §8.1 — not a constitutional act)
worktree: /home/diepulp/projects/pt-2/trees/feat/org-graph (branch feat/org-graph)
gitnexus_index: commit 6b8d9372 (9 commits behind HEAD; brief rule 6 — non-printing surfaces identical)
---

# Downstream consumers of accrued loyalty, balance and theo — Phase 1 reconnaissance

## Summary (5 lines)

1. **Balance has one at-rest representation that every live consumer trusts — `player_loyalty.current_balance`** — read by 6 distinct code paths (loyalty `getBalance`, Player 360 summary, reward eligibility, modal BFF RPC, recognition portfolio, liability snapshot). The three ledger-direct read surfaces (`rpc_get_player_ledger`, `rpc_get_visit_loyalty_summary`, `rpc_get_player_timeline`) serve *history/earned* meanings, not balance; the only balance-vs-ledger controls (`mv_loyalty_balance_reconciliation`, `rpc_reconcile_loyalty_balance`) have **zero readers/callers** — audit claim "both DEAD" **VERIFIED**.
2. **Theo reaches consumers under five representations** — `rating_slip.computed_theo_cents` (materialized at close, cents), `rating_slip.legacy_theo_cents`, `AccrueOnCloseOutput.theo` (FinancialValue source `loyalty.theo`), `suggestedTheo` (two SQL formulas selected by env flag `NEXT_PUBLIC_USE_MODAL_BFF_RPC`, source label `rating_slip.theo`), and Player 360 `sessionValue.theoEstimate` (TypeScript re-derivation via `lib/theo.ts`). e3 E-01 chain **VERIFIED**: `lib/theo.ts` has exactly one importer, `services/player360-dashboard/crud.ts:21`; only `calculateTheoFromDuration` is reached; the other four exports have no external callers.
3. **Liability chain exists end-to-end but its producer is unscheduled**: `loyalty_liability_snapshot` → `services/measurement` → shift-report assembler → web section + PDF + email. However `rpc_snapshot_loyalty_liability` has **no caller anywhere** (no route, cron, workflow, script, seed or test) — diagnosis L-01/L-02 "LIVE (feeds shift report)" is **STALE on liveness**: the path is wired, the fact is never produced unless invoked by hand. Formula `SUM(player_loyalty.current_balance) × active cents_per_point` **VERIFIED**.
4. **Outbox**: `loyalty_outbox` still exists (`types/database.types.ts:1317`) and still has **no consumer** (L-06 **VERIFIED**); the only relay (`.github/workflows/outbox-relay-trigger.yml` → `/api/internal/outbox-relay`) drains `finance_outbox` only. Printing consumes `loyalty_ledger.id` as a correlation reference only, never a balance or accrued amount.
5. **Four re-derivations of an owned meaning** (FIB §4.9): Player 360 theo in TS; BFF-inline suggestion formula (L-21) in SQL; client-side post-debit balance in `comp-confirm-panel.tsx:89`; TS pre-check of balance sufficiency in `issueComp`. Plus two **label collisions** to report under FIB §18: `points_earned` (ledger SUM vs hard-coded `0`) and `theo` (five representations). Several loyalty UI surfaces are **unmounted** (`LoyaltyPanel`, `RecognitionCard`, `useLoyaltyLedger`, `useLoyaltySuggestion`) — the audit's "only Tier-1 ledger-direct surface" has no page behind it.

---

## 0. Evidence standing — what rests on the graph, what rests on grep

| Claim family | Source | Standing |
|---|---|---|
| TS caller/callee edges for `lib/theo.ts`, loyalty `crud.ts`/`http.ts`, player360 `crud.ts`/`mappers.ts`, measurement `queries.ts`/`mappers.ts`, hooks, assembler, `getModalDataViaRPC` | `[gitnexus: context(...)]` — every call returned `epistemic=lower-bound` with all `causes` = 0 (boundary reason: scope-extraction completeness not recorded for this index). `impact(direction="upstream")` returned `impactedCount:0, partial:true` for **every** target and is therefore **not used** as evidence. | Graph incoming edges cited, then **closed by worktree grep** in every row below. |
| SQL functions, views, MV, triggers, `.rpc('…')` boundaries, cron/workflow, printing | worktree `grep -rn` / `sed -n` only (brief rule 6, SQL layer). | grep. |
| Prior-doc claims | `[prior: …]` then VERIFIED / STALE / NOT RE-VERIFIED. | see §5. |

Note: `docs/issues/loyalty-split-brain/LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` **is not present in this worktree** (`find` returned nothing); its claims are cited from the agent memory summary of that audit and marked accordingly.

---

## 1. Representation inventory — every distinct form of "accrued loyalty", "balance", "theo" at rest or in flight

| # | Representation | Kind | Producer (anchor) | Readers (anchor) |
|---|---|---|---|---|
| R1 | `loyalty_ledger` rows (`points_delta`, `reason`, `rating_slip_id`, `idempotency_key`, `metadata`) | table (append-only) | accrual/redeem/credit/promo RPCs — producer side, out of my scope | `rpc_get_player_ledger` `supabase/migrations/20260304172336_prd043_d2_remove_loyalty_p_casino_id.sql:58`; `rpc_get_visit_loyalty_summary` `…20260303212259_fix_prd017_rpcs_dropped_set_rls_context.sql:105-115`; `rpc_get_player_timeline` `…20260129205310_fix_timeline_rpc_cents_to_dollars.sql:235-253`; `rpc_reconcile_loyalty_balance` `…20260304172336…:473`; TS direct: `services/player360-dashboard/crud.ts:354-359, 404-420`; `services/loyalty/cadence.ts:143-150, 202-210`; view `measurement_audit_event_correlation_v` `…20260307115131_adr039_measurement_views.sql:23` |
| R2 | `player_loyalty.current_balance` (+ `tier`) | table column (cache/projection) | RPC arithmetic on write — producer side | `services/loyalty/crud.ts:466-470,492`; `services/player360-dashboard/crud.ts:115-120`; `services/loyalty/reward/crud.ts:731-737`; `rpc_get_rating_slip_modal_data` `…20260424024019_prd070_rename_modal_bff_total_cash_out.sql:176,294`; `rpc_lookup_player_company` `…20260313190519_prd051_company_scoped_recognition.sql:197,203,209`; `rpc_snapshot_loyalty_liability` `…20260307115101_adr039_rpc_snapshot_loyalty_liability.sql:70` |
| R3 | `mv_loyalty_balance_reconciliation` (`ledger_balance = SUM(points_delta)`) | materialized view | `…20251213003000_prd004_loyalty_service_schema.sql:303-311` | **none** — no `REFRESH MATERIALIZED VIEW` anywhere in `supabase/ app/ services/ scripts/`; no `.from('mv_loyalty…')` in app code (grep). |
| R4 | `loyalty_liability_snapshot` (`total_outstanding_points`, `estimated_monetary_value_cents`, `player_count`, `valuation_policy_version`, `valuation_effective_date`) | table (daily snapshot) | `rpc_snapshot_loyalty_liability` `…20260307115101…:68-104` — **no caller in repo** (grep across `app services hooks lib scripts supabase .github e2e types`: only migrations + `types/database.types.ts`) | `services/measurement/queries.ts:244-249` |
| R5 | `PlayerLoyaltyDTO { currentBalance, tier, … }` | DTO in flight | `services/loyalty/mappers.ts:448`; `dtos.ts:103-111` | routes `app/api/v1/loyalty/balances/route.ts:47`, `app/api/v1/players/[playerId]/loyalty/route.ts:47`; hook `hooks/loyalty/use-loyalty-queries.ts:46-57` |
| R6 | `LedgerPageResponse` (entries + cursor) | DTO in flight | `services/loyalty/crud.ts:532` → `rpc_get_player_ledger` | `app/api/v1/loyalty/ledger/route.ts:43` → `services/loyalty/http.ts:166-195` → `useLoyaltyLedger` `hooks/loyalty/use-loyalty-queries.ts:90-100` → **no component** (graph incoming `{}`; grep confirms) |
| R7 | `AccrueOnCloseOutput.theo` = `FinancialValue{ source:'loyalty.theo', type:'actual', completeness:'complete' }`, `pointsDelta`, `balanceAfter` | DTO in flight (accrual result) | `services/loyalty/mappers.ts:218-224` from `rpc_accrue_on_close` returns (`types/database.types.ts` Functions `rpc_accrue_on_close.Returns: balance_after, points_delta, theo`) | `app/api/v1/loyalty/accrue/route.ts:49`; close-slip hook invalidations `hooks/rating-slip-modal/use-close-with-financial.ts:212-221` |
| R8 | `SessionRewardSuggestionOutput { suggestedTheo, suggestedPoints, policyVersion, maxRecommendedPoints }` | DTO in flight (estimate) | (a) `evaluate_session_reward_suggestion` via `services/loyalty/crud.ts:411` → `mappers.ts:325-336`; (b) inline copy inside `rpc_get_rating_slip_modal_data` `…20260424024019…:183-208` → `services/rating-slip-modal/rpc.ts:243-251` | `app/api/v1/loyalty/suggestion/route.ts:43` → `useLoyaltySuggestion` (**no component**); modal-data route `app/api/v1/rating-slips/[id]/modal-data/route.ts:80-90` (legacy) / `:147` (RPC) → `components/modals/rating-slip/rating-slip-modal.tsx:594, 865-866` |
| R9 | `rating_slip.computed_theo_cents` / `legacy_theo_cents` | table columns (materialized at close) | `…20260307114918_adr039_close_slip_materialize_theo.sql`; stale-slip zeroing `…20260310004409_player_exclusion_enforcement.sql:159-167` — producer side | `services/measurement/queries.ts:92-101`; views `…20260307115131…:18`; `hooks/dashboard/use-table-slip-analytics.ts:66,85,125` |
| R10 | `PlayerSummaryDTO.sessionValue.theoEstimate` (dollars, TS-computed) | DTO in flight (re-derived) | `services/player360-dashboard/crud.ts:231-244, 282-285` via `lib/theo.ts:101-114` | `hooks/player-360/use-player-summary.ts:81` → `components/player-360/summary/summary-band.tsx:137`; `hooks/player-360/use-player-eligibility.ts:81,85` (computes then discards theo) |
| R11 | `RewardsEligibilityDTO.pointsAvailable` | DTO in flight (balance re-labelled) | `services/player360-dashboard/mappers.ts:298-385` (`:313 const points = loyaltyBalance.balance`) | `components/player-360/rewards/rewards-eligibility-card.tsx:100-103` |
| R12 | `rpc_get_visit_loyalty_summary` → `{points_earned: SUM(points_delta WHERE >0)}` | Json RPC (visit-scope earned) | `…20260303212259…:105-115` | called inside SQL by `rpc_get_player_recent_sessions` `…20251229154018_adr024_visit_rpcs.sql:348,405` → `services/visit/dtos.ts:325` → `components/player-sessions/start-from-previous.tsx:233`; also `services/security/__tests__/rls-context.integration.test.ts:531` |
| R13 | `rpc_get_visit_live_view` → `session_points_earned` | Json RPC field | `…20260403202628_fix_function_search_path_sec_s3.sql:296` — **`v_points_earned := 0` hard-coded** (comment: "loyalty_accrual table doesn't exist yet") | `services/visit/dtos.ts:251`; `services/rating-slip/mappers.ts:302,364`; **no UI display found** (grep `sessionPointsEarned|session_points_earned` in `components app hooks` → none) |
| R14 | Timeline events `points_earned` (`amount = points_delta`, `reason` in metadata) | Json RPC rows | `rpc_get_player_timeline` `…20260129205310…:235-253` (reasons `base_accrual`,`promotion`, `points_delta>0`) | `services/player-timeline/crud.ts:84`; `services/player360-dashboard/crud.ts:124,514`; `components/player-360/timeline/types.ts:28,52,125,320`; `app/(dashboard)/players/[playerId]/timeline/_components/timeline-panel.tsx:36` |
| R15 | `RewardHistoryItemDTO.amount = Math.abs(points_delta)` (reason='redeem') | DTO in flight | `services/player360-dashboard/crud.ts:404-420`; `mappers.ts:489-517` | reward history card (player-360) — graph `getRewardHistory` incoming `{}`; hook consumer not traced (see Not covered) |
| R16 | `LoyaltyLiabilityDto { totalOutstandingPoints, estimatedMonetaryValueCents, centsPerPoint (LIVE policy), playerCount, snapshotDate }` | DTO in flight | `services/measurement/mappers.ts:276-293` (`:289 centsPerPoint: policy?.cents_per_point` — **live**, not `snapshot.valuation_policy_version`) | `components/measurement/loyalty-liability-widget.tsx:59-85`; `services/reporting/shift-report/assembler.ts:301,518-526` → `dtos.ts:165-166,216` → `pdf/sections/loyalty-liability.tsx:40-63`, `components/reports/shift-report/sections/loyalty-liability.tsx` |
| R17 | `TheoDiscrepancyDto` (computed vs legacy cents) | DTO in flight (control) | `services/measurement/mappers.ts:31-55` | `components/measurement/theo-discrepancy-widget.tsx:40`; assembler `:421-422` → `pdf/sections/rating-coverage.tsx:62-82`; web `components/reports/shift-report/sections/rating-coverage.tsx:120-165` |
| R18 | Recognition `portfolioTotal = SUM(pl.current_balance)` across company properties, `localBalance` | Json RPC | `rpc_lookup_player_company` `…20260313190519…:196-209` | `services/recognition/mappers.ts:75-76,131-132`; `components/player-dashboard/loyalty-entitlement-display.tsx:62`; `redeem-loyalty-dialog.tsx:67` — via `recognition-card.tsx:25-26`, which has **no page mount** (grep) |
| R19 | `loyalty_valuation_policy.cents_per_point` (active) | table | admin route `app/api/v1/loyalty/valuation-policy/route.ts:128` | `hooks/loyalty/use-loyalty-queries.ts:193-212` (**direct browser-client select**); `components/player-360/header/issue-reward-button.tsx:79`; `services/measurement/queries.ts:251-256`; snapshot RPC `:55-59` |
| R20 | `loyalty_outbox` rows | table (event) | promo path — producer side | **none** (grep `loyalty_outbox` in non-test app code: only `services/loyalty/README.md:15,108`, `scripts/adr015-rls-scanner.sh:436`) |
| R21 | Printing `ledger_id` reference on comp slip | print payload | `services/loyalty/printing/http.ts:86,202` | `lib/print/templates/comp-slip.ts:27-28`; `services/loyalty/printing/templates/build-receipt.ts:161` — reference only (`dtos.ts:6,31` "READ-ONLY correlation sources") |

---

## 2. Consumer matrix

Legend — **Consumes**: raw / theo / points / balance / provenance / projection (FIB §10). **Re-derives?**: Y = recomputes an already-owned meaning (FIB §4.9). **Pres-only**: presentation-only surface. **Break if**: what changes would break it.

### 2.1 Loyalty balance derivation (task item 1)

| Consumer | Location | Consumes | Source | Re-derives? | Pres-only | Break if… |
|---|---|---|---|---|---|---|
| `getBalance` (loyalty service) | `services/loyalty/crud.ts:452-503` — `.from('player_loyalty').select('*')` `:466-470`; `current_balance ?? 0` `:492` | balance, tier | R2 column | N (but tolerates "old schema `balance`" per comment `:464-465, 481`) | N | column renamed / balance moved to ledger-derived read |
| `LoyaltyService.getBalance` wrapper → routes | `app/api/v1/loyalty/balances/route.ts:47`; `app/api/v1/players/[playerId]/loyalty/route.ts:47` | R5 DTO | via getBalance | N | N | DTO shape |
| `getPlayerLoyalty` HTTP fetcher → `usePlayerLoyalty` | `services/loyalty/http.ts:149-156` `[gitnexus: context("getPlayerLoyalty") — 1 incoming (hooks queryFn), lower-bound]`; `hooks/loyalty/use-loyalty-queries.ts:46-57` `[gitnexus: context("usePlayerLoyalty") — 2 incoming: LoyaltyPanel, usePlayerDashboard, lower-bound]`; grep: `components/player-dashboard/loyalty-panel.tsx:17,74`; `hooks/player-dashboard/use-player-dashboard.ts:21,98` | balance | R5 | N | Y | — **neither caller is mounted** from any page (grep `LoyaltyPanel` outside its file: only a doc comment `use-player-dashboard.ts:77`) |
| Player 360 summary loyalty read | `services/player360-dashboard/crud.ts:115-120` `.from('player_loyalty').select('*')`; `parseLoyaltyData` `mappers.ts:95-109` (`current_balance ?? balance ?? 0`) `[gitnexus: context("parseLoyaltyData") — 1 incoming getPlayerSummary, lower-bound]` | balance, tier | R2 (bypasses LoyaltyService — raw row, own tolerant parser) | N | N | column rename; a second casino row (query has **no `casino_id` filter** `:117-119` vs loyalty `getBalance:469`) |
| `mapToRewardsEligibility` → `pointsAvailable` | `services/player360-dashboard/mappers.ts:298-385` (`:313`) `[gitnexus: context — 1 incoming getPlayerSummary]`; `hooks/player-360/use-player-eligibility.ts:81,85`; `components/player-360/rewards/rewards-eligibility-card.tsx:100-103` (mounted `app/(dashboard)/players/[playerId]/timeline/_components/filter-panel.tsx:86`) | balance (as eligibility) | R11 ← R2 | N | Y | balance semantics (e.g. held vs available) |
| Reward eligibility service | `services/loyalty/reward/crud.ts:731-737` `.from('player_loyalty').select('current_balance, tier')` `[gitnexus: context("listEligibleRewards") — 1 incoming index wrapper]`; route `app/api/v1/rewards/eligible/route.ts:46` | balance, tier | R2 | N | N | column; **no `casino_id` filter** `:733-734` |
| Modal BFF RPC balance | `…20260424024019…:176, 291-294` → `services/rating-slip-modal/rpc.ts:245` → `components/modals/rating-slip/rating-slip-modal.tsx:593, 816, 837` | balance | R2 (SQL) | N | N | column |
| Modal legacy path balance | `app/api/v1/rating-slips/[id]/modal-data/route.ts:80, 295` via `loyaltyService.getBalance` | balance | R5 | N | N | — |
| `issueComp` sufficiency pre-check | `services/loyalty/crud.ts:876-880` (`currentBalance < pointsCost`) then `rpc_redeem` `:895` `[gitnexus: context("issueComp") — calls getBalance; 1 incoming index wrapper]` | balance | R5 | **Y** — TS duplicates the debit guard the RPC must also enforce (RPC-side guard NOT RE-VERIFIED here) | N | RPC semantics change (allowOverdraw) |
| `comp-confirm-panel` post-debit | `components/loyalty/comp-confirm-panel.tsx:33,73,89,190,212` (`postDebitBalance = currentBalance - pointsCost`) fed by `issue-reward-drawer.tsx:53,90,172` ← `issue-reward-button.tsx:51,71,130` | balance | prop | **Y** — client re-derives post-redeem balance that `rpc_redeem` returns as `balance_after` (`dtos.ts:221`) | Y | prop default: header path `components/player-360/header/player-360-header-content.tsx:539-551` passes **no `currentBalance`** → default `0` at `issue-reward-button.tsx:71` → panel shows "0 pts available" and negative post-debit; modal path passes real balance `rating-slip-modal.tsx:837` |
| Recognition portfolio | `rpc_lookup_player_company` `…20260313190519…:196-209` → `services/recognition/mappers.ts:75-76,131-132` → `components/player-dashboard/loyalty-entitlement-display.tsx:62`, `redeem-loyalty-dialog.tsx:67` | balance (cross-casino SUM) | R2 aggregated across casinos | **Y** — portfolio aggregate over cache | Y | `RecognitionCard` **unmounted** (grep); cross-tenant meaning of "balance" |
| Liability snapshot | `…20260307115101…:68-73` `SUM(current_balance), COUNT(*) FROM player_loyalty` | balance (casino SUM) | R2 | **Y** — sums cache, not ledger (L-02) | N | see §2.2 |
| Reconcile RPC | `services/loyalty/crud.ts:565-600` → `rpc_reconcile_loyalty_balance` `…20260304172336…:473` live `SUM(ll.points_delta)` | ledger SUM vs cache | R1 vs R2 | control | N | **no caller** (grep `reconcileBalance` outside `services/loyalty/`: none; no route) |
| Reconcile MV | R3 | ledger SUM | R1 | control | N | **never refreshed, never read** |

### 2.2 Projections (task item 2)

| Surface | Location | Consumes | Source | Re-derives? | Pres-only | Break if… |
|---|---|---|---|---|---|---|
| `rpc_snapshot_loyalty_liability` → `loyalty_liability_snapshot` | `…20260307115101…:55-59` active policy, `:68-73` SUM cache, `:77 v_total_points * cents_per_point`, `:82-104` upsert on `(casino_id, snapshot_date)` | balance SUM × live rate | R2 + R19 | Y | N | **no invocation path exists** (grep); every downstream shows "unavailable" until called by hand |
| `queryLoyaltyLiability` / `mapLoyaltyLiabilityRow` | `services/measurement/queries.ts:238-271` (`:244` snapshot latest, `:251-256` **live** policy); `mappers.ts:276-293` `[gitnexus: context — 1 incoming MeasurementService.getSummary#2 each, lower-bound]`; `index.ts:106,141` | projection + live rate | R4 + R19 | N (but composes two as-ofs) | N | snapshot columns; `valuation_policy_version` is stored but **not surfaced** |
| `mv_loyalty_balance_reconciliation` | `…20251213003000…:303-320` | ledger SUM | R1 | — | — | dead |
| `services/loyalty/rollups.ts` | `:136-141` `rpc_promo_exposure_rollup` | promo coupon exposure (not accrual) | promo tables | N | N | out of accrual scope (FIB §4.4); consumers `hooks/dashboard/use-promo-exposure.ts:21-22`, `hooks/loyalty/promo-instruments/use-promo-exposure.ts:21-22` |
| `services/loyalty/selects.ts` | `:14` ledger detail select string (29 lines) | — | R1 column list | N | N | column list |
| `rating_slip.computed_theo_cents` (materialized theo) | R9 | theo at close | slip columns | — | — | see §2.4 |
| Player 360 `theoEstimate` | R10 | theo (TS) | slip raw inputs | **Y** | N | see §2.3 |

### 2.3 Player 360 (task item 3) — e3 E-01 chain

`lib/theo.ts` exports: `calculateTheo :67-80`, `calculateTheoFromDuration :101-114`, `calculateTheoPerHour :123-131`, `calculatePointsFromTheo :158-190`, `calculateSessionRewards :204-219`.
`[gitnexus: context("calculateTheoFromDuration") — 2 incoming: calculateSessionRewards (internal), getPlayerSummary; lower-bound]`, `[context("calculateTheo") — 1 incoming: calculateTheoFromDuration only]`, `[context("calculatePointsFromTheo") — 1 incoming: calculateSessionRewards only]`, `[context("calculateSessionRewards") — 0 incoming]`. Grep closes the lower bound: the **only importer** in `app services hooks components lib` is `services/player360-dashboard/crud.ts:21` (`import { calculateTheoFromDuration }`). ⇒ `calculatePointsFromTheo`, `calculateSessionRewards`, `calculateTheoPerHour` are **dead in application code** (tests not counted).

| Field surfaced | Location | Consumes | Source | Re-derives? | Pres-only | Break if… |
|---|---|---|---|---|---|---|
| `sessionValue.theoEstimate` | `services/player360-dashboard/crud.ts:152-169` (select `average_bet, accumulated_seconds, policy_snapshot, status` for `open`,`paused`), `:231-244` reduce via `extractTheoSettings` `mappers.ts:40-66` + `calculateTheoFromDuration`, `:282-285` override; `dtos.ts:35`; `[gitnexus: context("getPlayerSummary") — 2 incoming: use-player-summary queryFn, use-player-eligibility queryFn; outgoing includes calculateTheoFromDuration, extractTheoSettings, parseLoyaltyData, mapToRewardsEligibility; lower-bound]` grep-confirmed `hooks/player-360/use-player-summary.ts:16,81`, `use-player-eligibility.ts:16,81` | raw measurement (avg_bet, accumulated_seconds, `policy_snapshot.loyalty.house_edge/decisions_per_hour`) | `rating_slip` raw | **Y** — third theo formula; differs from SQL suggestion (`…20260424024019…:187-192`: avg_bet from snapshot first, default 60 decisions/h, `open` only) and from `computed_theo_cents` (cents, close-time); TS sums open **and paused** slips, dollars, no `policy_version` | N | any change to `policy_snapshot.loyalty` shape, `accumulated_seconds` semantics, or a decision that theo has one owner |
| `SummaryBand` "Theo (Estimated)" | `components/player-360/summary/summary-band.tsx:137` (mounted `…/timeline/_components/summary-panel.tsx:45,99`) | theo (R10) | DTO | N | Y | DTO field |
| `rewardsEligibility.pointsAvailable` | `mappers.ts:313`; `rewards-eligibility-card.tsx:100-103` | balance | R2 via `parseLoyaltyData` | N | Y | — |
| `use-player-eligibility` | `hooks/player-360/use-player-eligibility.ts:81,85` `select: data.rewardsEligibility` | balance | runs full `getPlayerSummary` (theo computed and discarded) | N | N | cost only |
| `snapshot.todayTheo` | `components/player-360/snapshot/card.tsx:51,230-237,384-385` | theo | **no producer** — grep `todayTheo` outside card.tsx: none | — | Y | dead optional field |
| Reward history (`Math.abs(points_delta)`) | `crud.ts:395-495` (`:404-420` reason='redeem'); `mappers.ts:489-517` | ledger rows (redemptions) | R1 direct (bypasses LoyaltyService) | N | Y | ledger columns `points_delta`, `reason`, `staff_id` |
| Per-visit cadence count | `crud.ts:340-370` (`:354-359` `.from('loyalty_ledger')…reason='redeem'`) | ledger rows | R1 direct | N | N | reason enum |
| Timeline `points_earned` events | R14 | ledger rows (accrual/promotion, positive) | R1 via RPC | N | Y | reason enum; sign convention |
| `IssueRewardButton` (header) | `player-360-header-content.tsx:539-551` (no `currentBalance` prop) → `issue-reward-button.tsx:71` default `0`; `:79 useValuationRate` | balance (defaulted), rate | prop / R19 | N | N | see §2.1 comp-confirm row — **wrong-meaning default** |

### 2.4 Dashboards, pit views, table views, rating-slip modal (task item 4)

| Surface | Location | Consumes | Source | Re-derives? | Pres-only | Break if… |
|---|---|---|---|---|---|---|
| Rating-slip modal — balance + suggestion | `components/modals/rating-slip/rating-slip-modal.tsx:593-594, 816-826 ("Refresh points balance"), 846-866 ("+N pts")`; data via `app/api/v1/rating-slips/[id]/modal-data/route.ts` | balance, points estimate (theo not displayed) | R2/R8 | N in component | Y | which formula produced `suggestedPoints` (see next two rows) |
| Modal-data route — path switch | `route.ts:102-104` `isRpcEnabled = process.env.NEXT_PUBLIC_USE_MODAL_BFF_RPC === 'true'`; `:142-150` RPC path `getModalDataViaRPC` `[gitnexus: context — 1 incoming route GET]`; `:173-190` legacy path (`loyaltyService.getBalance` `:80`, `.evaluateSuggestion(slipId).catch(() => null)` `:82`) | — | env flag | — | — | flag value selects between two suggestion formulas |
| `rpc_get_rating_slip_modal_data` inline suggestion (**L-21**) | `…20260424024019…:183-208` — comment "inline evaluate_session_reward_suggestion logic"; formula `avg_bet(snapshot→slip) × house_edge/100 × duration/3600 × decisions_per_hour(default 60)`, `suggested_points = ROUND(theo × points_conversion_rate(default 0))`, `status='open'` only | raw measurement + policy snapshot | slip raw | **Y** — duplicates `evaluate_session_reward_suggestion` | N | any change to the canonical suggestion/theo formula that is not mirrored here |
| `evaluate_session_reward_suggestion` (canonical estimate) | `services/loyalty/crud.ts:404-439` (`:411`) `[gitnexus: context("evaluateSuggestion") — 1 incoming index wrapper]`; route `app/api/v1/loyalty/suggestion/route.ts:43`; hook `useLoyaltySuggestion` `use-loyalty-queries.ts:166-178` `[gitnexus: context — 0 incoming]` (grep: **no component**) | theo, points estimate | SQL | (producer side — accrual-core) | — | the hook/route are reachable only via the modal legacy path |
| Pit analytics panel | `hooks/dashboard/use-table-slip-analytics.ts:66,85,118-129` (`select … computed_theo_cents`, `status='closed'`, sums `theoCents` per segment) `[gitnexus: context("useTableSlipAnalytics") — 1 incoming AnalyticsPanel]`; `components/pit-panels/analytics-panel.tsx:138` | theo (materialized, cents) | R9 direct browser-client read | N | Y | `computed_theo_cents` semantics (stale slips are zeroed `…20260310004409…:159-167`, so segment theo silently excludes abandoned play) |
| Shift dashboard v3 theo slots | `components/shift-dashboard-v3/shift-dashboard-v3.tsx:214 (data-slot="theo-kpi"), :284 (theo-sidebar)` | — | **empty placeholders** (grep for fillers: none) | — | Y | nothing today |
| Close-with-financial / move-player invalidations | `hooks/rating-slip-modal/use-close-with-financial.ts:212-221`; `use-move-player.ts:299-307` | (cache keys only) | React Query keys `['loyalty','balance'…]`, `['loyalty','ledger'…]` | N | N | key factory shape (`services/loyalty/keys.ts`) |
| Start-from-previous "pts" | `components/player-sessions/start-from-previous.tsx:233` ← `services/visit/dtos.ts:325` ← `rpc_get_player_recent_sessions` ← `rpc_get_visit_loyalty_summary` (R12) | points earned per visit (positive ledger SUM) | R1 via SQL | N | Y | ledger sign/reason semantics; meaning "earned" ≠ "balance" |
| Live-view `session_points_earned` | R13 (`:= 0`) | constant | stub | — | — | no UI reads it (grep) — dead field carried in `services/visit/dtos.ts:251`, `services/rating-slip/mappers.ts:302,364` |
| Mid-session reward | `app/api/v1/loyalty/mid-session-reward/route.ts:68` returns "not implemented"; `services/loyalty/mid-session-reward.ts:46` builder; no `.rpc('rpc_issue_mid_session_reward')` in app code (grep) | — | — | — | — | dead surface |

### 2.5 Measurement / discrepancy queries (task item 5)

| Surface | Location | Consumes | Source | Class note |
|---|---|---|---|---|
| Theo discrepancy (MEAS-001) | `services/measurement/queries.ts:80-101` (`ABS(computed − legacy)/legacy`, `legacy_theo_cents IS NOT NULL`); `mappers.ts:25-100`; widget `components/measurement/theo-discrepancy-widget.tsx:40`; shift report `assembler.ts:421-422` → PDF `pdf/sections/rating-coverage.tsx:62-82`; web `components/reports/shift-report/sections/rating-coverage.tsx:120-165` | R9 both columns | slip columns | control — compares two materialized theo representations; **web passes `discrepancyRate` to `formatPercent` `:165` while PDF passes `rate * 100` `pdf…:74`** (presentation inconsistency, NOT RE-VERIFIED which is correct) |
| Balance reconciliation | R3 MV + `rpc_reconcile_loyalty_balance` | R1 vs R2 | — | control, **dead** (no reader/caller) |
| Audit-event correlation | `components/modals/rating-slip/audit-trace-section.tsx:82,88` reads `loyalty_ledger_id` from `measurement_audit_event_correlation_v` (`…20260307115131…:18,23`: exposes `computed_theo_cents, legacy_theo_cents, ll.points_delta AS loyalty_points_delta`) | provenance (ledger id ↔ slip ↔ audit) | R1 + R9 via view | control / provenance consumer |
| `scripts/outbox-proof/drift-check.ts` | `scripts/outbox-proof/` | finance outbox only | — | not loyalty (grep `loyalty` in that dir: none) |
| `scripts/verify-mtl-loyalty-boundary.sh` | `:60-68` expects `usePlayerLoyalty` in `player-loyalty-widget.tsx` | — | — | **stale**: `find components -name "player-loyalty-widget*"` → none |

### 2.6 Reporting (task item 6) — exact liability path

`loyalty_liability_snapshot` (R4) → `queryLoyaltyLiability` `services/measurement/queries.ts:238-271` → `mapLoyaltyLiabilityRow` `mappers.ts:276-293` → `MeasurementService.getSummary` `index.ts:106,141` → shift-report `assembler.ts:30,110,151` (`measurement.getSummary(params.casinoId)`), `:184-187` extract, `:301` `buildLoyaltyLiability` `[gitnexus: context — 1 incoming buildReport]`, `:518-526` → `ShiftReportDTO.loyaltyLiability` `dtos.ts:165-166,216` → PDF `services/reporting/shift-report/pdf/sections/loyalty-liability.tsx:19-67` (Outstanding Points / Enrolled Players / Dollar Liability / Valuation Rate) and web `components/reports/shift-report/sections/loyalty-liability.tsx` → routes `app/api/v1/reports/shift-summary/pdf/route.ts`, `…/send/route.ts`, actions `app/actions/email/send-shift-report.ts`, `retry-shift-report.ts`, page `app/(dashboard)/admin/reports/shift-summary/page.tsx`.

| Consumer | Consumes | Source | Re-derives? | Break if… |
|---|---|---|---|---|
| PDF/web "Dollar Liability" | `estimated_monetary_value_cents` (rate at snapshot time) | R4 | N | snapshot never produced → section renders "Loyalty liability data unavailable." `pdf…:22-33` |
| PDF/web "Valuation Rate" | `centsPerPoint` **live** (`mappers.ts:289`) | R19 | N | rate changed after snapshot → $ and rate on the same page disagree (L-02 "contradiction by construction" VERIFIED) |
| Measurement dashboard widget | same DTO | `components/measurement/measurement-reports-dashboard.tsx:33,95` | N | same |
| Theo discrepancy badge (DEC-002) | R17 | R9 | N | `legacy_theo_cents` dropped |
| MTL / compliance reports | grep `loyalty|theo` in `services/mtl/*.ts`: only "append-only ledger" wording (`services/mtl/crud.ts:4`, `index.ts:8,53`); `hooks/mtl/use-mtl-entries.ts:80` comment | none | — | MTL does not consume loyalty or theo |

### 2.7 APIs and server actions (task item 7)

| Route | Loyalty/theo field returned | DTO used | Raw-row leak? |
|---|---|---|---|
| `GET /api/v1/loyalty/balances` `route.ts:47` | `PlayerLoyaltyDTO` | published (`services/loyalty/dtos.ts:103`) | no |
| `GET /api/v1/players/[playerId]/loyalty` `route.ts:47` | same | published | no |
| `GET /api/v1/loyalty/ledger` `route.ts:43` | `LedgerPageResponse` | published | no; **no UI consumer** |
| `GET /api/v1/loyalty/suggestion` `route.ts:43` | `SessionRewardSuggestionOutput` | published | no; **no UI consumer** |
| `POST /api/v1/loyalty/accrue` `route.ts:49` | `AccrueOnCloseOutput` (theo FinancialValue, balanceAfter) | published | no |
| `GET /api/v1/rating-slips/[id]/modal-data` | `loyalty.currentBalance`, `loyalty.suggestion.{suggestedPoints,suggestedTheo,policyVersion}` | `RatingSlipModalDTO` `services/rating-slip-modal/dtos.ts:117,134-135` — a **BFF composite** (RPC path builds it from SQL, not from Loyalty DTOs) | RPC path: Loyalty fields assembled in SQL outside LoyaltyService (`…20260424024019…:176,183-208,291-294`) — cross-context DTO rule bypassed |
| `GET /api/v1/rewards/eligible` `route.ts:46` | `pointsAvailable`-style eligibility | reward DTOs | reads `player_loyalty` directly inside Loyalty context (allowed) |
| `GET/PUT /api/v1/loyalty/valuation-policy` `route.ts:61,128` | `ValuationPolicyDTO` | published | no |
| `POST /api/v1/players/redeem-loyalty` `route.ts:48` | `RedemptionResult { ledgerId, localBalance, portfolioTotal }` | `services/recognition/dtos.ts:70-79` | recognition context re-exposes balance (R18) |
| `POST /api/v1/loyalty/mid-session-reward` `route.ts:68` | not implemented | — | — |
| Server actions `app/actions/**` | grep `loyalty|theo` → only shift-report email actions carry the liability section | — | — |
| Client-side direct reads (no route): `useValuationRate` `hooks/loyalty/use-loyalty-queries.ts:193-212`; `useTableSlipAnalytics` `hooks/dashboard/use-table-slip-analytics.ts:118-129`; `getPlayerSummary` (called from hooks with a browser client, `hooks/player-360/use-player-summary.ts:81`) | rate; `computed_theo_cents`; `player_loyalty.*` | — | browser client bypasses the route layer; RLS is the only boundary |

### 2.8 Event / outbox consumers and printing (task item 8)

| Surface | Location | Finding |
|---|---|---|
| Relay | `.github/workflows/outbox-relay-trigger.yml:12-13` (cron `*/5`), `:24,55-60` POST `${APP_BASE_URL}/api/internal/outbox-relay` → `app/api/internal/outbox-relay/route.ts:16-17` → `services/player-financial/outbox-consumer.ts:87,130-142` `.from('finance_outbox')`, `:18-19` `fact_class !== 'ledger' → skipped` (financial ledger, **not** loyalty) | reads **`finance_outbox` only** |
| `loyalty_outbox` readers | `types/database.types.ts:1317` table exists; grep `loyalty_outbox` non-test: `services/loyalty/README.md:15,108`, `scripts/adr015-rls-scanner.sh:436` | **no consumer / relay / claim / drain** — L-06 VERIFIED |
| `supabase/functions/` | `ls` → empty | none |
| `vercel.json` | no `crons` key (`:1-30`) | none |
| `app/api/internal/` | `outbox-cleanup`, `outbox-observability`, `outbox-relay` — all finance outbox | none for loyalty |
| Printing (ADR-062/063/064) | `services/loyalty/printing/dtos.ts:6,31` (`ledger_entry` instrument = `loyalty_ledger` **READ-ONLY correlation source**); `http.ts:86,202`; `templates/build-receipt.ts:161`; `lib/print/templates/comp-slip.ts:27-28` (`ledger_id` short ref) | consumes **instrument reference only** (ledger id); no balance, no accrued amount, no theo. Worktree-only evidence (index stale here). |

### 2.9 Other direct consumers (task item 9)

| Consumer | Location | Consumes | Source | Note |
|---|---|---|---|---|
| Cadence | `services/loyalty/cadence.ts:129,143-150,202-210` — `loyalty_ledger WHERE reason='redeem' AND source_kind='reward' AND source_id=…` | ledger rows (issuance counts) | R1 direct | consumer of provenance (`source_kind/source_id`), not balance |
| Reward catalog `points_per_theo` | `services/loyalty/reward/crud.ts:652-653,688` | policy config | `loyalty_earn_config` | producer-side policy; not a consumer of accrued facts |
| Promo | `services/loyalty/promo/crud.ts:359,781` `rpc_issue_promo_coupon` | — | — | instruments, not accrual |
| Exclusion / ghost visits (ADR-014) | `services/loyalty/crud.ts:116` (ghost visits excluded from accrual — producer-side guard); `…20260310004409_player_exclusion_enforcement.sql:159-167` sets `computed_theo_cents = 0` for stale slips | theo representation | R9 writer | downstream effect: pit analytics and theo-discrepancy treat abandoned play as 0 theo |
| Tier evaluation | grep `tier` consumers: `mappers.ts:313` region uses `tier` only as a passthrough; `services/loyalty/reward/crud.ts:737` `playerTier` for entitlement matching | tier | R2 `tier` column | no tier *evaluation* surface found reading accrued facts |
| MTL | see §2.6 | none | — | boundary script `scripts/verify-mtl-loyalty-boundary.sh` is stale |
| Recognition (PRD-051) | R18 | balance cross-casino | R2 | portfolio aggregate; UI unmounted |
| Idempotency middleware | `lib/server-actions/middleware/idempotency.ts`, `lib/idempotency.ts` | keys | — | grep hit is on the word "ledger"/"idempotency", not a loyalty consumer |
| Sentry denylist | `lib/sentry/pii-denylist.ts` | field names | — | not a consumer |

---

## 3. Re-derivation register (FIB §4.9 — every place a consumer recomputes an owned meaning)

| # | Where | Recomputes | Owner it bypasses | Divergence observed |
|---|---|---|---|---|
| RD-1 | `services/player360-dashboard/crud.ts:231-244` via `lib/theo.ts:101-114` | theo for open/paused slips | `evaluate_session_reward_suggestion` (or `calculate_theo_from_snapshot`) | dollars vs cents; open+paused vs open; `accumulated_seconds/60` vs `duration/3600`; defaults absent vs `decisions_per_hour` default 60; no `policy_version` |
| RD-2 | `rpc_get_rating_slip_modal_data` `…20260424024019…:183-208` (L-21) | session suggestion theo + points | `evaluate_session_reward_suggestion` | `points_conversion_rate` default **0**, `decisions_per_hour` default **60**, avg_bet taken from snapshot first; selected by env flag |
| RD-3 | `rpc_snapshot_loyalty_liability` `…20260307115101…:68-77` | outstanding points | ledger (R1) | sums cache R2; monetary value pinned at snapshot, rendered beside live rate |
| RD-4 | `components/loyalty/comp-confirm-panel.tsx:89` | post-debit balance | `rpc_redeem.balance_after` | prop may be a wrong-meaning default `0` (header path) |
| RD-5 | `services/loyalty/crud.ts:876-880` | balance sufficiency | `rpc_redeem` guard (NOT RE-VERIFIED in SQL) | duplicate guard; TOCTOU window between TS read and RPC |
| RD-6 | `rpc_lookup_player_company` `…20260313190519…:196-209` | portfolio balance across casinos | none exists (new cross-tenant meaning) | aggregate of caches |
| RD-7 | `services/measurement/queries.ts:80-101` | discrepancy between two theo materializations | (control by design) | legitimate control, but proves two theo representations coexist at rest |

---

## 4. Consumer taxonomy summary (FIB §10 — what each consumer actually needs)

| Need | Consumers that need exactly this | Consumers that receive lower-level inputs instead |
|---|---|---|
| balance | modal, eligibility card, reward eligibility, comp-confirm, recognition | — (all get R2 or R5) |
| points estimate (open slip) | rating-slip modal "+N pts" | modal RPC path recomputes from raw (RD-2); Player 360 computes theo from raw (RD-1) but shows **theo**, not points |
| theo (closed, materialized) | pit analytics, theo-discrepancy | — |
| theo (live estimate) | Player 360 SummaryBand | receives raw slip inputs (RD-1) |
| points earned (visit) | start-from-previous | ledger SUM via RPC (R12) — appropriate |
| provenance | audit-trace section, cadence, printing | ledger id / reason / source_kind — appropriate |
| presentation projection (liability) | measurement widget, shift-report PDF/web/email | snapshot + **separately fetched live rate** |
| history | timeline, reward history, ledger route | ledger rows — appropriate; ledger route has no UI |

---

## 5. Re-verification of prior claims

| Claim | Prior | Status 2026-09-17 | Evidence |
|---|---|---|---|
| L-01 valuation point-in-time-blind; snapshot re-prices held points; **Live (feeds shift report)** | `[prior: SPLIT-BRAIN-DIAGNOSIS-loyalty.md §L-01]` anchors `20260307115101:56-77`, `crud.ts:642-661`, `use-loyalty-queries.ts:199-211` | **Path VERIFIED, liveness STALE**: snapshot → measurement → assembler → PDF/web/email wired (§2.6); but `rpc_snapshot_loyalty_liability` has **no caller** in repo; `crud.ts:642-661` no longer the valuation code (now `getActiveValuationCentsPerPoint` region — line drift; NOT RE-VERIFIED exact lines); `use-loyalty-queries.ts:199-211` VERIFIED (`:193-212`) | §1 R4, §2.2 |
| L-02 `$ = SUM(current_balance) × live rate`; widget shows pinned $ beside live rate | `[prior: …§L-02]` anchors `queries.ts:242-257`, `mappers.ts:285-292`, `loyalty-liability-widget.tsx:60-89` | **VERIFIED** formula `…20260307115101…:70,77`; `queries.ts:242-257` ≈ `:238-271`; `mappers.ts:285-292` ≈ `:276-293` (`:289 policy?.cents_per_point`); widget `:59-85` | §1 R16 |
| L-03 every surface reads `current_balance` cache; equality by RPC arithmetic only | `[prior: …§L-03]` anchors `crud.ts:452-503`, `rating-slip-modal.tsx:573`, `loyalty-panel.tsx:146`, `comp-confirm-panel.tsx:89` | **VERIFIED with additions**: `crud.ts:452-503` exact; modal now `:593` (line STALE); `loyalty-panel.tsx:146` exact but **component unmounted**; `comp-confirm-panel.tsx:89` exact. Additional cache readers not in L-03: player360 `crud.ts:115-120`, reward `crud.ts:731`, modal RPC SQL `:176`, recognition SQL `:197-209`, snapshot `:70`. No trigger on `loyalty_ledger`/`player_loyalty` maintains equality (grep `CREATE TRIGGER` on those tables: only `updated_at` triggers on promo/earn-config tables) | §2.1 |
| L-06 no consumer/relay/claim/drain of `loyalty_outbox` | `[prior: …§L-06]` | **VERIFIED**; the only relay drains `finance_outbox` | §2.8 |
| Audit: `current_balance` = UNTRUSTED projection | `[prior: LOYALTY-ACCRUAL-AUTHORITY-AUDIT (memory summary; file absent in worktree)]` | **Consistent, NOT RE-VERIFIED as a producer claim** (producer discipline is accrual-core scope). Downstream fact: all live balance consumers trust it; no consumer reads ledger SUM for balance | §2.1 |
| Audit: reconcile MV + RPC both DEAD | same | **VERIFIED**: MV never refreshed/read; `reconcileBalance` `crud.ts:565-600` has no route/hook/UI caller | §1 R3, §2.1 |
| Audit: `rpc_get_player_ledger → useLoyaltyLedger` is the only Tier-1 ledger-direct surface | same | **STALE / incomplete**: `useLoyaltyLedger` `[gitnexus: context — 0 incoming]` + grep → **no component mounts it**; other ledger-direct read surfaces exist: `rpc_get_visit_loyalty_summary` (R12, mounted via start-from-previous), `rpc_get_player_timeline` (R14, mounted), player360 `getRewardHistory` (R15), cadence (§2.9) | §1 R6, R12, R14 |
| e3 E-01: `lib/theo.ts` → `services/player360-dashboard/crud.ts` consumer | `[prior: E3-BASELINE-FREEZE.md §6 B-6/E-01, §13]` | **VERIFIED**; traversal: `calculateTheoFromDuration` → `getPlayerSummary` → `use-player-summary` (SummaryBand) and `use-player-eligibility` (theo discarded). `calculateTheo` reached only through `calculateTheoFromDuration`. `calculatePointsFromTheo` / `calculateSessionRewards` / `calculateTheoPerHour`: no external callers | §2.3 |
| Diagnosis "open-slip estimate moves with avg_bet" | `[prior: …§symptom re-scope]` | **VERIFIED for both estimate producers**: modal RPC uses `COALESCE(snapshot avg_bet, v_slip.average_bet)` `:188`; Player 360 uses `slip.average_bet` `crud.ts:239-242` | §2.4 |

---

## Provisional classification table (FIB §9)

| Surface | Location anchor | Class | Reason (one sentence) | Prior cross-ref |
|---|---|---|---|---|
| `player_loyalty.current_balance` | `types/database.types.ts` Tables.player_loyalty; readers §2.1 | projection | Cached aggregate of the ledger, trusted by every live balance consumer, maintained by RPC arithmetic only. | L-03, audit |
| `loyalty_ledger` (as read) | R1 readers | authoritative producer (of history) — *read here as consumer source* | Only durable per-event record; every "earned"/history surface derives from it. | L-15 |
| `mv_loyalty_balance_reconciliation` | `…20251213003000…:303-320` | legacy / obsolete | Never refreshed, never read. | audit |
| `rpc_reconcile_loyalty_balance` + `reconcileBalance` | `…20260304172336…:473`; `crud.ts:565-600` | control / verification surface (dormant) | Live ledger-SUM vs cache check with no caller. | audit |
| `rpc_snapshot_loyalty_liability` → `loyalty_liability_snapshot` | `…20260307115101…:55-104` | projection | Re-prices cache SUM with live rate into a daily row; no invocation path. | L-01, L-02 |
| `queryLoyaltyLiability` / `mapLoyaltyLiabilityRow` / `LoyaltyLiabilityDto` | `queries.ts:238-271`; `mappers.ts:276-293` | projection | Composes snapshot with a separately fetched live rate. | L-02 |
| Liability widget / shift-report PDF+web+email sections | `loyalty-liability-widget.tsx:59-85`; `pdf/sections/loyalty-liability.tsx:19-67`; assembler `:518-526` | presentation-only surface | Renders DTO fields; no computation. | L-01 |
| `getBalance` (loyalty crud) + routes + `usePlayerLoyalty` | `crud.ts:452-503`; routes; hook `:46-57` | consumer | Reads the cache and publishes it as `PlayerLoyaltyDTO`. | L-03 |
| `LoyaltyPanel`, `usePlayerDashboard` | `loyalty-panel.tsx:67-248`; `use-player-dashboard.ts:83-135` | legacy / obsolete (candidate) | No page mounts either. | L-03 anchor |
| Player 360 `getPlayerSummary` loyalty read + `parseLoyaltyData` | `crud.ts:115-120`; `mappers.ts:95-109` | consumer | Reads the cache directly with its own tolerant parser, bypassing LoyaltyService. | — |
| Player 360 `theoEstimate` (+ `lib/theo.ts` `calculateTheoFromDuration`/`calculateTheo`) | `crud.ts:231-244`; `lib/theo.ts:67-114` | subordinate computation | Recomputes theo from raw slip inputs for display; not a producer of any durable fact. | E-01 |
| `lib/theo.ts` `calculatePointsFromTheo`, `calculateSessionRewards`, `calculateTheoPerHour` | `lib/theo.ts:123-131,158-219` | legacy / obsolete | No application caller. | E-01 |
| `mapToRewardsEligibility` / `pointsAvailable` / eligibility card | `mappers.ts:298-385`; card `:100-103` | consumer | Re-labels the balance for a UI status. | — |
| `use-player-eligibility` | `hooks/player-360/use-player-eligibility.ts:81,85` | consumer | Runs the full summary for one field. | — |
| `snapshot.todayTheo` | `snapshot/card.tsx:51,230-237` | legacy / obsolete | No producer. | — |
| Reward history / per-visit cadence ledger reads (player360) | `crud.ts:354-359, 404-420` | consumer | Ledger-direct history reads outside LoyaltyService. | — |
| `rpc_get_player_ledger` → ledger route → `useLoyaltyLedger` | `crud.ts:532`; route; hook `:90-100` | consumer (unmounted) | Ledger-direct page API with no UI. | audit |
| `rpc_get_visit_loyalty_summary` → recent sessions → start-from-previous | R12 | consumer | Visit-scope positive ledger SUM ("earned"). | — |
| `rpc_get_visit_live_view.session_points_earned` | `…20260403202628…:296` | legacy / obsolete | Hard-coded 0, no UI reads it. | — |
| `rpc_get_player_timeline` loyalty events | R14 | consumer | Ledger-direct history projection into timeline. | — |
| `evaluate_session_reward_suggestion` (as consumed) + suggestion route + `useLoyaltySuggestion` | `crud.ts:404-439`; route; hook `:166-178` | subordinate computation (estimate) | Read-only estimate; hook has no UI; reached only via modal legacy path. | L-21 |
| `rpc_get_rating_slip_modal_data` inline suggestion | `…20260424024019…:183-208` | subordinate computation (duplicate) | Second formula for the same label, selected by env flag. | L-21 |
| Rating-slip modal balance/suggestion display | `rating-slip-modal.tsx:593-594,816,846-866` | presentation-only surface | Displays DTO fields. | L-03 |
| `issueComp` balance pre-check | `crud.ts:876-880` | subordinate computation | Duplicates the RPC's debit guard in TS. | — |
| `comp-confirm-panel` post-debit | `comp-confirm-panel.tsx:89` | subordinate computation (presentation) | Client-side arithmetic on a prop that can be a wrong default. | L-03 |
| `IssueRewardButton` header instance | `player-360-header-content.tsx:539-551`; `issue-reward-button.tsx:71` | unknown — requires adjudication | Passes no balance; whether "0" is intended or a defect is not decidable from code. | — |
| Pit analytics `useTableSlipAnalytics` | `use-table-slip-analytics.ts:118-129` | consumer | Sums materialized `computed_theo_cents` of closed slips. | — |
| `rating_slip.computed_theo_cents` / `legacy_theo_cents` (as read) | R9 | projection | Materialized theo columns read by analytics and measurement. | ADR-039 |
| Theo discrepancy query/widget/badge | `queries.ts:80-101`; widget; report sections | control / verification surface | Compares two theo materializations. | DEC-002 |
| Audit-event correlation view + audit-trace section | `…20260307115131…:9-23`; `audit-trace-section.tsx:82,88` | control / verification surface | Provenance join of slip ↔ ledger ↔ audit. | — |
| Recognition portfolio (`rpc_lookup_player_company`) + entitlement display + redeem dialog | `…20260313190519…:196-209`; `loyalty-entitlement-display.tsx:62`; `redeem-loyalty-dialog.tsx:67` | unknown — requires adjudication | Cross-casino balance aggregate with no declared owner; UI unmounted. | PRD-051 |
| `useValuationRate` (browser direct read) | `use-loyalty-queries.ts:193-212` | consumer | Reads active rate for comp issuance. | PRD-053 |
| `loyalty_outbox` | `types/database.types.ts:1317` | legacy / obsolete (as a propagation surface) | Exists with no reader. | L-06 |
| Finance outbox relay (`/api/internal/outbox-relay`, GHA cron) | §2.8 | consumer (financial context) | Drains `finance_outbox`; not loyalty. | Wave 2 |
| Printing `ledger_entry` instrument | `printing/dtos.ts:31`; `comp-slip.ts:27-28` | consumer (provenance) | Consumes ledger id as reference only. | ADR-062/063 |
| `rollups.ts` promo exposure | `rollups.ts:136-141` | consumer (promo) | Out of accrual scope. | — |
| Mid-session reward route/builder | `mid-session-reward/route.ts:68`; `mid-session-reward.ts:46` | legacy / obsolete | Not implemented; no RPC caller. | — |
| Shift dashboard v3 theo slots | `shift-dashboard-v3.tsx:214,284` | presentation-only surface (empty) | Placeholders with no data. | — |
| `scripts/verify-mtl-loyalty-boundary.sh` | `:60-68` | legacy / obsolete | Targets a file that no longer exists. | — |

---

## Stop-condition / hard-gate sightings (FIB §18, §8.3)

Reported, not acted on; coordinator decides.

| # | Condition | Sighting | Anchors |
|---|---|---|---|
| S-1 | "a consumer whose correctness depends on contradictory meanings" | The rating-slip modal "+N pts" suggestion is produced by **two formulas with different defaults** (`points_conversion_rate` 0 vs canonical; `decisions_per_hour` 60 vs canonical) selected by `NEXT_PUBLIC_USE_MODAL_BFF_RPC`; the component cannot tell which meaning it displays. | `route.ts:102-104,142-150,173-190`; `…20260424024019…:183-208`; `rating-slip-modal.tsx:594,865-866` |
| S-2 | same | The liability widget/PDF prints a `$` figure priced at snapshot-time rate next to a **live** rate fetched separately; the two fields carry different as-of semantics under one section title. | `mappers.ts:289`; `loyalty-liability-widget.tsx:59-85`; `pdf/sections/loyalty-liability.tsx:51-63` |
| S-3 | "two genuinely different meanings currently sharing one label" | `points_earned`: visit ledger SUM (`rpc_get_visit_loyalty_summary`) vs constant `0` (`rpc_get_visit_live_view.session_points_earned`) vs timeline per-event `amount`. | R12, R13, R14 |
| S-4 | same | `theo`: `loyalty.theo` FinancialValue (accrual, actual), `rating_slip.theo` (suggestion, estimated), Player 360 `theoEstimate` (TS dollars), `computed_theo_cents` (materialized cents), `legacy_theo_cents`. | R7, R8, R9, R10; `services/loyalty/dtos.ts:156-166, 358-366` |
| S-5 | possible defect, not a §18 condition — flagged for adjudication | Header `IssueRewardButton` passes no `currentBalance` → comp-confirm shows 0 available and negative post-debit. | `player-360-header-content.tsx:539-551`; `issue-reward-button.tsx:71`; `comp-confirm-panel.tsx:89,212` |
| S-6 | "cannot distinguish governed intent from implementation accident" (partial) | `rpc_snapshot_loyalty_liability` was built (ADR-039) with a full downstream chain but no scheduler/caller; whether "manual invocation only" is intended is not decidable from code. | `…20260307115101…`; grep results §1 R4 |

No hard human gate (FIB §8.3) is triggered by this recon; no site was selected.

---

## Observations and questions for Phase 2 (questions only)

1. Which consumers need a **balance** at all, versus an **eligibility** or **sufficiency** answer (eligibility card, comp-confirm, issueComp pre-check, modal)? If the latter, must they receive `current_balance` or could they receive a decision?
2. The only consumers that read the ledger directly serve **history/earned/provenance** meanings (timeline, recent sessions, cadence, audit-trace, printing). Is "balance" ever legitimately a consumer need for ledger rows, or is balance always a projection need?
3. Two live estimate producers (modal RPC inline, Player 360 TS) and one canonical estimate RPC exist for open slips. Which consumer needs an *estimate* rather than a *points-on-close* fact, and why does that consumer need raw slip inputs?
4. `loyalty_liability_snapshot` stores `valuation_policy_version`/`valuation_effective_date` but no consumer surfaces them, and the widget fetches the live rate instead. Is the liability figure a **financial fact** (as-of pinned) or a **dashboard projection** (live)? Who owns that decision (financial-model boundary — FIB §8.3 item 4)?
5. Given the snapshot RPC has no invocation path, is the shift-report liability section currently governed intent or an accidental placeholder? (S-6)
6. Is a cross-casino "portfolio balance" (recognition, PRD-051) a meaning Loyalty owns, Recognition owns, or nobody owns? Its only UI is unmounted.
7. `computed_theo_cents` is zeroed for stale/abandoned slips (ADR-039 D3); pit analytics and theo-discrepancy then treat abandoned play as 0 theo. Is that the measurement meaning those consumers expect?
8. `useLoyaltyLedger`, `useLoyaltySuggestion`, `LoyaltyPanel`, `RecognitionCard`, `mv_loyalty_balance_reconciliation`, `reconcileBalance`, mid-session reward, `todayTheo`, `session_points_earned`, three `lib/theo.ts` exports — all have no live reader. Does the target architecture need any of these representations, or are they removable under FIB §11 Q8?
9. Does any consumer need `theo` as a **FinancialValue** (source/completeness) rather than a number? Today only `AccrueOnCloseOutput.theo` is wrapped; `suggestedTheo` and `theoEstimate` are bare numbers with different units.
10. The BFF composite DTO (`RatingSlipModalDTO.loyalty`) assembles Loyalty fields in SQL outside LoyaltyService. Is the cross-context DTO rule meant to apply at the SQL layer, and if so which context owns `rpc_get_rating_slip_modal_data`'s loyalty branch?

---

## Not covered

- **Producer-side** correctness of `current_balance` maintenance (6 writers, locking) — accrual-core agent's scope; cited from memory only.
- Whether `rpc_redeem` enforces the sufficiency guard that `issueComp` duplicates (RD-5) — SQL not read.
- Exact hook that mounts `getRewardHistory` (R15) — graph incoming `{}`; not grep-traced to a component.
- `docs/issues/loyalty-split-brain/LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` — file absent in this worktree; claims taken from memory summary.
- Which of the two `discrepancyRate` renderings (web `:165` vs PDF `:74 × 100`) is correct.
- E2E/Playwright coverage of any consumer surface (out of brief scope).
- `impact()` blast-radius numbers — tool returned `partial:true, impactedCount:0` for every target; no impact-derived claim is made.
