# FIB — Software Governance Semantic Layer (SGSL, Lane 1)

**Feature class:** Agentic harness improvement / governance infrastructure — *interface-boundary and contract-surface extension*
**Status:** **Proposed — pre-ratification direction. Not admissible through either existing expansion gate; requires its own independent human-ratification act.**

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
- `LANE-1-SOFTWARE-GOVERNANCE-SEMANTIC-LAYER-DIRECTIVE-REVISED.md` — the corrected architectural identity, the 3-lane progression, the required capability surface (§7), the contract direction (§8), and the six proof obligations (§20).
- `LANE-1-ONTOLOGY-SEMANTIC-LAYER-REFERENCE-ARCHITECTURE.md` — the pattern survey, the 5-component architectural separation, the request/response sketches, and the seven anti-patterns (AP-L1-01…07).
- `LANE-1-ONTOLOGY-SDK-REUSE-ANTI-REINVENTION-ADDENDUM.md` — the OSDK reuse guardrail and its five-point implementation gate.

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

Lane 1 is not a larger reviewer and not an autonomous architect. It is the boundary through which a bounded governance question becomes a typed, evidence-bearing result — nothing upstream of "what does the constitution say" and nothing downstream of "who should act on it."

**The three-lane progression is adopted as the governing sequencing rule for all future work in this direction** (directive-revised §13, §18):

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

### 5.2 The represent/decide-style firewall, restated for an interface layer

The retrofit FIB's firewall was "the graph represents and detects; it never decides." The SGSL's is the interface-layer analogue: **the SGSL answers and evaluates; it never routes execution or ratifies authority.**

- **Allowed:** answer `query_governance`/`evaluate_seam`/`get_evidence` from the frozen `e3` governance binding and the live v0.1.0 ruling contract; return `next_capability` as **advisory semantic routing information**, never as a scheduled action (directive-revised §9.3, §"Redaction Clarifications" item 4).
- **Forbidden:** select or schedule a downstream agent/skill; checkpoint or manage a multi-step case; treat `next_capability` as anything but a label a Lane 2 (future, gated) coordinator may read.

### 5.3 The OSDK reuse-vs-build firewall (the addendum's guardrail, adopted as a build-path gate)

Before Lane 1's implementation architecture may be frozen at EXEC time, the design **must** document the five items the addendum requires (addendum §5), classified per its decision distinction (addendum §2):

1. which proposed components are generic ontology-access concerns (typed objects/links, schema-derived clients, transport adapters, capability discovery, versioning) versus software-governance-specific semantics (authority vs observation, ADR lifecycle, governed seam evaluation, evidence-backed permitted conclusions, human-decision requirements);
2. how Palantir OSDK or a comparable ontology-SDK pattern already addresses each generic concern;
3. which of those patterns are reused or adapted as-is;
4. which capabilities remain genuinely SGSL-specific and therefore must be bespoke;
5. why any remaining bespoke *generic* plumbing (not semantics) is necessary despite an available pattern.

**The burden of justification belongs to the bespoke implementation, not to the reuse.** Palantir OSDK is a **required architectural reference**, never a runtime dependency, never the SGSL implementation, and never a replacement for the constitutional graph or the current `MultiDiGraph` substrate (addendum §3). This gate is a build-path requirement of the eventual PRD/EXEC for this FIB, not something this FIB or `agentic-harness-authority` discharges on its own — exactly as the retrofit FIB required the schema re-freeze to happen inside its own PRD/EXEC, never at FIB-authoring time.

---

## 6. The v0 semantic contract (provisional, unfrozen)

The exact schema is explicitly **not** frozen by this FIB (directive-revised §8: "Do not freeze the final schema in this directive"). The provisional shape below, drawn from directive §8 and reference-architecture §10–12, is the *direction* the eventual PRD/EXEC must formalize and — because it is a new machine contract — get a **separate human ratification act** for, parallel to how ADR-064 froze `steward_ruling` v0.1.0.

```yaml
semantic_mediation:            # provisional name; steward_ruling is NOT amended by this contract
  request:
    raw_intent:
    normalized_intent:

  grounding:
    graph_version:
    implicated_meanings: []
    affected_organs: []
    affected_relationships: []
    governing_decisions: []     # cites the v0.1.0 governance_binding fields; does not re-derive them
    known_fractures: []
    traversal_evidence: []

  authority:
    status: settled | contested | absent
    authoritative_site: null    # never invented; cites the ADR-065 firewall fields verbatim
    human_decision_required: true | false
    human_decision_reason: null

  boundary:
    invariants: []
    containment: []
    explicit_exclusions: []
    unresolved: []

  disposition:
    outcome: admissible | admissible_with_containment | requires_investigation | requires_decision | reject
    next_capability: null       # advisory only — never an execution instruction (§5.2)
```

**Load-bearing property (directive §8):** grounded facts, authority state, boundary, and disposition remain **separate** fields — never one prose paragraph, never one collapsed boolean. This mirrors the retrofit's mechanical/judgment tier discipline: the `authority` block above is a direct, non-inferring read of the ratified `authority_site_facts` produced under ADR-065 (never re-derived, never widened past `e3`).

---

## 7. Scope — SGSL v0 (in scope)

Directly adopted from directive §19 ("Minimal Lane 1 v0 Slice") and the six proof obligations of §20:

- rename and package the current Steward's *mechanical output path* behind the new semantic-layer identity — **the underlying `steward_report.py` / worker skill are wrapped, not renamed or deprecated** (§14);
- a stable semantic-service module exposing `query_governance`, `evaluate_seam`, `get_evidence` (required); `trace_authority`, `check_conformance` (optional only if trivial);
- machine-readable request/response schemas per §6 above, transport-neutral (no MCP server, no REST — a Python module is sufficient for v0, per reference-architecture §6);
- the existing `e3` governance evaluation preserved exactly — **no second seam, edge, or meaning**;
- the ADR-065 authority firewall preserved without modification;
- structured constraint findings (fact / constraint / violation / evidence / permitted-conclusion, kept distinguishable per SHACL-pattern discipline, reference-architecture §5);
- an explicit `unsupported_scope` response for any request outside `e3`;
- deterministic tests proving **parity** with both existing terminal rulings (`…-final-v0.yaml` and `…-governance-v0.yaml`) — the same mechanical conclusions, reachable through the new interface;
- an adapter contract shape suitable for a *future*, separately-gated Lane 2 node to invoke — described, not built.

---

## 8. Out of scope

Everything already out of scope in **both** prior FIBs is unchanged and inherited (base FIB §16 in full; retrofit FIB §13 in full — see §13 below for the consolidated list). In addition, specific to this FIB:

- any MCP server, REST endpoint, or other transport binding (reference-architecture §19, "Deferred");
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

### 9.2 Six proof obligations (directive §20, P1–P6)

| # | Obligation |
|---|---|
| P1 | **Semantic parity** — for the `e3` exemplar, the SGSL returns the same material governance conclusions as both existing terminal Steward rulings. |
| P2 | **Machine consumability** — no downstream caller parses prose to get authority status, human-decision requirement, key findings, evidence references, or `next_capability`. |
| P3 | **Evidence traceability** — every blocking conclusion exposes structured supporting evidence (graph node/edge, governing-artifact identity, or admitted implementation observation). |
| P4 | **Boundary preservation** — the API cannot ratify authority, mutate the graph, or widen supported governance coverage past `e3`. |
| P5 | **Storage abstraction** — a caller needs no `NetworkX`/`MultiDiGraph` knowledge. |
| P6 | **Repeatable invocation** — the same admitted graph state and evidence produce deterministic results across repeated calls. |

The comparison against both existing terminal rulings (base-arc `…-final-v0.yaml`, EXEC-094 `…-governance-v0.yaml`) **is** the acceptance test — exactly as each prior arc's proof was its own reconciliation against a fixed oracle.

---

## 10. Success criteria

- `query_governance`, `evaluate_seam`, `get_evidence` are callable, typed, and return the §6 contract shape (not prose) for the `e3` exemplar.
- The contested-authority exemplar routes to `human_decision_required: true` with **no owner invented** — reproducing the retrofit's `authoritative_site: null` result exactly.
- The settled-authority exemplar produces an admissible bounded result without unnecessary human escalation.
- Both exemplars share the identical contract shape (P2, P6).
- Every blocking conclusion in either exemplar's result cites structured evidence (P3).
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

Ratifying this FIB licenses the §7 v0 boundary only. It does **not** ratify: any rename of existing schemas/skills/commands (§14); the final `semantic_mediation` schema (a separate act, parallel to ADR-064, §6); or any Lane 2/3 item (§13).

---

## 12. Guardrails

- **No corpus ingestion, no RAG, no embeddings.** Evidence remains repo paths; Read/Grep is the retrieval layer — unchanged from both prior arcs.
- **Not a search or topology engine.** No code-graph import, no function-level modeling (inherited AP-L1-04, AP-L1-07).
- **No prose wrapped in JSON.** Every material conclusion is a typed field, never one `analysis` string (AP-L1-02).
- **Semantic routing is not orchestration.** `next_capability` is advisory output, never a scheduled action (§5.2, AP-L1-03).
- **Reuse before build.** The OSDK anti-reinvention gate (§5.3) is mandatory before implementation-architecture freeze; unjustified bespoke generic ontology-access plumbing is itself a finding.
- **Interface generality never outruns governance evidence (AP-L1-07).** A broader callable surface does not imply broader governance coverage — `e3` remains the only supported seam until a separate FIB opens `governance-retrofit §13`.
- **Map federation holds.** The SGSL does not duplicate the ADR corpus, SRM, or SDLC taxonomy; it cites by stable path/ID, inherited unchanged from both prior arcs.
- **The metaphor is not licence.** "Ontology," "semantic layer," and "neurosymbolic" describe an architectural lineage, not a mandate to adopt RDF/OWL/Neo4j or any generalized ontology platform (addendum §3; reference-architecture AP-L1-04).

---

## 13. Deferred future capabilities (this FIB's own expansion gate — Lane 2 / Lane 3)

**Expansion gate:** nothing in this section may begin until the §9 exemplar pair is proven and the §10 success criteria are accepted by human review. References to these items are permitted **only as explicit exclusions**; none may be opened, scaffolded, or authorized from within this arc.

### Lane 2 — coordination plane (directive-revised §13, §18)

- capability selection / dependency ordering over `next_capability` outputs;
- case checkpointing, concurrency management, convergence detection;
- any agent scheduler or generic workflow engine;
- a LangGraph-style orchestration platform.

### Lane 3 — execution graph (directive-revised §13)

- minimal execution graph sequencing actual agents/tools;
- autonomous task decomposition and dispatch;
- autonomous code modification or graph mutation.

### SGSL-specific deferrals (reference-architecture §19 "Deferred", §7)

- MCP server; REST service; any transport binding beyond an in-process Python module;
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

- **Directive (primary):** `docs/00-vision/agentic-loop/SGSL/00-authority/LANE-1-SOFTWARE-GOVERNANCE-SEMANTIC-LAYER-DIRECTIVE-REVISED.md`
- **Reference architecture:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-ONTOLOGY-SEMANTIC-LAYER-REFERENCE-ARCHITECTURE.md`
- **Reuse guardrail:** `docs/00-vision/agentic-loop/SGSL/30-reference/LANE-1-ONTOLOGY-SDK-REUSE-ANTI-REINVENTION-ADDENDUM.md`
- **Base FIB (proven substrate, unaffected):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-constitutional-graph-steward.md`
- **Governance-retrofit FIB (proven substrate, unaffected):** `docs/00-vision/agentic-loop/agentic-harness/00-authority/FIB-org-graph-governance-retrofit.md`
- **Live ruling contract this SGSL wraps, not amends:** `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` (v0.1.0)
- **Fixed regression target (§9):** `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-final-v0.yaml`, `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml`
- **Authority firewall this SGSL must not soften:** `docs/80-adrs/ADR-065-observed-vs-ratified-authority-firewall.md`
- **Contract re-freeze precedent (parallel act required for `semantic_mediation`):** `docs/80-adrs/ADR-064-governance-ruling-schema-refreeze.md`

> **One line:** this FIB opens a third, independent program in the org-graph arc — not a rename, not a governance-scope widening, but a bounded interface: wrap the proven Steward substrate in a read-only, typed, evidence-bearing semantic API (`query_governance` / `evaluate_seam` / `get_evidence`) that reuses established ontology-SDK patterns for its plumbing and builds only the software-governance-specific semantics — proves parity against both existing terminal rulings, and stops at the Lane 2 boundary.
