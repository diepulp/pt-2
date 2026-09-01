"""sgsl/service.py — public query surface over the organism-graph mechanical tier.

WS1 exposes `query_governance(subject, scope=None)`. WS2 adds
`evaluate_seam(seam_id, evidence_refs=None)` to this same module. Later
workstreams (WS3+) add further operations here.

Import posture (EXEC-095 DEC-095-1 / audit P0-1 fix): `tools/organism-graph/`
has no `__init__.py` anywhere and every existing module in that directory
(`steward_report.py`, `queries.py`, `load_graph.py`, `validate_governance.py`,
...) imports its siblings as flat top-level names, relying on that directory
itself being on `sys.path`. This module does the identical thing for those
FOUR existing modules — never `tools.organism_graph....` dotted-package
syntax, which does not resolve (the directory's hyphen is not a legal Python
identifier character). `sgsl` itself IS a real subpackage (it has
`sgsl/__init__.py`), so `contract.py` is imported relative to that package,
not as a flat sibling.

This module never reimplements graph logic:
  - `query_governance` calls `steward_report.build_ruling` DIRECTLY with the
    one curated request string and reshapes its return value into the typed
    `QueryGovernanceResult` (ADR-066: exposes, composes; AC-10: nothing is
    extracted or relocated out of `steward_report.py`).
  - `evaluate_seam` calls `steward_report`'s governance-tier lookup helpers
    (`_read_governance_binding`, `build_governing_decisions`,
    `build_control_coverage`, `build_authority_site_facts`) plus its two
    derivation functions (`derive_permitted_sdlc_routes`,
    `derive_human_decision_triggers`, both at steward_report.py:450-547)
    DIRECTLY, and wraps `validate_governance.py`'s constraint checks
    (`check_ac4_route_contract`, `check_ac3_authority_pin`) over those same
    facts — never re-deriving a route, a trigger, or a constraint verdict
    itself (ADR-066: exposes, types, bounds).
"""

from __future__ import annotations

from typing import Any

# Flat top-level sibling imports (see module docstring / DEC-095-1). `queries`
# is imported here for parity with the rest of this directory's convention;
# WS1 calls it only indirectly through `steward_report.build_ruling`, and WS2
# does not call it directly either — `derive_permitted_sdlc_routes` /
# `derive_human_decision_triggers` and the governance-tier lookup helpers
# `evaluate_seam` wraps all live in `steward_report.py`, not `queries.py`.
import queries  # noqa: F401  (reserved; build_ruling already wraps queries.py for WS1)
import steward_report
import validate_governance
from load_graph import load_graph

from sgsl.contract import (
    AuthorityState,
    BoundaryLimitations,
    ConstraintFinding,
    DerivationProvenance,
    EvaluateSeamResult,
    Finding,
    GovernanceState,
    GovernedState,
    HumanDecisionRequirement,
    QueryGovernanceResult,
)
from sgsl.derivation import build_derivation_record

# WS6 — the curated seam-id set `evaluate_seam` accepts, derived from the same
# single source of truth `query_governance` already uses
# (`steward_report.CURATED_REQUESTS`) rather than a second, hand-maintained
# `"e3"` literal. v0 is cardinality-1 (one curated mapping -> one edge_id), so
# this is a one-element set today, but it is never re-derived by guessing at
# the graph itself (ADR-066: normalizes an existing fact, invents nothing).
_CURATED_SEAM_IDS: frozenset[str] = frozenset(
    mapping["edge_id"] for mapping in steward_report.CURATED_REQUESTS.values()
)


def _control_coverage_findings(control_coverage: list[dict[str, Any]]) -> list[Finding]:
    """WS5 — `control_coverage[]` entries -> `Finding`, keyed by their own
    `invariant_id` (the same field `build_control_coverage` already uses to
    key its own where-path debug string). `bound_evidence` MAY legitimately
    be empty (`build_control_coverage`'s own docstring: "an empty array is a
    FINDING"); per AC-4/AC-9 that empty case retains
    `status="insufficient_evidence"` at the finding level, never silently
    dropped or averaged into an envelope-wide status.
    """
    findings: list[Finding] = []
    for entry in control_coverage:
        bound_evidence = list(entry.get("bound_evidence") or [])
        if not bound_evidence:
            status = "insufficient_evidence"
        elif entry.get("control_gaps"):
            # Reuses the same mechanical "gap exists" signal
            # `derive_permitted_sdlc_routes`/`derive_human_decision_triggers`
            # already read off `control_gaps` — no new judgment introduced.
            status = "non_conformant"
        else:
            status = "conformant"
        findings.append(
            Finding(
                focus_ref=entry.get("invariant_id"),
                status=status,
                source="control_coverage",
                bound_evidence=bound_evidence,
                gap_source=entry.get("gap_source"),
                detail=entry,
            )
        )
    return findings


def _implementation_posture_findings(
    governing_decisions: list[dict[str, Any]]
) -> list[Finding]:
    """WS5 — `implementation_posture[]` entries (nested under each
    `governing_decisions[]`) -> `Finding`, keyed by their own `posture`
    value — the same field `build_governing_decisions` already uses to key
    its own where-path debug string
    (`decision_binding.implementation_posture[<posture>]`). Evidence here is
    a required `{evidence_path, evidence_anchor}` pair (never empty, per
    `steward_report._require`), so `bound_evidence` never triggers
    `insufficient_evidence` for this source — `status` instead reuses the
    same `posture == "bypassed"` signal `derive_human_decision_triggers`
    already reads, never a new judgment.
    """
    findings: list[Finding] = []
    for decision in governing_decisions:
        for posture in decision.get("implementation_posture") or []:
            bound_evidence = [
                {
                    "path": posture.get("evidence_path"),
                    "anchor": posture.get("evidence_anchor"),
                }
            ]
            status = "non_conformant" if posture.get("posture") == "bypassed" else "conformant"
            findings.append(
                Finding(
                    focus_ref=posture.get("posture"),
                    status=status,
                    source="implementation_posture",
                    bound_evidence=bound_evidence,
                    detail=posture,
                )
            )
    return findings


def _observed_competing_site_findings(
    authority_site_facts: dict[str, Any]
) -> list[Finding]:
    """WS5 — `observed_competing_sites[]` entries -> `Finding`, keyed by
    their own `site` identifier. Evidence here is a required
    `{evidence_path, evidence_anchor}` pair (never empty). No conformance
    judgment is made over which site is "correct" — the ADR-065 authority
    firewall forbids ranking competing sites — so status is `"conformant"`
    whenever its required evidence is present, same as `implementation_
    posture`'s non-bypassed case.
    """
    findings: list[Finding] = []
    for site in authority_site_facts.get("observed_competing_sites") or []:
        bound_evidence = [
            {"path": site.get("evidence_path"), "anchor": site.get("evidence_anchor")}
        ]
        findings.append(
            Finding(
                focus_ref=site.get("site"),
                status="conformant",
                source="observed_competing_sites",
                bound_evidence=bound_evidence,
                detail=site,
            )
        )
    return findings


def _assemble_findings(
    *,
    governing_decisions: list[dict[str, Any]],
    control_coverage: list[dict[str, Any]],
    authority_site_facts: dict[str, Any],
) -> list[Finding]:
    """WS5 — uniform `Finding` assembly shared by `query_governance` and
    `evaluate_seam`: both already compute these same three graph-lookup
    results (`build_governing_decisions`, `build_control_coverage`,
    `build_authority_site_facts`, directly or via the wrapped `ruling`
    dict); this only normalizes their non-uniform per-entry identity keys
    into one `focus_ref` field per `Finding` (ADR-066: normalizes) — no new
    binding/lookup mechanism.
    """
    return (
        _control_coverage_findings(control_coverage)
        + _implementation_posture_findings(governing_decisions)
        + _observed_competing_site_findings(authority_site_facts)
    )


def _unsupported_scope_result(subject: str | None) -> QueryGovernanceResult:
    """An out-of-`e3` subject (PRD unhappy path A) — WS1's original trigger
    condition, unchanged by WS6: `subject` is well-formed but is not the one
    curated request string in `steward_report.CURATED_REQUESTS`. Guarantees
    `query_governance` never lets `StewardReportError` propagate for an
    out-of-scope request (AC-5).
    """
    return QueryGovernanceResult(status="unsupported_scope", subject=subject)


def _internal_failure_result(subject: str | None) -> QueryGovernanceResult:
    """WS6 — a structural graph defect on the CURATED subject (PRD unhappy
    path B / PRD Appendix C `internal_failure` row): missing edge, missing
    `governance_binding`, empty `governed_by`, or empty permitted-route set,
    all surfaced as `steward_report.StewardReportError` by `build_ruling`
    itself. Distinguished from `unsupported_scope` by WHEN it is raised —
    only after `subject` has already been confirmed curated — never by
    re-inspecting the exception's message/type (none of these raise sites
    carry a distinguishing exception subclass; the call-site position is the
    only reliable signal). Fail-closed semantics are UNCHANGED from the old
    CLI's non-zero exit; this only gives that behavior a proper type.
    """
    return QueryGovernanceResult(status="internal_failure", subject=subject)


def _promote_envelope_status(
    *,
    authority_status: str | None,
    findings: list[Finding],
    human_decision_required: bool,
    has_constraint_errors: bool | None = None,
) -> GovernedState:
    """WS6 — combine facts `query_governance`/`evaluate_seam` already compute
    into ONE closed-taxonomy envelope `status` (PRD Appendix C). Every branch
    below types an existing mechanical fact; none introduces a new judgment
    (ADR-066's own clarification, cited by WS6's EXEC-SPEC section).

    Checked in this order:

      1. `contested` — `authority_status == "contested"` is ALREADY an
         existing enum member on the wrapped ruling/`authority_site_facts`;
         this only promotes it to the envelope's own `status` as well
         (Appendix C row 3: "promoted to top-level `status` as well as
         retained on `authority_site_facts`").
      2. envelope-level `insufficient_evidence` — ONLY when `findings` is
         non-empty AND every single finding already carries
         `status="insufficient_evidence"`. This is the AC-9 guard: a single
         finding's empty evidence must never auto-collapse the envelope: it
         only fires when there is no OTHER, non-insufficient conclusion to
         report at all.
      3. `non_conformant` — `has_constraint_errors` is `True`, i.e. one or
         more `validate_governance.py` errors (Appendix C row 6).
         `has_constraint_errors` is `None` for `query_governance`, which
         never runs `validate_governance.py` checks and so can never
         mechanically produce this state.
      4. `conformant` — zero constraint errors AND no escalation trigger
         fired (Appendix C row 5's own two-part definition, verbatim).
      5. Fallback — an escalation trigger fired
         (`human_decision_required=True`) without `authority_status ==
         "contested"` and without a mechanical constraint error. No
         Appendix C row names this exact combination, and no current e3
         graph data reaches it (the only real trigger source,
         `authority_status`, is always `"contested"` whenever any trigger
         fires — see the module's WS6 sanity-check notes). `non_conformant`
         is the closer of the two remaining states (an outstanding
         escalation is not "fully conformant"); this is a documented,
         conservative tie-break, not an eighth invented state.
    """
    if authority_status == "contested":
        return "contested"
    if findings and all(f.status == "insufficient_evidence" for f in findings):
        return "insufficient_evidence"
    if has_constraint_errors:
        return "non_conformant"
    if not human_decision_required:
        return "conformant"
    return "non_conformant"


def query_governance(subject: str, scope: str | None = None) -> QueryGovernanceResult:
    """Answer a governance question over the frozen organism graph.

    v0 is cardinality-1: the only supported `subject` is the curated request
    string `"stabilize loyalty accrual"` (`steward_report.CURATED_REQUESTS`),
    which resolves to the `e3` edge. No general subject resolver exists (PRD
    Appendix B note, FIB §9.1 scope note); `scope` is accepted for forward
    compatibility with later workstreams but is not consulted in v0.

    The graph is loaded fresh via `load_graph.load_graph()` — never through a
    caller-supplied `MultiDiGraph` (AC-6/P5: this module's public signatures
    never expose a networkx type).
    """
    del scope  # v0: cardinality-1 subject resolution only; unused for now.

    # WS6 — `invalid_request`: malformed caller input, checked BEFORE the
    # curated-request lookup and before any graph load, so it never reaches
    # graph evaluation at all (PRD Appendix C row 7).
    if not isinstance(subject, str) or not subject.strip():
        return QueryGovernanceResult(status="invalid_request", subject=subject)

    # WS6 — `unsupported_scope`: subject is well-formed but is not the one
    # curated request string. Checked BEFORE `build_ruling` is ever called,
    # so a `StewardReportError` raised INSIDE `build_ruling` for a CURATED
    # subject can only mean a structural graph defect (`internal_failure`),
    # never a scope mismatch — this is what makes the two exception-handling
    # branches below mutually exclusive by construction, not by inspecting
    # the exception itself.
    if subject not in steward_report.CURATED_REQUESTS:
        return _unsupported_scope_result(subject)

    try:
        graph = load_graph()
        ruling: dict[str, Any] = steward_report.build_ruling(graph, subject)
    except steward_report.StewardReportError:
        # WS6 — `internal_failure`: missing edge / missing governance_binding
        # / empty governed_by / empty permitted-route set on the CURATED
        # subject (PRD unhappy path B). Fail-closed semantics UNCHANGED from
        # the old CLI's non-zero exit; only the type is new.
        return _internal_failure_result(subject)

    authority_site_facts: dict[str, Any] = dict(ruling.get("authority_site_facts") or {})
    authority_status = ruling.get("authority_status")
    # WS5: uniformly-shaped `Finding` objects assembled from the three
    # existing non-uniform bindings the wrapped ruling already carries.
    findings = _assemble_findings(
        governing_decisions=list(ruling.get("governing_decisions") or []),
        control_coverage=list(ruling.get("control_coverage") or []),
        authority_site_facts=authority_site_facts,
    )
    # WS6 — the mechanical success-path envelope status (`contested` /
    # envelope-level `insufficient_evidence` / `conformant`). No
    # `validate_governance.py` check runs in this operation
    # (`has_constraint_errors=None`), so `non_conformant` is never reachable
    # from this call site.
    status = _promote_envelope_status(
        authority_status=authority_status,
        findings=findings,
        human_decision_required=bool(ruling.get("human_decision_required")),
        has_constraint_errors=None,
    )

    return QueryGovernanceResult(
        status=status,
        subject=subject,
        # Post-ratification remediation (efficacy-review gap) — `ruling`
        # already carries these four facts verbatim via `build_ruling`;
        # this is a pure expose, no new computation.
        affected_organs=list(ruling.get("affected_organs") or []),
        affected_edges=list(ruling.get("affected_edges") or []),
        affected_meanings=list(ruling.get("affected_meanings") or []),
        implicated_invariants=list(ruling.get("implicated_invariants") or []),
        governance_state=GovernanceState(
            obligation_status=ruling.get("obligation_status"),
            temporal_posture=ruling.get("temporal_posture"),
            failure_visibility=ruling.get("failure_visibility"),
            recovery_owner=ruling.get("recovery_owner"),
            governing_decisions=list(ruling.get("governing_decisions") or []),
        ),
        authority_state=AuthorityState(
            observation_status=authority_site_facts.get("observation_status"),
            authority_status=authority_status,
            authoritative_site=authority_site_facts.get("authoritative_site"),
            authority_site_facts=authority_site_facts,
        ),
        findings=findings,
        evidence=list(ruling.get("traversal_evidence") or []),
        derivation_provenance=DerivationProvenance(
            capability="query_governance",
            request_mapping=ruling.get("request_mapping"),
            graph_version=ruling.get("graph_version"),
            ruling_schema_version=ruling.get("ruling_schema_version"),
        ),
        # Post-ratification remediation (DA Finding A) — reuses
        # `ruling["graph_version"]`, already in hand, so this never pays for
        # a second `load_graph()` call (see `build_derivation_record`'s own
        # docstring on this exact reuse path).
        derivation_record=build_derivation_record(
            "query_governance", graph_version=ruling.get("graph_version")
        ),
        boundary_limitations=BoundaryLimitations(
            known_fractures=list(ruling.get("known_fractures") or []),
            observed_sibling_hazards=list(ruling.get("observed_sibling_hazards") or []),
        ),
        human_decision_requirement=HumanDecisionRequirement(
            required=bool(ruling.get("human_decision_required")),
            triggers=list(ruling.get("human_decision_trigger") or []),
            reason=ruling.get("human_decision_reason"),
        ),
        # Advisory only (FIB §5.2/§6.8); v0 has no next-capability signal yet.
        next_capability=None,
    )


def _run_constraint_checks(
    permitted_sdlc_routes: list[str], authority_site_facts: dict[str, Any]
) -> list[ConstraintFinding]:
    """Wrap `validate_governance.py`'s AC-4 (route cardinality/membership) and
    AC-3 (authority pin) constraint checks over `evaluate_seam`'s own
    mechanical facts — never `validate_ruling_governance`'s full ruling-side
    check, which additionally demands digest/oracle-pinning fields
    (`graph_artifact_sha`, `oracle_rca_revision`, ...) that only a fully
    assembled ruling (`steward_report.build_ruling`, WS1) carries and that
    `evaluate_seam` neither produces nor needs.

    `required_sdlc_artifact` / `next_artifact` are passed as
    `validate_governance.SENTINEL` — the same "not yet decided" marker
    `steward_report.build_ruling` stubs the judgment tier with — because
    `evaluate_seam` makes no selection (AC-8); passing them as absent/`None`
    would read to `check_ac4_route_contract` as an invalid selection rather
    than "none made" and raise spurious findings.
    """
    route_report = validate_governance.check_ac4_route_contract(
        {
            "permitted_sdlc_routes": permitted_sdlc_routes,
            "required_sdlc_artifact": validate_governance.SENTINEL,
            "next_artifact": validate_governance.SENTINEL,
        }
    )
    # `_facts_to_site` is validate_governance.py's own single adapter from the
    # flat `authority_site_facts` shape to the `site` shape AC-3 reads (its
    # docstring: "ONE implementation of AC-3 serves both" the graph and ruling
    # sides) — reused here rather than re-deriving the same three-field
    # mapping a third time (C5: one rule, one owner).
    authority_report = validate_governance.check_ac3_authority_pin(
        validate_governance._facts_to_site(authority_site_facts)
    )

    findings: list[ConstraintFinding] = []
    for source, rep in (
        ("ac4_route_contract", route_report),
        ("ac3_authority_pin", authority_report),
    ):
        for msg in rep.errors:
            findings.append(ConstraintFinding(source=source, channel="error", message=msg))
        for msg in rep.human_decision_triggers:
            findings.append(
                ConstraintFinding(source=source, channel="human_decision_trigger", message=msg)
            )
        for msg in rep.review_obligations:
            findings.append(
                ConstraintFinding(source=source, channel="review_obligation", message=msg)
            )
        for msg in rep.notes:
            findings.append(ConstraintFinding(source=source, channel="note", message=msg))
    return findings


def evaluate_seam(
    seam_id: str, evidence_refs: list[str] | None = None
) -> EvaluateSeamResult:
    """Check what governance PERMITS on one graph seam — never what is chosen.

    v0 is cardinality-1, same as `query_governance`: the only curated seam is
    `"e3"` (the sole edge currently carrying a `governance_binding` block).
    `evidence_refs` is accepted for forward compatibility with WS3's
    `get_evidence` (a caller may want to narrow findings to specific evidence
    claims later) but is not consulted in v0, mirroring `query_governance`'s
    own `scope` parameter.

    Returns the permitted-route SET (mechanical, `derive_permitted_sdlc_routes`),
    the escalation triggers (`derive_human_decision_triggers`), and the wrapped
    `validate_governance.py` constraint findings. Selecting one member of the
    permitted set is explicitly OUT of scope — `EvaluateSeamResult` has no
    field capable of expressing that choice (ADR-066, AC-1a, AC-8).

    The graph is loaded fresh via `load_graph.load_graph()` — never through a
    caller-supplied `MultiDiGraph` (AC-6/P5).
    """
    del evidence_refs  # v0: accepted for forward compatibility; not consulted here.

    # WS6 — `invalid_request`: malformed caller input, checked BEFORE the
    # curated-seam lookup and before any graph load (PRD Appendix C row 7).
    if not isinstance(seam_id, str) or not seam_id.strip():
        return EvaluateSeamResult(status="invalid_request", seam_id=seam_id)

    # WS6 — `unsupported_scope`: seam_id is well-formed but is not the one
    # curated seam (`_CURATED_SEAM_IDS`, derived from
    # `steward_report.CURATED_REQUESTS`). Checked BEFORE any of the
    # governance-binding lookups below run, so a `StewardReportError` raised
    # from this point on can only mean a structural graph defect on the
    # CURATED seam itself (`internal_failure`), never a scope mismatch — the
    # same construction `query_governance` uses to keep its own two
    # exception-handling branches mutually exclusive.
    if seam_id not in _CURATED_SEAM_IDS:
        return EvaluateSeamResult(status="unsupported_scope", seam_id=seam_id)

    try:
        graph = load_graph()
        binding = steward_report._read_governance_binding(graph, seam_id)
        governing_decisions = steward_report.build_governing_decisions(binding)
        control_coverage = steward_report.build_control_coverage(binding)
        authority_site_facts = steward_report.build_authority_site_facts(binding)
        permitted_sdlc_routes = steward_report.derive_permitted_sdlc_routes(
            governing_decisions, control_coverage, authority_site_facts
        )
        human_decision_triggers = steward_report.derive_human_decision_triggers(
            governing_decisions, authority_site_facts
        )
    except steward_report.StewardReportError:
        # WS6 — `internal_failure`: missing edge / missing governance_binding
        # / empty governed_by / empty permitted-route set on the CURATED
        # seam (PRD unhappy path B). Fail-closed semantics UNCHANGED from the
        # old CLI's non-zero exit; only the type is new.
        return EvaluateSeamResult(status="internal_failure", seam_id=seam_id)

    constraint_findings = _run_constraint_checks(permitted_sdlc_routes, authority_site_facts)
    # WS5: the same uniformly-shaped `Finding` objects `query_governance`
    # carries, assembled from the same three graph-lookup results this
    # function already computed above (`governing_decisions`,
    # `control_coverage`, `authority_site_facts`) — nothing new is looked up.
    findings = _assemble_findings(
        governing_decisions=governing_decisions,
        control_coverage=control_coverage,
        authority_site_facts=authority_site_facts,
    )
    human_decision_required = bool(human_decision_triggers)
    # WS6 — the mechanical success-path envelope status (`contested` /
    # envelope-level `insufficient_evidence` / `non_conformant` /
    # `conformant`). Unlike `query_governance`, this operation DOES run
    # `validate_governance.py` checks (`_run_constraint_checks` above), so
    # `has_constraint_errors` is a real signal here, not `None`.
    status = _promote_envelope_status(
        authority_status=authority_site_facts.get("authority_status"),
        findings=findings,
        human_decision_required=human_decision_required,
        has_constraint_errors=any(f.channel == "error" for f in constraint_findings),
    )

    return EvaluateSeamResult(
        status=status,
        seam_id=seam_id,
        permitted_sdlc_routes=list(permitted_sdlc_routes),
        human_decision_requirement=HumanDecisionRequirement(
            required=human_decision_required,
            triggers=list(human_decision_triggers),
            # No mechanical `reason` text is derived here, same as WS1 — that
            # narrative is the judgment-tier `human_decision_reason` sentinel
            # a Steward-worker skill fills in, never SGSL's to author.
        ),
        constraint_findings=constraint_findings,
        findings=findings,
        # Post-ratification remediation (DA Finding A) — reuses the `graph`
        # object already loaded above, so this never pays for a second
        # `load_graph()` call.
        derivation_record=build_derivation_record(
            "evaluate_seam", graph_version=graph.graph.get("graph_version")
        ),
    )
