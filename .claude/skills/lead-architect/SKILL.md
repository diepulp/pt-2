---
name: lead-architect
description: Design and validate PT-2 system architecture. This skill should be used for bounded context design, service decomposition, SRM updates, ADR creation, technical debt evaluation, and architecture compliance validation. Produces canonical documentation (SRM, ADR, API specs). Also use it to draft a decision-only ADR for a seam governed by the org-graph harness (today the RatingSlip→Loyalty `e3` theo seam, ADR-068) — consuming the frozen SGSL briefing, the Steward ruling, and split-brain-authority's candidate analysis, recommending a disposition, and leaving the decision to the human gate. Delegates to prd-writer skill for PRD creation and build-pipeline skill for EXECUTION-SPEC generation.
---

# Lead Systems Architect

Design, validate, and document system architecture for PT-2.

## Quick Start

```
1. Query Memori → 2. Load existing docs → 3. Design → 4. Validate → 5. Document
```

**Pre-flight** (optional):
```bash
python .claude/skills/lead-architect/scripts/check_primitive_freshness.py
```

## When to Use This Skill

**Use this skill for:**
- Bounded context design and service decomposition
- SRM (Service Responsibility Matrix) updates
- ADR (Architecture Decision Record) creation
- Technical debt evaluation
- Architecture compliance validation
- Schema design and invariant definition
- **EXECUTION-SPEC scaffolding** (vertical slices, phase ordering, workstream skeletons)
- **Decision-only ADRs on harness-governed seams** — see [Harness-Governed Decisions](#harness-governed-decisions-org-graph-harness)

**Delegate to domain expert skills:**

| Domain | Expert Skill | Delegate What |
|--------|--------------|---------------|
| PRD creation | `prd-writer` | Product requirements |
| Service layer details | `backend-service-builder` | DTOs, migrations, CRUD patterns |
| API/Route handlers | `api-builder` | OpenAPI contracts, route implementation |
| RLS policies | `rls-expert` | ADR-015/020 patterns, security |
| React components | `frontend-design-pt-2` | React 19 patterns, PT-2 UI |
| E2E testing | `e2e-testing` | Playwright patterns, TDD |

### EXECUTION-SPEC Scaffolding Role

When invoked by `build-pipeline` for EXECUTION-SPEC generation:

**DO provide (architectural scaffolding):**
- Vertical slice identification
- Bounded context ownership per workstream
- Phase ordering and dependencies
- Workstream SKELETON: ID, name, type, dependencies, bounded_context

**DO NOT provide (leave for domain experts):**
- Granular output file lists
- Domain-specific patterns (ADR-015 RLS, DTO canonical standard)
- Implementation hints
- Detailed validation criteria

**Example scaffold output:**
```yaml
workstreams:
  WS1:
    name: Database Schema
    type: database
    bounded_context: rating-slip-service
    dependencies: []
    # Details: Consult backend-service-builder

  WS2:
    name: RLS Policies
    type: rls
    bounded_context: rating-slip-service
    dependencies: [WS1]
    # Details: Consult rls-expert
```

The `build-pipeline` will invoke domain experts to refine each workstream with granular specifications.

## Extended Thinking Triggers

Use specific phrases to allocate thinking budget:

| Phrase | Budget Level | Use Case |
|--------|--------------|----------|
| `think` | Low | Simple design, straightforward assertions |
| `think hard` | Moderate | Complex workflow, edge cases |
| `think harder` | High | Multi-step verification, architectural |
| `ultrathink` | Maximum | Critical flow design, security verification | Systems design/architecure decisions

## Core Workflow

### Step 1: Discovery

**Query existing knowledge first:**
- Check Memori for past decisions: `/arch-memory decisions`
- Locate docs via `SDLC_DOCS_TAXONOMY.md` section 7 cheatsheet
- Load SRM for affected bounded contexts
- Review SLAD §308-348 for service structure patterns
- Check `types/database.types.ts` for current schema

**Principle:** Extend what exists rather than designing from scratch.

### Step 2: Model Domain

- Sketch entities and relationships (textual ERD)
- Describe core flows (inputs → processing → outputs)
- Identify invariants ("this should remain true")
- Map to existing schema

### Step 3: Design Architecture

- Propose 1-2 options with tradeoffs
- Select recommended option with justification
- Validate against:
  - PT-2 tech stack (Next.js 16, Supabase, React 19)
  - `OVER_ENGINEERING_GUARDRAIL.md`
  - Existing patterns in SLAD

### Step 4: Validate Compliance

Run validation checklist from `references/validation-checklist.md`:
- Cross-reference affected docs (SRM, ADR, API specs)
- Check DTO compliance per `DTO_CANONICAL_STANDARD.md`
- Verify Zod schema requirements per ADR-013
- Confirm RLS implications
- **Surface Classification (ADR-041)** — if designing a new UI surface or EXEC-SPEC:
  - Verify all 4 mandatory §5 fields are present (hard rejection gate):
    1. **Rendering Delivery** — RSC Prefetch | Client Shell | Hybrid (cite §4 Q1 criteria)
    2. **Data Aggregation** — BFF RPC | BFF Summary | Simple Query | Client-side Fetch (cite §4 Q2 criteria)
    3. **Rejected Patterns** — at least 1 alternative per axis with clause citation
    4. **Metric Provenance** — every truth-bearing metric cited from `METRIC_PROVENANCE_MATRIX.md` with Truth ID + truth class + freshness
  - New metrics require governed matrix amendment (new MEAS row per §5.1, next available: MEAS-013)
  - Reference: `docs/70-governance/SURFACE_CLASSIFICATION_STANDARD.md`, exemplars at `docs/70-governance/examples/`
- **Testing Governance (ADR-044)** — if introducing new bounded contexts, services, or surfaces:
  - Verify testing tier declarations exist per `TESTING_GOVERNANCE_STANDARD.md` §5 health-state vocabulary
  - New services must specify which test layers apply (unit, integration, E2E) and their enforcement tier (Required/Advisory/Quarantined)
  - CI changes that reduce enforcement require §12 disclosure
  - Reference: `docs/70-governance/TESTING_GOVERNANCE_STANDARD.md`, `docs/80-adrs/ADR-044-testing-governance-posture.md`
- **SRL Semantic Admission (SEMANTIC_RESPONSIBILITY_LAYER.md)** — if the design introduces new canonical terms, result states, authority claims, or operator-visible surface labels:
  - A canonical term must have an SRL record before it appears in any DTO, migration, API contract, or UI label (SRL Rule 2)
  - New terms are admitted via `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` §9: Direct SRM ownership amendment (obvious existing owner, no architectural change), ADR-backed semantic amendment (changes authority, formula, result state, or projection ownership), or Candidate term review
  - Every admitted term must answer all six Zachman interrogatives within its SRL record (SRL §5)
  - Any ADR that introduces terminology must bind each term to SRM ownership; an ADR without SRL binding is incomplete (SRL Rule 1)
  - Reference: `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md`, exemplar: `docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml`

### Step 5: Document

Update canonical docs atomically:
- SRM - Service boundaries and ownership
- ADR - Decision records for significant tradeoffs
- API Contracts - Route definitions, payloads
- Schema Changes - Migrations with invariants
- SRL - New semantic extension artifact (`SEMANTIC_RESPONSIBILITY_LAYER.md` §8) when new canonical terms are admitted

## Harness-Governed Decisions (org-graph harness)

PT-2 has an org-graph governance harness under `tools/organism-graph/`: a frozen organism graph, the Constitutional Graph Steward (rulings), SGSL (typed briefings), and a Lane 2 coordination plane (durable cases that wait at human gates). It currently governs exactly **one seam**, `e3` (RatingSlip → Loyalty accrual theo), and that seam's authority decision is **ADR-068**, gate **H-2** of the active `e3` execution experiment. Anything else you design is outside the harness; use the normal workflow above.

**How this skill works with the harness: in tandem, consume-first.** Every harness layer is built so it cannot decide who owns a meaning; only a human can, at a named gate. Your job is to read the harness's *frozen* artifacts and the domain skills' analyses, draft the decision document, and recommend. You do not call harness tools to generate design input, and you never perform a harness act. The frozen artifacts are the record the human already signed, so a fresh live reading adds a second source that could disagree with it.

When the decision is on a harness-governed seam:

1. **Orient.** Read the experiment ledger's resume brief (`docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/90-status/E3-EXPERIMENT-LEDGER.md`) and whatever directive invoked you (for ADR-068: `…/90-status/H-2-directive.md`).
2. **Consume, don't regenerate.** Cite the frozen SGSL envelope, the recorded Steward governance ruling, the pre-ADR reconnaissance, the Loyalty decay RCA §5/§7, and `split-brain-authority`'s candidate analysis. Do not ask for a fresh Steward ruling; on an unchanged graph it reproduces the recorded one.
3. **Use harness vocabulary (ADR-065).** Say "ratified `authoritative_site`" with its `authority_status` and `authority_scope`, never "canonical owner". Cite a graph site by label *and* evidence anchor: the label `mint_points_rpc` names no function; its anchor is `rpc_accrue_on_close`.
4. **Draft in decision-only mode.** Discharge the three human-decision triggers (owner · conform or supersede ADR-039 D3 · subordination rule), recommend a disposition, and label it a recommendation. Status stays `Proposed` and the ADR-065 authority fields stay empty until the human signs.
5. **Apply the DoD override.** No SRM/SRL edits, no implementation plan, no surface inventory before the freeze. Record those as deferred obligations for the experiment's Phase 4.
6. **Leave harness state untouched.** Never edit the graph sidecar, `sgsl/`, `lane2/`, or ADR-039's status line (the governance validator's C2.5 check pins that exact string). Never run `grant-gate`. After writing, run `python3 tools/organism-graph/validate_governance.py` read-only and confirm it still reports `GREEN: 0 error(s), 0 human trigger(s), 9 standing review obligation(s)`.

The read/call/never-touch table, the ADR skeleton, the completeness check, the DoD override, and the traps are in `references/harness-governed-adr.md`. Read it before drafting.

## PT-2 Constraints

### Next.js 16 Requirements

| Pattern | Requirement |
|---------|-------------|
| Dynamic params | `params: Promise<{ id: string }>` - MUST await |
| Cache revalidation | `revalidateTag(tag, 'max')` |
| Server Actions | `useActionState` returns `[state, action, pending]` |
| Cache tags | `cacheTag('tag')` (stable API) |

### Service Layer Patterns

- Functional factories, not classes
- Explicit interfaces, avoid `ReturnType` inference
- Type `supabase` as `SupabaseClient<Database>`
- Single source of truth: `types/database.types.ts`

### Migration Naming Convention (CRITICAL)

**Format:** `YYYYMMDDHHMMSS_description.sql`

```bash
# Generate timestamp for new migration:
date +%Y%m%d%H%M%S
# Example: 20251211153228

# Correct naming:
20251211153228_adr015_rls_compliance_patch.sql
20251210001858_adr015_backfill_jwt_claims.sql

# WRONG - will be rejected:
20251212000000_some_migration.sql  # Placeholder zeros
migration_name.sql                  # Missing timestamp
2025-12-11_migration.sql           # Wrong format
```

**Always** generate a real timestamp when creating migrations. Never use placeholder values like `000000`.

### Temporal Standardization (TEMP-001/002/003)

When designing or reviewing architecture that touches `gaming_day`, date ranges, casino time, or timezone-aware queries:

1. **Start at the Temporal Patterns Registry**: `docs/20-architecture/temporal-patterns/INDEX.md`
2. **Three-layer function contract**: Layer 1 (IMMUTABLE pure math), Layer 2 (casino-scoped wrapper), Layer 3 (RLS-context wrapper). See TEMP-001 §3.
3. **CasinoService is the single temporal authority**. No other service or JS code may define business dates.
4. **RPCs derive scope from RLS context** (ADR-024). No `casino_id` parameter on temporal RPCs.
5. **Triggers must call `compute_gaming_day()`** — no inline boundary logic (TEMP-003 §6).
6. **Banned in query paths**: `toISOString().slice(0, 10)`, `new Date()` arithmetic, `getUTC*()` for business dates.
7. **RSC performance path**: Server components must use `getServerGamingDay()` → `rpc_current_gaming_day()` — never JS date math (TEMP-003 §4.2).

**Implementation**: PRD-027 defines workstreams for `rpc_current_gaming_day()`, `rpc_gaming_day_range()`, MTL trigger fix, server helper, ESLint gate, and boundary tests.

### Anti-Patterns (Critical)

**Migration:**
- Placeholder timestamps (`20251212000000`)
- Missing timestamp prefix
- Non-numeric timestamp formats

**Service Layer:**
- Class-based services
- `ReturnType<typeof createXService>`
- Global singletons
- `as any` casting

**DTO (per DTO_CANONICAL_STANDARD.md v2.1.0):**
- Manual `interface` for Pattern B services
- Raw `Row` type exports
- Missing `dtos.ts` in Pattern B
- `as` casting on query/RPC results

**Zod (per ADR-013):**
- Missing `schemas.ts` for HTTP services
- Inline schemas in route handlers
- `DTO` suffix for schema types (use `Input`/`Query`)

## Output Format

### Architecture Brief

```markdown
## [Feature] Architecture

### Context & Scope
[Problem statement and boundaries]

### Constraints & Assumptions
[Technical, business, regulatory]

### High-Level Design
[Description + mermaid diagram if complex]

### Alternatives Considered
[Options and why rejected]
```

### SRM Update

```markdown
## Service: [service-name]
**Domain:** [bounded context]
**Responsibility:** [what it owns]
**Owns:**
- Data: [tables]
- Business Rules: [logic]
- API Surface: [routes]
**Dependencies:** [services called]
```

### ADR

```markdown
# ADR-XXX: [Decision]

**Status:** Proposed | Accepted
**Date:** YYYY-MM-DD

## Context
[Why this decision is needed]

## Decision
[What we're choosing]

## Consequences
[Tradeoffs and implications]
```

### Implementation Plan

```markdown
## Workstreams

### Database
- [ ] Migration: `YYYYMMDDHHMMSS_description.sql`
- [ ] RLS policies
- [ ] Run `npm run db:types`

### Service Layer
- [ ] `dtos.ts` with Pick/Omit types
- [ ] `schemas.ts` with Zod (if HTTP)
- [ ] `mappers.ts` with typed input
- [ ] `selects.ts` with column sets
- [ ] `crud.ts` (no `as` casting)

### Testing
- [ ] Mapper unit tests
- [ ] RLS policy tests
- [ ] Integration tests
```

## Resources

### Skill References

| File | Purpose |
|------|---------|
| `references/QUICK_START.md` | Entry point |
| `references/architecture-rules.md` | Patterns and anti-patterns |
| `references/validation-checklist.md` | Pre/post validation |
| `references/dto-compliance.md` | DTO enforcement |
| `references/output-templates.md` | SRM, ADR, API templates |
| `references/harness-governed-adr.md` | Decision-only ADR on a harness-governed seam (ADR-068 / `e3`): read/call/never-touch, ADR-065 vocabulary, skeleton, DoD override, traps |

### PT-2 Docs

| Document | Purpose |
|----------|---------|
| `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md` | Bounded contexts |
| `docs/20-architecture/SERVICE_LAYER_ARCHITECTURE_DIAGRAM.md` | Patterns |
| `docs/25-api-data/DTO_CANONICAL_STANDARD.md` | DTO rules (v2.1.0) |
| `docs/80-adrs/ADR-013-zod-validation-schemas.md` | Zod requirements |
| `docs/70-governance/OVER_ENGINEERING_GUARDRAIL.md` | OE checks |
| `docs/70-governance/SURFACE_CLASSIFICATION_STANDARD.md` | Surface rendering + data aggregation classification (ADR-041) |
| `docs/70-governance/METRIC_PROVENANCE_MATRIX.md` | Truth semantics for MEAS-001–012 (v2.0.0) |
| `docs/70-governance/audits/GOVERNANCE-AUDIT-TEMPLATE.md` | Reusable surface provenance audit methodology |
| `docs/80-adrs/ADR-041-surface-governance-standard.md` | Surface Classification + Metric Provenance requirements |
| `docs/80-adrs/ADR-044-testing-governance-posture.md` | Testing governance dual-artifact model |
| `docs/70-governance/TESTING_GOVERNANCE_STANDARD.md` | Test-layer taxonomy, enforcement tiers, green CI semantics |
| `docs/20-architecture/temporal-patterns/INDEX.md` | Temporal patterns registry |
| `docs/20-architecture/temporal-patterns/TEMP-001-gaming-day-specification.md` | Gaming day computation (3-layer contract) |
| `docs/20-architecture/temporal-patterns/TEMP-002-temporal-authority-pattern.md` | CasinoService temporal authority |
| `docs/20-architecture/temporal-patterns/TEMP-003-temporal-governance-enforcement.md` | Banned patterns, CI gates, remediation |
| `docs/10-prd/PRD-027-temporal-standardization-v0.1.md` | System time standardization PRD |
| `docs/70-governance/SIGP/SEMANTIC_INTEGRITY_GOVERNANCE_PROTOCOL.md` | SIGP - Domain semantic coherence |
| `docs/70-governance/EXEMPLAR_SLICE_DISCIPLINE.md` | VErtical collapse exemplar rollout doctrine |
| `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` | Semantic Responsibility Layer — canonical term admission registry; admission paths (§9), enforcement rules (§7), class registry (§6) |
| `docs/issues/table-inventory-accounting-canon/thesaurus/SRL-TIA-001-table-inventory-accounting.yaml` | TIA exemplar SRL extension — 6 canonical terms with full Zachman records, 8 legacy alias dispositions |

### Related Skills

| Skill | Use When |
|-------|----------|
| `prd-writer` | Creating or validating PRDs |
| `build-pipeline` | Generating EXECUTION-SPECs |
| `backend-service-builder` | Implementing services |
| `api-builder` | Implementing Route Handlers |
| `agentic-harness-authority` | What a harness term, layer, gate, or boundary means; whether something is in harness scope |
| `split-brain-authority` | The evidenced candidate set for a contested authority, ahead of a human decision gate (it never picks one) |
| `constitutional-graph-steward` | A verdict on a development request (route, admissibility, containment). Its recorded `e3` ruling already exists; do not re-run it for ADR-068 |

## Definition of Done

Architecture task is complete when:

1. Problem and scope clearly stated
2. Single recommended architecture with justification
3. Core flows described (inputs → processing → outputs)
4. Ownership boundaries defined
5. Canonical docs updated atomically
6. Documentation consistency validated
7. Open questions/risks listed
8. Implementation plan actionable
9. If new canonical terms introduced: SRL extension record created in `SEMANTIC_RESPONSIBILITY_LAYER.md` §8; each term bound to SRM owner

**Exception — decision-only ADR on a harness-governed seam:** item 2 becomes a labelled recommendation (the human decides), items 5, 8, and 9 are deferred and recorded as obligations, and harness tripwires are added. See `references/harness-governed-adr.md` §5.

## Non-Goals

This skill does NOT:
- Write implementation code (use implementation skills)
- Create PRDs (use `prd-writer` skill)
- Generate EXECUTION-SPECs (use `build-pipeline` skill)
- Decide business priorities
- Ratify an `authoritative_site` for a contested meaning, grant a Lane 2 gate, or edit the organism graph, `sgsl/`, or `lane2/` (those are human acts or Phase 4 work)
