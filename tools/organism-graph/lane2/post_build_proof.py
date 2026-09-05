"""WS9 — post-build proof: consume `ExecutionResult`, re-evaluate the governed
case through the ONE boundary, name what the proof invalidated, map that
naming onto `invalidation_marks` by a pure function, and let `case_status`
fall where the governed resolution condition puts it — never where execution
status would (PRD-096 E9, AC-12, Appendix A item 3, Appendix C; ADR-067-C
§3.3, §3.4 as amended; FIB §J item 2(f), §L Q8; SEC C7 threat T7; oracle P11b).

Discharges (as SUPPORTING EVIDENCE) AC-12 · oracle P11b · Appendix A item 3.
Verb: **compose** (ADR-067-A §1.1) — this module composes acts that ALREADY
EXIST into the one post-build order: WS7's resume precondition (WS2's fresh
call, the comparison, the additive divergence marks, then eligibility), WS8's
obligation derivation, WS5's evidence locator, and the write path. It adds
one production (the proof) and one pure derivation (the marks). It chooses
nothing, ratifies nothing, reinterprets nothing.

WHAT ONE PROOF DOES, IN ORDER (`prove`)
  0. refuse   — unless `case.eligibility` says `post_build_proof` is ELIGIBLE
                (the verdict is READ, never re-derived: E3 precedes E9); unless
                a result stands; if a CURRENT proof already stands (WS10: a
                proof is superseded by position once the reactivated path's
                fresh call appended a later revalidation entry — then, and only
                then, a second proof of the NEW position is lawful; the first
                stays readable). Every refusal precedes
                the first write. A pending gate is NOT checked here — no `e3`
                path reaches a result with a gate pending, and the store's
                `persist_progression` refuses that state structurally
                (FINDING 3/4); an unreachable check would be P11a-ii's finding.
  1. re-run   — `revalidate_on_resume(case)`: E9's "SGSL RE-EVALUATION" is the
                SAME PATH as E7's resume precondition (Appendix A item 3: "the
                E7 resume-basis comparison feeds this same path — no parallel
                staleness mechanism exists"). Fresh call through WS2's one site
                (DEC-097-7: this module imports neither `sgsl` nor `mediate`;
                it reaches Lane 1 through no site of its own), comparison,
                `basis_divergence` marks on divergence, eligibility.
  2. obligate — `write_obligations(case)`: the `e3` coordination obligations
                re-derived NOW, over the re-established basis. These are the
                "governance obligations" AC-12 speaks of; a grant superseded by
                the fresh call flips `human_route_authorized` to unsatisfied.
  3. prove    — `_invalidations(case, result, entry)`: read the re-evaluated
                case, the result, and the repository, and NAME every prior
                claim, evidence dependency and remediation assumption that did
                not survive (the three kinds E9 enumerates — see below).
                PRODUCED, not derived: it reads the filesystem and a fresh
                envelope, i.e. external information (skill rule 2), which is
                why `post_build_proof` is capability-produced (Appendix C) and
                why this step goes through `produce()` under POST_BUILD_PROOF,
                the sole producer.
  4. map      — `derive(case, "invalidation_marks", derive_proof_marks)`: the
                PURE FUNCTION of Q8, over `(post_build_proof, case)`. Reason
                `post_build_proof`. ADDITIVE — the rule returns the prior
                tuple extended, and WS3 refuses anything else.
  5. status   — `derive_case_status`: `closed` iff `governed_resolution`
                (human_gate.py) holds, else `reopened`. Then eligibility, then
                `CaseStore.persist_progression` (FINDING 4: the thread is at
                END; one `update_state` appends the checkpoint).

THE THREE KINDS, AND WHAT DETECTS EACH — mechanically, in `e3`:
  claim                   a `capability_findings[i]` whose SUBJECT is absent
                          from the re-established basis: a `site_observer@S`
                          finding whose site S is no longer among the fresh
                          projection's `observed_competing_sites`, or an
                          `evidence_locator` finding whose `source/focus_ref`
                          is no longer among the fresh projection's findings.
                          Subject: `capability_findings[i]`.
  evidence_dependency     a `capability_findings[i].evidence_refs[k]` that no
                          longer RESOLVES in the repository — re-located
                          through WS5's `locate_evidence`, so "resolves" means
                          the same thing before and after the build.
                          Subject: `capability_findings[i].evidence_refs[k]`.
  remediation_assumption  the `execution_intent` — the assumption that
                          executing THIS bounded intent on THIS basis
                          remediates the seam — when the pipeline reported
                          `failure`, when an artifact or evidence item the
                          result cites does not resolve, or when the E9 call
                          found the basis MOVED (the entry's own
                          `invalidations_emitted` names `execution_intent`).
                          Subject: `execution_intent`.
  Nothing else is a kind. A `conformant` proof names nothing (WS1's
  `PostBuildProof` refuses a bare `failed` and a named `conformant` at the type).

THE PURE MAP (Appendix A item 3, Q8) — `derive_proof_marks`. Each named
subject is marked, and so is the DEPENDENT state, walked along the arc's own
literal dependency map — never a wholesale sweep:
  claim / evidence_dependency on finding i
      -> `capability_findings[i]`  (the claim, or the claim resting on the
                                    evidence — one finding, BY INDEX)
      -> every `contradiction_marks[j]` whose `finding_keys` include it
         (derived FROM that finding by the join)
      -> if any contradiction mark was marked: every obligation in
         `E3_OBLIGATIONS` whose `depends_on` names `contradiction_marks`
         (`obligations`), then what is derived from obligations
         (`convergence`, `execution_intent`) — WS8's chain, stated there
  remediation_assumption
      -> `execution_intent`
`capability_findings[]` is NEVER marked wholesale (oracle P2 — "unaffected
findings being recomputed" falsifies): a claim that no contradiction was
derived from marks itself and nothing downstream. The gate decision is NOT
marked by the proof — its currency is a matter of the semantic basis (§C.3),
which the E9 call re-checks and marks on its own path. Whether the human's
adjudication should be revisited when a claim it saw is invalidated is WS10's
reopening concern, carried forward there (as WS8 carried it).

EXECUTION SUCCESS IS NOT RESOLUTION (AC-12 / P11b, NON-DISCRETIONARY). The
resolution condition lives beside the status rule in `human_gate.py`
(`governed_resolution`): proof stands AND verdict conformant AND every
obligation satisfied NOW. `execution_result.status` is read in exactly one
place in Lane 2 — `_invalidations`, where `failure` names the remediation
assumption — and is a term of NO status rule. `test_lane2_post_build_proof.py`
RUNS the negative case on the real `e3` case (success result, basis moved,
grant superseded, obligation unsatisfied -> `reopened`, not `closed`) AND on
the pure rule directly (conformant proof + one unsatisfied obligation ->
not resolved). Neither is asserted from a document.

WHAT IS STRUCTURAL AND WHAT IS NOT (skill rule 7)
  * `post_build_proof` is written only through `produce()` under
    POST_BUILD_PROOF — structural (WS3); this is the one `produce(...,
    "post_build_proof", ...)` site in Lane 2 (AST-asserted).
  * The marks are written only through `derive()` and must extend the prior
    tuple — structural (WS3's additive rule).
  * "closed never follows execution status" is NOT structural in Python; it is
    the shape of `governed_resolution` (no term reads `execution_result`,
    AST-asserted) and the negative case that runs.
  * The fresh call goes through WS2's site — structural, by import: this
    module imports `revalidate_on_resume`, never `sgsl`.

RUNTIME (ADR-067-B §2.3 — DOCUMENTATION fetched via context7 on the OSS
surface, 2026-09-04, BEFORE this module was written; probe on the pin second):
  * `persist_progression` -> `update_state(as_node=GATE_NODE)` on a thread at
    END, now for the THIRD time on one thread (intent, result, proof).
    docs.langchain.com/oss/python/langgraph/use-time-travel ("Fork"): "update_
    state creates a new checkpoint that branches from the specified point, and
    it does not roll back the original execution history, which remains
    intact"; ("From a specific node"): with `as_node` the checkpoint records
    that node as the producer and execution resumes from its SUCCESSORS — for
    `gate` that is END, hence `next == ()`. PROBE on the pin (langgraph 1.2.11
    / langgraph-checkpoint-sqlite 3.1.1 / Python 3.14.6): three successive
    `update_state` calls at END -> three distinct checkpoint ids, `next ==
    ()`, zero interrupts, `pending()` None throughout, every prior checkpoint
    readable by id, `get_state_history` newest-first contains them in order.
    That repeated writes at END behave as the FIRST one did is pin-verified by
    probe; the surface documents the single-call semantics only.
  * `latest` / `case_at` -> `get_tuple(config)`: docs.langchain.com/oss/python/
    langgraph/add-memory ("checkpointer.get_tuple(config)"): with
    `configurable.checkpoint_id` the named checkpoint is returned, otherwise
    the latest. Documented; used unchanged from WS6.
  No new runtime construct (P11a-ii). This module imports no runtime and no
  filesystem module of its own: the store's mechanism persists; WS5's locator
  reads the repository.

SMALLEST MECHANISM (oracle P11a-ii). One entry point (`prove`), one
production helper, one pure map, one exception type, two reference
formatters. Every construct is exercised by `e3`: the conformant path closes
the real case; the moved-basis path reopens it with the remediation
assumption named; the dropped-site path names two claims and marks exactly
the contradiction derived from them; the missing-evidence path names one
dependency and leaves every other finding unmarked. No CLI subcommand: the
proof is a coordinator (proof-run) act, not an operator surface.

NOT DISCHARGED HERE (O-6). P11b's external check is WS12's — run the negative
case there against the PERSISTED case and observe it remain open. P10 / P2
(what reopening does with these marks) are WS10's. AC-2's one-site
enumeration is `test_lane2_boundary.py`'s, re-run after this module exists.

NO NEW DEPENDENCY (O-1). stdlib + `lane2` only.

Companions invoked (F-5): context7 on /websites/langchain_oss_python_langgraph
(2026-09-04: use-time-travel "Fork" + "From a specific node"; add-memory
"checkpointer.get_tuple(config)" + "list") — fetched BEFORE the runtime
sentences above were written; verifying-external-behavior — the repeated-
update_state-at-END probe on the pin, recorded above; designing-python-apis —
one entry point, refusals before mutation, the three kinds as a closed
literal; testing-python-libraries — hand-rolled negative cases and the
partial-copy repository fixture, runner rejected per O-2;
improving-python-code-quality — narrow signatures over the sealed contract.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Callable

from lane2.contract import (
    CaseState,
    ExecutionResult,
    Invalidation,
    InvalidationMark,
    PostBuildProof,
    RevalidationLogEntry,
    post_build_proof_current,
)
from lane2.convergence import E3_OBLIGATIONS, write_obligations
from lane2.eligibility import write_eligibility
from lane2.human_gate import CaseStore, derive_case_status, governed_resolution
from lane2.join import locate_evidence
from lane2.resume import revalidate_on_resume
from lane2.write_authority import POST_BUILD_PROOF, derive, produce

__all__ = [
    "PostBuildProofError",
    "finding_ref",
    "evidence_ref",
    "derive_proof_marks",
    "governed_resolution",
    "prove",
]

#: What `obligations` feeds, in the order WS8 derives it (convergence.py).
_DERIVED_FROM_OBLIGATIONS: tuple[str, ...] = ("convergence", "execution_intent")


class PostBuildProofError(RuntimeError):
    """Every refusal in this module. Nothing durable was written."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# --------------------------------------------------------------------------
# References into the case — denote, never mint (ADR-067-D §4.4)
# --------------------------------------------------------------------------


def finding_ref(index: int) -> str:
    return f"capability_findings[{index}]"


def evidence_ref(index: int, k: int) -> str:
    return f"capability_findings[{index}].evidence_refs[{k}]"


def _finding_index(subject: str) -> int | None:
    """`capability_findings[i]...` -> i; anything else -> None. A lookup, not
    an interpretation: the subject was written in this form by `_invalidations`."""
    head = "capability_findings["
    if not subject.startswith(head):
        return None
    return int(subject[len(head) : subject.index("]")])


# --------------------------------------------------------------------------
# 3. prove — PRODUCED: reads the fresh envelope, the result, the repository
# --------------------------------------------------------------------------


def _invalidations(
    case: CaseState, result: ExecutionResult, entry: RevalidationLogEntry
) -> tuple[Invalidation, ...]:
    """Name every prior claim, evidence dependency and remediation assumption
    that did not survive. Case order throughout; nothing is ranked (AC-15)."""
    proj = case.sgsl_projection
    if proj is None:  # unreachable: the E9 call just projected; kept so the seam never proves on nothing
        raise PostBuildProofError("no semantic basis after re-evaluation; nothing to prove against.")
    sites = {s["site"] for s in proj.authority_state.authority_site_facts.get("observed_competing_sites", ())}
    ruling_findings = {f"{f.source}/{f.focus_ref}" for f in proj.findings}
    act = len(case.revalidation_log) - 1
    out: list[Invalidation] = []

    # claims — the finding's subject is gone from the re-established basis
    for i, f in enumerate(case.capability_findings):
        cap, _, site = f.capability_id.partition("@")
        if cap == "site_observer" and site not in sites:
            out.append(Invalidation("claim", finding_ref(i), f"site {site!r} is not in the basis re-established by act {act}"))
        elif cap == "evidence_locator" and f.finding_id not in ruling_findings:
            out.append(Invalidation("claim", finding_ref(i), f"ruling finding {f.finding_id!r} is not in the basis re-established by act {act}"))

    # evidence dependencies — a ref a claim rested on no longer resolves
    for i, f in enumerate(case.capability_findings):
        for k, ref in enumerate(f.evidence_refs):
            path, _, anchor = ref.partition("#")
            if not locate_evidence(path, anchor or None)[1]:
                out.append(Invalidation("evidence_dependency", evidence_ref(i, k), f"{ref} no longer resolves in the repository"))

    # the remediation assumption — the intent, on its basis, produced what it claims
    if result.status == "failure":
        out.append(Invalidation("remediation_assumption", "execution_intent", f"the pipeline reported failure for {result.intent_ref}"))
    for label, refs in (("artifact", result.artifacts), ("evidence", result.evidence)):
        for ref in refs:
            path, _, anchor = ref.partition("#")
            if not locate_evidence(path, anchor or None)[1]:
                out.append(Invalidation("remediation_assumption", "execution_intent", f"cited {label} {ref!r} does not resolve in the repository"))
    if "execution_intent" in entry.invalidations_emitted:
        out.append(Invalidation("remediation_assumption", "execution_intent", f"the basis moved at act {act} ({entry.basis}); the intent's basis_ref no longer denotes the current basis"))
    return tuple(out)


# --------------------------------------------------------------------------
# 4. map — PURE over (post_build_proof, case)  [Appendix A item 3 / Q8]
# --------------------------------------------------------------------------


def derive_proof_marks(case: CaseState) -> tuple[InvalidationMark, ...]:
    """The rule handed to `derive()`. Extends `invalidation_marks` — never
    replaces — with reason `post_build_proof` over each named subject and its
    DEPENDENT state, walked along the literal dependency map. A subject is
    marked once per proof even when named twice."""
    proof = case.post_build_proof
    if proof is None:
        return case.invalidation_marks
    targets: list[tuple[str, str]] = []  # (target, detail), first naming wins

    def mark(target: str, detail: str) -> None:
        if all(t != target for t, _ in targets):
            targets.append((target, detail))

    touched_contradiction = False
    for inv in proof.invalidated:
        if inv.kind == "remediation_assumption":
            mark("execution_intent", inv.detail)
            continue
        i = _finding_index(inv.subject)
        if i is None:  # unreachable: `_invalidations` writes subjects in this form
            raise PostBuildProofError(f"invalidation subject {inv.subject!r} does not address a finding.")
        mark(finding_ref(i), f"{inv.kind}: {inv.detail}")
        key = case.capability_findings[i].merge_key
        for j, cm in enumerate(case.contradiction_marks):
            if key in cm.finding_keys:
                mark(f"contradiction_marks[{j}]", f"derived from {finding_ref(i)} ({inv.kind})")
                touched_contradiction = True
    if touched_contradiction:
        for o in E3_OBLIGATIONS:
            if "contradiction_marks" in o.depends_on:
                mark("obligations", f"{o.obligation_id} depends on a contradiction mark the proof invalidated")
        for f in _DERIVED_FROM_OBLIGATIONS:
            if getattr(case, f) is not None:
                mark(f, "derived from obligations the proof invalidated")
    already = {(m.target, m.reason) for m in case.invalidation_marks}
    new = tuple(
        InvalidationMark(target=t, reason="post_build_proof", detail=d)
        for t, d in targets
        if (t, "post_build_proof") not in already
    )
    return case.invalidation_marks + new


# --------------------------------------------------------------------------
# E9 — the post-build proof capability
# --------------------------------------------------------------------------


def prove(
    store: CaseStore,
    case: CaseState,
    *,
    recorded_at: str | None = None,
    clock: Callable[[], str] | None = None,
) -> PostBuildProof:
    """Consume the case's `ExecutionResult`, re-evaluate through the one
    boundary, produce the proof, map it onto marks, derive status and
    eligibility, persist. Returns the proof. Every refusal precedes the first
    write. `recorded_at` (or `clock`) is Lane-2-local and PRODUCED here, by
    the named producer; injectable for tests."""
    v = next((e for e in case.eligibility if e.capability_id == POST_BUILD_PROOF.name), None)
    if v is None:
        raise PostBuildProofError("eligibility has not been derived for this case (E3 precedes E9).")
    if v.status != "eligible":
        raise PostBuildProofError(f"post_build_proof is blocked: unsatisfied predicate {v.unsatisfied_predicate!r} (AC-4).")
    if case.post_build_proof is not None and post_build_proof_current(case):
        raise PostBuildProofError(
            f"case {case.case_id!r} already carries a CURRENT post-build proof; a second proof of the same "
            f"position is not an e3 path. A proof is succeeded only after the reactivated path's fresh "
            f"call superseded it (WS10, E10)."
        )
    result = case.execution_result
    if result is None:  # unreachable when eligible; kept so the seam never proves without a result
        raise PostBuildProofError(f"case {case.case_id!r} has no execution result; nothing to prove.")

    # 1. E9 SGSL re-evaluation — the SAME path as E7 (re-run, compare, invalidate, then eligibility).
    entry = revalidate_on_resume(case, recorded_at=recorded_at)
    # 2. the e3 coordination obligations, NOW, over the re-established basis.
    write_obligations(case)
    # 3. the proof — produced by the named capability.
    invalidated = _invalidations(case, result, entry)
    proof = PostBuildProof(
        verdict="conformant" if not invalidated else "failed",
        invalidated=invalidated,
        revalidation_act=len(case.revalidation_log) - 1,
        recorded_at=recorded_at if recorded_at is not None else (clock() if clock is not None else _now()),
    )
    produce(case, POST_BUILD_PROOF, "post_build_proof", proof)
    # 4. the pure map onto invalidation marks — additive.
    derive(case, "invalidation_marks", derive_proof_marks)
    # 5. closed iff the governed resolution condition; else reopened. Then persist.
    derive(case, "case_status", derive_case_status)
    write_eligibility(case)
    store.persist_progression(case)
    return proof
