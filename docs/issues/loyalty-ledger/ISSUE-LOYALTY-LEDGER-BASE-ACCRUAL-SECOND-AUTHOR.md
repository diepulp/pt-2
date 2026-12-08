# ISSUE: `base_accrual` ledger rows can be authored outside the accrual function

**Severity:** unrated. Provisionally MEDIUM: insider-only (same-casino staff roles), integrity of loyalty points. **Found by static reading of the live catalog; not executed.**
**Discovered:** 2026-09-18, Loyalty Accrual Architecture Discovery arc, Phase 6 gate H-1 review
**Status:** OPEN. Registered as a target-to-current gap that **blocks PRD entry** for the loyalty accrual canonization PRD (H-1 ruling).
**Affects:** LoyaltyService (`loyalty_ledger`, `player_loyalty`), `rpc_accrue_on_close`

This note describes the problem only. It proposes no fix: per the H-1 ruling, the successor PRD chooses the enforcement mechanism, and H-4.10 decides the mid-session RPC's fate.

## Invariant being violated

H-1 (`docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`): `accrued_points` is the `loyalty_ledger` `base_accrual` fact produced from settled play and authored **solely** through LoyaltyService's canonical accrual boundary. The only intended author today is `rpc_accrue_on_close`.

## Symptom (static)

Two other paths can insert a `base_accrual` row:

1. **`rpc_issue_mid_session_reward`**
   - It takes `p_reason loyalty_reason` with no restriction on its value, and inserts `COALESCE(p_reason, 'manual_reward')` with caller-supplied positive points, against any `open`/`paused` slip.
   - `authenticated` has EXECUTE on it.
   - Anchors: `supabase/migrations/20260304172335_prd043_d1_remove_p_casino_id.sql:738`, `:767-777`, `:808`, `:826`.
2. **Direct table insert.** The `loyalty_ledger_insert` RLS policy (`supabase/migrations/20260129193824_auth_hardening_write_rls_tightening.sql:131-132`) permits INSERT for `pit_boss`/`cashier`/`admin` sessions in their own casino. It does not constrain `reason` or `points_delta`, and `authenticated` holds INSERT on the table.

## Consequences (static)

- **Pre-emption.** The unique index `(casino_id, rating_slip_id) WHERE reason = 'base_accrual'` (live `ux_loyalty_ledger_base_accrual`, plus its duplicate) makes the later close-time accrual an idempotent no-op. The slip keeps the caller's points instead of the policy-computed ones.
- **Conservation break (path 2 only).** A direct insert does not update `player_loyalty.current_balance`, so the ledger sum and the balance projection diverge.
- **Misattribution.** Path 2 lets the caller choose the row's actor and metadata. The ledger then carries an accrual that no settlement produced.

## Why it is not trivially fixable

Five of the six ledger-inserting RPCs, including `rpc_accrue_on_close`, are `SECURITY INVOKER` and insert through the same `loyalty_ledger_insert` policy. The exception is `rpc_redeem_loyalty_locally` (`SECURITY DEFINER`). *(Erratum 2026-09-18: first written as "six of the seven", conflating the seven balance writers with the six ledger inserters.)* Tightening the policy alone would break the legitimate writers. The fix is entangled with H-3 (internal, non-client-callable accrual function), H-4.9 (correction writers) and H-4.10 (mid-session reward fate).

## Exposure notes

- No application code inserts into `loyalty_ledger` directly; the TS references are reads only.
- The TS `MidSessionRewardReason` type (`services/loyalty/dtos.ts:316-319`) allows `'mid_session' | 'session_end' | 'manual_adjustment'`. None of these is a `loyalty_reason` enum value, so the in-app mid-session path is out of step with the database.
- Production grants and data were not observed. The local DB holds every worktree migration.

## Verification (not yet done)

A rolled-back probe on a local database should confirm both paths before this is rated: set a staff context, insert `base_accrual`, close the slip, observe that the accrual no-ops, then roll back.

## References

- H-1 ruling and review: `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`, `docs/00-vision/loyalty-canonization/90-status/H-1-ratification-review.md` (C-2, N-1)
- Migration boundary gap item: `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md`
