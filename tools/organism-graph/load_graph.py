#!/usr/bin/env python3
"""load_graph.py — Phase 3 read-only loader for the organism-graph sidecar.

Governed by ORG-GRAPH-PHASE-LEDGER-001 Phase 3 and
ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001 (§2.2 load path). The dynamic-access
layer over the static-authority sidecar (ORG-GRAPH-DIRECTION-ALIGNMENT-001 §12).

Load path (fail closed):
  1. load the frozen schema + the ratified YAML sidecar;
  2. run the Phase-2 validator (validate_graph.validate) — refuse to build if RED;
  3. build a NetworkX MultiDiGraph, keying each edge by its constitutional id so
     multi-edges between the same pair of organs stay distinct and every edge is
     addressable by id;
  4. nx.freeze() the graph — no writers exist in this module and the frozen graph
     rejects structural mutation, which is how read-only is *proven* (§6).

Loading is pure and idempotent. There are NO mutation functions here.

Usage:
  python tools/organism-graph/load_graph.py                # load + summarize (green/red)
  python tools/organism-graph/load_graph.py --file X.yaml   # load a specific file
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import networkx as nx

# validate_graph.py is a sibling module (same tools/organism-graph/ dir). When
# this file is run or imported, that dir is on sys.path[0], so the import
# resolves regardless of the caller's CWD. REPO_ROOT-relative paths inside
# validate_graph make it CWD-independent too.
from validate_graph import (
    SCHEMA_PATH,
    SIDECAR_PATH,
    index_nodes,
    load_yaml,
    validate,
)


class GraphLoadError(RuntimeError):
    """Raised when the sidecar fails validation — the fail-closed gate (§6.3)."""


def load_graph(path: Path | None = None) -> nx.MultiDiGraph:
    """YAML -> validate (fail closed) -> frozen MultiDiGraph.

    Returns a read-only ``nx.MultiDiGraph`` whose:
      - nodes carry every field from the sidecar node (type, label, status,
        confidence, zachman, attributes, fractures, evidence, provenance);
      - edges are keyed by their constitutional id (``e3``,
        ``rating-slip-service--authors-->meaning-accrual-basis``, ...) and carry
        every edge field (type, label, constitutional, regulation, fractures ...);
      - ``G.graph`` carries ``graph_version``, ``asserted_at``, and an
        ``edge_index`` mapping edge-id -> (from, to, key) for O(1) id lookup.

    Raises GraphLoadError if the sidecar does not validate GREEN.
    """
    target = path or SIDECAR_PATH
    if not SCHEMA_PATH.is_file():
        raise GraphLoadError(f"schema not found: {SCHEMA_PATH}")
    if not target.is_file():
        raise GraphLoadError(f"graph file not found: {target}")

    schema = load_yaml(SCHEMA_PATH)  # JSON is valid YAML
    doc = load_yaml(target)

    rep = validate(doc, schema)
    if not rep.ok:
        detail = "; ".join(rep.errors[:5])
        raise GraphLoadError(
            f"fail-closed: {target.name} did not validate GREEN "
            f"({len(rep.errors)} error(s)): {detail}"
        )

    nodes = index_nodes(doc)
    G: nx.MultiDiGraph = nx.MultiDiGraph()
    G.graph["graph_version"] = doc.get("graph_version")
    G.graph["asserted_at"] = doc.get("asserted_at")
    G.graph["source_file"] = target.name

    for nid, node in nodes.items():
        attrs = {k: v for k, v in node.items() if k != "id"}
        G.add_node(nid, **attrs)

    edge_index: dict[str, tuple[str, str, str]] = {}
    for edge in doc.get("edges", []):
        eid = edge.get("id")
        u, v = edge.get("from"), edge.get("to")
        attrs = {k: val for k, val in edge.items() if k not in ("from", "to")}
        # key=eid keeps parallel edges distinct AND makes every edge id-addressable.
        G.add_edge(u, v, key=eid, **attrs)
        edge_index[eid] = (u, v, eid)

    G.graph["edge_index"] = edge_index

    # Read-only proof: freeze rejects add/remove of nodes/edges. Combined with the
    # absence of writers in this module and in queries.py, the ratified graph
    # cannot be mutated through the traversal layer (§6.1).
    nx.freeze(G)
    return G


def main() -> int:
    ap = argparse.ArgumentParser(description="Load the organism-graph sidecar (read-only).")
    ap.add_argument("--file", type=Path, default=None, help="graph YAML to load")
    args = ap.parse_args()

    try:
        G = load_graph(args.file)
    except GraphLoadError as exc:
        print(f"RED: {exc}")
        return 1

    n_organs = sum(1 for _, d in G.nodes(data=True) if d.get("type") == "organ")
    n_fractures = sum(1 for _, d in G.nodes(data=True) if d.get("type") == "fracture")
    n_constitutional = sum(
        1 for _, _, d in G.edges(data=True) if d.get("constitutional") is True
    )
    print(
        f"GREEN: loaded {G.graph['source_file']} "
        f"(graph_version {G.graph['graph_version']}) — "
        f"{G.number_of_nodes()} nodes ({n_organs} organs, {n_fractures} fractures), "
        f"{G.number_of_edges()} edges ({n_constitutional} constitutional); "
        f"frozen={nx.is_frozen(G)} (read-only)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
