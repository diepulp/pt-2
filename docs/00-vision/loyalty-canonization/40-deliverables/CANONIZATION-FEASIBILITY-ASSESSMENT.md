---
arc: loyalty-accrual-architecture-discovery
phase: pre-6 (decision support requested by the user 2026-09-18)
author: coordinator
date: 2026-09-18
status: assessment — Class C, not governance; informs Phase 6, does not decide it
subject: 00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md (Candidate A) + 40-deliverables/MIGRATION-BOUNDARY.md
---

# Loyalty Accrual Canonization — Feasibility and Magnitude

## Verdict

**The architecture is sound. It is a consolidation, not an overhaul.** The disease was never a wrong structure. It was a missing owner, and missing controls, over a structure that is mostly right. Every durable primitive the target needs already exists and is kept: one mint site, an append-only ledger, a once-per-slip key, a pinned policy snapshot, a settled-theo column, one D1 formula body. The target **removes** far more than it **adds**. The two additions are a settlement state, which replaces the overloaded `0`, and a server-side accrual trigger, which replaces browser hooks.

**Feasibility: HIGH. Magnitude: MEDIUM** — about one PRD in 4–5 bounded slices, plus a separate history decision that can be deferred. The risk is concentrated in three places, and they are decisions rather than engineering: H-3 (trigger), H-4.8/H-4.11 (history) and H-6 (fact class).

## Why "sound" (evidence, not preference)

| Test | Result |
|---|---|
| One authority per meaning | Yes: settled theo → play measurement (PM); points and balance → ledger (via Loyalty accrual, LA); estimate → one projection over the same body (terminal §2) |
| Smaller than today (FIB §16.5) | Yes on every measure: theo bodies/sites 4/8 → 1/2; reconciliation paths 3 → 0; prose-only controls 8 → 0; settle paths reaching accrual 2/4 (browser) → 4/4 (server) (terminal §14) |
| Survived adversarial review | 2 P0 + 6 P1 raised; all P0s and P1s accepted or routed; the two semantic divergences HG-1/HG-2 closed by identical definitions, not by preference |
| Controls enforce rather than compensate | 8 enforcing controls; 4 compensating mechanisms dropped (terminal §9) |
| No new machinery for its own sake | No bus, no outbox, no second ledger, no reconciliation (migration boundary, "must not") |

## Magnitude — what actually moves

In-scope surface: the accrual core is **~3.7k LOC of TS** (`services/loyalty/*.ts` top level) + `services/rating-slip` (~3.0k) + **12 SQL functions** + **~18 TS files** that read the balance. **Out of scope and untouched:** printing, promo and reward (~8.1k LOC), liability valuation, the financial outbox.

| Slice | Content (migration-boundary items) | Size | Blocked on | Risk |
|---|---|---|---|---|
| **S0 governance** | SRL §9.2 loyalty record; SRM mint registration; ADR-019 D2/Path 1 amendment; ADR-039 D1 §5 re-read/amend (item 12) | paper only | H-1, H-5 | low: it is writing, but it is the precondition for everything else |
| **S1 settlement discipline** | settlement state; `0` sentinel withdrawn; immutability-after-settlement; one pin constructor + version bump; golden vectors; accrual consumes settled theo (items 1–5) | **M–L**: 4 settle RPCs + start + accrue + calc fn — the most-churned functions in the repo (`rpc_start_rating_slip` 15 redefinitions, close/move 8, accrue 10) | H-2; policy pieces H-4.1/.2/.5/.6/.7 | **highest engineering risk**: regressions in hot RPCs; reporting shifts (abandoned leaves the `0` bucket; pause unification changes theo on moved slips) |
| **S2 accrual obligation** | server-side trigger; totality; accrual actor; `ActiveSlipsPanel` gap closed (items 6–8) | **S–M** | **H-3** (every option gated) | medium: this is the whole durability guarantee; without H-3 it exists on paper only |
| **S3 balance projection** | one lock discipline; conservation control; reconcile RPC + MV dropped; client balance arithmetic removed (items 9, 11 partial) | **M**: ≤ 6 writer RPCs (redeem, manual credit, promotion, mid-session, accrual, …) + ~18 readers | none structural; H-4.10 for mid-session | medium: concurrency; still ~6 writers, now under one discipline — conservation must be enforced, not asserted |
| **S4 consumers + dead surfaces** | one estimate projection (modal BFF 13 redefinitions, suggestion RPC, Player 360, `lib/theo.ts`); label fixes; CD-43…53 removed (items 10, 11, 15) | **M** (wide, shallow) | none | low–medium: UI-visible number changes on the modal |
| **S5 history** | pre-target value posture + retro-accrual horizon (items 13–14) | **S** if "going forward only"; **L** if recompute or retro-mint | **H-4.8, H-4.11, H-4.9** | **highest data risk**: pins were rewritten and ledger rows re-minted historically (migration `20251231160008`); defaults changed without a version bump |

Rough total: **one PRD / EXEC, 4 build slices (S1–S4) + S5 deferrable**. Most work is subtractive. Of the 15 surface rows in terminal §8: 4 are **retained** (formula fn, settled-theo column, settle paths, mint); 4 are **subordinated** (snapshot builders, estimate surfaces, test oracles, balance cache); 6 **disappear** (accrual recompute, backfill body, metadata/legacy theo + comparand, browser-hook obligation, reconcile RPC + MV, dead rows CD-43…53); 1 is left unused (outbox); 1 waits on H-4.10.

## Where it could still turn into an overhaul (conditions to watch at Phase 6)

1. **H-6 overturned.** If accrued points become a *financial* fact under ADR-052, ADR-053/054/056 obligations attach: outbox, propagation contract, relay. Magnitude jumps to **L** and S3 becomes a financial-surface project. CR-01 decided this without an expert advisory (assurance residual 4), so it is the least-verified assumption in the stack.
2. **H-3 = option (b), the same-transaction settle-and-accrue command.** That is a new cross-context command (ADR-049:115) and trips S-09 (a system-wide boundary). It is manageable, but it makes S2 an ADR of its own.
3. **H-2 = B.** The migration boundary is void. B adds version retention and fails S-11 (Loyalty would compute theo for non-accruing play). It is not an overhaul, but it is a worse candidate.
4. **H-4.8 = recompute history.** This turns S5 into a data-correction project over records whose pins are known to have been rewritten. Recommended framing for the human: going-forward-only, with pre-target values labelled *historical theo* — the terminal already has the vocabulary for this.

## Weak points in the target itself (honest residuals, not blockers)

- **Durability depends on an undecided mechanism (H-3).** The architecture names the owner of the accrual obligation but not the mechanism that makes it run.
- **`policy_version` is decorative today** (two literals, never bumped). Control 2 has to be built from nothing before HG-1's closure is real.
- **Conservation with ~6 writers.** The target unifies the lock discipline but keeps several writers. The conserving control has to be a database-enforced invariant, not a convention, or the cache drifts again. That is the same failure mode, only slower.
- **The churn hotspots predict regression cost.** The four settle RPCs and the modal BFF have 8–15 redefinitions each. Budget golden vectors and integration tests *before* S1, not after.

## Recommendation for sequencing (advice, for a successor directive — this arc writes no EXEC, FIB §17)

S0 → S1 → S2 → S3 → S4, with S5 decided at Phase 6 and executed (if at all) last. S1 is the canonization. After S1, every later slice removes code rather than reconciling it.
