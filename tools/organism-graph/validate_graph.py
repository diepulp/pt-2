#!/usr/bin/env python3
"""validate_graph.py — local gate for the organism-graph sidecar (Phase 2).

Governed by PRD-H-P2-organism-graph-sidecar-v0.md (§3 FR-1..FR-4, §5 acceptance)
and ORG-GRAPH-DIRECTION-ALIGNMENT-001 (§6 evidence discipline). Local-only: no
CI, no network. Nonzero exit on any failure.

Two obligations, both enforced here:
  Tier A (mirror completeness, SC-M1..M5) — the sidecar must equal the ratified
    constitution's inventory: all 17 organs, all 22 register edges (e1..e22), all
    8 fractures (f-1..f-8). A projection that silently drops a fracture or edge
    is the split-brain this program exists to prevent.
  Tier B (deep exemplar, SC-1..SC-4) — the RS->Loyalty (e3) slice carries the
    structure Phases 3-4 assert on: contested authorship modeled as *disputed*,
    e3 absent-regulation + null recovery-owner.

Checks JSON Schema cannot express (FR-3):
  - referential integrity (edge.from/to, node.fractures[], edge.fractures[])
  - no orphan authority (every node/edge carries evidence)
  - constitutional-edge completeness (constitutional:true => regulation block)
  - evidence-path existence (every evidence[].path resolves on disk)
  - confidence/authority derivation (unknown|disputed edges are retained but
    reported as authority-INELIGIBLE; existence allowed, authority-use denied —
    no `authoritative` field is stored; the frozen schema forbids it)
  - Tier A completeness diff + Tier B exemplar shape

Usage:
  python tools/organism-graph/validate_graph.py                # validate sidecar (green/red)
  python tools/organism-graph/validate_graph.py --file X.yaml   # validate a specific file
  python tools/organism-graph/validate_graph.py --negative      # FR-4: expect the malformed
                                                                #   fixture to be REJECTED
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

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

# tools/organism-graph/validate_graph.py -> parents[2] == repo root
REPO_ROOT = Path(__file__).resolve().parents[2]
HARNESS_DIR = REPO_ROOT / "docs" / "00-vision" / "agentic-loop" / "agentic-harness"
# Canonical source-of-truth artifacts live under 40-deliverables/ (2026-07-08 reorg).
DELIVERABLES_DIR = HARNESS_DIR / "40-deliverables"
SCHEMA_PATH = DELIVERABLES_DIR / "organism.schema.json"
SIDECAR_PATH = DELIVERABLES_DIR / "D3LT-ORGANISM-GRAPH-v0.yaml"
CONSTITUTION_PATH = DELIVERABLES_DIR / "D3LT-ORGANISM-CONSTITUTION-v0.md"
NEGATIVE_PATH = Path(__file__).resolve().parent / "negative-test.yaml"

# --- Tier A expected inventory (mirror of the ratified constitution) -----------
EXPECTED_ORGANS = {
    "casino-service", "player-service", "visit-service", "rating-slip-service",
    "loyalty-service", "table-context-service", "floor-layout-service",
    "player-financial-service", "mtl-service", "player-import-service",
    "shift-intelligence-service", "email-service", "pilot-containment-service",
    "player-timeline-service", "player360-dashboard-service",
    "client-state-lifecycle", "measurement-layer",
}
EXPECTED_EDGES = {f"e{i}" for i in range(1, 23)}           # e1..e22 (register §3.1)
EXPECTED_FRACTURES = {f"f-{i}" for i in range(1, 9)}        # f-1..f-8 (overlay §5)


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.notes: list[str] = []

    def err(self, msg: str) -> None:
        self.errors.append(msg)

    def note(self, msg: str) -> None:
        self.notes.append(msg)

    @property
    def ok(self) -> bool:
        return not self.errors


class _StrDatesLoader(yaml.SafeLoader):
    """SafeLoader that keeps ISO dates as strings (the schema types provenance
    fields as string/format:date). Without this, PyYAML coerces 2026-07-07 into a
    datetime.date and every provenance field fails schema validation."""


for _ch in list(_StrDatesLoader.yaml_implicit_resolvers):
    _StrDatesLoader.yaml_implicit_resolvers[_ch] = [
        (tag, regexp)
        for (tag, regexp) in _StrDatesLoader.yaml_implicit_resolvers[_ch]
        if tag != "tag:yaml.org,2002:timestamp"
    ]


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as fh:
        return yaml.load(fh, Loader=_StrDatesLoader)


def check_schema(doc, schema, rep: Report) -> None:
    validator = Draft202012Validator(schema)
    for e in sorted(validator.iter_errors(doc), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in e.path) or "(root)"
        rep.err(f"[schema] {loc}: {e.message}")


def index_nodes(doc):
    return {n["id"]: n for n in doc.get("nodes", []) if isinstance(n, dict) and "id" in n}


def check_referential_integrity(doc, nodes, rep: Report) -> None:
    ids = set(nodes)
    fracture_ids = {nid for nid, n in nodes.items() if n.get("type") == "fracture"}
    for e in doc.get("edges", []):
        eid = e.get("id", "<no-id>")
        for end in ("from", "to"):
            ref = e.get(end)
            if ref not in ids:
                rep.err(f"[ref] edge {eid}: {end}='{ref}' does not resolve to a node")
        for fr in e.get("fractures", []) or []:
            if fr not in fracture_ids:
                rep.err(f"[ref] edge {eid}: fractures[] '{fr}' is not a fracture node")
    for nid, n in nodes.items():
        for fr in n.get("fractures", []) or []:
            if fr not in fracture_ids:
                rep.err(f"[ref] node {nid}: fractures[] '{fr}' is not a fracture node")


def check_evidence(doc, nodes, rep: Report) -> None:
    """No orphan authority + evidence-path existence."""
    def check_items(kind, ident, items):
        if not items:
            rep.err(f"[orphan] {kind} {ident}: no evidence (orphan authority)")
            return
        for ev in items:
            path = ev.get("path")
            if not path:
                rep.err(f"[evidence] {kind} {ident}: evidence entry missing 'path'")
                continue
            if not (REPO_ROOT / path).is_file():
                rep.err(f"[evidence] {kind} {ident}: path does not exist on disk: {path}")

    for nid, n in nodes.items():
        check_items("node", nid, n.get("evidence"))
    for e in doc.get("edges", []):
        check_items("edge", e.get("id", "<no-id>"), e.get("evidence"))


def check_constitutional_edges(doc, rep: Report) -> None:
    """constitutional:true => regulation block present (FR-3)."""
    for e in doc.get("edges", []):
        if e.get("constitutional") is True and not e.get("regulation"):
            rep.err(f"[reg] edge {e.get('id')}: constitutional:true but no regulation block")


def check_confidence_authority(doc, rep: Report) -> None:
    """Confidence gate is derived, not stored. unknown|disputed constitutional
    edges are ALLOWED to exist (honest organism state) but are authority-
    ineligible — reported, never rejected (PRD-H-P2 FR-3)."""
    ineligible = [
        e.get("id")
        for e in doc.get("edges", [])
        if e.get("constitutional") is True
        and e.get("confidence") in {"unknown", "disputed"}
    ]
    if ineligible:
        rep.note(
            "authority-ineligible constitutional edges (confidence unknown|disputed; "
            "retained, not authority): " + ", ".join(sorted(ineligible))
        )


def check_provenance_pointer(doc, rep: Report) -> None:
    """The sidecar's generated_from.constitution must resolve on disk. It is the
    ONLY field binding the projection to its ratified source, yet it lives
    outside evidence[] so no other check touches it — a dangling pointer (e.g.
    a pre-reorg path) silently detaches the mirror from its constitution."""
    gen = doc.get("generated_from") or {}
    const = gen.get("constitution")
    if not const:
        rep.err("[provenance] generated_from.constitution is missing")
    elif not (REPO_ROOT / const).is_file():
        rep.err(f"[provenance] generated_from.constitution does not resolve on disk: {const}")


def check_tier_a_completeness(doc, nodes, rep: Report) -> None:
    """SC-M1/M2/M4/M5 — the (now bidirectional) empty-diff completeness check."""
    organs = {nid for nid, n in nodes.items() if n.get("type") == "organ"}
    edges = {e.get("id") for e in doc.get("edges", [])}
    fractures = {nid for nid, n in nodes.items() if n.get("type") == "fracture"}

    missing_organs = EXPECTED_ORGANS - organs
    missing_edges = EXPECTED_EDGES - edges
    missing_fr = EXPECTED_FRACTURES - fractures
    if missing_organs:
        rep.err(f"[tierA] missing organs (SC-M1): {sorted(missing_organs)}")
    if missing_edges:
        rep.err(f"[tierA] missing register edges (SC-M2): {sorted(missing_edges)}")
    if missing_fr:
        rep.err(f"[tierA] missing fractures (SC-M4): {sorted(missing_fr)}")

    # Reverse diff (SC-M5 "no invention") — the OTHER half of the empty-diff:
    # flag any inventory the ratified constitution does not declare. The edge
    # check is scoped to register ids (e1..e22) so structural exemplar edges
    # (e.g. f-1--violates-->inv-01, e3--authors-->meaning-*) are not misread as
    # invented register edges.
    register_edges = {e for e in edges if isinstance(e, str) and re.fullmatch(r"e\d+", e)}
    invented_organs = organs - EXPECTED_ORGANS
    invented_edges = register_edges - EXPECTED_EDGES
    invented_fr = fractures - EXPECTED_FRACTURES
    if invented_organs:
        rep.err(f"[tierA] invented organs beyond constitution (SC-M5): {sorted(invented_organs)}")
    if invented_edges:
        rep.err(f"[tierA] invented register edges beyond constitution (SC-M5): {sorted(invented_edges)}")
    if invented_fr:
        rep.err(f"[tierA] invented fractures beyond constitution (SC-M5): {sorted(invented_fr)}")

    # Planned organs must be present as declared (SC-M1), not deferred_slice.
    for planned in ("player-timeline-service", "player360-dashboard-service"):
        n = nodes.get(planned)
        if n and n.get("status") != "declared":
            rep.err(f"[tierA] planned organ {planned}: status must be 'declared', got {n.get('status')!r}")


def check_tier_b_exemplar(doc, nodes, rep: Report) -> None:
    """SC-1/SC-2 — the RS->Loyalty deep exemplar shape."""
    edges = {e.get("id"): e for e in doc.get("edges", [])}
    e3 = edges.get("e3")
    if not e3:
        rep.err("[tierB] e3 (RS->Loyalty) edge is absent")
    else:
        reg = e3.get("regulation") or {}
        if reg.get("status") != "absent":
            rep.err(f"[tierB] e3.regulation.status must be 'absent' (SC-2), got {reg.get('status')!r}")
        if reg.get("recovery_owner") not in (None,):
            rep.err(f"[tierB] e3.regulation.recovery_owner must be null (SC-2), got {reg.get('recovery_owner')!r}")
        if reg.get("authority_owner") != "contested":
            rep.err(f"[tierB] e3.regulation.authority_owner must be 'contested' (SC-2), got {reg.get('authority_owner')!r}")

    # SC-1 — the contested meaning must have >=2 disputed authors edges, modeled
    # as a fracture, not clean canon.
    authors_by_target: dict[str, list[str]] = {}
    for e in doc.get("edges", []):
        if e.get("type") == "authors":
            authors_by_target.setdefault(e.get("to"), []).append(e.get("id"))
    contested = [
        nid for nid, n in nodes.items()
        if n.get("type") == "authored_meaning"
        and len(authors_by_target.get(nid, [])) >= 2
    ]
    if not contested:
        rep.err("[tierB] SC-1: no authored_meaning has >=2 authors edges "
                "(find_meanings_with_multiple_authors would have nothing to detect)")
    for nid in contested:
        n = nodes[nid]
        if n.get("confidence") != "disputed" and not (n.get("attributes") or {}).get("contested"):
            rep.err(f"[tierB] SC-1: dual-authored meaning {nid} is not marked disputed/contested "
                    "(would encode split-brain as legitimate canon)")


def validate(doc, schema) -> Report:
    rep = Report()
    if not isinstance(doc, dict):
        rep.err("[schema] top-level document is not a mapping")
        return rep
    check_schema(doc, schema, rep)
    nodes = index_nodes(doc)
    check_referential_integrity(doc, nodes, rep)
    check_evidence(doc, nodes, rep)
    check_constitutional_edges(doc, rep)
    check_confidence_authority(doc, rep)
    check_provenance_pointer(doc, rep)
    check_tier_a_completeness(doc, nodes, rep)
    check_tier_b_exemplar(doc, nodes, rep)
    check_governance_binding(doc, rep)
    return rep


def check_governance_binding(doc, rep: Report) -> None:
    """EXEC-094 WS5 / DEC-094-2 — the graph-side call-out to the C5 named owner.

    This function OWNS NO RULES. Every governance predicate lives in
    validate_governance.py so there is exactly one enforcement site (C5);
    duplicating one here would reproduce `inv-one-theo-authority`'s own failure
    mode inside the validator built to detect it.

    Import is LOCAL to keep the module dependency a DAG: validate_governance.py
    is a leaf that imports nothing from this file.
    """
    from validate_governance import format_report, validate_graph_governance

    gov = validate_graph_governance(doc)
    for err in gov.errors:
        rep.err(f"[governance] {err}")
    # Human triggers and standing review obligations are NOT gate failures — they
    # route to a human (SEC-NOTE C2 failure mode). Surfacing them as notes keeps
    # them visible without letting an unprovable predicate read as a hard pass.
    for line in gov.human_decision_triggers:
        rep.note(f"[governance:human] {line}")
    if gov.review_obligations:
        rep.note(
            f"[governance:review] {len(gov.review_obligations)} standing C2.4 "
            f"semantic-support obligation(s) routed to the WS8 human review"
        )


def self_test_constants_vs_constitution() -> Report:
    """DRIFT DETECTOR — NOT the runtime gate. Reconciles the hand-transcribed
    EXPECTED_* constants against the ratified constitution's three frozen tables
    so the two human copies (constant + markdown) cannot silently diverge. Run
    at amendment time; its failure mode is 'self-test RED, go re-transcribe',
    never a silently-green gate. The only fragile parser in the tool lives HERE,
    quarantined off the gate path (validate() never calls it).

    Coverage honesty: edge ids (§3.1 `| E<n> |`) and fracture ids (§5
    `| **F-<n>** |`) are cleanly derivable and checked by exact id set. Organ
    node ids are kebab-case with NO canonical transform in the markdown
    (`**CasinoService**` -> `casino-service`), so organs are reconciled by
    COUNT of §2.<n> sections only — a rename that preserves the count is not
    caught here and remains a human-review responsibility."""
    rep = Report()
    if not CONSTITUTION_PATH.is_file():
        rep.err(f"[self-test] constitution not found: {CONSTITUTION_PATH}")
        return rep
    lines = CONSTITUTION_PATH.read_text(encoding="utf-8").splitlines()

    # Organs — count §2.<n> headers (### 2.1 .. ### 2.17).
    organ_secs = {int(m.group(1)) for ln in lines if (m := re.match(r"### 2\.(\d+)\b", ln))}
    if len(organ_secs) != len(EXPECTED_ORGANS):
        rep.err(f"[self-test] organ count drift: constitution §2 has "
                f"{len(organ_secs)} organ sections, EXPECTED_ORGANS has "
                f"{len(EXPECTED_ORGANS)}")

    # Edges — scope to the §3.1 register table (### 3.1 .. ### 3.2).
    in_reg = False
    edge_ids: set[str] = set()
    for ln in lines:
        if re.match(r"### 3\.1\b", ln):
            in_reg = True
            continue
        if in_reg and re.match(r"### 3\.2\b", ln):
            break
        if in_reg and (m := re.match(r"\| E(\d+) \|", ln)):
            edge_ids.add(f"e{m.group(1)}")
    if edge_ids != EXPECTED_EDGES:
        rep.err(f"[self-test] edge id drift vs §3.1: "
                f"missing={sorted(EXPECTED_EDGES - edge_ids)} "
                f"extra={sorted(edge_ids - EXPECTED_EDGES)}")

    # Fractures — the §5 summary table rows `| **F-<n>** |`.
    fr_ids = {f"f-{m.group(1)}" for ln in lines
              if (m := re.match(r"\| \*\*F-(\d+)\*\* \|", ln))}
    if fr_ids != EXPECTED_FRACTURES:
        rep.err(f"[self-test] fracture id drift vs §5: "
                f"missing={sorted(EXPECTED_FRACTURES - fr_ids)} "
                f"extra={sorted(fr_ids - EXPECTED_FRACTURES)}")
    return rep


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate the organism-graph sidecar.")
    ap.add_argument("--file", type=Path, default=SIDECAR_PATH, help="graph YAML to validate")
    ap.add_argument("--negative", action="store_true",
                    help="FR-4: validate the malformed fixture and PASS iff it is rejected")
    ap.add_argument("--self-test", action="store_true",
                    help="drift detector: reconcile EXPECTED_* constants against the "
                         "ratified constitution's §2/§3.1/§5 tables (run at amendment time)")
    args = ap.parse_args()

    if args.self_test:
        rep = self_test_constants_vs_constitution()
        if rep.ok:
            print("SELF-TEST GREEN: EXPECTED_* constants match the constitution "
                  "(17 organ sections, e1..e22, f-1..f-8).")
            return 0
        print(f"SELF-TEST RED: constants drifted from the constitution "
              f"({len(rep.errors)} error(s)):")
        for e in rep.errors:
            print(f"  - {e}")
        return 1

    if not SCHEMA_PATH.is_file():
        print(f"FATAL: schema not found: {SCHEMA_PATH}")
        return 2
    schema = load_yaml(SCHEMA_PATH)  # JSON is valid YAML

    target = NEGATIVE_PATH if args.negative else args.file
    if not target.is_file():
        print(f"FATAL: graph file not found: {target}")
        return 2

    doc = load_yaml(target)
    rep = validate(doc, schema)

    if args.negative:
        if rep.ok:
            print(f"NEGATIVE TEST FAILED: {target.name} validated GREEN but should be rejected.")
            return 1
        print(f"NEGATIVE TEST PASSED: {target.name} correctly rejected "
              f"({len(rep.errors)} error(s); first: {rep.errors[0]}).")
        return 0

    for n in rep.notes:
        print(f"note: {n}")
    if rep.ok:
        print(f"GREEN: {target.name} is a valid full-constitution mirror "
              f"(17 organs, 22 edges, 8 fractures; Tier A + Tier B satisfied).")
        return 0
    print(f"RED: {target.name} failed validation ({len(rep.errors)} error(s)):")
    for e in rep.errors:
        print(f"  - {e}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
