"""sgsl/evidence.py — WS3: `get_evidence(claim_type, claim_id, seam_id=None)`.

Per PRD-095 Appendix A item 2 / DEC-095-5 (audit C2): `claim_id` is always an
EXISTING VALUE — never a positional dot-path, never invented — read verbatim
off one of five underlying fields. This is true of every namespace, but the
NAME of the namespace is not uniformly an existing field name (corrected
post-H9-ratification, DA Finding C — the wording below previously overstated
this):

  - `invariant_id` / `edge_id`  — the namespace name IS the existing field's
    own name (`control_coverage[].invariant_id`; the seam/edge id itself).
  - `finding_id` / `rule_id` / `control_id` — WS3-INTRODUCED labels layered
    over three DIFFERENTLY-NAMED existing fields (grep-confirmed: no literal
    `finding_id`/`rule_id`/`control_id` field exists anywhere in
    `steward_report.py`/`queries.py`):
      `finding_id` -> `authority_site.observed_competing_sites[].site`
      `rule_id`    -> `governed_by[].decision_id`
      `control_id` -> `decision_binding.implementation_posture[].posture`
    (see each `_find_*` function's own docstring below for the exact
    per-namespace mapping). These three names exist so a caller has one
    uniform taxonomy to address five differently-shaped existing bindings —
    the taxonomy is new; the values it looks up are not.

Those five namespaces are not guaranteed collision-free against each other
as bare strings, so `claim_type` is promoted to a SEPARATE required, typed
field (`sgsl.contract.ClaimType`) rather than folded into one namespaced
string (e.g. never `"invariant:inv-one-theo-authority"`). A positional
locator may still be attached to each result item as `EvidenceItem.
source_path` for debugging convenience only — `(claim_type, claim_id)` is
always the identity used to find a claim's evidence, never the position it
happens to occupy in a list.

This module reads the SAME evidence data `steward_report.py` already carries
(the `governance_binding` block a curated edge/seam carries — the identical
source `evaluate_seam`, WS2, already reads via
`steward_report._read_governance_binding`) — it does not extract, relocate,
or duplicate any of that logic, and it does not introduce a second evidence
store/ledger/graph (ADR-066: exposes, normalizes; AC-10).

Import posture (EXEC-095 DEC-095-1 / audit P0-1 fix): identical flat
sibling-import convention as `sgsl/service.py` — `steward_report` and
`load_graph` are imported as flat top-level names, relying on
`tools/organism-graph/` itself being on `sys.path`. `sgsl` is a real
subpackage, so `contract.py` is imported relative to it.
"""

from __future__ import annotations

from typing import Any, Callable

import steward_report
from load_graph import load_graph

from sgsl.contract import ClaimType, EvidenceItem, GetEvidenceResult

# v0 is cardinality-1, same as `query_governance`/`evaluate_seam`: the only
# curated seam is `"e3"` (the sole edge currently carrying a
# `governance_binding` block). `seam_id` is accepted as an explicit override
# for forward compatibility with a future multi-seam graph, but v0 has
# exactly one valid value.
_DEFAULT_SEAM_ID = "e3"


def _not_found(
    claim_type: ClaimType, claim_id: str, seam_id: str
) -> GetEvidenceResult:
    """Typed not-found result (never a raise) for an unmatched
    `(claim_type, claim_id)` pair or an uncurated `seam_id` (PRD unhappy path
    A). Reuses the WS1/WS2 `"unsupported_scope"` placeholder status rather
    than inventing a divergent convention ahead of WS6's formal taxonomy.
    """
    return GetEvidenceResult(
        status="unsupported_scope",
        claim_type=claim_type,
        claim_id=claim_id,
        seam_id=seam_id,
        evidence=[],
    )


def _evidence_item(block: dict[str, Any], source_path: str) -> EvidenceItem:
    """Reshape one existing `{path, anchor, ...}` provenance block (verbatim,
    ADR-066: exposes) into the typed `EvidenceItem` carrier. `source_path` is
    the positional locator this block was found at — debug-only, never the
    lookup identity (DEC-095-5).
    """
    anchor = block.get("anchor")
    return EvidenceItem(
        evidence_path=block.get("path"),
        evidence_anchor=str(anchor) if anchor is not None else None,
        claim=block.get("claim"),
        source_type=block.get("source_type"),
        ratification_record=block.get("ratification_record"),
        cited_by=block.get("cited_by"),
        source_path=source_path,
    )


def _find_invariant(binding: dict[str, Any], claim_id: str) -> list[EvidenceItem] | None:
    """`invariant_id` namespace — `governance_binding.control_coverage[]`."""
    for i, inv in enumerate(binding.get("control_coverage") or []):
        if inv.get("invariant_id") != claim_id:
            continue
        items: list[EvidenceItem] = []
        for j, ev in enumerate(inv.get("bound_evidence") or []):
            items.append(
                _evidence_item(ev, f"control_coverage[{i}].bound_evidence[{j}]")
            )
        gap_source = inv.get("gap_source")
        if gap_source:
            items.append(_evidence_item(gap_source, f"control_coverage[{i}].gap_source"))
        return items
    return None


def _find_rule(binding: dict[str, Any], claim_id: str) -> list[EvidenceItem] | None:
    """`rule_id` namespace — `governance_binding.governed_by[].decision_id`."""
    for i, entry in enumerate(binding.get("governed_by") or []):
        if entry.get("decision_id") == claim_id:
            return [_evidence_item(entry, f"governed_by[{i}]")]
    return None


def _find_control(binding: dict[str, Any], claim_id: str) -> list[EvidenceItem] | None:
    """`control_id` namespace — `decision_binding.implementation_posture[].posture`."""
    decision_binding = binding.get("decision_binding") or {}
    for i, posture in enumerate(decision_binding.get("implementation_posture") or []):
        if posture.get("posture") == claim_id:
            evidence = posture.get("evidence") or {}
            return [
                _evidence_item(
                    evidence, f"decision_binding.implementation_posture[{i}].evidence"
                )
            ]
    return None


def _find_finding(binding: dict[str, Any], claim_id: str) -> list[EvidenceItem] | None:
    """`finding_id` namespace — `authority_site.observed_competing_sites[].site`."""
    site = binding.get("authority_site") or {}
    for i, competing in enumerate(site.get("observed_competing_sites") or []):
        if competing.get("site") == claim_id:
            evidence = competing.get("evidence") or {}
            return [
                _evidence_item(
                    evidence,
                    f"authority_site.observed_competing_sites[{i}].evidence",
                )
            ]
    return None


def _find_edge(
    binding: dict[str, Any], seam_id: str, claim_id: str
) -> list[EvidenceItem] | None:
    """`edge_id` namespace — the seam itself; evidence is the authority
    site's own provenance citation for the whole `governance_binding`."""
    if claim_id != seam_id:
        return None
    provenance = (binding.get("authority_site") or {}).get("provenance")
    if not provenance:
        return None
    return [_evidence_item(provenance, "authority_site.provenance")]


# Dispatch table for the four claim_type kinds that are looked up inside the
# governance_binding block by a simple (binding, claim_id) -> items search.
# "edge" is handled separately (`_find_edge`) because its identity is the
# seam_id itself, not a nested field within the binding.
_LOOKUPS: dict[str, Callable[[dict[str, Any], str], list[EvidenceItem] | None]] = {
    "finding": _find_finding,
    "rule": _find_rule,
    "control": _find_control,
    "invariant": _find_invariant,
}


def get_evidence(
    claim_type: ClaimType, claim_id: str, seam_id: str | None = None
) -> GetEvidenceResult:
    """Look up the evidence backing one claim, addressed directly by
    `(claim_type, claim_id)` — never by position (PRD Appendix A item 2,
    DEC-095-5).

    v0 is cardinality-1, same as `query_governance`/`evaluate_seam`: the only
    curated seam whose `governance_binding` this can search is `"e3"`
    (`seam_id` defaults to it; an explicit non-`"e3"` override is accepted
    for forward compatibility but resolves to a typed not-found result in
    v0, since no other seam carries a `governance_binding` block).

    Returns a typed not-found result — never raises — when the seam itself
    cannot be resolved (missing edge / missing `governance_binding`) or when
    no claim of the given `claim_type` matches `claim_id` within it. This is
    the same fail-typed posture `query_governance`/`evaluate_seam` already
    use for an uncurated request (PRD unhappy path A).

    The graph is loaded fresh via `load_graph.load_graph()` — never through a
    caller-supplied `MultiDiGraph` (AC-6/P5).
    """
    resolved_seam_id = seam_id or _DEFAULT_SEAM_ID

    try:
        graph = load_graph()
        binding = steward_report._read_governance_binding(graph, resolved_seam_id)
    except steward_report.StewardReportError:
        return _not_found(claim_type, claim_id, resolved_seam_id)

    if claim_type == "edge":
        items = _find_edge(binding, resolved_seam_id, claim_id)
    else:
        lookup = _LOOKUPS.get(claim_type)
        items = lookup(binding, claim_id) if lookup is not None else None

    if not items:
        return _not_found(claim_type, claim_id, resolved_seam_id)

    return GetEvidenceResult(
        status="ok",
        claim_type=claim_type,
        claim_id=claim_id,
        seam_id=resolved_seam_id,
        evidence=items,
    )
