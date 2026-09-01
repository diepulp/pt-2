"""sgsl — Software Governance Semantic Layer, Lane 1 v0 exemplar (e3).

Thin, typed, in-process access surface over the existing organism-graph
mechanical tooling (`steward_report.py`, `queries.py`, `load_graph.py`).
Nothing in this package reimplements graph logic — it exposes, composes,
types, and bounds what those modules already produce (ADR-066).

Built incrementally across EXEC-095's WS1-WS7; this file only marks the
package boundary and stays otherwise empty.
"""

from __future__ import annotations
