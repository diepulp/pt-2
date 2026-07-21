# Authority Chain & Artifact Map

Use this to point any session at the right authoritative file — and away from the stale ones.

## Authority chain (higher wins on conflict — README §"Authority chain")

```
0. FIB-constitutional-graph-steward            ROOT SCOPE (in/out, ruling shape, §16 gate)
1. ORG-GRAPH-PHASE-LEDGER-001                  SEQUENCING (phase gates; "v0" = Phases 0–4)
2. PRD-H-constitutional-graph-steward-v0       REQUIREMENTS & ACCEPTANCE
   + PRD-H-P4-steward-ruling-skill-v0          Phase-4 requirements (the active EXEC target)
3. static-dynamic-graph-directive (§4.4)       the steward_ruling SHAPE + static/dynamic model
4. ORG-GRAPH-P3/P4 plans + briefs              per-phase execution detail
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1      the frozen ID join-key namespace (sole ID authority)
   ── ARC + RESEARCH are NON-authoritative (compass only)
```

## Folder map — root `docs/00-vision/agentic-loop/agentic-harness/`

| Folder / file | Role |
|---|---|
| `00-authority/` | FIB, static/dynamic directive, constitution-drafting directive, **phase ledger** |
| `10-requirements/` | PRD-H (main), PRD-H-P2 (sidecar), **PRD-H-P4 (the active EXEC target)** |
| `20-plans-briefs/` | P3 traversal-engine plan (executed), **P4 steward-ruling brief** (field→query wiring), `constitutional-change-path-direction.md` (mutation-path seed, §16) |
| `30-reference/` | ⚠ **NON-authoritative:** ARC (stale slugs/scope), RESEARCH (industry compass), the skill-creation brief |
| `40-deliverables/` | **SOURCE OF TRUTH** — see below |
| `90-status/` | PRECIS-0-3, phase-4 scaffold directive, ruling-shape reconciliation handoff, DA findings |

**`40-deliverables/` (source of truth):**
`D3LT-ORGANISM-CONSTITUTION-v0.md`, `D3LT-ORGANISM-GRAPH-v0.yaml`, `organism.schema.json`, `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md`, `STEWARD-RULING-SCHEMA-v0.yaml`, `examples/steward-ruling-loyalty-accrual-v0.yaml`.

## Other key pointers

- **Scaffold (intent frozen):** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
- **Tooling:** `tools/organism-graph/` — `load_graph.py`, `queries.py`, `validate_graph.py`, `run_golden.py`, `requirements.txt`, `golden_questions.yaml`, `negative-test.yaml` (+ Phase-4 `steward_report.py`, to be built)
- **Proof oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Skill format:** `.claude/skills/agent-skill-spec.md`
- **Structural exemplars:** `.claude/skills/split-brain-authority/`, `.claude/skills/system-canon-propagation-authority/`

## Current arc state (verify against the ledger)

Phases 0–3 gate-passed 2026-07-07; engine live (`run_golden.py` 11/11 GREEN, read-only proven). **Phase 4 = scaffold done, awaiting build kickoff**, `blocked_by: null`. Ruling shape frozen `09cf561f`; PRD-H-P4 patched to v0.3 (D1 = Option-A frozen). v0 = one ruling on RS→Loyalty; platform items sit behind §16.
