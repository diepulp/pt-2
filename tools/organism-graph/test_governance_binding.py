#!/usr/bin/env python3
"""test_governance_binding.py — EXEC-094 WS6 five-state proof + fail-closed harness.

Governed by PRD-094 AC-1/AC-2/AC-3/AC-10, EXEC-094 WS6, SEC-NOTE-ORG-GRAPH-RETROFIT
(C2/C5/C6/C9) and DEC-094-6. Operator-run, local-only: NO CI wiring (FIB §16-deferred).
Nonzero exit on any failure.

WHY THIS FILE EXISTS. WS4 and WS5 proved the POSITIVE direction only — a validator
returning zero errors on well-formed input has demonstrated nothing about its
fail-closed path, and at their phase no deliberately malformed fixture existed to
point it at (DA VER-10). This harness owns the NEGATIVE direction.

DA CONS-4 — REJECTED FOR ITS OWN REASON. Every negative fixture carries an
`expected_error` substring unique to its failure class AND a `max_errors` bound.
Asserting only "exited non-zero with something on stderr" is satisfiable by an
unrelated SyntaxError or KeyError and proves nothing about the predicate under
test. The `max_errors` bound is the second half of the same idea: a fixture that
trips eight checks has not isolated the one it names.

THE EXISTING RUNNER COULD NOT DO THIS. `validate_graph.py --negative` is hardwired
to the single file `negative-test.yaml` with no way to reach `fixtures/negative/*.yaml`.
This module owns that missing iteration.

TEST IDIOM (DA VER-3). Plain script, `raise SystemExit(main())` — matching
test_steward_report.py, test_validate_regression.py and run_golden.py. NOT pytest:
no function here is named `test_*`, `pytest` is absent from requirements.txt, and
`pytest -q` against this directory returns rc=5 unconditionally. Do not add a
pytest invocation to the gate.

NO CLI CHANGES. Fixtures reach the fail-closed code by IMPORTING and calling the
relevant functions directly, the same pattern test_steward_report.py and
run_golden.py already use. `steward_report.py`'s argparse is exactly as WS4 left
it — there is no `--fixture` flag and this harness does not need one.

Checks:
  (a) guard — the pristine real e3 binding is GREEN, so a red fixture proves the
      MUTATION bit rather than pre-existing breakage (test_validate_regression idiom)
  (b) negative fixtures rejected for their OWN reason, within their error bound
  (c) conditional fixtures (State 1, State 4) green; State 4's acceptance is
      proven CONDITIONAL on its ratified_by
  (d) containment barrier 1 — fixtures unreachable from the real graph load
  (e) containment barrier 2 — fixture leakage into the real e3 is rejected on
      BOTH routes, with and without the leaked credentials
  (f) AC-1 — State 1 and State 2 are each independently assertable on the REAL
      binding, with DISTINCT evidence paths
  (g) emitter fail-closed — absence halts emission, the WS5 semantic layer is
      wired into the pre-emission gate, and a refused ruling emits no
      admissibility decision
  (h) AC-9 scope guard still refuses any edge but the one exemplar

Usage:
  python tools/organism-graph/test_governance_binding.py
"""
from __future__ import annotations

import copy
import os
import subprocess
import sys
from pathlib import Path

# Fail-closed dependency guards (NFR-6) — mirror validate_graph.py.
try:
    import yaml
except ImportError:  # pragma: no cover
    print("FATAL: pyyaml not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

try:
    import networkx as nx  # noqa: F401  (required by load_graph)
except ImportError:  # pragma: no cover
    print("FATAL: networkx not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

import steward_report as SR
import validate_governance as VG
from load_graph import GraphLoadError, load_graph
from validate_graph import REPO_ROOT, SIDECAR_PATH, load_yaml

TOOLS_DIR = Path(__file__).resolve().parent
FIXTURES_DIR = TOOLS_DIR / "fixtures"
STATE4_FIXTURE = FIXTURES_DIR / "state4" / "e3-ratified-authority.fixture.yaml"
STATE1_FIXTURE = FIXTURES_DIR / "state1" / "e3-accepted-unimplemented.fixture.yaml"


# --- helpers ------------------------------------------------------------------

def _fixture_files() -> list[Path]:
    """Every fixture on disk, in a stable order."""
    return sorted(FIXTURES_DIR.rglob("*.yaml"))


def _negative_fixtures() -> list[Path]:
    return sorted((FIXTURES_DIR / "negative").glob("*.yaml"))


def _real_doc() -> dict:
    """A fresh mutable copy of the real sidecar. Deep-copied at every call site so
    no check can leak a mutation into another — these fixtures exist to prove
    containment and would be worthless if they contaminated each other."""
    return copy.deepcopy(load_yaml(SIDECAR_PATH))


def _e3_binding(doc: dict) -> dict:
    for e in doc.get("edges") or []:
        if e.get("id") == VG.EXEMPLAR_EDGE_ID:
            return e["governance_binding"]
    raise AssertionError("e3 has no governance_binding — WS1 output missing")


def _run_cli(*args: str) -> subprocess.CompletedProcess:
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, str(TOOLS_DIR / "steward_report.py"), *args],
        capture_output=True, text=True, cwd=REPO_ROOT, env=env,
    )


# --- checks -------------------------------------------------------------------

def check_a_guard_real_binding_green() -> list[str]:
    """The pristine sidecar must be GREEN before any fixture runs. Without this
    guard a red fixture below could be pre-existing breakage rather than the
    mutation biting — the fixture would 'pass' while proving nothing."""
    rep = VG.validate_graph_governance(_real_doc())
    if rep.errors:
        return [f"pristine real binding is not green: {e}" for e in rep.errors]
    return []


def check_b_negative_fixtures() -> list[str]:
    """Each negative fixture is rejected FOR ITS OWN REASON and within its bound."""
    fails: list[str] = []
    fixtures = _negative_fixtures()
    if not fixtures:
        return ["no negative fixtures found under fixtures/negative/"]

    seen_classes: set[str] = set()
    for path in fixtures:
        spec = load_yaml(path)
        fid = spec.get("fixture_id", path.name)
        entry = spec.get("entry_point")
        expected = spec.get("expected_error")
        bound = spec.get("max_errors")

        if not entry or not expected or bound is None:
            fails.append(f"{fid}: fixture header incomplete (entry_point/expected_error/max_errors)")
            continue
        fn = getattr(VG, entry, None)
        if fn is None:
            fails.append(f"{fid}: entry_point '{entry}' is not a validate_governance function")
            continue

        rep = fn(spec["input"])
        if not rep.errors:
            fails.append(f"{fid}: expected rejection, got GREEN — the check does not bite")
            continue
        if not any(expected in e for e in rep.errors):
            fails.append(
                f"{fid}: rejected, but NOT for its own reason. expected substring "
                f"{expected!r}; got {rep.errors!r}"
            )
        if len(rep.errors) > bound:
            fails.append(
                f"{fid}: {len(rep.errors)} errors exceeds max_errors={bound} — the "
                f"fixture is not isolating the predicate it names: {rep.errors!r}"
            )
        seen_classes.add(spec.get("failure_class", fid))

    # The four RFC §4.3 classes are the AC; a fifth (AC-4 cardinality) is additive.
    if len(seen_classes) < 4:
        fails.append(
            f"only {len(seen_classes)} distinct failure class(es) covered; RFC §4.3 "
            f"names four (unresolvable evidence path, invalid lifecycle/posture "
            f"combination, route outside the permitted set, missing authority-site "
            f"provenance)"
        )
    return fails


def check_c_conditional_fixtures() -> list[str]:
    """State 1 and State 4 are ACCEPTED, and State 4's acceptance is conditional.

    The second half is what makes this more than a smoke test: a validator that
    rejected every non-null authoritative_site would pass every negative fixture
    in the suite while being wrong, because it would have destroyed DEC-094-6's
    lawful-lift path. Proving the fixture goes RED when its ratified_by is removed
    is what distinguishes a conditional rule from a blanket prohibition.
    """
    fails: list[str] = []
    for path in (STATE1_FIXTURE, STATE4_FIXTURE):
        if not path.is_file():
            fails.append(f"conditional fixture missing: {path.relative_to(REPO_ROOT)}")
            continue
        spec = load_yaml(path)
        rep = VG.validate_graph_governance(copy.deepcopy(spec["input"]))
        if rep.errors:
            fails.append(f"{spec['fixture_id']}: expected GREEN, got {rep.errors!r}")
        if rep.human_decision_triggers:
            fails.append(
                f"{spec['fixture_id']}: unexpected human trigger(s) {rep.human_decision_triggers!r}"
            )

    if STATE4_FIXTURE.is_file():
        spec = load_yaml(STATE4_FIXTURE)
        stripped = copy.deepcopy(spec["input"])
        _e3_binding(stripped)["authority_site"]["ratified_by"] = None
        rep = VG.validate_graph_governance(stripped)
        if not any("[AC-3]" in e for e in rep.errors):
            fails.append(
                "State-4 acceptance is NOT conditional: removing ratified_by left the "
                f"binding green ({rep.errors!r}). A non-null authoritative_site must "
                "require a resolvable ratified authority artifact (DEC-094-6 barrier 2)"
            )
    return fails


def check_d_containment_barrier_1() -> list[str]:
    """DEC-094-6 barrier 1 — the fixtures path is unreachable from the real load.

    Proven three ways rather than asserted: the sidecar does not live under
    fixtures/, nothing in the sidecar references the fixtures tree, and every
    fixture FAILS CLOSED when handed to load_graph() — they are governance
    fragments, not constitution mirrors, so the loader refuses them outright.
    """
    fails: list[str] = []
    sidecar = SIDECAR_PATH.resolve()
    if FIXTURES_DIR.resolve() in sidecar.parents:
        fails.append("the real sidecar lives under fixtures/ — containment is void")

    if "fixtures/" in SIDECAR_PATH.read_text(encoding="utf-8"):
        fails.append("the real sidecar references the fixtures tree")

    fixtures = _fixture_files()
    if not fixtures:
        fails.append("no fixtures found — barrier 1 is vacuous")
    for path in fixtures:
        try:
            load_graph(path)
        except GraphLoadError:
            continue  # expected: the loader refuses a non-constitution document
        fails.append(
            f"{path.relative_to(REPO_ROOT)} LOADED as a real graph — barrier 1 breached"
        )
    return fails


def check_e_fixture_leakage() -> list[str]:
    """DEC-094-6 barrier 2 / PRD §3 unhappy path B — a fixture authority appearing
    in the real e3 must fail validation.

    Both routes are tested, and the second is the one that matters. Leaking the
    site ALONE is caught because it arrives without credentials. Leaking it
    TOGETHER WITH its ratified_by is the attack that would defeat a naive
    implementation of barrier 2 — the leak brings its own paperwork. It is still
    rejected, because the real graph independently pins authority_status:
    contested, and contested authority has no site by definition.
    """
    fails: list[str] = []
    if not STATE4_FIXTURE.is_file():
        return ["State-4 fixture missing — leakage test cannot run"]

    fixture_site = _e3_binding(load_yaml(STATE4_FIXTURE)["input"])["authority_site"]
    leaked = fixture_site["authoritative_site"]

    # Route A — the site alone, with no ratified authority artifact behind it.
    doc = _real_doc()
    _e3_binding(doc)["authority_site"]["authoritative_site"] = leaked
    rep = VG.validate_graph_governance(doc)
    if not any("[AC-3]" in e and "ratified_by is absent" in e for e in rep.errors):
        fails.append(
            f"route A: leaking authoritative_site={leaked!r} into the real e3 was not "
            f"rejected for a missing ratified_by; got {rep.errors!r}"
        )

    # Route B — the site AND its credentials.
    doc = _real_doc()
    site = _e3_binding(doc)["authority_site"]
    site["authoritative_site"] = leaked
    site["ratified_by"] = copy.deepcopy(fixture_site["ratified_by"])
    rep = VG.validate_graph_governance(doc)
    if not any("[AC-3]" in e and "contested" in e for e in rep.errors):
        fails.append(
            f"route B: leaking authoritative_site={leaked!r} WITH its ratified_by was "
            f"not rejected against the real graph's contested authority; got {rep.errors!r}"
        )
    return fails


def check_f_state_independence() -> list[str]:
    """AC-1 on the REAL binding — States 1 and 2 co-present, each assertable ALONE.

    A `[implemented, bypassed]` array whose two elements share one evidence path
    would look correct while proving only one state (AC-1, EXEC risk register), so
    distinctness is asserted directly. Then each element is validated on its own:
    if the checks only worked over the two-element array, a single-posture binding
    would be an untested shape and State 1 would not actually be independent.
    """
    fails: list[str] = []
    binding = _e3_binding(_real_doc())
    db = binding["decision_binding"]

    # State 2 — the real Loyalty lifecycle/posture combination (DA VER-4).
    if db.get("lifecycle") != "approved_conditional":
        fails.append(
            f"lifecycle={db.get('lifecycle')!r}, expected 'approved_conditional' — "
            f"ADR-039's Approval Condition 3 bars advancing to 'Accepted' (DA VER-4)"
        )
    postures = db.get("implementation_posture") or []
    kinds = [p.get("posture") for p in postures]
    if sorted(kinds) != ["bypassed", "implemented"]:
        fails.append(f"implementation_posture={kinds!r}, expected [implemented, bypassed]")

    # Distinct evidence paths — the composite must be two states, not one blended.
    paths = [(p.get("evidence") or {}).get("path") for p in postures]
    if len(set(paths)) != len(paths):
        fails.append(
            f"posture elements share an evidence path {paths!r} — a shared path proves "
            f"one state while presenting as two (AC-1)"
        )

    # Each element independently assertable.
    for kind in ("implemented", "bypassed"):
        doc = _real_doc()
        b = _e3_binding(doc)
        alone = [p for p in b["decision_binding"]["implementation_posture"]
                 if p.get("posture") == kind]
        if not alone:
            fails.append(f"no {kind!r} posture element on the real binding")
            continue
        b["decision_binding"]["implementation_posture"] = alone
        rep = VG.validate_graph_governance(doc)
        if rep.errors:
            fails.append(
                f"posture {kind!r} is NOT independently assertable — validating it alone "
                f"produced {rep.errors!r}"
            )
    return fails


def check_g_emitter_fail_closed() -> list[str]:
    """The negative direction for steward_report.py, deferred here from WS4/WS5.

    Four distinct properties, and the division of labour between them is the
    point — the emitter and the validator fail closed on DIFFERENT things, and
    conflating them would put one rule in two places (C5 / DEC-094-2).
    """
    fails: list[str] = []

    # (i) The EMITTER fails closed on ABSENCE. A governance field is looked up or
    #     the ruling is refused; it is never defaulted (ADR-064 item 1).
    binding = copy.deepcopy(VG.load_exemplar_binding())
    binding["authority_site"].pop("provenance", None)
    try:
        SR.build_authority_site_facts(binding)
        fails.append(
            "emitter accepted a binding with no authority_site.provenance — a required "
            "governance field was defaulted rather than refused"
        )
    except SR.StewardReportError as exc:
        if "required governance field 'provenance' is absent" not in str(exc):
            fails.append(f"emitter raised, but not for the absent provenance: {exc}")

    # (ii) The emitter does NOT fail on an UNRESOLVABLE path — that is the
    #      validator's job (C5: one rule, one owner). Asserting this keeps the two
    #      from silently growing a duplicate check, which is inv-one-theo-authority's
    #      own failure mode reproduced inside the harness built to detect it.
    binding = copy.deepcopy(VG.load_exemplar_binding())
    binding["decision_binding"]["implementation_posture"][0]["evidence"]["path"] = (
        "supabase/migrations/00000000000000_this_migration_does_not_exist.sql"
    )
    try:
        SR.build_governing_decisions(binding)
    except SR.StewardReportError as exc:
        fails.append(
            f"emitter rejected an unresolvable evidence path ({exc}) — path resolution "
            f"belongs to validate_governance.py alone; two owners for one rule"
        )

    # (iii) The WS5 semantic layer is WIRED INTO the pre-emission gate. The ruling
    #       schema deliberately does not encode next_artifact cardinality, so this
    #       malformation is SCHEMA-VALID: only the semantic layer can catch it. If
    #       self_validate did not call validate_governance, this would pass.
    try:
        G = load_graph()
        ruling = SR.build_ruling(G, SR.DEFAULT_REQUEST)
        real_binding = VG.load_exemplar_binding()
        if SR.self_validate(copy.deepcopy(ruling), real_binding):
            fails.append("the pristine ruling failed self-validation — guard broken")
        bad = copy.deepcopy(ruling)
        bad["next_artifact"] = ["ADR", "investigation"]
        errs = SR.self_validate(bad, real_binding)
        if not any("[AC-4]" in e and "EXACTLY ONE" in e for e in errs):
            fails.append(
                f"a two-member next_artifact passed the pre-emission gate — the WS5 "
                f"semantic layer is not wired into self_validate; got {errs!r}"
            )
    except (GraphLoadError, SR.StewardReportError) as exc:
        fails.append(f"could not build a ruling for the wiring check: {exc}")

    # (iv) A REFUSED run emits no admissibility decision. Exercised on the real CLI
    #      via an unknown request, so exit code, stderr and empty stdout are all
    #      proven on the actual entry point — with no --fixture flag and no argparse
    #      change (WS6 adds no CLI surface).
    proc = _run_cli("--request", "no-such-curated-request")
    if proc.returncode == 0:
        fails.append("CLI exited 0 on an unknown request — fail-closed not enforced")
    if "RED:" not in proc.stderr:
        fails.append(f"CLI refusal carried no RED: reason on stderr; got {proc.stderr[:200]!r}")
    if "admissibility" in proc.stdout:
        fails.append("a refused CLI run emitted an admissibility decision")
    if proc.stdout.strip():
        fails.append(f"a refused CLI run wrote to stdout: {proc.stdout[:200]!r}")
    return fails


def check_h_scope_guard() -> list[str]:
    """AC-9 — the validator still refuses any edge but the one exemplar.

    WS6 must not relax this to reach its fixtures, and does not: fixtures are fed
    to the validator DIRECTLY as parsed documents rather than loaded as the real
    graph, so nothing here needs the guard loosened. A fixture that required that
    would be a fixture designed wrong. Widening the validator is FIB §13-gated and
    needs a ratified directive, not an edit to the guard.
    """
    fails: list[str] = []
    try:
        VG.assert_exemplar_scope("e7")
        fails.append("scope guard accepted edge 'e7' — AC-9 breached")
    except VG.GovernanceScopeError:
        pass
    try:
        VG.assert_exemplar_scope(VG.EXEMPLAR_EDGE_ID, "meaning-something-else")
        fails.append("scope guard accepted a foreign meaning — AC-9 breached")
    except VG.GovernanceScopeError:
        pass
    return fails


def main() -> int:
    print("EXEC-094 WS6 — governance binding five-state proof (operator-run; no CI, FIB §16)\n")

    guard = check_a_guard_real_binding_green()
    if guard:
        print("  GUARD FAILED — the pristine real binding is not green; fix it first:")
        for g in guard:
            print(f"          - {g}")
        print("\nRED: guard failed; fixture results below would prove nothing.")
        return 1

    results = [
        ("a  guard — pristine real e3 binding is GREEN", guard),
        ("b  negative fixtures rejected for their OWN reason", check_b_negative_fixtures()),
        ("c  conditional fixtures (State 1, State 4) + conditionality", check_c_conditional_fixtures()),
        ("d  containment barrier 1 — fixtures unreachable from real load", check_d_containment_barrier_1()),
        ("e  containment barrier 2 — fixture leakage rejected (both routes)", check_e_fixture_leakage()),
        ("f  AC-1 — State 1 / State 2 independently assertable, distinct evidence", check_f_state_independence()),
        ("g  emitter fail-closed; no admissibility on refusal", check_g_emitter_fail_closed()),
        ("h  AC-9 scope guard HELD", check_h_scope_guard()),
    ]

    any_fail = False
    for name, fails in results:
        if fails:
            any_fail = True
            print(f"  FAIL  {name}")
            for f in fails:
                print(f"          - {f}")
        else:
            print(f"  pass  {name}")

    n_pass = sum(1 for _, f in results if not f)
    print(f"\n{'GREEN' if not any_fail else 'RED'}: {n_pass}/{len(results)} governance checks passed.")
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
