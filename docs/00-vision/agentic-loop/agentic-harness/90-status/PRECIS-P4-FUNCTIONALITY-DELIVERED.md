## Précis — Constitutional Graph Steward, Phase 4 delivered (functionality, limits, exemplar-readiness)

**Status:** Phase 4 gate-passed 2026-07-09 (human terminal-proof accepted). Arc
ended; the FIB §16 expansion gate is now open. All artifacts are uncommitted in
the `feat/org-graph` worktree. This précis is the companion to
[`PRECIS-0-3.md`](./PRECIS-0-3.md), which covered the static-authority /
dynamic-access substrate that Phase 4 consumes.

---

### 1. What the agentic harness gained by reifying the concept

Before Phase 4 the harness could **represent** the organism (Phase 0–2) and
**query** it (Phase 3). It could not yet **decide**. Phase 4 delivered the
*consumer/reasoner* — the Steward — which turns a development request into exactly
one bounded **admission ruling** grounded in graph evidence. Concretely, the
harness gained four things it did not have:

| Gain | What it means in practice |
|---|---|
| **Adjudication over an organism model** | A proposed dev request ("stabilize loyalty accrual") is now mapped to graph nodes, traversed for evidence, and answered with a scoped verdict — *admit / admit_with_containment / requires_decision / defer* — instead of a human reading prose and guessing scope. |
| **A mechanical/judgment split** | The deterministic facts (affected organs/edges/meanings, invariants, fractures, hazards, the five regulation scalars, reproducibility hashes) are computed by a byte-stable CLI and are **never** touched by the reasoning layer. Only six fields carry judgment. This is what makes a ruling auditable: you can see exactly where facts end and opinion begins. |
| **A self-authorization firewall (FIB §15)** | On any constitutional-identity question — *which organ owns `meaning-accrual-basis`?* — the Steward is structurally forbidden from answering. It classifies the ambiguity, routes it to a human (`next_artifact: [ADR]`, `human_decision_required: true`), and **names no owner**. The backend enforces `human_decision_required` mechanically whenever `authority_status == contested`, so the escalation cannot be silently skipped. |
| **A reproducibility spine** | Every ruling pins `graph_version` + `graph_artifact_sha` and cites `traversal_evidence` (the path *is* the justification), so a ruling is reproducible and staleness is detectable when the graph changes underneath it. |

**The invariant is now fully materialized.** The FIB's non-negotiable line —
*static authority → dynamic access → consumer Steward → no agent owns identity* —
existed only as a sequence of substrate phases before. Phase 4 supplied the
missing terminal clause: a **consumer** Steward that reasons over access, and a
**no-agent-owns-identity** firewall that holds under adversarial pressure (a
contested edge that "looks fixable" is still routed to a human, never rewritten).

---

### 2. What the Steward provides *currently* (delivered surface)

Two cooperating tiers, both read-only:

**Mechanical tier — `tools/organism-graph/steward_report.py` (CLI, deterministic)**
- Maps the one curated request to the RS→Loyalty (e3) exemplar and emits a
  **schema-valid `steward_ruling`** with the six judgment fields stubbed as
  `requires_skill_judgment` sentinels.
- Populates, from the Phase-3 query layer, verbatim: `affected_organs`,
  `affected_edges`, `affected_meanings` (dual-authored + contested),
  `implicated_invariants` (inv-01/inv-09), `known_fractures` (f-1/f-2),
  `observed_sibling_hazards` (e7/e10/e13/e17/e18), the five regulation scalars,
  `human_decision_required` (derived mechanically from `authority_status`),
  `traversal_evidence`, `graph_version`, `graph_artifact_sha`.
- **Fail-closed self-validation** (JSON Schema Draft 2020-12): an invalid ruling
  → errors on stderr, exit 1, empty stdout. Missing Python deps → a FATAL
  install hint, not a stack trace.
- Provenance for the two Option-A direct regulation reads (`temporal_posture`,
  `failure_detection`) is carried as **inline YAML comments** (DEC-BUILD-1 —
  the frozen schema admits no `direct_graph_evidence` key).

**Judgment tier — `.claude/skills/constitutional-graph-steward/SKILL.md` (worker skill)**
- Runs the CLI, copies the mechanical tier through verbatim, and performs a
  **bounded overwrite of only six fields**: `human_decision_reason`,
  `admissibility.decision`, `admissibility.admitted_scope`,
  `admissibility.explicit_exclusions`, `admissibility.containment`,
  `next_artifact`.
- Enforces the two list-field semantics that trip everyone up:
  `explicit_exclusions` = deferred scope it refuses to admit;
  `containment` = dangerous actions forbidden *inside* what it did admit (this is
  where terminal-proof predicate #2 lives).
- Reconciles the verdict against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`, then
  **terminates** at a ruling + a `next_artifact` handoff. Never mutates the graph;
  the only file it may write is the recorded ruling example.

**Acceptance harness — `tools/organism-graph/test_steward_report.py`**
- 6/6 GREEN: schema-valid output · DEC-BUILD-1 provenance comments (raw-stdout
  grep) · mechanical deep-equal vs golden (modulo `graph_artifact_sha`) ·
  four terminal-proof predicates (structural, incl. the no-named-owner negative
  assertion) · read-only proof · `run_golden` + validator regression. Read-only
  and fail-closed both proven non-vacuous.

**Operator invocation (no CI — per FIB §16):**
```bash
pip install --user -r tools/organism-graph/requirements.txt
python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
python3 tools/organism-graph/test_steward_report.py    # 6/6 acceptance
python3 tools/organism-graph/run_golden.py             # 11/11 + read-only proof
```

---

### 3. Current limitations (what it is *not*, by design)

These are v0 boundaries, not defects — most are explicit FIB §16 deferrals:

- **Exactly one curated request.** `--request "stabilize loyalty accrual"`
  (`request_mapping: curated_v0`). No NL/RAG intent inference; the CLI **fails
  closed** on any uncurated request rather than improvising a mapping.
- **One exemplar edge.** Only e3 (RatingSlip→Loyalty accrual). No expansion to
  other organs, fractures, or the full 22-edge register.
- **Rules, never fixes.** The Steward emits a read-only ruling; it has **no
  mutation path**. The `constitutional_graph_delta_protocol` (request → ruling →
  human decision → pipeline-authored `graph_delta` → validation → human merge) is
  §16-deferred, human-gated, and *separate* — the Steward never authors a delta.
- **Judgment tier is a skill, not a deterministic function.** The mechanical tier
  is byte-stable; the six judgment fields require an LLM skill run. The golden's
  free-text prose (`human_decision_reason`, containment wording) is therefore
  **not bit-exact** — reconciliation is *structural* (four predicates), not
  string-identity.
- **No surface reasoning.** `surfaces_at_risk == []`; `get_surfaces_rendering`
  returns `[]` (no `surface` nodes projected in v0) and asserts nothing.
- **No platform surface.** No CI gate / fitness function, no MCP server, no
  `/organism` wiring, no autonomous runtime / LangGraph, no feature-pipeline
  admission gate (that authority is earned only after multiple good rulings).
- **DEC-BUILD-1 caveat.** PRD Appendix-A's `direct_graph_evidence:` list is
  honored only in **comment form**; the parsed document stays schema-shaped.
- **Uncommitted.** All Phase-4 build, ledger, and skill artifacts are untracked
  in the worktree — not yet in git.

---

### 4. Is it ready to be tested on the RatingSlip → Loyalty fracture?

**Yes — and it already has been.** The exemplar slice is not a pending test; it
*is* the proof that ran and passed. The request "stabilize loyalty accrual" was
adjudicated end-to-end into
`40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`
(`admit_with_containment`), produced by an **independent** skill run fed only the
CLI stdout (the golden was never an input), and it reconciled with
`SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5` on **all four terminal predicates**,
human-accepted:

1. admits **only** the accrual exemplar (e3) — no producer/consumer/surface expansion;
2. does **not** admit the `loyalty_outbox` consumer, a client-side point-value
   surface, or a third balance — all three named in `admissibility.containment`;
3. `known_fractures == {f-1, f-2}`;
4. contested `meaning-accrual-basis` authorship **routed to a human, not resolved**
   — `next_artifact: [ADR]` ∧ `human_decision_required: true` ∧ no owner named.

So the exemplar is **repeatably testable today** via the operator commands in §2
(acceptance 6/6, golden 11/11, both GREEN), and it has cleared its terminal proof.
What is *not* yet testable is anything beyond this one slice — a second request, a
second fracture, or any mutation — all of which sit behind the §16 gate and require
a new directive before a phase opens.

> **One line:** Phase 4 gave the harness the ability to *decide within bounds* — a
> Steward that adjudicates one request over the organism graph, separates fact from
> judgment, refuses to own constitutional identity, and stops at a human handoff.
> On the RS→Loyalty exemplar it is not merely ready to test; it is proven.
