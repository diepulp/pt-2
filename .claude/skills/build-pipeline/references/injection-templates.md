# EXEC-SPEC Workstream Injection Templates

Auto-injected workstreams the pipeline adds to an EXEC-SPEC when a classifier fires.
Each block is a literal template — substitute `{domain}`, `{context}`, `{SURFACE}` and
add the named `gate` to the spec's gates definition. See SKILL.md Phase 1 steps 4–5 for
the branching logic and checkpoint recording that governs when these are injected.

---

## WS_E2E — Write-Path E2E Tests

Injected when `classify-write-path.py` reports `detected == true` and `has_e2e_workstream == false`.
Add `e2e-write-path` to the gates definition.

```yaml
WS_E2E:
  name: E2E Write-Path Tests
  description: Playwright specs covering write-path user journeys
  executor: e2e-testing
  executor_type: skill
  depends_on: [all implementation workstreams]
  outputs:
    - e2e/{domain}/*.spec.ts
  gate: e2e-write-path
  estimated_complexity: medium
```

---

## Gate B — Derived-Value Real-Execution Proof Tiers

Injected when `classify-render-path.py` reports `classification == "derived_value"`.
`warranted_tiers` maps 1:1 to these workstreams
(`service_db_int` → `WS_*_DB_INT`, `route_int` → `WS_*_ROUTE_INT`, `component_render` → `WS_*_COMPONENT`).
Add `gate-b-presence` to the gates definition.

> `WS_*_ROUTE_INT` proves the derived surface's **own projection route ONLY**
> (role matrix + cross-casino isolation). This is **not** a broad all-routes / all-casino-scoped-routes
> RLS mandate — that tier was considered and pulled (FIB §F.3 / §G). Do not expand it.

```yaml
WS_{SURFACE}_DB_INT:
  name: Derived-Value Service Integration Tests
  description: Real-DB integration specs for the derived-value computation
  executor: qa-specialist
  executor_type: skill
  depends_on: [service derivation workstream]
  outputs:
    - services/{context}/__tests__/*.int.test.ts
  gate: gate-b-presence
  estimated_complexity: medium
WS_{SURFACE}_ROUTE_INT:
  name: Projection-Route Boundary Integration Tests
  description: Role matrix + cross-casino isolation for the surface's OWN projection route ONLY
  executor: qa-specialist
  executor_type: skill
  depends_on: [projection route workstream]
  outputs:
    - app/api/**/__tests__/*.int.test.ts
  gate: gate-b-presence
  estimated_complexity: medium
WS_{SURFACE}_COMPONENT:
  name: Component Render Tests
  description: Rendered-state tests for the derived-value component on its operator surface
  executor: qa-specialist
  executor_type: skill
  depends_on: [component workstream]
  outputs:
    - components/**/__tests__/*.test.tsx
  gate: gate-b-presence
  estimated_complexity: medium
```
