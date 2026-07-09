---
name: build-pipeline
description: Orchestrate specification-to-production builds from PRDs, EXEC-SPECs, FIB specs, or investigation docs — phased workstream execution with validation gates and checkpoint resume. Trigger on "build PRD-XXX", "execute this spec", "implement from EXEC-###", "resume the build", "run workstreams from", or any path under docs/10-prd/, docs/21-exec-spec/, or docs/issues/.
---

# Build Pipeline Orchestrator

## Entry Point

```
/build PRD-XXX                                 # Execute PRD by ID
/build PRD-XXX --resume                        # Resume from checkpoint
/build docs/10-prd/PRD-022-feature-name.md     # Execute PRD by path
/build EXEC-003                                # Execute existing EXEC-SPEC (skip generation)
/build docs/issues/perf/INVESTIGATION.md       # Execute any spec path
/build --resume                                # Resume most recent checkpoint
```

This skill accepts **any** specification document with implementation requirements — not just PRDs.

## Resources

| Reference | Purpose |
|-----------|---------|
| `references/expert-routing.md` | Two-stage generation: domain→expert skill mapping + executor registry |
| `references/execution-spec-template.md` | YAML + markdown template for workstreams |
| `references/gate-protocol.md` | Gate approval UX, validation commands, Phase-4 Gate A/B mechanics |
| `references/checkpoint-format.md` | Checkpoint schema and state management |
| `references/intake-traceability-protocol.md` | FIB generation and FIB-S enforcement: scope guardrail, capability inventory, anti-invention, open questions |
| `references/injection-templates.md` | Auto-injected workstream YAML (WS_E2E, Gate B tiers) |
| `scripts/validate-execution-spec.py` | Validate EXECUTION-SPEC (structural + governance) |
| `scripts/classify-write-path.py` | Deterministic write-path signal scan for E2E mandate |
| `scripts/classify-render-path.py` | Derived-value render-surface classifier (Gate B) |
| `scripts/check-test-fidelity.py` | Integration-test fidelity grep (Gate A) |
| `scripts/temporal-integrity.py` | Flag upstream PRD/ADRs modified after EXEC-SPEC generation |
| `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` | SRL companion authority; §8 admitted extension registry (governance gate); §7 enforcement rules |

---

## Input Resolution

| Input | Example | Resolution + Action |
|-------|---------|---------------------|
| `--resume` | `/build --resume` | Load most recent checkpoint, continue |
| PRD ID/path | `PRD-003` / `docs/10-prd/PRD-022-feature.md` | Resolve `docs/10-prd/PRD-XXX*.md`; run GOV-010; resolve FIB chain |
| EXEC-SPEC ID/path | `EXEC-003` / `docs/21-exec-spec/EXEC-003-csv.md` | Resolve `docs/21-exec-spec/EXEC-###*.md`; **skip EXEC-SPEC generation** (already exists) |
| FIB-H (prose) | `docs/issues/gaps/.../FIB-XXX.md` | Direct path — human scope authority |
| FIB-S (structured) | `docs/issues/gaps/.../FIB-XXX.structured.json` | Direct path — machine traceability authority |
| Any spec path | `docs/.../EXEC-SPEC.md`, investigation docs | Use directly; run GOV-010 + FIB chain only if it's a PRD |

---

## Complexity Pre-Screen (Pipeline Path Selection)

After input resolution, one complexity check picks the path. This is the **single** gate deciding how much ceremony the spec needs — there is no second tier selector later.

**Low-complexity indicators** (ALL must be true for the streamlined path):
- No migration/schema workstreams (no new tables, columns, RPCs)
- No RLS policy changes
- No new SECURITY DEFINER functions
- No new bounded contexts — all work stays within existing services
- No new public API endpoints — all routes already exist
- Workstream count ≤ 4

**If all true → Streamlined path:** single-stage EXEC-SPEC (lead-architect scaffold only, no expert consultation) → structural + governance validation → approval gate → execution.

**If any false → Full path:** Stages 0–3 below, including per-workstream expert consultation.

Display the pre-screen result, then record `complexity_prescreen: "streamlined" | "full"` (and `complexity_override` if the user changes it):

```
[COMPLEXITY PRE-SCREEN] {PRD-ID}
Migrations: {y/n} · RLS: {y/n} · SECURITY DEFINER: {y/n} · New bounded ctx: {y/n} · New API: {y/n} · WS est: {N}
Path: {Streamlined | Full}   (override: reply "full" or "streamlined")
```

---

## Intake Authority Chain (FIB → PRD → EXEC-SPEC)

When a PRD references a Feature Intake Brief, a strict authority chain binds every downstream stage — the FIB defines what may exist, the PRD constrains requirements to that boundary, the EXEC-SPEC constrains implementation to all three.

```
FIB-H (prose)       → human scope authority (frozen after approval)
FIB-S (structured)  → machine-readable scope/completeness authority
PRD                 → product requirements constrained by both
EXEC-SPEC           → implementation plan constrained by all three
```

### FIB Resolution

Trust the PRD's frontmatter shape (verified upstream by `prd-writer`); perform integrity checks only:

1. If `structured_ref` is declared but the referenced file does not resolve on disk → **block on broken reference**.
2. If it resolves → load FIB-S into context; record `fib_h_ref`, `fib_s_ref`, `fib_s_loaded: true` in checkpoint.
3. If absent → proceed in PRD-only mode (FIB-S gate checks become no-ops).

When FIB-S is loaded, **anti-invention** binds every downstream stage. Implementation plans are where "small" conveniences creep in — an extra modal, a fallback endpoint, a silent DTO expansion — each reasonable alone, collectively eroding the intake boundary. EXEC-SPEC may add internal helpers, adapter DTOs, and infrastructure workstreams, but **not** new operator-visible surfaces, public APIs, workflow side-paths, capabilities, or persisted shapes absent from FIB-S. See `references/intake-traceability-protocol.md` for the allowed/disallowed list and the open-question decision-record format.

---

## GOV-010 Prerequisite Check

When input is a PRD:
1. Check PRD frontmatter for `scaffold_ref` and `adr_refs`; verify referenced files exist. If missing → warn and require an explicit waiver.
2. **SRL semantic check.** If any referenced ADR introduces canonical terms, **or** PRD frontmatter declares `renders_derived_value_surface: true` (or its financial alias `renders_financial_surface_values: true`), verify a corresponding SRL extension artifact exists in `SEMANTIC_RESPONSIBILITY_LAYER.md` §8 Admitted Extension Registry. Either flag fires this gate. If absent → **hard block** (treat like a missing `scaffold_ref`): options are (a) add the SRL artifact and re-run, or (b) waive with `waive-srl: {reason}`.

Record `gov010_check` as `"passed" | "waived:{reason}" | "pending"`, and `gov010_srl_check` as `"passed" | "waived:{reason}" | "not_applicable"`.

```
[GOV-010] {PRD-ID}
  Scaffold:  {PASS|FAIL} {path}
  ADR refs:  {PASS|FAIL}
  SRL gate:  {PASS|FAIL|N/A}   (SRL FAIL when canonical terms declared but no §8 admission record)
Options on FAIL: (1) add artifact + re-run  (2) waiver — "waive-srl: {reason}" / "waive: {reason}"
```

---

## Pipeline Overview

```
Spec → [GOV-010 + FIB] → [Pre-Screen] → EXECUTION-SPEC → [Validate] → [Approve] → Execution → DoD
```

**Design principles:**
- **Sequential thinking**: use `mcp__sequential-thinking__sequentialthinking` for EXECUTION-SPEC generation.
- **Skills-only execution**: all workstreams dispatched via the Skill tool (see `expert-routing.md`).
- **Human review is the sole gate**: no automated adversarial step — `y` executes, `n` pauses for manual edit + `/build --resume`.
- **Preserve on failure**: keep completed artifacts for manual fix and resume.
- **Parallel execution**: run independent workstreams concurrently.

---

## Phase 1: EXECUTION-SPEC Generation

See `references/expert-routing.md` for the full expert consultation protocol.

### Stage 0: Load Intake Authority (FIB-S only, when present)

The pipeline does not load governance/architecture/quality context files — domain experts own those rules in their own skills with current canonical citations. The only artifact this orchestrator loads at generation time is FIB-S, when the PRD references one. When loaded, the EXEC generator uses it for capability inventory, rule/invariant enforcement, surface mapping, open-question handling, and workstream traceability (see `references/intake-traceability-protocol.md`).

### Stage 1: Architectural Scaffolding

Delegate to `lead-architect` via the Skill tool. The general agent lacks bounded-context ownership knowledge and produces incorrect phase ordering when it designs inline. lead-architect produces a workstream **skeleton only** (ID, name, type, bounded_context, dependencies) — not granular workstream details.

**Streamlined path exception:** lead-architect produces the full spec in one pass without Stage 2.

### Stage 2: Expert Consultation (Full Path Only)

Delegate each workstream to its domain expert via the Skill tool. Each expert receives only the workstream skeleton plus the FIB-S pointer (when loaded) and consults its own references for domain rules — canonical rules (ADR-015 RLS, DTO canonical, React 19 useTransition) live once, in the expert skill. See `references/expert-routing.md` for the routing table, prompt template, response format, and parallel dispatch pattern. **Invoke experts in parallel** when workstreams have no design dependencies — one message with multiple `Skill` calls.

### Stage 3: Assemble & Validate

1. **Merge expert refinements** into the final EXECUTION-SPEC.

2. **Upstream framing cross-check.** Verify the EXEC-SPEC Overview does not contradict upstream framing from the FIB or PRD. If the FIB characterizes the work as "not purely wiring" but the Overview reverts to "primarily wiring/integration", flag the contradiction — framing corrections must propagate downstream.

3. **Intake Traceability Audit (FIB-S gate).** When FIB-S is loaded, run before the approval gate. Violations block the gate — revise to remove the invention or request an intake amendment.
   - **Workstream coverage**: every workstream has a `traces_to` citing ≥1 FIB-S element (capability, rule, outcome, loop step) or `infrastructure`.
   - **Capability coverage**: every capability in `zachman.how.capabilities` is referenced by ≥1 workstream.
   - **Anti-invention — two-pass**: (1) no workstream *description* introduces surfaces/APIs/side-paths absent from `zachman.where.surfaces` or `containment.loop`; (2) extract every `app/api/` path from workstream `outputs` — each must match a declared surface in `zachman.where.surfaces[kind=api]`. The path-level scan is load-bearing (descriptions can omit paths that appear in outputs).
   - **Open-question disposition**: every `governance.open_questions_allowed_at_scaffold` item is resolved via a `decisions` record or carried forward in risks — none silently absent.
   - **Hard rule visibility**: every `severity: "hard"` rule from `zachman.why.business_rules` appears in ≥1 workstream's acceptance criteria.
   - **Decision-to-test injection**: for each resolved decision, inject a test requirement into the relevant test workstream (`"Verify DEC-{N}: {excerpt}"`). `verification: assumption` → verification-focused test; `verification: cited` → regression test.

   ```
   [INTAKE TRACEABILITY] EXEC-{ID} vs FIB-S {FIB-ID}
   WS coverage: {covered}/{total} caps · Anti-invention desc: {clean|N} · paths: {matched}/{total}
   Open questions: {resolved}/{carried}/{missing} · Hard rules: {covered}/{total}
   ```

4. **Write-Path Classification (E2E Mandate).**
   ```bash
   python .claude/skills/build-pipeline/scripts/classify-write-path.py {prd_path} {exec_spec_path}
   ```
   Script emits `detected`, `signals[]`, `has_e2e_workstream`. Branch:
   - `detected == false` → `write_path_classification: "none"`; skip to step 5.
   - `detected == true` and `has_e2e_workstream == true` → `write_path_classification: "detected"`; skip to step 5.
   - `detected == true` and `has_e2e_workstream == false` → display the banner, **auto-inject `WS_E2E`** (template + gate in `references/injection-templates.md`), record `"detected"`. If waived, record `e2e_mandate_waiver: "{reason}"`.

   ```
   [E2E MANDATE] PRD-{ID} ships write paths but has no E2E workstream.
   Signals: {pattern} at {file}:{line} — {excerpt}
   Action: adding WS_E2E (executor: e2e-testing).  Override: "skip-e2e {justification}".
   ```

   Read-only PRDs need no E2E workstream (read-only UI rendering is Tier 2 per workflows-gaps.md). The write-path mandate is UNCHANGED (FIB §F.9) — Gate B (step 5) is a separate, additive classifier for derived-value read surfaces and does not modify this step.

5. **Gate B Classification (Render-Path / Derived-Value Surface).**
   ```bash
   python .claude/skills/build-pipeline/scripts/classify-render-path.py {prd_path} {exec_spec_path}
   ```
   Script emits `detected`, `classification`, `signal`, `warranted_tiers`. Branch:
   - `classification == "none"` → `gate_b_classification: "none"`; skip to step 6.
   - `classification == "derived_value"` → `gate_b_classification: "derived_value"`; display the banner and **auto-inject the warranted tier workstreams** (templates + gate + the "own projection route ONLY" scope constraint in `references/injection-templates.md`). If waived, record `render_proof_waiver: {reason, issue_id}` — **a waiver without an `issue_id` is invalid**.

   ```
   [GATE B MANDATE] PRD-{ID} declares a derived-value surface but has no real-execution proof workstreams.
   Signal: {signal} (primary_flag | secondary_projection_dto)
   Action: adding WS_{SURFACE}_DB_INT / _ROUTE_INT / _COMPONENT.
   Override: "skip-render-proof {justification} + issue_id" (Gate B only — see waiver discipline).
   ```

6. **SRL Semantic Preflight** (trigger: `gov010_srl_check` is `"passed"` or `"waived"`, i.e. not `"not_applicable"`).
   ```bash
   python scripts/semantic/srl_intake_lint.py {exec_spec_path}
   ```
   Script emits `hard_fail_count`, `findings[]`, `status`. `hard_fail_count == 0` → `srl_preflight: "pass"`; `> 0` → **block the approval gate** until findings are resolved (override: `waive-srl-preflight: {reason}`). Record `srl_preflight: "pass" | "fail:{N}" | "waived:{reason}" | "skipped"` (`"skipped"` only when `gov010_srl_check == "not_applicable"`).

7. **Output** to `docs/21-exec-spec/EXEC-###-{slug}.md`.

8. **Validate** (both structural + governance must pass before proceeding):
   ```bash
   python .claude/skills/build-pipeline/scripts/validate-execution-spec.py docs/21-exec-spec/EXEC-###-{slug}.md
   ```
   - **Structural**: YAML syntax, executor names, dependencies, gates.
   - **Governance**: SRM ownership (no workstream claims table ownership outside the SRM); SRL semantic binding (a workstream implementing an SRL-admitted canonical term must have its test workstream's acceptance criteria reference the enforcement test IDs from the term's SRL §8 record — absent binding is a violation); migration standards (`MIGRATION_NAMING_STANDARD.md`); DTO patterns (`DTO_CANONICAL_STANDARD.md`).

9. **Initialize checkpoint** (see `references/checkpoint-format.md`).

---

## Phase 2: Approval Gate

Run the temporal integrity check first (advisory — the human decides at the gate):
```bash
python .claude/skills/build-pipeline/scripts/temporal-integrity.py {prd_path} {exec_spec_path}
```
Script emits `stale`, `stale_refs[]`, `unresolved_adrs[]`. If `stale == true`, append a `Temporal drift` block to the summary listing each stale ref (path, type, mtime) so the reviewer sees that upstream moved after generation.

Present the EXECUTION-SPEC summary:

```
EXECUTION-SPEC Generated: {PRD-ID} ({Service})
Workstreams:      WS1: {name} ({executor}) …
Execution Order:  Phase 1: [WS1] (parallel) · Phase 2: [WS2, WS3] (parallel) …
Validation:       [PASS] Structural + Governance
{If FIB-S loaded:}       Intake Traceability: [PASS]
{If preflight ran:}      SRL Semantic Preflight: [PASS|FAIL|WAIVED]
{If temporal drift:}     Temporal drift: {N} upstream artifact(s) modified after generation — {path} ({type}, {mtime})

Approve execution plan? [y/n/edit]
```

---

## Phase 3: Phased Execution

> **BLOCKING — all workstream execution uses the Skill tool.** Do not implement workstreams inline. Each workstream is dispatched to its executor skill via `Skill(skill="{executor}", args="…")`. The general agent orchestrates (parse, dispatch, collect, validate) but does not write implementation code.

> **ANTI-PATTERN — never use `Agent(subagent_type: "qa-specialist")` or any project skill name as a `subagent_type`.** `subagent_type` only accepts built-in agent types (`general-purpose`, `Explore`, `typescript-pro`, …). Project skills (`qa-specialist`, `backend-service-builder`, `api-builder`, `rls-expert`, `frontend-design-pt-2`, `e2e-testing`, `performance-engineer`, …) are dispatched **only** via `Skill(skill="…", args="…")`.

For each execution phase:
1. Parse workstreams from the EXECUTION-SPEC YAML frontmatter.
2. **Dispatch via the Skill tool in parallel** (see below).
3. Update the checkpoint after each workstream completes.
4. Run the validation gate (see `references/gate-protocol.md`).
5. Pause for human approval before the next phase.

**CRITICAL — parallel dispatch.** Workstreams marked `parallel` must be dispatched as **multiple Skill calls in a single message**. Sending them across separate messages forces sequential execution.

```
✓ ONE message, phase [WS2, WS3]:  Skill(backend-service-builder, "WS2…") + Skill(api-builder, "WS3…")
✗ Msg1: Skill(WS2) → wait ; Msg2: Skill(WS3) → wait     (sequential — wrong)
```

Consult `references/expert-routing.md` for the complete workstream-to-skill mapping. Each `Skill` call uses this `args` template:

```
Execute workstream {WS_ID} for {PRD_ID}:
**Workstream**: {WS_NAME}
**Outputs Required**: {OUTPUTS}
**Dependencies Completed**: {COMPLETED_WS}
Context from EXECUTION-SPEC: {WORKSTREAM_DETAILS}
Follow the {EXECUTOR} workflow to produce the required outputs. Validate against gate: {GATE_TYPE}
```

---

## Phase 4: Completion + DoD Validation

After all phases complete:

1. Run the DoD gate validation (type-check, lint, test, build).

2. **E2E Mandate Gate (write-path PRDs only).** If `write_path_classification == "detected"` and no `e2e_mandate_waiver`: verify ≥1 `e2e/{domain}/*.spec.ts` exists, run `npx playwright test e2e/{domain}/ --reporter=list` (redirect to `/tmp`). If none found or all fail → block with options: (1) write specs now (dispatch e2e-testing), (2) waive with justification, (3) abort. This gate is UNCHANGED (FIB §F.9); Gates A/B are additive.

3. **Gate A — Universal Test Fidelity** (ALL slices, stack-free, **NOT waivable**). Run `check-test-fidelity.py` over the slice's TOUCHED integration-named files. `detected == false` → `gate_a_fidelity: "pass"`; a slice-touched `*.int.test.ts` mocking the Supabase client constructor → **BLOCK**, `gate_a_fidelity: "fail:{N}"`. See `references/gate-protocol.md` for the command, clearing comment, and block display.

4. **Gate B — Real-Execution Proof Presence** (only when `gate_b_classification == "derived_value"`; else `gate_b_presence: "not_applicable"`, skip). Cheap checks first, stack last: Gate-A honesty → presence of all three tier files → mount verification → three-state stack probe (fail-closed) → forced-integration execution. See `references/gate-protocol.md` for the full mechanics, commands, two-config caveat, verdict mapping, and waiver discipline. Verdicts: `"pass" | "fail:{tiers}" | "blocked:stack_down" | "waived:{issue_id}"`.

5. Update `docs/MVP-ROADMAP.md` — mark PRD complete.
6. Generate a summary of files created, tests passing, gates passed.
7. Display final status via `/mvp-status`.

---

## Gate Validation

See `references/gate-protocol.md` for gate types, commands, approval UX, failure displays, and the Phase-4 Gate A/B mechanics.

---

## Checkpoint Management

See `references/checkpoint-format.md` for the complete schema. **Location**: `.claude/skills/build-pipeline/checkpoints/{ID}.json`.

**Lifecycle:**
```
EXECUTION-SPEC Generated  -> Initialize (status: "initialized", set created_at + updated_at)
Workstream Completes      -> Move WS to completed_workstreams, refresh updated_at
Gate Passes               -> Increment current_phase, refresh updated_at
Spec Amendment Defers WS  -> Move WS to dormant_workstreams, record reason in artifacts
Pipeline Completes        -> status: "complete", refresh updated_at
```

A workstream never disappears from the graph — deferring means moving it into `dormant_workstreams` so it stays accounted for. Reactivating a dormant workstream requires a spec amendment that moves it back into `pending_workstreams`.

**Resume** (`--resume`): load checkpoint from `checkpoints/{ID}.json`; display completed, in-progress, pending, and dormant workstreams (with dormant reasons); continue from the first incomplete phase — dormant workstreams are tracked but excluded from the resume scan.

**Key fields:**
- `gov010_check`: `"passed" | "waived:{reason}" | "pending"`
- `gov010_srl_check`: `"passed" | "waived:{reason}" | "not_applicable"`
- `complexity_prescreen`: `"streamlined" | "full"`
- `fib_s_loaded`: boolean
- `write_path_classification`: `"detected" | "none"`
- `srl_preflight`: `"pass" | "fail:{N}" | "waived:{reason}" | "skipped"`
- `gate_a_fidelity`: `"pass" | "fail:{N}"` (universal, NOT waivable)
- `gate_b_classification`: `"derived_value" | "none"`
- `gate_b_presence`: `"pass" | "fail:{tiers}" | "blocked:stack_down" | "waived:{issue_id}" | "not_applicable"`

**Completion binding (FIB §F.6):** a build may NOT reach `status: complete` while `gate_b_presence` is `fail:*` or `blocked:*` without a recorded waiver `issue_id` (`render_proof_waiver: {reason, issue_id}`). `gate_a_fidelity: "fail:*"` also blocks completion and has no waiver lane. Completion is bound to the gate, not merely to the checkpoint being written.

---

## Error Handling

On workstream failure: log the error in the checkpoint, preserve completed artifacts, display an actionable error with a suggested fix, and pause for human intervention. See `references/gate-protocol.md` for the failure-display format and error categorization.

---

## Quick Reference

| Command | Purpose |
|---------|---------|
| `/build PRD-XXX` | Execute PRD from start |
| `/build EXEC-###` | Execute existing EXEC-SPEC |
| `/build --resume` | Resume from checkpoint |
| `/mvp-status` | Check MVP progress |
| `/validation-gate {gate}` | Run manual gate validation |
