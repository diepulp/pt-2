"""WS5 proof — real fan-out/join, contradiction preserved, observation independent.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite
this module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-6 / AC-15 / oracle P3
/ P7. Under oracle rule 2 these are NOT the discharge: P3 is discharged at
WS12 by reading the PERSISTED case and seeing the contradiction, the missing
evidence and the competing sites as explicit entries; P7 by comparing the
persisted competing-site order against the source.

DESIGN (testing-python-libraries, primary; runner rejected): the real `e3`
case is intaken (Lane 1 called for real), eligibility derived, and the
fan-out/join run ON THE PINNED RUNTIME. Hand-rolled property cases cover
the union rule (dedup never occurs) and the contradiction rule. The
dropped-branch case patches the module's own `_execute` with stdlib
`unittest.mock.patch.object` — the same technique WS2's tests use for the
call site — so the drop is injected below the join, where a real defect
would sit.
"""
from __future__ import annotations

import ast
import pathlib
import sys
from typing import Any, Callable
from unittest.mock import patch

from sgsl.assembler import semantic_mediation as _real_lane1_call

from lane2 import join as jn
from lane2.contract import CapabilityFinding, CaseState, ContradictionMark, SealedCaseStateError
from lane2.eligibility import write_eligibility
from lane2.join import JoinError, derive_contradiction_marks, fan_out_and_join, plan_fan_out
from lane2.semantic_boundary import E3_SUBJECT, mediate, reset_fidelity_referents
from lane2.write_authority import CASE_OPENER, Writer, WriteRuleViolation, append, derive, open_case

HERE = pathlib.Path(__file__).parent
JOIN_PY = HERE / "lane2" / "join.py"


def _expect(fn: Callable[[], Any], exc: type[BaseException]) -> str | None:
    try:
        fn()
    except exc:
        return None
    except Exception as e:  # noqa: BLE001
        return f"raised {type(e).__name__} instead of {exc.__name__}: {e}"
    return f"did not raise {exc.__name__}"


def _ready_case() -> CaseState:
    """Real e3: open -> intake (Lane 1) -> eligibility. Ready for E4."""
    reset_fidelity_referents()
    c = open_case(opened_at="2026-09-03T20:00:00Z", opener=CASE_OPENER)
    mediate(c, recorded_at="t0")
    write_eligibility(c)
    return c


def _synthetic(findings: list[tuple[str, str, str]]) -> CaseState:
    """A case carrying only the given (capability, finding_id, body) entries,
    appended through the write path."""
    c = open_case(opened_at="2026-09-03T21:00:00Z", opener=CASE_OPENER)
    for cap, fid, body in findings:
        append(c, Writer(cap), "capability_findings", CapabilityFinding(cap, fid, body))
    return c


# --------------------------------------------------------------------------
# AC-6 / P3 — a real fan-out/join on the pinned runtime
# --------------------------------------------------------------------------


def check_real_fan_out_join_keeps_every_branch() -> list[str]:
    fails = []
    c = _ready_case()
    plan = plan_fan_out(c)
    sites = c.sgsl_projection.authority_state.authority_site_facts["observed_competing_sites"]
    n_sites, n_findings = len(sites), len(c.sgsl_projection.findings)
    if n_sites < 2:
        fails.append(f"e3 premise broken: expected ≥2 competing sites, got {n_sites}")
    if len(plan) != n_sites + n_findings:
        fails.append(f"plan has {len(plan)} branches, expected {n_sites} sites + {n_findings} findings")
    joined = fan_out_and_join(c)
    if len(joined) != len(plan):
        fails.append(f"joined {len(joined)} findings from {len(plan)} branches — a branch was dropped (P3)")
    if c.capability_findings != joined:
        fails.append("case.capability_findings is not exactly the joined tuple in branch order")
    keys = [f.merge_key for f in joined]
    if len(set(keys)) != len(keys):
        fails.append(f"duplicate merge keys after join: {keys}")
    kinds = {f.capability_id.split("@")[0] for f in joined}
    if kinds != {"site_observer", "evidence_locator"}:
        fails.append(f"joined findings come from {kinds}, expected both e3 evidence capabilities")
    # independently produced: each site branch's finding names ITS site, in source order
    site_findings = [f for f in joined if f.capability_id.startswith("site_observer@")]
    if [f.capability_id.split("@")[1] for f in site_findings] != [s["site"] for s in sites]:
        fails.append("site_observer findings are not one-per-site in SOURCE order")
    return fails


def check_contradiction_survives_the_join_marked_never_resolved() -> list[str]:
    fails = []
    c = _ready_case()
    fan_out_and_join(c)
    site_keys = [f.merge_key for f in c.capability_findings if f.finding_id == "theo_computation_site"]
    if len(site_keys) < 2:
        fails.append(f"expected ≥2 competing theo_computation_site claims, got {site_keys}")
    marks = c.contradiction_marks
    if len(marks) != 1:
        fails.append(f"expected exactly one contradiction mark for e3 (the two theo sites), got {len(marks)}")
    elif tuple(marks[0].finding_keys) != tuple(site_keys):
        fails.append(f"mark keys {marks[0].finding_keys} != the site findings {site_keys} in case order")
    # both contradictory findings are still present and untouched
    if len([f for f in c.capability_findings if f.merge_key in site_keys]) != len(site_keys):
        fails.append("a contradictory finding was dropped or merged (P3 falsifier)")
    # never resolved: re-deriving yields the same mark; no resolver exists in the package
    if derive(c, "contradiction_marks", derive_contradiction_marks) != marks:
        fails.append("re-deriving contradiction_marks changed them — derivation is not pure")
    resolvers = [n for n in dir(jn) if "resolve" in n.lower() or "settle" in n.lower() or "adjudicat" in n.lower()]
    if resolvers:
        fails.append(f"join module exposes a resolver: {resolvers}")
    if c.contradiction_marks != derive_contradiction_marks(c):
        fails.append("persisted marks differ from the pure derivation")
    return fails


def check_missing_evidence_survives_as_explicit_entries() -> list[str]:
    fails = []
    c = _ready_case()
    empty = [f for f in c.sgsl_projection.findings if not f.bound_evidence]
    if not empty:
        fails.append("e3 premise broken: expected ≥1 Lane 1 finding with empty bound_evidence")
    fan_out_and_join(c)
    for lf in empty:
        fid = f"{lf.source}/{lf.focus_ref}"
        hit = [f for f in c.capability_findings if f.capability_id == "evidence_locator" and f.finding_id == fid]
        if len(hit) != 1:
            fails.append(f"no explicit locator entry for evidence-less finding {fid}")
        elif hit[0].body != "no evidence cited" or hit[0].evidence_refs:
            fails.append(f"{fid}: missing evidence not stated explicitly: {hit[0]}")
    present = [f for f in c.capability_findings if f.capability_id == "evidence_locator" and f.evidence_refs]
    if not present:
        fails.append("no locator entry resolved any evidence — the repo read did not happen")
    return fails


def check_dropped_branch_is_refused_not_silently_joined() -> list[str]:
    fails = []
    c = _ready_case()
    before = (c.capability_findings, c.contradiction_marks)
    real = jn._execute

    def _drop_branch_1(branch):  # the second site observer vanishes
        return None if branch.index == 1 else real(branch)

    with patch.object(jn, "_execute", _drop_branch_1):
        r = _expect(lambda: fan_out_and_join(c), JoinError)
    if r:
        fails.append(f"a dropped branch was silently joined: {r}")
    if (c.capability_findings, c.contradiction_marks) != before:
        fails.append("a failed join wrote to the case (must write nothing)")
    # a branch that raises also aborts the whole join with nothing written
    def _raise_branch_0(branch):
        if branch.index == 0:
            raise RuntimeError("capability failed")
        return real(branch)

    # the capability's OWN error must propagate — not be swallowed into a
    # JoinError (a RuntimeError subclass; mutation M17 showed `except
    # Exception: finding = None` satisfied a loose isinstance check)
    with patch.object(jn, "_execute", _raise_branch_0):
        try:
            fan_out_and_join(c)
            fails.append("a raising branch did not abort the join")
        except JoinError as e:
            fails.append(f"branch error was swallowed into JoinError ({e}); the capability's error must propagate")
        except RuntimeError as e:
            if "capability failed" not in str(e):
                fails.append(f"unexpected error propagated: {e}")
        except Exception as e:  # noqa: BLE001
            fails.append(f"branch error re-wrapped as {type(e).__name__}: {e}")
    if (c.capability_findings, c.contradiction_marks) != before:
        fails.append("a raising branch left writes behind")
    return fails


def check_fan_out_requires_eligibility_and_skips_blocked_capabilities() -> list[str]:
    fails = []
    reset_fidelity_referents()
    c = open_case(opened_at="2026-09-03T20:00:00Z", opener=CASE_OPENER)
    mediate(c, recorded_at="t0")
    r = _expect(lambda: plan_fan_out(c), JoinError)
    if r:
        fails.append(f"fan-out planned before eligibility was derived (E3 precedes E4): {r}")
    write_eligibility(c)
    full = plan_fan_out(c)
    # a blocked capability dispatches nothing — its verdict stays explicit
    blocked = tuple(
        e if e.capability_id != "site_observer" else type(e)("site_observer", "blocked", "semantic_basis_present")
        for e in c.eligibility
    )
    derive(c, "eligibility", lambda _c: blocked)
    partial = plan_fan_out(c)
    if any(b.capability_id == "site_observer" for b in partial):
        fails.append("a BLOCKED capability was dispatched")
    if len(partial) != len(full) - len([b for b in full if b.capability_id == "site_observer"]):
        fails.append("blocking one capability changed the other capability's branches")
    if plan_fan_out(c) != partial:
        fails.append("plan_fan_out is not deterministic over the same case")
    return fails


# --------------------------------------------------------------------------
# §N Q5 — the union rule and the contradiction rule (hand-rolled properties)
# --------------------------------------------------------------------------


def check_union_never_deduplicates_across_capabilities() -> list[str]:
    fails = []
    cases = [
        [("capA", "f1", "same"), ("capB", "f1", "same")],                       # corroboration
        [("capA", "f1", "x"), ("capB", "f1", "y"), ("capC", "f1", "x")],        # contested
        [("capA", "f1", "x"), ("capA", "f2", "x"), ("capB", "f3", "x")],        # disjoint ids
        [("capA", "f1", "x")] + [(f"cap{i}", "f1", "x") for i in range(2, 9)],  # 8-way corroboration
    ]
    for entries in cases:
        c = _synthetic(entries)
        if len(c.capability_findings) != len({(cap, fid) for cap, fid, _ in entries}):
            fails.append(f"union size wrong for {entries}: {len(c.capability_findings)}")
        if [f.merge_key for f in c.capability_findings] != [(cap, fid) for cap, fid, _ in entries]:
            fails.append(f"union reordered entries for {entries}")
    # the same capability re-issuing the same key IS refused (append-only, never re-issued in place)
    c = _synthetic([("capA", "f1", "x")])
    r = _expect(
        lambda: append(c, Writer("capA"), "capability_findings", CapabilityFinding("capA", "f1", "y")),
        WriteRuleViolation,
    )
    if r:
        fails.append(f"same-capability duplicate key admitted: {r}")
    return fails


def check_contradiction_rule_marks_disagreement_and_only_disagreement() -> list[str]:
    fails = []
    table: list[tuple[list[tuple[str, str, str]], int, str]] = [
        ([("capA", "f1", "same"), ("capB", "f1", "same")], 0, "corroboration is not a contradiction"),
        ([("capA", "f1", "x"), ("capB", "f1", "y")], 1, "two capabilities, two bodies"),
        ([("capA", "f1", "x"), ("capA", "f2", "y")], 0, "one capability, different ids"),
        ([("capA", "f1", "x"), ("capB", "f2", "y")], 0, "different ids never contradict"),
        ([("capA", "f1", "x"), ("capB", "f1", "y"), ("capC", "f1", "x")], 1, "three-way, one id -> one mark"),
        ([("capA", "f1", "x"), ("capB", "f1", "y"), ("capA", "f2", "p"), ("capB", "f2", "q")], 2, "two contested ids -> two marks"),
        ([], 0, "no findings, no marks"),
    ]
    for entries, expected, why in table:
        c = _synthetic(entries)
        marks = derive_contradiction_marks(c)
        if len(marks) != expected:
            fails.append(f"{why}: expected {expected} mark(s), got {len(marks)} for {entries}")
        for m in marks:
            if not isinstance(m, ContradictionMark):
                fails.append(f"{why}: non-ContradictionMark {m!r}")
            keys_in_case = [f.merge_key for f in c.capability_findings if f.merge_key in m.finding_keys]
            if list(m.finding_keys) != keys_in_case:
                fails.append(f"{why}: mark keys not in case order: {m.finding_keys}")
            if len({k[0] for k in m.finding_keys}) < 2:
                fails.append(f"{why}: a mark over a single capability: {m.finding_keys}")
        if derive_contradiction_marks(c) != marks:
            fails.append(f"{why}: derivation not deterministic")
    return fails


# --------------------------------------------------------------------------
# AC-15 / P7 — observation stayed independent of authority
# --------------------------------------------------------------------------


def check_ac15_competing_sites_untouched_by_the_join() -> list[str]:
    fails = []
    c = _ready_case()
    fan_out_and_join(c)
    fresh = _real_lane1_call(E3_SUBJECT, seam_id="e3")  # INDEPENDENT real call, not the persisted value
    src = fresh.authority_state
    facts = c.sgsl_projection.authority_state.authority_site_facts
    got = [s["site"] for s in facts["observed_competing_sites"]]
    want = [s["site"] for s in src.authority_site_facts["observed_competing_sites"]]
    if got != want:
        fails.append(f"competing-site order {got} != source order {want} (AC-15 / P7)")
    names = c.sgsl_projection.authority_state.projected_field_names()
    if "observation_status" not in names or "authority_status" not in names:
        fails.append(f"observation_status / authority_status not separately present: {names}")
    if c.sgsl_projection.authority_state.observation_status != src.observation_status:
        fails.append("observation_status altered")
    if c.sgsl_projection.authority_state.authority_status != src.authority_status:
        fails.append("authority_status altered")
    if c.sgsl_projection.authority_state.authoritative_site != src.authoritative_site:
        fails.append(f"authoritative_site altered: {c.sgsl_projection.authority_state.authoritative_site!r} vs {src.authoritative_site!r}")
    r = _expect(lambda: setattr(c, "capability_findings", ()), SealedCaseStateError)
    if r:
        fails.append(f"case findings directly writable after join: {r}")
    return fails


def check_join_source_has_no_ranking_and_no_direct_writes() -> list[str]:
    """Structural: the join module contains no sort/rank/score call and never
    assigns to the case except through the write path."""
    fails = []
    tree = ast.parse(JOIN_PY.read_text(encoding="utf-8"))
    banned_calls = {"sorted", "max", "min", "rank", "score"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            name = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
            if name in banned_calls or name == "sort":
                fails.append(f"join.py line {node.lineno}: calls {name}() — ranking/ordering over findings (AC-15)")
            if isinstance(fn, ast.Attribute) and fn.attr == "__setattr__":
                fails.append(f"join.py line {node.lineno}: __setattr__ — bypasses the write path (T3)")
    src = JOIN_PY.read_text(encoding="utf-8")
    for token in ("case.capability_findings =", "case.contradiction_marks =", "object.__setattr__"):
        if token in src:
            fails.append(f"join.py contains {token!r}")
    return fails


CHECKS = [
    ("AC-6/P3  real fan-out/join on the pinned runtime keeps every branch", check_real_fan_out_join_keeps_every_branch),
    ("AC-6/P3  contradiction survives: two entries + one mark, never resolved", check_contradiction_survives_the_join_marked_never_resolved),
    ("AC-6/P3  missing evidence survives as explicit entries", check_missing_evidence_survives_as_explicit_entries),
    ("P3  a dropped or raising branch aborts the join with nothing written", check_dropped_branch_is_refused_not_silently_joined),
    ("E3→E4  fan-out requires eligibility; blocked capabilities dispatch nothing", check_fan_out_requires_eligibility_and_skips_blocked_capabilities),
    ("§N Q5  union keyed by (capability_id, finding_id); no cross-capability dedup", check_union_never_deduplicates_across_capabilities),
    ("§N Q5  contradiction rule marks disagreement, and only disagreement", check_contradiction_rule_marks_disagreement_and_only_disagreement),
    ("AC-15/P7  competing sites, statuses, authoritative_site untouched (vs independent call)", check_ac15_competing_sites_untouched_by_the_join),
    ("AC-15/T3  join.py has no sort/rank/score and no direct write", check_join_source_has_no_ranking_and_no_direct_writes),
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
