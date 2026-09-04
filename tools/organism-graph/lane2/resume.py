"""WS7 — the resume precondition: RE-RUN, COMPARE, INVALIDATE, and only THEN
progress (ADR-067-D §4.5; PRD-096 AC-8, AC-9, §C.5, §C.6; SEC C1 threat T1,
SEC C4 threat T4).

Discharges (as SUPPORTING EVIDENCE) AC-8, AC-9 · oracle P5, P8, P12.
Verb: **compose** (ADR-067-A §1.1) — this module composes three acts that
ALREADY EXIST into the ONE ORDER the ruling mandates: WS2's `mediate()` (the
fresh call through the single boundary, the comparison, and the additive
invalidation marks it emits on divergence) followed by WS4's
`write_eligibility()` (the deterministic recalculation). It reaches Lane 1
through no site of its own (DEC-097-7), writes no field directly (WS3), and
answers "what basis?" from persisted state only.

THE RULING, VERBATIM (ADR-067-D §4.5, human scope authority, 2026-09-02):
    "a resumed case MUST re-run semantic_mediation(...) before
     governance-dependent progression resumes. The resulting semantic basis
     must be compared against the persisted projection and any affected
     downstream state invalidated according to the case rules."
A resume that advances on a stale basis violates the rule EVEN IF IT LATER
RE-DERIVES THE SAME VALUES. So the order is not a preference:
    1. re-run     — `mediate(case)`: the fresh envelope, through WS2's ONE site
    2. compare    — inside `mediate`: fresh projection vs the persisted one
    3. invalidate — inside `mediate`, on divergence only: ADDITIVE
                    `basis_divergence` marks over the governance-dependent
                    state that was present (eligibility, obligations,
                    convergence, execution_intent, every gate decision) — the
                    EXISTING semantic-invalidation path (ADR-067-B §2.5),
                    non-destructive (§2.6)
    4. THEN       — `write_eligibility(case)`: deterministic eligibility is
                    recalculated over the re-established basis
`test_lane2_resume.py` asserts the order by AST (mediate precedes
write_eligibility; nothing derives eligibility before the call) and by
behaviour (at the moment eligibility is recalculated the divergence marks
already exist and the basis is already the fresh one).

WHERE THE PRECONDITION RUNS (FINDING 2, WS6). A rejected resume value is
REPLAYED by the pinned runtime, so every refusal must precede delivery of
`Command(resume=)`. `revalidate_on_resume()` is therefore called from the
marked slot in `human_gate.record_gate_decision()` — in the recorder, BEFORE
delivery, never inside the graph node. `human_gate.py` then PERSISTS the
re-established basis by re-presenting the gate at a new checkpoint (FINDING 3,
recorded there) and refuses the act if the basis moved: the human decided on a
basis that no longer exists, so nothing is delivered and the gate now shows
the moved basis for a fresh decision.

THE BINDING AFTER REVALIDATION (§C.4, oracle P8). The record a resume act
produces is bound to the checkpoint the resume act CREATED — the one whose
`revalidation_log` carries the fresh call — not to the checkpoint
`list-pending-gates` showed. P8's external check traces each decision to its
source and asks whether it consulted a re-derived basis rather than the
carried-forward one; binding to the revalidation checkpoint makes that trace
direct. Its projection EQUALS the shown one (or the act was refused), so what
the human decided on is what the bound checkpoint holds.

"WHAT BASIS, AND IS IT CURRENT?" (oracle P12, second limb). `semantic_basis()`
is a PURE read over the persisted case: the basis it claims, the act that
established it and when, how many revalidation acts there have been, whether
the last one found divergence, and for each gate decision whether a
`basis_divergence` mark has superseded it. It does NOT carry a boolean
"current": currency can only be asserted by a fresh act, and the only honest
answer from persisted state is "re-established at T; that act found (no)
divergence". The resume act is what makes the basis current at the moment a
decision is bound — which is the whole of AC-9: persisted values are not
authoritative past a freshness point, and this module is where the freshness
point is enforced, not where it is assumed.

WHAT IS STRUCTURAL AND WHAT IS NOT (skill rule 7)
  * The fresh call goes through WS2's site — structural, by import: this module
    imports `mediate`, never `sgsl`; `test_lane2_boundary.py` enumerates call
    sites over every `lane2/*.py` and finds exactly one.
  * Nothing here can write a field — structural (sealed `CaseState`, WS3).
  * "Revalidation precedes delivery" is NOT structural in Python; it is the
    call order in `record_gate_decision()`, asserted by AST and by the
    divergence case on the persisted store.
  * "Nothing advances on a stale basis" is enforced at TWO points that can
    each fail independently: here, before delivery (a moved basis is refused);
    and at `route_authorization()` (a decision bound to a superseded basis is
    not a constructor argument — §C.3).

SMALLEST MECHANISM (oracle P11a-ii). Two functions, no class, no new
exception type, no new `CaseState` field (a "current: bool" field was
considered and rejected — O-5: it would be a completeness field that a fresh
act alone can make true). Every construct is exercised by `e3`: the resume
precondition on every grant/deny, the report in `list-pending-gates`.

NOT DISCHARGED HERE (O-6). AC-8 / P12 are discharged at WS12 by killing the
process, resuming through the CLI, and reading the PERSISTED case: the
revalidation act must be present under the decision, and the decision bound
to the checkpoint that carries it. AC-7's stale case is run against the
persisted store there too. `test_lane2_resume.py` runs the SHAPE of both.

NOT BUILT (P11a-ii): a case whose gate becomes UNNECESSARY after revalidation
(Lane 1 no longer requires a human decision) has no `e3` path — the real `e3`
envelope requires one. `human_gate.py` refuses that transition by name and
persists nothing rather than presenting an ineligible gate; a non-gate
progression path is WS8's territory, not this module's.

NO NEW DEPENDENCY (O-1). stdlib + `lane2` only.

Companions invoked (F-5): verifying-external-behavior — two executed probes
on the pin (fresh-input invoke on a suspended thread; `update_state` in
three `as_node` variants), recorded as FINDING 3 in `human_gate.py`;
testing-python-libraries — fixture design and hand-rolled cases, runner
rejected per O-2.
"""
from __future__ import annotations

from dataclasses import asdict
from typing import Any

from lane2.contract import CaseState, RevalidationLogEntry
from lane2.eligibility import write_eligibility
from lane2.semantic_boundary import mediate

__all__ = ["revalidate_on_resume", "semantic_basis"]


def revalidate_on_resume(case: CaseState, *, recorded_at: str | None = None) -> RevalidationLogEntry:
    """The resume precondition, in the ruled order. Returns the revalidation
    entry the boundary appended; `entry.divergence_detected` tells the caller
    whether the basis moved. On a failed Lane 1 envelope the boundary raises
    `SemanticBoundaryError` BEFORE writing anything and this function writes
    nothing either — the case has not progressed.

    `recorded_at` is passed through to the boundary (Lane-2-local,
    capability-produced there; injectable for tests)."""
    # 1-3. re-run through the ONE site, compare, invalidate on divergence.
    entry = mediate(case, recorded_at=recorded_at)
    # 4. ONLY THEN: deterministic eligibility over the re-established basis.
    write_eligibility(case)
    return entry


def semantic_basis(case: CaseState) -> dict[str, Any]:
    """PURE. What the case can say about the governed basis it reasons from,
    from persisted state alone (oracle P12, second limb; AC-9). Plain data so
    the CLI can show it and a proof run can read it."""
    log = case.revalidation_log
    last = log[-1] if log else None
    superseded = {
        m.target for m in case.invalidation_marks if m.reason == "basis_divergence"
    }
    return {
        "case_id": case.case_id,
        "seam_id": case.seam_id,
        "basis": None if case.sgsl_basis is None else asdict(case.sgsl_basis),
        "established_by_act": None if last is None else len(log) - 1,
        "established_at": None if last is None else last.recorded_at,
        "revalidation_acts": len(log),
        "divergence_at_last_act": None if last is None else last.divergence_detected,
        "gate_decisions": [
            {
                "index": i,
                "decision": d.decision,
                "bound_checkpoint_id": d.bound_checkpoint_id,
                "superseded": f"human_gate_decisions[{i}]" in superseded,
            }
            for i, d in enumerate(case.human_gate_decisions)
        ],
    }
