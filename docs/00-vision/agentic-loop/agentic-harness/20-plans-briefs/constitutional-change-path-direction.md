# Constitutional Change-Path Direction — Phase-4 Exit Seed

**ID:** `ORG-GRAPH-CONSTITUTIONAL-CHANGE-PATH-DIRECTION-001`
**Status:** Direction note — seeds the deferred `constitutional_graph_delta_protocol` (ledger §4). **Not an admitted phase;** requires its own directive before any phase opens.
**Role:** answers *how accepted rulings become graph mutations* — the question Phase 4 must **surface, not solve**. Boundary fixed in `../../../../01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md` §13.
**Caveat:** the illustrative `graph_delta` below uses pre-ALIGN-001 temporal names (`supersedes`/`invalidates`/`valid_from`); the real protocol must use the frozen schema's `asserted_at / valid_from / valid_to / superseded_by`. See scaffold §13 flags 1–4.

---

The Steward must not mutate the graph because the Steward is an admission/ruling consumer, not the constitutional author. The brief states that Phase 4 reads through queries.py / load_graph.py, emits YAML/markdown, and performs no graph mutation.

The thing that mutates the graph should be a separate constitutional change path, probably owned by the feature pipeline after human approval.

A clean model is:

constitutional_graph_change_flow:
  1_feature_request:
    actor: human/product/architect
    output: feature_intent_or_problem_statement

  2_steward_ruling:
    actor: Steward
    role: read-only admission reasoner
    output:
      - admit
      - admit_with_containment
      - requires_decision
      - defer
    may_do:
      - classify fractures
      - identify affected organs
      - identify unregulated obligations
      - identify missing recovery owners
      - recommend containment
    must_not_do:
      - invent ownership
      - edit organism graph
      - rewrite constitution
      - silently resolve identity conflicts

  3_human_decision:
    actor: human authority / architecture review
    role: constitutional authority
    output:
      - accepted decision
      - rejected decision
      - deferred decision
      - superseding ADR/FIB amendment

  4_graph_delta_authoring:
    actor: pipeline-controlled graph maintainer step
    role: translate accepted human decision into graph_delta
    output:
      - proposed YAML diff
      - evidence links
      - supersession metadata
      - updated golden questions if needed

  5_validation:
    actor: graph validator / CI
    role: prove the graph remains coherent
    output:
      - schema pass
      - referential integrity pass
      - golden questions pass
      - no stale namespace
      - no dropped fracture history

  6_merge:
    actor: human reviewer
    role: accept graph mutation into repo
    output:
      - committed graph update
      - graph_artifact_sha changes

So the graph is mutated by accepted graph deltas, not by the Steward.

The Steward says:

“This feature request touches e3, exposes contested ownership, and may admit only the accrual exemplar under containment.”

The human/pipeline says:

“We accept this decision; now author a graph delta that records the new recovery owner / supersedes the contested edge / updates the canon register.”

That distinction matters because otherwise the Steward becomes a self-authorizing agent. It would classify a constitutional problem and then rewrite the constitution to make its own answer true. That breaks the invariant: no agent owns organism identity.

The likely missing artifact is something like:

graph_delta:
  id: ORG-GRAPH-DELTA-###
  status: proposed | accepted | rejected
  triggered_by:
    steward_ruling: steward-ruling-loyalty-accrual-v0
    human_decision: ADR-0xx or approval record
  mutation_type:
    - add_node
    - add_edge
    - amend_edge
    - supersede_edge
    - invalidate_fracture
    - add_recovery_owner
    - update_regulation_status
  target_ids:
    - e3
    - meaning-accrual-basis
  before:
    recovery_owner: null
    authority_owner: contested
  after:
    recovery_owner: "<human-approved owner>"
    authority_owner: "<human-approved owner>"
  evidence:
    - path/to/ADR.md
    - path/to/diagnosis.md
  temporal:
    valid_from: YYYY-MM-DD
    supersedes: null
    invalidates: null
  validation:
    schema_required: true
    golden_questions_required: true
    traversal_regression_required: true

My recommendation for the feature pipeline:

pipeline_decision:
  steward_report_py:
    mutates_graph: false
    reason: admission consumer only

  graph_mutation_owner:
    should_be: graph_delta_pipeline_step
    gated_by:
      - human approval
      - ADR/FIB amendment when identity changes
      - schema validation
      - golden-question validation
      - preserved history / supersession metadata

  phase_4_scope:
    should_not_build_graph_delta_yet: true
    reason: Phase 4 proves the Steward ruling only

  next_phase_after_acceptance:
    likely_name: constitutional_graph_delta_protocol
    purpose: define how accepted rulings become graph changes

So your intuition is correct: Phase 4 should surface this as the next pipeline question, not solve it inside the Steward. The Steward produces the reasoned ruling. A later, explicitly authorized graph-delta protocol decides how rulings, ADRs, and human decisions mutate the constitutional graph.