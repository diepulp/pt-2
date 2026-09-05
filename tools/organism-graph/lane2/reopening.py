"""WS10 — selective, non-destructive reopening (PRD-096 E10, AC-13, §C.1
`invalidation_marks` "Additive; never destructive"; ADR-067-B §2.5, §2.6;
FIB §N Q11, Q12; oracle P2, P10; GATE_R6 §2 / DEC-097-3; DEC-097-6).

Discharges (as SUPPORTING EVIDENCE) AC-13 · oracle P2, P10 · FIB §N Q11, Q12.
Verb: **order** (ADR-067-A §1.1) — this module orders what may act next on a
case whose post-build proof failed: it reads the marks the proof and the
moved basis already placed, re-derives ONLY the dependent state they name,
and lets deterministic eligibility reactivate the affected path. It chooses
nothing, produces no finding, invokes no capability, calls Lane 1 through no
site, and removes nothing.

WHAT REOPENING IS, AND IS NOT (ADR-067-B §2.5; GATE_R6 §2). Reopening is
SEMANTIC INVALIDATION — "marking dependent case state stale so deterministic
eligibility reactivates only the affected reasoning path". The marking is
done: WS2's boundary marks on basis divergence (E7/E9), WS9's pure map marks
what the proof named (Q8). What remained for E10 is the REACTIVATION, and one
piece of dependent state the proof's map left unnamed (the result — below).
GATE_R6's determination governs the mechanics: non-destructive reopening is
achieved by APPENDING MARKS TO A SINGLE LINEAGE; no checkpoint is forked,
replayed, rolled back, rewritten or discarded. Fork-from-checkpoint is never
exercised here, and any claim that this arc chose its runtime for fork/replay
mechanics is superseded by that determination (AC-19).

WHAT ONE REOPEN DOES, IN ORDER (`reopen`)
  0. refuse   — unless `case_status` is `reopened` with a CURRENT proof (E9
                precedes E10; the status is READ, never re-derived here);
                unless the affected path includes a SUPERSEDED GRANT (the one
                path `e3` reactivates — see NOT BUILT). Every refusal precedes
                the first write.
  1. name     — `affected_path(case)`: the targets of every standing mark, in
                case order. A pure read; nothing is ranked (AC-15).
  2. mark     — `derive(case, "invalidation_marks", derive_supersession_marks)`:
                the PURE, ADDITIVE rule that addresses the one dependent
                record the proof's map could not: the `execution_result` that
                answered the superseded intent. Addressed BY THE INTENT IT
                ANSWERED (`execution_result[<intent_ref>]`), so a later result
                answering a later intent is a different address. Reason
                `post_build_proof` — it is the proof's consequence, walked one
                step further along WS8's chain (intent -> the result citing
                it). WS3 refuses anything but an extension of the prior tuple.
  3. re-derive — ONLY the derived fields the marks name, in dependency order
                and through `derive()` with the rules that already exist:
                `obligations` (WS8's rule, over the current basis and grants),
                then `convergence` (WS8's predicate — reads NOT converged and
                NAMES the unsatisfied obligation, ADR-067-C §3.1), then
                `eligibility` (WS4's rule) — the reactivation itself:
                `gate_recorder` eligible (the human must decide again, on the
                moved basis, with the marks in view); `build_adapter` blocked
                {converged}; `post_build_proof` blocked
                {execution_result_awaiting_proof}. Then `case_status`.
  4. persist  — `CaseStore.persist_progression` (FINDING 4: one `update_state`
                at END). Nothing else touches the runtime.
  Steps 3-4 write NO record: `capability_findings`, `contradiction_marks`,
  `human_gate_decisions`, `revalidation_log` are not reassigned — the same
  tuple objects stand before and after (`test_lane2_reopening.py` asserts
  identity, not equality) — and `execution_intent`, `execution_result`,
  `post_build_proof` are left standing, superseded, readable.

THE REACTIVATED PATH, WALKED (E10 -> E6 -> E7 -> E8 -> E9). Reopening makes
the path lawful; the coordinator's existing acts walk it, unchanged in shape:
`suspend_for_gate` re-presents the gate on the thread at END (FINDING 5,
human_gate.py — the same fresh-input invoke as E6, probed on the pin under
this precondition); `record_gate_decision` runs the resume precondition (the
fresh call through WS2's one site appends the revalidation entry that
supersedes the proof BY POSITION) and appends the new grant;
`emit_execution_intent` succeeds the superseded intent under the new grant;
`record_execution_result` succeeds the marked result; `prove` succeeds the
superseded proof. Each act's "already carries X" refusal now reads CURRENCY
(contract.py): a standing-but-superseded X does not refuse, a current one
does. `derive_case_status` reads the same currency, so the second cycle's
positions (`executing`, `awaiting_post_build_proof`, `closed`) are named on
the second cycle's records, never on the first's.

P2, STATED AS THE PROPERTY THIS MODULE MUST NOT VIOLATE (DEC-097-6). Oracle
P2 falsifies on "unaffected findings being recomputed". Reopening invokes NO
capability: no fan-out, no locator, no fresh call. The findings the proof
named stay on the case, marked, as records of what was claimed; the findings
it did not name keep their ORIGINAL derivation — the same `CapabilityFinding`
objects at the same indexes, appended by the same capabilities in the same
join. A "recompute everything derived" implementation would pass every
other Lane 2 test and falsify P2; `test_lane2_reopening.py` runs the
identity check and the zero-invocation check, and was mutation-tested
against exactly that implementation.

P10, STATED AS THE PROPERTY THIS MODULE MUST NOT VIOLATE (ADR-067-B §2.6,
AC-13). After reopening, the superseded lawful path is still readable as
evidence: the superseded grant at its index with its `basis_divergence` mark;
the marked findings and contradiction mark at their indexes; every
revalidation entry; the superseded intent at the checkpoint its `intent_ref`
denotes (and on the case until succeeded); the superseded result at the
checkpoint that persisted it (and on the case until succeeded); the failed
proof on the case until succeeded, and at its checkpoint after. Nothing is
rolled back, overwritten in the lineage, or discarded. WHOLE-FIELD
SUCCESSION IS NOT OVERWRITING THE PATH: GATE_R6 §2 names the collections
that CARRY a superseded lawful path — the append-only ones — and the single
checkpoint lineage keeps every prior position readable by id; the whole-field
slots (`execution_intent`, `execution_result`, `post_build_proof`) are the
case's CURRENT position, succeeded only on the reactivated path and denoted
from the succeeding records (`intent_ref`, the supersession mark's address,
`revalidation_act`). This is PT-2's own guarantee (AC-13) — it holds because
the write path is append-only and the store has no delete/rewrite, not
because of anything the runtime promises.

CARRIED ITEMS, DISPOSED HERE
  (a) "Should the human's adjudication be revisited when a CLAIM it saw is
      invalidated?" — the proof marks the contradiction, never the grant
      (WS9). DISPOSITION: currency of a grant is §C.3's — the SEMANTIC basis
      at the bound checkpoint. Lane 2 does NOT widen it to an evidentiary
      basis: that would reinterpret §C.3 (forbidden verb, ADR-067-A §1.1). On
      a MOVED basis the grant is superseded anyway and the human decides again
      with `invalidation_marks` now in the gate payload (WS6, extended here).
      On an UNCHANGED basis with an invalidated claim, no `e3` path reactivates
      (see NOT BUILT) — the case stays `reopened`, readable, for a human to
      rule on outside Lane 2. Surfaced, not decided.
  (b) "A contradiction mark produced AFTER a grant on an unchanged basis is
      not re-checked" — UNREACHABLE in `e3`: contradiction marks are derived
      by the join, capabilities are never re-invoked (DEC-097-6) and a keyed
      finding is never re-issued (§C.1), so no mark can arise after the join.
      Closed by construction for this exemplar; a re-invoking exemplar would
      reopen it.

NOT BUILT (oracle P11a-ii — build what `e3` exercises, name the rest).
  * A reopened case whose affected path holds NO superseded grant — the proof
    named a claim whose evidence vanished on an UNCHANGED basis, or the
    pipeline reported failure on an unchanged basis under a current grant.
    Reactivating those would mean re-acquiring evidence (a capability
    re-invocation, DEC-097-6; and a re-issue of a keyed finding, §C.1) or a
    retry/route re-decision under a still-current grant (Lane 2 does not
    order between live grants — WS8; a retry policy is Lane 3's, ADR-067-C
    §3.5). `reopen` REFUSES BY NAME, persists nothing, and the case stays
    `reopened` with its marks readable. That is a finding for a human, not a
    path this module invents.
  * Reopening of a `closed` case (a conformant proof, then a later fresh
    call) — no `e3` path leads there; `reopen` refuses on status.

WHAT IS STRUCTURAL AND WHAT IS NOT (skill rule 7)
  * Marks are ADDITIVE — structural (WS3 refuses a rule that does not return
    the prior tuple extended). Records are never removed — structural (sealed
    `CaseState`, no delete on the store).
  * "No capability re-invocation" is NOT structural in Python; it is this
    module's import surface (no `join`, no `semantic_boundary`, no `resume`,
    no `sgsl`, no runtime) asserted by AST, and the zero-invocation spy in
    the test.
  * "Only the affected derived state is re-derived" is the literal list of
    `derive()` targets in `reopen` — AST-asserted to be exactly
    {invalidation_marks, obligations, convergence, eligibility, case_status}.

SMALLEST MECHANISM (oracle P11a-ii). One entry point (`reopen`), one pure
reader (`affected_path`), one pure additive rule
(`derive_supersession_marks`), one exception type, one frozen return record
(`Reopening` — a report of the act, NOT a `CaseState` field: it would be an
O-5 completeness field). No CLI subcommand (reopening is a coordinator act,
like the proof). Every construct is exercised by `e3`: the real case is
reopened after the basis moved; the dropped-site case is reopened with two
claims marked and the rest retained by identity; the two non-walkable shapes
are refused by name.

RUNTIME (ADR-067-B §2.3). This module imports NO runtime. The one runtime
act it relies on — `persist_progression` (`update_state` at END, FINDING 4)
— and the one the reactivated path relies on — the fresh-input invoke on a
thread at END (FINDING 5) — are documented and probed in `human_gate.py`,
where the mechanism lives. Documentation for both fetched via context7 on
docs.langchain.com/oss/python/langgraph (graph-api, checkpointers,
use-time-travel, add-memory), 2026-09-04, BEFORE any sentence here was
written; the composition on a thread at END after repeated `update_state`
is probe-only (langgraph 1.2.11 / langgraph-checkpoint-sqlite 3.1.1 /
Python 3.14.6).

NO NEW DEPENDENCY (O-1). stdlib + `lane2` only.

Companions invoked (F-5): context7 on /websites/langchain_oss_python_langgraph
(2026-09-04: graph-api "Correctly resuming graph execution"; checkpointers
"Update state"; use-time-travel "Fork" + "From a specific node"; add-memory
"get_tuple(config)" + "get_state_history") — fetched BEFORE the runtime
sentences in this module and in human_gate.py FINDING 5 were written;
verifying-external-behavior — the FINDING 5 probe on the pin (fresh-input
invoke at END after four `update_state` writes; one append on resume; prior
checkpoints readable in order); testing-python-libraries — identity and
zero-invocation checks, the walk-to-closed case, hand-rolled negative shapes,
runner rejected per O-2; designing-python-apis — one entry point, refusals
before mutation, currency read from the contract rather than a new field.
"""
from __future__ import annotations

from dataclasses import dataclass

from lane2.contract import (
    CaseState,
    InvalidationMark,
    current_grants,
    execution_intent_current,
    execution_result_address,
    post_build_proof_current,
)
from lane2.convergence import derive_convergence, write_obligations
from lane2.eligibility import write_eligibility
from lane2.human_gate import CaseStore, derive_case_status
from lane2.write_authority import derive

__all__ = ["ReopeningError", "Reopening", "affected_path", "derive_supersession_marks", "reopen"]


class ReopeningError(RuntimeError):
    """Every refusal in this module. Nothing durable was written."""


@dataclass(frozen=True)
class Reopening:
    """What one reopen act did — a REPORT returned to the coordinator, never a
    `CaseState` field. `affected` is the path the marks name; `retained` the
    findings that keep their original derivation (indexes); `superseded_grants`
    the grant indexes whose basis moved; `reactivated` / `blocked` the
    eligibility the act left, blocked verdicts with the predicate they name."""

    case_id: str
    affected: tuple[str, ...]
    retained: tuple[int, ...]
    superseded_grants: tuple[int, ...]
    reactivated: tuple[str, ...]
    blocked: tuple[tuple[str, str], ...]
    checkpoint_id: str


# --------------------------------------------------------------------------
# 1. name — pure reads over the marks
# --------------------------------------------------------------------------


def affected_path(case: CaseState) -> tuple[str, ...]:
    """The targets of every standing invalidation mark, in case order, each
    once. A lookup over `invalidation_marks`; nothing is interpreted."""
    out: list[str] = []
    for m in case.invalidation_marks:
        if m.target not in out:
            out.append(m.target)
    return tuple(out)


def _superseded_grants(case: CaseState) -> tuple[int, ...]:
    current = set(current_grants(case))
    return tuple(i for i, d in enumerate(case.human_gate_decisions) if d.decision == "grant" and i not in current)


def _retained_findings(case: CaseState) -> tuple[int, ...]:
    marked = set(affected_path(case))
    return tuple(i for i in range(len(case.capability_findings)) if f"capability_findings[{i}]" not in marked)


# --------------------------------------------------------------------------
# 2. mark — the pure additive rule for the one unnamed dependent record
# --------------------------------------------------------------------------


def derive_supersession_marks(case: CaseState) -> tuple[InvalidationMark, ...]:
    """The rule handed to `derive()`. Extends `invalidation_marks` — never
    replaces — with ONE mark addressing the result that answered the
    superseded intent, by that intent's reference. Adds nothing when no
    result stands, when the standing intent is still current, or when the
    address is already marked (idempotent over an already-reopened case)."""
    result = case.execution_result
    if result is None or case.execution_intent is None or execution_intent_current(case):
        return case.invalidation_marks
    address = execution_result_address(result.intent_ref)
    if any(m.target == address for m in case.invalidation_marks):
        return case.invalidation_marks
    grants = ", ".join(f"human_gate_decisions[{i}]" for i in _superseded_grants(case)) or "none"
    return case.invalidation_marks + (
        InvalidationMark(
            target=address,
            reason="post_build_proof",
            detail=(
                f"answered {result.intent_ref}, whose authorization ({grants}) is superseded; "
                f"no longer the answer to a current intent — readable as evidence (ADR-067-B §2.6)"
            ),
        ),
    )


# --------------------------------------------------------------------------
# E10 — reopen
# --------------------------------------------------------------------------


def reopen(store: CaseStore, case: CaseState) -> Reopening:
    """Reactivate the affected reasoning path of a reopened case. Every
    refusal precedes the first write; returns the report."""
    if case.case_status != "reopened" or not post_build_proof_current(case):
        raise ReopeningError(
            f"case {case.case_id!r} is {case.case_status!r}"
            f"{'' if post_build_proof_current(case) else ' with no current post-build proof'}: "
            f"only a case a CURRENT failed proof reopened is reactivated here (E9 precedes E10)."
        )
    path = affected_path(case)
    if not path:  # unreachable: a reopened case carries the marks that reopened it; kept so the seam never acts on nothing
        raise ReopeningError(f"case {case.case_id!r} is reopened but no mark names an affected path.")
    superseded = _superseded_grants(case)
    if not superseded:
        raise ReopeningError(
            f"case {case.case_id!r}: the affected path {path} holds no superseded grant. The one path e3 "
            f"reactivates is the human gate on a moved basis; re-acquiring evidence or retrying under a "
            f"still-current grant would re-invoke a capability (DEC-097-6) or re-decide between live "
            f"grants — not built (P11a-ii). The case stays reopened, its marks readable, for a human to rule."
        )

    # 2. the one dependent record the proof's map did not address — additive.
    derive(case, "invalidation_marks", derive_supersession_marks)
    # 3. ONLY the derived state the marks name, in dependency order, with the existing rules.
    write_obligations(case)
    derive(case, "convergence", derive_convergence)
    write_eligibility(case)
    derive(case, "case_status", derive_case_status)
    # 4. persist — one update_state at END (FINDING 4); the prior checkpoint stays readable.
    checkpoint_id = store.persist_progression(case)
    return Reopening(
        case_id=case.case_id,
        affected=affected_path(case),
        retained=_retained_findings(case),
        superseded_grants=superseded,
        reactivated=tuple(e.capability_id for e in case.eligibility if e.status == "eligible"),
        blocked=tuple((e.capability_id, e.unsatisfied_predicate or "") for e in case.eligibility if e.status != "eligible"),
        checkpoint_id=checkpoint_id,
    )
