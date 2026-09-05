"""WS6 proof — human gate: suspend, list, grant/deny, bind, stale-decision.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-7 / oracle P12 / SEC
C2 / DEC-097-10 / DEC-097-11. Under oracle rule 2 these are NOT the
discharge: P12 is discharged at WS12 by killing the process and asking the
persisted case its basis; AC-7 by running the stale-decision case against
the persisted store. The cross-process check below is the SHAPE of that
run, executed here as evidence the build can be put through it.

DESIGN (testing-python-libraries, runner rejected; verifying-external-
behavior for the runtime facts). Every check runs on a FILE-BACKED store in
a temporary directory — the in-memory checkpointer is inadmissible. The
real `e3` case is intaken (Lane 1 called for real), joined on the pinned
runtime, then suspended. The cross-process check drives the CLI by
SUBPROCESS against the same interpreter and asserts on EXIT CODES (O-3);
the child that suspends the case is this module itself, invoked with
`--child`. The stale-basis case uses the boundary test's technique: patch
the module-level Lane 1 call site with a diverged envelope and re-mediate.
"""
from __future__ import annotations

import ast
import contextlib
import io
import json
import pathlib
import pickle
import subprocess
import sys
import tempfile
from dataclasses import MISSING, fields
from typing import Any, Callable
from unittest.mock import patch

from sgsl.assembler import semantic_mediation as _real_lane1_call
from sgsl.contract import SemanticMediationResult

from lane2 import cli, human_gate as hg
from lane2 import semantic_boundary as sb
from lane2.contract import (
    CaseState,
    FrozenProjectionError,
    HumanGateGranted,
    ImmutableProjection,
    SealedCaseStateError,
)
from lane2.eligibility import write_eligibility
from lane2.human_gate import (
    REQUIRED_HUMAN_CLAIMS,
    CaseStore,
    GateNotEligible,
    HumanGateError,
    NoPendingGate,
    StaleGateDecision,
    derive_case_status,
    pending_gate_payload,
    record_gate_decision,
    route_authorization,
    suspend_for_gate,
)
from lane2.join import fan_out_and_join
from lane2.semantic_boundary import E3_SUBJECT, mediate, reset_fidelity_referents
from lane2.write_authority import (
    CASE_OPENER,
    SEMANTIC_BOUNDARY,
    HumanGateClaims,
    WriteRuleViolation,
    open_case,
    project,
)

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"
HUMAN_GATE_PY = LANE2 / "human_gate.py"
CLI_PY = LANE2 / "cli.py"
OPENED_AT = "2026-09-03T22:00:00Z"

_REAL = sb.semantic_mediation  # bound once, before any patch


def _expect(fn: Callable[[], Any], exc: type[BaseException]) -> str | None:
    try:
        fn()
    except exc:
        return None
    except Exception as e:  # noqa: BLE001
        return f"raised {type(e).__name__} instead of {exc.__name__}: {e}"
    return f"did not raise {exc.__name__}"


def _joined_case(opened_at: str = OPENED_AT) -> CaseState:
    """Real e3 through E5: open -> intake (Lane 1) -> eligibility -> fan-out/join -> eligibility."""
    reset_fidelity_referents()
    c = open_case(opened_at=opened_at, opener=CASE_OPENER)
    mediate(c, recorded_at="t0")
    write_eligibility(c)
    fan_out_and_join(c)
    write_eligibility(c)
    return c


def _claims(decision: str = "grant", route: str = "ADR", by: str = "operator-1") -> HumanGateClaims:
    return HumanGateClaims(decision=decision, granted_by=by, rationale="judged on the shown basis", selected_route=route)


def _cli(argv: list[str]) -> int:
    """Drive the CLI IN-PROCESS (O-3), asserting on the return code; its
    stdout/stderr are captured so the gate's own report stays readable."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        return cli.main(argv)


def _diverged(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    """The real envelope with its basis moved — what a graph edit would produce."""
    r = _REAL(subject, seam_id=seam_id)
    r.derivation_provenance.graph_version = "0.2.0"
    r.authority_state.authority_status = "settled"
    return r


class _Tmp:
    def __enter__(self) -> pathlib.Path:
        self._d = tempfile.TemporaryDirectory()
        return pathlib.Path(self._d.name) / "cases.sqlite"

    def __exit__(self, *exc: object) -> None:
        self._d.cleanup()


# --------------------------------------------------------------------------
# DEC-097-11 — one grant across a REAL interrupt/resume cycle => ONE record
# --------------------------------------------------------------------------


def check_dec_097_11_one_grant_one_record_across_real_interrupt_resume() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path:
        with CaseStore(path, clock=lambda: "t-gate") as s:
            if c.case_status != "open":
                fails.append(f"case_status before suspension is {c.case_status!r}, expected 'open'")
            pend = suspend_for_gate(s, c)
            if c.case_status != "suspended_for_human_gate" or pend.case.case_status != "suspended_for_human_gate":
                fails.append(f"suspension did not derive case_status: {c.case_status!r} / persisted {pend.case.case_status!r}")
            if not pend.bound_checkpoint_id:
                fails.append("no checkpoint id read back from the runtime at suspension")
            if pend.payload.get("case_id") != c.case_id or pend.payload.get("permitted_sdlc_routes") != ["ADR", "investigation"]:
                fails.append(f"pending payload does not show the e3 gate: {pend.payload.get('case_id')} {pend.payload.get('permitted_sdlc_routes')}")
            if pend.payload.get("required_human_claims") != list(REQUIRED_HUMAN_CLAIMS):
                fails.append("payload does not name the required human claims")
            if not pend.payload["evidence"]["capability_findings"] or not pend.payload["evidence"]["contradiction_marks"]:
                fails.append("payload does not preserve the evidence (findings + contradiction marks)")
            rec = record_gate_decision(s, c.case_id, _claims())
            latest = s.latest(c.case_id)
            if latest is None:
                fails.append("no latest checkpoint after recording")
                return fails
            case, _ = latest
            if len(case.human_gate_decisions) != 1:
                fails.append(f"EXACTLY ONE record expected across the interrupt/resume cycle, found {len(case.human_gate_decisions)} (DEC-097-11)")
            if case.human_gate_decisions and case.human_gate_decisions[0] != rec:
                fails.append("the returned record is not the persisted record")
            # WS7 (ADR-067-D §4.5 / oracle P8): the record binds to the checkpoint the RESUME ACT created —
            # the one carrying the fresh revalidation — whose projection EQUALS the shown one.
            if rec.bound_checkpoint_id == pend.bound_checkpoint_id:
                fails.append("record bound to the SHOWN checkpoint — the resume act did not persist a revalidated basis (WS7)")
            shown_case, bound_case = s.case_at(c.case_id, pend.bound_checkpoint_id), s.case_at(c.case_id, rec.bound_checkpoint_id)
            if not (shown_case.sgsl_projection == bound_case.sgsl_projection):
                fails.append("bound checkpoint's basis differs from the one the human was shown (SEC C2)")
            if len(bound_case.revalidation_log) != len(shown_case.revalidation_log) + 1:
                fails.append(f"bound checkpoint does not carry exactly one more revalidation act than the shown one: {len(bound_case.revalidation_log)} vs {len(shown_case.revalidation_log)}")
            if rec.case_id != c.case_id:
                fails.append("record not bound to case_id (SEC C2)")
            if (rec.decision, rec.granted_by, rec.selected_route, rec.granted_at) != ("grant", "operator-1", "ADR", "t-gate"):
                fails.append(f"record leaves wrong: {rec}")
            if case.case_status != "open":
                fails.append(f"case_status after the gate act is {case.case_status!r}, expected 'open'")
            if s.pending(c.case_id) is not None:
                fails.append("gate still pending after it was recorded")
        # a FRESH store on the same file (no in-memory state) reads the same single record
        with CaseStore(path) as s2:
            latest = s2.latest(c.case_id)
            if latest is None or len(latest[0].human_gate_decisions) != 1:
                fails.append("fresh store on the same file does not read exactly one record")
            elif latest[0].human_gate_decisions[0] != rec:
                fails.append("fresh store reads a different record")
            # the bound checkpoint is still readable, and its basis is the case's basis
            bound = s2.case_at(c.case_id, rec.bound_checkpoint_id)
            if not (bound.sgsl_projection == latest[0].sgsl_projection):
                fails.append("bound checkpoint's projection differs from the case's current projection")
            if bound.human_gate_decisions:
                fails.append("the bound (pre-decision) checkpoint carries a decision — history was rewritten")
    return fails


def check_node_order_interrupt_precedes_every_write() -> list[str]:
    """Structural: in the gate node, `interrupt()` is the FIRST call that is
    not a pure read; no append/derive/assemble/clock/store read precedes it."""
    fails: list[str] = []
    tree = ast.parse(HUMAN_GATE_PY.read_text(encoding="utf-8"))
    gate_fn = next(
        (n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "gate"), None
    )
    if gate_fn is None:
        return ["no `gate` node function found in human_gate.py"]
    calls: list[tuple[int, str]] = []
    for n in ast.walk(gate_fn):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            calls.append((n.lineno, name))
    interrupts = [ln for ln, name in calls if name == "interrupt"]
    if len(interrupts) != 1:
        fails.append(f"gate node calls interrupt {len(interrupts)} times, expected exactly one")
        return fails
    before = sorted({name for ln, name in calls if ln < interrupts[0]})
    allowed_before = {"pending_gate_payload"}
    bad = [n for n in before if n not in allowed_before]
    if bad:
        fails.append(f"calls BEFORE interrupt() in the gate node: {bad} — only the pure payload read is allowed (DEC-097-11)")
    after = {name for ln, name in calls if ln > interrupts[0]}
    for required in ("_claims_from", "assemble_gate_record", "append", "derive"):
        if required not in after:
            fails.append(f"{required} is not called after interrupt() in the gate node")
    if sum(1 for _, name in calls if name == "append") != 1:
        fails.append("the gate node must contain exactly ONE append")
    module_interrupts = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "interrupt"]
    if len(module_interrupts) != 1:
        fails.append(f"human_gate.py calls interrupt at {len(module_interrupts)} sites, expected one")
    return fails


# --------------------------------------------------------------------------
# P12-shaped — kill the process, list, grant, re-read (O-3: subprocess + exit codes)
# --------------------------------------------------------------------------


def _run(*args: str, store: pathlib.Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, *args, "--store", str(store)],
        capture_output=True, text=True, cwd=str(HERE),
    )


def check_cross_process_suspend_list_grant_reread() -> list[str]:
    fails: list[str] = []
    with _Tmp() as path:
        child = _run(str(HERE / "test_lane2_human_gate.py"), "--child", "suspend", store=path)
        if child.returncode != 0 or "CASE_ID:" not in child.stdout:
            return [f"child process did not suspend: rc={child.returncode} out={child.stdout.strip()[:200]} err={child.stderr.strip()[-300:]}"]
        case_id = child.stdout.split("CASE_ID:")[1].split()[0]
        child_bound = child.stdout.split("BOUND:")[1].split()[0]
        # list from a process that has none of the child's memory
        ls = _run("-m", "lane2.cli", "list-pending-gates", store=path)
        if ls.returncode != 0:
            fails.append(f"list-pending-gates exit {ls.returncode}: {ls.stderr.strip()[-300:]}")
        listing = json.loads(ls.stdout or "[]")
        mine = [p for p in listing if p.get("case_id") == case_id]
        if len(mine) != 1:
            fails.append(f"listing shows {len(mine)} entries for the suspended case")
        else:
            if mine[0]["bound_checkpoint_id"] != child_bound:
                fails.append("listing's checkpoint id differs from the one the child suspended at")
            if mine[0]["case_status"] != "suspended_for_human_gate" or mine[0]["human_gate_decisions"]:
                fails.append(f"listing does not show a suspended, undecided gate: {mine[0]['case_status']} {mine[0]['human_gate_decisions']}")
            if mine[0]["sgsl_basis"] != {"graph_version": "0.1.0", "ruling_schema_version": "0.1.0"}:
                fails.append(f"resumed case cannot state its basis (P12): {mine[0]['sgsl_basis']}")
        # DEC-097-10 across a process boundary: no --granted-by -> usage error, nothing written
        no_by = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--route", "ADR", "--rationale", "r", store=path)
        if no_by.returncode != 2:
            fails.append(f"grant-gate without --granted-by exited {no_by.returncode}, expected 2")
        ok = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--granted-by", "operator-1",
                  "--route", "ADR", "--rationale", "cross-process grant", store=path)
        if ok.returncode != 0:
            fails.append(f"grant-gate exit {ok.returncode}: {ok.stderr.strip()[-300:]}")
        else:
            rec = json.loads(ok.stdout)
            if rec.get("bound_checkpoint_id") == child_bound or rec.get("case_id") != case_id:
                fails.append("record printed by grant-gate is bound to the SHOWN checkpoint, or not to the case (SEC C2 / WS7)")
            if rec.get("granted_by") != "operator-1" or not rec.get("granted_at"):
                fails.append(f"record leaves wrong across processes: {rec}")
        again = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--granted-by", "operator-1",
                     "--route", "ADR", "--rationale", "again", store=path)
        if again.returncode != 1:
            fails.append(f"second grant-gate exited {again.returncode}, expected 1 (no pending gate)")
        # re-read in THIS process: exactly one record, bound where the child suspended
        with CaseStore(path) as s:
            latest = s.latest(case_id)
            if latest is None:
                fails.append("parent cannot read the case back from the file")
            else:
                case, _ = latest
                if len(case.human_gate_decisions) != 1:
                    fails.append(f"{len(case.human_gate_decisions)} records after one cross-process grant (DEC-097-11)")
                else:
                    b = case.human_gate_decisions[0].bound_checkpoint_id
                    shown_case, bound_case = s.case_at(case_id, child_bound), s.case_at(case_id, b)
                    if b == child_bound or not (shown_case.sgsl_projection == bound_case.sgsl_projection) \
                            or len(bound_case.revalidation_log) != len(shown_case.revalidation_log) + 1:
                        fails.append("persisted record is not bound to a revalidation checkpoint whose basis equals the shown one (WS7 / §C.4)")
                if s.pending(case_id) is not None:
                    fails.append("gate still pending after the cross-process grant")
                ls2 = _run("-m", "lane2.cli", "list-pending-gates", store=path)
                if json.loads(ls2.stdout or "[]"):
                    fails.append("list-pending-gates still lists the case after it was decided")
    return fails


# --------------------------------------------------------------------------
# DEC-097-10 — granted_by is explicit, never ambient
# --------------------------------------------------------------------------


_AMBIENT_MODULES = {"os", "getpass", "pwd", "subprocess", "socket", "platform"}
_AMBIENT_NAMES = {"getlogin", "getuser", "environ", "getenv", "USER", "LOGNAME", "USERNAME"}


def check_dec_097_10_granted_by_explicit_and_absent_when_not_supplied() -> list[str]:
    fails: list[str] = []
    for path in (HUMAN_GATE_PY, CLI_PY):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for n in ast.walk(tree):
            if isinstance(n, ast.Import):
                for a in n.names:
                    if a.name.split(".")[0] in _AMBIENT_MODULES:
                        fails.append(f"{path.name}:{n.lineno} imports {a.name} — an ambient-identity source (DEC-097-10)")
            if isinstance(n, ast.ImportFrom) and (n.module or "").split(".")[0] in _AMBIENT_MODULES:
                fails.append(f"{path.name}:{n.lineno} imports from {n.module} (DEC-097-10)")
            if isinstance(n, ast.Name) and n.id in _AMBIENT_NAMES:
                fails.append(f"{path.name}:{n.lineno} names {n.id} (DEC-097-10)")
            if isinstance(n, ast.Attribute) and n.attr in _AMBIENT_NAMES:
                fails.append(f"{path.name}:{n.lineno} reads .{n.attr} (DEC-097-10)")
    defaults = [f.name for f in fields(HumanGateClaims) if f.default is not MISSING or f.default_factory is not MISSING]
    if defaults:
        fails.append(f"HumanGateClaims has defaults: {defaults}")
    # the resume value must carry exactly the four claims — granted_by cannot be omitted or filled in
    for raw in ({"decision": "grant", "rationale": "r", "selected_route": "ADR"},
                {**{k: "x" for k in REQUIRED_HUMAN_CLAIMS}, "decision": "grant", "extra": "no"},
                "grant", None):
        r = _expect(lambda raw=raw: hg._claims_from(raw), HumanGateError)
        if r:
            fails.append(f"resume value {raw!r} accepted: {r}")
    r = _expect(lambda: HumanGateClaims(decision="grant", granted_by="", rationale="r", selected_route="ADR"), WriteRuleViolation)
    if r:
        fails.append(f"empty granted_by accepted: {r}")
    # in-process CLI: omitted --granted-by is a usage error and NOTHING is written
    c = _joined_case()
    with _Tmp() as path:
        with CaseStore(path, clock=lambda: "t") as s:
            pend = suspend_for_gate(s, c)
        rc = _cli(["grant-gate", "--case-id", c.case_id, "--route", "ADR", "--rationale", "r", "--store", str(path)])
        if rc != 2:
            fails.append(f"grant-gate without --granted-by returned {rc}, expected 2")
        rc = _cli(["grant-gate", "--case-id", c.case_id, "--granted-by", "  ", "--route", "ADR", "--rationale", "r", "--store", str(path)])
        if rc != 1:
            fails.append(f"grant-gate with a blank --granted-by returned {rc}, expected 1")
        with CaseStore(path) as s:
            p = s.pending(c.case_id)
            if p is None or p.bound_checkpoint_id != pend.bound_checkpoint_id or p.case.human_gate_decisions:
                fails.append("a refused grant changed the store (record written or gate no longer pending)")
    return fails


# --------------------------------------------------------------------------
# E5 precedes E6 — eligibility gates the suspension
# --------------------------------------------------------------------------


def check_e5_precedes_e6_suspension_requires_gate_recorder_eligible() -> list[str]:
    fails: list[str] = []
    reset_fidelity_referents()
    with _Tmp() as path, CaseStore(path) as s:
        fresh = open_case(opened_at="2026-09-03T22:01:00Z", opener=CASE_OPENER)
        r = _expect(lambda: suspend_for_gate(s, fresh), GateNotEligible)
        if r:
            fails.append(f"suspension without derived eligibility: {r}")
        write_eligibility(fresh)
        try:
            suspend_for_gate(s, fresh)
            fails.append("suspended a case with no semantic basis")
        except GateNotEligible as e:
            if "semantic_basis_present" not in str(e):
                fails.append(f"blocked verdict does not name semantic_basis_present: {e}")
        intaken = open_case(opened_at="2026-09-03T22:02:00Z", opener=CASE_OPENER)
        mediate(intaken, recorded_at="t0")
        write_eligibility(intaken)
        try:
            suspend_for_gate(s, intaken)
            fails.append("suspended a case before the fan-out/join (E5 precedes E6)")
        except GateNotEligible as e:
            if "findings_joined" not in str(e):
                fails.append(f"blocked verdict does not name findings_joined: {e}")
        if s.latest(intaken.case_id) is not None or s.latest(fresh.case_id) is not None:
            fails.append("a refused suspension wrote to the store")
        joined = _joined_case("2026-09-03T22:03:00Z")
        suspend_for_gate(s, joined)
        r = _expect(lambda: suspend_for_gate(s, joined), HumanGateError)
        if r:
            fails.append(f"double suspension: {r}")
    return fails


# --------------------------------------------------------------------------
# FINDING 2 — refusals happen BEFORE delivery; the thread is never stranded
# --------------------------------------------------------------------------


def check_refusals_precede_delivery_and_leave_the_gate_pending() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path, CaseStore(path, clock=lambda: "t") as s:
        pend = suspend_for_gate(s, c)
        r = _expect(lambda: record_gate_decision(s, c.case_id, _claims(route="rewrite")), HumanGateError)
        if r:
            fails.append(f"route outside permitted_sdlc_routes: {r}")
        r = _expect(lambda: record_gate_decision(s, "case-e3-nope", _claims()), NoPendingGate)
        if r:
            fails.append(f"unknown case: {r}")
        r = _expect(lambda: record_gate_decision(s, c.case_id, {"decision": "grant"}), HumanGateError)
        if r:
            fails.append(f"raw dict instead of HumanGateClaims: {r}")
        p = s.pending(c.case_id)
        if p is None or p.bound_checkpoint_id != pend.bound_checkpoint_id or p.case.human_gate_decisions:
            fails.append("a refusal changed the pending gate or wrote a record")
        # the thread is not stranded: a valid act still records exactly once, bound to the same checkpoint
        rec = record_gate_decision(s, c.case_id, _claims())
        latest = s.latest(c.case_id)
        if latest is None or len(latest[0].human_gate_decisions) != 1 or rec.bound_checkpoint_id == pend.bound_checkpoint_id \
                or not (s.case_at(c.case_id, rec.bound_checkpoint_id).sgsl_projection == s.case_at(c.case_id, pend.bound_checkpoint_id).sgsl_projection):
            fails.append("after refusals, the valid grant did not record exactly one record bound to a revalidation checkpoint with the shown basis (WS7)")
        r = _expect(lambda: record_gate_decision(s, c.case_id, _claims()), NoPendingGate)
        if r:
            fails.append(f"second act on a decided gate: {r}")
        if len(s.latest(c.case_id)[0].human_gate_decisions) != 1:
            fails.append("a second act appended a second record")
    return fails


def check_deny_is_recorded_and_authorizes_nothing() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path:
        with CaseStore(path, clock=lambda: "t") as s:
            suspend_for_gate(s, c)
        rc = _cli(["deny-gate", "--case-id", c.case_id, "--granted-by", "operator-1", "--route", "investigation",
                       "--rationale", "not on this basis", "--store", str(path)])
        if rc != 0:
            fails.append(f"deny-gate returned {rc}")
        with CaseStore(path) as s:
            case, _ = s.latest(c.case_id)
            if len(case.human_gate_decisions) != 1 or case.human_gate_decisions[0].decision != "deny":
                fails.append(f"denial not recorded as one record: {case.human_gate_decisions}")
            if case.human_gate_decisions and case.human_gate_decisions[0].selected_route != "investigation":
                fails.append("denial did not keep the human's HG-4 verbatim")
            r = _expect(lambda: route_authorization(s, case, 0), HumanGateError)
            if r:
                fails.append(f"a denial authorized a route: {r}")
            try:
                route_authorization(s, case, 0)
            except StaleGateDecision:
                fails.append("a denial was reported as STALE rather than as a denial")
            except HumanGateError:
                pass
    return fails


# --------------------------------------------------------------------------
# AC-7 / §C.3 — a stale decision stops authorizing and remains readable
# --------------------------------------------------------------------------


def check_ac7_stale_decision_stops_authorizing_and_remains_readable() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path, CaseStore(path, clock=lambda: "t") as s:
        suspend_for_gate(s, c)
        rec = record_gate_decision(s, c.case_id, _claims())
        case, _ = s.latest(c.case_id)
        auth = route_authorization(s, case, 0)
        if auth != HumanGateGranted(route="ADR", gate_decision_ref=f"{c.case_id}#human_gate_decisions[0]"):
            fails.append(f"current grant did not authorize its route: {auth}")
        if not isinstance(auth, HumanGateGranted):
            fails.append("authorization is not the single e3 constructor")
        # limb 1 — the basis MOVES through the boundary (existing invalidation path)
        with patch.object(sb, "semantic_mediation", _diverged):
            entry = mediate(case, recorded_at="t1")
        if not entry.divergence_detected or "human_gate_decisions[0]" not in entry.invalidations_emitted:
            fails.append(f"divergence did not mark the gate decision: {entry}")
        r = _expect(lambda: route_authorization(s, case, 0), StaleGateDecision)
        if r:
            fails.append(f"stale decision still authorizes after basis divergence: {r}")
        if len(case.human_gate_decisions) != 1 or case.human_gate_decisions[0] != rec:
            fails.append("the superseded decision was altered or removed — it must remain readable (ADR-067-B §2.6)")
        historical = s.case_at(c.case_id, rec.bound_checkpoint_id)
        if not (historical.sgsl_projection == ImmutableProjection(_REAL(E3_SUBJECT, seam_id="e3"))):
            fails.append("the bound checkpoint's basis is no longer readable as the original lawful state")
        if case.sgsl_projection == historical.sgsl_projection:
            fails.append("premise broken: the basis did not move")
        # limb 1 ALONE — the basis moves and comes BACK (A -> B -> A): the projection again equals the
        # bound checkpoint's, so only the invalidation mark says the decision was superseded.
        with patch.object(sb, "semantic_mediation", _REAL):
            back = mediate(case, recorded_at="t2")
        if not back.divergence_detected or not (case.sgsl_projection == historical.sgsl_projection):
            fails.append("premise broken: the basis did not return to the bound one")
        r = _expect(lambda: route_authorization(s, case, 0), StaleGateDecision)
        if r:
            fails.append(f"a decision superseded by the invalidation path re-authorized when the basis returned: {r}")
        # limb 2 — the §C.4 binding alone (no mark): projection replaced wholesale, no divergence act logged
        case2, _ = s.latest(c.case_id)
        project(case2, SEMANTIC_BOUNDARY, ImmutableProjection(_diverged(E3_SUBJECT, seam_id="e3")))
        if case2.invalidation_marks:
            fails.append("premise broken: limb-2 case carries a mark")
        r = _expect(lambda: route_authorization(s, case2, 0), StaleGateDecision)
        if r:
            fails.append(f"bound-checkpoint comparison did not catch a moved basis: {r}")
        r = _expect(lambda: route_authorization(s, case, 3), HumanGateError)
        if r:
            fails.append(f"missing decision index: {r}")
        # nothing in the package can remove a mark, a decision, or a checkpoint
        removers = [n for n in dir(hg) + dir(CaseStore) if any(w in n.lower() for w in ("delete", "remove", "truncate", "compact", "fork", "purge", "reset", "resolve"))]
        if removers:
            fails.append(f"human_gate exposes a destructive or resolving operation: {removers}")
    return fails


# --------------------------------------------------------------------------
# FINDING 1 — the projection survives a checkpoint round trip, still frozen
# --------------------------------------------------------------------------


def check_projection_survives_checkpoint_round_trip_still_frozen_and_verbatim() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    proj = c.sgsl_projection
    back = pickle.loads(pickle.dumps(proj))
    if not (back == proj) or not isinstance(back, ImmutableProjection):
        fails.append("pickle round trip lost the projection or its type")
    if back.projected_field_names() != proj.projected_field_names() or back.projected_type is not proj.projected_type:
        fails.append("round trip lost the visible typed structure (P6 limb 1)")
    r = _expect(lambda: setattr(back, "selected_route_reason", "chosen"), FrozenProjectionError)
    if r:
        fails.append(f"reconstructed projection is writable: {r}")
    r = _expect(lambda: setattr(back.authority_state, "authoritative_site", "x"), FrozenProjectionError)
    if r:
        fails.append(f"reconstructed nested projection is writable: {r}")
    inner = object.__getattribute__(proj, "_value")
    if proj.__reduce__()[1][0] is inner:
        fails.append("__reduce__ hands out the live inner object — an unwrap escape hatch")
    if not hasattr(proj.__reduce__()[1][0], "authority_state"):
        fails.append("__reduce__ argument is not a lossless copy of the wrapped value")
    case_back = pickle.loads(pickle.dumps(c))
    r = _expect(lambda: setattr(case_back, "case_status", "closed"), SealedCaseStateError)
    if r:
        fails.append(f"reconstructed CaseState is not sealed: {r}")
    if case_back.capability_findings != c.capability_findings or case_back.eligibility != c.eligibility:
        fails.append("round trip altered findings or eligibility")
    # persisted through the REAL store, compared against an INDEPENDENT Lane 1 call (outside the build)
    with _Tmp() as path:
        with CaseStore(path) as s:
            suspend_for_gate(s, c)
        with CaseStore(path) as s2:
            persisted, _ = s2.latest(c.case_id)
        fresh = _real_lane1_call(E3_SUBJECT, seam_id="e3")
        if not (persisted.sgsl_projection == fresh):
            fails.append("persisted projection differs from an independent real Lane 1 call (AC-3 fidelity across the store)")
        sites = [x["site"] for x in persisted.sgsl_projection.authority_state.authority_site_facts["observed_competing_sites"]]
        want = [x["site"] for x in fresh.authority_state.authority_site_facts["observed_competing_sites"]]
        if sites != want:
            fails.append(f"competing-site order changed across the store: {sites} != {want} (AC-15)")
    return fails


# --------------------------------------------------------------------------
# Surface — the CLI pair and nothing more; smallest mechanism
# --------------------------------------------------------------------------


def check_surface_is_the_cli_pair_and_nothing_more() -> list[str]:
    fails: list[str] = []
    parser = cli.build_parser()
    subs = [a for a in parser._actions if isinstance(a, argparse_subparsers_type())]
    names = sorted(subs[0].choices) if subs else []
    if names != sorted(cli.COMMANDS) or len(names) != 3:
        fails.append(f"CLI exposes {names}, expected exactly {sorted(cli.COMMANDS)}")
    for name in ("grant-gate", "deny-gate"):
        sp = subs[0].choices[name]
        required = sorted(a.dest for a in sp._actions if a.required)
        if required != ["case_id", "granted_by", "rationale", "route"]:
            fails.append(f"{name} required arguments {required}")
    src = HUMAN_GATE_PY.read_text(encoding="utf-8")
    tree = ast.parse(src)
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            if name in ("sorted", "sort", "max", "min", "rank", "score"):
                fails.append(f"human_gate.py:{n.lineno} calls {name}() (AC-15)")
            if isinstance(f, ast.Attribute) and f.attr == "__setattr__":
                fails.append(f"human_gate.py:{n.lineno} bypasses the write path (T3)")
            if name in ("get_state_history", "add_conditional_edges", "Send"):
                fails.append(f"human_gate.py:{n.lineno} uses {name} — unexercised runtime generality (P11a-ii)")
    # update_state: exercised by e3 since WS8 (persist_progression, FINDING 4) — ONE site, never on the gate path.
    us = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") in ("update_state", "aupdate_state")]
    if len(us) != 1:
        fails.append(f"human_gate.py has {len(us)} update_state sites, expected exactly one (persist_progression)")
    for fn in ast.walk(tree):
        if isinstance(fn, ast.FunctionDef) and fn.name in ("gate", "_suspend", "suspend_for_gate", "record_gate_decision"):
            if any(isinstance(n, ast.Call) and getattr(n.func, "attr", "") in ("update_state", "aupdate_state") for n in ast.walk(fn)):
                fails.append(f"human_gate.py: {fn.name} uses update_state — drops the pending interrupt (FINDING 3)")
    if "object.__setattr__" in src:
        fails.append("human_gate.py contains object.__setattr__")
    # the verdict is READ from the case, never re-derived here: no import from lane2.eligibility
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and (n.module or "").startswith("lane2.eligibility"):
            fails.append(f"human_gate.py:{n.lineno} imports lane2.eligibility — the gate re-derives instead of reading the verdict")
        if isinstance(n, ast.Call) and getattr(n.func, "id", "") in ("write_eligibility", "derive_eligibility"):
            fails.append(f"human_gate.py:{n.lineno} re-derives eligibility")
    nodes = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "add_node"]
    if len(nodes) != 1:
        fails.append(f"gate graph declares {len(nodes)} nodes, expected one")
    # pure functions are pure
    c = _joined_case()
    if pending_gate_payload(c) != pending_gate_payload(c):
        fails.append("pending_gate_payload is not deterministic")
    if derive_case_status(c) != derive_case_status(c):
        fails.append("derive_case_status is not deterministic")
    got = [f["capability_id"] for f in pending_gate_payload(c)["evidence"]["capability_findings"]]
    if got != [f.capability_id for f in c.capability_findings]:
        fails.append("payload does not carry findings in case order")
    return fails


def argparse_subparsers_type() -> type:
    import argparse
    return argparse._SubParsersAction


# --------------------------------------------------------------------------
# child mode — a genuinely separate process that suspends the real e3 case
# --------------------------------------------------------------------------


def _child(argv: list[str]) -> int:
    mode, store = argv[0], pathlib.Path(argv[argv.index("--store") + 1])
    if mode != "suspend":
        return 3
    c = _joined_case("2026-09-03T22:10:00Z")
    with CaseStore(store) as s:
        pend = suspend_for_gate(s, c)
    print(f"CASE_ID:{pend.case_id} BOUND:{pend.bound_checkpoint_id}")
    return 0


CHECKS = [
    ("DEC-097-11  one grant across a REAL interrupt/resume cycle => exactly one record, bound to the pending checkpoint", check_dec_097_11_one_grant_one_record_across_real_interrupt_resume),
    ("DEC-097-11  gate node: interrupt() precedes every write (AST)", check_node_order_interrupt_precedes_every_write),
    ("P12/O-3  kill the process: child suspends; CLI lists + grants by subprocess; parent re-reads one record", check_cross_process_suspend_list_grant_reread),
    ("DEC-097-10  granted_by explicit: no ambient source; absent => usage error, nothing written", check_dec_097_10_granted_by_explicit_and_absent_when_not_supplied),
    ("E5→E6  suspension activates only when gate_recorder is eligible (verdict read, not re-derived)", check_e5_precedes_e6_suspension_requires_gate_recorder_eligible),
    ("FINDING 2  refusals precede delivery; the gate stays pending; the thread is never stranded", check_refusals_precede_delivery_and_leave_the_gate_pending),
    ("§C.4  deny-gate records the human act; a denial authorizes nothing", check_deny_is_recorded_and_authorizes_nothing),
    ("AC-7/§C.3  stale decision stops authorizing (both limbs) and remains readable", check_ac7_stale_decision_stops_authorizing_and_remains_readable),
    ("FINDING 1  projection survives the checkpoint round trip: frozen, typed, verbatim vs independent Lane 1 call", check_projection_survives_checkpoint_round_trip_still_frozen_and_verbatim),
    ("§L Q6/P11a-ii  the CLI pair and nothing more; one node, no ranking, no direct write", check_surface_is_the_cli_pair_and_nothing_more),
]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        sys.exit(_child(sys.argv[2:]))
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
