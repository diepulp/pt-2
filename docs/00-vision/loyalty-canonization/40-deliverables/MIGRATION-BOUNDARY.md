---
arc: loyalty-accrual-architecture-discovery
phase: 5
date: 2026-09-18
status: working-evidence (FIB §8.1) — Class C, provisional until Phase 6
serves: ../00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md (TLA) §12 · FIB §15.2
---

# Migration Boundary — current reality → target (Candidate A)

This page lists **what** must change and what must not. It does not say how, it does not set an order, and it is not an EXEC or a migration spec (FIB §15.2, §17). **[H-n]** marks an item that is blocked on that TLA §13 decision. [H-2] items are confirmed: the human ratified A on 2026-09-18.

## Must change

1. **Settlement discipline.** All four settle paths (close, move, stale rollover, forced exclusion) pass through the one settlement routine. It freezes the bet of record and the active duration **where the settling path supplies them**, records a settlement state (insufficient inputs → `abandoned` if upstream-forced, `not_computable` if operator-settled [H-4.4]), and writes settled theo once when `settled`, for every rating-slip record regardless of `accrual_kind` (rated or ADR-014 unrated). [H-2 ruled; which bet, pause rule, abandoned play: H-4.4, .6, .7] (CD-09, CD-26, CD-27)
2. **Sentinel `0` withdrawn.** `not_computable` and `abandoned` become states, not values. (CD-08, C-6)
3. **One pin constructor** on every open path (start, move, rollover), with one `policy_version` that is bumped on any change to the body, a default, or rounding. [defaults: H-4.2] (CD-17, CD-33)
4. **One live formula body per version.** The inline modal body and the backfill body (going forward) leave; `lib/theo.ts` leaves production reads; golden vectors per version bind what remains. (CD-01…05, CD-11)
5. **Accrual stops evaluating theo.** It consumes settled theo and settlement state and applies the pinned conversion, rounding and multiplier once. It never evaluates theo, from raw inputs or from the frozen record, on any path including repair. [H-2 ruled; H-5a; rounding and multiplier: H-4.1, .5] (CD-01 T5, CD-13, CD-14)
6. **The accrual obligation moves server-side into LA** [H-3 ruled]: it is invoked synchronously from the one settlement routine before commit, on all 4 settle paths, including the `ActiveSlipsPanel` close and the server close route. The browser hooks, `useAccrueOnClose` and the client-callable `rpc_accrue_on_close` are retired. The owed set becomes an invariant assertion (no queue, no scheduler). (CD-41)
7. **Totality.** Deterministic accrual preconditions are resolved at settlement. LA provisions a missing balance row instead of raising. (CD-19, CD-37)
8. **One accrual fact per record with one envelope.** The metadata theo stops acting as an authority, and the duplicate unique index goes. The actor is `app.actor_id` of the enclosing command, with `settle_path` in the metadata. **Retain** the existing ledger-plus-projection idempotency (a replay skips the balance update). The disposition is derived, not stored. [H-3] (CD-06, CD-36, CD-40)
9. **Balance projection.** One lock discipline on the projection row and one conserving control; the reconcile RPC and the reconciliation MV go. (CD-18…20)
10. **In-flight estimate.** One projection over the one body. The modal, suggestion and Player 360 surfaces are re-pointed to it; suggested points use the same conversion. (CD-02, CD-03, CD-25)
11. **Consumers read published facts only:**
    - analytics keeps reading settled theo, now with the state;
    - the MEAS-001 comparand and `legacy_theo_cents` are retired;
    - the `loyalty.theo` label, the "(cents)" label and the `estimated`-as-posture defects are fixed;
    - raw balance-row readers and client balance arithmetic go (CD-22, CD-24);
    - settled theo keeps its `estimated` envelope; completeness comes from settlement state plus the H-4.6 gap posture; `not_computable` and `abandoned` never render `complete` [H-6].
    (CD-07, CD-12, CD-52, CD-54)
12. **Governance records.** These follow ratification; this arc writes none of them (FIB §17):
    - SRL-RS-001 + SRL-LOY-001, authored after H-4 and H-5 [H-1 ruled];
    - SRM: clarify `:455`; correct the `:1114` writer list and the `:462` column name; register the mint and ledger writers; add loyalty lint rules [H-1];
    - ADR-019 D2 and Path 1 amendments [H-5a];
    - ADR-039 D1 §5 re-read or amendment [H-5b];
    - an ADR-019 D1 rounding text change, if H-4.1 requires one;
    - the ADR-058 transport classification in the successor PRD: PM settlement, accrual = Authoring; balance = same-transaction projection; no outbox [H-6];
    - SRM command ownership: settlement guarantees invocation of the Loyalty boundary; Loyalty owns the accrual obligation [H-3].
13. **Pre-target records** take the chosen posture for value and for obligation. [H-4.8, H-4.11] Without these decisions, no historical row may be recomputed or retro-minted.
14. **Correction path.** An `adjustment` / `reversal` path exists; no settled record, pin or minted row is ever edited. [H-4.9] (CD-39)
15. **Dead surfaces** CD-43…CD-53 are removed unless TLA §7 names a reader. [mid-session reward: H-4.10]
16. **Sole author of `base_accrual`** [H-1; blocks PRD entry]: once-per-record uniqueness plus sole-author enforcement; the PRD picks the mechanism. Live second-author paths: `rpc_issue_mid_session_reward` (caller-chosen reason; fate H-4.10) and the `loyalty_ledger_insert` RLS policy (direct inserts; 5 of the 6 ledger inserters are INVOKER on it). `docs/issues/loyalty-ledger/ISSUE-LOYALTY-LEDGER-BASE-ACCRUAL-SECOND-AUTHOR.md`

## Must not change

- The ledger stays append-only and immutable; the canonical `loyalty_reason` write set (ADR-019 P1) and ADR-029 D5 `points_earned` stay as they are.
- Eligibility: ADR-014 (identified ∧ gaming ∧ rated) and the pinned `accrual_kind`, applied by LA only [H-2]. There is no re-accrual on later ghost association.
- Liability valuation (governed by ADR-039 Artifact 4 + Wave-1 §6.2/§6.3, not ADR-052/053), financial fact classes, the financial outbox and relay, and ADR-052/053/054 boundaries [H-6]. The liability composite fix is a consumer fix only.
- Rewards, redemption catalogue, instruments and printing (ADR-033, ADR-062…064); the ADR-044 entitlement boundary. Comp/entitlement `face_value_cents` authoring does not change under the unified lock discipline [H-6].
- The theo formula algebra (ADR-019 D1), and the financial authority class `estimated` on rating-slip theo.
- No new event bus, no loyalty outbox for accrual, no second ledger, no reconciliation machinery, and no promotion of the cache to authority [H-6b].
- **Lifecycle containment [H-4.4, standing]:**
  - no change to VisitService or PlayerService rules on when or why a slip terminates, stale-rollover triggering, visit/slip status transitions, exclusion enforcement, or upstream `end_time` semantics;
  - cross-context interaction is only the H-3 seam (invoke settlement with the data and `settle_path` already available);
  - anything needing more upstream state is an out-of-arc finding.
- No graph mutation and no Lane 2 grant from this arc. The S-01 graph-label correction is a successor act (FIB §17).
