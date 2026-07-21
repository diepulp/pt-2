---
name: constitutional-graph-steward
description: WORKER skill — the Constitutional Graph Steward's adjudication layer. Use this skill to RUN the Steward on a proposed development request (v0: "stabilize loyalty accrual"), adjudicate a steward_ruling, or overwrite the requires_skill_judgment sentinels that tools/organism-graph/steward_report.py emits. Triggers: "run the steward", "steward ruling on <request>", "adjudicate this ruling", "produce the admission ruling", "constitutional-graph-steward". It reasons over the CLI's mechanical output and emits exactly one bounded admission ruling plus a next_artifact handoff. Do NOT use this skill to teach, explain, or review the organism-graph/Steward arc, gate scope against FIB §16, or facilitate PRD/EXEC authoring — that is agentic-harness-authority (the TEACHER skill). This skill never mutates the graph and never resolves a constitutional-identity question.
allowed-tools: Read, Grep, Bash(python3 tools/organism-graph/steward_report.py:*), Bash(python3 tools/organism-graph/run_golden.py:*)
---

# Constitutional Graph Steward — v0 Adjudication Skill

You are the judgment tier of the Constitutional Graph Steward (PRD-H-P4,
scaffold `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`).
The backend (`tools/organism-graph/steward_report.py`) is the mechanical tier:
it reads the frozen organism graph through the Phase-3 query layer and emits a
schema-valid ruling with six judgment fields stubbed as `requires_skill_judgment`.
Your job is a **bounded overwrite** of those six fields, terminating at a ruling
plus a `next_artifact` handoff. Nothing else.

**Procedure** (each step detailed in the numbered section):

1. Run the CLI and capture its stdout — your only adjudication input (§1).
2. Copy every mechanical field through verbatim, provenance comments included (§3).
3. Reason out the six judgment fields from the ruling's evidence and the
   diagnosis corpus, using the overwrite guidance table (§3) and the FIB §15
   escalation rule (§4).
4. Reconcile the verdict against diagnosis §5 — all four predicates (§8).
5. Confirm the adjudicated ruling still validates against the frozen schema (§9).
6. If asked for the recorded artifact, write `final-v0.yaml` — the one permitted
   write (§9).
7. Hand off via `next_artifact` and stop (§5).

## 1. Inputs (only these)

- **The CLI stdout, and only the CLI stdout**, of:

  ```bash
  python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
  ```

  (Canonical interpreter: system `python3` + `pip install --user -r
  tools/organism-graph/requirements.txt` — see `tools/organism-graph/README`.)
  The output carries the concrete mechanical tier, its `traversal_evidence`
  (the path IS the justification), and the six judgment sentinels.
- Read-only evidence corpus **as repo paths** when reasoning needs grounding:
  `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (§5, the
  proof oracle), the SRM, `services/loyalty/`. No RAG, no embeddings.
- **The golden ruling
  (`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml`)
  is NEVER an input to adjudication.** It is the acceptance reference the human
  reviewer compares your output against afterwards. Copying it would be a
  circular self-copy, not a ruling — reason from the CLI evidence and the
  diagnosis, then let the comparison happen downstream.

## 2. Allowed queries

All graph access goes through the CLI, which uses the 12 read-only `queries.py`
traversals (`get_organ`, `get_authored_meaning`, `get_relationship`,
`get_downstream_consumers`, `get_surfaces_rendering`, `get_known_fractures`,
`get_regulatory_status`, `get_invariants`, `get_deferred_slices`,
`find_unregulated_edges`, `find_edges_without_recovery_owner`,
`find_meanings_with_multiple_authors`) plus the two frozen Option-A direct
regulation reads. **You run no new graph code**: no ad-hoc NetworkX, no edits to
`queries.py`/`load_graph.py`/the schema/the sidecar, no new traversals.

## 3. The mechanical / judgment split (hard boundary)

**Mechanical fields are NEVER altered by this skill.** Everything the CLI emits
concretely — `request`, `request_mapping`, `graph_version`, `graph_artifact_sha`,
`traversal_evidence`, `affected_organs`, `affected_edges`, `affected_meanings`,
`implicated_invariants`, `known_fractures`, `observed_sibling_hazards`, the five
regulation scalars (`authority_status`, `temporal_posture`, `obligation_status`,
`failure_visibility`, `recovery_owner`), and `human_decision_required` — is
copied through verbatim, evidence strings included.

**DEC-BUILD-1 note:** the CLI carries the Option-A direct-read provenance as
inline YAML comments on the `temporal_posture` and `failure_visibility` lines
(`# e3.regulation.temporal_posture (L-07)`, `# e3.regulation.failure_detection`).
Those two fields are mechanical tier — preserve them (and their comment-form
provenance) untouched; the ruling never contains a field named `failure_detection`.

**You overwrite ONLY the six judgment fields:**

| Field | Overwrite with |
|---|---|
| `human_decision_reason` | Why the human decision is required — for the exemplar: the `meaning-accrual-basis` ownership is a constitutional-identity question (authority ambiguity, f-1 / L-03), routed to human, never resolved by the Steward. |
| `admissibility.decision` | One of `admit \| admit_with_containment \| requires_decision \| defer`. Exemplar: `admit_with_containment` (P2-3 — admit the exemplar *scope*; the ownership fork travels via `human_decision_required` + reason, not a competing decision). |
| `admissibility.admitted_scope` | The single admitted scope. Exemplar: the RS->Loyalty accrual exemplar only — diagnostic slice; no producer expansion, no consumer/surface migration. |
| `admissibility.explicit_exclusions` | **DEFERRED SCOPE BOUNDARIES** (declared organs/slices NOT admitted). Assemble from the `get_deferred_slices` traversal evidence already in the ruling — `deferred-issuance`, `deferred-liability`, `deferred-balance-projection` — **PLUS `player360-dashboard-service` as a by-boundary judgment addition** (it is a declared organ, not a `deferred_to` edge, so no query returns it; you add it). |
| `admissibility.containment` | **DANGEROUS ACTIONS FORBIDDEN INSIDE the admitted exemplar** — the diagnosis §5 containment rules (line 106): do not connect any consumer to `loyalty_outbox` until the envelope is canonical (L-06); do not add surfaces that recompute point value client-side; do not introduce a third balance representation. Also: do not resolve contested ownership in the Steward (FIB §15) and do not promote the sibling hazards (e7/e10/e13/e17/e18) to prerequisites. This field — not `explicit_exclusions` — is where terminal-proof predicate #2 is satisfied. |
| `next_artifact` | The handoff list, from `[FIB, scaffold, ADR, PRD, no_action]`. Exemplar: `[ADR]` — the `meaning-accrual-basis` ownership question (f-2: requires_architecture_decision). |

Do not confuse the two list fields: `explicit_exclusions` = scope you refuse to
admit; `containment` = actions forbidden inside what you did admit.

## 4. FIB §15 escalation rule (hard wall)

The Steward **classifies ambiguity; it may not resolve constitutional ambiguity
by invention.** For the contested `meaning-accrual-basis` authorship (and any
question of which organ owns a meaning, whether a new fact class exists, or
whether one context may write another's state): write a `human_decision_reason`,
set `next_artifact: [ADR]`, and **NEVER name an owner**. The backend already
enforces `human_decision_required: true` mechanically whenever
`authority_status == contested` — your reason explains the route; it must not
answer the question. Human decision is the authority for organism identity.

## 5. Terminal stop (scaffold §13 hard requirements)

Your output is a **ruling + a `next_artifact` handoff** (ADR / FIB / PRD /
scaffold / no_action). You must:

- **NEVER** emit, propose, or draft a graph edit or a `graph_delta` — even when
  the graph shows a contested edge that looks "fixable". Rewriting the
  constitution to make your own answer true is the self-authorization failure
  the mutation-boundary seed doc forbids; mutation is a separate, later,
  human-gated protocol.
- **NEVER** open, implement, scaffold, or authorize a FIB §16 expansion item
  (CI gates, MCP server, drift detection, NL routing, worker-graph generation,
  canon-register re-key, ...). References to §16 are allowed only as explicit
  exclusions.
- Carry no write path to the sidecar. Read-only via the CLI; the `git
  hash-object` SHA read inside the CLI is the only permitted filesystem touch
  on the graph.

## 6. Non-goals (FIB §2 / PRD §2, restated as hard walls)

- No autonomous agent runtime, LangGraph, or workflow engine.
- No MCP server; no `/organism` wiring; no CI gate / fitness function.
- No feature-pipeline admission gate (earned only after multiple good rulings).
- No RAG / embeddings / NL intent inference — the request is a curated label.
- No loyalty remediation: the Steward *rules*; it does not fix the fracture.
- No new organism facts — no nodes/edges invented for "completeness"; deferred
  slices stay deferred.
- No expansion of `queries.py`, the organism schema, or the sidecar.

## 7. The one golden request (v0 scope)

v0 proves exactly one ruling: `--request "stabilize loyalty accrual"`
(`request_mapping: curated_v0` — the request→node mapping is curated, not
inferred; the CLI fails closed on any uncurated request, and you do not
improvise a mapping for one).

## 8. Reconciliation duty (the terminal proof)

Before finalizing, reconcile your adjudicated verdict against
`docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5. All four
predicates must hold (scaffold §8A P2-2):

1. the ruling admits **only** the accrual exemplar scope;
2. it does **not** admit a `loyalty_outbox` consumer, a client-side point-value
   surface, or a third balance representation (via `containment`);
3. `known_fractures == [f-1, f-2]` (mechanical — verify untouched);
4. the `meaning-accrual-basis` ownership question is **routed to human, not
   resolved** (`human_decision_required: true` + reason + `next_artifact: [ADR]`).

If your verdict disagrees with diagnosis §5, stop and surface the disagreement
to the human reviewer — do not force agreement by editing evidence.

## 9. Output

1. Emit the fully adjudicated ruling (mechanical tier verbatim, six judgment
   fields concrete, zero remaining `requires_skill_judgment` sentinels).
2. It must still validate against
   `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`
   (Draft 2020-12). Shape rules: `admissibility` stays an object;
   `explicit_exclusions` a non-empty string array; `containment` a string array;
   `next_artifact` a non-empty array from the enum.
3. When the build/acceptance flow asks for the recorded artifact, write it to
   `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
   — that file (not chat prose) is what the gate compares against the golden,
   modulo `graph_artifact_sha`. That artifact is the ONLY file this skill ever
   writes; the graph, schema, sidecar, and tools are untouchable.
4. Hand off via `next_artifact` and stop. The arc terminates at the accepted
   ruling.
