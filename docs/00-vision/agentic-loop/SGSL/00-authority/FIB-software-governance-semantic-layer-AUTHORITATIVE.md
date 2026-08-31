# FIB — Software Governance Semantic Layer (SGSL, Lane 1)

**Feature class:** Agentic harness improvement / governance infrastructure — *interface-boundary and contract-surface extension*
**Status:** **Accepted/Ratified — Corrected 2026-08-29**

> ### Correction notice (does not reopen ratification)
>
> This FIB's implementation-reality assumptions were corrected 2026-08-29 by `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md`, following the Org-Graph Programmatic API Baseline investigation (`ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md`) and the SGSL Capability Gap Map (`SGSL-CAPABILITY-GAP-MAP.md`; all three under `docs/00-vision/agentic-loop/SGSL/40-deliverables/` and `00-authority/`). The correction narrows the Lane 1 starting assumption from *"build a new semantic service layer over the Org Graph"* to **"extract, normalize, document, and semantically harden the already-existing Org Graph / Steward programmatic capability, adding only gaps demonstrated by the implementation baseline."** It does **not** reopen §13, does **not** widen scope past `e3`, and does **not** touch the invariant, the Authority Firewall, the `e3` exemplar boundary, or this FIB's own ratification date and adjudication below — it corrects the *shape* of the work §7 licenses, not the licence itself. Passages below marked **[CORRECTED]** carry the amended text, each with a pointer back to the correction document's own section. Original ratification stands unchanged.
>
> ### Adjudication (why this cannot enter through §16 or §13, and cannot self-authorize)
>
> Both prior FIBs establish the same standing rule, byte-consistent: a FIB is required whenever a proposal (a) redefines root scope, (b) reopens or introduces a frozen contract, or (c) admits a new fact class or architectural stratum — and none of the three may be self-authorized by an agent or by this authority skill. This direction trips more than one of those tests, and it is admissible through **neither** existing gate:
>
> - **Not a base-arc FIB §16 item.** §16's deferred list is CI enforcement gates, an MCP server / GitNexus overlay + drift detection, canon-register re-keying, LinkML graduation, temporal query tooling, worker-graph generation, and NL/RAG request→node inference (deleted, not deferred). "Wrap the Steward in a programmatically-invocable semantic API with its own request/response contract" is not on that list, and it is not merely the mechanical `queries.py` wiring the base arc already delivered — it is a new public interface with a new provisional contract name (`semantic_mediation`, directive-revised §8).
> - **Not a governance-retrofit FIB §13 item.** §13's deferred list is: widening past the single `e3` exemplar; a general multi-fracture validator; a CI/at-merge governance gate; drift detection; the durable governance ledger; and ratifying an `authoritative_site`. This direction does not propose widening exemplar scope (directive §6, item 6 of the redaction clarifications explicitly holds `e3` as the v0 boundary) — so §13's *governance-scope* axis is untouched. But §13 was never scoped to cover an *interface/access* axis at all, so it cannot license one either.
> - **It redefines root scope.** The base FIB scoped the deliverable as *a Steward that emits a ruling via CLI + skill consumption* (FIB-constitutional-graph-steward §4, §12). This direction proposes retiring "Steward" as the target abstraction and replacing it with a semantic service exposing `query_governance` / `evaluate_seam` / `get_evidence` (and optionally `trace_authority` / `check_conformance`) as a stable, transport-neutral API family. That is a scope-defining act about *what the deliverable is*, not an implementation detail inside an established envelope — exactly the class of decision both precedent FIBs reserve for a FIB, never a PRD.
> - **It proposes a new frozen contract.** The live `steward_ruling` schema is v0.1.0, re-frozen by ADR-064 as a constitutional act. This direction does not amend that schema — it proposes a **second, new** machine-readable request/response contract (provisionally `semantic_mediation`) sitting in front of it. Freezing a new constitutional-adjacent contract is the same class of act as re-freezing an existing one (retrofit FIB §1, §6): a FIB-and-human act, not a build-time decision.
>
> **What this FIB is, given that adjudication:** an independent, third program in this arc — **consuming** the proven substrate of both prior arcs without amending, superseding, deprecating, or renaming either. It sits beside `FIB-org-graph-governance-retrofit` the way that FIB sits beside the base FIB: proven output in, new bounded envelope out. Ratification of this FIB licenses **only** the v0 boundary in §7; it ratifies no rename of any existing skill, schema, or artifact (§14), and no Lane 2/3 capability (§13).

**Relationship to the prior FIBs:** **Consumes the proven substrate of both; supersedes neither.**
- `FIB-constitutional-graph-steward` (base arc) — Phases 0–4 gate-passed 2026-07-09; proved one *admission* ruling; §16 opened and was consumed once, by the retrofit.
- `FIB-org-graph-governance-retrofit` (PRD-094/EXEC-094) — ratified 2026-08-12, complete 2026-08-13; proved one *governance* ruling over `e3`; re-froze the ruling contract to v0.1.0 (ADR-064) and the observed-vs-ratified firewall (ADR-065); §13 is its own live gate.

This FIB does not reopen either arc's proof, does not touch the v0.1.0 `steward_ruling` schema, and does not widen governance coverage past `e3`. It treats both terminal rulings (`steward-ruling-loyalty-accrual-final-v0.yaml`, `steward-ruling-loyalty-accrual-governance-v0.yaml`) as the fixed regression target its own v0 must reproduce (§9, P1).

**Date:** 2026-08-17
**Authored via:** `agentic-harness-authority` (the teacher/boundary-keeper skill), consolidating three directive artifacts in `docs/00-vision/agentic-loop/SGSL/`:
- `LANE-1-SOFTWARE-GOVERNANCE-SEMANTIC-LAYER-DIRECTIVE-REVISED.md` — the corrected architectural identity, the 3-lane progression (§13), the required capability surface (§7), and the contract direction (§8).
- `LANE-1-ONTOLOGY-SEMANTIC-LAYER-REFERENCE-ARCHITECTURE.md` — the pattern survey, the 5-component architectural separation, the request/response sketches, the seven anti-patterns (AP-L1-01…07), the Lane 1/Lane 2 boundary (§18), the minimal v0 slice (§19), and the six proof obligations (§20).
- `LANE-1-ONTOLOGY-SDK-REUSE-ANTI-REINVENTION-ADDENDUM.md` — the OSDK reuse guardrail and its five-point implementation gate.
- `LANE-1-PALANTIR-OSDK-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md` — classified OSDK/OMCP reuse patterns, including curated allowlists, bounded traversal, validate-before-execute, typed result contracts, and SHACL-derived finding-schema corrections.
- `LANE-1-NEO4J-SEMANTIC-LAYER-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md` — complementary semantic-layer research, including context-projection discipline, evidence normalization, the second independent precedent for per-finding subject binding, and negative precedents reinforcing the Authority Firewall.

---

## 1. Why this FIB exists (and why neither existing gate, nor a PRD, can carry it)

The base arc proved a Steward that can be *consulted*: a CLI emits a mechanical ruling, a skill reasons over the judgment fields, a human accepts the result. The retrofit proved the same consumer can carry *governance* facts — decision lifecycle, control coverage, ratified authority — without becoming the authority itself. Both rulings are useful, and both are **trapped behind a reporting surface** (reference-architecture §2): another agent cannot query governance state on demand, request evidence for a claim, ask for a seam evaluation, or invoke the capability repeatedly inside a larger workflow without re-running the CLI and re-parsing prose.

That is a real, named gap, and it is architecturally distinct from both prior gaps:

- the base arc's gap was *no organism-level model existed at all*;
- the retrofit's gap was *the model could not represent ratified decisions, control coverage, or authority sites*;
- **this gap is that the proven model has no stable, bounded, machine-consumable interface** — every consumer must re-derive meaning from CLI stdout or prose.

Closing an interface gap by wrapping an existing capability in a new public contract is architecturally the same class of act as the retrofit's contract re-freeze: it changes what other agents may *rely on* going forward, and a reliance surface that turns out wrong is exactly as hard to unwind as a schema. The adjudication above is the formal version of this: scope, contract, and stratum are all in play, so a FIB — and only a FIB — can admit it. The build itself, per both precedents' own discipline, is deliberately contained: v0 is **one thin service wrapper, three-to-five bounded operations, one parity proof against the two existing terminal rulings** (§7, §9). No durable interface platform is a v0 prerequisite.

---

## 2. Problem

Other agents in the harness — and any future coordination layer — cannot today:

- query governance state on demand without shelling out to `steward_report.py` and parsing terminal output;
- request the evidence behind a specific claim in isolation;
- ask for a seam evaluation as a discrete, retryable operation;
- challenge a ruling with newly admitted evidence and get a re-evaluation;
- inspect why a result was reached through a stable machine contract rather than prose;
- use a ruling as typed execution state inside a larger workflow;
- invoke any of this repeatedly without re-running the full CLI each time.

None of this is a governance-coverage gap (the retrofit closed that, for `e3`). It is an **access-surface** gap: the symbolic substrate is sound; the interface around it is not yet a contract, only a report.

---

## 3. Direction — the Software Governance Semantic Layer

Evolve the *interface* around the proven Steward substrate into a **Software Governance Semantic Layer (SGSL)**: a bounded, mostly-symbolic, deterministic semantic service that mediates between a software-governance agent's request and the constitutional/org graph, exposing governed concepts rather than raw graph mechanics.

```text
software-governance agent
        │
        │ semantic request
        ▼
SOFTWARE GOVERNANCE SEMANTIC LAYER (Lane 1)
        │
   ┌────┼────┐
   ▼    ▼    ▼
 Query Evaluate Evidence
        │
        ▼
constitutional / org graph
+ deterministic governance rules (ADR-064/065-frozen)
+ admitted implementation evidence
```

> **[CORRECTED — implementation-reality basis, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §1, §6.1].** "Evolve the interface" means extract, normalize, and harden what already exists in `tools/organism-graph/` (`queries.py`, `steward_report.py`, `validate_governance.py`) behind a documented semantic boundary — not construct a new semantic engine. The implementation-reality investigation established that Query, Evaluate (checking direction), and Evidence-adjacent capability already exist as tested, deterministic Python machinery; SGSL's v0 work is overwhelmingly RETAIN/ADAPT/EXTRACT/COMPOSE against that machinery, not NEW construction (`SGSL-CAPABILITY-GAP-MAP.md` §4). Do not rewrite working graph/query/ruling machinery merely to create a new `sgsl` implementation identity. See §5.1a below for the corrected `evaluate_seam` boundary this implies.

Lane 1 is not a larger reviewer and not an autonomous architect. It is the boundary through which a bounded governance question becomes a typed, evidence-bearing result — nothing upstream of "what does the constitution say" and nothing downstream of "who should act on it."

**The three-lane progression is adopted as the governing sequencing rule for all future work in this direction** (directive-revised §13; reference-architecture §18):

```text
Lane 1 — meaning        Software Governance Semantic Layer   ← this FIB, v0 only
Lane 2 — coordination    capability selection / ordering      ← §13, gated
Lane 3 — execution       minimal execution graph               ← §13, gated
```

> **Meaning before coordination before execution.** This FIB builds Lane 1 only. It does not build a scheduler, an orchestrator, or an execution graph, and no capability that smells like Lane 2/3 may be justified by anything in this document.

The Steward-style ruling becomes **one consumer of the SGSL**, not the architectural substrate itself. `steward_report.py` and the `constitutional-graph-steward` worker skill are not renamed, deprecated, or replaced by this FIB (§14) — the SGSL wraps them.

---

## 4. The non-negotiable invariant (carried byte-consistent, plus the SGSL's own boundary maxim)

The four-line invariant from both prior FIBs is unchanged and remains authoritative:

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```

This FIB adds the SGSL's own boundary maxim, which is a restatement of the same invariant at the interface layer (directive-revised §16, §25 of reference-architecture):

```text
The SGSL resolves meaning for execution; it does not execute, and it does not own the meaning it resolves.

Agents reason over governed software meaning through the SGSL;
they do not infer governance directly from raw graph topology.
```

Supporting invariants, carried from the reference architecture (§25):

```text
ontology is not execution
topology is not authority
observation is not ratification
machine-readable is not permission to mutate
semantic routing is not orchestration
```

Any capability that would let the SGSL ratify authority, mutate the graph, schedule an agent, or treat `next_capability` as an execution instruction breaks this invariant and is the finding.

---

## 5. Capability surface — Query / Evaluate / Evidence, and the reuse-vs-build firewall

### 5.1 The three v0 capability families (directive-revised §"Redaction Clarifications" item 2, reference-architecture §9)

```python
query_governance(subject, scope=None)      # what is known under current governance?
evaluate_seam(seam_id, evidence_refs=None) # what follows under current rules?
get_evidence(claim_id=None, seam_id=None)  # what inspectable support exists?
```

Optional, only if trivial to add without new machinery: `trace_authority(subject)`, `check_conformance(subject, implementation_ref=None)`.

**Anti-pattern, explicitly rejected (AP-L1-01):** exposing `graph.nodes`, `graph.edges`, `nx.descendants(...)`, or any raw `MultiDiGraph` traversal as the public contract. Consumers reason over governed concepts, never over topology.

> **[CORRECTED — classification requirement, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §7].** These three names are contract-level capabilities, not mandates to create three new engines or duplicate existing callables. For each operation, the PRD/EXEC must classify implementation as `RETAIN / ADAPT / EXTRACT / COMPOSE / NEW / DEFER` (definitions: `SGSL-CAPABILITY-GAP-MAP.md` §0), preferring the smallest justified delta. The existence of a new public semantic name does not imply a new internal implementation. `SGSL-CAPABILITY-GAP-MAP.md` §1's per-operation dispositions — `query_governance`: EXTRACT with a COMPOSE component; `evaluate_seam` checking direction: RETAIN (see §5.1a for the generating direction); `get_evidence`: NEW plumbing over an already-mature evidence model; `trace_authority`: COMPOSE; `check_conformance`: NEW — are the PRD/EXEC's starting classification, not a fresh exercise it re-derives.

### 5.1a `evaluate_seam` — corrected boundary [CORRECTED]

For Lane 1 v0: **`evaluate_seam` evaluates a seam against deterministic governance constraints and returns what follows mechanically from current authority, evidence, and rules. It does not select among governance-permitted alternatives.** A conforming evaluation may determine authority state, observation state, constraint findings, violations, the permitted SDLC route *set*, the required SDLC artifact, human-decision triggers, supporting evidence, derivation provenance, and governed uncertainty. It must not independently determine the preferred lawful route, the final remediation choice, a new policy judgment, or a human-owned architectural decision.

This is not a restriction invented by the correction — it resolves a tension the base arc had already frozen. `FIB-constitutional-graph-steward` §10 holds that route *selection* "must not be preordained by any PRD or EXEC" because it is judgment reserved to the Steward worker skill / a human, never the graph. `derive_permitted_sdlc_routes` and `derive_human_decision_triggers` already compute the permitted set and escalation triggers deterministically, with no LLM involved (`ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md` §4.3) — that is `evaluate_seam`'s checking direction, and it already exists (RETAIN). Selecting **one** member of that set, with a reason, remains exclusively the `constitutional-graph-steward` worker skill's job (its `SKILL.md` §3a), never SGSL's. A deterministic selector would either collide with FIB §10's invariant or require narrowing `evaluate_seam` to exactly what is already mechanical — this FIB adopts that narrower reading as its v0 boundary (`FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §3, §11). Any expansion of this boundary is itself a constitutional-identity-adjacent question and requires explicit human ratification (see §11 below), never inference from this FIB's illustrative language.

### 5.2 The represent/decide-style firewall, restated for an interface layer

The retrofit FIB's firewall was "the graph represents and detects; it never decides." The SGSL's is the interface-layer analogue: **the SGSL answers and evaluates; it never routes execution or ratifies authority.**

- **Allowed:** answer `query_governance`/`evaluate_seam`/`get_evidence` from the frozen `e3` governance binding and the live v0.1.0 ruling contract; return `next_capability` as **advisory semantic routing information**, never as a scheduled action (reference-architecture §9.3; directive-revised §"Redaction Clarifications" item 4).
- **Forbidden:** select or schedule a downstream agent/skill; checkpoint or manage a multi-step case; treat `next_capability` as anything but a label a Lane 2 (future, gated) coordinator may read.

### 5.3 The ontology-SDK reuse-vs-build firewall

The anti-reinvention gate has now been researched and classified.

Palantir OSDK / Ontology MCP and Neo4j semantic-layer tooling establish sufficient precedent for the generic plumbing layer. The build path therefore presumes reuse or adaptation of established patterns unless the PRD/EXEC records a concrete reason not to.

**Generic ontology-access concerns with established precedent:**

- typed request/response contracts;
- curated capability allowlists;
- bounded traversal with fail-loud behavior;
- ontology/storage abstraction behind a stable semantic surface;
- structured validate/evaluate results;
- raw-driver/result normalization before agent exposure;
- stable, named semantic functions rather than raw graph/query-language access.

**SGSL-specific concerns that remain bespoke:**

- observation status versus authority status;
- the Authority Firewall;
- ADR lifecycle interpretation;
- governed seam evaluation;
- runtime governed-uncertainty states such as `contested`, `insufficient_evidence`, and `unsupported_scope`;
- zero automatic promotion of inferred observations into constitutional authority.

**Required implementation posture:**

> Build only the software-governance semantics that are specific to SGSL. Reuse or adapt established ontology-access patterns for the plumbing beneath them.

Palantir OSDK remains a required architectural reference, not a runtime dependency. Neo4j is a complementary semantic-layer reference, not a substrate-selection decision.

The eventual PRD/EXEC must identify any proposed bespoke generic ontology-access machinery and justify why an established pattern is insufficient. The burden of justification belongs to the bespoke implementation.

### 5.3a Internal anti-reinvention gate [CORRECTED]

The anti-reinvention rule is extended from external architecture (the OSDK/Neo4j gate above) to the repository itself. Before introducing any new SGSL component, the PRD/EXEC must answer, per capability: (1) does this already exist in the Org Graph API (`queries.py`)? (2) does it already exist in the Steward's deterministic backend (`steward_report.py`, `validate_governance.py`)? (3) can it be safely composed from existing tested primitives? (4) is it trapped only behind CLI/report presentation? (5) is the proposed work semantic hardening, or actual new semantics? A new implementation is justified only once those five questions are answered in the negative or found insufficient (`FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §8). **Do not reinvent our own architecture because its existing programmatic surface was undocumented.**

---

## 6. The v0 semantic contract — authoritative FIB direction, schema still PRD-frozen

This FIB freezes the **semantic obligations** of the v0 contract but does not freeze its final serialized schema. The PRD/EXEC may choose exact field names and nesting only if the obligations below remain intact.

### 6.1 Required operation families

The v0 public surface is explicitly curated and allowlisted:

```python
query_governance(subject, scope=None)
evaluate_seam(seam_id, evidence_refs=None)
get_evidence(claim_id=None, seam_id=None)
```

Optional only if they require no new semantic machinery:

```python
trace_authority(subject)
check_conformance(subject, implementation_ref=None)
```

No internal traversal, graph-driver operation, or relationship accessor is automatically promoted into the public surface.

> **[CORRECTED]** See §5.1 for the required `RETAIN/ADAPT/EXTRACT/COMPOSE/NEW/DEFER` classification and §5.1a for the corrected `evaluate_seam` boundary — both apply here unchanged; this section restates the same three operations, not a second requirement.

### 6.2 Required result separation

Every result must keep these concerns structurally distinct:

```text
subject / focus
governance state
authority state
findings
evidence
derivation provenance
boundary / limitations
human-decision requirement
advisory next capability
```

A machine-readable contract that collapses these into one prose field is non-conformant.

### 6.3 Per-finding subject binding — required

Every individual finding and evidence item must carry its own subject/source binding (`focus_ref` or equivalent), not rely solely on an envelope-level `subject`.

This is supported by two independent external precedents from unrelated lineages:

- W3C SHACL `sh:focusNode` per validation result;
- Neo4j GraphRAG `RetrieverResultItem` per-item source identity / metadata.

The exact field name is PRD-owned; the requirement is FIB-frozen.

### 6.4 Evidence support versus derivation provenance — distinct

The contract must distinguish:

```text
evidence_refs
    = which governed facts/artifacts support the conclusion

derivation
    = which deterministic semantic operation/rule produced the conclusion
```

`derivation` is a required PRD design decision and should be included unless implementation evidence shows unjustified complexity. If deferred, the PRD must explain how reproducibility and debugging remain adequate without it.

A conforming derivation record should be capable of identifying at least:

- semantic capability invoked;
- deterministic rule / constraint identifier;
- rule version or graph/ruleset version where available.

### 6.5 Rejected evidence remains auditable

A rejected, non-admissible, superseded, or non-conformant finding must retain its evidence trace. Rejection removes it from live authority; it does not erase the record of what was considered and why it was rejected.

### 6.6 Required authority fields

At minimum, the v0 contract must expose enough typed state that no consumer parses prose to determine:

```yaml
observation_status:
authority_status:
authoritative_site:
human_decision_required:
human_decision_reason:
```

Where authority is contested or absent, `authoritative_site` remains null. No popularity, traversal frequency, implementation prevalence, or historical usage metric may substitute for authority.

### 6.7 Runtime uncertainty taxonomy

The contract must model governed uncertainty explicitly rather than coercing every request into a binary result.

The PRD must provide typed equivalents of at least:

```text
conformant
non_conformant
contested
insufficient_evidence
unsupported_scope
invalid_request
internal_failure
```

Exact enum names may differ; semantic distinctions may not.

### 6.8 Advisory routing only

A `next_capability` or equivalent may identify the **kind of capability needed next**.

It must never schedule, invoke, or select the concrete downstream agent on its own.

This field is Lane 1 semantic output intended for a future Lane 2 consumer.

### 6.9 Provisional illustrative shape

```yaml
semantic_mediation:
  request:
    request_id:
    case_id:
    operation:
    subject:

  result:
    status:
    observation_status:
    authority_status:
    authoritative_site:
    human_decision_required:
    human_decision_reason:

  findings:
    - finding_id:
      focus_ref:
      rule_type:
      rule_id:
      severity:
      status:
      conclusion:
      evidence_refs: []
      derivation:
        capability:
        rule:
        rule_version:

  evidence:
    - evidence_id:
      focus_ref:
      kind:
      ref:
      value:

  boundary:
    limitations: []
    unsupported_scope: false

  next_capability:
    type:
```

This example is directional, not a frozen serialization contract.

> **[CORRECTED — existing structure takes precedence over this sketch, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §4, §5].** Where implementation discovery shows an existing, tested structure expresses a stronger semantic distinction, preserves more provenance, separates authority from judgment more rigorously, or already satisfies the obligation above, that existing structure SHALL be retained or adapted rather than replaced merely for schema uniformity. Two concrete instances the PRD/EXEC must honor: (1) the single `next_capability` field above must not collapse or replace the richer, already-proven three-way split — `permitted_sdlc_routes` (mechanical set) / `required_sdlc_artifact` (obligation) / `selected_route_reason` (judgment) — already live in `STEWARD-RULING-SCHEMA-v0.yaml`; `next_capability` may exist only as an additional advisory projection alongside that split, never in place of it (`SGSL-CAPABILITY-GAP-MAP.md` §2.7 shows the existing split is already more rigorous than this sketch's single field); (2) the single merged `result` block above must not collapse the existing, separately-typed `control_coverage` and `authority_site_facts` blocks (`SGSL-CAPABILITY-GAP-MAP.md` §2.1) into one object. The final SGSL contract is derived from both the semantic obligations frozen by §6 and the actual proven contracts identified by the implementation baseline — not from this sketch alone.

### 6.10 Transport neutrality

The SGSL semantic contract **SHALL** remain independent of invocation mechanism. Lane 1 v0 **SHALL** provide an in-process programmatic interface sufficient to prove `e3` semantic parity (§9). MCP, HTTP/RPC, CLI, or other exposure mechanisms are adapters over that contract and **SHALL** contain no independent governance semantics. MCP is the preferred candidate for subsequent agent-facing exposure but is not required for v0 acceptance.

---

## 7. Scope — SGSL v0 (in scope)

Directly adopted from reference-architecture §19 ("Minimal Lane 1 v0 Slice") and the six proof obligations of §20:

- rename and package the current Steward's *mechanical output path* behind the new semantic-layer identity — **the underlying `steward_report.py` / worker skill are wrapped, not renamed or deprecated** (§14);
- a stable semantic-service module exposing `query_governance`, `evaluate_seam`, `get_evidence` (required); `trace_authority`, `check_conformance` (optional only if trivial);
- machine-readable request/response schemas per §6 above, transport-neutral (no MCP server, no REST — a Python module is sufficient for v0, per §6.10);
- the existing `e3` governance evaluation preserved exactly — **no second seam, edge, or meaning**;
- the ADR-065 authority firewall preserved without modification;
- structured constraint findings with per-finding subject binding (`focus_ref` or equivalent);
- structured evidence items with per-item source binding;
- separation of supporting evidence from derivation provenance;
- retention of evidence for rejected / non-admissible outcomes;
- an explicit governed-uncertainty taxonomy including `unsupported_scope` and `insufficient_evidence`;
- an explicit `unsupported_scope` response for any request outside `e3`;
- deterministic tests proving **parity** with both existing terminal rulings (`…-final-v0.yaml` and `…-governance-v0.yaml`) — the same mechanical conclusions, reachable through the new interface;
- an adapter contract shape suitable for a *future*, separately-gated Lane 2 node to invoke — described, not built.

---

## 8. Out of scope

Everything already out of scope in **both** prior FIBs is unchanged and inherited (base FIB §16 in full; retrofit FIB §13 in full — see §13 below for the consolidated list). In addition, specific to this FIB:

- any MCP server, REST endpoint, or other transport binding (reference-architecture §19, "Deferred") — §6.10 names MCP as the preferred *future* adapter, but naming a preference is not building or opening one;
- generalized seam coverage beyond `e3`;
- any write capability — ratifying authority, mutating the graph, amending an ADR, creating governance facts from agent inference (reference-architecture §14, "Forbidden");
- automated graph ingestion or ontology-to-tools compilation (addendum §2 "generic ontology-access plumbing"; reference-architecture §7, explicitly not an entry-slice requirement);
- an LLM embedded inside the SGSL boundary — neural reasoning stays in the *consuming* agent; Lane 1 is symbolic and deterministic (directive-revised §3.1, reference-architecture AP-L1-05);
- direct agent-to-agent communication or any coordination/scheduling capability (Lane 2, §13);
- a repository-wide rename of `Steward` / `steward_ruling` terminology (§14);
- graph-database migration, RDF/OWL/SHACL-engine adoption, or any other storage-technology change (reference-architecture AP-L1-04, Pattern-Adoption-Matrix §22).

---

## 9. The exemplar pair and the six proof obligations

### 9.1 Exemplar pair (directive §6)

Lane 1 v0 must be proven against the smallest representative pair of request classes, not one happy path:

1. **Contested-authority request** — the existing `e3` RS→Loyalty accrual seam, where the correct SGSL output is `authority.status: contested`, `authoritative_site: null`, `human_decision_required: true` — matching the retrofit's governance ruling exactly.
2. **Settled-authority request** — a request the mechanical facts already resolve without reopening architecture, producing `admissible` or `admissible_with_containment` without unnecessary escalation.

> **Scope note (deliberate narrowing of directive §6):** directive §6's settled-authority suggestion reads as "one already-canonized... seam" — naturally a seam distinct from `e3`. This FIB narrows that to a settled-authority *governance question* asked of `e3` itself (§7: "no second seam, edge, or meaning"), not a second seam. The natural candidate is `e3`'s own **admission** dimension — already resolved by the base arc as `admit_with_containment` — which is settled and mechanically decidable independent of the *authority* dimension the retrofit found `contested`. Both exemplars therefore query the same seam along different governance axes (authority vs. admission), not two different seams. This narrowing is deliberate, and consistent with the exclusion — shared with the retrofit FIB — against widening past `e3` (§13).

### 9.2 Six proof obligations (reference-architecture §20, P1–P6)

| # | Obligation |
|---|---|
| P1 | **Semantic parity** — for the `e3` exemplar, the SGSL returns the same material governance conclusions as both existing terminal Steward rulings (schema-version note below). |
| P2 | **Machine consumability** — no downstream caller parses prose to get authority status, human-decision requirement, key findings, evidence references, or `next_capability`. |
| P3 | **Evidence traceability** — every blocking conclusion exposes structured supporting evidence; every finding/evidence item carries its own `focus_ref` or equivalent; rejected/non-admissible outcomes retain their evidence trace. |
| P4 | **Boundary preservation** — the API cannot ratify authority, mutate the graph, or widen supported governance coverage past `e3`. |
| P5 | **Storage abstraction** — a caller needs no `NetworkX`/`MultiDiGraph` knowledge. |
| P6 | **Repeatable invocation** — the same admitted graph state and evidence produce deterministic results across repeated calls. |

> **[CORRECTED — central proof reframed, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §10].** The central Lane 1 proof is no longer "can a new semantic layer be built over the Org Graph." It is: **can the already-proven Org Graph / Steward mechanical capability be exposed as a stable, bounded, machine-readable software-governance semantic contract without duplicating existing machinery, weakening the Authority Firewall, or crossing the existing judgment boundary?** P1–P6 below are unchanged as proof obligations; this reframing changes what counts as satisfying them well — a P1 pass achieved by extracting `build_ruling`'s existing envelope-assembly logic is preferred over one achieved by a parallel re-implementation.

The comparison against both existing terminal rulings (base-arc `…-final-v0.yaml`, EXEC-094 `…-governance-v0.yaml`) **is** the acceptance test — exactly as each prior arc's proof was its own reconciliation against a fixed oracle.

**Schema-version note:** the two oracle files are not the same contract version. `…-final-v0.yaml` conforms to the archived pre-refreeze v0.0 contract — it carries no governance tier at all (no `governing_decisions`, `control_coverage`, `authority_site_facts`, or `authoritative_site` field). `…-governance-v0.yaml` conforms to the live v0.1.0 contract (ADR-064), full governance tier present. P1 parity is therefore judged **per-oracle**, on the conclusions each version is structurally capable of expressing — not as a single byte-identical schema comparison across both. Full governance-tier parity (`authority_status`, `authoritative_site`, `human_decision_required`, and the rest of the v0.1.0 governance fields) is proven against `…-governance-v0.yaml`; the base-arc oracle proves only the pre-governance-tier admission facts it actually carries (`authority_status: contested`, `human_decision_required: true` are present in both and remain the cross-oracle comparison points). The eventual EXEC-SPEC's parity test must encode this per-oracle scoping explicitly rather than assume one shared schema.

---

## 10. Success criteria

- `query_governance`, `evaluate_seam`, `get_evidence` are callable, typed, and return the §6 contract shape (not prose) for the `e3` exemplar.
- The contested-authority exemplar routes to `human_decision_required: true` with **no owner invented** — reproducing the retrofit's `authoritative_site: null` result exactly.
- The settled-authority exemplar produces an admissible bounded result without unnecessary human escalation.
- Both exemplars share the identical contract shape (P2, P6).
- Every blocking conclusion in either exemplar's result cites structured evidence; every finding/evidence item is self-bound to its own subject/source; rejected/non-admissible outcomes retain their evidence trace (P3).
- The organism graph remains read-only throughout (P4); no coverage widens past `e3`; no `authoritative_site` is assigned.
- The OSDK reuse-vs-build gate (§5.3) is documented in the eventual PRD/EXEC before implementation architecture is frozen.
- No Lane 2/3 machinery (scheduler, orchestrator, execution graph, MCP server) is required to demonstrate any of the above (P2 restated, directive §12 item 10).

---

## 11. Human authority boundary

Unchanged from both prior FIBs, restated for this interface layer. The SGSL may classify ambiguity and evaluate against ratified facts. It may **not** resolve constitutional or governance ambiguity by invention, and it pauses or routes to a human when a request asks:

- which organ owns a meaning — including assigning an `authoritative_site` where none is ratified;
- whether a new fact class or contract exists — including whether `semantic_mediation` itself should formally supersede or alias `steward_ruling`;
- whether a field has active business semantics;
- whether one bounded context may write another's state;
- whether a Lane 2/3 capability should be opened (this FIB's own §13 gate).

**[CORRECTED — PRD decision required, judgment selection, `FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` §11].** One question is deliberately left open by this FIB and must be surfaced explicitly at PRD adjudication, not resolved implicitly through implementation convenience: *should SGSL ever select one answer from a set of governance-permitted alternatives, or must it permanently stop at deterministic constraint/evidence evaluation and escalate selection to a reasoning/human tier?* This FIB's v0 answer, per §5.1a, is conservative: **SGSL stops at deterministic evaluation.** Any expansion beyond that boundary is itself a constitutional-identity-adjacent question — it would alter an invariant already encoded in the existing architecture (`FIB-constitutional-graph-steward` §10) — and requires explicit human ratification, never inference from this FIB's illustrative language.

Ratifying this FIB licenses the §7 v0 boundary only. It does **not** ratify: any rename of existing schemas/skills/commands (§14); the final `semantic_mediation` schema (a separate act, parallel to ADR-064, §6); or any Lane 2/3 item (§13).

---

## 12. Guardrails

- **No corpus ingestion, no RAG, no embeddings.** Evidence remains repo paths; Read/Grep is the retrieval layer — unchanged from both prior arcs.
- **Not a search or topology engine.** No code-graph import, no function-level modeling (inherited AP-L1-04, AP-L1-07).
- **No prose wrapped in JSON.** Every material conclusion is a typed field, never one `analysis` string (AP-L1-02).
- **No raw Cypher/raw graph/query-language exposure.** Neo4j's shipped raw-Cypher MCP tooling is treated as a cautionary counter-example, not a precedent.
- **No prevalence-weighted authority.** Usage frequency, most-traversed paths, or most-common implementation sites may never stand in for semantic authority.
- **No automatic memory-to-authority promotion.** Contradiction checks, confidence scores, or human-reviewed memory promotion remain insufficient to ratify constitutional authority; SGSL v0 permits zero automatic promotion.
- **Semantic routing is not orchestration.** `next_capability` is advisory output, never a scheduled action (§5.2, AP-L1-03).
- **Reuse before build.** The OSDK anti-reinvention gate (§5.3) is mandatory before implementation-architecture freeze; unjustified bespoke generic ontology-access plumbing is itself a finding.
- **[CORRECTED] Reuse before build, internal axis too.** The internal anti-reinvention gate (§5.3a) applies to the repository's own Org Graph / Steward machinery, not only to external ontology platforms — undocumented existing programmatic capability is not licence to rebuild it.
- **Interface generality never outruns governance evidence (AP-L1-07).** A broader callable surface does not imply broader governance coverage — `e3` remains the only supported seam until a separate FIB opens `governance-retrofit §13`.
- **Map federation holds.** The SGSL does not duplicate the ADR corpus, SRM, or SDLC taxonomy; it cites by stable path/ID, inherited unchanged from both prior arcs.
- **The metaphor is not licence.** "Ontology," "semantic layer," and "neurosymbolic" describe an architectural lineage, not a mandate to adopt RDF/OWL/Neo4j or any generalized ontology platform (addendum §3; reference-architecture AP-L1-04).

---

## 13. Deferred future capabilities (this FIB's own expansion gate — Lane 2 / Lane 3)

**Expansion gate:** nothing in this section may begin until the §9 exemplar pair is proven and the §10 success criteria are accepted by human review. References to these items are permitted **only as explicit exclusions**; none may be opened, scaffolded, or authorized from within this arc.

### Lane 2 — coordination plane (directive-revised §13; reference-architecture §18)

- capability selection / dependency ordering over `next_capability` outputs;
- case checkpointing, concurrency management, convergence detection;
- any agent scheduler or generic workflow engine;
- a LangGraph-style orchestration platform.

### Lane 3 — execution graph (directive-revised §13)

- minimal execution graph sequencing actual agents/tools;
- autonomous task decomposition and dispatch;
- autonomous code modification or graph mutation.

### SGSL-specific deferrals (reference-architecture §19 "Deferred", §7)

- MCP server; REST service; any transport binding beyond an in-process Python module (§6.10's naming of MCP as the preferred future adapter does not license building it here);
- generalized seam coverage beyond `e3`;
- write actions of any kind;
- automated graph ingestion;
- ontology-to-tools compilation (addendum §"Pattern E" — validated as long-term direction, not v0 permission);
- generic SHACL/RDF migration or graph-database migration;
- an LLM embedded inside the SGSL boundary;
- direct agent-to-agent communication.

### Inherited unchanged from both prior arcs

- Base-arc FIB §16: CI enforcement gates, GitNexus drift detection, canon-register re-keying, LinkML graduation, temporal query tooling, worker-graph generation, NL/RAG inference (deleted).
- Governance-retrofit FIB §13: widening past `e3`, a general multi-fracture validator, a CI/at-merge governance gate, the durable governance ledger, ratifying an `authoritative_site`.

"Open" means *eligible for a new ratified directive*, never authorized — each item still enters only through its own PRD/EXEC, and this FIB's own §7 output may not be cited as licence to open any of them (mirroring the retrofit ruling's own containment rule against its use as licence to open a §13 item).

---

## 14. Naming / migration rule

Adopted verbatim from directive §14: **do not perform a repository-wide rename as a first act.** The Steward artifacts (`steward_report.py`, the `constitutional-graph-steward` worker skill, `steward_ruling` / `STEWARD-RULING-SCHEMA-v0.yaml`) are proven historical substrate and remain named exactly as-is. Until a separate, explicit human decision migrates identifiers:

- `Steward` = the existing worker role and skill — unchanged;
- `steward_ruling` = the existing, live v0.1.0 contract — unchanged, not amended by this FIB;
- `Software Governance Semantic Layer` / `SGSL` = the new interface-layer identity this FIB's v0 builds;
- `semantic_mediation` = the provisional target contract name for that new interface (§6) — not a replacement for `steward_ruling`, and not frozen by this FIB.

Compatibility between the two names may exist during this transition; new architecture prose should prefer SGSL terminology going forward, per the directive's own redaction correction.

---

## 15. Risks

- **Interface-layer platform metastasis** — the strongest identified drift vector, sharpened at this layer: an MCP server, a REST binding, ontology-to-tools compilation, and a coordination layer are each individually sensible and collectively pull effort into "build the SGSL platform" before one bounded contract has proven useful. *Mitigation:* §7 is the only v0 deliverable; §13 gates everything with its own build surface, exactly as both prior FIBs' §16/§13 did.
- **Premature ontology-platform adoption** — treating Palantir OSDK, Neo4j's knowledge-layer framing, or SHACL as permission to migrate storage technology. *Mitigation:* §5.3 OSDK gate + §12 guardrail; addendum §3 explicitly forbids treating OSDK as a runtime dependency.
- **Contract proliferation / governance split-brain at the interface layer** — `semantic_mediation` drifting from `steward_ruling` and becoming a second, competing source of the same governance facts. *Mitigation:* §6's grounding block cites the v0.1.0 `governance_binding` fields directly rather than re-deriving them; P1 parity is a hard proof obligation, not an aspiration.
- **`next_capability` creeping into orchestration** — the single field most likely to be reinterpreted as an instruction rather than a label once a Lane 2 exists. *Mitigation:* §5.2 firewall, restated in §12 and enforced at the schema level (§6: "advisory only — never an execution instruction").
- **False authority at the interface layer** — the SGSL appearing more decisive than the evidence supports because a typed contract *looks* more authoritative than prose did. *Mitigation:* §9.2 P3/P4; the ADR-065 firewall fields are copied through unmodified, never softened by a friendlier interface shape.
- **Evidence-envelope ambiguity** — a multi-finding result whose individual findings do not identify their own subject/source can become uninterpretable when coverage expands. *Mitigation:* §6.3 freezes per-finding subject binding from v0.
- **Derivation opacity** — a conclusion may be evidence-backed yet difficult to reproduce if the deterministic rule/query that produced it is not recorded. *Mitigation:* §6.4 requires explicit PRD adjudication of derivation provenance.

---

## 16. Build path and routing (NOT a single PRD)

On human ratification of this FIB, it proceeds exactly as both prior arcs did:

```text
FIB (this doc, ratified)
  → one bounded exemplar PRD   (the e3 wrapper + query_governance/evaluate_seam/get_evidence only — §7 scope)
     → EXEC-SPEC               (workstreams; OSDK reuse-vs-build gate documented per §5.3 before freeze)
        → build-pipeline execution + human gates
           → parity proof against both existing terminal rulings (§9.1–9.2)
              → human efficacy review
```

The durable interface (a standing SDK, an MCP server, a coordination-plane adapter beyond a described shape) is **not** a v0 prerequisite — it is introduced, if ever, only after the exemplar proves the contract useful, exactly as the retrofit FIB deferred its governance ledger past its own exemplar (retrofit FIB §15).

Routing (per `agentic-harness-authority`):

| Concern | Route to |
|---|---|
| Ratifying this FIB / the eventual `semantic_mediation` contract freeze / any Lane 2–3 gate question | **a human** (§11) |
| Sequencing phases, drafting the exemplar PRD/EXEC | `feature-pipeline` → `build-pipeline` |
| OSDK reuse-vs-build classification detail during EXEC authoring | `agentic-harness-authority` (this authority), grounded via `context7`/`tavily` per its own house rule |
| Producing the underlying mechanical/governance ruling the SGSL wraps | `constitutional-graph-steward` (worker) — unchanged, not touched by this FIB |
| Scope/gate questions across all three arcs, ruling-shape interpretation | `agentic-harness-authority` (this authority) |
| Whether the `e3` exemplar's fix is itself propagated / next canon domain | `system-canon-propagation-authority` (unaffected by this FIB) |

---

## 17. References

- **Correction (companion authority, applied 2026-08-29) [CORRECTED]:** `docs/00-vision/agentic-loop/SGSL/00-authority/FIB-SGSL-IMPLEMENTATION-REALITY-CORRECTION.md` — corrects the implementation-reality assumptions in this FIB; does not reopen ratification.
- **Implementation baseline (evidentiary basis for the correction) [CORRECTED]:** `docs/00-vision/agentic-loop/SGSL/40-deliverables/ORG-GRAPH-PROGRAMMATIC-API-BASELINE.md`
- **Capability gap map (per-operation RETAIN/ADAPT/EXTRACT/COMPOSE/NEW/DEFER disposition) [CORRECTED]:** `docs/00-vision/agentic-loop/SGSL/40-deliverables/SGSL-CAPABILITY-GAP-MAP.md`
- **Directive (primary):** `docs/00-vision/agentic-loop/SGSL/00-authority/LANE-1-SOFTWARE-GOVERNANCE-SEMANTIC-LAYER-DIRECTIVE-REVISED.md`
- **Reference architecture:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-ONTOLOGY-SEMANTIC-LAYER-REFERENCE-ARCHITECTURE.md`
- **Reuse guardrail:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-ONTOLOGY-SDK-REUSE-ANTI-REINVENTION-ADDENDUM.md`
- **Palantir pattern extraction:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-PALANTIR-OSDK-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md`
- **Neo4j pattern extraction:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-NEO4J-SEMANTIC-LAYER-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md`
- **Base FIB (proven substrate, unaffected):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-constitutional-graph-steward.md`
- **Governance-retrofit FIB (proven substrate, unaffected):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-org-graph-governance-retrofit.md`
- **Live ruling contract this SGSL wraps, not amends:** `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` (v0.1.0)
- **Fixed regression target (§9):** `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`, `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml`
- **Authority firewall this SGSL must not soften:** `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md`
- **Contract re-freeze precedent (parallel act required for `semantic_mediation`):** `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md`

> **One line [CORRECTED]:** this FIB opens a third, independently ratified program in the org-graph arc: **extract, normalize, and semantically harden** the already-proven constitutional/Steward substrate — not build a new engine over it — through a read-only, curated, ontology-based software-governance semantic layer whose v0 public surface is limited to bounded Query / Evaluate (deterministic-checking only; route *selection* stays with the Steward skill / a human, §5.1a) / Evidence capabilities; whose findings are self-bound, evidence-backed, reproducible, and uncertainty-aware; whose Authority Firewall permits zero automatic promotion or prevalence-based authority inference; whose serialized shape retains any existing structure proven more rigorous than this FIB's own illustrative sketches (§6.9); and whose generic ontology-access plumbing must reuse or adapt established Palantir/Neo4j/W3C patterns — and this repository's own existing machinery (§5.3a) — rather than be reinvented, all proven against the existing Loyalty `e3` rulings before any Lane 2 coordination work is authorized.
