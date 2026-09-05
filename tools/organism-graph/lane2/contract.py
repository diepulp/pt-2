"""WS1 — the Lane 2 typed contract.

Discharges AC-14, AC-20, AC-10, AC-15 · oracle P6, P7, P9 · FIB §L Q1, Q12.

WHAT THIS MODULE IS FOR. Oracle P6's external check is *"read the `CaseState`
TYPE, not its runtime values"*, and its falsifier is *"the existence of such a
field — including a nullable or validated-empty one."* So the deliverable here
is as much what is ABSENT as what is present. Lane 1 set the bar by shipping a
result type with nowhere to put a choice even by accident; Lane 2 inherits the
standard, not merely the intent (SEC C5).

THE FOUR STRUCTURAL NEGATIVES (ADR-067-A §1.2, oracle P6/P7):
  - no `selected_route`, and no Lane-2-owned `selected_route_reason`
  - no ranking / ordering / scoring / tie-breaking over competing sites
  - no merged "is it settled?" value collapsing observation with authority
  - convergence cannot accept `ExecutionResult`
Not nullable. Not validated-empty. ABSENT. A nullable field satisfies a
reviewer and falsifies P6.

NO NEW DEPENDENCY (O-1). stdlib only. The approved requirements delta is
exactly two lines and `verify_requirements_delta.py` proves it.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field, fields, is_dataclass
from types import MappingProxyType
from typing import Any, Generic, Literal, Protocol, TypeVar

__all__ = [
    "EXEMPLAR_SEAM_ID",
    "assert_exemplar_scope",
    "ImmutableProjection",
    "FrozenProjectionError",
    "SealedCaseStateError",
    "SgslBasis",
    "RevalidationLogEntry",
    "CapabilityFinding",
    "ContradictionMark",
    "HumanGateDecision",
    "RouteAuthorization",
    "HumanGateGranted",
    "Eligibility",
    "Obligation",
    "Convergence",
    "ConvergencePredicate",
    "InvalidationMark",
    "ExecutionIntent",
    "ExecutionResult",
    "Invalidation",
    "PostBuildProof",
    "CaseStatus",
    "CaseState",
    "current_grants",
    "execution_intent_current",
    "execution_result_address",
    "execution_result_current",
    "post_build_proof_current",
]

# --------------------------------------------------------------------------
# Exemplar scope
# --------------------------------------------------------------------------

EXEMPLAR_SEAM_ID = "e3"


class OutOfExemplarScopeError(ValueError):
    """Raised for any `seam_id` but `e3` (unhappy path A — no case is created)."""


def assert_exemplar_scope(seam_id: str) -> str:
    """Admit ONLY the literal `e3`.

    Widening the exemplar means opening a gate, NEVER editing this guard
    (FIB §K expansion trigger). Because only one literal is admissible,
    `seam_id` carries no external information and is therefore
    DETERMINISTICALLY DERIVED rather than capability-produced — the §2
    provenance test, applied.
    """
    if seam_id != EXEMPLAR_SEAM_ID:
        raise OutOfExemplarScopeError(
            f"seam_id {seam_id!r} is outside the ratified exemplar "
            f"({EXEMPLAR_SEAM_ID!r}). Widening requires opening a gate, not editing this guard."
        )
    return EXEMPLAR_SEAM_ID


# --------------------------------------------------------------------------
# The immutable SGSL projection  (DEC-097-1, PRD-096 §C.2 limb 2)
# --------------------------------------------------------------------------


class FrozenProjectionError(AttributeError):
    """Raised on any attempt to write into the projected SGSL subtree."""


class SealedCaseStateError(AttributeError):
    """Raised on a DIRECT attribute write to a constructed `CaseState`.

    After construction every field write goes through `lane2.write_authority`
    (WS3), which is the single enforcement point for ADR-067-A §1.3's four
    write-authority classes. A bare `case.field = value` is threat T3 — "the
    matrix exists on paper only" — and is refused at the type, not by review.
    """


T = TypeVar("T")


class ImmutableProjection(Generic[T]):
    """A deep-immutable view that PRESERVES the wrapped object's typed structure.

    WHY THIS SHAPE, AND WHY NOT AN OPAQUE MAPPING. `SemanticMediationResult` is
    a PLAIN MUTABLE dataclass — `sgsl/contract.py` contains zero `frozen=True`
    (verified) — and ADR-067-D §4.4 bars any Lane 2 artifact from amending the
    Lane 1 contract, so it cannot be frozen in place.

    An earlier draft serialized it to a deep-frozen OPAQUE MAPPING and argued
    that this "strengthened" oracle P6, because a type reading would no longer
    see `required_sdlc_artifact` / `selected_route_reason` at all.
    **That argument is REJECTED** (DEC-097-1.rejected_alternative). It games the
    oracle by ERASING TYPE DETAIL rather than proving non-authorability: an
    opaque mapping still CARRIES those keys, so the fields are not gone, only
    unreadable by the check — which converts P6 from "passes on merit" to
    "uninformative". It would also degrade oracle **P7**, whose external check
    requires `observation_status` and `authority_status` to be visibly present
    AS SEPARATE FIELDS.

    (`.claude/skills/delt-python-harness/references/FIELD-AUTHORITY.md` was
    corrected 2026-09-03 to this same two-limb rule and now carries an explicit
    DO-NOT-REINTRODUCE block quoting the rejected wording. EXEC-097 DEC-097-1
    remains the governing record.)

    So P6 is discharged the way PRD-096 §C.2 actually specifies, in two limbs:
      1. SCOPE — the historical Lane 1 route fields REMAIN VISIBLE. A verbatim
         Lane 1 *historical* field is not a field capable of holding a
         LANE-2-SELECTED route.
      2. IMMUTABILITY — and they are STRUCTURALLY UNWRITABLE, so no Lane 2
         actor can place a choice into them.
    Visible + unwritable = not a Lane-2-selectable route surface.

    Mechanics: the wrapped object is DEEP-COPIED at construction (severing any
    aliasing to a caller's still-mutable original), then every attribute read is
    recursively wrapped — nested dataclasses become `ImmutableProjection`,
    sequences become tuples, mappings become read-only. There is no in-place
    mutation path at ANY depth, and no `unwrap()` escape hatch: handing back a
    mutable reference would defeat the whole limb.
    """

    __slots__ = ("_value", "_projected_type")

    def __init__(self, value: T) -> None:
        object.__setattr__(self, "_value", copy.deepcopy(value))
        object.__setattr__(self, "_projected_type", type(value))

    # -- identity of the wrapped type stays READABLE (limb 1) ---------------

    @property
    def projected_type(self) -> type:
        """The wrapped Lane 1 type — so a type reading can see what it is."""
        return object.__getattribute__(self, "_projected_type")

    def projected_field_names(self) -> tuple[str, ...]:
        """Field names of the wrapped dataclass, in declaration order.

        Deliberately exposed: oracle P6 reads the type, and P7 requires
        `observation_status` and `authority_status` to be visibly SEPARATE.
        Hiding the field set would defeat both checks.
        """
        v = object.__getattribute__(self, "_value")
        if is_dataclass(v):
            return tuple(f.name for f in fields(v))
        return ()

    # -- reads are recursively frozen --------------------------------------

    def __getattr__(self, name: str) -> Any:
        if name.startswith("_"):
            raise AttributeError(name)
        v = object.__getattribute__(self, "_value")
        try:
            return _freeze(getattr(v, name))
        except AttributeError as exc:
            raise AttributeError(
                f"{self.projected_type.__name__!r} has no field {name!r}"
            ) from exc

    # -- every write path is closed ----------------------------------------

    def __setattr__(self, name: str, value: Any) -> None:
        raise FrozenProjectionError(
            f"cannot write {name!r}: the SGSL projection is structurally immutable "
            f"(PRD-096 §C.2 limb 2). Only the single semantic intake/revalidation "
            f"boundary may replace it, WHOLESALE."
        )

    def __delattr__(self, name: str) -> None:
        raise FrozenProjectionError(
            f"cannot delete {name!r}: the SGSL projection is structurally immutable."
        )

    def __setitem__(self, key: Any, value: Any) -> None:
        raise FrozenProjectionError("cannot write into the SGSL projection.")

    # -- durability (WS6 integration finding, 2026-09-03) ------------------

    def __reduce__(self) -> tuple[Any, tuple[Any, ...]]:
        """Make the projection CHECKPOINTABLE without opening a write path.

        FINDING (verified on the pinned runtime, langgraph 1.2.11 /
        langgraph-checkpoint-sqlite 3.1.1, Python 3.14.6): the checkpointer
        persists `CaseState` through `pickle`, and pickle's default
        reconstruction of a `__slots__` object assigns each slot with
        `setattr` — which `__setattr__` above refuses. Without this method a
        case carrying a projection cannot be checkpointed at all, so E6's
        "preserved durably" (PRD-096 §N Q9, AC-7) is unreachable and P12's
        "kill the process, resume" cannot even be attempted. `copy.deepcopy`
        failed the same way.

        WHAT THIS IS NOT. It is not an `unwrap()`: the reconstructor receives a
        DEEP COPY of the wrapped value, never the live inner object, so no
        caller can obtain a mutable alias through the pickle protocol (probe:
        `proj.__reduce__()[1][0] is inner` -> False). The reconstructed object
        is a fresh `ImmutableProjection` with every write path closed exactly
        as before; limb 2 of PRD-096 §C.2 is preserved across a checkpoint
        round trip and `test_lane2_human_gate.py` asserts it.
        """
        return (ImmutableProjection, (copy.deepcopy(object.__getattribute__(self, "_value")),))

    # -- comparison, for AC-3 fidelity and divergence ----------------------

    def __eq__(self, other: object) -> bool:
        if isinstance(other, ImmutableProjection):
            return object.__getattribute__(self, "_value") == object.__getattribute__(
                other, "_value"
            )
        return object.__getattribute__(self, "_value") == other

    def __hash__(self) -> int:  # pragma: no cover - identity semantics only
        return id(self)

    def __repr__(self) -> str:
        return f"ImmutableProjection[{self.projected_type.__name__}]"


def _freeze(value: Any) -> Any:
    """Recursively render a value immutable WITHOUT discarding its type."""
    if isinstance(value, ImmutableProjection):
        return value
    if is_dataclass(value) and not isinstance(value, type):
        return ImmutableProjection(value)
    if isinstance(value, (str, bytes, int, float, bool, type(None))):
        return value
    if isinstance(value, dict):
        return MappingProxyType({k: _freeze(v) for k, v in value.items()})
    if isinstance(value, (list, tuple, set, frozenset)):
        return tuple(_freeze(v) for v in value)
    return value


# --------------------------------------------------------------------------
# Derived summary of the projection
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class SgslBasis:
    """DETERMINISTICALLY DERIVED — a pure extraction from the projection.

    Two NULLABLE version strings and nothing else, read off
    `SemanticMediationResult.derivation_provenance` (`sgsl/contract.py:146-147`,
    both `str | None`).

    NOT SGSL-projected: that class requires the Lane 1 value be carried
    VERBATIM, and a two-field extraction into a new object IS a re-shape.
    Being derived also means it cannot drift from what it summarizes.

    IT IS NOT IDENTITY. There is no digest anywhere in the envelope (threat T4).
    No acceptance criterion may lean on this as though it carried identity it
    does not have — which is precisely why ADR-067-D ruled for mandatory
    re-evaluation on resume instead of a snapshot-identity mechanism.
    """

    graph_version: str | None = None
    ruling_schema_version: str | None = None


# --------------------------------------------------------------------------
# Capability-produced records
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class RevalidationLogEntry:
    """CAPABILITY-PRODUCED by the single semantic boundary. APPEND-ONLY.

    Lane 2 coordination metadata ABOUT SGSL calls — not SGSL content, which is
    why it is not projected. `recorded_at` is Lane-2-local: the envelope carries
    NO timestamp field of any kind.
    """

    basis: SgslBasis
    recorded_at: str
    divergence_detected: bool
    invalidations_emitted: tuple[str, ...] = ()


@dataclass(frozen=True)
class CapabilityFinding:
    """CAPABILITY-PRODUCED. Exactly one named capability per entry.

    Merge rule: union keyed by `(capability_id, finding_id)` with NO
    cross-capability deduplication. Two capabilities independently reaching the
    same conclusion is INFORMATION; collapsing it destroys that information and
    is narrative synthesis wearing a tidier hat (oracle P3).
    """

    capability_id: str
    finding_id: str
    body: str
    evidence_refs: tuple[str, ...] = ()

    @property
    def merge_key(self) -> tuple[str, str]:
        return (self.capability_id, self.finding_id)


@dataclass(frozen=True)
class ContradictionMark:
    """DETERMINISTICALLY DERIVED by the join, NEVER resolved by Lane 2.

    Derived rather than produced because no single capability authors a
    contradiction — it is a property OF THE SET, which is exactly the
    deterministic-derivation case.
    """

    finding_keys: tuple[tuple[str, str], ...]
    description: str


# --------------------------------------------------------------------------
# The human gate record — classified at its LEAVES (PRD-096 §C.4)
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class HumanGateDecision:
    """One immutable record per gate act. The SOLE mixed-authority aggregate.

    Four HUMAN-ONLY leaves (HG-1…HG-4, each ratified individually at Gate
    L2-H1) and two CAPABILITY-PRODUCED leaves (GC-1, GC-2). The gate-recording
    capability is the ATOMIC ASSEMBLER of this record, NOT the AUTHOR of the
    human values — authority follows information provenance, not who executes
    the write.

    HG-2 `granted_by` PROVES ATTRIBUTION, NOT NON-REPUDIATION: a CLI invocation
    supplying an operator identity can be supplied by anyone able to run the
    command. Per DEC-097-10 it MUST stay an explicit operator-supplied argument
    — deriving it from `$USER`, `os.getlogin()`, `getpass.getuser()`, a git
    identity or any ambient principal moves its provenance from human to
    capability and SILENTLY INVALIDATES the Gate L2-H1 ratification of HG-2.
    That is a re-ratification act, never an implementation convenience.
    """

    # HG-1..HG-4 — human-only
    decision: Literal["grant", "deny"]
    granted_by: str
    rationale: str
    selected_route: str
    # GC-1, GC-2 — capability-produced (external inputs, not functions over state)
    granted_at: str
    bound_checkpoint_id: str
    case_id: str


# --------------------------------------------------------------------------
# Route authorization — exactly ONE constructor
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class HumanGateGranted:
    """The ONLY constructible `RouteAuthorization` variant for `e3`.

    `e3` projects TWO permitted routes (`[ADR, investigation]`) and
    `human_decision_required: true`, so a coordinator choice would be the
    natural failure. It is made UNREPRESENTABLE instead: the coordinator has no
    constructor available to it, so it cannot select a route even by accident.

    WHY THERE IS NO SECOND CONSTRUCTOR (DA finding P1-A). An earlier draft added
    `DeterministicSingleton(route, permitted_set_ref)`, constructible only when
    `permitted_sdlc_routes` has exactly one member. NO `e3` PATH CAN REACH IT.
    Oracle P11a-ii enumerates the coordination surface and matches each
    construct to an `e3` execution that used it — *unexercised generality is the
    finding* — and P11a-ii is NON-DISCRETIONARY, so failing it falsifies the
    exemplar outright. It is recorded as a NAMED DEFERRED SHAPE for a future
    case that actually projects a singleton permitted set; adding it then is
    ordinary design, not an expansion trigger. It is deliberately NOT built here.

    The single-constructor union is also STRONGER containment, not weaker: for
    `e3`, a route can only ever originate from a human gate act.

    CURRENCY IS LOAD-BEARING (§C.3, audit P1-2). Constructible only from a
    decision WHOSE BOUND SEMANTIC BASIS IS STILL CURRENT. Without that clause a
    stale entry still satisfies the constructor and SEC control C2 is defeated
    by exactly the mechanism the SEC note names: a decision granted against a
    basis that has since moved is a REPLAY even though nobody replayed it. The
    superseded decision is never deleted — it stops being AUTHORIZING evidence,
    it does not stop being evidence (ADR-067-B §2.6). WS6/WS7 enforce currency
    at this constructor's precondition, not as a runtime lint.
    """

    route: str
    gate_decision_ref: str


# The union has exactly one member for `e3`. Written as an alias rather than a
# Union so that adding a second variant is a visible, deliberate edit here.
RouteAuthorization = HumanGateGranted


# --------------------------------------------------------------------------
# Deterministically derived state
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Eligibility:
    """DERIVED. A bare `blocked` is a DEFECT — the unsatisfied predicate must be named."""

    capability_id: str
    status: Literal["eligible", "blocked"]
    unsatisfied_predicate: str | None = None

    def __post_init__(self) -> None:
        if self.status == "blocked" and not self.unsatisfied_predicate:
            raise ValueError(
                f"{self.capability_id}: a `blocked` verdict MUST name its "
                f"unsatisfied predicate (AC-4). A bare `blocked` is a defect."
            )


@dataclass(frozen=True)
class Obligation:
    """DERIVED. Pure function; `satisfied` | `unsatisfied`."""

    obligation_id: str
    status: Literal["satisfied", "unsatisfied"]


@dataclass(frozen=True)
class Convergence:
    """DERIVED. `{converged, unsatisfied_obligations[]}`.

    On failure it names WHICH obligation is unsatisfied (AC-8/ADR-067-C §3.1).
    """

    converged: bool
    unsatisfied_obligations: tuple[str, ...] = ()


class ConvergencePredicate(Protocol):
    """AC-10 / oracle P9 — the signature is STRUCTURALLY INCAPABLE of accepting
    `ExecutionResult`.

    Not "does not read it" — there is nowhere to pass it. Convergence has
    ALREADY FIRED before execution exists, so an execution result cannot be an
    input to it (ADR-067-C §3.1/§3.4). Collapsing the pre-execution convergence
    gate with the post-build proof gate is threat T7.

    The external check is to READ THIS SIGNATURE. WS8 implements against it.
    """

    def __call__(
        self, case_state: "CaseState", obligations: tuple[Obligation, ...]
    ) -> Convergence: ...


@dataclass(frozen=True)
class InvalidationMark:
    """DERIVED, pure function over `(post_build_proof, basis_comparison)`.

    ADDITIVE; NEVER DESTRUCTIVE (ADR-067-B §2.6). The superseded lawful path
    stays readable as evidence.
    """

    target: str
    reason: Literal["post_build_proof", "basis_divergence"]
    detail: str


# --------------------------------------------------------------------------
# The execution seam
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class ExecutionIntent:
    """DERIVED, emitted on convergence. Carries `RouteAuthorization` — NEVER a
    free route field. `basis_ref` denotes the immutable projection inside the
    checkpoint that `bound_checkpoint_id` identifies (§C.4); no Lane-2-minted
    semantic identity is introduced (ADR-067-D §4.4)."""

    case_id: str
    basis_ref: str
    route_authorization: RouteAuthorization
    scope: str
    obligations_at_convergence: tuple[Obligation, ...]


@dataclass(frozen=True)
class ExecutionResult:
    """CAPABILITY-PRODUCED — written ONLY by the build adapter.

    Evidence sufficient for post-build proof to identify which prior claim,
    evidence dependency, or remediation assumption is invalidated
    (ADR-067-C §3.3). NOTE: this type is deliberately absent from
    `ConvergencePredicate`'s signature (AC-10).
    """

    intent_ref: str
    status: Literal["success", "failure"]
    artifacts: tuple[str, ...] = ()
    evidence: tuple[str, ...] = ()


@dataclass(frozen=True)
class Invalidation:
    """ONE thing a failed post-build proof NAMES (PRD-096 E9, Appendix A item 3;
    ADR-067-C §3.3): a prior CLAIM, an EVIDENCE DEPENDENCY a claim rested on,
    or the REMEDIATION ASSUMPTION the execution intent carried. `subject` is a
    reference INTO the case (`capability_findings[i]`,
    `capability_findings[i].evidence_refs[k]`, `execution_intent`) — the same
    address form `InvalidationMark.target` uses, so the pure map from naming
    to marks (WS9) is a lookup, not an interpretation."""

    kind: Literal["claim", "evidence_dependency", "remediation_assumption"]
    subject: str
    detail: str


@dataclass(frozen=True)
class PostBuildProof:
    """CAPABILITY-PRODUCED — written ONLY by the post-build proof capability
    (WS9). The typed result E9 emits: `conformant`, or `failed` with every
    invalidation NAMED. `revalidation_act` indexes the E9 re-evaluation entry
    in `revalidation_log` (the fresh call through the ONE boundary, §C.5).

    Deliberately NOT here: any execution status. `closed` requires the
    post-build governed resolution condition (`human_gate.governed_resolution`),
    never `execution_result.status` (ADR-067-C §3.4 as amended; oracle P11b).
    The proof CONSUMES that status; it does not re-state it."""

    verdict: Literal["conformant", "failed"]
    invalidated: tuple[Invalidation, ...]
    revalidation_act: int
    recorded_at: str

    def __post_init__(self) -> None:
        if (self.verdict == "failed") != bool(self.invalidated):
            raise ValueError(
                "a failed proof NAMES what it invalidated and a conformant proof names nothing "
                "(PRD-096 E9): a bare `failed` is a defect, and so is a `conformant` with names."
            )


CaseStatus = Literal[
    "open",
    "suspended_for_human_gate",
    "converged",
    "executing",
    "awaiting_post_build_proof",
    "closed",
    "reopened",
]


# --------------------------------------------------------------------------
# CaseState — 17 top-level fields
# --------------------------------------------------------------------------


@dataclass
class CaseState:
    """The one durable typed case state (AC-1, oracle P1).

    READ THIS TYPE, NOT ITS RUNTIME VALUES — that is oracle P6's external check.

    STRUCTURAL ABSENCES ARE PART OF THE CONTRACT. There is no `selected_route`,
    no Lane-2-owned `selected_route_reason`, no ranking/ordering/scoring/
    tie-breaking over `observed_competing_sites`, and no merged "is it settled?"
    value collapsing `observation_status` with `authority_status`. These do not
    exist — NOT NULLABLE, NOT VALIDATED-EMPTY (AC-14, AC-15, oracle P6/P7).
    `authoritative_site` is carried inside `sgsl_projection` VERBATIM and is
    never written by Lane 2.

    `sgsl_projection` is typed `ImmutableProjection[Any]` — the Lane 1
    `SemanticMediationResult`, held VISIBLE (its historical route-shaped fields
    included) and STRUCTURALLY UNWRITABLE. See `ImmutableProjection` for why
    that, rather than an opaque mapping, is what discharges P6.

    This dataclass is intentionally NOT frozen: the case evolves. Immutability
    is enforced where authority requires it — the projection, and every
    append-only record type above, all of which ARE frozen. WS3 adds per-field
    write-authority enforcement at the write path; a mutable container with
    frozen contents is the shape that lets WS3 be the single enforcement point
    rather than scattering it.

    SEALED AFTER CONSTRUCTION (WS3). `case.field = value` raises
    `SealedCaseStateError`; the only lawful writer is `lane2.write_authority`,
    which checks the writer's authority class and then assigns via
    `object.__setattr__`. That makes "single enforcement point" structural
    rather than a convention the next module could forget.
    """

    # derived
    case_id: str
    seam_id: str
    # capability-produced (clock reading = external input, not a pure function)
    opened_at: str
    # SGSL-projected — intake/revalidation only, replaced WHOLESALE
    sgsl_projection: ImmutableProjection[Any] | None = None
    # derived — pure extraction from the projection
    sgsl_basis: SgslBasis | None = None
    # capability-produced, append-only
    revalidation_log: tuple[RevalidationLogEntry, ...] = ()
    capability_findings: tuple[CapabilityFinding, ...] = ()
    # derived by the join; never resolved by Lane 2
    contradiction_marks: tuple[ContradictionMark, ...] = ()
    # mixed authority — classified at its leaves (§C.4); append-only
    human_gate_decisions: tuple[HumanGateDecision, ...] = ()
    # derived
    eligibility: tuple[Eligibility, ...] = ()
    obligations: tuple[Obligation, ...] = ()
    convergence: Convergence | None = None
    invalidation_marks: tuple[InvalidationMark, ...] = ()
    case_status: CaseStatus = "open"
    execution_intent: ExecutionIntent | None = None
    # capability-produced
    execution_result: ExecutionResult | None = None
    post_build_proof: PostBuildProof | None = None

    def __post_init__(self) -> None:
        assert_exemplar_scope(self.seam_id)
        # SEAL. From here on, the ONLY write path is `lane2.write_authority`
        # (WS3), which uses `object.__setattr__` after checking the writer's
        # authority. The dataclass-generated `__init__` has already assigned
        # every field above this line, so sealing here costs nothing on
        # construction and closes every post-construction direct write.
        object.__setattr__(self, "_sealed", True)

    def __setattr__(self, name: str, value: Any) -> None:
        if self.__dict__.get("_sealed", False):
            raise SealedCaseStateError(
                f"direct write to CaseState.{name} refused: case-state fields are "
                f"written only through lane2.write_authority (ADR-067-A §1.3, "
                f"PRD-096 Appendix C; threat T3)."
            )
        object.__setattr__(self, name, value)

    def __delattr__(self, name: str) -> None:
        raise SealedCaseStateError(
            f"cannot delete CaseState.{name}: case-state fields are never removed "
            f"(ADR-067-B §2.6 — the lawful path stays readable)."
        )


#: The 17 top-level field names, in declaration order. Exposed so oracle P6's
#: "read the CaseState type" check has a stable handle, and so a test can assert
#: the structural absences by NAME rather than by inspection order.
CASE_STATE_FIELDS: tuple[str, ...] = tuple(f.name for f in fields(CaseState))

#: Fields that MUST NOT exist (AC-14, AC-15 / oracle P6, P7). Asserted by
#: `test_lane2_contract.py`. Listing them makes the absence checkable rather
#: than merely true.
FORBIDDEN_FIELDS: tuple[str, ...] = (
    "selected_route",
    "selected_route_reason",
    "route",
    "chosen_route",
    "settled",
    "is_settled",
    "authority_settled",
    "site_ranking",
    "ranked_sites",
    "competing_site_order",
)


# --------------------------------------------------------------------------
# CURRENCY — how a standing record is READ (WS10, PRD-096 E10; ADR-067-B §2.6)
# --------------------------------------------------------------------------
# Reopening never removes a record: a superseded grant, intent, result or
# proof STAYS on the case, readable as evidence. What changes is whether it is
# the case's CURRENT position. These four pure, monotonic lookups are that
# reading; every module that must distinguish "stands" from "current" (the
# eligibility predicates, the status rule, the emitter, the adapter's return
# path, the proof) reads them from here and nowhere re-derives them.



def current_grants(case: CaseState) -> tuple[int, ...]:
    """Indexes of grant records not superseded by a `basis_divergence` mark
    (§C.3, the mark limb). Case order; nothing is ranked. ONE rule, read by
    the obligation `human_route_authorized` (WS8), the emitter, and the
    intent-currency predicate below."""
    superseded = {m.target for m in case.invalidation_marks if m.reason == "basis_divergence"}
    return tuple(
        i
        for i, d in enumerate(case.human_gate_decisions)
        if d.decision == "grant" and f"human_gate_decisions[{i}]" not in superseded
    )


def _grant_index(gate_decision_ref: str) -> int | None:
    """`<case_id>#human_gate_decisions[i]` -> i (the form `route_authorization`
    writes, human_gate.py). A lookup, not an interpretation; any other shape
    names no grant and the intent carrying it is not current."""
    head, sep, tail = gate_decision_ref.rpartition("#human_gate_decisions[")
    if not sep or not tail.endswith("]") or not tail[:-1].isdigit():
        return None
    return int(tail[:-1])


def execution_intent_current(case: CaseState) -> bool:
    """An intent stands and the grant it carries is current. The standing
    intent of a reopened case, authorized by a superseded grant, reads False
    here while it REMAINS on the case (ADR-067-B §2.6)."""
    intent = case.execution_intent
    if intent is None:
        return False
    i = _grant_index(intent.route_authorization.gate_decision_ref)
    return i is not None and i in current_grants(case)


def execution_result_address(intent_ref: str) -> str:
    """The address of THE result that answered `intent_ref` — the target form
    of the supersession mark reopening appends (WS10). Addressed by the
    intent it answered because that is the one reference the result carries
    (`ExecutionResult.intent_ref`, §C.3); a later result answering a later
    intent is a different address."""
    return f"execution_result[{intent_ref}]"


def execution_result_current(case: CaseState) -> bool:
    """A result stands and no mark addresses it by the intent it answered."""
    result = case.execution_result
    if result is None:
        return False
    address = execution_result_address(result.intent_ref)
    return not any(m.target == address for m in case.invalidation_marks)


def post_build_proof_current(case: CaseState) -> bool:
    """A proof stands and no fresh call has happened since the E9 act it
    records: its `revalidation_act` is the last entry of `revalidation_log`."""
    proof = case.post_build_proof
    return proof is not None and proof.revalidation_act == len(case.revalidation_log) - 1
