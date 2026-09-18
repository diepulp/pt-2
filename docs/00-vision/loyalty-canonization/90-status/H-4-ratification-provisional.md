The updated RFC is much stronger. The containment rule is exactly the right response to the drift alert: this arc may consume what VisitService and PlayerService hand across the already-approved H-3 seam, but it may not repair their lifecycle semantics in order to make Loyalty easier to reason about.

I would ratify §3.1 as both the H-4 admissibility test and a standing migration-boundary constraint. It gives you a reusable architectural question:

Can this H-4 answer be implemented entirely inside RatingSlip settlement + Loyalty accrual using data already supplied at the seam?

If yes, H-4 can decide it.
If no, record the finding and send it to the context that owns the missing semantics.

That is exactly the kind of containment discipline this refactor is supposed to produce.

Item 4 is now correctly reframed

The RFC demonstrates why this was never really a Loyalty policy choice.

For rollover, the upstream path does not know the true end of play. For both rollover and exclusion, the current path does not freeze the inputs needed to calculate theo. Producing a legitimate settled measurement would therefore require changes to upstream lifecycle behavior.

So H-4 cannot legitimately decide:

“Should this play earn?”

because that presupposes trustworthy measurement data that this arc does not own.

The contained answer is therefore sound:

upstream forces settlement
        ↓
current seam lacks sufficient governed measurement inputs
        ↓
no settled theo
        ↓
no base accrual

and the actual business questions remain deferred:

should forced-exclusion play eventually earn?
what is the true end of play for stale rollover?

Those belong in a lifecycle arc, not here.

One wording correction I would make

I would not make settle_path ∈ {rollover, exclusion} itself the permanent definition of abandoned.

The current proposal says those paths publish abandoned.

That works today, but it subtly couples the semantic state to the mechanism that caused settlement.

Imagine a future Exclusion refactor where PlayerService hands PM:

accurate end bound
final bet
complete duration
valid pin

The settlement may then be perfectly computable even though:

settle_path = exclusion

We would not want the old rule to force it into abandoned.

So I would freeze the relationship as:

Under the current upstream contracts, rollover and exclusion settlements lack the governed inputs required for settled theo and therefore resolve to abandoned. settle_path records the cause; it does not permanently define settlement state. A future lifecycle change supplying sufficient governed inputs requires an explicit successor ruling before these paths may become measurable/accruable.

That preserves containment without baking today's upstream deficiencies into eternal semantics.

This distinction matters:

settle_path
= why settlement happened

settlement_state
= what PM can validly conclude from available governed inputs

Those should stay orthogonal.

I would also soften “today's behaviour”

The RFC calls:

“abandoned, with no settled theo and no accrual” today's behaviour.

Operationally, yes: these paths currently yield no meaningful theo and no accrual.

Semantically, though, today they write:

status = closed
computed_theo_cents = 0

There is no abandoned concept today.

I'd say:

preserves today's effective business outcome while replacing the ambiguous zero sentinel with an explicit settlement state.

That is more exact. We're not merely documenting existing semantics; we're improving the representation of an existing outcome.

The containment rule itself should be frozen strongly

I would put something like this into the migration boundary:

Lifecycle containment. Loyalty canonization may not alter VisitService or PlayerService rules governing when or why a rating slip terminates, stale-rollover triggering, visit/slip status transitions, exclusion enforcement, or upstream end_time semantics. Cross-context interaction is limited to the ratified H-3 seam: upstream commands invoke RatingSlipService settlement and provide the data and settle_path already available to them. Any proposed Loyalty/measurement rule requiring additional upstream state or changed upstream behavior is an out-of-arc finding and requires a successor lifecycle decision.

That is clearer than merely saying “don't change VisitService.”

It specifies the legal seam.

The rest of H-4 looks compatible with the rule

The RFC's claim that items 1–3 and 5–11 pass containment looks sound at the architectural level.

The particularly useful examples are:

rounding/defaults/unit all live inside pin/settlement/accrual;
multiplier retirement is Loyalty policy;
pause treatment is PM settlement behavior—the unresolved pause-store implementation can remain PRD scope;
historical posture is a classification/no-rewrite choice;
corrections are Loyalty ledger facts;
mid-session reward retirement is Loyalty-owned;
retro-accrual is explicitly a Loyalty remediation/business choice rather than a Visit lifecycle rewrite.

And your check on rpc_resolve_current_slip_context matters: because it is RatingSlip-side and writes only rating_slip, touching that constructor doesn't violate the containment boundary.

One subtle benefit for H-5

Your observation about H-5 is important.

The same rule means H-5 may legitimately say:

ADR-019's ownership/formula/pinning text is wrong; reconcile it.

But H-5 may not solve an ADR inconsistency by sneaking in:

“VisitService should now close the slip differently.”

So §3.1 becomes a scope checker for the ADR reconciliation too.

That is a very useful guardrail.

My ruling

I would mark the containment direction GREEN, with the two wording adjustments:

settle_path is evidence/cause, not the permanent definition of abandoned.
Say item 4 preserves today's effective outcome while replacing the zero sentinel, rather than claiming abandoned is already today's behavior.

Then H-4 item 4 can freeze approximately as:

Item 4 — CONTAINED. Under the current VisitService and PlayerService contracts, rollover- and exclusion-caused settlements do not provide the complete governed measurement inputs required to establish settled theo. They therefore resolve to abandoned, with no settled theo and no base accrual. settle_path records the cause of settlement but does not itself define settlement state. This preserves today's effective no-theo/no-accrual outcome while removing the literal-zero sentinel. Whether these lifecycle paths should eventually provide sufficient inputs for measurement and accrual is deferred to a successor Visit/Exclusion lifecycle arc.

And yes: adopt §3.1 as a standing “must not change” rule.