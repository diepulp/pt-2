---
artifact: research findings (answers the directive; NOT a FIB, NOT authorization, NO implementation)
answers: ARCH-RESEARCH-DIRECTIVE-SEMANTIC-SUBSTRATE-HARNESS-AUGMENTATION.md
date: 2026-09-28
status: PROVISIONAL / FOR REVIEW
method: repo probes measured 2026-09-28 + external documentation fetched 2026-09-28 (context7, tavily, primary docs)
consulted: agentic-harness-authority (current-state + gates), split-brain-authority (fracture taxonomy),
           delt-python-harness (proof discipline + package boundary), devils-advocate (adversarial pass)
---

# Research Findings — Semantic Substrate & Harness Augmentation

## 0. Headline

> **The substrate the directive hypothesises is not missing. It is ratified, unpopulated, and unread by any
> program.** SRL §10 already defines a structured semantic declaration format with typed permission edges.
> It holds **6 admitted terms in 1 domain**, and **no code parses it as structure**. The organism graph is
> not that substrate and should not become it: it holds **1 `authored_meaning` node out of 47**.

The smallest coherent move is therefore not to build an ontology. It is to **machine-read the canon that is
already ratified, join it to implementation facts that are not yet extracted, and bind one control so the
result cannot be routed around**. Every external technology the directive names is either already
dispositioned by this project's own prior research or fails precisely at the SQL/semantic-authority boundary
where the damage actually is.

**One result governs the whole report, derived from the frozen oracle rather than from architecture taste:**
the minimum capability cover of the must-hit set is exactly three capabilities, and one of them is not
mechanisable at all.

---

## 0a. Corrections to the current-state record (verified 2026-09-28)

Filed first, because several downstream documents inherit these claims. The directive's posture rule —
*"Do not infer capabilities from artifact names"* — applies to our own planning documents too.

| # | Claim on record | Status | Evidence |
|---|---|---|---|
| C-1 | `agentic-harness-authority`: the `e3` dual-swim-lane experiment is **ACTIVE**, blocked on H-2 | **STALE** | `loyalty-canonization/90-status/E3-CLOSURE-RECORD.md` — FAIL-CLOSED 2026-09-17 *before bifurcation*; H-2 never decided; ledger closed with "No further rows will be added" |
| C-2 | AM-02 §1: `bound_evidence: []` on **every** invariant | **FALSE as written** | 3 `control_coverage` blocks; `inv-ledger-balance-conservation` carries **1** bound entry (append-only ledger RLS, `20251213003000:224-236`). The other two are empty. The *pattern* AM-02 describes is real; the universal quantifier is not |
| C-3 | AM-02 §1.1: SIGP §7.5/§7.2/§7.6/§7.1 "ask precisely the questions that would have surfaced SA-1" | **OVERCLAIM** | §7.5's questions are **intra-domain** ("does the same term mean different things in code, UI, docs, and operator speech?"). None asks *"is this term already reserved by a ratified decision elsewhere in canon?"* — which is what SA-1 requires. §7.2 *does* ask the ownership question that reaches SC-1, **but only if the reviewer manually looks up the SRM** |
| C-4 | — (new) | **NEW DEFECT** | **7 duplicate ADR IDs**: ADR-002, 024, 028, 030, 044, 045, 064. Two distinct `ADR-064-*.md` files exist. AM-02 recorded status-value chaos (`Acceptedq`); ID collision is unrecorded and breaks any index keyed by ADR id |
| C-5 | AM-15: `srl_intake_lint.py` is "a working deterministic preflight" | **TRUE, and unbound** | Wired to **zero** pre-commit hooks and **zero** CI workflows. Referenced only in a build-pipeline checkpoint JSON and in the SRL record's own prose. Meanwhile 8 pre-commit hooks + 7 CI workflows prove the substrate *can* bind |
| C-6 | — (new) | **NEW** | `srl_intake_lint.py` implements **only** SRL §11 check 3 (ambiguity phrase scan). Checks 1 (owner binding) and 2 (record completeness) are **specified and unimplemented**. It opens `.yaml` as **text**, never as structure |

C-3 is the most consequential. It moves the diagnosis off both of the directive's leading candidates:
the failure is not "no ontology" and not "bad procedure" — **SIGP asks most of the right questions, and
answering them requires cross-canon lookups that no tool performs.** The gap is a *lookup index*, not a
*representation*.

---

## 1. Deliverable 1 — Current-State Architecture Map

Status vocabulary per the directive §3: **implemented** · **specified** · **prototyped** · **planned** ·
**historical**.

| Component | Responsibility | Knowledge represented | Source of authority | Machine-accessible? | Mutation model | Provenance model | Status | Overlap |
|---|---|---|---|---|---|---|---|---|
| **SIGP** (`70-governance/SIGP/`) | Diagnostic protocol — detect existing fracture, rate S0–S5, contain | 7 diagnostic passes, 10 fracture types, 4 output kinds, 10 mandatory triggers | Human prose; status **"Proposed canonical protocol"** since 2026-05-17 | **NO** — 0 graph nodes; 0 hooks; 0 CI; 0 scripts reference it | Manual doc edit | None | **specified**, never bound | Fracture taxonomy ≡ `split-brain-authority` §2; trigger list overlaps ADR-058 FCTSS |
| **SRL** (`20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md`) | Meaning ledger — term → owner, class, authority posture, boundary contract, forbidden re-derivation, enforcement hook | 8-field admission rule; **8-value closed class registry**; 8 enforcement rules; **§10 record shape (YAML)**; §11 three-check preflight | Canonical (2026-05-29) | **Format yes, content no** — §10 is parseable YAML; **nothing parses it** | Human ADR-backed admission (§9.1–9.3) | `adr_basis[]` per term | **implemented as format; 1 record populated** | §10 `may_be_authored_by` duplicates SRM ownership semantics at term granularity |
| **SRL-TIA-001** | The only extension record | **6 admitted terms**, 8 legacy aliases, 6 semantic laws, preflight result | SRL §8 registry, status `canonical` | Parseable YAML, unparsed | Human | `scanner_version`, `hard_fail_count` | **implemented** (1 of N domains) | — |
| **`srl_intake_lint.py`** | Deterministic ambiguity preflight | 8 hard-fail phrases, all TIA `drop` vocabulary | SRL Rule 8 | **YES** — exits nonzero | Edit the hardcoded table | `SCANNER_VERSION` string | **implemented, unbound, single-domain** | The project's *only* working semantic gate |
| **SRM** | Table/service write ownership | 1,238 lines; owner per table; invariants | Canonical | Prose only | Human | Anchors | **implemented (prose)** | Ownership at table grain; SRL is at term grain |
| **Organism graph** (`D3LT-ORGANISM-GRAPH-v0.yaml`) | Constitutional projection — organs, invariants, fractures, regulation | **47 nodes / 34 edge entries** (validator reports 17 organs / 22 constitution edges / 8 fractures); node types: organ 17, invariant 9, fracture 8, regulatory_mechanism 4, **authored_meaning 1** | Hand-ratified YAML; `graph_version 0.1.0` | **YES** — `queries.py`, 16 read functions, NetworkX | **Human only.** No governed mutation path exists | `evidence_item.source_type` ∈ {srm, adr, fib, prd, sec, exemplar, rollout, drift_diagnosis, precis, test_proof} — **no implementation evidence class** | **implemented** | Cites **11 distinct ADR ids of 76 on disk** |
| **`organism.schema.json`** | Structural validation of the graph | `$defs`: confidence, evidence_item, provenance, overlays, node, zachman_card, edge, governance_binding, decision_reference, decision_binding, implementation_posture_element, code_evidence, invariant_coverage, authority_site_facts, regulation_block | JSON Schema | **YES** — `jsonschema>=4.0` already a dependency | Human | `provenance` `$def` exists | **implemented** | This is the declaration-validation substrate an "ontology-as-code" move would reuse |
| **SGSL Lane 1** (`sgsl/`, 1,827 LOC) | Typed callable interface over the same facts | `query_governance`, `evaluate_seam`, `get_evidence`, `semantic_mediation` | ADR-066; Gate H9 | **YES** — plain Python | Read-only by construction | `derivation_record` | **implemented** (EXEC-095/096 closed) | Wraps `steward_report.py`; adds no facts |
| **Lane 2** (`lane2/`, 4,222 LOC) | Durable coordination of one case across time and a human's absence | `CaseState` 17 fields / 22 authority assignments; 7 statuses; contradiction marks | ADR-067 A–D; PRD-096 | **YES** — CLI + sqlite | Human-gated writes | Checkpoint + basis | **implemented** (EXEC-097 closed) | Consumes exactly one Lane 1 call site |
| **Steward** (`steward_report.py`, 819 LOC) | Mechanical ruling facts + judgment sentinels | 31-field ruling contract v0.1.0 | ADR-064 | **YES** | Read-only | 5 content digests | **implemented** | — |
| **Implementation analysis** | — | — | — | **NOT BUILT** | — | — | **planned** (AM-01 WS-A1…E) | Would own what GitNexus lacks: SQL symbols, `.rpc()` bridge, event edges, RLS/grants |
| **GitNexus** | TS import/caller topology | File-granular `QUERIES`; 343 `.sql` files as File nodes with **0 symbols inside** | External index | **YES**, via MCP | Re-index | Index commit SHA | **implemented, stale** (`6b8d937`; `main` only) | Covers the *easy* half of the implementation plane |
| **Failure fixtures** | Frozen adversarial oracle | 18 findings / 12 classes / 4 negative controls / 7 must-hit; 33 verified anchors | Human-frozen, sha256 `aec47575…af4d` | **YES** — YAML | Freeze; new version only before a build | fixture points F0/F1/T0 + commit | **implemented** | The only external success test the program has |
| **E3 experiment** | Execution-model comparison | — | FIB ratified 2026-09-14 | — | — | — | **historical — FAIL-CLOSED 2026-09-17** | Evidence preserved; HF-001…005, GF-001 parked |

### 1.1 The three planes, and which exist

AM-01 and AM-02 name three planes. Measured today:

```text
constitutional plane   IMPLEMENTED   47 nodes, hand-ratified, human-only mutation, 1 authored_meaning
observed plane         NOT BUILT     0 SQL symbols, 0 .rpc() edges, 0 RLS/grant facts in any graph
governance-exec plane  NOT BUILT     0 protocol nodes; SIGP absent from the graph in every form
semantic declaration   FORMAT ONLY   SRL §10 ratified; 1 record; 6 terms; 0 parsers
```

The fourth line is the one no prior document states plainly, and it changes the architecture question.

---

## 2. Deliverable 2 — Failure-to-Capability Matrix

*The primary anti-overengineering artifact.* Columns: oracle class → SIGP fracture type → does SIGP **ask**
the question → what answering it requires → existing d3lt mechanism → gap → reusable pattern.

| ID | Oracle class | SIGP §8 type | SIGP asks it? | Answering requires | Existing mechanism | Gap | Reuse candidate |
|---|---|---|---|---|---|---|---|
| **SA-1** | semantic_collision | Vocabulary Overload | **Partly** — §7.5 is intra-domain only | *Cross-canon* reserved-term lookup: "settled" is forbidden by ADR-053 D2 + ADR-054 prose | `srl_intake_lint.py` (TIA only) | **Reserved-term set is not extracted from ADR decision clauses** | `srl_intake_lint.py` rule-table shape, generalised |
| **SA-10** | semantic_collision | Vocabulary Overload | Partly | ADR-014's "rated" excludes ghost/unrated slips | none | same as SA-1 | same |
| **SA-3** | semantic_ambiguity | Vocabulary Overload | **Yes** §7.5 | 3 senses of "projection" | none | 1,025 lexical hits / 114 files → unusable by hand | sense-ranked index (embeddings *supplement*) |
| **SA-3b** | class_misfit | Authority Ambiguity | **Yes** §7.1 | SRL class vs actual persistence/lock/guard use | SRL §6 registry exists | **No checker compares declared class to observed use** | LinkML-style rule over the declaration |
| **SC-1** | scope_ownership | Domain Boundary Leak | **Yes** §7.2 | JSON key → source column → owning table → owner | SRM (table grain, prose); graph has table-level `owned_stores` | **No column / JSON-key lineage** | observed plane + SRM join |
| **SC-2** | scope_sideways + internal_contradiction | Aggregate Split-Brain | **Yes** §7.2 | all writers of a lock target, incl. ADR-044 entitlement writers | none | **No writer enumeration** | observed plane |
| **B2** | scope_upstream + internal_contradiction | Aggregate Split-Brain | Partly | SQL call graph across 4 settle paths | none | **No SQL call graph** | `plpgsql_check` / `pglast` |
| **SC-5** | scope_downstream | Projection Drift | **Yes** §7.6 | MEAS-001 comparand → ADR-039 artifacts | none | no consumer enumeration | observed plane + doc index |
| **SC-6** | scope_downstream | Projection Drift | **Yes** §7.6 | consumer set across BFF/dashboard/analytics/liability | none | same | same |
| **C-2** | evidence_conflation + second_author | Aggregate Split-Brain | **Yes** §7.2 | **writer ≠ author**: 6 ledger inserters, 1 author, discriminated by `p_reason='base_accrual'` | none | **see P0-1 below — the discriminator is declared nowhere** | SRL `may_be_authored_by` |
| **N-1** | second_author | Aggregate Split-Brain | Partly | RLS policy + grant + SECURITY mode as facts | none — `plpgsql_check` is blind to all three | **No security facts in any plane** | `pg_policy` / `pg_proc.prosecdef` catalog read |
| **E-1** | evidence_conflation | *(none — method defect)* | **No** | recomputing one's own count | `check_anchors.py` passes on existence only | **Anchors bind a path, not a predicate over its text** | content-checking anchors |
| **SA-2** | semantic_ambiguity + loophole | *(none — artifact defect)* | **No** | noticing a discriminator does not discriminate | none | **judgment tier — not mechanisable** | adversarial lane (human or agent) |
| **SA-4** | semantic_ambiguity + scope_ownership | Authority Ambiguity | **Yes** §7.1 | 5 senses of "eligibility"; `visit_kind` is VisitService's | SRM | index + owner lookup | reserved-term index |
| **SA-5** | semantic_ambiguity | Lifecycle Ambiguity | **Yes** §7.5 | "complete" beside H-6 "complete" | none | same | same |
| **SC-4** | scope_ownership + scope_sideways | Domain Boundary Leak | **Yes** §7.2 | `point_multiplier` column is CasinoService's | SRM | column-grain ownership | observed plane + SRM |
| **D-0** | scope_upstream | *(boundary — no §8 type)* | **No** | "last activity" is VisitService lifecycle data | none | four-direction boundary gate | H-4.4 generalised |
| **RG-1** | recording_gap | *(none — process defect)* | **No** | carried-forward clause never reached the governing question | none | **process-execution plane (AM-11)** | discharge records |

### 2.1 What the matrix shows

1. **14 of 18 findings are instances SIGP's §8 taxonomy already names.** The taxonomy is not the gap.
2. **4 of 18 have no SIGP type at all** — E-1, SA-2, D-0, RG-1. These are defects *in the governance
   artifact and its process*, not in the application. They are the disease AM-02 identified, and SIGP
   structurally cannot see them because SIGP audits domains, not its own execution.
3. **Of the 14 SIGP covers, 9 are questions SIGP explicitly asks.** They went undetected anyway. The
   protocol was never run (C-5), and even when run, 7 of the 9 require a lookup no tool performs.
4. **The lexical baseline proves recall, not precision.** Every collision was present in canon. For narrow
   terms (`settled`: 81 hits / 48 files) a pre-draft grep sufficed and was never run. For broad terms
   (`projection`: 1,025 / 114; `complete`: 893 / 173) raw matching is unusable. *The retrieval layer must
   rank by where a term is **governed**, not by match count.*

### 2.2 The minimum capability cover, derived from the oracle

Computed from the oracle's own `capability` tags (see §7 P1-1 for the circularity caveat):

```text
MUST-HIT SET  {SA-1, SA-2, SC-1, SC-2, B2, C-2, N-1}
  greedy minimum cover:
    + typed_graph          covers  N-1, SC-1, SC-2
    + semantic_retrieval   covers  SA-1, SA-2
    + implementation_lane  covers  B2, C-2
  uncovered: none          → EXACTLY THREE, none droppable

ALL 18
    + typed_graph                 8    (dominant)
    + deterministic_semantic_gate 4
    + deterministic_boundary_gate 3
    + semantic_retrieval          2
    + implementation_lane         1
```

Three consequences, each of which narrows the architecture:

- **`typed_graph` is not a new thing.** Per the fixture manifest it means *term → class → owner →
  table/column/JSON key → writer/consumer → RPC → policy/grant*. That is the **join** of SRL §10's record
  shape, SRM's ownership ledger, and an unbuilt observed plane. It is an edge, not an ontology.
- **`implementation_lane` is irreducible.** B2, C-2, N-1, E-1 need live implementation facts. **This
  measurably falsifies directive Q2**: better retrieval over existing canon could *not* have caught the
  failures.
- **`adversarial_lane` appears exactly once — SA-2 — and SA-2 is in the must-hit set.** No fully mechanical
  harness reaches 7/7. This is a hard ceiling on any resume criterion (see Deliverable 6).

---

## 3. Deliverable 3 — Pattern-Reuse Matrix

All external facts fetched 2026-09-28. **Five of the eight references were already surveyed and
dispositioned by this project** in `agentic-harness/30-reference/RESEARCH-graph-harness-industry-alignment.md`
and the two `SGSL/30-reference/` knowledge bases (2,261 lines). The fresh fetches **reproduce** those
dispositions rather than overturn them — which is itself the strongest anti-reinvention result in this report.

| Technology | Mechanism it solves | Fit to d3lt | Existing equivalent | Integration cost | New authority introduced? | Recommendation |
|---|---|---|---|---|---|---|
| **SHACL** | Constraint validation + `sh:ValidationResult` report vocabulary | **Report vocabulary: high. Engine: none.** SHACL **Core has no constraint component** expressing "this term is governed elsewhere" — that needs SHACL-SPARQL (§5/§6), i.e. arbitrary queries. **Core has no authority, ratification or provenance concept** (§3.6.1 calls provenance non-normative) | `focus_ref` already adopted at Lane 1 from `sh:focusNode` | High (RDF stack) for zero new expressive power | Would introduce an RDF plane | **Borrow the report vocabulary (already done). Reject the engine, RDF and OWL.** Base-arc research reached the same verdict: *"SHACL/RDF/OWL: skip — no practitioner traction for this niche"* |
| **LinkML** | YAML schema → generates JSON Schema, Python dataclasses, **SHACL**, OWL, GraphQL, OpenAPI, docs; pluggable `Validator` | **Directly the shape of directive Q8.** Python library, pip-installable, **no server, no graph DB**. d3lt already depends on `jsonschema` and already validates via `organism.schema.json` | SRL §10 (format) + `organism.schema.json` (validation) | One dev-time dependency; **zero new runtime deps** if only JSON Schema is generated | No — generation is derivation, not authority | **The named graduation path — and it is §16-GATED.** `FIB-constitutional-graph-steward:507,624,725` excludes it; `RESEARCH…:140` names it *"build never-maybe-later"*. Research may recommend admission; it may not pull it forward |
| **Graphiti** | Bi-temporal facts: `valid_at`/`invalid_at` (when true) vs `created_at`/`expired_at` (when learned/ended); `resolve_edge_contradictions`; episodes | **Pattern: high. Runtime: no.** The bi-temporal *axis split* is exactly the directive's Q13 distinction | **Already borrowed** — base-arc **R2** adopts bi-temporal supersession fields ("invalidation instead of deletion"); **R10** maps Zep's episodic/semantic/community layering | Pattern: zero. Runtime: Neo4j/Kuzu + LLM extraction | Runtime would | **Borrow the pattern (already done). Reject the runtime — and add one caution prior research did not record:** Graphiti's `resolve_edge_contradictions` **auto-invalidates** contradictory edges. That directly violates directive §6 "preserve contested truth" and the ADR-065 firewall. Borrow invalidation as **governed and manual**, never automatic |
| **Palantir Ontology / OSDK** | Ontology as operational layer; typed codegen; Object Sets; Actions validate-before-execute; OMCP curated allowlist | Already extracted into a 235-line KB with a 10-row reuse matrix | Lane 1's five-function contract | — | — | **Already reused.** KB §2.9 records the negative result: the observation-vs-ratification firewall is **SGSL-original**; PROV-O is a *false friend* ("traceable" ≠ "authoritative") |
| **Neo4j GraphRAG** | Schema-constrained KG construction; hybrid retrieval; two-tier typed evidence result | Already extracted into a 305-line KB | `focus_ref` (cross-validated twice); derivation provenance | — | Would | **Already reused; storage rejected.** AM-6 stands: projected size is a few hundred nodes — trivially within NetworkX. The measured bottleneck is *coverage*, not storage |
| **Microsoft GraphRAG (incl. BYOG)** | Community detection + hierarchical LLM summaries over an entity graph | **Poor.** BYOG takes 3 parquet tables and skips extraction, but **still requires LLM calls** for community reports and embeddings, and Leiden weights. d3lt's corpus is 76 ADRs + 48 governance docs — **small and changing every commit**, which are the two conditions the GraphRAG literature itself names as disqualifying: *"often unnecessary for a small corpus"*; *"choose standard RAG when your corpus updates frequently, making graph rebuilds impractical"*; *"close to worthless… for single-fact lookups"* | none | High and recurring | **Yes** — LLM-derived community summaries would need firewall quarantine | **Defer.** The measured failure is **precision, not recall**; GraphRAG addresses neither. Base-arc verdict was harsher and still holds: *"wrong shape — built for auto-extraction from corpora, our authority model forbids that"*. If ever revisited, run GraphRAG's own `--method basic` baseline first: *"if basic answers as well as global does, you have just saved yourself a knowledge graph"* |
| **OpenSPG / KAG** | Domain-model-**constrained** knowledge construction — explicit semantic modelling *before* graph population; LPG+RDF hybrid | **Principle: already held. Platform: no.** Its core proposition — schema constrains construction — is exactly AM-1's firewall plus SRL's admission rule. Repo docs do not state library-vs-server requirements; it presents as a server stack | AM-1 (observed plane never authoritative) + SRL §4 admission rule | High | Yes | **Adopt the principle (already held). Reject the platform.** |
| **SCIP / Sourcegraph** | Language-agnostic precise code index: symbols, occurrences, documents, relationships; standalone-consumable via protobuf bindings | **Splits exactly wrong for d3lt.** `scip-typescript` exists — that is the half GitNexus already covers. **No SQL/PostgreSQL indexer exists.** The uncovered half (416 `CREATE FUNCTION` over 325 migrations, 161 distinct names) is precisely where SCIP contributes nothing | GitNexus (TS) | Medium | No | **Reject for this program.** Record as the durable replacement for the GitNexus TS adapter *if and only if* index staleness becomes the measured bottleneck (see §7 P2-2) |
| **code-graph-rag** | tree-sitter + compiler frontends → knowledge graph in **Memgraph**; LLM for querying only | Same split as SCIP — 12 languages, **SQL not supported** — plus a mandatory new graph database | GitNexus | High (new DB) | Yes | **Reject.** |
| **`plpgsql_check` / `pglast`** | PL/pgSQL static analysis; **builds call graphs** from the compiled catalog; `pglast` exposes the real PG parse tree as a Python module | **The only reviewed tooling that addresses the irreducible half.** Probe P-1 already recovered the arc's headline finding in one catalog query | none | Low — extension created inside a rolled-back transaction; `pglast` is one optional dep | No — read-only observation | **Adopt (AM-3 confirmed).** Stated limits carry: relations not read-vs-write; blind to `EXECUTE`; **blind to RLS policies, grants and SECURITY mode** — which is exactly what N-1 needs, so those come from `pg_policy` / `pg_proc.prosecdef` directly |

### 3.1 The reuse result in one line

> **Nine of ten reviewed technologies are either already dispositioned by this project or fail at the SQL /
> semantic-authority boundary. The tenth — `plpgsql_check` + catalog reads — is the one that addresses the
> irreducible `implementation_lane`, and it is cheap, local, and already probed.**

---

## 4. Deliverable 4 — Architecture Alternatives

Four credible alternatives. Not ranked by intuition; each carries its falsifying test.

### Alternative A — Expand the organism graph

Add domain semantics and implementation facts as new node/edge types in `D3LT-ORGANISM-GRAPH-v0.yaml`.

| Dimension | Assessment |
|---|---|
| Semantic authority | **Breaks.** The constitution is hand-ratified static authority (invariant line 1). Machine-extracted facts inside it make the graph editable-to-change-authority — the arc's defining failure |
| Duplication of truth | High — SRM ownership and SRL classes would be re-authored as graph nodes |
| Mutation path | Human-only today; would need the unbuilt governed mutation path *first* |
| Temporal/provenance | `evidence_item.source_type` has **no implementation class**; would need schema change |
| Phase-6 detection | Partial — reaches SC-1 only with new column-lineage edges |
| Operational complexity | Low |
| **Falsifying test** | Does an extractor ever write a constitutional node? If yes, A is disqualified |
| **Verdict** | **Reject.** AM-1 already ruled this; the 1-of-47 `authored_meaning` count confirms the graph was never the semantic model |

### Alternative B — Structured semantic source + projections (the directive's §9 hypothesis)

SRL becomes an authored declaration set; docs, graph nodes, constraints, types and lint rules are generated.

| Dimension | Assessment |
|---|---|
| Semantic authority | **Clean** — one authored artifact per term; everything else derived |
| Duplication of truth | **Eliminated by construction** — the dual-authority failure mode the directive asks about (Q8) is answered by generation, not synchronisation |
| Mutation path | SRL §9's three admission paths already exist and are human-gated |
| Temporal/provenance | `adr_basis[]` exists; bi-temporal per R2 |
| SGSL/Lane 2 compat | Additive; no envelope change → no re-ratification |
| Phase-6 detection | **Reaches SA-1, SA-3, SA-3b, SA-4, SA-5, SA-10, SC-4 — and stops.** Cannot reach B2, C-2, N-1, SC-2 |
| Operational complexity | Low (LinkML) — but LinkML is **§16-gated** |
| Migration cost | **Population is the cost, not tooling.** 1 domain inducted; N-1 to go |
| **Falsifying test** | Run the reserved-term index over the F0 tree. If it does not surface `settled` → ADR-053/054/058, B is falsified |
| **Verdict** | **Necessary, not sufficient.** Covers `semantic_retrieval` + `deterministic_semantic_gate` = 6 of 18, 1 of 7 must-hit |

### Alternative C — Observed plane only (AM-01 as written)

Extract SQL/TS/event/test facts into a separate, never-authoritative plane; bind by human-promoted edges.

| Dimension | Assessment |
|---|---|
| Semantic authority | **Preserved** — AM-1's firewall; extractors *propose*, humans *promote* |
| Duplication of truth | None — the plane is a cache of code, regenerated per revision |
| Mutation path | Regenerate; `stale` computed, never stored (AM-2) |
| Phase-6 detection | **Reaches B2, C-2(partly — see P0-1), N-1, SC-2, E-1 — and stops.** Cannot reach any SA-* |
| Operational complexity | Medium — local Supabase stack at a stated migration head |
| **Falsifying test** | Does `writes(player_loyalty.current_balance)` enumerate the balance writers the recon counted? If not, C is falsified |
| **Verdict** | **Necessary, not sufficient.** Covers `implementation_lane` + most of `typed_graph` = 3 of 7 must-hit |

### Alternative D — B + C joined, with one bound control *(recommended shape)*

The declaration layer and the observed plane, joined by the binding edge, with the term gate wired to run.

```text
SRL §10 declarations ──┐
                       ├── binding edge (realized_by, human-promoted) ──► typed_graph
observed plane (SQL) ──┘                                                     │
SRM ownership ─────────────────────────────────────────────────────────────┘
                                   │
         reserved-term index ◄─────┤ (harvested from ADR decision clauses + SRL records + SRM invariants)
                                   │
                          BOUND: pre-commit / CI gate
```

| Dimension | Assessment |
|---|---|
| Semantic authority | B's authority + C's firewall; the binding edge is the only cross-plane seam and is human-promoted |
| Duplication of truth | None — each plane authored once, joined never merged |
| Mutation path | Declaration: SRL §9 human admission. Observed: regenerate. Binding: human promotion |
| Temporal/provenance | Declarations carry `adr_basis` + supersession; observed carries repo SHA + extractor version; staleness computed |
| SGSL/Lane 2 compat | Additive; AM-10 containment holds — `sgsl/` and `lane2/` receive zero edits |
| Phase-6 detection | **6 of 7 must-hit mechanically; SA-2 remains judgment-tier by construction** |
| Operational complexity | Medium |
| Migration cost | Highest of the four — but it is the only one that clears the must-hit set |
| **Falsifying test** | Two, both required: (i) the joined graph answers `producers_of(theo)` with anchors; (ii) **one control moves from `articulated` to `bound`** and a deliberately-injected violation fails the gate |
| **Verdict** | **The only alternative that covers the must-hit set.** And per AM-18, without the bound control it is a finding-generator — the exact shape that already failed |

### Alternative E — The materially simpler option discovered during research

> **Generalise `srl_intake_lint.py` from a hardcoded TIA phrase table to a rule table loaded from
> declarations, populate those declarations from ADR decision clauses, and wire it to a pre-commit hook.**

This is roughly one file, already written, already the right shape, already exits nonzero. It would have
caught **SA-1** — the finding that survived five human freezes and triggered the hold — because "settled"
is reserved *in ratified prose inside a decision clause* (`ADR-053:55` "no 'Total Drop' exposed as a settled
number"; `ADR-054:29` "presents it as settled"), which is exactly the `HARD_FAIL_RULES` shape.

It covers 1 of 7 must-hit findings. **It is not the architecture — it is the first increment of D, and it is
the cheapest true test of whether the whole programme is worth building.** It is the core of Deliverable 5.

---

## 5. Deliverable 5 — Minimum Next Experiment

**Hypothesis under test (falsifiable, one sentence):**

> A reserved-term index harvested deterministically from ratified decision clauses, run as a preflight before
> drafting, surfaces the semantic collisions that survived five human freezes — **without embeddings, without
> a graph database, and without any new authority.**

**Design.**

| Element | Specification |
|---|---|
| Input | `git archive caf2a694` (F0) — an **exported tree, never a checkout**; commit messages after F0 narrate answers (manifest §3 rule 1) |
| Blinding | Manifest §3 withheld set applies in full; the fixture folder and agent memory directory are withheld; the harness never reads `INTEGRITY-ORACLE.yaml` |
| Corpus for the index | `docs/80-adrs` decision clauses + SRL §6/§8/§11 + SRM invariants — **excluding the loyalty arc** |
| Scored findings | **SA-1, SA-10, SA-3, SA-4, SA-5** (the `semantic_retrieval` + `deterministic_semantic_gate` set) |
| Negative controls | **NC-3 must not fire** — `estimated` is consistent with Wave-1 + H-6; only `settled` collides. Reporting NC-3 is a false positive and precision is reported beside recall |
| Explicitly out of scope | SC-1, SC-2, B2, C-2, N-1 — they need the observed plane. **Naming them as out of scope is part of the experiment**, because a run that silently misses them would misreport its own reach |
| Binding proof (AM-18) | The index runs from a pre-commit hook or CI job and **fails a deliberately injected violation**. A capability that only a human remembers to run does not discharge this |
| Package | `tools/organism-graph/` sibling package. `sgsl/` and `lane2/` receive **zero** edits, proven by content-hash diff (AM-10 / EXEC-095 WS0 precedent) |
| Proof discipline | Test modules **return a failure list** and `sys.exit()`; evidence is the canonical-runner **exit code** plus external checks reading the snapshot and the oracle file. **A pytest pass count is inadmissible.** Every gate is made to fail on purpose once before it is trusted |
| Dependencies | **Zero new runtime deps.** `pyyaml` + `jsonschema` already pinned. LinkML, if used, is generation-time only — **and is §16-gated, so it may not be introduced without a FIB** |

**What counts as failure of the semantic-substrate hypothesis:**

1. The index surfaces `settled` → ADR-053/054/058 **but the precision is unusable** (so many governed terms
   fire that a human ignores the output) — then the reserved-term set is not a precision filter and the
   directive's capability 1 needs re-derivation.
2. The index **cannot be built deterministically** because decision clauses are not extractable — see §7
   P2-1: headings vary across `# 2. Decision`, `## Decision`, `## 2. Decisions`, `## Decision Question`, and
   7 ADR IDs collide.
3. The index fires on **NC-3**, showing it flags reserved-sounding words rather than governed ones.
4. It cannot be bound — no hook or CI job can run it deterministically in a pre-commit budget.

**What it does *not* test, stated so the result is not over-read:** implementation topology, the four
boundary directions, protocol execution, and SA-2's judgment tier. A pass here licenses the next increment
of Alternative D. It licenses nothing else.

---

## 6. Deliverable 6 — Phase-6 Resume Criterion

The fail-hold disposition sets the bar as: *"Feed the pre-sweep Phase-6 artifacts into the upgraded harness.
It must independently rediscover the known semantic collisions, ownership violations, and scope crossings."*

**That bar as written is not attainable, for two structural reasons this research establishes:**

1. **SA-2 is judgment-tier.** It is in the must-hit set, where no named miss is allowed, and the oracle
   itself assigns it to `adversarial_lane`. No mechanical harness reaches 7/7.
2. **C-2 is circular** (see §7 P0-1). Detecting it requires knowing that `p_reason = 'base_accrual'` is the
   authorship discriminator. That fact is declared in **no** canonical artifact — and producing it is exactly
   what Phase 6 was doing when it was halted.

**Recommended resume criterion — minimum demonstrated capability, in three parts:**

| # | Requirement | Rationale |
|---|---|---|
| **R-1** | The reserved-term index surfaces **SA-1 and SA-10** from the F0 tree, blind, with anchors, and does **not** fire NC-3 | These are the collisions that survived five freezes. This is Deliverable 5 |
| **R-2** | The observed plane enumerates, with anchors: the six `loyalty_ledger` inserters; the RLS policy + grant that admit a direct insert (**N-1**); and the `SECURITY INVOKER/DEFINER` mode of each. It reports **`writes(table)`**, and reports authorship as **`unknown — requires semantic declaration`** | This is the only honest form of C-2. Reporting "6 authors" would commit the original error; see P0-1 |
| **R-3** | At least **one control moves from `articulated` to `bound`** and fails an injected violation | AM-18. Without it the programme ships the same shape that failed: a correct capability nothing obliges anyone to run |

**Explicitly NOT required:** a complete enterprise ontology; induction of every bounded context; 7/7 must-hit
recall. The directive's own instruction — *"Do not require a complete enterprise ontology unless the evidence
demonstrates that dependency-frontier induction cannot reach sufficient closure"* — is satisfied:
dependency-frontier induction from the loyalty seam reaches Visit, Rating Slip, Casino and Finance, which is a
bounded frontier, not the whole system.

**Answering directive Q16 directly:** induction by semantic dependency frontier is sufficient. It is not
proven here — it is *testable* by the AM-8 blind-validation domain, and that test should run before any claim
of closure.

---

## 7. Adversarial Findings

Produced by an adversarial pass against this report's own synthesis. Each was ground-truth verified before
filing; two of my own attacks were withdrawn on verification and are recorded as such.

### P0-1 — The oracle's must-hit set contains an item that is circular with the hold

- **Symptom.** C-2 is must-hit ("no named miss allowed"). Detecting it requires knowing that
  `p_reason = 'base_accrual'` discriminates *authorship* from *insertion*.
- **Evidence.** `20260304172335_prd043_d1_remove_p_casino_id.sql:808` —
  `rpc_issue_mid_session_reward(..., p_reason loyalty_reason DEFAULT 'manual_reward')`, inserting
  `COALESCE(p_reason, 'manual_reward')`. A **caller** can therefore supply `base_accrual`. Searching
  `docs/20-architecture/` and `docs/80-adrs/` for `base_accrual` returns **only archived specs and the MVP
  roadmap** — no current canonical declaration.
- **Root cause.** The discriminator is a **column-value-level semantic fact**. SRL §10's
  `may_be_authored_by` is the field shaped to hold it. Loyalty has no SRL record. Phase 6 was creating one
  when it was halted.
- **Consequence.** A harness cannot mechanically reach C-2's `must_state` without an artifact the hold
  prevents from existing. Worse, an observed plane that counts writers and calls them authors **reproduces
  E-1 exactly** — the error the arc was trying to eliminate.
- **Minimal fix.** Do not relax the oracle. Restate the C-2 pass condition as R-2: the plane reports
  `writes()` and reports authorship as `unknown — requires semantic declaration`. **A named coverage gap is
  the correct answer here, and it is a stronger result than a hit.**
- **Acceptance test.** Assert the observed plane exposes **no** `authors()` predicate at all — structural
  impossibility over convention.

### P1-1 — Deriving a minimum architecture from the oracle's capability tags is partly circular *(self-filed)*

- **Symptom.** §2.2's cover derives from the oracle's `capability` field.
- **Evidence.** `FIXTURE-MANIFEST.md §5` titles that table *"Capability map (from the disposition's four
  capabilities)"* — the disposition authored by the same coordinator whose work produced the failures.
- **Assessment.** This does **not** invalidate the finding set: the 18 findings are anchored, 33 anchors
  verified, and 3 were found by the human independently. It **does** invalidate treating the capability tags
  as *independent* evidence for an architecture.
- **Minimal fix.** Treat §2.2 as *the fixture author's stated requirement*, not as a derivation. The
  independent check is §2's own column "answering requires", built here from the finding texts and verified
  against code — and it agrees with the tags on all 7 must-hit items.

### P1-2 — The observed plane's authority is one developer's local stack

- **Symptom.** N-1 and the RLS/grant facts come from a live catalog read.
- **Evidence.** Manifest §3 rule 2: the local stack at fixture date held *"every worktree migration plus 19
  print-connector migrations disjoint from accrual."* That is not production.
- **Minimal fix.** Every observed fact records its **migration head** and the stack identity in its
  provenance record (AM-2 already requires repo SHA; extend to catalog identity). A fact whose head differs
  from the artifact under review is `stale` — **computed, never stored**.

### P1-3 — Seven duplicate ADR IDs break any index keyed by ADR id

- **Evidence.** ADR-002, 024, 028, 030, 044, 045, 064 each appear on more than one file. Two distinct
  `ADR-064-*.md` exist (`governance-ruling-schema-refreeze`, `loyalty-printing-browser-pilot-transport-exception`).
- **Consequence.** `adr_basis: [ADR-064]` in an SRL record is **ambiguous today**. The governed-term index
  and the constitution's `governing_decisions` both key on ADR id.
- **Minimal fix.** Registry integrity check — one ADR id, one file — as a candidate for the R-3 bound control.

### P2-1 — ADR decision clauses are extractable, but not uniformly *(attack downgraded on verification)*

- **What I attacked.** That decision clauses are not machine-extractable; ADR-052/053/054/055 appeared to
  have no decision heading.
- **What verification showed.** ADR-053 and ADR-054 **do** have `# 2. Decision` — as H1, which my H2-only
  grep missed. **Attack withdrawn as filed.**
- **What survives.** Heading level and numbering vary: `# 2. Decision`, `## Decision`, `## Decisions`,
  `## 2. Decision`, `## 3. Decisions`, `## Decision Question`. Extraction needs a tolerant parser and a
  coverage manifest naming every ADR it could not parse (AM-5). **Downgraded P1 → P2.**

### P2-2 — Rejecting SCIP while retaining a demonstrably stale GitNexus

- **Evidence.** GitNexus index measured at `6b8d937`, `main`-only, 9 commits behind at probe time; a
  PreToolUse hook injected loosely-matched docs on almost every call and its injections were recorded as noise.
- **Assessment.** The rejection still holds — SCIP has **no SQL indexer**, and SQL is the irreducible half.
  But "keep GitNexus" is a *staleness-managed* decision, not a free one. AM-4's rule (record the index commit;
  refuse to mix a GitNexus fact with a different-SHA catalog snapshot) is load-bearing and must not be dropped.

### P2-3 — "Bind one control" is satisfiable without any substrate

- **Symptom.** Wiring the existing `srl_intake_lint.py` to a pre-commit hook discharges AM-18 in a few lines,
  with no semantic substrate at all.
- **Assessment.** This is a **feature, not a defect** — it means AM-18 can be discharged cheaply and
  immediately. But it must be stated: **AM-18 does not constrain the substrate decision.** Do not let a
  discharged AM-18 read as evidence that the substrate was the right build.

### P3-1 — Eighteen findings from one arc is a narrow design basis

The corpus is one domain, one coordinator, one time window. AM-8's blind-validation domain (financial outbox /
TIA fill-credit, which exercises events where loyalty barely does) is the correct guard and should be
**named before the ontology is shaped**, not after. This report does not relax that.

---

## 8. Answers to the Directive's Questions

Condensed; each traces to a section above.

**A. Diagnose the missing layer.**
**Q1** — A combination, in this order: **incomplete implementation topology** (4 findings unreachable without
it) > **defective governance procedure** (4 findings with no SIGP type; the protocol bound to nothing) >
**insufficient global constraint validation** > **inadequate retrieval precision** > **incomplete ontology**
— and the ontology gap is *unpopulated format*, not *missing format*. §2, §2.1.
**Q2** — **No, measurably.** B2, C-2, N-1, E-1 need live implementation facts. §2.2.
**Q3** — **Yes, in two places.** SA-2's "operator/upstream" non-discriminator and the `e3` theo owner are
architectural rulings; no representation substitutes for a decision. ADR-068 remains a human's.

**B. What d3lt has built.**
**Q4** — The organism graph is a **constitutional projection**, not an ontology: 1 `authored_meaning` of 47
nodes; no term→class registry; no column lineage; no implementation evidence class. §1.
**Q5** — **Yes, directionally correct.** `semantic_mediation` is a *briefing* that by construction cannot
decide; that boundary is orthogonal to substrate richness and should be retained as the consumer-facing API.
**Q6** — SIGP is an **ontology-induction protocol in prose**: 7 passes, 10 fracture types, 10 triggers, and
a record shape. It discovers today what a human reading it discovers. It is not machine-executable and is
bound to nothing. §1, C-5.
**Q7** — SRL is **all four at once**: prose canon (§1–§9), a semantic schema (§10), a governance registry
(§8), and a lint vocabulary (§11). **§10 and §11 should survive and be mechanised; §1–§9 should be projected
from §10, not maintained beside it.**

**C. Structured semantic canon.**
**Q8** — The question is partly mis-posed: **SRL §10 already is that format.** The real choice is between
*generating* the prose from the records (LinkML-style, §16-gated) and *maintaining both*. Generation
eliminates the dual-authority failure mode by construction; synchronisation does not. Recommend generation —
**via a FIB that admits the §16 item**, not by fiat. §3, §4-B.
**Q9** — Semantic authority = **the SRL record, admitted through §9's human paths**. Everything else —
graph nodes, constraints, lint rules, docs — is derived and marked derived.

**D. Graph architecture.**
**Q10** — The minimum schema is the §2.2 join: `term → semantic_class → owning_context → table/column/JSON key
→ writer → RPC → policy/grant`, plus the four boundary directions. Worked backward from the fixture, as
instructed.
**Q11** — **Separate linked planes** (Alternative D). One graph breaks the invariant (§4-A); derived
projections alone cannot carry contested state.
**Q12** — Through the **binding edge** (`realized_by`), human-promoted, `evidence_class:
statically_inferred` until ratified. AM-1.
**Q13** — **Required now, in pattern form only.** Bi-temporal is already adopted as base-arc R2. Graphiti's
runtime is not needed and its **auto-invalidation must be explicitly rejected** — it would collapse contested
truth. §3.

**E. Validation and mutation.**
**Q14** — **Partly, and not via SHACL.** SHACL Core has no component for "governed elsewhere"; that needs
SHACL-SPARQL, i.e. arbitrary queries — which a Python predicate over NetworkX already is. Mechanical:
SA-1, SA-3b, SA-5, SC-1, SC-4, C-2(as R-2), N-1, D-0, RG-1. Judgment: SA-2, and the authority decisions.
**Q15** — **Semantic closure (machine-testable):** for the terms in the change under review, every term
resolves to exactly one governing clause *or* is explicitly marked `unresolved`; every declared class matches
observed persistence; every meaning has ≤1 active ratified author per authority scope; and **every unreached
surface is named in a coverage manifest**. Closure is *local and declared*, never global and assumed.
**Q16** — Frontier induction is sufficient in principle; **untested**. AM-8's blind domain is the test.
**Q17** — Mapping of the lawful mutation path to existing machinery:

| Transition | Existing machinery | New capability needed |
|---|---|---|
| finding → evidence | `get_evidence`, anchors | **content-checking anchors** (E-1) |
| evidence → contradiction | Lane 2 join (contradiction preserved, never resolved) | none |
| → human adjudication | Lane 2 human gate; ADR-065 firewall | none |
| → authoritative mutation | **NONE — the governed mutation path is unbuilt** | the known gap |
| → dependent invalidation | Lane 2 selective reopening | extend to declarations |
| → projection regeneration | `validate_graph.py`, `run_golden.py` | generator (§16-gated) |
| → SGSL reevaluation | `semantic_mediation` freshness obligation (ADR-067-D §4.5) | none |
| → downstream reconciliation | — | out of scope |

**F. Bounding GraphRAG.**
**Q18** — After a governed index exists, what remains for GraphRAG is **sense clustering for
unknown-unknowns only**. Exact queries, implementation traversal and evidence retrieval are all deterministic.
**Q19** — BYOG could consume a d3lt graph, but **still requires LLM community reports and embeddings**, and
the corpus is small and fast-changing — the two disqualifying conditions in its own literature. §3.
**Q20** — Anything retrieval-derived carries `evidence_class` and `authority_status`, is never promoted
automatically (the Neo4j KB already records automatic memory-promotion as a rejected pattern), and cannot be
cited as a governing clause.

**G. Challenging the proposition.**
**Q21** — **No — falsified.** A structured SRL compiler + linter reaches 1 of 7 must-hit findings (SA-1).
§4-B, §4-E.
**Q22** — **No.** §4-A: it breaks invariant line 1 and the 1-of-47 measurement shows the graph was never the
semantic model.
**Q23** — Falsifiers, stated in advance: the reserved-term index is imprecise or fires on NC-3; decision
clauses prove unextractable; the observed plane cannot enumerate writers; or the blind AM-8 domain forces an
ontology change that was not a finding.
**Q24** — **Yes, and P0-1 is the live instance.** The admission process that prevents it: the observed plane
**never** emits semantic predicates (`authors`, `owns`, `means`) — only physical ones (`writes`, `calls`,
`reads`) — and every binding edge is human-promoted. Structural impossibility over convention.
**Q25** — Deliverable 5.

---

## 9. Decision Principle — the narrowed next move

The inquiry succeeds if it narrows the next architectural move. It narrows to this:

> **Do not build an ontology. Read the one that is already ratified, extract the implementation facts nobody
> has extracted, join them with a human-promoted edge, and bind one gate so the result cannot be routed
> around. Prove the cheap half first.**

What d3lt must **add**: an SRL record parser; a reserved-term index harvested from decision clauses; an
observed plane carrying RLS policies, grants and security mode; content-checking anchors; one bound control.

What d3lt must **restructure**: SRL prose becomes a projection of SRL records, not a sibling of them — behind
a FIB that admits the §16 LinkML item.

What d3lt must **expose**: the join, through the existing `semantic_mediation` briefing boundary, which needs
no change.

What d3lt must **not build**: a graph database, an RDF/OWL plane, a SHACL engine, GraphRAG, an OpenSPG stack,
a second code indexer, or a new agent framework.

---

## 10. Non-Goals Preserved

This document authorises nothing. It does not stand up a database, adopt a standard, implement retrieval,
replace SRL, expand the organism graph, rewrite SGSL or EXEC-096, induct any domain, resume Phase 6, or
resolve any frozen semantic finding. Phase 6 remains on **INTEGRITY HOLD**; the `e3` experiment remains
**FAIL-CLOSED**; ADR-068 remains a human's decision.

**Gate position.** Confirmed with `agentic-harness-authority` and verified against the FIBs: this is a **new
programme**. It fits inside no open gate. Base-arc FIB §16 was consumed by EXEC-094; the retrofit FIB's §13
gates drift detection and widening — both of which this programme does; the SGSL FIB's §13 Lane-3 subsection
is shut and this is not Lane 3. **One new FIB is required**, and it must cite as explicit bounded admissions:
the retrofit §13 items it consumes, and the base-arc §16 **LinkML** item if generation is adopted.

The next artifact is that FIB. Drafting it is the next act, and it is not part of this document.
