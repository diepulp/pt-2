# E3-R6 Determination and ADR-067-B §2.8 Comparative Re-examination

**Discharges:** PRD-096 **AC-19** · **ADR-067-B §2.7 / §2.8** · FIB **§L Q5** · PRD-096 open item **U-1**
**Determination made:** 2026-09-03, EXEC design time (EXEC-097 Stage 1, `DEC-097-3`)
**Re-examination ruled:** 2026-09-03 by the human scope authority
**Disposition:** **SELECTION SURVIVES**, on a narrowed rationale — *human ruling recorded subject
to WS11 pin verification; formally closed on that evidence, see §3a*

## 1. Why this document exists before any code

FIB §L Q5 is flagged **GATING — highest priority** and states the stakes plainly: E3-R6 is *"the
E3-R6 criterion that selected LangGraph over ADK. If semantic invalidation alone suffices, the
runtime rationale weakens materially and the technology direction must be revisited."*

ADR-067-B §2.7 answered the governance half — *"Semantic invalidation alone is sufficient as the
governance operation"* — and deferred the mechanism half to EXEC: whether the required
demonstration needs runtime fork, *"or is achievable by appending invalidation marks to a single
lineage, is an EXEC-level determination — and if it proves achievable without fork, §2.8 fires."*

**PRD-096 Appendix B placed this in WS10, twelfth.** AC-19 and §2.8 both require it *before* EXEC
implementation. EXEC-097 therefore moved it to Phase 2 as `GATE_R6`, blocking every implementation
workstream. Appendix B is explicitly informative; this is the formal realization.

## 2. The determination — E3-R6 is NOT load-bearing

Not a capability question about the runtime. A reading of PRD-096's own design:

- Appendix A item 3 maps post-build proof onto `invalidation_marks` by a **pure function**;
  §C.1 classes that field *"Additive; never destructive."*
- Every collection able to carry a superseded lawful path is **append-only**:
  `revalidation_log[]`, `human_gate_decisions[]`, `capability_findings[]` (union keyed by
  `(capability_id, finding_id)`, no cross-capability deduplication).
- Nothing is rolled back, overwritten, or discarded — **precisely oracle P10's falsifier list**.
- **AC-13**: the property is *"authoritative regardless of what any library actually does."*
- **Oracle P10**: *"The predicate holds regardless of which mechanism serves it."*

Non-destructive reopening is therefore achieved by **appending invalidation marks to a single
lineage**. Fork-from-arbitrary-checkpoint is never exercised.

> **DETERMINATION: E3-R6 is not load-bearing. ADR-067-B §2.8 FIRES.**

Recorded as `DEC-097-3`. WS11 separately **confirmed the fork mechanism is present** in the pinned
runtime (`get_state_history()` returned 4 checkpoints; `update_state` available). **Presence is not
load-bearingness** — the criterion is withdrawn because nothing in this design needs it, not
because the runtime lacks it.

## 3. The §2.8 re-examination

Frozen trigger text: *"If the exemplar demonstrates that **E3-R6 is not load-bearing**, the runtime
selection MUST be re-evaluated against the remaining **E3-R1..R8** criteria **before EXEC**. The
existing selection **may survive** that re-evaluation; it **may not silently persist without it.**"*

§2.8's own note governs the posture: the selection record names **two** co-dispositive criteria, and
*"removing one criterion mandates a comparative re-examination, not a presumption of collapse."*

### What the runtime actually contributes, criterion by criterion

| | Criterion | Owner | Verified |
|---|---|---|---|
| E3-R1 | typed case state | **PT-2** — `CaseState`, 22 authority assignments | runtime reducers CONFIRM |
| E3-R2 | deterministic routing | **PT-2** — eligibility predicates, no model reachable | CONFIRMS |
| **E3-R3** | **fan-out / join** | **runtime** | CONFIRMS — contradictory branches both survived |
| **E3-R4** | **durable human interrupt** | **runtime** | CONFIRMS |
| **E3-R5** | **checkpoint / restart** | **runtime** | CONFIRMS — genuine cross-process resume |
| ~~E3-R6~~ | ~~partial reopening~~ | **WITHDRAWN** | present, not load-bearing |
| E3-R7 | authority preservation | **PT-2** — ADR-065 firewall, four write classes | n/a |
| E3-R8 | build boundary | **PT-2** — replaceable adapter, no build internals | n/a |

PT-2 owns **R1, R2, R7, R8 outright**. The runtime's real contribution is **R3, R4, R5**.

### Ruling — human scope authority, 2026-09-03

> **GATE_R6 — PASS: SELECTION SURVIVES.**
>
> *"LangGraph survives GATE_R6 not because of arbitrary-checkpoint forking, but because it remains
> the narrowest embedded OSS mechanism satisfying R3 fan-out/join, R4 durable human interruption
> and R5 checkpoint/restart while allowing PT-2 to retain ownership of R1, R2, R7 and R8
> semantics."*

The rationale is **narrowed and restated**, no longer resting on E3-R6. §2.8 is satisfied on its own
terms: the selection did not *silently persist* — it was re-examined against the remaining criteria
and survived on stated grounds.

**Standing consequence.** Any future claim that this arc chose its runtime for fork/replay
mechanics is **superseded by this record**. The selection now rests on R3/R4/R5 and on narrowness.
If a later case needs fork semantics, that is new reasoning requiring its own gate — not a revival
of this rationale.

### 3a. Formal closure — the ruling was conditional, and the condition is discharged

The human ruling was made **before WS11 ran**, while the pins were still candidates. ADR-067-B §2.4
makes runtime claims **warrant only after pin verification**, so recording an unconditional PASS at
that moment would have rested the gate on evidence that did not yet exist. The lifecycle is
therefore stated in three parts rather than collapsed into one:

```
R6 human architectural ruling  →  SELECTION SURVIVES, provisionally
WS11                           →  verify the actual pin / API warrant
formal GATE_R6 closure         →  reaffirm against the verified pin,
                                   OR reopen if WS11 refutes a required capability
```

**WS11 has now run** (`verify_lane2_runtime_pin.py`, exit 0, 7/7). The three criteria the narrowed
rationale actually rests on all returned **CONFIRMS**:

| | Criterion | Verified against `langgraph==1.2.11` |
|---|---|---|
| **R3** | fan-out / join | two `Send` branches emitting **contradictory** findings; **both survived the join** |
| **R4** | durable human interrupt | `interrupt()` suspended; `Command(resume=…)` delivered the value |
| **R5** | checkpoint / restart | **two separate interpreter processes** sharing only the sqlite file |

Plus interpreter compatibility on Python 3.14.6 and the offline posture (no LangChain-operated
service required).

**No required capability was refuted, so no reopening trigger fired.** Closure is a **short
evidentiary ratification**, not a reopened architecture debate — exactly the outcome the conditional
structure was designed to make cheap when verification confirms.

> **GATE_R6 — CLOSED on verified evidence, 2026-09-03.** Recorded as closed-on-evidence. The scope
> authority may countersign; nothing here asserts a second human act that did not occur.

**Bound to oracle P11a-ii.** Smallness is **non-discretionary** and falsifies on *"routing constructs
with no `e3` path exercising them."* The narrowed rationale is the standard the proof run will hold
the implementation to: every runtime construct reaching the coordination surface must match an `e3`
execution that used it (`DEC-097-8`).

## 4. Closure of U-1

PRD-096 v1.0 left **U-1** open: record the AC-19 interpretation of ADR-067-B §2.8 **upstream**, so
the PRD is not the only place explaining a reading of frozen authority.

**The circularity, stated.** §2.8 requires re-evaluation *"before EXEC"* while §2.7 makes the
triggering determination *"an EXEC-level determination."* As frozen, that is circular.

**The recorded reading (not a narrowing of frozen text):** the determination is made **at EXEC
design time**, and a negative result **halts EXEC implementation** until the comparative
re-examination completes. Both happened here, in that order, before WS1.

This document and the `adr-067-amendments.md` entry are that upstream record. **U-1 is CLOSED.**
