#!/usr/bin/env python3
"""test_sgsl_parity.py — EXEC-095 WS8 terminal parity proof for `sgsl/`.

Governed by EXEC-095 (PRD-095), DEC-095-3 (this file's own placement/naming
rationale: one consolidated plain-script test, flat in `tools/organism-graph/`,
following `test_steward_report.py`'s exact `raise SystemExit(main())` idiom —
no pytest, confirmed absent from `requirements.txt`). This IS the terminal
proof of the exact code state GATE_H9 ratifies: nonzero exit on any failure.

Covers, in one file, all of WS8's traced ACs:

  AC-1  (P1) query_governance("stabilize loyalty accrual") semantically
        matches the GOVERNANCE-TIER oracle (steward-ruling-loyalty-accrual-
        governance-v0.yaml) on the meaningful mechanical fields — never
        byte-identity (the shapes differ by construction: a typed
        QueryGovernanceResult vs. a raw oracle ruling dict).
  AC-2  (P1) the same operation is consistent with the PRE-GOVERNANCE-TIER
        oracle (steward-ruling-loyalty-accrual-final-v0.yaml) on the fields
        that oracle actually carries, and confirms the Discovery Finding:
        final-v0.yaml has NO governance-tier key at any nesting level.
  AC-3  (P2) no field in `sgsl`'s public types ever gets its identity by
        string-splitting/regex-parsing a positional dot-path — structural
        source-scan plus a functional proof via `get_evidence`.
  AC-5  (P4) zero writes anywhere in `sgsl/`; `authoritative_site` is never
        assigned (only ever read/passed through); an out-of-`e3`
        subject/seam_id returns `unsupported_scope`, never raises.
  AC-6  (P5) every `networkx`/`MultiDiGraph` mention in `sgsl/*.py` is
        docstring prose, never a public-signature type.
  AC-7  (P6) `query_governance`/`evaluate_seam`/`get_evidence`, each called
        twice against the same admitted graph state, are structurally
        identical (dataclasses.asdict equality) — determinism.
  AC-8  `EvaluateSeamResult`'s dataclass fields carry no selected-route /
        `selected_route_reason` shape; `sgsl/service.py`'s imports are a
        closed allowlist.
  AC-9  every one of the 7 `GovernedState` values is actually producible (3
        via real e3 data, 4 via constructed/monkeypatched governance-binding
        fixtures over the real graph); a single finding's empty evidence
        never auto-collapses the envelope status.
  AC-10 not tested here (separate shell-level `containment-comparison` gate,
        run after this file — see EXEC-095 `gates:`).
  P0-2 follow-through: both of WS7's canonical `semantic-mediation-e3-*`
        example instances validate against WS7's candidate schema with ZERO
        `jsonschema.Draft202012Validator` errors.

Usage:
  python tools/organism-graph/test_sgsl_parity.py
"""
from __future__ import annotations

import ast
import dataclasses
import re
import sys
from contextlib import contextmanager
from pathlib import Path
from typing import Any

# Fail-closed dependency guard (NFR-6) — mirror test_steward_report.py.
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
    import networkx as nx  # noqa: F401  (required transitively by load_graph)
except ImportError:  # pragma: no cover
    print("FATAL: networkx not installed. `pip install -r tools/organism-graph/requirements.txt`")
    sys.exit(2)

import queries
import steward_report
from validate_graph import DELIVERABLES_DIR, REPO_ROOT

import sgsl.evidence as evidence_mod
from sgsl.contract import EvaluateSeamResult
from sgsl.derivation import _DERIVATION_RULE_ID
from sgsl.service import evaluate_seam, query_governance

TOOLS_DIR = Path(__file__).resolve().parent
SGSL_DIR = TOOLS_DIR / "sgsl"

# ── oracles (WS8 external_dependencies) ────────────────────────────────────
GOVERNANCE_ORACLE_PATH = (
    DELIVERABLES_DIR / "examples" / "steward-ruling-loyalty-accrual-governance-v0.yaml"
)
FINAL_ORACLE_PATH = (
    DELIVERABLES_DIR / "examples" / "steward-ruling-loyalty-accrual-final-v0.yaml"
)

# ── WS7 candidate schema + canonical example instances ─────────────────────
SGSL_DELIVERABLES_DIR = REPO_ROOT / "docs/00-vision/agentic-loop/SGSL/40-deliverables"
CANDIDATE_SCHEMA_PATH = (
    SGSL_DELIVERABLES_DIR / "candidate" / "SEMANTIC-MEDIATION-SCHEMA-v0.candidate.yaml"
)
EXAMPLE_CONTESTED_PATH = (
    SGSL_DELIVERABLES_DIR / "examples" / "semantic-mediation-e3-contested.yaml"
)
EXAMPLE_SETTLED_PATH = SGSL_DELIVERABLES_DIR / "examples" / "semantic-mediation-e3-settled.yaml"

DEFAULT_REQUEST = "stabilize loyalty accrual"
CURATED_SEAM_ID = "e3"

GOVERNANCE_TIER_KEYS = frozenset(
    {
        "governing_decisions",
        "control_coverage",
        "authority_site_facts",
        "permitted_sdlc_routes",
        "governance_binding_sha",
    }
)


def _load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def _walk_keys(doc: Any) -> set[str]:
    """All mapping keys anywhere in a nested YAML/JSON document."""
    found: set[str] = set()
    if isinstance(doc, dict):
        for k, v in doc.items():
            found.add(k)
            found |= _walk_keys(v)
    elif isinstance(doc, list):
        for item in doc:
            found |= _walk_keys(item)
    return found


@contextmanager
def _patched(module: Any, name: str, value: Any):
    """Temporarily replace `module.name`, restoring it on exit even on error.

    Safe for the internal-failure / constructed-taxonomy fixtures below: the
    patched attribute is a MODULE-level name looked up dynamically at call
    time (never a reference captured at import time), so this affects both
    `steward_report.build_ruling`'s own internal bare-name call AND
    `sgsl/service.py`'s explicit `steward_report.<name>(...)` call sites.
    """
    original = getattr(module, name)
    setattr(module, name, value)
    try:
        yield
    finally:
        setattr(module, name, original)


def _tree_snapshot(*roots: Path) -> dict[str, tuple[int, int]]:
    """{relpath: (size, mtime_ns)} for every file under the roots, excluding
    __pycache__ (interpreter bytecode cache, never tool output). Mirrors
    test_steward_report.py's own read-only proof helper."""
    snap: dict[str, tuple[int, int]] = {}
    for root in roots:
        for p in sorted(root.rglob("*")):
            if "__pycache__" in p.parts or not p.is_file():
                continue
            st = p.stat()
            snap[str(p.relative_to(REPO_ROOT))] = (st.st_size, st.st_mtime_ns)
    return snap


def _synthetic_regulatory_status(edge_id: str, authority_owner: str) -> queries.QueryResult:
    """A constructed `queries.get_regulatory_status` return, same dataclass
    shape the real function returns. `query_governance`'s own envelope status
    is computed from THIS top-level regulation-scalar `authority_owner` (read
    off `e3.regulation.authority_owner` on the real graph), which is a
    DIFFERENT field from the governance-tier `authority_site_facts.
    authority_status` `_synthetic_binding` above controls — on the real e3
    edge the two happen to both be `"contested"`, but they are sourced
    independently (ADR-064), so reaching a non-'contested' `query_governance`
    envelope status requires patching this one too.
    """
    return queries.QueryResult(
        "get_regulatory_status",
        {"edge": edge_id, "status": "absent", "authority_owner": authority_owner, "recovery_owner": None},
        [f"edge:{edge_id}.regulation.status = absent (AC-9 synthetic fixture)"],
    )


def _synthetic_binding(
    *,
    authority_status: str,
    authoritative_site: str | None,
    ratified_by: Any = None,
    control_bound_evidence: list[dict[str, str]],
    control_gaps: list[str],
    posture: str = "implemented",
    include_implementation_posture: bool = True,
    observed_competing_sites: list[dict[str, Any]] | None = None,
    lifecycle: str = "accepted",
) -> dict[str, Any]:
    """One constructed `governance_binding`-shaped fixture (AC-9), built from
    the SAME nested shape `_read_governance_binding` returns off a real edge —
    only the values vary, never the structure. Feeding this through
    `steward_report._read_governance_binding` (monkeypatched) lets the REAL
    `build_governing_decisions` / `build_control_coverage` /
    `build_authority_site_facts` / `derive_permitted_sdlc_routes` /
    `derive_human_decision_triggers` functions process it exactly as they
    would a real binding — no sgsl-side logic is bypassed by this fixture.
    """
    return {
        "meaning": "meaning-accrual-basis",  # must match CURATED_REQUESTS
        "governed_by": [
            {
                "decision_id": "TEST-DECISION",
                "path": "docs/80-adrs/ADR-039-measurement-layer.md",
                "anchor": "test-anchor",
                "normalized_effect": "test_effect",
            }
        ],
        "decision_binding": {
            "decision_id": "TEST-DECISION",
            "lifecycle": lifecycle,
            "lifecycle_source": {"verbatim_status": "Accepted"},
            "implementation_posture": (
                [
                    {
                        "posture": posture,
                        "evidence": {"path": "test/path.sql", "anchor": "1-2"},
                        "observation_status": "ratified",
                    }
                ]
                if include_implementation_posture
                else []
            ),
        },
        "control_coverage": [
            {
                "invariant_id": "inv-test-fixture",
                "required_controls": ["a constructed control"],
                "bound_evidence": control_bound_evidence,
                "control_gaps": control_gaps,
                "gap_source": {"path": "test/gap.md", "anchor": "1"},
            }
        ],
        "authority_site": {
            "authority_scope": "test-scope",
            "observation_status": "ratified",
            "authority_status": authority_status,
            "authoritative_site": authoritative_site,
            "observed_competing_sites": observed_competing_sites or [],
            "provenance": {"path": "test/provenance.md", "anchor": "1"},
            "ratified_by": ratified_by,
            "superseded_by": None,
        },
    }


# ── AC-1 / AC-2 — parity oracles ───────────────────────────────────────────

def test_ac1_governance_oracle_parity() -> list[str]:
    """query_governance's real-graph result matches the GOVERNANCE-TIER
    oracle on every meaningful mechanical field. Never byte-identity: the
    oracle is a raw ruling dict (judgment tier fully adjudicated); the result
    is a typed QueryGovernanceResult (judgment tier still SENTINEL, since
    `build_ruling` never adjudicates — FR-5)."""
    fails: list[str] = []
    oracle = _load_yaml(GOVERNANCE_ORACLE_PATH)
    result = query_governance(DEFAULT_REQUEST)

    if result.status != "contested":
        fails.append(f"status={result.status!r}, expected 'contested' (authority firewall promotion)")
    if oracle.get("authority_status") != "contested":
        fails.append("oracle itself does not carry authority_status: contested (fixture drift)")

    gs = result.governance_state
    checks = [
        ("obligation_status", gs.obligation_status, oracle.get("obligation_status")),
        ("temporal_posture", gs.temporal_posture, oracle.get("temporal_posture")),
        ("failure_visibility", gs.failure_visibility, oracle.get("failure_visibility")),
        ("recovery_owner", gs.recovery_owner, oracle.get("recovery_owner")),
    ]
    for name, actual, expected in checks:
        if actual != expected:
            fails.append(f"governance_state.{name}={actual!r}, oracle={expected!r}")

    if gs.governing_decisions != oracle.get("governing_decisions"):
        fails.append("governance_state.governing_decisions does not match oracle verbatim")

    astate = result.authority_state
    if astate.authority_status != "contested":
        fails.append(f"authority_state.authority_status={astate.authority_status!r}, expected 'contested'")
    if astate.authoritative_site is not None:
        fails.append(f"authority_state.authoritative_site={astate.authoritative_site!r}, expected None")
    if astate.authority_site_facts != oracle.get("authority_site_facts"):
        fails.append("authority_state.authority_site_facts does not match oracle verbatim")

    if result.boundary_limitations.known_fractures != oracle.get("known_fractures"):
        fails.append(
            f"boundary_limitations.known_fractures={result.boundary_limitations.known_fractures!r}, "
            f"oracle={oracle.get('known_fractures')!r}"
        )
    if result.boundary_limitations.observed_sibling_hazards != oracle.get("observed_sibling_hazards"):
        fails.append("boundary_limitations.observed_sibling_hazards does not match oracle")

    # Post-ratification remediation (efficacy-review gap) — these four facts
    # are literally in the PRD's AC-1/AC-2 rows but were never asserted here.
    # `implicated_invariants` is the constitutional-graph fracture-violates
    # set (inv-01/inv-09), NOT the same namespace as control_coverage's named
    # invariants — never conflate the two.
    for name, oracle_key in (
        ("affected_organs", "affected_organs"),
        ("affected_edges", "affected_edges"),
        ("affected_meanings", "affected_meanings"),
        ("implicated_invariants", "implicated_invariants"),
    ):
        actual = getattr(result, name)
        expected = oracle.get(oracle_key)
        if actual != expected:
            fails.append(f"{name}={actual!r}, oracle={expected!r}")

    hdr = result.human_decision_requirement
    if hdr.required is not True:
        fails.append(f"human_decision_requirement.required={hdr.required!r}, expected True")
    oracle_triggers = oracle.get("human_decision_trigger") or []
    if set(hdr.triggers) != set(oracle_triggers) or not oracle_triggers:
        fails.append(f"human_decision_requirement.triggers={hdr.triggers!r}, oracle={oracle_triggers!r}")

    dp = result.derivation_provenance
    if dp.request_mapping != oracle.get("request_mapping"):
        fails.append(f"derivation_provenance.request_mapping={dp.request_mapping!r}")
    if dp.graph_version != oracle.get("graph_version"):
        fails.append(f"derivation_provenance.graph_version={dp.graph_version!r}")
    if dp.ruling_schema_version != oracle.get("ruling_schema_version"):
        fails.append(f"derivation_provenance.ruling_schema_version={dp.ruling_schema_version!r}")

    # Findings content: three control_coverage invariants, statuses derived
    # mechanically from bound_evidence/control_gaps — never copied from the
    # oracle's own prose, so this checks the MECHANICAL conclusion, not text.
    by_focus = {f.focus_ref: f for f in result.findings if f.source == "control_coverage"}
    expected_statuses = {
        "inv-one-theo-authority": "insufficient_evidence",
        "inv-durable-close-to-accrual-obligation": "insufficient_evidence",
        "inv-ledger-balance-conservation": "non_conformant",
    }
    for focus_ref, expected_status in expected_statuses.items():
        f = by_focus.get(focus_ref)
        if f is None:
            fails.append(f"no control_coverage finding for {focus_ref!r}")
        elif f.status != expected_status:
            fails.append(f"finding[{focus_ref!r}].status={f.status!r}, expected {expected_status!r}")

    return fails


def test_ac2_final_oracle_parity_and_discovery_finding() -> list[str]:
    """The PRE-GOVERNANCE-TIER oracle carries NO governance-tier key at any
    nesting level (Discovery Finding) — and the two mechanical facts both
    oracles share verbatim (authority_status: contested,
    human_decision_required: true) are exactly what `query_governance`
    echoes."""
    fails: list[str] = []
    final_oracle = _load_yaml(FINAL_ORACLE_PATH)
    governance_oracle = _load_yaml(GOVERNANCE_ORACLE_PATH)

    present = _walk_keys(final_oracle) & GOVERNANCE_TIER_KEYS
    if present:
        fails.append(
            f"final-v0.yaml (pre-governance-tier oracle) unexpectedly carries governance-tier "
            f"key(s) at some nesting level: {sorted(present)} — Discovery Finding violated"
        )

    # Cross-oracle shared facts (both share these verbatim, per WS8's own scope note).
    if final_oracle.get("authority_status") != "contested":
        fails.append("final-v0.yaml authority_status != 'contested'")
    if governance_oracle.get("authority_status") != "contested":
        fails.append("governance-v0.yaml authority_status != 'contested'")
    if final_oracle.get("human_decision_required") is not True:
        fails.append("final-v0.yaml human_decision_required is not True")
    if governance_oracle.get("human_decision_required") is not True:
        fails.append("governance-v0.yaml human_decision_required is not True")

    # What sgsl actually echoes is consistent with the LESSER oracle's own
    # (mechanical, non-governance-tier) content too — the governance tier
    # QueryGovernanceResult additionally carries is new information post
    # re-freeze, never a contradiction of what final-v0 already stated.
    result = query_governance(DEFAULT_REQUEST)
    if result.authority_state.authority_status != final_oracle.get("authority_status"):
        fails.append("query_governance authority_status diverges from final-v0.yaml")
    if result.human_decision_requirement.required != final_oracle.get("human_decision_required"):
        fails.append("query_governance human_decision_requirement.required diverges from final-v0.yaml")
    if result.boundary_limitations.known_fractures != final_oracle.get("known_fractures"):
        fails.append("query_governance known_fractures diverges from final-v0.yaml")

    # Post-ratification remediation (efficacy-review gap) — the PRD's AC-2
    # row explicitly lists these four facts as an obligation; this test
    # previously never checked them, despite the oracle carrying all four.
    for name, oracle_key in (
        ("affected_organs", "affected_organs"),
        ("affected_edges", "affected_edges"),
        ("affected_meanings", "affected_meanings"),
        ("implicated_invariants", "implicated_invariants"),
    ):
        actual = getattr(result, name)
        expected = final_oracle.get(oracle_key)
        if actual != expected:
            fails.append(f"query_governance {name}={actual!r} diverges from final-v0.yaml={expected!r}")

    gs = result.governance_state
    for name, oracle_key in (
        ("obligation_status", "obligation_status"),
        ("temporal_posture", "temporal_posture"),
        ("failure_visibility", "failure_visibility"),
        ("recovery_owner", "recovery_owner"),
    ):
        if getattr(gs, name) != final_oracle.get(oracle_key):
            fails.append(f"query_governance governance_state.{name} diverges from final-v0.yaml")

    return fails


# ── AC-3 — no prose-parsed / positional-dot-path field ─────────────────────

def test_ac3_no_prose_parsed_identity() -> list[str]:
    """Structural source-scan: no `.split(`/`.partition(`/`re.match(`/
    `re.search(`/`re.fullmatch(` anywhere in `sgsl/` (identity is never
    derived by string-splitting or regex-parsing a positional dot-path).
    Plus a functional proof on `get_evidence`'s `(claim_type, claim_id)`
    contract specifically (WS3's own stated purpose)."""
    fails: list[str] = []

    forbidden = (".split(", ".partition(", "re.match(", "re.search(", "re.fullmatch(")
    for py_file in sorted(SGSL_DIR.glob("*.py")):
        text = py_file.read_text(encoding="utf-8")
        for pattern in forbidden:
            if pattern in text:
                fails.append(f"{py_file.name} contains forbidden positional-parsing pattern {pattern!r}")

    # Functional: claim_type disambiguates namespaces that are NOT guaranteed
    # collision-free as bare strings (DEC-095-5) — cross-type lookups with the
    # SAME string must not accidentally match.
    ok_finding = evidence_mod.get_evidence("invariant", "inv-one-theo-authority")
    if ok_finding.status != "ok" or not ok_finding.evidence:
        fails.append("get_evidence('invariant', 'inv-one-theo-authority') did not resolve")

    ok_rule = evidence_mod.get_evidence("rule", "ADR-039")
    if ok_rule.status != "ok" or not ok_rule.evidence:
        fails.append("get_evidence('rule', 'ADR-039') did not resolve")

    ok_control = evidence_mod.get_evidence("control", "implemented")
    if ok_control.status != "ok" or not ok_control.evidence:
        fails.append("get_evidence('control', 'implemented') did not resolve")

    ok_finding2 = evidence_mod.get_evidence("finding", "rpc_close_rating_slip")
    if ok_finding2.status != "ok" or not ok_finding2.evidence:
        fails.append("get_evidence('finding', 'rpc_close_rating_slip') did not resolve")

    ok_edge = evidence_mod.get_evidence("edge", CURATED_SEAM_ID)
    if ok_edge.status != "ok" or not ok_edge.evidence:
        fails.append("get_evidence('edge', 'e3') did not resolve")

    # Wrong claim_type for a real claim_id must NOT resolve — proves the type
    # is load-bearing, never inferred from the id string's own shape.
    cross_type = evidence_mod.get_evidence("invariant", "e3")
    if cross_type.status != "unsupported_scope":
        fails.append(
            f"get_evidence('invariant', 'e3') resolved ({cross_type.status!r}) — claim_type "
            f"disambiguation is not actually load-bearing"
        )

    # A dot-path-shaped claim_id must be treated as an opaque identifier, not
    # parsed positionally — it simply fails to match (no crash, no special case).
    dotpath_like = evidence_mod.get_evidence("edge", "control_coverage[0].bound_evidence[0]")
    if dotpath_like.status != "unsupported_scope":
        fails.append("a dot-path-shaped claim_id was not treated as an opaque, non-matching identifier")

    return fails


# ── AC-5 — zero writes, no authoritative_site invention, fail-typed scope ──

def test_ac5_zero_writes_and_scope_fail_typed() -> list[str]:
    fails: list[str] = []

    forbidden_source_patterns = (
        "open(",
        "write_text(",
        "write_bytes(",
        "add_edge(",
        "add_node(",
        "set_edge_attributes(",
        "set_node_attributes(",
        "subprocess.",
    )
    for py_file in sorted(SGSL_DIR.glob("*.py")):
        text = py_file.read_text(encoding="utf-8")
        for pattern in forbidden_source_patterns:
            if pattern in text:
                fails.append(f"{py_file.name} contains a write/mutation call site: {pattern!r}")

    # authoritative_site is never assigned a hardcoded literal — only ever a
    # passthrough read of an existing fact (e.g. `.get("authoritative_site")`
    # or a bare identifier), never a quoted string / None / bool constant.
    _literal_assignment = re.compile(
        r"authoritative_site\s*=\s*(['\"]|None\b|True\b|False\b)"
    )
    for py_file in sorted(SGSL_DIR.glob("*.py")):
        for lineno, line in enumerate(py_file.read_text(encoding="utf-8").splitlines(), start=1):
            if _literal_assignment.search(line):
                fails.append(
                    f"{py_file.name}:{lineno}: 'authoritative_site' assigned a hardcoded "
                    f"literal, never a passthrough read: {line.strip()!r}"
                )

    # Behavioral proof: nothing under tools/organism-graph/ changes across
    # three sgsl calls (mirrors test_steward_report.py's own read-only proof).
    snap_before = _tree_snapshot(TOOLS_DIR)
    query_governance(DEFAULT_REQUEST)
    evaluate_seam(CURATED_SEAM_ID)
    evidence_mod.get_evidence("edge", CURATED_SEAM_ID)
    snap_after = _tree_snapshot(TOOLS_DIR)
    if snap_before != snap_after:
        changed = {k for k in set(snap_before) | set(snap_after) if snap_before.get(k) != snap_after.get(k)}
        fails.append(f"filesystem changed across sgsl calls: {sorted(changed)}")

    # Out-of-e3 scope: typed unsupported_scope, never a raise.
    try:
        out_q = query_governance("an uncurated request nobody asked")
    except Exception as exc:  # noqa: BLE001 - the whole point is "never raises"
        fails.append(f"query_governance on an uncurated subject raised {exc!r} instead of returning typed")
    else:
        if out_q.status != "unsupported_scope":
            fails.append(f"query_governance out-of-scope status={out_q.status!r}, expected 'unsupported_scope'")

    try:
        out_s = evaluate_seam("not-a-real-seam")
    except Exception as exc:  # noqa: BLE001
        fails.append(f"evaluate_seam on an uncurated seam raised {exc!r} instead of returning typed")
    else:
        if out_s.status != "unsupported_scope":
            fails.append(f"evaluate_seam out-of-scope status={out_s.status!r}, expected 'unsupported_scope'")

    return fails


# ── AC-6 — no networkx/MultiDiGraph in a public signature ──────────────────

def test_ac6_no_networkx_in_public_signature() -> list[str]:
    fails: list[str] = []
    forbidden_signature_patterns = (
        "import networkx",
        "as nx",
        "nx.MultiDiGraph",
        "-> nx.",
        ": nx.",
        "-> MultiDiGraph",
        ": MultiDiGraph",
    )
    any_match = False
    for py_file in sorted(SGSL_DIR.glob("*.py")):
        for lineno, line in enumerate(py_file.read_text(encoding="utf-8").splitlines(), start=1):
            if "networkx" not in line and "MultiDiGraph" not in line:
                continue
            any_match = True
            for pattern in forbidden_signature_patterns:
                if pattern in line:
                    fails.append(
                        f"{py_file.name}:{lineno}: networkx/MultiDiGraph appears in what looks "
                        f"like a real signature/import, not docstring prose: {line.strip()!r}"
                    )
    if not any_match:
        fails.append("expected at least one docstring mention of MultiDiGraph in sgsl/*.py (sanity check)")
    return fails


# ── AC-7 — determinism ──────────────────────────────────────────────────────

def test_ac7_determinism() -> list[str]:
    fails: list[str] = []

    q1, q2 = query_governance(DEFAULT_REQUEST), query_governance(DEFAULT_REQUEST)
    if dataclasses.asdict(q1) != dataclasses.asdict(q2):
        fails.append("query_governance is not deterministic across two calls")

    s1, s2 = evaluate_seam(CURATED_SEAM_ID), evaluate_seam(CURATED_SEAM_ID)
    if dataclasses.asdict(s1) != dataclasses.asdict(s2):
        fails.append("evaluate_seam is not deterministic across two calls")

    e1 = evidence_mod.get_evidence("invariant", "inv-one-theo-authority")
    e2 = evidence_mod.get_evidence("invariant", "inv-one-theo-authority")
    if dataclasses.asdict(e1) != dataclasses.asdict(e2):
        fails.append("get_evidence is not deterministic across two calls")

    return fails


# ── AC-8 — no selected-route shape; import allowlist ────────────────────────

def test_ac8_no_selected_route_shape_and_import_allowlist() -> list[str]:
    fails: list[str] = []

    field_names = {f.name for f in dataclasses.fields(EvaluateSeamResult)}
    if "selected_route_reason" in field_names:
        fails.append("EvaluateSeamResult carries a 'selected_route_reason' field")
    forbidden_substrings = ("selected_route", "route_reason", "chosen_route")
    for name in field_names:
        for pattern in forbidden_substrings:
            if pattern in name:
                fails.append(f"EvaluateSeamResult.{name} looks like a selected-route field ({pattern!r})")
    expected_fields = {
        "status",
        "seam_id",
        "permitted_sdlc_routes",
        "human_decision_requirement",
        "constraint_findings",
        "findings",
        # Post-ratification remediation (DA Finding A) — see contract.py's
        # own docstring; not a selected-route shape (checked separately
        # above via `forbidden_substrings`).
        "derivation_record",
    }
    if field_names != expected_fields:
        fails.append(f"EvaluateSeamResult fields changed unexpectedly: {sorted(field_names)}")

    # Import allowlist over sgsl/service.py's own AST — no stray external
    # dependency beyond the expected mechanical-tier modules + stdlib + sgsl.
    allowed_modules = {
        "__future__",
        "typing",
        "queries",
        "steward_report",
        "validate_governance",
        "load_graph",
        "sgsl",
        "sgsl.contract",
        # Post-ratification remediation (DA Finding A) — WS4's own submodule,
        # same package `sgsl.contract` already lives in.
        "sgsl.derivation",
    }
    service_path = SGSL_DIR / "service.py"
    tree = ast.parse(service_path.read_text(encoding="utf-8"), filename=str(service_path))
    seen_modules: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                seen_modules.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                seen_modules.add(node.module)
    stray = seen_modules - allowed_modules
    if stray:
        fails.append(f"sgsl/service.py imports outside the allowlist: {sorted(stray)}")

    return fails


# ── AC-9 — all 7 GovernedState values reachable; no empty-evidence auto-collapse ──

def test_ac9_governed_state_taxonomy_reachable() -> list[str]:
    fails: list[str] = []
    reached: dict[str, str] = {}

    def _record(state: str, how: str) -> None:
        reached.setdefault(state, how)

    # -- 3 states, real e3 data, no monkeypatching -------------------------
    r_contested = query_governance(DEFAULT_REQUEST)
    if r_contested.status == "contested":
        _record("contested", "query_governance(real e3 request)")
    else:
        fails.append(f"real e3 query_governance did not reach 'contested' (got {r_contested.status!r})")

    r_unsupported = query_governance("an uncurated request nobody asked")
    if r_unsupported.status == "unsupported_scope":
        _record("unsupported_scope", "query_governance(uncurated subject)")
    else:
        fails.append(f"did not reach 'unsupported_scope' (got {r_unsupported.status!r})")

    r_invalid = query_governance("")
    if r_invalid.status == "invalid_request":
        _record("invalid_request", "query_governance('')")
    else:
        fails.append(f"did not reach 'invalid_request' (got {r_invalid.status!r})")

    # -- 4 states, constructed/monkeypatched governance-binding fixtures ----
    def _raise_internal_failure(*_a, **_kw):
        raise steward_report.StewardReportError("AC-9 synthetic internal failure")

    with _patched(steward_report, "_read_governance_binding", _raise_internal_failure):
        r_internal = query_governance(DEFAULT_REQUEST)
    if r_internal.status == "internal_failure":
        _record("internal_failure", "query_governance with _read_governance_binding raising")
    else:
        fails.append(f"did not reach 'internal_failure' (got {r_internal.status!r})")

    conformant_binding = _synthetic_binding(
        authority_status="ratified",
        authoritative_site="some-ratified-site",
        control_bound_evidence=[{"path": "p", "anchor": "1"}],
        control_gaps=[],
        posture="implemented",
    )
    conformant_reg = _synthetic_regulatory_status(CURATED_SEAM_ID, "ratified")
    with _patched(steward_report, "_read_governance_binding", lambda G, edge_id: conformant_binding), \
         _patched(queries, "get_regulatory_status", lambda G, edge_id: conformant_reg):
        r_conformant = query_governance(DEFAULT_REQUEST)
    if r_conformant.status == "conformant":
        _record("conformant", "query_governance over a constructed non-contested, fully-evidenced binding")
        if r_conformant.human_decision_requirement.required:
            fails.append("constructed conformant fixture unexpectedly requires human decision")
    else:
        fails.append(f"did not reach 'conformant' (got {r_conformant.status!r})")

    insufficient_binding = _synthetic_binding(
        authority_status="ratified",
        authoritative_site="some-ratified-site",
        control_bound_evidence=[],  # AC-4/AC-9: empty bound_evidence -> finding-level insufficient
        control_gaps=[],
        # No implementation_posture / observed_competing_sites findings, so
        # the ONE finding this fixture produces is the empty-evidence
        # control_coverage finding — making envelope-level insufficient_
        # evidence reachable without any OTHER, non-insufficient finding to
        # otherwise resolve the envelope status (AC-9's own promotion rule).
        include_implementation_posture=False,
    )
    insufficient_reg = _synthetic_regulatory_status(CURATED_SEAM_ID, "ratified")
    with _patched(steward_report, "_read_governance_binding", lambda G, edge_id: insufficient_binding), \
         _patched(queries, "get_regulatory_status", lambda G, edge_id: insufficient_reg):
        r_insufficient = query_governance(DEFAULT_REQUEST)
    if r_insufficient.status == "insufficient_evidence":
        _record("insufficient_evidence", "query_governance where every finding is insufficient")
    else:
        fails.append(f"did not reach 'insufficient_evidence' (got {r_insufficient.status!r})")
    # The single control_coverage finding itself must ALSO carry
    # insufficient_evidence at the finding level (AC-4/AC-9's own guard: this
    # is never an envelope-only artifact of averaging).
    finding_statuses = {f.status for f in r_insufficient.findings if f.source == "control_coverage"}
    if finding_statuses != {"insufficient_evidence"}:
        fails.append(
            f"finding-level status for the empty-evidence invariant is {finding_statuses!r}, "
            f"expected {{'insufficient_evidence'}}"
        )

    # non_conformant: reached via evaluate_seam's REAL validate_governance.py
    # constraint check (AC-3 authority pin), never via the private helper in
    # isolation — authority_status is deliberately NOT 'contested' here (else
    # branch 1 of _promote_envelope_status would win first), but an
    # authoritative_site is asserted with no ratified_by backing it, which
    # validate_governance.check_ac3_authority_pin rejects as a real error.
    non_conformant_binding = _synthetic_binding(
        authority_status="ratified",
        authoritative_site="unbacked-site",
        ratified_by=None,
        control_bound_evidence=[{"path": "p", "anchor": "1"}],
        control_gaps=[],
        posture="implemented",
    )
    with _patched(steward_report, "_read_governance_binding", lambda G, edge_id: non_conformant_binding):
        r_non_conformant = evaluate_seam(CURATED_SEAM_ID)
    if r_non_conformant.status == "non_conformant":
        _record("non_conformant", "evaluate_seam over a constructed unbacked-authority binding (AC-3 error)")
        if not any(f.channel == "error" for f in r_non_conformant.constraint_findings):
            fails.append("constructed non_conformant fixture produced no constraint 'error' channel finding")
    else:
        fails.append(f"did not reach 'non_conformant' (got {r_non_conformant.status!r})")

    expected_states = {
        "unsupported_scope",
        "internal_failure",
        "contested",
        "insufficient_evidence",
        "conformant",
        "non_conformant",
        "invalid_request",
    }
    missing = expected_states - set(reached)
    if missing:
        fails.append(f"GovernedState value(s) never demonstrated reachable: {sorted(missing)}")

    return fails


# ── DA Finding A closure — derivation_record wired to both live operations ──

def test_da_finding_a_derivation_record_wired() -> list[str]:
    """Closes DA Finding A (post-H9 review): `build_derivation_record`
    (WS4) had zero call sites in `service.py` — FIB §6.4's three required
    facts (capability invoked, deterministic rule id, rule/graph version)
    were satisfied by the type system but not by the queryable interface.
    Not a new acceptance criterion; this is the remediation's own gate.
    """
    fails: list[str] = []

    r_query = query_governance(DEFAULT_REQUEST)
    dr_query = r_query.derivation_record
    if dr_query is None:
        fails.append("query_governance(real e3 request).derivation_record is None")
    else:
        if dr_query.capability_invoked != "query_governance":
            fails.append(
                f"query_governance derivation_record.capability_invoked = "
                f"{dr_query.capability_invoked!r}, expected 'query_governance'"
            )
        if dr_query.derivation_rule_id != _DERIVATION_RULE_ID:
            fails.append(
                f"query_governance derivation_record.derivation_rule_id = "
                f"{dr_query.derivation_rule_id!r}, expected {_DERIVATION_RULE_ID!r}"
            )

    r_seam = evaluate_seam(CURATED_SEAM_ID)
    dr_seam = r_seam.derivation_record
    if dr_seam is None:
        fails.append("evaluate_seam(real e3 seam).derivation_record is None")
    else:
        if dr_seam.capability_invoked != "evaluate_seam":
            fails.append(
                f"evaluate_seam derivation_record.capability_invoked = "
                f"{dr_seam.capability_invoked!r}, expected 'evaluate_seam'"
            )
        if dr_seam.derivation_rule_id != _DERIVATION_RULE_ID:
            fails.append(
                f"evaluate_seam derivation_record.derivation_rule_id = "
                f"{dr_seam.derivation_rule_id!r}, expected {_DERIVATION_RULE_ID!r}"
            )

    return fails


# ── DA Finding B closure — _promote_envelope_status's fallback branch reachable ──

def test_da_finding_b_fallback_branch_reachable() -> list[str]:
    """Closes DA Finding B (post-H9 review): `_promote_envelope_status`'s
    fallback branch 5 (an escalation trigger fired without `authority_status
    == 'contested'` and without a mechanical constraint error) is real,
    reachable code that WS8's own `non_conformant` coverage never exercised
    (that coverage reaches branch 3 — a real AC-3 constraint error — only).

    Fixture design: `authority_status='ratified'` (not 'contested', so branch
    1 does not win first) with a valid `ratified_by` structural stand-in (the
    same real, unrelated ADR-002 citation `test_governance_binding.py`'s own
    State-4 fixture uses, per its header note on why an obviously-unrelated
    ADR is the deliberate choice) so AC-3 passes with zero errors; zero
    `control_gaps` so AC-4's permitted-route set is non-empty (`no_action`)
    and passes with zero errors, so `has_constraint_errors=False` and branch
    3 cannot win either. `lifecycle='proposed'` (not 'accepted') combined
    with `posture='bypassed'` fires ONLY the `frozen_decision_conflict`
    escalation trigger — `authority_status` is 'ratified' so trigger (a)
    does not also fire, and `authoritative_site` is non-null so trigger (c)
    does not also fire either — giving `human_decision_required=True` with
    no other trigger able to explain it. Routed through the REAL
    `evaluate_seam` (not by calling `_promote_envelope_status` in
    isolation), matching AC-9's own methodology.
    """
    fails: list[str] = []

    branch5_binding = _synthetic_binding(
        authority_status="ratified",
        authoritative_site="some-ratified-site",
        ratified_by={
            "decision_id": "ADR-002",
            "source_type": "adr",
            "path": "docs/80-adrs/ADR-002-test-file-organization.md",
            "anchor": "structural stand-in — same pattern as fixtures/state4",
        },
        control_bound_evidence=[{"path": "p", "anchor": "1"}],
        control_gaps=[],
        posture="bypassed",
        lifecycle="proposed",
    )
    with _patched(steward_report, "_read_governance_binding", lambda G, edge_id: branch5_binding):
        r_branch5 = evaluate_seam(CURATED_SEAM_ID)

    if r_branch5.status != "non_conformant":
        fails.append(
            f"branch-5 fixture did not reach 'non_conformant' (got {r_branch5.status!r}) — "
            f"fixture design may have accidentally tripped a different branch"
        )
    if not r_branch5.human_decision_requirement.required:
        fails.append("branch-5 fixture did not set human_decision_requirement.required")
    if "frozen_decision_conflict" not in r_branch5.human_decision_requirement.triggers:
        fails.append(
            f"branch-5 fixture's trigger was {r_branch5.human_decision_requirement.triggers!r}, "
            f"expected 'frozen_decision_conflict' to be present"
        )
    if any(f.channel == "error" for f in r_branch5.constraint_findings):
        fails.append(
            "branch-5 fixture produced a constraint 'error' channel finding — "
            "this would mean branch 3 fired instead of branch 5, invalidating the proof"
        )

    return fails


# ── P0-2 follow-through — WS7 example instances validate against the schema ──

def test_ws7_examples_validate_against_candidate_schema() -> list[str]:
    fails: list[str] = []
    schema = _load_yaml(CANDIDATE_SCHEMA_PATH)
    validator = Draft202012Validator(schema)

    for label, path in (
        ("contested", EXAMPLE_CONTESTED_PATH),
        ("settled", EXAMPLE_SETTLED_PATH),
    ):
        instance = _load_yaml(path)
        errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
        for e in errors:
            loc = "/".join(str(p) for p in e.path) or "(root)"
            fails.append(f"[{label}] {loc}: {e.message}")

    return fails


def main() -> int:
    print("EXEC-095 WS8 — sgsl parity + AC-1,2,3,5,6,7,8,9 + schema-instance validation\n")
    any_fail = False

    results: list[tuple[str, list[str]]] = [
        ("AC-1  governance-tier oracle parity", test_ac1_governance_oracle_parity()),
        ("AC-2  pre-governance-tier oracle parity + Discovery Finding", test_ac2_final_oracle_parity_and_discovery_finding()),
        ("AC-3  no prose-parsed / positional-dot-path identity", test_ac3_no_prose_parsed_identity()),
        ("AC-5  zero writes / no authoritative_site invention / fail-typed scope", test_ac5_zero_writes_and_scope_fail_typed()),
        ("AC-6  no networkx/MultiDiGraph in a public signature", test_ac6_no_networkx_in_public_signature()),
        ("AC-7  determinism (query_governance/evaluate_seam/get_evidence x2)", test_ac7_determinism()),
        ("AC-8  no selected-route shape + import allowlist", test_ac8_no_selected_route_shape_and_import_allowlist()),
        ("AC-9  all 7 GovernedState values reachable", test_ac9_governed_state_taxonomy_reachable()),
        ("DA-A  derivation_record wired to query_governance/evaluate_seam", test_da_finding_a_derivation_record_wired()),
        ("DA-B  _promote_envelope_status fallback branch reachable", test_da_finding_b_fallback_branch_reachable()),
        ("P0-2  WS7 examples validate against the candidate schema", test_ws7_examples_validate_against_candidate_schema()),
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
    print(f"\n{'GREEN' if not any_fail else 'RED'}: {n_pass}/{len(results)} parity checks passed.")
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
