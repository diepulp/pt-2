---
arc: loyalty-accrual-architecture-discovery
phase: 1
agent_role: upstream (RatingSlip lifecycle, policy snapshot ownership, theo inputs, measurement timing, close / move / stale / abandoned paths)
evidence_class: B (implementation reality)
date: 2026-09-17
status: working-evidence (FIB §8.1 — not a constitutional act)
worktree: /home/diepulp/projects/pt-2/trees/feat/org-graph (branch feat/org-graph)
evidence_basis: |
  SQL layer — worktree grep/sed only (SQL functions are not GitNexus symbols; `.rpc('…')` strings are not edges).
  TS layer — GitNexus `context()` / `impact(upstream)` (index commit 6b8d9372; rating-slip surface identical to worktree per brief rule 6), every result `epistemic=lower-bound`; each lower-bound closed by worktree grep, stated inline.
---

# Upstream measurement — RatingSlip lifecycle, policy snapshot, theo inputs, measurement timing

## Summary (5 lines)

1. RatingSlip has four enum states (`open`, `paused`, `closed`, `archived`); four SQL paths write `closed` (`rpc_close_rating_slip`, `rpc_move_player`, `rpc_start_or_resume_visit` stale-rollover, `rpc_create_player_exclusion` hard-block); no writer of `archived` exists; there is no timeout/abandon cron — "stale" means gaming-day rollover.
2. Three RPCs construct `policy_snapshot.loyalty` from `game_settings` (not `loyalty_policy`, not `casino_settings`) and they do **not** agree: `policy_version` is `loyalty_points_v2` / `v2024.1` / `loyalty_points_v1`, `rounding_policy` is pinned only by `rpc_start_rating_slip`, `_source` is absent on the move path; no constructor ever writes `avg_bet`, so the snapshot-pin branch for average bet is dead (L-07 VERIFIED).
3. `computed_theo_cents` (bigint, cents) is materialized at close by the close/move RPCs via `calculate_theo_from_snapshot` and set to `0` by the stale and forced-close paths; its "immutable" status is prose only (no trigger, no column grant, RLS `rating_slip_update_staff` allows any-column UPDATE for pit_boss/admin); `legacy_theo_cents` has no writer anywhere.
4. Accrual is never invoked in-transaction. Only two client hooks (`useCloseWithFinancial`, `useMovePlayer`) fire `accrueOnClose` after the close/move HTTP call returns — fire-and-forget, errors swallowed; the only data that crosses is `p_rating_slip_id` + `p_idempotency_key` (= slip id). `rpc_accrue_on_close` re-reads the row and **recomputes theo**; it never reads `computed_theo_cents`. One live UI close path (`ActiveSlipsPanel`) and the stale/forced closes never trigger accrual at all.
5. `duration_seconds` carries three derivations under one name (close: pause-excluded via `pause_intervals`; move: pause-included; `rpc_get_rating_slip_duration` and the modal BFF: `rating_slip_pause` table, which no current RPC writes). One integration test pins `policy_version = 'loyalty_points_v1'` against a start RPC that now writes `v2`. No golden theo vectors exist.

---

## 0. Method and evidence provenance

| Layer | Method | Notes |
|---|---|---|
| SQL functions, constraints, RLS, views | `grep -n` / `sed -n` in this worktree; "latest definition wins" established by `grep -ln "CREATE OR REPLACE FUNCTION … <name>" supabase/migrations/*.sql \| sort \| tail -1` | Supersession chains recorded per RPC in §1.2 |
| TS symbols (services, hooks, routes) | `mcp__gitnexus__context()` per symbol; `mcp__gitnexus__impact(direction="upstream")` on the three producers | All results returned `epistemic=lower-bound` with boundary "scope-extraction completeness not recorded"; `impact()` on `close`, `updateAverageBet`, `movePlayerViaRPC` returned **0 callers** because the service-factory wiring (`index.ts` object properties) and route→service calls are not edges. Gap closed by grep in each case (cited inline as `[grep-closes]`). |
| TS↔RPC boundary | `grep -rn "\.rpc('rpc_x'"` | Never taken from the graph |

Index staleness reported by GitNexus: "9 commits behind HEAD". Brief rule 6 certifies the rating-slip/measurement TS surface is identical; line numbers cited below were re-read from the worktree.

---

## 1. RatingSlip state machine and lifecycle (Class B)

### 1.1 Status values

- Enum `rating_slip_status` = `open | paused | closed | archived` — `supabase/migrations/20251104002314_add_rating_slip_status_enum.sql:9-31`; generated type `types/database.types.ts:6995`.
- **No writer of `archived`** found in any migration (`grep "= 'archived'"` over `supabase/migrations/*.sql` → 0 hits outside comments/IN-lists). The state exists in the enum only.
- `rating_slip` row shape (`types/database.types.ts:2591-2611`): `accrual_kind`, `accumulated_seconds`, `average_bet`, `casino_id`, `computed_theo_cents`, `duration_seconds`, `end_time`, `final_average_bet`, `final_duration_seconds`, `game_settings`, `id`, `legacy_theo_cents`, `move_group_id`, `pause_intervals`, `policy_snapshot`, `previous_slip_id`, `seat_number`, `start_time`, `status`, `table_id`, `visit_id`.

### 1.2 Latest definition of each lifecycle RPC (supersession chains)

| RPC | Latest definition (wins) | Earlier definitions (superseded) |
|---|---|---|
| `rpc_start_rating_slip(p_visit_id, p_table_id, p_seat_number, p_game_settings)` | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:37-205` | 20251128221408, 20251207024918, 20251212081000, 20251213190000, 20251227170749, 20251227171805, 20251228225240, 20251229154013, 20260219235800, 20260302230020, 20260304172335, 20260318131945, 20260325150925, 20260326020531 |
| `rpc_pause_rating_slip(p_rating_slip_id)` | `supabase/migrations/20260303193305_prd041_phase_a_ratingslip_derive.sql:20-117` | 20251128221408, 20251212081000, 20251213190000, 20251231072655 |
| `rpc_resume_rating_slip(p_rating_slip_id)` | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:214-335` | 20251128221408, 20251212081000, 20251213190000, 20251231072655, 20260303193305 |
| `rpc_close_rating_slip(p_rating_slip_id, p_average_bet DEFAULT NULL)` | `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:9-166` | 20251128221408, 20251212081000, 20251213190000, 20251231072655, 20260129100000, 20260303193305 |
| `rpc_move_player(p_slip_id, p_new_table_id, p_new_seat_number, p_average_bet)` | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:346-680` | 20251226182426, 20251227180228, 20251231072655, 20260114022828, 20260303193305, 20260307114918 |
| `rpc_resolve_current_slip_context(p_slip_id)` | `supabase/migrations/20260117170000_fix_resolve_slip_context_policy_snapshot.sql:8-188` | 20260117001605 (20260219235800 touches grants only) |
| `rpc_start_or_resume_visit(p_player_id)` (stale-slip closer) | `supabase/migrations/20260310004409_player_exclusion_enforcement.sql` (STEP 6 at `:158-167`) | 20260116220541, 20260307114918 (`:540-574`) |
| `rpc_create_player_exclusion` (forced closer) | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:756-772` | 20260328132317 |
| `rpc_get_rating_slip_duration(uuid, timestamptz)` | `supabase/migrations/20260403202628_fix_function_search_path_sec_s3.sql:540-570` | 20251128221408 |
| `calculate_theo_from_snapshot(record, jsonb)` | `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:23-70` (IMMUTABLE) | 20251213010000 |

Migrations after 2026-03-29 that mention `rating_slip` (`20260403202125`, `20260403202628`, `20260408112838`, `20260424024019`, `20260511*`, `20260512021632`, `20260517*`, `20260518134715`, `20260519183631`) were inspected: none redefines a lifecycle RPC; `20260403202628` redefines only `rpc_get_rating_slip_duration` and `evaluate_session_reward_suggestion` (search_path hardening); `20260424024019` redefines the modal BFF (`rpc_get_rating_slip_modal_data`).

### 1.3 Transitions

| From → To | Performed by | Key writes | Guards |
|---|---|---|---|
| ∅ → `open` (normal start) | `rpc_start_rating_slip` `20260329173121:162-170` | `status='open'`, `start_time=now()`, `policy_snapshot`, `accrual_kind`, `game_settings=p_game_settings` (client-supplied JSON), **no `average_bet`** | visit open `:73-82`; hard_block exclusion `:88-93`; table active `:103-110`; active table session `:120-129` |
| ∅ → `open` (rollover) | `rpc_resolve_current_slip_context` `20260117170000:148-164` | copies `table_id`, `seat_number`, `average_bet` from the stale slip; new `policy_snapshot` (v1 shape) | only when visit gaming_day ≠ current (`:77-89`); ghost visits read-only (`:63-71`) |
| ∅ → `open` (destination of move) | `rpc_move_player` `20260329173121:605-623` | `average_bet=p_average_bet`, `previous_slip_id`, `move_group_id`, `accumulated_seconds`, server-built `game_settings` + `policy_snapshot` | seat/table validation `:462-515` |
| `open` → `paused` | `rpc_pause_rating_slip` `20260303193305:76-90` | appends `tstzrange(now(), NULL)` to `pause_intervals` | `status != 'open'` → `RATING_SLIP_NOT_OPEN` |
| `paused` → `open` | `rpc_resume_rating_slip` `20260329173121:273-307` | closes last open interval, `status='open'` | not paused → error; hard_block exclusion `:284-289` |
| `open`/`paused` → `closed` (primary) | `rpc_close_rating_slip` `20260307114918:128-139` | `end_time`, `duration_seconds`, `final_duration_seconds`, `average_bet`, `final_average_bet`, `pause_intervals`, `computed_theo_cents` | `ALREADY_CLOSED` `:75-77`; role pit_boss/admin `:52-55` |
| `open`/`paused` → `closed` (source of move) | `rpc_move_player` `20260329173121:590-599` | same columns **except** `pause_intervals`; duration ignores pauses (`:522`) | rejects only `closed` (`:428-429`) — a `paused` slip can be moved |
| `open`/`paused` → `closed` (stale rollover) | `rpc_start_or_resume_visit` `20260310004409:158-167` | `status='closed'`, `end_time=now()`, `computed_theo_cents=0`; **no** `duration_seconds`, **no** `final_*` | visits whose `gaming_day <> current` (`20260307114918:541-550` same logic) |
| `open`/`paused` → `closed` (forced) | `rpc_create_player_exclusion` `20260329173121:756-772` | `status='closed'`, `end_time=now()`, `computed_theo_cents=0`; no duration | `p_enforcement='hard_block'` |
| `closed` → `archived` | **none found** | — | — |
| `closed` → any | blocked: `rpc_close` `:75-77`, `rpc_move` `:428-429`, `updateAverageBet` filter `services/rating-slip/crud.ts:583-586`; **not** blocked at RLS (see §4.3) | |

Stale / abandoned / timeout handling: **no cron, no timeout RPC, no `rpc_abandon*`/`rpc_cleanup*`/`rpc_expire*` exists** (`grep` over migrations → 0). `app/api/cron` does not exist. "Stale" is exclusively the gaming-day rollover in `rpc_start_or_resume_visit`, triggered from the modal entry gate (`rpc_resolve_current_slip_context:87-89`) or from a new visit start.

### 1.4 TS callers of each transition (graph + grep)

| RPC | Service function | Route handler | Hook / component (graph) |
|---|---|---|---|
| `rpc_start_rating_slip` | `services/rating-slip/crud.ts:190` (`start`, graph uid `Function:services/rating-slip/crud.ts:start`, lines 175-210) | `app/api/v1/rating-slips/route.ts` | `[gitnexus: context("start") — 2 incoming (`move` in crud.ts, `start` in index.ts), epistemic=lower-bound]` |
| `rpc_pause_rating_slip` / `rpc_resume_rating_slip` | `crud.ts:226`, `crud.ts:256` | `app/api/v1/rating-slips/[id]/pause/route.ts`, `…/resume/route.ts` | `hooks/rating-slip/use-rating-slip-mutations.ts:66,96` |
| `rpc_close_rating_slip` | `crud.ts:289` (`close`, lines 284-313) | `app/api/v1/rating-slips/[id]/close/route.ts:68` (`service.close`, `[grep-closes]` for `impact("close")=0`) | `closeRatingSlip` http `services/rating-slip/http.ts:158-170` — `[gitnexus: context("closeRatingSlip") — 5 incoming: components/dashboard/active-slips-panel.tsx mutationFn, components/dashboard/pit-dashboard-client.tsx mutationFn, components/pit-panels/pit-panels-client.tsx mutationFn, hooks/rating-slip-modal/use-close-with-financial.ts mutationFn, hooks/rating-slip/use-rating-slip-mutations.ts mutationFn; epistemic=lower-bound]` |
| `rpc_move_player` | `services/rating-slip-modal/rpc.ts:378` (`movePlayerViaRPC`, lines 372-455) | `app/api/v1/rating-slips/[id]/move/route.ts:77` — `[gitnexus: context("movePlayerViaRPC") — 1 incoming: POST in move/route.ts, epistemic=lower-bound]` | `hooks/rating-slip-modal/use-move-player.ts:124` via `movePlayer` http `services/rating-slip-modal/http.ts:81` — `[gitnexus: context("useMovePlayer") — 2 incoming: PitDashboardClient, PitPanelsClient]` |
| `rpc_resolve_current_slip_context` | `services/rating-slip-modal/rpc.ts:514` (`resolveCurrentSlipContext`, lines 509-557) | none (browser client direct) | `hooks/ui/use-open-slip.ts:24` — `[gitnexus: context("resolveCurrentSlipContext") — 1 incoming: useOpenSlip; context("useOpenSlip") — 2 incoming: PitPanelsClient, ShiftOpsPanel; epistemic=lower-bound]` |
| direct table UPDATE `average_bet` | `crud.ts:577-616` (`updateAverageBet`) | `app/api/v1/rating-slips/[id]/average-bet/route.ts:59` (`[grep-closes]` for `impact("updateAverageBet")=0`) | `hooks/rating-slip-modal/use-save-with-buyin.ts:116` (`[grep]`; `hooks/rating-slip/use-rating-slip-mutations.ts:158` `useUpdateAverageBet` has no component caller) |
| TS two-step `move` (close + start + UPDATE continuity) | `crud.ts:640-690` (`move`) | **no route or hook caller** (`grep "service.move(\|.move("` over app/hooks/components → 0); reachable only through `services/rating-slip/index.ts:320` | `[gitnexus: context("close") — incoming includes `move`]` — graph is what surfaced this path |

Of the five `closeRatingSlip` callers, only `use-close-with-financial.ts` follows the close with accrual (§5). `components/dashboard/active-slips-panel.tsx:149` invokes `closeMutation.mutate(slip.id)` — a **live UI close with neither `average_bet` nor accrual**. `pit-dashboard-client.tsx:203` and `pit-panels-client.tsx:219` declare `closeMutation` but never invoke it (single reference each). `useCloseRatingSlip` (`use-rating-slip-mutations.ts:127`) is re-exported (`hooks/rating-slip/index.ts:24`) but has no component caller.

---

## 2. Policy snapshot ownership (Class B)

### 2.1 Constructors — re-verified: exactly three, and they do not agree

`[prior: accrual audit L-16..L-21 — "3 snapshot constructors drift on policy_version and rounding_policy"]` → **document NOT RE-VERIFIED (file `docs/issues/loyalty-split-brain/LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` is not present in this worktree; only referenced from `E3-BASELINE-FREEZE.md:69`)**; the underlying claim is **VERIFIED 2026-09-17 against code**, values below.

| `policy_snapshot.loyalty` key | `rpc_start_rating_slip` `20260329173121:143-159` | `rpc_move_player` (new slip) `20260329173121:562-570` | `rpc_resolve_current_slip_context` `20260117170000:131-146` |
|---|---|---|---|
| `house_edge` | `gs.house_edge` / default `1.5` | same | same |
| `decisions_per_hour` | `gs.decisions_per_hour` / `70` | same | same |
| `points_conversion_rate` | `gs.points_conversion_rate` / `10.0` | / `10` | / `10.0` |
| `point_multiplier` | `gs.point_multiplier` / `1.0` | / `1` | / `1.0` |
| `rounding_policy` | `'floor'` (hardcoded) | **absent** | **absent** |
| `policy_version` | `'loyalty_points_v2'` | `'v2024.1'` | `'loyalty_points_v1'` |
| `avg_bet` | **absent** | **absent** | **absent** |
| `_source` object | present (5 keys, `rounding_policy:'default'`) | **absent** | present (4 keys + `rollover_from_slip`) |

Byte-for-byte agreement: **no**. Shape agreement on the four numeric keys: yes.

Source of values: `game_settings` joined by `gaming_table.type = game_settings.game_type AND casino_id` (`20260329173121:134-141`, `:531-550`; `20260117170000:122-129`). No constructor reads a `loyalty_policy` or `casino_settings` table (grep of the three bodies → only `game_settings`). `house_edge` is stored as a percentage (1.5 = 1.5 %) — see §2.3.

Constraint: `chk_policy_snapshot_if_loyalty` — `accrual_kind != 'loyalty' OR (policy_snapshot IS NOT NULL AND policy_snapshot ? 'loyalty')` (`20251227171805_add_accrual_kind_column.sql:43-46`). `accrual_kind` is `'compliance_only'` for `visit_kind='gaming_ghost_unrated'`, else `'loyalty'` (`20260329173121:98-101`; mirrored at `20260117170000:114-119`).

### 2.2 Second JSON column: `rating_slip.game_settings`

- Start writes the **client-supplied** `p_game_settings` verbatim (`20260329173121:164-168`; schema `services/rating-slip/schemas.ts:64` = `z.any().optional()`).
- Move writes a server-built object (`game_type`, `house_edge`, `decisions_per_hour`, `min_bet`, `max_bet`) `20260329173121:553-559`.
- No theo computation reads `rating_slip.game_settings` (`calculate_theo_from_snapshot` reads only the `loyalty` snapshot + `average_bet` + `duration_seconds`, `20251227170840:40-55`). Its consumers, if any, are downstream/presentation — not surveyed.

### 2.3 Post-hoc snapshot mutation

`20251231160008_fix_house_edge_unit_mismatch.sql:51-60` rewrote already-pinned snapshots (`policy_snapshot.loyalty.house_edge := × 100` where `< 0.1`) and `game_settings.house_edge` (`:28-30`). This is the only migration that mutates existing `policy_snapshot` values. The same migration inserts `loyalty_ledger` rows with an inline theo/points formula (`:126-150`; defaults `decisions_per_hour=60`, `ROUND`, prefers `final_average_bet`) — that write belongs to the accrual-core agent; recorded here because it is the RCA's "inline backfill copy" (`[prior: RCA §4 table]` → **VERIFIED**).

---

## 3. Theo inputs (Class B)

### 3.1 Formula sites upstream of (or parallel to) accrual

| Site | Anchor | Inputs | Defaults | Output unit |
|---|---|---|---|---|
| `calculate_theo_from_snapshot` | `20251227170840:40-65` | `snapshot.avg_bet` → fallback `slip.average_bet` → `0`; `snapshot.house_edge`; `slip.duration_seconds/3600`; `snapshot.decisions_per_hour` | `1.5`, `70` | `numeric` dollars (clamped ≥ 0) |
| close-time materialization | `20260307114918:109-122` | calls the helper with `average_bet := COALESCE(p_average_bet, row)`, `duration_seconds := v_duration` | on NULL snapshot or any exception → `0` | `bigint` cents: `GREATEST((theo*100)::bigint, 0)` `:115` (truncation, not rounding) |
| move-time materialization | `20260329173121:575-587` | same helper, `duration := now()-start_time` (no pause subtraction) | same | same |
| modal BFF inline preview | `20260424024019:187-199` (`rpc_get_rating_slip_modal_data`) | `snapshot.avg_bet` → `slip.average_bet`; `snapshot.house_edge`; live duration; `snapshot.decisions_per_hour` | **`0`**, **`60`**; points `ROUND` | numeric; surfaced as `suggestedTheo` (cents) / `suggestedPoints` `services/rating-slip-modal/dtos.ts:132-135` |
| `evaluate_session_reward_suggestion` | `20260403202628:136-160` | helper on the live row (`duration_seconds` is NULL while open → theo 0) | — | numeric; `ROUND` for points; caller `services/loyalty/crud.ts:411` |
| `lib/theo.ts` (TS) | `lib/theo.ts:67-80` (`calculateTheo`), wrapper `calculateTheoFromDuration` | `[gitnexus: context("calculateTheo") — 1 incoming: calculateTheoFromDuration, epistemic=lower-bound]`; `[grep]` sole importer `services/player360-dashboard/crud.ts:21` | — | numeric; **downstream projection, not upstream of accrual** |

`[prior: RCA §4 "four independent sites"]` → **STALE (differs: at least five — the modal BFF inline copy at `20260424024019:187-199` is not in the RCA's table)**. Of these, only the close and move materializations are upstream of accrual; `rpc_accrue_on_close` recomputes independently (§5.3).

### 3.2 Per-input ownership and timing

| Input | Written by / when | Pinned in snapshot? | Read live at compute time? |
|---|---|---|---|
| `average_bet` | not at start (no parameter, `20260329173121:37-42`); live edits via PATCH → `crud.ts:585` (status `in ('open','paused')`); close `COALESCE(p_average_bet, row)` `20260307114918:134`; move source `:595` and new slip `:619`; rollover copies stale value `20260117170000:158` | **never** (§2.1) | yes — helper falls through to `p_slip_record.average_bet` (`20251227170840:40-44`) |
| `final_average_bet` | close: `= p_average_bet` **uncoalesced** (`20260307114918:135`) — NULL when the caller omits it; move: `COALESCE(p_average_bet, row)` (`20260329173121:596`) | — | not read by any theo site surveyed |
| `start_time` | insert (`now()`) | — | yes (close/move/duration RPC) |
| `duration_seconds` / `final_duration_seconds` | close `:96-103` (pause-excluded via `pause_intervals`); move `:522` (pause-included); stale/forced closes: **not set** | — | helper reads `p_slip_record.duration_seconds` |
| `pause_intervals` | pause `20260303193305:85-88`, resume, close `:83-94,136` | — | close duration only |
| `rating_slip_pause` (table) | **no current RPC inserts** (`INSERT INTO rating_slip_pause` last appears in `20251212081000`) | — | read by `rpc_get_rating_slip_duration` `20260403202628:566-570` and the modal BFF `20260424024019:107,121` |
| `house_edge`, `decisions_per_hour` | snapshot at start/move/rollover from `game_settings` | yes | no (snapshot only; defaults differ per site — §3.1) |
| `points_conversion_rate`, `rounding_policy` | snapshot (rounding only on start path) | yes | accrual-side only |
| `point_multiplier` | snapshot | yes | **no SQL reader found** outside the constructors (`grep "'point_multiplier'"` excluding `jsonb_build_object`/`CASE`/`COALESCE` constructor lines → 0) |
| `accumulated_seconds`, `move_group_id`, `previous_slip_id` | move `:602-618`; TS `move` `crud.ts:672-676` | — | not read by theo |

`[prior: diagnosis L-07 — snapshot omits `avg_bet`, pin branch is dead code]` → **VERIFIED 2026-09-17** (no constructor writes `avg_bet`; branch `20251227170840:40-44` and BFF `20260424024019:188` always fall through). The diagnosis anchor `20260307114918:356-364` for the move constructor is **STALE** (latest is `20260329173121:562-570`, same content); `services/rating-slip/crud.ts:577-589` **VERIFIED**.

---

## 4. Measurement timing — mutable window vs frozen (Class B)

### 4.1 Timeline per measurement

| Measurement | Mutable window | Freezing event | Rewritten afterwards? |
|---|---|---|---|
| `policy_snapshot` | none by design (insert-only in RPCs) | slip insert | yes, once: `20251231160008:51-60` (unit fix) |
| `average_bet` | `open`/`paused` via PATCH (`crud.ts:583-586`) | close/move `UPDATE` | no RPC path; **no DB guard** (§4.3) |
| `duration_seconds`, `end_time`, `final_*` | — | close/move; **never set** on stale/forced closes | no path found |
| `computed_theo_cents` | — | close `20260307114918:137`; move `20260329173121:597`; stale `20260310004409:167` (=0); forced `20260329173121:762` (=0) | **no backfill or correction found** in migrations (`grep "SET computed_theo_cents\|computed_theo_cents ="` → only the four RPC writes); no TS writer; no admin edit route |
| `legacy_theo_cents` | — | **no writer anywhere** (migrations, services, app, scripts); column added `20260307114435:6`, comment "set once at import" `:14-15` | readers only: `services/measurement/queries.ts:99-101`, view `20260307115131:18` |

### 4.2 Constraint

`chk_closed_slip_has_theo` — `status::text != 'closed' OR computed_theo_cents IS NOT NULL`, **`NOT VALID`** (`20260307114918:661-664`). It enforces non-NULL, not correctness; `0` satisfies it.

### 4.3 What "immutable" rests on

- Prose: column comment `20260307114435:16-17`; SRM `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:404`, `:1114` ("Immutable post-close").
- Enforcement found: **none**. No trigger on `rating_slip` (`grep "CREATE TRIGGER … ON rating_slip"` → 0). RLS `rating_slip_update_staff` (`20260129193824_auth_hardening_write_rls_tightening.sql:100-112`, latest) is `FOR UPDATE USING (casino match AND role IN ('pit_boss','admin'))` with no column restriction and no status predicate — a pit_boss PostgREST client can rewrite `average_bet`, `computed_theo_cents`, `policy_snapshot`, or `status` on a closed slip. `services/loyalty/__tests__/symptom-b-avgbet-immutability.int.test.ts:253` relies on exactly this to force `avg_bet` on a closed slip.

---

## 5. Close / move / stale / abandoned paths → what crosses into accrual (Class B)

### 5.1 Path-by-path

| Path | Measurement outcome | Accrual trigger | Mechanism |
|---|---|---|---|
| Modal close (`useCloseWithFinancial`) | full close via `rpc_close_rating_slip` with `p_average_bet` if supplied | yes | client, after `Promise.all([chips observation, closeRatingSlip])` resolves: `hooks/rating-slip-modal/use-close-with-financial.ts:95-128` then `accrueOnClose({ratingSlipId: slipId, casinoId, idempotencyKey: slipId}).catch(() => {})` `:131-142`; guarded by `playerId` (ghost visits skip). Fire-and-forget; errors swallowed. `[gitnexus: context("useCloseWithFinancial") — 2 incoming: PitDashboardClient, PitPanelsClient]` |
| Move (`useMovePlayer`) | source slip closed inside `rpc_move_player` (pause-blind duration) | yes | client `onSuccess`: `hooks/rating-slip-modal/use-move-player.ts:288-297`, key = `data.closedSlipId`; guarded by `playerId && casinoId`. `[gitnexus: context("accrueOnClose") — 3 incoming: use-loyalty-mutations mutationFn, use-close-with-financial mutationFn, use-move-player onSuccess; epistemic=lower-bound]` |
| Dashboard quick close (`ActiveSlipsPanel`) | close **without** `average_bet` (row value used) | **no** | `components/dashboard/active-slips-panel.tsx:149` → `closeRatingSlip(slipId)` only |
| Stale rollover | `status='closed'`, `computed_theo_cents=0`, no duration | **no** | inside `rpc_start_or_resume_visit` `20260310004409:158-167` |
| Forced (hard_block) | same as stale | **no** | inside `rpc_create_player_exclusion` `20260329173121:756-772` |
| TS `move()` (`crud.ts:640`) | close via RPC (no `average_bet`) + start + continuity UPDATE | **no** | unreachable from routes/hooks (§1.4) |
| Any direct `POST /api/v1/rating-slips/{id}/close` by another client | as close | **no** — route `app/api/v1/rating-slips/[id]/close/route.ts:68` calls only `service.close` | server never accrues |

No server-side, in-transaction, cron, or outbox-driven accrual exists for any path (`app/api/cron` absent; `rpc_close_rating_slip` body contains no accrual call `20260307114918:9-160`). The outbox migration `20251109214028` mentions `rating_slip` but is accrual/idempotency infrastructure — **NOT RE-VERIFIED here (accrual-core / downstream scope)**.

### 5.2 Exactly what crosses the boundary

- HTTP: `POST /api/v1/loyalty/accrue` body `{ratingSlipId, casinoId, idempotencyKey}` (`services/loyalty/schemas.ts:38-42`; route `app/api/v1/loyalty/accrue/route.ts:42-49`).
- RPC: `rpc_accrue_on_close(p_rating_slip_id uuid, p_idempotency_key uuid)` — `casinoId` is validated but **not passed** (`services/loyalty/crud.ts:217-220`; signature `20260318131945:182-185`).
- No measurement value crosses. Accrual re-reads `SELECT rs.*, v.player_id FROM rating_slip rs JOIN visit v` (`20260318131945:224-228`), requires `status='closed'` (`:234-236`), short-circuits `accrual_kind='compliance_only'` (`:241-256`), then recomputes `v_theo := calculate_theo_from_snapshot(v_slip, snapshot)` (`:270`) from `average_bet` + `duration_seconds` + snapshot. **It never references `computed_theo_cents`** (grep of `:182-365` → 0). Units at the boundary: theo `numeric` dollars inside accrual vs `bigint` cents in the materialized column.

`[prior: e3 recon §2.1 "rpc_close_rating_slip materializes"]` → **VERIFIED** (`20260307114918:109-122,137`); its move anchor `20260307114918:367-392` is **STALE** (superseded by `20260329173121:573-597`, same logic). `[prior: e3 recon §2.2 "accrual never reads computed_theo_cents"]` → **VERIFIED**.

### 5.3 Consequences visible from upstream (facts, not proposals)

- A slip closed via `ActiveSlipsPanel`, stale rollover, forced exclusion, or a non-hook API client is closed-but-never-accrued unless something else later calls `rpc_accrue_on_close` (no sweep exists — RCA §7.2 "recurring sweep … none exists" **VERIFIED**).
- A move of a `paused` slip materializes and later accrues pause time as play time (`20260329173121:522` vs close `:96-103`).
- Close-time `final_average_bet` is NULL when the modal sends no bet (`20260307114918:135`), while move writes the coalesced value — two semantics under one column.

---

## 6. Telemetry Loyalty reads from RatingSlip (Class B)

| Fact | Read by accrual (`20260318131945`) | Anchor |
|---|---|---|
| `status`, `accrual_kind`, `policy_snapshot.loyalty`, `average_bet`, `duration_seconds`, `visit_id`, `casino_id` | yes (`rs.*`) | `:224-228`, `:234`, `:241`, `:261`, `:298-300` |
| `player_id` | via `visit` join | `:224-227` |
| `gaming_day` | **not read from slip/visit by the accrual RPC** (ledger gaming-day handling is accrual-core; diagnosis L-10 NOT RE-VERIFIED here) | — |
| staff attribution | none from the slip; actor from `set_rls_context_from_staff()` | `:209` |
| `table_id`, `seat_number`, game type | not read (only via snapshot values) | — |
| `computed_theo_cents`, `legacy_theo_cents`, `final_*`, `pause_intervals`, `game_settings` | not read | — |

Measurement views (`20260307115131_adr039_measurement_views.sql:9-39`) and `services/measurement/queries.ts:85-101` consume `computed_theo_cents`/`legacy_theo_cents` — downstream agent's scope.

---

## 7. Tests pinning upstream behaviour (Class B)

Gating: `npm run test:ci` ignores `integration.test` / `.int.test` / `e2e/` (`package.json:31`); integration suites run only with `RUN_INTEGRATION_TESTS=true jest --config jest.integration.config.js` (`package.json:34,56`) against local Supabase.

| Test | Lines | Pins | Local-Supabase? |
|---|---|---|---|
| `services/rating-slip/__tests__/policy-snapshot.integration.test.ts` | 747 | snapshot populated with 4 numeric keys + `_source`; close + accrue workflow; **asserts `policy_version === 'loyalty_points_v1'` at `:111`** — the start RPC now writes `'loyalty_points_v2'` (`20260329173121:150`) → **STALE TEST (would fail if run)** | yes (integration) |
| `services/rating-slip/__tests__/rating-slip-rpc-contract.int.test.ts` | 791 | `rpc_close_rating_slip` contract (3 refs), snapshot (2) | yes, gated `RUN_INTEGRATION_TESTS` |
| `services/rating-slip/__tests__/rating-slip.service.test.ts` | 932 | service→RPC arg mapping (`rpc_close_rating_slip` ×2) | mocked (unit) |
| `services/rating-slip/__tests__/mappers.test.ts` | 1232 | DTO mapping of `policy_snapshot`, `computed_theo_cents` (3 refs) | unit |
| `services/rating-slip/__tests__/rating-slip-move-pooling.integration.test.ts`, `rating-slip-continuity.integration.test.ts`, `rating-slip.integration.test.ts` | 461 / 976 / 1217 | move continuity, pooling safety, lifecycle | integration |
| `services/loyalty/__tests__/symptom-b-avgbet-immutability.int.test.ts` | — | `:230-311`: settled points do not move when `avg_bet` is forced on a closed slip; `updateAverageBet` rejected on closed slip | yes, gated `:80-84` |
| `services/loyalty/__tests__/loyalty-accrual-lifecycle.integration.test.ts` | — | close→accrue lifecycle (accrual-core scope) | integration |
| `services/visit/__tests__/visit-continuation.integration.test.ts`, `services/player/__tests__/exclusion-enforcement.int.test.ts`, `e2e/api/player-exclusion-enforcement.spec.ts` | — | stale / forced close paths reference `computed_theo_cents` | integration / Playwright |
| Golden theo vectors shared TS↔SQL | — | **none exist** (`grep -rl golden` over services/lib/supabase/tests/e2e → 0) — RCA §7.2 **VERIFIED** | — |

---

## 8. Re-verification ledger of prior claims

| Prior claim | Status 2026-09-17 | Evidence |
|---|---|---|
| e3 recon §2.1 — close materializes `computed_theo_cents` before UPDATE; 0 on NULL/exception | VERIFIED | `20260307114918:109-122,137` |
| e3 recon §2.1 — move anchor `20260307114918:367-392`, stale anchor `:554-562` | STALE anchors (latest: `20260329173121:573-597`; `20260310004409:158-167`); substance VERIFIED | §1.2 |
| e3 recon §4 — `chk_closed_slip_has_theo` NOT VALID | VERIFIED | `20260307114918:661-664` |
| e3 recon §4 — snapshot pinned at start, anchor `20260318131945:33-124` | STALE anchor (latest `20260329173121:37-205`); substance VERIFIED | §2.1 |
| e3 recon §4 — close must not block on loyalty | VERIFIED | `20260307114918:116-119` |
| e3 recon §4 — context derivation in both RPCs | VERIFIED | `20260307114918:35`; `20260318131945:209` |
| e3 recon §4 — ledger append-only, partial unique index | NOT RE-VERIFIED (accrual-core scope) | — |
| Diagnosis L-07 — dead `avg_bet` pin branch | VERIFIED | §3.2 |
| Diagnosis L-09 — spoofable `p_staff_id` in `rpc_issue_mid_session_reward` | **STALE** — parameter removed; latest signature `(p_player_id, p_rating_slip_id, p_points, p_idempotency_key, p_reason)` `20260304172335:738` (accrual-core surface; checked because asked) | grep |
| Accrual audit — 3 constructors drift on `policy_version` and `rounding_policy` | Document NOT RE-VERIFIED (absent from worktree); claim VERIFIED against code | §2.1 |
| RCA — theo in 4 sites | STALE (≥5; modal BFF inline copy) | §3.1 |
| RCA — inline backfill 2025-12-31 | VERIFIED | `20251231160008:126-150` |
| RCA §7.2 — no golden vectors, no sweep, no reconciliation test | VERIFIED (no golden vectors; no sweep). Reconciliation test: NOT RE-VERIFIED (accrual/downstream) | §7 |
| H-2 analysis F3 — other close paths write theo | VERIFIED (+ forced-close path `20260329173121:756-772` not listed there) | §1.3 |
| SRM `:1114` — materialized by close/move/start_or_resume; immutable post-close | First half VERIFIED (+ `rpc_create_player_exclusion` missing from the list); "immutable" is unenforced prose | §4.3 |

---

## Provisional classification table (FIB §9 — provisional; Phase 5 may reclassify)

| Surface | Location anchor | Class | Reason (one sentence) | Prior-doc cross-ref |
|---|---|---|---|---|
| `rpc_start_rating_slip` | `20260329173121:37-205` | authoritative producer | Creates the slip row and pins `policy_snapshot.loyalty` + `accrual_kind`; nothing upstream of it defines those facts. | e3 recon §4; audit (constructor 1) |
| `rpc_move_player` — new-slip constructor | `20260329173121:562-570,605-623` | subordinate computation | Re-derives a snapshot the start RPC already defines, with a different `policy_version` and no `rounding_policy`. | audit (constructor 2); L-07 anchor |
| `rpc_resolve_current_slip_context` — rollover constructor | `20260117170000:131-164` | subordinate computation | Mirrors the start constructor ("mirrors rpc_start_rating_slip" `:121`) with `v1` version and `rollover_from_slip` provenance. | audit (constructor 3) |
| `rpc_pause_rating_slip` / `rpc_resume_rating_slip` | `20260303193305:20-117`; `20260329173121:214-335` | authoritative producer | Sole writers of `pause_intervals`, the pause fact close-time duration depends on. | — |
| `rpc_close_rating_slip` — status/duration/average_bet freeze | `20260307114918:96-139` | authoritative producer | Only place the primary path freezes `end_time`, pause-excluded `duration_seconds`, `average_bet`. | e3 recon §2.1 |
| `rpc_close_rating_slip` — `computed_theo_cents` materialization | `20260307114918:109-122,137` | unknown — requires adjudication | Whether the close-time theo is a measurement fact or a re-derivation of accrual's meaning is the arc's governing question (FIB §4.5, §13). | e3 recon; H-2 candidate A; ADR-068 (pending) |
| `rpc_move_player` — source-slip close + theo | `20260329173121:520-599` | subordinate computation | Duplicates close-path freezing with divergent duration semantics (pause-blind) and coalesced `final_average_bet`. | H-2 F3 |
| `rpc_start_or_resume_visit` STEP 6 (stale close, theo=0) | `20260310004409:158-167` | subordinate computation | Closes slips as a side effect of visit rollover, writing a `0` sentinel and no duration. | e3 recon §2.1; H-2 F3 |
| `rpc_create_player_exclusion` forced close (theo=0) | `20260329173121:756-772` | subordinate computation | Same sentinel close from the exclusion context; absent from SRM `:1114`. | — |
| `calculate_theo_from_snapshot` | `20251227170840:23-70` | unknown — requires adjudication | Single shared formula called by both a RatingSlip materialization and the Loyalty mint; which caller owns the meaning is undecided. | RCA I-1; H-2 "formula single, value split" |
| `rating_slip.policy_snapshot` (column) | `types/database.types.ts:2606`; `chk_policy_snapshot_if_loyalty` `20251227171805:43-46` | authoritative producer (of pinned policy inputs) | Governed as the canonical accrual basis (ADR-019 D2 per accrual RPC comment `20260318131945:259`). | e3 recon §4 |
| `rating_slip.average_bet` live edit (`updateAverageBet`, PATCH route, `use-save-with-buyin`) | `crud.ts:577-616`; `app/api/v1/rating-slips/[id]/average-bet/route.ts:59`; `hooks/rating-slip-modal/use-save-with-buyin.ts:116` | authoritative producer | Only application path that sets the bet during the open window; no snapshot ever pins it. | L-07; symptom-b test |
| `rating_slip.computed_theo_cents` (column) | `20260307114435:7,16-17`; `chk_closed_slip_has_theo` `20260307114918:661-664` | unknown — requires adjudication | Materialized "measurement" nobody in the accrual path consumes; immutability unenforced. | ADR-039 D3; RCA I-4 |
| `rating_slip.legacy_theo_cents` (column) | `20260307114435:6,14-15` | legacy / obsolete | No writer exists in migrations or code; readers only in measurement queries. | RCA "persist both rather than unify" |
| `rating_slip.game_settings` (client-supplied JSON at start) | `20260329173121:164-168`; `schemas.ts:64` | unknown — requires adjudication | Unvalidated client JSON stored beside the server-built snapshot; no theo reader found, purpose unclear. | — |
| `rating_slip_pause` table | `20251212081000` (last INSERT); readers `20260403202628:566-570`, `20260424024019:107,121` | legacy / obsolete | Superseded by `pause_intervals` for writes, yet still the basis of two live duration readers. | — |
| `rpc_get_rating_slip_duration` | `20260403202628:540-570`; `crud.ts:494` | presentation-only surface | Live-clock duration for UI, computed from a pause table current RPCs no longer write. | — |
| `rpc_get_rating_slip_modal_data` inline theo/points | `20260424024019:176-205` | presentation-only surface | Open-slip preview with its own defaults (`house_edge 0`, `decisions 60`, `ROUND`); labelled "suggestion". | diagnosis AB-1 (live estimate) |
| `evaluate_session_reward_suggestion` | `20260403202628:115-175`; `services/loyalty/crud.ts:411` | presentation-only surface | Suggestion over the live row; returns 0 theo for open slips (NULL duration). | RCA §4 "suggestion" |
| `lib/theo.ts` `calculateTheo` / `calculateTheoFromDuration` | `lib/theo.ts:67-80`; importer `services/player360-dashboard/crud.ts:21` | projection | TS re-implementation feeding a dashboard read model; not on the accrual path. | RCA I-1, §4 |
| `services/rating-slip/crud.ts` `start` / `close` (TS) | `crud.ts:175-210`, `:284-313` | consumer | Thin RPC adapters; `[gitnexus: context — 2 incoming each, lower-bound; grep-closes: route handlers]`. | e3 recon §3 |
| `services/rating-slip/crud.ts` `move` (TS two-step) | `crud.ts:640-690` | legacy / obsolete | No route or hook reaches it; superseded by `rpc_move_player` (PRD-020). | — |
| `services/rating-slip-modal/rpc.ts` `movePlayerViaRPC`, `resolveCurrentSlipContext` | `rpc.ts:372-455`, `:509-557` | consumer | RPC adapters; `[gitnexus: 1 incoming each, lower-bound; grep confirms]`. | — |
| `POST …/close`, `…/move`, `…/average-bet` route handlers | `close/route.ts:46-83`; `move/route.ts:62-96`; `average-bet/route.ts:43-77` | control / verification surface | Enforce `Idempotency-Key`, schema validation, auth; perform no accrual. | e3 recon §3 |
| `useCloseWithFinancial` close→accrue chain | `use-close-with-financial.ts:95-147` | control / verification surface | The only orchestration that sequences close then accrual; fire-and-forget, swallowed errors. | e3 recon §3; RCA Fracture B |
| `useMovePlayer` move→accrue chain | `use-move-player.ts:124,288-297` | control / verification surface | Same orchestration for the moved-from slip. | ISSUE-752833A6 comment `:284-287` |
| `ActiveSlipsPanel` quick close | `components/dashboard/active-slips-panel.tsx:121,149` | unknown — requires adjudication | Live close with no bet and no accrual — intent (compliance-only quick close?) or omission cannot be determined from code. | — |
| `useCloseRatingSlip`, unused `closeMutation` declarations | `use-rating-slip-mutations.ts:127`; `pit-dashboard-client.tsx:203`; `pit-panels-client.tsx:219` | legacy / obsolete | Declared, never invoked. | — |
| RLS `rating_slip_update_staff` | `20260129193824:100-112` | control / verification surface | The only DB-level write guard on the row; column- and status-blind. | ADR-030 D4 |
| Post-hoc snapshot unit fix | `20251231160008:51-60` | legacy / obsolete | One-time mutation of pinned snapshots; no ongoing role. | RCA timeline |
| Tests §7 | see §7 | control / verification surface | Pin behaviour; one is stale (`policy_version v1`). | RCA §7.2 |

---

## Stop-condition / hard-gate sightings (FIB §18, §8.3)

Reported, not acted upon; the coordinator decides whether any is an actual authority boundary.

1. **"Two genuinely different meanings currently sharing one label"** — `duration_seconds`: pause-excluded (`rpc_close_rating_slip` `20260307114918:96-103`), pause-included (`rpc_move_player` `20260329173121:522`), and `rating_slip_pause`-table-based (`rpc_get_rating_slip_duration` `20260403202628:566-570`, modal BFF `20260424024019:111-121`) — three derivations, one column/name feeding the same theo formula. Likewise `final_average_bet` (uncoalesced at close `:135`, coalesced at move `:596`) and `policy_version` (three literals for one logical event).
2. **"Cannot distinguish governed intent from implementation accident"** — (a) `rounding_policy` pinned only on the start path: migration `20260318131945:13` says "rpc_start_rating_slip: snapshot rounding_policy" and lists no other constructor — deliberate scope or omission is not decidable from the repo; (b) `ActiveSlipsPanel` close without accrual (§5.1); (c) `computed_theo_cents = 0` sentinel meaning "unknown" vs "zero" (already flagged by H-2 F2). Governed-intent agent may resolve (a)/(c) from ADRs.
3. **Possible "consumer whose correctness depends on contradictory meanings"** — any consumer of `computed_theo_cents` alongside ledger `metadata.calc.theo` (measurement views, discrepancy queries) sees cents-truncated vs full-numeric, pause-blind vs pause-aware values for the same slip. Sighting only; the downstream agent owns confirmation.

No FIB §8.3 hard-gate artifact was touched (no ADR, graph, or Lane 2 write).

---

## Observations and questions for Phase 2 (questions only)

1. Is `computed_theo_cents` intended as a *measurement fact* (FIB §4.5) consumable by Loyalty, or as an analytics projection? Every accrual path today ignores it; every materialization path except primary close writes `0` or a pause-blind value.
2. What meaning must become stable at `closed`? Today: `status`, `end_time` always; `duration_seconds`/`final_*` only on two of four close paths; `average_bet` always but `final_average_bet` inconsistently.
3. Which of the three snapshot constructors expresses governed intent for `policy_version` / `rounding_policy`? Is `rounding_policy` a snapshot-pinned policy input (ADR-019 D2 wording) or accrual-owned?
4. Is the never-populated `avg_bet` snapshot key a pending requirement, an abandoned one, or a mislabel (L-07 remediation option "stop labeling it a snapshot")?
5. Are the accrual-less close paths (`ActiveSlipsPanel`, stale rollover, forced exclusion, third-party API clients) intended to produce *no* loyalty entitlement, or are they gaps? Who, if anyone, owns "closed-but-unaccrued" detection?
6. Should pause time be excluded from theo on the move path as it is on the close path, and which `duration` derivation is the governed one for a `paused` slip that is moved?
7. Does any governance artifact require `rating_slip` post-close immutability to be *enforced* (trigger/column grant/status-predicate RLS), or is prose acceptable at the current containment level?
8. Is `rating_slip_pause` still a governed table (SRM `:114` lists it under Telemetry) given no current RPC writes it and two live readers depend on it?
9. What is `rating_slip.game_settings` (client-supplied at start) for, and who consumes it?
10. Should the stale test assertion `policy_version === 'loyalty_points_v1'` (`policy-snapshot.integration.test.ts:111`) be treated as evidence that the integration suite has not run against local Supabase since 2026-03-18?
11. Which of the ≥5 theo formula sites are in scope for the accrual-core agent's "every current theo computation surface" list — specifically the modal BFF inline copy (`20260424024019:187-199`) and `evaluate_session_reward_suggestion`?

---

## Not covered

- `docs/issues/loyalty-split-brain/LOYALTY-ACCRUAL-AUTHORITY-AUDIT.md` is not present in this worktree; its claims were re-verified only where restated in `E3-BASELINE-FREEZE.md:68-69` and the brief.
- `loyalty_outbox` / event emission on slip close (`20251109214028`) — not inspected beyond confirming it does not invoke accrual from the close RPC; downstream/accrual-core scope.
- Ledger idempotency index, `deny_update`/`deny_delete` RLS, `gaming_day` on ledger rows (diagnosis L-10) — accrual-core scope.
- Consumers of `rating_slip.game_settings` and of the measurement views — downstream scope.
- GitNexus `trace()` / process participation: every `context()` call returned `processes: []`; no execution-flow evidence was available for this surface, so all ordering claims (close before accrue, etc.) rest on worktree source reads of the hooks.
