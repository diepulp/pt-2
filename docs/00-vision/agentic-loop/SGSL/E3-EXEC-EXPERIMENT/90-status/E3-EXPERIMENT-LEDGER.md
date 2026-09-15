# `e3` Dual-Swim-Lane Experiment — Ledger

**What this is:** the single static map of where the experiment stands. Updated by hand at every gate and committed on `feat/org-graph`. It records; it does not coordinate. The only dynamic store the experiment uses is the Lane 2 case (sqlite, this worktree only). No lane writes here; lane state enters this ledger only from a lane's committed result document at the comparison gate.
**Precedent:** `agentic-harness/00-authority/ORG-GRAPH-PHASE-LEDGER-001.md`; the build-pipeline checkpoint `resume_brief` shape.
**Authority:** `../00-authority/FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` §23 (sequence), `../20-plans-briefs/E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md` §4 (Phase 0 steps).

---

## Resume brief (read this first in a fresh coordinator session)

| | |
|---|---|
| **One line** | FIB ratified; real Lane 2 case suspended at the human gate; baseline and reconnaissance accepted; **waiting on the human's ADR-068 decision (H-2)**. No worktrees exist. Nothing is frozen. |
| **Coordinator worktree** | `trees/feat/org-graph` — the only place the Lane 2 store lives. Never run experiment steps from a lane worktree. |
| **Last checkpoint commit** | `b0c1cb48` (2026-09-14) — ratified FIB + Phase 0 drafts. H-1/H-1a signatures and this ledger are on top of it. |
| **Lane 2 case** | `case-e3-2026-09-15T01:36:27+00:00`, bound checkpoint `1f1b0a5d-eab6-61e0-8000-099ffc85d0cb`, `suspended_for_human_gate`. Read it with `tools/organism-graph/.venv/bin/python -m lane2.cli list-pending-gates`. |
| **Read in this order** | this ledger → `../README.md` → FIB §8, §9, §23, §25 → plan §3 (decisions) and §4 (Phase 0) → `../00-authority/E3-BASELINE-FREEZE.md` |
| **Traps** | Pre-commit prettier rewrites committed JSON — record hashes after commit. Shell CWD drifts between Bash calls — use absolute paths / `git -C`. The Lane 2 venv is worktree-local. Memory is shared across worktrees — coordinator orientation only. |
| **Do not** | create lane worktrees before `FREEZE_SHA`; draft the oracle before ADR-068 and the grant; tune the plan (ruled 2026-09-14); run GitNexus re-index from anywhere but the main checkout. |

---

## Phase 0 — Freeze (on `feat/org-graph`)

| Step | Gate | State | Signed / done by | Date | Commit | Artifact |
|---|---|---|---|---|---|---|
| Plan approved with amendments | — | **DONE** | human scope authority | 2026-09-14 | `b0c1cb48` | `../20-plans-briefs/E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md` §12 |
| 0.1 FIB + addenda ratified, moved to `00-authority/` | **H-0** | **PASSED** | human scope authority | 2026-09-14 | `b0c1cb48` | `../00-authority/FIB-H-…-AUTHORITATIVE.md` §25; both addenda |
| 0.2 Baseline freeze record | **H-1** | **PASSED** | human scope authority | 2026-09-15 | _(next checkpoint)_ | `../00-authority/E3-BASELINE-FREEZE.md`; `e3-sgsl-envelope-at-freeze.json`; `e3-lane2-pending-gate-at-freeze.json` |
| 0.3 Real Lane 2 case opened, suspended at gate | — | **DONE** | coordinator (shipped entry points only) | 2026-09-15 UTC | store, git-ignored | `case-e3-2026-09-15T01:36:27+00:00` |
| 0.3a Pre-ADR reconnaissance | **H-1a** | **PASSED** | human scope authority | 2026-09-15 | _(next checkpoint)_ | `../00-authority/E3-PRE-ADR-RECONNAISSANCE.md` |
| 0.4 ADR-068 (owner, subordination rule, relation to ADR-039 D3, scope sentence) | **H-2** | **WAITING — human decision** | | | | `docs/80-adrs/ADR-068-….md` |
| 0.5 Gate granted; `ExecutionIntent` emitted and copied | — | pending 0.4 | | | | `../00-authority/execution_intent.json` |
| 0.6 Remediation oracle | **H-4** | pending 0.5 | | | | `../00-authority/E3-REMEDIATION-ORACLE.md` |
| 0.7 Common execution contract | H-5 | pending 0.6 | | | | `../00-authority/E3-EXECUTION-CONTRACT.md` |
| 0.8 Lane log templates | — | pending | | | | `../lanes/_template/` |
| 0.9 Sealed dispositions | — | **WAITING — human** (may be written any time before 0.11) | | | | `../00-authority/SEALED-DISPOSITIONS.md` (hash committed, plaintext at Phase 3) |
| 0.10 Memory-index guard line | — | pending | | | | `~/.claude/projects/-home-diepulp-projects-pt-2/memory/MEMORY.md` |
| GitNexus re-index of `main` | — | **WAITING — operator** | | | | indexed commit → freeze record §6 B-13 |
| 0.11 Freeze commit → **FREEZE_SHA** | — | pending all above | | | | freeze record §1 |

## Standing decisions (plan §3)

| Id | Decision | State |
|---|---|---|
| D-1 | Ratify FIB + addenda | **DONE** (H-0) |
| D-2 | Adjudicate the canonical site once, upstream | **DONE** — implicit in the ratified §23 steps 2–4 |
| D-3 | ADR-068 content | **OPEN** — human |
| D-4 | Same model in both lanes | open; recommendation: same model, recorded in `LANE-START.md` |
| D-5 | Concurrent vs sequential lanes | open; recommendation: concurrent with a second Supabase stack |
| D-6 | Disclose B-5, score handling; hide B-6 | **DONE** |
| D-7 | Lane A intake = contract → `/build` (no PRD) | open; recommendation (i) |
| D-8 | Sub-arc folder | **DONE** |
| D-9 | Fresh evaluator session at Phase 3 | open; recommendation: fresh session |
| Loyalty ADR disposition | seam-level at H-2; broader review after the experiment | **RATIFIED interpretation 2026-09-15** (memory `e3-exec-experiment-plan`) |
| Amendment draft §B–§D (reference artifacts, skill roster) | enters the contract as rules; standing of pre-harness artifacts reviewed at Phase 4 | **OPEN** — human |

## Phase 1 — Bifurcation

| Item | State | Value |
|---|---|---|
| Method | decided 2026-09-15 | `/home/diepulp/projects/pt-2/.codex/scripts/create-worktree.sh <branch> --from <FREEZE_SHA> --port N`, then `npm ci`, venv, per-lane Supabase (plan §6.2). Not the internal EnterWorktree tool. |
| Lane A worktree | not created | `trees/exp/e3-lane-a`, branch `exp/e3-lane-a-exec`, port offset 7 |
| Lane B worktree | not created | `trees/exp/e3-lane-b`, branch `exp/e3-lane-b-thin`, port offset 8 |
| Lane baseline green | — | recorded in each lane's `LANE-START.md` |

## Phase 2 — Lane execution

| Lane | Session started | Result document | Status | Failure class (if any) |
|---|---|---|---|---|
| A (conventional EXEC) | — | — | not started | |
| B (thin contract) | — | — | not started | |

Rows are filled only from a lane's committed `lanes/<X>/EVIDENCE/<intent_ref>.result.json` at the comparison gate.

## Phase 3 — Comparison gate

| Item | State |
|---|---|
| Evaluator session | not started |
| Sealed dispositions revealed | no |
| `E3-COMPARATIVE-RECORD.md` | — |
| Harness field findings consolidated (HF-003…) | HF-001 (graph label vs evidence anchor) and HF-002 (gate density / assurance ceremony, human-authored, non-blocking) recorded pre-experiment |
| Gate signed | — |

## Phase 4 — Ruling and closure

| Item | State |
|---|---|
| Execution-model ruling (thin / detailed / hybrid) | — |
| Canonical candidate selected and merged | — |
| Graph delta ratified and applied (`0.1.0` → `0.2.0`) | — |
| Lane 2 result recorded → proof → `closed` / `reopened` | — |
| Loyalty ADR disposition / standardization review | — |
| Lane worktrees removed (after `git status` inventory) | — |

---

## Change log

| Date | Entry | By |
|---|---|---|
| 2026-09-14 | Plan approved with amendments; FIB amended per ratifier review; H-0 ratified; docs moved; HF-001 recorded; real Lane 2 case opened; baseline + reconnaissance drafted; checkpoint `b0c1cb48`. | coordinator, human |
| 2026-09-15 | H-1 and H-1a accepted; worktree method decided; Loyalty ADR disposition interpretation ratified; ledger created; HF-002 recorded by the human (non-blocking). | coordinator, human |
