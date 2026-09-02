---
# EXECUTION-SPEC — generated directly from the POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE
# (no PRD, no new ADR, no new FIB — the directive is itself this build's scope/decision authority,
# exactly as directive §1/§3/§12 already freeze scope, decision, and containment, and the user
# explicitly confirmed this routing in the pre-build conversation: "No new ADR. No new FIB.
# Probably no full PRD... The assembler directive could serve as a FIB.")
#
# Routing rationale: build-pipeline explicitly accepts "PRDs, EXEC-SPECs, FIB specs, or
# investigation docs" as an entry point. The assembler directive already carries everything a FIB
# would otherwise supply for this scope: purpose (§1), decision (§3), target shape (§4), required
# behavior (§5), containment (§12), failure conditions (§13), success criteria (§14), and the exact
# completion claim this build is permitted to make (§15). Generating a PRD on top of it would
# re-derive content the directive already froze, which is the opposite of "thin."
#
# Design-authority posture: identical to EXEC-095/EXEC-094 — no PT-2 domain-expert skill
# (backend-service-builder/rls-expert/api-builder/frontend-design-pt-2) governs pure in-process
# Python governance tooling with zero SRM-owned tables, zero routes, zero RLS, zero React surfaces.
# agentic-harness-authority is the correct Stage-1 design authority (teacher/router, not an
# implementation skill); Stage-3 execution goes to general-purpose task agents under build-pipeline,
# same as both prior arcs in this family.
#
# DEVIL'S-ADVOCATE REVISION, TWO ROUNDS (both applied before dispatch, pre-approval):
#
# ROUND 1 — a first draft had the assembler read a checked-in Steward oracle ruling file directly
# at runtime to backfill four judgment-tier fields (P0-1: made the NEW unified contract silently
# depend on the OLD terminal artifact it exists to supersede) and required WS3 to reproduce BOTH
# checked-in example instances from one live call with no input dimension that could ever select
# between them (P0-2: no "axis" concept exists anywhere in `sgsl/service.py`/`sgsl/evidence.py`;
# verified by direct field-by-field diff of both instances — every field but four is byte-identical
# between them, and none of those four is computed by any live primitive). Fixed in round 1 by
# replacing the file read with an optional caller-supplied `historical_ruling` echo parameter.
#
# ROUND 2 (re-audit) — the round-1 fix was itself rejected: an optional caller-supplied mapping that
# gets echoed straight into a nominally authoritative `SemanticMediationResult`, with no provenance
# check, is an unvetted judgment-injection surface — especially given Lane 2 is directed (directive
# §9) to consume this contract as its trusted semantic input. Fixed by removing the parameter
# entirely: DEC-096-2 (revised twice) now makes `governance_axis`/`admissibility_decision`/
# `required_sdlc_artifact`/`selected_route_reason` unconditionally `None` in v0, verified
# schema-legal against `SEMANTIC-MEDIATION-SCHEMA-v0.yaml`'s own `anyOf [..., null]` typing.
# DEC-096-6 (revised) records this as ONE uniform limitation over the live-derivable field subset,
# not a partial win for either checked-in instance. DEC-096-7 separately freezes C2 (a fail-closed
# result must itself validate against the ratified schema, not bypass validation).
#
# ROUND 3 (re-audit) — DEC-096-6, as drafted after round 2, had the EXEC-SPEC itself narrow the
# directive's own §10/§14 "semantic parity with Lane 1 oracle" success criterion to mean
# "live-derivable field subset only," without the directive saying so. That is a governance-layering
# defect regardless of whether the narrowing is correct (directive §13's own principle: a genuine
# gap between what is required and what can lawfully be produced is an architectural finding for
# governance to settle, not something an EXEC-SPEC quietly resolves by reinterpreting its own
# governing document). Fixed at the correct layer: the directive itself now carries an "Addendum
# (2026-08-31) — Semantic Parity Scope Clarification," decided by the human authority for this arc,
# defining "semantic parity" as parity over live-derivable facts only and confirming the four
# judgment-tier fields are excluded and lawfully null. DEC-096-6 below now cites that addendum as
# its authority rather than asserting the narrowing on the EXEC's own initiative.
#
# ROUND 4 (independent devil's-advocate audit, 2026-09-01, run against the live repo rather than
# this document's own narrative) — three new, verified defects, none requiring re-scoping the
# assembler, all fixed below before WS1 dispatch (human-confirmed disposition for each):
#
#   P0-1 (WORDING, not scope): the Addendum's and DEC-096-6's own "only four fields differ between
#   the two checked-in instances" claim is FALSE — verified by direct diff of both files, not by
#   re-reading the claim. `status` (contested vs conformant) and `human_decision_requirement`
#   (required:true/3 triggers vs required:false/0 triggers) also differ, and neither is a
#   judgment-tier field — both are live-computed by `_promote_envelope_status`. Because e3's
#   `authority_status` is contested in the live graph, no live call can ever reach the settled
#   instance's `status`/`human_decision_requirement` values (there is no "admission axis" branch
#   anywhere in `query_governance`/`evaluate_seam` — same absence round 1 already found for the
#   four judgment fields, now shown to reach two more). Human disposition: valid finding, correction
#   is the right fix — DEC-096-6 revised a third time below to name the contested instance as the
#   sole live-reachable target for these two fields, replacing "either instance interchangeably."
#
#   P0-2 (SCOPE CUT): WS1's plan to call `sgsl.evidence.get_evidence(...)` "where the envelope needs
#   an individually bound evidence item" contradicted the ratified schema's own `evidence` property
#   description ("does not invent one that does not already exist upstream") and both checked-in
#   examples (whose `evidence:` fields are plain `traversal_evidence` strings, zero `EvidenceItem`-
#   shaped entries). No named consumer ever needed this call. Human disposition: drop `get_evidence`
#   from v0 scope entirely — WS1 revised below to source `evidence` as `query_governance`'s
#   `traversal_evidence` verbatim; WS3 gains a zero-call-sites assertion.
#
#   P0-3 (WIRING, not architecture): WS1's "derivation_record comes from query_governance" mapping
#   would carry `capability_invoked: "query_governance"` onto the envelope, but both checked-in
#   oracle instances require `capability_invoked: "semantic_mediation"` — a value neither constituent
#   call ever produces on its own `derivation_record`. Human disposition: confirmed as an EXEC-level
#   wiring contradiction, not an architectural problem — WS1 revised below to construct a fresh
#   `DerivationRecord` via `build_derivation_record("semantic_mediation", ...)` rather than passing
#   either constituent's own `derivation_record` through unchanged. No edit to `sgsl/derivation.py`
#   required (`build_derivation_record` already accepts an arbitrary `capability_invoked` string).
#
#   CONTAINMENT GAP: `containment-baseline`/`containment-comparison` hashed twelve *code* files but
#   never the graph sidecar itself (`D3LT-ORGANISM-GRAPH-v0.yaml`, resolved via `validate_graph.py`'s
#   `SIDECAR_PATH` / `load_graph.py`) — the actual static-authority data artifact the four-line
#   invariant names, as distinct from the code that reads it. Human disposition: add it — the
#   separate `check_constitutional_change_control.py` machinery is complementary, not a substitute
#   for this build's own mechanical before/after proof, and is not invoked by this EXEC. WS0/WS3 and
#   both gate commands revised below to hash THIRTEEN files, not twelve.
#
# ROUND 5 (independent external devil's-advocate audit, `devils-advocate` skill, 2026-09-01, run
# against the live repo and the ratified schema/dataclass definitions directly, not this document's
# own narrative) — one new P0-level wiring defect and one test-plan gap, both fixed below before WS1
# dispatch (human-confirmed disposition for each):
#
#   P0-4 (WIRING, not architecture): the prior WS1 wording named a source for every
#   `SemanticMediationResult` field except one — `control_coverage`, a REQUIRED property on both the
#   ratified schema and the dataclass. Verified by reading `QueryGovernanceResult` and
#   `EvaluateSeamResult` field-by-field in `sgsl/contract.py`: NEITHER dataclass carries a
#   `control_coverage` attribute. `evaluate_seam`'s function BODY computes it locally
#   (`steward_report.build_control_coverage(binding)`, `sgsl/service.py:483`), folds it into
#   `findings`, and discards the original list — it is never attached to the returned
#   `EvaluateSeamResult`. An implementer following the prior wording literally had no field to read
#   `control_coverage` from. Human disposition: valid finding, correction is the right fix —
#   DEC-096-11 (new) names the exact, containment-conformant reconstruction: filter
#   `evaluate_seam(...).findings` for `source == "control_coverage"` and collect each entry's
#   `.detail` in original order — verifiably byte-identical to the source list because
#   `_control_coverage_findings` (`sgsl/service.py:95-104`) sets `detail=entry` (the verbatim source
#   dict) for every `control_coverage[]` entry, unconditionally, in original order. WS1 revised below
#   to state this explicitly rather than leave it to be discovered mid-implementation.
#
#   TEST-PLAN GAP: WS3(a)'s proof that a fail-closed `internal_failure` result still validates
#   against the schema (DEC-096-7) was worded as conditional — "if that path is exercised by a
#   constructed negative fixture" — meaning GATE_COMPLETION could pass without directive §7's
#   fail-closed requirement ever having been exercised once. Human disposition: made mandatory —
#   DEC-096-12 (new) and WS3 revised below to REQUIRE at least one constructed negative fixture that
#   drives the assembler into `internal_failure` and asserts schema-conformance on that result, not
#   merely permit one.
#
#   Also fixed, both small additive wording with no scope change: WS1 never named a source for
#   `derivation_provenance` (distinct from `derivation_record`) even though only one constituent type
#   (`query_governance`) carries that field; and WS1 never stated that a future non-default `seam_id`
#   argument must agree with the subject's own resolved curated mapping rather than silently compose
#   facts about two different seams (moot at v0 cardinality-1, stated explicitly rather than left
#   implicit).
#
# ROUND 6 (self-re-audit of round 5's own patch, `devils-advocate` skill, 2026-09-01, verified
# against the live code a second time rather than trusting round 5's own prose) — two small
# corrections to round 5's own text, neither reopening scope:
#
#   WRONG-STATE LABEL: round 5's WS1 seam_id-consistency sentence said a mismatched caller-supplied
#   `seam_id` would fail closed as `internal_failure`. Re-checked against `sgsl/contract.py`'s own
#   `GovernedState` docstring: `internal_failure` is reserved specifically for "a structural graph
#   defect on the CURATED subject/seam," never for two well-formed caller arguments disagreeing with
#   each other — that is `invalid_request` (malformed/inconsistent caller input, checked before
#   reaching the primitives). Harmless today (no code exists yet; explicitly moot at v0
#   cardinality-1) but corrected below before it could mislead a future v1 implementer.
#
#   UNCITED MECHANISM: DEC-096-12 (round 5) mandates a "constructed negative fixture" driving
#   `internal_failure` but named no mechanism, creating an apparent (false) tension with WS3's own
#   "against the real live e3 graph data (never a scratchpad, never a mock)" framing for the parity
#   proof. An already-proven mechanism for exactly this exists one file away:
#   `test_sgsl_parity.py:685-693` monkeypatches `steward_report._read_governance_binding` to raise
#   `StewardReportError` — the SAME function both `evaluate_seam` (`sgsl/service.py:481`) and
#   `query_governance` (via `build_ruling`) call internally, so one patch point drives BOTH
#   constituent primitives into `internal_failure` simultaneously. Cited below so WS3 does not have
#   to rediscover it, and so "never a mock" is read correctly as governing the parity proof only, not
#   the deliberately-synthetic failure proof (the pre-existing phrase "constructed negative fixture"
#   already signaled this distinction; it is now explicit).

prd: SGSL-POST-L1-ASSEMBLER   # FEATURE-ID form (validator: `^(PRD-\d+|[A-Z]+-[A-Z0-9-]+)$`) — no PRD exists
                                # or is authorized for this slice; see header note above.
prd_title: "SGSL Post-Lane-1 Semantic Mediation Assembler (directive-authored, no PRD)"
directive: docs/00-vision/agentic-loop/SGSL/00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md
service: SGSLSemanticMediationAssembler   # non-runtime; zero SRM-owned tables, zero services
mvp_phase: null                            # governance/support tooling — outside the MVP phase ladder
generated: 2026-08-31

# Intake authority chain — no FIB-H/FIB-S; the directive itself is the sole scope authority
# (recorded deviation, same posture PRD-095/EXEC-095 recorded for its own FIB-H-only intake).
fib_h: null
fib_s: null
gov010_check: "waived: directive already froze scope/decision/containment/success-criteria (its own §1,§3,§12,§14); no open mechanism decision remains for a PRD/ADR to resolve"
adr_refs: [ADR-066, ADR-064, ADR-065]

# Classification — unchanged from EXEC-095; this build adds one new in-process Python module and
# one new test file, nothing else.
primary_classification: support_tooling
selected_transport: none_no_domain_transport
renders_derived_value_surface: false
write_path_classification: none
gate_b_classification: none

# ============================================================================
# Reuse-vs-build disposition (directive §3/§12; no re-derivation of SGSL-CAPABILITY-GAP-MAP.md
# needed — every capability the assembler calls is already RETAIN/EXTRACT/COMPOSE-classified and
# shipped in Lane 1):
#
#   query_governance(subject)         -> COMPOSE (already live, sgsl/service.py)
#   evaluate_seam(seam_id)             -> COMPOSE (already live, sgsl/service.py)
#   build_derivation_record(...)       -> COMPOSE (already live, sgsl/derivation.py) — called by the
#                                          assembler itself with capability_invoked="semantic_mediation"
#                                          (round-4 fix, P0-3), NOT reused verbatim from either
#                                          constituent call's own derivation_record.
#   get_evidence(claim_type, claim_id) -> OUT OF V0 SCOPE (round-4 finding P0-2, human-confirmed
#                                          cut) — no call site anywhere in this build; see WS1.
#   SemanticMediationResult            -> ALREADY TYPED (sgsl/contract.py, WS7) — zero new type
#                                          design; every field this build populates already has a
#                                          home.
#   SEMANTIC-MEDIATION-SCHEMA-v0.yaml  -> ALREADY RATIFIED (Gate H9 + re-ratification) — zero new
#                                          schema design; this build validates AGAINST it, never
#                                          edits it.
#
# The NEW artifacts this build introduces are the composition function itself
# (`sgsl/assembler.py`), its test (`test_sgsl_assembler.py`), and — per DEC-096-13, added mid-build
# after WS3's first run surfaced a layering defect — the schema-acquisition infrastructure adapter
# (`load_semantic_mediation_schema.py`). THREE new files, not two; the footprint is amended on the
# record rather than silently, since `containment-comparison`'s success criteria state the
# authorized footprint explicitly. No external library is added (jsonschema/pyyaml/networkx are
# already in `tools/organism-graph/requirements.txt` from Lane 1; verified unchanged by
# containment-comparison below). The adapter REUSES `validate_graph.load_yaml` — the loader
# `load_graph.py`, `steward_report.py`, `run_golden.py` and `test_governance_binding.py` already
# share — rather than reimplementing a YAML read; only the SGSL-tree path constant and the
# compiled-validator construction are new, neither having an existing home (see DEC-096-13).
# ============================================================================

workstreams:

  WS0:
    name: Baseline capture (containment pre-image)
    description: >
      Mechanical preflight only. Capture a containment baseline over EVERY Lane-1-frozen file
      BEFORE this build adds anything, by running `containment-baseline` (git-hashing the five core
      `tools/organism-graph/` modules, the five existing `sgsl/*.py` modules, the existing
      `test_sgsl_parity.py`, `requirements.txt`, and — round-4 devil's-advocate addition, human-
      confirmed: the separate constitutional-change-control machinery is complementary, not a
      substitute for this build's own before/after proof — the graph sidecar itself
      (`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml`,
      resolved via `validate_graph.SIDECAR_PATH`) — THIRTEEN files total) into a persisted sidecar.
      This build's entire containment promise is "zero of these thirteen files changes; only new
      files are added" — WS0 records the pre-image half of that proof; WS3's `containment-
      comparison` gate is the post-image half.
    executor: general-purpose
    executor_type: task-agent
    adr066_verbs: []
    traces_to: ["directive §12 (in-scope: existing SGSL primitive invocation, never modification)"]
    depends_on: []
    outputs:
      - docs/00-vision/agentic-loop/SGSL/90-status/EXEC-096-baseline-hashes.sha
    gate: script-test
    estimated_complexity: low

  WS1:
    name: Assembler composition (semantic_mediation)
    description: >
      New module `tools/organism-graph/sgsl/assembler.py` implementing
      `semantic_mediation(subject: str, seam_id: str | None = None) -> SemanticMediationResult`
      (illustrative name per directive §4 — the exact public name is this workstream's own
      implementation decision, not re-litigated here). NO third parameter of any kind for
      historical/judgment input — see DEC-096-2 (revised a second time, post-devil's-advocate
      review round 2: an earlier draft accepted an optional caller-supplied `historical_ruling`
      mapping; that was rejected as an unvetted judgment-injection surface into a nominally
      authoritative result — removed entirely, not narrowed). Internally: call
      `sgsl.service.query_governance(subject)` and `sgsl.service.evaluate_seam(seam_id or the
      curated mapping's own edge_id)` directly — never re-deriving anything either already computes
      (ADR-066: composes). Round-5 addition, corrected in round 6 (self-re-audit — the original
      label was wrong): if a future caller ever supplies an explicit `seam_id` that disagrees with
      `subject`'s own resolved curated mapping, the assembler fails closed as `invalid_request` — not
      `internal_failure`, which per `sgsl/contract.py`'s own `GovernedState` docstring is reserved
      for a structural graph defect on the CURATED subject/seam, never for two well-formed caller
      arguments disagreeing with each other — rather than composing facts about two different seams.
      Moot at v0 cardinality-1 (both resolve to the single curated `e3` mapping today) but stated
      explicitly rather than left implicit. NO call to `sgsl.evidence.get_evidence(...)` anywhere in this workstream
      — round-4 devil's-advocate finding (P0-2), human-confirmed disposition: cut from v0 scope. An
      earlier draft called `get_evidence` "where the envelope needs an individually bound evidence
      item," but neither checked-in example instance ever carries a `get_evidence`-shaped
      `EvidenceItem` entry in its `evidence:` field (both are plain `traversal_evidence` strings,
      verified by direct read), and the ratified schema's own `evidence` property description says
      plainly this field is "`query_governance`'s `traversal_evidence`, verbatim... does not invent
      one that does not already exist upstream" — calling `get_evidence` here would have contradicted
      the contract it is meant to satisfy, for a need no named consumer ever stated. `evidence` is
      therefore `query_governance`'s own `traversal_evidence` list, unchanged, never
      re-shaped or supplemented. Map each already-typed field from the two remaining calls onto
      its already-defined home on `SemanticMediationResult` (`sgsl/contract.py`, WS7 of EXEC-095) —
      `control_coverage` and `authority_state.authority_site_facts` stay structurally separate
      blocks (never merged, per that dataclass's own load-bearing docstring constraint).
      `control_coverage` itself is sourced per DEC-096-11 (round-5 fix): NEITHER
      `QueryGovernanceResult` NOR `EvaluateSeamResult` carries a `control_coverage` attribute (it is
      computed only as a local variable inside `evaluate_seam`'s function body and folded into
      `findings`, never returned) — the assembler reconstructs it by filtering
      `evaluate_seam(...).findings` for `source == "control_coverage"` and collecting each entry's
      `.detail` in original order, which is byte-identical to the underlying `control_coverage[]`
      list because `_control_coverage_findings` (`sgsl/service.py:95-104`) sets `detail=entry` (the
      verbatim source dict) for every entry, unconditionally, in order — no new lookup, no reach
      into `steward_report` internals, DEC-096-1's zero-edits containment unaffected.
      `permitted_sdlc_routes`/`constraint_findings`/`findings` come from `evaluate_seam`;
      `affected_organs`/`affected_edges`/`affected_meanings`/`implicated_invariants`/
      `governance_state`/`authority_state`/`evidence`/`derivation_provenance` come from
      `query_governance` (round-5 addition: `derivation_provenance` — distinct from
      `derivation_record` below — is the one field the prior wording left unenumerated even though
      `EvaluateSeamResult` has no `derivation_provenance` field at all, making `query_governance` its
      only legal source). `derivation_record`
      is NOT passed through from either constituent call — round-4 finding (P0-3), human-confirmed as
      an EXEC-level wiring contradiction rather than an architectural problem: `query_governance`'s
      own `derivation_record` carries `capability_invoked: "query_governance"` (from its own
      `build_derivation_record("query_governance", ...)` call site, `sgsl/service.py`), but both
      checked-in oracle instances require `capability_invoked: "semantic_mediation"` on the envelope
      — a value neither constituent call ever produces. The assembler instead constructs its OWN
      `DerivationRecord` via `build_derivation_record("semantic_mediation", graph_version=...)`,
      reusing whichever constituent call's `graph_version` is already in hand (no second
      `load_graph()` call paid for) — zero edit to `sgsl/derivation.py` required, since
      `build_derivation_record` already accepts an arbitrary `capability_invoked` string
      (DEC-096-1's zero-edits containment is unaffected).
      `governance_axis`/`admissibility_decision`/`required_sdlc_artifact`/`selected_route_reason`
      are HISTORICAL/SOURCE-ONLY per AC-1a (`sgsl/contract.py`'s own `SemanticMediationResult`
      docstring) and are ALWAYS `None` on every call this v0 assembler ever makes — no parameter,
      no lookup, no echo path, no injection surface exists for them anywhere in
      `sgsl/assembler.py`. Confirmed schema-legal, not merely convenient: all four properties on
      `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` are `required` (the KEY must be present) but each is
      `anyOf [..., {"type": "null"}]` — the ratified contract was authored expecting exactly this
      always-absent case (`EvaluateSeamResult`-only results already exercise it in Lane 1). A
      tempting middle ground — echoing the literal `"requires_skill_judgment"` sentinel
      `steward_report.build_ruling` stubs these fields with internally — was considered and
      rejected: the assembler has no permitted access to that raw sentinel without reaching around
      `query_governance`/`evaluate_seam` directly into `steward_report` internals, which would
      violate DEC-096-1's containment (composing only the already-ratified public `sgsl` surface,
      never its implementation internals). `next_capability` stays `None` (advisory-only, v0 has no
      signal to carry — same posture WS1/EXEC-095 already established). This workstream introduces
      NO new graph lookup and reimplements NOTHING `query_governance`/`evaluate_seam` already compute
      (directive §3: allowed verbs are expose/compose/normalize/type/bound only). `sgsl.evidence.
      get_evidence` is out of v0 scope entirely (round-4 finding P0-2) — `sgsl/assembler.py` has zero
      call sites for it, mechanically checked by WS3.
    executor: general-purpose
    executor_type: task-agent
    adr066_verbs: [composes, normalizes]
    traces_to: ["directive §4", "directive §5 items 1-8"]
    depends_on: [WS0]
    outputs:
      - tools/organism-graph/sgsl/assembler.py
    gate: script-test
    estimated_complexity: medium

  WS2:
    name: Schema validation + fail-closed provenance
    description: >
      Wire `semantic_mediation(...)` (WS1) to validate its own constructed result against the
      RATIFIED (not candidate) `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` before returning it — directive
      §5 item 9 — using `jsonschema.Draft202012Validator` over `yaml.safe_load(yaml.safe_dump(
      dataclasses.asdict(result), sort_keys=False, default_flow_style=False, allow_unicode=True))`,
      i.e. the EXACT canonical serialization convention `DEC-095-2` already froze for this same
      dataclass, reused rather than redefined (round-tripping through YAML rather than validating
      the raw `dict` from `dataclasses.asdict()` directly, since the schema's enum/typing
      expectations were authored against the YAML-serialized shape the two checked-in example
      instances already use). If validation fails, this is an EXEC-096 build-time defect (the
      composition in WS1 produced a shape the ratified schema does not accept) — not a runtime
      caller-facing outcome, since v0 is cardinality-1 and the shape is fully known at build time.
      Separately, wire the fail-closed posture directive §7 requires: if a required provenance
      field (capability invoked, deterministic rule id, graph/ruleset version, evidence bindings) is
      absent from a constituent live result, `semantic_mediation` returns a result using the
      already-existing `internal_failure` member of WS6's seven-state `GovernedState` taxonomy
      (`sgsl/contract.py`, EXEC-095) rather than fabricating the missing fact or inventing an eighth
      state. Per DEC-096-7 (devil's-advocate C2): the SAME schema validation this workstream wires
      for the success path also runs over the `internal_failure` result — validation is never
      skipped for the fail-closed branch. If a lawful `internal_failure` result cannot itself be
      constructed schema-conformant, that is a directive §13 stop condition, not a reason to bypass
      validation on that one path.
      DEC-096-13 (added mid-build, after WS3's first run): the ratified schema is ACQUIRED through
      a top-level infrastructure adapter (`tools/organism-graph/load_semantic_mediation_schema.py`),
      never opened by `sgsl/assembler.py` itself. The first implementation of this workstream read
      the schema with `_RATIFIED_SCHEMA_PATH.open("r", ...)`, making `assembler.py` the first
      `sgsl/*.py` module ever to perform filesystem I/O — a layering crossing, surfaced (not caused)
      by an AC-5 failure in `test_sgsl_parity.py`. See DEC-096-13 for the full disposition and for
      why the available quick fix was rejected.
    executor: general-purpose
    executor_type: task-agent
    adr066_verbs: [bounds]
    traces_to: ["directive §5 item 9", "directive §7", "directive §13 items 2 and 4"]
    depends_on: [WS1]
    outputs:
      - tools/organism-graph/sgsl/assembler.py
      - tools/organism-graph/load_semantic_mediation_schema.py   # DEC-096-13
    gate: script-test
    estimated_complexity: low

  WS3:
    name: e3 end-to-end proof + judgment-boundary + consumer-efficacy check
    description: >
      New test file `tools/organism-graph/test_sgsl_assembler.py` (plain-script idiom,
      `raise SystemExit(main())`, matching `test_sgsl_parity.py`'s established convention — see
      DEC-096-5 for why this is a NEW file rather than an extension of that one). Single-leg proof
      per DEC-096-2's second revision (no `historical_ruling` parameter exists at all — see WS1) and
      DEC-096-6's scoped parity target. Proves, against the real live `e3` graph data (never a
      scratchpad, never a mock):
        (a) `semantic_mediation("stabilize loyalty accrual")` returns a `SemanticMediationResult`
            that validates against the ratified `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` with zero
            `jsonschema.Draft202012Validator` errors (directive §10 — "schema validation = GREEN").
            Per DEC-096-12 (round-5 fix — was previously conditional, "if that path is exercised"):
            WS3 MUST also construct at least one negative fixture that drives the assembler into the
            `internal_failure` fail-closed shape from WS2/DEC-096-7, and assert that result ALSO
            validates against the same ratified schema with zero errors — directive §7's fail-closed
            requirement and DEC-096-7's schema-conformance-on-failure requirement are both otherwise
            unverified by construction, not merely untested by omission. Round-6 addition (cites the
            mechanism so WS3 does not have to rediscover it): construct this fixture by monkeypatching
            `steward_report._read_governance_binding` to raise `StewardReportError`, the exact
            precedent `test_sgsl_parity.py:685-693` already establishes for the same purpose — this
            one function is called internally by BOTH `evaluate_seam` (`sgsl/service.py:481`) and
            `query_governance` (via `build_ruling`), so a single patch drives both constituent
            primitives into `internal_failure` at once. This is consistent with, not a violation of,
            this workstream's own "never a scratchpad, never a mock" framing above: that framing
            governs proofs (b)-(d) against real live data; this deliberately-synthetic fixture is what
            "constructed negative fixture" already named;
        (b) TWO-GROUP parity proof, corrected per round-4 devil's-advocate finding P0-1 (human-
            confirmed: the prior single-group claim was false, not merely imprecise — a direct diff
            of both checked-in files found `status` and `human_decision_requirement` also differ,
            and neither is a judgment-tier field; DEC-096-6 revised a third time below records the
            correction):
              (b1) fields byte-identical across BOTH checked-in instances (subject, seam_id,
                   affected_organs/edges/meanings, implicated_invariants, governance_state,
                   authority_state, control_coverage, findings, constraint_findings, evidence,
                   derivation_provenance, derivation_record, boundary_limitations,
                   permitted_sdlc_routes) match `semantic-mediation-e3-contested.yaml`
                   (equivalently `-settled.yaml`) verbatim — genuinely axis-invariant,
                   live-derivable facts;
              (b2) `status` and `human_decision_requirement` — LIVE-COMPUTED by
                   `_promote_envelope_status` (not judgment-tier), but NOT byte-identical between
                   the two checked-in instances (verified by direct diff, not assumed) — match
                   `semantic-mediation-e3-contested.yaml` SPECIFICALLY, never `-settled.yaml`: e3's
                   live `authority_status` is `contested`, and no live call reaches an "admission
                   axis" branch (none exists in `query_governance`/`evaluate_seam`), so the settled
                   instance's `status: conformant` / `human_decision_requirement.required: false`
                   are structurally unreachable by this v0 assembler and are NOT a parity target;
            together (b1)+(b2) are the honest "semantic parity with Lane 1 oracle = GREEN" proof
            directive §10 requires — corrected to state what is actually, mechanically true rather
            than what three prior devil's-advocate rounds assumed without re-diffing;
        (c) `governance_axis`/`admissibility_decision`/`required_sdlc_artifact`/
            `selected_route_reason` are `None` on EVERY call this assembler ever makes — asserted
            as an unconditional invariant (not merely a default that happens to hold on one code
            path), the regression guard on the judgment boundary (directive §6 — "it may echo, it
            may not author"; Lane 1 AC-8's analogous field-absence guarantee, re-asserted here for
            the assembled envelope, not re-derived from scratch). Both `.yaml` example instances'
            populated judgment-tier fields — and `semantic-mediation-e3-settled.yaml` as a whole —
            remain valuable HISTORICAL/REFERENCE artifacts documenting the fuller envelope shape a
            future, separately-authorized judgment-provenance interface could one day populate; per
            DEC-096-6 this v0 assembler does not attempt to reproduce either one's judgment-tier
            fields, and that is a named, on-the-record limitation, not a silently reduced claim.
        (d) CONSUMER-EFFICACY CHECK (directive §11): a downstream-agent-shaped test that consumes
            ONLY the returned `SemanticMediationResult` object (never the Steward prose ruling,
            never SGSL's internal call sequence) and confirms every LIVE fact the FIB-094 Steward
            exemplar reported for `e3` (authority contest, permitted routes, escalation requirement)
            is recoverable from that one object — a confirmation, not a new reasoning benchmark
            (directive §11's own framing);
        (e) TWO mechanical regression guards added by round-4 devil's-advocate findings, both
            grep/assertion-cheap, neither requiring a second live call: (i) `sgsl.evidence.
            get_evidence` has ZERO call sites anywhere in `tools/organism-graph/sgsl/assembler.py`
            (P0-2 — `get_evidence` is out of v0 scope entirely, not merely unused by coincidence);
            (ii) the assembled result's `derivation_record.capability_invoked == "semantic_mediation"`
            (P0-3 — proves the assembler constructed its OWN `DerivationRecord` rather than passing
            through `query_governance`'s own `"query_governance"`-tagged one, which would silently
            fail this same check against both checked-in oracles).
      Also re-runs the five pre-existing Lane-1 gate scripts (`test_sgsl_parity.py`, `run_golden.py`,
      `test_steward_report.py`, `test_validate_regression.py`, `test_governance_binding.py`) to
      prove this build introduced zero regression on frozen behavior — same containment discipline
      EXEC-095's WS8 established. `containment-comparison` (this phase's own gate, below) now also
      covers the graph sidecar itself, not only the twelve pre-existing code files (round-4 addition).
    executor: general-purpose
    executor_type: task-agent
    adr066_verbs: [bounds]
    traces_to: ["directive §10", "directive §11", "directive §6", "directive §14"]
    depends_on: [WS2]
    outputs:
      - tools/organism-graph/test_sgsl_assembler.py
    gate: test-pass
    estimated_complexity: medium

  GATE_COMPLETION:
    name: Gate — assembler completion claim (human act, not an implementation workstream)
    description: >
      Human-only decision gate — `general-purpose`/`task-agent` denotes who assembles the review
      packet (WS0-WS3 outputs, containment-comparison result, the exact schema-validation and
      oracle-parity evidence from WS3), never who decides (`human_gate: true`, `decision-approved`
      gate type — same boundary-firewall pattern as EXEC-095's GATE_H9/WS_EFFICACY). The human
      confirms directive §14's success criteria are all met and, if so, the human's own sign-off
      statement is directive §15's completion claim VERBATIM — this build makes no claim beyond
      that sentence, and explicitly does not claim any item on directive §15's "should not claim"
      list (SGSL as a generalized platform, mutable constitutional graph, self-correcting
      governance, Lane 2 implemented, MCP/transport exposure, or that the Steward judgment function
      has been automated). If any directive §13 failure condition fired during WS1-WS3 (schema
      cannot represent a lawful result; a required field needed new judgment to populate; evidence/
      provenance had to be fabricated), this gate does NOT pass — that outcome is an architectural
      finding returned to governance, not scope this EXEC may silently enlarge to work around
      (directive §13's own closing line).
    executor: general-purpose
    executor_type: task-agent
    human_gate: true
    adr066_verbs: []
    traces_to: ["directive §14", "directive §15"]
    depends_on: [WS3]
    outputs:
      - docs/00-vision/agentic-loop/SGSL/90-status/EXEC-096-completion-review.md
    gate: decision-approved
    estimated_complexity: low

# directive §16 (deferred constitutional evolution) is explicitly OUT of this build, unchanged —
# no workstream here touches it, matching the directive's own instruction that it "should remain
# explicitly deferred."

execution_phases:
  - name: Phase 0 - Baseline capture
    parallel: [WS0]
    gates: [containment-baseline]

  - name: Phase 1 - Assembler composition
    parallel: [WS1]
    gates: [script-test]

  - name: Phase 2 - Schema validation + fail-closed provenance
    parallel: [WS2]
    gates: [script-test]

  - name: Phase 3 - e3 proof + judgment-boundary + consumer-efficacy check
    parallel: [WS3]
    gates: [test-pass, containment-comparison]

  - name: Phase 4 - GATE COMPLETION (human sign-off, hard stop)
    parallel: [GATE_COMPLETION]
    gates: [decision-approved]

gates:
  script-test:
    command: >
      PYTHONPATH=tools/organism-graph python -c "import sgsl.assembler as a; import sgsl.contract as c"
      2>/tmp/exec096-import.err
    success_criteria: >
      Exits 0 — the package under construction imports cleanly at every phase, matching EXEC-095's
      identical smoke-check convention and its `PYTHONPATH=tools/organism-graph` requirement (the
      directory has no `__init__.py` and its hyphenated name is not a legal Python package
      segment). Fail-fast on a broken partial build before WS3's test file is written on top of it.

  test-pass:
    command: >
      python tools/organism-graph/test_sgsl_assembler.py > /tmp/exec096-assembler.log 2>&1 &&
      python tools/organism-graph/test_sgsl_parity.py > /tmp/exec096-parity.log 2>&1 &&
      python tools/organism-graph/run_golden.py > /tmp/exec096-golden.log 2>&1 &&
      python tools/organism-graph/test_steward_report.py > /tmp/exec096-tsr.log 2>&1 &&
      python tools/organism-graph/test_validate_regression.py > /tmp/exec096-tvr.log 2>&1 &&
      python tools/organism-graph/test_governance_binding.py > /tmp/exec096-tgb.log 2>&1
    success_criteria: >
      All six commands exit 0 (plain-script harness idiom, `raise SystemExit(main())` — matching
      this directory's established convention; `pytest` remains absent from `requirements.txt`).
      The five PRE-EXISTING Lane-1 gate scripts staying GREEN alongside the new
      `test_sgsl_assembler.py` is itself part of this build's containment proof — a regression in
      any of them would mean this build touched frozen Lane-1 behavior it was never authorized to
      touch (directive §12: existing SGSL primitive invocation, not modification).

  containment-baseline:
    command: >
      mkdir -p docs/00-vision/agentic-loop/SGSL/90-status &&
      git hash-object tools/organism-graph/queries.py tools/organism-graph/steward_report.py
      tools/organism-graph/validate_governance.py tools/organism-graph/load_graph.py
      tools/organism-graph/validate_graph.py tools/organism-graph/sgsl/__init__.py
      tools/organism-graph/sgsl/contract.py tools/organism-graph/sgsl/service.py
      tools/organism-graph/sgsl/evidence.py tools/organism-graph/sgsl/derivation.py
      tools/organism-graph/test_sgsl_parity.py tools/organism-graph/requirements.txt
      docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml
      > docs/00-vision/agentic-loop/SGSL/90-status/EXEC-096-baseline-hashes.sha
    success_criteria: >
      WS0/Phase 0 only. Persists one hash per line, fixed argument order, over the THIRTEEN files
      this build promises never to modify (five core organism-graph modules, five already-ratified
      `sgsl/*.py` modules, the existing frozen `test_sgsl_parity.py`, `requirements.txt`, and —
      round-4 devil's-advocate addition, human-confirmed — the graph sidecar itself,
      `D3LT-ORGANISM-GRAPH-v0.yaml`, resolved via `validate_graph.SIDECAR_PATH`). The sidecar is the
      actual static-authority data artifact the four-line invariant names; the separate
      `check_constitutional_change_control.py` machinery is complementary to, never a substitute
      for, this build's own mechanical before/after proof, and this EXEC does not invoke that gate.
      Exit 0 (mkdir/redirect failure is the only failure mode).

  containment-comparison:
    command: >
      git hash-object tools/organism-graph/queries.py tools/organism-graph/steward_report.py
      tools/organism-graph/validate_governance.py tools/organism-graph/load_graph.py
      tools/organism-graph/validate_graph.py tools/organism-graph/sgsl/__init__.py
      tools/organism-graph/sgsl/contract.py tools/organism-graph/sgsl/service.py
      tools/organism-graph/sgsl/evidence.py tools/organism-graph/sgsl/derivation.py
      tools/organism-graph/test_sgsl_parity.py tools/organism-graph/requirements.txt
      docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml
      | diff - docs/00-vision/agentic-loop/SGSL/90-status/EXEC-096-baseline-hashes.sha
    success_criteria: >
      WS3/Phase 3 only. Recomputes the identical THIRTEEN hashes in the identical order and diffs
      against WS0's persisted sidecar — `diff` exits 0 iff byte-identical, non-zero (with the
      differing lines printed) otherwise. This is the build's entire containment promise made
      mechanically checkable: this EXEC's only legitimate file-level footprint is two NEW files
      (`sgsl/assembler.py`, `test_sgsl_assembler.py`) plus the two `90-status/` artifacts WS0/
      GATE_COMPLETION produce — nothing on this thirteen-file list, including the graph sidecar
      itself, may change.

  decision-approved:
    command: "(human gate — no automated command)"
    success_criteria: >
      A human explicitly confirms directive §14's success criteria are met and signs the completion
      review with directive §15's exact completion claim (no broader claim). Refusal, or any
      directive §13 failure condition surfaced during WS1-WS3, is fail_closed — nothing past this
      point (Lane 2, directive §9) may be opened from this EXEC regardless of gate outcome.

external_dependencies:
  - artifact: docs/00-vision/agentic-loop/SGSL/00-authority/POST-LANE-1-SGSL-SEMANTIC-MEDIATION-ASSEMBLER-DIRECTIVE.md
    anchor: "whole document — sole scope/decision/containment/success-criteria authority for this EXEC; Addendum (2026-08-31) — Semantic Parity Scope Clarification defines what 'semantic parity' means for §10/§14"
    required_for: "Every workstream; this EXEC generates no PRD/ADR/FIB on top of it. The Addendum specifically authorizes DEC-096-6's parity scope; DEC-096-6's third revision (round-4, below) applies the same live-derivable-facts principle to `status`/`human_decision_requirement`, corrected by direct diff rather than by a further directive amendment."
  - artifact: docs/80-adrs/ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md
    anchor: "decision_scope (frontmatter) — the three-way containment boundary; the allowed/forbidden verb lists directive §3 restates"
    required_for: "WS1/WS2's judgment-boundary discipline; WS3's re-assertion check."
  - artifact: docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml
    anchor: "whole file — the H9-ratified authoritative contract (post re-ratification, 4 fields added)"
    required_for: "WS2's schema-validation wiring; WS3's zero-error proof. Never edited by this build."
  - artifact: docs/00-vision/agentic-loop/SGSL/00-authority/SEMANTIC-MEDIATION-SCHEMA-RATIFICATION-RECORD.md
    anchor: "Implementation caveat section — names the exact gap this EXEC closes"
    required_for: "The precise framing of WS1/WS3's job; the two example instances this record names as scratchpad-only are what WS3 proves are now live-reproducible on the live-derivable field subset."
  - artifact: docs/00-vision/agentic-loop/SGSL/40-deliverables/examples/semantic-mediation-e3-contested.yaml
    anchor: "whole file — WS7/EXEC-095's canonical contested-authority (authority-axis) instance"
    required_for: "WS3's live-derivable-field parity proof (the only exemplar this build targets — see DEC-096-6)."
  - artifact: docs/00-vision/agentic-loop/SGSL/40-deliverables/examples/semantic-mediation-e3-settled.yaml
    anchor: "whole file — WS7/EXEC-095's canonical settled-authority (admission-axis) instance"
    required_for: "Reference/historical only, per DEC-096-6 — named as an explicit out-of-reproducibility-scope limitation for this v0 assembler, not a WS3 test target. Not read by any code this build ships."
  - artifact: tools/organism-graph/sgsl/contract.py
    anchor: "SemanticMediationResult class docstring (WS7, EXEC-095) — the load-bearing structural constraints this build must not violate"
    required_for: "WS1's field mapping; WS3's regression guard on constraint (c)."
  - artifact: docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml
    anchor: "whole file — the ratified graph sidecar `load_graph.load_graph()` reads (resolved via `validate_graph.SIDECAR_PATH`); the static-authority data artifact itself, distinct from the code that reads it"
    required_for: "WS0/WS3's containment-baseline/containment-comparison hash set (round-4 devil's-advocate addition, human-confirmed: this build's own before/after proof, not delegated to the separate constitutional-change-control machinery). Never edited by this build."

decisions:

  - decision_id: DEC-096-1
    resolves: "Whether the assembler is a new file or an edit to an existing, already-ratified sgsl/*.py module"
    decision_statement: >
      New module, `tools/organism-graph/sgsl/assembler.py`. It imports `sgsl.service`,
      `sgsl.evidence`, and `sgsl.contract` as already-frozen, Gate-H9-ratified public surface.
      Zero edits to `contract.py`, `service.py`, `evidence.py`, or `derivation.py`.
    rationale: >
      Directive §2's entire reason for sequencing the assembler AFTER Lane 1 terminates is to
      prevent "a late integration concern from silently changing Lane 1's semantic responsibilities."
      A new, additive-only file makes that non-negotiable rather than a matter of implementer
      discipline: `containment-comparison` mechanically fails the build if any of Lane 1's five
      `sgsl/*.py` files (or the five core organism-graph modules, or the existing test file) changes
      by even one byte.
    impact_on_scope: none
    verification: cited

  - decision_id: DEC-096-2
    resolves: >
      How the assembler sources `governance_axis` / `admissibility_decision` / `required_sdlc_artifact`
      / `selected_route_reason` — none of which is a live field on `QueryGovernanceResult` or
      `EvaluateSeamResult` (grep-confirmed against `sgsl/contract.py`), yet `SemanticMediationResult`
      carries all four as HISTORICAL/SOURCE-ONLY fields per its own AC-1a docstring constraint.
      REVISED TWICE after devil's-advocate review. Round 1 (P0-1) rejected an assembler-internal
      oracle-file read. Round 2 (P0, re-audit) rejected the round-1 fix's own replacement — an
      optional caller-supplied `historical_ruling` echo parameter — as an unvetted judgment-
      injection surface into a result Lane 2 is meant to trust as-is (directive §9). See the header
      note for both rounds.
    decision_statement: >
      `semantic_mediation(subject, seam_id=None)` — NO third parameter, of any shape, for
      historical/judgment input. `governance_axis`, `admissibility_decision`,
      `required_sdlc_artifact`, and `selected_route_reason` are `None` on EVERY result this v0
      assembler ever constructs, unconditionally. No file is read, no parameter is accepted, no
      echo path exists for them anywhere in `sgsl/assembler.py`. Populating any of them would
      require either (a) an assembler-internal oracle read (round 1, rejected: makes the new
      contract secretly depend on the old terminal artifact) or (b) a caller-supplied judgment
      channel (round 2, rejected: lets any caller stamp arbitrary, unverified `admissibility_
      decision`/`selected_route_reason` values into a nominally authoritative
      `SemanticMediationResult`, with no provenance check, right before Lane 2 is meant to consume
      it as trusted semantic input) — both are out of v0 scope; a future, SEPARATELY AUTHORIZED
      judgment-provenance interface would be required before either fields could ever be populated.
    rationale: >
      Devil's-advocate review, verified by a direct field-by-field diff of the two checked-in
      example instances: `semantic-mediation-e3-contested.yaml` (`governance_axis: authority`,
      `required_sdlc_artifact: ADR`, `selected_route_reason: <prose>`, `admissibility_decision:
      null`) versus `semantic-mediation-e3-settled.yaml` (`governance_axis: admission`,
      `required_sdlc_artifact: null`, `selected_route_reason: null`, `admissibility_decision:
      admit_with_containment`) — every OTHER field on both instances is byte-identical between the
      two, and neither `sgsl/service.py` nor `sgsl/evidence.py` has any parameter or code path that
      varies by "axis." Directive §13 treats "a required field can only be populated through new
      judgment" as a stop condition, and deciding WHICH caller-supplied judgment claims are
      admissible, whose provenance is verified, and whether a claim is current or superseded are
      themselves real governance questions (source admissibility, provenance verification,
      supersession) that do not belong in a "deliberately trivial" assembler slice (directive §1).
      Confirmed schema-legal to leave these fields structurally always-null: all four properties on
      `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` are `required` (the KEY must be present) but each is
      `anyOf [..., {"type": "null"}]` — the ratified contract already anticipates this always-absent
      case (Lane 1's own `EvaluateSeamResult`-only results already exercise the analogous absence).
      A middle path — echoing the literal `"requires_skill_judgment"` sentinel
      `steward_report.build_ruling` stubs these fields with internally — was also considered and
      rejected: reaching for that raw sentinel would mean calling into `steward_report` directly
      rather than through the ratified `query_governance`/`evaluate_seam` surface, violating
      DEC-096-1's containment.
    impact_on_scope: "removes a previously-accepted parameter/echo path entirely; strictly narrows the prior draft, invents nothing new"
    verification: cited

  - decision_id: DEC-096-3
    resolves: "Fail-closed posture when a constituent live result is missing required provenance (directive §7)"
    decision_statement: >
      `semantic_mediation(...)` returns a result carrying the already-existing `internal_failure`
      member of WS6's seven-state `GovernedState` taxonomy (`sgsl/contract.py`, unchanged by this
      build) when a required provenance field is absent from a constituent call — never a fabricated
      value, and never an eighth taxonomy state invented for this build alone.
    rationale: >
      Directive §7's own wording — "assembly must fail closed or return the ratified uncertainty/
      failure posture rather than inventing the missing fact" — points directly at a taxonomy that
      already exists and is already ratified (WS6/EXEC-095); reusing it is the smaller, more
      conservative choice than defining a parallel assembler-only failure vocabulary the ratified
      schema was never reviewed against.
    impact_on_scope: none
    verification: cited

  - decision_id: DEC-096-4
    resolves: "Whether the judgment-boundary proof needs to be re-derived for the assembled envelope, or only re-asserted"
    decision_statement: >
      Re-asserted, not re-derived. `EvaluateSeamResult`'s structural absence of any selected-route-
      capable field (Lane 1 AC-8) is unchanged by this build; WS3 adds one regression-guard
      assertion on the ASSEMBLED `SemanticMediationResult` confirming the four historical/source-only
      fields are `None` on every call, unconditionally (DEC-096-2, revised twice — no parameter
      exists that could ever populate them in v0), rather than re-running Lane 1's own AC-8 proof
      from first principles.
    rationale: >
      The judgment boundary was already proven under adversarial review during Lane 1 (PRD-095
      Precis: "the ADR-066 judgment boundary held under adversarial review"). Re-litigating it here
      would duplicate work directive §12 explicitly puts out of scope ("new governance decision
      semantics"); a regression guard is sufficient because this build's only new code path
      (`assembler.py`) is additive composition over already-proven types, not a new judgment surface.
    impact_on_scope: none
    verification: cited

  - decision_id: DEC-096-5
    resolves: "Test file placement — new file vs. extending the existing 946-line test_sgsl_parity.py"
    decision_statement: >
      New file, `tools/organism-graph/test_sgsl_assembler.py`, plain-script idiom matching the
      existing convention. `test_sgsl_parity.py` is not edited.
    rationale: >
      `test_sgsl_parity.py` is itself one of the thirteen files this build's containment promise
      covers (DEC-096-1's same logic extended to test files) — editing it to add assembler-specific
      assertions would blur exactly the boundary directive §2 warns against ("prevents a late
      integration concern from silently changing Lane 1's semantic responsibilities during its
      efficacy review"), even though the actual risk of a stray edit is low. A second small file
      costs nothing and keeps `containment-comparison` a true zero-diff check over all of Lane 1's
      artifacts, tests included.
    impact_on_scope: none
    verification: assumption

  - decision_id: DEC-096-6
    resolves: >
      Whether WS3's e3 proof must reproduce BOTH checked-in example instances
      (`semantic-mediation-e3-contested.yaml` AND `-settled.yaml`) — devil's-advocate finding P0-2.
      REVISED after a third devil's-advocate pass (round 3): the directive itself, not this EXEC,
      now defines the applicable parity scope — see the header note and the directive's own
      "Addendum (2026-08-31) — Semantic Parity Scope Clarification." REVISED A THIRD TIME after an
      independent round-4 devil's-advocate audit (P0-1, human-confirmed valid): the round-2/round-3
      text asserted "these four fields are the ONLY fields that differ between [the two instances]"
      without re-diffing after later revisions — a direct byte-level diff of both checked-in files,
      run fresh in round 4, found this false. `status` (`contested` vs `conformant`) and
      `human_decision_requirement` (`required: true`/3 triggers vs `required: false`/0 triggers,
      different `reason` prose) also differ, and neither is one of the four historical/judgment-tier
      fields — both are live-computed by `_promote_envelope_status` (`sgsl/service.py`).
    decision_statement: >
      Per the directive's Addendum (2026-08-31), "semantic parity" (§10/§14) means parity over
      every fact lawfully derivable from the live SGSL interface; judgment-tier fields SGSL's live
      primitives are not authorized to produce are excluded from that obligation and remain lawfully
      `null`. WS3 therefore proves live reproducibility of the LIVE-DERIVABLE FIELD SUBSET, split into
      TWO groups (round-4 correction — see WS3(b1)/(b2)): (b1) fields byte-identical across BOTH
      checked-in instances, matched against either interchangeably; and (b2) `status` and
      `human_decision_requirement`, which are live-derivable but NOT byte-identical across the two
      instances — these match the CONTESTED instance specifically, since e3's live `authority_status`
      is `contested` and no "admission axis" branch exists in `query_governance`/`evaluate_seam` to
      ever reach the settled instance's values for these two fields. Neither checked-in instance's
      four judgment-tier fields (the contested instance's `required_sdlc_artifact`/
      `selected_route_reason`; the settled instance's `admissibility_decision`/
      `governance_axis: admission`) is a WS3 reproducibility target, per the same addendum.
    rationale: >
      The addendum resolves, at the correct governance layer, the exact tension a round-2 draft of
      this decision had resolved unilaterally inside the EXEC-SPEC instead — directive §13's own
      principle that a genuine gap between what is required and what SGSL's live primitives can
      lawfully produce is an architectural finding for governance to settle, never something an
      EXEC-SPEC quietly reinterprets on its own authority. The round-4 correction extends that SAME
      principle rather than reopening it: the addendum's "parity over live-derivable facts" test
      still governs, but the round-2/3 text mischaracterized which facts are byte-identical across
      instances — a verification error, not a new interpretive act, and human-confirmed as a wording
      fix (no further directive amendment needed) rather than a scope change.
    impact_on_scope: "corrects a false factual premise in the prior revision's parity-scope claim; implements the same directive-clarified criterion more accurately, no independent narrowing performed by this EXEC"
    verification: cited

  - decision_id: DEC-096-7
    resolves: "Devil's-advocate C2 — must a fail-closed result still validate against the ratified schema?"
    decision_statement: >
      Yes. Every result `semantic_mediation(...)` returns — including one carrying the
      `internal_failure` `GovernedState` on the directive-§7 fail-closed path (DEC-096-3) — is
      validated against the SAME ratified `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` before being returned
      (WS2). If a lawful `internal_failure` result cannot itself be constructed schema-conformant
      (e.g. a required, non-nullable schema property has no lawful value on that path), that is a
      directive §13 stop condition — the build halts and returns an architectural finding rather
      than bypassing validation for the failure path alone.
    rationale: >
      A validation step that only runs on the success path is not a validation step, and would
      quietly reopen exactly the "assembly must fail closed... rather than inventing the missing
      fact" requirement (directive §7) on a code path that never gets checked. Requiring the failure
      path to clear the identical bar keeps the schema authoritative for the WHOLE contract, not
      only its happy path.
    impact_on_scope: none
    verification: cited

  - decision_id: DEC-096-8
    resolves: "Whether `sgsl.evidence.get_evidence` is in v0 scope, and how the envelope's `evidence` field is sourced — round-4 devil's-advocate finding P0-2."
    decision_statement: >
      `get_evidence` is OUT of v0 scope entirely — no call site anywhere in `sgsl/assembler.py`,
      mechanically checked by WS3(e)(i). `evidence` is `query_governance`'s own `traversal_evidence`
      list, unchanged, never re-shaped or supplemented with `get_evidence`-shaped `EvidenceItem`
      entries.
    rationale: >
      An earlier draft called `get_evidence` "where the envelope needs an individually bound evidence
      item," but this contradicted the ratified schema's own `evidence` property description
      ("`query_governance`'s `traversal_evidence`, verbatim... does not invent one that does not
      already exist upstream") and both checked-in example instances, whose `evidence:` fields are
      plain `traversal_evidence` strings with zero `EvidenceItem`-shaped entries — verified by direct
      read, not assumed. No named consumer ever required individually-bound evidence in the envelope;
      a future consumer that needs it can call the already-shipped `get_evidence` directly. Cutting
      this call also removes P0-2's contradiction without narrowing any directive requirement —
      directive §5 item 4 requires composing "the outputs" of the invoked primitives, not inventing
      an additional primitive call no field's own contract needs.
    impact_on_scope: "removes a call this build never needed; strictly shrinks the assembler, matches directive §1's 'deliberately trivial' framing more closely than the prior draft"
    verification: cited

  - decision_id: DEC-096-9
    resolves: "How the envelope's `derivation_record` is constructed — round-4 devil's-advocate finding P0-3."
    decision_statement: >
      The assembler constructs its OWN `DerivationRecord` via
      `build_derivation_record("semantic_mediation", graph_version=...)`, reusing whichever
      constituent call's `graph_version` is already in hand. It does NOT pass through
      `query_governance`'s own `derivation_record` (which carries `capability_invoked:
      "query_governance"`) or `evaluate_seam`'s (`"evaluate_seam"`).
    rationale: >
      Both checked-in oracle instances require `derivation_record.capability_invoked:
      "semantic_mediation"` on the envelope — a value neither constituent call's own
      `build_derivation_record(...)` call site ever produces (`sgsl/service.py` pins each to its own
      capability name). An earlier draft's "derivation_record comes from query_governance" mapping
      would have carried `"query_governance"` through instead, silently failing WS3(b1)'s
      byte-identical parity check against both oracles. This is an EXEC-level wiring contradiction,
      not an architectural problem (human-confirmed): `build_derivation_record` already accepts an
      arbitrary `capability_invoked` string, so no edit to `sgsl/derivation.py` is required and
      DEC-096-1's zero-edits containment is unaffected.
    impact_on_scope: "corrects a field-mapping error that would have broken WS3's own parity proof; zero new code surface, zero edit to existing modules"
    verification: cited

  - decision_id: DEC-096-10
    resolves: "Whether the graph sidecar itself belongs in this build's containment hash set — round-4 devil's-advocate finding (containment gap)."
    decision_statement: >
      Yes. `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml`
      (resolved via `validate_graph.SIDECAR_PATH`) is added as a THIRTEENTH file to
      `containment-baseline`/`containment-comparison`, alongside the twelve pre-existing code files.
    rationale: >
      The four-line invariant this whole arc is built on names THE GRAPH, not merely the code that
      reads it, as static authority. As originally drafted, `containment-comparison` would report a
      clean `diff` exit 0 even if the sidecar itself were edited during this build's window — a real
      gap in what "the build's entire containment promise made mechanically checkable" actually
      covers. The separate `check_constitutional_change_control.py` machinery is complementary to,
      never a substitute for, this build's own before/after proof (human-confirmed) — this EXEC does
      not invoke that gate, so it cannot be assumed to cover this build's own containment window.
    impact_on_scope: "strengthens an existing containment gate; adds one file to two already-existing hash commands, no new gate, no new workstream"
    verification: cited

  - decision_id: DEC-096-11
    resolves: >
      How the envelope's `control_coverage` field is sourced — round-5 (independent external
      devil's-advocate audit) finding: neither `QueryGovernanceResult` nor `EvaluateSeamResult`
      exposes `control_coverage` as a returned field, though it is REQUIRED on both
      `SemanticMediationResult` and the ratified schema.
    decision_statement: >
      The assembler reconstructs `control_coverage` by filtering `evaluate_seam(...).findings` for
      entries whose `source == "control_coverage"` and collecting each entry's `.detail` field, in
      original list order. This is never a new lookup and never reaches into `steward_report`
      internals — it reads only the already-returned, already-typed `EvaluateSeamResult.findings`
      list `evaluate_seam` (WS2) already produces.
    rationale: >
      Grep-and-read verification of `sgsl/contract.py` confirmed `control_coverage` is absent from
      both constituent dataclasses; grep-and-read verification of `sgsl/service.py:74-105`
      (`_control_coverage_findings`) confirmed `Finding.detail=entry` is set to the verbatim source
      `control_coverage[]` entry, unconditionally, for every entry, in original order — so the
      reconstruction is provably byte-identical to the original list, not an approximation. The two
      alternatives considered and rejected: (a) an assembler-internal call into
      `steward_report.build_control_coverage` directly, which would reach around the ratified
      `sgsl.service`/`sgsl.evidence` public surface into implementation internals — the same
      containment violation DEC-096-2's rationale already named for a different field, extended here
      by the same logic; (b) leaving `control_coverage` as an undocumented implementer judgment call,
      which is exactly the class of silent scope/interpretation drift DEC-096-1 through DEC-096-10
      exist to close off.
    impact_on_scope: "closes a wiring gap in WS1's own field-mapping plan; zero new lookup, zero edit to any existing module, no scope change"
    verification: cited

  - decision_id: DEC-096-12
    resolves: >
      Whether WS3's proof that a fail-closed `internal_failure` result still validates against the
      ratified schema (DEC-096-7) must actually be exercised by a constructed negative fixture, or
      may remain conditional — round-5 finding: the prior WS3(a) wording ("if that path is exercised
      by a constructed negative fixture") made this optional, so GATE_COMPLETION could pass without
      directive §7's fail-closed requirement ever having run once.
    decision_statement: >
      WS3 MUST construct at least one negative fixture that drives `semantic_mediation(...)` into the
      `internal_failure` `GovernedState` and MUST assert that result validates against
      `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` with zero `jsonschema.Draft202012Validator` errors — not
      merely permit this as one possible outcome of the e3 happy-path proof. Round-6 addition (self
      re-audit closed an uncited-mechanism gap in this decision's own first draft): the fixture is
      constructed by monkeypatching `steward_report._read_governance_binding` to raise
      `StewardReportError`, mirroring the already-proven `test_sgsl_parity.py:685-693` pattern. That
      one function is called internally by both `evaluate_seam` and `query_governance` (via
      `build_ruling`), so a single patch point drives the whole assembled envelope into
      `internal_failure` — no second graph file, no scratchpad graph, no violation of WS3's own
      "never a mock" framing for the SEPARATE parity proof.
    rationale: >
      DEC-096-7 already decided that the SAME schema validation wired for the success path must run
      over the fail-closed path, and framed skipping it as a directive §13 stop condition rather than
      an acceptable gap. A conditional test clause ("if... exercised") does not enforce that decision
      — it merely permits it to be checked, which is not the same claim as "checked." Making the
      negative fixture mandatory closes the gap between what DEC-096-7 requires and what WS3 as
      previously worded actually guaranteed would run. Citing the exact monkeypatch precedent (rather
      than leaving "construct a negative fixture" unmechanized) closes a feasibility question a
      careful implementer would otherwise have had to re-derive from scratch, and pre-empts a false
      reading in which the mandate seems to contradict WS3's own "real live e3 graph data" framing.
    impact_on_scope: "tightens an existing test obligation (DEC-096-7) to be mandatory rather than conditional, and names its exact construction mechanism; no new gate, no new workstream"
    verification: cited

  - decision_id: DEC-096-13
    resolves: >
      Where ratified-schema acquisition belongs. WS3's first execution surfaced a FAIL in
      `test_sgsl_parity.py` AC-5 ("zero writes / no authoritative_site invention / fail-typed
      scope"): `assembler.py contains a write/mutation call site: 'open('`. Cause was
      `sgsl/assembler.py:181` — `_RATIFIED_SCHEMA_PATH.open("r", encoding="utf-8")`, the schema read
      WS2 needs for directive §5 item 9. AC-5 substring-scans every `sgsl/*.py` for `open(` and
      cannot distinguish a read from a write. Verified pre-existing and independent of WS3 (parity
      still exits 1 with the new test file removed from the tree; AC-5 scans only `sgsl/*.py`).
    decision_statement: >
      Schema acquisition is INFRASTRUCTURE, not SGSL semantics. `sgsl/*.py` SHALL perform no direct
      filesystem I/O. Ratified-schema loading SHALL be delegated to a top-level infrastructure
      adapter — `tools/organism-graph/load_semantic_mediation_schema.py`, added to this build's
      authorized new-file footprint (two files -> three) and to WS2's `outputs` — and the assembler
      consumes the compiled validator through that adapter without reinterpreting the schema. The
      assembler retains the REQUIREMENT to validate before returning (directive §5 item 9 /
      DEC-096-7); it gives up only the knowledge of where the contract lives on disk. AC-5 is NOT
      weakened, and the `open(` call is NOT disguised.
    rationale: >
      AC-5 had historically encoded two invariants at once: its STATED one ("SGSL performs no
      writes / mutation") and an accidental but real one ("`sgsl/*.py` performs no direct filesystem
      I/O"). Lane 1 never had to distinguish them because all file acquisition lived behind
      infrastructure siblings — `sgsl/service.py` obtains its graph via `from load_graph import
      load_graph` and never opens the sidecar itself, a posture `test_sgsl_parity.py`'s own AC-8
      import allowlist ratifies by listing `load_graph` as a permitted `service.py` import. The
      assembler is the first SGSL component to cross that line directly, so AC-5 was not misfiring
      on a blunt pattern: it surfaced a legitimate architectural distinction that had previously
      been invisible. The tempting quick fix — swapping `.open("r")` for `read_text(`, which is
      deliberately absent from AC-5's forbidden list while `write_text(`/`write_bytes(` are present
      — was REJECTED: it clears the scan while leaving the crossing intact, satisfying the letter of
      a guard whose substance is the thing being crossed. Amending AC-5 was likewise rejected and is
      in any case unavailable: `test_sgsl_parity.py` is containment-hashed file #11, so editing it
      would fail `containment-comparison` and constitutes a governance act requiring a directive
      amendment. The boundary preserved is `SGSL semantic computation` != `artifact acquisition`,
      which matters most immediately BEFORE Lane 2 begins consuming this contract (directive §9): a
      Lane 2 caller must never trigger a semantic call whose implementation quietly reaches into
      repository paths of its own devising. Reuse was checked before building, as required: the YAML
      read itself is NOT reimplemented — the adapter delegates to `validate_graph.load_yaml`, the
      loader four existing modules already share, verified behaviourally identical to the
      `yaml.safe_load` the first implementation used (both parse this schema to an equal dict). Only
      the path constant and the compiled-validator construction are new, and neither had an existing
      home: `validate_graph.DELIVERABLES_DIR` resolves to the `agentic-harness/40-deliverables/`
      tree while this schema lives under the separate `SGSL/40-deliverables/` tree, and both
      `validate_graph.py` and `steward_report.py` — where such a constant would otherwise belong —
      are containment-frozen for this build.
    impact_on_scope: >
      Adds ONE new file to the authorized footprint (recorded here rather than patched silently,
      since `containment-comparison`'s success criteria state the footprint explicitly). Zero edits
      to any of the thirteen containment-hashed files; `containment-comparison` still exits 0. No
      change to the assembler's public signature, its field mapping, or any parity target. WS3 gains
      proof group (f), which asserts the invariant package-wide and is deliberately STRICTER than
      AC-5 (it also forbids `read_text(`/`read_bytes(`); verified non-vacuous by probe — a planted
      `read_text()` call inside `sgsl/` trips (f)(i) while AC-5 still reports 11/11 GREEN.
    verification: cited

  - decision_id: DEC-096-14
    resolves: >
      An artifact-hygiene discrepancy observed while implementing DEC-096-13, recorded rather than
      fixed: the RATIFIED `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` carries `$id:
      "SEMANTIC-MEDIATION-SCHEMA-v0.candidate"` — the ratified contract still self-identifies as a
      candidate.
    decision_statement: >
      NOT fixed by this build. EXEC-096 lists the schema as a never-edited external dependency, and
      correcting a ratified contract's own `$id` is a governance act (it would alter an artifact
      Gate H9 ratified and re-ratified), not an EXEC-level wiring fix. Recorded here and surfaced at
      GATE_COMPLETION as an observation for the human authority. Consequence for this build:
      `load_semantic_mediation_schema.SEMANTIC_MEDIATION_SCHEMA_NAME` is a literal filename string
      rather than the schema's own `$id`, because using `$id` would misreport the ratified contract
      as a candidate one in assembler error messages.
    rationale: >
      Directive §13's own closing principle — a gap between what is required and what may lawfully
      be produced is an architectural finding returned to governance, never something this EXEC
      silently resolves on its own authority. The discrepancy is cosmetic in effect (nothing in this
      build or Lane 1 dispatches on `$id`) but touching a ratified artifact to fix a cosmetic defect
      is exactly the kind of quiet scope enlargement directive §12 and DEC-096-1's containment exist
      to prevent.
    impact_on_scope: none
    verification: cited

risks:

  - risk: >
      A round-2 draft of this EXEC-SPEC had DEC-096-6 unilaterally narrow the directive's own
      §10/§14 "semantic parity with Lane 1 oracle" success criterion, without the directive itself
      saying so — a governance-layering defect independent of whether the narrowing was correct.
    mitigation: >
      Resolved at the correct layer, not inside this EXEC: the directive itself now carries an
      "Addendum (2026-08-31) — Semantic Parity Scope Clarification," decided by the human authority
      for this arc, defining "semantic parity" as live-derivable-fact parity and confirming the four
      judgment-tier fields are excluded and lawfully null. DEC-096-6 (revised a second time) now
      cites that addendum as its authority. GATE_COMPLETION's sign-off remains directive §15's exact
      completion claim, unchanged by the addendum.

  - risk: >
      Directive §13 names concrete stop conditions (schema cannot represent a lawful result; a
      required field can only be populated through new judgment; evidence/provenance would have to
      be fabricated). Unlike EXEC-095, which discovered comparable gaps mid-build and treated them
      as findings, this EXEC's workstreams are scoped tightly enough that none of these SHOULD fire
      — but if one does during WS1-WS3, there is no workstream in this EXEC authorized to widen
      scope in response.
    mitigation: >
      GATE_COMPLETION's own success criteria explicitly name this: any directive §13 condition
      firing means the gate does not pass, and the correct next step is a governance finding
      returned for a new directive/decision — never an in-flight scope expansion of this EXEC. This
      mirrors directive §13's own closing line ("Any of these is an architectural finding, not
      permission to enlarge the assembler") verbatim.

  - risk: >
      Neither this EXEC-SPEC nor the assembler directive it is generated from has been committed to
      git at generation time (consistent with this worktree's ordinary in-progress-session pattern
      for EXEC-094/EXEC-095's own uncommitted upstream artifacts at their own generation time).
    mitigation: >
      Flagged for the human at Phase 1's approval point, same posture EXEC-095 already recorded for
      its own sibling risk — not treated as a ratification-integrity defect, since there is no
      internal contradiction in the directive's own status line.

  - risk: >
      An independent round-4 devil's-advocate audit, run against the live repo rather than this
      document's own narrative, found three P0-level contradictions the first three rounds missed:
      (1) DEC-096-6's "only four fields differ between the checked-in instances" claim was false —
      `status`/`human_decision_requirement` also differ, verified by a fresh direct diff no prior
      round had re-run after later revisions; (2) WS1's `get_evidence` call plan contradicted the
      ratified schema's own `evidence` field description and both checked-in examples; (3) WS1's
      "derivation_record comes from query_governance" mapping would carry the wrong
      `capability_invoked` value, breaking WS3's own byte-identical parity proof against both
      oracles. A fourth, separate gap was also found: `containment-baseline`/`containment-comparison`
      never hashed the graph sidecar itself — the actual static-authority data artifact, as distinct
      from the code that reads it.
    mitigation: >
      All four human-confirmed and fixed in this EXEC-SPEC before WS1 dispatch: DEC-096-6 revised a
      third time (WS3(b) split into two groups, corrected against a fresh diff); DEC-096-8 removes
      `get_evidence` from v0 scope; DEC-096-9 has the assembler construct its own `DerivationRecord`
      with `capability_invoked: "semantic_mediation"`; DEC-096-10 adds the graph sidecar as a
      thirteenth containment-hashed file. None required re-scoping the assembler or a further
      directive amendment — all four are corrections to what this EXEC-SPEC claims about itself,
      catchable before a single line of `assembler.py` is written. The meta-lesson this round
      surfaces: a claim verified once (round 2's original diff) was cited, not re-checked, across two
      subsequent revisions of the surrounding text — the same "test suite that only checks itself
      against itself" blind spot this arc's own Lane 1 build already taught (see
      `agentic-harness-authority`'s reference notes on Lane 1's four self-caught defects).

  - risk: >
      An independent, EXTERNAL devil's-advocate audit (the `devils-advocate` skill, run 2026-09-01
      against the live `sgsl/contract.py` dataclass definitions and `sgsl/service.py`'s actual return
      statements, not against this document's own prose) found a defect none of the first four
      self-review rounds caught: WS1's field-mapping plan named a source for every
      `SemanticMediationResult` field except `control_coverage` — a REQUIRED property on both the
      dataclass and the ratified schema — because neither `QueryGovernanceResult` nor
      `EvaluateSeamResult` actually exposes it as a field (it is computed and discarded inside
      `evaluate_seam`'s function body). A second, smaller gap was found in the test plan: WS3(a)'s
      fail-closed schema-validation proof (DEC-096-7) was worded as conditional ("if... exercised"),
      so GATE_COMPLETION could pass without that directive-§7 requirement ever running.
    mitigation: >
      Both human-confirmed and fixed in this EXEC-SPEC before WS1 dispatch (round 5, see header):
      DEC-096-11 (new) names the exact, containment-conformant `control_coverage` reconstruction
      (filter `evaluate_seam(...).findings` for `source == "control_coverage"`, collect `.detail` in
      order — provably byte-identical to the source list, verified against `sgsl/service.py:95-104`);
      DEC-096-12 (new) makes the fail-closed negative-fixture proof mandatory rather than conditional.
      Neither required re-scoping the assembler. The meta-lesson this round adds to round 4's own: the
      first four rounds each verified claims made ABOUT the two oracle files and about field VALUES:
      none checked whether the constituent TYPES WS1 is scoped to call actually expose every field
      the target type needs — a different axis of verification than any prior round ran, and exactly
      the axis an external, code-grounded review (rather than a spec-only re-read) is positioned to
      catch.

  - risk: >
      WS3's first EXECUTION (not another review round) surfaced what six prior review rounds could
      not: a `test_sgsl_parity.py` AC-5 failure whose real cause was architectural — `assembler.py`
      had become the first `sgsl/*.py` module to perform filesystem I/O. The available quick fix
      (swap `.open("r")` for `read_text(`, which AC-5 does not forbid) would have turned a green
      gate into false evidence of conformance, since AC-5's stated invariant and its accidental
      implementation invariant had been indistinguishable throughout Lane 1.
    mitigation: >
      Dispositioned by the human authority for this arc as a P0 boundary correction, NOT a Lane 1
      redesign and NOT a scan appeasement: DEC-096-13 moves schema acquisition behind the
      `load_semantic_mediation_schema` infrastructure adapter, mirroring the existing
      `load_graph.py` posture; AC-5 is left unweakened and the `open(` call is not disguised. The
      footprint amendment (two new files -> three) is recorded on the record rather than patched
      silently. WS3 gains proof group (f), asserting the stronger invariant package-wide and
      verified non-vacuous by probe. The meta-lesson this round adds to rounds 4 and 5: rounds 1-6
      were all REVIEWS OF DOCUMENTS AND CODE; this defect only became visible when the gate suite
      was actually RUN against the built artifact. Adversarial reading has a floor that execution
      does not.
---
