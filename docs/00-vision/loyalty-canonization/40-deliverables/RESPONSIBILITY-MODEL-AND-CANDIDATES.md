---
arc: loyalty-accrual-architecture-discovery
phase: 2B+3 (merged, CR-01)
revision: phase-4 (2026-09-18)
date: 2026-09-18
status: working-evidence (FIB §8.1) — Class C, provisional until Phase 6
author_role: lead-architect (bounded brief `../10-requirements/LEAD-ARCHITECT-INVOCATION-BRIEF.md` §0)
inputs: 30-references/* (Class A+B, cited by CD-nn / map §) · expert-advisories/SPLIT-BRAIN-SIGHTINGS-ADJUDICATION.md (advice) · LEDGER CR-01 · ADVERSARIAL-ARCHITECTURE-REVIEW.md (Phase 4; dispositions in LEAD-ARCHITECT-REVISION-NOTE.md)
---

# Responsibility Model and Two Target Candidates — Loyalty accrual

**Summary.** (1) Six responsibilities: play measurement settles a rated play record; Loyalty applies its policy once; the ledger holds the one durable fact; propagation is a projection, not an event; consumers read published facts. (2) The FIB §5 hypothesis holds in shape, refined in four places: settlement *state* is separate from *value*; the "one measurement fact" is a frozen record (inputs **and** pinned policy version) plus theo; the pin carries game parameters and loyalty terms under one namespace; propagation needs no event. (3) Both candidates share **one** meaning of settled theo, points and balance, **one** historical posture and **one** retro-accrual horizon. They differ only in **who owns settled theo** and **what crosses the boundary**: **A** = play measurement publishes the settled theo value; **B** = Loyalty derives it from the frozen record. (4) Phase 4 left A standing and B **failed as written** (S-11 live). Provisional preference: **A**, for the human at Phase 6.

**CR-01 §4 check (reworded §4, HS-01): PASS — same meaning, different owner.** In both candidates, *settled theo* = ADR-019 D1 (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:38-45`) **as specified by the policy version pinned in the record** (D2 already requires `policy_version`, `:57`), evaluated over the record's frozen inputs, **as of settlement**. Because the inputs and the version are both frozen at settlement and immutable afterwards (§2 elements 1–3), *when* an owner evaluates cannot change the value. B evaluating at accrual time therefore has the same temporal meaning as A evaluating at settlement (HG-1 closed). Records settled before the target take **one shared posture** chosen by the human (§8.3(2) items 8 and 11); neither candidate re-derives history under its own rule (HG-2 closed). *The PASS fails if:* either candidate evaluates under a body other than the pinned version's; the pin or record becomes editable after settlement; or the candidates diverge on pause, bet, pin, historical posture or horizon.

## 1. Responsibility model (FIB §10) — named before any implementation

| Responsibility | Owns (meaning) | Receives | Publishes | Evidence |
|---|---|---|---|---|
| **Play measurement** (PM) | The rated play record and its lifecycle. At **settlement** (every transition that ends rated play) it freezes the bet of record and active-play duration, keeps the pin frozen at open, and records a **settlement state**. It *stores* but does not own the loyalty terms in the pin, including eligibility (`accrual_kind`, written at open, map §1 step 1). | Operator observations; the pin at open | The **settled play record**; in A also **settled theo** | 4 settle paths, 4 behaviours (map §2; CD-09, CD-26, CD-27); `0` doing double duty as a state (CD-08) |
| **Loyalty accrual** (LA) | Loyalty terms (conversion, rounding, multiplier, eligibility), **accrued points**, the obligation "every settled, eligible record reaches exactly one accrual outcome" | Settled theo (A) or the settled record (B), plus the pin | Accrual fact, balance projection, read DTOs | Policy captured, not applied (CD-14, CD-15); a browser owns the obligation (CD-41); a missing row is unreadable (CD-37) |
| **Ledger** (LD) | The only durable, immutable accrual fact: one row per settled record, keyed by record, one provenance envelope. Sole authority for points and balance. | An accrual from LA | Ledger rows | One mint (CD-13); once-per-slip key (CD-36); no shared envelope (CD-40) |
| **Propagation** (PR) | The balance projection, maintained with each ledger write under one conserving invariant. **No event.** | Ledger writes | Balance projection | Outbox has no reader (CD-38); 3 reconciliation surfaces exist only because the cache has 7 writers (CD-18…20) |
| **Consumers** (CN) | Nothing; they render what they receive | Analytics: settled theo. Loyalty surfaces: balance, points, provenance. Open-slip surfaces: in-flight estimate. Liability: balance projection (outside §4.4, CR-01) | — | 6 balance readers (CD-24); 3 estimate bodies (CD-02, CD-03); liability composite (CD-34) |

**Legitimate cross-context facts:** **F1** settled play record (PM → LA). **F2** settled theo (A: PM → LA and PM → analytics). **F3** settlement state (PM → LA, analytics). **F4** accrual fact (LD → consumers via LA DTOs). **F5** balance projection (PR → consumers, liability; F5 is sufficient for liability — CD-35 shows no caller needing F4). No consumer receives lower-level inputs in order to recompute (FIB §10); the in-flight estimate is a projection, not a cross-context fact.

**§5 hypothesis — falsify / simplify / refine** (Class C):
1. **Refined: state ≠ value.** A record can be settled with no computable theo, or abandoned; today one `0` carries three meanings (CD-08, S-07). A settlement state sits beside the value.
2. **Refined: what freezes is the record *and* its policy version.** Theo is a pure function of both. Whether the value or the record is the published fact is the A/B axis (C-1, C-3 → Phase 6, S-06). Phase 4 evidence: the body changed defaults without a version (`supabase/migrations/20251213010000_prd004_loyalty_rpcs.sql:32-33` → `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:47-51`) and pins were rewritten in place (`supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`). The version has to be load-bearing, not decorative.
3. **Refined: one pin, two owners of its parts.** ADR-019 D2 puts `house_edge` and `decisions_per_hour` inside `policy_snapshot.loyalty` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:47-57`). Class B treats them as game parameters (CD-32). Who owns their *meaning* is candidate-dependent (A amends D2; B keeps it).
4. **Simplified: propagation = projection.** The only readers pull the ledger or the balance (map §1 steps 9–10). No outbox (CR-01 canon precedent).
5. **Refined: side branch.** The in-flight estimate is the same formula over live inputs; never an accrual input, never persisted as authority (ADR-019 D3, `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:61-63`).
6. **Not falsified:** "policy once → one durable fact" is the only step with a single site today (CD-13 P1).

**Vocabulary cure (ADVICE for the Phase 6 SRL §9.2 amendment; not a drafted SRL):**

| Term | Meaning | Cures |
|---|---|---|
| **settled theo** | D1 under the record's pinned policy version, over its frozen inputs, as of settlement; the accrual basis | S-03 posture axis; HG-1 |
| **in-flight theo estimate** | Same formula over live inputs of an open/paused record; display only | S-03; CD-02, CD-03 |
| **theo posture** ∈ {`settled`, `in_flight`} | Temporal qualifier, **orthogonal** to the financial authority class. Every rating-slip theo stays class `estimated` (`docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47`); never use `estimated` for posture. | the `estimated` collision |
| **settlement state** ∈ {`settled`, `not_computable`, `abandoned`} | Lifecycle at the end of rated play. Settled theo exists **iff** `settled`. `0` means only "zero play". | S-07; CD-08, C-6 |
| **accrued** vs **suggested points** | Minted and durable vs an estimate from in-flight theo | CD-13, CD-16 |
| **balance** vs **balance projection** | Net of ledger deltas (authority) vs its maintained copy (read and lock target) | S-01, C-4; "portfolio balance" stays out of §4.4 (CD-23) |
| **play measurement** vs **measurement layer** | FIB §10 responsibility vs ADR-039 reporting artifacts ("derived, not authoritative", `docs/80-adrs/ADR-039-measurement-layer.md:61`) | S-12 |

**The adjudication's 8 questions:** (1) names — table above. (2) owner — A vs B, §8.3(1) at Phase 6. (3) freezes at settlement — bet of record, active duration; the pin incl. version is frozen at open; *which* bet and pause rule are §8.3(2). (4) failed/abandoned — settlement state; accrual outcome **derived**: settled ∧ eligible ∧ no row = owed, made safe by the totality control (§2 element 5). (5) obligation — LA, server-side, record id = exactly-once unit; mechanism → Phase 6 (HG-4). (6) cache — a projection; one conserving control. (7) labels — A keeps `rating_slip.theo` (Wave-1 `:93`), B needs a loyalty-owned label; one envelope on the accrual fact (record ref, policy version, settled theo, rounding). (8) see §8.3(2).

## 2. Shared core (identical in both candidates; §11 Complexity Reduction Test answered once)

| # | Element | §11 answers |
|---|---|---|
| 1 | **Settled play record + settlement state**, immutable after settlement (PM). **Corrections never edit** a settled record or its pin: they are ledger adjustments (P1-5). | Q1 PM. Q2/Q3: replaces 3 duration derivations, 2 bet fields, sentinel `0` (CD-26, CD-27, CD-08). Q7: **enforces** the prose-only invariant (CD-10, CD-31). Q9: state is new but domain-necessary (replaces a value doing a state's job). |
| 2 | **One pin constructor** on every open path; it writes one `policy_version`, and **any change to the D1 body, defaults or rounding bumps that version** | Q2: 3 copies, different literals and versions (`loyalty_points_v2` vs `v2024.1`, CD-17, CD-33) → 1. Q7: makes the already-required D2 field load-bearing (HG-1); no new field. |
| 3 | **One D1 body per policy version + golden vectors per version** | Q1 ADR-019 D1. Q2: 4 bodies (CD-01…04) → 1 live body. Q7: vectors enforce binding (CD-11); load-bearing in **both** candidates while the D3 TS preview stands (P2-1, open Q2). |
| 4 | **One accrual fact per settled record, one provenance envelope** (LD) | Q1 LD. Q5: replaces ledger row + metadata theo copy (CD-06, CD-40). Q7: once-per-record key stays; duplicate index goes (CD-36). |
| 5 | **Accrual obligation owned by LA, server-side; totality control** — every deterministic precondition is resolved at settlement into state (`not_computable`) or eligibility; LA creates its own missing balance row. Hence **owed = not yet run**, never "failed permanently". | Q1 LA, not a browser (CD-41). Q6: no reconciliation. Q9: no outcome table or event — *but the trigger mechanism is unresolved and every option costs a gate* (P1-2, HG-4, §Stop). Totality removes today's permanent RAISEs (`LOYALTY_SNAPSHOT_MISSING`, missing `player_loyalty`; CD-19) that would otherwise retry forever with no reason on disk (CD-37). |
| 6 | **Balance projection + one conserving control** (PR). Lock target = the **projection row**; one discipline chosen between ADR-019 P6 `FOR UPDATE` (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:121-123`) and ADR-044 D6 guarded UPDATE (`docs/80-adrs/ADR-044-cross-property-recognition-entitlement.md:162`, `:181`) — matrix entry | Q6: the 3 reconciliation surfaces exist because authority was duplicated (CD-20, CD-52) → gone. Q7: conservation enforces. Q9: 7 writers, 3 disciplines (CD-19) → 1. Both disciplines serialise on the same row; the choice is idiom, not architecture. |
| 7 | **One in-flight estimate projection** (same body, live inputs, posture `in_flight`) | Q2: T6, T7, T9/T10 (CD-02, CD-03) → 1. Q4: surfaces see an estimate, not inputs. |

**Shared temporal scope.** The target's guarantees apply to records settled under the target. Pre-target records (backfilled, `0`-column, pin-rewritten, never-accrued) take **one** human-chosen posture for value and for obligation (§8.3(2) items 8, 11), applied identically in A and B.

## 3. Candidate A — "settled theo is a play-measurement fact" (value crosses)

| P3 field | Content |
|---|---|
| Semantic ownership | PM owns settled theo: evaluates D1 (pinned version) once, at settlement. PM also owns the computability predicate — the same party evaluates and sets the state. LA owns points and loyalty terms. LD owns the fact. |
| Producer → consumer | PM → (settled theo + state) → LA → LD → PR → CN. Analytics reads settled theo from PM. **LA never evaluates theo.** |
| Data / fact flow | F1+F2+F3 cross PM→LA. LA applies conversion, rounding, multiplier once, over F2. |
| Transaction boundaries | Settlement: one transaction (freeze inputs + state + settled theo). Accrual: one LA transaction (ledger insert + projection update), possibly later, exactly-once by record key. |
| Durable facts | Settled theo (1 at-rest representation, unit per S-10); the envelope references it, not a second authority. |
| Propagation | Projection only (§2 element 6). |
| Duplicated computations eliminated | Accrual-time recompute (CD-01 T5), backfill body going forward (CD-04), test oracles bound to vectors (CD-05), settle-path variants (CD-09). Settled evaluation sites **5 → 1** (5 = the register's 8 live sites less the 3 in-flight sites of element 7). |
| Representations eliminated / retained | Retained: one settled theo value. Eliminated: the metadata dollar copy as authority (CD-06), the writerless lineage column and its empty discrepancy (CD-52, CD-12), the "(cents)"/`estimated` label defects (CD-07, CD-54). |
| Required controls | Immutability after settlement; version bump on body change; state-before-value; golden vectors (estimate binding); once-per-record key; conservation; totality; server-side obligation. |
| ADR implications (proposed) | **ADR-019 D2 amended**: `house_edge` / `decisions_per_hour` stop being minting inputs; their meaning passes to PM (the pin namespace may stay physically as-is). ADR-019 Path 1 (`docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`) amended to "consumes settled theo → points". D1, D3 retained. ADR-039 D3 retained as the authority site (`docs/80-adrs/ADR-039-measurement-layer.md:92` already says "set once at close, immutable"); D1 §5 **re-read or amended** — for pre-target rows the value is not reproducible (§1 refinement 2), so the reading is a Phase 6 call. C-3 resolved as "theo is measurement, points are reward". |
| Reporting deltas (intended) | Abandoned records move from `0` to not-settled, so counts and averages over `status='closed'` change; moved slips change theo once the pause rule is unified (CD-26); the MEAS-001 lineage comparand (`legacy_theo_cents`, CD-52) is retired as a consumer. |
| Migration risk (high level) | Moderate. Four settle paths converge; accrual stops recomputing; the obligation leaves the browser (largest risk, S-09/HG-4); ADR-019 D2 amendment. |

§11, A-specific: F2 exists so LA need not see inputs (Q4); one value replaces two synchronised ones (Q5); settled-theo authority sites 5 → 1, 0 reconciliation paths.

## 4. Candidate B — "settled theo is Loyalty's derivation" (record crosses)

| P3 field | Content |
|---|---|
| Semantic ownership | PM owns the settled record + state **and the computability predicate** (it must set `not_computable` without evaluating D1, so it must know D1's input requirements per version). **LA owns settled theo** as a step of accrual. LD owns the fact. The predicate and the evaluation have two owners (P1-6); an LA evaluation failure on a `settled` record is a totality violation. |
| Producer → consumer | PM → (settled record + state) → LA evaluates D1 (pinned version) → LD → PR → CN. Analytics reads a **theo projection** over every closed record, **published by LA** (the owner of the meaning). |
| Data / fact flow | F1+F3 cross PM→LA. Settled theo originates in LA and is stored in the envelope for eligible records; compliance-only records have no accrual, so analytics uses LA's projection. |
| Transaction boundaries | Settlement: freeze + state. Accrual: evaluation + ledger insert + projection update in one LA transaction. |
| Durable facts | Envelope theo for eligible records; for non-eligible records theo is a view over the record. Pre-target records under the shared posture may keep the stored column (then 2 at-rest representations for history vs A's 1). |
| Propagation | Projection only (§2 element 6), plus the analytics theo projection. |
| Duplicated computations eliminated | Settle-time materialisations (CD-01 T2/T3, CD-09), backfill body, test oracles. Settled evaluation sites **5 → 2** (accrual + projection). |
| Representations eliminated / retained | The settle-time column is eliminated or demoted to a projection (CD-06); analytics and discrepancy re-pointed (CD-12, CD-52). Retained: envelope theo. |
| Required controls | As A, **plus**: **version retention** (every pinned version's body stays callable for as long as a record pinned to it can be read); formula binding across 2 settled sites; PM's computability predicate kept in step with each version. |
| ADR implications (proposed) | ADR-019 Path 1, D1–D3 retained as written. ADR-039 Artifact 1 / D3 demoted (fits D1 §5 literally). SRM "RatingSlip stores telemetry only" (C-3) honoured. A new loyalty-owned source label replaces `rating_slip.theo` for accrual theo. |
| Reporting deltas (intended) | As A, plus analytics moves from the column to LA's projection; MEAS-001 comparand retired. |
| **Phase 4 status** | **Failed as written (S-11 live).** LA publishing theo for compliance-only records (`hooks/dashboard/use-table-slip-analytics.ts:122-129` reads every closed slip; map §2 row 73) is Loyalty measuring non-loyalty play (FIB §4.4, §18 "Loyalty beyond accrual"). Moving the projection to PM gives **2 producers** of one meaning (fails §11 Q1). B survives only if Phase 6 rules one of these acceptable. |

§11, B-specific: the second settled site is justified only by determinism (Q2); the projection is a re-derivation FIB §4.9 marks suspicious (Q4, Q9); version retention is machinery A does not need.

## 5. Provisional preference — **A** (Class C; overturnable at Phase 6; not a decision)

1. Theo is consumed **independently of accrual**: analytics and measurement read it for compliance-only records (map §1 step 10, §2). Under B this forces S-11 or two producers; under A it is ordinary.
2. *(Weakened at Phase 4.)* Game parameters (CD-32) — but ADR-019 D2 files them under `loyalty`, so this reason holds **only if Phase 6 accepts the D2 amendment**. It is not independent support.
3. The governed source label is already `rating_slip.theo` (Wave-1 `:93`).
4. One settled site against two; golden vectors are load-bearing in both while the D3 TS preview stands, so A's advantage is **1 settled site vs 2 and no version retention**, not fewer binding controls.

**Against A:** amends ADR-019 D2 and Path 1; ADR-039 D1 §5 needs a re-read or amendment. B keeps both ADRs literal. **Would overturn:** a Phase 6 ruling that theo is a Loyalty meaning *and* that Loyalty may publish it for non-loyalty records (or that analytics must not use accrual-basis theo).

## 6. Class B ↔ Class C mapping (the only place implementation names appear)

| Responsibility (C) | Current surfaces (B) | A | B |
|---|---|---|---|
| Settlement | `rpc_close_rating_slip`, `rpc_move_player`, stale rollover, forced exclusion (map §2; CD-09) | one discipline + state | one discipline + state |
| Pin constructor | start / move / rollover (CD-33) | one, versioned | one, versioned |
| Settled theo | `computed_theo_cents` (CD-06); `rpc_accrue_on_close` recompute (CD-01 T5) | column = authority; recompute removed | recompute = authority; column → projection |
| Formula body | `calculate_theo_from_snapshot`; BFF inline; backfill; `lib/theo.ts` (CD-01…04) | one per version | one per version, all retained |
| In-flight estimate | modal BFF, suggestion RPC, Player 360 via `lib/theo.ts` (CD-02, CD-03, CD-44) | one projection | one projection |
| Points / fact | mint → `loyalty_ledger` `base_accrual` (CD-13, CD-40) | reads F2 | evaluates |
| Obligation | `use-close-with-financial`, `use-move-player`; `ActiveSlipsPanel` gap (CD-41) | server-side LA | server-side LA |
| Balance projection | `player_loyalty.current_balance`, 7 writers (CD-18, CD-19); reconcile RPC + MV (CD-20) | projection + conservation | same |
| Propagation | `loyalty_outbox` (CD-38) | not used | not used |

## §8.3(2) human decisions (not decided here; each binds both candidates identically)

1. **Rounding:** ADR-019 D1 `round` vs the mint's `floor` (C-2, CD-13).
2. **Missing-pin defaults:** 1.5/70/10 vs 0/60/0 vs `not_computable` with no defaults (CD-02, CD-33).
3. **Precision and unit** of settled theo (CD-06).
4. **Abandoned play:** do stale-rollover / forced-exclusion records get theo and earn (CD-08, S-07)?
5. **`point_multiplier`:** apply or retire (CD-14).
6. **Pause treatment** on every path (CD-26, S-02).
7. **Bet of record:** last live bet vs operator-entered final bet (CD-27, CD-28). *That* it freezes is architecture; *which value* is policy.
8. **Historical value posture — all pre-target records** (backfilled, `0`-column, pin-rewritten, minted or not; CD-04, CD-08, `supabase/migrations/20251231160008_fix_house_edge_unit_mismatch.sql:50-60`): keep as stored, recompute once under a named version, or mark `not_computable`. One posture for both candidates.
9. **Correction path:** architecture fixes that corrections are **ledger adjustments, never edits of a settled record or pin**; the human chooses the governed `reversal`/`adjustment` path (CD-39) and whether an explicit re-settlement fact is wanted (new machinery, would need §11 Q9).
10. **Mid-session reward:** retire or keep as a contract (CD-43, DI-12).
11. **Retro-accrual horizon:** does the obligation apply to pre-target settled, eligible records with no ledger row (e.g. every `ActiveSlipsPanel` close, CD-41)? The default of a derived "owed" is mass retro-minting, which is business policy (FIB §18).

## Stop-condition / hard-gate sightings

| Id | Status | Note |
|---|---|---|
| CR-01 §4 | **PASS** (header) | HG-1, HG-2 closed by §2 elements 1–3 and the shared temporal scope. Re-fires on the conditions listed in the header. |
| HG-1 | **Closed** | Settled theo = D1 under the pinned version, as of settlement, in both candidates. |
| HG-2 | **Closed** | One pre-target posture (items 8, 11) binding both candidates. |
| HG-4 / S-09 §8.3(4) | **Phase 6 item** | No gate-free trigger found: (a) LA drain needs scheduling machinery that does not exist for loyalty (CD-38, §11 Q9); (b) a same-transaction settle + accrue command is a "**new command-level cross-context write**" (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:115`); (c) a DB-level trigger on settlement — the precedent ADR-049:115 calls architecturally different from a command, but not ruled acceptable here — still writes Loyalty rows inside PM's transaction and relies on totality. (d) "realise on LA's next write for that player" (reviewer's reasoning-only option) is rejected: balance lags without bound for a player with no later write. |
| S-06 §8.3(1) | Real, Phase 6 | SRL §9.2 record for settled theo, accrued points, balance; A also amends ADR-019 D2. |
| S-10 §8.3(2) | Listed above | Nothing fixed here. |
| **S-11** | **Live for B as written** (P0-1) | Candidate failure, not an arc halt (FIB §18). Phase 6 must see it. |
| S-12 | Vocabulary cure | "measurement" collides: FIB PM vs the ADR-039 measurement layer. |
| C-4 | Resolved in-model | Projection + conservation; lock discipline is a matrix entry (§2 element 6). |

## Open questions carried to Phase 5/6

1. **Obligation trigger** (HG-4): which of (a)–(c) does the human accept?
2. Where the single live body lives (SQL vs TS, ADR-019 D3); does the D3 TS preview stay as a second-language estimate under vectors?
3. *(Reframed from "is the projection fast" — P2-4.)* **Who owns the analytics theo for compliance-only records?** Answered for B as written: LA → S-11. Phase 6 decides whether that is acceptable.
