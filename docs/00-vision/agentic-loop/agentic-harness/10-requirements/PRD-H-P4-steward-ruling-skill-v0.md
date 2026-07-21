---
id: PRD-H-P4
title: Constitutional Graph Steward — Ruling Skill + Report Backend (Phase 4)
owner: Architecture / Agentic Harness
status: Draft
affects:
  - PRD-H-constitutional-graph-steward-v0
  - ORG-GRAPH-PHASE-LEDGER-001
  - SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0
  - STEWARD-RULING-SCHEMA-v0
  - ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001
created: 2026-07-09
last_review: 2026-07-09
phase: Phase 4 (Steward Ruling — RatingSlip → Loyalty prototype)
http_boundary: false
renders_derived_value_surface: false
---

# PRD-H-P4 — Constitutional Graph Steward: Ruling Skill + Report Backend (Phase 4)

## 1. Overview

- **Owner:** Architecture / Agentic Harness
- **Status:** Draft
- **Summary:** Phase 4 packages the already-proven organism-graph traversal capability
  (Phases 0–3, `run_golden` 11/11 GREEN) as a manually-invoked stewardship skill plus a
  deterministic report backend. `tools/organism-graph/steward_report.py` reads the frozen
  NetworkX graph through the Phase-3 query layer and emits the **mechanical tier** of a
  `steward_ruling` concretely, with the **judgment tier** stubbed as the sentinel
  `requires_skill_judgment`. `.claude/skills/constitutional-graph-steward/SKILL.md` is the
  reasoning layer that overwrites those sentinels, routes any constitutional-identity
  question to a human (never resolving it), and terminates at a bounded admission ruling
  plus a `next_artifact` handoff. The single v0 proof is the request `"stabilize loyalty
  accrual"`, whose ruling must reconcile with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5. This is
  harness tooling: it owns no table, RLS policy, DTO, or route, and it never mutates the
  graph.

## 2. Problem & Goals

**Problem.** The organism graph, its schema, its sidecar, and 12 read-only traversals exist
and pass their gates, but there is no consumer that turns a proposed development request into
a bounded, evidence-bound **admission ruling**. The ruling *contract* was frozen and validated
(`STEWARD-RULING-SCHEMA-v0.yaml` ↔ golden GREEN, commit `09cf561f`), but nothing yet produces
a ruling against it. Without this Phase-4 consumer, the arc cannot reach its terminal proof and
the graph remains an un-exercised artifact.

**Goals (observable, binary):**
1. `steward_report.py --request "stabilize loyalty accrual"` emits a ruling that **validates
   GREEN** against `STEWARD-RULING-SCHEMA-v0.yaml` under `Draft202012Validator`, with the
   mechanical tier concrete and the judgment tier as `requires_skill_judgment`.
2. Every mechanical field is sourced from the Phase-3 query layer (or a read-only graph read),
   and its `traversal_evidence` is carried verbatim — the path *is* the justification.
3. The skill overwrites the judgment sentinels and records the result to
   `examples/steward-ruling-loyalty-accrual-final-v0.yaml`, such that the **final adjudicated ruling
   matches the golden** `examples/steward-ruling-loyalty-accrual-v0.yaml` modulo `graph_artifact_sha`.
4. The terminal proof holds: the ruling's admit/exclude verdict agrees with
   `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 on **all four predicates** (§8 DoD).
5. Read-only is *proven*: the graph is byte-identical before and after a report run; no writer
   exists anywhere on the path.

**Non-goals (binding — inherited from scaffold §4 / brief §8):**
- No autonomous agent runtime, LangGraph, or workflow engine.
- No MCP server; no `/organism` wiring; no CI gate / fitness function.
- No feature-pipeline admission gate (earned only after multiple good rulings).
- **No graph mutation and no `graph_delta` authoring path** — mutation is a separate,
  post-Phase-4, human-gated protocol (scaffold §13).
- No RAG / NL intent inference — the request is a curated label (`request_mapping: curated_v0`).
- No loyalty remediation; the Steward *rules*, it does not fix the fracture.
- No new organism facts; no expansion of `queries.py` / the schema / the sidecar beyond adding
  `steward_report.py`.
- No §16 expansion item is opened, implemented, scaffolded, or authorized. References are
  allowed only as explicit exclusions.

## 3. Users & Use Cases

**Primary user:** `human_architect_or_agentic_session_lead` (manual invocation).

Jobs:
- **Rule on a request before delegating work.** Given a proposed change that looks likely to
  touch cross-context meaning / authority / temporal posture / a regulatory obligation, get a
  bounded ruling that names affected organs/edges/meanings/invariants/fractures and an
  admit/exclude verdict — before any FIB/PRD/ADR worker is spawned.
- **See a contested-authorship question routed, not answered.** When the graph shows contested
  authority (`meaning-accrual-basis`), the ruling must escalate to a human decision and never
  invent an owner.
- **Reproduce and audit a ruling.** The ruling pins `graph_version` + `graph_artifact_sha` and
  carries `traversal_evidence`, so a reviewer can re-derive every mechanical value.

**Secondary user:** the reviewing human architect, who reconciles the ruling against the
on-disk split-brain diagnosis §5 to accept or reject the Phase-4 gate.

## 4. Scope & Feature List (testable)

1. A CLI `tools/organism-graph/steward_report.py` with a `--request` argument (default:
   `"stabilize loyalty accrual"`).
2. The CLI loads the graph **only** via `load_graph.py` (frozen `MultiDiGraph`) and reads **only**
   via `queries.py` traversals (plus permitted read-only graph attribute reads and one
   read-only `git` SHA call). No writers.
3. The CLI populates the **mechanical tier** concretely from the field→query wiring (Appendix A):
   `affected_organs`, `affected_edges` (`{id, from, to, type, constitutional}`),
   `affected_meanings`, `implicated_invariants`, `known_fractures`, `observed_sibling_hazards`
   (= `find_edges_without_recovery_owner` minus `e3`), the five regulation scalars
   (`authority_status`, `temporal_posture`, `obligation_status`, `failure_visibility`,
   `recovery_owner`), `human_decision_required`, `traversal_evidence`, `graph_version`,
   `graph_artifact_sha`, `request`, `request_mapping`.
4. `human_decision_required` is emitted **mechanically** as `true` whenever `authority_status ==
   contested` (backend-enforced FIB §15 escalation).
5. The CLI emits the **judgment tier** as the sentinel `requires_skill_judgment`:
   `human_decision_reason`, `admissibility.decision`, `admissibility.admitted_scope`,
   `admissibility.explicit_exclusions`, `admissibility.containment`, `next_artifact`.
6. The CLI **self-validates** its output against `STEWARD-RULING-SCHEMA-v0.yaml` before printing
   and exits non-zero (fail-closed) if it does not validate.
7. The CLI prints the ruling as YAML to stdout; it writes nothing to the graph or repo.
8. A skill `.claude/skills/constitutional-graph-steward/SKILL.md` (per `agent-skill-spec.md`):
   inputs, allowed queries, the mechanical/judgment split, the FIB §15 escalation rule, the
   non-goals, and one golden request.
9. The skill runs the CLI, overwrites the judgment sentinels by reasoning, and reconciles the
   admit/exclude verdict against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5.
10. The skill **terminates** at a ruling + a `next_artifact` handoff (ADR / FIB / PRD / scaffold
    / no_action) — never a graph edit, never a proposed `graph_delta`.
11. The skill treats every constitutional-identity question as a routed `human_decision`
    (`human_decision_required: true` + a written `human_decision_reason`), never resolved.
12. The skill records its adjudicated output as a concrete artifact —
    `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml` (the six judgment
    sentinels overwritten) — so the gate is an artifact comparison, not a vibe check.
13. An acceptance harness proves: (a) CLI mechanical output schema-valid (automated); (b) the
    recorded final adjudicated ruling == golden modulo `graph_artifact_sha`; (c) read-only (graph
    unchanged); (d) the four terminal predicates hold.

## 5. Requirements

### Functional

- **FR-1 — Mechanical fidelity.** Each mechanical field equals its Appendix-A source value on the
  built sidecar (`graph_version 0.1.0`). `known_fractures == [f-1, f-2]`; `observed_sibling_hazards
  == [e7, e10, e13, e17, e18]`; `implicated_invariants == [inv-01, inv-09]`.
- **FR-2 — Evidence-bound.** `traversal_evidence` contains the verbatim `traversal_evidence`
  strings from every query the CLI calls; no field is asserted without a supporting path. The two
  Option-A direct reads (`temporal_posture`, `failure_visibility`) are backed by a
  `direct_graph_evidence` list (`edge:e3.regulation.temporal_posture`,
  `edge:e3.regulation.failure_detection`) rather than `traversal_evidence` (Appendix A convention).
- **FR-3 — Arrow convention.** `affected_edges[e3]` stores `from: loyalty-service` (consumer),
  `to: rating-slip-service` (producer); the CLI must not flip the stored direction (scaffold P3-6).
- **FR-4 — Mechanical escalation.** `human_decision_required` is derived, not authored: `true` iff a
  constitutional-identity question is implicated (v0: `authority_status == contested`).
- **FR-5 — Sentinel emission.** Judgment fields are emitted exactly as `requires_skill_judgment`;
  the CLI never adjudicates admissibility.
- **FR-6 — Self-validation (fail-closed).** The CLI validates its own output against the frozen
  schema and refuses to print an invalid ruling.
- **FR-7 — Reproducibility.** The ruling carries `graph_version` (semantic `0.1.0`) and
  `graph_artifact_sha` (read-only `git hash-object` of `D3LT-ORGANISM-GRAPH-v0.yaml`), named
  distinctly.
- **FR-8 — Skill adjudication.** The skill overwrites all six judgment fields with concrete values;
  the result validates GREEN and equals the golden modulo `graph_artifact_sha`.
- **FR-9 — Routing, not resolution.** For the contested `meaning-accrual-basis` authorship, the
  skill writes a `human_decision_reason` and sets `next_artifact: [ADR]`; it never names an owner.
- **FR-10 — Terminal stop.** The skill's output is a ruling + handoff; it opens no §16 item and
  emits no graph edit / `graph_delta`.

### Non-Functional

- **NFR-1 — Read-only proven.** No module on the path contains a graph writer; the frozen graph
  rejects mutation; node/edge counts are identical before and after a run. **No filesystem writes
  occur.** Filesystem reads are limited to the sidecar, schema, query/tool modules,
  requirements/import checks, and the read-only `git hash-object` call.
- **NFR-2 — Determinism.** Given the same sidecar, CLI output is byte-stable across runs except
  `graph_artifact_sha` (recomputed) — enabling golden comparison.
- **NFR-3 — No tooling expansion.** `queries.py`, `organism.schema.json`, and the sidecar are
  unchanged — **D1 is frozen to Option A (Appendix C); Option B is rejected for this phase**, so
  `queries.py` receives no edit; `run_golden` stays 11/11 GREEN and the validator regression stays
  GREEN.
- **NFR-4 — Isolation from product stack.** The tool imports nothing from `services/`, `app/`, or
  the product database; it has no RLS/DTO/route surface.
- **NFR-5 — CWD-independence.** The CLI resolves schema, sidecar, and artifact paths relative to
  the repo root, not the caller's CWD (matching `validate_graph.py` / `load_graph.py`).
- **NFR-6 — Interpreter / dependency reproducibility.** `tools/organism-graph/requirements.txt`
  (`pyyaml`, `jsonschema`, `networkx`, loose-pinned) is the single source of truth for the tool's
  dependencies. The Python packages are **not worktree-scoped** — a git worktree isolates files, not
  the interpreter or its `site-packages`; there is therefore **no per-worktree `.venv` and none is
  required**. The build MUST (a) document one canonical run interpreter for the tool directory
  (either system `python3` + `pip install --user -r tools/organism-graph/requirements.txt`, or the
  repo `.venv`) in a one-line `tools/organism-graph/README` note and/or the skill's "how to run", and
  (b) make `steward_report.py` **fail closed with the install hint** when a dependency is missing
  (reuse the existing pattern in `validate_graph.py`: `FATAL: <pkg> not installed. pip install -r
  tools/organism-graph/requirements.txt`), so a wrong/clean interpreter fails loudly rather than
  passing GREEN on one machine only. Merge-to-`main` propagates code + `requirements.txt` through git;
  the packages install from that file (no CI is wired for this tool today, and none is added here —
  CI remains §16-deferred).

## 6. UX / Flow Overview

1. Operator runs `python tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"`.
2. CLI loads + validates the sidecar (fail-closed), calls the Appendix-A queries, assembles the
   mechanical tier, stubs the judgment tier, self-validates, prints the ruling YAML.
3. Operator invokes the skill (`constitutional-graph-steward`), which runs the CLI, reads the
   mechanical ruling + `traversal_evidence`, and reasons out the judgment fields.
4. Skill reconciles its admit/exclude verdict against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5;
   routes the contested-authorship question to a human; emits the final ruling + `next_artifact`.
5. Human reviewer verifies the four terminal predicates → accepts → the FIB §16 expansion gate
   opens → **the arc ends.** No mutation path is built or invoked.

## 7. Dependencies & Risks

**Prerequisites (all met):**
- Phases 0–3 gate-passed: constitution, `organism.schema.json`, mapping, `D3LT-ORGANISM-GRAPH-v0.yaml`,
  `load_graph.py`, `queries.py` (12 traversals), `run_golden.py` 11/11 GREEN.
- Frozen ruling contract: `STEWARD-RULING-SCHEMA-v0.yaml` + golden (schema↔golden GREEN, `09cf561f`).
- `.claude/skills/agent-skill-spec.md` (skill authoring format).
- Proof oracle on disk: `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5.

**Risks / open questions:**
- **Platform bootstrap drift (FIB §17).** Building the skill invites CI/MCP/gate scope creep.
  *Mitigation:* the §2 non-goals are hard walls; the DoD terminates at the ruling; §16 items need
  separate authorization.
- **Skill resolves contested authorship (FIB §15 breach).** *Mitigation:* `human_decision_required`
  is mechanical and backend-enforced; the golden shows routing, not a named owner; FR-9/FR-10.
- **`explicit_exclusions` tier ambiguity.** `get_deferred_slices` yields three deferred slices
  mechanically, but `player360-dashboard-service` is a by-boundary judgment addition; the field
  stays judgment-tier (sentinel) and the skill assembles the final list from the deferred-slice
  evidence. *Mitigation:* documented in Appendix A.
- **D1 — regulation-scalar wiring gap (FROZEN to Option A).** `temporal_posture` and
  `failure_detection` exist in the `e3` regulation block but are not surfaced by any Phase-3 query.
  This PRD **freezes Option A** (Appendix C): `steward_report.py` reads the two scalars directly off
  the frozen `e3` regulation block with explicit `direct_graph_evidence` strings; `queries.py` is
  untouched. **Option B is rejected for Phase 4** — no Phase-3 tooling edit is authorized. The build
  does not re-open this decision; it implements the frozen option.
- **Golden staleness on `graph_artifact_sha`.** Expected to change once the sidecar is committed;
  the comparison is defined as "modulo `graph_artifact_sha`."
- **Interpreter ambiguity (reproducibility, not isolation).** The tools use `#!/usr/bin/env python3`,
  binding to whatever `python3` is first on `PATH`. On this machine that is `/usr/bin/python3` + user-site
  (`networkx 3.6.1`), while the repo `.venv` carries `networkx 3.5` and a clean CI runner would have
  neither — so "run_golden / self-validation GREEN" is silently interpreter-dependent. Packages are
  **not** worktree-scoped, so this is a reproducibility gap, **not** a merge blocker. *Mitigation:*
  NFR-6 (documented run interpreter + fail-closed dep check); `requirements.txt` stays the source of truth.

## 8. Definition of Done (DoD)

The release is **Done** when:

**Functionality**
- [ ] `steward_report.py --request "stabilize loyalty accrual"` emits a ruling with the mechanical
      tier concrete and the judgment tier as `requires_skill_judgment`.
- [ ] The CLI self-validates its output against `STEWARD-RULING-SCHEMA-v0.yaml` and fails closed on
      an invalid ruling.
- [ ] `SKILL.md` overwrites the six judgment fields; the adjudicated result is **recorded** to
      `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml` and **equals the
      golden** `steward-ruling-loyalty-accrual-v0.yaml` modulo `graph_artifact_sha`.

**Data & Integrity**
- [ ] Every mechanical field matches its Appendix-A source value; `known_fractures == {f-1, f-2}`,
      `observed_sibling_hazards == {e7, e10, e13, e17, e18}`, `implicated_invariants == {inv-01, inv-09}`.
- [ ] `traversal_evidence` is present and verbatim for every asserted field (FR-2).
- [ ] `affected_edges[e3]` direction is `from: loyalty-service → to: rating-slip-service` (not flipped).

**Security & Access (read-only proof)**
- [ ] No writer exists on the path; the frozen graph rejects mutation; node/edge counts are identical
      before and after a run.
- [ ] No filesystem writes occur; reads are limited to the sidecar, schema, query/tool modules,
      requirements/import checks, and the read-only `git hash-object` call. No graph/repo writes.
- [ ] No `graph_delta` path exists; the skill emits no graph edit (scaffold §13).

**Testing**
- [ ] An acceptance test asserts CLI output is schema-valid and read-only (graph unchanged).
- [ ] A golden-reconciliation test asserts the recorded final ruling
      (`steward-ruling-loyalty-accrual-final-v0.yaml`) == golden modulo `graph_artifact_sha`.
- [ ] The four terminal predicates vs `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 are verified: (1) admits
      only the accrual exemplar; (2) does **not** admit `loyalty_outbox` consumer / client-side point
      value / third balance; (3) `known_fractures == {f-1, f-2}`; (4) contested authorship routed to human.
- [ ] `run_golden.py` stays 11/11 GREEN and the validator regression stays GREEN (NFR-3).

**Operational Readiness**
- [ ] Running the CLI with a stale/edited sidecar fails closed with a clear message (fail-closed gate).
- [ ] **Interpreter / deps reproducibility (NFR-6):** the canonical run interpreter for
      `tools/organism-graph/` is documented (one-line README note and/or skill "how to run"), and
      `steward_report.py` fails closed with the `pip install -r tools/organism-graph/requirements.txt`
      hint when a dependency is missing — verified by running it against an interpreter lacking a dep.
- [ ] **D1 = Option A implemented as frozen** (Appendix C): `steward_report.py` reads the two
      regulation scalars directly with `direct_graph_evidence`; `queries.py` is unchanged and
      `run_golden` stays 11/11 GREEN; the frozen decision is recorded in the ledger Phase-4 gate note.

**Documentation**
- [ ] `SKILL.md` documents inputs, allowed queries, the mechanical/judgment split, the FIB §15
      escalation rule, non-goals, and the one golden request.
- [ ] The ledger Phase-4 gate is marked passed with the terminal-proof result recorded; known
      limitations (`surfaces_at_risk == []`, no surface nodes in v0) are stated.

## 9. Related Documents

- **Program PRD (parent):** `docs/00-vision/agentic-loop/agentic-harness/10-requirements/PRD-H-constitutional-graph-steward-v0.md`
- **Phase-2 sibling PRD:** `.../10-requirements/PRD-H-P2-organism-graph-sidecar-v0.md`
- **Sequencing authority (ledger):** `.../00-authority/ORG-GRAPH-PHASE-LEDGER-001.md` (Phase 4)
- **Ruling brief (field→query wiring §5):** `.../20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md`
- **Canonical scaffold (intent frozen):** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
- **Ruling contract + golden:** `.../40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`, `.../40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml`
- **Recorded final adjudication (Phase-4 build output):** `.../40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
- **Proof oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Skill authoring format:** `.claude/skills/agent-skill-spec.md`
- **Phase-3 engine:** `tools/organism-graph/load_graph.py`, `queries.py`, `run_golden.py`, `validate_graph.py`

---

## Appendix A: Field → Query Wiring (mechanical tier; live-verified 2026-07-09)

Tier = **mech** (CLI emits concrete) or **judg** (CLI emits `requires_skill_judgment`; skill overwrites).

| `steward_ruling` field | Tier | Source | Live value (`graph_version 0.1.0`) |
|---|---|---|---|
| `request` | mech | `--request` arg | `"stabilize loyalty accrual"` |
| `request_mapping` | mech | constant | `curated_v0` |
| `graph_version` | mech | `G.graph["graph_version"]` | `0.1.0` |
| `graph_artifact_sha` | mech | read-only `git hash-object D3LT-ORGANISM-GRAPH-v0.yaml` | `7b32b4c3…` (recomputed) |
| `affected_organs` | mech | `get_relationship` endpoints / `get_organ` | `[rating-slip-service, loyalty-service]` |
| `affected_edges` | mech | `get_relationship(loyalty-service, rating-slip-service)` | `e3 {from: loyalty-service, to: rating-slip-service, consumes, constitutional}` |
| `affected_meanings` | mech | `find_meanings_with_multiple_authors` (filter `meaning-accrual-basis`) | `{authors:[loyalty-service, rating-slip-service], contested:true, classification: split_brain_fracture}` |
| `implicated_invariants` | mech | `get_invariants(e3)` | `[inv-01, inv-09]` |
| `known_fractures` | mech | `get_known_fractures(loyalty-service)` | `[f-1, f-2]` |
| `observed_sibling_hazards` | mech | `find_edges_without_recovery_owner` **minus `e3`** | `[e7, e10, e13, e17, e18]` |
| `authority_status` | mech | `get_regulatory_status(e3).authority_owner` | `contested` |
| `obligation_status` | mech | `get_regulatory_status(e3).status` | `absent` |
| `recovery_owner` | mech | `get_regulatory_status(e3).recovery_owner` | `null` |
| `temporal_posture` | mech | `e3.regulation.temporal_posture` — **direct read (D1 = A)**, `direct_graph_evidence` | `"live estimate -> settled movement"` |
| `failure_visibility` | mech | `e3.regulation.failure_detection` — **direct read (D1 = A)**, `direct_graph_evidence` | `incomplete` |
| `human_decision_required` | mech | derived: `authority_status == contested` | `true` |
| `human_decision_reason` | judg | sentinel → skill | `requires_skill_judgment` |
| `admissibility.decision` | judg | sentinel → skill | `requires_skill_judgment` → `admit_with_containment` |
| `admissibility.admitted_scope` | judg | sentinel → skill | `requires_skill_judgment` → accrual exemplar only |
| `admissibility.explicit_exclusions` | judg | sentinel → skill (assembled from `get_deferred_slices` evidence + `player360` by boundary) | `requires_skill_judgment` → deferred slices + player360 |
| `admissibility.containment` | judg | sentinel → skill (diagnosis §5 line 106) | `requires_skill_judgment` → line-106 rules |
| `next_artifact` | judg | sentinel → skill | `requires_skill_judgment` → `[ADR]` |

> `get_deferred_slices(loyalty-service)` is **run** by the CLI so its `deferred_to` paths land in
> `traversal_evidence`, but `explicit_exclusions` remains judgment-tier because `player360-dashboard-service`
> is a by-boundary exclusion, not a `deferred_to` edge.

**Evidence convention (D1 = Option A).** Query-sourced mechanical fields carry their `queries.py`
`traversal_evidence` verbatim (the path *is* the justification). The two regulation scalars frozen to
direct edge reads carry an explicit `direct_graph_evidence` list instead, keeping the
"path/attribute is justification" rule intact:
>
> ```yaml
> direct_graph_evidence:
>   - edge:e3.regulation.temporal_posture
>   - edge:e3.regulation.failure_detection
> ```
>
> `traversal_evidence` remains verbatim for every query-sourced field; `direct_graph_evidence` covers
> only the two Option-A direct reads.

## Appendix B: Implementation Plan (workstreams)

- **WS-1 — `steward_report.py` mechanical tier.** Load graph; call Appendix-A queries; read the two
  Option-A regulation scalars (`temporal_posture`, `failure_detection`) directly off the frozen `e3`
  block and attach `direct_graph_evidence`; assemble mechanical fields; compute `graph_artifact_sha`
  (read-only `git`); derive `human_decision_required`.
- **WS-2 — Judgment-tier stubbing + self-validation + dep guard.** Emit the six judgment fields as
  `requires_skill_judgment`; validate the full ruling against `STEWARD-RULING-SCHEMA-v0.yaml`
  (fail-closed); print YAML. Add the fail-closed dependency guard (NFR-6) — missing `networkx` /
  `jsonschema` / `pyyaml` prints the `pip install -r tools/organism-graph/requirements.txt` hint and
  exits non-zero. Add the one-line canonical-interpreter note to `tools/organism-graph/README`.
- **WS-3 — `SKILL.md`.** Author per `agent-skill-spec.md`: inputs, allowed queries, mechanical/judgment
  split, FIB §15 escalation, non-goals, golden request, terminal-stop + `next_artifact` rule, the
  scaffold-§13 hard requirements.
- **WS-4 — Acceptance harness.** Schema-validity test (automated, against CLI mechanical output);
  read-only proof test; record the skill's adjudicated ruling to
  `40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`; golden-reconciliation test
  of that recorded artifact (modulo `graph_artifact_sha`); four-predicate terminal-proof check; confirm
  `run_golden` + regression stay GREEN.
- **WS-5 — Gate close.** Record the frozen D1 = Option A decision in the ledger Phase-4 gate note (the
  decision itself is frozen at PRD time, not re-litigated); mark the gate passed with the terminal-proof
  result; confirm no §16 item opened.

## Appendix C: Build-Time Decision Record — D1 (regulation-scalar wiring gap)

**Statement.** `temporal_posture` and `failure_detection` exist in the `e3` regulation block but are
**not** surfaced by any Phase-3 query (`get_regulatory_status` returns only `status`, `authority_owner`,
`recovery_owner`).

- **Option A — FROZEN (this PRD).** `steward_report.py` reads the two scalars off the frozen `e3`
  regulation block directly (read-only), emitting explicit `direct_graph_evidence` strings
  (`edge:e3.regulation.temporal_posture`, `edge:e3.regulation.failure_detection`). **Zero change to
  `queries.py`** — honors the scaffold §3/§13 "only add `steward_report.py`" wall; `run_golden`
  untouched. This aligns with the §2 non-goals and NFR-3 (no tooling expansion).
- **Option B — REJECTED (Phase 4).** Extend `get_regulatory_status` to return the full regulation
  block. It touches `queries.py`, requires re-running `run_golden`, and contradicts this PRD's stated
  scope. Not authorized here; if ever wanted, it is a separate, explicitly-authorized change outside
  Phase 4.

**Resolution:** **Option A, frozen at PRD time.** The build implements the frozen decision (direct
read + `direct_graph_evidence`) and records it in the ledger Phase-4 gate note; it does not re-open
A vs B. See Appendix A note on the `direct_graph_evidence` convention.

## Appendix D: Version History

| Version | Date | Author | Changes |
|---|---|---|---|
| 0.1 | 2026-07-09 | Architecture / Agentic Harness | Initial draft — Phase-4 ruling skill + report backend, against the reconciled ruling contract (`09cf561f`). |
| 0.2 | 2026-07-09 | Architecture / Agentic Harness | Added NFR-6 (interpreter/deps reproducibility: no per-worktree `.venv` required; documented run interpreter + fail-closed dep guard) with matching DoD item, risk note, and WS-2 scope, after an environment review of the `networkx` install. |
| 0.3 | 2026-07-09 | Architecture / Agentic Harness | Pre-EXEC scope freeze (DA review): **D1 frozen to Option A, Option B rejected** (Appendix C, NFR-3, risk, WS-1/WS-5, DoD); added `direct_graph_evidence` convention (FR-2, Appendix A) for the two direct regulation-scalar reads; added the recorded final-adjudication artifact `steward-ruling-loyalty-accrual-final-v0.yaml` (Goal 3, features 12–13, WS-4, DoD, Related Docs); corrected read-only wording to "no filesystem writes; reads limited to …" (NFR-1, DoD); tightened §16 exclusion wording (no reference/authorization ambiguity). |
