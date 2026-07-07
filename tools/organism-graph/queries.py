#!/usr/bin/env python3
"""queries.py — Phase 3 read-only traversal catalog over the organism graph.

Governed by ORG-GRAPH-PHASE-LEDGER-001 Phase 3 and
ORG-GRAPH-P3-TRAVERSAL-ENGINE-PLAN-001 (§3 query catalog, §5 Phase-4 contract).

Every function is a PURE traversal over a frozen MultiDiGraph (load_graph.py).
There are NO writers here — read-only is enforced structurally (§6.1). Each query
returns a QueryResult carrying:
  - result:            machine-consumable data (ids, dicts) for the Phase-4 ruling
  - traversal_evidence: human-auditable path strings — per FIB §12 the path IS the
                        justification, and the Phase-4 Steward consumes them verbatim.

Determinism (§6.2): all list results are sorted with stable ordering so
golden-question comparison is stable across runs.

Edge-direction conventions in the sidecar (do not "fix" these):
  - consumes:    from=CONSUMER, to=PRODUCER   (e3: loyalty -> rating-slip)
  - authors:     from=ORGAN,    to=MEANING
  - deferred_to: from=ORGAN,    to=DEFERRED_SLICE
  - violates:    from=FRACTURE, to=INVARIANT
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import networkx as nx

from load_graph import load_graph  # noqa: F401  (re-exported for callers)


@dataclass(frozen=True)
class QueryResult:
    """Machine-consumable return shape for the Phase-4 Steward (§5 contract)."""

    query: str
    result: Any
    traversal_evidence: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)


# --- small helpers -----------------------------------------------------------

def _edge_data(G: nx.MultiDiGraph, edge_id: str) -> dict | None:
    loc = G.graph["edge_index"].get(edge_id)
    if loc is None:
        return None
    u, v, key = loc
    return G.edges[u, v, key]


def _edge_path(u: str, etype: str, v: str, edge_id: str | None = None) -> str:
    tag = f" ({edge_id})" if edge_id else ""
    return f"{u} -[{etype}]-> {v}{tag}"


def _iter_edges(G: nx.MultiDiGraph):
    """Yield (from, to, edge_id, data) for every edge (edge_id == the key)."""
    for u, v, k, d in G.edges(keys=True, data=True):
        yield u, v, k, d


# --- node / relationship lookups (§4.3) --------------------------------------

def get_organ(G: nx.MultiDiGraph, name: str) -> QueryResult:
    """Node lookup by id, then by label (case-insensitive)."""
    nid = None
    if name in G:
        nid = name
    else:
        for candidate, d in G.nodes(data=True):
            if str(d.get("label", "")).lower() == name.lower():
                nid = candidate
                break
    if nid is None:
        return QueryResult("get_organ", None, [], [f"no node matches '{name}'"])
    d = G.nodes[nid]
    result = {
        "id": nid,
        "type": d.get("type"),
        "label": d.get("label"),
        "status": d.get("status"),
        "confidence": d.get("confidence"),
        "fractures": sorted(d.get("fractures", []) or []),
    }
    return QueryResult("get_organ", result, [f"node:{nid}"])


def get_authored_meaning(G: nx.MultiDiGraph, meaning_id: str) -> QueryResult:
    """A meaning node + every organ that authors it (inbound `authors` edges).

    When >1 organ authors it AND the meaning is contested/disputed, this is a
    SPLIT-BRAIN, not legitimate co-authorship (§3.1). The note records that.
    """
    if meaning_id not in G:
        return QueryResult("get_authored_meaning", None, [], [f"no node '{meaning_id}'"])
    authors, evidence = [], []
    for u, _v, k, d in G.in_edges(meaning_id, keys=True, data=True):
        if d.get("type") == "authors":
            authors.append(u)
            evidence.append(_edge_path(u, "authors", meaning_id, k))
    node = G.nodes[meaning_id]
    contested = bool((node.get("attributes") or {}).get("contested")) or (
        node.get("confidence") == "disputed"
    )
    notes = []
    if len(authors) > 1 and contested:
        notes.append(
            "SPLIT-BRAIN: meaning is dual-authored AND contested/disputed — "
            "report as fracture, NOT as legitimate co-authorship."
        )
    result = {
        "meaning": meaning_id,
        "authors": sorted(authors),
        "contested": contested,
        "split_brain": len(authors) > 1 and contested,
    }
    return QueryResult("get_authored_meaning", result, sorted(evidence), notes)


def get_relationship(G: nx.MultiDiGraph, from_id: str, to_id: str) -> QueryResult:
    """Every edge between two organs, in either direction."""
    rels, evidence = [], []
    for a, b in ((from_id, to_id), (to_id, from_id)):
        if a in G and b in G and G.has_edge(a, b):
            for k in G[a][b]:
                d = G.edges[a, b, k]
                rels.append(
                    {
                        "id": k,
                        "type": d.get("type"),
                        "from": a,
                        "to": b,
                        "constitutional": d.get("constitutional"),
                        "regulation": d.get("regulation"),
                    }
                )
                evidence.append(_edge_path(a, d.get("type"), b, k))
    result = sorted(rels, key=lambda r: r["id"])
    return QueryResult("get_relationship", result, sorted(evidence))


def get_downstream_consumers(G: nx.MultiDiGraph, organ_id: str) -> QueryResult:
    """Organs that consume `organ_id` (inbound `consumes` edges; consumer=from)."""
    consumers, evidence = [], []
    for u, _v, k, d in G.in_edges(organ_id, keys=True, data=True):
        if d.get("type") == "consumes":
            consumers.append(u)
            evidence.append(_edge_path(u, "consumes", organ_id, k))
    return QueryResult(
        "get_downstream_consumers", sorted(set(consumers)), sorted(evidence)
    )


def get_surfaces_rendering(G: nx.MultiDiGraph, meaning_id: str) -> QueryResult:
    """Surface nodes that render `meaning_id` (surface -[renders]-> meaning).

    KNOWN v0 LIMITATION (plan §7): the sidecar projects no `surface` nodes, so
    this correctly returns []. Implemented, asserts nothing, does NOT fake a
    result. Surface-node projection is a Phase-3+/constitution-amendment item.
    """
    surfaces, evidence = [], []
    for u, _v, k, d in G.in_edges(meaning_id, keys=True, data=True):
        if d.get("type") == "renders" and G.nodes[u].get("type") == "surface":
            surfaces.append(u)
            evidence.append(_edge_path(u, "renders", meaning_id, k))
    notes = []
    if not surfaces:
        notes.append("no surface nodes projected in v0 — known limitation, not a defect")
    return QueryResult("get_surfaces_rendering", sorted(surfaces), sorted(evidence), notes)


def get_known_fractures(G: nx.MultiDiGraph, node_or_edge_id: str) -> QueryResult:
    """Fractures attached to a node (node.fractures[]) or an edge (edge.fractures[])."""
    carrier = None
    fracture_ids: list[str] = []
    if node_or_edge_id in G:
        carrier = f"node:{node_or_edge_id}"
        fracture_ids = list(G.nodes[node_or_edge_id].get("fractures", []) or [])
    else:
        ed = _edge_data(G, node_or_edge_id)
        if ed is not None:
            carrier = f"edge:{node_or_edge_id}"
            fracture_ids = list(ed.get("fractures", []) or [])
    if carrier is None:
        return QueryResult("get_known_fractures", None, [], [f"no node/edge '{node_or_edge_id}'"])
    result, evidence = [], []
    for fid in sorted(set(fracture_ids)):
        label = G.nodes[fid].get("label") if fid in G else None
        result.append({"id": fid, "label": label})
        evidence.append(f"{carrier} -[fractures]-> {fid}")
    return QueryResult("get_known_fractures", result, evidence)


def get_regulatory_status(G: nx.MultiDiGraph, edge_id: str) -> QueryResult:
    """The regulation.status of a constitutional edge."""
    ed = _edge_data(G, edge_id)
    if ed is None:
        return QueryResult("get_regulatory_status", None, [], [f"no edge '{edge_id}'"])
    reg = ed.get("regulation") or {}
    status = reg.get("status")
    result = {
        "edge": edge_id,
        "status": status,
        "authority_owner": reg.get("authority_owner"),
        "recovery_owner": reg.get("recovery_owner"),
    }
    return QueryResult(
        "get_regulatory_status", result, [f"edge:{edge_id}.regulation.status = {status}"]
    )


def get_invariants(G: nx.MultiDiGraph, node_or_edge_id: str) -> QueryResult:
    """Invariants a node/edge implicates via its fractures' `violates` edges.

    For an edge or organ: gather its fractures -> each fracture's outbound
    `violates` edges -> the invariant nodes. For a fracture id: its own
    `violates` edges directly.
    """
    fractures: list[str] = []
    origin = None
    if node_or_edge_id in G and G.nodes[node_or_edge_id].get("type") == "fracture":
        origin = f"fracture:{node_or_edge_id}"
        fractures = [node_or_edge_id]
    elif node_or_edge_id in G:
        origin = f"node:{node_or_edge_id}"
        fractures = list(G.nodes[node_or_edge_id].get("fractures", []) or [])
    else:
        ed = _edge_data(G, node_or_edge_id)
        if ed is not None:
            origin = f"edge:{node_or_edge_id}"
            fractures = list(ed.get("fractures", []) or [])
    if origin is None:
        return QueryResult("get_invariants", None, [], [f"no node/edge '{node_or_edge_id}'"])

    invariants, evidence = set(), []
    for fid in sorted(set(fractures)):
        if fid not in G:
            continue
        for _u, v, k, d in G.out_edges(fid, keys=True, data=True):
            if d.get("type") == "violates":
                invariants.add(v)
                if origin != f"fracture:{fid}":
                    evidence.append(f"{origin} -[fractures]-> {fid}")
                evidence.append(_edge_path(fid, "violates", v, k))
    return QueryResult("get_invariants", sorted(invariants), sorted(set(evidence)))


def get_deferred_slices(G: nx.MultiDiGraph, organ_id: str) -> QueryResult:
    """Slices an organ explicitly defers (outbound `deferred_to` edges)."""
    if organ_id not in G:
        return QueryResult("get_deferred_slices", None, [], [f"no node '{organ_id}'"])
    slices, evidence = [], []
    for _u, v, k, d in G.out_edges(organ_id, keys=True, data=True):
        if d.get("type") == "deferred_to":
            slices.append(v)
            evidence.append(_edge_path(organ_id, "deferred_to", v, k))
    return QueryResult("get_deferred_slices", sorted(slices), sorted(evidence))


# --- organism-level finders (§4.3) -------------------------------------------

def find_unregulated_edges(G: nx.MultiDiGraph) -> QueryResult:
    """Constitutional edges whose regulation.status is absent or unknown."""
    hits, evidence = [], []
    for _u, _v, k, d in _iter_edges(G):
        if d.get("constitutional") is not True:
            continue
        status = (d.get("regulation") or {}).get("status")
        if status in {"absent", "unknown"}:
            hits.append(k)
            evidence.append(f"edge:{k}.regulation.status = {status}")
    return QueryResult("find_unregulated_edges", sorted(hits), sorted(evidence))


def find_edges_without_recovery_owner(G: nx.MultiDiGraph) -> QueryResult:
    """Constitutional edges with a null recovery_owner (obligation without a
    named recoverer — violates inv-09 organism-wide)."""
    hits, evidence = [], []
    for _u, _v, k, d in _iter_edges(G):
        if d.get("constitutional") is not True:
            continue
        reg = d.get("regulation") or {}
        if reg.get("recovery_owner") is None:
            hits.append(k)
            evidence.append(f"edge:{k}.regulation.recovery_owner = null")
    return QueryResult("find_edges_without_recovery_owner", sorted(hits), sorted(evidence))


def find_meanings_with_multiple_authors(G: nx.MultiDiGraph) -> QueryResult:
    """THE load-bearing detector (§3.1). Authored-meaning nodes with >=2 inbound
    `authors` edges. A dual-authored meaning that is contested/disputed is a
    SPLIT-BRAIN reported as a fracture — never as two legitimate owners."""
    authors_by_meaning: dict[str, list[str]] = {}
    for u, v, _k, d in _iter_edges(G):
        if d.get("type") == "authors":
            authors_by_meaning.setdefault(v, []).append(u)

    result, evidence = [], []
    for meaning in sorted(authors_by_meaning):
        authors = authors_by_meaning[meaning]
        if len(authors) < 2:
            continue
        node = G.nodes.get(meaning, {})
        contested = bool((node.get("attributes") or {}).get("contested")) or (
            node.get("confidence") == "disputed"
        )
        result.append(
            {
                "meaning": meaning,
                "authors": sorted(authors),
                "contested": contested,
                "classification": "split_brain_fracture" if contested else "co_authored",
            }
        )
        for a in sorted(authors):
            evidence.append(_edge_path(a, "authors", meaning))
    return QueryResult(
        "find_meanings_with_multiple_authors",
        result,
        sorted(evidence),
        ["contested dual-authorship is a fracture, not legitimate canon"],
    )


# --- convenience: run the whole catalog (for a markdown/YAML report) ----------

def run_all(G: nx.MultiDiGraph) -> list[QueryResult]:
    """Run the parameterless finders + the RS->Loyalty exemplar lookups."""
    return [
        find_meanings_with_multiple_authors(G),
        find_unregulated_edges(G),
        find_edges_without_recovery_owner(G),
        get_regulatory_status(G, "e3"),
        get_downstream_consumers(G, "rating-slip-service"),
        get_authored_meaning(G, "meaning-accrual-basis"),
        get_known_fractures(G, "loyalty-service"),
        get_invariants(G, "e3"),
        get_deferred_slices(G, "loyalty-service"),
        get_relationship(G, "loyalty-service", "rating-slip-service"),
        get_surfaces_rendering(G, "meaning-accrual-basis"),
        get_organ(G, "loyalty-service"),
    ]


def main() -> int:
    """Emit a machine-consumable YAML report of the catalog (read-only output)."""
    import yaml  # local import; only needed for the report path

    G = load_graph()
    payload = {
        "graph_version": G.graph["graph_version"],
        "source_file": G.graph["source_file"],
        "queries": [
            {
                "query": r.query,
                "result": r.result,
                "traversal_evidence": r.traversal_evidence,
                "notes": r.notes,
            }
            for r in run_all(G)
        ],
    }
    print(yaml.safe_dump(payload, sort_keys=False, default_flow_style=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
