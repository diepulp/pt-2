1. Important: Section 3.4 currently collapses pre-build convergence and post-build resolution

This is the largest issue.

Section 3.1 correctly says convergence produces bounded execution intent. But §3.4 then says:

“A successful execution result is an input to the convergence predicate…”

That cannot be the same convergence predicate, because convergence has already occurred before execution.

The architecture we established is:

CaseState
   ↓
PRE-EXECUTION CONVERGENCE
   ↓
ExecutionIntent
   ↓
execution
   ↓
ExecutionResult
   ↓
POST-BUILD PROOF / SGSL RE-EVALUATION
   ↓
close or reopen

So amend §3.4 to something like:

Execution success alone does not close a governed case. ExecutionResult is input to post-build proof and semantic re-evaluation, not to the pre-execution convergence predicate. Case closure requires the post-build governed resolution condition to be satisfied.

This distinction is load-bearing.

2. Section 1.3 conflicts with Section 4's recommended resume model

The SGSL-projected class currently says:

“the intake step, once”

But Section 4 recommends mandatory re-evaluation on resume.

If re-evaluation produces a new current semantic basis, Lane 2 needs a lawful way to refresh that projection.

I would change:

written by the intake step, once

to:

written only by the authorized semantic intake/revalidation step; read-only to every other Lane 2 actor.

Then a resume can lawfully do:

persisted semantic projection
        ↓
resume
        ↓
semantic_mediation(e3)
        ↓
compare / refresh according to identity rule

without violating the mutation taxonomy.

3. Section 1.1 is too specific about the Steward

It says the only non-deterministic routes are:

a human judgment gate or the Steward worker skill.

That risks freezing the old Steward packaging back into the architecture.

The Steward remains a valid judgment capability, but Lane 2's conceptual model allows bounded authorized specialist capabilities more generally.

I would use:

an authorized specialist judgment capability or a human judgment gate

and optionally note that the current Steward worker skill may satisfy such a specialist role.

That keeps the architecture from depending permanently on the historical skill packaging.

4. Section 2.6 overstates an unpinned LangGraph fact

§2.4 correctly says runtime claims are provisional until verified against the pinned version.

But §2.6 says:

“This is achievable with the runtime as selected: its state-update mechanism branches…”

That reads as already frozen fact.

Make it:

Current evidence indicates the selected runtime can satisfy this property through branch-preserving checkpoint mechanics; that mechanism remains subject to §2.4 pin verification.

The non-destructive property remains authoritative regardless of what the library actually does.

One softer recommendation: Section 4.3

I would reconsider:

“Two lawful mechanisms, and only two.”

The two known approaches are sensible:

re-evaluate on resume;
ratify immutable snapshot identity upstream.

But “only two” turns today's solution set into constitutional architecture.

Safer:

Two currently admissible mechanisms are identified for the exemplar.

Then §4.5 can still recommend mandatory re-evaluation as the smallest solution.

If some later design finds an equivalent identity mechanism that preserves Lane 1 authority without local minting, it shouldn't automatically require overturning this ADR merely because nobody imagined it today.
---

## Amendment log entry — 2026-09-03 (EXEC-097 GATE_R6, closes PRD-096 U-1)

**§2.7 / §2.8 — E3-R6 determination made and the re-evaluation trigger discharged.**

- **Determination (EXEC design time, `DEC-097-3`):** E3-R6 is **NOT load-bearing**. Reopening is a
  pure function appending `invalidation_marks` to a single append-only lineage; nothing is rolled
  back, overwritten or discarded. **§2.8 fired.**
- **Re-examination (human scope authority):** **SELECTION SURVIVES** on a narrowed rationale —
  LangGraph remains the narrowest embedded OSS mechanism satisfying **R3** fan-out/join, **R4**
  durable human interruption and **R5** checkpoint/restart while PT-2 retains ownership of **R1,
  R2, R7, R8** semantics. The selection did not silently persist.
- **Recorded reading of the §2.7/§2.8 sequencing circularity** (§2.8 says "before EXEC", §2.7 calls
  it "an EXEC-level determination"): the determination is made **at EXEC design time**, and a
  negative result **halts EXEC implementation** until the comparative re-examination completes.
  Both occurred in that order before WS1 began. Recorded here upstream so PRD-096 is not the only
  place explaining a reading of frozen authority — **U-1 CLOSED**.
- **Supersedes** any claim that this arc selected its runtime for fork/replay mechanics.
- Full record: `LANE-2-E3R6-DETERMINATION-AND-REEXAMINATION.md`.
