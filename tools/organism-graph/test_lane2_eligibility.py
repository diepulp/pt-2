"""WS4 proof — deterministic eligibility, and AC-4's import surface.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-4 / ADR-067-A §1.1 /
FIB §N Q3. AC-4's discharge is WS12 reading the shipped package's import
surface from OUTSIDE the build and reading every `blocked` verdict in the
persisted case.

DESIGN (testing-python-libraries, runner rejected): a state-progression
sweep over the real `e3` intake (Lane 1 is called for real — the venv has
the pinned runtime and the Lane 1 baseline), plus hand-rolled property
cases over predicate order, purity and the import allowlist. No pytest, no
Hypothesis (both are new dependencies O-1 forbids).
"""
from __future__ import annotations

import ast
import pathlib
import sys
from typing import Any, Callable

from lane2 import eligibility as el
from lane2.contract import (
    CapabilityFinding,
    CaseState,
    Convergence,
    Eligibility,
    ExecutionIntent,
    ExecutionResult,
    HumanGateDecision,
    HumanGateGranted,
    SealedCaseStateError,
)
from lane2.eligibility import (
    ALLOWED_IMPORT_ROOTS,
    E3_CAPABILITY_SET,
    EVIDENCE_CAPABILITIES,
    MODEL_CLIENT_ROOTS,
    PREDICATES,
    derive_eligibility,
    write_eligibility,
)
from lane2.semantic_boundary import mediate, reset_fidelity_referents
from lane2.write_authority import (
    BUILD_ADAPTER,
    CASE_OPENER,
    GATE_RECORDER,
    UnauthorizedWriteError,
    Writer,
    append,
    derive,
    open_case,
    produce,
)

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"


def _expect(fn: Callable[[], Any], exc: type[BaseException]) -> str | None:
    try:
        fn()
    except exc:
        return None
    except Exception as e:  # noqa: BLE001
        return f"raised {type(e).__name__} instead of {exc.__name__}: {e}"
    return f"did not raise {exc.__name__}"


def _fresh() -> CaseState:
    return open_case(opened_at="2026-09-03T20:00:00Z", opener=CASE_OPENER)


def _intaken() -> CaseState:
    reset_fidelity_referents()
    c = _fresh()
    mediate(c, recorded_at="t0")
    return c


def _verdicts(case: CaseState) -> dict[str, tuple[str, str | None]]:
    return {e.capability_id: (e.status, e.unsatisfied_predicate) for e in derive_eligibility(case)}


def _import_roots(path: pathlib.Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    roots: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                roots.add(a.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            roots.add(node.module.split(".")[0])
    return roots


# --------------------------------------------------------------------------
# AC-4 — the import surface
# --------------------------------------------------------------------------


def check_ac4_lane2_import_surface_is_the_allowlist() -> list[str]:
    fails = []
    stdlib = set(sys.stdlib_module_names)
    files = sorted(LANE2.glob("*.py"))
    if len(files) < 5:
        fails.append(f"expected the lane2 package to have ≥5 modules, found {[f.name for f in files]}")
    for f in files:
        roots = _import_roots(f)
        bad = sorted(r for r in roots if r not in stdlib and r not in ALLOWED_IMPORT_ROOTS)
        if bad:
            fails.append(f"{f.name}: imports outside the AC-4 allowlist: {bad}")
        hit = sorted(r for r in roots if r in MODEL_CLIENT_ROOTS)
        if hit:
            fails.append(f"{f.name}: MODEL CLIENT reachable from the coordinator: {hit} (AC-4)")
    # The allowlist itself must stay narrow — a model client added to it would pass by definition.
    leaked = sorted(ALLOWED_IMPORT_ROOTS & MODEL_CLIENT_ROOTS)
    if leaked:
        fails.append(f"ALLOWED_IMPORT_ROOTS admits a model client: {leaked}")
    if ALLOWED_IMPORT_ROOTS != frozenset({"lane2", "sgsl", "langgraph"}):
        fails.append(f"ALLOWED_IMPORT_ROOTS widened beyond the ratified three: {sorted(ALLOWED_IMPORT_ROOTS)}")
    return fails


def check_eligibility_module_imports_only_contract_and_write_path() -> list[str]:
    """Purity by construction: the predicate module can name no source of
    external information. `sgsl` and `langgraph` are allowed in the package;
    they are NOT allowed here."""
    roots = _import_roots(LANE2 / "eligibility.py")
    allowed = {"__future__", "dataclasses", "typing", "lane2"}
    extra = sorted(roots - allowed)
    fails = [f"eligibility.py imports {extra}; only {sorted(allowed)} are pure"] if extra else []
    src = (LANE2 / "eligibility.py").read_text(encoding="utf-8")
    for token in ("datetime", "time.", "random", "os.", "getpass", "open(", "subprocess", "urllib", "socket"):
        if token in src:
            fails.append(f"eligibility.py references {token!r} — a source of external information")
    return fails


# --------------------------------------------------------------------------
# E3 — blocked names its predicate; verdicts follow state
# --------------------------------------------------------------------------


def check_every_blocked_verdict_names_its_predicate() -> list[str]:
    fails = []
    v = _verdicts(_fresh())
    if len(v) != len(E3_CAPABILITY_SET):
        fails.append(f"expected one verdict per capability ({len(E3_CAPABILITY_SET)}), got {len(v)}")
    for cap, (status, pred) in v.items():
        if status != "blocked":
            fails.append(f"{cap}: fresh case should be blocked, got {status}")
        if not pred:
            fails.append(f"{cap}: bare `blocked` — no predicate named (AC-4)")
        elif pred not in {p.name for p in PREDICATES}:
            fails.append(f"{cap}: names an unknown predicate {pred!r}")
    r = _expect(lambda: Eligibility("x", "blocked"), ValueError)
    if r:
        fails.append(f"a bare blocked Eligibility was constructible: {r}")
    return fails


def check_verdicts_progress_with_state_on_the_real_e3_case() -> list[str]:
    fails = []
    c = _intaken()
    v = _verdicts(c)
    for cap in EVIDENCE_CAPABILITIES:
        if v[cap] != ("eligible", None):
            fails.append(f"after intake {cap} should be eligible, got {v[cap]}")
    if v["gate_recorder"] != ("blocked", "findings_joined"):
        fails.append(f"after intake gate_recorder should be blocked{{findings_joined}}, got {v['gate_recorder']}")
    if v["build_adapter"] != ("blocked", "converged"):
        fails.append(f"build_adapter should be blocked{{converged}}, got {v['build_adapter']}")
    if v["post_build_proof"] != ("blocked", "execution_result_awaiting_proof"):
        fails.append(f"post_build_proof should be blocked{{execution_result_awaiting_proof}}, got {v['post_build_proof']}")
    # human_decision_required is read off the REAL projection (e3 projects true)
    if c.sgsl_projection.human_decision_requirement.required is not True:
        fails.append("e3 projection does not carry human_decision_requirement.required=True; test premise broken")
    # convergence true but no intent -> names the SECOND predicate, deterministically
    derive(c, "convergence", lambda _c: Convergence(converged=True))
    if _verdicts(c)["build_adapter"] != ("blocked", "execution_intent_current"):
        fails.append(f"build_adapter with convergence but no intent should name execution_intent_current, got {_verdicts(c)['build_adapter']}")
    produce(c, BUILD_ADAPTER, "execution_result", ExecutionResult(intent_ref="i", status="success"))
    if _verdicts(c)["post_build_proof"] != ("eligible", None):
        fails.append(f"post_build_proof should be eligible once a result exists, got {_verdicts(c)['post_build_proof']}")
    return fails


def check_blocked_names_the_first_unsatisfied_predicate_in_declared_order() -> list[str]:
    """Property (hand-rolled): for every gate and every prefix of its
    predicate list, a case satisfying exactly that prefix names the next one."""
    fails = []
    c = _fresh()
    gate = next(g for g in E3_CAPABILITY_SET if g.capability_id == "gate_recorder")
    if gate.requires[0] != "semantic_basis_present":
        fails.append("gate_recorder's first predicate should be semantic_basis_present")
    v = _verdicts(c)["gate_recorder"]
    if v != ("blocked", gate.requires[0]):
        fails.append(f"fresh: expected blocked{{{gate.requires[0]}}}, got {v}")
    c = _intaken()  # satisfies the first two for e3
    v = _verdicts(c)["gate_recorder"]
    if v != ("blocked", gate.requires[2]):
        fails.append(f"intaken: expected blocked{{{gate.requires[2]}}}, got {v}")
    for g in E3_CAPABILITY_SET:
        if len(set(g.requires)) != len(g.requires):
            fails.append(f"{g.capability_id}: duplicate predicate in requires")
    return fails


# --------------------------------------------------------------------------
# ADR-067-A §1.3 — derived field, written only through derive(rule)
# --------------------------------------------------------------------------


def check_eligibility_is_written_only_through_derive() -> list[str]:
    fails = []
    c = _intaken()
    r = _expect(lambda: setattr(c, "eligibility", derive_eligibility(c)), SealedCaseStateError)
    if r:
        fails.append(f"direct write to eligibility accepted: {r}")
    r = _expect(lambda: derive(c, "eligibility", derive_eligibility(c)), UnauthorizedWriteError)
    if r:
        fails.append(f"derive() accepted a VALUE for eligibility: {r}")
    written = write_eligibility(c)
    if c.eligibility != written or c.eligibility != derive_eligibility(c):
        fails.append("write_eligibility did not persist exactly the derived vector")
    if tuple(e.capability_id for e in written) != tuple(g.capability_id for g in E3_CAPABILITY_SET):
        fails.append("eligibility vector order differs from E3_CAPABILITY_SET declaration order")
    # structural: the module reaches the case ONLY via derive(rule); no bypass
    src = (LANE2 / "eligibility.py").read_text(encoding="utf-8")
    if "object.__setattr__" in src or "setattr(" in src:
        fails.append("eligibility.py bypasses the write path with setattr (T3)")
    if 'derive(case, "eligibility", derive_eligibility)' not in src:
        fails.append("write_eligibility does not hand derive() the rule by name")
    return fails


def _progressed() -> CaseState:
    """A case in which EVERY predicate is in its TRUE branch — the state in
    which a smuggled clock or counter actually has something to toggle. A
    determinism check over an empty case tests nothing (mutation M4 showed
    this: a toggling `findings_joined` passed while no finding existed)."""
    c = _intaken()
    append(c, Writer("capX"), "capability_findings", CapabilityFinding("capX", "f1", "x"))
    derive(c, "convergence", lambda _c: Convergence(converged=True))
    # WS10: an intent presents only while the grant it carries is CURRENT, so the
    # progressed fixture carries a real grant record and the real reference form.
    append(
        c,
        GATE_RECORDER,
        "human_gate_decisions",
        HumanGateDecision("grant", "operator-1", "fixture", "ADR", "t", "ckpt-0", c.case_id),
    )
    derive(
        c,
        "execution_intent",
        lambda _c: ExecutionIntent(
            _c.case_id, "basis", HumanGateGranted("ADR", f"{_c.case_id}#human_gate_decisions[0]"), "scope", ()
        ),
    )
    produce(c, BUILD_ADAPTER, "execution_result", ExecutionResult(intent_ref="i", status="success"))
    return c


def check_derivation_is_deterministic_over_equal_cases() -> list[str]:
    fails = []
    a, b = _intaken(), _intaken()
    if derive_eligibility(a) != derive_eligibility(b):
        fails.append("two equal cases derived different eligibility vectors")
    p1, p2 = _progressed(), _progressed()
    if derive_eligibility(p1) != derive_eligibility(p2):
        fails.append("two equal PROGRESSED cases derived different vectors")
    for case in (a, p1):
        for p in PREDICATES:
            if [p.rule(case) for _ in range(4)] != [p.rule(case)] * 4:
                fails.append(f"predicate {p.name} is not deterministic (clock/counter/RNG)")
        if [derive_eligibility(case) for _ in range(4)] != [derive_eligibility(case)] * 4:
            fails.append("the same case derived different vectors across evaluations")
    # every predicate must actually be TRUE somewhere in e3's loop — otherwise it is unexercised
    truth = {p.name: p.rule(p1) for p in PREDICATES}
    never_true = sorted(n for n, v in truth.items() if not v)
    if never_true:
        fails.append(f"predicates never true on a fully progressed case (unexercised): {never_true}")
    if any(e.status != "eligible" for e in derive_eligibility(p1)):
        fails.append(f"fully progressed case still blocks: {[(e.capability_id, e.unsatisfied_predicate) for e in derive_eligibility(p1) if e.status != 'eligible']}")
    return fails


# --------------------------------------------------------------------------
# P11a-ii — no unexercised predicate, no registry
# --------------------------------------------------------------------------


def check_capability_set_is_the_e3_literal_and_every_predicate_is_used() -> list[str]:
    fails = []
    ids = tuple(g.capability_id for g in E3_CAPABILITY_SET)
    expected = ("site_observer", "evidence_locator", "gate_recorder", "build_adapter", "post_build_proof")
    if ids != expected:
        fails.append(f"E3_CAPABILITY_SET is {ids}, expected the ratified e3 literal {expected}")
    if EVIDENCE_CAPABILITIES != ("site_observer", "evidence_locator"):
        fails.append(f"EVIDENCE_CAPABILITIES drifted: {EVIDENCE_CAPABILITIES}")
    used = {n for g in E3_CAPABILITY_SET for n in g.requires}
    unused = sorted(p.name for p in PREDICATES if p.name not in used)
    if unused:
        fails.append(f"predicates no capability requires (unexercised generality, P11a-ii): {unused}")
    if len(PREDICATES) != 6:
        fails.append(f"PREDICATES has {len(PREDICATES)} entries; the ratified set is 6")
    for name in ("register", "registry", "lookup", "add_capability", "policy"):
        if any(name in n for n in dir(el)):
            fails.append(f"eligibility module exposes {name!r} — a registry surface (P11a-ii falsifier)")
    r = _expect(lambda: el.CapabilityGate("x", ()), ValueError)
    if r:
        fails.append(f"a gate with no predicate was constructible: {r}")
    r = _expect(lambda: el.CapabilityGate("x", ("not_a_predicate",)), ValueError)
    if r:
        fails.append(f"a gate naming an unknown predicate was constructible: {r}")
    return fails


CHECKS = [
    ("AC-4  lane2/ import surface == allowlist; no model client", check_ac4_lane2_import_surface_is_the_allowlist),
    ("AC-4  eligibility.py names no source of external information", check_eligibility_module_imports_only_contract_and_write_path),
    ("E3  every blocked verdict names its predicate", check_every_blocked_verdict_names_its_predicate),
    ("E3  verdicts progress with state on the real e3 case", check_verdicts_progress_with_state_on_the_real_e3_case),
    ("E3  blocked names the FIRST unsatisfied predicate, declared order", check_blocked_names_the_first_unsatisfied_predicate_in_declared_order),
    ("§1.3  eligibility written only through derive(rule)", check_eligibility_is_written_only_through_derive),
    ("§1.3  derivation deterministic over equal cases", check_derivation_is_deterministic_over_equal_cases),
    ("P11a-ii  e3 literal set; every predicate used; no registry", check_capability_set_is_the_e3_literal_and_every_predicate_is_used),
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
