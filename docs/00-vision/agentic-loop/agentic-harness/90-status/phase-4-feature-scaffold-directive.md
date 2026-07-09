pause Phase 4 and produce a feature scaffold first. The architecture question is real:

What are we building now?

Current answer should be:

A Constitutional Graph Steward skill v0,
not a full autonomous agent,
not a graph platform,
not feature-pipeline integration yet.

The project docs already support that framing. The FIB defines the Steward as a meta-skill whose responsibility is to preserve the organism-level constitution before specialized workers are delegated. It explicitly says it should sit above feature workers, ADR writers, PRD writers, auditors, and implementation agents, not replace them. The Feature Intake Brief rules also say the intake/scaffold layer exists to freeze intent before the pipeline expands it, and downstream work must not add infrastructure outside the containment loop without amendment.

Recommended packaging: Skill first

I would package Phase 4 as:

artifact_to_build:
  name: constitutional-graph-steward-skill-v0
  type: harness_skill
  runtime_posture: manual_invocation
  graph_access: read_only
  traversal_engine: NetworkX-backed local query layer
  output: stewardship_admission_ruling

This is the least risky structure because it matches the original intent: an agentic harness skill that consults the organism graph and produces a high-level ruling. It does not yet need autonomous state, scheduling, memory, CI integration, MCP, or feature-pipeline hooks.

The FIB’s first principle is exactly this: no feature should be developed from desired behavior alone; it should first be interpreted as a proposed mutation to the organism graph, checked for affected organs and authority posture, and then routed through an admissibility ruling.

Packaging options
option_1_skill:
  name: Constitutional Graph Steward Skill
  recommendation: choose_now
  shape:
    - skill instructions
    - required inputs
    - allowed graph queries
    - ruling schema
    - non-goals
    - one golden proof request
  pros:
    - matches original intent
    - small
    - no new runtime
    - easy to audit
    - can be manually invoked
    - does not pretend to be autonomous
  cons:
    - depends on human/session orchestration
    - no persistent agent state yet
  verdict: best_phase_4_target
option_2_cli_reporter:
  name: Graph Query CLI / Report Generator
  recommendation: useful_support_tool_only
  shape:
    - Python command
    - loads sidecar
    - runs fixed queries
    - emits markdown/yaml report
  pros:
    - deterministic
    - easy to test
    - good for NetworkX proof
  cons:
    - not an agent
    - cannot interpret feature intent by itself
  verdict: keep_as_skill_backend
option_3_agent:
  name: Constitutional Graph Steward Agent
  recommendation: defer
  shape:
    - persistent agent process
    - graph access
    - tool routing
    - maybe human-in-loop decisions
    - eventually delegates PRD/ADR/EXEC workers
  pros:
    - closer to long-term vision
    - can coordinate multiple workers later
  cons:
    - too much architecture now
    - requires state, runtime, permissions, failure modes
    - risks platform bootstrap drift
  verdict: not_phase_4
option_4_feature_pipeline_gate:
  name: Organism Admission Gate
  recommendation: defer_until_skill_proven
  shape:
    - feature pipeline pre-FIB or pre-scaffold gate
    - every feature gets graph interpretation before PRD
  pros:
    - very powerful once mature
    - prevents feature-first drift system-wide
  cons:
    - too invasive now
    - requires confidence in Steward outputs
    - can block development prematurely
  verdict: future_after_multiple_good_rulings
option_5_mcp_or_service:
  name: Graph Steward Service / MCP Server
  recommendation: explicitly_not_now
  shape:
    - server process
    - graph API
    - external tool access
  pros:
    - reusable by agents
  cons:
    - infrastructure before proof
    - new operational surface
    - not needed for one ruling
  verdict: expansion_gate_only
What the feature scaffold should say

The scaffold should be blunt:

feature_name: Constitutional Graph Steward Skill v0

intent: >
  Package the existing organism graph traversal capability as a manual
  harness skill that can answer one high-level organism question and produce
  a bounded stewardship admission ruling.

primary_actor: human_architect_or_agentic_session_lead

trigger_event: >
  A proposed development request appears likely to touch cross-context meaning,
  authority, temporal posture, or regulatory obligations.

positive_boundary:
  - user/requester provides a proposed change
  - skill identifies affected organism graph nodes and edges
  - skill queries read-only graph/traversal outputs
  - skill classifies implicated organs, meanings, invariants, fractures
  - skill emits an admission ruling
  - skill names admitted scope and explicit exclusions
GitNexus posture:
status: existing implementation overlay
phase_4_use: anchored read-only evidence
authority_boundary: non-authoritative
expansion_deferred:
- drift detection
- CI enforcement
- topology reconciliation
Non-goals for the scaffold
non_goals:
  - no autonomous agent runtime
  - no LangGraph/workflow runtime
  - no MCP server
  - no CI gate
  - no feature-pipeline integration
  - no graph mutation
  - no canon-register re-key
  - no RAG
  - no loyalty remediation
  - no new organism facts

These non-goals matter because the FIB already warns about platform bootstrap drift: useful infrastructure like CI gates, overlays, MCP wrappers, and skill wiring can collectively pull the work into “build the graph harness” before one useful ruling exists.

Phase 4 should build this, and only this
phase_4_deliverables:
  - docs/00-constitution/STEWARD-SKILL-SCAFFOLD-v0.md
  - .claude/skills/constitutional-graph-steward/SKILL.md
  - docs/00-constitution/STEWARD-RULING-SCHEMA-v0.yaml
  - docs/00-constitution/examples/steward-ruling-loyalty-accrual-v0.yaml

The skill can call or instruct use of the existing graph traversal tooling, but it should not expand the tooling itself unless the scaffold explicitly admits that as required.

Recommended ruling shape
steward_ruling:
  request:
  graph_version:
  traversal_evidence:
  affected_organs:
  affected_edges:
  affected_meanings:
  implicated_invariants:
  known_fractures:
  authority_status:
  temporal_posture:
  obligation_status:
  failure_visibility:
  recovery_owner:
  admissibility:
    decision: admit | admit_with_containment | requires_decision | defer
    admitted_scope:
    explicit_exclusions:
  next_artifact:
    - FIB
    - scaffold
    - ADR
    - PRD
    - no_action
My recommendation

Proceed with a feature scaffold for “Constitutional Graph Steward Skill v0.”

Do not frame Phase 4 as “build the agent.” Frame it as:

Package graph-informed stewardship as a manually invoked skill.
Prove it can produce one useful admission ruling.
Defer autonomous agent architecture until the skill earns it.

That preserves the original intent while re-entering the pipeline discipline cleanly.