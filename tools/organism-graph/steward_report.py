#!/usr/bin/env python3
"""steward_report.py — Phase 4 mechanical-tier steward_ruling backend.

Governed by PRD-H-P4-steward-ruling-skill-v0.md (Appendix A field→query wiring,
FR-1..FR-7) and ORG-GRAPH-PHASE-LEDGER-001 Phase 4. The deterministic report
backend beneath the constitutional-graph-steward skill: it loads the frozen
organism graph (load_graph.py, fail-closed), reads it ONLY through the Phase-3
query catalog (queries.py) plus the two permitted read-only e3 regulation reads
(DEC D1 = Option A, FROZEN — Appendix C), and emits the MECHANICAL tier of a
steward_ruling concretely with the JUDGMENT tier stubbed as the sentinel
`requires_skill_judgment` (scaffold §8 Decision 4). The skill overwrites the
sentinels; this backend never adjudicates admissibility (FR-5).

Read-only is structural: the graph is frozen, this module contains NO writers,
and the only subprocess is a read-only `git hash-object` of the sidecar
(FR-7 reproducibility). Nothing is written to the filesystem — the ruling is
printed to stdout as YAML, and ONLY after it self-validates GREEN against
STEWARD-RULING-SCHEMA-v0.yaml (FR-6 fail-closed: an invalid ruling is refused
with errors on stderr and a non-zero exit).

Mechanical escalation (FR-4): `human_decision_required` is DERIVED — true iff
`authority_status == contested` — never authored, so the FIB §15 routing of a
constitutional-identity question cannot be silently forgotten.

Request mapping is `curated_v0` (scaffold §5 P3-5): the request label is looked
up in a curated table; no NL/RAG inference. An uncurated request fails closed.

Usage:
  python tools/organism-graph/steward_report.py
  python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

# Fail-closed dependency guard (NFR-6) — a clean/wrong interpreter must fail
# loudly with the install hint, mirroring validate_graph.py.
try:
    import yaml
except ImportError:  # pragma: no cover
    print("FATAL: pyyaml not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

try:
    import networkx as nx  # noqa: F401  (required by load_graph/queries)
except ImportError:  # pragma: no cover
    print("FATAL: networkx not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

try:
    from jsonschema import Draft202012Validator
except ImportError:  # pragma: no cover
    print("FATAL: jsonschema not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

# Sibling modules (same tools/organism-graph/ dir). When this file runs as a
# script, its dir is sys.path[0], so these imports — and the REPO_ROOT-relative
# paths inside validate_graph — resolve regardless of the caller's CWD (NFR-5).
from load_graph import GraphLoadError, load_graph
from validate_graph import DELIVERABLES_DIR, REPO_ROOT, SIDECAR_PATH, load_yaml
import queries

# The frozen ruling contract the CLI self-validates against (FR-6 fail-closed).
RULING_SCHEMA_PATH = DELIVERABLES_DIR / "STEWARD-RULING-SCHEMA-v0.yaml"

SENTINEL = "requires_skill_judgment"
DEFAULT_REQUEST = "stabilize loyalty accrual"

# Inline arrow guard carried on `consumes` edges so prose/queries downstream
# cannot flip the stored direction (FR-3, scaffold §5 P3-6).
ARROW_CONVENTION = (
    "consumes = consumer->producer; data flows producer->consumer (RatingSlip->Loyalty)"
)

# curated_v0 request→node mapping (scaffold §5 P3-5). v0 carries exactly the
# RS->Loyalty exemplar; any inference-based mapping is a §16 expansion concern.
CURATED_REQUESTS: dict[str, dict[str, str]] = {
    "stabilize loyalty accrual": {
        "subject_organ": "loyalty-service",
        "counterpart_organ": "rating-slip-service",
        "edge_id": "e3",
        "meaning_id": "meaning-accrual-basis",
    },
}


class StewardReportError(RuntimeError):
    """Raised when a mechanical field cannot be sourced — the fail-closed gate."""


def _edge_order(edge_id: str) -> tuple:
    """Natural-order key for register edge ids (e3 < e7 < e10, not e10 < e3)."""
    m = re.fullmatch(r"e(\d+)", edge_id)
    if m:
        return (0, int(m.group(1)), edge_id)
    return (1, 0, edge_id)


def compute_graph_artifact_sha() -> str:
    """Read-only `git hash-object` of the sidecar (FR-7). No mutation, no write."""
    proc = subprocess.run(
        ["git", "hash-object", str(SIDECAR_PATH)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    sha = proc.stdout.strip()
    if proc.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise StewardReportError(
            f"git hash-object failed for {SIDECAR_PATH.name}: "
            f"rc={proc.returncode} stderr={proc.stderr.strip()!r}"
        )
    return sha


def _read_e3_regulation_scalars(G: nx.MultiDiGraph, edge_id: str) -> tuple[str, str]:
    """DEC D1 = Option A (FROZEN, PRD Appendix C): `temporal_posture` and
    `failure_detection` are not surfaced by any Phase-3 query, so they are read
    DIRECTLY off the frozen edge's regulation block — a permitted read-only
    attribute read; `queries.py` is untouched (NFR-3).

    The sidecar attribute `failure_detection` maps to the ruling field
    `failure_visibility`; the ruling never carries a field literally named
    `failure_detection`. The direct-read provenance is emitted as inline YAML
    comments on the two scalar lines (_annotate_direct_read_provenance,
    DEC-BUILD-1), not as a data field.
    """
    loc = G.graph["edge_index"].get(edge_id)
    if loc is None:
        raise StewardReportError(f"edge '{edge_id}' not found in edge_index")
    u, v, key = loc
    regulation = G.edges[u, v, key].get("regulation") or {}
    temporal_posture = regulation.get("temporal_posture")
    failure_visibility = regulation.get("failure_detection")
    if temporal_posture is None or failure_visibility is None:
        raise StewardReportError(
            f"edge '{edge_id}' regulation block is missing temporal_posture "
            f"and/or failure_detection — cannot source the Option-A scalars"
        )
    return temporal_posture, failure_visibility


def _annotate_direct_read_provenance(text: str, edge_id: str) -> str:
    """DEC-BUILD-1 (orchestrator ruling, 2026-07-09): PRD-H-P4 Appendix A shows
    a `direct_graph_evidence:` block for the two Option-A direct reads, but the
    frozen STEWARD-RULING-SCHEMA-v0 (`additionalProperties: false`, "FROZEN for
    v0: no additive fields without a schema version bump") and the golden
    (commit 09cf561f) record that provenance as inline YAML COMMENTS on the two
    scalar lines. Comment-form is chosen to honor the frozen contract + the
    EXEC Out-of-Scope wall (no schema expansion): comments are invisible to
    yaml.safe_load, so the parsed ruling stays schema-shaped, while raw stdout
    still carries the grep-able direct-read evidence strings.
    """
    annotations = {
        "temporal_posture:": f"# {edge_id}.regulation.temporal_posture (L-07)",
        "failure_visibility:": f"# {edge_id}.regulation.failure_detection",
    }
    out = []
    for line in text.splitlines():
        for key, comment in annotations.items():
            if line.startswith(key):  # top-level ruling scalars only
                line = f"{line}         {comment}"
                break
        out.append(line)
    return "\n".join(out) + "\n"


def build_ruling(G: nx.MultiDiGraph, request: str) -> dict:
    """Assemble the steward_ruling: mechanical tier concrete per the Appendix-A
    wiring, judgment tier as `requires_skill_judgment` sentinels (FR-5)."""
    mapping = CURATED_REQUESTS.get(request)
    if mapping is None:
        raise StewardReportError(
            f"request {request!r} is not in the curated_v0 map "
            f"({sorted(CURATED_REQUESTS)}); v0 does no NL/RAG inference (scaffold §5 P3-5)"
        )
    subject = mapping["subject_organ"]
    counterpart = mapping["counterpart_organ"]
    edge_id = mapping["edge_id"]
    meaning_id = mapping["meaning_id"]

    # --- Phase-3 query calls (Appendix A) ------------------------------------
    rel = queries.get_relationship(G, subject, counterpart)
    authored = queries.get_authored_meaning(G, meaning_id)
    meanings = queries.find_meanings_with_multiple_authors(G)
    invariants = queries.get_invariants(G, edge_id)
    fractures = queries.get_known_fractures(G, subject)
    deferred = queries.get_deferred_slices(G, subject)
    hazards = queries.find_edges_without_recovery_owner(G)
    reg = queries.get_regulatory_status(G, edge_id)

    if not rel.result:
        raise StewardReportError(f"no edges between '{subject}' and '{counterpart}'")
    if reg.result is None:
        raise StewardReportError(f"no regulatory status for edge '{edge_id}'")
    if fractures.result is None or authored.result is None:
        raise StewardReportError(f"curated nodes missing for request {request!r}")

    # --- affected_edges: stored direction verbatim (FR-3 — never flipped) ----
    affected_edges = []
    for r in rel.result:  # already sorted by id (queries.py determinism §6.2)
        entry = {
            "id": r["id"],
            "from": r["from"],
            "to": r["to"],
            "type": r["type"],
            "constitutional": r["constitutional"],
        }
        if r["type"] == "consumes":
            entry["arrow_convention"] = ARROW_CONVENTION
        affected_edges.append(entry)

    # --- affected_organs: producer first, then consumer, per affected edge ---
    # (golden order: [rating-slip-service, loyalty-service]).
    affected_organs: list[str] = []
    for r in rel.result:
        for organ in (r["to"], r["from"]):
            if organ not in affected_organs:
                affected_organs.append(organ)

    # --- affected_meanings: the load-bearing detector, curated filter --------
    affected_meanings = [
        {
            "id": m["meaning"],
            "authors": m["authors"],
            "contested": m["contested"],
            "classification": m["classification"],
        }
        for m in meanings.result
        if m["meaning"] == meaning_id
    ]

    # --- observed_sibling_hazards: recorded, never prerequisited (P3-4) ------
    affected_edge_ids = {e["id"] for e in affected_edges}
    observed_sibling_hazards = sorted(
        set(hazards.result) - affected_edge_ids, key=_edge_order
    )

    # --- flat regulation scalars (1:1 with the e3 regulation block) ----------
    authority_status = reg.result["authority_owner"]
    obligation_status = reg.result["status"]
    recovery_owner = reg.result["recovery_owner"]
    temporal_posture, failure_visibility = _read_e3_regulation_scalars(G, edge_id)

    # --- mechanical escalation (FR-4): derived, never authored ---------------
    human_decision_required = authority_status == "contested"

    # --- traversal_evidence: verbatim query paths, golden-locked order -------
    # Concatenated in a FIXED query-call order (relationship -> authorship ->
    # invariants -> fractures -> deferred slices); each query's list is already
    # deterministically sorted by queries.py (§6.2), so the assembled list is
    # byte-stable across runs (NFR-2) and independent of networkx edge-iteration
    # order. The authorship paths come from get_authored_meaning (edge-id
    # tagged), matching the golden; the sibling-hazard and regulation-scalar
    # reads are justified by their result fields' 1:1 attribute mapping and the
    # inline direct-read comments rather than projected here (golden parity).
    traversal_evidence = (
        list(rel.traversal_evidence)
        + list(authored.traversal_evidence)
        + list(invariants.traversal_evidence)
        + list(fractures.traversal_evidence)
        + list(deferred.traversal_evidence)
    )

    return {
        # ── request envelope ────────────────────────────────────────────────
        "request": request,
        "request_mapping": "curated_v0",
        "graph_version": G.graph["graph_version"],
        "graph_artifact_sha": compute_graph_artifact_sha(),
        # ── mechanical tier (concrete) ──────────────────────────────────────
        "traversal_evidence": traversal_evidence,
        "affected_organs": affected_organs,
        "affected_edges": affected_edges,
        "affected_meanings": affected_meanings,
        "implicated_invariants": list(invariants.result),
        "known_fractures": [f["id"] for f in fractures.result],
        "observed_sibling_hazards": observed_sibling_hazards,
        "authority_status": authority_status,
        "temporal_posture": temporal_posture,
        "obligation_status": obligation_status,
        "failure_visibility": failure_visibility,
        "recovery_owner": recovery_owner,
        "human_decision_required": human_decision_required,
        # ── judgment tier (sentinels — the skill overwrites; FR-5) ──────────
        "human_decision_reason": SENTINEL,
        "admissibility": {
            "decision": SENTINEL,
            "admitted_scope": SENTINEL,
            "explicit_exclusions": SENTINEL,
            "containment": SENTINEL,
        },
        "next_artifact": SENTINEL,
    }


def self_validate(ruling: dict) -> list[str]:
    """FR-6 — validate the assembled ruling against the frozen ruling contract
    (STEWARD-RULING-SCHEMA-v0.yaml) under Draft202012Validator. Returns error
    strings; the caller refuses to print an invalid ruling (fail-closed)."""
    if not RULING_SCHEMA_PATH.is_file():
        raise StewardReportError(f"ruling schema not found: {RULING_SCHEMA_PATH}")
    schema = load_yaml(RULING_SCHEMA_PATH)
    validator = Draft202012Validator(schema)
    errors = []
    for e in sorted(validator.iter_errors(ruling), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in e.path) or "(root)"
        errors.append(f"[ruling-schema] {loc}: {e.message}")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Emit the mechanical tier of a steward_ruling (read-only)."
    )
    ap.add_argument(
        "--request",
        default=DEFAULT_REQUEST,
        help=f"curated request label (default: {DEFAULT_REQUEST!r})",
    )
    args = ap.parse_args()

    try:
        G = load_graph()
        ruling = build_ruling(G, args.request)
        errors = self_validate(ruling)
    except (GraphLoadError, StewardReportError) as exc:
        print(f"RED: {exc}", file=sys.stderr)
        return 1

    if errors:
        print(
            f"RED: ruling failed self-validation against {RULING_SCHEMA_PATH.name} "
            f"({len(errors)} error(s)); refusing to print (FR-6 fail-closed):",
            file=sys.stderr,
        )
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1

    text = yaml.safe_dump(ruling, sort_keys=False, default_flow_style=False)
    edge_id = CURATED_REQUESTS[args.request]["edge_id"]
    print(_annotate_direct_read_provenance(text, edge_id), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
