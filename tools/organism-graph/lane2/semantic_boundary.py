"""WS2 — the single semantic intake/revalidation boundary (PRD-096 §C.5).

Discharges (as SUPPORTING EVIDENCE) AC-2, AC-3 · oracle P4, P5 · SEC C6
(threat T6) · ADR-067-D §4.5.  Verb: **expose** (ADR-067-A §1.1).

THE INVARIANT IS CALL-SITE COUNT, NOT CALL COUNT. This module holds the ONE
place in all of Lane 2 that reaches Lane 1: `_mediate()` below contains the
sole `semantic_mediation(...)` call. Initial intake (E2), resume revalidation
(E7) and post-build re-evaluation (E9) all route through `mediate()`, which is
the same function every time — ADR-067-D §4.5 REQUIRES a fresh call on every
resume, so "called once" would be self-contradicting. A second caller
anywhere in `lane2/` falsifies **AC-2** (the PRD's stricter bar), not oracle
P4 as frozen (DEC-097-7) — attribute a finding to the document that governs.

`query_governance`, `evaluate_seam`, `get_evidence`, `load_graph`,
`steward_report`, `queries` and any graph read appear NOWHERE in Lane 2. When
this module needs a fact the envelope does not carry, that is threat T6 in
progress; the answer is a finding routed to the Lane 1 re-ratification
authority, never a second call (ADR-067-D §4.4).

WHAT ONE ACT DOES, IN ORDER
  1. call Lane 1 — the single site — with the case's own `seam_id`, so the
     assembler fails closed (`invalid_request`) on any mismatch
  2. refuse a failed envelope (`invalid_request` / `internal_failure`): no
     projection is written, nothing is logged, the case does not progress —
     a basis it cannot reason from is not a basis
  3. CAPTURE THE RETURNED VALUE as the AC-3(i) fidelity referent (DEC-097-2 —
     there is NO LATER REMEDY; see `fidelity_referents()`)
  4. compare against the persisted projection (revalidation only) — this is
     AC-3(ii) / oracle P5's *divergence* check, and it is a comparison of the
     fresh envelope against the persisted one, NOT of the persisted one
     against `sgsl_basis` (§C.6: two version strings are not an envelope)
  5. write, through WS3's write path only:
       project()  sgsl_projection   — replaced WHOLESALE, never mutated
       derive()   sgsl_basis        — pure extraction from the new projection
       derive()   invalidation_marks — on divergence only; ADDITIVE
       append()   revalidation_log  — one entry per act, append-only

FIDELITY VS. DIVERGENCE (PRD-096 §C.6, oracle P5 as amended). Fidelity asks
"did Lane 2 alter what it was given" and compares the RETURNED VALUE against
the PERSISTED VALUE — never a fresh call, because the graph may legitimately
have evolved. Divergence asks "has the basis moved" and is exactly the fresh
call. The referent registry serves the first; `mediate()` on a case that
already has a projection performs the second.

ON DIVERGENCE the boundary emits invalidation marks (reason
`basis_divergence`) over the governance-dependent downstream state that was
present — eligibility, obligations, convergence, execution_intent, and every
gate decision, which STOPS AUTHORIZING but REMAINS READABLE (ADR-067-B §2.6;
§C.3). Marks are additive; nothing is deleted; `capability_findings[]` are
NOT marked here — whether a finding is affected is selective reopening
(WS10), and marking them wholesale would recompute the unaffected (oracle P2).
This is the EXISTING semantic-invalidation path (ADR-067-B §2.5); no
parallel staleness mechanism is created.

NO NEW DEPENDENCY (O-1). stdlib + the pinned Lane 1 package only.

Companions invoked (F-5): designing-python-apis — one function, one seam,
nothing exposed upward; testing-python-libraries — injectable clock and a
patched call site for the divergence and fail-closed cases, runner rejected
per O-2.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from sgsl.assembler import semantic_mediation
from sgsl.contract import SemanticMediationResult

from lane2.contract import (
    CaseState,
    ImmutableProjection,
    InvalidationMark,
    RevalidationLogEntry,
    SgslBasis,
)
from lane2.write_authority import SEMANTIC_BOUNDARY, append, derive, project

__all__ = [
    "E3_SUBJECT",
    "SemanticBoundaryError",
    "FidelityReferent",
    "mediate",
    "derive_sgsl_basis",
    "fidelity_referents",
    "reset_fidelity_referents",
]

#: The curated v0 request that resolves to the `e3` seam. Lane 1 owns the
#: mapping (`steward_report.CURATED_REQUESTS`); Lane 2 does NOT import it —
#: that would be a graph read. The assembler validates the pair and fails
#: closed on mismatch, which is the check that matters.
E3_SUBJECT = "stabilize loyalty accrual"

_FAILED_STATUSES = frozenset({"invalid_request", "internal_failure"})


class SemanticBoundaryError(RuntimeError):
    """Lane 1 returned a failed envelope. Nothing was written."""


@dataclass(frozen=True)
class FidelityReferent:
    """The `SemanticMediationResult` RETURNED at the boundary for one act —
    the AC-3(i) referent (DEC-097-2). `returned` is the actual instance Lane 1
    handed back, not a copy: comparing the persisted projection against it
    proves Lane 2's persistence path altered nothing, and is NOT the
    persisted value compared against itself (which PRD-096's third audit
    rejected as non-evidence)."""

    case_id: str
    act_index: int
    returned: SemanticMediationResult


#: PROOF-RUN AFFORDANCE, in-process. The coordinator never reads this and
#: `CaseState` never carries it (DEC-097-1: the coordinator never holds the
#: live Lane 1 object). Cross-process fidelity is proven by performing the act
#: in the proof process and reading the persisted case (WS12).
_REFERENTS: list[FidelityReferent] = []


def fidelity_referents(case_id: str) -> tuple[FidelityReferent, ...]:
    return tuple(r for r in _REFERENTS if r.case_id == case_id)


def reset_fidelity_referents() -> None:
    """Test isolation only."""
    _REFERENTS.clear()


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _mediate(seam_id: str) -> SemanticMediationResult:
    """THE ONE CALL SITE (AC-2 / oracle P4 / SEC C6)."""
    return semantic_mediation(E3_SUBJECT, seam_id=seam_id)


def derive_sgsl_basis(case: CaseState) -> SgslBasis:
    """DERIVED — a pure extraction from the immutable projection (§C.1, §C.6):
    two NULLABLE version strings, nothing else. Not identity (no digest exists
    anywhere in the envelope — threat T4)."""
    if case.sgsl_projection is None:
        raise SemanticBoundaryError("sgsl_basis cannot be derived before intake.")
    prov = case.sgsl_projection.derivation_provenance
    return SgslBasis(
        graph_version=prov.graph_version,
        ruling_schema_version=prov.ruling_schema_version,
    )


def _divergence_marks(
    case: CaseState, *, superseded: SgslBasis | None, current: SgslBasis
) -> tuple[InvalidationMark, ...]:
    """Pure function over (case, basis_comparison). Extends — never replaces —
    the prior marks (ADR-067-B §2.6)."""
    detail = f"basis moved {superseded} -> {current}"
    new: list[InvalidationMark] = []
    for f in ("eligibility", "obligations", "convergence", "execution_intent"):
        if getattr(case, f) not in (None, ()):
            new.append(InvalidationMark(target=f, reason="basis_divergence", detail=detail))
    for i, d in enumerate(case.human_gate_decisions):
        new.append(
            InvalidationMark(
                target=f"human_gate_decisions[{i}]",
                reason="basis_divergence",
                detail=(
                    f"{detail}; bound to checkpoint {d.bound_checkpoint_id!r} — "
                    f"stops authorizing, remains readable as evidence (§C.3)"
                ),
            )
        )
    return case.invalidation_marks + tuple(new)


def mediate(case: CaseState, *, recorded_at: str | None = None) -> RevalidationLogEntry:
    """Perform ONE intake or revalidation act on `case` and return the log
    entry it appended. Intake when `case.sgsl_projection is None`;
    revalidation otherwise — the same site either way.

    `recorded_at` is Lane-2-local and CAPABILITY-PRODUCED by this boundary
    (the envelope carries NO timestamp field). It is injectable for tests;
    the default reads the clock here, in the named producer.
    """
    returned = _mediate(case.seam_id)
    if returned.status in _FAILED_STATUSES:
        raise SemanticBoundaryError(
            f"semantic_mediation returned {returned.status!r} for seam {case.seam_id!r}; "
            f"no projection written, case not progressed."
        )

    # DEC-097-2 — capture BEFORE anything Lane 2 does to the value.
    _REFERENTS.append(
        FidelityReferent(case_id=case.case_id, act_index=len(case.revalidation_log), returned=returned)
    )

    prior_basis = case.sgsl_basis
    fresh = ImmutableProjection(returned)
    divergent = case.sgsl_projection is not None and fresh != case.sgsl_projection

    project(case, SEMANTIC_BOUNDARY, fresh)
    basis = derive(case, "sgsl_basis", derive_sgsl_basis)

    emitted: tuple[str, ...] = ()
    if divergent:
        before = len(case.invalidation_marks)
        marks = derive(
            case,
            "invalidation_marks",
            lambda c: _divergence_marks(c, superseded=prior_basis, current=basis),
        )
        emitted = tuple(m.target for m in marks[before:])

    entry = RevalidationLogEntry(
        basis=basis,
        recorded_at=recorded_at if recorded_at is not None else _now(),
        divergence_detected=divergent,
        invalidations_emitted=emitted,
    )
    append(case, SEMANTIC_BOUNDARY, "revalidation_log", entry)
    return entry
