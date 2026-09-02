# Vocabulary & Organism Model

The operational vocabulary of the arc. Own these terms so a session models by architecture, not metaphor. Source of truth: FIB §7, directive §4.2, and the as-built sidecar `40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml`.

## ⚠ As-built vs stale — CHECK THIS BEFORE ANSWERING ANYTHING FACTUAL

This is the #1 thing that stalled prior sessions. Several authoritative-looking docs carry stale slugs and scope. When a question cites any left-column value, correct it to the right column.

| Stale (do NOT use) | Found in | As-built authority (USE) |
|---|---|---|
| `organ:loyalty` | ARC, PRD-H §8, FIB §13 | `loyalty-service` |
| `rel:rating-slip.accrual->loyalty` | ARC / RESEARCH | edge **`e3`**, `from: loyalty-service` (consumer) → `to: rating-slip-service` (producer) |
| `meaning:current_balance` | ARC | `meaning-accrual-basis` |
| "2-node seed" | ARC / RESEARCH | full **17-organ mirror**, 47 nodes / 34 edges |
| "2026-06-26 audit" | FIB §13 | not in this worktree; use on-disk `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 as the proof oracle |
| Pydantic toolchain | RESEARCH | JSON Schema (`organism.schema.json`) + `run_golden.py` |
| ARC "Phase 2" = the ruling | ARC | ledger **Phase 4** = the ruling |
| ruling contract "frozen at `09cf561f`" | base-arc docs, pre-2026-08-12 records | **re-frozen v0.1.0**, 31 required fields, blob `06bfbfb5`. The old shape is archived at `archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml` |
| `run_golden` 11/11 · `test_steward_report` 6/6 | every record before 2026-08-12 | **12/12** and **7/7** — superseded by human ruling WS6-R2 |
| `human_decision_required` = "iff contested" | base-arc docs | **narrowed** to ADR-064 item 3's three triggers, with a `human_decision_trigger` array |
| posture `not_implemented` | EXEC-094 WS6 prose | **`absent`** — `not_implemented` has no referent in the frozen enum |
| "canonical author" | casual usage | **ratified `authoritative_site`** + `authority_status` + `authority_scope` (ADR-065 reserves "canonical" for semantic identity) |
| assuming all 5 `get_evidence` `claim_type` namespaces are pre-existing field names | shipped Lane-1 docstrings (original wording, corrected post-ratification) | only **2 of 5** are: `invariant_id`, `edge_id`. `rule_id`/`control_id`/`finding_id` are **new labels** over differently-named existing fields (`decision_id`/`posture`/`site`) |
| "§13" without naming the FIB | casual usage after EXEC-095 | `FIB-org-graph-governance-retrofit` §13 and `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 are unrelated gates in unrelated documents — always name the FIB |

`ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1` is the **sole ID authority** for join keys. Shared IDs are pinned to as-built ids (`loyalty-service`, `e3`, `meaning-accrual-basis`).

## Node types (15)

organism, organ, suborgan, actor, authored_meaning, accepted_input, emitted_output, memory_store, regulatory_mechanism, surface, relationship, invariant, fracture, exemplar, deferred_slice.

## Edge types (15)

owns, authors, consumes, emits, preserves, derives, renders, settles, propagates, regulates, detects_failure, recovers, violates, depends_on, deferred_to.

## Six interrogatives — the completeness test before admission

**why / what / how / where / who / when.** If a dimension is materially unanswered, the request is not ready for normal feature execution. (Zachman is *inspiration*, not a 6×6 compliance target — R9.)

## Confidence taxonomy (directive §6)

- `explicit` — directly stated in an approved artifact.
- `inferred` — derived from multiple approved artifacts; needs review.
- `disputed` — conflicting artifacts or runtime behavior.
- `unknown` — insufficient evidence.

Only `explicit` and reviewed `inferred` may be treated as Steward authority.

## Governance vocabulary (EXEC-094, on the `governance_binding` block of `e3`)

Two axes that look like one and are not:

| Axis | Values | Rule |
|---|---|---|
| `lifecycle` (of a decision) | `proposed / approved_conditional / accepted / superseded / rejected` | a **faithful normalization** of the source's own words; never rounded up. `lifecycle_verbatim` carries the exact source string so the normalization is auditable |
| `implementation_posture` | `implemented / partially_implemented / bypassed / absent` | **independent of lifecycle.** Multiple postures may co-exist, each needing its own distinct **code** evidence path |

And two more that look like one and are not (**ADR-065**):

| Axis | Values | Rule |
|---|---|---|
| `observation_status` | `ratified / …` | is the *set* of authority sites a ratified finding? |
| `authority_status` | `ratified / contested / provisional` | is the *authority* decided? Supersession is recorded separately via `superseded_by` — a superseded authority is not an active status |

For `e3` today: `observation_status: ratified`, `authority_status: contested`, `authoritative_site: null`, two `observed_competing_sites` recorded and **neither ranked**.

`authority_scope` exists so a ratified authority is never mistaken for a timeless universal one — e.g. settlement-only, one-bounded-context, global. The invariant is *at most one active ratified `authoritative_site` per `(meaning, authority_scope)` pair*, which preserves single-authority protection without forcing one global authority across intentionally-partitioned scopes.

**`control_coverage` has no `controlled` or `satisfied` member.** The vocabulary structurally cannot claim an invariant is controlled (SEC threat T2, false-control recursion). If a session wants to record that something *is* controlled, that is a vocabulary extension and it is gated.

## Temporal fields (R2 — bi-temporal supersession)

`ratified_by`, `valid_from`, `superseded_by`, `invalidated_by`. Corrections **preserve history — invalidate, never delete.** Fields are adopted in v0; temporal *query tooling* is §16-deferred.

## The 12 canned traversals (`queries.py`)

Each returns a `result` plus `traversal_evidence` (the path *is* the justification). Free-form graph access is forbidden — these templates are the entire read surface (GraphRAG canned-traversal posture, directive §4.3).

| Traversal | Note |
|---|---|
| `get_organ(name)` | organ card |
| `get_authored_meaning(meaning_id)` | authorship of a meaning |
| `get_relationship(from_id, to_id)` | edge between two organs |
| `get_downstream_consumers(organ_id)` | **arg is an organ, not a meaning** (as-built) |
| `get_surfaces_rendering(meaning_id)` | returns `[]` in v0 — no surface nodes yet |
| `get_known_fractures(node_or_edge_id)` | fractures on a node/edge |
| `get_regulatory_status(edge_id)` | returns status / authority_owner / recovery_owner **only** (see D1 in `ruling-and-scope.md`) |
| `get_invariants(node_or_edge_id)` | implicated invariants |
| `get_deferred_slices(organ_id)` | deferred_to edges |
| `find_unregulated_edges()` | → `[e3]`; note the stored field **value** is `absent`, not "unregulated" — do not coin a new value |
| `find_edges_without_recovery_owner()` | the sibling-hazard set (e7/e10/e13/e17/e18 + e3) |
| `find_meanings_with_multiple_authors()` | contested-authorship meanings |

## As-built graph facts (v0, `graph_version 0.1.0`)

- **47 nodes / 34 edges**; **17 organs**; **22 register edges** (`e1..e22`, 10 constitutional with full regulation blocks); **8 fractures**.
- **RS→Loyalty accrual is edge `e3`** — the deep exemplar *within* the full mirror. `from: loyalty-service` (consumer) → `to: rating-slip-service` (producer). Regulation absent, recovery-owner null, authorship contested (modeled `disputed` / `split_brain_fracture`).
- **`e3` also carries the sole `governance_binding` block** (EXEC-094 WS1) — one nested block on `$defs/edge`, which is `additionalProperties: false`, so this required a graph-schema amendment (DEC-094-1). No other edge has one, and `validate_governance.assert_exemplar_scope()` refuses any other edge at runtime.
- Arrow convention: `consumes` points **consumer→producer**; data flows **producer→consumer** (RatingSlip → Loyalty). Do not flip it.

## Memory layering (R10)

- **Episodic** (memori / session) *proposes* deltas.
- **Semantic** (constitution + graph) is *what is ratified true*.
- **Community** (organism header + invariants) is *what it means*.

Episodes never *are* the graph.
