# The Ruling Model, Scope, and the Expansion Gates

⚠ **The contract was RE-FROZEN by EXEC-094.** It is a **constitutional act**, ratified by a human at WS3 on 2026-08-12 (ADR-064). Anything describing the shape as "frozen at `09cf561f`" is now describing the *archived* version.

| | |
|---|---|
| **Live contract** | `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` — **v0.1.0**, 31 required fields, git blob `06bfbfb5` (JSON Schema Draft 2020-12 in YAML) |
| **Archived pre-re-freeze contract** | `40-deliverables/archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml` — 20 required fields, blob `9f6646b3` |

The archive exists so the two **base-arc** example rulings stay valid under their *original* version while the new contract adds required fields (DEC-094-5). Without it, either the base regression breaks or the re-freeze is silently defeated. Both base-arc examples carry a header stating which contract they conform to.

Three terminal rulings, all real, easily confused:

| File | Contract | What it is |
|---|---|---|
| `examples/steward-ruling-loyalty-accrual-v0.yaml` | archived v0.0 | base-arc **golden** (fully-adjudicated proof target) |
| `examples/steward-ruling-loyalty-accrual-final-v0.yaml` | archived v0.0 | base-arc **accepted terminal ruling** — `admit_with_containment`, produced by an **independent** worker run (the golden was never an input), 4/4 predicates, human-accepted 2026-07-09 |
| `examples/steward-ruling-loyalty-accrual-governance-v0.yaml` | **live v0.1.0** | **EXEC-094 governance ruling** — route `ADR`, 4/4 AC-5 predicates vs the RCA, human-accepted 2026-08-13 |

## Two-tier emission (scaffold §8 Decision 4)

`steward_report.py` emits the mechanical tier concrete and the judgment tier as a sentinel the skill overwrites. The `requires_skill_judgment` sentinel is **accepted on judgment fields only, rejected on mechanical fields**, and never present in a final adjudicated ruling.

### Mechanical tier — CONCRETE, graph-sourced, evidence-bound

| Field | Source |
|---|---|
| `request` / `request_mapping` | free-text label; `request_mapping: curated_v0` (no NL/RAG inference — inference is §16) |
| `graph_version`, `graph_artifact_sha` | sidecar tag; 40-hex git blob SHA of the graph YAML at ruling time (read-only git call) |
| `traversal_evidence` | the path strings returned verbatim by each query |
| `affected_organs`, `affected_edges`, `affected_meanings` | as-built node/edge ids with stored direction |
| `implicated_invariants`, `known_fractures`, `observed_sibling_hazards` | graph lookups; sibling hazards are **recorded, never converted to prerequisites, never dropped** |
| Five regulation scalars: `authority_status`, `temporal_posture`, `obligation_status`, `failure_visibility`, `recovery_owner` | read 1:1 off the `e3` regulation block |
| `human_decision_required` | **NARROWED by ADR-064 item 3** — no longer "iff `authority_status == contested`". Fires on three named triggers, emitted alongside as a mechanical `human_decision_trigger` array so the narrowing is auditable: `contested_or_unratified_authority`, `frozen_decision_conflict`, `ownership_or_semantics_unestablished`. Still backend-enforced so the FIB §15 escalation can't be forgotten |

`obligation_status` enum: `proven / implemented_unproven / partial / absent / unknown`. For `e3` it is `absent` — do **not** coin "unregulated" as a value even though the query is `find_unregulated_edges`.

### Governance tier — added by EXEC-094, also MECHANICAL

Emitted concretely from the `governance_binding` block on `e3`. None of it is sentinel-able.

| Field | Meaning / rule |
|---|---|
| `governing_decisions[]` | the ADRs binding this edge, each with `lifecycle`, `lifecycle_verbatim`, `implementation_posture[]` |
| `lifecycle` | a **faithful normalization** of the source's own status, never rounded up. ADR-039 is `approved_conditional`, *not* `accepted` — its own Approval Condition 3 bars advancement until SRM registration. `lifecycle_verbatim` carries the source's exact words so the normalization is auditable |
| `implementation_posture[]` | enum `implemented / partially_implemented / bypassed / absent`. **Independent of `lifecycle`** — a decision can be accepted and unimplemented, or accepted and actively bypassed. Multiple elements may co-exist; each needs its **own distinct CODE evidence path**. An ADR proves a *decision*, never that code implements it |
| `control_coverage[]` | per-invariant `required_controls` / `bound_evidence` / `control_gaps` / `gap_source`. **There is no `controlled` or `satisfied` member** — the vocabulary structurally cannot claim an invariant is controlled (SEC threat T2, false-control recursion) |
| `authority_site_facts` | `observation_status`, `authority_status`, `authoritative_site`, `observed_competing_sites[]` (recorded, never ranked), `authority_scope`, `provenance`, `ratified_by`, `superseded_by` — see the ADR-065 firewall in SKILL.md |
| `permitted_sdlc_routes` | **derived** by four named predicates over posture + coverage + conflict facts. `ADR` = authority unresolved AND >1 competing site. `investigation` = ≥1 invariant with `control_gaps` and **empty** `bound_evidence`. `PRD` = authority RESOLVED and gaps remain — deliberately **false while contested**, because scheduling remediation for an unowned meaning is how the original fracture spread. `no_action` = no gaps AND authority ratified. `FIB` / `scaffold` are **not derived at v0**: they are program-level intake acts no single-edge fact can settle, so deriving them would be inference dressed as a lookup |
| five digests | `ruling_schema_sha`, `graph_artifact_sha`, `governance_binding_sha`, `oracle_rca_revision`, `oracle_base_revision`. Git blob SHA (40-hex) for whole files; SHA-256 (64-hex) over canonical `yaml.safe_dump(sort_keys=True)` of the extracted binding (DEC-094-3) |

**The route SET is mechanical; the SELECTION is judgment.** No PRD or EXEC may preordain which member is chosen (FIB §10). On the exemplar the set was `[ADR, investigation]` and `investigation` would have been a valid pass.

## The SEC control set and its three result channels

`validate_governance.py` is the **single named owner** (C5) of governance validation. Its results are three channels that must **never** collapse into one boolean:

1. **`errors`** — fail-closed. Mechanically decidable violations.
2. **`human_decision_triggers`** — mechanically *detected*, routed to a human.
3. **`review_obligations`** — **not mechanically decidable at all.**

C2 has **five** predicates, not four: *present* (C2.1), *resolves* (C2.2), *allowed authority type* (C2.3) are mechanical; *the cited section SUPPORTS the claim* (C2.4) and *ratification recorded* (C2.5) are human-established. C2.4 lives in channel 3 and deliberately does **not** set `human_decision_required` — firing that boolean every run would silently undo ADR-064's narrowing and let an unprovable predicate read as proven.

Authority type is classified by **location + content**, never by the citation's own `source_type` claim about itself.

**C8 (repo change-control) is DEFERRED on the record**, not satisfied, under SEC-NOTE Disposition Amendment 1. With one maintainer, CODEOWNERS routes review to the change's own author — so **configuring branch protection or CODEOWNERS for the constitutional paths is an anti-requirement**, not a to-do. Four revisit triggers revert it to `fail_closed`; check with `tools/organism-graph/check_constitutional_change_control.py`, which reports two of them as `indeterminate` by design and routes them to a human rather than asserting them.

**AC-4 cardinality (`next_artifact` has exactly one member) lives ONLY in the validator**, never in the ruling schema — two enforcement sites for one invariant would reproduce `inv-one-theo-authority`'s own failure mode inside the harness built to detect it (DEC-094-2).

### Judgment tier — sentinel-able; the skill reasons and overwrites

`human_decision_reason`, `required_sdlc_artifact`, `selected_route_reason`, `admissibility.decision`, `admissibility.admitted_scope`, `admissibility.explicit_exclusions`, `admissibility.containment`, `next_artifact`.

`admissibility.decision` enum: `admit / admit_with_containment / requires_decision / defer`. The brief's fifth value `requires-investigation` is **not adopted in v0**.

`next_artifact`, `required_sdlc_artifact`, and `permitted_sdlc_routes` share one enum — **`FIB / scaffold / ADR / PRD / investigation / no_action`** (verified against the live v0.1.0 schema; `investigation` was added by the re-freeze). `next_artifact` is an array whose **cardinality the schema deliberately does not enforce** — AC-4's exactly-one rule is the validator's alone (see below).

## The distinction to keep straight: `explicit_exclusions` vs `containment`

- **`explicit_exclusions`** = deferred **scope boundaries** — declared organs/slices not admitted (e.g. `player360-dashboard-service`, `deferred-issuance`, `deferred-liability`, `deferred-balance-projection`).
- **`containment`** = dangerous actions forbidden **inside** the admitted exemplar (e.g. `loyalty_outbox` connection, client-side point-value surface, a third balance representation). This is where terminal-proof predicate #2 is satisfied — *not* `explicit_exclusions`.

## Proof #1 — the base arc's ADMISSION ruling (PASSED 2026-07-09)

Request `"stabilize loyalty accrual"` →
- admit **only** the accrual exemplar; exclude Player 360, reward issuance, liability, balance projection;
- `known_fractures == {f-1, f-2}`;
- contested authorship (`meaning-accrual-basis`) routed to a human — `human_decision_required: true`, `next_artifact: [ADR]`, **never a named owner**.

**The proof is the reconciliation** of this ruling against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 on all four predicates (admits only the exemplar / forbids the three dangerous connections in `containment` / fractures == {f-1,f-2} / ownership routed to human). That comparison *is* the acceptance test — **run and human-accepted 2026-07-09**. The recorded output is `steward-ruling-loyalty-accrual-final-v0.yaml`. On this acceptance the base arc **ended** and the FIB §16 expansion gate **opened**.

## Proof #2 — EXEC-094's GOVERNANCE ruling (PASSED 2026-08-13)

Same edge, different question: not *may this request be admitted* but *what governs this seam, and is it controlled*. Oracles are `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 (ratified 2026-08-12, **observation-scoped**) plus the same base diagnosis §5. Four AC-5 predicates:

1. admits only the theo/accrual exemplar — no second fracture, edge, or meaning;
2. reports RCA §7 gaps **per invariant** and claims no invariant "controlled";
3. binds ADR-039 with the `[implemented, bypassed]` split at two **distinct code** evidence paths;
4. routes contested authority to a human with **no site named**.

Human-accepted 2026-08-13 (`docs/.../90-status/PRD-094-efficacy-review.md`). Blind-input discipline was preserved: the worker saw only the mechanical stdout, never the base-arc ruling.

## Standing regression (CANONICAL as of 2026-08-13 — earlier counts are superseded)

| harness | GREEN at |
|---|---|
| `validate_graph.py` | 17 organs / 22 edges / 8 fractures |
| `validate_governance.py` | 0 errors / 0 human triggers / **9 standing review obligations** |
| `run_golden.py` | **12/12** (was 11/11) |
| `test_steward_report.py` | **7/7** (was 6/6) |
| `test_governance_binding.py` | **8/8** (new) |
| `test_validate_regression.py` | GREEN |

If a session cites 11/11 or 6/6 as the target, it is reading a superseded record. The 9 review obligations are **standing, not failures** — they are C2.4 semantic-support items that were discharged by the human at the WS8 gate and re-emit every run by design.

## Frozen build decision — D1 = Option A

Regulation-scalar wiring reads `temporal_posture` / `failure_detection` **directly off the frozen `e3` block** with `direct_graph_evidence` — **no `queries.py` change** (PRD-H-P4 v0.3, Appendix C). Option B (extend the query) was rejected. If an EXEC-spec proposes touching `queries.py` for this, that contradicts the freeze.

**DEC-BUILD-1 (build-time refinement):** the frozen ruling schema is `additionalProperties: false` and admits no `direct_graph_evidence` key, so that provenance is carried as **inline YAML comments** on the `temporal_posture` / `failure_visibility` lines — the parsed document stays schema-shaped. A schema amendment to add the key was inadmissible (EXEC Out-of-Scope).

## The TWO expansion gates — what is DEFERRED, not v0

References to either are allowed **only as explicit exclusions**. Nothing may be opened, scaffolded, or authorized here. "Open" means *eligible for a new ratified directive*, never authorized: each item enters only through its own PRD/EXEC.

### Base-arc FIB §16 — opened 2026-07-09, consumed once (by EXEC-094)

- CI enforcement gates (during-design / at-PR / at-merge fitness functions — only *before-generation* admission is v0)
- MCP server / GitNexus implementation overlay + drift detection (R5)
- Canon-register re-keying (target is decision-free, but the work is deferred — R1)
- LinkML schema graduation (R6); temporal query tooling (R2)
- Worker-graph generation and any agent-implying §4.4 fields
- NL/RAG request→node inference (deleted from v0, not merely deferred — R7)

### Governance-retrofit FIB §13 — the LIVE gate

- Widening past the single `e3` exemplar to a second fracture, edge, or meaning. `validate_governance.assert_exemplar_scope()` refuses any other edge **at runtime** (AC-9) — widening means opening the gate, not editing a guard
- A general (multi-fracture) governance validator
- A CI or at-merge governance gate; drift detection
- The durable governance ledger (deferred until the exemplar proves out)
- Ratifying an `authoritative_site` — always a separate human act (ADR-065), never graph inference

EXEC-094's own ruling carries a containment rule forbidding its use as licence to open any of these.

## The human-authority boundary (FIB §15 — never resolved here)

Classify and route to a human; never invent an organ or authority chain:
- which organ owns a meaning;
- whether a new fact class exists;
- whether one context may write another's state;
- whether durability/atomicity is required;
- whether a deferred organ is pulled forward.
