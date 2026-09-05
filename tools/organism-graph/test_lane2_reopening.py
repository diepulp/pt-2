"""WS10 — selective non-destructive reopening: script-test gate (EXEC-097 Phase 10).

Canonical runner: `./.venv/bin/python test_lane2_reopening.py` -> EXIT CODE.
Arc convention (O-2): checks RETURN a failure list; `__main__` prints
per-check status and exits 1 on any failure. No pytest, no Hypothesis (O-1).

O-6: nothing here DISCHARGES oracle P2 or P10. P2's external check compares
the case's derivation record before and after — this file performs that
comparison by OBJECT IDENTITY on the real `e3` case (supporting evidence);
WS12 performs it against the PERSISTED case from outside the build. P10's
external check reads the superseded lawful path from the lineage — this file
reads it (supporting evidence); WS12 reads it from outside.

Run as `--child <store> <case_id> <mode>` this file performs a second-process
act on an existing store (P12 shape on the reactivated path).
"""
from __future__ import annotations

import ast
import pathlib
import subprocess
import sys
import tempfile
from typing import Any, Callable
from unittest.mock import patch

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))

from sgsl.contract import SemanticMediationResult  # noqa: E402
from lane2 import join as jn, reopening as ro, semantic_boundary as sb  # noqa: E402
from lane2.build_adapter import BuildAdapterError, FileHandoffAdapter, hand_off, record_execution_result  # noqa: E402
from lane2.contract import (  # noqa: E402
    CaseState,
    ExecutionResult,
    HumanGateDecision,
    InvalidationMark,
    current_grants,
    execution_intent_current,
    execution_result_address,
    execution_result_current,
    post_build_proof_current,
)
from lane2.convergence import ConvergenceError, emit_execution_intent  # noqa: E402
from lane2.eligibility import write_eligibility  # noqa: E402
from lane2.human_gate import (  # noqa: E402
    CaseStore,
    derive_case_status,
    pending_gate_payload,
    record_gate_decision,
    suspend_for_gate,
)
from lane2.join import fan_out_and_join  # noqa: E402
from lane2.post_build_proof import PostBuildProofError, prove  # noqa: E402
from lane2.reopening import Reopening, ReopeningError, affected_path, derive_supersession_marks, reopen  # noqa: E402
from lane2.semantic_boundary import mediate, reset_fidelity_referents  # noqa: E402
from lane2.write_authority import CASE_OPENER, GATE_RECORDER, HumanGateClaims, WriteRuleViolation, append, derive, open_case  # noqa: E402

LANE2 = HERE / "lane2"
REOPENING_PY = LANE2 / "reopening.py"
OPENED_AT = "2026-09-04T12:00:00Z"
REAL_ARTIFACT = "docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md"
WITHHELD = "docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md"

_REAL = sb.semantic_mediation  # bound once, before any patch


# --------------------------------------------------------------------------
# fixtures — the real e3 case, driven to a reopened position (as WS9 leaves it)
# --------------------------------------------------------------------------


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


def _claims(who: str = "operator-1", route: str = "ADR") -> HumanGateClaims:
    return HumanGateClaims(decision="grant", granted_by=who, rationale="judged on the shown basis", selected_route=route)


def _with_result(store: CaseStore, c: CaseState, status: str = "success") -> tuple[CaseState, ExecutionResult, str, str]:
    """suspend, grant, converge, emit, record. Returns (case, result, intent_ref, result_checkpoint)."""
    suspend_for_gate(store, c)
    record_gate_decision(store, c.case_id, _claims())
    case, _ = store.latest(c.case_id)
    _, ref = emit_execution_intent(store, case)
    res = ExecutionResult(ref, status, (REAL_ARTIFACT,), ())
    ckpt = record_execution_result(store, case, res)
    return case, res, ref, ckpt


def _diverged(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    r.derivation_provenance.graph_version = "0.2.0"
    r.authority_state.authority_status = "settled"
    return r


def _dropped_site(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    facts = r.authority_state.authority_site_facts
    facts["observed_competing_sites"] = [s for s in facts["observed_competing_sites"] if s["site"] != "mint_points_rpc"]
    r.findings = [f for f in r.findings if f.focus_ref != "mint_points_rpc"]
    return r


def _reopened(store: CaseStore, fresh: Callable[..., SemanticMediationResult] = _diverged, status: str = "success", opened_at: str = OPENED_AT) -> tuple[CaseState, dict[str, Any]]:
    """The real e3 case as WS9 leaves it: a result stands, the basis moved at proof time, the case is reopened."""
    c = _joined_case(opened_at)
    case, res, ref, ckpt = _with_result(store, c, status)
    with patch.object(sb, "semantic_mediation", fresh):
        proof = prove(store, case, recorded_at="t9")
    _, proof_ckpt = store.latest(case.case_id)
    return case, {"result": res, "intent_ref": ref, "result_ckpt": ckpt, "proof": proof, "proof_ckpt": proof_ckpt}


def _snapshot(case: CaseState) -> dict[str, Any]:
    """Identities of every append-only record and the whole-field positions."""
    return {
        "findings": case.capability_findings,
        "contradictions": case.contradiction_marks,
        "decisions": case.human_gate_decisions,
        "log": case.revalidation_log,
        "marks": case.invalidation_marks,
        "intent": case.execution_intent,
        "result": case.execution_result,
        "proof": case.post_build_proof,
        "projection": case.sgsl_projection,
    }


def _verdicts(case: CaseState) -> dict[str, tuple[str, str | None]]:
    return {e.capability_id: (e.status, e.unsatisfied_predicate) for e in case.eligibility}


def _ckpt_of(ref: str) -> str:
    return ref.rpartition("#")[0].rpartition("@")[2]


class _Tmp:
    def __enter__(self) -> pathlib.Path:
        self._d = tempfile.TemporaryDirectory()
        return pathlib.Path(self._d.name)

    def __exit__(self, *exc: object) -> None:
        self._d.cleanup()


class _Spy:
    """Counts capability invocations and Lane 1 calls during one act."""

    def __init__(self) -> None:
        self.counts = {"fan_out_and_join": 0, "_execute": 0, "semantic_mediation": 0}

    def __enter__(self) -> "_Spy":
        def wrap(name: str, real: Callable[..., Any]) -> Callable[..., Any]:
            def w(*a: Any, **k: Any) -> Any:
                self.counts[name] += 1
                return real(*a, **k)

            return w

        self._p = [
            patch.object(jn, "fan_out_and_join", wrap("fan_out_and_join", jn.fan_out_and_join)),
            patch.object(jn, "_execute", wrap("_execute", jn._execute)),
            patch.object(sb, "semantic_mediation", wrap("semantic_mediation", sb.semantic_mediation)),
        ]
        for p in self._p:
            p.start()
        return self

    def __exit__(self, *exc: object) -> None:
        for p in self._p:
            p.stop()


# --------------------------------------------------------------------------
# E10 / P2 — the real e3 case: only the affected path re-derives; findings retained BY IDENTITY
# --------------------------------------------------------------------------


def check_e10_reopen_reactivates_gate_retains_findings_by_identity_invokes_nothing() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "a.sqlite", clock=lambda: "t") as s:
        case, ctx = _reopened(s)
        if case.case_status != "reopened":
            return [f"precondition: WS9 left status {case.case_status!r}, expected reopened"]
        before = _snapshot(case)
        n_marks = len(before["marks"])
        pre_ckpt = ctx["proof_ckpt"]
        with _Spy() as spy:
            rep = reopen(s, case)
        # DEC-097-6 — NO capability re-invocation, NO fresh call, NO re-join
        if any(spy.counts.values()):
            fails.append(f"reopen invoked something: {spy.counts}")
        # P2 — the records are the SAME OBJECTS, not recomputed equals
        after = _snapshot(case)
        for k in ("findings", "contradictions", "decisions", "log", "projection"):
            if after[k] is not before[k]:
                fails.append(f"{k} was reassigned by reopen (recomputed or replaced) — P2/P10 hazard")
        for i, f in enumerate(before["findings"]):
            if case.capability_findings[i] is not f:
                fails.append(f"capability_findings[{i}] is a different object after reopen")
        if rep.retained != tuple(range(len(before["findings"]))):
            fails.append(f"the moved-basis proof named no claim; every finding retains its derivation, got retained={rep.retained}")
        # the superseded records STAND (readable), superseded, not removed
        for k in ("intent", "result", "proof"):
            if after[k] is None or after[k] != before[k]:
                fails.append(f"{k} was removed or altered by reopen — P10 hazard (discard/overwrite)")
        if execution_intent_current(case) or execution_result_current(case) or not post_build_proof_current(case):
            fails.append("currency after reopen: intent and result must read superseded, the proof still current")
        # marks: ADDITIVE — prior tuple is a prefix; exactly one new mark, addressing the result by its intent
        if case.invalidation_marks[:n_marks] != before["marks"]:
            fails.append("prior marks not preserved as a prefix")
        new = case.invalidation_marks[n_marks:]
        want = execution_result_address(ctx["intent_ref"])
        if [m.target for m in new] != [want] or new[0].reason != "post_build_proof":
            fails.append(f"expected exactly one supersession mark {want!r} (post_build_proof), got {[(m.target, m.reason) for m in new]}")
        if rep.superseded_grants != (0,):
            fails.append(f"superseded grants {rep.superseded_grants}, expected (0,)")
        # reactivation: the human gate, and nothing downstream of it
        v = _verdicts(case)
        if v.get("gate_recorder") != ("eligible", None):
            fails.append(f"gate_recorder should be reactivated, got {v.get('gate_recorder')}")
        if v.get("build_adapter") != ("blocked", "converged"):
            fails.append(f"build_adapter should be blocked{{converged}} on the reopened case, got {v.get('build_adapter')}")
        if v.get("post_build_proof") != ("blocked", "execution_result_awaiting_proof"):
            fails.append(f"post_build_proof should be blocked{{execution_result_awaiting_proof}}, got {v.get('post_build_proof')}")
        if case.convergence is None or case.convergence.converged or "human_route_authorized" not in case.convergence.unsatisfied_obligations:
            fails.append(f"convergence must be re-derived to NOT converged naming human_route_authorized, got {case.convergence}")
        if rep.reactivated != ("site_observer", "evidence_locator", "gate_recorder"):
            fails.append(f"reactivated {rep.reactivated}")
        if case.case_status != "reopened":
            fails.append(f"status after reopen {case.case_status!r}")
        # persisted at a NEW checkpoint; the pre-reopen checkpoint is still readable and holds the shorter marks
        latest, ck = s.latest(case.case_id)
        if ck != rep.checkpoint_id or ck == pre_ckpt:
            fails.append("reopen did not persist a new checkpoint")
        if len(latest.invalidation_marks) != n_marks + 1 or len(s.case_at(case.case_id, pre_ckpt).invalidation_marks) != n_marks:
            fails.append("lineage: the prior checkpoint must keep the pre-reopen marks and the new one carry the addition")
        # idempotent: a second reopen adds no mark and reassigns no record
        rep2 = reopen(s, case)
        if case.invalidation_marks != latest.invalidation_marks or case.capability_findings is not before["findings"] or rep2.affected != rep.affected:
            fails.append("a second reopen is not idempotent")
    return fails


# --------------------------------------------------------------------------
# P10 — walk the reactivated path to CLOSED; the superseded lawful path stays readable
# --------------------------------------------------------------------------


def check_p10_walk_reactivated_path_to_closed_superseded_path_readable() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "b.sqlite", clock=lambda: "t") as s:
        case, ctx = _reopened(s)
        findings0 = case.capability_findings
        rep = reopen(s, case)
        reopen_ckpt = rep.checkpoint_id
        proof1 = case.post_build_proof
        spy = _Spy()
        with patch.object(sb, "semantic_mediation", _diverged), spy:  # the basis now STAYS where E9 found it
            # E6 again — FINDING 5: fresh-input invoke on the thread at END re-presents the gate
            pend = suspend_for_gate(s, case)
            ev = pend.payload["evidence"]
            if [m["target"] for m in ev.get("invalidation_marks", [])] != [m.target for m in case.invalidation_marks]:
                fails.append("the re-presented gate must show the human every invalidation mark, in case order")
            if pend.payload["prior_gate_decisions"] != 1 or len(ev["capability_findings"]) != len(findings0):
                fails.append("the re-presented gate must carry the prior decision count and every finding (marked ones included)")
            if s.latest(case.case_id)[0].case_status != "reopened":
                fails.append("status stays `reopened` while the gate is re-presented (the pending gate is a store fact)")
            # E7 again — the resume precondition's fresh call supersedes the proof BY POSITION
            d2 = record_gate_decision(s, case.case_id, _claims("operator-2", "investigation"))
            case, _ = s.latest(case.case_id)
            if len(case.human_gate_decisions) != 2 or case.human_gate_decisions[1] != d2 or d2.selected_route != "investigation":
                fails.append("exactly one new grant appended; the first still at index 0")
            if current_grants(case) != (1,):
                fails.append(f"current grants {current_grants(case)}, expected (1,)")
            if post_build_proof_current(case) or case.post_build_proof != proof1:
                fails.append("the first proof must be superseded by the new revalidation act and STILL STAND on the case")
            if case.case_status != "open":
                fails.append(f"after the second grant status is {case.case_status!r} (cycle 1 read `open` here too)")
            # E8 again — the superseded intent is SUCCEEDED, not refused
            intent1 = case.execution_intent
            intent2, ref2 = emit_execution_intent(s, case)
            if intent2 == intent1 or intent2.basis_ref == intent1.basis_ref or intent2.route_authorization.route != "investigation":
                fails.append("the second intent must carry the new grant's basis and route")
            if not execution_intent_current(case) or execution_result_current(case) or case.execution_result != ctx["result"]:
                fails.append("after re-emission: intent current, the first result still standing and superseded")
            if case.case_status != "executing" or _verdicts(case)["post_build_proof"] != ("blocked", "execution_result_awaiting_proof"):
                fails.append(f"executing on the new intent; proof blocked until a result answers it — got {case.case_status}, {_verdicts(case)['post_build_proof']}")
            hand_off(FileHandoffAdapter(d / "handoff"), case, ref2)
            if not (d / "handoff").glob("*.intent.json"):
                fails.append("the adapter did not receive the succeeding intent")
            # a report against the SUPERSEDED intent is not evidence for this case
            err = _expect(lambda: record_execution_result(s, case, ExecutionResult(ctx["intent_ref"], "success", (REAL_ARTIFACT,))), BuildAdapterError)
            if err:
                fails.append(f"result citing the superseded intent: {err}")
            res2 = ExecutionResult(ref2, "success", (REAL_ARTIFACT,), ())
            record_execution_result(s, case, res2)
            if case.case_status != "awaiting_post_build_proof" or not execution_result_current(case) or _verdicts(case)["post_build_proof"] != ("eligible", None):
                fails.append("after the second result: awaiting proof, result current, proof eligible")
            # E9 again — the superseded proof is SUCCEEDED; the case closes on the governed condition
            proof2 = prove(s, case, recorded_at="t19")
        if proof2.verdict != "conformant" or case.case_status != "closed" or case.post_build_proof != proof2 or not post_build_proof_current(case):
            fails.append(f"the reactivated path did not close: {proof2.verdict}, {case.case_status}")
        if proof2.revalidation_act != len(case.revalidation_log) - 1 or len(case.revalidation_log) != 5:
            fails.append(f"revalidation acts: intake, grant, proof, grant, proof = 5; got {len(case.revalidation_log)}")
        # P2 across the WHOLE walk: no capability ran again (the gate act re-reads the case from the store,
        # so identity is checked per act above; across the walk the record is equal and nothing was produced)
        if spy.counts["fan_out_and_join"] or spy.counts["_execute"]:
            fails.append(f"a capability was re-invoked on the reactivated path: {spy.counts}")
        if spy.counts["semantic_mediation"] != 2:
            fails.append(f"exactly two fresh calls on the walk (the resume precondition, the proof), got {spy.counts}")
        if tuple(case.capability_findings) != tuple(findings0) or len(case.capability_findings) != len(findings0):
            fails.append("the findings record changed on the reactivated path")
        # P10: the superseded lawful path is READABLE — on the case and in the lineage
        d1 = case.human_gate_decisions[0]
        if d1.selected_route != "ADR" or not any(m.target == "human_gate_decisions[0]" and m.reason == "basis_divergence" for m in case.invalidation_marks):
            fails.append("the superseded grant must remain at index 0 with its basis_divergence mark")
        if not any(m.target == execution_result_address(ctx["intent_ref"]) for m in case.invalidation_marks):
            fails.append("the supersession mark addressing the first result must remain")
        at_intent1 = s.case_at(case.case_id, _ckpt_of(ctx["intent_ref"]))
        if at_intent1.execution_intent != intent1 or at_intent1.execution_result is not None:
            fails.append("the superseded intent must be readable at the checkpoint its intent_ref denotes")
        at_result1 = s.case_at(case.case_id, ctx["result_ckpt"])
        if at_result1.execution_result != ctx["result"] or at_result1.post_build_proof is not None:
            fails.append("the superseded result must be readable at the checkpoint that persisted it")
        at_reopen = s.case_at(case.case_id, reopen_ckpt)
        if at_reopen.post_build_proof != proof1 or at_reopen.case_status != "reopened":
            fails.append("the failed proof must be readable at the reopen checkpoint")
        if s.case_at(case.case_id, ctx["proof_ckpt"]).case_status != "reopened":
            fails.append("the pre-reopen checkpoint must still read reopened")
        ids = [st.config["configurable"]["checkpoint_id"] for st in s._app.get_state_history(s._cfg(case.case_id))]
        for name, ck in (("intent1", _ckpt_of(ctx["intent_ref"])), ("result1", ctx["result_ckpt"]), ("proof1", ctx["proof_ckpt"]), ("reopen", reopen_ckpt)):
            if ck not in ids:
                fails.append(f"{name} checkpoint {ck} missing from the single lineage")
        # and the marks over cycle 1 never blocked cycle 2 (monotonic currency)
        if any(m.target == execution_result_address(ref2) for m in case.invalidation_marks):
            fails.append("the second result must not be marked")
    return fails


# --------------------------------------------------------------------------
# P2 — dropped site: two claims marked, EVERY other finding retained by identity; the human sees the marks
# --------------------------------------------------------------------------


def check_p2_dropped_site_two_claims_marked_rest_retained_by_identity() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "c.sqlite", clock=lambda: "t") as s:
        case, ctx = _reopened(s, fresh=_dropped_site)
        findings0 = case.capability_findings
        named = sorted(int(i.subject.split("[")[1].split("]")[0]) for i in ctx["proof"].invalidated if i.kind == "claim")
        if len(named) != 2:
            return [f"precondition: the dropped-site proof names two claims, got {named}"]
        with _Spy() as spy:
            rep = reopen(s, case)
        if any(spy.counts.values()):
            fails.append(f"reopen invoked something: {spy.counts}")
        if case.capability_findings is not findings0:
            fails.append("findings reassigned")
        if sorted(set(range(len(findings0))) - set(rep.retained)) != named:
            fails.append(f"retained {rep.retained} must exclude exactly the two named claims {named}")
        for i in named:
            if case.capability_findings[i] is not findings0[i]:
                fails.append(f"the marked claim capability_findings[{i}] must STAY as the record of what was claimed")
            if f"capability_findings[{i}]" not in rep.affected:
                fails.append(f"affected path must name capability_findings[{i}]")
        j = [k for k, cm in enumerate(case.contradiction_marks) if any(findings0[i].merge_key in cm.finding_keys for i in named)]
        if not j or f"contradiction_marks[{j[0]}]" not in rep.affected:
            fails.append("the contradiction derived from the dropped claims must be on the affected path")
        if case.contradiction_marks[j[0]] is not case.contradiction_marks[j[0]]:  # pragma: no cover
            fails.append("unreachable")
        # the human, re-deciding, sees the marks — and Lane 2 did not resolve the contradiction
        with patch.object(sb, "semantic_mediation", _dropped_site):
            pend = suspend_for_gate(s, case)
        targets = [m["target"] for m in pend.payload["evidence"]["invalidation_marks"]]
        if not all(f"capability_findings[{i}]" in targets for i in named):
            fails.append("the re-presented gate must show the invalidated claims")
        if len(pend.payload["evidence"]["contradiction_marks"]) != len(case.contradiction_marks):
            fails.append("contradiction marks are shown unresolved, all of them")
    return fails


# --------------------------------------------------------------------------
# refusals BY NAME — the shapes e3 does not reactivate; nothing persisted
# --------------------------------------------------------------------------


def check_refusals_name_the_unbuilt_path_and_persist_nothing() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "r.sqlite", clock=lambda: "t") as s:
        # (i) an evidence dependency vanished on an UNCHANGED basis: reopened, grant current -> refused by name
        root = d / "repo"
        c = _joined_case()
        cited = {r.partition("#")[0] for f in c.capability_findings for r in f.evidence_refs} | {REAL_ARTIFACT}
        for rel in cited:
            src = jn.REPO_ROOT / rel
            if rel != WITHHELD and src.exists():
                dst = root / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(src.read_bytes())
        case, res, ref, _ = _with_result(s, c)
        with patch.object(jn, "REPO_ROOT", root):
            proof = prove(s, case, recorded_at="t9")
        if proof.verdict != "failed" or case.case_status != "reopened" or current_grants(case) != (0,):
            return [f"precondition: evidence-only shape should be reopened with a current grant, got {proof.verdict}, {case.case_status}, {current_grants(case)}"]
        _, before_ck = s.latest(case.case_id)
        marks_before = case.invalidation_marks
        try:
            reopen(s, case)
            fails.append("evidence-only shape (unchanged basis) must be refused")
        except ReopeningError as e:
            if "no superseded grant" not in str(e) or "not built" not in str(e):
                fails.append(f"refusal must name the unbuilt path: {e}")
        if s.latest(case.case_id)[1] != before_ck or case.invalidation_marks is not marks_before or case.case_status != "reopened":
            fails.append("a refused reopen must persist nothing and mark nothing")
        # (ii) the pipeline reported failure on an UNCHANGED basis under a current grant -> refused by name
        case2, ctx2 = _reopened(s, fresh=_REAL, status="failure", opened_at="2026-09-04T12:00:02Z")
        if case2.case_status != "reopened" or current_grants(case2) != (0,):
            fails.append("precondition: failed-pipeline shape reopened with a current grant")
        err = _expect(lambda: reopen(s, case2), ReopeningError)
        if err:
            fails.append(f"failed-pipeline unchanged-basis shape: {err}")
        # (iii) a case with a result but no proof, and (iv) a closed case -> refused on status
        c3 = _joined_case("2026-09-04T12:00:03Z")
        case3, *_ = _with_result(s, c3)
        err = _expect(lambda: reopen(s, case3), ReopeningError)
        if err:
            fails.append(f"awaiting-proof case: {err}")
        prove(s, case3, recorded_at="t9")
        if case3.case_status != "closed":
            fails.append("precondition: the unchanged real case closes")
        err = _expect(lambda: reopen(s, case3), ReopeningError)
        if err:
            fails.append(f"closed case: {err}")
        # (v) a reopened case whose proof is no longer current (a later fresh call) -> refused
        case4, _ = _reopened(s, opened_at="2026-09-04T12:00:04Z")
        with patch.object(sb, "semantic_mediation", _diverged):
            reopen(s, case4)
            suspend_for_gate(s, case4)
            record_gate_decision(s, case4.case_id, _claims())
        case4, _ = s.latest(case4.case_id)
        err = _expect(lambda: reopen(s, case4), ReopeningError)
        if err:
            fails.append(f"reopen after the proof was superseded: {err}")
        # the second-act refusals read CURRENCY: while everything is current, each act still refuses a second
        c5 = _joined_case("2026-09-04T12:00:05Z")
        case5, res5, ref5, _ = _with_result(s, c5)
        if not _expect(lambda: emit_execution_intent(s, case5), ConvergenceError) is None:
            fails.append("a CURRENT intent must still refuse re-emission")
        if not _expect(lambda: record_execution_result(s, case5, res5), BuildAdapterError) is None:
            fails.append("a CURRENT result must still refuse a second result")
        prove(s, case5, recorded_at="t9")
        if not _expect(lambda: prove(s, case5, recorded_at="t10"), PostBuildProofError) is None:
            fails.append("a CURRENT proof must still refuse a second proof")
    return fails


# --------------------------------------------------------------------------
# currency — pure, monotonic, read by the acts and the status rule
# --------------------------------------------------------------------------


def check_currency_reads_are_pure_monotonic_and_shared() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "m.sqlite", clock=lambda: "t") as s:
        c = _joined_case()
        case, res, ref, _ = _with_result(s, c)
        # intent: current iff its grant is current; a mark on the grant flips it, monotonically
        if not execution_intent_current(case) or current_grants(case) != (0,):
            fails.append("a freshly emitted intent under an unmarked grant reads current")
        # the rule is a LOOKUP on the reference form: WHILE grant 0 is current, a reference that names no
        # grant (or names one that does not exist) must not read current — it may not default to any grant
        from lane2.contract import ExecutionIntent, HumanGateGranted

        real_intent = case.execution_intent
        for bad in ("g0", f"{case.case_id}#human_gate_decisions[7]", f"{case.case_id}#human_gate_decisions[x]", ""):
            derive(case, "execution_intent", lambda x, b=bad: ExecutionIntent(x.case_id, "b", HumanGateGranted("ADR", b), "e3", x.obligations))
            if execution_intent_current(case):
                fails.append(f"a gate_decision_ref {bad!r} that names no current grant must not read current")
        derive(case, "execution_intent", lambda x: real_intent)
        derive(case, "invalidation_marks", lambda x: x.invalidation_marks + (InvalidationMark("human_gate_decisions[0]", "basis_divergence", "probe"),))
        if execution_intent_current(case) or current_grants(case):
            fails.append("a basis_divergence mark on the grant must supersede the intent")
        # result: current iff no mark addresses it BY ITS INTENT; a second result citing another intent is unaffected
        if not execution_result_current(case):
            fails.append("an unmarked result reads current")
        derive(case, "invalidation_marks", lambda x: x.invalidation_marks + (InvalidationMark(execution_result_address(ref), "post_build_proof", "probe"),))
        if execution_result_current(case):
            fails.append("the supersession mark must supersede the result it addresses")
        if execution_result_address(ref) != f"execution_result[{ref}]":
            fails.append("address form drifted")
        # proof: current iff its act is the last revalidation entry
        case6, _ = _reopened(s, fresh=_REAL, opened_at="2026-09-04T12:00:06Z")  # unchanged basis: closes, proof current
        if not post_build_proof_current(case6) or case6.case_status != "closed":
            fails.append("a just-recorded proof reads current")
        if _verdicts(case6)["post_build_proof"] != ("blocked", "execution_result_awaiting_proof"):
            fails.append(f"a proven result no longer presents as awaiting proof (E3 honesty): {_verdicts(case6)['post_build_proof']}")
        before = len(case6.revalidation_log)
        mediate(case6, recorded_at="t11")  # a later fresh call (through the one site) supersedes it by position
        if post_build_proof_current(case6) or len(case6.revalidation_log) != before + 1:
            fails.append("a later revalidation act must supersede the proof")
        # the rules are pure and deterministic; derive() would refuse otherwise — and so does the direct probe
        for fn in (execution_intent_current, execution_result_current, post_build_proof_current, current_grants, derive_supersession_marks, affected_path):
            if [fn(case6) for _ in range(3)] != [fn(case6)] * 3:
                fails.append(f"{fn.__name__} is not deterministic")
        # derive_supersession_marks: adds nothing without a result, without an intent, or under a current grant
        c7 = _joined_case("2026-09-04T12:00:07Z")
        if derive_supersession_marks(c7) != c7.invalidation_marks:
            fails.append("no intent -> no supersession mark")
        # the status rule and the three acts read these SAME functions — by AST, not by trust
        src = {n: (LANE2 / f"{n}.py").read_text(encoding="utf-8") for n in ("human_gate", "convergence", "build_adapter", "post_build_proof")}
        for mod, name in (("human_gate", "post_build_proof_current"), ("human_gate", "execution_result_current"), ("human_gate", "execution_intent_current"), ("convergence", "execution_intent_current"), ("build_adapter", "execution_result_current"), ("post_build_proof", "post_build_proof_current")):
            tree = ast.parse(src[mod])
            if not any(isinstance(n, ast.Name) and n.id == name for n in ast.walk(tree)):
                fails.append(f"{mod}.py does not read {name}")
        # `derive_case_status` positions on currency: with the grant marked and the first result marked, a case
        # that carries a NEW current intent reads `executing`, not `awaiting_post_build_proof`
        case8, ctx8 = _reopened(s, opened_at="2026-09-04T12:00:08Z")
        with patch.object(sb, "semantic_mediation", _diverged):
            reopen(s, case8)
            suspend_for_gate(s, case8)
            record_gate_decision(s, case8.case_id, _claims("operator-2"))
            case8, _ = s.latest(case8.case_id)
            emit_execution_intent(s, case8)
        if derive_case_status(case8) != "executing" or case8.execution_result != ctx8["result"]:
            fails.append(f"status must be named on the current cycle's records: {derive_case_status(case8)}")
    return fails


# --------------------------------------------------------------------------
# P11a-ii — smallness, import surface, only the affected derived state, no CLI growth
# --------------------------------------------------------------------------


def check_smallness_import_surface_and_only_affected_state_derived() -> list[str]:
    fails: list[str] = []
    tree = ast.parse(REOPENING_PY.read_text(encoding="utf-8"))
    roots: set[str] = set()
    modules: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            roots.add((n.module or "").split(".")[0])
            modules.add(n.module or "")
    allowed_modules = {"__future__", "dataclasses", "lane2.contract", "lane2.convergence", "lane2.eligibility", "lane2.human_gate", "lane2.write_authority"}
    if not modules <= allowed_modules:
        fails.append(f"reopening.py imports beyond the affected-path surface: {sorted(modules - allowed_modules)}")
    for bad in ("sgsl", "langgraph", "os", "subprocess", "getpass", "pathlib"):
        if bad in roots:
            fails.append(f"reopening.py imports {bad}")
    src = REOPENING_PY.read_text(encoding="utf-8")
    for bad in ("fan_out_and_join", "_execute(", "mediate(", "semantic_mediation", "revalidate_on_resume", "produce(", "append(", "project(", "getlogin", "getuser"):
        if bad in src.replace("no fan-out", "").replace("`join`", ""):
            body = ast.get_source_segment(src, next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "reopen"))
            if bad in (body or ""):
                fails.append(f"reopen() names {bad!r}")
    # the derive() targets inside reopen are EXACTLY the affected derived fields
    fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "reopen")
    targets = set()
    calls = set()
    for n in ast.walk(fn):
        if isinstance(n, ast.Call):
            name = n.func.id if isinstance(n.func, ast.Name) else n.func.attr if isinstance(n.func, ast.Attribute) else ""
            calls.add(name)
            if name == "derive" and len(n.args) >= 2 and isinstance(n.args[1], ast.Constant):
                targets.add(n.args[1].value)
    if targets != {"invalidation_marks", "convergence", "case_status"} or not {"write_obligations", "write_eligibility"} <= calls:
        fails.append(f"reopen re-derives {sorted(targets)} + {sorted(calls & {'write_obligations', 'write_eligibility'})}; expected exactly marks, obligations, convergence, eligibility, status")
    if "persist_progression" not in calls or "invoke" in calls or "update_state" in calls:
        fails.append("reopen persists through the store's one path and touches no runtime call itself")
    # public surface: one entry point, one reader, one rule, one report, one error
    if set(ro.__all__) != {"ReopeningError", "Reopening", "affected_path", "derive_supersession_marks", "reopen"}:
        fails.append(f"public surface grew: {ro.__all__}")
    from lane2.cli import COMMANDS

    if tuple(COMMANDS) != ("list-pending-gates", "grant-gate", "deny-gate"):
        fails.append(f"the CLI pair grew: {COMMANDS} (reopening is a coordinator act, no subcommand)")
    from lane2.contract import CASE_STATE_FIELDS

    if len(CASE_STATE_FIELDS) != 17 or any(f in CASE_STATE_FIELDS for f in ("reopenings", "cycle", "superseded")):
        fails.append("reopening must add no CaseState field (O-5)")
    from dataclasses import fields as _fields

    if {f.name for f in _fields(Reopening)} != {"case_id", "affected", "retained", "superseded_grants", "reactivated", "blocked", "checkpoint_id"}:
        fails.append("the report shape drifted")
    # GATE_R6 is the cited authority for mechanics, the evidence packet is not
    if "GATE_R6" not in src or "EVIDENCE.md" in src or "branch-preserving" in src:
        fails.append("mechanics must cite GATE_R6, never the superseded evidence packet's branch-preserving rationale")
    for must in ("context7", "2026-09-04", "probe-only", "FINDING 5"):
        if must not in src:
            fails.append(f"F-5 / ADR-067-B §2.3: reopening.py must record {must!r}")
    return fails


# --------------------------------------------------------------------------
# P12 shape on the reactivated path — the child re-presents the gate and grants; the parent closes
# --------------------------------------------------------------------------


def _child(argv: list[str]) -> int:
    store_path, case_id, mode = pathlib.Path(argv[0]), argv[1], argv[2]
    with CaseStore(store_path, clock=lambda: "child-t") as s, patch.object(sb, "semantic_mediation", _diverged):
        case, _ = s.latest(case_id)
        if mode == "regrant":
            if case.case_status != "reopened" or not affected_path(case) or current_grants(case):
                print(f"child: unexpected position {case.case_status} {current_grants(case)}")
                return 2
            suspend_for_gate(s, case)
            record_gate_decision(s, case_id, _claims("operator-2", "investigation"))
            return 0
    return 3


def check_cross_process_reopen_here_regrant_there_close_here() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        store_path = d / "x.sqlite"
        with CaseStore(store_path, clock=lambda: "t") as s:
            case, ctx = _reopened(s)
            reopen(s, case)
            findings0 = case.capability_findings
        r = subprocess.run([sys.executable, str(HERE / "test_lane2_reopening.py"), "--child", str(store_path), case.case_id, "regrant"], capture_output=True, text=True, cwd=str(HERE))
        if r.returncode != 0:
            return [f"child exit {r.returncode}: {r.stdout[-300:]} {r.stderr[-600:]}"]
        with CaseStore(store_path, clock=lambda: "t") as s, patch.object(sb, "semantic_mediation", _diverged):
            case, _ = s.latest(case.case_id)
            if len(case.human_gate_decisions) != 2 or current_grants(case) != (1,) or post_build_proof_current(case):
                fails.append("after the child's grant: two decisions, the second current, the proof superseded")
            if [f.merge_key for f in case.capability_findings] != [f.merge_key for f in findings0]:
                fails.append("findings changed across processes")
            _, ref2 = emit_execution_intent(s, case)
            record_execution_result(s, case, ExecutionResult(ref2, "success", (REAL_ARTIFACT,)))
            prove(s, case, recorded_at="t29")
            if case.case_status != "closed" or s.latest(case.case_id)[0].case_status != "closed":
                fails.append("the parent did not close the case on the child's grant")
            if s.case_at(case.case_id, ctx["proof_ckpt"]).case_status != "reopened":
                fails.append("the reopened position is no longer readable")
    return fails


CHECKS = [
    ("E10/P2      reopen reactivates the gate; findings retained BY IDENTITY; nothing invoked", check_e10_reopen_reactivates_gate_retains_findings_by_identity_invokes_nothing),
    ("P10/AC-13   walk the reactivated path to closed; superseded path readable on the case and in the lineage", check_p10_walk_reactivated_path_to_closed_superseded_path_readable),
    ("P2/Q12      dropped site: two claims marked, the rest retained by identity; the human sees the marks", check_p2_dropped_site_two_claims_marked_rest_retained_by_identity),
    ("P11a-ii     refusals name the unbuilt path; nothing persisted; current records still refuse a second act", check_refusals_name_the_unbuilt_path_and_persist_nothing),
    ("§2.6        currency: pure, monotonic, shared by the status rule and the acts", check_currency_reads_are_pure_monotonic_and_shared),
    ("P11a-ii     smallness, import surface, only the affected derived state, no CLI growth", check_smallness_import_surface_and_only_affected_state_derived),
    ("P12 shape   reopen here, re-grant in a second process, close here", check_cross_process_reopen_here_regrant_there_close_here),
]


def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1] == "--child":
        return _child(sys.argv[2:])
    failures = 0
    for label, check in CHECKS:
        try:
            fails = check()
        except Exception as e:  # noqa: BLE001
            fails = [f"raised {type(e).__name__}: {e}"]
        status = "ok  " if not fails else "FAIL"
        print(f"{status}  {label}")
        for f in fails:
            print(f"      - {f}")
        failures += bool(fails)
    print(f"{'PASS' if not failures else 'FAIL'}  test_lane2_reopening.py: {len(CHECKS) - failures}/{len(CHECKS)} checks, {failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
