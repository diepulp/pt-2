# Constitutional Graph Steward — Artifact Index

> **Looking for the bigger picture?** This README indexes the org-graph *build itself*. For how the org-graph fits alongside `split-brain-authority`, `system-canon-propagation-authority`, `tia-canon-authority`, `financial-model-authority`, and the rest of PT-2's remediation skills — the full system, not just this piece — see [`AGENTIC-HARNESS-TOPOLOGY.md`](./AGENTIC-HARNESS-TOPOLOGY.md).

**What this is:** the agentic-harness build that gives the development harness a
persistent, queryable *organism-level model* of the app, with a **Steward** that
issues admission rulings before feature work proceeds. Built **outside** the
product feature-pipeline (it owns no table/RLS/DTO), but inside
`FIB → PRD → EXEC → build verification` governance.

**Reorganized 2026-07-08** from a flat 15-file directory into role-based folders so
future development doesn't stall hunting for the authoritative artifact. If you read
one thing next, read the **current actionable phase** (below) and its brief.

---

## Current state (read this first)

- **Phases 0–3: DONE**, all gates passed 2026-07-07.
- **Phase 4 (Steward ruling): READY / not yet built.** `blocked_by: null`.
- **Engine is live:** `python tools/organism-graph/run_golden.py` → 11/11 GREEN,
  read-only proven.
- **Next deliverable:** `tools/organism-graph/steward_report.py` — see
  [`20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md`](20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001.md).
- **Terminal:** the arc STOPS at the accepted ruling; all platform wiring (CI, MCP,
  `/organism` skill) is behind the FIB §16 expansion gate — not in scope.

---

## Authority chain (when documents conflict, higher wins)

```text
0. FIB-constitutional-graph-steward        ROOT SCOPE AUTHORITY (in/out, ruling shape, §16 gate)
1. ORG-GRAPH-PHASE-LEDGER-001              SEQUENCING AUTHORITY (the phase gates; "v0" = sum of Phases 0–4)
2. PRD-H-constitutional-graph-steward-v0   REQUIREMENTS & ACCEPTANCE AUTHORITY
3. static-dynamic-graph-directive (§4.4)   the steward_ruling SHAPE
4. ORG-GRAPH-P3/P4 plans + briefs          per-phase execution detail
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1  the frozen ID join-key namespace
   ── ARC + RESEARCH are NON-authoritative (see 30-reference/)
```

---

## Folders

| Folder | Role | Contents |
|---|---|---|
| **00-authority/** | What you MUST obey | FIB (root scope), static/dynamic directive (north star), constitution-drafting directive, **phase ledger** (the gates) |
| **10-requirements/** | What to build | PRD-H (main), PRD-H-P2 (sidecar) |
| **20-plans-briefs/** | How each phase executes | P3 traversal-engine plan (EXECUTED), **P4 steward-ruling brief (ACTIVE)** |
| **30-reference/** | ⚠ **NON-AUTHORITATIVE** — compass only, do NOT build from | ARC (impl-sequence ref, stale slugs/scope), RESEARCH (industry compass) |
| **40-deliverables/** | **THE SOURCE OF TRUTH** — tool-consumed | constitution (P0), mapping/ID namespace (P1), `organism.schema.json` (P1), `D3LT-ORGANISM-GRAPH-v0.yaml` (P2) |
| **90-status/** | Where are we | PRECIS-0-3 (phases 0–3 précis) |

The tooling lives separately at **`tools/organism-graph/`** (`load_graph.py`,
`queries.py`, `validate_graph.py`, `run_golden.py`, + Phase-4 `steward_report.py`).
`validate_graph.py` resolves the schema + sidecar from `40-deliverables/`.

---

## ⚠ As-built vs. stale — the traps that stalled earlier sessions

Several artifacts predate the frozen build and will mislead a literal reader. The
authoritative values are as-built; the stale ones survive only as history.

| Topic | STALE (in ARC / RESEARCH / PRD-H §8 / FIB §13) | AS-BUILT (authoritative) |
|---|---|---|
| **Proof source** | "2026-06-26 loyalty-accrual authority audit" (not in this worktree) | on-disk `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 |
| **Sidecar scope** | 2-node RS→Loyalty seed | full 17-organ / 47-node / 34-edge mirror; e3 is the *exemplar within* it |
| **ID namespace** | `organ:loyalty`, `rel:rating-slip.accrual->loyalty`, `meaning:current_balance` | `loyalty-service`, `e3`, `meaning-accrual-basis` (two meanings consolidated) — `MAPPING-001` §1 is sole authority |
| **`get_downstream_consumers` arg** | a meaning | an **organ** (`rating-slip-service`) |
| **Toolchain** | Pydantic `schema.py` + pytest | JSON Schema (`organism.schema.json`) + `run_golden.py` |
| **Phase numbers** | ARC "Phase 2" = the ruling | ledger **Phase 4** = the ruling |

**What did NOT drift:** the core invariant — *constitution is static authority; graph
engine is dynamic access; Steward is consumer/reasoner; no agent owns organism
identity.* It is byte-consistent across every layer. The P4 brief (§1) records this.

---

## Reading order for a new implementer

```text
1. This README                                        (orient)
2. 00-authority/ORG-GRAPH-PHASE-LEDGER-001            (what's done, what's next, the gates)
3. 90-status/PRECIS-0-3                               (what Phases 0–3 delivered)
4. 20-plans-briefs/ORG-GRAPH-P4-STEWARD-RULING-BRIEF-001  (the active Phase-4 spec, as-built namespace)
5. 40-deliverables/*                                 (the source of truth you build/query against)
   ── consult 00-authority/FIB + directive for scope/shape questions
   ── treat 30-reference/* as rationale ONLY, never as a plan
```
