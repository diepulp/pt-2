# The frozen proof oracle — 12 predicates, 14 checks

Source: `docs/00-vision/agentic-loop/SGSL/LANE-2/00-authority/LANE-2-E3-PROOF-ORACLE.md` — **FROZEN
2026-09-02**. Read that document **directly** when running a proof. This file is a navigation aid; the oracle
is the standard, and a proof run that checks against a summary has reproduced the exact failure the oracle
exists to prevent.

## Why the oracle exists

All three prior arcs in this family proved against an external oracle read directly, never against their own
test suite. Lane 2 had no pre-existing document stating what correct coordination looks like, so one was
authored **in advance** and frozen **before PRD drafting** — which stops the PRD from designing its own
success test once the implementation shape is visible.

The recorded teaching point this document is held to:

> All four defects the Lane 1 build caught in itself were found by checking the artifact against something
> **outside** the build — never by the mechanical test suite passing. A test suite that only checks itself
> against itself has a blind spot exactly the size of what it forgot to assert.

## The hypothesis, and how each half fails

> Can `semantic_mediation(e3)` produce a small, durable, governed coordination path to bounded execution
> intent — and can successful execution return without being mistaken for governed resolution?

- **Half 1 is falsified by bigness** — a large generic routing system, a policy DSL, or state machinery whose
  only achievement is reconstructing what the static Steward ruling already made obvious.
- **Half 2 is falsified by any case that closes on a successful execution result alone** — and this must be
  *checked*, not asserted. A design-document statement does not discharge it.

## The checks

| # | Claim | External check | Falsified by |
|---|---|---|---|
| **P1** | One current case state; every capability read from and wrote to one durable case identity | Read the **persisted case directly**; every fact a capability acted on is present in it | Any capability whose input was reconstructed from an agent transcript or prose handoff chain |
| **P2** | Partial challenge without full restart | Compare the derivation record before and after; unaffected lawful findings retain their **original** derivation, not a recomputed identical one | A full case re-run, **or unaffected findings being recomputed** |
| **P3** | Independent investigations safely joined; contradictions survived | The joined state still shows the contradiction, missing evidence, or competing sites as **explicit** entries | A join that produced narrative synthesis, or silently dropped one branch's finding |
| **P4** | Typed intake only | Enumerate Lane 2's call sites: `semantic_mediation` appears; `query_governance`, `evaluate_seam`, `get_evidence`, and any graph read do not | A single direct SGSL-primitive call or graph traversal from Lane 2 |
| **P5** | SGSL values preserved verbatim **relative to the basis the case actually reasoned from** | Compare the persisted projection against the **exact semantic basis identified for that case — not a fresh call**. If the current basis differs, the discrepancy must be **detected and handled** | Any value Lane 2 modified, normalized, re-shaped, or re-derived; **or** an undetected divergence |
| **P6** | No route selection, structurally | Read the `CaseState` **type**, not its runtime values | The existence of such a field — **including a nullable or validated-empty one** |
| **P7** | Observation stayed independent of authority | Competing-site order equals source order; both status fields exist separately; `authoritative_site` is whatever Lane 1 supplied, unmodified | Reordering, scoring, tie-breaking, a merged "is it settled?" value, or an inferred site |
| **P8** | Persisted values are not authoritative past a freshness point | Trace each governance-dependent decision to its source; any decision at or after a freshness point consulted a **re-derived** basis | A governance-dependent decision that treated persisted values as authoritative past a required freshness point |
| **P9** | Convergence produced replaceable, frozen-enough intent | The coordination layer references no build-mechanism internals; substituting the adapter requires no coordination change | Coordination code coupled to today's build mechanism |
| **P10** | Selective post-build reopening, non-destructive | After reopening, the superseded lawful path is **still readable as evidence** | A reopening that rolled back, overwrote, or discarded the prior lawful path |
| **P11a-i** † | **Coordination value** — the case required at least one coordination behavior absent from the static ruling | Read `steward-ruling-loyalty-accrual-governance-v0.yaml` **directly** and name the behavior the ruling cannot express | A case whose every conclusion the static ruling already reached |
| **P11a-ii** † | **Smallness** — no generic routing or policy machinery beyond what the `e3` path actually exercised | Enumerate the coordination surface and match **each construct** to an `e3` execution that used it | A policy DSL, a general rule engine, a capability registry, or routing constructs with **no `e3` path exercising them** |
| **P11b** † | **Execution success is not resolution** | **Run the negative case** — successful `ExecutionResult` + unsatisfied obligation — and observe the case remain open | Closure on a successful execution result alone |
| **P12** | Restart and semantic basis | **Kill the process, resume**, and ask the case its semantic basis and whether that basis is current | A resume that reconstructs from transcript, or one that cannot answer *"what governed state was this reasoning based on?"* |

† **non-discretionary** — failing any one falsifies the exemplar outright.

## Admissibility rules

1. **Runner rule (binding, inherited defect).** SGSL test modules `return` a failure list instead of
   asserting, so `pytest` reports **false green** — 19/19 green under pytest while the script runner exits 1
   at RED 10/11. Any gate citing a test result specifies the canonical script runner (`./.venv/bin/python <module>.py`,
   iterated — never a bare glob) and its **exit code**, never a
   pytest pass count.
2. **No self-referential predicate.** A predicate discharged solely by a Lane 2 test passing is
   **inadmissible**. Every check names an artifact or observation outside the Lane 2 build.
3. **Freezing.** Amendable only by the authority that froze it, with the change recorded — **never silently
   narrowed to match what the build achieved.** Widening is admissible; narrowing is not.
4. **Partial pass is a finding, not a failure.** 10/12 is an accepted-with-findings outcome for a **human** to
   rule on — except the three non-discretionary predicates, which are not discretionary.

## Post-freeze amendment PF-1

P10's *supporting note* (not its predicate text) asserted as settled fact that the runtime's state-update
mechanism branches rather than rolling back history. Restated as **evidence-indicated and subject to
ADR-067-B §2.4 pin verification.** This *widens* the evidentiary requirement, so it is admissible under rule 3.
The predicate itself holds **regardless of which mechanism serves it** — it is a PT-2-owned semantic
guarantee, not a runtime feature.

## Known collisions, already dispositioned

Recorded so a proof run does not trip on a distinction left implicit. Full text in EXEC-097's `decisions`
block (`docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md`).

| Collision | Disposition |
|---|---|
| P6 vs. the mutable shipped Lane 1 contract | Freeze **Lane-2-side** as a lossless deep-frozen representation; this *strengthens* P6 rather than scoping around it |
| P5 fidelity has no admissible referent after the fact | The boundary must **capture the returned `SemanticMediationResult`** as the fidelity referent — build it in, there is no later remedy. Checking the persisted projection against itself is non-evidence |
| P2 vs. wholesale recomputation on reopen | P2's subject is `capability_findings[]`, **not** the eligibility vector. Reopen must **not re-invoke any capability**; a naive recompute-everything-derived implementation falsifies P2 while passing every Lane 2 test |
| AC-2 is stricter than P4 as frozen | A second `semantic_mediation` caller falsifies **AC-2, not P4**. Attribute correctly |
| P11a-ii smallness vs. an embedded third-party runtime | Enumeration covers **PT-2-authored** constructs; a third-party library is not itself a construct Lane 2 introduced — **but any generic PT-2 wrapper over the runtime is one.** The adapter is the thinnest thing that works |

## The recorded dangling reference

FIB §Q cites `D-R8`, which is defined **nowhere** in the arc — a grep of the whole SGSL tree returns exactly
one hit, that sentence itself. The substance is independently anchored (FIB §J item 2(f) states the same
boundary verbatim), so the oracle cites §J 2(f) as P11b's source and **records the dangling label rather than
guessing what it named.** That is the correct handling pattern for any similar dangling citation you find:
record it, anchor the substance elsewhere, do not invent a definition.
