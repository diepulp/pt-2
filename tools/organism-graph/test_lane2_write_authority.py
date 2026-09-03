"""WS3 proof — per-field write authority at the write path.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite this
module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). These are Lane 2 tests. The rejections below are
SUPPORTING EVIDENCE for AC-5 / AC-14 / oracle P1 — under oracle rule 2 a
predicate discharged SOLELY by a Lane 2 test is INADMISSIBLE. AC-5's real
discharge is reading the PERSISTED case at WS12 and matching every field's
recorded writer to PRD-096 Appendix C.

DESIGN (testing-python-libraries, runner rejected): one parametrized sweep
over all 22 rows, where for each row the authorized route is exercised AND
every unauthorized route is attempted and must be refused. Property cases are
hand-rolled (Hypothesis is a new dependency O-1 forbids).
"""
from __future__ import annotations

import ast
import itertools
import pathlib
import sys
from dataclasses import dataclass, fields
from typing import Any

from lane2.contract import (
    CASE_STATE_FIELDS,
    CapabilityFinding,
    CaseState,
    Convergence,
    Eligibility,
    ExecutionResult,
    FrozenProjectionError,
    HumanGateDecision,
    ImmutableProjection,
    InvalidationMark,
    Obligation,
    RevalidationLogEntry,
    SealedCaseStateError,
    SgslBasis,
)
from lane2.write_authority import (
    AUTHORITY_ASSIGNMENTS,
    BUILD_ADAPTER,
    CASE_OPENER,
    GATE_RECORDER,
    POST_BUILD_PROOF,
    SEMANTIC_BOUNDARY,
    Assignment,
    AuthorityClass,
    HumanGateClaims,
    UnauthorizedWriteError,
    WriteAuthorityError,
    WriteRuleViolation,
    Writer,
    append,
    assemble_gate_record,
    derive,
    derive_case_id,
    open_case,
    produce,
    project,
)

HERE = pathlib.Path(__file__).parent


# A stand-in with the SAME SHAPE as the Lane 1 envelope where this module
# needs it. A PLAIN MUTABLE dataclass, as `sgsl/contract.py` actually ships.
@dataclass
class _Prov:
    graph_version: str | None = "0.1.0"
    ruling_schema_version: str | None = "0.1.0"


@dataclass
class _Envelope:
    status: str = "contested"
    seam_id: str = "e3"
    permitted_sdlc_routes: list[str] = None  # type: ignore[assignment]
    selected_route_reason: str | None = None
    derivation_provenance: _Prov = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        if self.permitted_sdlc_routes is None:
            self.permitted_sdlc_routes = ["ADR", "investigation"]
        if self.derivation_provenance is None:
            self.derivation_provenance = _Prov()


ALL_WRITERS = (SEMANTIC_BOUNDARY, CASE_OPENER, GATE_RECORDER, BUILD_ADAPTER, POST_BUILD_PROOF)
STRANGER = Writer("some_other_capability")


def _case(with_projection: bool = True) -> CaseState:
    c = open_case(opened_at="2026-09-03T12:00:00Z", opener=CASE_OPENER)
    if with_projection:
        project(c, SEMANTIC_BOUNDARY, ImmutableProjection(_Envelope()))
    return c


def _claims(**kw: Any) -> HumanGateClaims:
    base = dict(decision="grant", granted_by="operator-1", rationale="reviewed the evidence", selected_route="ADR")
    base.update(kw)
    return HumanGateClaims(**base)  # type: ignore[arg-type]


def _record(c: CaseState, **kw: Any) -> HumanGateDecision:
    return assemble_gate_record(
        c, _claims(**kw), recorder=GATE_RECORDER, granted_at="2026-09-03T12:05:00Z", bound_checkpoint_id="ckpt-1"
    )


def _expect(fn, *errs) -> str | None:
    """Return None if fn() raised one of errs, else a description of what happened."""
    try:
        fn()
    except errs:
        return None
    except Exception as e:  # noqa: BLE001
        return f"raised {type(e).__name__} ({e}), expected one of {[x.__name__ for x in errs]}"
    return "SUCCEEDED — write was accepted"


# A lawful value for each capability-produced / append-only field, keyed by field.
def _lawful_value(field_name: str, writer: Writer) -> Any:
    return {
        "revalidation_log": RevalidationLogEntry(SgslBasis("0.1.0", "0.1.0"), "t", False),
        "capability_findings": CapabilityFinding(writer.name, "f-1", "body"),
        "execution_result": ExecutionResult("intent-1", "success"),
        "post_build_proof": {"claims": []},
        "opened_at": "2026-09-03T12:00:00Z",
    }[field_name]


# ------------------------------------------------------------ table shape

def check_table_is_the_22_ratified_assignments() -> list[str]:
    """PRD-096 §C.1 + §C.4 — 16 whole fields + 6 gate-record leaves, every
    CaseState field covered exactly once, every row in exactly one class."""
    fails = []
    if len(AUTHORITY_ASSIGNMENTS) != 22:
        fails.append(f"{len(AUTHORITY_ASSIGNMENTS)} rows, expected 22")
    whole = [a.path for a in AUTHORITY_ASSIGNMENTS if "[" not in a.path]
    leaves = [a.path for a in AUTHORITY_ASSIGNMENTS if "[" in a.path]
    if len(whole) != 16 or len(leaves) != 6:
        fails.append(f"{len(whole)} whole + {len(leaves)} leaves; expected 16 + 6")
    if len(set(whole)) != len(whole):
        fails.append("a whole field is assigned twice — ADR-067-A §1.3 requires exactly one class")
    if set(whole) | {"human_gate_decisions"} != set(CASE_STATE_FIELDS):
        fails.append(f"whole-field coverage mismatch: {set(whole) ^ (set(CASE_STATE_FIELDS) - {'human_gate_decisions'})}")
    if any(a.path.startswith("human_gate_decisions") and "[" not in a.path for a in AUTHORITY_ASSIGNMENTS):
        fails.append("human_gate_decisions is classified as a WHOLE — it must be decomposed to leaves (§C.4)")
    leaf_names = {p.split(".")[1] for p in leaves}
    if leaf_names != {f.name for f in fields(HumanGateDecision)} - {"case_id"}:
        fails.append(f"gate leaves {sorted(leaf_names)} do not match the record's six ratified leaves")
    # the derived/produced line, exactly as §C.1 draws it
    by = {a.path: a for a in AUTHORITY_ASSIGNMENTS}
    for path, cls in (
        ("seam_id", AuthorityClass.DERIVED), ("case_id", AuthorityClass.DERIVED),
        ("opened_at", AuthorityClass.CAPABILITY_PRODUCED),
        ("human_gate_decisions[].granted_at", AuthorityClass.CAPABILITY_PRODUCED),
        ("human_gate_decisions[].bound_checkpoint_id", AuthorityClass.CAPABILITY_PRODUCED),
        ("sgsl_basis", AuthorityClass.DERIVED), ("contradiction_marks", AuthorityClass.DERIVED),
        ("revalidation_log", AuthorityClass.CAPABILITY_PRODUCED), ("sgsl_projection", AuthorityClass.SGSL_PROJECTED),
    ):
        if by[path].authority is not cls:
            fails.append(f"{path} is {by[path].authority.value}, PRD-096 §C.1/§C.4 says {cls.value}")
    for hg in ("decision", "granted_by", "rationale", "selected_route"):
        if by[f"human_gate_decisions[].{hg}"].authority is not AuthorityClass.HUMAN_ONLY:
            fails.append(f"HG leaf {hg} is not human-only")
    return fails


# ------------------------------------------------- the 22-row parametrized sweep

def check_every_row_admits_only_its_authorized_route() -> list[str]:
    """For each of the 22 rows: the authorized route succeeds; every other
    (writer, function) pairing is refused. This is the matrix off the paper."""
    fails = []
    for a in AUTHORITY_ASSIGNMENTS:
        if "[" in a.path:
            continue  # leaves are swept in check_gate_leaves_* below
        f = a.path
        if a.authority is AuthorityClass.SGSL_PROJECTED:
            for w in ALL_WRITERS + (STRANGER,):
                if w == SEMANTIC_BOUNDARY:
                    continue
                r = _expect(lambda: project(_case(False), w, ImmutableProjection(_Envelope())), UnauthorizedWriteError)
                if r:
                    fails.append(f"{f}: project() by {w.name}: {r}")
            for w in ALL_WRITERS:
                r = _expect(lambda: produce(_case(False), w, f, ImmutableProjection(_Envelope())), UnauthorizedWriteError)
                if r:
                    fails.append(f"{f}: produce() by {w.name}: {r}")
            r = _expect(lambda: derive(_case(False), f, lambda c: ImmutableProjection(_Envelope())), UnauthorizedWriteError)
            if r:
                fails.append(f"{f}: derive(): {r}")
            try:
                project(_case(False), SEMANTIC_BOUNDARY, ImmutableProjection(_Envelope()))
            except Exception as e:  # noqa: BLE001
                fails.append(f"{f}: the AUTHORIZED writer was refused: {e}")

        elif a.authority is AuthorityClass.DERIVED:
            for w in ALL_WRITERS + (STRANGER,):
                r = _expect(lambda: produce(_case(), w, f, "value"), UnauthorizedWriteError)
                if r:
                    fails.append(f"{f}: produce() by {w.name}: {r}")
                r = _expect(lambda: append(_case(), w, f, "entry"), UnauthorizedWriteError, WriteRuleViolation)
                if r:
                    fails.append(f"{f}: append() by {w.name}: {r}")
            r = _expect(lambda: derive(_case(), f, "a value, not a rule"), UnauthorizedWriteError, WriteRuleViolation)
            if r:
                fails.append(f"{f}: derive() handed a VALUE: {r} — writing a derived field directly is a defect")
            if a.write_once:
                r = _expect(lambda: derive(_case(), f, lambda c: "x"), WriteRuleViolation)
                if r:
                    fails.append(f"{f}: derive() after construction on a write-once derived field: {r}")
            else:
                rule = {
                    "sgsl_basis": lambda c: SgslBasis("0.1.0", "0.1.0"),
                    "contradiction_marks": lambda c: (),
                    "eligibility": lambda c: (Eligibility("cap", "eligible"),),
                    "obligations": lambda c: (Obligation("o-1", "unsatisfied"),),
                    "convergence": lambda c: Convergence(False, ("o-1",)),
                    "invalidation_marks": lambda c: c.invalidation_marks + (InvalidationMark("eligibility", "basis_divergence", "d"),),
                    "case_status": lambda c: "open",
                    "execution_intent": lambda c: None,
                }[f]
                try:
                    derive(_case(), f, rule)
                except Exception as e:  # noqa: BLE001
                    fails.append(f"{f}: a lawful derive(rule) was refused: {e}")

        elif a.authority is AuthorityClass.CAPABILITY_PRODUCED:
            producer = Writer(a.producer) if a.producer else Writer("any_named_capability")
            fn = append if a.append_only else produce
            other_fn = produce if a.append_only else append
            for w in ALL_WRITERS + (STRANGER,):
                if a.producer is not None and w.name == a.producer:
                    continue
                if a.producer is None:
                    # capability_findings: any capability, but ONLY its own entries
                    r = _expect(lambda: append(_case(), w, f, CapabilityFinding("someone_else", "f-1", "b")), UnauthorizedWriteError)
                    if r:
                        fails.append(f"{f}: {w.name} wrote a finding attributed to another capability: {r}")
                    continue
                r = _expect(lambda: fn(_case(), w, f, _lawful_value(f, w)), UnauthorizedWriteError, WriteRuleViolation)
                if r:
                    fails.append(f"{f}: {fn.__name__}() by {w.name}: {r}")
            r = _expect(lambda: derive(_case(), f, lambda c: _lawful_value(f, producer)), UnauthorizedWriteError)
            if r:
                fails.append(f"{f}: derive() on a produced field: {r}")
            r = _expect(lambda: other_fn(_case(), producer, f, _lawful_value(f, producer)), WriteRuleViolation)
            if r:
                fails.append(f"{f}: {other_fn.__name__}() (wrong shape for this field): {r}")
            if f == "opened_at":
                r = _expect(lambda: produce(_case(), CASE_OPENER, f, "later"), WriteRuleViolation)
                if r:
                    fails.append(f"{f}: second write to a write-once field: {r}")
            else:
                try:
                    fn(_case(), producer, f, _lawful_value(f, producer))
                except Exception as e:  # noqa: BLE001
                    fails.append(f"{f}: the AUTHORIZED producer {producer.name} was refused: {e}")
    return fails


# -------------------------------------------------------- sgsl_projection (AC-5/AC-14)

def check_writes_targeting_the_projection_are_rejected() -> list[str]:
    """PRD-096 §C.2 limb 2 — the runtime complement to DEC-097-1. Every route
    into the projected subtree is closed: direct, nested, wrong writer, wrong
    function, and a LIVE Lane 1 object offered instead of a projection."""
    fails = []
    c = _case()
    for label, attempt, errs in (
        ("direct attribute write", lambda: setattr(c, "sgsl_projection", None), (SealedCaseStateError,)),
        ("direct delete", lambda: delattr(c, "sgsl_projection"), (SealedCaseStateError,)),
        ("nested write into the subtree", lambda: setattr(c.sgsl_projection, "selected_route_reason", "chosen"), (FrozenProjectionError,)),
        ("nested write two levels down", lambda: setattr(c.sgsl_projection.derivation_provenance, "graph_version", "9"), (FrozenProjectionError,)),
        ("project() by a stranger", lambda: project(c, STRANGER, ImmutableProjection(_Envelope())), (UnauthorizedWriteError,)),
        ("project() by the gate recorder", lambda: project(c, GATE_RECORDER, ImmutableProjection(_Envelope())), (UnauthorizedWriteError,)),
        ("produce() by the boundary itself", lambda: produce(c, SEMANTIC_BOUNDARY, "sgsl_projection", ImmutableProjection(_Envelope())), (UnauthorizedWriteError,)),
        ("derive()", lambda: derive(c, "sgsl_projection", lambda x: ImmutableProjection(_Envelope())), (UnauthorizedWriteError,)),
        ("LIVE Lane 1 object via project()", lambda: project(c, SEMANTIC_BOUNDARY, _Envelope()), (UnauthorizedWriteError,)),
    ):
        r = _expect(attempt, *errs)
        if r:
            fails.append(f"{label}: {r}")
    # the projected value itself is untouched by all of the above
    if c.sgsl_projection.selected_route_reason is not None or c.sgsl_projection.derivation_provenance.graph_version != "0.1.0":
        fails.append("a rejected write nonetheless altered the projection")
    return fails


# ---------------------------------------------------------------- sealing

def check_case_state_is_sealed_after_construction() -> list[str]:
    """T3 — 'the matrix exists on paper only'. Every one of the 17 fields
    refuses a direct write; the write path still works on the same object."""
    fails = []
    c = _case()
    for f in CASE_STATE_FIELDS:
        r = _expect(lambda: setattr(c, f, "smuggled"), SealedCaseStateError)
        if r:
            fails.append(f"direct write to {f}: {r}")
    # ... and object.__setattr__ from the write path is the only door
    try:
        produce(c, BUILD_ADAPTER, "execution_result", ExecutionResult("i-1", "success"))
    except Exception as e:  # noqa: BLE001
        fails.append(f"the write path is blocked by the seal: {e}")
    if c.execution_result is None:
        fails.append("write path did not land the value")
    if c.__dict__.get("_sealed") is not True:
        fails.append("seal flag absent — sealing is not in force")
    return fails


# ------------------------------------------------------------ append-only

def check_append_only_never_shrinks_or_replaces() -> list[str]:
    fails = []
    c = _case()
    e1 = RevalidationLogEntry(SgslBasis("0.1.0", "0.1.0"), "t1", False)
    e2 = RevalidationLogEntry(SgslBasis("0.1.0", "0.1.0"), "t2", False)
    append(c, SEMANTIC_BOUNDARY, "revalidation_log", e1)
    append(c, SEMANTIC_BOUNDARY, "revalidation_log", e2)
    if c.revalidation_log != (e1, e2):
        fails.append(f"append order not preserved: {c.revalidation_log}")
    r = _expect(lambda: produce(c, SEMANTIC_BOUNDARY, "revalidation_log", (e2,)), WriteRuleViolation)
    if r:
        fails.append(f"produce() replaced an append-only field: {r}")
    # duplicate merge key on findings is refused (a re-issue would be an in-place edit)
    cap = Writer("cap-A")
    append(c, cap, "capability_findings", CapabilityFinding("cap-A", "f-1", "first"))
    r = _expect(lambda: append(c, cap, "capability_findings", CapabilityFinding("cap-A", "f-1", "rewritten")), WriteRuleViolation)
    if r:
        fails.append(f"duplicate (capability_id, finding_id) accepted: {r}")
    # but the SAME finding_id from a DIFFERENT capability is a different key — no dedup (P3)
    try:
        append(c, Writer("cap-B"), "capability_findings", CapabilityFinding("cap-B", "f-1", "first"))
    except Exception as e:  # noqa: BLE001
        fails.append(f"cross-capability finding with the same finding_id was refused — that is dedup, P3: {e}")
    # derived invalidation_marks must EXTEND, never replace (ADR-067-B §2.6)
    derive(c, "invalidation_marks", lambda x: x.invalidation_marks + (InvalidationMark("eligibility", "basis_divergence", "a"),))
    r = _expect(lambda: derive(c, "invalidation_marks", lambda x: (InvalidationMark("obligations", "basis_divergence", "b"),)), WriteRuleViolation)
    if r:
        fails.append(f"a destructive invalidation_marks rule was accepted: {r}")
    r = _expect(lambda: derive(c, "invalidation_marks", lambda x: ()), WriteRuleViolation)
    if r:
        fails.append(f"an emptying invalidation_marks rule was accepted: {r}")
    return fails


# ------------------------------------------------------- derivation purity probe

def check_derive_refuses_a_non_deterministic_rule() -> list[str]:
    """Purity is not provable structurally; the probe catches the shapes that
    get smuggled in — a counter, a clock, an RNG."""
    fails = []
    c = _case()
    counter = itertools.count()
    r = _expect(lambda: derive(c, "case_status", lambda x: f"open-{next(counter)}"), WriteRuleViolation)
    if r:
        fails.append(f"a counter-backed rule was accepted: {r}")
    import time
    r = _expect(lambda: derive(c, "case_status", lambda x: time.perf_counter()), WriteRuleViolation)
    if r:
        fails.append(f"a clock-backed rule was accepted: {r}")
    if c.case_status != "open":
        fails.append("a refused rule nonetheless wrote case_status")
    return fails


# ------------------------------------------------------------- gate leaves

def check_gate_leaves_human_only_reach_the_record_only_via_claims() -> list[str]:
    """§C.4 — HG-1..HG-4 have exactly one vehicle; the assembler's signature
    has NO parameter for any of them, so a capability cannot author one."""
    fails = []
    import inspect
    params = set(inspect.signature(assemble_gate_record).parameters)
    for hg in ("decision", "granted_by", "rationale", "selected_route"):
        if hg in params:
            fails.append(f"assemble_gate_record accepts {hg!r} directly — a capability could author a human-only leaf")
    if not {"granted_at", "bound_checkpoint_id"} <= params:
        fails.append("assemble_gate_record does not take GC-1/GC-2 from the recording capability")
    # no defaults on the human leaves (DEC-097-10)
    from dataclasses import MISSING
    for f in fields(HumanGateClaims):
        if f.default is not MISSING or f.default_factory is not MISSING:
            fails.append(f"HumanGateClaims.{f.name} has a default — a human-only leaf must be supplied explicitly")
    c = _case()
    r = _expect(lambda: assemble_gate_record(c, {"decision": "grant", "granted_by": "x", "rationale": "y", "selected_route": "ADR"},  # type: ignore[arg-type]
                                              recorder=GATE_RECORDER, granted_at="t", bound_checkpoint_id="ck"), UnauthorizedWriteError)
    if r:
        fails.append(f"a plain mapping stood in for HumanGateClaims: {r}")
    for bad in ({"granted_by": ""}, {"granted_by": "   "}, {"rationale": ""}, {"selected_route": ""}):
        r = _expect(lambda: _claims(**bad), WriteRuleViolation)
        if r:
            fails.append(f"HumanGateClaims accepted empty {list(bad)[0]}: {r}")
    r = _expect(lambda: _claims(decision="maybe"), WriteRuleViolation)
    if r:
        fails.append(f"decision outside grant|deny accepted: {r}")
    return fails


def check_gate_leaves_capability_produced_only_by_the_recorder() -> list[str]:
    """§C.4 GC-1/GC-2 — sole producer is the gate-recording capability; the
    record is bound to case_id AND to a checkpoint id (SEC C2); HG-4 is a
    member of the projected permitted routes."""
    fails = []
    c = _case()
    for w in ALL_WRITERS + (STRANGER,):
        if w == GATE_RECORDER:
            continue
        r = _expect(lambda: assemble_gate_record(c, _claims(), recorder=w, granted_at="t", bound_checkpoint_id="ck"), UnauthorizedWriteError)
        if r:
            fails.append(f"assemble by {w.name}: {r}")
        r = _expect(lambda: append(c, w, "human_gate_decisions", _record(c)), UnauthorizedWriteError)
        if r:
            fails.append(f"append gate record by {w.name}: {r}")
    for kw in ({"granted_at": ""}, {"bound_checkpoint_id": ""}):
        args = dict(granted_at="t", bound_checkpoint_id="ck"); args.update(kw)
        r = _expect(lambda: assemble_gate_record(c, _claims(), recorder=GATE_RECORDER, **args), WriteRuleViolation)
        if r:
            fails.append(f"empty {list(kw)[0]} accepted: {r}")
    r = _expect(lambda: _record(c, selected_route="rewrite-everything"), WriteRuleViolation)
    if r:
        fails.append(f"a route outside permitted_sdlc_routes was accepted (HG-4): {r}")
    r = _expect(lambda: _record(_case(False)), WriteRuleViolation)
    if r:
        fails.append(f"a gate record was assembled with no semantic basis: {r}")
    # binding to THIS case
    other = open_case(opened_at="2026-09-03T13:00:00Z", opener=CASE_OPENER)
    project(other, SEMANTIC_BOUNDARY, ImmutableProjection(_Envelope()))
    foreign = _record(other)
    r = _expect(lambda: append(c, GATE_RECORDER, "human_gate_decisions", foreign), WriteRuleViolation)
    if r:
        fails.append(f"a record bound to another case was appended: {r}")
    # the lawful path lands exactly one immutable record with all six leaves + binding
    rec = _record(c)
    append(c, GATE_RECORDER, "human_gate_decisions", rec)
    if c.human_gate_decisions != (rec,):
        fails.append("lawful append did not land exactly one record")
    if rec.case_id != c.case_id or rec.bound_checkpoint_id != "ckpt-1":
        fails.append("record is not bound to case_id and checkpoint id (SEC C2)")
    # container itself cannot be produced/derived
    r = _expect(lambda: produce(c, GATE_RECORDER, "human_gate_decisions", ()), UnauthorizedWriteError)
    if r:
        fails.append(f"produce() on the gate container: {r}")
    r = _expect(lambda: derive(c, "human_gate_decisions", lambda x: ()), UnauthorizedWriteError)
    if r:
        fails.append(f"derive() on the gate container: {r}")
    return fails


# ------------------------------------------------------------ provenance

def check_no_ambient_identity_source_in_the_write_path() -> list[str]:
    """DEC-097-10 — `granted_by` is never derived from the environment. The
    module imports nothing that could supply an ambient principal."""
    fails = []
    src = (HERE / "lane2" / "write_authority.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    imported = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            imported |= {a.name.split(".")[0] for a in n.names}
        if isinstance(n, ast.ImportFrom):
            imported.add((n.module or "").split(".")[0])
    for banned in ("os", "getpass", "pwd", "subprocess", "socket"):
        if banned in imported:
            fails.append(f"write_authority imports {banned!r} — an ambient identity source is reachable")
    # CODE references only — the module's docstring lawfully NAMES these sources
    # in order to forbid them, so a raw text scan would be a false positive.
    referenced = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    referenced |= {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
    for token in ("getlogin", "getuser", "environ", "getenv"):
        if token in referenced:
            fails.append(f"write_authority code references {token!r} — an ambient identity source")
    return fails


def check_open_case_derives_id_and_produces_opened_at() -> list[str]:
    fails = []
    r = _expect(lambda: open_case(opened_at="2026-09-03T12:00:00Z", opener=STRANGER), UnauthorizedWriteError)
    if r:
        fails.append(f"a stranger opened a case: {r}")
    r = _expect(lambda: open_case(opened_at="", opener=CASE_OPENER), WriteRuleViolation)
    if r:
        fails.append(f"empty opened_at accepted: {r}")
    c = open_case(opened_at="2026-09-03T12:00:00Z", opener=CASE_OPENER)
    if c.case_id != derive_case_id("e3", "2026-09-03T12:00:00Z") or c.seam_id != "e3":
        fails.append(f"case_id/seam_id not derived as (seam_id, opened_at): {c.case_id}, {c.seam_id}")
    if derive_case_id("e3", "x") != derive_case_id("e3", "x"):
        fails.append("derive_case_id is not deterministic")
    r = _expect(lambda: derive_case_id("e4", "x"), Exception)
    if r:
        fails.append(f"derive_case_id admitted seam e4: {r}")
    return fails


CHECKS = [
    ("§C.1/§C.4  table is the 22 ratified assignments", check_table_is_the_22_ratified_assignments),
    ("AC-5/P1  every row admits only its authorized route (22-row sweep)", check_every_row_admits_only_its_authorized_route),
    ("AC-5/AC-14 §C.2  writes targeting sgsl_projection are rejected", check_writes_targeting_the_projection_are_rejected),
    ("T3  CaseState is sealed after construction", check_case_state_is_sealed_after_construction),
    ("ADR-067-B §2.6  append-only never shrinks or replaces", check_append_only_never_shrinks_or_replaces),
    ("§1.3  derive() refuses a non-deterministic rule", check_derive_refuses_a_non_deterministic_rule),
    ("§C.4 HG-1..4  human-only leaves reach the record only via claims", check_gate_leaves_human_only_reach_the_record_only_via_claims),
    ("§C.4 GC-1/2  capability leaves only by the recorder; bound to case", check_gate_leaves_capability_produced_only_by_the_recorder),
    ("DEC-097-10  no ambient identity source in the write path", check_no_ambient_identity_source_in_the_write_path),
    ("§C.1  open_case derives case_id, produces opened_at", check_open_case_derives_id_and_produces_opened_at),
]

if __name__ == "__main__":
    all_fails: list[str] = []
    for label, fn in CHECKS:
        try:
            f = fn()
        except Exception as e:  # noqa: BLE001
            f = [f"{label}: raised {type(e).__name__}: {e}"]
        print(f"{'PASS' if not f else 'FAIL'}  {label}")
        for x in f:
            print(f"      - {x}")
        all_fails += f
    print()
    print(f"{len(CHECKS)} checks | {'ALL PASSED' if not all_fails else f'{len(all_fails)} FAILURE(S)'}")
    sys.exit(1 if all_fails else 0)
