"""WS1 proof — the Lane 2 typed contract.

ARC CONVENTION, NOT PYTEST (AC-21, oracle admissibility rule 1, O-2). Checks
RETURN a failure list; `__main__` prints per-check status and exits non-zero.
Cite this module by name and EXIT CODE, never a pytest pass count.

Why the convention is load-bearing here and not stylistic: the venv has NO
pytest, and the canonical gate runs modules AS SCRIPTS. A pytest-idiom module
DEFINES its test functions and NEVER CALLS THEM — a file with two FAILING
assertions exits 0 with no output while the gate reports PASS. That was
demonstrated, not theorized (DEC-097-13), and `verify_lane2_script_tests.py`
now enforces this shape before any module runs.

SCOPE OF DISCHARGE. These are Lane 2 tests. Under oracle rule 2 a predicate
discharged SOLELY by a Lane 2 test passing is INADMISSIBLE. What follows is
SUPPORTING EVIDENCE for P6/P7/P9; the discharge happens at WS12 by reading the
type and the persisted case from outside this build.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, fields, is_dataclass
from typing import Any, get_type_hints

from lane2.contract import (
    CASE_STATE_FIELDS,
    FORBIDDEN_FIELDS,
    CapabilityFinding,
    CaseState,
    Convergence,
    ConvergencePredicate,
    Eligibility,
    ExecutionIntent,
    ExecutionResult,
    FrozenProjectionError,
    HumanGateDecision,
    HumanGateGranted,
    ImmutableProjection,
    OutOfExemplarScopeError,
    RouteAuthorization,
    SgslBasis,
    assert_exemplar_scope,
)


# A stand-in with the SAME SHAPE as the Lane 1 envelope's route-bearing and
# authority-bearing fields. Deliberately a PLAIN MUTABLE dataclass, because
# that is what `sgsl/contract.py` actually ships (zero `frozen=True`) — testing
# against a frozen stand-in would prove nothing about the real case.
@dataclass
class _AuthorityStateStub:
    observation_status: str = "ratified"
    authority_status: str = "contested"
    authoritative_site: str | None = None
    observed_competing_sites: list[str] = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        if self.observed_competing_sites is None:
            self.observed_competing_sites = ["site_A", "site_B", "site_C"]


@dataclass
class _EnvelopeStub:
    subject: str = "stabilize loyalty accrual"
    seam_id: str = "e3"
    authority_state: _AuthorityStateStub = None  # type: ignore[assignment]
    permitted_sdlc_routes: list[str] = None  # type: ignore[assignment]
    required_sdlc_artifact: str | None = "ADR"
    selected_route_reason: str | None = None

    def __post_init__(self) -> None:
        if self.authority_state is None:
            self.authority_state = _AuthorityStateStub()
        if self.permitted_sdlc_routes is None:
            self.permitted_sdlc_routes = ["ADR", "investigation"]


def _case(**kw: Any) -> CaseState:
    base = dict(case_id="case-e3-0001", seam_id="e3", opened_at="2026-09-03T12:00:00Z")
    base.update(kw)
    return CaseState(**base)  # type: ignore[arg-type]


# ---------------------------------------------------------------- P6 / AC-14

def check_no_route_field_exists() -> list[str]:
    """AC-14 / oracle P6 — read the TYPE. Falsified by the EXISTENCE of such a
    field, INCLUDING a nullable or validated-empty one."""
    fails = []
    present = set(CASE_STATE_FIELDS)
    for forbidden in FORBIDDEN_FIELDS:
        if forbidden in present:
            fails.append(
                f"CaseState declares forbidden field {forbidden!r} — P6 falsified. "
                f"Not nullable, not validated-empty: it must be ABSENT."
            )
    if len(CASE_STATE_FIELDS) != 17:
        fails.append(f"CaseState has {len(CASE_STATE_FIELDS)} top-level fields, expected 17 (PRD-096 §C.1)")
    return fails


def check_route_authorization_has_exactly_one_constructor() -> list[str]:
    """AC-14 / oracle P11a-ii — `DeterministicSingleton` is a NAMED DEFERRED
    SHAPE and must NOT be built. Unexercised generality is the finding, and
    P11a-ii is non-discretionary."""
    fails = []
    if RouteAuthorization is not HumanGateGranted:
        fails.append(
            f"RouteAuthorization resolves to {RouteAuthorization!r}, not the single "
            f"constructor HumanGateGranted — a second variant would falsify P11a-ii"
        )
    import lane2.contract as c
    if hasattr(c, "DeterministicSingleton"):
        fails.append(
            "DeterministicSingleton is BUILT. No `e3` path can reach it (`e3` projects two "
            "permitted routes), so it is unexercised generality — oracle P11a-ii, non-discretionary."
        )
    sig = tuple(f.name for f in fields(HumanGateGranted))
    if sig != ("route", "gate_decision_ref"):
        fails.append(f"HumanGateGranted fields are {sig}, expected ('route', 'gate_decision_ref')")
    return fails


# ---------------------------------------------------------- DEC-097-1 / P6+P7

def check_projection_is_structurally_unwritable() -> list[str]:
    """PRD-096 §C.2 limb 2 — limb 1 holds ONLY if no Lane 2 actor can write into
    the projected subtree. If it is mutable, `selected_route_reason` is exactly
    the field a coordinator could place a choice into, and the type reading
    would pass while the boundary leaked at runtime."""
    fails = []
    proj = ImmutableProjection(_EnvelopeStub())

    for attempt, fn in (
        ("top-level attribute", lambda: setattr(proj, "selected_route_reason", "chosen by Lane 2")),
        ("delete", lambda: delattr(proj, "subject")),
        ("item assignment", lambda: proj.__setitem__("k", "v")),
    ):
        try:
            fn()
        except FrozenProjectionError:
            pass
        except Exception as e:  # noqa: BLE001
            fails.append(f"{attempt}: raised {type(e).__name__}, expected FrozenProjectionError")
        else:
            fails.append(f"{attempt}: SUCCEEDED — the projection is writable, P6 leaks at runtime")

    # nested depth must be frozen too, not just the top level
    nested = proj.authority_state
    if not isinstance(nested, ImmutableProjection):
        fails.append(f"nested dataclass came back as {type(nested).__name__}, not ImmutableProjection")
    else:
        try:
            nested.authority_status = "settled"
        except FrozenProjectionError:
            pass
        else:
            fails.append("NESTED write succeeded — immutability is shallow, not structural")

    # sequences must not be mutable either
    sites = proj.authority_state.observed_competing_sites
    if not isinstance(sites, tuple):
        fails.append(f"observed_competing_sites came back {type(sites).__name__}, expected tuple")

    # aliasing must be severed: mutating the ORIGINAL must not change the view
    original = _EnvelopeStub()
    view = ImmutableProjection(original)
    original.selected_route_reason = "mutated after wrapping"
    if view.selected_route_reason is not None:
        fails.append("mutating the original leaked into the view — deep-copy at construction failed")
    return fails


def check_projection_preserves_typed_structure() -> list[str]:
    """DEC-097-1 — the REJECTED alternative was an opaque mapping that hides the
    route fields. P6 must pass on NON-AUTHORABILITY, not on disappearance; and
    oracle P7 needs `observation_status` / `authority_status` VISIBLY SEPARATE."""
    fails = []
    proj = ImmutableProjection(_EnvelopeStub())

    # limb 1: the historical route-shaped fields REMAIN VISIBLE
    for name in ("required_sdlc_artifact", "selected_route_reason", "permitted_sdlc_routes"):
        try:
            getattr(proj, name)
        except AttributeError:
            fails.append(
                f"historical Lane 1 field {name!r} is NOT visible through the projection — "
                f"that is the rejected 'erase type detail' approach, which makes P6 uninformative"
            )
    if proj.projected_type is not _EnvelopeStub:
        fails.append(f"projected_type is {proj.projected_type!r}; the wrapped type must stay readable")
    names = proj.projected_field_names()
    if "selected_route_reason" not in names:
        fails.append("projected_field_names() hides the route fields — P6 would pass uninformatively")

    # P7: the two status dimensions stay SEPARATE, and order is SOURCE order
    a = proj.authority_state
    if not (hasattr(a, "observation_status") and hasattr(a, "authority_status")):
        fails.append("observation_status / authority_status are not both visible — oracle P7 falsified")
    if a.observed_competing_sites != ("site_A", "site_B", "site_C"):
        fails.append(
            f"competing-site order is {a.observed_competing_sites}, not source order — "
            f"reordering falsifies P7 (AC-15, threat T5)"
        )
    if a.authoritative_site is not None:
        fails.append("authoritative_site was inferred; Lane 2 must carry it unmodified")
    return fails


# ------------------------------------------------------------- AC-10 / P9

def check_convergence_cannot_accept_execution_result() -> list[str]:
    """AC-10 / oracle P9 — READ THE SIGNATURE. `ExecutionResult` is not a
    parameter: convergence has already fired before execution exists."""
    fails = []
    hints = get_type_hints(ConvergencePredicate.__call__)
    params = {k: v for k, v in hints.items() if k != "return"}
    for name, ann in params.items():
        if ExecutionResult in getattr(ann, "__args__", ()) or ann is ExecutionResult:
            fails.append(f"ConvergencePredicate accepts ExecutionResult via {name!r} — AC-10/P9 falsified (threat T7)")
    if "ExecutionResult" in str(params):
        fails.append(f"ExecutionResult appears in the convergence signature: {params}")
    if hints.get("return") is not Convergence:
        fails.append(f"convergence returns {hints.get('return')!r}, expected Convergence")
    return fails


# ------------------------------------------------------- scope + provenance

def check_exemplar_scope_guard() -> list[str]:
    """Unhappy path A — any seam but `e3` is refused; no case is created."""
    fails = []
    if assert_exemplar_scope("e3") != "e3":
        fails.append("assert_exemplar_scope('e3') did not return 'e3'")
    for bad in ("e4", "E3", "", "e3 ", "loyalty"):
        try:
            assert_exemplar_scope(bad)
        except OutOfExemplarScopeError:
            pass
        else:
            fails.append(f"assert_exemplar_scope({bad!r}) was ADMITTED — the exemplar guard leaks")
    try:
        _case(seam_id="e4")
    except OutOfExemplarScopeError:
        pass
    else:
        fails.append("CaseState(seam_id='e4') constructed — no case may be created outside the exemplar")
    return fails


def check_blocked_eligibility_names_its_predicate() -> list[str]:
    """AC-4 — a bare `blocked` is a DEFECT."""
    fails = []
    try:
        Eligibility(capability_id="cap-1", status="blocked")
    except ValueError:
        pass
    else:
        fails.append("a `blocked` Eligibility without unsatisfied_predicate was accepted — AC-4 violated")
    try:
        Eligibility(capability_id="cap-1", status="blocked", unsatisfied_predicate="no evidence yet")
    except Exception as e:  # noqa: BLE001
        fails.append(f"a well-formed blocked verdict was rejected: {e}")
    return fails


def check_append_only_records_are_frozen() -> list[str]:
    """Append-only records are immutable ONCE WRITTEN (ADR-067-B §2.6): the
    superseded lawful path must stay readable, so a record may never be edited
    in place."""
    fails = []
    d = HumanGateDecision(
        decision="grant", granted_by="operator-1", rationale="reviewed",
        selected_route="ADR", granted_at="2026-09-03T12:00:00Z",
        bound_checkpoint_id="ckpt-1", case_id="case-e3-0001",
    )
    for obj, fname, val in (
        (d, "decision", "deny"),
        (d, "selected_route", "investigation"),
        (CapabilityFinding("cap-1", "f-1", "body"), "body", "rewritten"),
        (SgslBasis("0.1.0", "0.1.0"), "graph_version", "9.9.9"),
        (HumanGateGranted("ADR", "ref-1"), "route", "investigation"),
    ):
        try:
            setattr(obj, fname, val)
        except Exception:
            pass
        else:
            fails.append(f"{type(obj).__name__}.{fname} is MUTABLE — an append-only record was edited in place")
    return fails


def check_merge_key_shape() -> list[str]:
    """AC-6 / oracle P3 — union keyed by `(capability_id, finding_id)`, with NO
    cross-capability deduplication. Two capabilities reaching the same
    conclusion is INFORMATION; collapsing it destroys that information."""
    fails = []
    a = CapabilityFinding("cap-A", "f-1", "site_A is authoritative")
    b = CapabilityFinding("cap-B", "f-1", "site_A is authoritative")
    if a.merge_key == b.merge_key:
        fails.append("identical bodies from DIFFERENT capabilities share a merge key — they would dedup, falsifying P3")
    if a.merge_key != ("cap-A", "f-1"):
        fails.append(f"merge_key is {a.merge_key}, expected ('cap-A', 'f-1')")
    return fails


def check_gate_record_leaf_shape() -> list[str]:
    """PRD-096 §C.4 — six leaves under TWO authorities. Gate L2-H1 ratifies this
    exact boundary, so the leaf set must match what was ratified."""
    fails = []
    names = {f.name for f in fields(HumanGateDecision)}
    human_only = {"decision", "granted_by", "rationale", "selected_route"}
    capability = {"granted_at", "bound_checkpoint_id"}
    missing = (human_only | capability) - names
    if missing:
        fails.append(f"HumanGateDecision is missing ratified leaves: {sorted(missing)}")
    if not human_only <= names:
        fails.append("the four human-only leaves HG-1..HG-4 are not all present")
    if "case_id" not in names:
        fails.append("the record is not bound to case_id (SEC C2)")
    if "bound_checkpoint_id" not in names:
        fails.append("the record is not bound to the checkpoint it was granted against (SEC C2)")
    return fails


CHECKS = [
    ("AC-14/P6  no route-shaped field on CaseState", check_no_route_field_exists),
    ("AC-14/P11a-ii  RouteAuthorization has exactly one constructor", check_route_authorization_has_exactly_one_constructor),
    ("DEC-097-1  projection is structurally unwritable", check_projection_is_structurally_unwritable),
    ("DEC-097-1/P7  projection preserves typed structure", check_projection_preserves_typed_structure),
    ("AC-10/P9  convergence cannot accept ExecutionResult", check_convergence_cannot_accept_execution_result),
    ("AC-20  exemplar scope guard refuses any seam but e3", check_exemplar_scope_guard),
    ("AC-4  blocked eligibility names its predicate", check_blocked_eligibility_names_its_predicate),
    ("ADR-067-B §2.6  append-only records are frozen", check_append_only_records_are_frozen),
    ("AC-6/P3  merge key preserves cross-capability findings", check_merge_key_shape),
    ("§C.4  gate record carries its six ratified leaves", check_gate_record_leaf_shape),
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
