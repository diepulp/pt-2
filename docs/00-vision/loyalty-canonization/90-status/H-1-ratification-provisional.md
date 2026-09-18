e review is good, and the new rpc_issue_mid_session_reward finding makes H-1 more consequential than it looked initially. I would accept A1–A4 and keep H-1 GREEN, with one final wording refinement: H-1 should freeze the sole-author invariant, not prescribe the eventual enforcement mechanism.

The most important new finding is C-2. The original RFC did indeed conflate “anything inserted into loyalty_ledger” with accrued_points. The review proves those are different semantic kinds: only base_accrual represents the H-3/H-2 accrued-points fact; promotion, manual reward and redemption are different ledger facts.

Worse, the second-author path means this is not just bad documentation:

intended:

settlement
   ↓
Loyalty accrual function
   ↓
base_accrual


current loophole:

authenticated caller
   ↓
rpc_issue_mid_session_reward(
    reason = base_accrual
)
   ↓
base_accrual

Because the unique key then causes the legitimate close-time accrual to no-op, this is a genuine authority violation, not merely an extra writer.

That absolutely belongs in the migration boundary and should block PRD entry.

C-1 is cleanly resolved

The review gives us the exact structural answer to the earlier ambiguity:

owning_context: RatingSlipService
authority_posture: estimated
class: telemetry_fact

So there is no contradiction in saying RatingSlipService is the semantic authority while the monetary measurement has only estimated financial authority. The SRL already models those as separate dimensions.

That is much stronger than leaving the distinction in prose.

C-3 is also better in the native SRL vocabulary

I agree completely with using:

may_be_authored_by: none
may_be_derived_by: LoyaltyService

rather than inventing something like derivation_only. The existing SRL shape already expresses exactly what H-3 requires.

One small precision I'd preserve in the eventual record:

No authoritative persisted representation of accrual_disposition may exist.

That still allows an API/view to expose the derived result. We are prohibiting a disposition column/table from becoming another authority source, not prohibiting consumers from seeing the derived value.

And keeping "owed" outside the disposition enum is correct:

accrued
ineligible
not_computable

are domain outcomes.

owed

means the invariant has been violated.

Very different concept.

C-4 sequencing is right

The successor SRL records should clearly wait for both H-4 and H-5. The review demonstrates why: historical theo, multiplier/rounding terms, abandoned semantics, units, and even the author inventory still depend on those gates.

So this sequence is cleaner:

H-1
  ↓
freeze intended semantics in PHASE-6-RULINGS

H-4
  ↓
settle policy meanings

H-5
  ↓
reconcile ADR basis

then
  ↓
SRL-RS-001
SRL-LOY-001

then
  ↓
PRD

And placing the implementation mismatches in MIGRATION-BOUNDARY.md in the meantime gives them a durable home instead of relying on a not-yet-created SRL record.

One adjustment to A2

I agree with this semantic rule:

base_accrual may be authored only by LoyaltyService's canonical accrual function.

But I would change:

“The enforcement hook is the once-per-record key plus a sole-author restriction.”

to:

“The enforcement obligation is once-per-record uniqueness plus sole-author enforcement for base_accrual; the implementation mechanism is determined by the successor PRD.”

Why?

Because H-1 should establish:

WHO may author it

not yet decide whether enforcement becomes:

an RPC input restriction,
DB constraint,
permission change,
function split,
enum tightening,
retirement of the mid-session RPC,
or some combination.

H-4.10 is explicitly deciding that RPC's fate.

We shouldn't let H-1 quietly preempt it.

I'd make the same subtle distinction for the no-persisted-disposition rule: establish the invariant now; let the later artifact choose the mechanical check.

One semantic boundary worth preserving

I would also make clear that:

accrued_points = base_accrual

means the original settled-play accrual fact, not necessarily the player's effective points after later corrections.

H-4.9 may later introduce:

base_accrual
+ adjustment
- reversal

Those correction facts should not become alternate authors of accrued_points. They modify the resulting ledger position while leaving the original accrual fact immutable.

That is consistent with the review's statement that adjustment/reversal are other ledger fact kinds.

Freeze recommendation

I would accept the proposed frozen text with only this substitution in the SRM-gap clause:

accrued_points means the immutable loyalty_ledger base_accrual fact produced from settled play and authored solely through LoyaltyService's canonical accrual boundary. Promotion, manual reward, redemption, adjustment and reversal are distinct ledger fact kinds. rpc_issue_mid_session_reward can currently author base_accrual through its caller-supplied reason; this is a registered second-author gap blocking PRD entry, with that RPC's fate reserved to H-4.10. The semantic enforcement obligation is once-per-record uniqueness plus sole-author enforcement of base_accrual; the successor PRD determines the enforcement mechanism.

Everything else in the proposed frozen H-1 text can stand.