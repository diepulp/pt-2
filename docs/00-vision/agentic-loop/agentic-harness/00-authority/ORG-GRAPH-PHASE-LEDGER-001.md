# Phase Ledger — Constitutional Graph Steward Build Sequence

**Ledger ID:** `ORG-GRAPH-PHASE-LEDGER-001`
**Status:** Proposed
**Purpose:** Reconcile the two governing directives into one executable, gated phase sequence so that "v0" has a single unambiguous meaning per phase.
**Governs the execution order of:**

- `ORG-CONSTITUTION-DRAFT-001` — static constitution drafting directive
- `ORG-GRAPH-DIRECTION-ALIGNMENT-001` — static-authority / dynamic-access architecture directive

**Authority posture:** This ledger is *sequencing authority only*. It does not
change constitution content, graph authority rules, or remediation scope. Where
it appears to conflict with either directive on *what* a layer is, the directive
wins; this ledger governs only *when* each layer is built.

---

## 1. Why This Ledger Exists

The two directives are coherent in intent but use the term **"v0"** for three
different scopes:

| Source | "v0" means |
|---|---|
| `ORG-CONSTITUTION-DRAFT-001` §9 | markdown constitution only — no graph, no tooling, no ruling |
| `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §11 | constitution **+** YAML sidecar **+** schema **+** Python loader **+** 8 queries **+** Steward ruling |
| `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §9 | prototype narrowed to a single edge: RatingSlip → Loyalty |

An implementer reading these together hits a contradiction immediately. This
ledger resolves it by declaring: **the alignment directive's §11 list is the
sum of Phases 0–4 below, not a single deliverable.** Each phase has its own
completion gate. No phase begins until the prior phase's gate passes.

---

## 2. Non-Negotiable Sequencing Invariants

```text
1. The markdown constitution is authored and human-ratified BEFORE any
   machine-readable artifact is derived from it.
2. The graph schema is frozen BEFORE any YAML sidecar is written against it.
3. The card→graph mapping is defined BEFORE the YAML sidecar is populated,
   so the two representations cannot silently drift.
4. Traversal tooling is read-only from its first commit.
5. The Steward is built LAST and consumes only ratified, validated artifacts.
6. No phase may back-fill authority into an earlier phase's artifact
   (e.g., the YAML may not introduce an organ the constitution does not name).
```

These invariants are the operational form of the alignment directive's §12
non-negotiable invariant (static authority / dynamic access / consumer Steward /
no agent-owned identity).

---

## 3. Phase Ledger

### Phase 0 — Constitution Markdown

| Field | Value |
|---|---|
| **Governing directive** | `ORG-CONSTITUTION-DRAFT-001` (in full) |
| **Deliverable** | `D3LT-ORGANISM-CONSTITUTION-v0.md` |
| **Scope** | All SRM bounded contexts as organ cards + relationship register + regulatory topology + fracture overlay |
| **Explicitly excluded** | Graph sidecar, Python tooling, Steward ruling, code-topology discovery, remediation (per `ORG-CONSTITUTION-DRAFT-001` §1 Explicit Non-Goals) |
| **Status** | **Ratified — gate passed 2026-07-07** |

**Completion gate (Phase 0):** the gate defined in `ORG-CONSTITUTION-DRAFT-001`
§9, verbatim — every organ card present, all six Zachman interrogatives
addressed, every governance-known cross-context edge carries a relationship
card, temporal posture visible, fractures attached, unknowns explicit, no new
architecture, readable in one sitting.

**Exit requires:** human ratification of the markdown. Phase 1 may not begin
against an unratified draft.

> **Ratified 2026-07-07.** `D3LT-ORGANISM-CONSTITUTION-v0.md` reconciled against
> live SRM v4.27.0 (schema_sha `efd5cd6d…`): 15 services + 2 cross-cutting = 17
> cards verified complete; planned/implemented labels correct; 8 non-organ
> reclassifications grounded in SRM; 8 fractures recorded as findings with no
> remediation. Gate passed. Phase 1 unblocked.

---

### Phase 1 — Freeze Schema + Card→Graph Mapping

| Field | Value |
|---|---|
| **Governing directive** | `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.2, §6 |
| **Deliverables** | `organism.schema.json` (frozen node/edge taxonomy + required fields + confidence/evidence field definitions); a written **card→graph mapping note** defining the deterministic transform from a constitution organ card to graph nodes/edges |
| **Scope** | Definition only — no populated graph yet |
| **Prerequisite** | Phase 0 gate passed and ratified |

**Why this phase exists:** the alignment directive lists candidate node/edge
types as "may include" (illustrative, not normative) and names
`organism.schema.json` as an artifact without defining it. It also leaves the
organ-card shape and the graph node/edge shape as two different structures with
no stated transform. Both must be pinned before any YAML is written, or the two
representations drift — the exact Failure Mode B the alignment directive warns
against.

**Completion gate (Phase 1):**

- node and edge taxonomies are frozen (no "may include" ambiguity remains);
- every field carries a required/optional marker;
- `confidence` (`explicit` / `inferred` / `disputed` / `unknown`) and
  `evidence` fields are defined per `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §6;
- the card→graph mapping is deterministic and reviewed;
- the schema round-trips the worked Loyalty example from
  `ORG-CONSTITUTION-DRAFT-001` §12 without loss.

---

### Phase 2 — YAML Sidecar + Schema Validation

| Field | Value |
|---|---|
| **Governing directive** | `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.2, §5.1, §10 |
| **Deliverables** | `D3LT-ORGANISM-GRAPH-v0.yaml` (full-constitution mirror, derived via the Phase 1 mapping); `tools/organism-graph/validate_graph.py`; `requirements.txt`; `negative-test.yaml` |
| **Scope** | Machine-readable representation of the **already-ratified** constitution — the FULL mirror (17 organs, 22 register edges, §4 regulatory topology, 8 fractures) per ALIGN-001, not the RS→Loyalty slice; no new authority introduced. RS→Loyalty (e3) is the deep exemplar. |
| **Prerequisite** | Phase 1 gate passed |
| **Status** | **Gate passed 2026-07-07** |

**Completion gate (Phase 2):**

- every node/edge in the YAML traces to an organ card or relationship card in
  the ratified markdown (no orphan authority);
- `validate_graph.py` passes against `organism.schema.json`;
- every node/edge carries evidence and confidence;
- the YAML does **not** model tables, DTOs, routes, components, migrations,
  tests, commits, or files (per `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.2).

> **Gate passed 2026-07-07 (ALIGN-001 scope).** `D3LT-ORGANISM-GRAPH-v0.yaml`
> validates GREEN: 47 nodes (1 organism, 9 invariants, 17 organs, 4 mechanisms,
> 2 suborgans, 1 input, exemplar entities, 8 fractures) + 34 edges (all 22
> register edges e1..e22, 10 constitutional with full regulation blocks, +
> structural). Tier A (mirror completeness) and Tier B (RS→Loyalty deep exemplar:
> e3 absent-regulation + null recovery-owner + contested authorship modeled as
> *disputed*) enforced by `validate_graph.py`; FR-4 negative test rejects a
> malformed fixture. **Carried finding for Phase 3:** the mapping-note §1 suborgan
> id rule (`.`→`--`) conflicts with the frozen schema node-id regex (single-hyphen
> only); node ids were conformed to the schema (`table-context-service-tia`). Phase 3
> should reconcile the mapping note or bump the schema, not silently re-diverge.

---

### Phase 3 — Read-Only Traversal Layer

| Field | Value |
|---|---|
| **Governing directive** | `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.3, §10 |
| **Deliverables** | `tools/organism-graph/load_graph.py`, `queries.py` (NetworkX), `golden_questions.yaml`, `run_golden.py` |
| **Scope** | At least the 8 canned queries required by `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §11; read-only |
| **Prerequisite** | Phase 2 gate passed |
| **Status** | **Gate passed 2026-07-07** |

**Completion gate (Phase 3):**

- Python loads the ratified YAML;
- at least 8 of the canned queries in `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.3
  return correct results;
- the layer performs **no** writes to the ratified graph (read-only proven);
- outputs are YAML/markdown reports only.

> **Gate passed 2026-07-07.** `load_graph.py` loads the ratified sidecar through
> the Phase-2 validator (fail-closed: the malformed `negative-test.yaml` is
> refused) into a **frozen** NetworkX `MultiDiGraph` (47 nodes / 34 edges, edges
> keyed by constitutional id). `queries.py` exposes **12** pure traversals, each
> returning `result` + `traversal_evidence` in the §5 machine-consumable shape.
> `run_golden.py` asserts **11/11** golden questions GREEN against the built graph
> (real ids, `must_include` **and** `must_exclude`) — exceeding the ≥8 bar — and
> **proves read-only** (no writers; frozen graph rejects `add_node`; a full query
> sweep leaves node/edge counts unchanged). Two honest limitations held, not faked:
> `get_surfaces_rendering` returns `[]` (no `surface` nodes in v0) and asserts
> nothing. **Carried Phase-2 finding RESOLVED:** the suborgan-id rule was
> reconciled to single-hyphen in `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1/§4 (D-5)
> to match the frozen schema regex — the schema was **not** re-frozen/bumped.
> Phase 4 unblocked.

---

### Phase 4 — Steward Ruling (RatingSlip → Loyalty Prototype)

| Field | Value |
|---|---|
| **Governing directive** | `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §4.4, §9, §11 |
| **Deliverable** | `tools/organism-graph/steward_report.py`; one admission ruling for the RatingSlip → Loyalty accrual fracture, in the §4.4 `steward_ruling` shape |
| **Scope** | The narrow prototype edge only — RatingSlipService organ, LoyaltyService organ, accrual basis, close-time settlement, ledger movement, the known split-brain/settlement fracture, relevant surfaces, regulatory status, deferred slices |
| **Explicitly excluded** | Full Neo4j, full repo ingestion, all bounded contexts, autonomous mutation, graph visualization, LangGraph, full RAG ingestion, automatic PRD/ADR generation, code modification (per `ORG-GRAPH-DIRECTION-ALIGNMENT-001` §9 Out of scope) |
| **Prerequisite** | Phase 3 gate passed |
| **Status** | **Gate passed 2026-07-09 (human terminal-proof accepted)** |

**Completion gate (Phase 4) — equals the alignment directive's §11 completion
criteria, now fully satisfied across Phases 0–4:**

- Steward consumes traversal output;
- Steward produces one admission ruling for the RatingSlip → Loyalty fracture;
- no agent can directly mutate the graph;
- graph deltas require evidence and review (`ORG-GRAPH-DIRECTION-ALIGNMENT-001` §5.2);
- RAG is treated as evidence retrieval, not authority (§7);
- Git/code topology remains an overlay, not the constitution (§8).

> **Gate passed 2026-07-09 — human terminal-proof accepted.** Built via
> `EXEC-H-P4` (WS1–WS5). The Steward is packaged as
> `.claude/skills/constitutional-graph-steward/SKILL.md` (worker skill) over a
> read-only CLI backend `tools/organism-graph/steward_report.py`: the CLI emits
> the **mechanical** tier concrete and the **judgment** tier as
> `requires_skill_judgment` sentinels; the skill overwrites the judgment fields in
> an **independent** run (golden never an input). The recorded ruling
> `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
> (`admit_with_containment`) reconciles with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`
> on all **four terminal predicates**, accepted by human review:
> (1) admits **only** the RS→Loyalty accrual exemplar (edge e3);
> (2) does **not** admit the loyalty_outbox consumer / client-side point value / a
> third balance — all three present in `admissibility.containment`;
> (3) `known_fractures == {f-1, f-2}`;
> (4) contested `meaning-accrual-basis` authorship **routed to a human, not
> resolved** — `next_artifact: [ADR]` ∧ `human_decision_required: true` ∧ **no owner
> named** (FIB §15). Acceptance harness `test_steward_report.py` GREEN 6/6
> (schema-valid · DEC-BUILD-1 provenance comments · mechanical deep-equal vs golden
> modulo `graph_artifact_sha` · terminal-proof predicates structural · read-only
> proof · regression); `run_golden.py` 11/11 GREEN + validator regression GREEN.
>
> **D1 = Option A frozen:** direct e3 regulation-block read, **zero** `queries.py`
> change (decision frozen at PRD time — not re-litigated). **DEC-BUILD-1:** PRD
> Appendix-A's `direct_graph_evidence:` list is honored in **comment form** on the
> `temporal_posture` / `failure_visibility` lines (the frozen ruling schema is
> `additionalProperties: false` and admits no such key; schema amendment was
> inadmissible per EXEC Out-of-Scope). **Known limitations:** `surfaces_at_risk ==
> []` — no `surface` nodes projected in v0; `get_surfaces_rendering` returns `[]`
> and asserts nothing.
>
> **Read-only / no scope creep:** no mutation path built or invoked; no
> `graph_delta` (the skill's recording of `final-v0.yaml` is a separate, intentional
> authoring step, exempt); **no §16 expansion item opened, scaffolded, or
> authorized.** On this acceptance the **FIB §16 expansion gate opens and the arc
> ends.**

---

## 4. Deferred (Post-v0, Explicitly Not Sequenced Here)

These are named in the alignment directive as out of scope for the prototype
and are **not** admitted by this ledger. They require a new directive before
any phase is opened:

- **`constitutional_graph_delta_protocol`** — the machine-readable graph delta
  *mutation* pipeline beyond manual review. **This is the explicit Phase-4 exit
  handoff:** the Steward emits a read-only ruling; a *separate*, human-gated
  protocol (request → ruling → human decision → pipeline-authored `graph_delta` →
  CI validation → human merge) mutates the graph — the Steward never does. Seeded
  by `20-plans-briefs/constitutional-change-path-direction.md` and boundary-fixed
  in `../../../../01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md` §13
  (which also records four design flags: temporal-vocabulary, fracture-history
  preservation, stale-ruling coherence, and the human-authors/pipeline-transcribes
  line). Still requires its own directive before any phase opens;
- implementation-topology overlay / Git Nexus code graph (`ORG-GRAPH-DIRECTION-ALIGNMENT-001` §8);
- full RAG ingestion and contradiction-discovery automation (§7);
- expansion of the graph beyond the RatingSlip → Loyalty prototype to all organs;
- graph visualization, Neo4j, LangGraph runtime.

---

## 5. Ledger State

```yaml
phases:
  phase_0_constitution_markdown:
    status: ratified
    gate: passed
    ratified_on: 2026-07-07
  phase_1_schema_and_mapping:
    status: gate_passed
    gate: passed
    completed_on: 2026-07-07
    deliverables:
      - organism.schema.json (valid Draft 2020-12; taxonomies frozen)
      - ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md (deterministic transform; §12 Loyalty round-trip validated)
  phase_2_yaml_sidecar:
    status: gate_passed
    gate: passed
    completed_on: 2026-07-07
    scope: full_constitution_mirror   # ALIGN-001 (not the RS->Loyalty slice)
    deliverables:
      - D3LT-ORGANISM-GRAPH-v0.yaml (47 nodes / 34 edges; 17 organs, 22 register edges, 8 fractures; validates GREEN)
      - tools/organism-graph/validate_graph.py (schema + referential + evidence-existence + Tier A/B checks)
      - tools/organism-graph/requirements.txt (pyyaml, jsonschema)
      - tools/organism-graph/negative-test.yaml (FR-4 malformed fixture; correctly rejected)
    carried_findings:
      - mapping-note-suborgan-id-rule-vs-schema-regex (single-hyphen conformed; reconcile in Phase 3)
  phase_3_traversal_layer:
    status: gate_passed
    gate: passed
    completed_on: 2026-07-07
    deliverables:
      - tools/organism-graph/load_graph.py (fail-closed loader -> frozen MultiDiGraph, edges keyed by id)
      - tools/organism-graph/queries.py (12 pure traversals; result + traversal_evidence; §5 Phase-4 contract)
      - tools/organism-graph/golden_questions.yaml (11 golden questions; real ids; must_include + must_exclude)
      - tools/organism-graph/run_golden.py (11/11 GREEN; read-only proof)
      - tools/organism-graph/requirements.txt (+= networkx>=3.0)
    resolved_findings:
      - mapping-note-suborgan-id-rule-vs-schema-regex -> reconciled to single-hyphen (MAPPING-001 §1/§4 D-5); schema NOT bumped
      - three-maps-federation-id-namespace-split-brain -> pinned to as-built ids (loyalty-service/e3/meaning-accrual-basis). FIB federation examples corrected + id_namespace line added (FIB §Map federation, lines ~472/516); directive §8 gained a federation pointer; MAPPING-001 §1 declared the join-key authority + register→organ crosswalk. Prefixed-slug alt rejected (would violate ledger invariant #6). Canon-register re-key remains §16-deferred but its target is now decision-free.
    known_limitations:
      - get_surfaces_rendering returns [] (no surface nodes projected in v0; implemented, asserts nothing)
  phase_4_steward_ruling:
    status: gate_passed             # human terminal-proof accepted 2026-07-09; FIB §16 expansion gate now open; arc ENDS
    gate: passed
    completed_on: 2026-07-09
    blocked_by: null
    packaging:
      decision: skill_v0 + cli_backend      # option_1 skill + option_2 steward_report.py; options 3/4/5 deferred to FIB §16
      emission_boundary: cli_populates_mechanical_fields; judgment_fields = requires_skill_judgment (skill overwrites)   # Decision 4, resolved 2026-07-08
    ruling_shape: directive_operational_form   # flatter §4.4 refinement; §6 crosswalk in the scaffold; agent-implying §4.4 fields → FIB §16
    ruling_shape_reconciled_on: 2026-07-09      # structured-form (authority_conflicts[]) drift reverted; operational form re-ratified (scaffold §8 Decision 2)
    ruling_shape_amendments:                    # folded in during reconciliation; schema↔golden GREEN under Draft202012Validator
      - human_decision_required (mechanical bool) + human_decision_reason (judgment) — makes terminal-proof predicate #4 explicit; FIB §15 escalation backend-enforced
      - kept observed_sibling_hazards (P3-4), admissibility.containment[] (diagnosis §5 line 106), graph_artifact_sha
      - explicit_exclusions = deferred scope boundaries; containment = actions forbidden inside the exemplar (distinct; loyalty_outbox lives in containment)
      - requires_skill_judgment sentinel accepted on judgment fields only ($defs.skill_sentinel), rejected on mechanical fields
    ruling_shape_rejected:                       # not adopted in v0 (YAGNI / drift-avoidance)
      - generalized authority_conflicts[] array
      - requires-investigation decision enum value
      - NL/RAG request mapping (request_mapping: curated_v0)
    brief: 20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md   # ruling substance + field→query wiring (as-built namespace; supersedes stale PRD-H §8 slugs)
    scaffold: ../../../../01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md   # Phase-4 packaging scaffold (intent frozen)
    build_deliverables:
      - .claude/skills/constitutional-graph-steward/SKILL.md
      - tools/organism-graph/steward_report.py
      - docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml
      - docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml
    terminal_proof: accepted        # human reconciled recorded ruling with SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5; 4/4 predicates; harness 6/6 + run_golden 11/11 GREEN
    d1_decision: option_a_frozen     # direct e3 regulation-block read, zero queries.py change (frozen at PRD time; not re-litigated)
    known_limitations:
      - surfaces_at_risk == [] (no surface nodes projected in v0; get_surfaces_rendering asserts nothing)
    scope_creep_check: none          # no mutation path built/invoked; no graph_delta; no §16 item opened/scaffolded/authorized
    recorded_ruling: 40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml   # admit_with_containment; independent run (golden not an input)
    fib_16_expansion_gate: open      # opened on acceptance; arc ENDS here

current_actionable_phase: none   # Phases 0–4 complete; arc ended 2026-07-09. Further work is §16-gated (requires a new directive).
```

> **Directory reorganized 2026-07-08.** The formerly-flat harness dir is now
> role-based (`00-authority/`, `10-requirements/`, `20-plans-briefs/`,
> `30-reference/`, `40-deliverables/`, `90-status/`). See `README.md` for the full
> index, authority chain, and the as-built-vs-stale map. Tool paths updated:
> `validate_graph.py` resolves the schema + sidecar from `40-deliverables/`.

---

## 6. Reading Order for an Implementer

```text
1. Read ORG-GRAPH-DIRECTION-ALIGNMENT-001  (the north star — what the stack is)
2. Read this ledger                        (the order in which to build it)
3. Read ORG-CONSTITUTION-DRAFT-001         (execute Phase 0 now)
4. Return to this ledger between phases     (do not skip a gate)
```

> One line to remember: **the alignment directive's §11 "v0" is the sum of
> Phases 0–4, not a single deliverable. Author the constitution, ratify it,
> freeze the schema, then derive — never the reverse.**
