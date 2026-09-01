"""sgsl/contract.py — typed runtime result models for the SGSL access surface.

Governed by EXEC-095 (PRD-095) and FIB §6 (the "software-governance-semantic-
layer" authoritative FIB). This module holds ONLY typed dataclasses — no graph
loading, no query calls, no business logic. `sgsl/service.py` (and, in later
workstreams, `sgsl/evidence.py` / `sgsl/derivation.py`) populate these types
from the mechanical tooling's existing output; nothing here invents a new
fact, it only gives an existing fact a typed home (ADR-066: types, exposes).

WS1 defines `QueryGovernanceResult` and the nested blocks it needs to satisfy
FIB §6.2's required result separation. WS2 adds `EvaluateSeamResult` (and its
`ConstraintFinding` block) below. Later workstreams (WS3-WS7) append additional
dataclasses to this same file — they do not exist yet and are intentionally
out of scope here.

FIB §6.2 requires these nine concerns to stay STRUCTURALLY DISTINCT — a
machine-readable contract that collapses them into one prose field is
non-conformant:

    subject / focus
    governance state
    authority state
    findings
    evidence
    derivation provenance
    boundary / limitations
    human-decision requirement
    advisory next capability

Each concern below is its own typed field or its own nested dataclass block;
none is prose-collapsed into another.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

# DEC-095-5 (audit C2) — the five namespaces a `claim_id` may be drawn from
# (`finding_id` / `rule_id` / `control_id` / `invariant_id` / `edge_id`, PRD
# Appendix A item 2). The VALUE is always existing/verbatim; the NAMESPACE
# NAME is only existing for two of the five (`invariant_id`, `edge_id`) —
# `finding_id`/`rule_id`/`control_id` are WS3-introduced labels over three
# differently-named existing fields (`site`/`decision_id`/`posture` — see
# `sgsl/evidence.py`'s module docstring, corrected post-H9-ratification per
# DA Finding C, for the full per-namespace mapping). These five are NOT
# guaranteed collision-free against each other as bare strings, which is
# exactly why `claim_type` is a separate required typed field on
# `GetEvidenceResult` rather than a colon-namespaced prefix folded into
# `claim_id` itself.
ClaimType = Literal["finding", "rule", "control", "invariant", "edge"]

# WS6 (PRD-095 Appendix C, AC-9) — the seven-state governed-uncertainty
# taxonomy, as a genuine closed type rather than free-form strings. Every
# envelope-level `status` field on this contract (`QueryGovernanceResult`,
# `EvaluateSeamResult`) and the finding-level `status` field (`Finding`) are
# typed against this same alias. Styled as a `Literal` type alias, matching
# WS3's own `ClaimType` above (not a full `Enum` class) — this codebase's
# dataclasses already default `status`-shaped fields to a plain string
# literal (e.g. `"conformant"`), and a `Literal` alias keeps every existing
# assignment site working unchanged while still giving a closed set to check
# against, rather than an open `str`.
#
#   unsupported_scope     -- envelope. Caller asked a well-formed question
#                             outside the one curated `e3` mapping (PRD
#                             unhappy path A). Replaces a bare
#                             `StewardReportError` on an uncurated request.
#   internal_failure       -- envelope. The curated `e3` request/seam itself
#                             hit a structural graph defect -- missing edge,
#                             missing `governance_binding`, empty
#                             `governed_by`, or empty permitted-route set
#                             (PRD unhappy path B). Fail-closed semantics are
#                             UNCHANGED from the old CLI's non-zero exit;
#                             this only gives that behavior a proper type
#                             instead of conflating it with
#                             `unsupported_scope` or letting it raise
#                             uncaught.
#   contested              -- envelope + finding. Promotes the already-
#                             existing `authority_status: contested` enum
#                             member to the envelope's own `status` as well
#                             as its existing home on `authority_site_facts`.
#   insufficient_evidence  -- finding-level BY DEFAULT (WS5); promoted to
#                             envelope level ONLY when the insufficiency
#                             blocks the requested operation from reaching
#                             its governing conclusion, never merely because
#                             one of several findings has empty evidence
#                             (AC-4/AC-9).
#   conformant             -- envelope. `validate_governance.py` finds zero
#                             errors AND no escalation trigger fires.
#   non_conformant         -- envelope. `validate_governance.py` returns one
#                             or more errors.
#   invalid_request        -- envelope. Malformed caller input (non-string
#                             or empty `subject`/`seam_id`) that never
#                             reaches graph evaluation at all.
GovernedState = Literal[
    "unsupported_scope",
    "internal_failure",
    "contested",
    "insufficient_evidence",
    "conformant",
    "non_conformant",
    "invalid_request",
]


@dataclass
class GovernanceState:
    """Obligation / temporal / recovery facts for the governed edge, plus the
    mechanical governing-decisions lookup. Read verbatim off the wrapped
    ruling — nothing here is derived or adjudicated (ADR-066: exposes)."""

    obligation_status: str | None = None
    temporal_posture: str | None = None
    failure_visibility: str | None = None
    recovery_owner: str | None = None
    governing_decisions: list[dict[str, Any]] = field(default_factory=list)


@dataclass
class AuthorityState:
    """The ADR-065 observed-vs-ratified authority firewall, kept as its own
    block per FIB §6.2 (never merged into `GovernanceState`).

    `observation_status` and `authority_status` are independent facts (ADR-065)
    — a ratified OBSERVATION of a CONTESTED authority is a normal state, not a
    contradiction. `authoritative_site` is echoed verbatim from the ruling and
    is never invented or ranked here."""

    observation_status: str | None = None
    authority_status: str | None = None
    authoritative_site: str | None = None
    authority_site_facts: dict[str, Any] = field(default_factory=dict)


@dataclass
class DerivationProvenance:
    """Which deterministic capability/rule produced this result, and against
    which versioned artifacts (FIB §6.4). WS4 adds the standalone
    `DerivationRecord` type below (`sgsl/derivation.py` constructs it) for the
    `_annotate_direct_read_provenance` / `_read_governance_binding` facts
    (DEC-094-4, "D1 = Option A" direct read); WS1 only needed enough on this
    block to identify the call and the versions involved."""

    capability: str | None = None
    request_mapping: str | None = None
    graph_version: str | None = None
    ruling_schema_version: str | None = None


@dataclass
class DerivationRecord:
    """WS4 — a typed carrier for an already-true, already-documented fact
    about HOW an sgsl capability's result was derived (FIB §6.4), not a new
    fact of its own (ADR-066: exposes, types — nothing here is composed from
    multiple existing sources).

    The fact predates this dataclass and lives in prose today:
    `steward_report.py`'s `_read_governance_binding` docstring names it
    directly — DEC-094-4, "the same posture the frozen D1 = Option A already
    established for the two regulation scalars: the governance binding is a
    read-only attribute read off a frozen edge, and adding a query wrapper
    would imply the catalog owns a traversal it does not." The sibling
    function `_annotate_direct_read_provenance` (DEC-BUILD-1, orchestrator
    ruling 2026-07-09) documents the same direct-read posture for the two
    Option-A regulation scalars (`temporal_posture` / `failure_visibility`).
    `sgsl/derivation.py` promotes this prose fact to the typed fields below;
    it does not decide a new rule.

    `capability_invoked` names which public sgsl operation produced the
    result (`"query_governance"` / `"evaluate_seam"` / `"get_evidence"`).

    `derivation_rule_id` is the deterministic rule/constraint identifier that
    governs how the result was derived — `"DEC-094-4"` in v0, the only such
    identifier this codebase currently documents.

    `rule_version` is the ratified contract version the backend emits
    against — `steward_report.RULING_SCHEMA_VERSION` ("0.1.0" as of the WS3
    re-freeze), i.e. the same value already carried on `DerivationProvenance
    .ruling_schema_version` / the ruling's own `ruling_schema_version` field.

    `graph_version` is the frozen sidecar's own version label
    (`G.graph["graph_version"]`, set by `load_graph.load_graph()` from the
    sidecar's `graph_version` key) — the same value already carried on
    `DerivationProvenance.graph_version`. No new versioning scheme is
    invented here; both fields echo versions that already exist elsewhere in
    this codebase.
    """

    capability_invoked: str = ""
    derivation_rule_id: str = ""
    rule_version: str | None = None
    graph_version: str | None = None


@dataclass
class BoundaryLimitations:
    """What this result does NOT cover / known gaps (FIB §6.2's "boundary /
    limitations" concern) — kept separate from `findings` and `evidence`."""

    known_fractures: list[str] = field(default_factory=list)
    observed_sibling_hazards: list[str] = field(default_factory=list)


@dataclass
class HumanDecisionRequirement:
    """The mechanical escalation signal (FR-4/ADR-064 item 3), never folded
    into `authority_state` or a boolean-only field — the fired triggers travel
    with the requirement so the escalation is auditable, not just asserted."""

    required: bool = False
    triggers: list[str] = field(default_factory=list)
    reason: str | None = None


@dataclass
class Finding:
    """WS5 — one uniformly-shaped finding, regardless of which underlying,
    non-uniform binding produced it: `observed_competing_sites[]`
    (`governance_binding.authority_site.observed_competing_sites`),
    `implementation_posture[]` (nested under each
    `governing_decisions[].implementation_posture`), or `control_coverage[]`
    (`bound_evidence`/`gap_source`). Per FIB §6.3 (W3C SHACL `sh:focusNode` /
    Neo4j GraphRAG `RetrieverResultItem` precedent), every individual finding
    must carry its own subject/source binding rather than relying on the
    envelope-level `subject` — `focus_ref` is that uniformly-named field.

    `source` names which of the three existing bindings produced this
    finding (`"control_coverage"` / `"implementation_posture"` /
    `"observed_competing_sites"`) — a provenance tag over an existing
    binding, never a new one (ADR-066: normalizes).

    `focus_ref` is populated from each source's OWN existing identifying
    field — never a new identity scheme:
      - control_coverage[]           -> entry["invariant_id"]
      - implementation_posture[]     -> entry["posture"] (the same field
                                         `build_governing_decisions` already
                                         keys its own where-path debug string
                                         on, e.g.
                                         `decision_binding.implementation_posture[<posture>]`)
      - observed_competing_sites[]   -> entry["site"]

    `bound_evidence` is the uniform evidence-list field across all three
    sources: `control_coverage[]` entries carry it verbatim (and it MAY
    legitimately be empty — `build_control_coverage`'s own docstring:  "an
    empty array is a FINDING"); `implementation_posture[]` and
    `observed_competing_sites[]` entries each carry a single required
    `{evidence_path, evidence_anchor}` pair (never empty, enforced by
    `steward_report._require`), wrapped here as a one-element list so the
    same emptiness check means the same thing for every finding regardless
    of source.

    CRITICAL (AC-4/AC-9): a finding whose `bound_evidence` is empty MUST
    carry `status="insufficient_evidence"` AT THE FINDING LEVEL. This is
    never silently dropped, defaulted away, or collapsed into a single
    envelope-wide status on `QueryGovernanceResult`/`EvaluateSeamResult` —
    each finding's `status` travels independently; the envelope's own
    (coarser-grained) status is WS6's separate concern.

    `status` is typed against WS6's closed `GovernedState` (PRD Appendix C,
    seven states); at the finding level, only `"conformant"` /
    `"non_conformant"` / `"insufficient_evidence"` are actually produced by
    the three `_assemble_findings` helpers in `sgsl/service.py` today — the
    other four members are envelope-only concerns (`unsupported_scope`,
    `internal_failure`, `invalid_request`) or additionally promoted to the
    envelope (`contested`); nothing here restricts a future finding source
    from using another member of the same closed set.

    `gap_source` is `control_coverage[]`'s own `{path, anchor}` citation for
    why a gap is asserted (null for the other two sources, which carry no
    such concept). `detail` carries the underlying entry's full content
    verbatim — nothing here re-shapes or drops any of it; `focus_ref` /
    `status` / `bound_evidence` / `gap_source` are a uniform header over
    content that already exists.
    """

    focus_ref: str | None = None
    status: GovernedState = "conformant"
    source: str = ""
    bound_evidence: list[dict[str, Any]] = field(default_factory=list)
    gap_source: dict[str, Any] | None = None
    detail: dict[str, Any] = field(default_factory=dict)


@dataclass
class QueryGovernanceResult:
    """Result of `sgsl.service.query_governance`.

    `status` is WS6's closed `GovernedState` (PRD Appendix C, seven states).
    `sgsl/service.py` never lets `StewardReportError` cross this boundary —
    a malformed `subject` is `invalid_request`; an out-of-`e3` subject is
    `unsupported_scope`; a structural graph defect on the curated subject is
    `internal_failure`; the mechanical success path resolves to `contested`
    (authority firewall promotion), envelope-level `insufficient_evidence`
    (only when every finding is itself insufficient), or `conformant`.
    Defaults to `"internal_failure"` (fail-closed) — every real construction
    site in `sgsl/service.py` passes `status=` explicitly.

    Every field below maps to one of FIB §6.2's nine required-separation
    concerns; none is prose-collapsed into another:
      - subject                    -> subject / focus
      - governance_state           -> governance state
      - authority_state            -> authority state
      - findings                   -> findings
      - evidence                   -> evidence
      - derivation_provenance      -> derivation provenance
      - boundary_limitations       -> boundary / limitations
      - human_decision_requirement -> human-decision requirement
      - next_capability            -> advisory next capability
    """

    status: GovernedState = "internal_failure"
    subject: str | None = None
    # Post-ratification remediation (efficacy-review gap, pre-WS_EFFICACY
    # close) — `steward_report.build_ruling`'s own `ruling` dict already
    # computes these four facts (verbatim, ADR-066: exposes) via existing
    # `queries.py` calls; they were simply never copied onto the typed
    # result. `affected_organs`/`affected_edges`/`affected_meanings` mirror
    # the oracle's own shapes exactly; `implicated_invariants` is the
    # constitutional-graph fracture-violates set (`inv-01`/`inv-09`-style
    # IDs) — a DIFFERENT namespace from `control_coverage`'s named
    # invariants (`inv-one-theo-authority`, etc.), so it is never a
    # substitute for this field.
    affected_organs: list[str] = field(default_factory=list)
    affected_edges: list[dict[str, Any]] = field(default_factory=list)
    affected_meanings: list[dict[str, Any]] = field(default_factory=list)
    implicated_invariants: list[str] = field(default_factory=list)
    governance_state: GovernanceState = field(default_factory=GovernanceState)
    authority_state: AuthorityState = field(default_factory=AuthorityState)
    # WS5: uniformly-shaped `Finding` objects (each with its own `focus_ref`
    # and finding-level `status`), assembled from the three existing
    # non-uniform bindings (`control_coverage[]`, `implementation_posture[]`,
    # `observed_competing_sites[]`) — see `Finding`'s own docstring.
    findings: list[Finding] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    derivation_provenance: DerivationProvenance = field(
        default_factory=DerivationProvenance
    )
    # Post-ratification remediation (DA Finding A): `sgsl/derivation.py`'s
    # `build_derivation_record` (WS4) carries all three facts FIB §6.4
    # requires (capability invoked, deterministic rule id, rule/graph
    # version); `derivation_provenance` above predates it and has no field
    # for the deterministic rule identifier. Reuses the exact `DerivationRecord`
    # type and field name `SemanticMediationResult` already carries — no new
    # vocabulary. `None` only for the non-success envelope statuses
    # (`invalid_request` / `unsupported_scope` / `internal_failure`), which
    # never reach the graph in the first place.
    derivation_record: DerivationRecord | None = None
    boundary_limitations: BoundaryLimitations = field(
        default_factory=BoundaryLimitations
    )
    human_decision_requirement: HumanDecisionRequirement = field(
        default_factory=HumanDecisionRequirement
    )
    # Advisory only (FIB §5.2/§6.8) — never a scheduled action.
    next_capability: str | None = None


@dataclass
class ConstraintFinding:
    """One channel-tagged result from a `validate_governance.py` constraint
    check, verbatim.

    `GovernanceReport` (the type these checks return) keeps three channels
    deliberately non-interchangeable — see that module's own docstring on why
    collapsing them into one pass/fail boolean is the "false-control
    recursion" it warns against. `channel` preserves which one a given message
    came from; `source` names the check function that produced it
    (`"ac4_route_contract"` / `"ac3_authority_pin"`). Nothing here re-evaluates,
    re-words, or ranks a finding (ADR-066: exposes)."""

    source: str = ""
    channel: str = ""  # "error" | "human_decision_trigger" | "review_obligation" | "note"
    message: str = ""


@dataclass
class EvaluateSeamResult:
    """Result of `sgsl.service.evaluate_seam`.

    LOAD-BEARING CONSTRAINT (ADR-066, AC-8, AC-1a): this dataclass has NO field
    capable of holding a selected route or a `selected_route_reason` — not
    even an optional/nullable one. `evaluate_seam` reports what the graph
    PERMITS (`permitted_sdlc_routes`, a SET) and what a human must resolve
    (`human_decision_requirement`); choosing one member of that set is a
    downstream/human act this operation cannot perform even by mistake,
    because the type it returns has nowhere to put the answer. Per AC-1a,
    `selected_route_reason` may exist ONLY on `QueryGovernanceResult` (WS1), as
    a field echoed from the wrapped historical/source ruling — it must never
    be added here, in any form, at any future workstream.

    `status` is WS6's closed `GovernedState` (PRD Appendix C, seven states),
    the same taxonomy `QueryGovernanceResult` uses. A malformed `seam_id` is
    `invalid_request`; an out-of-`e3` seam is `unsupported_scope`; a
    structural graph defect on the curated seam (missing edge, missing
    `governance_binding`, empty `governed_by`, empty permitted-route set) is
    `internal_failure` — now distinguished from `unsupported_scope` rather
    than conflated with it. The mechanical success path resolves to
    `contested`, envelope-level `insufficient_evidence` (only when every
    finding is itself insufficient), `non_conformant` (one or more
    `validate_governance.py` constraint errors), or `conformant`. Defaults to
    `"internal_failure"` (fail-closed) — every real construction site in
    `sgsl/service.py` passes `status=` explicitly.
    """

    status: GovernedState = "internal_failure"
    seam_id: str | None = None
    # The permitted-route SET (mechanical, `derive_permitted_sdlc_routes`) —
    # an enumeration of options, never a choice among them.
    permitted_sdlc_routes: list[str] = field(default_factory=list)
    human_decision_requirement: HumanDecisionRequirement = field(
        default_factory=HumanDecisionRequirement
    )
    # `validate_governance.py`'s wrapped constraint-check findings (AC-4 route
    # cardinality/membership, AC-3 authority pin), flattened across channels.
    constraint_findings: list[ConstraintFinding] = field(default_factory=list)
    # WS5: the same uniformly-shaped `Finding` objects `query_governance`
    # carries, assembled from the identical three graph-lookup helpers
    # `evaluate_seam` already calls (`build_control_coverage`,
    # `build_governing_decisions`, `build_authority_site_facts`) — no new
    # field capable of a route selection is introduced here (AC-1a/AC-8
    # remain intact; see `Finding`'s own docstring for the focus_ref mapping).
    findings: list[Finding] = field(default_factory=list)
    # Post-ratification remediation (DA Finding A) — see the identical field
    # on `QueryGovernanceResult` above for the full rationale; same type,
    # same field name, same `None`-only-on-non-success posture.
    derivation_record: DerivationRecord | None = None


@dataclass
class EvidenceItem:
    """One evidence artifact backing a claim, addressed by `(claim_type,
    claim_id)` — never by position (WS3, `sgsl/evidence.py`).

    Mirrors the `{path, anchor, ...}` shape already present throughout
    `steward_report.py`'s governance-tier blocks (`governed_by[]`,
    `control_coverage[].bound_evidence` / `.gap_source`,
    `decision_binding.implementation_posture[].evidence`,
    `authority_site.observed_competing_sites[].evidence` /
    `authority_site.provenance`) — nothing here invents a new evidence shape,
    it only gives the existing one a typed home (ADR-066: exposes,
    normalizes). Fields beyond `evidence_path`/`evidence_anchor` are included
    only because they are already naturally present on one or more of those
    existing blocks (`claim`, `source_type`, `ratification_record`,
    `cited_by`) — none is derived or inferred.

    `source_path` is a positional locator attached PURELY for debugging
    convenience (e.g. `"control_coverage[2].bound_evidence[0]"`). Per
    DEC-095-5 it is NEVER part of the lookup identity — only `(claim_type,
    claim_id)` is ever used to find a claim's evidence.
    """

    evidence_path: str | None = None
    evidence_anchor: str | None = None
    claim: str | None = None
    source_type: str | None = None
    ratification_record: str | None = None
    cited_by: dict[str, Any] | None = None
    source_path: str | None = None


GovernanceAxis = Literal["authority", "admission"]
# WS7 (FIB §9.1 exemplar-pair scope note) — "Both exemplars therefore query the
# same seam along different governance axes (authority vs. admission), not two
# different seams." `e3`'s AUTHORITY question (who owns meaning-accrual-basis)
# is independently contested from its ADMISSION question (was this diagnostic
# slice admitted, and under what containment) — ADR-065 already establishes
# `observation_status`/`authority_status` as independent axes; this alias
# TYPES the second, orthogonal axis the exemplar pair needs, rather than
# inventing a new seam or a new field of free-form prose (FIB §6's "typed
# field, not prose" ethos). Never used to select a DIFFERENT graph query —
# both axes are read off the SAME `e3` governance_binding.

AdmissibilityDecision = Literal[
    "admit", "admit_with_containment", "requires_decision", "defer"
]
# The same closed set `STEWARD-RULING-SCHEMA-v0.yaml`'s `admissibility.decision`
# property already enumerates. HISTORICAL/SOURCE ONLY (see
# `SemanticMediationResult.admissibility_decision` below) — no module in this
# `sgsl/` package computes an admissibility decision mechanically; `steward_
# report.build_ruling` always stubs it with `SENTINEL` (judgment tier). The
# only place a concrete member of this set exists on the record is an
# already-adjudicated historical ruling (e.g. e3's own
# `admit_with_containment`, ratified by the base arc) — echoed here, never
# authored.


@dataclass
class SemanticMediationResult:
    """WS7 — the fuller "semantic mediation" envelope (FIB §6.9's illustrative
    shape, corrected) that UNIFIES what `query_governance` (WS1) and
    `evaluate_seam` (WS2) separately expose over the same curated `e3` seam.
    This dataclass introduces no new graph lookup and no new judgment of its
    own (ADR-066: bounds, types) — every field is populated by composing
    values `sgsl/service.py`'s two existing operations (plus `sgsl/
    derivation.py`'s `build_derivation_record`) already produce, or by
    echoing an already-ratified historical fact verbatim (never inventing
    one).

    LOAD-BEARING STRUCTURAL CONSTRAINTS (audit P0-2 / FIB §6.9's own
    correction, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §4/§5):

      - `control_coverage` (this envelope's own top-level field, verbatim
        from the ruling's `control_coverage[]`) and `authority_site_facts`
        (nested, unchanged, inside `authority_state`) are NEVER merged into
        one combined `result` object — FIB §6.9's illustrative single
        `result:` block is explicitly corrected on this point, and the two
        blocks stay structurally separate here exactly as they already are
        on `STEWARD-RULING-SCHEMA-v0.yaml`.
      - The existing `permitted_sdlc_routes` / `required_sdlc_artifact` /
        `selected_route_reason` three-way split (already proven more
        rigorous than FIB §6.9's single `next_capability` field, per
        `SGSL-CAPABILITY-GAP-MAP.md` §2.7) is preserved here as
        HISTORICAL/SOURCE fields ONLY — per AC-1a, they may be populated
        when this envelope wraps `query_governance`'s own already-ratified
        historical ruling (e.g. the checked-in `steward-ruling-loyalty-
        accrual-governance-v0.yaml` oracle), but MUST be left `None`/empty
        when this envelope is instead built from `evaluate_seam`'s
        mechanical-only facts — `EvaluateSeamResult` (WS2) itself has no
        field capable of holding a route selection or reason AT ALL, and
        that constraint is untouched by this dataclass's existence.
      - `next_capability` is additive-only advisory output (FIB §5.2/§6.8) —
        it never schedules, invokes, or selects a concrete downstream agent,
        and it never replaces the three-way split above.

    `governance_axis` / `admissibility_decision` type the FIB §9.1 exemplar
    pair's own vocabulary ("different governance axes (authority vs.
    admission)", "admissible ... without unnecessary escalation") as closed
    sets rather than leaving a reader to infer which question this envelope
    answers from prose. `admissibility_decision` is HISTORICAL/SOURCE ONLY,
    the same posture as `selected_route_reason` — nothing in `sgsl/` computes
    an admissibility decision; the only concrete value that has ever existed
    for `e3` is the base arc's own already-ratified `admit_with_containment`.

    Every other field maps onto one of FIB §6.2's nine required-separation
    concerns, reusing the identical nested types `QueryGovernanceResult` /
    `EvaluateSeamResult` already use rather than redefining parallel ones:
      - subject / seam_id             -> subject / focus (both operations'
                                          own focus identifiers, since this
                                          envelope may wrap either or both)
      - affected_organs / affected_edges /
        affected_meanings /
        implicated_invariants          -> subject / focus (post-ratification
                                          addition — `query_governance`'s own
                                          `ruling` dict already carries these
                                          four facts; see the identical fields
                                          on `QueryGovernanceResult`)
      - governance_state               -> governance state
      - authority_state                -> authority state
      - control_coverage                -> its own separate block (see above)
      - findings / constraint_findings -> findings
      - evidence                        -> evidence
      - derivation_provenance /
        derivation_record               -> derivation provenance (FIB §6.4:
                                          `derivation_record`, built by WS4's
                                          `build_derivation_record`, is the
                                          field that actually carries all
                                          three facts §6.4 requires -
                                          capability invoked, deterministic
                                          rule id, rule/graph version; it was
                                          defined in WS4 but never wired to
                                          any result envelope until here)
      - boundary_limitations            -> boundary / limitations
      - human_decision_requirement      -> human-decision requirement
      - next_capability                 -> advisory next capability
    """

    status: GovernedState = "internal_failure"
    governance_axis: GovernanceAxis | None = None
    subject: str | None = None
    seam_id: str | None = None
    # Post-ratification remediation — see the identical fields on
    # `QueryGovernanceResult` above for the full rationale. HISTORICAL/
    # SOURCE-adjacent in practice (only `query_governance` computes these;
    # `evaluate_seam` is seam-scoped and never claims them), same posture as
    # `required_sdlc_artifact`/`selected_route_reason`/`admissibility_decision`.
    affected_organs: list[str] = field(default_factory=list)
    affected_edges: list[dict[str, Any]] = field(default_factory=list)
    affected_meanings: list[dict[str, Any]] = field(default_factory=list)
    implicated_invariants: list[str] = field(default_factory=list)
    governance_state: GovernanceState = field(default_factory=GovernanceState)
    authority_state: AuthorityState = field(default_factory=AuthorityState)
    # Separate top-level block (never merged with `authority_state`'s own
    # nested `authority_site_facts`) — see class docstring.
    control_coverage: list[dict[str, Any]] = field(default_factory=list)
    findings: list[Finding] = field(default_factory=list)
    # `evaluate_seam`'s wrapped `validate_governance.py` constraint findings
    # (AC-3/AC-4), channel-tagged, verbatim (ConstraintFinding, WS2).
    constraint_findings: list[ConstraintFinding] = field(default_factory=list)
    evidence: list[dict[str, Any]] = field(default_factory=list)
    derivation_provenance: DerivationProvenance = field(
        default_factory=DerivationProvenance
    )
    derivation_record: DerivationRecord | None = None
    boundary_limitations: BoundaryLimitations = field(
        default_factory=BoundaryLimitations
    )
    human_decision_requirement: HumanDecisionRequirement = field(
        default_factory=HumanDecisionRequirement
    )
    # HISTORICAL/SOURCE ONLY (AC-1a) — see class docstring.
    permitted_sdlc_routes: list[str] = field(default_factory=list)
    required_sdlc_artifact: str | None = None
    selected_route_reason: str | None = None
    # HISTORICAL/SOURCE ONLY — see `AdmissibilityDecision` above.
    admissibility_decision: AdmissibilityDecision | None = None
    # Advisory only (FIB §5.2/§6.8) — never a scheduled action.
    next_capability: str | None = None


@dataclass
class GetEvidenceResult:
    """Result of `sgsl.evidence.get_evidence(claim_type, claim_id, seam_id=None)`.

    Per DEC-095-5, `claim_type` is a SEPARATE required, typed field
    (`ClaimType`) — never folded into a single namespaced `claim_id` string
    (e.g. never `"invariant:inv-one-theo-authority"`). `claim_id` alone is
    drawn from one of the five namespaces the `ClaimType` literal names (see
    `ClaimType`'s own comment above for which namespace names are
    pre-existing field names versus WS3-introduced labels), but those
    namespaces are not guaranteed collision-free against each other as bare
    strings, which is exactly what the separate field disambiguates.

    `status` reuses the same WS1/WS2 placeholder convention ("ok" |
    "unsupported_scope") for the not-found case rather than inventing a
    divergent convention ahead of WS6's formal seven-state governed-
    uncertainty taxonomy (PRD Appendix C).

    `evidence` is a list (not a single `EvidenceItem`) because one claim can
    legitimately carry more than one evidence artifact — e.g. an invariant's
    `bound_evidence` entries plus its `gap_source` citation.
    """

    status: str = "ok"
    claim_type: ClaimType | None = None
    claim_id: str | None = None
    seam_id: str | None = None
    evidence: list[EvidenceItem] = field(default_factory=list)
