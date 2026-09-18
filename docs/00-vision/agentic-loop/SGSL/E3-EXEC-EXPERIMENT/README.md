# SGSL — `e3` Dual-Swim-Lane Execution Experiment — Artifact Index

> Sub-arc of the SGSL direction, entered after Lane 2 closed (EXEC-097, 2026-09-05). Parent arc:
> [`../README.md`](../README.md); Lane 2: [`../LANE-2/README.md`](../LANE-2/README.md);
> sequence guide: [`../LANE-2/90-status/POST-LANE-2-SEQUENCE-GUIDE.md`](../LANE-2/90-status/POST-LANE-2-SEQUENCE-GUIDE.md).

**What this is:** the real `e3` loyalty split-brain remediation, run through two isolated execution
systems from one governed case — Lane A (conventional `/build` EXEC, derived inside its worktree) and
Lane B (thin execution contract, executor-owned plan) — to determine empirically how much execution
prescription remains load-bearing before Lane 3 is shaped. It is also the first real field use of the
Lane 1 + Lane 2 harness. Folder taxonomy inherited from `../` and `../LANE-2/`.

## Current state

- **FAIL-CLOSED 2026-09-17 as an execution direction, before bifurcation.** Superseded by the Loyalty Accrual
  Architecture Discovery FIB at `docs/00-vision/loyalty-canonization/`. Closure record:
  `docs/00-vision/loyalty-canonization/90-status/E3-CLOSURE-RECORD.md`. The bullets below describe the
  state at closure and are retained as history; nothing in this folder is deleted or moved.

- **FIB + two addenda RATIFIED 2026-09-14 (H-0)** after the pre-H-0 amendments (main FIB §25).
- **Phase 0 (freeze) IN PROGRESS** on `feat/org-graph`: the real Lane 2 case is open and suspended at
  the human gate (`case-e3-2026-09-15T01:36:27+00:00`); baseline freeze record and pre-ADR
  reconnaissance drafted, awaiting **H-1 / H-1a**. Next: **ADR-068** (human, H-2) → grant → intent →
  oracle (H-4) → contract → freeze commit (`FREEZE_SHA`).
- **No lane worktrees exist yet.** They are created from `FREEZE_SHA`, never before.

## Folders

| Folder | Role | Contents |
|---|---|---|
| **00-authority/** | What you MUST obey | ratified FIB + addenda; `E3-BASELINE-FREEZE.md`; `e3-sgsl-envelope-at-freeze.json`; `e3-lane2-pending-gate-at-freeze.json`; `E3-PRE-ADR-RECONNAISSANCE.md`; then `execution_intent.json`, `E3-REMEDIATION-ORACLE.md` (frozen), `E3-EXECUTION-CONTRACT.md`, `SEALED-DISPOSITIONS.md` |
| **20-plans-briefs/** | How it executes | `E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md` (approved with amendments); `amendments.md` (ratifier's pre-H-0 review); `FIB-D1-AMENDMENT-DRAFT.md` (§A applied; §B–§C pending ruling) |
| **lanes/** | Lane records | `_template/` (identical log skeletons), `A/`, `B/` — filled inside each lane worktree, merged back as evidence |
| **90-status/** | Where things are | **`E3-EXPERIMENT-LEDGER.md` (the map — read first)**; `HARNESS-FIELD-FINDINGS.md` (HF-001 …); later `E3-COMPARATIVE-RECORD.md`, `E3-EXECUTION-MODEL-RULING.md` |

## Reading order for a new session

```text
1. 90-status/E3-EXPERIMENT-LEDGER.md   (resume brief: where the experiment stands)
2. This README
3. 00-authority/FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md   (§8, §9, §23, §25 first)
4. 00-authority/FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST.md            (§2.4, §3)
5. 20-plans-briefs/E3-DUAL-SWIM-LANE-EXECUTION-PLAN.md                          (§1 facts, §3 decisions, §4 Phase 0)
6. 00-authority/E3-BASELINE-FREEZE.md                                           (the common problem definition)
   — a LANE session reads only what the contract cites; never this README's Phase-0 mechanics,
     never the other lane's folder, never `trees/feat/org-graph`.
```
