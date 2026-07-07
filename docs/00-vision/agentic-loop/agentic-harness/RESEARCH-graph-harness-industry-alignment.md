# Research — Industry Alignment and Refinement of the Constitutional Graph Harness

**Document type:** Research synthesis / refinement proposal
**Status:** Draft for review
**Date:** 2026-07-07
**Reviews:** `ORG-GRAPH-DIRECTION-ALIGNMENT-001` (static/dynamic directive), `FIB-H Constitutional Graph Steward`, `ORG-CONSTITUTION-DRAFT-001`
**Related:** `PRECIS-canon-propagation-agentic-loop.md` (AMF pattern), `SYSTEM-CANON-PROPAGATION-REGISTER.yaml`
**Method:** Tavily deep-research sweep + targeted searches (2024–2026 practice) on graph-grounded agent governance, temporal knowledge graphs, architecture-as-code, policy-as-code, and schema tooling; reconciled against in-repo state (GitNexus MCP, canon register, existing skills, `scripts/` toolchain).

---

## 1. Verdict

The proposed direction — **static human-ratified constitution, dynamic read-only graph access, Steward as consumer** — is not idiosyncratic. It independently reconstructs the strongest current industry consensus for machine-readable governance, and in several places is *ahead* of common practice (evidence-typed edges, admission rulings, confidence taxonomy). The refinements below are not course corrections; they are alignment with named prior art, closure of three gaps the artifacts do not address (map proliferation, temporal supersession, enforcement points), and exploitation of infrastructure the project already owns.

### 1.1 Directive choices validated by prior art

| Directive choice | Industry counterpart | Alignment |
|---|---|---|
| Git-versioned YAML as authority; runtime graph as derived cache | **Backstage Software Catalog** — Git-managed YAML is source of truth, Backstage is explicitly "a cache, not the master record"; automation bootstraps, humans maintain | Exact match |
| A "constitution" of non-negotiable principles read before work is admitted | **GitHub Spec Kit** `constitution.md` — immutable principles consulted at every `/plan` gate; Fowler's SDD survey calls it "a very powerful rules file heavily used by the workflow" | Exact match on term and function; d3lt goes further by making it a *graph*, not prose |
| Constitution ≠ single artifact; layered steering + grounding + gating | Emerging composition model: prompts steer, graph retrieval grounds, memory retains, policy gates enforce (EventCatalog MCP, Backstage AI plugins, Neo4j MCP patterns) | Match — the harness already has the other layers (CLAUDE.md, skills, memori, CI) |
| Canned traversal queries instead of free-form graph access | Production GraphRAG practice: parameterized query templates per recurring question class; anchor-then-traverse with neighborhood caps | Match — the 12 canned queries in directive §4.3 are exactly this pattern |
| Evidence + confidence on every node/edge | Zep/Graphiti provenance discipline; agentic-GraphRAG research (arXiv 2605.15109) finds provenance must capture the **retrieval trajectory**, not just the cited endpoint | Match, with one gap (see R3) |
| Graph beats prose/grep for this class of question | Survey + benchmark literature: graph retrieval wins for ownership, multi-hop impact, boundary, and traceability questions; vector/keyword wins for local lookup | Match — Steward questions are precisely the multi-hop class |
| Small curated graph needs no graph database | Practitioner consensus: lightweight in-repo representation for curated ~10²-node graphs; graph DBs justified only for large/dynamic extracted graphs | Match — NetworkX-tier tooling is correct for v0 |
| Code topology is an overlay, never authority | Backstage's "catalog captures human mental models, not exhaustive inventory"; curated governance entities kept distinct from inferred edges so agents can separate "policy truth" from "best-effort discovery" | Exact match with directive §8 |

### 1.2 What is genuinely novel here

No surveyed framework combines: (a) a *graph-shaped* constitution (Spec Kit constitutions are flat prose), (b) admission rulings as the enforcement artifact (industry gates check conformance of code/pipelines, not developmental admissibility of *feature intake*), and (c) organ/relationship cards with obligation–failure-detection–recovery triples per edge (DDD context maps name the relationship pattern but not the regulatory mechanism status). This matches the PRECIS §5 finding: the composite is the novel part. It is worth keeping and naming.

---

## 2. Refinements

### R1 — Resolve the three-maps split-brain before it forms (highest priority)

> **STATUS 2026-07-07 — RESOLVED (rule + namespace pinned).** The federation rule
> landed in `FIB-constitutional-graph-steward` §Map federation (super-map + maturity
> overlay + SRM prose authority + non-authoritative code overlay; "one fact, one
> file"), not the directive as proposed below. During Phase 3 a latent crack was
> found and closed: the join-key namespace was three-valued (FIB illustrative
> `organ:loyalty` vs as-built `loyalty-service` vs register `loyalty`). Decision:
> **pin to the as-built, golden-tested ids** (`ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001`
> §1 is now the sole ID authority); FIB examples corrected, directive §8 gained a
> federation pointer, and a register→organ crosswalk makes the §16-deferred re-key
> decision-free. The `organism_graph` vs `code_overlay`/`canon_register` federation
> below stands; only the ID vocabulary was pinned to what was built.

The system is about to have **three machine-readable-ish maps**:

1. SRM prose (`SERVICE_RESPONSIBILITY_MATRIX.md`) — anatomical baseline;
2. `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` — pattern-maturity map, already live, already cited by directive §19 of the propagation program;
3. the proposed `D3LT-ORGANISM-GRAPH-v0.yaml`.

None of the three artifacts states their relationship. This is the exact disease the program exists to cure — one floor up. Two facts about the same edge (e.g. RatingSlip → Loyalty accrual) will soon live in both the canon register and the organism graph with independent vocabularies (`propagation_status: partial` vs `regulation: implemented_unproven`).

**Proposed amendment (to the static/dynamic directive, new §):**

```text
map_federation:
  organism_graph:   constitutional super-map (organs, meanings, relationships, invariants, fractures)
  canon_register:   maturity overlay — pattern lifecycle state per canonical pattern,
                    keyed to organism-graph edge/node IDs
  srm:              prose authority for ownership; organism graph carries srm_identity
                    back-references, never contradicts SRM without a marked fracture
  gitnexus:         implementation-topology overlay (see R5), never authoritative

rule: one fact, one file. The organism graph owns structure; the register owns
maturity; a shared stable ID namespace joins them.
```

Concretely: give every organism-graph node/edge a stable slug ID (`organ:loyalty`, `rel:rating-slip.accrual->loyalty`), and amend the canon register (at its next revision) so `canonical_patterns.*.owner` and domain entries reference those IDs. Do not merge the files — federate them.

### R2 — Add bi-temporal supersession fields to the schema (borrow from Graphiti/Zep)

The directive has `confidence` but no temporal model. The organism's own invariant — *"corrections preserve history"* — is not yet honored by its own graph: resolving a fracture or re-ratifying an authority would presumably edit/delete the edge, destroying the record of what the organism believed when past PRDs were admitted.

Industry solution (Zep/Graphiti, arXiv 2501.13956): **bi-temporal edges, invalidation instead of deletion**. Git already gives transaction time for free (commit history). Add valid-time to the schema:

```yaml
edge:
  id: rel:rating-slip.accrual->loyalty
  # ... existing fields ...
  ratified_by: ADR-0xx | certified-work-ref   # what made this constitutional
  valid_from: 2026-07-15                       # world time, not commit time
  superseded_by: null                          # edge/node ID that replaced this, or null
  invalidated_by: null                         # ADR/decision that ended it, or null
```

Rule: a resolved fracture is never removed; it gets `superseded_by`/`invalidated_by` and stays queryable. This later enables the audit question *"what did the constitution say when PRD-X was admitted?"* — which for a casino compliance product is not a luxury.

### R3 — Rulings must cite traversal paths and pin the graph version

Two provenance upgrades, both cheap, both from current research/practice:

1. **Trajectory provenance.** Recent agentic-GraphRAG work shows citing only the final node is insufficient — the *path* is the justification. Add to the `steward_ruling` schema:
   ```yaml
   steward_ruling:
     # ... existing fields ...
     traversal_evidence:        # list of paths, e.g.
       - "organ:rating-slip -[emits]-> meaning:settled_movement -[consumed_by]-> organ:loyalty"
     graph_version: <git SHA of D3LT-ORGANISM-GRAPH-v0.yaml at ruling time>
   ```
2. **Graph-version pinning** makes every ruling reproducible and makes stale rulings detectable (a ruling issued against an older graph SHA can be flagged automatically when the graph changes).

### R4 — Name all four enforcement points, not just admission

The directive gates only at feature admission. Policy-as-code practice (OPA/Conftest in CI, Harness governance, fitness functions per Ford/Parsons/Kua) identifies four control points; the harness already has natural homes for each:

| Enforcement point | Mechanism | Status |
|---|---|---|
| **Before generation** | Steward admission ruling (pre-FIB) | Already designed |
| **During design** | Ruling injected as the Canon Context Block into lead-architect / feature-pipeline (PRECIS §3.3 already proposed this artifact — the graph makes it *derivable* instead of hand-written) | Unify, don't duplicate |
| **At PR time** | CI job: `validate_graph.py` (schema + referential integrity + "every node has evidence" + no `unknown`-confidence edges treated as authority); plus a check that any PR touching `docs/00-constitution/**` contains a well-formed `graph_delta` block in its description | New, small |
| **At merge/expand** | Existing §19 PRD block + five-class proof ledger from the canon program; add "graph delta applied" to the certification checklist | Wire-up only |

This converts the graph from a consulted document into a **fitness function** — the industry term for exactly this: an automated, continuously-evaluated architectural constraint.

### R5 — GitNexus *is* the implementation overlay; link it instead of deferring it

Directive §8 defers a "future Git Nexus or code graph" — but GitNexus is already installed, indexed (49k nodes), and MCP-connected in this project. The overlay doesn't need building; it needs **anchoring**:

```yaml
organ:
  id: organ:loyalty
  # ...
  implementation_anchors:        # joins constitution → code graph; never authority
    services: [services/loyalty]
    stores: [loyalty_ledger]
    rpcs: [accrue_on_close, get_player_ledger]
```

With anchors in place the Steward can answer the deferred §8 questions today via `mcp__gitnexus__impact` / `trace` / `cypher` — *which files implement this organ, which routes expose this surface* — while the constitutional graph retains sole authority over meaning. This also enables a genuinely new fitness function: **drift detection** — diff graph-declared `prohibited_writers`/`consumes` edges against GitNexus-observed cross-context imports; a consumer importing across a bounded context without a published DTO becomes a CI warning instead of a late-discovered fracture.

### R6 — Schema toolchain: confirm v0 choice, name the graduation path, decide the language deliberately

- **v0 (confirm directive):** YAML graph + JSON Schema + Pydantic validation. This matches Structured-MADR/Backstage practice (JSON-Schema-validated Git YAML) and the Over-Engineering Guardrail.
- **Graduation path (name it now, build never-maybe-later):** **LinkML** — YAML-native schema language that generates JSON Schema, Pydantic, docs, and ER diagrams from one definition, with enums for the `confidence`/`regulation` taxonomies. Adopt only if/when polyglot outputs or ontology alignment are actually needed (AP-8 guard). SHACL/RDF/OWL: skip — research found no practitioner traction for this niche, and property-graph semantics fit better.
- **Engine:** NetworkX is correct for v0 (~10²–10³ nodes, 12 canned traversals). If Cypher ever becomes necessary, the embedded-engine option (Kuzu-lineage, now community-forked as LadybugDB) fits the no-server posture far better than Neo4j — but nothing in the query list requires it. Explicitly do not adopt a graph DB for v0.
- **Language decision point:** the directive picks Python; the repo is TS/Node but `scripts/` already carries Python. Alternatives: TypeScript + `graphology` + Zod would keep one toolchain and reuse the project's validation idiom. Both are defensible; NetworkX has the richer traversal library and the directive's choice can stand — but the choice should be *ratified*, not inherited silently. Recommendation: keep Python/NetworkX (precedented in `scripts/`, better graph ergonomics), and note the TS alternative was considered and declined.

### R7 — Delete RAG from v0 entirely; evidence = repo paths

The directive already demotes RAG to "evidence retrieval." Go one step further for v0: at this scale, the Steward's existing tools (Read/Grep over the repo) plus `evidence:` fields holding **repo-relative paths with anchors** (`docs/adr/ADR-024.md#inv-8`) fully cover the evidence-lookup role. Embeddings, ingestion pipelines, and vector stores add operational surface with no v0 payoff — and research flags preprocessing cost/staleness as the primary GraphRAG failure mode. Defer all of it; the graph + grep is the v0 RAG.

### R8 — Add a golden-question eval set as the graph's own fitness function

Borrowed from evaluator-optimizer practice and the project's own proof-ledger discipline: commit a small eval file next to the graph —

```yaml
# tools/organism-graph/golden-questions.yaml
- query: get_downstream_consumers(meaning:loyalty_accrual_basis)
  must_include: [organ:loyalty]
  must_exclude: [organ:player-360]
- query: find_meanings_with_multiple_authors()
  must_include: [meaning:current_balance]   # known split-brain
```

CI runs the canned queries against expectations. This catches both graph regressions (someone deletes a fracture edge) and query-layer regressions, and gives the v0 completion criterion "Python can answer at least 8 canned queries" a durable, testable form.

### R9 — Vocabulary: six interrogatives, DDD edge patterns, softer Zachman branding

- The interrogative scaffold is doing real work (completeness test), but "Zachman Framework" carries heavyweight-EA baggage and invites the full 6×6 matrix. Rename the mechanism internally to **"the six interrogatives"** (already how the drafting directive actually uses it) and cite Zachman as inspiration, not compliance target. This is a framing change only.
- Add an optional field to relationship cards mapping each cross-context edge to **DDD context-map patterns** (`published_language`, `customer_supplier`, `conformist`, `anticorruption_layer`, `shared_kernel`). This connects the organism vocabulary to a taxonomy every future contributor already knows, and it sharpens the constitutional relationship test: an edge whose DDD pattern is "conformist by accident" is itself a finding.

### R10 — Name the memory layering explicitly

Zep's hierarchy (episodic → semantic → community) maps cleanly onto what the harness already has, and stating the mapping prevents future re-invention:

```text
episodic layer:   session memory / memori engine / checkpoints   (what happened)
semantic layer:   organism constitution + graph                   (what is ratified true)
community layer:  organism header + constitutional invariants     (what it all means)
```

Rule of flow: episodes may *propose* graph deltas (via the evidence-attached mutation path); they never *are* the graph. This is the same authority boundary the directive already draws for RAG, extended to agent memory.

---

## 3. Avenues to further augment the harness (surmised, sequenced)

**Near term (with/immediately after v0):**

1. **Steward ruling as feature-pipeline Phase 0 input** — the ruling becomes the machine-generated seed of the existing Canon Context Block / §19 PRD block, unifying the AMF handoff artifacts instead of adding a fourth.
2. **CI validation gate** (R4) — schema, referential integrity, evidence presence, golden questions.
3. **`/organism` query skill** — thin wrapper exposing the canned queries to humans and all skills (`/organism fractures --organ LoyaltyService`), so the graph is consulted casually, not ceremonially. Staleness is the #1 killer of architecture-as-code artifacts; casual consultation is the antidote.

**Mid term (after the RS→Loyalty exemplar proves the ruling is useful):**

4. **GitNexus drift detection** (R5) — declared authority vs observed imports as a scheduled report, then a CI warning.
5. **Read-only graph MCP server** — the EventCatalog pattern: expose `get_organ`, `get_downstream_consumers`, etc. as MCP tools so any agent in any session grounds itself uniformly without re-parsing YAML. (The Python CLI is the v0 form of this; MCP is packaging, not new capability.)
6. **Canon register federation** (R1) — shared ID namespace, register becomes the maturity overlay.
7. **Temporal queries** (R2 payoff) — "constitution as of `<SHA>`", stale-ruling detection.

**Far term (each gated on demonstrated need, per AP-8):**

8. **Zachman/interrogative completeness scoring** — mechanical gap counts per organ card, feeding the fracture overlay.
9. **Worker-graph generation** — the FIB §10 vision: ruling → constrained delegation sequence for build-pipeline. Only after ≥3 rulings have been consumed manually and their shape has stabilized.
10. **Fracture propagation analysis** — graph algorithms (reachability from a fractured edge through `derives`/`renders` edges) to rank remediation order; this is where NetworkX's algorithm library finally earns its keep.
11. **Extraction assist** — LLM-drafted organ cards from SRM/ADRs as *proposals* into the human-ratification queue (Backstage's "automation bootstraps, humans maintain").

---

## 4. Means of establishment (concrete v0 plan)

Layout per directive §10, with the additions from R2/R3/R8:

```text
docs/00-constitution/
  D3LT-ORGANISM-CONSTITUTION-v0.md      # human map (ORG-CONSTITUTION-DRAFT-001 output)
  D3LT-ORGANISM-GRAPH-v0.yaml           # machine sidecar, stable slug IDs
  organism.schema.json                  # generated or hand-written JSON Schema

tools/organism-graph/
  schema.py            # Pydantic models (nodes, edges, confidence, temporal fields)
  load_graph.py        # YAML -> NetworkX MultiDiGraph
  queries.py           # the 12 canned queries, CLI via argparse
  validate_graph.py    # schema + referential integrity + evidence-presence + golden questions
  steward_report.py    # request -> ruling YAML (traversal_evidence + graph_version included)
  golden-questions.yaml
```

Phasing (each phase shippable alone):

- **P0 — Schema + seed slice.** Pydantic/JSON-Schema model with `confidence`, `evidence`, `ratified_by`, `valid_from`, `superseded_by`, `implementation_anchors`, optional `ddd_pattern`. Populate only the RS→Loyalty slice per FIB §11 (2 organs, ~4 meanings, ~5 relationships, known fractures). The loyalty accrual authority audit (2026-06-26) and split-brain diagnosis are the evidence corpus — this slice is unusually well-documented, which is why it's the right exemplar.
- **P1 — Queries + validation.** 12 canned queries over NetworkX; `validate_graph.py`; golden questions green.
- **P2 — First ruling.** `steward_report.py --request "stabilize loyalty accrual"` reproduces the FIB §13 success criteria (admit accrual exemplar; exclude Player 360, issuance, liability, balance projection). Compare against the existing human audit verdict — that comparison *is* the prototype's proof.
- **P3 — CI gate.** GitHub Actions job running P1 validation on PRs touching `docs/00-constitution/**` or `tools/organism-graph/**`.
- **P4 — Harness wiring.** Steward skill definition consuming the CLI; ruling feeds feature-pipeline Phase 0; register federation begins.

---

## 5. Tooling review

**Already in the system (use, don't rebuild):**

| Asset | Role in the graph harness |
|---|---|
| GitNexus MCP (indexed, 49k nodes) | Implementation-topology overlay; drift detection; `impact`/`trace`/`cypher` answer §8 questions once anchors exist |
| `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` | Maturity overlay after federation (R1); proof-ledger discipline reused for graph deltas |
| Authority/pipeline skill topology (AMF) | The Steward slots in as a brain per PRECIS §3.1 — it rules and certifies, never builds; craftsmen untouched |
| Memori engine / session memory | Episodic layer (R10); may propose deltas, never authoritative |
| `scripts/` Python precedent | Toolchain justification for Python/NetworkX |
| Tavily / context7 MCP | Evidence gathering for `inferred` claims during drafting; never authority (directive §7 already correct) |

**External, recommended for v0:** PyYAML + Pydantic + NetworkX + pytest. Nothing else.

**External, evaluated and deferred:** LinkML (graduation path for schema, R6); Kuzu-lineage embedded engine (only if Cypher becomes real); Neo4j (out per directive, confirmed); Graphiti/Zep (concepts borrowed in R2/R10, runtime not needed — our graph is curated, not extracted); Microsoft GraphRAG / LlamaIndex KG (wrong shape — built for auto-extraction from corpora, our authority model forbids that); Backstage/EventCatalog (too heavy as platforms; their *entity-format and MCP patterns* are the borrowed ideas); OPA/Rego (Pydantic validation + golden questions cover v0 policy needs; revisit if rules outgrow Python asserts).

---

## 6. Proposed amendments summary

| Artifact | Amendment |
|---|---|
| `static-dynamic-graph-directive.md` | Add map-federation section (R1); add bi-temporal fields to graph artifact + delta schema (R2); add `traversal_evidence` + `graph_version` to ruling schema (R3); expand §8 to name GitNexus and `implementation_anchors` (R5); add golden-questions to §11 completion criteria (R8); note language-choice ratification (R6) |
| `FIB-constitutional-graph-steward.md` | §16 deferred list: mark "graph-backed RAG" as *deleted from roadmap* rather than deferred (R7 — graph+grep suffices); cite Spec Kit constitution, Backstage, Graphiti as prior art in §2/§3; add eval-set to §13 success criteria |
| `ORG-CONSTITUTION-DRAFT-001.md` | Relationship card: optional `ddd_pattern` field (R9); rename mechanism to "six interrogatives (after Zachman)" (R9); organ card: `implementation_anchors` (R5); stable slug ID convention (R1) |

None of these change the core invariant, which survives review intact and matches the strongest industry practice:

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```
