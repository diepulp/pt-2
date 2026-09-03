# Lane 2 Runtime Pin Record — EXEC-097 WS11

**Discharges:** PRD-096 **AC-18** · **ADR-067-B §2.4** (exact version pinned as the evidentiary
baseline) · oracle post-freeze amendment **PF-1**
**Verified:** 2026-09-03, Python **3.14.6**, Fedora Linux
**Harness:** `tools/organism-graph/verify_lane2_runtime_pin.py` + `_ws11_child.py`
**Delta gate:** `tools/organism-graph/verify_requirements_delta.py` (mechanical; negative-tested)
**Result:** **exit 0**, 7/7 checks — *canonical script runner and exit code, never a pytest count*
(PRD-096 AC-21, oracle admissibility rule 1)

## 1. The frozen pins

| Package | Pin | Licence | Role |
|---|---|---|---|
| `langgraph` | **1.2.11** | MIT | embedded graph execution, reducers, `Send`, `interrupt()` |
| `langgraph-checkpoint-sqlite` | **3.1.1** | MIT | file-backed checkpointer (`SqliteSaver`) |

Transitively resolved and recorded for reproducibility: `langgraph-checkpoint 4.2.0`,
`langgraph-prebuilt 1.1.0`, `langgraph-sdk 0.4.4`, `langchain-core 1.6.1`, `langsmith 0.12.1`,
`pydantic 2.13.5`, `aiosqlite 0.22.1`.

`langsmith` arrives as a transitive dependency. **Its presence is not its use** — check 7 below
verifies no LangChain-operated service is a precondition for constructing, running, checkpointing,
interrupting or replaying a graph. Neither LangGraph Platform/Server nor LangSmith is authorized
(ADR-067-B §2.3, PRD-096 §5).

**Provenance of the candidates.** `langgraph==1.2.11` (published 2026-08-11) and
`langgraph-checkpoint-sqlite==3.1.1` (published 2026-07-30) were supplied by the human scope
authority at GATE_R6 as a candidate baseline, explicitly conditioned on WS11 verifying
compatibility and APIs first. Both confirmed as current latest on the package index 2026-09-03.
**AC-18 is discharged by this verification, never by the candidacy.**

## 1a. The canonical execution environment (WS11 obligation, audit P1)

The venv is **load-bearing**: every implementation gate after Phase 1 resolves
`./.venv/bin/python`, and `script-test` fails with *"run WS11 first"* when it is absent. WS11
therefore **owns its lifecycle explicitly** rather than leaving it an implicit side effect.

| | |
|---|---|
| Location | `tools/organism-graph/.venv` — **untracked** (git-ignored), lifecycle stated |
| Python | **3.14.6** |
| `langgraph` | 1.2.11 |
| `langgraph-checkpoint-sqlite` | 3.1.1 |
| Resolved transitive set | `langgraph-checkpoint 4.2.0`, `langgraph-prebuilt 1.1.0`, `langgraph-sdk 0.4.4`, `langchain-core 1.6.1`, `langsmith 0.12.1`, `pydantic 2.13.5`, `aiosqlite 0.22.1` |
| Git-ignored | `.venv/`, `lane2/.cases/`, `__pycache__/`, `*.sqlite`, `*.sqlite3` |

**Reproducibility — tested, not asserted.** A venv built from `requirements.txt` alone, in a
scratch directory, ran `verify_lane2_runtime_pin.py` to **exit 0, 7/7**. The environment is
reconstructible from tracked files; the untracked `.venv` is a convenience, not a hidden input.

```bash
python3 -m venv .venv && ./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python verify_lane2_runtime_pin.py    # exit 0
```

> **Do not reformat §1's pins table.** `verify_requirements_delta.py` parses those
> `| \`name\` | **version** |` rows as the authority anchor for the `requirements-delta` gate.
> Changing the row shape breaks that gate closed (it will report the anchor unreadable).

## 2. Claim-by-claim re-verification

Until this table existed the evidence packet's claims were **direction, not warrant**
(ADR-067-B §2.4). Each row is an executed probe, not a documentation reading.

| Criterion | Packet claim | Verdict | Evidence |
|---|---|---|---|
| **E3-R1** typed state + controlled reducers | supplied | **CONFIRMS** | `TypedDict` + `Annotated[list, reducer]` merged as declared |
| **E3-R2** deterministic conditional routing | supplied | **CONFIRMS** | `add_conditional_edges` dispatched on state, no model involved |
| **E3-R3** fan-out / join | supplied, **co-dispositive** | **CONFIRMS** | two `Send` branches emitting *contradictory* findings; **both survived the join**, neither synthesized nor dropped (the oracle **P3** shape) |
| **E3-R4** durable human interrupt | supplied | **CONFIRMS** | `interrupt()` suspended with `__interrupt__`; `Command(resume=…)` delivered the value |
| **E3-R5 / P12** restart & resume | supplied | **CONFIRMS** | **two separate interpreter processes** sharing only the sqlite file; process B resumed and could state its semantic basis with no transcript |
| **E3-R6** fork-from-checkpoint | **"single strongest differentiator"** | **CONFIRMS present** | `get_state_history()` returned 4 checkpoints; `update_state` available. **Presence does not reinstate the criterion** — DEC-097-3 determined it is not load-bearing and GATE_R6 already re-examined the selection without it |
| **offline** | no LangChain service required | **CONFIRMS** | full construct→run→checkpoint→interrupt→resume→replay cycle with tracing disabled and no credential present |
| **interpreter** | — | **CONFIRMS** | both pins import and operate on Python 3.14.6; mutually compatible |

## 2a. Why runtime verification was an obligation, not a formality

Independently checked during audit: `langgraph`'s published **classifiers list through Python
3.13, not 3.14**. That is not an incompatibility — the wheel is `py3-none-any` and the declared
requirement is `>=3.10` — but it means **3.14 support was undeclared by the package itself**.

This is precisely why AC-18 makes *actual import and runtime verification* the discharge rather
than a metadata reading. Had WS11 discharged AC-18 by quoting `Requires-Python: >=3.10`, it would
have recorded a true statement that did not answer the question. The environment runs **3.14.6**;
the checks above ran there.

## 3. The finding that changes the build — DEC-097-11 CONFIRMED

The audit raised as a **P1** that LangGraph restarts an interrupted node from its beginning on
resume, re-executing pre-`interrupt()` code. **Verified, not assumed:**

```
pre-interrupt side effects before resume = 1
pre-interrupt side effects after  resume = 2
        → the node RESTARTS; pre-interrupt code re-executes
```

**Consequence for WS6.** A gate-recording capability structured as *append record → `interrupt()`*
would, on resume, **append a second record for a single human act**. `human_gate_decisions[]` is
append-only with one immutable record per gate act, so nothing overwrites — the duplicate simply
*exists*, and it does so while every higher-level rule still reads as correct: the write-authority
classes hold, the leaves are human-only, the records are immutable. It also defeats SEC **C2** by a
second route, because two records bound to one `case_id` and checkpoint id destroy exactly the
"this human decided this, here" distinguishability C2 exists to preserve.

**Binding order (DEC-097-11), now warrant rather than caution:**

```
interrupt / wait  →  resume value  →  validate currency of bound basis (§C.3)
                                              →  ATOMIC append of exactly ONE HumanGateDecision
```

No append, and no other non-idempotent side effect, may precede `interrupt()`. WS6 carries a test
that grants one gate across a real interrupt/resume cycle and asserts **exactly one** record.

## 4. What this record does *not* claim

- It does **not** reinstate E3-R6. DEC-097-3 stands: reopening is non-destructive by appending
  invalidation marks to a single append-only lineage, and oracle **P10** holds "regardless of which
  mechanism serves it."
- It does **not** authorize LangGraph Platform/Server, LangSmith, remote-client construction, or a
  hosted control plane. A behavioral claim sourced from those surfaces is **inadmissible even when
  factually true of them** (ADR-067-B §2.3).
- It does **not** make the runtime an architectural authority. PT-2 retains ownership of
  `CaseState`, capability contracts, field-mutation authority, eligibility, human-authority
  semantics, convergence, evidence discipline, and semantic invalidation (FIB §M).

## 5. Re-running

```bash
cd tools/organism-graph && ./.venv/bin/python verify_lane2_runtime_pin.py   # exit 0
```

A re-runnable probe is deliberately stronger evidence than a prose reading: it re-verifies against
whatever is actually installed, so pin drift surfaces as a failure rather than as a stale document.

## 6. The approved requirements delta

`PRD-096-approved-requirements-delta.txt` is the machine-readable artifact the Phase 11
`requirements-delta` gate proves against:

```
langgraph==1.2.11
langgraph-checkpoint-sqlite==3.1.1
```

`verify_requirements_delta.py` proves both limbs and **exits non-zero** on nonconformance —
(1) no pre-existing line removed or altered, (2) `after - before == approved_delta` exactly.

**Negative-tested at build time**, because a gate never observed to fail is not evidence:

| Injected violation | Result |
|---|---|
| unapproved dependency added (`requests==2.34.2`) | **exit 1** |
| pre-existing line removed (`networkx>=3.0`) | **exit 1** |
| pre-existing line altered (`networkx>=3.0` → `>=2.0`) | **exit 1** |
| approved pin swapped (`langgraph==1.2.11` → `1.2.10`) | **exit 1** |
| restored | **exit 0**, `requirements.txt` byte-identical |

*Known message imprecision (cosmetic):* a pure removal adjacent to insertions is reported as
`ALTERED` rather than `REMOVED`, because `difflib` collapses the region into one `replace` opcode.
Both are forbidden and both exit 1; only the wording is imprecise.
