"""WS8 — the convergence predicate, the `e3` obligation set with its dependency
map, and the emission of `ExecutionIntent` (PRD-096 E8, Appendix A items 7 and
8, §C.3; ADR-067-C §3.1, §3.2, §3.4; FIB §N Q7, Q8; SEC C7, threat T7).

Discharges (as SUPPORTING EVIDENCE) AC-10, AC-11, AC-17 · oracle P9, P11a-ii.
Verb: **order** (ADR-067-A §1.1) — this module orders the case's progression
past its gate: it evaluates obligations the ruling already fixed, fires a
predicate over them, and emits intent that carries a route a HUMAN chose. It
chooses nothing, ratifies nothing, resolves nothing.

THE PREDICATE (ADR-067-C §3.1 / AC-10 / oracle P9). `converge(case_state,
obligations) -> Convergence` implements WS1's `ConvergencePredicate`
Protocol. Its signature is STRUCTURALLY INCAPABLE of accepting
`ExecutionResult`: there is nowhere to pass one, and this module never names
`execution_result`, `post_build_proof` or `ExecutionResult` anywhere in its
source (asserted by AST in `test_lane2_convergence.py`) — so the T7 collapse
cannot arrive through `case_state` by the back door either. Convergence has
already fired before execution exists (§3.4); what execution returned is
post-build proof's input (WS9), never this predicate's. On failure it NAMES
which obligation is unsatisfied, in the obligation set's declared order.

THE TWO LIMBS. "A predicate over case state and obligations":
  obligations  — every obligation in the `e3` set is `satisfied`; a failure
                 NAMES the unsatisfied ones (AC-10)
  case state   — the vector must be THIS case's: a vector reading all
                 satisfied on a case with NO semantic basis cannot have been
                 derived from it (a grant needs a projection — WS3 refuses
                 assembly before intake), and the predicate REFUSES it loudly
                 rather than converging a case that has nothing to converge
                 on. In `e3` this limb is unreachable through `derive_
                 convergence` (statuses are derived from the same case); it
                 exists because `converge` is a public predicate over two
                 arguments and must not be fooled by a foreign vector.

THE `e3` OBLIGATION SET AND ITS DEPENDENCY MAP (Appendix A item 7 — "EXEC
names the dependency map"; FIB §N Q7 "what constitutes a blocking
contradiction"). Two obligations, each a pure read of the case, each named
with the case fields it depends on. A literal tuple, not a registry.

    human_route_authorized     depends on human_gate_decisions[],
                               invalidation_marks[]
        satisfied iff at least one gate record is a `grant` that no
        `basis_divergence` mark has superseded (§C.3 — a stale grant stops
        authorizing and remains readable). Two live grants is not an `e3`
        path; emission refuses it by count rather than ordering between them.

    contradictions_adjudicated depends on contradiction_marks[],
                               human_gate_decisions[], invalidation_marks[]
        A BLOCKING CONTRADICTION is a contradiction mark that has NOT YET been
        put before the human authority. The real `e3` join produces exactly
        one (two site observers report `theo_computation_site` differently —
        the very split the case exists to remediate), and Lane 2 NEVER
        resolves it (PRD-096 Appendix C: `contradiction_marks[]` is never
        resolved by Lane 2). What the case needs is not resolution but
        adjudication: the pending-gate payload carries every mark as evidence
        (WS6 `pending_gate_payload`), the human decides the route with the
        contradiction in view, and a CURRENT grant is that adjudication. So:
        satisfied iff there are no marks, or a current grant exists. The mark
        itself stays — readable, unresolved, exactly as the join left it.
        Without this obligation a contradiction would block nothing (item 7
        unmet) or block forever (P9 unreachable — `e3` must converge).

    HONEST LIMIT of the pure rule: "the grant was taken with the marks in
    view" is ordered by construction in `e3` (the join precedes the gate:
    `gate_recorder` requires `findings_joined`) and is not re-checked against
    the bound checkpoint here. A mark produced AFTER a grant, on an unchanged
    basis, would be a reopening concern (WS10) and is carried forward there.

WHY NOT LANE 1's `governance_state.obligation_status`. The envelope carries
it (`"absent"` for `e3`). It is GOVERNANCE MEANING — Lane 1's statement about
the codebase — and ADR-067-A §1.4 leaves every such fact semantically owned
by Lane 1; Lane 2 owns only COORDINATION obligations. Reading "absent" as an
unsatisfied Lane 2 obligation would reinterpret it (forbidden verb) and make
`e3` unconvergeable by construction, since that absence is the fracture the
case is opened to remediate.

THE INTENT (§C.3). `emit_execution_intent(store, case)` re-evaluates
convergence on the case AS IT IS (a carried-forward `convergence` value is
never trusted), refuses by name if it does not converge, and builds
`ExecutionIntent {case_id, basis_ref, route_authorization, scope,
obligations_at_convergence}`:
  route_authorization  from `human_gate.route_authorization()` and NOWHERE
                       else — the one constructor precondition for
                       `HumanGateGranted`, which checks the mark limb AND
                       the projection-at-bound-checkpoint limb (§C.3)
  basis_ref            DENOTES the immutable projection inside the checkpoint
                       the grant is bound to (`<case_id>@<bound_checkpoint_id>
                       #sgsl_projection`, §C.4) — a reference, not a minted
                       identity (ADR-067-D §4.4; no digest exists, threat T4)
  scope                the governed seam, `e3`; nothing wider is authorized.
                       The route bounds the artifact kind and travels inside
                       route_authorization, never as a free field
  obligations_at_convergence  the obligation vector the predicate fired on
RE-EMISSION ON THE REACTIVATED PATH (WS10, E10). `emit_execution_intent`
refuses a second emission only while the standing intent is CURRENT
(`eligibility.execution_intent_current`: the grant it carries is not
superseded). On a reopened case whose grant was superseded by the E9 fresh
call, the standing intent is not removed — it stays readable at its own
checkpoint and the result that answered it still cites it — and the next
convergence, under the human's NEW grant, succeeds it. Two current grants is
still refused by count.

`execution_intent` is DERIVED (Appendix C) and written through
`write_authority.derive()` with a rule that rebuilds the intent from the
case. The rule closes over the `HumanGateGranted` that `route_authorization`
returned, which read the case's OWN checkpoint history (the §C.4 basis is
DEFINED as the projection inside the bound checkpoint) — that is the case's
persisted past, not external information, and the determinism probe holds.
Stated plainly (skill rule 7): purity of that closure is not structural; it
is the store's non-destructiveness (nothing rewrites a checkpoint) that makes
the read repeatable.

VALIDATE BEFORE THE FIRST DURABLE WRITE (designing-python-apis). In
`emit_execution_intent` every refusal — not converged, no sole current grant,
stale authorization, an intent already standing — precedes the derivation of
`execution_intent`, the status/eligibility recalculation and the checkpoint.
Convergence itself IS evaluated first (its verdict gates authorization); it
is a pure derivation over the case, idempotent and unpersisted on refusal.

PERSISTENCE (FINDING 4, `human_gate.py`). The thread is at END after the
record. Progression is checkpointed by `CaseStore.persist_progression()`,
the one `update_state` site, which refuses while a gate is pending. This
module imports no runtime (`langgraph` appears nowhere here) and no
filesystem: the mechanism is the store's, and replacing the store would not
touch this module.

REPLACEABILITY (AC-11 / oracle P9 / ADR-067-C §3.2). This module does NOT
import `lane2.build_adapter` and names no handoff path, file format or
pipeline command. It emits a typed value. What consumes it is the adapter's
concern, and substituting the adapter changes nothing here — that is the
test, and `test_lane2_convergence.py` runs it with two adapters.

SMALLEST MECHANISM (oracle P11a-ii). One predicate, two obligations, one
emitter, two reference formatters, two exception types. Every construct is
exercised by `e3`: both obligations flip from unsatisfied to satisfied across
the real gate; the predicate names both before the grant and fires after it;
the emitter runs once per convergence; a second emission is refused. No
policy DSL, no rule engine, no registration API.

NOT DISCHARGED HERE (O-6). P9's external check is performed at WS12 by
reading this module's signature and import surface from outside the build,
and by substituting the adapter there. AC-17's enumeration is WS12's.

NO NEW DEPENDENCY (O-1). stdlib + `lane2` only.

Companions invoked (F-5): designing-python-apis — one narrow emitter, refusals
before mutation, no silent no-op; improving-python-code-quality — narrow
signatures over the sealed contract; testing-python-libraries — hand-rolled
negative cases, runner rejected per O-2; verifying-external-behavior — the
FINDING 4 probe (recorded in `human_gate.py`).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from lane2.contract import (
    CaseState,
    Convergence,
    ExecutionIntent,
    HumanGateGranted,
    Obligation,
    current_grants,
    execution_intent_current,
)
from lane2.eligibility import write_eligibility
from lane2.human_gate import CaseStore, derive_case_status, route_authorization
from lane2.write_authority import derive

__all__ = [
    "ConvergenceError",
    "NotConverged",
    "ObligationRule",
    "E3_OBLIGATIONS",
    "E3_OBLIGATION_IDS",
    "derive_obligations",
    "write_obligations",
    "converge",
    "derive_convergence",
    "evaluate_convergence",
    "basis_ref",
    "intent_ref",
    "emit_execution_intent",
]


class ConvergenceError(RuntimeError):
    """Base for every refusal in this module. Nothing durable was written."""


class NotConverged(ConvergenceError):
    """The predicate fired false; the message names the unsatisfied obligation(s)."""


# --------------------------------------------------------------------------
# The e3 obligation set — a literal with its dependency map
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class ObligationRule:
    """One coordination obligation: a pure read of the case, and the case
    fields it depends on (Appendix A item 7 — the dependency map)."""

    obligation_id: str
    rule: Callable[[CaseState], bool]
    depends_on: tuple[str, ...]


# `current_grants` (§C.3, the mark limb) lives in contract.py since WS10 so
# that the obligation below, the emitter, and the intent-currency predicate
# read ONE rule. Case order; nothing is ranked.


def _human_route_authorized(case: CaseState) -> bool:
    return len(current_grants(case)) >= 1


def _contradictions_adjudicated(case: CaseState) -> bool:
    return not case.contradiction_marks or _human_route_authorized(case)


E3_OBLIGATIONS: tuple[ObligationRule, ...] = (
    ObligationRule(
        "human_route_authorized",
        _human_route_authorized,
        ("human_gate_decisions", "invalidation_marks"),
    ),
    ObligationRule(
        "contradictions_adjudicated",
        _contradictions_adjudicated,
        ("contradiction_marks", "human_gate_decisions", "invalidation_marks"),
    ),
)

E3_OBLIGATION_IDS: tuple[str, ...] = tuple(o.obligation_id for o in E3_OBLIGATIONS)


def derive_obligations(case: CaseState) -> tuple[Obligation, ...]:
    """PURE. One `Obligation` per rule, in declared order."""
    return tuple(
        Obligation(o.obligation_id, "satisfied" if o.rule(case) else "unsatisfied")
        for o in E3_OBLIGATIONS
    )


def write_obligations(case: CaseState) -> tuple[Obligation, ...]:
    """Write `obligations` through the only lawful path for a derived field."""
    return derive(case, "obligations", derive_obligations)


# --------------------------------------------------------------------------
# The predicate — implements ConvergencePredicate (AC-10)
# --------------------------------------------------------------------------


def converge(case_state: CaseState, obligations: tuple[Obligation, ...]) -> Convergence:
    """ADR-067-C §3.1. Converged iff every obligation is satisfied; on failure
    names which are not, in declared order. Refuses a vector that is not the
    `e3` set, and refuses an all-satisfied vector on a case with no semantic
    basis — convergence is a predicate over THIS case's obligations, not over
    an arbitrary list."""
    ids = tuple(o.obligation_id for o in obligations)
    if ids != E3_OBLIGATION_IDS:
        raise ConvergenceError(
            f"convergence is a predicate over the e3 obligation set {E3_OBLIGATION_IDS}, got {ids}."
        )
    unsatisfied = tuple(o.obligation_id for o in obligations if o.status != "satisfied")
    if not unsatisfied and case_state.sgsl_projection is None:
        raise ConvergenceError(
            f"case {case_state.case_id!r} has no semantic basis, yet every obligation reads satisfied: "
            f"the vector was not derived from this case. Nothing converges without a basis."
        )
    return Convergence(converged=not unsatisfied, unsatisfied_obligations=unsatisfied)


def derive_convergence(case: CaseState) -> Convergence:
    """The rule handed to `derive()`: the predicate over the case's own
    obligation vector."""
    return converge(case, case.obligations)


def evaluate_convergence(case: CaseState) -> Convergence:
    """E8, in memory: obligations first, THEN the predicate over them — both
    written through `derive()`. Persisting is the emitter's job; a failed
    convergence is returned, named, and left unpersisted."""
    write_obligations(case)
    return derive(case, "convergence", derive_convergence)


# --------------------------------------------------------------------------
# References — denote, never mint (ADR-067-D §4.4)
# --------------------------------------------------------------------------


def basis_ref(case_id: str, bound_checkpoint_id: str) -> str:
    """The immutable projection inside the checkpoint a grant is bound to (§C.4)."""
    return f"{case_id}@{bound_checkpoint_id}#sgsl_projection"


def intent_ref(case_id: str, checkpoint_id: str) -> str:
    """The `execution_intent` inside the checkpoint that persisted it. What a
    result must cite to be recorded against the case (build_adapter.py)."""
    return f"{case_id}@{checkpoint_id}#execution_intent"


# --------------------------------------------------------------------------
# E8 — emit
# --------------------------------------------------------------------------


def emit_execution_intent(store: CaseStore, case: CaseState) -> tuple[ExecutionIntent, str]:
    """Fire the predicate on the case as it is; on success derive
    `execution_intent`, recalculate status and eligibility, persist, and
    return the intent with the reference a result must cite. Every refusal
    precedes the first durable write."""
    if case.execution_intent is not None and execution_intent_current(case):
        raise ConvergenceError(
            f"case {case.case_id!r} already carries a CURRENT execution intent; a second emission would "
            f"hand the pipeline the same case twice. Only an intent whose grant is superseded may be "
            f"succeeded (WS10 reopening, E10)."
        )
    # A standing intent whose grant is SUPERSEDED (E10) is not refused: it stays on the case, readable
    # at the checkpoint that persisted it (its `intent_ref`), and the derivation below SUCCEEDS it
    # under the new current grant — the reactivated path (ADR-067-B §2.5/§2.6; GATE_R6 §2: the
    # lawful path lives in the append-only collections and the single checkpoint lineage).
    conv = evaluate_convergence(case)
    if not conv.converged:
        raise NotConverged(
            f"case {case.case_id!r} has not converged: unsatisfied obligation(s) "
            f"{', '.join(conv.unsatisfied_obligations)} (ADR-067-C §3.1)."
        )
    grants = current_grants(case)
    if len(grants) != 1:
        raise ConvergenceError(
            f"{len(grants)} current grants on case {case.case_id!r}; exactly one is an e3 path. "
            f"Lane 2 does not order between live grants (P11a-ii — surfaced, not built)."
        )
    index = grants[0]
    auth: HumanGateGranted = route_authorization(store, case, index)  # the ONE constructor; may refuse as stale

    def rule(c: CaseState) -> ExecutionIntent:
        d = c.human_gate_decisions[index]
        return ExecutionIntent(
            case_id=c.case_id,
            basis_ref=basis_ref(c.case_id, d.bound_checkpoint_id),
            route_authorization=auth,
            scope=c.seam_id,
            obligations_at_convergence=c.obligations,
        )

    intent: ExecutionIntent = derive(case, "execution_intent", rule)
    derive(case, "case_status", derive_case_status)
    write_eligibility(case)  # build_adapter becomes eligible: converged + execution_intent_present
    checkpoint_id = store.persist_progression(case)
    return intent, intent_ref(case.case_id, checkpoint_id)
