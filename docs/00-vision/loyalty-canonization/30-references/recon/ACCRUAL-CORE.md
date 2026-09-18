---
arc: loyalty-accrual-architecture-discovery
phase: 1
agent_role: accrual-core
evidence_class: B (implementation reality)
date: 2026-09-17
status: working-evidence (FIB §8.1 — not a constitutional act)
worktree: /home/diepulp/projects/pt-2/trees/feat/org-graph (feat/org-graph, HEAD ecc31747)
graph_index: gitnexus commit 6b8d9372 (9 commits behind HEAD; delta = printing files only, per brief rule 6)
---

# ACCRUAL-CORE — theo, points, accrual RPCs, ledger writes, idempotency, rounding, failure, outbox, tests

**Summary (5 lines).**
1. One SQL theo function (`calculate_theo_from_snapshot`) is called from four RPCs, but there are **eight** live theo formulas in total (4 SQL callers + 1 inline BFF copy + 1 backfill + 1 TS module + 1 TS consumer), plus three test-side re-implementations; they differ in defaults (1.5/70/10 vs 0/60/0 vs 1.5/60/10), unit (dollars vs integer cents), duration source (persisted vs live), and failure posture (raise vs default-to-0).
2. Points are minted in exactly one place (`rpc_accrue_on_close`, snapshot `points_conversion_rate` × snapshot `rounding_policy`, default 10 / floor); every other points surface (suggestion RPC, BFF, backfill, `lib/theo.ts`, tests) uses ROUND, and `point_multiplier` is captured into every snapshot but multiplied by **no** executing code (TS reader is dead).
3. The close→ledger chain is two independent transactions in two roles' contexts: `rpc_close_rating_slip` (SECURITY DEFINER, materialises `computed_theo_cents`) then a browser-initiated `POST /api/v1/loyalty/accrue` → `rpc_accrue_on_close` (SECURITY INVOKER, **recomputes** theo, never reads `computed_theo_cents`); the accrue call is fire-and-forget with a swallowed `.catch` in both hooks, and one live close path (`active-slips-panel`) never calls accrue at all.
4. `loyalty_ledger` is append-only (RLS deny update/delete, no triggers); six RPC producers insert into it and seven RPC writers mutate `player_loyalty.current_balance` under three locking disciplines; idempotency is a partial unique index `(casino_id, rating_slip_id) WHERE reason='base_accrual'` (defined twice) + `ON CONFLICT DO NOTHING`; no reversal RPC, no `settlement_state`, no outbox emission from accrual.
5. Prior-doc re-verification: e3 recon §2.2/§2.3/§3, RCA "mint recomputes", L-05, L-06, L-08, L-20, L-21 and audit stop-conditions (1)–(2) all **VERIFIED**; the accrual audit document itself does not exist in the worktree (its L-16…L-21 claims were re-derived from the brief's summary only).

**Evidence provenance.** Graph claims are marked `[gitnexus: …, epistemic=…]`; everything else is worktree `grep`/`sed`. Every `impact(direction="upstream")` call returned `impactedCount: 0, partial: true, epistemic=lower-bound` even where `context()` listed callers, so **all caller enumeration below rests on `context()` + grep, never on `impact()`**. SQL functions and `.rpc('…')` boundaries are grep-only (brief rule 6).

---

## 1. Theo computation surfaces (Class B)

Snapshot key facts needed to read the formulas (upstream agent owns the snapshot; anchors here only as inputs):
- `policy_snapshot.loyalty` is written by the slip-opening RPCs with keys `house_edge`, `decisions_per_hour`, `points_conversion_rate`, `point_multiplier`, `rounding_policy` (hard-coded `'floor'`), `policy_version` (`'loyalty_points_v2'`) — latest `rpc_start_rating_slip` at `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:144-150`.
- **No opening RPC ever writes an `avg_bet` key into the snapshot** (`grep -rn "'avg_bet'" supabase/migrations` → only the backfill's ledger metadata at `20251231160008_fix_house_edge_unit_mismatch.sql:158`). Consequently every `COALESCE(snapshot->>'avg_bet', slip.average_bet, 0)` below always resolves to the **live `rating_slip.average_bet` column**.

### T1 — `calculate_theo_from_snapshot(record, jsonb)` (SQL, shared helper)

- Last definition: `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:23-72`. Chain: `20251213010000_prd004_loyalty_rpcs.sql:15` → `20251227170840:23` (last body); `20260403202628_fix_function_search_path_sec_s3.sql:790` only `ALTER FUNCTION … SET search_path`. `IMMUTABLE`, `LANGUAGE plpgsql`.
- Formula (`:45-57`):
  ```
  v_avg_bet := COALESCE(NULLIF(p_loyalty_snapshot->>'avg_bet','')::numeric, p_slip_record.average_bet, 0);
  v_house_edge := COALESCE(NULLIF(p_loyalty_snapshot->>'house_edge','')::numeric, 1.5);
  v_decisions_per_hour := COALESCE(NULLIF(p_loyalty_snapshot->>'decisions_per_hour','')::numeric, 70);
  v_duration_hours := COALESCE(p_slip_record.duration_seconds, 0) / 3600.0;
  v_theo := v_avg_bet * (v_house_edge / 100.0) * v_duration_hours * v_decisions_per_hour;
  ```
  clamp `< 0 → 0` (`:60-62`). Units: dollars, unbounded `numeric`, no rounding. Inputs: `average_bet` and `duration_seconds` from the **record passed by the caller** (each caller decides what those hold — see T2/T5/T6), `house_edge`/`decisions_per_hour` from snapshot with defaults 1.5 / 70.
- Callers (grep): T2 `:114`, T3 `:580`, T5 `:270`, T6 `:156`. Result is never persisted by T1 itself.

### T2 — `rpc_close_rating_slip` (SQL, materialises)

- Last definition: `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:9-165` (`SECURITY DEFINER`, `:14`). Chain: `20251128221408:297` → `20251212081000:369` → `20251213190000:326` → `20251231072655:109` → `20260129100000:12` → `20260219235800` (grant-only) → `20260303193305:243` → `20260307114918:9` (last).
- Theo block `:109-122`: sets `v_result.average_bet := COALESCE(p_average_bet, v_result.average_bet)` and `v_result.duration_seconds := v_duration` (computed in-call from pause intervals, `:99-105`), calls T1, then `v_computed_theo_cents := GREATEST((v_theo * 100)::bigint, 0)` (`:115`). `EXCEPTION WHEN OTHERS → 0` (`:116-119`); `NULL` snapshot → 0 (`:120-122`). Comment at `:123-124` acknowledges masking and names a discrepancy query that is not implemented anywhere (grep `computed_theo_cents=0 AND duration_seconds>0` → comment only).
- Persisted: `rating_slip.computed_theo_cents` (bigint **cents**, `::bigint` truncation) in the closing UPDATE `:128-139`, alongside `average_bet`, `final_average_bet = p_average_bet`, `duration_seconds`, `final_duration_seconds`; also copied into `audit_log.details` `:142-156`. Column DDL + comment: `20260307114435_adr039_rating_slip_theo_columns.sql:6-7,16` ("Set once at close, immutable" — no trigger enforces immutability; grep for triggers on `rating_slip` touching the column → none). CHECK `chk_closed_slip_has_theo` `20260307114918:657-663`.
- Does **not** call `rpc_accrue_on_close` (grep `rpc_accrue_on_close` in migrations → no PERFORM/SELECT from any function; only its own definitions, comments and `20260304172336:14` DROP of an old overload).
- TS caller: `services/rating-slip/crud.ts:289` `.rpc('rpc_close_rating_slip')` ← `app/api/v1/rating-slips/[id]/close/route.ts:57` ← `services/rating-slip/http.ts:158 closeRatingSlip` ← `hooks/rating-slip-modal/use-close-with-financial.ts:124`, `hooks/rating-slip/use-rating-slip-mutations.ts:137`, `components/dashboard/active-slips-panel.tsx:121`, `components/dashboard/pit-dashboard-client.tsx:204`, `components/pit-panels/pit-panels-client.tsx:220`.

### T3 — `rpc_move_player` (SQL, materialises on source-slip close)

- Last definition: `20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:346-674`. Chain: `20251226182426` → `20251227180228` → `20251231072655` → `20260114022828` → `20260219235800` → `20260303193305` → `20260307114918:171` → `20260329173121:346` (last). Same T1 call + cents truncation + exception→0 at `:580-586`; UPDATE `:597`; audit `:650`. Also builds a **new** snapshot for the destination slip (captures `point_multiplier` at `:567`).

### T4 — Forced/stale closures write `computed_theo_cents = 0` without computing

- `rpc_start_or_resume_visit` (stale slips): last def `20260310004409_player_exclusion_enforcement.sql:63-265`, `computed_theo_cents = 0` at `:167`. Chain: `20260116220541` → `20260219235800` → `20260307114918:477` → `20260310004409:63` (last).
- `rpc_create_player_exclusion` (forced closure): `20260329173121:689-…`, `computed_theo_cents = 0` at `:762`.
- Both leave `status='closed'` slips whose materialised theo is 0 while T5 would still recompute a positive theo from the same row (no `accrual_kind` change; see §7).

### T5 — `rpc_accrue_on_close` (SQL, **recomputes**, mints)

- Last definition: `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:182-361`. `SECURITY INVOKER` (`:194`), `set_rls_context_from_staff()`, roles `pit_boss|admin`. Chain (11 bodies): `20251213010000:57` → `20251216073543:20` → `20251221173703:30` → `20251227170840:80` → `20251227171805:236` → `20251228225241:15` → `20251229024258:108` → `20251229154020:40` → `20260304172336:16` → `20260318131945:182` (last).
- Inputs: `SELECT rs.*, v.player_id … WHERE rs.id = p_rating_slip_id AND rs.casino_id = v_casino_id` (`:224-228`) — i.e. the **persisted** `average_bet` and `duration_seconds` at mint time; requires `status='closed'` (`:234`); `accrual_kind='compliance_only'` → 0 points, no ledger row (`:241-256`); `policy_snapshot->'loyalty'` NULL → **RAISE** `LOYALTY_SNAPSHOT_MISSING` (`:263`) (contrast T2 default-to-0).
- Theo: `v_theo := public.calculate_theo_from_snapshot(v_slip, v_loyalty_snapshot)` (`:270`). **Never reads `rating_slip.computed_theo_cents`** (grep the function body → 0 hits). `[prior: e3 recon §2.2; RCA I-4 "mint recomputes instead of consuming the materialized value"]` **VERIFIED 2026-09-17**.
- Persisted: `loyalty_ledger.metadata.calc.theo` (numeric **dollars**, full precision, `:290`), plus `base_points, conversion_rate, rounding_policy, avg_bet, house_edge, duration_seconds, decisions_per_hour` and `policy.{snapshot_ref, version}` (`:288-304`). Returned: `theo numeric` (dollars) in the RPC row; on replay the returned theo is read back from `metadata->'calc'->>'theo'` (`:334`).
- TS boundary: `services/loyalty/crud.ts:217` `.rpc('rpc_accrue_on_close', {p_rating_slip_id, p_idempotency_key})` — `casinoId` in the DTO (`services/loyalty/dtos.ts:128-138`) is validated (`schemas.ts:38-42`) but **not passed** to the RPC.

### T6 — `evaluate_session_reward_suggestion` (SQL, session-to-date estimate)

- Last definition: `20260403202628_fix_function_search_path_sec_s3.sql:117-160` (`SECURITY INVOKER STABLE`). Chain: `20251213010000:766` → `20260403202628:114` (last).
- Reads the slip row as stored (`SELECT * … WHERE id = p_rating_slip_id`, no casino scope — relies on RLS) and calls T1 at `:156` with `v_slip.duration_seconds` **as persisted on an open slip** (`p_as_of_ts` is accepted but unused in the body). NULL snapshot → returns zeros + note (`:148-152`), no exception.
- Callers: `services/loyalty/crud.ts:404-439 evaluateSuggestion` `[gitnexus: context("evaluateSuggestion") — 1 incoming (services/loyalty/index.ts wrapper), epistemic=lower-bound]` → `app/api/v1/loyalty/suggestion/route.ts:43` → `services/loyalty/http.ts:127-138` → `hooks/loyalty/use-loyalty-queries.ts:166-173 useLoyaltySuggestion` → **zero consumers** (grep `useLoyaltySuggestion` in app/components/hooks → only its definition).

### T7 — `rpc_get_rating_slip_modal_data` (SQL BFF, inline copy)

- Last definition: `supabase/migrations/20260424024019_prd070_rename_modal_bff_total_cash_out.sql` (function from `:~30`; theo block `:185-208`). Chain: `20251226123939` → `20251229154013:~400` → `20260118000000` → `20260118012703` → `20260218210909` → `20260304172335` → `20260424024019` (last).
- Formula `:187-192` ("inline evaluate_session_reward_suggestion logic"):
  ```
  v_theo := ( COALESCE((v_loyalty_snapshot->>'avg_bet')::numeric, v_slip.average_bet, 0)
            * (COALESCE((v_loyalty_snapshot->>'house_edge')::numeric, 0) / 100.0)
            * (COALESCE(v_duration_seconds, 0) / 3600.0)
            * COALESCE((v_loyalty_snapshot->>'decisions_per_hour')::numeric, 60) );
  v_suggested_points := ROUND(v_theo * COALESCE((v_loyalty_snapshot->>'points_conversion_rate')::numeric, 0));
  ```
  Only for `status='open'` (`:186`). `v_duration_seconds` is **live** (`now() - start_time - pauses`, `:113-122`) unlike T5/T6. Defaults **0 / 60 / 0** vs T1/T5 **1.5 / 70 / 10**. `[prior: audit L-21 "settlement 10.0/1.5/70 vs BFF 0/0/60"]` **VERIFIED 2026-09-17** (`20260424024019:189-198` vs `20251227170840:45-53` + `20260318131945:273`). Not persisted; returned as `loyaltySuggestion.{suggestedPoints, suggestedTheo, policyVersion}` (`:205-209`) via `app/api/v1/rating-slips/[id]/modal-data/route.ts`.

### T8 — One-time backfill `20251231160008_fix_house_edge_unit_mismatch.sql` (SQL, data migration)

- Inserts `base_accrual` rows for closed `accrual_kind='loyalty'` slips lacking one (`:113-176`). Formula `:133-139` uses `COALESCE(rs.final_average_bet, rs.average_bet, 0)` (final-bet precedence — **no executing RPC does this**), `decisions_per_hour` default **60**, conversion default 10, and `ROUND` (not floor); `idempotency_key := rs.id`; `staff_id NULL`; metadata tagged `'migration','fix_house_edge_unit_mismatch'`. Then rewrites `player_loyalty.current_balance := SUM(points_delta)` (`:197-215`). Legacy rows minted by this path carry a different formula than T5.

### T9 — `lib/theo.ts` (TypeScript pure module)

- `calculateTheo` `:67-80`: `((averageBet * house_edge) / 100) * totalDecisions`, returns 0 if either input ≤ 0. `[gitnexus: context — 1 incoming: calculateTheoFromDuration, epistemic=lower-bound]`.
- `calculateTheoFromDuration` `:101-114`: `totalDecisions = decisions_per_hour * (durationMinutes / 60)` → `calculateTheo`. `[gitnexus: context — 2 incoming: calculateSessionRewards (lib/theo.ts), getPlayerSummary (services/player360-dashboard/crud.ts), epistemic=lower-bound]`; grep closes the gap: `services/player360-dashboard/crud.ts:21,242` is the only import (`grep -rn "lib/theo"`).
- `calculateTheoPerHour` `:121-129`; `calculatePointsFromTheo` `:158-190` (see P5); `calculateSessionRewards` `:204-219` `[gitnexus: context — 0 incoming, epistemic=lower-bound]`; grep confirms no caller. No defaults for `house_edge`/`decisions_per_hour` (caller must supply). No unit test exists for this module (`find … -path "*__tests__*theo*"` → none; grep test imports → none).

### T10 — Player 360 `getPlayerSummary` theo estimate (TypeScript consumer-side recomputation)

- `services/player360-dashboard/crud.ts:231-244`: for each active/paused slip, `extractTheoSettings(slip.policy_snapshot)` (`services/player360-dashboard/mappers.ts:40-66`, returns `null` unless both keys are numbers → slip skipped) then `calculateTheoFromDuration(settings, slip.average_bet, slip.accumulated_seconds / 60)`. Inputs: **live** `average_bet`, `accumulated_seconds` column; no defaults. Result `theoEstimate` (dollars) goes into the summary DTO (`:282-289`) → `hooks/player-360/use-player-summary.ts` → `components/player-360/summary/*`, `snapshot/card.tsx` (display only). `[gitnexus: context("extractTheoSettings") — 1 incoming getPlayerSummary, epistemic=lower-bound]`.

### T11 — Test-side re-implementations (golden vectors)

- `services/loyalty/__tests__/loyalty-accrual-lifecycle.integration.test.ts:65-85`: `calculateTheo` (same product) + `calculatePoints = Math.round(theo * rate * pointMultiplier)`; asserts `theo ≈ 105`, `points = 1050` for $50 × 1.5% × 2h × 70 (`:477-505`; comment at `:483` calls 105 "cents" — it is dollars).
- `symptom-b-avgbet-immutability.int.test.ts:57-65` `calcPoints`: `Math.round(theo * rate * multiplier)`.
- `points-accrual-calculation.integration.test.ts:280-290` `calculateExpected`: `Math.round(theo * rate)`; `:633-635` `Math.round(expectedTheo * 10)`.
- All three use **ROUND** and (two of them) a multiplier, whereas T5 uses FLOOR and no multiplier; they pass only because the fixtures yield integers.

### T12 — Consumers of the materialised value (noted; downstream agent owns)

`measurement_audit_event_correlation_v` / `measurement_rating_coverage_v` (`20260307115131_adr039_measurement_views.sql:9-39`, selects `computed_theo_cents`, `legacy_theo_cents`, `ll.points_delta` side by side); `services/measurement/queries.ts:83-101` (discrepancy vs `legacy_theo_cents`); `hooks/dashboard/use-table-slip-analytics.ts:85,125`. **No consumer compares `computed_theo_cents` with `metadata.calc.theo`** (grep for both names in one file → only the two integration tests).

### Formula-equivalence matrix

| # | Surface | Core product | avg_bet source | duration source | house_edge / dph defaults | Output unit / rounding | On missing snapshot | Persisted? |
|---|---|---|---|---|---|---|---|---|
| T1 | `calculate_theo_from_snapshot` | `ab × he/100 × dur_h × dph` | snapshot `avg_bet` (never written) → **record.average_bet** | `record.duration_seconds` | 1.5 / 70 | numeric dollars, none | defaults apply | no (helper) |
| T2 | `rpc_close_rating_slip` | T1 | `COALESCE(p_average_bet, row)` | in-call from pause intervals | 1.5 / 70 | **bigint cents**, `::bigint` truncation | **0** (also on any exception) | `rating_slip.computed_theo_cents` |
| T3 | `rpc_move_player` | T1 | row / param | in-call | 1.5 / 70 | bigint cents, truncation | 0 | `computed_theo_cents` |
| T4 | stale / forced close | none | — | — | — | literal 0 | 0 | `computed_theo_cents = 0` |
| T5 | `rpc_accrue_on_close` | T1 | persisted `average_bet` at mint time | persisted `duration_seconds` | 1.5 / 70 | numeric dollars, none | **RAISE** | `loyalty_ledger.metadata.calc.theo` |
| T6 | `evaluate_session_reward_suggestion` | T1 | persisted | persisted `duration_seconds` on an **open** slip | 1.5 / 70 | numeric dollars | zeros + note | no |
| T7 | modal BFF inline | own copy | persisted | **live now()−start−pauses** | **0 / 60** | numeric dollars | skipped (open only) | no |
| T8 | backfill migration | own copy | `COALESCE(final_average_bet, average_bet)` | `COALESCE(final_duration_seconds, duration_seconds)` | 1.5 / **60** | numeric dollars | defaults apply | ledger rows (historical) |
| T9 | `lib/theo.ts` | `ab × he/100 × dph × min/60` | caller | caller (minutes) | none (required) | number dollars | n/a | no |
| T10 | Player 360 estimate | T9 | **live** `average_bet` | **live** `accumulated_seconds` | none (slip skipped) | number dollars | slip skipped | no (DTO) |
| T11 | tests | own copies | fixture | fixture | fixture | dollars; **ROUND** ×multiplier | n/a | no |

Identical function: T2, T3, T5, T6 (all T1) — but they are *evaluated on different rows at different times* (T2/T3 on in-call values before the UPDATE; T5 on the persisted row later; T6 on an open row) and T2/T3 truncate to cents while T5 keeps `numeric`. Genuinely different formulas: T7 (defaults 0/60/0, live duration), T8 (final-bet precedence, dph 60, ROUND), T9/T10 (no defaults, live accumulated seconds). On the normal closed-slip path T2 and T5 agree to the cent; they diverge whenever T2 defaulted to 0 (`[prior: e3 recon §2.3]` **VERIFIED**), when `average_bet`/`duration_seconds` change between close and accrue, or when either formula is edited alone.

---

## 2. Points computation surfaces (Class B)

| # | Surface | Anchor | Formula | Conversion source | Multiplier | Rounding | Persisted? |
|---|---|---|---|---|---|---|---|
| P1 | `rpc_accrue_on_close` | `20260318131945:272-281` | `CASE rounding_policy WHEN 'floor'/'ceil'/'nearest'/ELSE floor` of `theo × rate` | snapshot `points_conversion_rate`, default **10.0** | **none** | snapshot `rounding_policy` (hard-coded `'floor'` at capture) | `loyalty_ledger.points_delta` + `player_loyalty.current_balance` |
| P2 | `evaluate_session_reward_suggestion` | `20260403202628:157` | `ROUND(theo × rate)` | snapshot, **no default** (NULL → NULL points) | none | nearest | no |
| P3 | modal BFF | `20260424024019:198` | `ROUND(theo × rate)` | snapshot, default **0** | none | nearest | no |
| P4 | backfill | `20251231160008:133-139` | `ROUND(theo × rate)` | snapshot, default 10 | none | nearest | historical ledger rows |
| P5 | `lib/theo.ts calculatePointsFromTheo` | `lib/theo.ts:158-190` | `Math.round(theo × rate × multiplier × seatBonus)`; seat bonus +5 % per empty seat below 7 (`:180-186`) | `game_settings.points_conversion_rate ?? 10` | `pointMultiplierOverride ?? point_multiplier ?? 1.0` | nearest | no — **dead code** `[gitnexus: context — 1 incoming (calculateSessionRewards, itself 0 incoming), epistemic=lower-bound]`; grep confirms no live caller |
| P6 | test helpers | see T11 | `Math.round(theo × rate × multiplier)` | fixture | fixture | nearest | no |
| P7 | `rpc_apply_promotion` | `20260304172336:199-316` | none — `p_bonus_points` supplied by caller; `p_promo_multiplier` stored in `metadata.promotion.multiplier` only (`:285`) | — | recorded, not applied | — | ledger `promotion` |
| P8 | `rpc_manual_credit` | `20260307114447:226-385` | none — `p_points` supplied | — | — | — | ledger `manual_reward` |
| P9 | `rpc_issue_mid_session_reward` | `20260304172335:738-823` | none — `p_points` supplied | — | — | — | ledger, reason `p_reason` (default `manual_reward` in SQL) |
| P10 | `issueComp` (redeem side) | `services/loyalty/crud.ts:864-866` | `Math.ceil(faceValueCents / centsPerPoint)` — valuation-based cost, not theo | `loyalty_valuation_policy` | — | ceil ("house-favorable") | ledger `redeem` via `rpc_redeem` (`:895`) |

Policy-field provenance:
- `points_conversion_rate` — P1/P2/P3/P4 read the **snapshot**; P5 reads `game_settings`. `loyalty_policy` table is not read by any surface above (grep `loyalty_policy` in the accrual functions → 0).
- `point_multiplier` — captured into the snapshot by every opening RPC (`20260329173121:148,567`; `20260326020531:591`; `20260325150925:430`) and by `game_settings` DDL (`20251126131051`), but **no SQL expression multiplies by it** (`grep -rn "\* *v_point_multiplier\|point_multiplier')::numeric *\*" supabase/migrations` → 0 hits). The only TS reader is P5 (dead). `[prior: audit stop-condition (1) "point_multiplier captured but read by zero code"]` **VERIFIED 2026-09-17**.
- `rounding_policy` — snapshot value is the literal `'floor'` (`20260329173121:149`, `_source: 'default'`); P1's CASE accepts `'floor'|'ceil'|'nearest'`; a second policy table `loyalty_earn_config` (`20260206005751_adr033_reward_catalog_schema.sql:135`, columns `points_per_theo`, `default_point_multiplier`, `rounding_policy`) uses the vocabulary `'floor'|'ceil'|'round'` (`services/loyalty/reward/schemas.ts:103`) and is read only by its own CRUD (`services/loyalty/reward/crud.ts:640-690`) and `rpc_list_closed_slips_for_gaming_day` (`20260403202628:826`) — **never by any points computation**. Two policy stores, one consumed, one orphaned, with incompatible rounding vocabularies.

---

## 3. Accrual call chain — "slip closes" → "ledger row exists" (Class B)

| Hop | Actor / tier | Anchor | Data crossing | Transaction | On failure |
|---|---|---|---|---|---|
| 0 | Operator clicks close in modal | `components/dashboard/pit-dashboard-client.tsx:367`, `components/pit-panels/pit-panels-client.tsx:375` → `useCloseWithFinancial` | `{slipId, visitId, casinoId, tableId, playerId, averageBet, chipsTaken}` | — | — |
| 1 | Browser hook `use-close-with-financial.ts:95-127` | `Promise.all([createPitCashObservation (best-effort), closeRatingSlip(slipId, {average_bet})])` | slipId, average_bet | — | close error propagates (`onError` rollback `:172-179`) |
| 2 | `POST /api/v1/rating-slips/[id]/close` → `services/rating-slip/crud.ts:289` → `rpc_close_rating_slip` | T2 | returns `{slip, duration_seconds}` (`mappers.ts:152`) | **txn A** (SECURITY DEFINER; close + `computed_theo_cents` + audit) | RPC raises → HTTP error → hook error |
| 3 | Browser hook, *after* close resolves: `use-close-with-financial.ts:131-142` | `accrueOnClose({ratingSlipId: slipId, casinoId, idempotencyKey: slipId}).catch(() => {})` — "Fire-and-forget … silently swallow errors"; only when `playerId` truthy | ratingSlipId, casinoId, idempotencyKey | not awaited | **swallowed** — no toast, no log, no retry, no query invalidation tied to success |
| 3′ | Move path `use-move-player.ts:284-296` (`onSuccess` of move) | same call with `data.closedSlipId`; same `.catch(() => {})` | same | not awaited | swallowed |
| 4 | `services/loyalty/http.ts:59-67 accrueOnClose` → `mutateJSON('/api/v1/loyalty/accrue', input, idempotencyKey)` `[gitnexus: context — 3 incoming: use-loyalty-mutations.ts mutationFn, use-close-with-financial.ts mutationFn, use-move-player.ts onSuccess, epistemic=lower-bound]` (grep agrees) | body + `x-idempotency-key` header | — | throws → caught at hop 3 |
| 5 | `app/api/v1/loyalty/accrue/route.ts:35-76` — `requireIdempotencyKey` (`lib/http/service-response.ts:284`), zod parse, `withServerAction(…, {requireIdempotency: true})` | `AccrueOnCloseInput` | — | 4xx/5xx JSON; `withIdempotency` only checks header **presence** (`lib/server-actions/middleware/idempotency.ts:8-25`) — no server-side store |
| 6 | `services/loyalty/crud.ts:212-244 accrueOnClose` → `.rpc('rpc_accrue_on_close', {p_rating_slip_id, p_idempotency_key})` `[gitnexus: context — 1 incoming: services/loyalty/index.ts:247 wrapper, epistemic=lower-bound]` | slip id + key (casinoId dropped) | **txn B** (SECURITY INVOKER; role re-derived from JWT) | `mapDatabaseError` → `DomainError` → 5 |
| 7 | T5 inside txn B: theo recompute → `INSERT loyalty_ledger … ON CONFLICT DO NOTHING` → `UPDATE player_loyalty` | row | same txn | any RAISE rolls back B only; A is already committed |
| 8 | `mappers.ts:212-227 toAccrueOnCloseOutput` | `{ledgerId, pointsDelta, theo: FinancialValue{value (dollars), type:'estimated', source:'loyalty.theo', completeness:'complete'}, balanceAfter, isExisting}`; route returns 201 new / 200 replay (`route.ts:74`) | — | — |

Findings on the chain:
- **Two transactions, two roles, two tiers**, initiated from the browser; no DB trigger, no server-side chaining, no outbox (`[prior: audit L-20 "non-atomic settlement"; RCA Fracture B; e3 recon §3 "rpc_close_rating_slip does not invoke accrual"]` **VERIFIED 2026-09-17**; the RCA's anchors `use-close-with-financial.ts:133-143`, `use-move-player.ts:288-297` are within ±2 lines of current).
- `[prior: audit stop-condition (2) fire-and-forget with swallowed .catch]` **VERIFIED** (`use-close-with-financial.ts:139-141`, `use-move-player.ts:294-296`).
- **A live close path never attempts accrual:** `components/dashboard/active-slips-panel.tsx:120-124` `closeMutation` → `closeRatingSlip(slipId)` (no average bet, no accrue), dispatched at `:149` on the panel's `'close'` action; the panel is mounted by `pit-dashboard-client.tsx` (grep). `pit-dashboard-client.tsx:203` and `pit-panels-client.tsx:219` declare the same raw `closeMutation` but never `.mutate` it (grep). `hooks/loyalty/use-loyalty-mutations.ts:57 useAccrueOnClose` has zero consumers.
- `rpc_issue_mid_session_reward` has **no TS caller**: `app/api/v1/loyalty/mid-session-reward/route.ts:30-50` returns **501** (PRD-052 §7.4) and `services/loyalty/mid-session-reward.ts:46-59` only builds an input object (`grep -rn "rpc_issue_mid_session_reward" app services hooks` → dtos comment only). `[prior: diagnosis L-08 open question "is the mid-session RPC dead?"]` — **answered: dead from the application; still live at the DB (GRANT to authenticated)**; `mid-session-reward.ts:58` default `'mid_session'` **VERIFIED** still present.

---

## 4. Ledger writes (Class B)

**Table** `loyalty_ledger` — `20251213003000_prd004_loyalty_service_schema.sql:58-85`: `id, casino_id, player_id, rating_slip_id (SET NULL), visit_id, staff_id, points_delta int NOT NULL, reason loyalty_reason NOT NULL, idempotency_key uuid, campaign_id text, source_kind text, source_id uuid, metadata jsonb NOT NULL DEFAULT '{}', note text, created_at`. No `fact_class`, `origin_label`, `event_id`, or balance-after column. Enum `loyalty_reason` today = `base_accrual | promotion | redeem | manual_reward | adjustment | reversal | redemption` (`types/database.types.ts:6971-6978`).

**Indexes:** `ux_loyalty_ledger_idem (casino_id, idempotency_key) WHERE idempotency_key IS NOT NULL` (`:109`); `ux_loyalty_ledger_base_accrual (casino_id, rating_slip_id) WHERE reason='base_accrual' AND rating_slip_id IS NOT NULL` (`:117`); `ux_loyalty_ledger_promotion (casino_id, campaign_id, rating_slip_id) WHERE reason='promotion' …` (`:125`); a **second, overlapping** `loyalty_ledger_base_accrual_uk (casino_id, rating_slip_id) WHERE reason='base_accrual'` (`20251229024258_issue_b5894ed8_p0_blockers.sql:64`); duplicate `loyalty_ledger_idempotency_uk` was added there (`:68`) and dropped by `20260403201854_drop_duplicate_loyalty_ledger_index.sql:12` (the base_accrual duplicate was not).

**RLS (latest):** SELECT `20251220164609_rls_performance_optimization.sql:1166`; INSERT `20260129193824_auth_hardening_write_rls_tightening.sql:132-143` (casino match + role ∈ `pit_boss, cashier, admin`); `loyalty_ledger_deny_update` / `loyalty_ledger_deny_delete` `… AND false` `20260403202700_fix_rls_initplan_perf_p1.sql:536-541`. **No triggers** on `loyalty_ledger` (grep). Deny policies do not bind SECURITY DEFINER paths or migrations (T8 inserted and could have updated).

**Producers (every `INSERT INTO loyalty_ledger`, latest definition):**

| # | Producer | Last def | reason | Balance touch | Locking discipline |
|---|---|---|---|---|---|
| L1 | `rpc_accrue_on_close` | `20260318131945:284-312` | `base_accrual` | `UPDATE … SET current_balance = current_balance + v_base_points` (`:342-346`); RAISE if row missing | (a) relative increment, implicit row lock on UPDATE only, no `FOR UPDATE` |
| L2 | `rpc_manual_credit` | `20260307114447_adr040_loyalty_identity_derivation.sql:226-385` (INSERT `:318`) | `manual_reward` (`source_kind 'manual'`) | `+= p_points` (`:359`); **INSERT player_loyalty if missing** (`:365-380`) | (a) |
| L3 | `rpc_apply_promotion` | `20260304172336_prd043_d2_remove_loyalty_p_casino_id.sql:199-316` (INSERT `:274`) | `promotion` | `+= p_bonus_points` (`:300`); insert-if-missing (`:306-311`) | (a) |
| L4 | `rpc_issue_mid_session_reward` | `20260304172335_prd043_d1_remove_p_casino_id.sql:738-823` (INSERT `:801`) | `p_reason` (default `manual_reward`; unguarded) | `INSERT … ON CONFLICT (player_id, casino_id) DO UPDATE SET current_balance = player_loyalty.current_balance + p_points` (`:813-819`) | (a′) upsert increment |
| L5 | `rpc_redeem` | `20260307114447:24-208` (INSERT `:158`) | `redeem` | `SELECT current_balance … FOR UPDATE` (`:123-126`), overdraw check (`:138`), `SET current_balance = v_balance_after` (`:202`) | (b) explicit lock, absolute set |
| L6 | `rpc_redeem_loyalty_locally` | `20260313190519_prd051_company_scoped_recognition.sql:429-580` (INSERT `:519`) | `redemption` | `UPDATE … SET current_balance = current_balance - p_amount … AND current_balance >= p_amount` (`:497-501`) **before** the ledger insert | (c) guarded relative decrement; **SECURITY DEFINER** (`:436`) |
| L7 | backfill migration | `20251231160008:113-176` | `base_accrual` | `SET current_balance = SUM(points_delta)` (`:197-215`) | one-time absolute |
| — | TS direct inserts | none (`grep -rn "from('loyalty_ledger')"` → `services/loyalty/cadence.ts:143,202` and `services/player360-dashboard/crud.ts:354,406` are **SELECTs**) | | | |

**Balance column:** `player_loyalty.current_balance` (`types/database.types.ts:2122-2130`) — `[prior: audit "current_balance"]` **VERIFIED**. Writers beyond L1–L7: `rpc_reconcile_loyalty_balance` `20260304172336:429-492` (`FOR UPDATE` `:467`, `SET current_balance = SUM(ll.points_delta)` `:474-482`; TS wrapper `services/loyalty/crud.ts:574-626 reconcileBalance` `[gitnexus: context — 1 incoming index.ts wrapper, epistemic=lower-bound]`, **no route or hook calls it** — grep `reconcileBalance` outside services/loyalty → 0); provisioning at 0 by `rpc_create_player` (`20260303195641_prd041_phase_c_player_derive.sql`) and `rpc_activate_player_locally` (`20260313190519:309`); data migration `20251229024258:36`. **No TypeScript writer** — the RLS comment "Write path: services/loyalty/crud.ts → .from('player_loyalty').update()" (`20260129193824:147`) is **STALE**: `services/loyalty/crud.ts:489` is a read-side mapping.

Count: **6 RPC ledger producers** (L1–L6) + 1 backfill; **7 RPC balance writers** (L1–L6 + reconcile) + 2 provisioners + 2 migrations; **3 disciplines** (a/a′, b, c). `[prior: audit "6 producers … 3 disciplines"]` **VERIFIED** (reconcile is a 7th balance writer that is not a ledger producer).

**Metadata shapes:** L1 `{calc:{theo, base_points, conversion_rate, rounding_policy, avg_bet, house_edge, duration_seconds, decisions_per_hour}, policy:{snapshot_ref, version}}`; L2 `{manual_credit:{awarded_by_staff_id, awarded_by_role, note}}`; L3 `{promotion:{campaign_id, multiplier, bonus_points}}`; L5 `{redemption:{…}}` (`20260307114447:180`); L7 adds `migration`. No shared envelope; the schema comment `{theo_cents, …}` (`20251213003000:99`) describes cents but L1 stores dollars.

---

## 5. Idempotency (Class B)

- Mechanism for base accrual = **both**: partial unique index on `(casino_id, rating_slip_id) WHERE reason='base_accrual'` (defined twice, §4) enforced via `INSERT … ON CONFLICT (casino_id, rating_slip_id) WHERE reason='base_accrual' DO NOTHING` (`20260318131945:309-312`), **and** `ux_loyalty_ledger_idem (casino_id, idempotency_key)`. The hooks pass `slipId` as the idempotency key (`use-close-with-financial.ts:137`, `use-move-player.ts:293`), so the two keys coincide in practice; a different key for the same slip would still be blocked by the partial index.
- Re-accrue: `IF NOT FOUND` after the insert → re-reads the existing `base_accrual` row and returns `(id, points_delta, metadata.calc.theo, current_balance, is_existing=true)` (`:315-338`); balance untouched. HTTP 200 instead of 201 (`route.ts:74`). `symptom-b-avgbet-immutability.int.test.ts:253-310` pins that forcing `average_bet` ×5 at the DB and re-accruing returns the settled points and leaves one ledger row.
- Re-close: `rpc_close_rating_slip` raises `RATING_SLIP_ALREADY_CLOSED` (`20260307114918:75-76`); `computed_theo_cents` is therefore written once per slip by construction, not by a guard.
- The server-side "idempotency" middleware validates header presence only (`idempotency.ts:21-25`); `Idempotency-Key` is not stored or compared anywhere outside the ledger.
- Reversal / correction: enum has `reversal` and `adjustment`; **no RPC inserts either** (`grep "'reversal'\|'adjustment'"` in migrations → only financial-transaction functions and comments). `[prior: diagnosis L-05 "reversal RPC absent"]` **VERIFIED 2026-09-17**. The only correction paths are `rpc_manual_credit` (+) and `rpc_redeem` (−) with human notes, or the one-off SUM reconcile RPC that nothing calls.

---

## 6. Rounding behaviour (Class B)

| Step | T2/T3 close | T5 accrue | T6 suggestion | T7 BFF | T8 backfill | T9/T10 TS | T11 tests |
|---|---|---|---|---|---|---|---|
| avg_bet | numeric as stored (no rounding) | same | same | same | same | number | fixture |
| theo | `numeric` → `(×100)::bigint` **truncates toward zero**, `GREATEST(…,0)` | `numeric`, no rounding, clamp ≥ 0 | numeric, clamp ≥ 0 | numeric, clamp ≥ 0 | numeric | IEEE double | double |
| points | — | `FLOOR/CEIL/ROUND` per snapshot (`'floor'` in practice) → `::int`, clamp ≥ 0 | `ROUND` | `ROUND` | `ROUND` | `Math.round` | `Math.round` |

They agree only when `theo × rate` is an integer (as in every fixture). For fractional theo the minted points (floor) are ≤ the suggested points (round) by up to 1, and the analytics theo (`computed_theo_cents`) is ≤ the minted theo by up to 0.01. No golden vector is shared across SQL and TS.

---

## 7. Failure behaviour / observability (Class B)

- **No `settlement_state`** column or equivalent anywhere (`grep -rn settlement_state supabase services app lib hooks components types` → 0). `[prior: RCA Fracture B "missing control: settlement_state"]` **VERIFIED**.
- What the DB can distinguish for a `status='closed'` slip: (i) `base_accrual` row exists → accrued; (ii) no row → **cannot tell "failed" from "never attempted" from "compliance_only (by design)" from "ghost visit (playerId null → hook skips)"**. `accrual_kind` (`20251227171805_add_accrual_kind_column.sql:18-19`, values `loyalty|compliance_only`) is eligibility, not settlement.
- Failure sites: hop 3 swallows; hop 5 returns an HTTP error nobody reads; hop 7 RAISEs (`LOYALTY_SLIP_NOT_CLOSED`, `LOYALTY_SNAPSHOT_MISSING`, `PLAYER_LOYALTY_MISSING`, `FORBIDDEN`) roll back txn B only. Neither `audit_log` nor any table records the attempt. Close-side: `computed_theo_cents = 0` also encodes "malformed snapshot" and "stale/forced close" indistinguishably from "zero play" (T2 `:123`, T4).
- The only sweep ever run for "closed, eligible, no base_accrual" is the one-time backfill query (`20251231160008:168-175`).

---

## 8. Outbox / events emitted from accrual (Class B, stop at emission)

- `rpc_accrue_on_close` writes **nothing** to `loyalty_outbox` or `finance_outbox` (grep of the body → 0). `loyalty_outbox` (`20260206005335_prd028_restore_loyalty_outbox.sql:32-41`: `id, casino_id, ledger_id (nullable FK → loyalty_ledger), event_type, payload, created_at, processed_at, attempt_count`) is written only by `rpc_issue_promo_coupon` / `rpc_void_promo_coupon` / `rpc_replace_promo_coupon` (latest `20260406013926:203`, `20260106235611:532,706`). No `fact_class`/`origin_label`/`event_id` envelope on it. `[prior: diagnosis L-06 "accrual = ledger-only, promo = outbox-only"]` **VERIFIED 2026-09-17**.
- The Wave-2 `finance_outbox` (`20260511134129…`) and its relays are not touched by the close or accrue RPCs (grep `finance_outbox` in `20260307114918`, `20260318131945`, `20260329173121` → 0). Consumers are out of scope here (downstream agent).

---

## 9. Tests (Class B)

| Test | Gate | Asserts |
|---|---|---|
| `services/loyalty/__tests__/loyalty-accrual-lifecycle.integration.test.ts` | `RUN_INTEGRATION_TESTS` (grep) | ledger row on accrue (`:429`), "ADR-019 formula" via local ROUND helper (`:477-505`), idempotent replay + no double count (`:520-565`), balance accumulation (`:579`), zero/small/high-roller durations (`:624-660`), metadata provenance (`:675`) |
| `points-accrual-calculation.integration.test.ts` | same | 6 scenarios (2h/$50, 30 min, 4h/$500, VIP rate, zero duration, snapshot immutability vs live `game_settings` `:571-572`) with `Math.round` expectations |
| `symptom-b-avgbet-immutability.int.test.ts` | same | baseline accrue from live `avg_bet` (`:230`), `updateAverageBet` rejected on closed slip (`:240`), forced DB `avg_bet` change + re-accrue does not mutate settled points (`:253`), new slip at 5× bet accrues 5× (`:311`) |
| `issuance-idempotency.int.test.ts`, `issue-comp*.test.ts`, `issue-entitlement.int.test.ts`, `promo-outbox-contract.int.test.ts`, `valuation-*.test.ts`, `mid-session-reward.test.ts` | mixed | redeem/comp/promo/valuation paths — not base accrual |
| `lib/theo.ts` | — | **no unit test** |
| `computed_theo_cents` | — | asserted only incidentally in the lifecycle and symptom-b tests (grep) and in `services/measurement/__tests__/*` (downstream) |

Whether these run in CI or only against a developer's local Supabase is **NOT RE-VERIFIED** (workflow files not inspected; brief scope).

---

## 10. Prior-claim re-verification register

| Prior claim | Status 2026-09-17 | Evidence |
|---|---|---|
| e3 recon §2.2 — accrue recomputes via T1, never reads `computed_theo_cents`, raises on missing snapshot, floor default, partial-unique idempotency | **VERIFIED** (lines drifted ≤ 1: balance UPDATE at `:342` not `:343`) | §1 T5, §5 |
| e3 recon §2.3 — same formula, diverge on close-default-0 / field change / one-sided edit; nothing binds the two values | **VERIFIED** | §1 matrix, T12 |
| e3 recon §3 — callers of both producers; close does not invoke accrue | **VERIFIED**; adds: `active-slips-panel` close path with no accrue; `useAccrueOnClose` unused | §3 |
| RCA I-4 / "mint recomputes instead of consuming the materialized value" (`20260318131945:270-276`) | **VERIFIED** | `20260318131945:270` |
| RCA Fracture B / audit L-20 non-atomic fire-and-forget settlement | **VERIFIED** | §3 hops 3/3′ |
| audit L-21 defaults 10/1.5/70 vs BFF 0/0/60 | **VERIFIED** | T1 `:45-53`, T5 `:273`, T7 `:189-198` |
| audit stop-condition (1) `point_multiplier` captured, read by zero code | **VERIFIED** | §2 |
| audit stop-condition (2) swallowed `.catch` | **VERIFIED** | §3 |
| audit stop-condition (3), L-16…L-19 | **NOT RE-VERIFIED** — `LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` does not exist in the worktree (`find` → none; corroborated by `GOVERNED-INTENT-RECORD.md:285`); only L-20/L-21 and conditions (1)–(2) were relayed by the brief | — |
| audit "6 producers mutate current_balance under 3 disciplines" | **VERIFIED with precision**: 6 ledger producers; 7 RPC balance writers incl. reconcile; 3 disciplines | §4 |
| diagnosis L-05 reversal RPC absent | **VERIFIED** | §5 |
| diagnosis L-06 accrual ledger-only, promo outbox-only, no envelope | **VERIFIED** | §8 |
| diagnosis L-08 `mid-session-reward.ts:58` defaults `'mid_session'`; "is the RPC dead?" | **VERIFIED**; RPC dead from app (route 501, no `.rpc` caller), alive at DB | §3 |
| RLS comment: TS writes `player_loyalty` from `services/loyalty/crud.ts` | **STALE** (no TS writer) | §4 |
| Schema comment `metadata {theo_cents,…}` / DTO doc "theo envelope (cents)" | **STALE / mislabelled** — value is dollars | §4, §11 |

---

## Provisional classification table (FIB §9)

| Surface | Location anchor | Class | Reason (one sentence) | Prior cross-ref |
|---|---|---|---|---|
| `calculate_theo_from_snapshot` | `20251227170840:23-72` | subordinate computation | Pure helper whose meaning is fixed by whichever caller supplies the record; owns no fact. | e3 §2 |
| `rpc_close_rating_slip` theo block | `20260307114918:109-139` | unknown — requires adjudication | Materialises a durable theo at the measurement boundary but nothing consumes it for accrual; owner contested by ADR-068/ADR-039 D3. | e3 §2.1, H-2 |
| `rating_slip.computed_theo_cents` | `20260307114435:7` | projection | Integer-cents copy of a computed value consumed only by measurement/analytics views. | RCA I-4 |
| `rpc_move_player` theo block | `20260329173121:580-597` | unknown — requires adjudication | Same act as close on the source slip; inherits whatever ruling close receives. | — |
| stale / forced close `computed_theo_cents = 0` | `20260310004409:167`, `20260329173121:762` | control / verification surface | Writes a sentinel that satisfies the CHECK without measuring; encodes lifecycle state, not theo. | — |
| `rpc_accrue_on_close` theo recompute | `20260318131945:270` | unknown — requires adjudication | A re-derivation (FIB §4.9) of a value another RPC already materialised; whether it is the legitimate producer is the arc's question. | e3 §2.2, RCA I-4 |
| `rpc_accrue_on_close` points mint + ledger insert | `20260318131945:272-312` | authoritative producer | Only surface that converts theo to points and makes it durable; every other points value is derived from or estimates this. | audit |
| `loyalty_ledger` (base_accrual rows) | `20251213003000:58-85` | authoritative producer (durable fact) | Append-only, RLS-protected record of the accrual result. | L-15 |
| `player_loyalty.current_balance` | `types/database.types.ts:2125` | projection | Cached sum maintained by 7 writers under 3 disciplines with no conserving invariant. | L-03, RCA |
| `rpc_reconcile_loyalty_balance` | `20260304172336:429-492` | control / verification surface | Recomputes the cache from the ledger; unreachable from the app. | L-04 |
| `evaluate_session_reward_suggestion` | `20260403202628:117-160` | legacy / obsolete | Reachable only through a hook with zero consumers; superseded by the BFF inline copy. | — |
| modal BFF inline theo/points | `20260424024019:185-208` | presentation-only surface | Session-to-date estimate for the open-slip modal, never persisted, different defaults from settlement. | L-21 |
| backfill `20251231160008` | `:113-215` | legacy / obsolete | One-time data repair with its own formula; its rows persist in the ledger. | L-07 |
| `lib/theo.ts` `calculateTheo` / `FromDuration` | `lib/theo.ts:67-114` | subordinate computation | TS twin of T1 with no defaults, consumed by one display path. | RCA "forked estimate theo" |
| `lib/theo.ts` `calculatePointsFromTheo` / `calculateSessionRewards` | `lib/theo.ts:158-219` | legacy / obsolete | Dead code (graph 0 incoming beyond itself; grep 0) carrying a multiplier + seat-bonus policy no live surface applies. | stop-cond (1) |
| Player 360 `theoEstimate` | `services/player360-dashboard/crud.ts:231-244` | presentation-only surface | Consumer-side recomputation from live columns for a summary tile. | diagnosis L-07 |
| `rpc_apply_promotion` / `rpc_manual_credit` | `20260304172336:199`, `20260307114447:226` | authoritative producer (non-accrual credits) | Durable ledger credits, but the points are supplied by the caller — they own the entry, not a computation. | — |
| `rpc_redeem` / `rpc_redeem_loyalty_locally` | `20260307114447:24`, `20260313190519:429` | consumer (of balance) + producer (of debit rows) | Debit the accrued fact; outside accrual per FIB §4.4 but they share the balance column. | L-01/L-02 |
| `rpc_issue_mid_session_reward` | `20260304172335:738-823` | legacy / obsolete | No application caller (route 501); still executable at the DB. | L-08/L-09 |
| `loyalty_earn_config` | `20260206005751:135` | legacy / obsolete (for accrual) | Policy table with rounding/multiplier fields that no computation reads. | — |
| `loyalty_outbox` | `20260206005335:32-41` | unknown — requires adjudication | Exists, promo-only, no accrual emission, no envelope; propagation owner is a Phase-2 question. | L-06 |
| accrue hooks (`use-close-with-financial`, `use-move-player`) | `hooks/rating-slip-modal/*:131-142, 284-296` | control / verification surface (defective) | The only trigger of accrual; best-effort, unobservable. | L-20 |
| `active-slips-panel` direct close | `components/dashboard/active-slips-panel.tsx:120-149` | unknown — requires adjudication | A close path that produces no accrual; intent (bug vs. deliberate quick-close) is not recorded anywhere. | — |
| integration tests (3) | `services/loyalty/__tests__/*accrual*`, `symptom-b*` | control / verification surface | Pin behaviour with ROUND-based oracles that coincide with FLOOR only on integer fixtures. | — |
| measurement views / `services/measurement` | `20260307115131:9-39` | consumer | Read `computed_theo_cents` and `points_delta` side by side without comparing them. | — |

---

## Stop-condition / hard-gate sightings (FIB §18, §8.3)

1. **"Two genuinely different meanings sharing one label" — candidate sighting for `theo`, reported, not adjudicated.** Evidence that the label spans distinct quantities, not merely distinct copies:
   - *Settled vs estimated:* `metadata.calc.theo` (T5, closed slip, persisted inputs) and `computed_theo_cents` (T2, closed) vs `suggestedTheo` (T7, open slip, live `now()` duration), `suggested_theo` (T6), `theoEstimate` (T10, live `accumulated_seconds`). The DTO stamps the accrual value `type: 'estimated'` (`services/loyalty/mappers.ts:218-223`) while the column comment calls the close value "deterministic" (`20260307114435:16`).
   - *Unit:* dollars `numeric` (T5/T6/T7/T9/T10) vs integer cents `bigint` (T2/T3) under the same word; `services/loyalty/dtos.ts:150` documents the accrual envelope as "(cents)" and the lifecycle test comment (`:483`) says "105 cents" while both carry dollars; the schema comment promises `theo_cents` in metadata (`20251213003000:99`) but `calc.theo` is dollars.
   - *Lineage:* `legacy_theo_cents` ("legacy-reported", `20260307114435:14`) stored beside `computed_theo_cents`.
   Whether "settled theo" and "session-to-date theo estimate" are one meaning at two times or two meanings is exactly the FIB §4.5 question; the coordinator should decide whether this trips §18 or is Phase-2 material.
2. **Cannot derive a coherent owner from implementation alone** (FIB §18 bullet 7, informational): the code exhibits two materialising producers (T2/T3) and one minting re-deriver (T5) with no binding artifact; this is the already-open ADR-068 decision (Class A, not re-adjudicated here).
3. No financial-boundary, propagation-architecture, or business-policy-invention condition was tripped by this recon.

---

## Not covered

- Snapshot capture sites beyond the keys quoted (`rpc_start_rating_slip`, `rpc_start_or_resume_visit`, PRD-057/059 RPCs) — upstream agent.
- `rpc_get_player_ledger`, balance/ledger read APIs, `rpc_snapshot_loyalty_liability` (reads `SUM(current_balance)`, `20260307115101:70-73`), shift-report PDF, outbox relays/consumers — downstream agent.
- CI execution of the integration tests; `game_settings` seed values; Playwright coverage of the close→accrue flow.
- GitNexus `impact()` produced no usable upstream sets (all `partial: true`, 0 impacted); caller sets rest on `context()` + grep.

---

## Observations and questions for Phase 2 (questions only)

1. Which of the eight theo formulas is intended to be *the* measurement fact (FIB §4.5), and is "session-to-date estimate on an open slip" the same meaning as "settled theo on a closed slip" or a different fact that deserves a different name?
2. If `computed_theo_cents` is the measurement fact, what does `rpc_accrue_on_close` legitimately receive — the cents value, the numeric value, or the inputs — and does the cents truncation at close change the points that would be minted?
3. Is the divergence in defaults (1.5/70/10 vs 0/60/0 vs 1.5/60/10) an accident of three authors, or does any surface *intend* "no default → show nothing"? Who owns defaults at all when the snapshot already guarantees the keys?
4. `point_multiplier` and `loyalty_earn_config.{default_point_multiplier, rounding_policy}` are captured/stored but never applied: is a multiplier part of Loyalty's product intent (Class A evidence needed), or should the fields be treated as dead?
5. Given that one live close path (`active-slips-panel`) never triggers accrual and both others swallow failures, what does the ledger's absence of a `base_accrual` row *mean* today, and what fact would let a consumer distinguish "not yet", "failed", "ineligible", and "ghost"?
6. Is the ledger `reason` vocabulary (`base_accrual | promotion | redeem | redemption | manual_reward | adjustment | reversal`) the propagation vocabulary too, or does a separate event taxonomy need to exist before any accrual emission is designed?
7. Two partial unique indexes and two idempotency keys protect the same invariant; is the intended exactly-once unit "one accrual per slip" or "one accrual per request", and does the answer change once accrual is no longer browser-initiated?
8. Is `current_balance` a fact Loyalty owns or a projection of the ledger? The answer determines whether seven writers under three disciplines is a bug or a design.
9. Should the test oracles (ROUND ×multiplier) be treated as evidence of intended policy or as drift from the implemented FLOOR policy?
10. What is the intended fate of `rpc_issue_mid_session_reward`, `evaluate_session_reward_suggestion`, `useAccrueOnClose`, `calculatePointsFromTheo` — each reachable by nothing in the application but still executable/exported?
