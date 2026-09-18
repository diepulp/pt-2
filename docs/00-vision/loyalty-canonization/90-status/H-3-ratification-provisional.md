The RFC is directionally strong. I would approve H-3 with a few wording corrections before freeze, rather than return it for redesign. The proposed mechanism—accrue synchronously inside the settlement transaction through one shared settlement path—is the smallest architecture that actually closes the present failure mode. Today the browser chains settlement and accrual as separate transactions, swallows errors, and several server-side settlement paths never accrue at all.

The core target is therefore right:

settlement
   ↓
freeze measurement
   ↓
write settlement state + settled theo
   ↓
invoke Loyalty accrual
   ↓
ledger + balance projection
   ↓
COMMIT

anything fails → entire transaction rolls back

That removes the browser from the obligation entirely and makes all settlement paths obey the same rule.

My ruling on the seven H-3 decisions
#	Decision	Ruling
1	In-transaction accrual (b) vs drain (a)	RATIFY (b)
2	(b1) settlement invokes LA vs coordinator (b2)	RATIFY (b1), with ownership wording correction
3	Accept command-level cross-context write	RATIFY explicitly
4	Settling staff member is actor	RATIFY with semantic clarification
5	Totality + rollback	RATIFY with tighter definition of “total”
6	Retire browser/client accrual paths	RATIFY
7	Owed = assertion, not queue; no retro-mint by default	RATIFY
1. In-transaction accrual is the right mechanism

The drain solves a problem we don't actually need to create.

A drain would require a scheduler, a new non-staff identity posture, retry/recovery ownership, delayed balances, and historical fencing. The synchronous option already has a transaction and staff context available on every settlement path.

This is a good application of the smallness principle:

Don't introduce asynchronous recovery machinery when the authoritative action can complete atomically at the point where the obligation arises.

So I would ratify (b).

2. (b1) is right, but the ownership sentence currently contradicts the target

This is the main thing I would correct.

The RFC currently proposes:

“Settlement owns the obligation to invoke accrual. Loyalty owns accrual.”

But the target already says LA owns the accrual obligation. The RFC itself repeats that at the beginning.

Those shouldn't silently become two different ownership models.

What we actually mean is subtler:

PM / settlement
owns:
    guaranteeing that the handoff happens

LA
owns:
    deciding and fulfilling the accrual outcome

So I would record instead:

Settlement guarantees invocation of the Loyalty accrual boundary as part of completing settlement. Loyalty owns the accrual obligation and its outcome.

That preserves one domain owner.

PM does not suddenly own loyalty eligibility, conversion, rounding, ledger semantics, or points. It knows only:

“Settlement isn't complete until the required Loyalty boundary has been invoked.”

That makes (b1) acceptable without creating another semantic split.

3. Explicitly accept the cross-context write

Yes.

This is a real architectural choice and should not be disguised as implementation plumbing.

The settlement transaction crosses:

Play Measurement
        ↓
     Loyalty

and Loyalty writes its own ledger/projection. The RFC correctly recognizes this as a command-level cross-context write that needs human acceptance rather than accidental emergence.

I would ratify it precisely because it is so tightly constrained:

one invocation site;
one direction;
no event bus;
no scheduler;
no browser orchestration;
Loyalty still owns its writes.

That should discharge S-09 rather than trip it.

4. The actor model is good, with one semantic clarification

Using the staff member already present in app.actor_id is cleaner than manufacturing a fake "system" actor. All four paths already execute within staff-authenticated RPCs.

So:

close       → closing staff
move        → moving staff
rollover    → staff whose command caused rollover
exclusion   → staff creating the exclusion

is defensible.

But the audit semantics should explicitly say:

staff_id identifies the command actor whose action caused settlement/accrual, not necessarily the operator responsible for the historical play represented by the slip.

That matters particularly for stale rollover.

Someone opening a new visit tomorrow may cause yesterday's old slip to settle. They are the execution actor, not the historical gaming actor.

The proposed settle_path metadata is therefore valuable.

I would not invent a Category B/system actor unless ADR-040 later proves that necessary.

5. “Totality” is right conceptually, but the word is slightly overstated

The RFC says:

accrual is made total, so it cannot fail for any deterministic reason.

I'd narrow that to:

Accrual is domain-precondition total over every settlement state admitted by the target.

Meaning we eliminate expected business-precondition failures:

missing balance row → provision it;
not closed → impossible by call topology;
missing required measurement → settlement becomes not_computable;
duplicate → idempotent;
role check → handled by enclosing command.

But we shouldn't imply the function literally cannot encounter deterministic failures. Corrupt invariants, violated constraints, impossible stored states, etc. should still fail closed.

So the model becomes:

expected domain condition
        → deterministic outcome

broken invariant / infrastructure failure
        → transaction failure

That's stronger than pretending everything is recoverable.

One implementation invariant should also be explicit:

A duplicate ledger insertion must not update the balance projection twice.

If the once-per-record insert becomes an idempotent no-op, the projection mutation must also be skipped. The ledger + projection pair must be idempotent as a unit, not just the ledger insert.

That belongs downstream in the PRD/EXEC, but it's worth recording as an H-3 consequence.

6. Retire the client accrual path

Strong yes.

The browser hooks are the existing failure mechanism:

close succeeds
   ↓
browser tries accrue
   ↓
error swallowed
   ↓
system looks closed
but accrual vanished

The RFC correctly retires those hooks plus the client-callable accrual RPC.

Keeping rpc_accrue_on_close around as a “just in case” repair path would recreate a second trigger for the same obligation.

Repair should go through the later correction/reversal model, as proposed.

7. “Owed” should absolutely become an invariant, not a queue

This is one of the cleanest parts of the design.

After cutover:

settled
AND eligible
AND no accrual row

should be an impossible steady state.

Therefore the query is valuable as:

an integration assertion;
possibly a health check;
evidence that the architecture remains conformant.

But it should not become an operational queue requiring a worker.

And yes: no historical retro-mint by default.

Otherwise the first execution of an owed-record drain/query could suddenly alter historical balances before H-4.11 has decided whether that is legitimate.

One other wording issue I would fix

The success criterion says:

“4 of 4 settle paths reach exactly one accrual outcome.”

But the RFC later allows abandoned / not_computable / ineligible outcomes where LA writes no ledger row.

That's fine architecturally, but we should distinguish:

accrual outcome
≠
accrual row

A valid outcome may be:

accrued
ineligible
not_computable
abandoned

Only accrued necessarily creates the base accrual row.

So the invariant should be:

Every terminal rating-slip settlement deterministically reaches exactly one Loyalty disposition; every eligible settled record reaches exactly one durable accrual fact.

That prevents “exactly one accrual outcome” from later being interpreted as “every terminal slip must create a ledger row.”

Proposed H-3 disposition

I would freeze it roughly as:

H-3 — RATIFIED WITH CLARIFICATIONS.

Mechanism. Loyalty accrual is invoked synchronously inside the settlement transaction through the one shared settlement routine. No drain, scheduler, event, outbox, browser trigger, or database trigger participates in the obligation.

Ownership. Settlement guarantees invocation of the Loyalty accrual boundary before settlement may commit. Loyalty owns the accrual obligation, eligibility decision, points calculation, ledger write, balance projection, and resulting disposition.

Cross-context command. The PM→LA call is an explicitly accepted command-level cross-context write, contained to one invocation site. This discharges S-09 subject to successor SRM recording.

Actor. app.actor_id from the enclosing staff-authenticated command is the execution actor on every path. settle_path records whether settlement occurred through close, move, rollover, or exclusion. The actor identifies the command causing settlement, not necessarily the historical operator associated with the play.

Failure. Accrual is domain-precondition total. Expected domain conditions resolve deterministically; broken invariants or infrastructure failure abort the entire settlement transaction. Ledger creation and balance projection must be idempotent as one logical operation.

Disposition invariant. Every terminal settlement reaches exactly one Loyalty disposition. Every eligible settled record produces exactly one durable accrual fact.

Retirement. Browser accrual hooks, useAccrueOnClose, and the client-callable rpc_accrue_on_close are retired. Repair belongs to the H-4.9 correction model.

Owed invariant. For post-target records, settled ∧ eligible ∧ no accrual fact is an invariant violation, not a queue. Pre-target records are not retro-minted unless H-4.11 explicitly authorizes it.