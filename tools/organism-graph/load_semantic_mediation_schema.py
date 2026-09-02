"""load_semantic_mediation_schema.py — infrastructure adapter for acquiring
the ratified `SEMANTIC-MEDIATION-SCHEMA-v0.yaml` contract.

Added by DEC-096-13 (EXEC-096), which corrects a layering defect WS2's first
implementation introduced: `sgsl/assembler.py` opened this schema file
directly, making it the FIRST `sgsl/*.py` module to perform filesystem I/O.
Every Lane 1 SGSL module is pure in-memory semantic computation and acquires
its artifacts through a top-level infrastructure sibling instead —
`sgsl/service.py` gets its graph via `from load_graph import load_graph`,
never by opening the sidecar itself, and `test_sgsl_parity.py`'s own AC-8
import allowlist ratifies exactly that posture by listing `load_graph` as a
permitted import for `service.py`.

This module is the schema-side counterpart of `load_graph.py`:

    filesystem  ->  load_graph.py                    ->  MultiDiGraph        ->  SGSL
    filesystem  ->  load_semantic_mediation_schema.py ->  Draft202012Validator ->  SGSL

The boundary it preserves is `SGSL semantic computation` != `artifact
acquisition`. That distinction is worth holding before Lane 2 begins
consuming SGSL (directive §9): a Lane 2 caller should never trigger a
semantic call whose implementation quietly reaches into repository paths of
its own devising.

Reuse posture (DEC-096-13's own "check for an existing utility first"
requirement): the YAML read itself is NOT reimplemented here — this module
delegates to `validate_graph.load_yaml`, the same loader `load_graph.py`,
`steward_report.py`, `run_golden.py`, and `test_governance_binding.py`
already share. Verified behaviourally identical to the `yaml.safe_load` the
first WS2 implementation used: both parse this schema to an equal dict (its
`_StrDatesLoader` differs from `safe_load` only on unquoted date-shaped
scalars, of which this schema has none). The only genuinely new facts here
are the path constant and the compiled-validator construction, neither of
which has an existing home: `validate_graph.DELIVERABLES_DIR` points at the
`agentic-harness/40-deliverables/` tree, while this schema lives under the
separate `SGSL/40-deliverables/` tree, and both `validate_graph.py` and
`steward_report.py` (where such a constant would otherwise belong) are
containment-frozen for this build (EXEC-096 DEC-096-1 / DEC-096-10).

The fail-closed posture on a missing schema file mirrors
`steward_report.py`'s own precedent for the sibling ratified contract
(`if not RULING_SCHEMA_PATH.is_file(): raise StewardReportError(...)`).
"""

from __future__ import annotations

from typing import Any

from jsonschema import Draft202012Validator

from validate_graph import REPO_ROOT, load_yaml

# The SGSL deliverables tree — deliberately NOT `validate_graph.DELIVERABLES_DIR`,
# which resolves to the agentic-harness tree that holds the organism schema and
# the graph sidecar. The two 40-deliverables/ directories are siblings under
# docs/00-vision/agentic-loop/, not the same directory.
SGSL_DELIVERABLES_DIR = (
    REPO_ROOT / "docs" / "00-vision" / "agentic-loop" / "SGSL" / "40-deliverables"
)

# The RATIFIED contract (Gate H9 + re-ratification), never the `candidate/`
# copy `test_sgsl_parity.py` validates WS7's two example instances against.
SEMANTIC_MEDIATION_SCHEMA_PATH = (
    SGSL_DELIVERABLES_DIR / "SEMANTIC-MEDIATION-SCHEMA-v0.yaml"
)

# Exported so a consumer can NAME the contract in an error message without
# importing its PATH — the whole point of this adapter is that SGSL modules
# know the contract's identity, never its location on disk. Deliberately a
# literal rather than `SEMANTIC_MEDIATION_SCHEMA_PATH.name` (which would be a
# path read, however small) and deliberately not the schema's own `$id`: the
# ratified file's `$id` still reads "SEMANTIC-MEDIATION-SCHEMA-v0.candidate",
# a pre-existing artifact-hygiene discrepancy this build is not authorized to
# edit (EXEC-096 lists the schema as a never-edited external dependency) and
# which would misreport the ratified contract as a candidate one.
SEMANTIC_MEDIATION_SCHEMA_NAME = "SEMANTIC-MEDIATION-SCHEMA-v0.yaml"


class SemanticMediationSchemaError(RuntimeError):
    """The ratified semantic-mediation schema could not be acquired — it is
    absent from the deliverables tree. Fail-closed rather than validating
    against nothing, mirroring `steward_report.py`'s identical precedent for
    the sibling `STEWARD-RULING-SCHEMA-v0.yaml` contract.
    """


def load_semantic_mediation_schema() -> dict[str, Any]:
    """Return the ratified `SEMANTIC-MEDIATION-SCHEMA-v0` as a plain dict.

    Not cached: this mirrors `steward_report.py`'s own per-call
    `load_yaml(RULING_SCHEMA_PATH)` and keeps the module free of mutable
    global state, so a test may repoint `SEMANTIC_MEDIATION_SCHEMA_PATH`
    without a stale cache defeating it.
    """
    if not SEMANTIC_MEDIATION_SCHEMA_PATH.is_file():
        raise SemanticMediationSchemaError(
            f"ratified semantic-mediation schema not found: "
            f"{SEMANTIC_MEDIATION_SCHEMA_PATH}"
        )
    return load_yaml(SEMANTIC_MEDIATION_SCHEMA_PATH)


def semantic_mediation_validator() -> Draft202012Validator:
    """Return a `Draft202012Validator` compiled over the ratified schema.

    This is the object SGSL consumes. Compiling the validator is artifact
    acquisition — the schema-side analogue of `load_graph()` returning a
    `MultiDiGraph` rather than a path — so it belongs on this side of the
    boundary. What stays on the SGSL side is the REQUIREMENT to validate
    before returning a result, which is a semantic obligation
    (directive §5 item 9 / DEC-096-7), not an acquisition concern.
    """
    return Draft202012Validator(load_semantic_mediation_schema())
