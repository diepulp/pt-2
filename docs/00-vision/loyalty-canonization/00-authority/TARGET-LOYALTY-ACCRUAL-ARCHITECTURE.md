---
arc: loyalty-accrual-architecture-discovery
phase: 5
date: 2026-09-18
status: PROPOSED — awaiting Phase 6 ratification (FIB §8.4)
inputs: 40-deliverables/RESPONSIBILITY-MODEL-AND-CANDIDATES.md (RMC, phase-4 revision) · LEAD-ARCHITECT-REVISION-NOTE.md · ADVERSARIAL-ARCHITECTURE-REVIEW.md · SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md · 30-references/* (cited by CD-nn, DI-nn, C-n, map §) · LEDGER CR-01
---

# Target Loyalty Accrual Architecture

**Status: PROPOSED — Phase 6 on INTEGRITY HOLD (2026-09-18; `90-status/fail-hold-disposition-phase-6.md`)** | (human fills) RATIFIED / RETURNED / REJECTED · date · name
**CR-01 §4 (reworded) check: PASS.** Every material term has one meaning everywhere in this target (§2). Ownership choices are routed to §13, not treated as stops. The one near miss, values from before the target shown under the "settled theo" label, is cured in §2 by a separate name.

## 0. One-page summary

1. Loyalty accrual needs five responsibilities: **play measurement (PM)**, **Loyalty accrual (LA)**, **ledger (LD)**, **propagation (PR)** and **consumers (CN)**. Each owns a different meaning.
2. PM ends every rated play record with one **settlement**. In one step it freezes the bet of record and the active-play duration, records a **settlement state**, and evaluates **settled theo** once. The formula is ADR-019 D1 under the **policy version pinned at open**.
3. LA never evaluates theo. It applies its loyalty terms (conversion, rounding, multiplier, eligibility) **once**, to settled theo, and produces **one accrual fact** per settled, eligible record.
4. LD holds that fact: append-only, one row per record, one provenance envelope. It is the only authority for points and balance.
5. PR maintains the **balance projection** in the same transaction as each ledger write, under one conserving invariant. There is **no event** and no outbox.
6. Consumers render published facts and never recompute. Open-play surfaces read one **in-flight theo estimate** computed by the same formula body.
7. The obligation "every settled, eligible record reaches exactly one accrual outcome" moves out of the browser to LA, on the server. The trigger mechanism is a Phase 6 decision (H-3).
8. **Simpler than today (§14):** theo goes from 4 bodies / 8 sites to 1 / 2; settled-theo owners from 0 to 1; theo at rest from 3 to 1; reconciliation surfaces from 3 to 0; balance locking disciplines from 3 to 1 plus conservation; settle paths that accrue from 2 of 4 (browser) to 4 of 4 (server).
9. This is the preferred candidate **A**. Candidate B (Loyalty derives theo from the frozen record) is rejected at the end of §2.

## 1. Participating bounded contexts and their responsibility (FIB §10)

| Responsibility | Responsible for | Current home (Class B, §8) |
|---|---|---|
| **PM** | The rated play record's lifecycle: pin at open; settlement (freeze inputs, state, settled theo); the in-flight estimate while play is open. It **stores** the pinned loyalty terms (incl. eligibility `accrual_kind`) but does not own them. | RatingSlipService |
| **LA** | Loyalty terms, accrued and suggested points, and the accrual obligation. Consumes settled theo; never sees raw inputs (FIB §10, §11 Q4). | LoyaltyService |
| **LD** | The durable accrual fact; sole authority for points and balance. | `loyalty_ledger` (LoyaltyService) |
| **PR** | The balance projection plus one conserving control. It is a projection, not a propagation event (CR-01 canon precedent). | `player_loyalty` |
| **CN** | Nothing. Consumers render. Liability consumes the balance projection only; valuation stays outside §4.4 (CR-01 fact class). | dashboards, Player 360, modal, reports |

## 2. Authoritative meaning owned by each (one authority per meaning)

| Meaning (vocabulary cure, S-03/S-07/S-12) | Definition | Authority |
|---|---|---|
| **settled theo** | ADR-019 D1 (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:38-45`), evaluated under the record's pinned `policy_version` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:57`) over its frozen inputs, as of settlement. It exists only when the state is `settled`. | PM |
| **in-flight theo estimate** | The same body and version, applied to live inputs of an open or paused record. Display only; never an accrual input (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:61-63`). | PM |
| **theo posture** ∈ {`settled`,`in_flight`} | A temporal qualifier. It is independent of the financial authority class: every rating-slip theo stays `estimated` (S-03), and `estimated` is never used as a posture. | vocabulary (SRL) |
| **settlement state** ∈ {`settled`,`not_computable`,`abandoned`} | The lifecycle state at the end of rated play. `0` means zero play and nothing else (retires the CD-08 sentinel). | PM |
| **historical theo** | The value on any record settled **before** the target, under the posture chosen at H-4 item 8. It is never called "settled theo" unless that posture re-establishes the definition above. | PM (value) / human (posture) |
| **loyalty terms** | Conversion rate, rounding policy, multiplier and eligibility, pinned at open. | LA |
| **accrued points** vs **suggested points** | Accrued: minted and durable, from settled theo. Suggested: an estimate from in-flight theo. | LD / LA |
| **balance** vs **balance projection** | The net of ledger deltas (authority) vs its maintained copy (the read and lock target). "Portfolio balance" is outside §4.4 (CD-23). | LD / PR |
| **play measurement** vs **measurement layer** | The FIB §10 responsibility vs ADR-039 reporting artifacts, which are "derived, not authoritative" (`docs/80-adrs/ADR-039-measurement-layer.md:61`). | vocabulary (SRL) |

**Rejected alternative, Candidate B** (LA derives settled theo from the frozen record, keeping ADR-019 literal; RMC §4). It fails as written (**S-11**): pit analytics reads theo on every closed slip, compliance-only included (`hooks/dashboard/use-table-slip-analytics.ts:122-129`), so LA would measure non-loyalty play (FIB §4.4, §18). Its only repair, a PM-owned projection, creates two producers of one meaning (§11 Q1). It also costs 2 settled sites instead of 1, plus retention of every versioned body. **Rejected by the human at H-2 (2026-09-18).**

## 3. Facts crossing context boundaries

| Fact | Direction | Fields (logical; unit) | Timing |
|---|---|---|---|
| **F1** settled play record | PM → LA | record id (the exactly-once key); player, visit, casino; bet of record (currency; which bet: H-4 item 7); active-play seconds (pause rule: item 6); the pin = `policy_version` + loyalty terms + game parameters (house edge %, decisions/hour); `settled_at` | Written at settlement; immutable afterwards |
| **F2** settled theo | PM → LA; PM → analytics | a value in one unit and precision (item 3); present **iff** F3 = `settled`; source label `rating_slip.theo` (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93`) | Same transaction as F1 and F3; immutable |
| **F3** settlement state | PM → LA; PM → analytics | `settled` / `not_computable` / `abandoned` | Same transaction |
| **F4** accrual fact | LD → CN, via LA DTOs | record ref; integer points delta (≥ 0; a zero is still a fact); reason `base_accrual`; envelope {record ref, `policy_version`, settled theo (a reference, not a second authority), rounding applied}; actor (H-3) | One per settled, eligible record, possibly after settlement |
| **F5** balance projection | PR → CN; PR → liability | integer points per player per casino | In the same transaction as each ledger write |

No consumer receives lower-level inputs in order to recompute (SRL Rule 4, `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:144-146`). The in-flight estimate is a projection, not a cross-context fact.

## 4. Canonical accrual flow

1. **Open:** one pin constructor, on every open path, writes one `policy_version` plus the terms. Any change to the D1 body, a default, or rounding **bumps the version**.
2. **Play:** the in-flight estimate (PM) and suggested points (LA over the estimate) are available for display only.
3. **Settlement** (one PM transaction, on all four settle paths): freeze the bet of record and the active duration, set the state, and if the state is `settled`, evaluate settled theo once. Every deterministic accrual precondition (pin present, inputs valid) is resolved **here**, into the state or into eligibility (totality).
4. **Obligation:** "settled ∧ eligible (ADR-014 visit rule + pinned `accrual_kind`) ∧ no accrual fact" means **owed** (not yet run). LA owns it on the server; the record id is the unit. The mechanism is set by H-3.
5. **Accrual** (one LA transaction): apply conversion, rounding and multiplier from the pin **once**; insert the accrual fact (unique per record, so a retry does nothing); update the projection under the conserving control. LA creates a missing balance row itself instead of raising (CD-19).
6. **Read:** consumers read F2–F5 as published.

## 5. The durable loyalty fact

- **What:** one ledger row per settled, eligible record, reason `base_accrual`, points ≥ 0 (D1). A zero-point outcome is still a row, so "owed" terminates; this matches the current insert (`supabase/migrations/20260318131945_snapshot_rounding_policy.sql:280-312`).
- **Immutable** on insert (append-only). **Keyed** by settled record id + `base_accrual`, one unique key, so a re-run is a no-op; the duplicate index goes (CD-36).
- **Envelope:** one shape (F4). It references settled theo and does not copy it as authority (CD-06, CD-40).
- **Corrections:** always `adjustment` / `reversal` ledger rows. Never an edit of a settled record, its pin, or a minted row. Which path, and whether a re-settlement fact is wanted, is H-4 item 9.

## 6. Propagation model

- **Balance:** the projection is updated inside the accrual (and every other ledger-writing) transaction, and the conserving control keeps it equal to the sum of ledger deltas. The lock target is the **projection row**. The two ratified idioms (ADR-019 P6 `FOR UPDATE`, `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:121-123`; ADR-044 D6 guarded UPDATE, `docs/80-adrs/ADR-044-cross-property-recognition-entitlement.md:162`) both serialise on that row. Choosing one is an implementation matter (matrix).
- **No event.** `loyalty_outbox` has no reader (CD-38) and is not extended to accrual. Canon does not require an outbox for a loyalty fact (CR-01).
- **Projections:** F5, the in-flight estimate, suggested points. **Presentation:** labels, `$` renderings, and the liability composite (a consumer defect outside §4.4, CD-34).

## 7. Downstream consumer expectations

| Consumer class | May consume | Must not |
|---|---|---|
| Table/pit analytics, shift reports | F2 + F3 on every closed record (settlement state separates abandoned from zero) | re-evaluate theo; treat `0` as unknown |
| Loyalty surfaces (Player 360, ledger/history, timeline) | F4 and F5 via LA DTOs; `points_earned` per ADR-029 D5 reasons | read raw balance rows (CD-24); compute a post-debit balance on the client (CD-22) |
| Open-slip surfaces (modal, suggestion) | the in-flight estimate + suggested points (posture `in_flight`) | run their own formula or defaults (CD-02, CD-03) |
| Redemption / entitlement | F5 as a guard, under the single discipline | author balance outside the ledger transaction |
| Liability (outside §4.4) | F5 only; F4 is not needed (CD-35) | pair a snapshot with a live rate (CD-34; consumer fix) |

## 8. Current implementations: retain / subordinate / expected to disappear

| Surface (Class B) | Disposition | Reason (FIB §11) |
|---|---|---|
| `calculate_theo_from_snapshot` | **retain**: the one live D1 body, per version | Q1, Q2 (CD-01) |
| `rating_slip.computed_theo_cents` | **retain** as the settled theo authority; `0` sentinel withdrawn | Q5: one value (CD-06, CD-08) |
| `rpc_close_rating_slip`, `rpc_move_player`, stale rollover, forced exclusion | **retain as paths**, under one settlement discipline + state | Q2: 4 behaviours → 1 (CD-09, CD-26, CD-27) |
| start / move / rollover snapshot builders | **subordinate** to one pin constructor | Q2 (CD-17, CD-33) |
| `rpc_accrue_on_close` recompute of theo | **disappears**; the mint consumes F2 | Q2 (CD-01 T5) |
| mint (conversion + rounding) and ledger insert | **retain** as LA's single points site | Q1 (CD-13 P1) |
| modal BFF inline formula, suggestion RPC, `lib/theo.ts` production use | **subordinate** to one estimate projection; the TS body survives only as a vector-bound test oracle (ADR-019 D3) | Q2, Q4 (CD-02, CD-03, C-7) |
| backfill formula; test oracles | backfill **disappears** going forward (history → item 8); oracles **subordinate** to golden vectors | Q2 (CD-04, CD-05, CD-11) |
| `metadata.calc.theo` as authority; `legacy_theo_cents`; MEAS-001 comparand | **disappear** (envelope references F2) | Q3, Q6 (CD-06, CD-12, CD-52) |
| `use-close-with-financial`, `use-move-player` accrual calls; `ActiveSlipsPanel` gap | **disappear** as obligation owners → LA on the server | Q1 (CD-41; `components/dashboard/active-slips-panel.tsx:120-122`) |
| `player_loyalty.current_balance` | **subordinate**: a projection plus conservation | Q5, Q6 (CD-18, CD-19) |
| `rpc_reconcile_loyalty_balance`, `mv_loyalty_balance_reconciliation` | **disappear** | Q6: they exist only because authority was duplicated (CD-20) |
| `loyalty_outbox` | **not used** by accrual; its promotion writers are outside this boundary | Q9 (CD-38) |
| `rpc_issue_mid_session_reward` | fate is H-4 item 10 | CD-43, DI-12 |
| dead or unmounted rows CD-43…CD-53 | expected to **disappear**, unless §7 names a reader | Q8 |

## 9. Required controls (each enforces an invariant; none only compensates)

1. **Immutability after settlement** of the record, its pin, and settled theo. Enforces the prose-only invariant (CD-10, CD-31).
2. **Version bump** on any body, default or rounding change, through one pin constructor. Makes `policy_version` load-bearing (HG-1).
3. **State before value:** settled theo exists iff the state is `settled` (S-07).
4. **Golden vectors per version**, binding the estimate and any TS oracle to the one body. ADR-019 already requires them (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:251`); they were never built (CD-11).
5. **Once per record:** a unique accrual key.
6. **Conservation:** projection = the sum of ledger deltas, under one lock discipline.
7. **Totality:** accrual cannot fail permanently on a `settled`, eligible record, so owed always means not yet run (review P1-3).
8. **Server-side obligation:** no settle path depends on a browser to accrue.

Dropped as compensating controls: the 3 reconciliation surfaces, the discrepancy query, the duplicate index, and the client pre-checks (CD-12, CD-20, CD-21, CD-36).

## 10. ADR impacts

See `../40-deliverables/ADR-DISPOSITION-MATRIX.md` for the full matrix. The load-bearing items:

- **C-1 / C-3** resolve as "theo is a play-measurement fact; points are Loyalty's". That needs: ADR-019 Path 1 amended from "DB computes theo → points" to "consumes settled theo" (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`); ADR-019 **D2** amended so `house_edge` / `decisions_per_hour` stop being Loyalty minting inputs (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57`); ADR-039 D1 §5 re-read or amended (`docs/80-adrs/ADR-039-measurement-layer.md:61` against `docs/80-adrs/ADR-039-measurement-layer.md:92`); and the SRM stance "RatingSlip stores telemetry only" clarified (`docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:455`).
- **C-2** (rounding) → H-4 item 1. **C-5** → H-3. **C-8** → SRL. Resolved in the model: **C-4** (projection + conservation), **C-6** (settlement state), **C-7** (vector binding).

## 11. Unresolved architectural risks

1. **Trigger mechanism (HG-4).** No option is free of a gate (H-3). Until it is chosen, the durable close→accrual guarantee exists only on paper.
2. **Pre-target history.** Under H-3 (ruled) "owed" is an assertion, so nothing retro-mints by default; retro-accrual happens only if H-4.11 authorizes it, and the value posture waits on item 8. Historical values also carry rewritten pins (`supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`) and changed defaults (`supabase/migrations/20251213010000_prd004_loyalty_rpcs.sql:32-33` compared with `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:47-51`).
3. **`policy_version` is decorative today:** it carries two literals and never tracked body changes (CD-17). The target depends on control 2 actually being built.
4. **Intended reporting changes:** abandoned records leave the `0` bucket, so counts and averages change; unifying the pause rule changes theo on moved slips (CD-26); the MEAS-001 comparand is retired.
5. **Accrual actor.** A server-side obligation changes who appears as the ledger actor (ADR-040, DI-30). This is decided together with H-3.

## 12. Bounded migration boundary

See `../40-deliverables/MIGRATION-BOUNDARY.md`: what must change and what must not; not how, not order, not an EXEC.

## 13. Human decisions required at Phase 6

- **H-1 — RULED 2026-09-18: RATIFIED WITH CLARIFICATIONS** (see `90-status/PHASE-6-RULINGS.md`). Owners bound to SRM services: RatingSlipService (settled theo as `telemetry_fact` with `authority_posture: estimated`, in-flight estimate, settlement state); LoyaltyService (loyalty terms, accrued and suggested points, derived accrual disposition, balance, projection). Positive terms only; "rated play" stays VisitService/ADR-014's. Two records, authored after H-4 and H-5. `accrued_points` = `base_accrual`, sole author = LA's accrual boundary; two live second-author paths are registered as gaps that block PRD entry.
- **H-2 — RULED 2026-09-18: RATIFIED WITH CLARIFICATIONS** (see `90-status/PHASE-6-RULINGS.md`). **A** ratified: PM owns settled theo, establishes it once for every rating-slip record (rated or ADR-014 unrated), independent of `accrual_kind`. LA alone decides eligibility and never evaluates theo (raw inputs or frozen record). Measurement corrections are PM-owned; existence and form stay H-4.9. H-5 must reconcile ADR-019 Path 1 and D2. B rejected.
- **H-3 — RULED 2026-09-18: RATIFIED WITH CLARIFICATIONS** (see `90-status/PHASE-6-RULINGS.md`). Accrual runs inside the settlement transaction, invoked from the one settlement routine. Settlement guarantees the invocation; LA owns the obligation and the disposition. The actor is `app.actor_id`, with `settle_path` recorded. Accrual is domain-precondition total. Hooks and the client RPC are retired. Owed is an assertion. The disposition is derived. No retro-mint unless H-4.11 allows it. (a) drain rejected; (c) excluded by H-6.
- **H-4 (§8.3(2)): policy.** Each item binds A and B identically. Current evidence is in brackets.
  1. Rounding: ADR-019 D1 `round` or the pinned `floor` [C-2, CD-13].
  2. Missing-pin defaults: 1.5/70/10, 0/60/0, or `not_computable` with no defaults [CD-02, CD-33].
  3. Precision and unit of settled theo [CD-06].
  4. ~~Abandoned play~~ — **RULED 2026-09-18 (CONTAINED; see `90-status/PHASE-6-RULINGS.md`).** Upstream-forced settlements lacking governed inputs → `abandoned`, no theo, no accrual. `abandoned` vs `not_computable` is forced vs operator. The lifecycle containment rule is standing.
  5. `point_multiplier`: apply it or retire it [CD-14].
  6. Pause treatment on every path [CD-26, S-02].
  7. Bet of record: the last live bet or the operator's final bet [CD-27, CD-28].
  8. Historical value posture for **all** pre-target records: keep as stored (labelled historical theo), recompute once under a named version, or mark `not_computable` [CD-04, §11 risk 2].
  9. Correction path: which governed `adjustment`/`reversal` path to use, and whether an explicit re-settlement fact is wanted [CD-39].
  10. Mid-session reward: retire it or keep it as a contract [CD-43, DI-12].
  11. Retro-accrual horizon: does "owed" reach pre-target, never-accrued records? ADR-014 already refuses automatic re-accrual on later association (`docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:244`) [CD-41].
- **H-5 (§8.3(1)): the ADR amendments A requires.**
  - (a) Amend ADR-019 **D2** (move game parameters out of the loyalty minting inputs; the namespace may stay physically) and **Path 1** ("consumes settled theo")?
  - (b) Should ADR-039 **D1 §5** be *re-read* (settled theo is a PM domain fact, not a measurement-layer artifact) or *amended*? Pre-target values are not reproducible (the P3-1 refutation).
- **H-6 — RULED 2026-09-18: RATIFIED WITH CLARIFICATIONS** (see `90-status/PHASE-6-RULINGS.md`). Points and balance are non-financial. Liability falls under ADR-039 Art. 4 and Wave-1 §6.2/6.3. Settled theo is an `estimated`-envelope measurement, not an ADR-052 fact. No outbox. Completeness = settlement state plus the H-4.6 gap posture. H-3(c) excluded.

## 14. Smallness test (FIB §16.5; baseline = `30-references/COMPLEXITY-DUPLICATION-REGISTER.md` §10)

| Measure | Before | After (A) |
|---|---|---|
| Theo formula bodies / live evaluation sites | 4 / 8 | 1 per version / 2 (settlement + estimate) |
| Named settled-theo authorities | 0 (C-1) | 1 |
| Theo at-rest / in-flight representations | 3 / 5 | 1 / 2 (settled read + estimate) |
| Points formulas | 5 (+3 test oracles) | 1 conversion body (vector-bound oracles) |
| Pin constructors / settle behaviours | 3 / 4 | 1 / 1 (4 paths) |
| Settle paths that reach accrual | 2 of 4, client-side | 4 of 4, server-side |
| Balance representations (in §4.4) | 4 (+1 in flight) | 2 (ledger + projection) |
| Balance writers / locking disciplines | 7 / 3 | ≤ 6 / 1 + conservation |
| Reconciliation paths | 3 | 0 |
| Controls (prose-only / enforced) | 8 / 12 | 0 / 8 (§9) |
| New machinery | — | settlement state (replaces a sentinel); obligation trigger (H-3) |

**Answer: yes, simpler.** Every measure falls or holds. The only additions are the settlement state, which replaces a value doing a state's job, and the H-3 trigger, which replaces a browser hook.

## 15. Evidence index

- `docs/80-adrs/ADR-014-Ghost-Gaming-Visits-and-Non-Loyalty-Play-Handling.md:244`
- `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:38-45` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:57` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:61-63` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:121-123` · `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:251`
- `docs/80-adrs/ADR-039-measurement-layer.md:61` · `docs/80-adrs/ADR-039-measurement-layer.md:92` · `docs/80-adrs/ADR-039-measurement-layer.md:211` · `docs/80-adrs/ADR-044-cross-property-recognition-entitlement.md:162` · `docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:115` · `docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:120-122`
- `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:144-146` · `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md:204-206` · `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md:455`
- `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93` · `hooks/dashboard/use-table-slip-analytics.ts:122-129` · `components/dashboard/active-slips-panel.tsx:120-122`
- `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:280-312` · `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60` · `supabase/migrations/20251213010000_prd004_loyalty_rpcs.sql:32-33` · `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:47-51`
- Archive IDs: CD-nn → `30-references/COMPLEXITY-DUPLICATION-REGISTER.md`; DI-nn, C-n → `30-references/ADR-DECISION-INVENTORY.md`; S-nn, HG-n, CR-01 → `90-status/LEDGER.md`; P0–P3 → `40-deliverables/ADVERSARIAL-ARCHITECTURE-REVIEW.md`.
