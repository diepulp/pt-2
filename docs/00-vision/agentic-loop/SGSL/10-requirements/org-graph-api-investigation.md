Org-Graph Programmatic API Reality Investigation

Purpose: Establish the actual callable architecture of the existing Org Graph + Steward implementation before SGSL enters the feature pipeline.

Primary question:

What programmatic semantic capability already exists, where does it live, who consumes it, and what—if anything—must SGSL actually add?

The investigation must begin from implementation reality, not from the proposed query_governance / evaluate_seam / get_evidence abstraction.

Investigation scope

Inspect the complete execution path:

constitutional artifacts / graph source
              ↓
       graph construction
              ↓
       Python graph API
              ↓
      ┌───────┴────────┐
      ▼                ▼
     CLI            Steward
                       ↓
                 ruling/report

For every layer, establish:

Module topology — packages, modules, entry points, imports, dependencies.
Callable API surface — public functions/classes/methods and their signatures.
Current consumers — CLI, Steward, tests, scripts, or other callers.
Input/output contracts — parameters, return types/shapes, exceptions and failure states.
Traversal capabilities — which graph operations are already semantically packaged versus raw graph operations.
Evidence behavior — whether functions already return paths, source references, traversal evidence, provenance, or related structures.
Governance semantics — where authority, lifecycle, admissibility, seam evaluation, human-decision rules, etc. are actually applied.
Steward contribution — determine precisely what steward_report adds beyond the graph API: new reasoning, aggregation, policy evaluation, formatting, prose rendering, or some combination.
CLI contribution — establish whether CLI commands are thin wrappers over reusable Python functions or contain behavior unavailable programmatically.
Test-defined contracts — identify behavior that may be more accurately specified by tests than documentation.
Critical constraint

Do not begin by looking for implementations of the proposed SGSL names.

Do not ask:

Where is query_governance()?
Where is evaluate_seam()?

Ask:

What can the system already answer?
Through what callable?
Using what evidence?
Under what semantic rules?

Only after the inventory exists should current capabilities be mapped onto proposed SGSL concepts.

Required capability classification

Every SGSL requirement should then receive exactly one disposition:

Classification	Meaning
RETAIN	Existing API already provides the capability adequately.
ADAPT	Capability exists but its contract/exposure needs semantic hardening.
EXTRACT	Capability exists but is trapped inside CLI/Steward/report composition.
COMPOSE	Desired capability already exists through composition of multiple current primitives.
NEW	No implementation currently provides the required semantics.
DEFER	Proposed capability is unnecessary for the e3 proof.

I would add COMPOSE to our earlier taxonomy. It is important because otherwise we could mistakenly build a new function for something already obtainable by safely composing existing graph operations.

Required evidence

Every inventory claim should cite implementation evidence:

capability: authority traversal
implementation:
  module: ...
  symbol: ...
  lines: ...
consumers:
  - ...
tests:
  - ...
input_contract: ...
output_contract: ...
semantic_behavior: ...

No inference from filenames or architecture documents should count as proof of implementation reality.

Required deliverables

The investigation should produce two artifacts.

1. ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md

Pure current-state description:

What exists?
Where?
What does it do?
Who calls it?
What does it return?
What semantics does it enforce?

No proposed redesign.

2. SGSL-CAPABILITY-GAP-MAP.md

Only after the baseline is complete:

SGSL requirement
       ↓
existing implementation evidence
       ↓
RETAIN / ADAPT / EXTRACT /
COMPOSE / NEW / DEFER
       ↓
justification

This second artifact should answer the consequential question:

How much SGSL implementation is actually new?

Explicit anti-drift rules

The investigation must not:

refactor code;
rename modules;
introduce SGSL packages;
add MCP;
change graph schemas;
migrate graph technology;
redesign existing APIs merely because they differ from the provisional SGSL vocabulary;
assume Steward prose is the only usable output;
treat undocumented functionality as absent;
treat CLI accessibility as evidence that no Python API exists;
generalize beyond the current e3 proof requirement.

And critically:

The proposed SGSL architecture is a hypothesis to test against implementation reality, not the lens through which implementation reality must be forced.

Decision gate

At completion, there should be a short adjudication with one of roughly three outcomes:

A — API ALREADY SUBSTANTIALLY EXISTS

Org Graph API
      ↓
minor semantic hardening
      ↓
SGSL contract

→ Lane 1 becomes mostly formalization/exposure.


B — CAPABILITIES EXIST BUT ARE SCATTERED

Org Graph API + Steward internals + CLI
              ↓
       extraction/composition
              ↓
             SGSL

→ Lane 1 becomes controlled consolidation.


C — GRAPH API IS MOSTLY MECHANICAL

Org Graph API
      ↓
raw traversal/evidence
      ↓
[missing semantic layer]
      ↓
Steward prose

→ SGSL remains a substantive new layer.

There may naturally be a hybrid, but this framing forces the investigation to determine where the actual missing layer begins.