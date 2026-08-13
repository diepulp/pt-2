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

Mechanical escalation (FR-4): `human_decision_required` is DERIVED, never
authored, so the FIB §15 routing of a constitutional-identity question cannot be
silently forgotten. NARROWED by the WS3 re-freeze (ADR-064 Decision item 3) from
"authority_status == contested" to the three constitutional triggers, with the
fired triggers emitted in `human_decision_trigger` so the narrowing is auditable
against graph facts rather than asserted by a bare boolean.

GOVERNANCE TIER (EXEC-094 WS4, ruling_schema_version 0.1.0). The ratified
re-freeze admits governance binding as first-class fields. Every mechanical
governance field — `governing_decisions`, `control_coverage`,
`authority_site_facts`, `permitted_sdlc_routes` — is a LOOKUP over the frozen
`e3.governance_binding` block, read directly off the edge (DEC-094-4:
`queries.py` is untouched, consistent with the frozen D1 = Option A). None is
reasoned into existence; a missing fact fails closed rather than defaulting.
The two judgment fields (`required_sdlc_artifact`, `selected_route_reason`)
carry the sentinel: the backend derives the permitted route SET and refuses to
select a member (FIB §10 — the next artifact is not preordained).

Five digests carry tamper-evidence (ADR-064 item 4, byte sources DEC-094-3),
because matching version LABELS do not prove compatibility. This module RECORDS
the digests; rejecting incompatible combinations is validate_governance.py's job
(WS5). WS4 does NOT call that module — it does not exist at this phase, and
WS4's own fail-closed scope is ruling-SCHEMA validity, nothing deeper.

Request mapping is `curated_v0` (scaffold §5 P3-5): the request label is looked
up in a curated table; no NL/RAG inference. An uncurated request fails closed.

Usage:
  python tools/organism-graph/steward_report.py
  python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
"""
from __future__ import annotations

import argparse
import hashlib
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

# The contract version this backend emits against. Pinned by the WS3 re-freeze
# ratification (2026-08-12); the ruling schema declares it `const` so a mismatch
# fails self-validation rather than emitting a mislabelled ruling.
RULING_SCHEMA_VERSION = "0.1.0"

# C9 oracle pinning (ADR-064 item 4). Both are pinned INDEPENDENTLY so AC-5
# cannot silently reconcile against a moved target: the RCA is the ratified
# finding every governance lookup is sourced from, the diagnosis is the base
# corroborating oracle. A changed digest is a WS5 validation failure, not a
# WS4 emission failure — WS4's job is to record what the bytes actually are.
ORACLE_RCA_PATH = REPO_ROOT / "docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md"
ORACLE_BASE_PATH = REPO_ROOT / "docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md"

# permitted_sdlc_routes emission order. Fixed to the ruling schema's own enum
# order so the derived list is byte-stable across runs (NFR-2) and never
# depends on predicate evaluation order.
SDLC_ROUTE_ORDER = ("FIB", "scaffold", "ADR", "PRD", "investigation", "no_action")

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


def _git_blob_sha(path: Path) -> str:
    """Read-only `git hash-object` of one file (FR-7). No mutation, no write.

    DEC-094-3 pins the git blob SHA (40-hex) as the byte source for every
    WHOLE-FILE digest. Fails closed: an unreadable file or a malformed SHA
    raises rather than emitting a ruling with an unverifiable digest.
    """
    if not path.is_file():
        raise StewardReportError(f"cannot digest missing file: {path}")
    proc = subprocess.run(
        ["git", "hash-object", str(path)],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    sha = proc.stdout.strip()
    if proc.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise StewardReportError(
            f"git hash-object failed for {path.name}: "
            f"rc={proc.returncode} stderr={proc.stderr.strip()!r}"
        )
    return sha


def compute_graph_artifact_sha() -> str:
    """Read-only `git hash-object` of the sidecar (FR-7). No mutation, no write."""
    return _git_blob_sha(SIDECAR_PATH)


def compute_governance_binding_sha(binding: dict) -> str:
    """DEC-094-3 — SHA-256 (64-hex) over the canonical serialization of the
    EXTRACTED e3 `governance_binding` sub-document.

    Three properties are deliberate:

    * `sort_keys=True` makes the digest key-order independent, so a cosmetic
      re-ordering of the YAML does not read as tampering.
    * Scoping to the SUB-DOCUMENT (not the whole sidecar) means unrelated graph
      edits do not invalidate the binding hash — `graph_artifact_sha` already
      covers whole-file drift, and conflating the two would make every digest
      mismatch ambiguous.
    * 64-hex vs the 40-hex blob SHAs is enforced by distinct schema patterns, so
      a content digest and a git blob SHA can never be silently interchanged.
    """
    canonical = yaml.safe_dump(
        binding, sort_keys=True, default_flow_style=False, allow_unicode=True
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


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


def _read_governance_binding(G: nx.MultiDiGraph, edge_id: str) -> dict:
    """DEC-094-4 — read the frozen `governance_binding` block DIRECTLY off the
    edge. `queries.py` is NOT extended.

    This is the same posture the frozen D1 = Option A already established for
    the two regulation scalars: the governance binding is a read-only attribute
    read off a frozen edge, and adding a query wrapper would imply the catalog
    owns a traversal it does not.
    """
    loc = G.graph["edge_index"].get(edge_id)
    if loc is None:
        raise StewardReportError(f"edge '{edge_id}' not found in edge_index")
    u, v, key = loc
    binding = G.edges[u, v, key].get("governance_binding")
    if not binding:
        raise StewardReportError(
            f"edge '{edge_id}' carries no governance_binding block — the WS1 graph "
            f"amendment is absent or the wrong sidecar is loaded; refusing to emit"
        )
    return binding


def _require(block: dict, field: str, where: str):
    """Fail-closed field read. A governance field is LOOKED UP or the ruling is
    refused — it is never defaulted, inferred, or reasoned into existence
    (ADR-064 item 1). Absence is a build defect, not a value.
    """
    if field not in block or block[field] is None:
        raise StewardReportError(f"{where}: required governance field '{field}' is absent")
    return block[field]


def _path_anchor(block: dict, where: str) -> str:
    """Flatten a `{path, anchor}` provenance object to the contract's
    `path#anchor` string form. Pure re-shaping of values that already exist."""
    path = _require(block, "path", where)
    anchor = _require(block, "anchor", where)
    return f"{path}#{anchor}"


def build_governing_decisions(binding: dict) -> list[dict]:
    """ADR-064 item 1 — which ratified decision governs the meaning, its
    lifecycle, and its implementation posture. Every value is a LOOKUP.

    Joins `governed_by[]` (identity + normalized effect) to `decision_binding`
    (lifecycle + posture) on `decision_id`. A `governed_by` entry with no
    matching `decision_binding` FAILS CLOSED: lifecycle and implementation
    posture are required by the contract, and synthesizing a plausible lifecycle
    for an unbound decision is exactly the prose-inference this exemplar exists
    to forbid (FIB §5.1).
    """
    governed_by = _require(binding, "governed_by", "governance_binding")
    decision_binding = _require(binding, "decision_binding", "governance_binding")
    bound_id = _require(decision_binding, "decision_id", "decision_binding")

    out: list[dict] = []
    for entry in governed_by:
        where = f"governed_by[{entry.get('decision_id')!r}]"
        decision_id = _require(entry, "decision_id", where)
        if decision_id != bound_id:
            raise StewardReportError(
                f"{where}: no decision_binding for this decision (binding covers "
                f"{bound_id!r}); lifecycle and implementation_posture cannot be "
                f"sourced and must not be invented"
            )

        postures = []
        for p in _require(decision_binding, "implementation_posture", "decision_binding"):
            pw = f"decision_binding.implementation_posture[{p.get('posture')!r}]"
            evidence = _require(p, "evidence", pw)
            postures.append({
                "posture": _require(p, "posture", pw),
                # Flattened from the graph's nested {path, anchor}. CODE evidence:
                # an ADR proves a DECISION, never that code implements it (DA VER-5).
                "evidence_path": _require(evidence, "path", f"{pw}.evidence"),
                "evidence_anchor": str(_require(evidence, "anchor", f"{pw}.evidence")),
                # ADR-065 — looked up from a ratified finding, never inferred.
                "observation_status": _require(p, "observation_status", pw),
            })

        lifecycle_source = _require(decision_binding, "lifecycle_source", "decision_binding")
        out.append({
            "decision_id": decision_id,
            "path": _require(entry, "path", where),
            "anchor": _require(entry, "anchor", where),
            "normalized_effect": _require(entry, "normalized_effect", where),
            # Faithfully normalized, never rounded UP to a stronger status than
            # the source states (DA VER-4). `lifecycle_verbatim` carries the
            # source's own words so a reviewer can check the normalization
            # without opening the file.
            "lifecycle": _require(decision_binding, "lifecycle", "decision_binding"),
            "lifecycle_verbatim": _require(
                lifecycle_source, "verbatim_status", "decision_binding.lifecycle_source"
            ),
            "implementation_posture": postures,
        })
    if not out:
        raise StewardReportError("governance_binding.governed_by is empty; nothing to bind")
    return out


def build_control_coverage(binding: dict) -> list[dict]:
    """ADR-064 item 1 — per-invariant control obligations and the gaps a
    RATIFIED finding reports (AC-2: gaps are looked up, never diagnosed here).

    There is no `controlled` / `satisfied` value to emit, by construction: the
    contract has no such token (SEC T2, false-control recursion). A populated
    `required_controls` list is a CLAIM about what SHOULD exist, never evidence
    that it does — binding-present is not binding-correct (FIB §4).
    """
    coverage = _require(binding, "control_coverage", "governance_binding")
    out: list[dict] = []
    for inv in coverage:
        where = f"control_coverage[{inv.get('invariant_id')!r}]"
        # `bound_evidence` MAY be empty — an empty array is a FINDING (this
        # invariant has no evidence bound to it at all), not an omission, so it
        # is emitted as-is rather than treated as a missing field.
        bound_evidence = inv.get("bound_evidence") or []
        entry = {
            "invariant_id": _require(inv, "invariant_id", where),
            "required_controls": list(_require(inv, "required_controls", where)),
            "bound_evidence": [
                _path_anchor(b, f"{where}.bound_evidence[{i}]")
                for i, b in enumerate(bound_evidence)
            ],
            "control_gaps": list(_require(inv, "control_gaps", where)),
            "gap_source": _path_anchor(
                _require(inv, "gap_source", where), f"{where}.gap_source"
            ),
        }
        statement = inv.get("statement")
        if statement is not None:
            entry["statement"] = statement.strip()
        out.append(entry)
    return out


def _flatten_ratified_by(ratified_by, where: str):
    """FIND-094-C (WS6) — the two contracts type `ratified_by` differently.

    The GRAPH carries it as an object {decision_id, source_type, path, anchor}
    (organism.schema.json); the ratified RULING contract types it as the
    flattened `path#anchor` string every other ruling provenance field uses.
    Passing the graph object straight through emitted an object into a
    string-typed field, so the first genuinely-ratified authority would have
    failed the ruling's OWN schema — silently, because the real exemplar is
    contested and the value is null today.

    `null` passes through unchanged: null is the contested state, not a value
    awaiting reshaping.
    """
    if ratified_by is None:
        return None
    if isinstance(ratified_by, str):
        return ratified_by
    return _path_anchor(ratified_by, where)


def build_authority_site_facts(binding: dict) -> dict:
    """ADR-064 item 1 + ADR-065 firewall.

    `observation_status` and `authority_status` are INDEPENDENT: a RATIFIED
    OBSERVATION of a CONTESTED authority is the normal state, not a
    contradiction. The Steward exposes authority ambiguity and routes it to a
    human; it never resolves it, and it never ranks the competing sites —
    recording a site is not nominating it.
    """
    site = _require(binding, "authority_site", "governance_binding")
    where = "governance_binding.authority_site"

    competing = []
    for i, c in enumerate(_require(site, "observed_competing_sites", where)):
        cw = f"{where}.observed_competing_sites[{i}]"
        evidence = _require(c, "evidence", cw)
        competing.append({
            "site": _require(c, "site", cw),
            "behavior": _require(c, "behavior", cw),
            "evidence_path": _require(evidence, "path", f"{cw}.evidence"),
            "evidence_anchor": str(_require(evidence, "anchor", f"{cw}.evidence")),
        })

    facts = {
        "meaning": _require(binding, "meaning", "governance_binding"),
        "authority_scope": _require(site, "authority_scope", where),
        "observation_status": _require(site, "observation_status", where),
        "authority_status": _require(site, "authority_status", where),
        # Null while contested. A non-null value without a resolvable ratified
        # authority artifact is rejected by validate_governance.py (WS5, AC-3) —
        # WS4 emits what the graph holds and does not adjudicate it.
        "authoritative_site": site.get("authoritative_site"),
        "observed_competing_sites": competing,
        "provenance": _path_anchor(_require(site, "provenance", where), f"{where}.provenance"),
        # Flattened to the ruling contract's string form; see _flatten_ratified_by.
        "ratified_by": _flatten_ratified_by(
            site.get("ratified_by"), f"{where}.ratified_by"
        ),
        # Supersession is carried separately from authority_status — a superseded
        # authority is not an active status (ADR-064 item 1 / AC-11).
        "superseded_by": site.get("superseded_by"),
    }
    effective_from = site.get("effective_from")
    if effective_from is not None:
        facts["effective_from"] = effective_from
    return facts


def derive_permitted_sdlc_routes(
    governing_decisions: list[dict],
    control_coverage: list[dict],
    authority: dict,
) -> list[str]:
    """MECHANICAL and DERIVED — the routes the graph PERMITS, computed from
    posture + coverage + conflict facts. This is the SET, never the selection;
    choosing one member is judgment (`required_sdlc_artifact`).

    Each route is gated by a NAMED predicate over facts already in the graph.
    Nothing here is tuned to produce a particular answer for `e3`:

      ADR            authority is unresolved AND more than one site is observed
                     competing for it — a decision-class artifact is the only
                     thing that can establish an owner.
      investigation  at least one invariant has control gaps with NO bound
                     evidence — the control surface is asserted but unevidenced,
                     which an investigation can close.
      PRD            authority is RESOLVED and gaps remain — only then is there a
                     settled owner to build remediation against. Deliberately
                     false while authority is contested: scheduling remediation
                     for an unowned meaning is how the original fracture spread.
      no_action      no invariant reports a gap AND authority is ratified.

    FIB and scaffold are NOT derived at v0. Both are program-level intake acts
    that answer "should this work exist at all", which no fact on a single edge
    can settle; deriving them would be inference dressed as a lookup. Their
    absence from the permitted set is a scope statement, not an omission
    (FIB §13 — a general router is expansion-gated).
    """
    authority_resolved = (
        authority["authority_status"] == "ratified"
        and authority["authoritative_site"] is not None
    )
    competing_count = len(authority["observed_competing_sites"])
    any_gaps = any(inv["control_gaps"] for inv in control_coverage)
    any_unevidenced_gap = any(
        inv["control_gaps"] and not inv["bound_evidence"] for inv in control_coverage
    )

    permitted = {
        "ADR": (not authority_resolved) and competing_count > 1,
        "investigation": any_unevidenced_gap,
        "PRD": authority_resolved and any_gaps,
        "no_action": (not any_gaps) and authority_resolved,
    }
    routes = [r for r in SDLC_ROUTE_ORDER if permitted.get(r)]
    if not routes:
        raise StewardReportError(
            "no SDLC route is permitted by the graph facts — the contract requires "
            "at least one; refusing to emit a ruling with an empty route set"
        )
    return routes


def derive_human_decision_triggers(
    governing_decisions: list[dict],
    authority: dict,
) -> list[str]:
    """ADR-064 Decision item 3 — the NARROWED escalation. Backend-derived so the
    skill cannot silently forget the FIB §15 routing.

    Note ADR-064 has no numbered sections; cite "Decision item 3", never "§3".

    Fires only on genuine constitutional need:

      (a) contested_or_unratified_authority
          authority_status is anything other than `ratified`.
      (b) frozen_decision_conflict
          a governing decision is frozen short of `accepted` AND is contradicted
          in practice by a `bypassed` posture — the conflict cannot be closed by
          implementation, only by amending or superseding the decision.
      (c) ownership_or_semantics_unestablished
          no authoritative_site is established for the meaning.

    (a) and (c) are correlated here but are DISTINCT facts: (a) reads the status
    field, (c) reads whether an owner actually exists. A future graph could
    ratify a status while leaving the site null, or vice versa.

    Any OTHER non-implementation outcome yields `admissibility.decision = defer`
    — a deferral is not a human escalation. That is the whole point of the
    narrowing.
    """
    triggers: list[str] = []

    if authority["authority_status"] != "ratified":
        triggers.append("contested_or_unratified_authority")

    for d in governing_decisions:
        postures = {p["posture"] for p in d["implementation_posture"]}
        if d["lifecycle"] != "accepted" and "bypassed" in postures:
            triggers.append("frozen_decision_conflict")
            break

    if authority["authoritative_site"] is None:
        triggers.append("ownership_or_semantics_unestablished")

    return triggers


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

    # --- governance tier (ADR-064): graph lookups off the ratified e3 block --
    # DEC-094-4: direct reads, queries.py untouched. Every field below is
    # LOOKED UP from the frozen binding; none is reasoned into existence, and
    # none may carry the judgment sentinel (ADR-064 item 1).
    governance_binding = _read_governance_binding(G, edge_id)
    governing_decisions = build_governing_decisions(governance_binding)
    control_coverage = build_control_coverage(governance_binding)
    authority_site_facts = build_authority_site_facts(governance_binding)
    permitted_sdlc_routes = derive_permitted_sdlc_routes(
        governing_decisions, control_coverage, authority_site_facts
    )

    # The binding's `meaning` must be the meaning this request is curated to —
    # otherwise the ruling would report governance facts for a different fact
    # than the one it analyzed, which reads correct and is not.
    if authority_site_facts["meaning"] != meaning_id:
        raise StewardReportError(
            f"governance_binding.meaning={authority_site_facts['meaning']!r} does not "
            f"match the curated meaning {meaning_id!r} for request {request!r}"
        )

    # --- mechanical escalation (FR-4, NARROWED by ADR-064 item 3) ------------
    # Was: `authority_status == "contested"`. Now derived over the three
    # constitutional triggers, with the fired triggers emitted alongside so the
    # narrowing is auditable against graph facts rather than asserted.
    human_decision_triggers = derive_human_decision_triggers(
        governing_decisions, authority_site_facts
    )
    human_decision_required = bool(human_decision_triggers)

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

    ruling = {
        # ── request envelope ────────────────────────────────────────────────
        "request": request,
        "request_mapping": "curated_v0",
        "graph_version": G.graph["graph_version"],
        "ruling_schema_version": RULING_SCHEMA_VERSION,
        # ── tamper-evidence digests (ADR-064 item 4, byte sources DEC-094-3) ─
        # Matching version LABELS do not prove compatibility; these prove it.
        "graph_artifact_sha": compute_graph_artifact_sha(),
        "ruling_schema_sha": _git_blob_sha(RULING_SCHEMA_PATH),
        "governance_binding_sha": compute_governance_binding_sha(governance_binding),
        "oracle_rca_revision": _git_blob_sha(ORACLE_RCA_PATH),
        "oracle_base_revision": _git_blob_sha(ORACLE_BASE_PATH),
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
        # ── governance tier — MECHANICAL (graph lookups, never the sentinel) ─
        "governing_decisions": governing_decisions,
        "control_coverage": control_coverage,
        "authority_site_facts": authority_site_facts,
        "permitted_sdlc_routes": permitted_sdlc_routes,
        # ── judgment tier (sentinels — the skill overwrites; FR-5) ──────────
        "human_decision_reason": SENTINEL,
        # ONE route, selected by the skill from permitted_sdlc_routes. The
        # backend derives the SET and refuses to pick a member: preordaining
        # the selection would destroy the worker's judgment and the blind-input
        # independence property (FIB §10, DEC-094-7, DA VER-13).
        "required_sdlc_artifact": SENTINEL,
        "selected_route_reason": SENTINEL,
        "admissibility": {
            "decision": SENTINEL,
            "admitted_scope": SENTINEL,
            "explicit_exclusions": SENTINEL,
            "containment": SENTINEL,
        },
        "next_artifact": SENTINEL,
    }

    # Present only when the escalation actually fired (schema: minItems 1).
    if human_decision_required:
        ruling["human_decision_trigger"] = human_decision_triggers

    return ruling


def self_validate(ruling: dict, binding: dict | None = None) -> list[str]:
    """FR-6 — the pre-emission fail-closed gate. Returns error strings; the
    caller refuses to print an invalid ruling.

    TWO LAYERS, in order, and the order matters:

      1. SCHEMA validity against the frozen ruling contract (WS4's own scope).
      2. GOVERNANCE SEMANTICS via validate_governance.py — C6 digest
         compatibility, C9 oracle pinning, AC-3 authority pin, AC-4 route
         contract (EXEC-094 WS5, DEC-094-2).

    Layer 2 EXTENDS layer 1; it does not replace it. Schema validity is the prior
    question — a document that is not even the right shape cannot be meaningfully
    asked whether its digests agree. Running the semantic layer first would
    produce confusing cascades of errors about fields that simply aren't there,
    so layer 2 is skipped entirely when layer 1 already failed.

    The semantic rules live in validate_governance.py and nowhere else (C5). This
    function is a call site, not a second owner.
    """
    if not RULING_SCHEMA_PATH.is_file():
        raise StewardReportError(f"ruling schema not found: {RULING_SCHEMA_PATH}")
    schema = load_yaml(RULING_SCHEMA_PATH)
    validator = Draft202012Validator(schema)
    errors = []
    for e in sorted(validator.iter_errors(ruling), key=lambda e: list(e.path)):
        loc = "/".join(str(p) for p in e.path) or "(root)"
        errors.append(f"[ruling-schema] {loc}: {e.message}")
    if errors:
        return errors

    from validate_governance import validate_ruling_governance

    gov = validate_ruling_governance(ruling, binding)
    errors.extend(f"[governance] {e}" for e in gov.errors)
    # Human triggers and standing review obligations do NOT block emission — they
    # route to a human (SEC-NOTE C2 failure mode). Emitting them to stderr keeps
    # them visible without turning an unprovable predicate into a false gate.
    for line in gov.human_decision_triggers:
        print(f"NOTE [governance:human] {line}", file=sys.stderr)
    if gov.review_obligations:
        print(
            f"NOTE [governance:review] {len(gov.review_obligations)} standing C2.4/C9 "
            f"obligation(s) routed to the WS8 human review",
            file=sys.stderr,
        )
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
        # Pass the binding the ruling was BUILT from, so the C6 digest check
        # compares emitter and validator on the same bytes rather than re-reading
        # the sidecar and silently comparing two different reads.
        edge_id = CURATED_REQUESTS[args.request]["edge_id"]
        errors = self_validate(ruling, _read_governance_binding(G, edge_id))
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
