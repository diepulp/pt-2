"""sgsl/assembler.py — WS1 (EXEC-096): the post-Lane-1 semantic mediation
assembler.

Governed by the POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE and
EXEC-096. This module introduces no new graph lookup and reimplements
NOTHING `sgsl.service.query_governance` / `sgsl.service.evaluate_seam`
already compute (directive §3: allowed verbs are expose/compose/normalize/
type/bound only). It composes the two existing, already-ratified public
operations into the fuller `SemanticMediationResult` envelope
(`sgsl/contract.py`, WS7 of EXEC-095) that already has a typed home for
every field this module populates.

DEC-096-1: new module, zero edits to `contract.py` / `service.py` /
`evidence.py` / `derivation.py`.

Public function: `semantic_mediation(subject, seam_id=None)`. NO third
parameter of any kind for historical/judgment input (DEC-096-2, revised
twice after devil's-advocate review — see that decision's own rationale in
EXEC-096 for why an oracle-file read and a caller-supplied echo parameter
were both rejected). `governance_axis` / `admissibility_decision` /
`required_sdlc_artifact` / `selected_route_reason` are unconditionally
`None` on every result this v0 assembler ever constructs — no parameter, no
lookup, no echo path exists for them anywhere in this module. This is
schema-legal: every one of those four properties on
`SEMANTIC-MEDIATION-SCHEMA-v0.yaml` is `required` (the KEY must be present)
but each is `anyOf [..., {"type": "null"}]`.

Field-mapping summary (DEC-096-6 through DEC-096-11; see each field's own
inline comment below in `semantic_mediation` for the exact citation):

  - `subject` / `human_decision_requirement` / `boundary_limitations` /
    `affected_organs` / `affected_edges` / `affected_meanings` /
    `implicated_invariants` / `governance_state` / `authority_state` /
    `evidence` / `derivation_provenance` / `status`
        -> verbatim from `query_governance(subject)`. `human_decision_
           requirement` in particular can ONLY come from here:
           `evaluate_seam`'s own `HumanDecisionRequirement` never sets a
           `reason` (its construction site in `sgsl/service.py` passes only
           `required=`/`triggers=`), while `query_governance`'s always
           carries `reason=steward_report.SENTINEL` ("requires_skill_
           judgment") off `build_ruling`'s own unconditional
           `ruling["human_decision_reason"] = SENTINEL` assignment — the
           value both checked-in oracle instances require. `EvaluateSeamResult`
           has no `boundary_limitations` field at all, so `query_governance`
           is its only legal source too. The envelope's own `status` is one
           of two independently-computed, already-typed `GovernedState`
           values (`query_governance` and `evaluate_seam` each run the same
           ratified `_promote_envelope_status` internally over the same
           underlying `authority_status` fact) — this module picks
           `query_governance`'s, the same call `subject` and
           `human_decision_requirement` already come from, rather than
           inventing a merge rule neither existing call expresses.
  - `seam_id` / `permitted_sdlc_routes` / `constraint_findings` / `findings`
        -> verbatim from `evaluate_seam(...)`.
  - `control_coverage`
        -> DEC-096-11: reconstructed by filtering `evaluate_seam(...).
           findings` for `source == "control_coverage"` and collecting each
           entry's `.detail`, in original order — provably byte-identical to
           the underlying `control_coverage[]` list because
           `_control_coverage_findings` (`sgsl/service.py:74-105`) sets
           `detail=entry` (the verbatim source dict) for every entry,
           unconditionally, in order. Neither constituent dataclass exposes
           `control_coverage` as its own field.
  - `derivation_record`
        -> DEC-096-9: a FRESH `DerivationRecord`, built via
           `build_derivation_record("semantic_mediation", graph_version=...)`,
           reusing whichever constituent call's own `derivation_record.
           graph_version` is already in hand — never passed through from
           either constituent call's own record (which would carry the
           wrong `capability_invoked`).
  - `governance_axis` / `admissibility_decision` / `required_sdlc_artifact`
    / `selected_route_reason` / `next_capability`
        -> always `None` (DEC-096-2).

`sgsl.evidence.get_evidence` has ZERO call sites in this module (DEC-096-8,
directive round-4 finding P0-2) — `evidence` is `query_governance`'s own
`traversal_evidence` list, unchanged, never re-shaped or supplemented.

WS2 additions (directive §5 item 9, §7, §13; DEC-096-3, DEC-096-7):

  - Every `SemanticMediationResult` this module ever constructs is validated
    against the RATIFIED `SEMANTIC-MEDIATION-SCHEMA-v0.yaml`
    (`_validate_against_ratified_schema`, DEC-095-2's canonical
    serialization convention, round-tripped through YAML) before it is
    returned — on every return site, not only the success path (DEC-096-7).
    The schema itself is acquired through the
    `load_semantic_mediation_schema` infrastructure adapter (DEC-096-13),
    never opened by this module: this module owns the REQUIREMENT to
    validate, not the knowledge of where the contract lives on disk.
    A failure here is an EXEC-096 build-time composition defect (v0 is
    cardinality-1; the shape is fully known at build time), raised as
    `AssemblerSchemaError` rather than swallowed.
  - Fail-closed posture (directive §7, DEC-096-3): if EITHER constituent
    call (`query_governance` / `evaluate_seam`) itself resolved to
    `internal_failure` — `sgsl.contract.GovernedState`'s own taxonomy member
    for "a structural graph defect on the curated e3 request/seam: missing
    edge, missing `governance_binding`, empty `governed_by`, or empty
    permitted-route set" — this module returns a minimal `internal_failure`
    envelope (status/subject/seam_id only, mirroring the existing
    `invalid_request` early-return shape below) rather than composing the
    fuller envelope from a partially-broken constituent result. In
    particular, it never calls `build_derivation_record` on this path: doing
    so would mint a *fresh* `derivation_record` (including a brand-new
    `load_graph()`-sourced `graph_version`) that the actual failing
    constituent call never had in hand — exactly the "fabricating the
    missing fact" directive §7 forbids. `internal_failure` is the
    already-existing `GovernedState` member reused verbatim; no eighth state
    is invented.

Import posture: same flat sibling-import convention every other module in
this directory already uses (`sgsl/service.py`'s own docstring: "`tools/
organism-graph/` has no `__init__.py` ... every existing module ... imports
its siblings as flat top-level names"). It imports
`load_semantic_mediation_schema` for artifact acquisition — structurally the
same move `sgsl/service.py` already makes with `from load_graph import
load_graph`, which `test_sgsl_parity.py`'s own AC-8 import allowlist
ratifies. This module performs NO filesystem I/O of its own (DEC-096-13);
`test_sgsl_assembler.py` asserts that mechanically. It additionally imports
`steward_report` directly, for exactly one mechanical fact:
`steward_report.CURATED_REQUESTS`, the plain curated v0 request->mapping
table (subject -> {edge_id, ...}), read-only, never mutated. This is NOT the
same class of reach-around DEC-096-2/DEC-096-11 rejected (a computed-fact
extraction — the SENTINEL echo, or a re-derivation of `control_coverage` —
for which an already-ratified `sgsl.service`/`sgsl.contract` route already
exists and makes the internal reach unnecessary): no `sgsl.service` function
exposes "the curated edge_id for this subject" as a public fact, and
`sgsl/service.py` itself already reads this identical table directly, at
module scope, for the identical reason (deriving `_CURATED_SEAM_IDS`). The
directive's own WS1 wording ("evaluate_seam(seam_id or the curated
mapping's own edge_id)") requires this exact resolution.
"""

from __future__ import annotations

import dataclasses

import yaml

import steward_report
from load_semantic_mediation_schema import (
    SEMANTIC_MEDIATION_SCHEMA_NAME,
    semantic_mediation_validator,
)

from sgsl.contract import SemanticMediationResult
from sgsl.derivation import build_derivation_record
from sgsl.service import evaluate_seam, query_governance


class AssemblerSchemaError(RuntimeError):
    """WS2 (directive §5 item 9 / DEC-096-7) — `semantic_mediation`
    constructed a `SemanticMediationResult` that does not validate against
    the ratified `SEMANTIC-MEDIATION-SCHEMA-v0.yaml`. v0 is cardinality-1 and
    every shape this module can produce is fully known at build time, so
    this is always an EXEC-096 build-time composition defect — never a
    runtime caller-facing outcome — and is surfaced loudly rather than
    swallowed. Per DEC-096-7 / directive §13: if this fires on the
    `internal_failure` fail-closed path, that is itself a directive §13 stop
    condition (a lawful `internal_failure` result that cannot be made
    schema-conformant), not a reason to bypass validation on that one path.
    """


def _validate_against_ratified_schema(result: SemanticMediationResult) -> None:
    """DEC-095-2's canonical serialization convention — `yaml.safe_dump(
    dataclasses.asdict(result), sort_keys=False, default_flow_style=False,
    allow_unicode=True)`, reused verbatim from that decision rather than
    redefined — round-tripped back through `yaml.safe_load` before
    validating, never the raw `dataclasses.asdict()` dict directly: the
    ratified schema's enum/typing expectations were authored against the
    YAML-serialized shape the two checked-in example instances already use
    (directive §5 item 9).

    Runs over EVERY result `semantic_mediation` returns — the success path
    and the `internal_failure` fail-closed path (DEC-096-3) alike — DEC-096-7
    requires validation never be skipped on the failure branch.

    DEC-096-13: the ratified schema is ACQUIRED through the
    `load_semantic_mediation_schema` infrastructure adapter, never opened
    here. This module knows the contract's identity, never its location on
    disk — the same posture `sgsl/service.py` already holds toward the graph
    (`from load_graph import load_graph`, never a sidecar path of its own).
    The `yaml` round-trip below is pure in-memory serialization of an
    already-constructed dataclass, not filesystem I/O.
    """
    validator = semantic_mediation_validator()

    instance = yaml.safe_load(
        yaml.safe_dump(
            dataclasses.asdict(result),
            sort_keys=False,
            default_flow_style=False,
            allow_unicode=True,
        )
    )

    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    if errors:
        formatted = "; ".join(
            f"{'/'.join(str(p) for p in e.path) or '(root)'}: {e.message}"
            for e in errors
        )
        raise AssemblerSchemaError(
            f"semantic_mediation constructed a result (status={result.status!r}) "
            f"that fails validation against {SEMANTIC_MEDIATION_SCHEMA_NAME}: "
            f"{formatted}"
        )


def semantic_mediation(
    subject: str, seam_id: str | None = None
) -> SemanticMediationResult:
    """Compose `query_governance(subject)` and `evaluate_seam(...)` into one
    `SemanticMediationResult` envelope (FIB §6.9's illustrative shape,
    corrected). See this module's own docstring for the full field-mapping
    citation table.

    Round-5 addition, corrected in round 6 (self-re-audit): if `seam_id` is
    explicitly supplied and disagrees with `subject`'s own resolved curated
    mapping, this fails closed as `invalid_request` — never `internal_
    failure`, which per `sgsl.contract.GovernedState`'s own docstring is
    reserved for a structural graph defect on the CURATED subject/seam,
    never for two well-formed caller arguments disagreeing with each other.
    Checked BEFORE either primitive is invoked (a plain dict lookup, no
    graph load). Moot at v0 cardinality-1 (both resolve to the single
    curated `e3` mapping today) but implemented explicitly rather than left
    implicit.
    """
    mapping = (
        steward_report.CURATED_REQUESTS.get(subject)
        if isinstance(subject, str)
        else None
    )
    curated_edge_id = mapping["edge_id"] if mapping is not None else None

    if (
        seam_id is not None
        and curated_edge_id is not None
        and seam_id != curated_edge_id
    ):
        result = SemanticMediationResult(
            status="invalid_request", subject=subject, seam_id=seam_id
        )
        _validate_against_ratified_schema(result)
        return result

    resolved_seam_id = seam_id or curated_edge_id

    gov_result = query_governance(subject)
    seam_result = evaluate_seam(resolved_seam_id)

    # WS2 (directive §7, DEC-096-3) — fail-closed posture. `internal_failure`
    # on EITHER constituent call means a required provenance fact (capability
    # invoked, deterministic rule id, graph/ruleset version, evidence
    # bindings) is absent from that call's own live result — a structural
    # graph defect on the curated e3 request/seam, never a caller-input
    # problem (that is `invalid_request`, handled above). Compose nothing
    # further from a partially-broken constituent; return the minimal
    # `internal_failure` envelope instead, mirroring the `invalid_request`
    # shape above. This is checked on BOTH constituents (not just
    # `gov_result`, whose `.status` alone the final `return` below already
    # echoes) because either one alone failing is sufficient to make the
    # composed envelope's other fields (`control_coverage`,
    # `derivation_record`, ...) unreliable.
    if gov_result.status == "internal_failure" or seam_result.status == "internal_failure":
        result = SemanticMediationResult(
            status="internal_failure", subject=subject, seam_id=resolved_seam_id
        )
        _validate_against_ratified_schema(result)  # DEC-096-7
        return result

    # DEC-096-11 — reconstruct `control_coverage` from `evaluate_seam`'s own
    # `findings`, never a new lookup into `steward_report` internals. See
    # this module's own docstring for the byte-identity proof.
    control_coverage = [
        finding.detail
        for finding in seam_result.findings
        if finding.source == "control_coverage"
    ]

    # DEC-096-9 — a fresh `DerivationRecord`, reusing whichever constituent
    # call's own `graph_version` is already in hand (no second
    # `load_graph()` call paid for on the ordinary success path).
    if gov_result.derivation_record is not None:
        graph_version = gov_result.derivation_record.graph_version
    elif seam_result.derivation_record is not None:
        graph_version = seam_result.derivation_record.graph_version
    else:
        graph_version = None

    derivation_record = build_derivation_record(
        "semantic_mediation", graph_version=graph_version
    )

    result = SemanticMediationResult(
        status=gov_result.status,
        governance_axis=None,
        subject=gov_result.subject,
        seam_id=seam_result.seam_id,
        affected_organs=gov_result.affected_organs,
        affected_edges=gov_result.affected_edges,
        affected_meanings=gov_result.affected_meanings,
        implicated_invariants=gov_result.implicated_invariants,
        governance_state=gov_result.governance_state,
        authority_state=gov_result.authority_state,
        control_coverage=control_coverage,
        findings=seam_result.findings,
        constraint_findings=seam_result.constraint_findings,
        evidence=gov_result.evidence,
        derivation_provenance=gov_result.derivation_provenance,
        derivation_record=derivation_record,
        boundary_limitations=gov_result.boundary_limitations,
        human_decision_requirement=gov_result.human_decision_requirement,
        permitted_sdlc_routes=seam_result.permitted_sdlc_routes,
        required_sdlc_artifact=None,
        selected_route_reason=None,
        admissibility_decision=None,
        next_capability=None,
    )
    _validate_against_ratified_schema(result)  # directive §5 item 9
    return result
