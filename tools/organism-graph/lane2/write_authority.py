"""WS3 — per-field write-authority enforcement AT THE WRITE PATH.

Discharges (as SUPPORTING EVIDENCE) AC-5, AC-14 · oracle P1 · SEC C3 (threat T3)
· ADR-067-A §1.3.  Verb: **bound** (ADR-067-A §1.1).

WHAT THIS MODULE IS FOR. ADR-067-A §1.3 fixes four write-authority classes and
PRD-096 Appendix C assigns every one of `CaseState`'s 22 authority-bearing
positions (16 whole fields + the 6 leaves of the gate record) to exactly one.
"The matrix exists on paper only" is threat **T3**. This module is where the
matrix stops being paper: every write to a constructed `CaseState` comes
through one of the four functions below, each of which checks the writer's
class before assigning, and `CaseState` itself is SEALED (WS1 `contract.py`)
so that a bare `case.field = value` raises rather than bypasses.

THE FOUR CLASSES, AND THE FUNCTION THAT WRITES EACH
    SGSL-projected          -> `project()`   — semantic boundary ONLY, WHOLESALE
    capability-produced     -> `produce()` / `append()` — the ONE named producer
    deterministically derived -> `derive()`  — NO ONE directly; a RULE is passed,
                                                never a value
    human-only              -> carried ONLY inside `HumanGateClaims`; the
                               gate-recording capability ASSEMBLES the record
                               via `assemble_gate_record()` and appends it

THE PROVENANCE TEST (skill rule 2), applied to every row:
    pure function over existing CaseState        -> derived   -> `derive(rule)`
    new information from clock/runtime/tool/human -> PRODUCED  -> named writer
`opened_at`, `granted_at`, `bound_checkpoint_id` are PRODUCED: a clock reading
or a runtime id is an external input. `seam_id` is DERIVED: only the literal
`e3` is admissible, so it carries no external information. `case_id` is a
pure function of `(seam_id, opened_at)`.

WHAT IS STRUCTURAL AND WHAT IS NOT — stated plainly (skill rule 7):
  * Direct writes are STRUCTURALLY refused (sealed `CaseState`).
  * The human-only leaves are STRUCTURALLY unreachable except through
    `HumanGateClaims` — `assemble_gate_record()` has no parameter for any of
    them individually.
  * A derived field CANNOT be handed a value — `derive()` takes a callable.
    PURITY of that callable is NOT provable structurally in Python; what
    enforces it here is a determinism probe (the rule is evaluated twice and
    must agree, which catches a clock, a counter or an RNG) plus review.
  * `granted_by` is never defaulted from the environment (DEC-097-10). That is
    enforced by `HumanGateClaims` having NO defaults, and this module importing
    neither `os`, `getpass`, `pwd` nor `subprocess`.

ADMISSIBILITY (O-6). The rejections tested in `test_lane2_write_authority.py`
are supporting evidence, NOT the discharge of AC-5. Oracle rule 2 makes a
Lane 2 test alone inadmissible; AC-5's discharge is reading the PERSISTED case
directly at WS12 and matching every field's recorded writer to Appendix C.

NO NEW DEPENDENCY (O-1). stdlib only.

Companions invoked (F-5): testing-python-libraries — parametrized design over
the 22 rows, runner rejected per O-2; improving-python-code-quality — narrow
signatures. No pytest, no Hypothesis (both are new dependencies O-1 forbids).
"""
from __future__ import annotations

from dataclasses import dataclass, fields
from enum import Enum
from typing import Any, Callable, Literal

from lane2.contract import (
    CASE_STATE_FIELDS,
    CapabilityFinding,
    CaseState,
    HumanGateDecision,
    ImmutableProjection,
    InvalidationMark,
    RevalidationLogEntry,
    assert_exemplar_scope,
)

__all__ = [
    "AuthorityClass",
    "Assignment",
    "AUTHORITY_ASSIGNMENTS",
    "Writer",
    "SEMANTIC_BOUNDARY",
    "CASE_OPENER",
    "GATE_RECORDER",
    "BUILD_ADAPTER",
    "POST_BUILD_PROOF",
    "WriteAuthorityError",
    "UnauthorizedWriteError",
    "WriteRuleViolation",
    "HumanGateClaims",
    "derive_case_id",
    "open_case",
    "project",
    "produce",
    "append",
    "derive",
    "assemble_gate_record",
]


# --------------------------------------------------------------------------
# The four frozen classes (ADR-067-A §1.3)
# --------------------------------------------------------------------------


class AuthorityClass(str, Enum):
    SGSL_PROJECTED = "sgsl_projected"
    CAPABILITY_PRODUCED = "capability_produced"
    DERIVED = "deterministically_derived"
    HUMAN_ONLY = "human_only"


@dataclass(frozen=True)
class Writer:
    """The identity a write is attempted under. Only capabilities are writers;
    a derivation is not a writer (it is a RULE), and a human writes only
    through a gate act carried by `HumanGateClaims`."""

    name: str


# The named PT-2-authored capabilities. Each must be exercised by an `e3`
# execution (oracle P11a-ii, non-discretionary) — none is speculative:
SEMANTIC_BOUNDARY = Writer("semantic_boundary")  # WS2 — sgsl_projection, revalidation_log[]
CASE_OPENER = Writer("case_opener")              # opened_at, at construction
GATE_RECORDER = Writer("gate_recorder")          # WS6 — granted_at, bound_checkpoint_id
BUILD_ADAPTER = Writer("build_adapter")          # WS8 — execution_result
POST_BUILD_PROOF = Writer("post_build_proof")    # WS9 — post_build_proof


@dataclass(frozen=True)
class Assignment:
    """One row of PRD-096 Appendix C. `path` is a whole field name, or
    `human_gate_decisions[].<leaf>` for the six decomposed leaves."""

    path: str
    authority: AuthorityClass
    #: for CAPABILITY_PRODUCED — the sole producer's name. `None` on
    #: `capability_findings[]` means "the capability named on the entry".
    producer: str | None = None
    append_only: bool = False
    write_once: bool = False

    @property
    def field(self) -> str:
        return self.path.split("[")[0]


_D = AuthorityClass.DERIVED
_P = AuthorityClass.CAPABILITY_PRODUCED
_S = AuthorityClass.SGSL_PROJECTED
_H = AuthorityClass.HUMAN_ONLY

#: PRD-096 Appendix C, §C.1 + §C.4 — 16 whole fields + 6 gate-record leaves.
#: Read the PRD when the answer matters; a discrepancy resolves in its favour.
AUTHORITY_ASSIGNMENTS: tuple[Assignment, ...] = (
    Assignment("case_id", _D, write_once=True),
    Assignment("seam_id", _D, write_once=True),
    Assignment("opened_at", _P, producer=CASE_OPENER.name, write_once=True),
    Assignment("sgsl_projection", _S, producer=SEMANTIC_BOUNDARY.name),
    Assignment("sgsl_basis", _D),
    Assignment("revalidation_log", _P, producer=SEMANTIC_BOUNDARY.name, append_only=True),
    Assignment("capability_findings", _P, producer=None, append_only=True),
    Assignment("contradiction_marks", _D),
    Assignment("eligibility", _D),
    Assignment("obligations", _D),
    Assignment("convergence", _D),
    Assignment("invalidation_marks", _D, append_only=True),
    Assignment("case_status", _D),
    Assignment("execution_intent", _D),
    Assignment("execution_result", _P, producer=BUILD_ADAPTER.name),
    Assignment("post_build_proof", _P, producer=POST_BUILD_PROOF.name),
    # human_gate_decisions[] — the sole mixed-authority aggregate (§C.4)
    Assignment("human_gate_decisions[].decision", _H),          # HG-1
    Assignment("human_gate_decisions[].granted_by", _H),        # HG-2
    Assignment("human_gate_decisions[].rationale", _H),         # HG-3
    Assignment("human_gate_decisions[].selected_route", _H),    # HG-4
    Assignment("human_gate_decisions[].granted_at", _P, producer=GATE_RECORDER.name),         # GC-1
    Assignment("human_gate_decisions[].bound_checkpoint_id", _P, producer=GATE_RECORDER.name),  # GC-2
)

_BY_FIELD: dict[str, Assignment] = {a.path: a for a in AUTHORITY_ASSIGNMENTS if "[" not in a.path}
_GATE_LEAVES: tuple[Assignment, ...] = tuple(a for a in AUTHORITY_ASSIGNMENTS if "[" in a.path)
#: The gate record container is append-only under the gate-recording
#: capability. It is NOT a 23rd assignment — its authority lives in its leaves.
_GATE_CONTAINER = "human_gate_decisions"


# --------------------------------------------------------------------------
# Errors
# --------------------------------------------------------------------------


class WriteAuthorityError(Exception):
    """Base for every refusal at the write path."""


class UnauthorizedWriteError(WriteAuthorityError, PermissionError):
    """Wrong writer, wrong class, a derived field handed a value, or a live
    Lane 1 object offered as the projection."""


class WriteRuleViolation(WriteAuthorityError, ValueError):
    """Append-only / write-once / binding / determinism / membership rule broken
    by an otherwise-authorized writer."""


def _assignment(field_name: str) -> Assignment:
    if field_name == _GATE_CONTAINER:
        raise UnauthorizedWriteError(
            f"{_GATE_CONTAINER!r} is classified at its LEAVES (PRD-096 §C.4); "
            f"append an assembled HumanGateDecision via append(case, GATE_RECORDER, ...)."
        )
    try:
        return _BY_FIELD[field_name]
    except KeyError:
        known = "unknown" if field_name not in CASE_STATE_FIELDS else "unassigned"
        raise UnauthorizedWriteError(
            f"{field_name!r} is {known} in the authority table — no write is lawful."
        ) from None


def _set(case: CaseState, field_name: str, value: Any) -> None:
    """The ONE place a CaseState attribute is assigned after construction."""
    object.__setattr__(case, field_name, value)


# --------------------------------------------------------------------------
# Construction — case_id derived, opened_at produced
# --------------------------------------------------------------------------


def derive_case_id(seam_id: str, opened_at: str) -> str:
    """`case_id` is a PURE FUNCTION of `(seam_id, opened_at)` (§C.1)."""
    return f"case-{assert_exemplar_scope(seam_id)}-{opened_at}"


def open_case(*, opened_at: str, opener: Writer) -> CaseState:
    """Open the `e3` case. `opened_at` is PRODUCED by the case-opening
    capability — this function never reads a clock; the producer supplies the
    reading explicitly, which keeps its provenance visible (§C.1)."""
    if opener != CASE_OPENER:
        raise UnauthorizedWriteError(
            f"{opener.name!r} may not produce opened_at; sole producer is {CASE_OPENER.name!r}."
        )
    if not isinstance(opened_at, str) or not opened_at:
        raise WriteRuleViolation("opened_at must be a non-empty timestamp string.")
    seam_id = assert_exemplar_scope("e3")
    return CaseState(
        case_id=derive_case_id(seam_id, opened_at),
        seam_id=seam_id,
        opened_at=opened_at,
    )


# --------------------------------------------------------------------------
# SGSL-projected — the boundary only, wholesale
# --------------------------------------------------------------------------


def project(case: CaseState, writer: Writer, projection: ImmutableProjection[Any]) -> None:
    """Replace `sgsl_projection` WHOLESALE. Only the semantic boundary (WS2)
    may call this; the value MUST already be an `ImmutableProjection` — the
    live, mutable Lane 1 object never enters the case (DEC-097-1)."""
    a = _BY_FIELD["sgsl_projection"]
    if writer.name != a.producer:
        raise UnauthorizedWriteError(
            f"{writer.name!r} may not write sgsl_projection: SGSL-projected fields are "
            f"written by the semantic intake/revalidation boundary ONLY and are read-only "
            f"to every other Lane 2 actor (ADR-067-A §1.3)."
        )
    if not isinstance(projection, ImmutableProjection):
        raise UnauthorizedWriteError(
            f"sgsl_projection must be an ImmutableProjection, got {type(projection).__name__}: "
            f"the coordinator never holds the live Lane 1 object (DEC-097-1)."
        )
    _set(case, "sgsl_projection", projection)


# --------------------------------------------------------------------------
# Capability-produced — the one named producer
# --------------------------------------------------------------------------


def _check_producer(a: Assignment, writer: Writer, field_name: str) -> None:
    if a.authority is not AuthorityClass.CAPABILITY_PRODUCED:
        raise UnauthorizedWriteError(
            f"{field_name!r} is {a.authority.value}, not capability-produced; "
            f"{'use derive(rule)' if a.authority is _D else 'use project()'}."
        )
    if a.producer is not None and writer.name != a.producer:
        raise UnauthorizedWriteError(
            f"{writer.name!r} may not write {field_name!r}: sole producer is {a.producer!r} "
            f"(PRD-096 Appendix C)."
        )


def produce(case: CaseState, writer: Writer, field_name: str, value: Any) -> None:
    """Write a WHOLE capability-produced field. Refuses append-only fields
    (use `append`), write-once fields already written, and every other class."""
    a = _assignment(field_name)
    _check_producer(a, writer, field_name)
    if a.append_only:
        raise WriteRuleViolation(f"{field_name!r} is append-only; use append().")
    if a.write_once and getattr(case, field_name) is not None:
        raise WriteRuleViolation(f"{field_name!r} is write-once and already written.")
    _set(case, field_name, value)


def append(case: CaseState, writer: Writer, field_name: str, entry: Any) -> None:
    """Append ONE entry to an append-only, capability-produced field. Prior
    entries are never replaced, reordered or removed (ADR-067-B §2.6)."""
    if field_name == _GATE_CONTAINER:
        _append_gate_record(case, writer, entry)
        return
    a = _assignment(field_name)
    _check_producer(a, writer, field_name)
    if not a.append_only:
        raise WriteRuleViolation(f"{field_name!r} is not append-only; use produce().")
    current = getattr(case, field_name)
    if field_name == "revalidation_log" and not isinstance(entry, RevalidationLogEntry):
        raise WriteRuleViolation("revalidation_log entries must be RevalidationLogEntry.")
    if field_name == "capability_findings":
        if not isinstance(entry, CapabilityFinding):
            raise WriteRuleViolation("capability_findings entries must be CapabilityFinding.")
        if entry.capability_id != writer.name:
            raise UnauthorizedWriteError(
                f"{writer.name!r} may not write a finding attributed to "
                f"{entry.capability_id!r}: exactly one named capability per entry (§C.1)."
            )
        if any(e.merge_key == entry.merge_key for e in current):
            raise WriteRuleViolation(
                f"finding {entry.merge_key} already exists; an append-only record is never "
                f"re-issued in place (union keyed by (capability_id, finding_id))."
            )
    _set(case, field_name, current + (entry,))


# --------------------------------------------------------------------------
# Deterministically derived — no one directly
# --------------------------------------------------------------------------


def derive(case: CaseState, field_name: str, rule: Callable[[CaseState], Any]) -> Any:
    """Write a derived field by EVALUATING A PURE RULE over the case. A value
    cannot be passed — that is the defect ADR-067-A §1.3 names. Returns what
    was written.

    Determinism probe: the rule is evaluated twice and must agree. That is
    not a proof of purity (nothing in Python is), but it fails on a clock, a
    counter, or an RNG — the shapes that actually get smuggled in."""
    a = _assignment(field_name)
    if a.authority is not AuthorityClass.DERIVED:
        raise UnauthorizedWriteError(
            f"{field_name!r} is {a.authority.value}, not derived; derive() is refused."
        )
    if a.write_once:
        raise WriteRuleViolation(
            f"{field_name!r} is derived write-once at construction (open_case); it is never re-derived."
        )
    if not callable(rule):
        raise UnauthorizedWriteError(
            f"derive({field_name!r}) takes a RULE, not a value — writing a derived field "
            f"directly is a defect, not a shortcut (ADR-067-A §1.3)."
        )
    first = rule(case)
    second = rule(case)
    if first != second:
        raise WriteRuleViolation(
            f"rule for {field_name!r} is not deterministic over the case "
            f"({first!r} != {second!r}); a derived field admits only a pure function."
        )
    if a.append_only:
        prior = getattr(case, field_name)
        if not isinstance(first, tuple) or first[: len(prior)] != prior:
            raise WriteRuleViolation(
                f"{field_name!r} is ADDITIVE, never destructive (ADR-067-B §2.6): the rule "
                f"must return the prior tuple extended, not replaced."
            )
        if field_name == "invalidation_marks" and not all(isinstance(m, InvalidationMark) for m in first):
            raise WriteRuleViolation("invalidation_marks entries must be InvalidationMark.")
    _set(case, field_name, first)
    return first


# --------------------------------------------------------------------------
# Human-only leaves — carried by type, assembled by the gate recorder
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class HumanGateClaims:
    """HG-1..HG-4 — the four HUMAN-ONLY leaves, ratified individually at Gate
    L2-H1. This is the ONLY vehicle by which they reach a gate record.

    NO DEFAULTS, deliberately: `granted_by` in particular MUST be supplied by
    the operator explicitly (DEC-097-10). Defaulting it from `$USER`,
    `os.getlogin()`, `getpass.getuser()` or a git identity would move its
    provenance from human to capability and silently invalidate the Gate
    L2-H1 ratification of HG-2. What HG-2 proves is ATTRIBUTION, not
    non-repudiation (PRD-096 §C.7)."""

    decision: Literal["grant", "deny"]
    granted_by: str
    rationale: str
    selected_route: str

    def __post_init__(self) -> None:
        if self.decision not in ("grant", "deny"):
            raise WriteRuleViolation(f"decision must be 'grant' or 'deny', got {self.decision!r}.")
        for leaf in ("granted_by", "rationale", "selected_route"):
            v = getattr(self, leaf)
            if not isinstance(v, str) or not v.strip():
                raise WriteRuleViolation(f"human-only leaf {leaf!r} must be a non-empty string.")


def assemble_gate_record(
    case: CaseState,
    claims: HumanGateClaims,
    *,
    recorder: Writer,
    granted_at: str,
    bound_checkpoint_id: str,
) -> HumanGateDecision:
    """The gate-recording capability is the ATOMIC ASSEMBLER of the record,
    NOT the author of the human values (§C.4). It supplies GC-1 `granted_at`
    and GC-2 `bound_checkpoint_id` — both external inputs, hence PRODUCED —
    and binds the record to `case_id` (SEC C2). The four human leaves arrive
    ONLY inside `claims`; this signature has no parameter for any of them.

    HG-4 is constrained to a member of the projected `permitted_sdlc_routes`
    (§C.4): the human chooses AMONG what Lane 1 permits, never outside it.
    Does NOT append — WS6 orders interrupt -> resume -> validate currency ->
    atomic append (DEC-097-11); assembly happens after currency is validated."""
    if recorder != GATE_RECORDER:
        raise UnauthorizedWriteError(
            f"{recorder.name!r} may not assemble a gate record; sole producer of "
            f"granted_at / bound_checkpoint_id is {GATE_RECORDER.name!r} (§C.4 GC-1, GC-2)."
        )
    if not isinstance(claims, HumanGateClaims):
        raise UnauthorizedWriteError(
            "human-only leaves reach a gate record ONLY via HumanGateClaims (ADR-067-A §1.3)."
        )
    for leaf, v in (("granted_at", granted_at), ("bound_checkpoint_id", bound_checkpoint_id)):
        if not isinstance(v, str) or not v:
            raise WriteRuleViolation(f"capability-produced leaf {leaf!r} must be a non-empty string.")
    if case.sgsl_projection is None:
        raise WriteRuleViolation(
            "no semantic basis: a gate record cannot be assembled before intake projected "
            "permitted_sdlc_routes (§C.4 HG-4 constraint)."
        )
    permitted = tuple(case.sgsl_projection.permitted_sdlc_routes)
    if claims.selected_route not in permitted:
        raise WriteRuleViolation(
            f"selected_route {claims.selected_route!r} is not among the projected "
            f"permitted_sdlc_routes {permitted!r} (§C.4 HG-4)."
        )
    return HumanGateDecision(
        decision=claims.decision,
        granted_by=claims.granted_by,
        rationale=claims.rationale,
        selected_route=claims.selected_route,
        granted_at=granted_at,
        bound_checkpoint_id=bound_checkpoint_id,
        case_id=case.case_id,
    )


def _append_gate_record(case: CaseState, writer: Writer, record: Any) -> None:
    if writer != GATE_RECORDER:
        raise UnauthorizedWriteError(
            f"{writer.name!r} may not append to human_gate_decisions; only "
            f"{GATE_RECORDER.name!r} assembles and appends gate records (§C.4)."
        )
    if not isinstance(record, HumanGateDecision):
        raise WriteRuleViolation("human_gate_decisions entries must be HumanGateDecision.")
    if record.case_id != case.case_id:
        raise WriteRuleViolation(
            f"gate record is bound to {record.case_id!r}, not this case {case.case_id!r} (SEC C2)."
        )
    if not record.bound_checkpoint_id:
        raise WriteRuleViolation("gate record must be bound to the checkpoint it was granted against (SEC C2).")
    _set(case, _GATE_CONTAINER, case.human_gate_decisions + (record,))


# --------------------------------------------------------------------------
# Table integrity — checked at import so a drifted table cannot load
# --------------------------------------------------------------------------


def _check_table() -> None:
    whole = {a.path for a in AUTHORITY_ASSIGNMENTS if "[" not in a.path}
    expected_whole = set(CASE_STATE_FIELDS) - {_GATE_CONTAINER}
    if whole != expected_whole:
        raise RuntimeError(f"authority table drift: whole fields {whole ^ expected_whole}")
    leaves = {a.path.split(".")[1] for a in _GATE_LEAVES}
    record_leaves = {f.name for f in fields(HumanGateDecision)} - {"case_id"}
    if leaves != record_leaves:
        raise RuntimeError(f"authority table drift: gate leaves {leaves ^ record_leaves}")
    if len(AUTHORITY_ASSIGNMENTS) != 22:
        raise RuntimeError(f"authority table has {len(AUTHORITY_ASSIGNMENTS)} rows, expected 22")


_check_table()
