Audit verdict: Strong architecture, but not build-ready yet

The EXEC is well aligned with ADR-066 and the revised PRD: existing mechanics are consumed rather than duplicated, evaluate_seam is checking-only, transport stays in-process, Gate H9 is human-only, and the workstreams are correctly framed as exposure/normalization rather than a new reasoning engine.

I see three blocking execution defects and several smaller corrections.

🔴 P0-1 — The Python import gate is probably invalid for the repository layout

The spec creates:

tools/organism-graph/sgsl/

but the smoke gate runs:

python -c "import tools.organism_graph.sgsl.service ..."

The existing codebase is described throughout the spec/baseline as living under tools/organism-graph/ and using local imports such as from load_graph import load_graph. A directory named organism-graph cannot be imported as organism_graph merely by replacing - with _.

Unless there is an unmentioned package shim, that gate fails before testing SGSL itself.

The likely contained solution is:

PYTHONPATH=tools/organism-graph \
python -c "import sgsl.service as s; import sgsl.contract as c"

with SGSL importing the existing sibling modules through the same established module-path posture.

This needs to be resolved explicitly in DEC-095-1 because packaging without changing the existing five modules is one of the main feature constraints.

🔴 P0-2 — WS7 conflates the contract schema with a serialized contract instance

WS7 says it will define dataclasses and canonical result serialization:

yaml.safe_dump(dataclasses.asdict(result), ...)

and then write:

SEMANTIC-MEDIATION-SCHEMA-v0.candidate.yaml

Gate H9 subsequently ratifies those exact bytes as the authoritative schema.

Those are different artifacts.

A serialized SemanticMediationResult demonstrates:

one contract instance

whereas a schema defines:

allowed types
required fields
enums
nullability
collection shapes
additional-field behavior
constraints

This must be decided before build because H9 otherwise risks ratifying an exemplar while calling it a schema.

The clean shape is likely:

contract.py
    → runtime typed model

SEMANTIC-MEDIATION-SCHEMA-v0.candidate.yaml
    → actual machine-validation schema

examples/
    → serialized canonical e3 results

Then WS8 validates instances against the candidate schema before H9 ratifies the schema.

🔴 P0-3 — AC-10's before/after containment proof is defined but not actually scheduled

The EXEC defines an existing-module-containment gate requiring hashes:

“Run once BEFORE WS1 starts and once again at WS8.”

But no execution phase actually invokes that gate before WS1. Phase 1 lists only script-test.

Once WS1 has started, the original baseline is gone unless independently recorded.

Add a genuine preflight:

Phase 0
   ↓
capture five-module hashes
capture requirements hash/diff baseline
   ↓
WS1...
   ↓
WS8
   ↓
compare against Phase-0 baseline

The same applies, less critically, to no-new-dependencies: it is defined but not attached to an execution phase.

🟠 C1 — Optional trace_authority cannot be added after WS8 without rerunning parity

The spec says optional trace_authority may be inserted between WS8 and Gate H9. But WS8 is the full parity proof. Adding code afterward changes the candidate implementation after it was proven.

Either:

omit trace_authority from v0 entirely, which I prefer; or
insert it before WS8, then prove the final code state.

Never modify the implementation between parity proof and contract ratification.

🟠 C2 — claim_id still needs namespace disambiguation

The identity-by-position defect is fixed, but WS3 allows one string namespace containing:

finding_id
rule_id
control_id
invariant_id
edge_id

Potential collisions are now semantic rather than positional.

A tiny normalization solves it:

invariant:inv-one-theo-authority
edge:e3
control:...
rule:...
finding:...

or make claim_type and claim_id separate typed fields.

This doesn't require an identity subsystem; it simply makes lookup deterministic.

🟠 C3 — Parallelism contradicts DEC-095-1 and introduces unnecessary merge risk

DEC-095-1 says:

“Strictly sequential dependency chain (WS1→WS2→...→WS8)”

but Phases 3 and 4 parallelize WS3/WS4 and WS5/WS6. Both pairs modify contract.py, and WS5/WS6 both modify service.py.

For such a small bounded feature, the concurrency buys almost nothing while creating agent merge ambiguity.

I'd simply execute:

WS1 → WS2 → WS3 → WS4 → WS5 → WS6 → WS7 → WS8

That also matches the stated decision.

🟡 C4 — AC-1a does not exist in PRD-095

WS2 and WS7 trace to AC-1a, but the approved PRD has AC-1 through AC-12 and no AC-1a.

Map those references to the actual criteria—principally AC-8 plus AC-1 where parity is relevant.

🟡 C5 — Human gates should not look dispatchable

GATE_H9 and WS_EFFICACY both declare:

executor: general-purpose
executor_type: task-agent

while their own descriptions correctly insist they are human acts.

Even if decision-approved ultimately stops automation, the metadata is unnecessarily ambiguous. If the EXEC format permits it, represent them explicitly as human/manual gates. At minimum, do not assign an implementation task-agent as their executor.

The underlying build design is otherwise good

The core implementation sequence is now appropriately small:

existing machinery
      ↓
WS1 query exposure
WS2 checking exposure
WS3 evidence addressing
WS4 provenance typing
WS5 identity normalization
WS6 uncertainty typing
      ↓
WS7 contract
      ↓
WS8 parity
      ↓
H9 human ratification
      ↓
efficacy review

And importantly, there is no conceptual drift back toward building a semantic engine. ADR-066 is being respected throughout.

Disposition

EXEC-095: CHANGES REQUIRED — execution mechanics only, no architectural redesign.