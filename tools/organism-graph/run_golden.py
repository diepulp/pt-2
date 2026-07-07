#!/usr/bin/env python3
"""run_golden.py — Phase 3 acceptance eval + read-only proof.

Governed by ORG-GRAPH-PHASE-LEDGER-001 Phase 3 gate and
ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001 §4. Asserts queries.py against
golden_questions.yaml (real ids from the built sidecar) and proves the traversal
layer is read-only. Nonzero exit on any failure — this IS the correctness proof
the plan makes a Phase-3 acceptance criterion.

Usage:
  python tools/organism-graph/run_golden.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import networkx as nx

import queries as Q
from load_graph import load_graph
from validate_graph import load_yaml

GOLDEN_PATH = Path(__file__).resolve().parent / "golden_questions.yaml"


def _call(G: nx.MultiDiGraph, name: str, arg):
    fn = getattr(Q, name)
    if arg is None:
        return fn(G)
    if isinstance(arg, list):
        return fn(G, *arg)
    return fn(G, arg)


def _collect_field(result, field: str) -> list:
    return [row.get(field) for row in (result or [])]


def _assert(q: dict, res: Q.QueryResult) -> list[str]:
    """Return a list of failure strings for one golden question ([] == pass)."""
    kind = q["kind"]
    fails: list[str] = []
    r = res.result

    if kind == "set":
        got = set(r or [])
        for m in q.get("must_include", []):
            if m not in got:
                fails.append(f"must_include '{m}' missing (got {sorted(got)})")
        for x in q.get("must_exclude", []):
            if x in got:
                fails.append(f"must_exclude '{x}' present (got {sorted(got)})")

    elif kind == "set_of":
        got = set(_collect_field(r, q["field"]))
        for m in q.get("must_include", []):
            if m not in got:
                fails.append(f"must_include '{m}' missing (got {sorted(got)})")
        for x in q.get("must_exclude", []):
            if x in got:
                fails.append(f"must_exclude '{x}' present (got {sorted(got)})")

    elif kind == "scalar":
        got = (r or {}).get(q["field"])
        if got != q["expect"]:
            fails.append(f"{q['field']}={got!r}, expected {q['expect']!r}")

    elif kind == "count":
        got = len(r or [])
        if got != q["expect"]:
            fails.append(f"count={got}, expected {q['expect']}")

    else:
        fails.append(f"unknown assertion kind '{kind}'")

    # optional nested assertions (e.g. classification of hit 0)
    for extra in q.get("also_assert", []):
        path, expect = extra["path"], extra["equals"]
        cur = r
        try:
            for part in str(path).split("."):
                cur = cur[int(part)] if part.isdigit() else cur[part]
        except (KeyError, IndexError, TypeError):
            cur = "<unreachable>"
        if cur != expect:
            fails.append(f"also_assert {path}={cur!r}, expected {expect!r}")

    return fails


def read_only_proof(G: nx.MultiDiGraph) -> list[str]:
    """Prove the sweep did not mutate the graph and the graph rejects writes."""
    fails: list[str] = []
    n_before, e_before = G.number_of_nodes(), G.number_of_edges()
    for r in Q.run_all(G):  # full sweep
        _ = r.result
    if (G.number_of_nodes(), G.number_of_edges()) != (n_before, e_before):
        fails.append("graph changed size after a full query sweep")
    if not nx.is_frozen(G):
        fails.append("graph is not frozen (structural mutation would be possible)")
    else:
        try:
            G.add_node("__mutation_probe__")
            fails.append("frozen graph accepted add_node — read-only NOT enforced")
        except nx.NetworkXError:
            pass  # expected: frozen graph rejects the write
    return fails


def main() -> int:
    G = load_graph()
    spec = load_yaml(GOLDEN_PATH)
    questions = spec.get("questions", [])

    passed = 0
    print(
        f"Phase 3 golden eval — {G.graph['source_file']} "
        f"(graph_version {G.graph['graph_version']})\n"
    )
    any_fail = False
    for q in questions:
        res = _call(G, q["query"], q.get("arg"))
        fails = _assert(q, res)
        if fails:
            any_fail = True
            print(f"  FAIL  {q['id']:<24} {q['query']}")
            for f in fails:
                print(f"          - {f}")
        else:
            passed += 1
            print(f"  pass  {q['id']:<24} {q['query']}")

    print(f"\nRead-only proof:")
    ro_fails = read_only_proof(G)
    if ro_fails:
        any_fail = True
        for f in ro_fails:
            print(f"  FAIL  - {f}")
    else:
        print(f"  pass  - no writers; frozen graph rejects mutation; sweep left graph unchanged")

    total = len(questions)
    print(
        f"\n{'GREEN' if not any_fail else 'RED'}: {passed}/{total} golden questions passed "
        f"(gate requires >= 8 correct canned queries; read-only "
        f"{'proven' if not ro_fails else 'NOT proven'})."
    )
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
