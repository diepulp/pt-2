"""WS2 proof — the single semantic intake/revalidation boundary.

ARC CONVENTION, NOT PYTEST (AC-21, oracle rule 1, O-2). Checks RETURN a
failure list; `__main__` prints per-check status and exits non-zero. Cite this
module by name and EXIT CODE, never a pytest pass count.

SCOPE OF DISCHARGE (O-6). Supporting evidence for AC-2 / AC-3 / oracle P4 /
P5. The discharge is external (WS12): enumerate call sites over the shipped
`lane2/` package, and read the PERSISTED case against the referent captured
at the boundary. The call-site enumeration below runs the same enumeration a
proof run would, but a Lane 2 test performing it is still supporting evidence
under oracle rule 2.

THE REAL `e3` CALL IS USED. Intake and no-divergence revalidation exercise
Lane 1 as shipped (offline, deterministic). Divergence and fail-closed cases
patch the module's ONE call site with `unittest.mock.patch.object` (stdlib) —
the call-site count stays one; only its binding changes for the duration.
"""
from __future__ import annotations

import ast
import pathlib
import sys
from unittest.mock import patch

from sgsl.contract import SemanticMediationResult

import lane2.semantic_boundary as sb
from lane2.contract import (
    CapabilityFinding,
    CaseState,
    Eligibility,
    FrozenProjectionError,
    ImmutableProjection,
    RevalidationLogEntry,
    SgslBasis,
)
from lane2.semantic_boundary import (
    E3_SUBJECT,
    SemanticBoundaryError,
    fidelity_referents,
    mediate,
    reset_fidelity_referents,
)
from lane2.write_authority import (
    CASE_OPENER,
    GATE_RECORDER,
    HumanGateClaims,
    Writer,
    append,
    assemble_gate_record,
    derive,
    open_case,
)

HERE = pathlib.Path(__file__).parent
LANE2 = HERE / "lane2"
LANE1_PRIMITIVES = ("query_governance", "evaluate_seam", "get_evidence")
GRAPH_READ_NAMES = ("load_graph", "steward_report", "queries", "networkx", "MultiDiGraph")


def _fresh_case() -> CaseState:
    reset_fidelity_referents()
    return open_case(opened_at="2026-09-03T15:00:00Z", opener=CASE_OPENER)


_REAL = sb.semantic_mediation  # bound once, before any patch


def _diverged(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    """The real envelope with its basis moved — what a graph edit would produce."""
    r = _REAL(subject, seam_id=seam_id)
    r.derivation_provenance.graph_version = "0.2.0"
    r.authority_state.authority_status = "settled"
    return r


def _failed(subject: str, seam_id: str | None = None) -> SemanticMediationResult:
    return SemanticMediationResult(status="invalid_request", subject=subject, seam_id=seam_id)


# ---------------------------------------------------------------- intake (E2)

def check_intake_projects_the_real_e3_envelope_verbatim() -> list[str]:
    """AC-3 — stored verbatim, immutable, historical route fields VISIBLE,
    competing sites in SOURCE order, authoritative_site whatever Lane 1 gave."""
    fails = []
    c = _fresh_case()
    entry = mediate(c, recorded_at="t1")
    p = c.sgsl_projection
    if not isinstance(p, ImmutableProjection) or p.projected_type is not SemanticMediationResult:
        fails.append(f"projection is {type(p).__name__} of {getattr(p, 'projected_type', None)}, expected ImmutableProjection[SemanticMediationResult]")
        return fails
    if p.status != "contested" or p.seam_id != "e3" or p.subject != E3_SUBJECT:
        fails.append(f"unexpected envelope: status={p.status} seam={p.seam_id} subject={p.subject}")
    if p.permitted_sdlc_routes != ("ADR", "investigation"):
        fails.append(f"permitted_sdlc_routes {p.permitted_sdlc_routes} — e3 projects exactly [ADR, investigation]")
    if p.human_decision_requirement.required is not True:
        fails.append("e3 must project human_decision_required: true")
    # limb 1: historical route-shaped fields stay visible (P6 passes on non-authorability, not disappearance)
    for name in ("required_sdlc_artifact", "selected_route_reason"):
        if name not in p.projected_field_names():
            fails.append(f"{name} hidden from the projection — the rejected DEC-097-1 alternative")
    # P7: statuses separate, sites in source order, no inferred site
    a = p.authority_state
    if a.observation_status != "ratified" or a.authority_status != "contested":
        fails.append(f"status pair altered: {a.observation_status}/{a.authority_status}")
    if a.authoritative_site is not None:
        fails.append("authoritative_site was inferred")
    # Source order is taken from an INDEPENDENT real call, not from the
    # referent: a Lane 2 sort applied to the returned object BEFORE capture
    # would corrupt referent and projection alike and hide behind equality.
    sites = [s["site"] for s in a.authority_site_facts["observed_competing_sites"]]
    src_sites = [s["site"] for s in _REAL(E3_SUBJECT, seam_id="e3").authority_state.authority_site_facts["observed_competing_sites"]]
    if sites != src_sites:
        fails.append(f"competing-site order {sites} != source order {src_sites} (AC-15, T5)")
    # derived basis, log entry
    if c.sgsl_basis != SgslBasis("0.1.0", "0.1.0"):
        fails.append(f"sgsl_basis {c.sgsl_basis} not extracted from derivation_provenance")
    if c.revalidation_log != (entry,) or entry.divergence_detected or entry.invalidations_emitted or entry.recorded_at != "t1":
        fails.append(f"intake log entry wrong: {c.revalidation_log}")
    if not isinstance(entry, RevalidationLogEntry):
        fails.append("mediate() must return the RevalidationLogEntry it appended")
    return fails


# ------------------------------------------------ DEC-097-2 fidelity referent

def check_fidelity_referent_is_captured_at_the_boundary() -> list[str]:
    """AC-3(i) — compare the RETURNED value against the PERSISTED value. The
    referent must be the actual returned instance, and the persisted
    projection must be a DIFFERENT object that is EQUAL to it: that is what
    makes the comparison evidence rather than 'the stored value equals
    itself'. NO LATER REMEDY exists if this capture is missing."""
    fails = []
    c = _fresh_case()
    mediate(c, recorded_at="t1")
    refs = fidelity_referents(c.case_id)
    if len(refs) != 1:
        fails.append(f"{len(refs)} referents after one act, expected 1")
        return fails
    ref = refs[0]
    if not isinstance(ref.returned, SemanticMediationResult):
        fails.append("referent is not the Lane 1 SemanticMediationResult")
    if ref.act_index != 0 or ref.case_id != c.case_id:
        fails.append(f"referent indexing wrong: {ref.act_index}, {ref.case_id}")
    inner = object.__getattribute__(c.sgsl_projection, "_value")
    if inner is ref.returned:
        fails.append("persisted projection IS the referent object — a self-comparison, not evidence")
    if not (c.sgsl_projection == ref.returned):
        fails.append("persisted projection != returned value — Lane 2 altered what it was given (P5 fidelity)")
    # the referent is NOT reachable from the case (DEC-097-1: no live Lane 1 object in CaseState)
    for f in ("sgsl_projection", "sgsl_basis", "revalidation_log"):
        v = getattr(c, f)
        if v is ref.returned or (isinstance(v, tuple) and any(x is ref.returned for x in v)):
            fails.append(f"CaseState.{f} carries the live Lane 1 object")
    # a second act captures a second referent, in order
    mediate(c, recorded_at="t2")
    refs = fidelity_referents(c.case_id)
    if [r.act_index for r in refs] != [0, 1]:
        fails.append(f"referent act indices {[r.act_index for r in refs]}, expected [0, 1]")
    if refs[0].returned is refs[1].returned:
        fails.append("two acts share one referent object")
    return fails


# --------------------------------------------- revalidation (E7/E9), no divergence

def check_revalidation_replaces_wholesale_without_divergence() -> list[str]:
    """ADR-067-D §4.5 — a resume re-runs the call. Same basis: no divergence,
    no marks, projection REPLACED (new object, equal value), log appended."""
    fails = []
    c = _fresh_case()
    mediate(c, recorded_at="t1")
    old = c.sgsl_projection
    entry = mediate(c, recorded_at="t2")
    if c.sgsl_projection is old:
        fails.append("projection was not replaced wholesale (same object) — in-place mutation path")
    if not (c.sgsl_projection == old):
        fails.append("no divergence, yet the projection value changed")
    if entry.divergence_detected or entry.invalidations_emitted:
        fails.append(f"false divergence on an unchanged basis: {entry}")
    if len(c.revalidation_log) != 2 or c.revalidation_log[0].recorded_at != "t1":
        fails.append(f"log not append-only: {c.revalidation_log}")
    if c.invalidation_marks:
        fails.append("marks emitted without divergence")
    return fails


# --------------------------------------------- revalidation, WITH divergence

def check_divergence_is_detected_and_handled_non_destructively() -> list[str]:
    """AC-3(ii) / oracle P5 amended — basis moved: detected; downstream
    governance state marked (ADDITIVE); gate decision STOPS AUTHORIZING but
    is NOT deleted (§C.3, ADR-067-B §2.6); prior log stays readable."""
    fails = []
    c = _fresh_case()
    mediate(c, recorded_at="t1")
    rec = assemble_gate_record(
        c, HumanGateClaims("grant", "operator-1", "reviewed", "ADR"),
        recorder=GATE_RECORDER, granted_at="t1.5", bound_checkpoint_id="ckpt-1",
    )
    append(c, GATE_RECORDER, "human_gate_decisions", rec)
    derive(c, "eligibility", lambda x: (Eligibility("cap-a", "eligible"),))
    # a finding is PRESENT so that over-marking it would be visible (oracle P2)
    append(c, Writer("cap-a"), "capability_findings", CapabilityFinding("cap-a", "f-1", "site_A computes theo"))
    old_basis = c.sgsl_basis

    with patch.object(sb, "semantic_mediation", _diverged):
        entry = mediate(c, recorded_at="t2")

    if not entry.divergence_detected:
        fails.append("divergence NOT detected after the basis moved — P5 falsified (undetected divergence)")
    if c.sgsl_basis != SgslBasis("0.2.0", "0.1.0") or c.sgsl_basis == old_basis:
        fails.append(f"basis not refreshed from the new projection: {c.sgsl_basis}")
    if c.sgsl_projection.authority_state.authority_status != "settled":
        fails.append("projection was not replaced with the fresh envelope")
    targets = {m.target for m in c.invalidation_marks}
    if targets != {"eligibility", "human_gate_decisions[0]"}:
        fails.append(f"marks over {sorted(targets)}, expected eligibility + human_gate_decisions[0] (present downstream state only)")
    if any(t.startswith("capability_findings") for t in targets):
        fails.append("capability_findings were marked wholesale on divergence — that recomputes the unaffected (oracle P2, WS10's selective reopening)")
    if c.capability_findings != (CapabilityFinding("cap-a", "f-1", "site_A computes theo"),):
        fails.append("findings were altered by divergence handling")
    if set(entry.invalidations_emitted) != targets:
        fails.append(f"log entry names {entry.invalidations_emitted}, marks are {sorted(targets)}")
    if any(m.reason != "basis_divergence" for m in c.invalidation_marks):
        fails.append("a divergence mark carries the wrong reason")
    # non-destructive: nothing deleted, prior log readable, the old decision still there
    if c.human_gate_decisions != (rec,):
        fails.append("the superseded gate decision was deleted — it must remain readable as evidence")
    if c.eligibility != (Eligibility("cap-a", "eligible"),):
        fails.append("eligibility was destroyed rather than marked; WS7 recalculates, the boundary only marks")
    if len(c.revalidation_log) != 2 or c.revalidation_log[0].divergence_detected:
        fails.append(f"prior log entry altered: {c.revalidation_log}")
    # a further act on the SAME moved basis is not divergence again
    with patch.object(sb, "semantic_mediation", _diverged):
        again = mediate(c, recorded_at="t3")
    if again.divergence_detected:
        fails.append("the same (moved) basis re-reported as divergent — comparison is against the persisted projection, not the original")
    if len(c.invalidation_marks) != 2:
        fails.append("marks were re-emitted without a new divergence")
    return fails


# ------------------------------------------------------------- fail-closed

def check_failed_envelope_writes_nothing() -> list[str]:
    fails = []
    c = _fresh_case()
    with patch.object(sb, "semantic_mediation", _failed):
        r = _raises(lambda: mediate(c, recorded_at="t1"), SemanticBoundaryError)
    if r:
        fails.append(f"intake on invalid_request: {r}")
    if c.sgsl_projection is not None or c.sgsl_basis is not None or c.revalidation_log:
        fails.append("a failed intake wrote state")
    if fidelity_referents(c.case_id):
        fails.append("a failed envelope was captured as a fidelity referent")
    # and on revalidation the persisted projection survives untouched
    mediate(c, recorded_at="t1")
    old = c.sgsl_projection
    with patch.object(sb, "semantic_mediation", _failed):
        r = _raises(lambda: mediate(c, recorded_at="t2"), SemanticBoundaryError)
    if r:
        fails.append(f"revalidation on invalid_request: {r}")
    if c.sgsl_projection is not old or len(c.revalidation_log) != 1:
        fails.append("a failed revalidation altered the persisted projection or log")
    return fails


def _raises(fn, err) -> str | None:
    try:
        fn()
    except err:
        return None
    except Exception as e:  # noqa: BLE001
        return f"raised {type(e).__name__}: {e}"
    return "did not raise"


# ------------------------------------------- AC-2 / P4 / SEC C6 — call sites

def check_exactly_one_call_site_and_no_lane1_primitive() -> list[str]:
    """Enumerate `lane2/*.py`: `semantic_mediation` is CALLED at exactly one
    site, in semantic_boundary.py; the Lane 1 primitives and every graph-read
    name appear nowhere. Supporting evidence — WS12 repeats this externally."""
    fails = []
    call_sites: list[str] = []
    for path in sorted(LANE2.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for n in ast.walk(tree):
            if isinstance(n, ast.Call):
                fn = n.func
                name = fn.id if isinstance(fn, ast.Name) else fn.attr if isinstance(fn, ast.Attribute) else None
                if name == "semantic_mediation":
                    call_sites.append(f"{path.name}:{n.lineno}")
                if name in LANE1_PRIMITIVES or name in GRAPH_READ_NAMES:
                    fails.append(f"{path.name}:{n.lineno} calls {name} — a direct SGSL primitive / graph read (P4, T6)")
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                mods = [a.name for a in n.names] + ([n.module] if isinstance(n, ast.ImportFrom) and n.module else [])
                for m in mods:
                    root = (m or "").split(".")[0]
                    if root in GRAPH_READ_NAMES or m in LANE1_PRIMITIVES:
                        fails.append(f"{path.name}:{n.lineno} imports {m} (T6)")
                    if isinstance(n, ast.ImportFrom) and n.module and n.module.startswith("sgsl"):
                        for a in n.names:
                            if a.name in LANE1_PRIMITIVES:
                                fails.append(f"{path.name}:{n.lineno} imports {a.name} from {n.module} (P4, T6)")
    if len(call_sites) != 1:
        fails.append(f"semantic_mediation call sites: {call_sites} — AC-2 requires EXACTLY ONE (DEC-097-7: a second falsifies AC-2, not P4)")
    elif not call_sites[0].startswith("semantic_boundary.py"):
        fails.append(f"the one call site is {call_sites[0]}, not in semantic_boundary.py")
    return fails


# ----------------------------------------------- sole writer of the projection

def check_projection_is_replaced_only_by_the_boundary() -> list[str]:
    """The coordinator holds an immutable view it cannot mutate; only a fresh
    act through this module changes what the case reasons from."""
    fails = []
    c = _fresh_case()
    mediate(c, recorded_at="t1")
    r = _raises(lambda: setattr(c.sgsl_projection, "selected_route_reason", "chosen by Lane 2"), FrozenProjectionError)
    if r:
        fails.append(f"in-place write into the projection: {r}")
    r = _raises(lambda: setattr(c.sgsl_projection.authority_state, "authoritative_site", "rpc_close_rating_slip"), FrozenProjectionError)
    if r:
        fails.append(f"ratifying a site through the projection: {r}")
    # the wrapped envelope itself did not change through any of that
    if c.sgsl_projection.selected_route_reason is not None or c.sgsl_projection.authority_state.authoritative_site is not None:
        fails.append("a refused write nonetheless altered the projection")
    return fails


CHECKS = [
    ("AC-3/E2  intake projects the real e3 envelope verbatim", check_intake_projects_the_real_e3_envelope_verbatim),
    ("DEC-097-2/AC-3(i)  fidelity referent captured at the boundary", check_fidelity_referent_is_captured_at_the_boundary),
    ("ADR-067-D §4.5/E7  revalidation replaces wholesale, no divergence", check_revalidation_replaces_wholesale_without_divergence),
    ("AC-3(ii)/P5  divergence detected and handled non-destructively", check_divergence_is_detected_and_handled_non_destructively),
    ("fail-closed  a failed envelope writes nothing", check_failed_envelope_writes_nothing),
    ("AC-2/P4/C6  exactly one call site, no Lane 1 primitive in lane2/", check_exactly_one_call_site_and_no_lane1_primitive),
    ("§C.5  projection is replaced only by the boundary", check_projection_is_replaced_only_by_the_boundary),
]

if __name__ == "__main__":
    all_fails: list[str] = []
    for label, fn in CHECKS:
        try:
            f = fn()
        except Exception as e:  # noqa: BLE001
            f = [f"{label}: raised {type(e).__name__}: {e}"]
        print(f"{'PASS' if not f else 'FAIL'}  {label}")
        for x in f:
            print(f"      - {x}")
        all_fails += f
    print()
    print(f"{len(CHECKS)} checks | {'ALL PASSED' if not all_fails else f'{len(all_fails)} FAILURE(S)'}")
    sys.exit(1 if all_fails else 0)
