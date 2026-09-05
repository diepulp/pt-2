"""WS8 — the thin, replaceable build adapter and its typed return path
(PRD-096 E8, §C.3, Appendix C `execution_result`; ADR-067-C §3.2, §3.3;
FIB §N Q14; LANE-3-DIRECTION-PROVISIONAL "the adapter may be trivial").

Discharges (as SUPPORTING EVIDENCE) AC-11 · oracle P9 · Appendix A item 14.
Verb: **bound** (ADR-067-A §1.1) — this module bounds what leaves Lane 2 (one
typed intent) and what comes back (one typed result citing that intent). It
executes nothing, schedules nothing, selects no runtime (ADR-067-C §3.5:
Lane 3's gate stays shut).

THE SEAM. Coordination (`convergence.py`) emits `ExecutionIntent` and stops.
This module is the OTHER side of that value:

    BuildAdapter (Protocol)         hand_off(intent, intent_ref)
                                    collect(intent_ref) -> ExecutionResult | None
    FileHandoffAdapter              the `e3` adapter: the intent becomes ONE
                                    JSON document at a path; the result is
                                    read back from a sibling document
    hand_off(adapter, case, ref)    E8 capability activation — reads the
                                    `build_adapter` eligibility verdict (never
                                    re-derives it), refuses `blocked` by name
    record_execution_result(...)    the return path — produces
                                    `execution_result` under BUILD_ADAPTER,
                                    the sole producer (Appendix C)

REPLACEABILITY IS THE TEST (AC-11 / P9). `BuildAdapter` is a duck-typed
Protocol: anything with the two methods is an adapter, and nothing in
`convergence.py` refers to this module, to a path, a format, or a pipeline
command. `test_lane2_convergence.py` runs the same coordination calls against
`FileHandoffAdapter` and against an in-memory stand-in that subclasses
nothing, and asserts by AST that coordination imports none of this.

WHAT "HANDS CONTROL TO THE EXISTING DETERMINISTIC BUILD PIPELINE" MEANS HERE,
STATED PLAINLY. PT-2's existing pipeline is the PRD -> EXEC-SPEC -> gated
workstream pipeline (`/build <spec path>`; `.claude/skills/build-pipeline`),
which consumes a specification DOCUMENT at a path and is driven by humans and
agents, not by a Python call. The thinnest adapter that works therefore hands
control by producing the document: `<root>/<intent_ref>.intent.json`, the
full typed intent in declaration order, round-trippable. Nothing here invokes the
pipeline, polls it, or waits on it — a Python process that did would be the
generalized execution engine FIB §F forbids Lane 2 from becoming. The
pipeline (or the operator running it) reports back by writing
`<root>/<intent_ref>.result.json`; `collect()` reads it into
`ExecutionResult` and returns `None` — explicitly, documented, never an empty
result dressed as success — while no report exists. Oracle P9's "the existing
pipeline consumed" is discharged at WS12 by actually pointing the pipeline at
the handoff document and reading what came back; this module makes that
possible and does not pretend to have done it.

THE RETURN PATH (ADR-067-C §3.3). `ExecutionResult {intent_ref, status,
artifacts[], evidence[]}` is CAPABILITY-PRODUCED by this adapter and by no one
else. `record_execution_result` refuses a result that does not answer the
case's CURRENT intent: `intent_ref` names the checkpoint that persisted the
intent, and the intent at that checkpoint must equal the case's current one
— a report against a superseded intent is not evidence for this case. It
refuses a second result while a CURRENT one stands — a result that reopening
(WS10) marked superseded, because the intent it answered lost its grant,
stays readable and is succeeded by the result answering the new intent. Then:
`produce()` under
BUILD_ADAPTER, `case_status` re-derived (`awaiting_post_build_proof`),
eligibility recalculated (`post_build_proof` becomes eligible), and the
progression checkpointed (FINDING 4). `status` is carried VERBATIM for
post-build proof (WS9) and is read by NOTHING in this module: execution
success is not resolution (§3.4, P11b), and this adapter neither closes nor
reopens anything.

NOT A DEPENDENCY ON TODAY's MECHANISM. Coordination would not change if the
document became a queue message, an HTTP call, or a Lane 3 runtime; only
`FileHandoffAdapter` would. That is ADR-067-C §3.2's bar.

SMALLEST MECHANISM (oracle P11a-ii). One Protocol with two methods, one
adapter, two module functions, one exception type. Every construct is
exercised by `e3`: hand-off once after convergence, one result collected and
recorded. No retry, no polling, no status machine, no execution model.

PLACEMENT. `lane2/.handoff/` (git-ignored, beside `.cases/`). A document,
not the PT-2 application database (expansion trigger).

NO NEW DEPENDENCY (O-1). stdlib + `lane2` only; no runtime import here.

Companions invoked (F-5): designing-python-apis — a two-method seam, refusals
before mutation, `None` as an explicit "not reported" rather than a
fabricated result; improving-python-code-quality — duck-typed Protocol over
a base class; testing-python-libraries — two-adapter substitution case,
runner rejected per O-2.
"""
from __future__ import annotations

import json
import pathlib
from dataclasses import asdict, dataclass
from typing import Any, Protocol

from lane2.contract import CaseState, ExecutionIntent, ExecutionResult, execution_result_current
from lane2.eligibility import write_eligibility
from lane2.human_gate import CaseStore, derive_case_status
from lane2.write_authority import BUILD_ADAPTER, derive, produce

__all__ = [
    "DEFAULT_HANDOFF",
    "BuildAdapterError",
    "BuildAdapter",
    "FileHandoffAdapter",
    "hand_off",
    "record_execution_result",
]

#: lane2/build_adapter.py -> lane2/.handoff/ (git-ignored)
DEFAULT_HANDOFF = pathlib.Path(__file__).resolve().parent / ".handoff"

_RESULT_FIELDS: tuple[str, ...] = ("intent_ref", "status", "artifacts", "evidence")
_RESULT_KEYS = frozenset(_RESULT_FIELDS)


class BuildAdapterError(RuntimeError):
    """Every refusal at the seam. Nothing durable was written."""


class BuildAdapter(Protocol):
    """The seam, duck-typed. Replace the implementation; touch no coordination."""

    def hand_off(self, intent: ExecutionIntent, intent_ref: str) -> None: ...

    def collect(self, intent_ref: str) -> ExecutionResult | None: ...


def _safe(intent_ref: str) -> str:
    return "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in intent_ref)


@dataclass(frozen=True)
class FileHandoffAdapter:
    """The `e3` adapter: one intent document out, one result document back."""

    root: pathlib.Path = DEFAULT_HANDOFF

    def _path(self, intent_ref: str, kind: str) -> pathlib.Path:
        return pathlib.Path(self.root) / f"{_safe(intent_ref)}.{kind}.json"

    def hand_off(self, intent: ExecutionIntent, intent_ref: str) -> None:
        path = self._path(intent_ref, "intent")
        if path.exists():
            raise BuildAdapterError(f"{path.name} already handed off; an intent document is never overwritten.")
        path.parent.mkdir(parents=True, exist_ok=True)
        doc: dict[str, Any] = {"intent_ref": intent_ref, **asdict(intent)}
        path.write_text(json.dumps(doc, indent=2), encoding="utf-8")  # declaration order; nothing is sorted

    def collect(self, intent_ref: str) -> ExecutionResult | None:
        path = self._path(intent_ref, "result")
        if not path.exists():
            return None  # not reported yet — the pipeline runs outside this process
        raw = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or set(raw) != _RESULT_KEYS:
            raise BuildAdapterError(
                f"{path.name}: a result carries exactly {_RESULT_FIELDS}, got "
                f"{tuple(raw) if isinstance(raw, dict) else type(raw).__name__}."
            )
        if raw["intent_ref"] != intent_ref:
            raise BuildAdapterError(f"{path.name} cites {raw['intent_ref']!r}, not {intent_ref!r}.")
        if raw["status"] not in ("success", "failure"):
            raise BuildAdapterError(f"{path.name}: status must be 'success' or 'failure', got {raw['status']!r}.")
        return ExecutionResult(
            intent_ref=raw["intent_ref"],
            status=raw["status"],
            artifacts=tuple(raw["artifacts"]),
            evidence=tuple(raw["evidence"]),
        )


# --------------------------------------------------------------------------
# E8 — activation of the build_adapter capability
# --------------------------------------------------------------------------


def hand_off(adapter: BuildAdapter, case: CaseState, intent_ref: str) -> None:
    """Hand the case's intent to `adapter`. Activates ONLY when
    `case.eligibility` says `build_adapter` is eligible — the verdict is read,
    never re-derived (E3 precedes E8)."""
    v = next((e for e in case.eligibility if e.capability_id == BUILD_ADAPTER.name), None)
    if v is None:
        raise BuildAdapterError("eligibility has not been derived for this case (E3 precedes E8).")
    if v.status != "eligible":
        raise BuildAdapterError(
            f"build_adapter is blocked: unsatisfied predicate {v.unsatisfied_predicate!r} (AC-4)."
        )
    if case.execution_intent is None:  # unreachable when eligible; kept so the seam never hands off None
        raise BuildAdapterError("no execution intent to hand off.")
    adapter.hand_off(case.execution_intent, intent_ref)


# --------------------------------------------------------------------------
# The return path — execution_result, produced here and nowhere else
# --------------------------------------------------------------------------


def _parse_intent_ref(ref: str) -> tuple[str, str]:
    head, _, field = ref.rpartition("#")
    case_id, _, checkpoint_id = head.rpartition("@")
    if field != "execution_intent" or not case_id or not checkpoint_id:
        raise BuildAdapterError(f"intent_ref {ref!r} does not denote a persisted execution_intent.")
    return case_id, checkpoint_id


def record_execution_result(store: CaseStore, case: CaseState, result: ExecutionResult) -> str:
    """Record the pipeline's typed result against the case's CURRENT intent,
    recalculate status and eligibility, persist. Returns the checkpoint id.
    Every refusal precedes the first write."""
    if not isinstance(result, ExecutionResult):
        raise BuildAdapterError("the return path carries ExecutionResult only.")
    if case.execution_intent is None:
        raise BuildAdapterError(f"case {case.case_id!r} has no execution intent; nothing to answer.")
    if case.execution_result is not None and execution_result_current(case):
        raise BuildAdapterError(
            f"case {case.case_id!r} already carries a result answering its current intent; a second "
            f"one is not an e3 path. Only a result reopening marked superseded (E10) may be succeeded."
        )
    case_id, checkpoint_id = _parse_intent_ref(result.intent_ref)
    if case_id != case.case_id:
        raise BuildAdapterError(f"result answers {case_id!r}, not this case {case.case_id!r}.")
    at = store.case_at(case.case_id, checkpoint_id)
    if at.execution_intent is None or at.execution_intent != case.execution_intent:
        raise BuildAdapterError(
            f"result cites checkpoint {checkpoint_id!r}, whose intent is not the case's current intent; "
            f"a report against a superseded intent is not evidence for this case."
        )
    produce(case, BUILD_ADAPTER, "execution_result", result)
    derive(case, "case_status", derive_case_status)
    write_eligibility(case)  # post_build_proof becomes eligible: execution_result_present
    return store.persist_progression(case)
