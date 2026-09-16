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
| `test_validate_regression.py` | GREEN (2/2) |
| `test_sgsl_parity.py` (EXEC-095) | **11/11** |
| `test_sgsl_assembler.py` (EXEC-096) | **10/10** |
| **Lane 2 gates (EXEC-097)** — `verify_lane2_script_tests.py` (O-2 guard) · 11 `test_lane2_*.py` · `verify_requirements_delta.py` · `verify_lane2_runtime_pin.py` (7/7) · containment comparison · sgsl-regression ×5 under system `python3` · EXEC-097 validator | **all exit 0** under `tools/organism-graph/.venv/bin/python`, one module at a time |

If a session cites 11/11 or 6/6 as the *golden/steward-report* target, it is reading a superseded record. The 9 review obligations are **standing, not failures** — they are C2.4 semantic-support items that were discharged by the human at the WS8 gate and re-emit every run by design. **For anything under Lane 2, the evidence is the canonical runner's exit code — a pytest pass count is inadmissible**, and `python3 test_lane2_*.py` is a double false green (glob runs one file; system `python3` has no `langgraph`, so a pytest-idiom module defines tests and never calls them).

## Frozen build decision — D1 = Option A

Regulation-scalar wiring reads `temporal_posture` / `failure_detection` **directly off the frozen `e3` block** with `direct_graph_evidence` — **no `queries.py` change** (PRD-H-P4 v0.3, Appendix C). Option B (extend the query) was rejected. If an EXEC-spec proposes touching `queries.py` for this, that contradicts the freeze.

**DEC-BUILD-1 (build-time refinement):** the frozen ruling schema is `additionalProperties: false` and admits no `direct_graph_evidence` key, so that provenance is carried as **inline YAML comments** on the `temporal_posture` / `failure_visibility` lines — the parsed document stays schema-shaped. A schema amendment to add the key was inadmissible (EXEC Out-of-Scope).

## The THREE expansion gates — what is DEFERRED, not v0

References to any are allowed **only as explicit exclusions**. Nothing may be opened, scaffolded, or authorized here. "Open" means *eligible for a new ratified directive*, never authorized: each item enters only through its own PRD/EXEC.

**Disambiguation — two of the three share the section number "§13" in unrelated documents. Always name the FIB.**

| | Base-arc FIB §16 | `FIB-org-graph-governance-retrofit` §13 | `FIB-software-governance-semantic-layer-AUTHORITATIVE` §13 |
|---|---|---|---|
| Gates | base-arc CI/tooling/inference items | governance-validator/ledger/multi-fracture items | Lane 2 (coordination) / Lane 3 (execution) |
| Opened | 2026-07-09 | 2026-08-12 | 2026-08-17, corrected 2026-08-29 |
| Consumed | once, by EXEC-094 | not yet | **Lane 2: entered 2026-09-02** via ratified `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE` and **consumed by EXEC-097 (closed 2026-09-05)** — one `e3` exemplar, arc STOPS. **Lane 3: not yet** |

### Base-arc FIB §16 — opened 2026-07-09, consumed once (by EXEC-094)

- CI enforcement gates (during-design / at-PR / at-merge fitness functions — only *before-generation* admission is v0)
- MCP server / GitNexus implementation overlay + drift detection (R5)
- Canon-register re-keying (target is decision-free, but the work is deferred — R1)
- LinkML schema graduation (R6); temporal query tooling (R2)
- Worker-graph generation and any agent-implying §4.4 fields
- NL/RAG request→node inference (deleted from v0, not merely deferred — R7)

### Governance-retrofit FIB §13

- Widening past the single `e3` exemplar to a second fracture, edge, or meaning. `validate_governance.assert_exemplar_scope()` refuses any other edge **at runtime** (AC-9) — widening means opening the gate, not editing a guard
- A general (multi-fracture) governance validator
- A CI or at-merge governance gate; drift detection
- The durable governance ledger (deferred until the exemplar proves out)
- Ratifying an `authoritative_site` — always a separate human act (ADR-065), never graph inference

EXEC-094's own ruling carries a containment rule forbidding its use as licence to open any of these.

### SGSL FIB's own §13 — split: Lane 2 opened and consumed, Lane 3 shut

- Lane 2: the coordination plane / case blackboard / capability selection across multiple SGSL calls — **delivered as one bounded exemplar by EXEC-097**
- Lane 3: the execution graph — **still gated**
- Any capability that would let a caller (agent or otherwise) select among `permitted_sdlc_routes` rather than merely read the set — this is ADR-066's boundary, not a separate rule, and Lane 2 honoured it structurally: `CaseState` has no field for a Lane-2 choice, and the only lawful selection for `e3` is a human's HG-4 through `grant-gate`
- Widening `evaluate_seam`/`query_governance`/`get_evidence` beyond the single `e3` seam

WS_EFFICACY accepting the Lane-1 exemplar pair against P1–P6 satisfied the SGSL FIB's own named unlocking condition for this gate's *eligibility* — it did not authorize a directive to enter it. The semantic-mediation assembler was a **prerequisite** for Lane 2, named by its own directive, and that directive was explicit that it authorized nothing beyond itself.

**That prerequisite was DELIVERED (EXEC-096, closed 2026-09-02, build `62bfaf22`), and the Lane 2 subsection was then OPENED the same day** by human ratification of `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE`. The sequence matters and is worth stating precisely, because the shortcut through it still sounds correct: *the assembler exists, so Lane 2's blocker is gone, so Lane 2 may start.* That reasoning was wrong then and remains wrong as a rule — satisfying a prerequisite makes a gate **eligible**, never authorized. What opened this one was the ratified FIB, an independent human act, which also explicitly accepted the distinction between *embedding the OSS library as bounded mechanics* (authorized, one exemplar) and *adopting a LangGraph-style orchestration platform* (still deferred, an expansion trigger).

**EXEC-097 then consumed the opening and closed 2026-09-05 with the disposition STOP HERE.** What remains an expansion trigger *after* Lane 2, each needing a successor FIB or an amendment — never an inference from the exemplar having worked:
- a second seam (`assert_exemplar_scope()` refuses any edge but `e3` at runtime; widening means opening a gate, never editing the guard)
- a reusable coordination framework, a capability registry, a rule engine, a router, a policy DSL (P11a-ii counted 124 defined constructs against 112 exercised — the smallness predicate is sensitive to two lines)
- cross-case scheduling, distributed coordinators, any concurrency-safety claim (not exercised)
- adopting the LangGraph Platform/Server, its client SDK, a hosted control plane, or LangSmith coupling (denied, ADR-067-B §2.3)
- any Lane 3 responsibility inside Lane 2 (workstream execution, retry/resume mechanics, execution-specific gates)
- an SRM entry, migration, RLS policy, or UI surface for the case store — or any operator surface beyond the three-command CLI
- amending the Lane 1 envelope from Lane 2 (ADR-067-D §4.4) or minting a digest / snapshot identity locally (SEC C4)

**Lane 3's subsection is still shut**, and the same rule applies to it verbatim. Nothing about Lane 2's opening *or completion* bears on it. `LANE-2/30-reference/LANE-3-DIRECTION-PROVISIONAL.md` is direction only; the experiment's Phase 4 ruling (thin / detailed / hybrid) is what will shape a Lane 3 directive, if one is written.

## The Lane 2 / ADR-067 coordination boundary (teacher altitude — mechanism lives in `delt-python-harness/references/`)

**ADR-067** (`docs/80-adrs/ADR-067-lane-2-coordination-boundary.md`, Accepted 2026-09-02, owner Human; cite as `ADR-067-A §1.3`, never a bare section) was pre-fired as **REQUIRED** by the Lane 2 FIB §J because the generic pipeline's "ADR (if needed)" gate had already failed once in this family — PRD-095 drifted straight to PRD and a human caught it. It defines no schema, field list, persistence placement, or package layout; those are PRD/EXEC content.

| Sub-decision | What it freezes | The structural form it took |
|---|---|---|
| **-A Coordination authority** | Lawful verbs *expose · compose · order · bound*; forbidden *choose · ratify · reinterpret · invent · promote · mutate* (§1.1). Four structural negatives (§1.2). Four field-authority classes, exactly one per leaf (§1.3). Humans pass gates (§1.5) | no route field in `CaseState`; one `RouteAuthorization` constructor; `converge()` cannot take `ExecutionResult`; deep-immutable projection; 22 assignments enforced at the write path |
| **-B Runtime and reopening** | Embedded OSS library only; Platform/Server/LangSmith denied. Documentation-authority rule (§2.3). Exact pin as evidentiary baseline (§2.4). Comparative re-examination trigger (§2.8) | `langgraph==1.2.11` + `checkpoint-sqlite==3.1.1`; context7 on the OSS surface, in-phase, or "probe-only"; GATE_R6 fired §2.8 and narrowed the rationale to R3/R4/R5 |
| **-C Execution boundary** | Convergence hands bounded intent to execution without absorbing execution's responsibilities | `ExecutionIntent` as a handoff document in `lane2/.handoff/`; `/build` consumes; cycle 2 ran on a different adapter with zero coordination change (P9) |
| **-D Durable semantic identity** | No Lane 2 artifact amends the Lane 1 contract (§4.4). Freshness, not digests, for v0 (§4.5) | `ImmutableProjection` on the Lane 2 side; resume/gate/proof each re-run `semantic_mediation`, compare, invalidate, then progress; a stale grant is `superseded: true` and cannot construct `HumanGateGranted` |

**Threats and controls (`SEC-NOTE-LANE-2-CONTROL-PLANE`, one line each — name the SEC note; these C-numbers collide with the retrofit's):** T1 checkpoint becomes a shadow governance DB (*drift, not attack — highest likelihood*) / C1 checkpoint is a cache · T2 forged or replayed gate decision / C2 bound to case **and** checkpoint · T3 unbounded write authority / C3 per-field authority enforced, not documented · T4 stale basis undetectable / C4 basis re-established on resume, no local digests · T5 authority capture via `CaseState` / C5 structural absence · T6 accidental second SGSL / C6 `semantic_mediation()` sole intake · T7 execution success mistaken for resolution / C7 convergence is a governance predicate · T8 filesystem-layering rule widened / C8 placement outside `sgsl/`.

**The proof oracle was frozen before the PRD** (`LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md`, 2026-09-02): 12 predicates, 14 checks, every one naming an artifact or observation *outside* the build; **P11a-i / P11a-ii / P11b non-discretionary**; amendment rule 3 permits widening only. Admissibility: a pytest pass count is inadmissible (SGSL modules *return* failure lists — 19/19 green under pytest at RED 10/11 under the runner); a predicate discharged solely by a Lane 2 test passing is inadmissible. The 14 checks with falsifiers are in `delt-python-harness/references/ORACLE-CHECKS.md`.

**Three human gates, three kinds of act.** GATE_L2_H1 ratified the four human-only leaves *individually* (a container with mixed-authority members cannot be ratified as one class). GATE_R6 was a *comparative re-examination* that re-opened a ratified selection — interpretation belongs to this skill, disposition to a human, the builder skill supplies only pin evidence. WS_EFFICACY re-derived every claim at the gate and confirmed the oracle was **not narrowed** (one commit since freeze, zero diff); the human ruled F-1 (accept R10-1's reading of P10) and F-2 (delete the dead accessor) and wrote **STOP HERE**.

**Source files:** `docs/10-prd/PRD-096-lane-2-control-plane-e3-exemplar.md` (AC-1..AC-21; Appendix C), `docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md` (DEC-097-1..13, V-1..V-5), `SGSL/LANE-2/90-status/EXEC-097-PRECIS.md` (start here), `LANE-2-E3-ORACLE-PROOF-RUN.md`, `LANE-2-E3-EFFICACY-REVIEW.md`, `tools/organism-graph/lane2/`.

## The SGSL / ADR-066 judgment boundary and Gate H9

**ADR-066** (`docs/80-adrs/ADR-066-sgsl-programmatic-interface-responsibility-and-judgment-boundary.md`, Accepted 2026-08-31) freezes three contained responsibilities and checks every SGSL PRD/EXEC decision against them:

```text
EXISTING ORG GRAPH / STEWARD MECHANICS  →  facts, evidence, authority, permitted routes, escalation
        ▼
SGSL / LANE 1 QUERYABLE INTERFACE       →  expose · compose · normalize · type · bound · make queryable
        ▼
JUDGMENT BOUNDARY                       →  Steward / human / future agent selects among permitted alternatives
```

1. `query_governance` and `get_evidence` are **exposure** operations — they surface, compose, and normalize facts the existing mechanics already derive. They do not derive a new fact class.
2. `evaluate_seam` is ratified as a **CHECKING** operation, not a **SELECTING** one — it returns what current governance permits and why (`derive_permitted_sdlc_routes`, `derive_human_decision_triggers`, `validate_governance.py`, wrapped rather than reimplemented). It does not decide which permitted course to take; that stays the `constitutional-graph-steward` worker skill's (or, downstream, a human's) exclusive act.
3. Existing mechanics are **consumed, never duplicated** — SGSL imports/invokes/composes `queries.py` / `steward_report.py` / `validate_governance.py`, it does not reimplement their logic. A PRD/EXEC finding this impossible for some capability is itself a finding requiring escalation back to the ADR or FIB, never a silent workaround.
4. The judgment boundary is a **hard stop**, not a design preference — nothing in the interface's contract shape, field naming, or optional capabilities may be read as authorizing route selection, admissibility determination, or authority ratification inside SGSL.

**Explicitly NOT authorized by ADR-066:** a new reasoning engine; new governance decision semantics/authority rules beyond those already derived; deterministic route selection; ontology expansion; graph redesign; an MCP or other transport implementation; Lane 2 orchestration or coordination; Loyalty remediation itself; generalized agent coordination. Any of these needs its own ratified directive — never an inference from this ADR or from the SGSL FIB's existence.

**Explicitly left open by ADR-066 for the PRD to decide** (settled in PRD-095 Appendix A, not re-litigable as an ADR-066 violation): the `focus_ref` naming convention; the `get_evidence`/`claim_id` identity scheme (a semantic identifier — `finding_id`/`rule_id`/`control_id`/`invariant_id`/`edge_id` — never a positional dot-path); the governed-uncertainty taxonomy's 7 enum members (finding-level vs envelope-level); the determinism/equality definition for parity tests (structural/value-identity over the typed result, canonical serialization applied after); Python packaging; the evidence-lookup shape; parity-fixture design.

**Gate H9** — human ratification of the candidate `semantic_mediation` envelope, sequenced after WS8's parity proof and before WS_EFFICACY (later than ADR-064's mid-build precedent, deliberately, because here the contract being ratified is the thing the parity proof validates). An EXEC agent may prepare the candidate; only a human passes the gate. **Re-ratified once**, 2026-09-01: an independent oracle-congruence check (reading both pre-Lane-1 oracle rulings directly, not trusting the mechanical tests) found `affected_organs`/`affected_edges`/`affected_meanings`/`implicated_invariants` had no typed field anywhere despite PRD-095's own AC-1/AC-2 requiring them — closed by adding the four properties, reusing `steward_report.build_ruling`'s existing output verbatim, zero new mechanism.

**Source files:** `docs/10-prd/PRD-095-sgsl-e3-exemplar.md` (§2 governing decisions, §4 AC-1..AC-12, §5 out of scope, Appendix B workstream table), `docs/21-exec-spec/EXEC-095-sgsl-e3-exemplar.md` (WS0–WS8, Gate H9, WS_EFFICACY), `docs/00-vision/agentic-loop/SGSL/40-deliverables/SEMANTIC-MEDIATION-SCHEMA-v0.yaml` (the ratified candidate contract), `docs/00-vision/agentic-loop/SGSL/90-status/PRD-095-PRECIS.md` (milestone precis — start here), `tools/organism-graph/sgsl/` (`contract.py`, `service.py`, `evidence.py`, `derivation.py`).

## The human-authority boundary (FIB §15 — never resolved here)

Classify and route to a human; never invent an organ or authority chain:
- which organ owns a meaning;
- whether a new fact class exists;
- whether one context may write another's state;
- whether durability/atomicity is required;
- whether a deferred organ is pulled forward.
