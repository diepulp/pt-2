---
id: RFC-LOYALTY-ACCRUAL-OBLIGATION-TRIGGER
title: "Design Brief: Loyalty Accrual Obligation Trigger (Phase 6 gate H-3)"
owner: coordinator (Loyalty Accrual Architecture Discovery arc)
status: Accepted — H-3 ruled 2026-09-18 (RATIFIED WITH CLARIFICATIONS; see docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md)
date: 2026-09-18
affects:
  - RatingSlipService (settlement: close, move)
  - VisitService (stale gaming-day rollover inside rpc_start_or_resume_visit)
  - PlayerExclusion (forced close inside rpc_create_player_exclusion)
  - LoyaltyService (accrual obligation owner; rpc_accrue_on_close)
  - Client hooks use-close-with-financial, use-move-player; ActiveSlipsPanel
  - ADR-049 (command-level cross-context write), ADR-040 (accrual actor)
gate: H-3 of docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md §13
constrained_by: H-6 ruling (docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md) — option (c) DB trigger excluded
---

# Design Brief / RFC: Loyalty Accrual Obligation Trigger

> Purpose: propose the mechanism that makes "every settled, eligible rated play record reaches exactly one accrual outcome" true, with alternatives and tradeoffs, before the Phase 6 ruling and before any PRD.
> Structure: funnel style (context -> scope -> overview -> details -> cross-cutting -> alternatives).
> This RFC decides nothing. §7 lists the rulings the human makes.

## 1) Context

**Problem:** the target architecture names an **owner** for the accrual obligation: Loyalty accrual (LA), server-side (TARGET §2 element 5, control 8). It does not name a **mechanism**. Until one is chosen, the durability guarantee exists only on paper (TARGET §11 risk 1). Today:

- Settlement → ledger is **two transactions chained by browser hooks with swallowed errors**. The only close→accrue sequences live in `hooks/rating-slip-modal/use-close-with-financial.ts:95-147` and `hooks/rating-slip-modal/use-move-player.ts:284-297` (`.catch(() => {})`).
- **2 of 4 live settle paths** reach accrual at all (register CD-41, §10). Four settle paths never accrue:
  - Dashboard quick close in `ActiveSlipsPanel` (`components/dashboard/active-slips-panel.tsx:120-149`)
  - The server close route (`app/api/v1/rating-slips/[id]/close/route.ts:68`)
  - Stale gaming-day rollover
  - Forced close on exclusion (`supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:756-772`)
- A failed or never-attempted accrual cannot be told apart from an ineligible one on disk (CD-37).

**Forces/constraints:**

- **H-6 (ruled 2026-09-18):** option (c), a database trigger on settlement, is **excluded**. The primary ground is that the target requires an explicit, visible, LA-owned obligation. Only (a) drain and (b) same-transaction command remain.
- **ADR-049 (Proposed; its direction of travel is declared standing policy):** composite operator actions move behind **one server-side command contract** (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:176`). It names `handleMovePlayer` ("move + loyalty accrual") and `handleCloseSession` as the same smell (`:191`), and makes their recurrence revisit trigger R2 (`:236`). Such a command is "a **new command-level cross-context write**"; the SRM has no *command-ownership* concept yet (`:115`).
- **ADR-040 INV-8 / Category A:** the execution actor must derive from `app.actor_id`, never from input (`docs/80-adrs/ADR-040-identity-provenance-rule.md:44`, `:57`).
- **ADR-024:** `rpc_accrue_on_close` derives context with `set_rls_context_from_staff()` and gates on role `pit_boss`/`admin` (`supabase/migrations/20260318131945_snapshot_rounding_policy.sql:209`, `:219`). It **requires a staff session**.
- **Scheduling:**
  - pg_cron is on the pilot's deferred list ("manual workaround exists", `docs/60-release/pilot_containment_protocol.md:424`).
  - The only scheduled worker in the system, the outbox relay, is frozen by ADR-056 as a Vercel-cron route (`docs/80-adrs/ADR-056-relay-worker-execution-environment.md:45`). Project memory records it as **not running in production**, with the fix waiting on a plan upgrade postponed for cost. *Unverified here*: the GAP document memory cites (`GAP-OUTBOX-RELAY-CRON-DEVIATION.md`) is not present in this worktree or on `main`, and production state cannot be observed from this arc.
- **ADR-039** rejected a close trigger in favour of an inline RPC update (`docs/80-adrs/ADR-039-measurement-layer.md:211`). That is precedent for explicit in-transaction work at settlement.

**Prior art:**

- The target's shared core already unifies the four settle paths under **one settlement discipline** (MIGRATION-BOUNDARY item 1). That gives exactly one settlement routine every path passes through.
- Every one of the four settle paths already runs **inside a staff-authenticated RPC**: close and move (operator), stale rollover inside `rpc_start_or_resume_visit` (the operator opening the visit), and forced close inside `rpc_create_player_exclusion` (the staff member creating the exclusion). No settlement happens without a staff actor (map §2 path table).
- Derivation precedent: `fn_derive_mtl_from_finance` derives MTL in-transaction. ADR-049 classifies that as derivation precedent, not command precedent (`:92`).

## 2) Scope & Goals

- **In scope:**
  - The mechanism that invokes LA accrual for every settled record (the H-3 choice between (a) and (b))
  - Packaging of the invocation (who calls whom), and command ownership under ADR-049
  - The accrual actor (ADR-040), and failure semantics (what happens when accrual cannot complete)
  - The fate of the client-callable `rpc_accrue_on_close` and of the two hooks
  - How the "owed" condition (settled ∧ eligible ∧ no ledger row) is observed

- **Out of scope:**
  - The formula, rounding, defaults and the other H-4 policy items. The mechanism must work under any H-4 answer.
  - The retro-accrual horizon for pre-target records (H-4.11). This RFC only says what each option does *by default*.
  - Liability snapshot scheduling (CD-35), which is outside accrual (H-6).
  - Correction and reversal paths (H-4.9).

- **Success criteria:**
  - 4 of 4 settle paths reach exactly one accrual outcome, server-side, with no browser in the chain
  - "Failed", "never attempted", "ineligible" and "succeeded" are distinguishable, or made impossible, by construction
  - The ledger actor is Category A (derived from context) on every path
  - No new scheduling machinery, event bus or outbox (H-6; MIGRATION-BOUNDARY "must not change")
  - The "owed" set is empty for every post-target settled record, and can be checked mechanically

## 3) Proposed Direction (overview)

**Adopt (b): accrual runs inside the settlement transaction, invoked exactly once from the one settlement routine.**

- LA provides a **non-client-callable, LA-owned accrual function** over a settled record id.
- PM's unified settlement routine, the single code path all four settle paths pass through, calls it **after** it freezes the inputs, records the settlement state and writes settled theo, **before** commit.
- The actor is whoever performed the settlement, taken from `app.actor_id`.
- Accrual is made **total**, so it cannot fail for any deterministic reason. A failure is therefore an infrastructure failure that rolls back the settlement too, and the operator sees an honest error and retries.
- The two browser hooks and the client-callable accrual entry point are retired.
- "Owed" becomes an **assertion** (a query that should always return zero post-target rows), not a work queue.

## 4) Detailed Design

### 4.1 Invocation topology

| Settle path | Enclosing RPC (staff-authenticated) | Actor (`app.actor_id`) | Accrual under (b) |
|---|---|---|---|
| Modal close | `rpc_close_rating_slip` | closing operator | settlement routine → LA accrual, same txn |
| Move | `rpc_move_player` | moving operator | same (the closed source slip settles; the new slip opens) |
| Dashboard quick close / server `POST …/close` | `rpc_close_rating_slip` | closing operator | same. **CD-41 gap closed structurally**: the client no longer matters |
| Stale gaming-day rollover | `rpc_start_or_resume_visit` | operator starting or resuming the visit | same, with settlement state `abandoned` or per H-4.4. LA decides eligibility and may write nothing |
| Forced close (exclusion `hard_block`) | `rpc_create_player_exclusion` | staff member creating the exclusion | same. Same state question (H-4.4) |

There is **one** invocation site (the settlement routine), not four. Each enclosing RPC reaches it through the unified settlement discipline, so no path can forget to accrue.

### 4.2 Packaging and command ownership (ADR-049)

Two ways to package (b):

- **(b1) Settlement invokes LA.** PM's settlement routine calls LA's accrual function directly. PM knows *that* accrual must happen, but not *how*. LA owns eligibility, conversion, the ledger write and the projection update.
- **(b2) Coordinator command.** A thin command surface calls "settle" then "accrue" inside one transaction. This works for operator close and move. It **cannot wrap** stale rollover and forced close, which settle *inside* Visit and Exclusion RPCs. Those would need restructuring, or a second invocation mechanism.

**Proposed: (b1).** It is the only packaging that reaches all four paths through one site. ADR-049 leaves packaging to the follow-up PRD and lists "a RatingSlip-owned composite RPC" among the candidates (`docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md:178`). The **command-ownership** statement to record in the SRM (a successor act) is:

> *Settlement owns the obligation to invoke accrual. Loyalty owns accrual.*

### 4.3 Actor (ADR-040)

- The ledger `staff_id` is the settling actor from `app.actor_id` (Category A) on every path. No `*_by_staff_id` parameter is introduced.
- Metadata records the **settle path** (`close | move | rollover | exclusion`). An auditor can then tell an operator close from a rollover-caused accrual without inventing a "system" actor.
- The current role gate (`pit_boss`, `admin`) sits on the *client-callable* entry. The internal accrual function is not client-callable. Settlement authority, meaning who may close, move, roll over or exclude, is already gated by the enclosing RPC. ADVICE: do not re-gate the internal function on role, or a floor role allowed to close could not complete the close.

### 4.4 Failure semantics (totality)

Under (b), any exception in accrual aborts the settlement. So accrual must be **total** over settled, eligible records. That makes review finding P1-3 and control 7 load-bearing:

| Today's raise (live body) | Under the target |
|---|---|
| `LOYALTY_SNAPSHOT_MISSING` | Impossible for a `settled` record: a missing pin makes the settlement state `not_computable`, and LA writes no row |
| `PLAYER_LOYALTY_MISSING` | LA provisions the balance row in the same transaction (MIGRATION-BOUNDARY item 7) |
| `LOYALTY_SLIP_NOT_CLOSED` | Impossible: invoked only by settlement |
| `FORBIDDEN` role / `UNAUTHORIZED` context | Not applicable to the internal function; the enclosing RPC's context applies |
| Unique violation on the once-per-record key | Idempotent no-op (replay); not an error |

What remains is infrastructure failure (lock timeout, deadlock, connection loss), which rolls back **both** writes. The operator sees the close fail and retries. That is honest, and there are no ghost states to recover.

### 4.5 The "owed" condition becomes an assertion

- Under (b), "settled ∧ eligible ∧ no ledger row" should be **empty** for every record settled after the cutover.
- The query survives as an **invariant check** (an integration test plus an optional admin health readout). It is not a queue and has no scheduler.
- **Default for history:** (b) mints only *at settlement*, so pre-target records are **not** retro-minted unless H-4.11 decides otherwise. That is the conservative default, and it removes the review's P1-4 hazard ("derived owed retro-mints history by default") without new machinery.

### 4.6 What is retired

- The `use-close-with-financial` and `use-move-player` accrual calls (`.catch(() => {})`), and the unused `useAccrueOnClose`
- The client-callable `rpc_accrue_on_close` entry. ADVICE: retire it. If an operator repair path is wanted, it belongs to the H-4.9 correction model, not to a second trigger.
- Browser ownership of the obligation (MIGRATION-BOUNDARY item 6)

### 4.7 Security considerations

- One fewer client-callable SECURITY DEFINER entry point once `rpc_accrue_on_close` is retired.
- The internal accrual function inherits ADR-018 governance (`SET search_path = ''`, not granted to `authenticated`).
- No new bypass or service-role context. Every accrual runs under an already-derived staff context (ADR-024, ADR-030). Option (a) would need a new non-staff context path.

## 5) Cross-Cutting Concerns

**Performance:**
- Settlement gains one bounded computation (a conversion over one row), one ledger insert and one projection update.
- Settlement now also takes the player's balance-projection row lock. A redemption for the same player at the same moment serialises behind the close. That contention is rare, milliseconds long, and the cost of a single lock discipline (control 6).

**Migration strategy (high level; not an EXEC):**
- Lands with the S1 settlement discipline, where the unified routine is created, and S2 (MIGRATION-BOUNDARY items 1, 6, 7).
- Hooks are removed only after the server path is live, so there is no window with zero or two accrual calls. Replays are harmless (once-per-record key).

**Observability:**
- The owed-set assertion (§4.5), plus the settle path in ledger metadata.
- A failed close surfaces as an operator-visible error, replacing today's silent `.catch`.

**Rollback:** re-enabling the hooks restores today's behaviour. Double accrual is prevented by the once-per-record key.

**Reporting effects:** stale-rollover and forced-close records now reach LA. Whether they earn is H-4.4. If they do, point totals rise; if not, nothing changes but the settlement state.

## 6) Alternatives Considered

### Alternative A: (a) LA server-side drain

- **Description:** Settlement only records state. A scheduled LA job selects "settled ∧ eligible ∧ no row" and accrues.
- **Tradeoffs:** Fully decouples the close latency from Loyalty, and an accrual failure never blocks a close. But:
  - It needs a scheduler. pg_cron is deferred under pilot containment, and the only precedent (the Vercel-cron relay) is reported down in production pending a cost decision (§1; unverified).
  - It needs a **non-staff execution context**, a new identity path against ADR-024/030. The drain has no `app.actor_id`, so it must invent a system actor or impersonate one (ADR-040 friction).
  - Balances lag by the poll interval, so an operator issuing a comp right after a close sees a stale balance.
  - "Owed" becomes a real work queue, which needs failure visibility and a recovery owner (review P1-3, CD-37 `recovery_owner: null`).
  - **By default it retro-mints all pre-target history** on first run (review P1-4) unless explicitly fenced.
  - H-6 admits it only if classified as a scheduled Authoring command (ADR-058 §4.5 bars an outbox consumer from authoring).
- **Why not proposed:** it adds scheduling machinery, a new identity path and a recovery surface. That is more machinery than (b) to solve the same obligation, and it fails the FIB §11 Q9 "necessary for the domain" test while an in-transaction path exists for all four settle paths.

### Alternative B: (b2) coordinator command for operator paths plus a drain for rollover and exclusion

- **Description:** Wrap close and move in a coordinator command (ADR-049 Option 1 packaging). Cover the embedded settle paths with a drain.
- **Tradeoffs:** Keeps PM unaware of Loyalty on operator paths, but runs **two mechanisms for one obligation**. That is the split-brain pattern this arc exists to remove. It still carries all of Alternative A's costs for two paths.
- **Why not proposed:** rollover and forced close already run with a staff actor inside an RPC, so no path needs a drain.

### Alternative C: keep the client hooks, fix the gaps

- **Description:** Add the accrual call to `ActiveSlipsPanel` and remove the `.catch`.
- **Why not proposed:** contradicts ADR-049's standing direction and control 8. The server close route, rollover and exclusion would still never accrue. The obligation stays in the browser.

## 7) Decisions Required

All decisions resolved by the human on 2026-09-18 (the frozen text is in `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`):

1. ~~Mechanism~~ → **(b)**: synchronous, inside the settlement transaction.
2. ~~Packaging~~ → **(b1)**, with the ownership wording **corrected**. Settlement *guarantees invocation* of the Loyalty boundary before commit; **Loyalty owns the obligation** and the disposition. This RFC's "settlement owns the obligation to invoke" is superseded because it created a second owner.
3. ~~Cross-context write / S-09~~ → **Explicitly accepted** by the human. S-09 is discharged.
4. ~~Actor~~ → The enclosing command's `app.actor_id` is the *execution* actor, not the historical operator of the play. `settle_path` is recorded.
5. ~~Failure semantics~~ → **Domain-precondition total.** Broken invariants and infrastructure failures fail closed. The existing ledger-plus-projection idempotency is **retained**.
6. ~~Retirement~~ → Hooks, `useAccrueOnClose` and the client `rpc_accrue_on_close` are retired. Repair goes to H-4.9.
7. ~~Owed~~ → An **assertion**. The disposition is **derived, not stored**: `accrued` (including 0 points) | `ineligible` | `not_computable`; `abandoned` resolves per H-4.4. No retro-mint unless H-4.11 authorizes it.

## 8) Open Questions (become successor-PRD entry checks per the H-3 ruling)

- Which staff roles may close a slip today versus mint an accrual? If a closing role is outside `pit_boss`/`admin`, the internal function must not inherit the client entry's role gate (§4.3). This needs an RLS/role check before the PRD.
- Stale rollover runs when an operator *starts* a new visit. Is the rollover operator an acceptable Category A actor for the old slip's accrual, or does the audit trail need a Category B "original operator" reference? This is an ADR-040 question.
- Should the owed-set assertion be exposed to admins (a read-only health view), or only run in CI integration tests? This is a pilot-containment question: the manual workaround is the query itself.
- Move settles one slip and opens another in the same RPC. Confirm the new slip's pin is built by the one pin constructor in the same transaction (S1 dependency).

## Links

- Terminal (under review): `docs/00-vision/loyalty-canonization/00-authority/TARGET-LOYALTY-ACCRUAL-ARCHITECTURE.md` (§2, §9 controls 5, 7, 8; §11 risks 1 and 5; §13 H-3)
- H-6 ruling: `docs/00-vision/loyalty-canonization/90-status/PHASE-6-RULINGS.md`
- H-6 RFC: `docs/02-design/RFC-LOYALTY-ACCRUAL-FACT-CLASS.md`
- Migration boundary: `docs/00-vision/loyalty-canonization/40-deliverables/MIGRATION-BOUNDARY.md` (items 1, 6, 7, 8)
- Adversarial review (P1-2, P1-3, P1-4): `docs/00-vision/loyalty-canonization/40-deliverables/ADVERSARIAL-ARCHITECTURE-REVIEW.md`
- PRD / EXEC: none. This arc writes neither (FIB §17).

## References

- ADR-049: `docs/80-adrs/ADR-049-operator-action-atomicity-boundary.md`
- ADR-040: `docs/80-adrs/ADR-040-identity-provenance-rule.md`
- ADR-039: `docs/80-adrs/ADR-039-measurement-layer.md`
- ADR-056: `docs/80-adrs/ADR-056-relay-worker-execution-environment.md`
- Pilot containment protocol: `docs/60-release/pilot_containment_protocol.md`
- Path table (Class B): `docs/00-vision/loyalty-canonization/30-references/CURRENT-STATE-ARCHITECTURE-MAP.md` §2
- Register: `docs/00-vision/loyalty-canonization/30-references/COMPLEXITY-DUPLICATION-REGISTER.md` (CD-37, CD-41)
