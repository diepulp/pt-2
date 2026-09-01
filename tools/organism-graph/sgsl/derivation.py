"""sgsl/derivation.py — WS4: typed carrier for an already-documented
derivation-provenance fact (FIB §6.4).

This module does NOT introduce a new fact. It promotes an already-true fact
that already exists in prose form in `steward_report.py` to a typed
`sgsl.contract.DerivationRecord` (ADR-066: exposes, types — nothing here is
composed from multiple existing sources, per EXEC-095 WS4's own scope note).

The fact, verbatim from its two existing homes in `steward_report.py`:

  - `_read_governance_binding`'s docstring: "DEC-094-4 — read the frozen
    `governance_binding` block DIRECTLY off the edge. `queries.py` is NOT
    extended. This is the same posture the frozen D1 = Option A already
    established for the two regulation scalars: the governance binding is a
    read-only attribute read off a frozen edge, and adding a query wrapper
    would imply the catalog owns a traversal it does not."

  - `_annotate_direct_read_provenance`'s docstring: "DEC-BUILD-1 (orchestrator
    ruling, 2026-07-09): ... the frozen STEWARD-RULING-SCHEMA-v0
    (`additionalProperties: false`, 'FROZEN for v0: no additive fields
    without a schema version bump') and the golden (commit 09cf561f) record
    that provenance as inline YAML COMMENTS on the two scalar lines."

Both describe the SAME derivation posture (DEC-094-4 / "D1 = Option A" direct
read, off the frozen edge, no query-catalog wrapper) for every governance
fact `steward_report.build_ruling` emits — this is the one deterministic
rule/constraint identifier the codebase currently documents for "how was this
result derived", so `_DERIVATION_RULE_ID` below is pinned to it rather than
invented.

`rule_version` and `graph_version` are likewise NOT a new versioning scheme:
they echo `steward_report.RULING_SCHEMA_VERSION` (the ratified contract
version the backend emits against, "0.1.0" as of the WS3 re-freeze) and the
frozen sidecar's own `graph_version` label (`G.graph["graph_version"]`, set
by `load_graph.load_graph()` from the sidecar document), the same two values
`sgsl.contract.DerivationProvenance` already carries via WS1's
`query_governance` wiring.

Import posture (EXEC-095 DEC-095-1): identical flat sibling-import
convention as `sgsl/service.py` / `sgsl/evidence.py` — `steward_report` and
`load_graph` are imported as flat top-level names, relying on
`tools/organism-graph/` itself being on `sys.path`. `sgsl` is a real
subpackage, so `contract.py` is imported relative to it.

WS4 scope note: this module is NOT wired into `sgsl/service.py`'s
`query_governance` / `evaluate_seam` assembly here — that finding-level
integration is WS5's job. WS4 only needs `DerivationRecord` to exist as a
well-defined type and `build_derivation_record` to construct a real,
non-placeholder instance of it.
"""
from __future__ import annotations

import steward_report
from load_graph import load_graph

from sgsl.contract import DerivationRecord

# DEC-094-4 / "D1 = Option A" (see module docstring above) — the one
# deterministic derivation rule this codebase currently documents for every
# sgsl capability's governance-fact lookups: a direct, read-only attribute
# read off the frozen edge, never a new query-catalog traversal.
_DERIVATION_RULE_ID = "DEC-094-4"


def build_derivation_record(
    capability_invoked: str,
    *,
    graph_version: str | None = None,
) -> DerivationRecord:
    """Construct a `DerivationRecord` for one sgsl capability invocation.

    `derivation_rule_id` is always `_DERIVATION_RULE_ID` (DEC-094-4) — v0 has
    exactly one documented derivation rule, and this function does not invent
    a second one.

    `rule_version` is read live off `steward_report.RULING_SCHEMA_VERSION`,
    never hardcoded a second time in this module.

    `graph_version` is read live off the frozen graph
    (`load_graph().graph["graph_version"]`) when the caller does not already
    have it in hand. A caller that already loaded a graph or already holds a
    ruling dict (e.g. `query_governance`'s `ruling["graph_version"]`) should
    pass it explicitly rather than pay for a second `load_graph()` call.
    """
    if graph_version is None:
        graph = load_graph()
        graph_version = graph.graph.get("graph_version")

    return DerivationRecord(
        capability_invoked=capability_invoked,
        derivation_rule_id=_DERIVATION_RULE_ID,
        rule_version=steward_report.RULING_SCHEMA_VERSION,
        graph_version=graph_version,
    )
