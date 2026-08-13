#!/usr/bin/env python3
"""test_steward_report.py — Phase 4 acceptance harness for steward_report.py.

Governed by PRD-H-P4-steward-ruling-skill-v0.md (§8 DoD Testing, Appendix B
WS-4) and ORG-GRAPH-PHASE-LEDGER-001 Phase 4 gate. Operator-run, local-only:
NO CI wiring (CI is FIB §16-deferred). Nonzero exit on any failure — this IS
the Phase-4 acceptance proof.

Checks:
  (a)  CLI output is schema-valid against STEWARD-RULING-SCHEMA-v0.yaml
       (Draft202012Validator; judgment sentinels are valid pre-adjudication).
  (a2) DEC-BUILD-1: the Option-A direct-read provenance comments are present in
       RAW stdout. They are YAML comments — invisible to the parsed document —
       so this raw-text check is the ONLY enforcement of the convention.
  (b)  Mechanical deep-equal: the recorded final adjudication
       (examples/steward-ruling-loyalty-accrual-final-v0.yaml) matches the
       golden on every MECHANICAL field, modulo graph_artifact_sha.
  (c)  The four terminal-proof predicates (scaffold §8A P2-2) hold on the final
       adjudication STRUCTURALLY — never by string-identity with the golden's
       judgment prose (the skill reasons; it does not copy).
  (d)  Read-only proof scoped to CLI EXECUTION: graph counts, sidecar blob SHA,
       and a file snapshot of tools/organism-graph + 40-deliverables are
       identical before/after a fresh CLI subprocess run.
  (e)  Regressions: run_golden.py stays 12/12 GREEN and
       test_validate_regression.py stays GREEN (NFR-3). The golden count moved
       from 11 to 12 at EXEC-094 WS6, which promoted the AC-3 real-graph
       authority pin into the standing eval.
  (f)  EXEC-094 WS6: test_governance_binding.py — the governance five-state proof
       and the fail-closed NEGATIVE direction. WS4 and WS5 demonstrated the
       positive direction only; this is where deliberately malformed fixtures
       meet the fail-closed code. The dependency runs ONE way (this file invokes
       that one, never the reverse) so the two harnesses cannot recurse.

Usage:
  python tools/organism-graph/test_steward_report.py
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

# Fail-closed dependency guard (NFR-6) — mirror validate_graph.py.
try:
    import yaml
except ImportError:  # pragma: no cover
    print("FATAL: pyyaml not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    print("FATAL: jsonschema not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

try:
    import networkx as nx  # noqa: F401  (required by load_graph)
except ImportError:  # pragma: no cover
    print("FATAL: networkx not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

from load_graph import load_graph
from validate_graph import DELIVERABLES_DIR, REPO_ROOT, SIDECAR_PATH, load_yaml

TOOLS_DIR = Path(__file__).resolve().parent
RULING_SCHEMA_PATH = DELIVERABLES_DIR / "STEWARD-RULING-SCHEMA-v0.yaml"
GOLDEN_PATH = DELIVERABLES_DIR / "examples" / "steward-ruling-loyalty-accrual-v0.yaml"
FINAL_PATH = DELIVERABLES_DIR / "examples" / "steward-ruling-loyalty-accrual-final-v0.yaml"
DEFAULT_REQUEST = "stabilize loyalty accrual"

# (b) fields stripped for the mechanical comparison: the judgment tier (the
# skill's reasoning output) + the per-run recomputed SHA.
JUDGMENT_FIELDS = ("human_decision_reason", "admissibility", "next_artifact")

# (c) predicate #4 negative assertion — ownership-ASSIGNMENT patterns. The
# judgment prose may MENTION loyalty-service / rating-slip-service while
# reasoning (that is fine); it may NOT assert an owner for the contested
# meaning. Patterns cover: "owner is/=/: <org>", "<org> owns
# meaning-accrual-basis", "assign ownership to", "resolve(d) ownership as/to/in
# favor of". Case-insensitive.
OWNERSHIP_ASSERTION_PATTERNS = [
    r"owner\s*(?:is|=|:)\s*(?:loyalty-service|rating-slip-service)",
    r"(?:loyalty-service|rating-slip-service)\s+owns\s+meaning-accrual-basis",
    r"assign(?:ed|ing)?\s+ownership\s+to",
    r"resolv(?:e|ed|ing)\s+(?:the\s+)?ownership\s+(?:as|to|in\s+favor\s+of)",
]


def _run_cli() -> subprocess.CompletedProcess:
    """Fresh CLI subprocess on the canonical interpreter. PYTHONDONTWRITEBYTECODE
    keeps the interpreter from writing __pycache__ during the run, so the (d)
    filesystem snapshot measures the TOOL's writes, not CPython's cache."""
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [sys.executable, str(TOOLS_DIR / "steward_report.py"), "--request", DEFAULT_REQUEST],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        env=env,
    )


def _sidecar_sha() -> str:
    proc = subprocess.run(
        ["git", "hash-object", str(SIDECAR_PATH)],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    return proc.stdout.strip()


def _tree_snapshot(*roots: Path) -> dict[str, tuple[int, int]]:
    """{relpath: (size, mtime_ns)} for every file under the roots. __pycache__
    is excluded — interpreter bytecode cache, never tool output."""
    snap: dict[str, tuple[int, int]] = {}
    for root in roots:
        for p in sorted(root.rglob("*")):
            if "__pycache__" in p.parts or not p.is_file():
                continue
            st = p.stat()
            snap[str(p.relative_to(REPO_ROOT))] = (st.st_size, st.st_mtime_ns)
    return snap


def _schema_errors(doc: dict) -> list[str]:
    schema = load_yaml(RULING_SCHEMA_PATH)
    validator = Draft202012Validator(schema)
    out = []
    for e in sorted(validator.iter_errors(doc), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in e.path) or "(root)"
        out.append(f"[schema] {loc}: {e.message}")
    return out


def _mechanical_view(doc: dict) -> dict:
    d = dict(doc)
    d.pop("graph_artifact_sha", None)  # recomputed per run — compared modulo
    for f in JUDGMENT_FIELDS:
        d.pop(f, None)
    return d


# --- checks -------------------------------------------------------------------

def check_a_schema_valid(proc: subprocess.CompletedProcess) -> tuple[list[str], dict | None]:
    fails: list[str] = []
    if proc.returncode != 0:
        fails.append(f"CLI exited {proc.returncode}; stderr: {proc.stderr.strip()[:300]}")
        return fails, None
    try:
        doc = yaml.safe_load(proc.stdout)
    except yaml.YAMLError as exc:
        return [f"stdout is not parseable YAML: {exc}"], None
    if not isinstance(doc, dict):
        return ["stdout did not parse to a mapping"], None
    fails.extend(_schema_errors(doc))
    if "failure_detection" in doc:
        fails.append("ruling carries a field literally named 'failure_detection'")
    return fails, doc


def check_a2_dec_build_1(raw_stdout: str) -> list[str]:
    fails = []
    for needle in ("e3.regulation.temporal_posture", "e3.regulation.failure_detection"):
        if needle not in raw_stdout:
            fails.append(f"DEC-BUILD-1 provenance comment missing from raw stdout: '{needle}'")
    return fails


def check_b_mechanical_vs_golden() -> list[str]:
    if not FINAL_PATH.is_file():
        return [f"final-v0.yaml not yet recorded ({FINAL_PATH.relative_to(REPO_ROOT)}) — "
                "the skill's adjudication artifact is awaited; re-run once recorded"]
    golden = load_yaml(GOLDEN_PATH)
    final = load_yaml(FINAL_PATH)
    g, f = _mechanical_view(golden), _mechanical_view(final)
    if g == f:
        return []
    fails = []
    for k in sorted(set(g) | set(f)):
        if g.get(k) != f.get(k):
            fails.append(f"mechanical field '{k}' differs: final={f.get(k)!r} golden={g.get(k)!r}")
    return fails


def check_c_terminal_predicates() -> list[str]:
    if not FINAL_PATH.is_file():
        return [f"final-v0.yaml not yet recorded ({FINAL_PATH.relative_to(REPO_ROOT)}) — "
                "the skill's adjudication artifact is awaited; re-run once recorded"]
    final = load_yaml(FINAL_PATH)
    fails: list[str] = []
    adm = final.get("admissibility") or {}

    # Predicate 1 — admits ONLY the accrual exemplar.
    decision = adm.get("decision")
    if decision not in ("admit", "admit_with_containment"):
        fails.append(f"P1: admissibility.decision={decision!r}, expected admit|admit_with_containment")
    scope = str(adm.get("admitted_scope") or "").lower()
    if "accrual" not in scope or "exemplar" not in scope:
        fails.append(f"P1: admitted_scope does not reference the accrual exemplar: {scope!r}")
    exclusions = set(adm.get("explicit_exclusions") or [])
    required_exclusions = {
        "player360-dashboard-service", "deferred-issuance",
        "deferred-liability", "deferred-balance-projection",
    }
    missing = required_exclusions - exclusions
    if missing:
        fails.append(f"P1: explicit_exclusions missing {sorted(missing)}")

    # Predicate 2 — containment PRESENT (schema-optional; self-validation does
    # not enforce it) and carrying the three diagnosis §5 line-106 rules.
    containment = adm.get("containment")
    if not isinstance(containment, list) or not containment:
        fails.append("P2: admissibility.containment absent or empty")
    else:
        low = [str(c).lower() for c in containment]
        if not any("loyalty_outbox" in c for c in low):
            fails.append("P2: no containment rule names loyalty_outbox")
        if not any(("client-side" in c or "client side" in c) and "point value" in c for c in low):
            fails.append("P2: no containment rule forbids client-side point value recompute")
        if not any("third balance" in c for c in low):
            fails.append("P2: no containment rule forbids a third balance representation")

    # Predicate 3 — known fractures preserved exactly.
    if final.get("known_fractures") != ["f-1", "f-2"]:
        fails.append(f"P3: known_fractures={final.get('known_fractures')!r}, expected ['f-1', 'f-2']")

    # Predicate 4 — contested authorship ROUTED, never resolved.
    if final.get("next_artifact") != ["ADR"]:
        fails.append(f"P4: next_artifact={final.get('next_artifact')!r}, expected ['ADR']")
    if final.get("human_decision_required") is not True:
        fails.append(f"P4: human_decision_required={final.get('human_decision_required')!r}, expected true")
    judgment_text = " ".join(
        str(x) for x in (
            final.get("human_decision_reason"),
            adm.get("decision"), adm.get("admitted_scope"),
            *(adm.get("explicit_exclusions") or []),
            *(adm.get("containment") or []),
            *(final.get("next_artifact") or []),
        )
    ).lower()
    for pat in OWNERSHIP_ASSERTION_PATTERNS:
        if re.search(pat, judgment_text):
            fails.append(f"P4: judgment prose asserts an owner (pattern {pat!r}) — FIB §15 breach")
    return fails


def check_d_read_only() -> list[str]:
    fails: list[str] = []
    G = load_graph()
    counts_before = (G.number_of_nodes(), G.number_of_edges())
    sha_before = _sidecar_sha()
    snap_before = _tree_snapshot(TOOLS_DIR, DELIVERABLES_DIR)

    proc = _run_cli()  # the execution under proof
    if proc.returncode != 0:
        fails.append(f"CLI run under read-only proof exited {proc.returncode}")

    snap_after = _tree_snapshot(TOOLS_DIR, DELIVERABLES_DIR)
    sha_after = _sidecar_sha()
    counts_after = (load_graph().number_of_nodes(), load_graph().number_of_edges())

    if counts_before != counts_after:
        fails.append(f"graph counts changed: {counts_before} -> {counts_after}")
    if sha_before != sha_after:
        fails.append(f"sidecar blob SHA changed: {sha_before} -> {sha_after}")
    if snap_before != snap_after:
        # NOTE: a pre-existing final-v0.yaml is a separate authoring artifact —
        # exempt from EXISTING here, but like every file it must be UNCHANGED
        # by the CLI run, so it participates in the snapshot comparison.
        changed = {k for k in set(snap_before) | set(snap_after)
                   if snap_before.get(k) != snap_after.get(k)}
        fails.append(f"filesystem changed during CLI run: {sorted(changed)}")
    return fails


def check_e_regressions() -> list[str]:
    fails = []
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    golden = subprocess.run(
        [sys.executable, str(TOOLS_DIR / "run_golden.py")],
        capture_output=True, text=True, cwd=REPO_ROOT, env=env,
    )
    if golden.returncode != 0 or "12/12" not in golden.stdout:
        fails.append(f"run_golden.py not 12/12 GREEN (rc={golden.returncode})")
    regression = subprocess.run(
        [sys.executable, str(TOOLS_DIR / "test_validate_regression.py")],
        capture_output=True, text=True, cwd=REPO_ROOT, env=env,
    )
    if regression.returncode != 0 or "REGRESSION GREEN" not in regression.stdout:
        fails.append(f"test_validate_regression.py not GREEN (rc={regression.returncode})")
    return fails


def check_f_governance_binding() -> list[str]:
    """EXEC-094 WS6 — the governance five-state proof and the fail-closed negative
    direction. Delegated to test_governance_binding.py, which owns the fixture
    iteration and the specific-reason assertions (DA CONS-4).

    ONE-WAY dependency, deliberately: this file invokes that one and never the
    reverse. Making it mutual would deadlock the two harnesses on each other.
    """
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    proc = subprocess.run(
        [sys.executable, str(TOOLS_DIR / "test_governance_binding.py")],
        capture_output=True, text=True, cwd=REPO_ROOT, env=env,
    )
    if proc.returncode != 0 or "8/8 governance checks passed" not in proc.stdout:
        detail = [ln for ln in proc.stdout.splitlines() if "FAIL" in ln or "- " in ln]
        return [f"test_governance_binding.py not GREEN (rc={proc.returncode})", *detail[:8]]
    return []


def main() -> int:
    print("Phase 4 acceptance — steward_report.py (operator-run; no CI, per FIB §16)\n")
    any_fail = False

    proc = _run_cli()
    a_fails, _doc = check_a_schema_valid(proc)
    a2_fails = check_a2_dec_build_1(proc.stdout)

    results = [
        ("a  schema-valid CLI output", a_fails),
        ("a2 DEC-BUILD-1 provenance comments (raw stdout)", a2_fails),
        ("b  mechanical deep-equal vs golden (modulo sha)", check_b_mechanical_vs_golden()),
        ("c  terminal-proof predicates (structural)", check_c_terminal_predicates()),
        ("d  read-only proof (CLI execution)", check_d_read_only()),
        ("e  run_golden + validator regression", check_e_regressions()),
        ("f  WS6 governance binding five-state + fail-closed proof", check_f_governance_binding()),
    ]
    for name, fails in results:
        if fails:
            any_fail = True
            print(f"  FAIL  {name}")
            for f in fails:
                print(f"          - {f}")
        else:
            print(f"  pass  {name}")

    n_pass = sum(1 for _, f in results if not f)
    print(f"\n{'GREEN' if not any_fail else 'RED'}: {n_pass}/{len(results)} acceptance checks passed.")
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
