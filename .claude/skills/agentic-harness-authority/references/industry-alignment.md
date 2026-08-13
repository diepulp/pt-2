# Industry Alignment — Prior Art, Refinements, Tooling Posture

Source of record: `30-reference/RESEARCH-graph-harness-industry-alignment.md` — the **compass**, NON-authoritative for scope (the FIB decides what is v0). Use this to answer "which industry pattern is this?" and "should we use X?" fast.

> **Verify before you rule.** This table is a point-in-time snapshot and can drift. When a question turns on a framework's *current* posture or a library's *real* API (Backstage, LinkML, NetworkX, Kuzu, OPA, Spec Kit, Graphiti/Zep, jsonschema), confirm with **`context7`** (`resolve-library-id` → `query-docs`); for cross-framework or "is this still consensus" claims, use **`tavily`** (`tavily_search` / `tavily_research`). Cite the source and pair every external fact with the arc's *disposition* below (adopted / §16-deferred / deleted) so the reader sees both. Grounding sharpens conceptual accuracy — it never re-decides scope. If you cannot verify, mark the claim `inferred` or `unknown`.

**The verdict:** the arc independently reconstructed the strongest current industry consensus for machine-readable governance, and is *ahead* of practice on evidence-typed edges, admission rulings, and the confidence taxonomy. **The novel composite worth naming and protecting:** a *graph-shaped* constitution issuing *admission rulings* with per-edge obligation → failure-detection → recovery status. No surveyed framework combines all three.

## The five named prior-art pillars (cite when explaining the arc)

| Concept | Prior art | What the arc borrows | Status |
|---|---|---|---|
| **Git-managed catalog authority** | **Backstage Software Catalog** — Git YAML is source of truth; the catalog is "a cache, not the master record"; automation bootstraps, humans maintain | Git-versioned YAML = authority; NetworkX graph = derived cache; entity-format & MCP *patterns* only (Backstage-as-platform is too heavy) | Core posture (directive §3, §5.1) |
| **Spec Kit constitutional principles** | **GitHub Spec Kit** `constitution.md` — immutable principles consulted at every `/plan` gate | A constitution consulted before work is admitted — but made a *graph*, not flat prose (the genuine novelty) | Adopted; arc goes further |
| **GraphRAG canned traversals** | Production GraphRAG — parameterized query templates per recurring question class; anchor-then-traverse with neighborhood caps | The 12 canned read-only traversals in `queries.py` instead of free-form access (directive §4.3) | Adopted & built (Phase 3; golden now **12/12** GREEN) |
| **Provenance-aware graph memory** | **Zep/Graphiti** bi-temporal knowledge graphs (arXiv 2501.13956) — invalidation-not-deletion; provenance captures the *retrieval trajectory* | Bi-temporal fields; `traversal_evidence` (the *path* is the justification); `graph_version` pinning | Fields adopted v0; temporal *query tooling* §16-deferred |
| **Policy-as-code enforcement gates** | OPA/Conftest, Harness governance, architecture **fitness functions** (Ford/Parsons/Kua) | Admission rulings as the enforcement artifact; four named enforcement points | Only *before-generation* (the ruling) is v0; the other three §16-deferred |

## The ten refinements (R1–R10) — disposition (answer "is R-x in scope?" instantly)

**Rule:** research items enter v0 only as near-zero-cost guardrails (FIB §7.1, §12); anything with its own build surface is behind the §16 gate.

- **R1 Map federation** — RESOLVED. "One fact, one file": organism graph = super-map; `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` = maturity overlay; SRM = prose ownership authority; GitNexus = code overlay (never authoritative). Join keys pinned to as-built ids via `MAPPING-001 §1` (sole ID authority). Register *re-keying* is §16-deferred but its target is decision-free.
- **R2 Bi-temporal supersession** — fields ADOPTED v0; query tooling DEFERRED (§16).
- **R3 Traversal-path provenance + graph-version pinning** — ADOPTED (`traversal_evidence`, `graph_version` / `graph_artifact_sha`).
- **R4 Four enforcement points** — only admission (before-generation) is v0; during-design / at-PR / at-merge are §16-deferred fitness functions.
- **R5 GitNexus as implementation overlay** (`implementation_anchors`, drift detection) — DEFERRED (§16).
- **R6 Schema toolchain** — v0 = JSON Schema (`organism.schema.json`) validated; **LinkML** = named graduation path, build-never-maybe-later; NetworkX correct for v0; Neo4j out; Kuzu/LadybugDB only if Cypher becomes real. Language: **Python/NetworkX ratified** (not inherited) over the TS/graphology/Zod alternative.
- **R7 Delete RAG from v0** — DELETED (not deferred). Evidence = repo-relative paths with anchors (`docs/adr/ADR-024.md#inv-8`); Read/Grep is the retrieval layer. Reopen only on a concrete demo that evidence lookup fails without it.
- **R8 Golden-question eval set** — ADOPTED & built (`golden_questions.yaml`, `run_golden.py`).
- **R9 Vocabulary** — "six interrogatives" (Zachman as inspiration, not a 6×6 target); optional DDD context-map fields (`published_language`, `customer_supplier`, `conformist`, `anticorruption_layer`, `shared_kernel`) on relationship cards.
- **R10 Memory layering** — episodic *proposes* deltas; semantic (constitution + graph) is *ratified true*; community (header + invariants) is *what it means*. Episodes never *are* the graph.

## Tooling posture (answer "should we use X?")

- **Use in v0:** PyYAML + `jsonschema` (Draft 2020-12) + NetworkX + pytest. Nothing else.
- **Evaluated & deferred / rejected:** LinkML (schema graduation), Kuzu/LadybugDB (only if Cypher), Neo4j (out), Graphiti/Zep (concepts borrowed, runtime not needed — our graph is *curated*, not extracted), MS GraphRAG / LlamaIndex KG (wrong shape — built for auto-extraction, which the authority model forbids), Backstage/EventCatalog (too heavy as platforms), OPA/Rego (Python asserts + golden questions cover v0).
