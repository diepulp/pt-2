"""WS9 proof — post-build proof consumption, the three named kinds, the pure
map onto invalidation marks, and EXECUTION SUCCESS IS NOT RESOLUTION.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-12 / oracle P11b /
PRD-096 E9 / Appendix A item 3 / ADR-067-C §3.3–§3.4. NOT the discharge:
P11b's external check is WS12's — run the negative case there against the
PERSISTED case, outside this build. P10 / P2 (what reopening does with the
marks written here) are WS10's. AC-2's call-site enumeration is
`test_lane2_boundary.py`'s and is re-run after this module exists.

DESIGN (testing-python-libraries, runner rejected; verifying-external-behavior
for the repository fixture). Every store-backed check runs on a FILE-BACKED
store in a temporary directory with the REAL `e3` case (Lane 1 called for
real) driven to a recorded result the way WS8's test does it. A moved basis
is produced the way every prior module test does it: patch the module-level
Lane 1 call site with a diverged envelope. A vanished evidence dependency is
produced by re-pointing WS5's `REPO_ROOT` at a PARTIAL COPY of the cited
files — one file withheld — so exactly one dependency stops resolving.
"""
from __future__ import annotations

import ast
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
from typing import Any, Callable
from unittest.mock import patch

from sgsl.contract import SemanticMediationResult

from lane2 import join as jn, post_build_proof as pbp, semantic_boundary as sb
from lane2.build_adapter import record_execution_result
from lane2.contract import (
    CaseState,
    ExecutionResult,
    Invalidation,
    Obligation,
    PostBuildProof,
)
from lane2.convergence import E3_OBLIGATION_IDS, emit_execution_intent
from lane2.eligibility import write_eligibility
from lane2.human_gate import (
    CaseStore,
    derive_case_status,
    governed_resolution,
    record_gate_decision,
    suspend_for_gate,
)
from lane2.join import fan_out_and_join
from lane2.post_build_proof import (
    PostBuildProofError,
    derive_proof_marks,
    evidence_ref,
    finding_ref,
    prove,
)
from lane2.semantic_boundary import SemanticBoundaryError, mediate, reset_fidelity_referents
from lane2.write_authority import (
    BUILD_ADAPTER,
    CASE_OPENER,
    POST_BUILD_PROOF,
    HumanGateClaims,
    UnauthorizedWriteError,
    WriteRuleViolation,
    derive,
    open_case,
    produce,
)

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"
PBP_PY = LANE2 / "post_build_proof.py"
HUMAN_GATE_PY = LANE2 / "human_gate.py"
OPENED_AT = "2026-09-04T11:00:00Z"
#: a real artifact in the repository, cited by a conformant result
REAL_ARTIFACT = "docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md"
#: the evidence dependency withheld from the partial copy (cited by exactly one finding)
WITHHELD = "docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md"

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


def _claims() -> HumanGateClaims:
    return HumanGateClaims(decision="grant", granted_by="operator-1", rationale="judged on the shown basis", selected_route="ADR")


def _with_result(store: CaseStore, c: CaseState, status: str = "success", artifacts: tuple[str, ...] = (REAL_ARTIFACT,), evidence: tuple[str, ...] = ()) -> tuple[CaseState, ExecutionResult]:
    """Drive the real e3 case to a RECORDED result: suspend, grant, converge, emit, record."""
    suspend_for_gate(store, c)
    record_gate_decision(store, c.case_id, _claims())
    case, _ = store.latest(c.case_id)
    _, ref = emit_execution_intent(store, case)
    res = ExecutionResult(ref, status, artifacts, evidence)
    record_execution_result(store, case, res)
    return case, res


def _diverged(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    r.derivation_provenance.graph_version = "0.2.0"
    r.authority_state.authority_status = "settled"
    return r


def _dropped_site(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    """The re-established basis no longer observes `mint_points_rpc`: two prior claims lose their subject."""
    r = _REAL(subject, seam_id=seam_id)
    facts = r.authority_state.authority_site_facts
    facts["observed_competing_sites"] = [s for s in facts["observed_competing_sites"] if s["site"] != "mint_points_rpc"]
    r.findings = [f for f in r.findings if f.focus_ref != "mint_points_rpc"]
    return r


def _failed(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    r = _REAL(subject, seam_id=seam_id)
    r.status = "internal_failure"
    return r


def _marks(case: CaseState, reason: str = "post_build_proof") -> list[str]:
    return [m.target for m in case.invalidation_marks if m.reason == reason]


def _status(case: CaseState) -> dict[str, str]:
    return {o.obligation_id: o.status for o in case.obligations}


def _index_of(case: CaseState, capability_id: str, finding_id: str) -> int:
    return next(i for i, f in enumerate(case.capability_findings) if f.capability_id == capability_id and f.finding_id == finding_id)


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


def _import_roots(tree: ast.Module) -> set[str]:
    roots: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            roots |= {a.name.split(".")[0] for a in n.names}
        elif isinstance(n, ast.ImportFrom):
            roots.add((n.module or "").split(".")[0])
    return roots


# --------------------------------------------------------------------------
# AC-12 / P11b — RUN, not asserted: success + unsatisfied obligation -> remains open
# --------------------------------------------------------------------------


def check_ac12_p11b_negative_case_success_result_unsatisfied_obligation_remains_open() -> list[str]:
    fails: list[str] = []
    # (a) the real e3 case: a SUCCESSFUL result stands; at proof time the basis has moved, so the
    #     grant is superseded and `human_route_authorized` is UNSATISFIED. The case must not close.
    with _Tmp() as d, CaseStore(d / "a.sqlite", clock=lambda: "t") as s:
        c = _joined_case()
        case, res = _with_result(s, c, status="success")
        if case.case_status != "awaiting_post_build_proof" or res.status != "success":
            return [f"precondition: status {case.case_status!r}, result {res.status!r}"]
        with patch.object(sb, "semantic_mediation", _diverged):
            proof = prove(s, case, recorded_at="t9")
        st = _status(case)
        if st.get("human_route_authorized") != "unsatisfied":
            fails.append(f"the superseded grant must leave human_route_authorized unsatisfied NOW: {st}")
        if case.execution_result is None or case.execution_result.status != "success":
            fails.append("the successful result must still stand, verbatim")
        if case.case_status == "closed":
            fails.append("P11b FALSIFIED: closed on a successful execution result with an unsatisfied obligation")
        if case.case_status != "reopened":
            fails.append(f"a failed proof leaves the case `reopened`, got {case.case_status!r}")
        if governed_resolution(case):
            fails.append("governed_resolution must be False with an unsatisfied obligation")
        if proof.verdict != "failed" or [i.kind for i in proof.invalidated] != ["remediation_assumption"]:
            fails.append(f"a moved basis names the remediation assumption and nothing else: {proof.invalidated}")
        if proof.invalidated and proof.invalidated[0].subject != "execution_intent":
            fails.append(f"the remediation assumption IS the execution intent: {proof.invalidated[0].subject}")
        if _marks(case) != ["execution_intent"]:
            fails.append(f"exactly one post_build_proof mark, on execution_intent: {_marks(case)}")
        if len(case.human_gate_decisions) != 1 or case.execution_intent is None or case.execution_result is None:
            fails.append("the superseded lawful path must stay readable (ADR-067-B §2.6)")
        if s.latest(case.case_id)[0].case_status != "reopened":
            fails.append("the reopened case was not persisted")
    # (b) the pure rule, directly: a CONFORMANT proof beside one unsatisfied obligation does not resolve —
    #     so it is the obligation term, not only the proof verdict, that holds the case open.
    c = _joined_case("2026-09-04T11:00:01Z")
    produce(c, POST_BUILD_PROOF, "post_build_proof", PostBuildProof("conformant", (), 0, "t"))
    derive(c, "obligations", lambda _: tuple(Obligation(o, "satisfied") for o in E3_OBLIGATION_IDS))
    if not governed_resolution(c) or derive_case_status(c) != "closed":
        fails.append("conformant proof + every obligation satisfied must resolve -> closed")
    derive(c, "obligations", lambda _: (Obligation(E3_OBLIGATION_IDS[0], "satisfied"), Obligation(E3_OBLIGATION_IDS[1], "unsatisfied")))
    if governed_resolution(c):
        fails.append("P11b (pure rule) FALSIFIED: resolved with an unsatisfied obligation")
    if derive_case_status(c) != "reopened":
        fails.append(f"conformant proof + unsatisfied obligation -> reopened, got {derive_case_status(c)!r}")
    derive(c, "obligations", lambda _: ())
    if governed_resolution(c):
        fails.append("an EMPTY obligation vector is not 'every obligation satisfied' (O-5)")
    # (c) no proof at all: a successful result alone is never closed, whatever the obligations say
    c2 = _joined_case("2026-09-04T11:00:02Z")
    derive(c2, "obligations", lambda _: tuple(Obligation(o, "satisfied") for o in E3_OBLIGATION_IDS))
    produce(c2, BUILD_ADAPTER, "execution_result", ExecutionResult("x@y#execution_intent", "success", (), ()))
    if governed_resolution(c2) or derive_case_status(c2) == "closed":
        fails.append("P11b FALSIFIED: closed (or resolved) with no post-build proof standing")
    if derive_case_status(c2) != "awaiting_post_build_proof":
        fails.append(f"a result without a proof awaits the proof: {derive_case_status(c2)!r}")
    return fails


# --------------------------------------------------------------------------
# E9 — the conformant real e3 case closes, persists, and refuses a second proof
# --------------------------------------------------------------------------


def check_e9_conformant_real_e3_closes_persists_and_refuses_a_second_proof() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        c = _joined_case()
        with CaseStore(d / "c.sqlite", clock=lambda: "t") as s:
            case, _ = _with_result(s, c)
            _, cp_result = s.latest(case.case_id)
            acts_before = len(case.revalidation_log)
            proof = prove(s, case, recorded_at="t9")
            if proof.verdict != "conformant" or proof.invalidated != ():
                fails.append(f"the real e3 case on an unchanged basis must be conformant: {proof}")
            if case.post_build_proof != proof:
                fails.append("the proof was not produced onto the case")
            if case.case_status != "closed" or not governed_resolution(case):
                fails.append(f"conformant + obligations satisfied -> closed, got {case.case_status!r}")
            if _status(case) != {o: "satisfied" for o in E3_OBLIGATION_IDS}:
                fails.append(f"obligations re-derived on the re-established basis: {_status(case)}")
            if len(case.revalidation_log) != acts_before + 1 or proof.revalidation_act != len(case.revalidation_log) - 1:
                fails.append("E9 performed exactly one fresh act through the boundary and the proof indexes it")
            entry = case.revalidation_log[proof.revalidation_act]
            if entry.recorded_at != "t9" or entry.divergence_detected:
                fails.append(f"the E9 entry: {entry}")
            if _marks(case) or _marks(case, "basis_divergence"):
                fails.append(f"a conformant proof marks nothing: {case.invalidation_marks}")
            # persisted at a NEW checkpoint; the prior progression stays readable (FINDING 4, third write at END)
            latest, cp_proof = s.latest(case.case_id)
            if cp_proof == cp_result or latest.post_build_proof != proof or latest.case_status != "closed":
                fails.append("the proof was not persisted at a new checkpoint")
            at_result = s.case_at(case.case_id, cp_result)
            if at_result.post_build_proof is not None or at_result.case_status != "awaiting_post_build_proof":
                fails.append("the checkpoint before the proof must still read as it was")
            if s.pending(case.case_id) is not None:
                fails.append("no gate may be pending after the proof")
            # a second proof is refused BEFORE any write: the log does not grow
            r = _expect(lambda: prove(s, case, recorded_at="t10"), PostBuildProofError)
            if r or len(case.revalidation_log) != acts_before + 1:
                fails.append(f"second proof: {r or 'performed a fresh act before refusing'}")
        with CaseStore(d / "c.sqlite") as s2:  # a fresh store, the same file
            again, _ = s2.latest(case.case_id)
            if again.case_status != "closed" or again.post_build_proof != proof or not governed_resolution(again):
                fails.append("a fresh store does not read the closed case")
    return fails


# --------------------------------------------------------------------------
# §3.3 — a FAILED execution names the remediation assumption; obligations alone do not close
# --------------------------------------------------------------------------


def check_failed_execution_names_the_remediation_assumption_and_does_not_close() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "f.sqlite", clock=lambda: "t") as s:
        c = _joined_case()
        case, _ = _with_result(s, c, status="failure")
        proof = prove(s, case, recorded_at="t9")
        if proof.verdict != "failed" or [(i.kind, i.subject) for i in proof.invalidated] != [("remediation_assumption", "execution_intent")]:
            fails.append(f"a failure report names the remediation assumption (the intent): {proof.invalidated}")
        if _status(case) != {o: "satisfied" for o in E3_OBLIGATION_IDS}:
            fails.append("on an unchanged basis the obligations stay satisfied — it is the PROOF that holds the case open")
        if case.case_status != "reopened" or governed_resolution(case):
            fails.append(f"failed proof -> reopened, got {case.case_status!r}")
        if _marks(case) != ["execution_intent"] or _marks(case, "basis_divergence"):
            fails.append(f"exactly one mark, on the intent: {case.invalidation_marks}")
        # a cited artifact that does not resolve is the same kind: the intent did not produce what it claims
        c2 = _joined_case("2026-09-04T11:00:03Z")
        case2, _ = _with_result(s, c2, status="success", artifacts=("docs/80-adrs/ADR-0xx.md",), evidence=(f"{REAL_ARTIFACT}#1-3",))
        proof2 = prove(s, case2, recorded_at="t9")
        if [(i.kind, i.subject) for i in proof2.invalidated] != [("remediation_assumption", "execution_intent")] or "ADR-0xx" not in proof2.invalidated[0].detail:
            fails.append(f"a missing artifact names the remediation assumption BY the artifact: {proof2.invalidated}")
        if case2.case_status == "closed":
            fails.append("P11b FALSIFIED: closed on a successful status whose artifact does not exist")
    return fails


# --------------------------------------------------------------------------
# Q8 / item 3 — claims: the finding, the contradiction derived from it, its dependents — and nothing else
# --------------------------------------------------------------------------


def check_claim_invalidation_marks_the_finding_its_contradiction_and_dependents_only() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "k.sqlite", clock=lambda: "t") as s:
        c = _joined_case()
        case, _ = _with_result(s, c)
        n_findings, n_marks = len(case.capability_findings), len(case.contradiction_marks)
        i_site = _index_of(case, "site_observer@mint_points_rpc", "theo_computation_site")
        i_loc = _index_of(case, "evidence_locator", "observed_competing_sites/mint_points_rpc")
        with patch.object(sb, "semantic_mediation", _dropped_site):
            proof = prove(s, case, recorded_at="t9")
        claims = [(i.kind, i.subject) for i in proof.invalidated if i.kind == "claim"]
        if claims != [("claim", finding_ref(i_site)), ("claim", finding_ref(i_loc))]:
            fails.append(f"exactly the two claims about the dropped site, in case order: {claims}")
        if any(i.kind == "evidence_dependency" for i in proof.invalidated):
            fails.append("no evidence dependency vanished here")
        # the map: those two findings, the ONE contradiction mark they are part of, and the dependent chain
        j = next((j for j, cm in enumerate(case.contradiction_marks) if case.capability_findings[i_site].merge_key in cm.finding_keys), None)
        if j is None:
            return ["precondition: the site_observer claim is part of no contradiction mark"]
        expected = {finding_ref(i_site), finding_ref(i_loc), f"contradiction_marks[{j}]", "obligations", "convergence", "execution_intent"}
        got = set(_marks(case))
        if got != expected:
            fails.append(f"post_build_proof marks: got {sorted(got)}, expected {sorted(expected)}")
        unaffected = {finding_ref(i) for i in range(n_findings)} - {finding_ref(i_site), finding_ref(i_loc)}
        if got & unaffected:
            fails.append(f"P2 hazard: unaffected findings marked {sorted(got & unaffected)}")
        if any(t.startswith("human_gate_decisions") for t in _marks(case)):
            fails.append("the proof does not mark the human's decision (that is the basis path's, §C.3)")
        if len(set(_marks(case))) != len(_marks(case)):
            fails.append("a target was marked twice by one proof")
        # non-destructive: the superseded lawful path is all still there
        if len(case.capability_findings) != n_findings or len(case.contradiction_marks) != n_marks or case.execution_intent is None:
            fails.append("the lawful path was rolled back or overwritten (P10 hazard)")
        if case.case_status != "reopened":
            fails.append(f"status {case.case_status!r}")
        # the map is a PURE function: re-deriving on the same case adds nothing (derive's probe agrees)
        before = case.invalidation_marks
        if derive(case, "invalidation_marks", derive_proof_marks) != before:
            fails.append("derive_proof_marks is not idempotent over an already-marked case")
        # and on a case with no proof it returns the marks unchanged
        c0 = _joined_case("2026-09-04T11:00:04Z")
        if derive_proof_marks(c0) != c0.invalidation_marks:
            fails.append("no proof -> no marks")
    return fails


# --------------------------------------------------------------------------
# Q8 — evidence dependency: ONE ref stops resolving; ONE finding is named; no contradiction, no chain
# --------------------------------------------------------------------------


def check_evidence_dependency_names_one_ref_and_leaves_every_other_finding_unmarked() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        # a partial copy of the repository: every file the case cites, plus the artifact, MINUS one
        root = d / "repo"
        c = _joined_case()
        cited = {ref.partition("#")[0] for f in c.capability_findings for ref in f.evidence_refs} | {REAL_ARTIFACT}
        if WITHHELD not in cited:
            return [f"precondition: the real e3 case no longer cites {WITHHELD}"]
        for rel in cited - {WITHHELD}:
            dst = root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(jn.REPO_ROOT / rel, dst)
        i_dep = next(i for i, f in enumerate(c.capability_findings) if any(r.startswith(WITHHELD) for r in f.evidence_refs))
        with CaseStore(d / "e.sqlite", clock=lambda: "t") as s:
            case, _ = _with_result(s, c)
            with patch.object(jn, "REPO_ROOT", root):
                proof = prove(s, case, recorded_at="t9")
            named = [(i.kind, i.subject) for i in proof.invalidated]
            if named != [("evidence_dependency", evidence_ref(i_dep, 0))]:
                fails.append(f"exactly one evidence dependency, addressed to the ref: {named}")
            if proof.invalidated and WITHHELD not in proof.invalidated[0].detail:
                fails.append("the detail names the ref that stopped resolving")
            if _marks(case) != [finding_ref(i_dep)]:
                fails.append(f"one finding marked and NO chain (it is part of no contradiction): {_marks(case)}")
            if case.case_status != "reopened" or governed_resolution(case):
                fails.append(f"status {case.case_status!r}")
            if _status(case) != {o: "satisfied" for o in E3_OBLIGATION_IDS}:
                fails.append("obligations untouched by an evidence dependency outside the contradiction")
        # the SAME case with the FULL repository is conformant — the fixture, not the code, made the difference
        c2 = _joined_case("2026-09-04T11:00:05Z")
        with CaseStore(d / "e2.sqlite", clock=lambda: "t") as s:
            case2, _ = _with_result(s, c2)
            if prove(s, case2, recorded_at="t9").verdict != "conformant":
                fails.append("control: the same case against the real repository must be conformant")
    return fails


# --------------------------------------------------------------------------
# Refusals precede every write; a failed Lane 1 envelope writes nothing
# --------------------------------------------------------------------------


def check_refusals_precede_any_write_and_a_failed_envelope_writes_nothing() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d, CaseStore(d / "r.sqlite", clock=lambda: "t") as s:
        c = _joined_case()
        # blocked BY NAME before a result exists (AC-4) — not merely because there is nothing to prove
        try:
            prove(s, c, recorded_at="t9")
            fails.append("prove before a result did not refuse")
        except PostBuildProofError as e:
            if "blocked" not in str(e) or "execution_result_awaiting_proof" not in str(e):
                fails.append(f"the refusal must name the unsatisfied predicate: {e}")
        if c.post_build_proof is not None or len(c.revalidation_log) != 1:
            fails.append("a refused proof wrote something")
        # eligibility never derived
        bare = open_case(opened_at="2026-09-04T11:00:06Z", opener=CASE_OPENER)
        r = _expect(lambda: prove(s, bare), PostBuildProofError)
        if r:
            fails.append(f"no eligibility: {r}")
        # a failed Lane 1 envelope at E9: nothing written, the case still awaits its proof
        case, _ = _with_result(s, c)
        log_before, marks_before, elig_before = case.revalidation_log, case.invalidation_marks, case.eligibility
        with patch.object(sb, "semantic_mediation", _failed):
            r = _expect(lambda: prove(s, case, recorded_at="t9"), SemanticBoundaryError)
        if r:
            fails.append(f"failed envelope: {r}")
        if case.post_build_proof is not None or case.revalidation_log != log_before or case.invalidation_marks != marks_before:
            fails.append("a failed envelope must leave the case exactly as it was")
        if case.eligibility != elig_before or case.case_status != "awaiting_post_build_proof":
            fails.append("a failed envelope must not progress the case")
        if s.latest(case.case_id)[0].post_build_proof is not None:
            fails.append("a failed envelope persisted something")
        # the write path: the proof is produced ONLY under POST_BUILD_PROOF, never derived, never by another writer
        pf = PostBuildProof("conformant", (), 0, "t")
        r = _expect(lambda: produce(case, BUILD_ADAPTER, "post_build_proof", pf), UnauthorizedWriteError)
        if r:
            fails.append(f"another writer: {r}")
        r = _expect(lambda: derive(case, "post_build_proof", lambda _: pf), UnauthorizedWriteError)
        if r:
            fails.append(f"derive() of a produced field: {r}")
        # the type: a bare `failed` and a named `conformant` cannot be constructed
        r = _expect(lambda: PostBuildProof("failed", (), 0, "t"), ValueError)
        if r:
            fails.append(f"bare failed: {r}")
        r = _expect(lambda: PostBuildProof("conformant", (Invalidation("claim", "capability_findings[0]", "x"),), 0, "t"), ValueError)
        if r:
            fails.append(f"named conformant: {r}")
        # the marks rule cannot replace: a destructive rule is refused at the write path
        r = _expect(lambda: derive(case, "invalidation_marks", lambda _: ()), WriteRuleViolation)
        if r and case.invalidation_marks:
            fails.append(f"destructive marks rule: {r}")
    return fails


# --------------------------------------------------------------------------
# P11a-ii — smallness, purity, import surface, one producer, no status term
# --------------------------------------------------------------------------


def check_smallness_purity_import_surface_and_no_status_term() -> list[str]:
    fails: list[str] = []
    tree = ast.parse(PBP_PY.read_text(encoding="utf-8"))
    classes = {n.name for n in tree.body if isinstance(n, ast.ClassDef)}
    if classes != {"PostBuildProofError"}:
        fails.append(f"post_build_proof.py defines {sorted(classes)}; expected exactly the one exception (P11a-ii)")
    for ln, n in _calls(tree):
        if n in ("sorted", "sort", "max", "min", "rank", "score"):
            fails.append(f"post_build_proof.py:{ln} calls {n}() (AC-15)")
        if n in ("update_state", "invoke", "get_state", "get_state_history", "compile", "interrupt", "get_tuple"):
            fails.append(f"post_build_proof.py:{ln} touches the runtime directly ({n}) — mechanics live in the store")
        if n in ("semantic_mediation", "mediate", "query_governance", "evaluate_seam", "get_evidence"):
            fails.append(f"post_build_proof.py:{ln} reaches Lane 1 on its own ({n}) — AC-2 / DEC-097-7")
    src = PBP_PY.read_text(encoding="utf-8")
    if "object.__setattr__" in src:
        fails.append("post_build_proof.py bypasses the write path (T3)")
    roots = _import_roots(tree) - set(sys.stdlib_module_names)
    if roots != {"lane2"}:
        fails.append(f"post_build_proof.py imports {sorted(roots)} — lane2 + stdlib only")
    for n in ast.walk(tree):
        if isinstance(n, (ast.Import, ast.ImportFrom)):
            mods = [a.name for a in n.names] if isinstance(n, ast.Import) else [n.module or ""]
            if any(m.split(".")[0] in ("os", "getpass", "pwd", "socket", "subprocess", "pathlib", "langgraph", "sgsl") for m in mods):
                fails.append(f"post_build_proof.py:{n.lineno} imports {mods}")
    names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    if any("register" in x or "resolve" in x or "rank" in x for x in names):
        fails.append(f"a registry/resolution/ranking function: {sorted(names)}")
    for bad in ("getlogin", "getuser", "USER", "git config"):
        if bad in src:
            fails.append(f"names an ambient principal ({bad})")
    # ONE producer of post_build_proof across lane2/*.py, and it is produce(), under POST_BUILD_PROOF
    sites: list[str] = []
    for path in sorted(LANE2.glob("*.py")):
        t = ast.parse(path.read_text(encoding="utf-8"))
        for n in ast.walk(t):
            if isinstance(n, ast.Call) and any(isinstance(a, ast.Constant) and a.value == "post_build_proof" for a in n.args):
                f = n.func
                name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
                if name in ("produce", "derive", "append", "project"):
                    sites.append(f"{path.name}:{n.lineno}:{name}:{ast.unparse(n.args[1]) if len(n.args) > 1 else '?'}")
    if len(sites) != 1 or not sites[0].startswith("post_build_proof.py:") or ":produce:POST_BUILD_PROOF" not in sites[0]:
        fails.append(f"post_build_proof must be produce()d at exactly one site under POST_BUILD_PROOF: {sites}")
    # `execution_result.status` is read at exactly ONE site in lane2 (the proof's own consumption) — and NEVER in a status rule
    status_reads: list[str] = []
    for path in sorted(LANE2.glob("*.py")):
        t = ast.parse(path.read_text(encoding="utf-8"))
        for fn in (n for n in ast.walk(t) if isinstance(n, ast.FunctionDef)):
            for n in ast.walk(fn):
                if isinstance(n, ast.Attribute) and n.attr == "status" and isinstance(n.value, ast.Name) and n.value.id in ("result", "execution_result"):
                    status_reads.append(f"{path.name}:{fn.name}")
                if isinstance(n, ast.Attribute) and n.attr == "status" and isinstance(n.value, ast.Attribute) and n.value.attr == "execution_result":
                    status_reads.append(f"{path.name}:{fn.name}")
    if status_reads != ["post_build_proof.py:_invalidations"]:
        fails.append(f"execution status is consumed by the proof and nowhere else: {status_reads}")
    hg = ast.parse(HUMAN_GATE_PY.read_text(encoding="utf-8"))
    for name in ("governed_resolution", "derive_case_status"):
        fn = _fn(hg, name)
        if fn is None:
            fails.append(f"human_gate.{name} missing")
            continue
        for n in ast.walk(fn):
            if isinstance(n, ast.Attribute) and n.attr == "status" and isinstance(n.value, ast.Attribute) and n.value.attr == "execution_result":
                fails.append(f"human_gate.{name} reads execution_result.status (T7)")
    gr = _fn(hg, "governed_resolution")
    if gr is not None and any(isinstance(n, ast.Attribute) and n.attr == "execution_result" for n in ast.walk(gr)):
        fails.append("governed_resolution names execution_result at all — execution status is not a term of resolution")
    # `closed` is returned in exactly one place, guarded by governed_resolution
    closed_returns = [n for n in ast.walk(hg) if isinstance(n, ast.Constant) and n.value == "closed"]
    if len(closed_returns) != 1:
        fails.append(f"'closed' appears {len(closed_returns)} times in human_gate.py; expected once, inside derive_case_status")
    # the three kinds are a closed literal on the type, and the proof's detectors name only those
    kinds = {n.value for n in ast.walk(ast.parse(PBP_PY.read_text(encoding="utf-8"))) if isinstance(n, ast.Constant) and n.value in ("claim", "evidence_dependency", "remediation_assumption")}
    if kinds != {"claim", "evidence_dependency", "remediation_assumption"}:
        fails.append(f"kinds named by the proof: {sorted(kinds)}")
    # nothing here re-declared a capability set or an obligation set
    if hasattr(pbp, "E3_CAPABILITY_SET") or hasattr(pbp, "E3_OBLIGATIONS") and pbp.E3_OBLIGATIONS is not __import__("lane2.convergence", fromlist=["E3_OBLIGATIONS"]).E3_OBLIGATIONS:
        fails.append("a second capability/obligation set")
    # no CLI change: still exactly three subcommands (WS6)
    from lane2.cli import COMMANDS
    if COMMANDS != ("list-pending-gates", "grant-gate", "deny-gate") or "post_build_proof" in (LANE2 / "cli.py").read_text(encoding="utf-8"):
        fails.append(f"CLI changed: {COMMANDS}")
    return fails


# --------------------------------------------------------------------------
# P12 shape — a child process proves; the parent reads the closed case from a fresh store
# --------------------------------------------------------------------------


def _child(argv: list[str]) -> int:
    store = pathlib.Path(argv[0])
    c = _joined_case("2026-09-04T11:00:09Z")
    with CaseStore(store, clock=lambda: "t-child") as s:
        case, _ = _with_result(s, c)
        _, cp_result = s.latest(case.case_id)
        proof = prove(s, case, recorded_at="t9-child")
        print(json.dumps({"case_id": case.case_id, "verdict": proof.verdict, "cp_result": cp_result}))
    return 0


def check_cross_process_prove_then_reread_the_closed_case() -> list[str]:
    fails: list[str] = []
    with _Tmp() as d:
        store = d / "cases.sqlite"
        child = subprocess.run([sys.executable, str(HERE / "test_lane2_post_build_proof.py"), "--child", str(store)], capture_output=True, text=True, cwd=str(HERE))
        if child.returncode != 0:
            return [f"child exit {child.returncode}: {child.stderr[-600:]}"]
        out = json.loads(child.stdout.strip().splitlines()[-1])
        if out["verdict"] != "conformant":
            fails.append(f"child verdict {out['verdict']!r}")
        with CaseStore(store) as s:
            case, cp = s.latest(out["case_id"])
            if case.post_build_proof is None or case.case_status != "closed" or not governed_resolution(case):
                fails.append(f"parent does not read the child's closed case: {case.case_status!r}")
            if case.post_build_proof is not None and case.post_build_proof.recorded_at != "t9-child":
                fails.append("the proof read back is not the one the child produced")
            if cp == out["cp_result"] or s.case_at(case.case_id, out["cp_result"]).post_build_proof is not None:
                fails.append("the pre-proof checkpoint must remain readable, unproved, beside the new one")
            if s.pending(case.case_id) is not None:
                fails.append("a gate is pending on a closed case")
            r = _expect(lambda: prove(s, case), PostBuildProofError)
            if r:
                fails.append(f"a second proof from another process: {r}")
    return fails


CHECKS = [
    ("AC-12/P11b  RUN: success result + unsatisfied obligation -> remains open (real e3 + pure rule)", check_ac12_p11b_negative_case_success_result_unsatisfied_obligation_remains_open),
    ("E9          conformant real e3 closes, persists at END, fresh store reads it, second proof refused", check_e9_conformant_real_e3_closes_persists_and_refuses_a_second_proof),
    ("§3.3        failure / missing artifact name the remediation assumption; obligations alone never close", check_failed_execution_names_the_remediation_assumption_and_does_not_close),
    ("Q8/item 3   claim: the finding, its contradiction, the dependent chain — no unaffected finding", check_claim_invalidation_marks_the_finding_its_contradiction_and_dependents_only),
    ("Q8/item 3   evidence dependency: one ref, one finding, no chain; full repo control is conformant", check_evidence_dependency_names_one_ref_and_leaves_every_other_finding_unmarked),
    ("write path  refusals precede writes; failed envelope writes nothing; one producer; typed proof", check_refusals_precede_any_write_and_a_failed_envelope_writes_nothing),
    ("P11a-ii     smallness, import surface, one producer site, execution status is no status term", check_smallness_purity_import_surface_and_no_status_term),
    ("P12 shape   child proves; parent re-reads the closed case and the pre-proof checkpoint", check_cross_process_prove_then_reread_the_closed_case),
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
    print(f"{'PASS' if not total else 'FAIL'}  test_lane2_post_build_proof.py: {passed}/{len(CHECKS)} checks, {len(total)} failure(s)")
    sys.exit(1 if total else 0)
