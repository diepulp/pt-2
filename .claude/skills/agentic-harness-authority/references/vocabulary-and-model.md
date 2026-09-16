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
| "Lane 2 is open / being worked / in flight" | this skill and memory before 2026-09-05 | **CLOSED 2026-09-05** (EXEC-097, WS_EFFICACY GRANTED, STOP HERE). The *active* arc is the post-Lane-2 `e3` execution experiment, blocked on ADR-068 |
| "EXEC-096" for the Lane 2 spec | the collided counters | **EXEC-097** — EXEC-096 is the closed assembler arc; PRD-096 pairs with EXEC-097 |
| "C1–C8" without naming the SEC note | casual usage after EXEC-097 | Lane 2's `SEC-NOTE-LANE-2-CONTROL-PLANE` C1–C8 and the retrofit's `SEC-NOTE-ORG-GRAPH-RETROFIT` C2/C5/C6/C8/C9 are unrelated control sets — name the note |
| "the runtime was chosen for fork/replay" | `LANE-2-LANGGRAPH-OSS-EVIDENCE-PACKET.md` §7, pre-GATE_R6 prose | **superseded by GATE_R6**: E3-R6 not load-bearing; selection survives on R3/R4/R5 + narrowness. WS10 cites R6, not the packet |
| "the tests are green" / a pytest count as evidence | any Lane 2 record | **inadmissible** — the canonical script runner's **exit code** is the evidence; SGSL modules report 19/19 green under pytest while RED 10/11 under the runner |
| `python3 test_lane2_*.py` | shell habit | **double false green** — the glob makes Python run only the first file, and system `python3` has no `langgraph`. Use `./.venv/bin/python <module>.py`, one at a time |
| "the checkpoint is the authority" / "read the route from the persisted case" | resume-path drift (SEC T1) | the checkpoint is a **cache with a stated basis**; every governance-dependent act re-runs `semantic_mediation` first (ADR-067-D §4.5) |
| `granted_by` from `$USER` / `getlogin()` / git identity | helpful-default instinct | an **explicit operator argument** (DEC-097-10); attribution, not non-repudiation; deriving it silently invalidates HG-2 |
| "`update_state` was rejected" as a blanket verdict | Phase 7 prose | rejected on a **suspended** thread (drops the pending interrupt, can vanish a grant — FINDING 3); **lawful at END** as the one persistence path past the gate (FINDING 4). The verdict was re-probed under the new precondition, not inherited |
| "the build succeeded, so the case is closed" | execution-centric instinct (SEC T7) | success moves the case to **`awaiting_post_build_proof`**; `closed` requires governed resolution on the *current* basis |
| `mint_points_rpc` is a function / RPC / symbol | the graph's `e3.observed_competing_sites[1].site` label | it exists **nowhere in code** (HF-001). The evidence anchor resolves to `rpc_accrue_on_close` (`20260318131945_snapshot_rounding_policy.sql:270-276`). `site` is semantic identity; `evidence.path/anchor` is the implementation referent. Do not edit the label |
| "the envelope carries digests" / "compare `graph_artifact_sha`" | conflating the ruling with the envelope | the **ruling** carries five digests; the **envelope** carries version strings only. Freshness (re-run and compare) is the ruled v0 answer; Lane 2 may not mint digests |
| "the graph is at 0.2.0" | the Lane 2 proof run | the moved basis was a **loader-path injection over an alternate sidecar**; the live graph is still **`0.1.0`**. The real `0.1.0 → 0.2.0` delta is the experiment's Phase 4, not done |
| `D-R8` | Lane 2 FIB | a **dangling label** — no referent; do not cite it as a decision |
| "agentic-harness-authority builds Lane 2" | executor confusion | every EXEC-097 workstream's `executor` is **`delt-python-harness`**; this skill is Stage-1 design authority and preparer-only on human gates |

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

## Coordination vocabulary (EXEC-097, `tools/organism-graph/lane2/contract.py`)

Own these so a session reads Lane 2 by its *types*, not its runtime values — oracle P6 is literally "read the `CaseState` type." The 22-row field table is `delt-python-harness/references/FIELD-AUTHORITY.md`; this is the conceptual layer above it.

| Term | What it is | The rule that makes it safe |
|---|---|---|
| `CaseState` | the one durable case record — 17 top-level fields, **sealed after construction** | has **no** field for a Lane-2-selected route, no ranking over competing sites, no merged "is it settled?" value — absent, not nullable |
| `ImmutableProjection` | the deep-immutable, fully-typed view of the Lane 1 `SemanticMediationResult` stored as `sgsl_projection` | written only by intake or revalidation; never re-shaped, normalized, or re-derived by Lane 2 (a two-field extraction *is* a re-shape, which is why `sgsl_basis` is classed *derived*) |
| `SgslBasis` | `{graph_version, ruling_schema_version}` — both nullable upstream | the whole of what identifies "the governed state this reasoning was based on"; no digest exists |
| `RevalidationLogEntry[]` | append-only Lane 2 metadata *about* each `semantic_mediation` call: basis observed, divergence detected, invalidations emitted | written only by `semantic_boundary.py` |
| `CapabilityFinding[]` | one entry per `(capability_id, finding_id)`, per-branch producer identity `site_observer@<site>` | merge = **union, no cross-capability dedup** — two capabilities agreeing is information |
| `ContradictionMark` | a property *of the set* of findings, computed by the join | **never resolved by Lane 2**; blocks convergence until a current grant adjudicates it |
| `HumanGateDecision` | one immutable record per gate act; six leaves — HG-1 `decision`, HG-2 `granted_by`, HG-3 `rationale`, HG-4 `selected_route` (human-only) + `granted_at`, `bound_checkpoint_id` (capability-produced) | bound to `case_id` **and** the checkpoint the human was shown; the capability *assembles*, the human *authors* |
| `RouteAuthorization` = `HumanGateGranted` | the only constructor for a route | constructible solely from a grant whose bound basis is still current; a superseded grant stays readable but cannot build one |
| `Eligibility` | `eligible` \| `blocked{unsatisfied_predicate}` | a bare `blocked` with no named predicate is a defect |
| `Obligation` / `Convergence` | for `e3`: `human_route_authorized`, `contradictions_adjudicated` → `{converged, unsatisfied_obligations[]}` | `converge()` takes `(CaseState, tuple[Obligation, ...])` and **cannot accept `ExecutionResult`** |
| `ExecutionIntent` | `intent_ref, case_id, basis_ref, route_authorization, scope=e3, obligations_at_convergence` — a handoff document in `lane2/.handoff/` | carries a `RouteAuthorization`, never a free route field; replaceable adapter (P9) |
| `ExecutionResult` | written only by the build adapter | its `status` is read at exactly one site, as a term of *no* status rule |
| `PostBuildProof` / `Invalidation` | the governed-resolution check on the **current** basis; three invalidation kinds — a *claim*, an *evidence dependency*, a *remediation assumption* | marks are additive, never destructive; the proof marks the contradiction, never the grant |
| `CaseStatus` | `open · suspended_for_human_gate · converged · executing · awaiting_post_build_proof · closed · reopened` | `closed` requires governed resolution, never execution success; `closed` appears exactly once in a lineage |
| `EXEMPLAR_SEAM_ID` / `assert_exemplar_scope()` | `"e3"`, refused for anything else at runtime | widening = opening a gate, never editing the guard |

**Four authority classes (ADR-067-A §1.3):** *SGSL-projected* · *capability-produced* · *deterministically derived* · *human-only*. Exactly one per **leaf**. The provenance test: a pure function over existing state is derived; new information from a clock, the runtime, a tool, or a human is produced by a named authority. **Threats T1–T8 / controls C1–C8** belong to `SEC-NOTE-LANE-2-CONTROL-PLANE` — always name it.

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
- **The live graph is still `0.1.0`** (sidecar sha `d0af404f…` at the E3 baseline freeze). The `0.2.0` basis seen in the Lane 2 proof run was a *real* Lane 1 call over an *alternate sidecar copy* injected at the loader path — a moved basis for the test, not a ratified delta. The ratified `0.1.0 → 0.2.0` delta is the experiment's Phase 4 and does not exist yet.
- **`e3`'s two competing sites are labels, not symbols** (HF-001): `rpc_close_rating_slip` resolves by name and anchor; `mint_points_rpc` resolves *only* by anchor, to `rpc_accrue_on_close`. Treat `site` as ratified semantic identity and `evidence.path/anchor` as the implementation referent that survives naming drift.

## Memory layering (R10)

- **Episodic** (memori / session) *proposes* deltas.
- **Semantic** (constitution + graph) is *what is ratified true*.
- **Community** (organism header + invariants) is *what it means*.

Episodes never *are* the graph.
