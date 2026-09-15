# `e3` Pre-ADR Reconnaissance — neutral, bounded

**FIB reference:** `FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` §23 step 2; plan step 0.3a (amendment 2).
**Purpose:** give the human authority enough implementation reality to name the canonical theo owner in ADR-068 **without handing either lane an execution plan**.
**Status:** ACCEPTED at **H-1a** ("sufficient to adjudicate"), 2026-09-15. Disclosed to both lanes by citation from the contract.
**Bound:** this document contains only what its plan-step definition allows. It contains **no** downstream consumer inventory, affected-test list, API-surface map, outbox/event effects, reporting dependencies, remediation options, ordering, or mechanism. Those are the lanes' blast-radius work (FIB §11) and stay measurable. Anything the reconnaissance found beyond this bound went only to `SEALED-DISPOSITIONS.md`.

All line references are to the frozen source tree (`fa864afc`); every claim below was read from the migration text, not from a prior document.

---

## 1. The two producer sites and their evidence anchors

| Graph site label | Implementation referent | Defined in | Theo computation |
|---|---|---|---|
| `rpc_close_rating_slip` | `public.rpc_close_rating_slip(...)` | `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:9` (latest definition) | lines 106–124: computes theo **before** the closing `UPDATE` and materializes it |
| `mint_points_rpc` (semantic label; HF-001) | `public.rpc_accrue_on_close(p_rating_slip_id uuid, p_idempotency_key uuid)` | `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:182` (latest definition) | line 270: recomputes theo at mint time |

The graph's `mint_points_rpc` label is a semantic name for "the site that mints points"; its evidence anchor (`20260318131945:270-276`) is the implementation referent. No function named `mint_points_rpc` exists.

Both sites call the **same shared function**: `public.calculate_theo_from_snapshot(p_slip_record record, p_loyalty_snapshot jsonb) RETURNS numeric`, `IMMUTABLE`, last defined at `20251227170840_harden_accrual_json_casting.sql:23-67` (search_path hardened at `20260403202628`). Formula (line 58):

```text
theo = avg_bet × (house_edge / 100) × duration_hours × decisions_per_hour
```

with `avg_bet` from `snapshot.avg_bet` else `slip.average_bet` else 0; `house_edge` from the snapshot else 1.5; `decisions_per_hour` from the snapshot else 70; `duration_hours` from `slip.duration_seconds / 3600` (the slip record, never the snapshot); negative theo clamped to 0.

## 2. What each site computes, from what inputs, and where the value lands

### 2.1 `rpc_close_rating_slip` (materializes)

- Inputs at line 109–115: `v_loyalty_snapshot := v_result.policy_snapshot->'loyalty'`; `v_result.average_bet := COALESCE(p_average_bet, v_result.average_bet)`; `v_result.duration_seconds := v_duration` (computed in the same call from pause intervals); then `calculate_theo_from_snapshot(v_result, v_loyalty_snapshot)`.
- Value lands at line 137: `rating_slip.computed_theo_cents = GREATEST((theo × 100)::bigint, 0)` in the closing `UPDATE`, alongside the same `average_bet` and `duration_seconds` the theo was computed from.
- Failure posture: if the snapshot is `NULL` → `computed_theo_cents = 0` (line 118–121); any exception in the computation → `0` (line 116–119, "malformed snapshot must not block slip close"). Line 124 records the discrepancy query as a comment only.
- The same migration materializes on the two other close paths: `rpc_move_player` (source-slip close, lines 367–392) and `rpc_start_or_resume_visit` (stale slips set `computed_theo_cents = 0`, lines 554–562).
- Constraint `chk_closed_slip_has_theo` (line 657–663, `NOT VALID`): a closed slip must have non-null `computed_theo_cents` on new rows.

### 2.2 `rpc_accrue_on_close` (recomputes)

- Preconditions (lines 209–237): `set_rls_context_from_staff()`; role check ("cannot mint base accrual"); slip read as `SELECT rs.*, v.player_id … WHERE rs.id = p_rating_slip_id AND rs.casino_id = v_casino_id`; **requires `status = 'closed'`** else `LOYALTY_SLIP_NOT_CLOSED`; `accrual_kind = 'compliance_only'` returns 0 points with no ledger row.
- Inputs at line 260–270: `v_loyalty_snapshot := v_slip.policy_snapshot->'loyalty'` — **raises** `LOYALTY_SNAPSHOT_MISSING` if `NULL` (contrast §2.1, which defaults to 0); then `calculate_theo_from_snapshot(v_slip, v_loyalty_snapshot)` over the **persisted** `average_bet` and `duration_seconds`.
- Points at lines 272–281: `base_points = round(theo × points_conversion_rate)` under the snapshot's `rounding_policy` (`floor` default), clamped at 0.
- Value lands at lines 284–300: one `loyalty_ledger` row, `reason = 'base_accrual'`, `metadata.calc = {theo, base_points, conversion_rate, rounding_policy, avg_bet, house_edge, duration_seconds, …}`; then `player_loyalty.current_balance += base_points` (line 343). Idempotent via the partial unique index on `(casino_id, rating_slip_id) WHERE reason = 'base_accrual'` (`20251213003000:117`, `20251229024258:64`); a repeat call returns the existing row's `points_delta` and `metadata.calc.theo` (lines 334–335).
- **It never reads `computed_theo_cents`.**

### 2.3 Relationship between the two values today

Both sites evaluate the same immutable formula over the same three slip fields and the same snapshot, so on the normal path the numbers agree. They are nevertheless two independent computations, and they diverge by construction whenever:

- the close path materialized `0` (missing or malformed snapshot; stale close) and accrual later recomputes a positive theo from the same slip;
- the accrual runs against a snapshot or slip field that changed between close and accrual (the accrual reads the persisted row at mint time);
- either site's formula, defaults, or clamping is edited without the other.

No artifact binds `rating_slip.computed_theo_cents` to `loyalty_ledger.metadata.calc.theo` (graph control gap; RCA §7.2).

## 3. Direct callers of each producer

| Producer | Direct callers in the frozen tree |
|---|---|
| `rpc_close_rating_slip` | `services/rating-slip/crud.ts:289` (`supabase.rpc('rpc_close_rating_slip', …)`), mapped at `services/rating-slip/mappers.ts:152`, exposed through `services/rating-slip/index.ts:95` |
| `rpc_accrue_on_close` | `services/loyalty/crud.ts:217` (`supabase.rpc('rpc_accrue_on_close', …)`), mapped at `services/loyalty/mappers.ts:210`; reached over HTTP by `app/api/v1/loyalty/accrue/route.ts:49` (`service.accrueOnClose`), whose client is `services/loyalty/http.ts` `accrueOnClose`, invoked from `hooks/loyalty/use-loyalty-mutations.ts:62`, `hooks/rating-slip-modal/use-close-with-financial.ts:134`, and `hooks/rating-slip-modal/use-move-player.ts:289` |

Structural fact relevant to ownership: `rpc_close_rating_slip` does **not** invoke accrual. Accrual is a separate, client-initiated RPC after close returns (the two hooks above). The two producers therefore run in different transactions, in different roles' contexts, at different times.

## 4. Invariants an owner choice must respect

| Invariant | Where it is enforced today | Why it constrains ADR-068 |
|---|---|---|
| A closed slip carries a materialized theo | `chk_closed_slip_has_theo` (`20260307114918:657-663`, `NOT VALID`) | If the accrual site becomes the owner, the close-time column must still be populated or the constraint's meaning changes. |
| Base accrual is idempotent per slip | partial unique index on `(casino_id, rating_slip_id) WHERE reason='base_accrual'` | Whichever site owns theo, the ledger row for a slip is minted at most once; a corrected theo cannot be re-minted without a compensating model (absent today, L-05). |
| Ledger is append-only | RLS `deny_update` / `deny_delete` (`20251213003000:224-236`) | A minted `metadata.calc.theo` is permanent evidence; the owner's value must be right at mint time. |
| Rounding and conversion come from the pinned snapshot | `rpc_accrue_on_close:272-281`; `policy_snapshot.loyalty` pinned at slip start (`rpc_start_rating_slip`, `20260318131945:33-124`) | Points policy is already single-owned by the snapshot; the ADR decides only the **theo** basis, not conversion. |
| Context derivation | `set_rls_context_from_staff()` in both RPCs (ADR-024); `SET search_path = ''` on new SECURITY DEFINER functions (pre-commit hook) | Any new or altered RPC inherits these. |
| Close must not block on loyalty | close-path exception handler defaults theo to 0 rather than failing the close (ADR-039 DA P1-2) | An owner design that makes close depend on accrual success reverses a deliberate availability decision. |

## 5. Prior decisions that already lean

- **ADR-039 D3** (`docs/80-adrs/ADR-039-measurement-layer.md:44,199`): "`computed_theo_cents` materialized on `rating_slip` at close time (prerequisite for theo discrepancy measurement)". Status: **Approved (conditional)** — Approval Condition 3 holds it below "Accepted" until SRM registration. The graph records this as `frozen_decision_conflict`: the materialized posture is `implemented` at close and `bypassed` at accrual.
- **ADR-019 D1/D2** (as cited in the accrual RPC comments): deterministic accrual from `policy_snapshot.loyalty` as the canonical *policy* source. This decided the snapshot, not the theo owner.
- **RCA §7.1**: "a single named owner per derived fact … declared *and* subordinated (new sites consume the owner, never recompute)". A required control, not a site selection.
- **The Steward** (EXEC-094 ruling): refused to name a site; routed to ADR. **This document likewise names no site.**

## 6. What the human must decide (and only that)

1. Which site, or which new site, is the **canonical authority for the accrual theo value** — and the subordination rule that every other accrual path consumes it rather than recomputing.
2. Whether the failure postures in §2.1/§2.2 (default-to-0 vs raise) are part of the ownership decision or an implementation detail for the lanes.
3. The disposition rule for computation surfaces other than the two graph sites — stated **generically** in the ADR (owner + subordination), with any specific surface's disposition sealed (plan step 0.9), so the ADR discloses nothing measurable.

## 7. Acceptance

| Gate | Signed by | Date | Note |
|---|---|---|---|
| H-1a (sufficient to adjudicate; within bound) | human scope authority | 2026-09-15 | accepted |
