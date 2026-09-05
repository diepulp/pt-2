"""WS6 — human-gate suspend/resume, gate binding, and the gate-recording
capability (PRD-096 E6, §C.3, §C.4, §C.7; FIB §L Q6; SEC C2).

Discharges (as SUPPORTING EVIDENCE) AC-7 · oracle P12 · SEC C2 (threat T2).
Verb: **bound** (ADR-067-A §1.1) — this module binds a human decision to the
case and to the runtime checkpoint it was granted against, and bounds what
that decision may authorize. It chooses nothing: `e3` projects TWO permitted
routes, and the only lawful route selection is the human's HG-4.

WHAT ONE SUSPEND / RESUME DOES, IN ORDER (DEC-097-11 — BINDING)
  1. suspend  — `suspend_for_gate()` refuses unless `case.eligibility` says
                `gate_recorder` is ELIGIBLE (E5 precedes E6; the verdict is
                READ, never re-derived here), derives `case_status`, and runs
                the one-node graph on the pinned runtime until `interrupt()`.
                The runtime checkpoints the FULL `CaseState` (pending gate,
                preserved evidence, required authority — §N Q9) to the
                file-backed store, under `thread_id = case_id`.
  2. wait     — the process may end here. `list-pending-gates` reads the
                store from any later process (P12: kill the process, resume).
  3. resume   — `record_gate_decision()` receives the human's four claims
                (ONLY as `HumanGateClaims`) and validates EVERYTHING that can
                be validated BEFORE delivering the resume value to the
                runtime (FINDING 2): the gate is still pending, HG-4 is a
                member of the pending basis's `permitted_sdlc_routes`. Then
                the DEC-097-11 "validate currency" step — WS7's RESUME
                PRECONDITION (ADR-067-D §4.5): `resume.revalidate_on_resume()`
                re-runs Lane 1 through WS2's one site, compares, invalidates on
                divergence, recalculates eligibility; the re-established basis
                is PERSISTED by re-presenting the gate at a NEW checkpoint
                (FINDING 3); a moved basis REFUSES the act — the human decided
                on a basis that no longer exists, so nothing is delivered and
                the gate now shows the moved basis for a fresh decision. WS6
                carried no comparison in this slot (see SELF-FOUND DEFECT).
  4. record   — INSIDE the restarted node, AFTER `interrupt()` returns:
                claims -> read `bound_checkpoint_id` FROM THE RUNTIME ->
                `assemble_gate_record()` -> ONE `append()`. Nothing
                non-idempotent precedes `interrupt()`.

SELF-FOUND DEFECT (mutation harness, 2026-09-03). The first draft compared
"the projection at the latest checkpoint" with "the projection in the node's
state" (in-node) and with "the projection at the pending checkpoint" (in the
recorder) as the currency step. Both comparisons read the SAME checkpoint
twice and could never fail — the harness removed them and the suite stayed
green. They were deleted rather than kept as decoration: a check that
cannot fail is not a check, and would have let WS7 believe currency was
already validated. Currency that CAN fail lives in `route_authorization()`
(the bound checkpoint's projection vs the case's current one — a real
divergence once WS7 or a reopen replaces the projection) and, at record
time, in WS7's re-mediation, which must sit in the recorder before delivery.

NOTHING BEFORE `interrupt()` BUT A PURE READ. The runtime restarts an
interrupted node from its beginning on resume — CONFIRMED on the pin by WS11
(side effects 1 -> 2) and again here (node body ran twice for one grant) — so
any append placed before `interrupt()` manufactures a SECOND human-authority
record for ONE human act (DEC-097-11). The only statement before the call is
`pending_gate_payload(case)`, a pure function of the case: re-executing it
yields the same value, which is the idempotency proof DEC-097-11 requires to
be stated at the call site. `test_lane2_human_gate.py` asserts the order by
AST and by counting records across a real interrupt/resume cycle.
DOCUMENTATION (OSS surface, fetched via context7 2026-09-04): docs.langchain.
com/oss/python/langgraph/interrupts — "the node restarts from the beginning
of where interrupt was called"; "side effects called before an interrupt
should be idempotent because interrupts re-run the nodes they were called
from"; "place side effects after the interrupt call". The rule this module
enforces is the documented rule; the double-append hazard is its direct
consequence.

`granted_by` IS EXPLICIT (DEC-097-10). It reaches this module only inside a
`HumanGateClaims`, which has no defaults. This module imports neither `os`,
`getpass`, `pwd`, `subprocess` nor `socket`, and names no ambient principal.
What HG-2 proves is ATTRIBUTION, not non-repudiation (PRD-096 §C.7).

THE BINDING (SEC C2, §C.4, oracle P8). `bound_checkpoint_id` is the id of
the runtime checkpoint at which the case is suspended WHEN THE RESUME VALUE IS
DELIVERED — since WS7, the checkpoint the resume act itself created by
persisting the re-established basis, whose `revalidation_log` carries the
fresh call. It is NOT the checkpoint `list-pending-gates` showed: that one
holds the carried-forward basis, and P8 asks that a decision taken after a
revalidation point trace to a re-derived basis, not a carried-forward one.
The two checkpoints' projections are EQUAL (or the act was refused), so what
the human saw is what the bound checkpoint holds. It is READ from the runtime
by the gate recorder, never minted here (ADR-067-D §4.4) and never supplied
by the operator (it is capability-produced, GC-2). The decision's semantic
basis IS the immutable `sgsl_projection` inside that checkpoint; `case_at()`
reads it back.

CURRENCY (§C.3). `route_authorization()` is the ONE way a `HumanGateGranted`
is built for `e3`. Its precondition: the decision is a grant bound to THIS
case, no `basis_divergence` invalidation mark targets it (the EXISTING
semantic-invalidation path, ADR-067-B §2.5 — no parallel staleness
mechanism), and the projection at its bound checkpoint still EQUALS the
case's current projection (the §C.4 definition of the basis). A decision
that fails this STOPS AUTHORIZING and REMAINS READABLE (ADR-067-B §2.6) —
nothing in this package can remove a gate record.

FINDING 1 — the sealed contract was not checkpointable (2026-09-03, verified
on the pin). `pickle`, `copy.deepcopy` and the checkpointer's serializer all
failed on `ImmutableProjection` (slot assignment refused). Closed by a
`__reduce__` on the projection (WS1 `contract.py`) that reconstructs from a
DEEP COPY — no live alias, every write path still closed after reload. The
store serializes with `pickle_fallback=True`: a case with a projection cannot
take the msgpack path (it carries a non-dataclass), so it is always pickled.
DOCUMENTATION (OSS surface, fetched via context7 2026-09-04): docs.langchain.
com/oss/python/langgraph/checkpointers "Serialization with pickle" —
`JsonPlusSerializer(pickle_fallback=True)` is the documented way to persist
state values the msgpack encoder does not support. That the projection is
ALWAYS pickled, and that `__reduce__` is what makes it reconstructable, is
pin-verified by probe only.

FINDING 2 — a REJECTED resume value is REPLAYED (2026-09-03, verified on the
pin). If the node raises AFTER `interrupt()` returned, the delivered resume
value is kept as a pending write; the NEXT `Command(resume=...)` is ignored
and the node sees the OLD value again. A refusal after delivery therefore
strands the thread. Consequence, binding on this module and on WS7: every
validation of the human's input — claim shape, HG-4 membership, currency of
the pending basis — runs in the recorder BEFORE the resume value is handed
to the runtime. The in-node checks are the last line; they hold the same
conditions on the same data and are unreachable through the recorder. WS7's
fresh re-mediation on resume (ADR-067-D §4.5) must likewise land BEFORE
delivery, in the recorder, or a diverged basis strands the case.
DOCUMENTATION (OSS surface, fetched via context7 2026-09-04): NOT DOCUMENTED.
The interrupts and graph-api pages describe only the successful resume (the
resume value becomes `interrupt()`'s return); nothing on the OSS surface
states what happens to a delivered resume value when the node then raises.
FINDING 2 is PROBE-ONLY — warrant for 1.2.11, direction for any other pin.

FINDING 3 — how a revalidated case is PERSISTED while the gate stays pending
(WS7, 2026-09-03, verified on the pin). The node restarts from the checkpoint,
so a case revalidated in the recorder reaches the record only if it is
checkpointed first. Two mechanisms were probed:
  * `update_state(...)` — REJECTED. In every `as_node` variant (None, the gate
    node, `__start__`) the pending interrupt is DROPPED: `get_state().interrupts`
    is empty afterwards, so `list-pending-gates` would show nothing while the
    human is deciding; with `as_node="gate"` the node is considered done and
    the subsequent `Command(resume=)` APPENDS NOTHING — the grant vanishes.
    It is also a runtime construct no `e3` path needs (P11a-ii).
  * a FRESH-INPUT `invoke({"case": revalidated})` on the suspended thread —
    ADOPTED. The runtime starts a new run from START, the node re-executes its
    ONE pure read and interrupts again with the payload of the REVALIDATED
    case, a NEW checkpoint is written, the old checkpoint stays readable, and
    the next `Command(resume=)` runs the node on the revalidated case and
    appends EXACTLY ONE record (probe: `append@B` once, `append@A` never). This
    is `suspend_for_gate`'s own mechanism, factored into `_suspend()`; WS7
    adds NO runtime construct. Probe: `verify_lane2_runtime_pin.py` env,
    langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 / Python 3.14.6.
    DOCUMENTATION (OSS surface, fetched via context7 2026-09-04): docs.
    langchain.com/oss/python/langgraph/graph-api "Input to invoke or stream"
    — a plain input dict on an existing thread "restarts from __start__",
    whereas `Command(update=...)` resumes from the latest checkpoint. That is
    the half this mechanism relies on and it is documented. NOT documented:
    doing so on a thread PAUSED AT AN INTERRUPT (the old interrupt is
    superseded by the new run's interrupt; the old checkpoint stays readable)
    — pin-verified by executed probe only, warrant for 1.2.11, direction for
    any other.

FINDING 4 — how a case is PERSISTED once it has progressed PAST its gate
(WS8, 2026-09-04, verified on the pin). After the record the thread is at END:
`get_state().next == ()`, no interrupt, no task. Convergence and the
execution intent (E8) and the adapter's result (E9's input) are derived on
the case in memory and must reach the store, or "kill the process, resume"
(P12) loses them. A fresh-input `invoke` is WRONG here — it re-presents the
GATE (the node's one act is to interrupt). `update_state(as_node=GATE_NODE)`
ON A THREAD AT END was probed: it writes a NEW checkpoint carrying the
progressed case, `next` stays `()`, no interrupt appears, the prior checkpoint
stays readable, a fresh store reads the progression, and the gate can still
be re-presented afterwards by the fresh-input invoke (WS10's reopening will
need that). On a SUSPENDED thread the same call still DROPS the pending
interrupt (FINDING 3 re-confirmed on the same probe) — so
`CaseStore.persist_progression()` REFUSES while a gate is pending; the resume
act persists a suspended case, nothing else does. That is the ONE
`update_state` site in Lane 2, exercised by every `e3` progression past the
gate. Pin: langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 / Python
3.14.6. DOCUMENTATION (OSS surface, fetched via context7 2026-09-04,
ADR-067-B §2.3): docs.langchain.com/oss/python/langgraph/checkpointers
("Update state": `update_state` creates a NEW checkpoint with the updated
values WITHOUT modifying the original; values pass through reducers — the
`case` channel has none, so the write replaces) and
docs.langchain.com/oss/python/langgraph/use-time-travel ("From a specific
node": with `as_node` the checkpoint records that node as the producer and
execution resumes from its SUCCESSORS — for `gate` that is END, hence
`next == ()`). NOT DOCUMENTED on that surface: the interaction with a
PENDING interrupt (FINDING 3) — that half is pin-verified by executed probe
ONLY (warrant for 1.2.11, direction otherwise).

FINDING 5 — the gate is RE-PRESENTED on a thread at END after repeated
`update_state` (WS10, 2026-09-04, verified on the pin). A reopened case
(E10) reaches the human again through `suspend_for_gate` — the SAME
fresh-input invoke as E6 and FINDING 3, now on a thread that has been at END
through four `update_state` writes (intent, result, proof, reopen). Probe
(langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 / Python 3.14.6): the
invoke started a new run from `__start__`, the node interrupted with the
payload of the REOPENED case (the progressed values were carried, nothing
lost), a new checkpoint was written, `Command(resume=)` then ran the node
ONCE and appended exactly one record (`append@B` once, `append@A` never
again), a further `update_state` at END succeeded, every prior checkpoint
(nine ids) stayed readable by id, and `get_state_history` listed them all
newest-first in order — the superseded cycle's position readable at its own
checkpoint. No runtime construct is added: reopening composes E6's mechanism.
DOCUMENTATION (OSS surface, fetched via context7 2026-09-04, BEFORE this
finding was written): docs.langchain.com/oss/python/langgraph/graph-api
("Correctly resuming graph execution": a plain input dict "restarts from
__start__", whereas `Command(update=)` resumes from the latest checkpoint);
docs.langchain.com/oss/python/langgraph/checkpointers ("Update state":
`update_state` "creates a new checkpoint with the updated values without
modifying the original"); docs.langchain.com/oss/python/langgraph/
use-time-travel ("Fork": it "does not roll back the original execution
history, which remains intact"; "From a specific node": `as_node` resumes
from the node's successors); docs.langchain.com/oss/python/langgraph/
add-memory (`get_tuple(config)` with `checkpoint_id`; `get_state_history`).
NOT documented on that surface: a fresh input on a thread that is at END
after `update_state` writes — that composition is pin-verified by executed
probe only (warrant for 1.2.11, direction for any other pin).

WHAT IS STRUCTURAL AND WHAT IS NOT (skill rule 7)
  * The human-only leaves cannot reach a record except via `HumanGateClaims`
    (structural, WS3). The record is appended only through `append()` under
    `GATE_RECORDER` (structural, WS3).
  * "Exactly one record per human act" is NOT structural in Python; it is
    enforced by the ordering above and proven by the real-cycle test.
  * `HumanGateGranted` is constructible by anyone who types its name; what is
    structural is that `e3` has NO OTHER constructor and this module's
    precondition is the only route the coordinator is given (AC-7 is
    discharged at WS12 by running the stale-decision case on the persisted
    store, not by this module's tests — O-6).

SMALLEST MECHANISM (oracle P11a-ii). One `StateGraph` with ONE node, one
`interrupt()`, one `Command(resume=)`, ONE `update_state` at END (WS8,
FINDING 4), `SqliteSaver` on one file, and reads of the saver's own tuples.
No subgraph, no conditional edge, no reducer, no fork, no time travel.
`CaseStore` is the thinnest PT-2 wrapper over those calls; every method is
exercised by `e3`: `pending` / `list_pending` (list-pending-gates), `latest`
and `case_at` (binding + currency), `persist_progression` (convergence,
intent, and the adapter's result).

PLACEMENT (SEC C8). File-backed store under `lane2/.cases/` (git-ignored by
WS11). Never truncated, compacted or deleted by this package. Not the PT-2
application database — that would be an expansion trigger.

NO NEW DEPENDENCY (O-1). stdlib + the two pinned runtime packages.

Companions invoked (F-5): verifying-external-behavior — four executed probes
against the pin (serializability, in-node checkpoint id, node restart,
rejected-resume replay) plus WS7's two (fresh-input invoke on a suspended
thread; update_state x3, FINDING 3) plus WS8's one (update_state at END,
FINDING 4, with the OSS documentation fetched via context7 and cited
there); testing-python-libraries — fixture design and
hand-rolled cases, runner rejected per O-2; building-python-clis — command
structure only, Click/Typer and CliRunner rejected per O-1/O-3 (see cli.py).
"""
from __future__ import annotations

import pathlib
import sqlite3
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Callable, TypedDict

from langgraph.checkpoint.serde.jsonplus import JsonPlusSerializer
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

from lane2.contract import (
    CaseState,
    CaseStatus,
    Eligibility,
    HumanGateDecision,
    HumanGateGranted,
    execution_intent_current,
    execution_result_current,
    post_build_proof_current,
)
from lane2.resume import revalidate_on_resume
from lane2.semantic_boundary import SemanticBoundaryError
from lane2.write_authority import (
    GATE_RECORDER,
    HumanGateClaims,
    WriteAuthorityError,
    append,
    assemble_gate_record,
    derive,
)

__all__ = [
    "DEFAULT_STORE",
    "GATE_NODE",
    "REQUIRED_HUMAN_CLAIMS",
    "HumanGateError",
    "GateNotEligible",
    "NoPendingGate",
    "StaleGateDecision",
    "BasisDivergedOnResume",
    "PendingGate",
    "CaseStore",
    "pending_gate_payload",
    "governed_resolution",
    "derive_case_status",
    "suspend_for_gate",
    "record_gate_decision",
    "route_authorization",
]

#: lane2/human_gate.py -> lane2/.cases/cases.sqlite (git-ignored, WS11)
DEFAULT_STORE = pathlib.Path(__file__).resolve().parent / ".cases" / "cases.sqlite"
GATE_NODE = "gate"
#: HG-1..HG-4 — what the human must supply, and all the human supplies.
REQUIRED_HUMAN_CLAIMS: tuple[str, ...] = ("decision", "granted_by", "rationale", "selected_route")


class HumanGateError(RuntimeError):
    """Base for every refusal in this module. Nothing was written."""


class GateNotEligible(HumanGateError):
    """`gate_recorder` is not eligible on this case; names the predicate."""


class NoPendingGate(HumanGateError):
    """The store holds no suspended gate for this case."""


class StaleGateDecision(HumanGateError):
    """The decision's bound basis has since moved: it stops authorizing and
    remains readable as evidence (ADR-067-B §2.6)."""


class BasisDivergedOnResume(HumanGateError):
    """WS7 (ADR-067-D §4.5): the resume precondition found the basis moved
    since the gate was shown. Nothing was delivered; the re-established basis
    is persisted and the gate is re-presented on it for a fresh decision."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------
# Pure functions over the case
# --------------------------------------------------------------------------


def _gate_recorder_verdict(case: CaseState) -> Eligibility | None:
    return next((e for e in case.eligibility if e.capability_id == "gate_recorder"), None)


def pending_gate_payload(case: CaseState) -> dict[str, Any]:
    """PURE. What the suspended case shows the human: the pending gate, the
    preserved evidence and the required authority (§N Q9). Plain data, so
    the runtime can persist it as the interrupt value. Evidence is carried in
    CASE order — competing sites are never sorted here (AC-15)."""
    proj = case.sgsl_projection
    if proj is None:
        raise GateNotEligible("no semantic basis: nothing to gate.")
    basis = case.sgsl_basis
    return {
        "case_id": case.case_id,
        "seam_id": case.seam_id,
        "sgsl_basis": None if basis is None else asdict(basis),
        "human_decision_required": bool(proj.human_decision_requirement.required),
        "permitted_sdlc_routes": list(proj.permitted_sdlc_routes),
        "required_human_claims": list(REQUIRED_HUMAN_CLAIMS),
        "evidence": {
            "capability_findings": [asdict(f) for f in case.capability_findings],
            "contradiction_marks": [asdict(m) for m in case.contradiction_marks],
            # WS10 (E10): on a re-presented gate the human sees WHICH findings, marks and
            # prior decisions the proof or the moved basis invalidated. Additive record,
            # case order; empty on a first gate. Nothing is filtered or summarized.
            "invalidation_marks": [asdict(m) for m in case.invalidation_marks],
        },
        "prior_gate_decisions": len(case.human_gate_decisions),
    }


def governed_resolution(case: CaseState) -> bool:
    """THE POST-BUILD GOVERNED RESOLUTION CONDITION (WS9; PRD-096 Appendix C
    `case_status` row; ADR-067-C §3.4 as amended; FIB §J item 2(f); oracle
    P11b). PURE over the case. A governed case is RESOLVED iff
      1. a post-build proof STANDS and its verdict is `conformant` — every
         prior claim, evidence dependency and remediation assumption survived
         the proof's re-evaluation (E9), AND
      2. EVERY coordination obligation is `satisfied` NOW — over the basis the
         proof's own fresh call (§C.5) re-established, not the vector the
         case converged on. AC-12: a successful `ExecutionResult` beside an
         unsatisfied obligation does NOT resolve.
    It reads NO execution status. `execution_result.status` is an input the
    proof CONSUMED (it fails the proof by name — `execution_intent` as the
    invalidated remediation assumption); it is never a term of resolution.
    "closed NEVER follows execution status" is this function's shape, and
    `test_lane2_post_build_proof.py` runs the negative case against it."""
    proof = case.post_build_proof
    return (
        proof is not None
        and proof.verdict == "conformant"
        and bool(case.obligations)
        and all(o.status == "satisfied" for o in case.obligations)
    )


def derive_case_status(case: CaseState) -> CaseStatus:
    """PURE rule for the derived `case_status`, as far as `e3` reaches by E10.
    Latest state first, reading CURRENCY (contract.py, WS10) rather than
    mere presence — a reopened case carries its superseded intent, result and
    proof forward, readable, without their being its position:
      closed                     a CURRENT post-build proof stands AND the
                                 governed resolution condition holds (WS9)
      reopened                   a CURRENT proof stands and it does NOT — the
                                 proof named what it invalidated, or an
                                 obligation is unsatisfied on the
                                 re-established basis. Holds from the proof
                                 through the reopen act and the re-presented
                                 gate, until the human's re-decision (the next
                                 fresh call) supersedes the proof by position
                                 (WS10); the pending gate itself is a store
                                 fact (`pending()` / list-pending-gates)
      awaiting_post_build_proof  a CURRENT result stands (answers the current
                                 intent; not the superseded cycle's)
      executing                  a CURRENT intent stands (its grant current)
      converged                  the predicate fired true (transient in `e3`:
                                 intent is emitted in the same act)
      suspended_for_human_gate   gate recorder eligible, no gate act yet
      open                       otherwise
    WS6 wrote the last two; WS8 added the middle three; WS9 the first two;
    WS10 made the first four read currency. Nothing here reads an execution
    STATUS: `execution_result.status` is post-build proof's input (ADR-067-C
    §3.4), never a coordination state."""
    if post_build_proof_current(case):
        return "closed" if governed_resolution(case) else "reopened"
    if execution_result_current(case):
        return "awaiting_post_build_proof"
    if execution_intent_current(case):
        return "executing"
    if case.convergence is not None and case.convergence.converged:
        return "converged"
    v = _gate_recorder_verdict(case)
    if v is not None and v.status == "eligible" and not case.human_gate_decisions:
        return "suspended_for_human_gate"
    return "open"


# --------------------------------------------------------------------------
# The store — thinnest wrapper over the pinned runtime
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class PendingGate:
    """A suspended gate as read from the store: the checkpoint it binds to,
    the interrupt payload the human sees, and the case at that checkpoint."""

    case_id: str
    bound_checkpoint_id: str
    payload: dict[str, Any]
    case: CaseState


class _GateState(TypedDict):
    case: CaseState


class CaseStore:
    """One file-backed checkpoint store for the `e3` case, `thread_id ==
    case_id`. Opens the sqlite file, owns the compiled one-node graph, and
    reads its own tuples. It has no delete, truncate, rewrite or fork method:
    non-destructiveness governs the store (ADR-067-B §2.6).
    `persist_progression` only ever APPENDS a checkpoint at END (FINDING 4)."""

    def __init__(self, path: pathlib.Path = DEFAULT_STORE, *, clock: Callable[[], str] | None = None) -> None:
        path = pathlib.Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self._conn = sqlite3.connect(str(path), check_same_thread=False)
        # pickle_fallback: a case with a projection is never msgpack-able (FINDING 1).
        self._saver = SqliteSaver(self._conn, serde=JsonPlusSerializer(pickle_fallback=True))
        self._clock: Callable[[], str] = clock if clock is not None else _now
        self._app = _build_graph(self).compile(checkpointer=self._saver)

    def close(self) -> None:
        self._conn.close()

    def __enter__(self) -> "CaseStore":
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    @staticmethod
    def _cfg(case_id: str, checkpoint_id: str | None = None) -> dict[str, Any]:
        c: dict[str, Any] = {"thread_id": case_id}
        if checkpoint_id is not None:
            c["checkpoint_id"] = checkpoint_id
        return {"configurable": c}

    def latest(self, case_id: str) -> tuple[CaseState, str] | None:
        """The case at the latest checkpoint of its thread, and that
        checkpoint's id — read from the runtime's own tuple."""
        tup = self._saver.get_tuple(self._cfg(case_id))
        if tup is None or "case" not in tup.checkpoint["channel_values"]:
            return None
        return tup.checkpoint["channel_values"]["case"], tup.config["configurable"]["checkpoint_id"]

    def case_at(self, case_id: str, checkpoint_id: str) -> CaseState:
        """The historical case inside the checkpoint a decision is bound to
        (§C.4) — its `sgsl_projection` IS the decision's semantic basis.
        Documented read: `get_tuple(config)` with `configurable.checkpoint_id`
        returns that checkpoint rather than the latest (docs.langchain.com/oss/
        python/langgraph/add-memory, fetched via context7 2026-09-04)."""
        tup = self._saver.get_tuple(self._cfg(case_id, checkpoint_id))
        if tup is None or "case" not in tup.checkpoint["channel_values"]:
            raise HumanGateError(f"no checkpoint {checkpoint_id!r} for case {case_id!r}.")
        return tup.checkpoint["channel_values"]["case"]

    def pending(self, case_id: str) -> PendingGate | None:
        st = self._app.get_state(self._cfg(case_id))
        if not st.interrupts or "case" not in st.values:
            return None
        return PendingGate(
            case_id=case_id,
            bound_checkpoint_id=st.config["configurable"]["checkpoint_id"],
            payload=st.interrupts[0].value,
            case=st.values["case"],
        )

    def persist_progression(self, case: CaseState) -> str:
        """Checkpoint a case that has progressed PAST its gate (WS8: convergence
        and intent; the adapter's result) and return the new checkpoint id.
        REFUSES while a gate is pending — `update_state` drops the interrupt
        there (FINDING 3/4); a suspended case is persisted by the resume act
        only. REFUSES a case with no thread — nothing progresses past a gate
        it never reached. The prior checkpoint stays readable (§2.6)."""
        if self.pending(case.case_id) is not None:
            raise HumanGateError(
                f"case {case.case_id!r} is suspended for a human gate: progression is persisted "
                f"by the resume act, never written over a pending interrupt (FINDING 3)."
            )
        if self.latest(case.case_id) is None:
            raise HumanGateError(f"case {case.case_id!r} has no thread: nothing has progressed past a gate.")
        cfg = self._app.update_state(self._cfg(case.case_id), {"case": case}, as_node=GATE_NODE)
        return cfg["configurable"]["checkpoint_id"]

    def list_pending(self) -> tuple[PendingGate, ...]:
        """Every suspended gate in the store, in the order the store lists
        its threads (a listing, not a ranking)."""
        seen: list[str] = []
        for cp in self._saver.list(None):
            tid = cp.config["configurable"]["thread_id"]
            if tid not in seen:
                seen.append(tid)
        out = [p for tid in seen if (p := self.pending(tid)) is not None]
        return tuple(out)


def _claims_from(raw: Any) -> HumanGateClaims:
    """The human-only leaves arrive ONLY here, ONLY as the four named claims.
    A resume value of any other shape is refused."""
    if not isinstance(raw, dict) or set(raw) != set(REQUIRED_HUMAN_CLAIMS):
        raise HumanGateError(
            f"resume value must carry exactly the human claims {REQUIRED_HUMAN_CLAIMS}, "
            f"got {list(raw) if isinstance(raw, dict) else type(raw).__name__}."
        )
    return HumanGateClaims(**raw)


def _build_graph(store: CaseStore) -> StateGraph:
    def gate(state: _GateState) -> dict[str, Any]:
        case = state["case"]
        # ---- BEFORE interrupt(): a PURE read of the case and nothing else. ----
        # Idempotency proof (DEC-097-11): pending_gate_payload is a function of
        # `case` alone; the restarted node recomputes the same value.
        raw = interrupt(pending_gate_payload(case))
        # ---- AFTER interrupt(): the resume value has arrived. ------------------
        claims = _claims_from(raw)
        bound = store.latest(case.case_id)  # READ from the runtime: GC-2 is capability-produced
        if bound is None:
            raise HumanGateError("no checkpoint to bind the decision to (SEC C2).")
        _, bound_checkpoint_id = bound
        record = assemble_gate_record(
            case,
            claims,
            recorder=GATE_RECORDER,
            granted_at=store._clock(),  # GC-1: a clock reading, produced here
            bound_checkpoint_id=bound_checkpoint_id,
        )
        append(case, GATE_RECORDER, "human_gate_decisions", record)  # the ONE append
        derive(case, "case_status", derive_case_status)
        return {"case": case}

    g = StateGraph(_GateState)
    g.add_node(GATE_NODE, gate)
    g.add_edge(START, GATE_NODE)
    g.add_edge(GATE_NODE, END)
    return g


# --------------------------------------------------------------------------
# E6 — suspend
# --------------------------------------------------------------------------


def suspend_for_gate(store: CaseStore, case: CaseState) -> PendingGate:
    """Suspend `case` for the human gate. Activates ONLY when `case.eligibility`
    says `gate_recorder` is eligible (E5 precedes E6) — the verdict is read,
    not re-derived. Returns the pending gate as read back from the store."""
    v = _gate_recorder_verdict(case)
    if v is None:
        raise GateNotEligible("eligibility has not been derived for this case (E3 precedes E6).")
    if v.status != "eligible":
        raise GateNotEligible(
            f"gate_recorder is blocked: unsatisfied predicate {v.unsatisfied_predicate!r} (AC-4)."
        )
    if store.pending(case.case_id) is not None:
        raise HumanGateError(f"case {case.case_id!r} is already suspended for a human gate.")
    return _suspend(store, case)


def _suspend(store: CaseStore, case: CaseState) -> PendingGate:
    """Run the one-node graph on `case` until `interrupt()`: the ONE fresh-input
    invoke in this module. First suspension (E6) and WS7's re-presentation of
    the gate on a revalidated case (FINDING 3) are the same act."""
    derive(case, "case_status", derive_case_status)
    out = store._app.invoke({"case": case}, store._cfg(case.case_id))
    if "__interrupt__" not in out:
        raise HumanGateError("the runtime did not suspend the case (E3-R4).")
    pend = store.pending(case.case_id)
    if pend is None:
        raise HumanGateError("suspended, but no pending gate is readable from the store.")
    return pend


# --------------------------------------------------------------------------
# E6 — the gate-recording capability (resume + atomic record)
# --------------------------------------------------------------------------


def record_gate_decision(store: CaseStore, case_id: str, claims: HumanGateClaims) -> HumanGateDecision:
    """Deliver the human's claims to the suspended case and record EXACTLY ONE
    `HumanGateDecision`. Every refusal happens BEFORE the resume value is
    delivered (FINDING 2); a refusal leaves the gate pending and the store
    unchanged."""
    if not isinstance(claims, HumanGateClaims):
        raise HumanGateError("human-only leaves reach the gate only as HumanGateClaims (DEC-097-10).")
    pend = store.pending(case_id)
    if pend is None:
        raise NoPendingGate(f"no pending human gate for case {case_id!r}.")
    permitted = tuple(pend.case.sgsl_projection.permitted_sdlc_routes)
    if claims.selected_route not in permitted:
        raise HumanGateError(
            f"selected_route {claims.selected_route!r} is not among the projected "
            f"permitted_sdlc_routes {permitted!r} (§C.4 HG-4); nothing delivered."
        )
    # WS7 — DEC-097-11 step 3 / ADR-067-D §4.5: the RESUME PRECONDITION. Runs
    # HERE, before delivery, never inside the node (FINDING 2).
    case = pend.case
    shown = pend.bound_checkpoint_id
    try:
        entry = revalidate_on_resume(case)  # re-run (WS2's one site) -> compare -> invalidate -> eligibility
    except SemanticBoundaryError as exc:
        raise HumanGateError(
            f"resume precondition: Lane 1 returned a failed envelope ({exc}); nothing delivered, "
            f"gate unchanged at checkpoint {shown!r}."
        ) from exc
    v = _gate_recorder_verdict(case)
    if v is None or v.status != "eligible":
        # Not an e3 path (the real envelope requires a human decision). Refused by
        # name and NOTHING persisted rather than presenting an ineligible gate.
        raise GateNotEligible(
            f"after revalidation gate_recorder is blocked ({None if v is None else v.unsatisfied_predicate!r}): "
            f"this case no longer needs a human gate here; that transition is not an e3 path and is not built "
            f"(P11a-ii). Nothing delivered, gate unchanged at checkpoint {shown!r}."
        )
    # Persist the re-established basis: the gate is re-presented at a NEW checkpoint
    # (FINDING 3). The record will bind to THIS checkpoint — the one that carries the
    # fresh revalidation act — not to the one shown (§C.4, oracle P8).
    pend = _suspend(store, case)
    if entry.divergence_detected:
        raise BasisDivergedOnResume(
            f"basis moved since the gate was shown at checkpoint {shown!r}: "
            f"{entry.invalidations_emitted and 'invalidated ' + ', '.join(entry.invalidations_emitted) or 'no downstream state to invalidate'}; "
            f"nothing delivered. The gate is re-presented at checkpoint {pend.bound_checkpoint_id!r} on the "
            f"moved basis {entry.basis} — read it and decide again (ADR-067-D §4.5)."
        )
    before = len(pend.case.human_gate_decisions)
    try:
        out = store._app.invoke(Command(resume=asdict(claims)), store._cfg(case_id))
    except WriteAuthorityError as exc:  # unreachable through this path; surfaced, never swallowed
        raise HumanGateError(f"gate record refused at the write path: {exc}") from exc
    case: CaseState = out["case"]
    if len(case.human_gate_decisions) != before + 1:
        raise HumanGateError(
            f"expected exactly one new gate record, found {len(case.human_gate_decisions) - before} (DEC-097-11)."
        )
    return case.human_gate_decisions[-1]


# --------------------------------------------------------------------------
# §C.3 — the ONE constructor precondition for HumanGateGranted
# --------------------------------------------------------------------------


def route_authorization(store: CaseStore, case: CaseState, index: int) -> HumanGateGranted:
    """Build `HumanGateGranted` from `case.human_gate_decisions[index]` — the
    only lawful route origin for `e3`. Precondition: a grant, bound to this
    case, not invalidated, whose bound basis still equals the case's current
    projection. Otherwise `StaleGateDecision`: the decision stops authorizing
    and remains readable (§C.3, ADR-067-B §2.6)."""
    try:
        d = case.human_gate_decisions[index]
    except IndexError:
        raise HumanGateError(f"no gate decision at index {index} on case {case.case_id!r}.") from None
    target = f"human_gate_decisions[{index}]"
    if d.case_id != case.case_id:
        raise HumanGateError(f"{target} is bound to {d.case_id!r}, not {case.case_id!r} (SEC C2).")
    if d.decision != "grant":
        raise HumanGateError(f"{target} is a denial; a denial authorizes nothing.")
    if any(m.target == target and m.reason == "basis_divergence" for m in case.invalidation_marks):
        raise StaleGateDecision(
            f"{target} is bound to a superseded basis (invalidation mark present): it stops "
            f"authorizing and remains readable as evidence."
        )
    if store.case_at(case.case_id, d.bound_checkpoint_id).sgsl_projection != case.sgsl_projection:
        raise StaleGateDecision(
            f"{target} was granted against checkpoint {d.bound_checkpoint_id!r}, whose basis is no "
            f"longer the case's current basis: it stops authorizing and remains readable as evidence."
        )
    return HumanGateGranted(route=d.selected_route, gate_decision_ref=f"{case.case_id}#{target}")
