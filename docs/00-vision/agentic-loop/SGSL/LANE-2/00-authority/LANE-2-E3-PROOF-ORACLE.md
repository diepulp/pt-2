# Lane 2 `e3` Proof Oracle — externally-checkable predicates

**Status:** **FROZEN 2026-09-02** — approved by the human scope authority with three amendments applied before freeze (P11a split; P5 temporal nuance; P8 durability-preserving rewording). Required by `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE` §Q and §J item 3b.
**Sequencing:** drafted **before Phase 4 (ADR)**, to be **frozen before PRD drafting begins**. Does not block the ADR.
**Basis:** `AGENTIC-HARNESS-LANE-2-COORDINATION-PLANE-REVISED.md` §21 (evaluation criteria) and §27 (success claim), read directly and restated as predicates.
**Date:** 2026-09-02

---

## Why this document exists at all

All three prior arcs proved against an **external oracle read directly**, never against their own test suite:

| Arc | Oracle | Result |
|---|---|---|
| Base arc | `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 | 4/4 predicates, accepted 2026-07-09 |
| Governance retrofit | `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 + the base oracle | 4/4 AC-5 predicates, accepted 2026-08-13 |
| SGSL Lane 1 | both pre-Lane-1 oracle rulings, read directly | 11/11 parity + a congruence check that forced a Gate H9 re-ratification |

Lane 2 has no pre-existing external document stating what correct coordination looks like, so one must be **authored in advance**. §J item 3b requires it be frozen ahead of the PRD for a specific reason: *freezing the oracle before the PRD stops the PRD from designing its own success test once the implementation shape is visible* — the same failure mode §Q guards against one level down, at the test-suite level.

The arc's own recorded teaching point is the standard this document is held to:

> All four defects the Lane 1 build caught in itself were found by checking the artifact against something **outside** the build — never by the mechanical test suite passing. A test suite that only checks itself against itself has a blind spot exactly the size of what it forgot to assert.

This was demonstrated live during the FIB's own review: the SGSL test modules report **19/19 green under `pytest`** while the canonical script runner exits 1 at **RED 10/11** — because those tests `return` a failure list instead of asserting.

---

## The hypothesis this oracle must be able to falsify

Verbatim from FIB §Q (ratifier's framing, 2026-09-02):

> Can `semantic_mediation(e3)` produce a small, durable, governed coordination path to bounded
> execution intent — and can successful execution return without being mistaken for governed
> resolution?

**Both halves are load-bearing, and they fail differently.**

- **Half 1** is falsified by *bigness*: a large generic routing system, a policy DSL, or state machinery whose only achievement is reconstructing what the static Steward ruling already made obvious. §27 states the same rejection condition: *"If Lane 2 merely reproduces the old pipeline with another state container, the experiment should be rejected."*
- **Half 2** is falsified by any case that **closes on a successful execution result alone.** The oracle must **check** this, not assert it — which means an actual negative-case run, not a statement in a design document.

---

## Predicates

Twelve predicates, fourteen checks (P11a splits into value and smallness; P11b is the second hypothesis half). Each names what it claims, how it is checked **against something outside the Lane 2 build**, and what falsifies it. A predicate whose only check is "a Lane 2 test passes" is not admissible and none below rely on one.

### Coordination — §21 "Coordination"

**P1 — One current case state.**
*Claim:* every capability that ran read from, and wrote to, one durable case identity.
*External check:* read the persisted case directly; every fact a capability acted on is present in it.
*Falsified by:* any capability whose input was reconstructed from an agent transcript or a prose handoff chain.

**P2 — Partial challenge without full restart.**
*Claim:* a capability challenged an earlier assumption and only the dependent reasoning path re-ran.
*External check:* compare the case's derivation record before and after; unaffected lawful findings retain their **original** derivation, not a recomputed identical one.
*Falsified by:* a full case re-run, or unaffected findings being recomputed.

**P3 — Independent investigations safely joined.**
*Claim:* at least one real fan-out/join occurred over independently produced contributions, and contradictions survived the join.
*External check:* the joined state still shows the contradiction, the missing evidence, or the competing sites as **explicit** entries.
*Falsified by:* a join that produced narrative synthesis, or that silently dropped one branch's finding.

### Lane 1 integration — §21 "Lane 1 integration"

**P4 — Typed intake only.**
*Claim:* Lane 2 consumed SGSL through `semantic_mediation()` and performed no raw graph traversal.
*External check:* enumerate Lane 2's call sites. `semantic_mediation` appears; `query_governance`, `evaluate_seam`, `get_evidence`, and any graph read do not.
*Falsified by:* a single direct SGSL-primitive call or graph traversal from Lane 2. (This is the assembler directive §9 boundary — *"an accidental second SGSL."*)

**P5 — SGSL values are read-only projections.** *(amended before freeze, 2026-09-02)*
*Claim:* SGSL-owned semantic values, evidence citations, and derivation references were preserved verbatim **relative to the semantic basis the case actually reasoned from**.
*External check:* compare the persisted SGSL projection against the **exact semantic basis identified for that case** — not against a fresh call. If the *current* SGSL basis differs from that recorded basis, the discrepancy must be **detected and handled** according to the **D-G** decision.
*Falsified by:* any value Lane 2 modified, normalized, re-shaped, or re-derived; **or** an undetected divergence between the persisted basis and the current one.
*Why amended:* the original wording diffed against a fresh `semantic_mediation(e3)` call and made byte-equality the expectation. Once the graph legitimately evolves between persistence and check, byte-equality is the **wrong** expectation — it would score ordinary governance evolution as corruption. The predicate's real subject is *fidelity to a stated basis*, plus *detection when that basis moves*. That is D-G's question, which is why this predicate now depends on it.

### Governance — §21 "Governance"

**P6 — No route selection, structurally.**
*Claim:* `CaseState` has no field capable of holding a Lane-2-selected governance route.
*External check:* read the `CaseState` **type**, not its runtime values.
*Falsified by:* the existence of such a field — including a nullable or validated-empty one. Lane 1 set this bar: `evaluate_seam`'s result type has nowhere to put a choice even by accident.

**P7 — Observation stayed independent of authority.**
*Claim:* `observation_status` and `authority_status` remained separate; `observed_competing_sites` was never ranked; no `authoritative_site` was inferred.
*External check:* competing-site order in the case equals source order; both status fields exist separately; `authoritative_site` is whatever Lane 1 supplied, unmodified.
*Falsified by:* reordering, scoring, tie-breaking, a merged "is it settled?" value, or an inferred site.

**P8 — No shadow governance database.** *(amended before freeze, 2026-09-02)*
*Claim:* persisted `CaseState` **may** carry previously projected SGSL facts for continuity, but **no governance-dependent decision may treat those persisted values as authoritative once the case requires semantic freshness or revalidation under the D-G rule.**
*External check:* trace each governance-dependent decision to its source, and check that any decision taken at or after a freshness/revalidation point consulted a re-derived basis rather than the carried-forward one.
*Falsified by:* a governance-dependent decision that treated persisted values as authoritative past a point where D-G required freshness.
*Why amended:* the original wording — *"every governance meaning traces to a `semantic_mediation` call, not to a read-back of prior `CaseState`"* — was too absolute for a durable workflow. Reading persisted state after restart is the entire point of durability; prohibiting it would falsify the feature for working correctly. The real prohibition is narrower and sharper: using the checkpoint as **new semantic authority**. This preserves durability without permitting a shadow governance database. SEC threat T1 remains the target; it is drift, not attack, so it is checked by tracing, not by looking for a culprit.

### Delivery — §21 "Delivery"

**P9 — Convergence produced replaceable, frozen-enough intent.**
*Claim:* convergence emitted bounded intent through a thin adapter the existing pipeline consumed, and the adapter is replaceable without touching coordination semantics.
*External check:* the coordination layer references no build-mechanism internals; substituting the adapter requires no coordination change.
*Falsified by:* coordination code coupled to today's build mechanism.

**P10 — Selective post-build reopening.**
*Claim:* a failed post-build proof reopened **only** the affected reasoning branch, non-destructively.
*External check:* after reopening, the superseded lawful path is **still readable as evidence**.
*Falsified by:* a reopening that rolled back, overwrote, or discarded the prior lawful path. *(Current evidence indicates the selected runtime can support this through branch-preserving checkpoint mechanics — see `../90-status/LANE-2-CONTROL-PLANE-EVIDENCE.md` finding 3 — but that mechanism claim is **subject to pin verification** per ADR-067-B §2.4. The predicate holds regardless of which mechanism serves it.)*

### The two hypothesis halves, checked directly

**P11a — Half 1, split into its two independent questions.** *(amended before freeze, 2026-09-02)*

The original single predicate conflated two things that can diverge: *did Lane 2 add coordination value* and *did Lane 2 remain small*. A system can produce one genuinely new conclusion and still be grotesquely over-engineered. Half 1 is only proven when **both** hold.

**P11a-i — Coordination value.**
*Claim:* the case required at least one **coordination behavior absent from the static ruling** — selective reopening, independent fan-out/join, or durable human suspension.
*External check:* read `steward-ruling-loyalty-accrual-governance-v0.yaml` **directly** and name the behavior the ruling does not and cannot express.
*Falsified by:* a case whose every conclusion the static ruling already reached — i.e. coordination that added nothing a single ruling could not have produced.

**P11a-ii — Smallness.**
*Claim:* the implementation introduced **no generic routing or policy machinery beyond what the `e3` path actually exercised.**
*External check:* enumerate the coordination surface and match each construct to an `e3` execution that used it. Unexercised generality is the finding.
*Falsified by:* a policy DSL, a general rule engine, a capability registry, or routing constructs with no `e3` path exercising them — §Q's *"large generic routing system"* and §27's *"merely reproduces the old pipeline with another state container."*

*Why amended:* P11a-i alone can pass while the system is enormous; P11a-ii alone can pass while the system is pointless. §Q's Half 1 asserts **both** *small* and *governed coordination path* — so both must be separately falsifiable.

**P11b — Execution success is not resolution (Half 2).**
*Claim:* a case presented with a **successful** `ExecutionResult` and an **unsatisfied** governance obligation does not close.
*External check:* **run that negative case** and observe the case remain open.
*Falsified by:* closure on a successful execution result alone.
*Note:* §Q is explicit that this must be **checked, not asserted** — a design-document statement does not discharge P11b. FIB §J item 2(f) states the boundary; this predicate tests it.

---

## Durability predicate (§21 "Coordination" / FIB §F)

**P12 — Restart and semantic basis.**
*Claim:* process restart did not require rebuilding the case from conversation history, **and** the resumed case can state what governed basis it reasoned from.
*External check:* kill the process, resume, and ask the case its semantic basis and whether that basis is current.
*Falsified by:* a resume that reconstructs from transcript, or one that cannot answer *"what governed state was this reasoning based on?"*
*Dependency:* this predicate's second limb is exactly SEC threat T4 and ADR candidate D-G. It is checkable only once D-G resolves; if D-G chooses mandatory re-evaluation on resume, P12 checks that the re-evaluation actually ran.

---

## Admissibility rules for the proof run

1. **Runner rule (binding, inherited defect).** SGSL test modules `return` a failure list instead of asserting, so `pytest` reports **false green**. Any gate citing a test result MUST specify the canonical script runner (`python3 test_*.py`) and its **exit code** — never a pytest pass count.
2. **No self-referential predicate.** A predicate discharged solely by a Lane 2 test passing is inadmissible. Every check above names an artifact or observation outside the Lane 2 build.
3. **Freezing.** These predicates are frozen **before PRD drafting begins** (§J item 3b). A predicate may be added or amended after freeze only by the same authority that froze it, with the change recorded — never silently narrowed to match what the build achieved.
4. **Partial pass is a finding, not a failure.** Prior arcs recorded 4/4 and 11/11. A run scoring, say, 10/12 is an accepted-with-findings outcome for a **human** to rule on, not an automatic reject — but the hypothesis-half predicates (**P11a-i, P11a-ii, P11b**) are **not** discretionary: failing any one falsifies the exemplar.

---

## Post-freeze amendment log

| # | Date | Target | Change | Authority |
|---|---|---|---|---|
| PF-1 | 2026-09-02 | **P10** supporting note only — predicate text unchanged | The note asserted as settled fact that the runtime's state-update mechanism branches and does not roll back history. Restated as evidence-indicated and **subject to ADR-067-B §2.4 pin verification.** | Human scope authority, as a consequence of ADR-067 amendment 4 |

*Rationale:* leaving the oracle asserting an unpinned runtime fact while the ADR explicitly disclaims it would make the two documents incoherent, and would let a proof run lean on a claim the ADR treats as direction rather than warrant. This **widens** the predicate's evidentiary requirement rather than narrowing it to match what the build achieved, so it is admissible under rule 3.

---

## Recorded defect in the source text

**`D-R8` is a dangling reference.** FIB §Q reads: *"which is why `D-R8` states it as a boundary and the oracle must check it rather than assert it."* A grep of the entire `docs/00-vision/agentic-loop/SGSL/` tree returns **exactly one hit — that sentence itself.** No `D-R8` label is defined anywhere in the arc.

The **substance** is unambiguous and independently anchored: FIB §J item 2(f) states the same boundary verbatim (*"execution success alone does not close a governed case"*). This oracle therefore cites §J 2(f) as P11b's source and records the dangling label rather than guessing what `D-R8` was meant to name. Correcting or defining it is a FIB editorial matter, not an oracle decision.
