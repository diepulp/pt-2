# Org-Graph Programmatic API — Baseline (Current-State Only)

**Purpose:** answer, from implementation reality, "what programmatic semantic
capability already exists, where does it live, who consumes it, and what does
it return" — per
`docs/00-vision/agentic-loop/SGSL/10-requirements/org-graph-api-investigation.md`.

**Method:** every module in `tools/organism-graph/` was read in full (not
excerpted), plus the `constitutional-graph-steward` worker skill, the frozen
ruling schema, and the three test harnesses. No inference from filenames or
architecture docs — every claim below cites a module, symbol, and line range.

**No redesign proposed here.** This document describes only what exists today.
The gap mapping against the SGSL hypothesis lives in
`SGSL-CAPABILITY-GAP-MAP.md`.

---

## 0. Execution path, as-built

```text
constitutional artifacts (Git, static authority)
  D3LT-ORGANISM-CONSTITUTION-v0.md
  D3LT-ORGANISM-GRAPH-v0.yaml (sidecar)         docs/.../agentic-harness/40-deliverables/
  organism.schema.json
        │
        ▼
graph construction — validate_graph.py + load_graph.py   (tools/organism-graph/)
        │  fail-closed: schema + 7 custom checks; frozen nx.MultiDiGraph
        ▼
Python graph API — queries.py                             (tools/organism-graph/)
        │  12 pure traversal functions, every result QueryResult-shaped
        ├────────────────┬──────────────────────┐
        ▼                ▼                      ▼
 queries.py CLI    steward_report.py       run_golden.py
 (`python           (CLI + 20+ importable    (acceptance eval,
  queries.py`,       functions; the           read-only proof)
  thin)              mechanical-tier
                      ruling backend)
                          │
                          ▼
                 constitutional-graph-steward
                 (WORKER skill, LLM-reasoned judgment tier)
                          │
                          ▼
                    steward_ruling (YAML, v0.1.0)
                    validated by validate_governance.py
                    (deterministic rule engine, called from
                    BOTH validate_graph.py and steward_report.py)
```

Five Python modules do the real work: `load_graph.py`, `queries.py`,
`steward_report.py`, `validate_graph.py`, `validate_governance.py`.
`run_golden.py`, `test_steward_report.py`, `test_governance_binding.py`,
`test_validate_regression.py` are proof/regression harnesses over those five.
`check_constitutional_change_control.py` is a repo-change-control verifier
(SEC C8) — unrelated to the query/evaluate/evidence surface; noted once, not
covered further.

---

## 1. Constitutional artifacts / graph source

**What it is:** Git-versioned YAML + Markdown. Static authority
(`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/`):
`D3LT-ORGANISM-CONSTITUTION-v0.md` (prose constitution), `organism.schema.json`
(JSON Schema, Draft 2020-12), `D3LT-ORGANISM-GRAPH-v0.yaml` (the sidecar — 17
organs, 22 register edges `e1..e22`, 8 fractures `f-1..f-8`, one
`governance_binding` block on edge `e3`).

**No programmatic API at this layer.** It is read by `validate_graph.py` /
`load_graph.py` only; nothing else touches it directly.

---

## 2. Graph construction

### 2.1 `validate_graph.py` — the fail-closed gate

```
capability: sidecar validation (schema + 7 structural/semantic checks)
implementation:
  module: tools/organism-graph/validate_graph.py
  symbol: validate(doc, schema) -> Report
  lines: 271-286
consumers:
  - load_graph.load_graph() (line 71 of load_graph.py) — every load runs this first
  - validate_graph.py CLI (`python validate_graph.py [--file|--negative|--self-test]`)
  - test_validate_regression.py (imports `validate` directly, lines 27-32)
tests: test_validate_regression.py (2 fixtures: invented-organ, bogus-provenance)
input_contract: doc: dict (parsed sidecar YAML), schema: dict (parsed JSON Schema)
output_contract: Report{errors: list[str], notes: list[str], ok: bool} (lines 75-88)
semantic_behavior: >
  Runs, in order: JSON-Schema validation (check_schema, 110-114), referential
  integrity (121-136), evidence-path existence / no-orphan-authority
  (139-156), constitutional-edge-has-regulation (159-163), confidence/
  authority derivation as a NOTE not a rejection (166-180), provenance-pointer
  resolution (183-193), Tier-A mirror-completeness bidirectional diff
  (196-232), Tier-B e3 exemplar shape (235-268), and delegates governance-
  binding validation to validate_governance.validate_graph_governance
  (289-314, see §5 below). Composed checks, not one monolithic rule.
```

Individually named sub-checks worth noting for the gap map: `check_schema`
(110-114), `check_referential_integrity` (121-136), `check_evidence` (139-156),
`check_constitutional_edges` (159-163), `check_confidence_authority`
(166-180 — the "authority-ineligible, not rejected" rule for
`unknown`/`disputed` confidence), `check_provenance_pointer` (183-193),
`check_tier_a_completeness` (196-232, the empty-diff-both-ways detector),
`check_tier_b_exemplar` (235-268), `check_governance_binding` (289-314, a
call-out only — "owns no rules", per its own docstring).

A separate drift detector, `self_test_constants_vs_constitution` (317-367),
reconciles the hand-transcribed `EXPECTED_ORGANS`/`EXPECTED_EDGES`/
`EXPECTED_FRACTURES` constants against the constitution's own tables. It is
explicitly NOT part of the runtime gate (`validate()` never calls it) —
amendment-time only.

### 2.2 `load_graph.py` — read-only construction

```
capability: YAML -> validated -> frozen NetworkX MultiDiGraph
implementation:
  module: tools/organism-graph/load_graph.py
  symbol: load_graph(path: Path | None = None) -> nx.MultiDiGraph
  lines: 48-104
consumers:
  - queries.py (line 30: `from load_graph import load_graph`, re-exported)
  - steward_report.py (line 84)
  - run_golden.py (line 21)
  - test_steward_report.py, test_governance_binding.py
  - load_graph.py CLI (`python load_graph.py [--file X]`, lines 107-130)
tests: run_golden.py's read_only_proof (92-108); test_steward_report.py check_d (249-275)
input_contract: path: Path | None (defaults to SIDECAR_PATH)
output_contract: >
  nx.MultiDiGraph, FROZEN (nx.freeze, line 103). G.graph carries
  graph_version, asserted_at, source_file, edge_index (edge-id ->
  (from, to, key) for O(1) lookup, built at 89-98). Nodes carry every sidecar
  field verbatim (type, label, status, confidence, zachman, attributes,
  fractures, evidence, provenance). Edges are keyed by their constitutional
  id so parallel edges stay distinct and every edge is id-addressable.
  Raises GraphLoadError (44-45) if validate() is not GREEN — fail-closed,
  no partial load.
semantic_behavior: >
  Read-only is PROVEN structurally, not merely documented: nx.freeze()
  rejects add/remove of nodes/edges, and neither this module nor queries.py
  contains any writer (comment, lines 100-102). No mutation function exists
  anywhere in the traversal stack.
```

---

## 3. Python graph API — `queries.py`

**Governing contract:** every function is a pure traversal over a frozen
`MultiDiGraph`, returning a `QueryResult` (lines 33-40):

```python
@dataclass(frozen=True)
class QueryResult:
    query: str
    result: Any
    traversal_evidence: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
```

`traversal_evidence` is a list of human-readable path strings
(`"{u} -[{type}]-> {v} ({edge_id})"`, helper `_edge_path`, lines 53-55) —
per the module's own docstring, "the path IS the justification" (line 12).
`notes` is a free-text side channel already used for exactly the kind of
"boundary/limitation" signal the FIB's §6.2 result-separation model wants
(see `get_surfaces_rendering` below).

### 3.1 The 12 callables

| Symbol | Lines | Signature | Returns (`.result`) | Notable semantic behavior |
|---|---|---|---|---|
| `get_organ` | 66-87 | `(G, name)` | dict: id/type/label/status/confidence/fractures | Lookup by id, then case-insensitive label |
| `get_authored_meaning` | 90-119 | `(G, meaning_id)` | dict: meaning/authors/contested/split_brain | Flags SPLIT-BRAIN when >1 author AND contested/disputed (104-112) — this is a *semantic* rule, not raw traversal |
| `get_relationship` | 122-141 | `(G, from_id, to_id)` | list[dict] of edges, either direction | — |
| `get_downstream_consumers` | 144-153 | `(G, organ_id)` | sorted list of organ ids | Inbound `consumes` edges only |
| `get_surfaces_rendering` | 156-171 | `(G, meaning_id)` | sorted list of surface ids | Honestly returns `[]` in v0 (no surface nodes projected) and says so via `notes` (169-170) — does not fake a result |
| `get_known_fractures` | 174-193 | `(G, node_or_edge_id)` | list[dict] id/label | Works on either a node or an edge id |
| `get_regulatory_status` | 196-211 | `(G, edge_id)` | dict: edge/status/authority_owner/recovery_owner | Reads `edge.regulation` only |
| `get_invariants` | 214-247 | `(G, node_or_edge_id)` | sorted list of invariant ids | 2-hop: node/edge -> its fractures -> fractures' `violates` edges |
| `get_deferred_slices` | 250-259 | `(G, organ_id)` | sorted list of slice ids | Outbound `deferred_to` edges |
| `find_unregulated_edges` | 264-274 | `(G)` | sorted list of edge ids | Constitutional edges with `status in {absent, unknown}` |
| `find_edges_without_recovery_owner` | 277-288 | `(G)` | sorted list of edge ids | Constitutional edges with null `recovery_owner` |
| `find_meanings_with_multiple_authors` | 291-324 | `(G)` | list[dict] meaning/authors/contested/classification | **The load-bearing split-brain detector** (line 292 comment). Classifies `split_brain_fracture` vs `co_authored` |

`get_organ`, `get_authored_meaning`, `get_relationship`,
`get_known_fractures`, `get_invariants` accept EITHER a node or an edge id
(polymorphic lookup) where documented above.

### 3.2 Convenience wrapper and CLI

```
capability: run the full 12-query catalog and emit it as YAML
implementation:
  module: tools/organism-graph/queries.py
  symbol: run_all(G) -> list[QueryResult]  (329-344); main() (347-366)
  lines: 329-366
consumers: queries.py CLI (`python tools/organism-graph/queries.py`); run_golden.py calls the 12 functions individually via getattr dispatch, not run_all
tests: run_golden.py (golden_questions.yaml asserts 12 of these calls, one per row)
input_contract: none (CLI takes no arguments)
output_contract: YAML to stdout — graph_version, source_file, and a `queries` list of {query, result, traversal_evidence, notes}
semantic_behavior: >
  run_all is a FIXED, hardcoded list of 12 calls against the RS<->Loyalty
  exemplar's specific ids (line 331-344) — not parameterized by subject. It
  is a reporting convenience, not a general "ask anything" entry point.
```

### 3.3 What `queries.py` does NOT know

`queries.py` carries **zero governance vocabulary**. No `lifecycle`, no
`observation_status`, no `authority_site`, no `control_coverage`. The only
authority-adjacent field it surfaces is the flat `regulation.authority_owner`
scalar via `get_regulatory_status` (196-211). The full governance binding
(decision lifecycle, implementation posture, control coverage, competing
authority sites) is **deliberately not reachable through this module** — see
§4.2 below (DEC-094-4 / D1=Option A). This is the sharpest boundary in the
whole system: the traversal catalog is frozen at the *anatomy* layer; the
*governance* layer is read by direct attribute access one level up, in
`steward_report.py`, and `queries.py` is untouched by design.

---

## 4. CLI + Steward mechanical tier — `steward_report.py`

**File-level framing (its own docstring, lines 1-51):** the deterministic
report backend beneath the Steward skill. Loads the graph (fail-closed),
reads it only through the Phase-3 query catalog plus two permitted
direct-attribute reads, emits the MECHANICAL tier of a `steward_ruling`
concretely, stubs the JUDGMENT tier with the sentinel string
`requires_skill_judgment`. **Never adjudicates admissibility itself.**

### 4.1 It is not "CLI-only" — the substantive logic is importable Python

```
capability: assemble a full steward_ruling mechanical+governance tier for a curated subject
implementation:
  module: tools/organism-graph/steward_report.py
  symbol: build_ruling(G: nx.MultiDiGraph, request: str) -> dict
  lines: 550-727
consumers: steward_report.py main() (779-819, a THIN wrapper — see below); test_steward_report.py, test_governance_binding.py (both import and call it directly, never shell out except to prove the CLI itself)
tests: test_steward_report.py checks a/a2/b/c/d (146-275); test_governance_binding.py check_g (341-414, calls build_ruling directly at line 386)
input_contract: G (a loaded, frozen graph); request: str, looked up in CURATED_REQUESTS (120-127) — exactly one entry exists: "stabilize loyalty accrual" -> {subject_organ: loyalty-service, counterpart_organ: rating-slip-service, edge_id: e3, meaning_id: meaning-accrual-basis}
output_contract: dict matching STEWARD-RULING-SCHEMA-v0.yaml (31 required fields, v0.1.0) — 8 fields carry the requires_skill_judgment sentinel; everything else is concrete
semantic_behavior: >
  Fails closed at every step (StewardReportError, 130-131) — an unmapped
  request, a missing edge, a missing governance_binding, an empty
  governed_by, or an empty permitted-route set all raise rather than
  degrade to a default. Every value is either a direct Phase-3 query call
  (564-579) or a direct attribute read off the frozen e3 edge
  (build_governing_decisions 284-342, build_control_coverage 345-378,
  build_authority_site_facts 402-447) — never inference, never a new
  traversal.
```

`main()` (779-819) is genuinely thin: `argparse` → `load_graph()` →
`build_ruling()` → `self_validate()` → YAML-dump to stdout with one
text-level annotation pass (`_annotate_direct_read_provenance`, 219-241,
which injects `# e3.regulation.temporal_posture (L-07)`-style comments into
the *raw stdout text*, invisible to `yaml.safe_load` — a workaround chosen
specifically because the schema is frozen and additive fields are
forbidden, per DEC-BUILD-1, lines 219-229). This is the **one piece of CLI
behavior not present in the returned dict** — everything else the CLI does
is a thin composition of importable functions.

### 4.2 The curated request table — the closest existing analog to "subject" resolution

```
capability: request-label -> {organ, edge, meaning} resolution
implementation:
  module: tools/organism-graph/steward_report.py
  symbol: CURATED_REQUESTS (dict constant)
  lines: 120-127
consumers: build_ruling (line 553: CURATED_REQUESTS.get(request))
tests: test_governance_binding.py check_g(iv) (401-413) — an unknown request is asserted to fail closed (exit != 0, "RED:" on stderr, empty stdout, no admissibility field)
input_contract: request: str (exact match against the dict key)
output_contract: dict{subject_organ, counterpart_organ, edge_id, meaning_id} or None
semantic_behavior: >
  Literal dict lookup — "curated_v0" (scaffold-named), explicitly NOT NL/RAG
  inference (docstring, lines 45-46; ruling field request_mapping is a
  schema `const: curated_v0`, ruling-schema lines 98-103). Exactly ONE entry
  exists. There is no general "resolve any subject" mechanism anywhere in
  the codebase — this table IS the entire resolution layer, and it currently
  has cardinality 1.
```

### 4.3 Governance-tier builders — direct reads, not new queries

Four functions assemble the governance tier by reading `e3`'s
`governance_binding` block directly off the frozen edge (per DEC-094-4,
`queries.py` deliberately untouched):

- `build_governing_decisions` (284-342) — joins `governed_by[]` to
  `decision_binding` on `decision_id`; fails closed on an unbound entry
  (302-308); emits `lifecycle` **and** `lifecycle_verbatim` side by side so
  a rounded-up normalization is checkable without opening the source file.
- `build_control_coverage` (345-378) — per-invariant `required_controls` /
  `bound_evidence` / `control_gaps` / `gap_source`; an empty
  `bound_evidence` is emitted as-is (a finding), never treated as a missing
  field to fill (360-361).
- `build_authority_site_facts` (402-447) — the ADR-065 firewall made
  concrete: `observation_status` and `authority_status` are read as two
  **independent** fields (403-410); `authoritative_site` passes through
  `site.get("authoritative_site")` verbatim, never computed or ranked
  (433); `observed_competing_sites[]` carries per-item `evidence_path` /
  `evidence_anchor` (414-423) — i.e., **per-finding evidence binding
  already exists** for this block.
- `derive_permitted_sdlc_routes` (450-502) — **fully deterministic, no LLM,
  no CLI-only behavior.** Four named boolean predicates over already-read
  facts (`authority_resolved`, `competing_count`, `any_gaps`,
  `any_unevidenced_gap`, lines 480-489) produce the *set* of permitted SDLC
  routes. This is the single clearest piece of "Evaluate"-shaped mechanical
  reasoning that exists anywhere in the stack today.
- `derive_human_decision_triggers` (505-547) — equally deterministic: three
  named triggers (`contested_or_unratified_authority`,
  `frozen_decision_conflict`, `ownership_or_semantics_unestablished`),
  each a boolean check over already-read facts (535-545). Backend-derived
  specifically so "the skill cannot silently forget the FIB §15 routing"
  (docstring, lines 21-26).

### 4.4 `self_validate` — the two-layer fail-closed gate

```
capability: pre-emission validation of an assembled ruling
implementation:
  module: tools/organism-graph/steward_report.py
  symbol: self_validate(ruling: dict, binding: dict | None = None) -> list[str]
  lines: 730-776
consumers: main() (line 797)
tests: test_governance_binding.py check_g(iii) (380-397) — proves the semantic layer is actually wired in (a schema-valid-but-AC-4-violating ruling must still be rejected)
input_contract: ruling (assembled dict); binding (the SAME governance_binding bytes the ruling was built from — passed explicitly so the C6 digest check compares emitter and validator on identical bytes, not two separate reads, line 793-796)
output_contract: list[str] of error strings (empty == valid)
semantic_behavior: >
  Layer 1: JSON-Schema validity against STEWARD-RULING-SCHEMA-v0.yaml
  (Draft202012Validator). Layer 2, only if layer 1 is clean: delegates to
  validate_governance.validate_ruling_governance (§5.3 below) for semantic
  rules the schema cannot express. human_decision_triggers and
  review_obligations are surfaced to stderr as NOTES, never as gate
  failures (766-775) — they route to a human, they do not block emission.
```

---

## 5. The deterministic rule engine — `validate_governance.py`

This module is the one place in the whole stack that does **generalized,
codified, deterministic semantic evaluation** — but only in the *checking*
direction (does an already-authored binding/ruling conform to the rules), not
the *generative* direction (produce a new judgment from bare evidence).

```
capability: validate a governance binding or an emitted ruling against C2/C5/C6/C9/AC-3/AC-4
implementation:
  module: tools/organism-graph/validate_governance.py
  symbol: validate_graph_governance(doc) -> GovernanceReport (401-507);
          validate_ruling_governance(ruling, binding=None) -> GovernanceReport (598-628)
  lines: 401-810 (whole module)
consumers: validate_graph.py (check_governance_binding, 289-314); steward_report.py (self_validate, line 761); test_governance_binding.py (imports directly, 8 checks)
tests: test_governance_binding.py — 8/8 checks including 4 negative-fixture classes, 2 conditional-acceptance fixtures, containment-barrier proofs
input_contract: doc (full sidecar dict) OR ruling (assembled ruling dict) + optionally the binding it was built from
output_contract: >
  GovernanceReport{errors: list[str], human_decision_triggers: list[str],
  review_obligations: list[str], notes: list[str]} — THREE DISTINCT
  channels, deliberately not collapsed into one pass/fail (module docstring,
  lines 29-44). errors = fail-closed. human_decision_triggers = mechanically
  detected, routes to a human. review_obligations = NOT mechanically
  decidable at all, recorded and routed to standing human review, never
  counted as satisfied.
semantic_behavior: >
  Hard-scoped to exactly one edge/meaning at RUNTIME, not just in prose:
  assert_exemplar_scope (150-168) raises GovernanceScopeError on any other
  edge id. classify_authority_artifact (196-223) classifies a cited path by
  LOCATION + CONTENT (ADR path pattern, or "ratification record" / "status:
  accepted" text match), never by the citation's own self-description.
  normalize_lifecycle (330-349) derives a lifecycle from a source's verbatim
  status words and returns None (escalate, never guess) on genuine
  ambiguity. check_ac3_authority_pin (537-576) rejects any non-null
  authoritative_site lacking a resolvable ratified authority artifact —
  this is the concrete code form of the ADR-065 firewall. check_ac4_route_
  contract (736-786) is the SOLE owner of next_artifact cardinality
  (exactly one, and a member of permitted_sdlc_routes) — deliberately not
  duplicated into the ruling schema (module docstring, 26-27, citing
  inv-one-theo-authority as the failure mode being avoided).
```

**What this module explicitly does not do** (its own docstring, lines
46-48): "It never resolves an authority question, never ranks a competing
site, never decides which SDLC route to take, and never converts an
observation into a decision... It reports." It is a **verifier**, not a
**producer**, of governance judgments.

---

## 6. Steward worker skill — the ONLY place generative judgment happens

```
capability: overwrite the 8 requires_skill_judgment fields; select one SDLC route; write human_decision_reason/admissibility/next_artifact
implementation:
  module: .claude/skills/constitutional-graph-steward/SKILL.md (not code — an LLM-followed procedure)
  symbol: n/a (prose procedure, §§1-9)
  lines: whole file, 324 lines
consumers: a human or agent invoking the skill (via slash-command / Skill tool)
tests: none in the code sense — its output is checked AFTER the fact by test_steward_report.py checks b/c (171-246) against the recorded example rulings, and by validate_governance.py at emission time
input_contract: the CLI's stdout ONLY (§1, lines 39-68) — explicitly forbids reading any prior ruling as an input, to preserve independence
output_contract: a fully adjudicated ruling YAML, zero remaining sentinels, written to `.../40-deliverables/examples/steward-ruling-loyalty-accrual-{final,governance}-v0.yaml`
semantic_behavior: >
  This is where ALL of the following currently happen, and happen ONLY
  here, by LLM natural-language reasoning guided by a written procedure —
  not by any deterministic code: selecting ONE member from the mechanically
  -derived permitted_sdlc_routes set (§3a, lines 128-156); writing
  human_decision_reason and selected_route_reason prose; setting
  admissibility.decision/admitted_scope/explicit_exclusions/containment;
  and the terminal next_artifact handoff. The skill's own frontmatter
  (line 3) is explicit that it "reasons over the CLI's mechanical output" —
  there is no claim anywhere that this reasoning is deterministic or
  repeatable in the way every other layer in this stack is.
```

The skill enforces its own hard walls in prose, not code: never emit a
`graph_delta` (§5, lines 201-206), never ratify/name an `authoritative_site`
(§4, §5), never widen scope past `e3`/`meaning-accrual-basis` (§5, backed at
runtime by `assert_exemplar_scope`, not by the skill itself), never treat
`next_capability`-equivalent output as anything but advisory. The **only**
runtime enforcement of these walls that exists in code is
`validate_governance.assert_exemplar_scope` (§5 above) and
`check_ac4_route_contract`'s cardinality check — everything else about "the
skill behaved correctly" is checked post-hoc against a fixed oracle
(`SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5, `LOYALTY-DECAY-GENEALOGY-RCA.md`
§5/§7), never enforced at generation time.

---

## 7. Test-defined contracts worth noting as behavior, not just verification

- **`test_steward_report.py` check (d)** (249-275) proves read-only-ness is
  scoped to a live CLI *subprocess* execution — graph node/edge counts,
  sidecar blob SHA, and a full filesystem snapshot of
  `tools/organism-graph/` + `40-deliverables/` are asserted identical
  before/after. This is a stronger claim than "the graph object is frozen"
  — it is "running the CLI touches nothing on disk."
- **`test_governance_binding.py` check (e)**, "fixture leakage" (248-287),
  defines a security-relevant behavioral contract not visible anywhere else
  in the docs: leaking a fixture's `authoritative_site` into the real graph
  is rejected on **two independent routes** — with no credentials, and
  *with* its `ratified_by` credentials attached — because the real graph's
  `authority_status: contested` independently forbids a non-null site
  regardless of what credentials accompany it (269-286).
- **`test_governance_binding.py` check (g)** (341-414) is the only place
  the emitter/validator division of labor is proven rather than asserted:
  the emitter fails closed on *absence* of a field (352-363); it explicitly
  does **not** fail on an *unresolvable* evidence path — that is proven to
  be the validator's job alone (368-378).
- **`golden_questions.yaml`** (120 lines, 12 entries) is arguably the most
  authoritative "what can this system answer" document in the repo — every
  entry is a real callable + real ids + a `must_include`/`must_exclude`
  pair, and the file's own header note (lines 5-8) explains why
  `must_exclude` is load-bearing: an over-broad finder that returns
  "everything" would pass on `must_include` alone.

---

## 8. Summary table — capability, callable, mechanized?

| Capability (plain language) | Callable(s) | Mechanized (deterministic code)? | Or LLM/human judgment? |
|---|---|---|---|
| Load + validate the constitution mirror | `load_graph.load_graph`, `validate_graph.validate` | Yes | — |
| Traverse authorship, relationships, fractures, invariants, regulation status | 12 `queries.py` functions | Yes | — |
| Detect split-brain (dual-authored + contested) | `find_meanings_with_multiple_authors` | Yes | — |
| Assemble mechanical+governance ruling tier for the ONE curated subject | `steward_report.build_ruling` + helpers | Yes | — |
| Derive the SET of permitted SDLC routes | `derive_permitted_sdlc_routes` | Yes | — |
| Derive human-decision escalation triggers | `derive_human_decision_triggers` | Yes | — |
| Check an authored binding/ruling against C2/C5/C6/C9/AC-3/AC-4 | `validate_governance.py` (whole module) | Yes | — |
| Resolve a free-text "subject" to graph ids for anything beyond the one curated exemplar | — | No | No mechanism exists at all (curated table, cardinality 1) |
| **Select ONE** SDLC route from the permitted set, with a reason | — | No | Steward skill (LLM), SKILL.md §3a |
| Write `human_decision_reason`, `admissibility.*`, `next_artifact` | — | No | Steward skill (LLM), SKILL.md §3 |
| Retrieve evidence for a claim, independent of running a full query/ruling | — | No | Does not exist as a standalone capability |
