"""WS7 proof — the resume precondition: re-run, compare, invalidate, THEN progress.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-8 / AC-9 / oracle P5,
P8, P12 / SEC C1, C4 / ADR-067-D §4.5. NOT the discharge: P12 and AC-8 are
discharged at WS12 by killing the process, resuming through the CLI and
reading the PERSISTED case; AC-7's stale case likewise against the persisted
store. The cross-process check below is the SHAPE of that run.

DESIGN (testing-python-libraries, runner rejected; verifying-external-
behavior for the runtime facts). Every check runs on a FILE-BACKED store in
a temporary directory. The real `e3` case is intaken (Lane 1 called for
real), joined, suspended. A moved basis is produced the way the boundary and
WS6 tests do it: patch the module-level Lane 1 call site with a diverged
envelope, so the resume act's fresh call returns it. Cross-process
divergence uses this module's `--child` modes: one process suspends, another
resumes with the patched envelope, a third re-reads the store.
"""
from __future__ import annotations

import ast
import contextlib
import io
import json
import pathlib
import subprocess
import sys
import tempfile
from dataclasses import asdict
from typing import Any, Callable
from unittest.mock import patch

from sgsl.assembler import semantic_mediation as _real_lane1_call
from sgsl.contract import SemanticMediationResult

from lane2 import cli, eligibility as el, human_gate as hg, resume as rs
from lane2 import semantic_boundary as sb
from lane2.contract import CaseState, HumanGateGranted, ImmutableProjection
from lane2.eligibility import write_eligibility
from lane2.human_gate import (
    BasisDivergedOnResume,
    CaseStore,
    GateNotEligible,
    HumanGateError,
    StaleGateDecision,
    record_gate_decision,
    route_authorization,
    suspend_for_gate,
)
from lane2.join import fan_out_and_join
from lane2.resume import revalidate_on_resume, semantic_basis
from lane2.semantic_boundary import E3_SUBJECT, fidelity_referents, mediate, reset_fidelity_referents
from lane2.write_authority import CASE_OPENER, HumanGateClaims, open_case

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"
RESUME_PY = LANE2 / "resume.py"
HUMAN_GATE_PY = LANE2 / "human_gate.py"
OPENED_AT = "2026-09-03T23:00:00Z"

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
    reset_fidelity_referents()
    c = open_case(opened_at=opened_at, opener=CASE_OPENER)
    mediate(c, recorded_at="t0")
    write_eligibility(c)
    fan_out_and_join(c)
    write_eligibility(c)
    return c


def _claims(decision: str = "grant", route: str = "ADR", by: str = "operator-1") -> HumanGateClaims:
    return HumanGateClaims(decision=decision, granted_by=by, rationale="judged on the shown basis", selected_route=route)


def _diverged(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    r.derivation_provenance.graph_version = "0.2.0"
    r.authority_state.authority_status = "settled"
    return r


def _failed(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    r.status = "internal_failure"
    return r


def _cli(argv: list[str]) -> int:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        return cli.main(argv)


def _cli_out(argv: list[str]) -> tuple[int, str]:
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        rc = cli.main(argv)
    return rc, out.getvalue()


class _Tmp:
    def __enter__(self) -> pathlib.Path:
        self._d = tempfile.TemporaryDirectory()
        return pathlib.Path(self._d.name) / "cases.sqlite"

    def __exit__(self, *exc: object) -> None:
        self._d.cleanup()


def _calls(fn: ast.AST) -> list[tuple[int, str]]:
    out = []
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            out.append((n.lineno, name))
    return out


def _fn(tree: ast.Module, name: str) -> ast.FunctionDef | None:
    return next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name), None)


# --------------------------------------------------------------------------
# AC-8 / P8 / P12 — a grant RE-RUNS through the boundary and binds to the revalidation checkpoint
# --------------------------------------------------------------------------


def check_resume_reruns_through_the_boundary_before_the_record_and_binds_to_it() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path:
        with CaseStore(path, clock=lambda: "t-gate") as s:
            pend = suspend_for_gate(s, c)
            shown = pend.bound_checkpoint_id
            n_ref = len(fidelity_referents(c.case_id))
            rec = record_gate_decision(s, c.case_id, _claims())
            case, latest_id = s.latest(c.case_id)
            log = case.revalidation_log
            if len(log) != 2:
                fails.append(f"one resume act must append exactly ONE revalidation entry: {len(log)} entries (AC-8)")
                return fails
            if log[1].divergence_detected or log[1].invalidations_emitted:
                fails.append(f"unchanged basis reported as divergent: {log[1]}")
            if not log[1].recorded_at or log[1].recorded_at == "t0":
                fails.append(f"resume revalidation entry has no fresh recorded_at: {log[1].recorded_at!r}")
            if log[1].basis != case.sgsl_basis or log[1].basis != log[0].basis:
                fails.append("resume revalidation basis differs from the intake basis on an unchanged graph")
            # the fresh call happened THROUGH the boundary: a new fidelity referent was captured (DEC-097-2)
            refs = fidelity_referents(c.case_id)
            if len(refs) != n_ref + 1 or refs[-1].act_index != 1:
                fails.append(f"resume did not capture a fidelity referent at the boundary: {len(refs)} refs, last act {refs[-1].act_index if refs else None}")
            elif not (case.sgsl_projection == refs[-1].returned):
                fails.append("persisted projection after resume differs from the value Lane 1 returned at resume (AC-3(i))")
            # binding (§C.4 / P8): to the checkpoint the resume act CREATED, whose log carries the fresh act
            if rec.bound_checkpoint_id == shown:
                fails.append("record bound to the SHOWN checkpoint — the decision traces to the carried-forward basis, not a re-derived one (P8)")
            bound = s.case_at(c.case_id, rec.bound_checkpoint_id)
            shown_case = s.case_at(c.case_id, shown)
            if len(bound.revalidation_log) != 2 or len(shown_case.revalidation_log) != 1:
                fails.append(f"bound checkpoint must carry the resume act and the shown one must not: {len(bound.revalidation_log)} / {len(shown_case.revalidation_log)}")
            if bound.human_gate_decisions:
                fails.append("bound (pre-decision) checkpoint already carries a decision — history rewritten")
            if not (bound.sgsl_projection == shown_case.sgsl_projection == case.sgsl_projection):
                fails.append("projection differs across shown / bound / current on an unchanged graph")
            if bound.eligibility != case.eligibility or not any(e.capability_id == "gate_recorder" and e.status == "eligible" for e in bound.eligibility):
                fails.append("eligibility at the bound checkpoint was not recalculated to an eligible gate_recorder")
            if len(case.human_gate_decisions) != 1 or s.pending(c.case_id) is not None:
                fails.append("exactly one record and no pending gate expected after the act")
            auth = route_authorization(s, case, 0)
            if auth != HumanGateGranted(route="ADR", gate_decision_ref=f"{c.case_id}#human_gate_decisions[0]"):
                fails.append(f"a grant on a current, revalidated basis did not authorize: {auth}")
            # every checkpoint remains readable: shown, bound, latest
            ids = {shown, rec.bound_checkpoint_id, latest_id}
            if len(ids) != 3:
                fails.append(f"shown / bound / latest are not three distinct readable checkpoints: {ids}")
        with CaseStore(path) as s2:  # fresh process-like store: same facts
            case2, _ = s2.latest(c.case_id)
            if len(case2.revalidation_log) != 2 or len(case2.human_gate_decisions) != 1:
                fails.append("fresh store does not read the resume act under the decision")
    return fails


# --------------------------------------------------------------------------
# ADR-067-D §4.5 — the ORDER is binding: re-run -> compare -> invalidate -> THEN eligibility; before delivery
# --------------------------------------------------------------------------


def check_order_is_binding_rerun_compare_invalidate_then_eligibility_before_delivery() -> list[str]:
    fails: list[str] = []
    tree = ast.parse(RESUME_PY.read_text(encoding="utf-8"))
    fn = _fn(tree, "revalidate_on_resume")
    if fn is None:
        return ["no revalidate_on_resume in resume.py"]
    calls = _calls(fn)
    med = [ln for ln, n in calls if n == "mediate"]
    elig = [ln for ln, n in calls if n in ("write_eligibility", "derive_eligibility", "derive")]
    if len(med) != 1:
        fails.append(f"revalidate_on_resume calls mediate {len(med)} times, expected exactly one (DEC-097-7 — through WS2's site)")
    if len(elig) != 1 or not [ln for ln, n in calls if n == "write_eligibility"]:
        fails.append(f"revalidate_on_resume must recalculate eligibility exactly once via write_eligibility: {elig}")
    if med and elig and not all(m < e for m in med for e in elig):
        fails.append("eligibility is recalculated BEFORE the re-run — a resume advanced on a stale basis (ADR-067-D §4.5)")
    if any(n == "semantic_mediation" for _, n in calls):
        fails.append("resume.py calls semantic_mediation itself (AC-2 / DEC-097-7)")
    # the recorder: revalidate_on_resume, then the re-suspension, THEN Command(resume=) — nothing else between
    htree = ast.parse(HUMAN_GATE_PY.read_text(encoding="utf-8"))
    rec_fn = _fn(htree, "record_gate_decision")
    if rec_fn is None:
        return fails + ["no record_gate_decision in human_gate.py"]
    rcalls = _calls(rec_fn)
    reval = [ln for ln, n in rcalls if n == "revalidate_on_resume"]
    resusp = [ln for ln, n in rcalls if n == "_suspend"]
    cmd = [ln for ln, n in rcalls if n == "Command"]
    if len(reval) != 1 or len(cmd) != 1 or len(resusp) != 1:
        fails.append(f"record_gate_decision must call revalidate_on_resume once, _suspend once, Command once: {reval} {resusp} {cmd}")
    elif not (reval[0] < resusp[0] < cmd[0]):
        fails.append(f"order in the recorder must be revalidate -> persist (re-suspend) -> deliver: {reval[0]} {resusp[0]} {cmd[0]} (FINDING 2)")
    # the NODE never re-mediates (FINDING 2: a raise after interrupt strands the thread)
    gate_fn = _fn(htree, "gate")
    node_calls = {n for _, n in _calls(gate_fn)} if gate_fn else set()
    for bad in ("mediate", "revalidate_on_resume", "semantic_mediation", "write_eligibility", "_suspend"):
        if bad in node_calls:
            fails.append(f"the gate node calls {bad} — a refusal after delivery would strand the thread (FINDING 2)")
    # human_gate.py has exactly ONE fresh-input invoke (in _suspend) and ONE Command invoke; no update_state
    hcalls = _calls(htree)
    invokes = [ln for ln, n in hcalls if n == "invoke"]
    if len(invokes) != 2:
        fails.append(f"human_gate.py has {len(invokes)} invoke sites, expected exactly two (fresh input in _suspend, Command in the recorder)")
    # update_state DROPS a pending interrupt (FINDING 3): it may appear NOWHERE on the gate path. WS8's
    # persist_progression is the ONE site, and it refuses while a gate is pending (FINDING 4).
    for fname in ("gate", "_suspend", "suspend_for_gate", "record_gate_decision", "route_authorization"):
        f = _fn(htree, fname)
        if f is not None and any(n in ("update_state", "aupdate_state") for _, n in _calls(f)):
            fails.append(f"human_gate.py: {fname} uses update_state — it DROPS the pending interrupt on the pin (FINDING 3)")
    sites = [ln for ln, n in hcalls if n in ("update_state", "aupdate_state")]
    pp = _fn(htree, "persist_progression")
    if pp is None or len(sites) != 1 or not any(n == "update_state" for _, n in _calls(pp)):
        fails.append(f"human_gate.py must have exactly ONE update_state site, inside persist_progression: {sites}")
    # BEHAVIOUR: at the moment eligibility is recalculated the marks already exist and the basis is the fresh one
    seen: list[tuple[int, str | None, int]] = []
    real_write = rs.write_eligibility

    def spy(case: CaseState):
        seen.append((len(case.invalidation_marks), case.sgsl_basis.graph_version if case.sgsl_basis else None, len(case.revalidation_log)))
        return real_write(case)

    c = _joined_case()
    with patch.object(rs, "write_eligibility", spy), patch.object(sb, "semantic_mediation", _diverged):
        entry = revalidate_on_resume(c, recorded_at="t1")
    if len(seen) != 1:
        fails.append(f"write_eligibility called {len(seen)} times during one resume, expected once")
    else:
        marks, gv, acts = seen[0]
        if marks == 0 or gv != "0.2.0" or acts != 2:
            fails.append(f"eligibility recalculated BEFORE invalidation/re-run took effect: marks={marks} basis={gv} acts={acts}")
    if not entry.divergence_detected or "eligibility" not in entry.invalidations_emitted:
        fails.append(f"divergence on resume did not invalidate eligibility: {entry}")
    if not any(m.target == "eligibility" and m.reason == "basis_divergence" for m in c.invalidation_marks):
        fails.append("no basis_divergence mark on eligibility after a moved basis")
    if not any(e.capability_id == "gate_recorder" and e.status == "eligible" for e in c.eligibility):
        fails.append("eligibility was not recalculated over the moved basis")
    return fails


# --------------------------------------------------------------------------
# P5 / §C.3 — divergence on resume: refused BEFORE delivery, persisted, gate re-presented on the moved basis
# --------------------------------------------------------------------------


def check_divergence_refuses_before_delivery_and_re_presents_the_gate_on_the_moved_basis() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path, CaseStore(path, clock=lambda: "t-gate") as s:
        pend = suspend_for_gate(s, c)
        x = pend.bound_checkpoint_id
        with patch.object(sb, "semantic_mediation", _diverged):
            r = _expect(lambda: record_gate_decision(s, c.case_id, _claims()), BasisDivergedOnResume)
        if r:
            fails.append(f"a moved basis did not refuse the act: {r}")
        p = s.pending(c.case_id)
        if p is None:
            return fails + ["after a divergence refusal the gate is no longer pending — the thread is stranded"]
        y = p.bound_checkpoint_id
        if y == x:
            fails.append("divergence refusal did not persist the re-established basis (same checkpoint)")
        if p.payload.get("sgsl_basis") != {"graph_version": "0.2.0", "ruling_schema_version": "0.1.0"}:
            fails.append(f"re-presented gate does not show the MOVED basis: {p.payload.get('sgsl_basis')}")
        pc = p.case
        if len(pc.revalidation_log) != 2 or not pc.revalidation_log[1].divergence_detected:
            fails.append(f"persisted case does not carry the divergence act: {pc.revalidation_log}")
        if pc.human_gate_decisions:
            fails.append("a refused act was recorded as a decision")
        if not any(m.target == "eligibility" and m.reason == "basis_divergence" for m in pc.invalidation_marks):
            fails.append("persisted case lacks the eligibility invalidation mark")
        if not any(e.capability_id == "gate_recorder" and e.status == "eligible" for e in pc.eligibility):
            fails.append("persisted eligibility was not recalculated after invalidation")
        if pc.case_status != "suspended_for_human_gate":
            fails.append(f"case_status after re-presentation is {pc.case_status!r}")
        if not (s.case_at(c.case_id, x).sgsl_projection == ImmutableProjection(_REAL(E3_SUBJECT, seam_id="e3"))):
            fails.append("the shown checkpoint's original basis is no longer readable")
        if len(s.list_pending()) != 1:
            fails.append(f"list_pending shows {len(s.list_pending())} gates, expected one (re-presented)")
        # still moved: a fresh decision on the moved basis records, bound to a NEW revalidation checkpoint
        with patch.object(sb, "semantic_mediation", _diverged):
            rec = record_gate_decision(s, c.case_id, _claims(route="investigation"))
        case, _ = s.latest(c.case_id)
        z = rec.bound_checkpoint_id
        if z in (x, y):
            fails.append("the grant after divergence is bound to a stale checkpoint")
        if len(case.revalidation_log) != 3 or case.revalidation_log[2].divergence_detected:
            fails.append(f"second resume act on an unchanged (moved) basis mis-logged: {[e.divergence_detected for e in case.revalidation_log]}")
        if len(case.human_gate_decisions) != 1 or rec.selected_route != "investigation":
            fails.append("the fresh decision on the moved basis was not recorded verbatim")
        if not (s.case_at(c.case_id, z).sgsl_projection == ImmutableProjection(_diverged(E3_SUBJECT, seam_id="e3"))):
            fails.append("bound checkpoint does not hold the moved basis the human decided on")
        if not isinstance(route_authorization(s, case, 0), HumanGateGranted):
            fails.append("a grant on the re-established basis does not authorize")
        # the record's basis is the moved one; the ORIGINAL checkpoint is still readable evidence
        for cp, gv in ((x, "0.1.0"), (y, "0.2.0"), (z, "0.2.0")):
            if s.case_at(c.case_id, cp).sgsl_basis.graph_version != gv:
                fails.append(f"checkpoint {cp[-8:]} basis is not {gv}")
    # A -> B -> A on the persisted store: two divergence refusals, then a grant
    c2 = _joined_case("2026-09-03T23:01:00Z")
    with _Tmp() as path, CaseStore(path, clock=lambda: "t") as s:
        suspend_for_gate(s, c2)
        with patch.object(sb, "semantic_mediation", _diverged):
            if not _expect(lambda: record_gate_decision(s, c2.case_id, _claims()), BasisDivergedOnResume) is None:
                fails.append("A->B not refused")
        # real Lane 1 again: B -> A is ALSO a divergence (the basis moved back) and is refused
        r = _expect(lambda: record_gate_decision(s, c2.case_id, _claims()), BasisDivergedOnResume)
        if r:
            fails.append(f"B->A (basis returned) not refused: {r}")
        rec = record_gate_decision(s, c2.case_id, _claims())
        case, _ = s.latest(c2.case_id)
        flags = [e.divergence_detected for e in case.revalidation_log]
        if flags != [False, True, True, False]:
            fails.append(f"A->B->A->grant revalidation flags {flags}, expected [F, T, T, F]")
        if sum(1 for m in case.invalidation_marks if m.target == "eligibility") != 2:
            fails.append("two divergence acts should have left two additive eligibility marks (ADR-067-B §2.6)")
        if len(case.human_gate_decisions) != 1 or not isinstance(route_authorization(s, case, 0), HumanGateGranted):
            fails.append("the grant after A->B->A did not record once / authorize")
    return fails


# --------------------------------------------------------------------------
# AC-7 / AC-9 — a decision never advances on a stale basis; the superseded path stays readable
# --------------------------------------------------------------------------


def check_stale_grant_stops_authorizing_and_the_persisted_history_stays_readable() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path:
        with CaseStore(path, clock=lambda: "t") as s:
            suspend_for_gate(s, c)
            rec = record_gate_decision(s, c.case_id, _claims())
            case, _ = s.latest(c.case_id)
            route_authorization(s, case, 0)  # current
            with patch.object(sb, "semantic_mediation", _diverged):
                entry = revalidate_on_resume(case, recorded_at="t9")
            if "human_gate_decisions[0]" not in entry.invalidations_emitted:
                fails.append("post-decision revalidation did not mark the decision")
            r = _expect(lambda: route_authorization(s, case, 0), StaleGateDecision)
            if r:
                fails.append(f"stale grant still authorizes: {r}")
            if case.human_gate_decisions != (rec,):
                fails.append("the superseded decision was altered or removed")
            if semantic_basis(case)["gate_decisions"][0]["superseded"] is not True:
                fails.append("semantic_basis does not report the decision as superseded")
            if s.case_at(c.case_id, rec.bound_checkpoint_id).sgsl_basis.graph_version != "0.1.0":
                fails.append("the bound checkpoint no longer reads back the basis the human decided on")
        # HONEST LIMIT (stated, not hidden): the post-decision revalidation above lived in memory. The
        # persisted store still holds the pre-move case, so a fresh store re-authorizes from it. Persisting
        # a post-decision revalidation is the post-build path (WS9); WS7 persists only the resume act.
        with CaseStore(path) as s2:
            persisted, _ = s2.latest(c.case_id)
            if len(persisted.revalidation_log) != 2:
                fails.append("premise broken: the persisted case should carry only intake + resume acts")
            if not isinstance(route_authorization(s2, persisted, 0), HumanGateGranted):
                fails.append("premise broken: the persisted (pre-move) case should still authorize")
    return fails


# --------------------------------------------------------------------------
# P12 second limb — the case states its basis from persisted state; the report is pure
# --------------------------------------------------------------------------


def check_semantic_basis_report_is_pure_and_read_from_persisted_state() -> list[str]:
    fails: list[str] = []
    tree = ast.parse(RESUME_PY.read_text(encoding="utf-8"))
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            roots = [a.name.split(".")[0] for a in n.names] if isinstance(n, ast.Import) else [(n.module or "").split(".")[0]]
            for r in roots:
                if r in ("datetime", "time", "os", "getpass", "sgsl", "langgraph", "sqlite3"):
                    fails.append(f"resume.py:{n.lineno} imports {r} — a clock, an ambient source, Lane 1, or the runtime (P12 report must be a pure read)")
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            if name in ("now", "time", "sorted", "sort", "max", "min", "rank", "score"):
                fails.append(f"resume.py:{n.lineno} calls {name}() (purity / AC-15)")
            if isinstance(f, ast.Attribute) and f.attr == "__setattr__":
                fails.append(f"resume.py:{n.lineno} bypasses the write path (T3)")
    removers = [n for n in dir(rs) if any(w in n.lower() for w in ("delete", "remove", "truncate", "compact", "fork", "purge", "reset", "resolve", "update_state"))]
    if removers:
        fails.append(f"resume.py exposes a destructive/resolving operation: {removers}")
    c = _joined_case()
    with _Tmp() as path, CaseStore(path, clock=lambda: "t") as s:
        pend = suspend_for_gate(s, c)
        before = semantic_basis(pend.case)
        if before != semantic_basis(pend.case):
            fails.append("semantic_basis is not deterministic")
        want_keys = {"case_id", "seam_id", "basis", "established_by_act", "established_at", "revalidation_acts", "divergence_at_last_act", "gate_decisions"}
        if set(before) != want_keys:
            fails.append(f"semantic_basis keys {sorted(before)} != {sorted(want_keys)}")
        if before["basis"] != {"graph_version": "0.1.0", "ruling_schema_version": "0.1.0"} or before["revalidation_acts"] != 1 \
                or before["established_by_act"] != 0 or before["established_at"] != "t0" or before["divergence_at_last_act"] is not False or before["gate_decisions"]:
            fails.append(f"pre-resume report wrong: {before}")
        if "current" in before or any("current" in k for k in before):
            fails.append("the report claims currency from persisted state — only a fresh act can (O-5 / AC-9)")
        # operator surface: list-pending-gates carries the report (P12 'ask the case') — from persisted state
        rc, out = _cli_out(["list-pending-gates", "--store", str(path)])
        listing = json.loads(out or "[]")
        if rc != 0 or len(listing) != 1 or listing[0].get("semantic_basis") != before:
            fails.append("list-pending-gates does not show the semantic_basis report of the persisted case")
        with patch.object(sb, "semantic_mediation", _diverged):
            _expect(lambda: record_gate_decision(s, c.case_id, _claims()), BasisDivergedOnResume)
        rc, out = _cli_out(["list-pending-gates", "--store", str(path)])
        rep = json.loads(out)[0]["semantic_basis"]
        if rep["revalidation_acts"] != 2 or rep["divergence_at_last_act"] is not True or rep["basis"]["graph_version"] != "0.2.0" or rep["established_by_act"] != 1:
            fails.append(f"after a divergence refusal the listing does not say so: {rep}")
        with patch.object(sb, "semantic_mediation", _diverged):
            rec = record_gate_decision(s, c.case_id, _claims())
        case, _ = s.latest(c.case_id)
        rep = semantic_basis(case)
        if rep["revalidation_acts"] != 3 or rep["divergence_at_last_act"] is not False or rep["established_at"] != case.revalidation_log[-1].recorded_at:
            fails.append(f"post-grant report wrong: {rep}")
        if rep["gate_decisions"] != [{"index": 0, "decision": "grant", "bound_checkpoint_id": rec.bound_checkpoint_id, "superseded": False}]:
            fails.append(f"gate_decisions report wrong: {rep['gate_decisions']}")
        if rep["basis"] != asdict(case.sgsl_basis):
            fails.append("report basis differs from the case's derived sgsl_basis")
    return fails


# --------------------------------------------------------------------------
# Refusals that must leave the store UNCHANGED: Lane 1 failed; gate no longer eligible
# --------------------------------------------------------------------------


def check_lane1_failure_and_ineligible_gate_refuse_before_anything_is_persisted() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as path, CaseStore(path, clock=lambda: "t") as s:
        pend = suspend_for_gate(s, c)
        n_ref = len(fidelity_referents(c.case_id))
        with patch.object(sb, "semantic_mediation", _failed):
            r = _expect(lambda: record_gate_decision(s, c.case_id, _claims()), HumanGateError)
        if r:
            fails.append(f"failed envelope on resume: {r}")
        try:
            with patch.object(sb, "semantic_mediation", _failed):
                record_gate_decision(s, c.case_id, _claims())
        except BasisDivergedOnResume:
            fails.append("a failed envelope was reported as divergence")
        except HumanGateError:
            pass
        p = s.pending(c.case_id)
        if p is None or p.bound_checkpoint_id != pend.bound_checkpoint_id or len(p.case.revalidation_log) != 1 or p.case.human_gate_decisions:
            fails.append("a failed Lane 1 call on resume changed the store")
        if len(fidelity_referents(c.case_id)) != n_ref:
            fails.append("a failed envelope captured a fidelity referent")
        # gate no longer eligible after revalidation: refused by name, nothing persisted (not an e3 path)
        real_derive = el.derive_eligibility

        def blocked(case: CaseState):
            return tuple(
                e if e.capability_id != "gate_recorder" else type(e)("gate_recorder", "blocked", "human_decision_required")
                for e in real_derive(case)
            )

        with patch.object(el, "derive_eligibility", blocked), patch.object(sb, "semantic_mediation", _diverged):
            r = _expect(lambda: record_gate_decision(s, c.case_id, _claims()), GateNotEligible)
        if r:
            fails.append(f"ineligible gate after revalidation: {r}")
        try:
            with patch.object(el, "derive_eligibility", blocked), patch.object(sb, "semantic_mediation", _diverged):
                record_gate_decision(s, c.case_id, _claims())
        except GateNotEligible as e:
            if "human_decision_required" not in str(e) or "not an e3 path" not in str(e):
                fails.append(f"refusal does not name the predicate and the unbuilt path: {e}")
        except HumanGateError as e:
            fails.append(f"raised {type(e).__name__} instead of GateNotEligible")
        p = s.pending(c.case_id)
        if p is None or p.bound_checkpoint_id != pend.bound_checkpoint_id or len(p.case.revalidation_log) != 1:
            fails.append("an ineligible-gate refusal persisted a re-presented gate")
        # and the thread is not stranded: a real grant still records once
        rec = record_gate_decision(s, c.case_id, _claims())
        if len(s.latest(c.case_id)[0].human_gate_decisions) != 1 or rec.bound_checkpoint_id == pend.bound_checkpoint_id:
            fails.append("after refusals the valid grant did not record once, bound to a revalidation checkpoint")
    return fails


# --------------------------------------------------------------------------
# P12/O-3 shape — kill the process: suspend, resume (revalidating) and diverge across processes
# --------------------------------------------------------------------------


def _run(*args: str, store: pathlib.Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run([sys.executable, *args, "--store", str(store)], capture_output=True, text=True, cwd=str(HERE))


def check_cross_process_resume_revalidates_and_diverges_on_the_persisted_store() -> list[str]:
    fails: list[str] = []
    with _Tmp() as path:
        # --- unchanged graph: suspend in one process, grant in another, read in this one
        child = _run(str(HERE / "test_lane2_resume.py"), "--child", "suspend", "2026-09-03T23:10:00Z", store=path)
        if child.returncode != 0 or "CASE_ID:" not in child.stdout:
            return [f"child did not suspend: rc={child.returncode} err={child.stderr.strip()[-300:]}"]
        case_id = child.stdout.split("CASE_ID:")[1].split()[0]
        shown = child.stdout.split("BOUND:")[1].split()[0]
        ok = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--granted-by", "operator-1", "--route", "ADR", "--rationale", "x", store=path)
        if ok.returncode != 0:
            fails.append(f"grant-gate exit {ok.returncode}: {ok.stderr.strip()[-300:]}")
        else:
            rec = json.loads(ok.stdout)
            with CaseStore(path) as s:
                case, _ = s.latest(case_id)
                if len(case.revalidation_log) != 2 or case.revalidation_log[1].divergence_detected:
                    fails.append(f"cross-process resume did not persist one non-divergent revalidation act: {[e.divergence_detected for e in case.revalidation_log]}")
                if rec["bound_checkpoint_id"] == shown or len(s.case_at(case_id, rec["bound_checkpoint_id"]).revalidation_log) != 2:
                    fails.append("cross-process record is not bound to the revalidation checkpoint (P8)")
                if len(s.case_at(case_id, shown).revalidation_log) != 1:
                    fails.append("the shown checkpoint was rewritten")
                if not isinstance(route_authorization(s, case, 0), HumanGateGranted):
                    fails.append("cross-process grant does not authorize")
        # --- moved graph: suspend (proc 1) -> grant with a diverged Lane 1 (proc 2) -> read here -> real grants
        child = _run(str(HERE / "test_lane2_resume.py"), "--child", "suspend", "2026-09-03T23:11:00Z", store=path)
        case_id = child.stdout.split("CASE_ID:")[1].split()[0]
        shown = child.stdout.split("BOUND:")[1].split()[0]
        div = _run(str(HERE / "test_lane2_resume.py"), "--child", "grant-diverged", case_id, store=path)
        if div.returncode != 1:
            fails.append(f"diverged grant in a separate process exited {div.returncode}, expected 1 (refused): {div.stderr.strip()[-300:]}")
        if "re-presented" not in div.stderr and "re-presented" not in div.stdout:
            fails.append("refusal message does not tell the operator the gate was re-presented")
        ls = _run("-m", "lane2.cli", "list-pending-gates", store=path)
        mine = [p for p in json.loads(ls.stdout or "[]") if p["case_id"] == case_id]
        if len(mine) != 1:
            fails.append(f"listing shows {len(mine)} entries for the re-presented case")
        else:
            m = mine[0]
            if m["bound_checkpoint_id"] == shown or m["sgsl_basis"]["graph_version"] != "0.2.0" or m["human_gate_decisions"]:
                fails.append(f"listing does not show the re-presented gate on the moved basis: {m['bound_checkpoint_id'] == shown} {m['sgsl_basis']} {m['human_gate_decisions']}")
            sbr = m.get("semantic_basis") or {}
            if sbr.get("revalidation_acts") != 2 or sbr.get("divergence_at_last_act") is not True:
                fails.append(f"listing's semantic_basis does not report the divergence act: {sbr}")
        back = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--granted-by", "operator-1", "--route", "ADR", "--rationale", "x", store=path)
        if back.returncode != 1:
            fails.append(f"real Lane 1 (basis returned) should be refused as divergence, exited {back.returncode}")
        fin = _run("-m", "lane2.cli", "grant-gate", "--case-id", case_id, "--granted-by", "operator-1", "--route", "ADR", "--rationale", "x", store=path)
        if fin.returncode != 0:
            fails.append(f"grant after A->B->A exited {fin.returncode}: {fin.stderr.strip()[-300:]}")
        with CaseStore(path) as s:
            case, _ = s.latest(case_id)
            flags = [e.divergence_detected for e in case.revalidation_log]
            if flags != [False, True, True, False] or len(case.human_gate_decisions) != 1:
                fails.append(f"persisted A->B->A->grant history wrong: flags={flags} decisions={len(case.human_gate_decisions)}")
            if s.case_at(case_id, shown).sgsl_basis.graph_version != "0.1.0":
                fails.append("shown checkpoint no longer readable with its original basis")
            if s.pending(case_id) is not None:
                fails.append("gate still pending after the final grant")
    return fails


# --------------------------------------------------------------------------
# child modes — genuinely separate processes
# --------------------------------------------------------------------------


def _child(argv: list[str]) -> int:
    mode = argv[0]
    store = pathlib.Path(argv[argv.index("--store") + 1])
    if mode == "suspend":
        c = _joined_case(argv[1])
        with CaseStore(store) as s:
            pend = suspend_for_gate(s, c)
        print(f"CASE_ID:{pend.case_id} BOUND:{pend.bound_checkpoint_id}")
        return 0
    if mode == "grant-diverged":
        case_id = argv[1]
        with patch.object(sb, "semantic_mediation", _diverged):
            return cli.main(["grant-gate", "--case-id", case_id, "--granted-by", "operator-1", "--route", "ADR",
                             "--rationale", "decided on the shown basis", "--store", str(store)])
    return 3


CHECKS = [
    ("AC-8/P8/P12  a grant re-runs through WS2's boundary, persists the act, binds to the revalidation checkpoint", check_resume_reruns_through_the_boundary_before_the_record_and_binds_to_it),
    ("ADR-067-D §4.5  ORDER: re-run -> compare -> invalidate -> THEN eligibility; all before delivery (AST + spy)", check_order_is_binding_rerun_compare_invalidate_then_eligibility_before_delivery),
    ("P5/§C.3  divergence on resume: refused before delivery, persisted, gate re-presented on the moved basis; A->B->A", check_divergence_refuses_before_delivery_and_re_presents_the_gate_on_the_moved_basis),
    ("AC-7/AC-9  a stale grant stops authorizing; superseded history stays readable; honest limit stated", check_stale_grant_stops_authorizing_and_the_persisted_history_stays_readable),
    ("P12  semantic_basis: pure, from persisted state, shown by list-pending-gates, never claims currency", check_semantic_basis_report_is_pure_and_read_from_persisted_state),
    ("FINDING 2  Lane 1 failure / ineligible gate refuse before anything is persisted; thread not stranded", check_lane1_failure_and_ineligible_gate_refuse_before_anything_is_persisted),
    ("P12/O-3  kill the process: resume revalidates on the persisted store; divergence across processes", check_cross_process_resume_revalidates_and_diverges_on_the_persisted_store),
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
