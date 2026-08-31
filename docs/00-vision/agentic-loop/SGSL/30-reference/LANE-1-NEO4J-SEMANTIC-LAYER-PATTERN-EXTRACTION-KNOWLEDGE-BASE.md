# Lane 1 Knowledge Base — Neo4j Semantic-Layer Pattern Extraction

**Status:** Reference / compass — **NON-AUTHORITATIVE**, same standing as the reference-architecture, the OSDK addendum, and the Palantir OSDK pattern-extraction KB it complements.
**Date:** 2026-08-28
**Lane:** 1 — Software Governance Semantic Layer (SGSL)
**Grounds:** `LANE-1-NEO4J-PATTERN-EXTRACTION-RESEARCH-DIRECTIVE.md` in full — its eight core research questions, required classification framework (§6), and required comparison matrix (§7).
**Companion document:** `LANE-1-PALANTIR-OSDK-PATTERN-EXTRACTION-KNOWLEDGE-BASE.md` — every finding below is cross-referenced against it, per the directive's own framing ("this research should answer a different question from the Palantir pass").
**Purpose:** Extract Neo4j's ontology-based semantic-layer and GraphRAG patterns for how ontology-backed meaning is *selected, grounded, and presented to agents* — distinct from Palantir's contribution on how ontology capabilities are *typed and exposed*. This is the final broad external-pattern pass before SGSL v0 contract design (directive §9).

**Do not build from this document.** It is a research artifact. Implementation architecture is still frozen by the FIB → PRD → EXEC chain.

---

## 1. Method and source-confidence notes

Four parallel investigations each owned one primary Neo4j source plus its related secondary sources, per the directive's own P1–P4/S1–S5 grouping: (A) the Enterprise Knowledge Layer article + Google Cloud knowledge-layer piece, (B) the text-to-SQL semantic-layer article, (C) "The Payload" memory/semantic-layer article, and (D) GraphRAG-in-action plus the GraphRAG Python package, ecosystem tools, and agentic-RAG overview. Each stream was required to read the Palantir KB *before* writing its report, so comparisons were live constraints on the research rather than a bolt-on afterthought.

Two confidence notes carry through the whole document:

- **"Neo4j" is not one governance posture.** Stream A and stream D independently found that Neo4j's own *aspirational* architecture writing (the Knowledge Layer blog) argues for exactly SGSL's boundary discipline, while Neo4j's *actual shipped* MCP tooling (`get-schema`/`read-cypher`/`write-cypher`, confirmed via the official `neo4j/mcp` GitHub repo and corroborated independently by a second stream via a different blog post) exposes raw Cypher execution with no per-capability allowlist — the literal anti-pattern (AP-L1-01) the blog itself argues against. This split is preserved throughout rather than flattened into one verdict.
- **Stream A's primary source required four chunked extraction passes** (Tavily's single-shot extract returned partial content); stream C's primary source was retrieved complete via a cached search result after the extract/crawl tools returned only fragments. Both are noted as high-confidence once assembled, but the retrieval friction itself is logged here for transparency.

---

## 2. Neo4j pattern catalog

Fourteen classified patterns, organized by source stream. Format per the directive's required framework (§6): **PATTERN / SOURCE / CLASSIFICATION / RECOMMENDATION / LANE 1 CONCERN.**

### 2.1 — From the Enterprise Knowledge Layer + Google Cloud article (Stream A)

**2.1.1 — Three-part Knowledge Layer: ontology + external data-in-place + memory**
SOURCE: [neo4j.com/blog/agentic-ai/enterprise-knowledge-layer](https://neo4j.com/blog/agentic-ai/enterprise-knowledge-layer/)
CLASSIFICATION: reusable semantic-layer policy pattern (ontology+substrate half); SGSL-specific-by-deliberate-exclusion (memory half).
RECOMMENDATION: adopt-intent-only for ontology+substrate; **reject/defer** the memory component (see 2.1.5, and §2.3 below).
LANE 1 CONCERN: overall substrate framing — the Constitutional Graph occupies the "ontology" role.

**2.1.2 — Federated governance: domain teams own local meaning, a platform team owns substrate mechanics, a cross-domain function sets global rules enforced computationally at query time, not in a review cycle**
SOURCE: same.
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: adopt-intent-only. SGSL v0 has one exemplar and one governance authority (ADR-064/065), so the multi-domain federation problem doesn't exist yet — but the framing that **policy enforcement is computational and inline to resolution, not an offline audit step**, is good precedent for `evaluate_seam` returning findings as part of one resolution call.
LANE 1 CONCERN: `evaluate_seam` design philosophy.

**2.1.3 — Query-in-place / no-copy federation across live external systems**
SOURCE: same.
CLASSIFICATION: adjacent pattern — out of Lane 1 v0 scope.
RECOMMENDATION: defer. Solves a multi-source federation problem SGSL doesn't have (one constitutional graph, not N external platforms).
LANE 1 CONCERN: none directly; revisit only if the substrate ever federates multiple graphs.

**2.1.4 — Explicit resolution pipeline: interpret intent → select authoritative sources → route/generate queries → enforce policy inline → capture trace → update memory**
SOURCE: same.
CLASSIFICATION: reusable semantic-layer policy pattern (minus the memory step).
RECOMMENDATION: adopt the sequencing idea (policy enforcement inline, not bolted on) — minus "update memory," which SGSL v0 must not do.
LANE 1 CONCERN: `evaluate_seam`, `query_governance` resolution sequencing.

**2.1.5 — Memory as a distinct, writeback-enabled component: "the ontology holds what's possible; memory holds what's proven," updated after every agent interaction**
SOURCE: same.
CLASSIFICATION: **false friend / not applicable for SGSL v0.**
RECOMMENDATION: **reject.** This is exactly what the directive's P3 caveat and §8 anti-drift rules preemptively exclude. It also directly conflicts with SGSL's stricter invariant that observation ≠ authority and case state ≠ constitutional state — Neo4j's own architecture treats learned-from-agent-outcomes as safe to fold back into the shared substrate, which SGSL forbids categorically.
LANE 1 CONCERN: Authority Firewall (§13); §14 read-only posture. Cite as the clearest confirmed evidence that Neo4j's architecture is *looser* than SGSL requires, not a model to match.

**2.1.6 — Neo4j's actual shipped MCP tooling: `get-schema`, `read-cypher`, `write-cypher`, `list-gds-procedures` — raw Cypher executed verbatim from LLM-generated queries, gated only by a coarse `NEO4J_READ_ONLY` env flag**
SOURCE: [neo4j.com/labs/genai-ecosystem](https://neo4j.com/labs/genai-ecosystem/), [neo4j.com/blog/developer/model-context-protocol](https://neo4j.com/blog/developer/model-context-protocol/), official [github.com/neo4j/mcp](https://github.com/neo4j/mcp) — confirmed via four independent sources, high confidence.
CLASSIFICATION: **confirmed anti-pattern / false friend relative to the Knowledge Layer article's own stated philosophy.**
RECOMMENDATION: **reject** as a pattern to follow; **adopt as a documented cautionary contrast.** "Neo4j" is not one governance posture — the Knowledge Layer concept is aspirational architecture that would need to sit in front of exactly this kind of raw-Cypher MCP exposure to avoid the anti-pattern its own shipped tooling embodies today.
LANE 1 CONCERN: AP-L1-01 (Raw Graph as API) — a real, named, currently-shipping counter-example, not a hypothetical risk.

### 2.2 — From the text-to-SQL semantic-layer article (Stream B)

**2.2.1 — Three-stage narrow-then-traverse retrieval: (1) identify relevant tables via semantic similarity, (2) find joins only among the already-identified tables via weighted path-finding, (3) collect additional context for that narrowed set only**
SOURCE: [neo4j.com/blog/agentic-ai/how-a-neo4j-semantic-layer-makes-your-text-to-sql-agent-smarter-and-cheaper](https://neo4j.com/blog/agentic-ai/how-a-neo4j-semantic-layer-makes-your-text-to-sql-agent-smarter-and-cheaper/)
CLASSIFICATION: generic semantic-layer plumbing (the narrow-then-traverse *shape*) wrapping an SGSL-inapplicable mechanism (embedding-based step 1).
RECOMMENDATION: adopt-intent-only for step 1 (relevance narrowing before traversal — but without embeddings, per FIB §12); adopt the shape of steps 2–3 (traverse only from an already-identified entry set, never the whole graph).
LANE 1 CONCERN: `query_governance`, `get_evidence`.

**2.2.2 — Business glossary/taxonomy as a disambiguation layer (`HAS_TERM` edges forming a term taxonomy over the technical schema)**
SOURCE: same.
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: adapt — corroborating precedent, not new information. SGSL's vocabulary layer is the five-function API itself, not a separate glossary graph; no new build item.
LANE 1 CONCERN: `query_governance` vocabulary design.

**2.2.3 — Usage-weighted path preference: among structurally valid join paths, prefer the one used most often historically (mined `usedCount` from transaction logs, used as a path-finding weight)**
SOURCE: same.
CLASSIFICATION: **false friend / not applicable — flag strongly.**
RECOMMENDATION: **reject** for anything touching authority or evidence selection. For SQL join disambiguation this is a correctness-neutral tie-break (any valid join produces correct SQL). Transplanted into `trace_authority`/`evaluate_seam`, this is exactly the anti-pattern FIB §4 forbids: "implementation prevalence must never substitute for semantic authority," "graph reachability ≠ remediation scope," "topology is not authority."
LANE 1 CONCERN: Authority Firewall — a concrete, named mechanism to explicitly exclude, not just an abstract risk. **Do not let "most-traversed path" or "most common implementation site" stand in for "authoritative site" anywhere in SGSL, even as a soft signal.**

**2.2.4 — Graph mechanics fully hidden behind one opaque agent-facing tool call (identical agent chain/toolset whether backed by a YAML file or a full graph; the agent calls one tool and receives a pre-assembled JSON context blob, never Cypher or a traversal handle)**
SOURCE: same.
CLASSIFICATION: generic semantic-layer plumbing.
RECOMMENDATION: adopt — reinforces (does not extend) what's already in the Palantir KB (§2.2/§2.3: typed accessor hides traversal). Neo4j's version is coarser-grained — one tool → one JSON blob, versus Palantir's typed per-object/link accessors — which is actually a **closer structural match to SGSL's five-function contract** than Palantir's own model.
LANE 1 CONCERN: confirms (does not add to) the five-function API shape.

**2.2.5 — Negative finding: no stated result-ceiling or refusal-on-overflow discipline anywhere in this article**
CLASSIFICATION: gap, not a pattern.
RECOMMENDATION: n/a — flag as a confirmed absence so a future EXEC doesn't assume Neo4j supplies stronger result-bounding precedent than Palantir already does. It doesn't; Palantir's Object Sets (hard ceilings, throw-don't-truncate) remain the source for §16's fail-loud discipline.
LANE 1 CONCERN: §16 error taxonomy — no new input from this source.

### 2.3 — From "The Payload" memory/semantic-layer article (Stream C)

**2.3.1 — "The semantic layer is authored. Memory is earned." — two disjoint node-type subgraphs in one graph instance: catalog/description nodes (technical/business/operational metadata, populated only by scheduled connectors) vs. agent-memory nodes (Observation/QueryExecution/Learning, written by agents as a byproduct of working)**
SOURCE: [neo4j.com/blog/genai/the-payload-the-semantic-layer-memory-and-the-loop-that-fills-it](https://neo4j.com/blog/genai/the-payload-the-semantic-layer-memory-and-the-loop-that-fills-it/)
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: adopt-intent-only — confirms, doesn't add a new mechanism: separation between case state and constitutional state can be **structural** (disjoint node types/write paths within a shared substrate) rather than requiring physically separate stores.
LANE 1 CONCERN: `case state ≠ constitutional state`.

**2.3.2 — Candidate memory → automatic contradiction-check gate → mandatory human gate for ambiguous/user-scoped facts → only then folded into durable persona/system-prompt**
SOURCE: same.
CLASSIFICATION: SGSL-specific axis mismatch / false friend if imported wholesale.
RECOMMENDATION: **reject** the automatic-gate tier as a model for SGSL. SGSL is already stricter — zero automatic promotion of any inferred fact to authority, no narrow "does this contradict anything" fast path. Importing Neo4j's two-gate model would **weaken** SGSL's firewall, not strengthen it.
LANE 1 CONCERN: Authority Firewall — cautionary, not additive.

**2.3.3 — Rejected/superseded memory candidates lose their embedding (drop out of retrieval) but keep their text and provenance edges — "what the graph rejected and why is still there to audit"**
SOURCE: same.
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: **adopt-the-idea.** A rejected/`not_admissible` SGSL finding should retain its full evidence trace for audit even though it's not "live," rather than being discarded.
LANE 1 CONCERN: P3 evidence traceability; `get_evidence` for non-conformant/rejected results.

**2.3.4 — Extraction reads conversation text into durable memory, never tool outputs directly, because tool output is "attacker-reachable"; structured tool results instead land as typed, ID-anchored, provenance-tracked nodes**
SOURCE: same.
CLASSIFICATION: reusable semantic-layer policy pattern (security-boundary framing).
RECOMMENDATION: adopt-intent-only — already SGSL's own posture (reference-architecture §12: evidence must remain first-class; implementation evidence stays an observation until semantic relevance is established). Cite as independent confirmation, not a new requirement.
LANE 1 CONCERN: `get_evidence`, implementation-observation handling.

**2.3.5 — The entire write-side loop: episodic timeline, tool-error consolidation, learning extraction, reflection/persona-rewrite pass**
SOURCE: same.
CLASSIFICATION: SGSL-specific / no analogue applicable — adjacent pattern, out of Lane 1 v0 scope.
RECOMMENDATION: **reject wholesale** for Lane 1 v0. An explicit memory/self-learning writeback system; SGSL v0 is read-only with respect to constitutional authority (FIB §8), and this maps to Lane 2/3 case-state concerns at best, never the constitutional graph.
LANE 1 CONCERN: boundary preservation (P4) — explicit out-of-scope confirmation.

### 2.4 — From GraphRAG-in-action + the GraphRAG Python package (Stream D)

**2.4.1 — Named retrieval-function packaging (a bounded Cypher-construction function wrapped as a named, typed capability, e.g. `answer_aggregation_question()`, never raw Cypher exposed to the agent)**
SOURCE: [neo4j.com/blog/developer/graphrag-in-action](https://neo4j.com/blog/developer/graphrag-in-action/); [neo4j.com/blog/developer/agentic-graphrag-for-commercial-contracts](https://neo4j.com/blog/developer/agentic-graphrag-for-commercial-contracts)
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: **adopt** — a **third independent lineage** (after SHACL and Palantir OSDK) converging on "expose one named, typed function per bounded question, never a query language." Reinforces, does not extend, SGSL's existing five-function contract design.
LANE 1 CONCERN: `get_evidence`/`query_governance`.

**2.4.2 — Two-tier typed result: `RetrieverResult{items: [RetrieverResultItem{content, metadata}], metadata}` — per-item metadata (score, nodeLabels, id) distinct from result-level metadata (e.g. the generated Cypher query that produced the whole set)**
SOURCE: [neo4j.com/docs/neo4j-graphrag-python/current/types.html](https://neo4j.com/docs/neo4j-graphrag-python/current/types.html)
CLASSIFICATION: reusable semantic-layer policy pattern.
RECOMMENDATION: **adopt — this is the strongest finding in this document.** See §3 below for the full cross-validation against the Palantir KB's §2.8 SHACL gap.
LANE 1 CONCERN: `get_evidence`, `traversal_evidence`, structured finding schema.

**2.4.3 — `RawSearchResult` → `RetrieverResult` normalization boundary: the driver's raw `Record` objects are never handed to the agent; a Retriever class transforms them into the stable typed shape first**
SOURCE: same; [neo4j.com/blog/developer/get-started-graphrag-python-package](https://neo4j.com/blog/developer/get-started-graphrag-python-package/)
CLASSIFICATION: generic semantic-layer plumbing.
RECOMMENDATION: adopt-intent-only — a **third independent confirmation** (after the Palantir KB's OMS→typed-client pattern and its Phonograph→Object-Storage-v2 migration precedent) that "raw driver/storage output never crosses the agent boundary unmediated" is industry-standard, not an SGSL-specific invention.
LANE 1 CONCERN: P5 storage abstraction.

**2.4.4 — Vector-similarity confidence score attached to each retrieved item (e.g. `score: 0.92`)**
SOURCE: [neo4j.com/blog/developer/hybrid-retrieval-graphrag-python-package](https://neo4j.com/blog/developer/hybrid-retrieval-graphrag-python-package)
CLASSIFICATION: false friend / not applicable as implemented; the underlying principle survives.
RECOMMENDATION: **reject the mechanism** (embeddings/vector search are explicitly out of Lane 1 v0 scope, FIB §12), **adopt intent only**. The surviving principle — "each evidence item should carry a confidence/certainty indicator" — is already satisfied by SGSL's deterministic `observation_status`/`authority_status` fields (ADR-065); no new mechanism needed.
LANE 1 CONCERN: evidence confidence indicators.

**2.4.5 — MCP Neo4j Cypher server exposing `read-neo4j-cypher`/`write-neo4j-cypher`: an agent can generate and execute arbitrary Cypher against a dynamically-fetched live schema**
SOURCE: [neo4j.com/blog/developer/graphrag-in-action-know-your-customer](https://neo4j.com/blog/developer/graphrag-in-action-know-your-customer)
CLASSIFICATION: false friend / not applicable.
RECOMMENDATION: **reject.** A second, independent confirmation (alongside 2.1.6) that Neo4j's own shipped MCP tooling is **more permissive than Palantir's OMCP curated-allowlist model** — free-form query generation over dynamically-fetched schema, not a bounded set of named capabilities. Cite explicitly as "Neo4j provides a counter-example, not a precedent, here," so a future reader doesn't assume all of Neo4j's agent-facing tooling is safe to mirror just because the vendor's own marketing describes a bounded architecture.
LANE 1 CONCERN: AP-L1-01 — second confirmed real-world counter-example.

**2.4.6 — ReAct loop (Thought → Action/retrieval-call → Observation) exposing the retrieval path as part of an auditable trace**
SOURCE: [neo4j.com/blog/agentic-ai/what-is-agentic-rag](https://neo4j.com/blog/agentic-ai/what-is-agentic-rag/)
CLASSIFICATION: SGSL-specific relevance is narrow; mostly adjacent.
RECOMMENDATION: adopt-intent-only (evidence-trace transparency — restates, does not extend, the existing P3 evidence-traceability proof obligation); **reject** the loop mechanism itself — multi-round retrieval/reasoning is agent-orchestration behavior, explicitly Lane 2 territory the directive instructs not to reopen from this source.
LANE 1 CONCERN: none beyond confirming P3.

**2.4.7 — Router RAG: selecting among multiple retrieval sources by query type rather than querying every source for every request**
SOURCE: same.
CLASSIFICATION: adjacent pattern — out of Lane 1 v0 scope.
RECOMMENDATION: defer. Lane 1 v0 has exactly one exemplar (`e3`); there is nothing to route between yet. Revisit only if a second seam is ever opened — a separately-gated event (FIB §13).
LANE 1 CONCERN: none currently.

---

## 3. Palantir ↔ Neo4j ↔ SGSL comparison

### 3.1 The headline cross-validation: per-finding evidence binding

The single most load-bearing result of this pass is that **two unrelated lineages converge on the same schema requirement**, independently of each other:

| Lineage | Mechanism | What it requires |
|---|---|---|
| W3C SHACL (already in Palantir KB §2.8) | `sh:ValidationResult` | Mandatory `sh:focusNode` **per result** — every validation result names its own subject, not just an envelope-level one. |
| Neo4j GraphRAG (this KB §2.4.2) | `RetrieverResultItem` | Mandatory `id`/`nodeLabels` **per item**, distinct from the result-level `metadata` — every retrieved item names its own source, not just the query-level provenance. |

SHACL is a 2017 W3C Recommendation with an RDF/graph-validation lineage; Neo4j's GraphRAG package is a 2024-era, entirely separate Python retrieval library. Neither influenced the other. Both independently concluded that **an envelope-level subject/query identifier is insufficient — every individual evidence item needs its own binding.**

This raises the Palantir KB's `focus_ref`-per-finding recommendation (§2.8, previously "one precedent, adopt") to **cross-validated by two independent precedents** — the eventual schema-freeze PRD should cite both together, since two convergent unrelated lineages is materially stronger justification than either alone.

### 3.2 A genuinely new addition beyond the Palantir pass: derivation provenance

Neo4j's `RetrieverResult.metadata` (result-level, e.g. "the generated Cypher query that produced this set") surfaces something the Palantir KB did not extract: a field for **how a conclusion was mechanically derived** — which deterministic query or rule ran — distinct from `evidence_refs` (which cite *what supports* a conclusion). Lane 1's provisional contract (FIB §6) already has `traversal_evidence` as a list, but nothing currently distinguishes "the facts that support this" from "the specific mechanical operation that produced this." This is a concrete, additive recommendation for the schema-freeze PRD to consider — not a restatement of Palantir findings.

### 3.3 Storage-abstraction discipline: now confirmed three times

Palantir OSDK KB §2.4 already established this via two Palantir-internal precedents (OMS metadata → generated types; the Phonograph → Object Storage v2 migration with zero public-contract change). Neo4j's `RawSearchResult → RetrieverResult` normalization boundary (§2.4.3) is a **third, independent** confirmation from an unrelated vendor and technology stack: raw driver/storage output never crosses the agent boundary unmediated. Three convergent precedents make "MultiDiGraph stays internal" (reference-architecture §15) a well-supported industry norm, not merely SGSL's own preference.

### 3.4 Context projection: complementary, not redundant

Palantir's Object Sets (KB §2.3) enforce a **static, admin-configured, always-on boundary**: a `Searchable`-flagged allowlist plus hard ceilings that throw. Neo4j's text-to-SQL narrowing (§2.2.1) is a **dynamic, per-request boundary**: for *this specific* question, compute which subset of an already-broader allowed universe is relevant right now. Palantir answers "what's in bounds, ever"; Neo4j answers "what's relevant, this time." **Lane 1 v0 needs only the Palantir half** — its outer boundary (the single `e3` exemplar) is already narrow enough that per-request relevance-selection has nothing left to do. The Neo4j-style inner mechanism becomes relevant only if Lane 1 ever generalizes past `e3`, which is explicitly gated (FIB §13) and is a forward-looking note, not a v0 design requirement.

### 3.5 The allowlist comparison: Neo4j's own tooling strengthens the case for Palantir's model, not the reverse

Both stream A (2.1.6) and stream D (2.4.5) independently found that Neo4j's actual shipped agent-facing tooling (`read/write-cypher`, gated only by a coarse read-only environment flag) is **more permissive** than Palantir's OMCP application-restriction allowlist (Palantir KB §2.7). Neo4j's own aspirational prose about a governed "Knowledge Layer" does not describe what its shipped MCP servers actually enforce. Net effect: this comparison **strengthens, not weakens**, the Palantir KB's existing recommendation to adopt OMCP's curated-allowlist model as a literal Lane 1 design rule.

### 3.6 Where Neo4j's own posture is measurably looser than SGSL's requirement

Two confirmed cases, both already logged as rejections above (2.1.5, 2.3.2): Neo4j's memory-as-substrate concept treats agent-derived facts as eligible for durable promotion into shared truth (gated by an automatic contradiction-check plus human review); SGSL permits **zero** automatic promotion of any inferred fact to authority, with no narrow fast-path at all. Neo4j is not a stricter or equal precedent for the Authority Firewall — it is a looser one, useful only as a cautionary contrast.

---

## 4. Consolidated reuse matrix

| Pattern | Neo4j mechanism | Palantir analogue | SGSL classification | Recommendation | SGSL target |
|---|---|---|---|---|---|
| Ontology + substrate separation | Knowledge Layer's ontology/data/memory split (2.1.1) | Ontology-object model behind stable contract | reusable semantic-layer policy pattern | adopt intent (ontology+substrate); reject (memory) | overall substrate framing |
| Inline policy enforcement | Federated governance, computational at query time (2.1.2, 2.1.4) | Actions' validate-before-execute (OSDK KB §2.5) | reusable policy pattern | adopt-the-idea | `evaluate_seam` |
| Agent-derived memory as promotable substrate | "Ontology holds what's possible; memory holds what's proven" (2.1.5) | No analogue — OSDK has no memory layer | false friend | reject | Authority Firewall |
| Raw Cypher MCP tooling | `read-cypher`/`write-cypher`, coarse env-flag gating (2.1.6, 2.4.5) | OMCP curated allowlist (OSDK KB §2.7) | confirmed anti-pattern | reject; cite as counter-example | AP-L1-01 |
| Narrow-then-traverse context projection | Semantic search → path-find among identified tables (2.2.1) | Object Set allowlist + hard ceilings (OSDK KB §2.3) | generic plumbing, complementary not redundant | adopt intent only (no embeddings); Palantir's static allowlist already covers v0 | `query_governance` — relevant only past `e3` |
| Usage-weighted authority proxy | `usedCount`-weighted path preference (2.2.3) | No analogue | false friend | reject strongly | Authority Firewall |
| Opaque single-tool-call abstraction | One agent tool, one JSON context blob (2.2.4) | Typed per-object/link accessor (OSDK KB §2.2) | generic plumbing | adopt — closer match to 5-fn contract than Palantir's own model | five-function API shape |
| Structural (not physical) case/constitutional separation | Disjoint node types/write paths (2.3.1) | No direct analogue | reusable policy pattern | adopt intent only | `case state ≠ constitutional state` |
| Automatic memory-promotion gate | Contradiction-check + human review (2.3.2) | No analogue — stricter, zero-automatic-promotion | false friend, weaker than SGSL | reject as model | Authority Firewall |
| Retain rejected findings' evidence | Superseded candidates keep text/provenance (2.3.3) | No analogue | reusable policy pattern | adopt-the-idea | `get_evidence` for rejected outcomes |
| Tool-output never becomes durable belief directly | Conversation-text-only extraction (2.3.4) | Reference-architecture §12 evidence-first-class | reusable, independently confirms existing SGSL posture | adopt intent only | implementation-observation handling |
| Named bounded retrieval functions | Semantic Kernel Plugin wrapping Cypher functions (2.4.1) | Object Sets; Actions | reusable policy pattern — 3rd lineage | adopt | `get_evidence`/`query_governance` |
| Two-tier typed evidence result | `RetrieverResult`/`RetrieverResultItem` (2.4.2) | SHACL `sh:focusNode` (OSDK KB §2.8) | **directly reusable — cross-validated twice** | **adopt — priority item** | finding schema, `focus_ref` |
| Raw-driver-output normalization | `RawSearchResult → RetrieverResult` (2.4.3) | OMS→typed-client; Phonograph→OSv2 (OSDK KB §2.1, §2.4) | generic plumbing — 3rd confirmation | adopt intent only | storage abstraction (§15) |
| Vector-similarity confidence score | `score: 0.92` per item (2.4.4) | No analogue needed | false friend as-implemented; principle already covered | reject mechanism, adopt intent only | evidence confidence — already satisfied |
| ReAct loop / retrieval-trace transparency | Thought→Action→Observation (2.4.6) | No analogue | mostly adjacent | adopt intent only (trace transparency); reject loop | restates P3, adds nothing new |
| Router RAG | Source selection by query type (2.4.7) | No analogue | adjacent, out of scope | defer | none until 2nd seam (gated) |

---

## 5. Recommended Lane 1 contract adjustments

Concrete, additive recommendations for the eventual `semantic_mediation` schema-freeze PRD (FIB §6), ranked by how strongly this pass supports them:

1. **Add a per-finding `focus_ref` (or equivalent subject-binding field).** Now cross-validated by two independent lineages (SHACL `sh:focusNode`, Neo4j `RetrieverResultItem.id`/`nodeLabels`) — carried forward from the Palantir KB §2.8 but now with materially stronger justification. Cite both precedents together.
2. **Add a derivation-provenance field distinct from `evidence_refs`.** New in this pass (§3.2 above) — a structured record of *which deterministic query/rule* produced a conclusion, separate from *what facts support* it. Not previously identified in the Palantir pass.
3. **Retain evidence traces for rejected/`not_admissible` outcomes**, not only conformant ones (§2.3.3) — supports audit of what SGSL declined to admit and why, without resurrecting the rejected conclusion as live state.
4. **Phrase `next_capability` more strictly than Neo4j's own routing language.** Stream A flagged that the Knowledge Layer article's "points the agent there to query in place" reads more directive than SGSL's "advisory only" stance (FIB §5.2) — the eventual schema/prose should not drift toward that framing even by accident.
5. **Do not add any embedding-based relevance-narrowing step**, even though Neo4j's text-to-SQL narrowing pattern is legitimate in its own domain — Lane 1 v0's single-exemplar scope already achieves the same narrowing for free, and FIB §12 forbids embeddings outright.

---

## 6. Confirmed anti-patterns / false friends

These are the patterns this pass explicitly rejects, stated once each for citation in a future PRD/EXEC's own anti-pattern section:

- **Raw Cypher MCP exposure** (`get-schema`/`read-cypher`/`write-cypher`, confirmed twice, §2.1.6 and §2.4.5) — AP-L1-01 in the wild, not a hypothetical.
- **Usage/prevalence-weighted authority selection** (§2.2.3) — "most-traversed path" or "most common implementation site" must never stand in for "authoritative site."
- **Automatic memory-to-authority promotion**, even gated by a contradiction-check plus human review (§2.3.2) — weaker than SGSL's own zero-automatic-promotion stance; not a floor to match, a ceiling to stay below.
- **Agent-derived memory folded back into the shared governed substrate** (§2.1.5) — conflicts directly with observation ≠ authority.
- **Vector-similarity confidence scores as the evidence-confidence mechanism** (§2.4.4) — the underlying need (per-item confidence) is already met by `observation_status`/`authority_status`; the embeddings machinery itself is out of scope.
- **The full memory write-side loop** (episodic timeline, learning extraction, reflection/persona-rewrite, §2.3.5) — Lane 2/3 territory at best, never Lane 1's constitutional graph.

---

## 7. Open gaps

- **Router RAG and multi-source selection (§2.4.7)** have no current Lane 1 application (single exemplar) but should be revisited if/when a second seam is opened under a separately-gated FIB — not before.
- **The derivation-provenance field proposed in §3.2/§5.2** is a new recommendation from this pass alone; it has not been cross-validated against a third precedent the way the `focus_ref` field has. Treat it as a good candidate, not yet as strongly evidenced as the two-lineage findings.
- **Stream A's retrieval friction** (four chunked passes needed for the primary Knowledge Layer article) means the extraction, while complete, took more reconstruction than the other three streams — if that article materially changes before EXEC authoring, re-verify rather than assume the assembled text is still current.
- Neither this pass nor the Palantir pass found a **direct precedent for SGSL's §16 runtime error/uncertainty taxonomy** (`SUPPORTED+CONTESTED`, `INSUFFICIENT_EVIDENCE`, etc.) — Neo4j's sources add nothing here beyond what OSDK KB §2.10 already concluded (medium confidence, absence-of-precedent). This remains confirmed SGSL-specific and should be built as originally specified.

---

## 8. Final implementation implications

Restating the directive's own framing (§11), now filled in with what this pass actually found:

```text
PALANTIR
teaches us how ontology capabilities can be typed and exposed safely —
typed accessors, curated allowlists, validate-before-execute, storage
hidden behind a stable object contract.

NEO4J
teaches us how ontology-backed meaning can select and ground relevant
context — narrow-then-traverse retrieval, two-tier evidence results with
per-item subject binding, named bounded retrieval functions, structural
(not physical) separation of governed knowledge from agent-derived memory —
and, via its own shipped tooling, a real-world cautionary example of what
happens when that discipline is not actually enforced.

SGSL
adds the software-governance semantics and authority discipline specific
to d3lt: the observation-vs-ratification firewall, zero-automatic-promotion
of inferred facts, and the runtime uncertainty taxonomy — none of which
either external ecosystem supplies a precedent for, confirming (not just
asserting) that this is where SGSL's actual value concentrates.
```

Answering the directive's five stopping-rule questions (§9) directly:

1. **What semantic-layer responsibilities can be reused?** Ontology/substrate separation, inline (not offline) policy enforcement, named bounded retrieval functions, the two-tier typed evidence result, and the raw-output normalization boundary.
2. **What bounded-context projection mechanisms are useful?** The narrow-then-traverse *discipline*, but not its embedding-based implementation — and Lane 1 v0 doesn't need it at all yet, since the `e3` exemplar scope already provides equivalent narrowing.
3. **What evidence/provenance patterns improve SGSL?** The cross-validated `focus_ref`-per-finding requirement (§3.1) and the new derivation-provenance field proposal (§3.2) are the two concrete, actionable schema improvements from this pass.
4. **What does Neo4j add beyond the completed Palantir research?** A second and third independent confirmation of storage-abstraction discipline, a genuinely new evidence-schema field idea, and — distinctly — a real-world demonstration that a vendor's aspirational governance narrative and its actual shipped tooling can diverge, which is itself a useful caution for how this whole research program's outputs should be read.
5. **What SGSL responsibilities remain genuinely specific to software governance?** The Authority Firewall (reinforced, not overturned, by this pass — Neo4j's memory-promotion model is a looser cousin, not a precedent) and the §16 runtime uncertainty taxonomy (still unaddressed by either ecosystem).

Per the directive's success criterion (§11): this research clarifies rather than blurs the Palantir/Neo4j/SGSL boundary, and it does not merely survey Neo4j features — every extracted pattern is tied to a specific SGSL concern, classified, and either adopted, adapted, or explicitly rejected with reasoning.
