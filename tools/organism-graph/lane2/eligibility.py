"""WS4 — deterministic eligibility predicates (PRD-096 E3, FIB §N Q3).

Discharges (as SUPPORTING EVIDENCE) AC-4 · ADR-067-A §1.1 · FIB §N Q3.
Verb: **order** (ADR-067-A §1.1) — this module orders which capabilities
may act next; it chooses nothing, ratifies nothing, reinterprets nothing.

WHAT THIS MODULE IS FOR. E3 says: deterministic eligibility predicates run
over current case state, and each capability is `eligible` or EXPLICITLY
`blocked{unsatisfied_predicate}`, with NO MODEL PARTICIPATING. Two things
therefore have to be true of this file and are checked mechanically by
`test_lane2_eligibility.py`:

  1. Every predicate is a PURE FUNCTION over `CaseState` (skill rule 2). This
     module imports NOTHING that can supply external information — no clock,
     no filesystem, no environment, no runtime, no Lane 1 call. Its import
     surface is the contract and the write path, and nothing else.
  2. The eligibility vector is written ONLY through
     `write_authority.derive(case, "eligibility", derive_eligibility)` — a
     RULE, never a value (ADR-067-A §1.3; PRD-096 Appendix C classes
     `eligibility` as deterministically derived).

THE PREDICATE SET (§N Q3 — "EXEC names the predicate set"; EXEC-097 WS4
delegates the naming here). Six predicates, each a one-line pure read of the
case, each exercised by an `e3` execution step (oracle P11a-ii — an
unexercised predicate would be the finding):

    semantic_basis_present    E3   intake has projected a basis
    human_decision_required   E6   the projection says a human must decide
    findings_joined           E6   the fan-out/join (E5) has run
    converged                 E8   the convergence predicate fired true
    execution_intent_present  E8   intent was emitted on convergence
    execution_result_present  E9   the build adapter returned a result

THE `e3` CAPABILITY SET. Only the capabilities the coordinator ACTIVATES
carry an eligibility verdict. The semantic boundary (WS2) and the case
opener are not "activated" — the boundary is invoked unconditionally at
E2/E7/E9 (ADR-067-D §4.5 REQUIRES the resume call; gating it would be a
defect) and the opener runs once at construction. Listing them here with an
always-true predicate would be unexercised generality.

    site_observer       [semantic_basis_present]                       E4
    evidence_locator    [semantic_basis_present]                       E4
    gate_recorder       [semantic_basis_present,
                         human_decision_required, findings_joined]     E6
    build_adapter       [converged, execution_intent_present]          E8
    post_build_proof    [execution_result_present]                     E9

A `blocked` verdict names the FIRST unsatisfied predicate in the
capability's declared order — deterministic naming, so two evaluations of
the same case name the same predicate. `Eligibility.__post_init__` (WS1)
refuses a bare `blocked` at the type; this module never constructs one.

THIS IS NOT A REGISTRY (oracle P11a-ii falsifier). `E3_CAPABILITY_SET` is a
literal tuple for one exemplar. There is no registration API, no lookup by
name for callers, no policy DSL. Widening the set is an edit to this literal
under a gate, never a runtime act.

AC-4's PROOF IS THE IMPORT SURFACE. `ALLOWED_IMPORT_ROOTS` is the allowlist
over every module in `lane2/`; `MODEL_CLIENT_ROOTS` names the clients that
must be absent. Both are deliverables of this workstream, enforced by AST
over `lane2/*.py` in the test. Under oracle rule 2 the Lane 2 test is
supporting evidence; the discharge is WS12 reading the shipped package's
import surface from outside the build.

NO NEW DEPENDENCY (O-1). stdlib only.

Companions invoked (F-5): testing-python-libraries — hand-rolled property
cases over predicate order and purity, runner rejected per O-2;
improving-python-code-quality — narrow `Predicate`/`CapabilityGate` shapes.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from lane2.contract import CaseState, Eligibility
from lane2.write_authority import derive

__all__ = [
    "Predicate",
    "PREDICATES",
    "CapabilityGate",
    "E3_CAPABILITY_SET",
    "EVIDENCE_CAPABILITIES",
    "derive_eligibility",
    "write_eligibility",
    "ALLOWED_IMPORT_ROOTS",
    "MODEL_CLIENT_ROOTS",
]


# --------------------------------------------------------------------------
# Predicates — pure reads of the case, nothing else
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class Predicate:
    name: str
    rule: Callable[[CaseState], bool]


def _semantic_basis_present(case: CaseState) -> bool:
    return case.sgsl_projection is not None


def _human_decision_required(case: CaseState) -> bool:
    # Read through the immutable projection — Lane 1's own field, verbatim.
    return (
        case.sgsl_projection is not None
        and case.sgsl_projection.human_decision_requirement.required is True
    )


def _findings_joined(case: CaseState) -> bool:
    return len(case.capability_findings) > 0


def _converged(case: CaseState) -> bool:
    return case.convergence is not None and case.convergence.converged is True


def _execution_intent_present(case: CaseState) -> bool:
    return case.execution_intent is not None


def _execution_result_present(case: CaseState) -> bool:
    return case.execution_result is not None


PREDICATES: tuple[Predicate, ...] = (
    Predicate("semantic_basis_present", _semantic_basis_present),
    Predicate("human_decision_required", _human_decision_required),
    Predicate("findings_joined", _findings_joined),
    Predicate("converged", _converged),
    Predicate("execution_intent_present", _execution_intent_present),
    Predicate("execution_result_present", _execution_result_present),
)

_PREDICATE_BY_NAME: dict[str, Predicate] = {p.name: p for p in PREDICATES}


# --------------------------------------------------------------------------
# The e3 capability set — a literal, not a registry
# --------------------------------------------------------------------------


@dataclass(frozen=True)
class CapabilityGate:
    """One activated capability and the predicates that must ALL hold, in
    the order a `blocked` verdict names them."""

    capability_id: str
    requires: tuple[str, ...]

    def __post_init__(self) -> None:
        unknown = [n for n in self.requires if n not in _PREDICATE_BY_NAME]
        if unknown:
            raise ValueError(f"{self.capability_id}: unknown predicate(s) {unknown}")
        if not self.requires:
            raise ValueError(
                f"{self.capability_id}: a gate with no predicate is unexercised generality "
                f"(oracle P11a-ii) — an always-eligible capability is not activated, it is invoked."
            )


#: Evidence-acquisition capabilities (E4) — the WS5 fan-out set (§N Q4).
EVIDENCE_CAPABILITIES: tuple[str, ...] = ("site_observer", "evidence_locator")

E3_CAPABILITY_SET: tuple[CapabilityGate, ...] = (
    CapabilityGate("site_observer", ("semantic_basis_present",)),
    CapabilityGate("evidence_locator", ("semantic_basis_present",)),
    CapabilityGate(
        "gate_recorder",
        ("semantic_basis_present", "human_decision_required", "findings_joined"),
    ),
    CapabilityGate("build_adapter", ("converged", "execution_intent_present")),
    CapabilityGate("post_build_proof", ("execution_result_present",)),
)


# --------------------------------------------------------------------------
# Derivation — the rule handed to write_authority.derive()
# --------------------------------------------------------------------------


def derive_eligibility(case: CaseState) -> tuple[Eligibility, ...]:
    """PURE. One verdict per capability in `E3_CAPABILITY_SET` order. A
    `blocked` verdict names the first unsatisfied predicate; a bare
    `blocked` cannot be constructed (WS1)."""
    out: list[Eligibility] = []
    for gate in E3_CAPABILITY_SET:
        unsatisfied = next(
            (n for n in gate.requires if not _PREDICATE_BY_NAME[n].rule(case)), None
        )
        if unsatisfied is None:
            out.append(Eligibility(gate.capability_id, "eligible"))
        else:
            out.append(Eligibility(gate.capability_id, "blocked", unsatisfied))
    return tuple(out)


def write_eligibility(case: CaseState) -> tuple[Eligibility, ...]:
    """Write `eligibility` through the ONLY lawful path for a derived field:
    `derive()` with a RULE. The determinism probe in WS3 evaluates the rule
    twice; a predicate that read a clock would be refused there."""
    return derive(case, "eligibility", derive_eligibility)


# --------------------------------------------------------------------------
# AC-4 — the import surface of lane2/ is a deliverable
# --------------------------------------------------------------------------

#: Top-level import roots any `lane2/*.py` module may name. Everything not
#: here fails `test_lane2_eligibility.py`. `langgraph` is the pinned runtime
#: (mechanics only, ADR-067-B §2.1); `sgsl` is reachable ONLY from the
#: semantic boundary (AC-2 — enforced separately in test_lane2_boundary.py).
#: The stdlib is admitted by name via `sys.stdlib_module_names` in the test,
#: so this tuple lists only the NON-stdlib roots.
ALLOWED_IMPORT_ROOTS: frozenset[str] = frozenset({"lane2", "sgsl", "langgraph"})

#: Model clients that must be ABSENT from the coordination package. Named so
#: the test asserts their absence explicitly, not only by allowlist
#: omission — a reader of the test sees what AC-4 is actually about.
MODEL_CLIENT_ROOTS: frozenset[str] = frozenset(
    {
        "anthropic",
        "openai",
        "langchain",
        "langchain_core",
        "langchain_anthropic",
        "langchain_openai",
        "langchain_community",
        "google",
        "vertexai",
        "cohere",
        "mistralai",
        "litellm",
        "transformers",
        "ollama",
        "boto3",
        "requests",
        "httpx",
    }
)
