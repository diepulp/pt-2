# `e3` Dual-Swim-Lane Execution Experiment — Closure Record (FAIL-CLOSED)

**Recorded:** 2026-09-17
**Authority for this record:** `../00-authority/FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md` §14 Phase 0 ("Close the previous direction") and §13 (`e3` treatment).
**Predecessor being closed:** `docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/` — FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT (ratified H-0 2026-09-14) and its execution plan.
**Recorded by:** coordinator session (Claude), under the user's execution directive of 2026-09-17.

---

## 1. Ruling

The dual-swim-lane `e3` remediation experiment is **FAIL-CLOSED as an execution direction**, effective 2026-09-17, **before bifurcation**.

- Phase 0 (freeze) of that experiment never completed: no `FREEZE_SHA`, no lane worktrees, no oracle, no contract, no sealed dispositions.
- Gate **H-2** (the ADR-068 decision naming an authoritative theo site) was **never decided by the human**. It is not decided by this closure either.
- The prior remediation `ExecutionIntent` is **not emitted** and will not be emitted from that direction (successor FIB §14 Phase 0).

The reason for closure is the successor FIB's agenda correction (§2): the experiment had narrowed onto *"which existing theo computation site should win?"*, a site-selection question that presupposes the option space is the set of currently competing implementations. The successor FIB rules that framing too narrow and puts architecture derivation before site selection.

## 2. Constitutional-authority check (why no human gate is required for this closure)

Successor FIB §14 Phase 0: *"No human gate is required beyond recording the closure unless closure itself changes constitutional authority."* Checked:

| Authority surface | State before closure | State after closure | Changed? |
|---|---|---|---|
| Organism graph artifact | `0.1.0`, sidecar sha `d0af404f…` (freeze record §6) | untouched | no |
| `meaning-accrual-basis` / `loyalty-accrual-theo-basis` authority status | `contested` | `contested` | no |
| ADR-068 | `Proposed`, unratified | `Proposed`, unratified; annotated as evidence of the superseded framing | no (annotation only) |
| Lane 2 case `case-e3-2026-09-15T01:36:27+00:00` | `suspended_for_human_gate`, not granted | `suspended_for_human_gate`, not granted | no |
| ADR-039 D3, ADR-019 | ratified | ratified | no |

No constitutional authority is changed by this closure. The closure is therefore a recording act.

## 3. Position of the experiment at closure

| Gate / step | State at closure |
|---|---|
| H-0 FIB + addenda ratified | PASSED 2026-09-14 (`b0c1cb48`) |
| H-1 baseline freeze record | PASSED 2026-09-15 (`f5a4be73`) |
| 0.3 real Lane 2 case opened | DONE 2026-09-15 — remains suspended, ungranted |
| H-1a pre-ADR reconnaissance | PASSED 2026-09-15 (`f5a4be73`) |
| 0.4a decision-assistance pass (candidate analysis → ADR-068 draft) | DONE 2026-09-16, uncommitted at closure |
| H-2 ADR-068 decision | **NEVER DECIDED** — fail-closed here |
| 0.5 … 0.11 (grant, intent, oracle, contract, templates, sealed dispositions, memory guard, freeze) | never started |
| Phases 1–4 (bifurcation, lane execution, comparison, ruling) | never started |

## 4. Preserved (retained in place, unmodified except for status annotations)

Per successor FIB §14 Phase 0, all of the following are preserved as **evidence**:

- Planning artifacts: `E3-EXEC-EXPERIMENT/00-authority/*` (ratified FIB, both addenda, baseline freeze record, frozen SGSL envelope, frozen Lane 2 pending-gate record, pre-ADR reconnaissance), `20-plans-briefs/*` (execution plan, amendments, D-1 amendment draft, H-2 candidate analysis, H-2 Lead Architect invocation brief).
- Harness field findings **HF-001 … HF-005** and governance-control finding **GF-001** (`90-status/HARNESS-FIELD-FINDINGS.md`, `90-status/HF-002 — ….md`). These carry forward as inputs to this arc's harness-findings output (successor FIB §15.2).
- Experimental event **E-01** (`lib/theo.ts` disclosed) — retained in the e3 ledger.
- The candidate **ADR-068** draft (`docs/80-adrs/ADR-068-e3-accrual-theo-authoritative-site.md`) — retained as **non-ratified evidence of the superseded framing**. Per successor FIB §13 it MUST NOT constrain the target architecture merely because its candidate analysis exists.
- The e3 ledger (`90-status/E3-EXPERIMENT-LEDGER.md`) — closed with a final change-log row pointing here.

Nothing under `E3-EXEC-EXPERIMENT/` is deleted or moved.

## 5. What carries forward into this arc, and how

| Artifact | Evidence class (successor FIB §6) | Standing in this arc |
|---|---|---|
| Frozen SGSL envelope `e3-sgsl-envelope-at-freeze.json` | A — governed intent (as of 2026-09-14) | baseline; Phase 1 re-runs the live call and diffs |
| Pre-ADR reconnaissance | B — implementation reality (2 producer sites, bounded) | seed for Phase 1; must be re-verified and widened to consumers |
| H-2 candidate analysis, ADR-068 draft | B/C of the *superseded* framing | cited evidence only; never a starting premise (§3, §13) |
| HF-001 … HF-005, GF-001 | harness findings | inputs to §15.2 "Harness findings" |
| Split-brain diagnosis (L-01…L-15), accrual authority audit (L-16…L-21), decay genealogy RCA, canonization remediation strategy | B + prior judgment (pre-harness, June–July 2026) | cited/context; every claim re-verified against the worktree before it enters a Phase 1 artifact |

## 6. What does NOT carry forward

- The experiment's Phases 1–4 mechanics (lane worktrees, oracle, contract, sealed dispositions, comparison gate, execution-model ruling).
- Open decisions D-4, D-5, D-7, D-9 and amendment-draft §B–§D rulings — moot with the direction.
- Any assumption that the answer is `rpc_close_rating_slip`, `rpc_accrue_on_close`, `lib/theo.ts`, a new service, or a new event (successor FIB §3).

## 7. Successor FIB status at the time of this record

`FIB-LOYALTY-ACCRUAL-ARCHITECTURE-DISCOVERY-PROVISIONAL.md` is marked **PROVISIONAL / NOT RATIFIED** in its own header. This arc executes Phases 0–5 under the user's directive of 2026-09-17 ("learn the arc requirements, devise an approach, orchestrate and execute"), which the coordinator treats as authority to run the bounded-agency phases. Formal ratification of the FIB is folded into the Phase 6 terminal gate: a RATIFY verdict there ratifies both the target architecture and, retroactively, the FIB that produced it. If the human instead rejects the FIB itself, this closure record stands (it changes no authority) and the e3 experiment may be reopened at H-2 from its preserved state.
