#!/usr/bin/env python3
"""test_sgsl_assembler.py — EXEC-096 WS3 terminal proof for `sgsl/assembler.py`.

Governed by the POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE
(§6 judgment firewall, §7 provenance/fail-closed, §10 exemplar proof, §11
consumer efficacy, §14 success criteria, and its "Addendum (2026-08-31) —
Semantic Parity Scope Clarification") and by EXEC-096 WS3 / DEC-096-2,
DEC-096-5 through DEC-096-12.

Plain-script idiom (`raise SystemExit(main())`, no pytest — deliberately
absent from `tools/organism-graph/requirements.txt`), matching
`test_sgsl_parity.py`'s established convention. DEC-096-5: this is a NEW
file, never an extension of `test_sgsl_parity.py` — that file is itself one
of the THIRTEEN files this build's `containment-comparison` gate proves
unchanged, so editing it would blur exactly the Lane-1 boundary directive §2
warns about.

Proves, in WS3's own lettering:

  (a) SUCCESS PATH — `semantic_mediation("stabilize loyalty accrual")`
      returns a `SemanticMediationResult` that validates against the
      RATIFIED `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` with ZERO
      `jsonschema.Draft202012Validator` errors (directive §10, "schema
      validation = GREEN"). The validation here is INDEPENDENT of
      `sgsl/assembler.py`'s own internal `_validate_against_ratified_schema`
      (this file loads the ratified schema and runs the validator itself)
      so the proof does not reduce to "the module agrees with itself."
  (a) FAIL-CLOSED PATH — MANDATORY per DEC-096-12 (never conditional): a
      constructed negative fixture drives the assembler into the
      `internal_failure` fail-closed shape (directive §7, DEC-096-3/-7) and
      THAT result is asserted to validate against the SAME ratified schema
      with zero errors. Constructed exactly as DEC-096-12/round-6 directs, by
      monkeypatching `steward_report._read_governance_binding` to raise
      `StewardReportError` — the precedent `test_sgsl_parity.py:685-693`
      already established; that one function is called internally by BOTH
      `evaluate_seam` (`sgsl/service.py:481`) and `query_governance` (via
      `build_ruling`), so a single patch point drives the whole assembled
      envelope into `internal_failure`. This deliberately-synthetic fixture
      is what WS3's own phrase "constructed negative fixture" names; WS3's
      "never a scratchpad, never a mock" framing governs proofs (b)-(d)
      against real live `e3` data, which are unpatched throughout.

  (b) TWO-GROUP PARITY against the live `e3` graph (DEC-096-6, revised a
      third time after round-4 finding P0-1):
        (b1) the fifteen fields that are byte-identical across BOTH
             checked-in instances match `semantic-mediation-e3-contested.yaml`
             verbatim (the premise — that they really are identical across
             both instances — is re-verified here by direct comparison
             rather than cited, which is precisely the failure mode round 4
             caught in this EXEC's own prior text);
        (b2) `status` and `human_decision_requirement` are live-computed by
             `_promote_envelope_status` but are NOT identical between the two
             instances; they must match the CONTESTED instance SPECIFICALLY.
             `-settled.yaml`'s values for these two fields are structurally
             unreachable by this v0 assembler (e3's live `authority_status`
             is `contested`; no "admission axis" branch exists anywhere in
             `query_governance`/`evaluate_seam`) and are asserted here to be
             DIFFERENT from the live result, so the target cannot be
             satisfied by accident.

  (c) JUDGMENT-BOUNDARY REGRESSION GUARD (directive §6, DEC-096-2/-4) —
      `governance_axis` / `admissibility_decision` / `required_sdlc_artifact`
      / `selected_route_reason` are `None` on EVERY result this file causes
      the assembler to construct, success path and fail-closed path alike,
      asserted as an unconditional invariant over a recorded ledger of every
      call (never as a spot check on one happy path).

  (d) CONSUMER-EFFICACY CHECK (directive §11) — a downstream-agent-shaped
      function that consumes ONLY the returned `SemanticMediationResult`
      object (never the Steward prose ruling, never SGSL's internal call
      sequence — mechanically guarded via the function's own
      `__code__.co_names`) and recovers every LIVE fact the FIB-094 Steward
      exemplar reported for `e3`: the authority contest, the permitted SDLC
      route set, and the escalation requirement. A confirmation, per §11's
      own framing, not a new reasoning benchmark.

  (e) TWO MECHANICAL REGRESSION GUARDS (round-4 findings):
        (i)  `sgsl.evidence.get_evidence` has ZERO call sites anywhere in
             `tools/organism-graph/sgsl/assembler.py` (DEC-096-8/P0-2 —
             out of v0 scope entirely, not merely unused). Checked over the
             file's own text with comments and string literals (including
             the module docstring, which legitimately NAMES the function
             while explaining its absence) tokenized away, plus an AST scan
             for any call/attribute/import that could reach it;
        (ii) the assembled result's `derivation_record.capability_invoked ==
             "semantic_mediation"` (DEC-096-9/P0-3 — proves the assembler
             minted its OWN `DerivationRecord` instead of passing through
             `query_governance`'s `"query_governance"`-tagged one).

  (f) LAYERING BOUNDARY GUARD (DEC-096-13) — added after WS3's first run
      surfaced an AC-5 failure in `test_sgsl_parity.py` whose real cause was
      architectural, not cosmetic: `sgsl/assembler.py` had become the FIRST
      `sgsl/*.py` module to perform filesystem I/O, opening the ratified
      schema itself. AC-5 had, until then, encoded two invariants at once —
      its STATED one ("SGSL performs no writes") and an accidental but real
      one ("`sgsl/*` performs no direct filesystem I/O"), indistinguishable
      while every Lane 1 module acquired its artifacts through
      `load_graph()`. DEC-096-13 resolved this by moving schema acquisition
      behind the `load_semantic_mediation_schema` infrastructure adapter
      rather than by weakening AC-5 or disguising the `open(` call.
        (i)  NO module in the `sgsl/` package performs direct filesystem I/O
             — asserted package-wide, not just over `assembler.py`, since
             DEC-096-13's rule is a package-level layering invariant. This
             guard is deliberately STRICTER than AC-5, which does not list
             `read_text(`/`read_bytes(`: a `.open("r")` -> `.read_text()`
             swap would clear AC-5 while leaving the crossing in place, and
             that "fix" was explicitly rejected. Verified non-vacuous by
             probe: a planted `read_text()` call inside `sgsl/` trips this
             guard while AC-5 still reports 11/11 GREEN. Delegation is also
             asserted POSITIVELY (assembler.py must import the adapter), so
             a module that silently stopped validating cannot pass by
             absence alone;
        (ii) the adapter resolves the RATIFIED contract — never a
             `candidate/` copy — its compiled validator carries that file's
             own content (parsed here independently, so the check is not
             circular), and a missing schema fails closed as
             `SemanticMediationSchemaError` rather than validating against
             nothing (`steward_report.py`'s own precedent for the sibling
             `STEWARD-RULING-SCHEMA-v0.yaml`).

The five pre-existing Lane-1 gate scripts (`test_sgsl_parity.py`,
`run_golden.py`, `test_steward_report.py`, `test_validate_regression.py`,
`test_governance_binding.py`) are re-run alongside this file by EXEC-096's
own `test-pass` gate, and the thirteen-file `containment-comparison` gate
runs after it — neither is re-implemented here.

Usage:
  python tools/organism-graph/test_sgsl_assembler.py
"""
from __future__ import annotations

import ast
import dataclasses
import io
import sys
import tokenize
from contextlib import contextmanager
from pathlib import Path
from typing import Any

# Fail-closed dependency guard (NFR-6) — mirrors test_sgsl_parity.py /
# test_steward_report.py verbatim in posture.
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

import steward_report
from validate_graph import REPO_ROOT

from sgsl.assembler import semantic_mediation
from sgsl.contract import SemanticMediationResult

TOOLS_DIR = Path(__file__).resolve().parent
ASSEMBLER_PATH = TOOLS_DIR / "sgsl" / "assembler.py"

# ── the RATIFIED contract (Gate H9 + re-ratification) ──────────────────────
# NOT the `candidate/` copy `test_sgsl_parity.py` validates WS7's two example
# instances against — directive §8/§10 and DEC-096-7 both name the ratified
# schema specifically. Loaded and validated HERE, independently of
# `sgsl/assembler.py`'s own internal validation call, so this proof is not
# circular.
SGSL_DELIVERABLES_DIR = REPO_ROOT / "docs/00-vision/agentic-loop/SGSL/40-deliverables"
RATIFIED_SCHEMA_PATH = SGSL_DELIVERABLES_DIR / "SEMANTIC-MEDIATION-SCHEMA-v0.yaml"
EXAMPLE_CONTESTED_PATH = SGSL_DELIVERABLES_DIR / "examples" / "semantic-mediation-e3-contested.yaml"
EXAMPLE_SETTLED_PATH = SGSL_DELIVERABLES_DIR / "examples" / "semantic-mediation-e3-settled.yaml"

DEFAULT_REQUEST = "stabilize loyalty accrual"
CURATED_SEAM_ID = "e3"

# WS3(b1) — the fields WS3 enumerates as byte-identical across BOTH checked-in
# instances (genuinely axis-invariant, live-derivable facts). The enumeration
# is WS3's own, reproduced verbatim; its PREMISE (that they really are
# identical across both instances) is re-verified mechanically in
# `test_b1_axis_invariant_field_parity` rather than trusted.
B1_FIELDS = (
    "subject",
    "seam_id",
    "affected_organs",
    "affected_edges",
    "affected_meanings",
    "implicated_invariants",
    "governance_state",
    "authority_state",
    "control_coverage",
    "findings",
    "constraint_findings",
    "evidence",
    "derivation_provenance",
    "derivation_record",
    "boundary_limitations",
    "permitted_sdlc_routes",
)

# WS3(b2) — live-computed by `_promote_envelope_status`, NOT identical across
# the two instances; the CONTESTED instance is the sole live-reachable target.
B2_FIELDS = ("status", "human_decision_requirement")

# WS3(c) — the four HISTORICAL/SOURCE-ONLY judgment-tier fields (DEC-096-2,
# revised twice; directive §6 "may echo, may not author"; the directive's own
# Addendum (2026-08-31) confirms they are excluded from the parity obligation
# and remain lawfully null).
JUDGMENT_TIER_FIELDS = (
    "governance_axis",
    "admissibility_decision",
    "required_sdlc_artifact",
    "selected_route_reason",
)

# Advisory-only (FIB §5.2/§6.8); `None` in v0 on every path — accounted for
# here purely so the four groups above provably cover every envelope field
# (no field escapes the proof unnoticed).
ADVISORY_FIELDS = ("next_capability",)


# ── helpers ────────────────────────────────────────────────────────────────

@contextmanager
def _patched(module: Any, name: str, value: Any):
    """Temporarily replace `module.name`, restoring it on exit even on error.

    Reproduced from `test_sgsl_parity.py`'s own helper (that file is
    containment-frozen and must not be imported from or edited — DEC-096-5).
    Safe for the negative fixture below for the same reason stated there: the
    patched attribute is a MODULE-level name looked up dynamically at call
    time (never a reference captured at import time), so it affects both
    `steward_report.build_ruling`'s own internal bare-name call AND
    `sgsl/service.py`'s explicit `steward_report.<name>(...)` call sites —
    which is exactly why ONE patch point drives BOTH constituent primitives
    (`query_governance` via `build_ruling`, and `evaluate_seam` directly)
    into `internal_failure` at once (DEC-096-12).
    """
    original = getattr(module, name)
    setattr(module, name, value)
    try:
        yield
    finally:
        setattr(module, name, original)


def _load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def _canonical_instance(result: SemanticMediationResult) -> dict:
    """DEC-095-2's canonical serialization convention — the SAME one
    `sgsl/assembler.py:_validate_against_ratified_schema` uses and the same
    one the two checked-in example instances were authored against — so the
    parity proofs below diff like against like rather than a raw
    `dataclasses.asdict()` dict against YAML-loaded scalars.
    """
    return yaml.safe_load(
        yaml.safe_dump(
            dataclasses.asdict(result),
            sort_keys=False,
            default_flow_style=False,
            allow_unicode=True,
        )
    )


def _schema_errors(instance: dict) -> list[str]:
    """Zero-error validation against the RATIFIED schema, run by this test
    file itself (never by delegating to the module under test)."""
    validator = Draft202012Validator(_load_yaml(RATIFIED_SCHEMA_PATH))
    return [
        f"{'/'.join(str(p) for p in e.path) or '(root)'}: {e.message}"
        for e in sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    ]


# WS3(c)'s ledger — EVERY `SemanticMediationResult` this file causes the
# assembler to construct is recorded here, so the judgment-boundary invariant
# is asserted over all of them (success path AND fail-closed path), not over
# one convenient call.
_RESULT_LEDGER: list[tuple[str, SemanticMediationResult]] = []


def _record(label: str, result: SemanticMediationResult) -> SemanticMediationResult:
    _RESULT_LEDGER.append((label, result))
    return result


# ── (a) success path — ratified-schema validation is GREEN ─────────────────

def test_a_success_path_schema_green() -> list[str]:
    fails: list[str] = []

    result = _record("success: semantic_mediation(e3 request)", semantic_mediation(DEFAULT_REQUEST))

    if not isinstance(result, SemanticMediationResult):
        fails.append(f"semantic_mediation returned {type(result).__name__}, expected SemanticMediationResult")
        return fails

    if result.status == "internal_failure":
        fails.append(
            "the LIVE e3 call returned status='internal_failure' — the exemplar path "
            "(directive §10) did not produce a complete lawful result"
        )

    errors = _schema_errors(_canonical_instance(result))
    for e in errors:
        fails.append(f"[success path] ratified-schema error: {e}")

    return fails


# ── (a) fail-closed path — MANDATORY negative fixture (DEC-096-12) ─────────

def test_a_failclosed_negative_fixture_schema_green() -> list[str]:
    """DEC-096-7 + DEC-096-12: the SAME ratified-schema validation must run
    over the directive-§7 fail-closed result, and it must actually be
    EXERCISED — a conditional clause ("if that path is reached") would let
    GATE_COMPLETION pass without §7's requirement ever having run once.
    """
    fails: list[str] = []

    def _raise_internal_failure(*_a, **_kw):
        raise steward_report.StewardReportError("EXEC-096 WS3 synthetic internal failure")

    with _patched(steward_report, "_read_governance_binding", _raise_internal_failure):
        result = _record(
            "fail-closed: _read_governance_binding raising StewardReportError",
            semantic_mediation(DEFAULT_REQUEST),
        )

    if not isinstance(result, SemanticMediationResult):
        fails.append(f"fail-closed path returned {type(result).__name__}, expected SemanticMediationResult")
        return fails

    if result.status != "internal_failure":
        fails.append(
            f"negative fixture did not drive the assembler into the fail-closed shape "
            f"(status={result.status!r}, expected 'internal_failure') — directive §7 / "
            f"DEC-096-3 remains unexercised, so this proof is vacuous"
        )

    # Directive §7: fail closed, never fabricate. A minted `derivation_record`
    # on this path would be a graph/ruleset version the failing constituent
    # call never had in hand — exactly the invented fact §7 forbids.
    if result.derivation_record is not None:
        fails.append(
            f"fail-closed result carries a derivation_record "
            f"({result.derivation_record!r}) — directive §7 forbids fabricating "
            f"provenance the failing constituent call never produced"
        )

    errors = _schema_errors(_canonical_instance(result))
    for e in errors:
        fails.append(f"[fail-closed path] ratified-schema error: {e}")

    # The fixture must be genuinely synthetic, not a latent live defect: the
    # same call outside the patch must NOT be internal_failure. (Also proves
    # `_patched` restored the original binding reader.)
    post = semantic_mediation(DEFAULT_REQUEST)
    _record("post-fixture restoration check", post)
    if post.status == "internal_failure":
        fails.append(
            "the live e3 call is STILL 'internal_failure' after the fixture was "
            "unpatched — the negative proof is confounded with a real defect"
        )

    return fails


# ── (b1) axis-invariant, live-derivable field parity ──────────────────────

def test_b1_axis_invariant_field_parity() -> list[str]:
    fails: list[str] = []

    contested = _load_yaml(EXAMPLE_CONTESTED_PATH)
    settled = _load_yaml(EXAMPLE_SETTLED_PATH)
    live = _canonical_instance(_record("parity: semantic_mediation(e3 request)", semantic_mediation(DEFAULT_REQUEST)))

    # Field-group accounting: every field on the envelope must belong to
    # exactly one of the four groups, so no field silently escapes the proof.
    covered = set(B1_FIELDS) | set(B2_FIELDS) | set(JUDGMENT_TIER_FIELDS) | set(ADVISORY_FIELDS)
    declared = {f.name for f in dataclasses.fields(SemanticMediationResult)}
    if declared != covered:
        fails.append(
            f"envelope field accounting drifted — fields on SemanticMediationResult but in no "
            f"WS3 proof group: {sorted(declared - covered)}; in a group but not on the dataclass: "
            f"{sorted(covered - declared)}"
        )
    if set(live) != declared:
        fails.append(
            f"serialized live result's keys differ from the dataclass fields: "
            f"extra={sorted(set(live) - declared)}, missing={sorted(declared - set(live))}"
        )

    # Re-verify (never cite) the premise: these fields really ARE identical
    # across BOTH checked-in instances. Round-4 finding P0-1 was caused
    # precisely by citing a once-verified diff instead of re-running it.
    for name in B1_FIELDS:
        if contested.get(name) != settled.get(name):
            fails.append(
                f"PREMISE VIOLATED — '{name}' is NOT byte-identical across the two checked-in "
                f"instances, so it does not belong in WS3(b1)'s axis-invariant group: "
                f"contested={contested.get(name)!r} settled={settled.get(name)!r}"
            )

    for name in B1_FIELDS:
        if live.get(name) != contested.get(name):
            fails.append(
                f"[b1] '{name}' does not match semantic-mediation-e3-contested.yaml:\n"
                f"            live   = {live.get(name)!r}\n"
                f"            oracle = {contested.get(name)!r}"
            )

    return fails


# ── (b2) status / human_decision_requirement — CONTESTED instance only ────

def test_b2_status_and_escalation_match_contested_only() -> list[str]:
    fails: list[str] = []

    contested = _load_yaml(EXAMPLE_CONTESTED_PATH)
    settled = _load_yaml(EXAMPLE_SETTLED_PATH)
    live = _canonical_instance(_record("parity(b2): semantic_mediation(e3 request)", semantic_mediation(DEFAULT_REQUEST)))

    for name in B2_FIELDS:
        # The whole reason this is a SEPARATE group: these two are
        # live-computed but differ between the instances. If a future edit
        # made them identical, the "contested specifically" claim below would
        # become untestable rather than merely true.
        if contested.get(name) == settled.get(name):
            fails.append(
                f"PREMISE VIOLATED — '{name}' is now identical across both checked-in instances; "
                f"WS3(b2)'s two-group split (DEC-096-6, third revision) no longer describes the data"
            )

        if live.get(name) != contested.get(name):
            fails.append(
                f"[b2] '{name}' does not match semantic-mediation-e3-contested.yaml:\n"
                f"            live      = {live.get(name)!r}\n"
                f"            contested = {contested.get(name)!r}"
            )

        # Never a parity target: `-settled.yaml`'s values here are
        # structurally unreachable for this v0 assembler (no admission-axis
        # branch exists in `query_governance`/`evaluate_seam`).
        if live.get(name) == settled.get(name):
            fails.append(
                f"[b2] '{name}' matched semantic-mediation-e3-settled.yaml "
                f"({live.get(name)!r}) — the settled instance is NOT a live parity target "
                f"and reaching its value would mean an admission-axis branch appeared"
            )

    return fails


# ── (c) judgment-boundary regression guard, over EVERY recorded result ────

def test_c_judgment_boundary_invariant() -> list[str]:
    """Directive §6 ("it may echo, it may not author") / DEC-096-2 / DEC-096-4.

    Asserted across the whole ledger — every result this file caused the
    assembler to construct, including the fail-closed one — rather than as a
    default that happens to hold on one code path.
    """
    fails: list[str] = []

    if len(_RESULT_LEDGER) < 2:
        fails.append(
            f"only {len(_RESULT_LEDGER)} assembler result(s) recorded — the judgment-boundary "
            f"invariant must be asserted over BOTH the success path and the fail-closed path; "
            f"this check would be vacuous"
        )

    labels = {label for label, _ in _RESULT_LEDGER}
    if not any(label.startswith("fail-closed") for label in labels):
        fails.append("no fail-closed result in the ledger — the invariant is untested on that path")

    for label, result in _RESULT_LEDGER:
        for name in JUDGMENT_TIER_FIELDS:
            value = getattr(result, name)
            if value is not None:
                fails.append(
                    f"[{label}] judgment-tier field '{name}' is {value!r}, expected None — "
                    f"the assembler authored a judgment it is not authorized to make"
                )
        for name in ADVISORY_FIELDS:
            value = getattr(result, name)
            if value is not None:
                fails.append(
                    f"[{label}] advisory field '{name}' is {value!r}, expected None in v0"
                )

    return fails


# ── (d) consumer-efficacy check (directive §11) ───────────────────────────

# The FIB-094 Steward exemplar's own LIVE facts for `e3`, as literal
# constants. Stated here rather than read from the Steward ruling file
# on purpose: directive §11 asks whether a downstream agent can recover the
# same governed understanding *without being given the Steward prose
# artifact*, so this test never opens it.
STEWARD_EXEMPLAR_E3_FACTS = {
    # Authority contest (the exemplar's `authority_site_facts`).
    "meaning": "meaning-accrual-basis",
    "observation_status": "ratified",
    "authority_status": "contested",
    "authoritative_site": None,
    "competing_sites": ["rpc_close_rating_slip", "mint_points_rpc"],
    # Permitted routes (the exemplar's `permitted_sdlc_routes`) — a SET the
    # graph derives, never a selection.
    "permitted_sdlc_routes": ["ADR", "investigation"],
    # Escalation requirement (`human_decision_required` /
    # `human_decision_trigger`).
    "human_decision_required": True,
    "human_decision_triggers": [
        "contested_or_unratified_authority",
        "frozen_decision_conflict",
        "ownership_or_semantics_unestablished",
    ],
}


def _downstream_agent_briefing(result: SemanticMediationResult) -> dict[str, Any]:
    """A downstream agent's whole view of `e3`, derived from ONE object.

    Consumes only `result`. It never reads a file, never touches the Steward
    prose ruling, and never knows that SGSL reached these facts by calling
    `query_governance` and `evaluate_seam` (directive §11 / §14's "a
    downstream consumer does not need to know the internal SGSL primitive
    call sequence"). `test_d_consumer_efficacy` mechanically enforces that
    closure over this function's own `__code__.co_names`.
    """
    authority = result.authority_state
    escalation = result.human_decision_requirement
    return {
        "meaning": authority.authority_site_facts.get("meaning"),
        "observation_status": authority.observation_status,
        "authority_status": authority.authority_status,
        "authoritative_site": authority.authoritative_site,
        "competing_sites": [
            site.get("site")
            for site in authority.authority_site_facts.get("observed_competing_sites", [])
        ],
        "permitted_sdlc_routes": list(result.permitted_sdlc_routes),
        "human_decision_required": escalation.required,
        "human_decision_triggers": list(escalation.triggers),
        # What the consumer must NOT be handed: a route SELECTION. The
        # envelope gives it the permitted set and the open escalation, and
        # nothing that resolves either (directive §6).
        "route_selected_by_sgsl": result.required_sdlc_artifact,
        "route_selection_reason_from_sgsl": result.selected_route_reason,
    }


def test_d_consumer_efficacy() -> list[str]:
    fails: list[str] = []

    # Closure guard — the "downstream agent" must genuinely see only the one
    # object. Any of these names appearing in its code would mean it reached
    # for the prose ruling, the filesystem, or SGSL's own primitives.
    forbidden = {
        "open",
        "yaml",
        "steward_report",
        "query_governance",
        "evaluate_seam",
        "get_evidence",
        "semantic_mediation",
        "Path",
        "_load_yaml",
        "STEWARD_EXEMPLAR_E3_FACTS",
        "EXAMPLE_CONTESTED_PATH",
    }
    reached = forbidden & set(_downstream_agent_briefing.__code__.co_names)
    if reached:
        fails.append(
            f"_downstream_agent_briefing reaches outside the single result object: {sorted(reached)}"
        )

    result = _record("consumer efficacy: semantic_mediation(e3 request)", semantic_mediation(DEFAULT_REQUEST))
    briefing = _downstream_agent_briefing(result)

    for key, expected in STEWARD_EXEMPLAR_E3_FACTS.items():
        actual = briefing.get(key)
        if actual != expected:
            fails.append(
                f"[consumer efficacy] '{key}' is not recoverable from the assembled result alone:\n"
                f"            recovered        = {actual!r}\n"
                f"            steward exemplar = {expected!r}"
            )

    # The consumer receives the permitted SET and the open escalation — and
    # NO selection among them (directive §6's firewall, from the consumer's
    # own side of the boundary).
    if briefing["route_selected_by_sgsl"] is not None:
        fails.append(
            f"[consumer efficacy] the assembled result handed the consumer a SELECTED route "
            f"({briefing['route_selected_by_sgsl']!r}) — SGSL may echo, it may not author"
        )
    if briefing["route_selection_reason_from_sgsl"] is not None:
        fails.append(
            "[consumer efficacy] the assembled result handed the consumer a route-selection "
            "reason — SGSL may echo, it may not author"
        )

    return fails


# ── (e)(i) get_evidence has zero call sites in assembler.py ───────────────

def _code_only_names(path: Path) -> list[str]:
    """Every NAME token in a source file, with COMMENT and STRING (and
    f-string literal) tokens removed — so the module docstring's legitimate
    PROSE mention of `get_evidence` (it explains the function's absence,
    DEC-096-8) is not mistaken for a call site, while any real code
    reference is caught.
    """
    source = path.read_text(encoding="utf-8")
    skipped = {tokenize.COMMENT, tokenize.STRING, tokenize.NL, tokenize.NEWLINE}
    for extra in ("FSTRING_START", "FSTRING_MIDDLE", "FSTRING_END"):
        token_type = getattr(tokenize, extra, None)
        if token_type is not None:
            skipped.add(token_type)
    names: list[str] = []
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type in skipped:
            continue
        if tok.type == tokenize.NAME:
            names.append(tok.string)
    return names


def test_e1_no_get_evidence_call_sites() -> list[str]:
    """DEC-096-8 / round-4 finding P0-2 — `sgsl.evidence.get_evidence` is out
    of v0 scope ENTIRELY, not merely unused by coincidence."""
    fails: list[str] = []

    if "get_evidence" in _code_only_names(ASSEMBLER_PATH):
        fails.append(
            "'get_evidence' appears in sgsl/assembler.py's executable code (not merely its "
            "docstring/comments) — DEC-096-8 puts it out of v0 scope entirely"
        )

    tree = ast.parse(ASSEMBLER_PATH.read_text(encoding="utf-8"), filename=str(ASSEMBLER_PATH))
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and node.attr == "get_evidence":
            fails.append(f"sgsl/assembler.py accesses `.get_evidence` (line {node.lineno})")
        elif isinstance(node, ast.Name) and node.id == "get_evidence":
            fails.append(f"sgsl/assembler.py references the name `get_evidence` (line {node.lineno})")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0:2] == ["sgsl", "evidence"]:
                    fails.append(f"sgsl/assembler.py imports {alias.name} (line {node.lineno})")
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            if module == "sgsl.evidence" or module.startswith("sgsl.evidence."):
                fails.append(f"sgsl/assembler.py imports from {module} (line {node.lineno})")
            if module in {"sgsl", "sgsl.service"} and any(
                alias.name in {"evidence", "get_evidence"} for alias in node.names
            ):
                fails.append(
                    f"sgsl/assembler.py imports an evidence-capability name from {module} "
                    f"(line {node.lineno})"
                )

    return fails


# ── (e)(ii) the assembler mints its OWN derivation_record ─────────────────

def test_e2_derivation_record_is_semantic_mediation() -> list[str]:
    """DEC-096-9 / round-4 finding P0-3 — passing `query_governance`'s own
    record through would carry `capability_invoked: "query_governance"` and
    silently fail (b1) against both checked-in oracles."""
    fails: list[str] = []

    result = _record("derivation_record: semantic_mediation(e3 request)", semantic_mediation(DEFAULT_REQUEST))
    record = result.derivation_record

    if record is None:
        fails.append("the live e3 result carries no derivation_record (directive §7: provenance must be live)")
        return fails

    if record.capability_invoked != "semantic_mediation":
        fails.append(
            f"derivation_record.capability_invoked = {record.capability_invoked!r}, expected "
            f"'semantic_mediation' — the assembler passed a constituent call's own record "
            f"through instead of minting its own (DEC-096-9)"
        )

    return fails


# ── (f) DEC-096-13 — SGSL performs no direct filesystem I/O ───────────────

# Names that constitute direct filesystem acquisition. Deliberately BROADER
# than `test_sgsl_parity.py`'s AC-5 forbidden list, which catches `open(`,
# `write_text(` and `write_bytes(` but NOT `read_text(`/`read_bytes(`. That
# omission is exactly what made a `.open("r")` -> `.read_text()` swap look
# like a "fix" for the AC-5 failure this build hit: it would have cleared the
# scan while leaving `sgsl/*` doing its own file acquisition. DEC-096-13
# rejected that move and stated the stronger invariant; this guard is what
# makes the stronger invariant real, so the dodge fails here even though
# AC-5 would let it pass.
_FILESYSTEM_ACQUISITION_NAMES = frozenset({
    "open",
    "read_text",
    "read_bytes",
    "write_text",
    "write_bytes",
})


def test_f_sgsl_package_performs_no_filesystem_io() -> list[str]:
    """DEC-096-13 — "Schema acquisition is infrastructure, not SGSL
    semantics. `sgsl/*.py` SHALL perform no direct filesystem I/O."

    Asserted over the WHOLE `sgsl/` package, not merely `assembler.py`: the
    invariant DEC-096-13 states is a package-level layering rule, and every
    Lane 1 module already satisfies it (each acquires its graph via
    `load_graph.load_graph()`, never a path of its own). Scoping this guard
    to `assembler.py` alone would let the next new SGSL module reintroduce
    the same crossing unobserved — which is precisely how this one arrived.
    """
    fails: list[str] = []
    sgsl_dir = TOOLS_DIR / "sgsl"

    for py_file in sorted(sgsl_dir.glob("*.py")):
        for name in _code_only_names(py_file):
            if name in _FILESYSTEM_ACQUISITION_NAMES:
                fails.append(
                    f"sgsl/{py_file.name} performs direct filesystem I/O via {name!r} — "
                    f"DEC-096-13 requires artifact acquisition be delegated to a top-level "
                    f"infrastructure adapter (the load_graph.py posture)"
                )

    # The delegation must be POSITIVELY present, not merely inferred from the
    # absence of `open(`: a module that silently stopped validating would also
    # pass the scan above.
    tree = ast.parse(ASSEMBLER_PATH.read_text(encoding="utf-8"), filename=str(ASSEMBLER_PATH))
    imports_adapter = any(
        (isinstance(node, ast.ImportFrom) and node.module == "load_semantic_mediation_schema")
        or (
            isinstance(node, ast.Import)
            and any(a.name == "load_semantic_mediation_schema" for a in node.names)
        )
        for node in ast.walk(tree)
    )
    if not imports_adapter:
        fails.append(
            "sgsl/assembler.py does not import load_semantic_mediation_schema — the "
            "DEC-096-13 boundary is not actually being crossed through the adapter"
        )

    return fails


def test_f_adapter_resolves_ratified_contract() -> list[str]:
    """DEC-096-13 — the adapter must acquire the RATIFIED schema (the one
    Gate H9 ratified and re-ratified), never the `candidate/` copy, and must
    fail closed rather than validate against nothing when it is absent.
    """
    fails: list[str] = []

    import load_semantic_mediation_schema as adapter

    if adapter.SEMANTIC_MEDIATION_SCHEMA_PATH != RATIFIED_SCHEMA_PATH:
        fails.append(
            f"adapter resolves {adapter.SEMANTIC_MEDIATION_SCHEMA_PATH}, but this test's own "
            f"independently-derived ratified path is {RATIFIED_SCHEMA_PATH}"
        )
    if "candidate" in adapter.SEMANTIC_MEDIATION_SCHEMA_PATH.parts:
        fails.append("adapter resolves to a `candidate/` schema copy, not the ratified contract")

    # The validator really is compiled over the ratified file's own content —
    # parsed here independently of the adapter, so this is not circular.
    if adapter.semantic_mediation_validator().schema != _load_yaml(RATIFIED_SCHEMA_PATH):
        fails.append("the adapter's compiled validator does not carry the ratified schema's content")

    # Fail-closed on a missing artifact (steward_report.py's own precedent for
    # the sibling STEWARD-RULING-SCHEMA-v0.yaml contract).
    missing = RATIFIED_SCHEMA_PATH.parent / "NO-SUCH-SCHEMA-v0.yaml"
    with _patched(adapter, "SEMANTIC_MEDIATION_SCHEMA_PATH", missing):
        try:
            adapter.load_semantic_mediation_schema()
        except adapter.SemanticMediationSchemaError:
            pass
        except Exception as exc:  # noqa: BLE001 — the type is the assertion
            fails.append(
                f"a missing schema raised {type(exc).__name__}, not SemanticMediationSchemaError"
            )
        else:
            fails.append("a missing ratified schema did not fail closed")

    return fails


def main() -> int:
    print("EXEC-096 WS3 — sgsl/assembler.py e3 proof + judgment boundary + consumer efficacy\n")

    # Order matters for (c): the judgment-boundary invariant is asserted over
    # every result the earlier proofs recorded, so it runs last.
    results: list[tuple[str, list[str]]] = [
        ("(a)   success path validates against the RATIFIED schema", test_a_success_path_schema_green()),
        ("(a)   fail-closed negative fixture validates too (DEC-096-12)", test_a_failclosed_negative_fixture_schema_green()),
        ("(b1)  axis-invariant field parity vs. e3-contested oracle", test_b1_axis_invariant_field_parity()),
        ("(b2)  status/human_decision_requirement match CONTESTED only", test_b2_status_and_escalation_match_contested_only()),
        ("(d)   consumer efficacy — Steward e3 facts from one object", test_d_consumer_efficacy()),
        ("(e)i  get_evidence has zero call sites in assembler.py", test_e1_no_get_evidence_call_sites()),
        ("(e)ii derivation_record.capability_invoked = semantic_mediation", test_e2_derivation_record_is_semantic_mediation()),
        ("(f)i  sgsl/* performs no direct filesystem I/O (DEC-096-13)", test_f_sgsl_package_performs_no_filesystem_io()),
        ("(f)ii adapter resolves the RATIFIED contract, fails closed", test_f_adapter_resolves_ratified_contract()),
        ("(c)   judgment-tier fields None on EVERY assembler result", test_c_judgment_boundary_invariant()),
    ]

    any_fail = False
    for name, fails in results:
        if fails:
            any_fail = True
            print(f"  FAIL  {name}")
            for f in fails:
                print(f"          - {f}")
        else:
            print(f"  pass  {name}")

    n_pass = sum(1 for _, f in results if not f)
    print(f"\n  ({len(_RESULT_LEDGER)} assembler results recorded and checked for judgment-tier leakage)")
    print(f"{'GREEN' if not any_fail else 'RED'}: {n_pass}/{len(results)} assembler checks passed.")
    return 0 if not any_fail else 1


if __name__ == "__main__":
    raise SystemExit(main())
