1. Blocker — Lane A is still described as receiving a detailed EXEC

The main FIB currently says:

“Lane A represents the current execution model. It receives a conventional detailed EXEC specification…”

That is no longer the experiment you approved.

The approved plan deliberately has both lanes receive the same common execution contract. Only after bifurcation does Lane A invoke /build and generate its EXEC inside its isolated worktree. This prevents Lane B's contract from being authored as a subset of a previously visible EXEC. The plan explicitly makes the common contract Lane B's entire packet and Lane A's intake.

I would patch §8 approximately to:

Lane A receives the same frozen common execution contract as Lane B. Inside Lane A's isolated worktree, the conventional /build execution path derives a detailed EXEC specification from that contract. The generated EXEC may contain the workstreams, dependencies, sequencing, gates, mechanism choices, validator choreography, and handoff structure normally produced by the current execution model.

That distinction is load-bearing experimental authority, not wording polish.

2. Blocker — the required isolation amendments are still missing from FIB §7

Your approved plan's D-1 said the FIB must be amended before ratification to account for the two isolation channels discovered during planning:

shared local Supabase/database state;
shared Claude Code auto-memory.

But §7 still only requires separate worktrees/branches/artifacts and prohibits cross-lane consumption.

That is insufficient against the now-known environment. The plan has already established that both are real cross-contamination channels and provides controls for them.

I would add explicit FIB-level requirements along these lines:

Each lane MUST execute against an isolated mutable database/runtime environment, or the lanes MUST execute sequentially with a verified reset between runs and the ordering recorded as a confound.

and:

Shared assistant/session memory MUST NOT be used as an execution coordination surface. Lane-specific observations, plans, failures, and findings MUST remain in the lane's worktree-local experimental artifacts until the comparison gate.

The exact port offsets, MEMORY.md guard, project IDs, etc. belong in the plan. The isolation invariant itself belongs in the FIB.

Without this amendment I would not sign D-1/H-0, because the known experimental-validity defect would remain outside the scope authority.

3. Blocker — §23's authoritative sequence is now stale

The FIB's provisional sequence currently jumps from:

Freeze baseline
→ Open Lane 2 case
→ Freeze oracle
→ Create worktrees

and only then begins the lanes.

But the approved planning artifact established a necessary middle section:

open real Lane 2 case
→ neutral pre-ADR reconnaissance
→ human authority adjudication / ADR-068
→ Lane 2 grant
→ ExecutionIntent
→ freeze oracle
→ freeze common contract
→ bifurcate

That ordering is now fundamental because neither execution lane may choose governance truth. The neutral reconnaissance exists specifically so ADR-068 is informed by implementation reality without giving either lane its execution plan.

The FIB does not need the plan's detailed Phase-0 mechanics, but its sequence should no longer contradict them. I would rewrite the first few entries of §23 to something like:

0. Freeze common governed baseline
1. Open/confirm real Lane 2 e3 case and suspend at human gate
2. Perform bounded neutral reconnaissance sufficient for authority adjudication
3. Human adjudicates canonical theo authority through the authorized ADR route
4. Grant Lane 2 route and emit common bounded ExecutionIntent
5. Freeze shared acceptance criteria, oracle, and common execution contract
6. Create isolated worktrees

7A. Lane A
    → derive conventional detailed EXEC from common contract
    → execute / fail / recover
    → preserve evidence

7B. Lane B
    → consume common thin execution contract directly
    → autonomous recon + planning
    → execute / fail / recover
    → preserve evidence

This also eliminates the ambiguity identified in blocker #1.

4. Recommended ratification patch — distinguish known baseline findings from emergent gates

The addendum's Emergent Architecture Gate is well formed: it fires when reconnaissance or implementation discovers a materially load-bearing unresolved architectural dependency.

But HF-001/B-5 now exists before execution. Both lanes will be told about the semantic label → evidence anchor → implementation-name relationship, and discovery itself will not be scored.

I would add one short sentence to §2.1 or §2.4:

A disclosed baseline anomaly or pre-experiment harness finding does not trigger an Emergent Architecture Gate merely by being encountered. A gate is required only if execution establishes that the known condition creates a materially unresolved dependency beyond its frozen disposition or granted execution authority.

That prevents both executors from mechanically stopping at B-5 even though Phase 0 has already classified it.

It also preserves the addendum's central rule: architecture becomes a gate when it becomes load-bearing, not merely when it exists.

I would additionally add HF-001 to the harness efficacy posture in one sentence:

Harness findings observed before bifurcation are preserved as pre-experiment field evidence and are not attributed comparatively to either swim lane.

Not strictly necessary, but it makes the causal boundary explicit in the ratified authority rather than only in the planning artifact.

Ratification disposition

Main FIB: AMEND THEN RATIFY.

Emergent Architecture / Harness Field-Test addendum: RATIFIABLE WITH ONE SMALL CONSISTENCY PATCH for known pre-experiment findings.

There is one administrative point before H-0: the approved execution plan says the FIB and both addenda are ratified together. The current upload contains the main FIB and the Emergent Architecture/Harness addendum, but not a current copy of the Execution-Spec Compression Experiment Before Lane 3 addendum. I have its earlier project version, but if it has changed since that version, its current revision should receive the same final ratification pass before Phase 0 is formally unblocked.