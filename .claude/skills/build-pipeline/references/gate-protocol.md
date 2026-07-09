# Gate Approval Protocol

This document specifies the UX and behavior for approval gates in the build pipeline.

---

## Gate Types

### Validation Gates

Run automatically after workstream completion:

| Gate ID | Command | Success Criteria |
|---------|---------|------------------|
| `schema-validation` | `npm run db:types` | Exit 0, types generated |
| `type-check` | `npm run type-check` | Exit 0, no errors |
| `lint` | `npm run lint -- {paths}` | Exit 0, no errors |
| `test-pass` | `npm test {paths}` | All tests pass |
| `build` | `npm run build` | Build succeeds |
| `e2e-write-path` | `npx playwright test e2e/{domain}/ --reporter=list` | At least 1 spec exists, all pass |

### E2E Write-Path Gate (Test-per-PRD Mandate)

**Ref:** `docs/issues/gaps/testing-arch-remediation/playwright-gate-e2e/workflows-gaps.md` §3

This gate applies only to PRDs classified as write-path during EXEC-SPEC generation
(checkpoint field `write_path_classification == "detected"`). It verifies that:

1. At least one `*.spec.ts` file exists in `e2e/{domain}/`
2. All Playwright specs pass against the local Supabase instance
3. Specs cover the critical write-path user journey (not just smoke rendering)

If the PRD was classified as read-only or the mandate was waived (checkpoint
`e2e_mandate_waiver` set), this gate is skipped.

### Approval Gates

Require human confirmation before proceeding:

| Gate | When | User Options |
|------|------|--------------|
| `spec-approval` | After EXECUTION-SPEC generation | y/n/edit |
| `phase-approval` | After each execution phase | y/n/inspect |
| `completion-approval` | Before MVP update | y/n/review |

---

## Gate UX Format

### EXECUTION-SPEC Approval

After generating the execution plan:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📋 EXECUTION-SPEC Generated: {PRD-ID} ({Service Name})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Workstreams:
  WS1: {Name} ({agent})
       → {output1}, {output2}
  WS2: {Name} ({agent}) [depends: WS1]
       → {output1}, {output2}
  ...

Execution Order:
  Phase 1: [{WS1}]           → {gate}
  Phase 2: [{WS2}, {WS3}]    → {gate}, {gate}
  Phase 3: [{WS4}]           → {gate}

External Dependencies:
  - {PRD-XXX}: {Service} (required for: {reason})

Estimated Complexity: {low/medium/high}

Validation: ✅ Structural + Intake-Traceability

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Approve execution plan? [y/n]
  y — proceed with execution
  n — save checkpoint; edit EXEC-SPEC manually, then `/build EXEC-### --resume`
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**User Options**:
- `y` — Proceed with execution
- `n` — Save checkpoint and stop. Human edits the EXEC-SPEC file directly (or re-scopes the PRD) and resumes with `/build EXEC-### --resume`. The pipeline does not re-run scaffold/expert stages on rejection — human owns the edit.

### Phase Completion Approval

After each execution phase completes:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Phase {N} Complete: {Phase Name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Workstreams Completed:
  ✅ WS{N}: {Name}
  ✅ WS{N}: {Name}

Artifacts Created:
  - {file_path_1}
  - {file_path_2}
  - {file_path_3}
  ... ({N} more files)

Validation: ✅ {gate_name} passed
  Command: {command}
  Result: {summary}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Next: Phase {N+1} ({Phase Name})
  - WS{N}: {Description}
  - WS{N}: {Description}

Continue? [y/n/inspect]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

**User Options**:
- `y` - Continue to next phase
- `n` - Pause pipeline (can resume later)
- `inspect` - Show detailed file contents for review

### Phase Failure

When a workstream fails:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Phase {N} Failed: {Phase Name}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Failed Workstream: WS{N} ({Name})

Error:
  {error_type}: {error_message}
  Location: {file_path}:{line_number}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Completed Before Failure:
  ✅ WS{N}: {Name}
  ✅ WS{N}: {Name}

Preserved Artifacts:
  - {file_path_1}
  - {file_path_2}

Suggested Fix:
  {actionable_suggestion}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Checkpoint saved. Resume after fix with:
  /build {PRD-ID} --resume

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### Pipeline Completion

When all phases complete successfully:

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎉 Pipeline Complete: {PRD-ID} ({Service Name})
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Summary:
  Phases Completed: {N}
  Workstreams: {N}
  Files Created: {N}
  Tests Passing: {N}

Artifacts:
  Migration:  {migration_path}
  Service:    services/{domain}/
  Routes:     app/api/v1/{domain}/
  Hooks:      hooks/{domain}/
  Tests:      {N} unit, {N} integration

Validation Gates:
  ✅ schema-validation
  ✅ type-check
  ✅ lint
  ✅ test-pass
  {If write-path: ✅ e2e-write-path}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MVP Progress Updated:
  Service: {ServiceName} → implemented
  Phase {N}: {status}
  Completion: {percentage}%

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## Gate Behavior

### Validation Gate Execution

```python
def run_validation_gate(gate_id: str, paths: list[str]) -> GateResult:
    """
    Execute a validation gate command.

    Returns:
        GateResult with passed/failed status and details
    """
    gate_config = GATES[gate_id]
    command = gate_config.command.format(paths=' '.join(paths))

    result = subprocess.run(command, shell=True, capture_output=True)

    return GateResult(
        gate_id=gate_id,
        passed=result.returncode == 0,
        command=command,
        stdout=result.stdout.decode(),
        stderr=result.stderr.decode(),
        duration_ms=elapsed
    )
```

### Approval Gate Behavior

When an approval gate is reached:

1. **Display gate summary** using format above
2. **Wait for user input** via AskUserQuestion or direct prompt
3. **Process response**:
   - `y` → Continue pipeline
   - `n` → Save checkpoint, exit gracefully
   - `edit` → Open EXECUTION-SPEC for modification
   - `inspect` → Display detailed artifact contents

### Checkpoint Behavior

After each successful approval gate:

1. **Save state** to checkpoint file
2. **Include**:
   - Current phase number
   - Completed workstreams
   - Pending workstreams
   - Artifact paths
   - Timestamp
3. **Location**: `.claude/skills/build-pipeline/checkpoints/{PRD-ID}.json`

---

## Error Categorization

### Recognizable Errors

| Error Type | Pattern | Suggested Fix |
|------------|---------|---------------|
| Type mismatch | `Property 'x' does not exist` | Check DTO field inclusion |
| Import error | `Cannot find module` | Verify path and exports |
| RLS violation | `Row level security` | Check casino_id scoping |
| Lint error | `ESLint:` | Run `npm run lint:fix` |
| Test failure | `Expected X but got Y` | Review test expectations |

### Generic Errors

For unrecognized errors:
1. Display full error output
2. Show relevant file context
3. Suggest manual investigation
4. Preserve checkpoint for resume

---

## Implementation Notes

### AskUserQuestion Integration

For approval gates, use the AskUserQuestion tool:

```typescript
// Example gate approval question
{
  question: "Phase 2 complete. Continue to Phase 3 (Route Handlers)?",
  header: "Phase Gate",
  options: [
    { label: "Continue", description: "Proceed to next phase" },
    { label: "Pause", description: "Save checkpoint and exit" },
    { label: "Inspect", description: "Review created artifacts" }
  ],
  multiSelect: false
}
```

### Console Output

Gate displays use box-drawing characters for visual clarity:
- `━` (U+2501) for horizontal lines
- Standard emoji for status indicators
- Consistent width for alignment

---

## Phase-4 DoD Gates: A (Fidelity), B (Render-Proof)

These run at Phase 4 completion. SKILL.md Phase 4 carries the trigger conditions,
checkpoint verdicts, and waiver discipline; the mechanics live here.

### Gate A — Universal Test Fidelity (NOT waivable)

Universal, stack-free, honesty gate (FIB §F.2/§F.5). Run the fidelity grep over the
slice's **touched** integration-named files only (files the slice created, or whose test
body it modified). Gate A is not retroactive — it does not fail on untouched legacy
mocked-int files.

```bash
python .claude/skills/build-pipeline/scripts/check-test-fidelity.py \
    {touched_int_file_1} {touched_int_file_2} ...
```

Script emits JSON with `detected`, `violations[]`, `cleared[]`. Branch:
- `detected == false` → `gate_a_fidelity: "pass"`; proceed.
- `detected == true` (uncleared client-constructor mock in a slice-touched `*.int.test.ts`)
  → **BLOCK**, `gate_a_fidelity: "fail:{N}"` (N = `violations.length`). A flagged line is cleared
  only by an explicit `// integration-fidelity:allow <reason>` comment with a non-empty reason.
  No waiver lane exists.

```
[GATE A BLOCK] {N} integration-named test file(s) mock the Supabase client constructor.
Coverage theatre — a file claiming integration must really hit the DB:
  - {pattern} at {file}:{line} — {excerpt}
Action: convert the mock to a real-DB integration test, or annotate the line with
`// integration-fidelity:allow <reason>`. Gate A is NOT waivable.
```

### Gate B — Real-Execution Proof Presence (only when `gate_b_classification == "derived_value"`)

Cheap checks first, stack last (FIB §F.4). If `gate_b_classification == "none"`, record
`gate_b_presence: "not_applicable"` and skip entirely — non-derived builds stay stack-free.

1. **Gate A honesty** (cheap, already run). If it blocked, Gate B never reaches the stack.
2. **Presence existence** (cheap). Block unless ALL three warranted tier files exist:
   service derivation `*.int.test.ts`, the surface's OWN projection-route `*.int.test.ts`
   (role matrix + cross-casino isolation), and component render test. Any missing tier →
   `gate_b_presence: "fail:{tiers}"`, BLOCK (failure, not warning).
3. **Mount verification** (cheap). Confirm the component is imported and rendered on its
   declared operator surface. Absence → gate failure.
4. **Stack probe** (cheap, FIB §I.1.c). Runs only after the cheap checks pass, immediately
   before execution. THREE-STATE, fail-closed:

   ```bash
   timeout 15 npx supabase status -o env > /tmp/gateb-stack.env
   ```
   - probe `rc == 0` → stack UP, continue to execution.
   - probe `rc != 0` → **BLOCK (`blocked:stack_down`)** — distinct from FAIL, NOT a
     `skip-render-proof` waiver (infra-down ≠ deliberate deferral). Halt non-zero, record
     `gate_b_presence: "blocked:stack_down"`, emit "run `npx supabase start`". Never a silent green.
5. **Execution** (expensive, only if probe UP). Force `RUN_INTEGRATION_TESTS=true` so
   `describe.skip` cannot mask absence:

   ```bash
   RUN_INTEGRATION_TESTS=true npx jest --config jest.integration.config.js \
       --testPathPatterns='services/{context}/__tests__/' \
       --testPathIgnorePatterns='trees/' \
       --testPathIgnorePatterns='\.claude/' \
       --ci --runInBand > /tmp/gateb-integration.log 2>&1
   ```
   Read `/tmp/gateb-integration.log` selectively (Agent Shell Safety — never stream large output).

   > **TWO-CONFIG CAVEAT (FIB §I.1.c.6).** The component render tier runs under the **jsdom**
   > config (`jest.config.js`), NOT the node integration config. Gate-B execution is therefore
   > **two separate invocations** — the node integration run above plus a separate jsdom run for
   > the component render tier. Do NOT collapse them into one.

**Verdict mapping:**
- execution rc `0` → `gate_b_presence: "pass"`.
- execution rc `!= 0` (tests ran and failed) → `gate_b_presence: "fail:{tiers}"`, FAIL.
- probe down (never executed) → `gate_b_presence: "blocked:stack_down"`, BLOCK.

**Waiver discipline (FIB §F.5).** Gate A is NOT waivable. A Gate B waiver `skip-render-proof`
requires BOTH: (1) explicit **human approval at the approval gate** — the orchestrator may not
self-waive; and (2) a tracked follow-up `issue_id`, recorded as
`render_proof_waiver: {reason, issue_id}` with `gate_b_presence: "waived:{issue_id}"`.
**A waiver without an `issue_id` is invalid.** A `blocked:stack_down` verdict is never satisfied
by a waiver — fix the stack.
