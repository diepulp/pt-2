---
id: RFC-LOYALTY-ACCRUAL-THEO-OWNER
title: "Design Brief: Settled Theo Owner — Candidate A vs B (Phase 6 gate H-2)"
owner: coordinator (Loyalty Accrual Architecture Discovery arc)
status: Accepted — H-2 ruled 2026-09-18 (RATIFIED WITH CLARIFICATIONS; see docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
date: 2026-09-18
affects:
  - RatingSlipService (settlement; computed_theo_cents)
  - LoyaltyService (accrual; rpc_accrue_on_close recompute)
  - Dashboard pit analytics, MeasurementService (settled-theo readers)
  - ADR-019 (Path 1, D2), ADR-039 (D1 §5, D3)
gate: H-2 of docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13
constrained_by: H-6 and H-3 rulings (docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
---

# Design Brief / RFC: Who Owns Settled Theo (A vs B)

> Purpose: a short decision RFC for H-2. It decides nothing; §7 lists the rulings.
> Both candidates share one meaning of settled theo (CR-01 §4 PASS; HG-1 and HG-2 closed). H-2 is an **ownership** choice, not a meaning choice.

## 1) Context

- **A:** play measurement (PM) evaluates settled theo once, at settlement, and publishes the value. Loyalty accrual (LA) consumes the value and never evaluates theo.
- **B:** PM publishes only the frozen record. LA evaluates settled theo as a step of accrual, and publishes a theo projection for analytics.
- Phase 4 left A standing and B **failed as written** (S-11: Loyalty would measure non-loyalty play).

**What the two rulings changed:**
- **H-3** runs accrual synchronously *inside* the settlement transaction. B's evaluation moment and A's are now the same transaction, so B gains nothing in timing or determinism. It still needs version retention for its read-time analytics projection.
- **H-6** ruled that settled theo is an `estimated`-envelope measurement under the governed label `rating_slip.theo` (Wave-1 `:93`). A keeps that label. B needs a new Loyalty-owned label for the same meaning.

## 2) New evidence: the live producer/consumer set (plpgsql_check + body search, Class B)

Method: `plpgsql_show_dependency_tb` over every `public` plpgsql function in a rolled-back transaction (S3 handoff §3a), plus a body search for `computed_theo_cents`, `house_edge` and `decisions_per_hour` (LH-12: the dependency graph cannot see copy-paste). The local DB has every worktree migration applied, plus 19 print-connector migrations dated 2026-07-07 that are disjoint from theo and accrual.

| Role | Function / surface | Anchor |
|---|---|---|
| **Settle-time evaluation** (calls `calculate_theo_from_snapshot`, writes the column) | `rpc_close_rating_slip` | `supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:106-121` |
| | `rpc_move_player` (source slip) | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:573-586` |
| **Settle-time literal `0`** (writes the column, no evaluation) | stale rollover in `rpc_start_or_resume_visit` | `supabase/migrations/20260310004409_player_exclusion_enforcement.sql:159-167` |
| | forced close in `rpc_create_player_exclusion` | `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:751-762` |
| **Accrual-time re-evaluation** (calls the body; never reads the column) | `rpc_accrue_on_close` | CD-01 T5 |
| **In-flight** | `evaluate_session_reward_suggestion` (calls the body); `rpc_get_rating_slip_modal_data` (inline `house_edge`/`decisions_per_hour`, **visible only to body search**) | CD-02, CD-03 |
| **Settled-theo readers** | pit analytics: every `status='closed'` slip, **no `accrual_kind` filter** | `hooks/dashboard/use-table-slip-analytics.ts:122-129` |
| | MEAS-001 comparand; view `measurement_audit_event_correlation_v` | `services/measurement/queries.ts:34`, `:85` |

**Findings:**

1. **No SQL function reads `computed_theo_cents`.** The one accrual consumer that should read it, `rpc_accrue_on_close`, re-evaluates instead. All live readers are measurement or analytics, not Loyalty.
2. **PM already produces settled theo for non-loyalty play.**
   - The pin is built unconditionally, including for `compliance_only` slips (`supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:99`, `:132-168`).
   - Close evaluates whenever the pin is present, regardless of `accrual_kind` (`supabase/migrations/20260307114918_adr039_close_slip_materialize_theo.sql:110`).
   - Analytics consumes the result.

   S-11 is therefore a *takeover* for B, not a hypothetical: B would move to Loyalty a production PM already performs for play Loyalty never accrues.
3. **The pin's game parameters serve non-loyalty play.** `house_edge` and `decisions_per_hour` sit under `policy_snapshot.loyalty` (ADR-019 D2). They are also the only theo inputs on compliance-only slips. This is Class B support for A's D2 amendment (H-5), independent of the weakened preference reason 2.

## 3) Proposed Direction

**Ratify A.** PM owns settled theo. It is evaluated once, inside the unified settlement routine (H-3), and published as `rating_slip.theo` under the `estimated` envelope (H-6). LA consumes the value, applies loyalty terms once, and never evaluates theo.

| Measure (settled path) | Today | A | B |
|---|---|---|---|
| Settled evaluation sites | 3 (close, move, accrual re-eval) | **1** (settlement routine) | 2 (accrual + analytics projection) |
| Settled-theo producers for compliance-only play | PM | **PM** (unchanged) | LA (S-11) or PM + LA (two producers) |
| Governed label | `rating_slip.theo` | **same** | new Loyalty label |
| Version retention (every body kept evaluable) | not needed | **not needed** | required |
| ADR text change | — | ADR-019 Path 1 + D2; ADR-039 D1 §5 re-read or amend (H-5) | none |
| Readers re-pointed | — | **none** (analytics, MEAS-001 already read PM) | analytics + measurement → LA projection |

## 4) Consequences of A

- **LA consumption contract.** LA's internal accrual function reads settled theo (F2) and settlement state (F3) from the record. It does not see raw inputs or call the body. The `rpc_accrue_on_close` re-evaluation disappears. H-3 already retires the client entry; A removes the recompute from the internal successor as well.
- **Rollover and exclusion.** Their literal `0` is replaced by settlement state (TARGET control 3). Whether that state is `abandoned` with no theo is H-4.4, not H-2.
- **H-5 becomes mandatory.** A is inconsistent with ADR-019 Path 1 as written (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`) and with D2's filing of game parameters as loyalty minting inputs (`:47-57`). A ratification of A without H-5 leaves Accepted ADR text contradicting the target.
- **H-1 owner set follows.** Settled theo and the in-flight estimate go to PM. Points go to LD via LA. Balance goes to LD, with PR as its projection.

## 5) Cross-Cutting Concerns

- **Performance:** nothing new. The body is already evaluated at close today; A removes the second evaluation at accrual.
- **Reporting:** no reader moves under A. Under B, analytics and MEAS-001 would both be re-pointed.
- **Security:** none. A introduces no new entry point; B needs LA to publish a read surface over records it does not accrue.

## 6) Alternatives Considered

- **B as written** (LA derives; LA publishes the analytics projection). Rejected: S-11 (§2 finding 2), 2 settled sites, version retention, new label contradicting H-6's anchor. Its one gain, keeping ADR-019 literal, costs the arc's central rule: one producer per meaning.
- **B′** (LA derives for accrual; PM keeps producing theo for analytics). Rejected: two producers of one meaning. That is the split-brain the arc exists to remove (FIB §11 Q1).
- **Defer H-2 until H-5.** Rejected: H-5 is only needed *because of* A. Deciding H-5 first would decide H-2 implicitly.

## 7) Decisions Required

All four were resolved by the human on 2026-09-18. The frozen text is in `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`.

1. ~~Owner~~ → **A**. B is rejected.
2. ~~ADR consequence~~ → Accepted as "H-5 must **reconcile** ADR-019 Path 1 and D2"; only the form remains open.
3. ~~Consumption contract~~ → LA never evaluates theo, **whether from raw play inputs or from the frozen settled record** (amendment A2). Measurement corrections are PM-owned; whether they exist, and their form, is H-4.9.
4. ~~Compliance-only theo~~ → **Corrected.** This RFC's "PM produces settled theo for all rated play" over-claimed. The ruling says PM *attempts to establish* settled theo, per settlement-state rules, **for every rating-slip record, rated or ADR-014 unrated** (amendment A1: under ADR-014, "rated play" excludes compliance-only slips). LA alone applies eligibility.

## 8) Open Questions (carried, not H-2)

- Where the single live body lives (SQL vs the ADR-019 D3 TS preview under golden vectors). This is H-5 or successor-PRD scope.
- Whether `measurement_audit_event_correlation_v` and MEAS-001 survive once `legacy_theo_cents` is retired (TARGET §8). They are consumers, and their fate is not an ownership question.
- plpgsql_check shows *use*, not read vs write (LH-12). The read/write split in §2 comes from the body search and should be re-confirmed at PRD entry.

## Links

- Terminal: `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` (§2 rejected alternative, §13 H-2)
- Candidates: `docs/00-vision/loyalty-canonization/40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md` (§3, §4, §5)
- Rulings: `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md` (H-6, H-3)
- Prior RFCs: `docs/02-design/RFC-LOYALTY-ACCRUAL-FACT-CLASS.md`, `docs/02-design/RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER.md`
