---
arc: loyalty-accrual-architecture-discovery
phase: 5
date: 2026-09-18
status: working-evidence (FIB §8.1) — Class C, provisional until Phase 6
finalizes: 30-references/ADR-DECISION-INVENTORY.md provisional dispositions (DI-nn), against ../00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md (TLA, Candidate A)
---

# ADR Disposition Matrix — Loyalty accrual target

FIB §12 classes: **retain** · **clarify** (retain with clarified scope) · **supersede-part** · **supersede** · **impl-specific** (no longer architectural) · **not relevant**. "Δ" marks a change from the Phase 1 provisional disposition. **H?** = Y when a named TLA §13 question must be answered, beyond ratifying the whole.

| DI | Decision (anchor in inventory) | Final | Target reading / reason | H? |
|---|---|---|---|---|
| DI-01/02 | ADR-014 eligibility: identified ∧ gaming ∧ rated | retain | the eligibility half of the accrual obligation (TLA §4 step 4) | N |
| DI-03 | ADR-014: slip carries telemetry; Loyalty applies business rules | clarify | settled theo is a PM fact; points and terms are LA's (C-3) | Y (H-1) |
| DI-04 | ADR-014: no automatic re-accrual on later association | retain | precedent against retro-minting | Y (H-4.11) |
| DI-05 | ADR-019: ledger + cached balance | supersede-part | ledger authority is retained; the cache becomes a projection under conservation (C-4) | Y (H-1) |
| DI-06 | ADR-019 Path 1: close triggers; "DB computes theo → points" | supersede-part | trigger retained; the clause becomes "consumes settled theo → points" (C-1) | Y (H-5a) |
| DI-07 | ADR-019 D1 formula; `round`; no negative points | clarify | the algebra is the one body per version; rounding and defaults are policy | Y (H-4.1, .2) |
| DI-08 | ADR-019 D2: pin in `policy_snapshot.loyalty`; required fields | **supersede-part Δ** | house edge and decisions/hour stop being Loyalty minting inputs (their meaning passes to PM); `policy_version` becomes load-bearing | Y (H-5a) |
| DI-09 | ADR-019 D3: DB authoritative; TS reference only | clarify | TS = a test oracle only, vector-bound; the production estimate uses the one body (C-7) | N |
| DI-10 | ADR-019 P3: all loyalty RPCs INVOKER | impl-specific | governed by ADR-018/024 | N |
| DI-11 | ADR-019 P5: idempotency; once per slip | clarify | once per settled record, one unique key; the duplicate index goes | N |
| DI-12 | ADR-019 P7: mid-session helper does not mint | clarify | the estimate is not the settled value; the fate of the minting contract is policy | Y (H-4.10) |
| DI-13 | ADR-019 `rpc_accrue_on_close` contract sketch | impl-specific | names a site; stops recomputing theo | N |
| DI-14 | ADR-019 P6: `FOR UPDATE` on balance | impl-specific | lock target = projection row; P6 or D6 idiom chosen at implementation | N |
| DI-15 | ADR-019 P1: `loyalty_reason` write set | retain | stays until an SRL record admits a replacement (C-8) | N |
| DI-16 | ADR-019: golden fixtures TS = DB | retain | made load-bearing, per version (TLA §9 control 4) | N |
| DI-18 | ADR-033: `loyalty_earn_config` | supersede | already inert (DI-67) | N |
| DI-19 | ADR-033: no retroactive recompute (MVP non-goal) | impl-specific | replaced by "corrections = ledger rows" plus the posture items | Y (H-4.8, .9) |
| DI-21 | ADR-039 D1 §5: measurement artifacts "derived, not authoritative" | clarify **or** supersede-part **Δ** | settled theo is a PM domain fact, not a layer artifact; re-read or amend (P3-1 refuted) | Y (H-5b) |
| DI-22 | ADR-039 Artifact 1: `computed_theo_cents` owned by RatingSlip, set once | clarify | becomes the settled-theo authority; its purpose is no longer legacy comparison only | Y (H-1) |
| DI-23 | ADR-039 Artifact 4: points canonical; valuation derived | retain | a consumer of F5; outside §4.4 | N |
| DI-24 | ADR-039 D3: materialise at close, immutable | clarify | applies on all 4 settle paths; state is separate from value; `0` sentinel withdrawn (C-6) | N |
| DI-25/26 | ADR-039 D4 / constraints: views are terminal; no alternative truth | retain | the consumer discipline (TLA §7) | N |
| DI-27 | ADR-039 approval condition 3 | impl-specific | housekeeping | N |
| DI-28 | ADR-039: close trigger rejected | impl-specific | mechanism preference; evidence for H-3 option (c) | Y (H-3) |
| DI-29/30 | ADR-040 INV-8; ledger `staff_id` = the actor | retain | who the actor is for a server-side accrual is decided with the trigger | Y (H-3) |
| DI-31/32 | ADR-052 fact classes; table-first anchoring | not relevant | points are not a financial fact (CR-01) | N |
| DI-33 | ADR-053: no financial truth in-system | retain | a boundary the target does not cross | Y (H-6a) |
| DI-34 | ADR-054 D1/D2: outbox for financial events | clarify | precedent only; not extended to loyalty accrual | Y (H-6b) |
| DI-35 | ADR-054 D4/D5/D7: consumers projection-only | clarify | the pattern for TLA §7; the labels stay financial | N |
| DI-36 | ADR-054 D6/C2: no hidden triggers; no cross-domain writes | clarify | bears on H-3 options (b) and (c) | Y (H-3) |
| DI-37…42 | ADR-055/056/057; printing ADR-062/063/064 | not relevant | financial propagation / transport | N |
| DI-43…46 | ADR-064/065/066/067: who may ratify authority | retain | Phase 6 is the reserved act | N |
| DI-59 | SRM: RatingSlip owns `computed_theo_cents`; stores no points | retain | consistent with A | N |
| DI-60 | SRM: "RatingSlip stores telemetry only" | clarify | theo = a measurement fact published by RatingSlip; points = reward (C-3) | Y (H-1) |
| DI-61 | SRM: cross-context access via DTO/RPC | clarify | LA consumes F1–F3 as published facts; the position on RPC-internal reads must be stated | N |
| DI-62 | SRM: Loyalty contracts; `gaming_identified_rated` | retain | eligibility retained; the unregistered mint site is an SRM amendment | Y (H-1) |
| DI-63 | SRM: 3 writers of "immutable" theo | clarify | 4 settle paths under one discipline | N |
| DI-66/67 | ADR-045 D1/D2: conversion-rate sources | retain | the policy of record is copied into the pin at open | N |
| DI-68 | Earn-config wiring note D3/D4: `floor` pinned | clarify | rounding lives in the pin; `round` vs `floor` is policy (C-2) | Y (H-4.1) |
| DI-69 | ADR-044 D1 boundary; D6 guarded decrement | clarify | the guard operates on the projection row under one discipline | N |
| DI-70 | ADR-026 rollover closes slips | clarify | rollover is a settle path; abandoned theo and earning are policy | Y (H-4.4) |
| DI-71 | ADR-049 (Proposed): composite server command | clarify | H-3 option (b) "command-level cross-context write" | Y (H-3) |
| DI-72 | ADR-029 D5 `points_earned` | not relevant | a consumer owed a stable reason vocabulary | N |
| DI-73 | ADR-036 D7: import never writes the ledger | retain | producer exclusion | N |
| DI-74 | ADR-041 D1; MEAS-001 row | retain / impl-specific | the MEAS-001 comparand and "TheoService" are retired (C-7) | N |
| DI-78…80 | SRL Rules 1, 4, 5; §9.2 admission | retain | H-1 is the §9.2 amendment | Y (H-1) |

**Not dispositioned (evidence, not decisions):**
- ADR-068 (DI-47a–c): a superseded framing. Its R1 ("unknown ≠ zero") is absorbed by the settlement state.
- Canonization strategy (DI-48…54): proposals. §3.1 and §18 are consistent with the target, except "canonical loyalty outbox path", which is not adopted.
- Propagation register (DI-55…58): DI-55 `emit_outbox_same_txn` is **not adopted**. DI-58 (B vs C) is left open: the target fixes only the loyalty obligation and proposes no system-wide propagation (S-09 trips only if H-3 picks option (b)).

**Conflicts:** C-1, C-3 → H-1/H-2/H-5 · C-2 → H-4.1 · C-4, C-6, C-7 resolved in the model · C-5 → H-3 · C-8 → SRL.

**Totals:** 47 rows. Y = 21, N = 26. Two changes from the provisional dispositions (DI-08, DI-21).
