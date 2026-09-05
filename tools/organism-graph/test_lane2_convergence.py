"""WS8 proof — convergence predicate, e3 obligations, ExecutionIntent, and the
replaceable build adapter.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-10 / AC-11 / AC-17 /
oracle P9 / P11a-ii / SEC C7 / ADR-067-C §3.1–§3.4 / PRD-096 Appendix A items
7, 8, 14. NOT the discharge: P9's external check (read the signature and the
import surface from outside the build; substitute the adapter there) and
AC-17's enumeration are WS12's. "The existing pipeline consumed" the handoff
document is likewise WS12's to perform; here a stand-in writes the result.

DESIGN (testing-python-libraries, runner rejected; designing-python-apis for
the seam). Every store-backed check runs on a FILE-BACKED store in a
temporary directory with the REAL `e3` case (Lane 1 called for real). A moved
basis is produced the way the boundary/WS6/WS7 tests do it: patch the
module-level Lane 1 call site with a diverged envelope. The cross-process
check uses this module's `--child` mode.
"""
from __future__ import annotations

import ast
import contextlib
import inspect
import io
import json
import pathlib
import subprocess
import sys
import tempfile
from dataclasses import asdict
from typing import Any, Callable, get_type_hints
from unittest.mock import patch

from sgsl.contract import SemanticMediationResult

from lane2 import build_adapter as ba, convergence as cv, human_gate as hg
from lane2 import semantic_boundary as sb
from lane2.build_adapter import (
    BuildAdapterError,
    FileHandoffAdapter,
    hand_off,
    record_execution_result,
)
from lane2.contract import (
    CaseState,
    Convergence,
    ConvergencePredicate,
    ExecutionIntent,
    ExecutionResult,
    HumanGateGranted,
    ImmutableProjection,
    Obligation,
)
from lane2.convergence import (
    E3_OBLIGATION_IDS,
    E3_OBLIGATIONS,
    ConvergenceError,
    NotConverged,
    converge,
    emit_execution_intent,
    evaluate_convergence,
    intent_ref,
)
from lane2.eligibility import E3_CAPABILITY_SET, write_eligibility
from lane2.human_gate import (
    CaseStore,
    HumanGateError,
    StaleGateDecision,
    record_gate_decision,
    suspend_for_gate,
)
from lane2.join import fan_out_and_join
from lane2.semantic_boundary import mediate, reset_fidelity_referents
from lane2.write_authority import (
    CASE_OPENER,
    SEMANTIC_BOUNDARY,
    HumanGateClaims,
    UnauthorizedWriteError,
    derive,
    open_case,
    project,
)

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"
CONVERGENCE_PY = LANE2 / "convergence.py"
BUILD_ADAPTER_PY = LANE2 / "build_adapter.py"
HUMAN_GATE_PY = LANE2 / "human_gate.py"
OPENED_AT = "2026-09-04T10:00:00Z"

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


def _granted(store: CaseStore, c: CaseState) -> tuple[CaseState, Any]:
    """Suspend the real e3 case and grant it; return the persisted case and the record."""
    suspend_for_gate(store, c)
    rec = record_gate_decision(store, c.case_id, _claims())
    case, _ = store.latest(c.case_id)
    return case, rec


def _verdict(case: CaseState, cap: str) -> tuple[str, str | None]:
    e = next(x for x in case.eligibility if x.capability_id == cap)
    return e.status, e.unsatisfied_predicate


def _statuses(case: CaseState) -> dict[str, str]:
    return {o.obligation_id: o.status for o in case.obligations}


def _result(ref: str, status: str = "success") -> dict[str, Any]:
    return {"intent_ref": ref, "status": status, "artifacts": ["docs/80-adrs/ADR-0xx.md"], "evidence": ["supabase/migrations/x.sql:1-9"]}


class _Tmp:
    def __enter__(self) -> pathlib.Path:
        self._d = tempfile.TemporaryDirectory()
        return pathlib.Path(self._d.name)

    def __exit__(self, *exc: object) -> None:
        self._d.cleanup()


def _calls(node: ast.AST) -> list[tuple[int, str]]:
    out = []
    for n in ast.walk(node):
        if isinstance(n, ast.Call):
            f = n.func
            name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
            out.append((n.lineno, name))
    return out


def _fn(tree: ast.Module, name: str) -> ast.FunctionDef | None:
    return next((n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name), None)


def _names(tree: ast.AST) -> set[str]:
    out: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name):
            out.add(n.id)
        elif isinstance(n, ast.Attribute):
            out.add(n.attr)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):
            out.add(n.value)
    return out


def _import_roots(tree: ast.Module) -> set[str]:
    roots: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            roots.add((n.module or "").split(".")[0])
    return roots


class _MemoryAdapter:
    """A stand-in adapter that subclasses NOTHING: the replaceability probe."""

    def __init__(self) -> None:
        self.intents: dict[str, ExecutionIntent] = {}
        self.results: dict[str, ExecutionResult] = {}

    def hand_off(self, intent: ExecutionIntent, intent_ref: str) -> None:
        if intent_ref in self.intents:
            raise BuildAdapterError("already handed off")
        self.intents[intent_ref] = intent

    def collect(self, intent_ref: str) -> ExecutionResult | None:
        return self.results.get(intent_ref)


# --------------------------------------------------------------------------
# AC-10 / P9 / SEC C7 — the signature, and no back door through case state
# --------------------------------------------------------------------------


def check_ac10_signature_cannot_accept_execution_result_and_module_never_reads_it() -> list[str]:
    fails: list[str] = []
    sig = inspect.signature(converge)
    params = list(sig.parameters)
    proto = list(inspect.signature(ConvergencePredicate.__call__).parameters)[1:]
    if params != proto:
        fails.append(f"converge{params} does not implement ConvergencePredicate{proto}")
    hints = get_type_hints(converge, globalns=vars(cv))
    if any(h is ExecutionResult for h in hints.values()) or "ExecutionResult" in str(hints):
        fails.append(f"ExecutionResult appears in converge's signature: {hints}")
    if hints.get("return") is not Convergence:
        fails.append(f"converge returns {hints.get('return')!r}, expected Convergence")
    # the back door: nothing in convergence.py names what execution returned
    tree = ast.parse(CONVERGENCE_PY.read_text(encoding="utf-8"))
    body_names = _names(ast.Module(body=[n for n in tree.body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Constant))], type_ignores=[]))
    for bad in ("execution_result", "post_build_proof", "ExecutionResult"):
        if bad in body_names:
            fails.append(f"convergence.py names {bad!r} — the T7 collapse by the back door (ADR-067-C §3.4)")
    # import surface: lane2 + stdlib only; no runtime, no Lane 1, no adapter, no filesystem
    roots = _import_roots(tree) - set(sys.stdlib_module_names)
    if roots != {"lane2"}:
        fails.append(f"convergence.py imports {sorted(roots)}, expected only lane2 (plus stdlib)")
    for n in ast.walk(tree):
        if isinstance(n, ast.ImportFrom) and (n.module or "") == "lane2.build_adapter":
            fails.append("convergence.py imports lane2.build_adapter — coordination coupled to the build mechanism (AC-11)")
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
            if any(m.split(".")[0] in ("langgraph", "sgsl", "pathlib", "json", "os", "subprocess", "getpass") for m in mods):
                fails.append(f"convergence.py:{n.lineno} imports {mods} — no runtime, Lane 1, filesystem or ambient principal here")
    # the failed convergence is NAMED: a bare failure cannot be built here
    r = converge(_joined_case(), tuple(Obligation(i, "unsatisfied") for i in E3_OBLIGATION_IDS))
    if r.converged or r.unsatisfied_obligations != E3_OBLIGATION_IDS:
        fails.append(f"failed convergence must name every unsatisfied obligation in declared order: {r}")
    r2 = _expect(lambda: converge(_joined_case(), (Obligation("something_else", "satisfied"),)), ConvergenceError)
    if r2:
        fails.append(f"converge over a foreign obligation vector: {r2}")
    # the case-state limb: an all-satisfied vector on a case with NO basis is refused, never converged
    bare = open_case(opened_at="2026-09-04T10:00:05Z", opener=CASE_OPENER)
    r3 = _expect(lambda: converge(bare, tuple(Obligation(i, "satisfied") for i in E3_OBLIGATION_IDS)), ConvergenceError)
    if r3:
        fails.append(f"converge on a basis-less case with a satisfied vector: {r3}")
    return fails


# --------------------------------------------------------------------------
# E8 on the real e3 case: names obligations before the gate, converges after, emits, persists
# --------------------------------------------------------------------------


def check_e8_real_e3_names_obligations_before_grant_and_converges_after() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    if not c.contradiction_marks:
        return ["the real e3 join produced no contradiction mark — this check's premise (Appendix A item 7) is gone; re-read the case"]
    conv = evaluate_convergence(c)
    if conv.converged or conv.unsatisfied_obligations != E3_OBLIGATION_IDS:
        fails.append(f"before the gate e3 must fail naming BOTH obligations in order: {conv}")
    if _statuses(c) != {i: "unsatisfied" for i in E3_OBLIGATION_IDS}:
        fails.append(f"obligations before the gate: {_statuses(c)}")
    if c.convergence != conv:
        fails.append("convergence was not written to the case through derive()")
    with _Tmp() as d:
        with CaseStore(d / "cases.sqlite", clock=lambda: "t-gate") as s:
            suspend_for_gate(s, c)
            r = _expect(lambda: emit_execution_intent(s, c), NotConverged)
            if r:
                fails.append(f"emit on a suspended, ungranted case: {r}")
            if s.pending(c.case_id) is None or c.execution_intent is not None:
                fails.append("a refused emission touched the gate or wrote an intent")
            rec = record_gate_decision(s, c.case_id, _claims())
            case, cp_grant = s.latest(c.case_id)
            conv = evaluate_convergence(case)
            if not conv.converged or conv.unsatisfied_obligations != ():
                fails.append(f"after a current grant e3 must converge: {conv}")
            if _statuses(case) != {i: "satisfied" for i in E3_OBLIGATION_IDS}:
                fails.append(f"obligations after the grant: {_statuses(case)}")
            if not case.contradiction_marks:
                fails.append("the contradiction mark was resolved away — Lane 2 never resolves (Appendix C)")
            intent, ref = emit_execution_intent(s, case)
            # the intent, field by field (§C.3)
            if intent.case_id != case.case_id:
                fails.append("intent.case_id")
            if intent.basis_ref != f"{case.case_id}@{rec.bound_checkpoint_id}#sgsl_projection":
                fails.append(f"basis_ref must denote the projection inside the bound checkpoint (§C.4): {intent.basis_ref}")
            if intent.route_authorization != HumanGateGranted("ADR", f"{case.case_id}#human_gate_decisions[0]"):
                fails.append(f"route_authorization must be the human's grant via route_authorization(): {intent.route_authorization}")
            if intent.scope != "e3":
                fails.append(f"scope is the governed seam: {intent.scope!r}")
            if intent.obligations_at_convergence != case.obligations or any(o.status != "satisfied" for o in intent.obligations_at_convergence):
                fails.append("obligations_at_convergence must be the satisfied vector the predicate fired on")
            if case.execution_intent != intent or case.case_status != "executing":
                fails.append(f"intent not derived onto the case / status {case.case_status!r}")
            if _verdict(case, "build_adapter") != ("eligible", None):
                fails.append(f"build_adapter must be eligible after emission: {_verdict(case, 'build_adapter')}")
            # persisted at a NEW checkpoint; the grant checkpoint is untouched; the ref cites the new one
            latest, cp_new = s.latest(case.case_id)
            if cp_new == cp_grant or ref != intent_ref(case.case_id, cp_new):
                fails.append(f"emission must persist at a new checkpoint the ref cites: {cp_new == cp_grant} {ref}")
            if latest.execution_intent != intent or latest.case_status != "executing":
                fails.append("persisted case does not carry the intent")
            if s.case_at(case.case_id, cp_grant).execution_intent is not None:
                fails.append("the grant checkpoint was rewritten with the intent (§2.6)")
            if s.pending(case.case_id) is not None:
                fails.append("persisting progression re-presented the gate")
            # once: a second emission is refused and nothing moves
            r = _expect(lambda: emit_execution_intent(s, case), ConvergenceError)
            if r or s.latest(case.case_id)[1] != cp_new:
                fails.append(f"second emission: {r or 'wrote a checkpoint'}")
        with CaseStore(d / "cases.sqlite") as s2:
            lc, _ = s2.latest(c.case_id)
            if lc.execution_intent != intent or lc.convergence is None or not lc.convergence.converged:
                fails.append("a fresh store does not read the persisted convergence + intent (P12 shape)")
    return fails


# --------------------------------------------------------------------------
# Appendix A item 7 — the dependency map: a contradiction blocks until adjudicated by the human gate
# --------------------------------------------------------------------------


def check_item7_dependency_map_contradiction_blocks_until_adjudicated() -> list[str]:
    fails: list[str] = []
    for o in E3_OBLIGATIONS:
        unknown = [f for f in o.depends_on if f not in {x.name for x in __import__("dataclasses").fields(CaseState)}]
        if unknown:
            fails.append(f"{o.obligation_id} depends on unknown case fields {unknown}")
    dep = {o.obligation_id: o.depends_on for o in E3_OBLIGATIONS}
    if "contradiction_marks" not in dep.get("contradictions_adjudicated", ()):
        fails.append(f"the dependency map does not bind contradiction_marks to an obligation: {dep}")
    c = _joined_case()
    evaluate_convergence(c)
    if _statuses(c)["contradictions_adjudicated"] != "unsatisfied":
        fails.append("a mark with no grant must leave contradictions_adjudicated unsatisfied (blocking)")
    # same case, marks derived away (test-only): the obligation is satisfied without any grant — so it IS the marks that block
    derive(c, "contradiction_marks", lambda _c: ())
    evaluate_convergence(c)
    if _statuses(c)["contradictions_adjudicated"] != "satisfied":
        fails.append("with no marks contradictions_adjudicated must be satisfied (vacuously)")
    if _statuses(c)["human_route_authorized"] != "unsatisfied" or c.convergence.converged:
        fails.append("no grant must still block convergence by name")
    # marks back, grant on: adjudicated — and the mark is STILL THERE
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        case, _ = _granted(s, c)
        evaluate_convergence(case)
        if _statuses(case)["contradictions_adjudicated"] != "satisfied" or not case.contradiction_marks:
            fails.append("a current grant adjudicates; the mark remains readable and unresolved")
        # a DENIAL adjudicates nothing: it authorizes no route
        c2 = _joined_case("2026-09-04T10:00:01Z")
        suspend_for_gate(s, c2)
        record_gate_decision(s, c2.case_id, _claims("deny"))
        case2, _ = s.latest(c2.case_id)
        conv = evaluate_convergence(case2)
        if conv.converged or set(conv.unsatisfied_obligations) != set(E3_OBLIGATION_IDS):
            fails.append(f"a denial must leave both obligations unsatisfied: {conv}")
    # both obligations are EXERCISED by e3: each flipped across the gate above (P11a-ii)
    return fails


# --------------------------------------------------------------------------
# §C.3 — a stale grant does not converge; the store limb refuses at emit with nothing written
# --------------------------------------------------------------------------


def check_stale_grant_blocks_convergence_and_emit_refuses_before_any_write() -> list[str]:
    fails: list[str] = []
    # limb 1 (marks): the basis moves through the boundary -> the grant is superseded -> named
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        case, _ = _granted(s, c)
        with patch.object(sb, "semantic_mediation", _diverged):
            mediate(case, recorded_at="t1")
        conv = evaluate_convergence(case)
        if conv.converged or "human_route_authorized" not in conv.unsatisfied_obligations:
            fails.append(f"a superseded grant must un-converge the case by name: {conv}")
        if _statuses(case)["contradictions_adjudicated"] != "unsatisfied":
            fails.append("with the only grant superseded, the contradiction is no longer adjudicated")
        r = _expect(lambda: emit_execution_intent(s, case), NotConverged)
        if r:
            fails.append(f"emit on a superseded grant: {r}")
        if len(case.human_gate_decisions) != 1:
            fails.append("the superseded decision was removed — it must remain readable (§2.6)")
    # limb 2 (store): projection replaced WHOLESALE without the boundary (no marks) -> obligations pass,
    # convergence fires in memory, and route_authorization refuses at emit with NOTHING written or persisted
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        case, _ = _granted(s, c)
        _, cp_before = s.latest(case.case_id)
        project(case, SEMANTIC_BOUNDARY, ImmutableProjection(_diverged(sb.E3_SUBJECT, seam_id="e3")))
        r = _expect(lambda: emit_execution_intent(s, case), StaleGateDecision)
        if r:
            fails.append(f"store limb at emit: {r}")
        if case.execution_intent is not None or case.case_status == "executing":
            fails.append("a refused emission derived the intent or moved the status")
        if s.latest(case.case_id)[1] != cp_before:
            fails.append("a refused emission persisted a checkpoint")
        if not (case.convergence and case.convergence.converged):
            fails.append("convergence itself is a pure in-memory derivation and should have fired before the store limb refused")
    # two LIVE grants (grant, re-suspend, grant again): obligations hold, but emission refuses by COUNT — Lane 2
    # never orders between two human authorizations (P11a-ii: surfaced, not built)
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        case, _ = _granted(s, c)
        suspend_for_gate(s, case)
        record_gate_decision(s, case.case_id, _claims(route="investigation"))
        case, cp_before = s.latest(case.case_id)
        conv = evaluate_convergence(case)
        if not conv.converged:
            fails.append(f"two live grants still satisfy the obligations: {conv}")
        r = _expect(lambda: emit_execution_intent(s, case), ConvergenceError)
        if r or case.execution_intent is not None or s.latest(case.case_id)[1] != cp_before:
            fails.append(f"two live grants must refuse emission with nothing written: {r}")
    return fails


# --------------------------------------------------------------------------
# FINDING 4 — persist_progression: appends at END, refuses on a suspended thread, one update_state site
# --------------------------------------------------------------------------


def check_finding4_persist_progression_appends_at_end_and_refuses_while_gate_pending() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        r = _expect(lambda: s.persist_progression(c), HumanGateError)
        if r:
            fails.append(f"no thread: {r}")
        pend = suspend_for_gate(s, c)
        r = _expect(lambda: s.persist_progression(c), HumanGateError)
        if r:
            fails.append(f"suspended thread: {r}")
        if s.pending(c.case_id) is None or s.pending(c.case_id).bound_checkpoint_id != pend.bound_checkpoint_id:
            fails.append("the refusal on a suspended thread DROPPED the pending interrupt (FINDING 3)")
        record_gate_decision(s, c.case_id, _claims())
        case, cp0 = s.latest(c.case_id)
        n0 = len(list(s._saver.list(s._cfg(c.case_id))))
        derive(case, "case_status", lambda _c: "converged")
        cp1 = s.persist_progression(case)
        n1 = len(list(s._saver.list(s._cfg(c.case_id))))
        st = s._app.get_state(s._cfg(c.case_id))
        if cp1 == cp0 or n1 != n0 + 1 or st.next != () or st.interrupts:
            fails.append(f"persist at END must append exactly one checkpoint with no next/interrupt: {cp1 == cp0} {n1 - n0} {st.next} {len(st.interrupts)}")
        if s.latest(c.case_id)[0].case_status != "converged" or s.case_at(c.case_id, cp0).case_status == "converged":
            fails.append("progression not persisted, or the prior checkpoint was rewritten")
        if s.pending(c.case_id) is not None:
            fails.append("persisting progression presented a gate")
    tree = ast.parse(HUMAN_GATE_PY.read_text(encoding="utf-8"))
    sites = [ln for ln, n in _calls(tree) if n in ("update_state", "aupdate_state")]
    pp = _fn(tree, "persist_progression")
    if pp is None or len(sites) != 1 or not any(n == "update_state" for _, n in _calls(pp)):
        fails.append(f"exactly ONE update_state site, in persist_progression: {sites}")
    for fname in ("gate", "_suspend", "suspend_for_gate", "record_gate_decision"):
        f = _fn(tree, fname)
        if f is not None and any(n in ("update_state", "aupdate_state") for _, n in _calls(f)):
            fails.append(f"{fname} uses update_state (FINDING 3)")
    if pp is not None and not any(n == "pending" for _, n in _calls(pp)):
        fails.append("persist_progression does not read pending() — the FINDING 3 refusal is missing")
    invokes = [ln for ln, n in _calls(tree) if n == "invoke"]
    nodes = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "add_node"]
    if len(invokes) != 2 or len(nodes) != 1:
        fails.append(f"the gate graph changed: {len(invokes)} invokes, {len(nodes)} nodes (WS6/WS7 invariants)")
    return fails


# --------------------------------------------------------------------------
# AC-11 / P9 — replaceable adapter: same coordination, two adapters; the return path
# --------------------------------------------------------------------------


def check_ac11_adapter_is_replaceable_and_the_return_path_records_the_result() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        # (a) the e3 adapter: one intent document out, one result document back
        fa = FileHandoffAdapter(d / "handoff")
        c = _joined_case()
        with CaseStore(d / "a.sqlite", clock=lambda: "t") as s:
            case, _ = _granted(s, c)
            try:  # blocked{converged}: refused BY NAME (AC-4) — not merely because no intent exists yet
                hand_off(fa, case, "x")
                fails.append("hand_off before convergence did not refuse")
            except BuildAdapterError as e:
                if "converged" not in str(e) or "blocked" not in str(e):
                    fails.append(f"hand_off before convergence must name the unsatisfied predicate: {e}")
            intent, ref = emit_execution_intent(s, case)
            if fa.collect(ref) is not None:
                fails.append("collect before any report must be None, explicitly")
            hand_off(fa, case, ref)
            docs = sorted(p.name for p in (d / "handoff").iterdir())
            if len(docs) != 1 or not docs[0].endswith(".intent.json"):
                fails.append(f"hand-off must write exactly one intent document: {docs}")
            doc = json.loads((d / "handoff" / docs[0]).read_text(encoding="utf-8"))
            if doc.pop("intent_ref") != ref or doc != json.loads(json.dumps(asdict(intent))):
                fails.append("the intent document is not the full typed intent, round-trippable")
            r = _expect(lambda: hand_off(fa, case, ref), BuildAdapterError)
            if r:
                fails.append(f"second hand-off of the same intent: {r}")
            # the "pipeline" reports
            (d / "handoff" / docs[0].replace(".intent.", ".result.")).write_text(json.dumps(_result(ref)), encoding="utf-8")
            res = fa.collect(ref)
            if res != ExecutionResult(ref, "success", ("docs/80-adrs/ADR-0xx.md",), ("supabase/migrations/x.sql:1-9",)):
                fails.append(f"collected result: {res}")
            _, cp_before = s.latest(case.case_id)
            cp = record_execution_result(s, case, res)
            if case.execution_result != res or case.case_status != "awaiting_post_build_proof":
                fails.append(f"result not produced / status {case.case_status!r}")
            if _verdict(case, "post_build_proof") != ("eligible", None):
                fails.append(f"post_build_proof must be eligible once a result stands: {_verdict(case, 'post_build_proof')}")
            if cp == cp_before or s.latest(case.case_id)[0].execution_result != res:
                fails.append("result not persisted at a new checkpoint")
            r = _expect(lambda: record_execution_result(s, case, res), BuildAdapterError)
            if r:
                fails.append(f"second result: {r}")
        # (b) a different adapter, the SAME coordination sequence, no coordination change
        ma = _MemoryAdapter()
        c2 = _joined_case("2026-09-04T10:00:02Z")
        with CaseStore(d / "b.sqlite", clock=lambda: "t") as s:
            case2, _ = _granted(s, c2)
            intent2, ref2 = emit_execution_intent(s, case2)
            hand_off(ma, case2, ref2)
            if ma.intents != {ref2: intent2}:
                fails.append("the stand-in adapter did not receive the same typed intent")
            ma.results[ref2] = ExecutionResult(ref2, "failure", (), ("no artifact produced",))
            cp2 = record_execution_result(s, case2, ma.collect(ref2))
            if case2.execution_result.status != "failure" or case2.case_status != "awaiting_post_build_proof":
                fails.append("a FAILED result is recorded verbatim and still awaits post-build proof — status is not read here")
            if s.latest(case2.case_id)[1] != cp2:
                fails.append("stand-in adapter path not persisted")
        if isinstance(ma, FileHandoffAdapter) or FileHandoffAdapter in type(ma).__mro__:
            fails.append("the stand-in must subclass nothing: replaceability is duck-typed")
        # (c) the coordination calls in (a) and (b) are the SAME four names in the same order — a reader can diff them;
        # what differed is only the adapter object. That is the AC-11 test.
    return fails


def check_return_path_refuses_a_result_that_does_not_answer_the_current_intent() -> list[str]:
    fails: list[str] = []
    c = _joined_case()
    with _Tmp() as d, CaseStore(d / "cases.sqlite", clock=lambda: "t") as s:
        case, _ = _granted(s, c)
        _, cp_grant = s.latest(case.case_id)
        r = _expect(lambda: record_execution_result(s, case, ExecutionResult(intent_ref(case.case_id, cp_grant), "success")), BuildAdapterError)
        if r:
            fails.append(f"result before any intent: {r}")
        intent, ref = emit_execution_intent(s, case)
        _, cp_intent = s.latest(case.case_id)
        bad = [
            ("other case", ExecutionResult(intent_ref("case-e3-other", cp_intent), "success")),
            ("checkpoint without the intent", ExecutionResult(intent_ref(case.case_id, cp_grant), "success")),
            ("not an intent ref", ExecutionResult(f"{case.case_id}@{cp_intent}#sgsl_projection", "success")),
            ("unknown checkpoint", ExecutionResult(intent_ref(case.case_id, "no-such-checkpoint"), "success")),
        ]
        for label, res in bad:
            r = _expect(lambda res=res: record_execution_result(s, case, res), (BuildAdapterError, HumanGateError))
            if r:
                fails.append(f"{label}: {r}")
        if case.execution_result is not None or s.latest(case.case_id)[1] != cp_intent:
            fails.append("a refused result was written or persisted")
        # a checkpoint that HOLDS an intent, but not the case's CURRENT one (test-only re-derivation of a derived field)
        other = ExecutionIntent(intent.case_id, intent.basis_ref, intent.route_authorization, "e3-other", intent.obligations_at_convergence)
        derive(case, "execution_intent", lambda _c: other)
        cp_other = s.persist_progression(case)
        r = _expect(lambda: record_execution_result(s, case, ExecutionResult(intent_ref(case.case_id, cp_intent), "success")), BuildAdapterError)
        if r or case.execution_result is not None:
            fails.append(f"a result answering a SUPERSEDED intent must be refused: {r}")
        derive(case, "execution_intent", lambda _c: intent)  # restore for the remaining assertions
        ref = intent_ref(case.case_id, s.persist_progression(case))
        # a malformed report is an error, never None and never a fabricated result
        fa = FileHandoffAdapter(d / "handoff")
        hand_off(fa, case, ref)
        p = next(iter((d / "handoff").iterdir()))
        rp = p.with_name(p.name.replace(".intent.", ".result."))
        for label, body in (("missing keys", {"intent_ref": ref, "status": "success"}), ("foreign ref", {**_result(ref), "intent_ref": "x"}), ("bad status", {**_result(ref), "status": "done"})):
            rp.write_text(json.dumps(body), encoding="utf-8")
            r = _expect(lambda: fa.collect(ref), BuildAdapterError)
            if r:
                fails.append(f"malformed result ({label}): {r}")
        # the writer of execution_result is the adapter and no one else (Appendix C)
        r = _expect(lambda: derive(case, "execution_result", lambda _c: ExecutionResult(ref, "success")), UnauthorizedWriteError)
        if r:
            fails.append(f"execution_result via derive(): {r}")
    return fails


# --------------------------------------------------------------------------
# P11a-ii / AC-15 / O-1 — smallness, purity, import surface of both modules
# --------------------------------------------------------------------------


def check_smallness_purity_and_import_surface() -> list[str]:
    fails: list[str] = []
    for path, allowed_classes in (
        (CONVERGENCE_PY, {"ConvergenceError", "NotConverged", "ObligationRule"}),
        (BUILD_ADAPTER_PY, {"BuildAdapterError", "BuildAdapter", "FileHandoffAdapter"}),
    ):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        classes = {n.name for n in tree.body if isinstance(n, ast.ClassDef)}
        if classes != allowed_classes:
            fails.append(f"{path.name} defines {sorted(classes)}, expected exactly {sorted(allowed_classes)} (P11a-ii)")
        for ln, n in _calls(tree):
            if n in ("sorted", "sort", "max", "min", "rank", "score"):
                fails.append(f"{path.name}:{ln} calls {n}() (AC-15)")
            if n in ("update_state", "invoke", "get_state", "get_state_history", "compile", "interrupt"):
                fails.append(f"{path.name}:{ln} touches the runtime directly ({n}) — mechanics live in the store")
        if "object.__setattr__" in path.read_text(encoding="utf-8"):
            fails.append(f"{path.name} bypasses the write path (T3)")
        roots = _import_roots(tree) - set(sys.stdlib_module_names)
        if roots != {"lane2"}:
            fails.append(f"{path.name} imports {sorted(roots)} — lane2 + stdlib only")
        for n in ast.walk(tree):
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
                if any(m.split(".")[0] in ("os", "getpass", "pwd", "socket", "subprocess", "langgraph", "sgsl") for m in mods):
                    fails.append(f"{path.name}:{n.lineno} imports {mods}")
        names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
        if any("register" in x or "resolve" in x or "rank" in x for x in names):
            fails.append(f"{path.name} defines a registry/resolution/ranking function: {sorted(names)}")
    # the obligation set is a literal, its ids are unique, and each rule is deterministic (derive's probe)
    if len(set(E3_OBLIGATION_IDS)) != len(E3_OBLIGATION_IDS):
        fails.append("duplicate obligation id")
    c = _joined_case()
    for o in E3_OBLIGATIONS:
        if o.rule(c) != o.rule(c):
            fails.append(f"{o.obligation_id} is not deterministic")
    # the build_adapter capability gate is the one WS4 declared; nothing here re-declared a capability set
    gate = next(g for g in E3_CAPABILITY_SET if g.capability_id == "build_adapter")
    if gate.requires != ("converged", "execution_intent_current"):
        fails.append(f"build_adapter gate changed: {gate.requires}")
    if hasattr(cv, "E3_CAPABILITY_SET") or hasattr(ba, "E3_CAPABILITY_SET"):
        fails.append("a second capability set")
    # DEC-097-10 stays: granted_by never sourced here
    for path in (CONVERGENCE_PY, BUILD_ADAPTER_PY):
        src = path.read_text(encoding="utf-8")
        for bad in ("getlogin", "getuser", "USER", "git config"):
            if bad in src:
                fails.append(f"{path.name} names an ambient principal ({bad})")
    return fails


# --------------------------------------------------------------------------
# P12 shape — a child process converges, emits and hands off; the parent reads the store and the document
# --------------------------------------------------------------------------


def _child(argv: list[str]) -> int:
    store, handoff = pathlib.Path(argv[0]), pathlib.Path(argv[1])
    c = _joined_case("2026-09-04T10:00:09Z")
    with CaseStore(store, clock=lambda: "t-child") as s:
        case, _ = _granted(s, c)
        _, ref = emit_execution_intent(s, case)
        hand_off(FileHandoffAdapter(handoff), case, ref)
        print(json.dumps({"case_id": case.case_id, "ref": ref}))
    return 0


def check_cross_process_emit_then_reread_store_and_handoff_document() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        store, handoff = d / "cases.sqlite", d / "handoff"
        child = subprocess.run([sys.executable, str(HERE / "test_lane2_convergence.py"), "--child", str(store), str(handoff)], capture_output=True, text=True, cwd=str(HERE))
        if child.returncode != 0:
            return [f"child exit {child.returncode}: {child.stderr[-600:]}"]
        out = json.loads(child.stdout.strip().splitlines()[-1])
        with CaseStore(store) as s:
            case, cp = s.latest(out["case_id"])
            if case.execution_intent is None or case.case_status != "executing" or not case.convergence.converged:
                fails.append("parent does not read the child's persisted convergence + intent")
            if out["ref"] != intent_ref(case.case_id, cp):
                fails.append("the child's ref does not cite the latest checkpoint the parent reads")
            if s.pending(case.case_id) is not None:
                fails.append("a gate is pending after the child emitted")
            docs = list(handoff.iterdir())
            if len(docs) != 1:
                fails.append(f"handoff documents: {[p.name for p in docs]}")
            else:
                doc = json.loads(docs[0].read_text(encoding="utf-8"))
                if doc["intent_ref"] != out["ref"] or doc["route_authorization"] != asdict(case.execution_intent.route_authorization):
                    fails.append("the handoff document does not match the persisted intent")
            # the parent, in its own process, closes the loop through the return path
            res = ExecutionResult(out["ref"], "success", ("docs/80-adrs/ADR-0xx.md",), ())
            record_execution_result(s, case, res)
        with CaseStore(store) as s2:
            if s2.latest(out["case_id"])[0].execution_result != res:
                fails.append("result recorded in one process is not read in another")
    return fails


CHECKS = [
    ("AC-10/P9/C7  signature cannot accept ExecutionResult; module never reads it", check_ac10_signature_cannot_accept_execution_result_and_module_never_reads_it),
    ("E8/§C.3     real e3: names both obligations before the grant, converges after, emits + persists", check_e8_real_e3_names_obligations_before_grant_and_converges_after),
    ("item 7      dependency map: a contradiction blocks until the human gate adjudicates it", check_item7_dependency_map_contradiction_blocks_until_adjudicated),
    ("§C.3        stale grant blocks convergence; emit refuses on the store limb, nothing written", check_stale_grant_blocks_convergence_and_emit_refuses_before_any_write),
    ("FINDING 4   persist_progression appends at END, refuses while a gate is pending, one site", check_finding4_persist_progression_appends_at_end_and_refuses_while_gate_pending),
    ("AC-11/P9    adapter replaceable: two adapters, one coordination; return path records", check_ac11_adapter_is_replaceable_and_the_return_path_records_the_result),
    ("§3.3        a result must answer the current intent; malformed reports are errors", check_return_path_refuses_a_result_that_does_not_answer_the_current_intent),
    ("P11a-ii     smallness, purity, import surface", check_smallness_purity_and_import_surface),
    ("P12 shape   child converges/emits/hands off; parent re-reads store + document", check_cross_process_emit_then_reread_store_and_handoff_document),
]

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        sys.exit(_child(sys.argv[2:]))
    total: list[str] = []
    passed = 0
    for label, fn in CHECKS:
        try:
            f = fn()
        except Exception as e:  # noqa: BLE001 — a crashing check is a failing check
            f = [f"CRASH {type(e).__name__}: {e}"]
        passed += not f
        print(f"{'ok  ' if not f else 'FAIL'}  {label}")
        for x in f:
            print(f"      - {x}")
        total += f
    print(f"{'PASS' if not total else 'FAIL'}  test_lane2_convergence.py: {passed}/{len(CHECKS)} checks, {len(total)} failure(s)")
    sys.exit(1 if total else 0)
