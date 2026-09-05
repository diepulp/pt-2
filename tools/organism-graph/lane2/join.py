"""WS5 — fan-out and contradiction-preserving join (PRD-096 E4/E5, FIB §N Q4, Q5).

Discharges (as SUPPORTING EVIDENCE) AC-6, AC-15 · oracle P3, P7 · SEC C5
(threat T5).  Verb: **compose** (ADR-067-A §1.1) — this module composes
independently produced findings into one case; it synthesizes nothing,
resolves nothing, ranks nothing.

WHAT ONE FAN-OUT/JOIN DOES, IN ORDER
  1. plan     — a PURE function over the case reads `eligibility` (WS4 must
                have run: E3 precedes E4) and lays out one branch per unit
                of work for each ELIGIBLE evidence capability, in SOURCE
                order. A blocked capability dispatches nothing; its verdict
                stays explicit in `case.eligibility`.
  2. fan-out  — the pinned runtime executes the branches (`Send`, one per
                branch). This is the runtime's R3 contribution and nothing
                more: it runs the branches; it owns none of their meaning.
  3. join     — every branch's result is placed BY ITS BRANCH INDEX. A branch
                that returned nothing is a JoinError, never a silent drop
                (oracle P3 falsifier). Results are appended in branch order
                through `write_authority.append()` — union keyed by
                `(capability_id, finding_id)`, no cross-capability dedup
                (WS3 refuses only a same-capability duplicate).
  4. mark     — `contradiction_marks` is re-derived as a PURE function over
                `capability_findings[]` via `derive()`. Lane 2 NEVER resolves
                a mark; there is no function in this package that could.

THE `e3` FAN-OUT SET (§N Q4). Two evidence-acquisition capabilities, both
observation/tool capabilities in the sense of the Lane 2 authority doc
§11.4 (repository search / evidence acquisition), both reading the repo —
which is what makes their output CAPABILITY-PRODUCED rather than derived
(skill rule 2: a file read is external input):

  site_observer     one branch PER OBSERVED COMPETING SITE, in the source
                    order Lane 1 supplied. Reads the cited evidence anchor
                    and reports the claim "theo is computed at <site>". The
                    producer of a branch's finding is THAT BRANCH, named
                    `site_observer@<site>`, because two branches of one
                    capability are independent producers and WS3's merge
                    key would otherwise (correctly) refuse the second claim
                    under the same key. For `e3` this yields two findings
                    with the same `finding_id` and different bodies — the
                    domain contradiction (`inv-one-theo-authority`), kept
                    as two explicit entries and MARKED, never adjudicated.
  evidence_locator  one branch PER LANE 1 FINDING, in source order. Resolves
                    each cited `bound_evidence` item against the repository
                    and reports presence, absence, or "no evidence cited".
                    `e3` has two findings with EMPTY bound_evidence, so
                    "missing evidence survives as an explicit entry" is
                    exercised by the real case, not by a fixture.

THE CONTRADICTION RULE (§N Q5, §N Q7 first half). Pure over the findings:
findings that share a `finding_id`, come from two or more DISTINCT
capabilities, and carry DIFFERENT bodies are contradictory, and one
`ContradictionMark` names all their keys in case order. Same id, same body,
different capabilities is CORROBORATION — two entries, no mark, no dedup
(collapsing it destroys information; WS1 `CapabilityFinding` docstring).
Which obligations a mark leaves unsatisfied is WS8's dependency map.

AC-15 / P7 ARE HELD BY NOT TOUCHING. `observed_competing_sites` is read
from the immutable projection in source order and never sorted, scored or
tie-broken — this module contains no `sorted`, `.sort`, `max`, `min`,
`rank` or `score` (asserted by AST in the test). `observation_status`,
`authority_status` and `authoritative_site` are never read by a branch and
never written by anyone in Lane 2. The branch index restores SOURCE order
after the join; it is placement, not ranking, and it keeps that guarantee
PT-2-owned rather than a property of the runtime's reducer.

RUNTIME CLAIM, VERIFIED ON THE PIN (verifying-external-behavior, langgraph
1.2.11, Python 3.14.6, 2026-09-03): with `Send` fan-out and an
`operator.add` reducer, 30/30 invocations reduced in TASK order even with
branches completing in reverse. CONFIRMS. Carried as warrant for the probe;
the index placement above means the join does not DEPEND on it.
DOCUMENTATION (OSS surface, fetched via context7 2026-09-04, ADR-067-B
§2.3): the order in which parallel `Send` results are merged is NOT stated
anywhere on docs.langchain.com/oss/python/langgraph (use-graph-api "Send",
graph-api "Reducers"); the pregel page requires only that a reducer be
ASSOCIATIVE / batching-invariant and pure. Task order is therefore
PROBE-ONLY — which is exactly why the index placement above, not the
runtime, restores source order.

ADMISSIBILITY (O-6). The join test is supporting evidence. P3's discharge
is reading the PERSISTED case at WS12 and seeing the contradiction, the
missing evidence and the competing sites as explicit entries.

NO NEW DEPENDENCY (O-1). stdlib + the pinned runtime.

Companions invoked (F-5): testing-python-libraries (primary) — hand-rolled
property cases over the union rule and the contradiction rule, runner
rejected per O-2; verifying-external-behavior — the Send-order probe above.
"""
from __future__ import annotations

import operator
import pathlib
import re
from dataclasses import dataclass
from typing import Annotated, Any, TypedDict

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

from lane2.contract import CapabilityFinding, CaseState, ContradictionMark
from lane2.eligibility import EVIDENCE_CAPABILITIES
from lane2.write_authority import Writer, append, derive

__all__ = [
    "JoinError",
    "Branch",
    "plan_fan_out",
    "fan_out_and_join",
    "derive_contradiction_marks",
    "locate_evidence",
    "REPO_ROOT",
]

#: lane2/join.py -> lane2 -> organism-graph -> tools -> repo root
REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]

_ANCHOR_RANGE = re.compile(r"^(\d+)(?:-(\d+))?$")


class JoinError(RuntimeError):
    """The join could not account for every branch. Nothing was written."""


# --------------------------------------------------------------------------
# 1. plan — pure over the case
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Branch:
    """One unit of independent work. `unit` is plain data copied out of the
    projection so a branch carries only what it observes, never the case."""

    index: int
    capability_id: str
    unit: dict[str, Any]


def _eligible(case: CaseState, capability_id: str) -> bool:
    return any(
        e.capability_id == capability_id and e.status == "eligible" for e in case.eligibility
    )


def plan_fan_out(case: CaseState) -> tuple[Branch, ...]:
    """Lay out the branches for the ELIGIBLE evidence capabilities, in source
    order. Pure: same case, same plan."""
    if not case.eligibility:
        raise JoinError("eligibility has not been derived (E3 precedes E4); refusing to fan out.")
    if case.sgsl_projection is None:
        raise JoinError("no semantic basis; nothing to observe.")
    proj = case.sgsl_projection
    branches: list[Branch] = []
    if _eligible(case, "site_observer"):
        sites = proj.authority_state.authority_site_facts.get("observed_competing_sites", ())
        for s in sites:  # SOURCE order — never sorted (AC-15)
            branches.append(
                Branch(
                    len(branches),
                    "site_observer",
                    {
                        "site": s["site"],
                        "behavior": s.get("behavior"),
                        "evidence_path": s.get("evidence_path"),
                        "evidence_anchor": s.get("evidence_anchor"),
                    },
                )
            )
    if _eligible(case, "evidence_locator"):
        for f in proj.findings:  # SOURCE order
            branches.append(
                Branch(
                    len(branches),
                    "evidence_locator",
                    {
                        "source": f.source,
                        "focus_ref": f.focus_ref,
                        "bound_evidence": _plain(f.bound_evidence),
                    },
                )
            )
    return tuple(branches)


def _plain(value: Any) -> Any:
    """Copy a frozen projection subtree out as plain data, verbatim."""
    if isinstance(value, tuple):
        return [_plain(v) for v in value]
    if hasattr(value, "items"):
        return {k: _plain(v) for k, v in value.items()}
    return value


# --------------------------------------------------------------------------
# 2. the capabilities — each reads the repository (external input)
# --------------------------------------------------------------------------


def locate_evidence(path: str | None, anchor: str | None) -> tuple[str, bool]:
    """Resolve one cited evidence item against the repo. Returns
    (reference, present). Public since WS9: post-build proof re-locates every
    prior evidence dependency through THIS function, so "resolves" means the
    same thing before and after the build. A file that exists but whose numeric anchor is out
    of range is NOT present — the citation does not resolve."""
    ref = f"{path}#{anchor}" if anchor else str(path)
    if not path:
        return ref, False
    file = REPO_ROOT / path
    if not file.is_file():
        return ref, False
    m = _ANCHOR_RANGE.match(str(anchor)) if anchor else None
    if m is None:
        return ref, True  # non-numeric anchor: presence of the file is what can be checked
    start, end = int(m.group(1)), int(m.group(2) or m.group(1))
    with file.open(encoding="utf-8", errors="replace") as fh:
        n = sum(1 for _ in fh)
    return ref, 1 <= start <= end <= n


def _site_observer(unit: dict[str, Any]) -> CapabilityFinding:
    site = unit["site"]
    ref, present = locate_evidence(unit.get("evidence_path"), unit.get("evidence_anchor"))
    return CapabilityFinding(
        capability_id=f"site_observer@{site}",
        finding_id="theo_computation_site",
        body=f"{site}: {unit.get('behavior')}",
        evidence_refs=(ref,) if present else (),
    )


def _evidence_locator(unit: dict[str, Any]) -> CapabilityFinding:
    items = unit["bound_evidence"] or []
    parts: list[str] = []
    refs: list[str] = []
    for item in items:
        if isinstance(item, dict):
            ref, present = locate_evidence(item.get("path"), item.get("anchor"))
        else:
            path, _, anchor = str(item).partition("#")
            ref, present = locate_evidence(path, anchor or None)
        parts.append(f"{'present' if present else 'missing'}: {ref}")
        if present:
            refs.append(ref)
    return CapabilityFinding(
        capability_id="evidence_locator",
        finding_id=f"{unit['source']}/{unit['focus_ref']}",
        body="; ".join(parts) if parts else "no evidence cited",
        evidence_refs=tuple(refs),
    )


def _execute(branch: Branch) -> CapabilityFinding:
    if branch.capability_id == "site_observer":
        return _site_observer(branch.unit)
    if branch.capability_id == "evidence_locator":
        return _evidence_locator(branch.unit)
    raise JoinError(f"{branch.capability_id!r} is not an e3 evidence capability {EVIDENCE_CAPABILITIES}.")


# --------------------------------------------------------------------------
# 3. fan-out on the pinned runtime, join by index
# --------------------------------------------------------------------------


class _FanState(TypedDict):
    branches: list[Branch]
    results: Annotated[list[tuple[int, CapabilityFinding]], operator.add]


def _fan(state: _FanState) -> dict[str, Any]:
    return {}


def _dispatch(state: _FanState) -> list[Send]:
    return [Send("branch", {"branch": b}) for b in state["branches"]]


def _branch_node(state: dict[str, Any]) -> dict[str, Any]:
    b: Branch = state["branch"]
    finding = _execute(b)
    return {"results": [(b.index, finding)] if finding is not None else []}


def _graph():
    g = StateGraph(_FanState)
    g.add_node("fan", _fan)
    g.add_node("branch", _branch_node)
    g.add_edge(START, "fan")
    g.add_conditional_edges("fan", _dispatch, ["branch"])
    g.add_edge("branch", END)
    return g.compile()


def fan_out_and_join(case: CaseState) -> tuple[CapabilityFinding, ...]:
    """Run one real fan-out/join for `case`. Returns the findings appended,
    in branch (source) order. On any unaccounted branch, raises before a
    single write."""
    branches = plan_fan_out(case)
    if not branches:
        raise JoinError("no eligible evidence capability produced a branch; nothing to join.")
    out = _graph().invoke({"branches": list(branches), "results": []})
    slots: list[CapabilityFinding | None] = [None] * len(branches)
    for index, finding in out["results"]:
        if slots[index] is not None:
            raise JoinError(f"branch {index} reported twice; refusing to join.")
        slots[index] = finding
    missing = [i for i, f in enumerate(slots) if f is None]
    if missing:
        raise JoinError(
            f"branch(es) {missing} produced no finding — a silently dropped branch "
            f"falsifies oracle P3; refusing to join."
        )
    joined: list[CapabilityFinding] = []
    for finding in slots:
        assert finding is not None  # established above
        append(case, Writer(finding.capability_id), "capability_findings", finding)
        joined.append(finding)
    derive(case, "contradiction_marks", derive_contradiction_marks)
    return tuple(joined)


# --------------------------------------------------------------------------
# 4. contradiction — a property of the set, never resolved
# --------------------------------------------------------------------------


def derive_contradiction_marks(case: CaseState) -> tuple[ContradictionMark, ...]:
    """PURE over `capability_findings[]`. One mark per `finding_id` reported
    by two or more distinct capabilities with differing bodies. Corroboration
    (same body) is two entries and no mark."""
    by_id: dict[str, list[CapabilityFinding]] = {}
    for f in case.capability_findings:  # case order
        by_id.setdefault(f.finding_id, []).append(f)
    marks: list[ContradictionMark] = []
    for finding_id, group in by_id.items():
        capabilities = {f.capability_id for f in group}
        bodies = {f.body for f in group}
        if len(capabilities) >= 2 and len(bodies) >= 2:
            marks.append(
                ContradictionMark(
                    finding_keys=tuple(f.merge_key for f in group),
                    description=(
                        f"{len(capabilities)} capabilities report {finding_id!r} differently: "
                        + "; ".join(f"{f.capability_id}: {f.body!r}" for f in group)
                    ),
                )
            )
    return tuple(marks)
