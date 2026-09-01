---
id: PRD-095
title: Software Governance Semantic Layer — Lane 1 v0 Exemplar (e3)
owner: Vladimir Ivanov
status: Approved — minor corrections applied (v0.3), freeze-ready
created: 2026-08-31
scope_authority: FIB-software-governance-semantic-layer-AUTHORITATIVE.md (ratified 2026-08-17, corrected 2026-08-29)
design_authority: agentic-harness-authority
intake_ref: docs/00-vision/agentic-loop/SGSL/00-authority/FIB-software-governance-semantic-layer-AUTHORITATIVE.md
structured_ref: null   # no FIB-S JSON; single-doc FIB serves as scope authority (recorded deviation, same as PRD-094)
adr_refs: [ADR-066, ADR-064, ADR-065]   # ADR-066 is this PRD's primary constraint (containment/judgment boundary); ADR-064/065 referenced, not re-decided.
renders_derived_value_surface: false
---

# PRD-095: Software Governance Semantic Layer — Lane 1 v0 Exemplar (e3)

> **One conformity test governs every workstream below:** for every proposed SGSL behavior, identify whether it **exposes, composes, normalizes, types, or bounds** existing deterministic capability. If it instead **chooses, ratifies, or introduces a new governance decision**, it has crossed ADR-066. This PRD is the second drafting pass — a first draft (v0.1, discarded) made real architectural commitments inline before the containment boundary was ratified; ADR-066 now exists precisely so this pass has a fixed line to check against rather than re-deriving intent from FIB prose.

## 1. Summary

Wrap the already-proven Constitutional Graph Steward substrate — `queries.py`'s 12 traversals, `steward_report.py`'s mechanical/governance-tier assembly, `validate_governance.py`'s deterministic rule engine — behind a new, documented semantic contract, over the single existing `e3` seam only. Per ADR-066, every workstream below is checked against one boundary: existing mechanics are consumed (imported/invoked/composed), never duplicated; `evaluate_seam` checks what governance permits, it never selects among permitted alternatives; nothing here ratifies authority, mutates the graph, or opens a Lane 2/3 capability. The one genuinely new capability, `get_evidence`, is scoped as thin plumbing with a stable, non-positional identity scheme — not a second evidence model. A candidate `semantic_mediation` schema is assembled but does not become authoritative until Gate H9, a separate human ratification act.

## 2. Governing decisions (referenced, not re-decided)

1. **ADR-066** — SGSL Programmatic-Interface Responsibility and Judgment Boundary. The primary constraint on this PRD: existing mechanics / SGSL interface / judgment tier are three contained responsibilities; `evaluate_seam` is ratified as checking-only; existing modules are read-only dependencies (import/invoke/compose, never copied). Every workstream in §Appendix B states which ADR-066 verb it satisfies.
2. **ADR-064** — the ruling-schema re-freeze (v0.1.0 governance tier). The contract SGSL wraps; this PRD does not amend it.
3. **ADR-065** — the observed-vs-ratified authority firewall. SGSL's authority fields are copied through unmodified.
4. **New, produced by this PRD's own EXEC-SPEC (not yet numbered).** A `semantic_mediation`-schema-freeze ADR, parallel in kind to ADR-064, ratifying the candidate contract (WS7) as authoritative. Modeled as **Gate H9** — a human-ratification gate between WS8 (parity proof) and efficacy review, not an implementation workstream (an EXEC agent can prepare the candidate; only a human can pass the gate).

## 3. User flows

**Happy path — governance query + seam evaluation on the `e3` exemplar.**
1. A caller invokes `query_governance("stabilize loyalty accrual")`. The module invokes `steward_report.build_ruling` directly with the one curated request string and reshapes its output into the new typed envelope — no code is extracted or relocated from `steward_report.py`; the existing function is called as-is (ADR-066: consumed, not duplicated).
2. The caller invokes `evaluate_seam("e3")`. The module wraps `derive_permitted_sdlc_routes` / `derive_human_decision_triggers` / `validate_governance.py` to return the permitted-route *set*, escalation triggers, and constraint findings. The returned type has no field capable of holding a selected route or a `selected_route_reason` — the boundary is enforced by the shape of the contract itself, not only by convention.
3. The caller invokes `get_evidence(claim_id="inv-one-theo-authority")` — an existing semantic identifier, not a positional path — and receives the same evidence data `steward_report.py` already carries, addressed directly.
4. Both exemplars (contested-authority; settled-authority via `e3`'s own admission dimension) are reconciled against the two terminal oracle files → human efficacy review, gated by Gate H9 for the contract itself.

**Unhappy path A — request outside `e3` (typed result, not exception).** Any `subject`/`seam_id` other than the one curated `e3` mapping returns a typed `unsupported_scope` result rather than raising `StewardReportError`. Deliberate behavioral change from the wrapped CLI — the new contract never leaks a Python exception across its public boundary.

**Unhappy path B — structural integrity failure on an admitted graph (fail-closed, unchanged).** A missing edge, missing `governance_binding`, empty `governed_by`, or empty permitted-route set surfaces as `internal_failure` — these indicate the graph itself is inconsistent, not that the caller asked an out-of-scope question, and are distinguished from `unsupported_scope` for exactly that reason.

## 4. Acceptance criteria (verifiable)

| AC | Obligation | Proof |
|---|---|---|
| AC-1 | P1 parity, governance-tier oracle | `query_governance` + `evaluate_seam` jointly reproduce **every material governance conclusion and evidence-bearing field required for semantic parity** with `steward-ruling-loyalty-accrual-governance-v0.yaml`: `authority_status: contested`, `authoritative_site: null`, `human_decision_required: true`, `human_decision_trigger` (3 items), `permitted_sdlc_routes: [ADR, investigation]`, `governing_decisions`/`control_coverage`/`authority_site_facts`. This is semantic parity, not literal every-field/byte-level contract duplication — the new envelope may normalize field names or wrap the source ruling (see AC-1a on `selected_route_reason`). |
| AC-1a | `selected_route_reason` disambiguation | **`selected_route_reason` may remain present only as a field of a wrapped historical/source ruling that `query_governance` returns; it is never authored or returned as an `evaluate_seam` result field.** `evaluate_seam`'s own typed result has no such field at all (AC-8) — the two statements resolve to one rule: source-ruling data may be echoed through `query_governance` as historical fact, but SGSL never *produces* a route selection or reason of its own, on either operation. |
| AC-2 | P1 parity, pre-governance-tier oracle | The same calls reproduce the facts `steward-ruling-loyalty-accrual-final-v0.yaml` is structurally capable of expressing — confirmed by direct inspection, not inherited FIB prose (see Discovery Finding below): `authority_status: contested`, `human_decision_required: true`, `admissibility.decision: admit_with_containment`, `next_artifact: [ADR]`, `affected_organs`/`edges`/`meanings`, `implicated_invariants`, `known_fractures`, `observed_sibling_hazards`. |
| AC-3 | P2 machine consumability | No result field requires prose parsing; every P2-named datum is a typed field on the new contract. |
| AC-4 | P3 evidence traceability, **finding-level, not envelope-collapsed** | Every blocking conclusion cites structured evidence; every finding/evidence item carries its own `claim_id`; a finding with empty `bound_evidence` retains `status: insufficient_evidence` **at the finding level** — this must never be silently collapsed into a single envelope-wide status (see AC-9). |
| AC-5 | P4 boundary preservation | Zero writes to any existing organism-graph module or database table across the test suite; no `authoritative_site` assigned; any subject/seam outside `e3` returns `unsupported_scope` rather than raising. |
| AC-6 | P5 storage abstraction | No test or caller imports `networkx` or touches a `MultiDiGraph` through the new module's public surface. |
| AC-7 | P6 repeatable invocation | Calling all three operations twice against the same admitted graph state produces **structurally and value-identical results under a canonical serialization defined by WS7** — not raw Python-object byte-identity, which is not itself a meaningful invariant absent a specified serialization. |
| AC-8 | `evaluate_seam` judgment boundary (ADR-066) | **Observable-contract test, not a call-graph proof.** The typed result of `evaluate_seam` has no field capable of holding a selected route; `selected_route_reason` is absent from the SGSL contract entirely (a Steward-worker-skill field, never SGSL's); the module's own import/dependency list contains nothing that performs route selection or sets `admissibility.*`. |
| AC-9 | Governed-uncertainty taxonomy, **finding-aware** | Each of the 7 typed states (Appendix C) is reachable by at least one constructed test input; `insufficient_evidence` at the envelope level fires only when the insufficiency blocks the requested operation from reaching its governing conclusion — a single finding's empty evidence does not automatically collapse the whole result to `insufficient_evidence` (AC-4). |
| AC-10 | Existing-module containment | A content-hash check across the five core `tools/organism-graph/` modules is identical before and after this feature's package is added. This is a design consequence, not merely a test: WS1 calls `build_ruling` directly rather than "extracting" any of its logic, so there is no code to relocate in the first place. |
| AC-11 | Candidate-schema discipline | Until Gate H9 passes, all code/docs label `semantic_mediation` "candidate"; nothing in the build treats it as authoritative. |
| AC-12 | ADR-066 conformity | Every implementation workstream SHALL identify its ADR-066 conformity verb(s) and existing-symbol basis; DA/EXEC review SHALL reject any workstream whose behavior cannot be explained entirely as **expose**, **compose**, **normalize**, **type**, or **bound** existing deterministic capability. |

### Discovery Finding (both oracle files inspected directly)

`steward-ruling-loyalty-accrual-final-v0.yaml` carries no `governing_decisions`, `control_coverage`, `authority_site_facts`, or `authoritative_site` field at any nesting level. `authority_status: contested` and `human_decision_required: true` are present, verbatim, in **both** files (`final-v0.yaml` lines 55/60; `governance-v0.yaml` lines 51/56) — the flat pre-governance-tier fields predate the v0.1.0 governance block and are not in tension with its absence. These are the confirmed cross-oracle comparison points for AC-1/AC-2.

## 5. Out of scope (ADR-066 + FIB §7/§8/§13)

- `evaluate_seam`'s generative/selection direction — permanently, per ADR-066, not a re-litigable PRD choice.
- Any edit, extraction-as-relocation, or reimplementation of `queries.py`, `steward_report.py`, `validate_governance.py`, `load_graph.py`, or `validate_graph.py` — they are read-only dependencies (ADR-066).
- `check_conformance` — gap map disposition NEW, fails the "trivial to add" bar for an optional capability; deferred.
- Any MCP server, REST endpoint, or transport binding beyond an in-process Python module.
- Widening past the `e3` exemplar; any second seam, edge, or meaning.
- Any write action — ratifying authority, mutating the graph, amending an ADR from inference.
- `semantic_mediation` becoming authoritative without Gate H9.
- Any Lane 2/3 capability (scheduling, orchestration, execution graph).
- A new reasoning engine, ontology expansion, or graph redesign (ADR-066's explicit non-authorization list).

## 6. Data classification

**Operational / governance-integrity — no PII, no financial values, no runtime data.** No database storage; the module reads Git-versioned governance artifacts and in-memory graph state only. Same posture as the sibling retrofit feature (PRD-094 §6).

## 7. Feature Classification and Transport Selection

Re-derived here, not cited from PRD-094, per PRD-094's own recorded non-precedent note.

| Field | Value |
|---|---|
| `primary_classification` | **support_tooling** (decision-tree step-8 branch_no) |
| `secondary_classifications` | None |
| `authors_domain_fact` (ADM-4) | **false** — authors a semantic contract over governance artifacts, not a domain fact |
| `emits_projection_input` (ADM-5) | **false** |
| `requires_transactional_outbox` (ADM-6) | **false** |
| `consumes_outbox_events` (ADM-7) | **false** |
| `renders_financial_surface_values` (ADM-8) | **false** |
| `selected_transport` | **none_no_domain_transport** |
| `narrowest_valid_transport_justification` | Read-only; mutates no table, service, or event. FIB §6.10 requires only an in-process programmatic interface for v0. Decision tree dead-ends at step 8 (branch_no), same outcome class as PRD-094. |
| `rejected_mechanisms` | MCP server, REST/RPC, outbox (no projection input), UI (no surface) — all named and explicitly deferred by ADR-066 and the FIB. |
| `new surface/actor/integration/workflow` (ADM-9) | **true** — the candidate `semantic_mediation` contract is a new governance-facing surface |
| `fib_amendment_required` / reference (ADM-10) | The ratified FIB §7 is the amendment vehicle; ADR-066 constrains but does not amend it. |

**Non-precedent note (carried forward from PRD-094):** this re-derivation does not itself make `support_tooling` an accepted `primary_classification` enum value.

## 8. Definition of Done

- [x] AC-1…AC-12 all verifiable and green.
- [x] Every Appendix B workstream carries its ADR-066 verb tag and existing-symbol mapping; DA/review confirms none crosses into "chooses/ratifies/introduces a new governance decision."
- [x] Zero edits to any existing `tools/organism-graph/` module (AC-10).
- [x] `evaluate_seam`'s shipped type has no field capable of expressing a selected route (AC-8).
- [x] `get_evidence`'s `claim_id` is a semantic identifier, never a bare positional path (Appendix A item 2).
- [x] Per-finding `insufficient_evidence` is never auto-collapsed to envelope-level status (AC-4/AC-9).
- [x] `check_conformance` explicitly deferred with reason on the record.
- [x] Gate H9 (schema ratification) passed as a human act, sequenced after WS8, before efficacy review — not completed by an implementation agent. Re-ratified 2026-09-01 (efficacy-review oracle-congruence gap: 4 fields added).
- [x] Human efficacy review accepts both exemplars against P1–P6. Accepted 2026-09-01, after independent oracle-congruence verification surfaced and closed a real gap (see ratification record Addendum 2).
- [x] DA review passed (no unresolved P0). All 3 findings (A/B/C) resolved 2026-09-01.

## 9. Handoff

On `prd-approved`: `/build PRD-095`. The EXEC-SPEC realizes WS1–WS8 (Appendix B), the parity test suite, and Gate H9; feature-pipeline stops here per this arc's convention (matches PRD-094 §9).

---

## Appendix A: PRD-level design decisions (ADR-066 left these open; decided here)

1. **Module location and naming.** New package at `tools/organism-graph/sgsl/` — co-located with the substrate it wraps, isolated in its own subpackage so nothing there is mistaken for edited existing machinery. Modules: `contract.py` (typed request/response dataclasses), `service.py` (`query_governance`/`evaluate_seam`/`get_evidence`/optional `trace_authority`), `evidence.py` (the `get_evidence` lookup), `derivation.py` (WS4's provenance helper).
2. **`get_evidence` / `claim_id` identity scheme.** `claim_id` is an **existing semantic identifier** — `finding_id`, `rule_id`, `control_id`, `invariant_id`, or `edge_id`, whichever the underlying finding already carries (e.g. `"inv-one-theo-authority"`, `"e3"`). A positional locator (e.g. `control_coverage[1].bound_evidence[0]`) may be included as an additional `source_path` field for debugging convenience, but is **never** the identity — collection position is not stable, and `get_evidence` is meant to give agents a durable access contract, not one that breaks on harmless reordering.
3. **Governed-uncertainty taxonomy mapping** (Appendix C) — finding-level status preserved; envelope-level `insufficient_evidence` reserved for cases that actually block the governing conclusion.
4. **Determinism/equality definition (AC-7).** Equality is structural/value-identity over the typed result; WS7 defines one canonical serialization (matching the existing CLI's YAML-dump convention) for callers who want byte-level comparison — applied *after* canonicalization, never claimed of raw Python objects.
5. **`semantic_mediation` ratification sequencing.** Gate H9, after WS8's parity proof, before efficacy review — later than ADR-064's mid-build precedent, deliberately, because here the contract being ratified is the thing the parity proof validates.
6. **`evaluate_seam` judgment-boundary test strategy (AC-8).** An observable-contract + import-allowlist check, not a static call-graph analyzer — deterministic, enforceable, proportionate to what is actually being guaranteed.

## Appendix B: Implementation Plan (informative — realized formally in EXEC-SPEC; each workstream tagged with its ADR-066 conformity verb)

| WS | Capability | Existing symbol(s) | Gap map disposition | ADR-066 verb(s) | Note |
|---|---|---|---|---|---|
| WS1 | `query_governance` | `steward_report.build_ruling` (550–727); `queries.py`'s 12 primitives | EXTRACT + COMPOSE | **exposes**, **composes** | Invoked directly with the one curated request string (`"stabilize loyalty accrual"`) and reshaped into the new envelope — no code relocated out of `steward_report.py`. Cardinality-1 subject resolution is sufficient for the `e3` proof (FIB §9.1 scope note); no general subject resolver is built. |
| WS2 | `evaluate_seam` (checking only) | `derive_permitted_sdlc_routes` / `derive_human_decision_triggers` (450–547); `validate_governance.py` (401–628) | RETAIN | **exposes**, **types**, **bounds** | Wraps, never reimplements. The returned type structurally excludes a selected-route field — the judgment boundary is enforced by the contract shape (AC-8), not only by a rule someone must remember. |
| WS3 | `get_evidence` | `QueryResult.traversal_evidence`; `steward_report.py`'s per-block `evidence_path`/`evidence_anchor` (284–447); `validate_governance._anchor_resolves` (226–243) | NEW (plumbing) over RETAIN/COMPOSE (data model) | **exposes**, **normalizes** | Narrow `claim_id` lookup (Appendix A item 2). No evidence store/ledger/graph. |
| WS4 | Derivation provenance field | `_annotate_direct_read_provenance` (219–241); docstring facts (e.g. "DEC-094-4") | EXTRACT | **exposes**, **types** | Promotes an already-true, already-documented fact to a typed field — not a new fact. |
| WS5 | Per-finding `focus_ref`/identity uniformity | `observed_competing_sites[]`/`implementation_posture[]` bindings; `control_coverage[]`'s `bound_evidence`/`gap_source` | ADAPT | **normalizes** | Uniform key naming in the new contract only; no new binding mechanism. |
| WS6 | Governed-uncertainty taxonomy | `StewardReportError` + exit codes (130–131); `authority_status: contested`; `admissibility.decision` enum | NEW | **types** | Per ADR-066's own clarification: typing the presence/absence of a mechanical answer is not introducing a new governance decision. Finding-level status preserved (Appendix A item 3). |
| WS7 | Candidate `semantic_mediation` envelope | `STEWARD-RULING-SCHEMA-v0.yaml`'s 31-field structure | RETAIN (separations) + assemble | **bounds**, **types** | Preserves `control_coverage`/`authority_site_facts` as separate blocks and the `permitted_sdlc_routes`/`required_sdlc_artifact`/`selected_route_reason` three-way split **as historical/source fields `query_governance` may echo from the wrapped ruling** (AC-1a) — `evaluate_seam`'s own result never carries `selected_route_reason` (AC-8). `next_capability` additive only. |
| WS8 | Parity proof | Both oracle files; `run_golden.py`/`test_steward_report.py` test-harness style | RETAIN (test style) | **bounds** | AC-1, AC-2, using the confirmed Discovery Finding. |
| WS-Opt-A | `trace_authority` (optional) | `queries.get_regulatory_status` (196–211); `steward_report.build_authority_site_facts` (402–447) | COMPOSE | **composes** | Include only if WS1–WS8 land with margin. |
| — | `check_conformance` (optional) | `implementation_posture[]` (pre-authored lookup only) | NEW, fails triviality bar | — | **Deferred**, not a workstream. |
| **Gate H9** | `semantic_mediation` ratification | ADR-064 (pattern precedent, not content) | new ADR-class act | n/a — this is the boundary the verbs are checked against, not a verb itself | Positioned after WS8, before efficacy review. EXEC may prepare the candidate; only a human passes the gate. |

```text
WS1 ── WS2 ── WS3 ── WS4 ── WS5 ── WS6 ── WS7
                                          │
                                          ▼
                                        WS8 (parity proof)
                                          │
                                          ▼
                                  GATE H9 (human ratification)
                                          │
                                          ▼
                                  human efficacy review
```

## Appendix C: Governed-uncertainty taxonomy mapping (resolves Appendix A item 3 / AC-9)

| Typed state | Level | Existing signal it replaces or promotes |
|---|---|---|
| `unsupported_scope` | envelope | Today: `StewardReportError` on an uncurated request, exit non-zero. New: typed result, no exception. |
| `internal_failure` | envelope | Today: `StewardReportError` on missing edge/`governance_binding`/empty `governed_by`/empty permitted-route set — unchanged as fail-closed, re-typed. |
| `contested` | envelope + finding | Today: `authority_status: contested` (already an enum member) — promoted to top-level `status` as well as retained on `authority_site_facts`. |
| `insufficient_evidence` | **finding-level by default**; envelope-level only if the insufficiency blocks the governing conclusion | Today: a `control_coverage[]` entry with empty `bound_evidence`, already emitted as a finding, never as omission (SEC-T2 discipline). This taxonomy names that condition; it does not change *where* it lives. |
| `conformant` | envelope | New at this level: `validate_governance.py` finds zero errors AND no escalation trigger fires. |
| `non_conformant` | envelope | New at this level: `validate_governance.py` returns one or more `errors`. |
| `invalid_request` | envelope | New: malformed caller input — never reaches graph evaluation. |

## Appendix D: Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 0.1 | 2026-08-31 | Vladimir Ivanov (via `prd-writer`) | Initial draft, post FIB correction. **Discarded** — audit found the draft crossed architectural-decision boundaries (module read-only invariant vs. "extract logic" wording; positional dot-paths as claim identity) that should have been settled by an ADR first. |
| 0.2 | 2026-08-31 | Vladimir Ivanov (via `prd-writer`) | Rewritten grounded in ADR-066. Applies the ADR-066 conformity test to every workstream; fixes all four flaws the audit found in v0.1 (module-boundary ambiguity resolved by design — WS1 calls `build_ruling` directly rather than "extracting"; `claim_id` uses semantic identifiers, not positional paths; uncertainty taxonomy preserves finding-level status; schema ratification modeled as Gate H9, not a workstream). |
| 0.3 | 2026-08-31 | Vladimir Ivanov | **Approved with minor corrections.** AC-12 tightened from a tagging exercise to a conformity obligation DA/EXEC review enforces; AC-1 softened from "reproduce every field" to "every material governance conclusion and evidence-bearing field required for semantic parity" (semantic, not byte-level, parity — the PRD's own stated intent, now stated precisely); AC-1a added to resolve an implicit tension between WS7 (preserves `selected_route_reason` in the wrapped envelope) and AC-8 (`evaluate_seam` never emits it) — `query_governance` may echo it as historical/source fact; `evaluate_seam`'s own result never carries it. |
