# Lane 1 Knowledge Base — Palantir OSDK Pattern Extraction

**Status:** Reference / compass — **NON-AUTHORITATIVE**, same standing as the reference-architecture and addendum it accompanies.
**Date:** 2026-08-28
**Lane:** 1 — Semantic mediation
**Grounds:** `LANE-1-ONTOLOGY-SDK-REUSE-ANTI-REINVENTION-ADDENDUM.md` §5 (Implementation Gate) and FIB §5.3 ("OSDK reuse-vs-build classification detail during EXEC authoring… grounded via context7/tavily").
**Purpose:** Pre-digested, cited, primary-source pattern extraction from Palantir's Ontology SDK (OSDK) and adjacent ontology-governance literature (SHACL, PROV-O, data-governance SOR/SOT), so the eventual SGSL PRD/EXEC does not have to re-derive this research to discharge the addendum's §5 gate. This document answers the addendum's five gate questions; it does not itself authorize implementation.

**Do not build from this document.** It is a research artifact. Implementation architecture is still frozen by the FIB → PRD → EXEC chain per the SGSL README's authority order.

---

## 1. Method and confidence notes

Four parallel investigations queried Palantir's official docs (`palantir.com/docs/foundry/...`), the public `palantir/osdk-ts` GitHub repository, W3C's SHACL and PROV-O recommendations, and data-governance literature on System-of-Record/Source-of-Truth. No paywalled sources were used; where a claim rests on a secondary source (blog/analysis) rather than a primary Palantir doc, it is flagged inline as **medium confidence**. One investigation initially drifted into an unrelated local-repository inventory and was redirected — its corrected final report is what's reflected here.

Everything below is pattern extraction for design reference. None of it is a runtime dependency decision — per the addendum §3, Palantir OSDK remains a required *reference*, never a required *dependency*.

---

## 2. Pattern catalog

Organized by the four research streams. Each entry: **pattern → mechanism → classification (addendum §2 test) → reuse recommendation → which Lane 1 concern it informs**.

### 2.1 Object/Object Type modeling and typed-client codegen

**Mechanism:** The ontology schema is authored once as data (`defineObject`/`defineLink` in `@osdk/maker`, or a UI-authored ontology serialized to metadata), and a generator (`@osdk/foundry-sdk-generator`) filters that schema down to the subset an application declared (`dataScope`) before emitting a typed per-language package. Two regeneration models coexist: **explicit publish** (a human triggers "generate new version" in Developer Console — deliberate, versioned) and **SuperRepo continuous regen** (schema edits and consuming code live in one repo, regenerated on every edit-and-preview loop).
Source: [Ontology SDK Overview](https://palantir.com/docs/foundry/ontology-sdk/overview); `palantir/osdk-ts`, `packages/foundry-sdk-generator`.

**Classification:** Generic ontology-access plumbing — schema-as-data → scoped codegen is transferable independent of storage engine.

**Reuse:** **Adopt-the-idea**, with a caveat that resolves cleanly against Lane 1's own substrate: the constitutional graph's sidecar (`D3LT-ORGANISM-GRAPH-v0.yaml`) is **human/governance-edited**, which maps to OSDK's *explicit-publish* model, not the *SuperRepo continuous* model. Lane 1's request/response schema should be defined once as data (JSON Schema/Pydantic), with an explicit regenerate/republish step gating any change — not a live-reload loop tied to graph edits.

**Informs:** the machine-readable DTO requirement (reference-architecture §6), `graph_version` stamping (§10–11).

---

### 2.2 Link traversal — cardinality-aware typed accessors, bounded hops

**Mechanism:** Links are declared with explicit cardinality (`one`/`toMany`). The generated client exposes traversal as a **typed accessor**, not a query language the caller writes: one/many-to-one links return `Optional[Object]`; one/many-to-many links return a full lazily-evaluated `ObjectSet`. A "Search Around" traversal is capped at **3 hops per loaded object set** and result-size ceilings (10M objects on Object Storage v2, 100K on v1) — exceeding either **throws**, it does not silently truncate. Traversal methods are only generated for link types an application explicitly imported — access is scoped per-application, the same way object-type access is.
Source: [API: Object sets](https://palantir.com/docs/foundry/functions/api-object-sets); [Python OSDK migration guide](https://palantir.com/docs/foundry/ontology-sdk/python-osdk-migration).

**Classification:** Generic plumbing for the accessor mechanics; the **3-hop cap** is a deliberate governance policy choice worth citing as precedent, not just an implementation detail.

**Reuse:** **Adopt cardinality-aware return shape and the explicit-bound-that-fails-loud pattern** for `trace_authority`/`query_governance` — a concrete, borrowed mechanism (not just an idea) for operationalizing reference-architecture §17's "programmatic queryability does not mean generalized discovery": cap how many relationship hops a single semantic query may traverse before requiring a new bounded request, and throw a typed `UNSUPPORTED_SCOPE`/refusal rather than truncate. **Reject** exposing a generated method per relationship type as SGSL's own public surface — that would reintroduce AP-L1-01 (Raw Graph as API) even though it's exactly how OSDK's internals work. SGSL's public contract stays at the five-function level regardless of what the internal traversal engine looks like.

**Informs:** `trace_authority`, `query_governance`; reference-architecture §17, AP-L1-01.

---

### 2.3 Object Sets — the closest analogue to `query_governance`

**Mechanism:** `Objects.search()` is a lazily-evaluated, typed, composable query builder over one object type: `.filter()`, `.union()/.intersect()/.subtract()`, `.orderBy()`, `.groupBy()...count()`. Two properties matter beyond the surface API: (a) only properties explicitly flagged `Searchable` by an admin participate — an **explicit allowlist**, not "any property is queryable"; (b) result sizes are hard-capped and the abstraction **refuses to silently return unbounded results** — callers get a thrown error, not a partial/truncated set.
Source: [API: Object sets](https://palantir.com/docs/foundry/functions/api-object-sets).

**Classification:** Generic plumbing — lazy, composable, typed query building with an allowlist and hard ceilings is domain-agnostic (structurally similar to a typed Prisma/Drizzle query builder).

**Reuse:** **Adapt-with-changes** — this is the strongest OSDK structural analogue to `query_governance(subject, scope=None)`: a bounded, typed query over one governed collection, with (i) an explicit allowlist of queryable concepts (mirrors reference-architecture §3's "canonical concepts, not raw graph mechanics"), (ii) fail-loud bounds directly reusable for the `UNSUPPORTED_SCOPE`/`INVALID_REQUEST` result classes (§16), (iii) set algebra as an internal composition primitive only — do not expose a general filter/groupBy DSL in v0; keep `query_governance` scoped to the curated `e3` exemplar's shape per the exemplar-discipline requirement (§17, §19).

**Informs:** `query_governance` request shape directly; §16 error taxonomy.

---

### 2.4 Storage-engine abstraction — real, but instructively incomplete

**Mechanism:** OSDK hides schema mechanics and auth/network plumbing behind the typed client, and Palantir's own architecture explicitly frames the Ontology as sitting "between applications and raw data as an operational control layer." The strongest evidence this works at scale: the storage backend migrated from Object Storage v1 ("Phonograph," now legacy) to v2 with **no change to the public ontology-object contract**. However, the abstraction is not fully watertight: Search Around's result-size ceiling is *stated per storage version* (100K on OSv1 vs. 10M on OSv2) — a caller who hits this ceiling must know which storage tier backs their object type to understand why an otherwise-identical query failed on one type and not another. The typed *shape* survives a backend swap; the *behavioral limits* leak through.
Source: [Ontology backend architecture](https://palantir.com/docs/foundry/object-backend/overview); [API: Object sets](https://palantir.com/docs/foundry/functions/api-object-sets).

**Classification:** Generic plumbing in intent; the specific storage-tier-count and limit numbers are not reusable, but the **governing discipline** ("substrate must not leak into the consumer contract") is exactly what reference-architecture §8 and §15 need.

**Reuse:** **Adopt the intent, treat the leak as a design warning, not a template.** Lane 1's requirement is stricter than what Palantir has actually achieved — §8 states the agent-facing API "must not know whether component 4 is implemented in NetworkX, Neo4j, RDF…" with no stated exception. The concrete design consequence: any future backend-dependent limit (e.g., what becomes cheap/expensive to traverse if `MultiDiGraph` is later replaced) must be encoded as one of Lane 1's own typed result classes (`UNSUPPORTED_SCOPE` with a stated reason) at the semantic-layer boundary, not allowed to surface as a storage-specific error to the caller. This closes the specific gap where OSDK's own implementation leaks, rather than merely restating OSDK's aspiration.

**Informs:** reference-architecture §8, §15 (MultiDiGraph as internal detail).

---

### 2.5 Actions — structured validation as the machine contract

**Mechanism:** Actions separate three concerns: typed parameters with declared constraints (range, required-ness, etc.), submission criteria (business-rule preconditions independent of edit permissions, each with a `configuredFailureMessage`), and a **validate-before-execute** step (`POST .../actions/{actionType}/validate`) returning a structured per-field, per-criterion report:
```json
{"result":"INVALID",
 "submissionCriteria":[{"configuredFailureMessage":"...","result":"INVALID"}],
 "parameters":{"age":{"result":"INVALID","evaluatedConstraints":[{"type":"range","gte":18}],"required":true}}}
```
Source: [Validate action](https://palantir.com/docs/foundry/api/ontology-resources/actions/validate-action); [Submission criteria](https://palantir.com/docs/foundry/action-types/submission-criteria).

**Classification:** Generic ontology-access plumbing — the validate/execute split and per-constraint structured result shape are domain-agnostic mechanics.

**Reuse:** **Adopt-the-idea** directly for Lane 1's structured findings shape. This independently validates the reference architecture's own SHACL-based design (Pattern C, §5/§11): OSDK's validate-action endpoint is a second, unrelated lineage arriving at the same "constraints × facts → one field per violated rule, not one blended prose string" shape. Two independently-arising precedents (SHACL and OSDK Actions) converging on the same structure is a stronger justification for `evaluate_seam`'s finding-per-rule shape than either alone.

**Informs:** `evaluate_seam`, `check_conformance` response shape (reference-architecture §5, §11).

---

### 2.6 Queries vs. Actions — the read/write split, and a shared substrate

**Mechanism:** Queries execute read-only "Functions-on-Objects" through a syntactically distinct namespace (`client(exampleQuery).executeFunction(...)` / `.queries()`) — deliberately different from Actions' `applyAction`, and Queries never carry a validation/submission-criteria envelope because they never mutate. Notably, Queries and Actions in OSDK are **generated from the same underlying Functions substrate** — one engine, two generated surfaces distinguished by mutation intent.
Source: [TypeScript OSDK — Functions](https://palantir.com/docs/foundry/ontology-sdk/typescript-osdk); [Java OSDK](https://palantir.com/docs/foundry/ontology-sdk/java-osdk).

**Classification:** Generic plumbing — the read/write namespace separation at codegen level.

**Reuse:** **Adopt-the-idea.** Confirms reference-architecture §9's Query/Evaluate split is well-founded and gives it a concrete precedent. The transferable detail beyond naming: Lane 1 does not need two separate engines for `query_governance` (read) and `evaluate_seam` (apply-constraints) — both can be generated/derived from one underlying rule/evidence engine, the same way OSDK derives Queries and Actions from one Functions substrate.

**Informs:** reference-architecture §9 (Query/Evaluate/Recommend families).

---

### 2.7 Ontology MCP — the curated-allowlist precedent

**Mechanism:** Palantir explicitly splits two MCP surfaces with different trust boundaries. **Ontology MCP (OMCP)**, for external consumer agents, exposes only object reads, predefined action types, and authored query functions — and an admin must explicitly allowlist which object types/action types/query functions a given agent may reach ("application restrictions"), on top of the existing schema-permission and row/attribute-policy tiers. **Palantir MCP (PMCP)**, for ontology builders, can propose schema *structure* changes but explicitly **cannot write ontology data**, and structural changes route through a **branch + proposal → human review → merge** workflow, never direct mutation.
Source: [Ontology MCP overview](https://palantir.com/docs/foundry/ontology-mcp/overview); [Palantir MCP overview](https://palantir.com/docs/foundry/palantir-mcp/overview); corroborating analysis (medium confidence on framing only): [zerofuturetech.substack.com](https://zerofuturetech.substack.com/p/palantir-aip-agent-ontology-interaction).

Palantir's own stated rationale: agents "do not access underlying database tables directly, nor do they freely scan the complete Ontology schema. They operate within a configured and authorized boundary" — a near-verbatim precedent for AP-L1-01 (Raw Graph as API) being rejected on design-philosophy grounds, not just Lane 1's own preference.

**Classification:** Mixed — the MCP transport/discovery mechanics are generic plumbing; the **application-restriction allowlist model** and the **proposal-before-merge workflow** are governance-relevant patterns worth adapting, not mere plumbing.

**Reuse:** **Adapt-with-changes** — this is the single strongest hit in the whole investigation against reference-architecture §4 (Reference Pattern B) and the addendum's own implied-but-unspecified mechanism. Concrete recommendation: Lane 1 v0 should adopt "a curated allow-list of exposed operations, not automatic exposure of everything the engine can do" as a literal, named design rule — the same three-tier structure Palantir uses (schema/data facts → governance rule engine → agent-facing allowlist) maps directly onto (constitutional graph → governance rules → SGSL's five-function surface, all-read-only in v0). Separately: if/when Lane 1 ever needs a future write capability (explicitly deferred per reference-architecture §14), reuse Palantir's **"proposal"** terminology and branch-review mechanism rather than inventing new review-gate vocabulary — it is a precedented pattern for "no agent-inferred fact becomes ratified state without a human gate."

**Informs:** reference-architecture §4, §14 (read-only v0 posture, Authority Firewall); addendum §5 gate item 2.

---

### 2.8 SHACL validation-report vocabulary — a gap in Lane 1's finding shape

**Mechanism:** `sh:ValidationResult` mandates three fields (`sh:focusNode` — what was checked; `sh:resultSeverity` — Violation/Warning/Info; `sh:sourceConstraintComponent` — which rule *type* fired) and carries load-bearing optional fields: `sh:resultPath`, `sh:value`, `sh:sourceShape` (the specific rule *instance*, distinct from its type), `sh:resultMessage`, and `sh:detail` (nested/composable results).
Source: [SHACL 1.2 Core §3.6.2](https://w3c.github.io/shacl/shacl-core/index.html); [W3C SHACL Recommendation](https://www.w3.org/TR/shacl).

**Comparison to Lane 1's proposed finding shape** (reference-architecture §5/§11 — `rule`, `severity`, `status`, `evidence_refs`, `conclusion`): faithful lightweight adaptation, but **missing two load-bearing SHACL concepts**:
1. No per-finding equivalent of `sh:focusNode` — each finding isn't self-describing about *which graph subject* it was evaluated against; it currently depends on the response envelope's outer `subject.seam_id`, which breaks if a future evaluation spans multiple subjects.
2. No equivalent of the `sh:sourceConstraintComponent` (rule type) vs. `sh:sourceShape` (specific rule instance, with its own parameters/severity override) distinction — Lane 1's single `rule:` field conflates both.

**Classification:** Directly reusable structural precedent — not a false-friend.

**Reuse:** **Adopt.** Add a `focus_ref` field per finding (can reuse the first `evidence_refs` entry, or a dedicated field) so each finding is self-describing independent of the envelope — closes a real, cheap-to-fix gap against a validation-report shape with roughly 30 years of proof-of-concept behind it (RDF/SHACL lineage). Adopt `sh:resultSeverity`'s fixed-enum style for Lane 1's `severity` field (already directionally correct — confirm as final). Defer `sh:detail` (nested composable results) — not needed while Lane 1 v0 covers only the single `e3` seam.

**Informs:** reference-architecture §5, §11 (finding schema).

---

### 2.9 What has NO real precedent — the Authority Firewall is SGSL-original

**Finding:** Neither PROV-O nor SHACL supplies a genuine precedent for Lane 1's "observation vs. ratification" split.

- **PROV-O** (`wasGeneratedBy`, `wasDerivedFrom`, `wasAttributedTo`) models provenance *lineage* — who/what produced an entity — not *authority status*. PROV-O has no concept of "asserted but not yet authoritative"; everything it describes is already a fact with a traceable origin. **This is a false-friend if cited as precedent**: PROV-O answers "where did this come from," Lane 1's firewall answers "is this allowed to govern" — a different axis entirely.
- **SHACL** has no authority/ratification concept at all; it validates conformance, full stop.
- The closest real analogue is data-governance's **System-of-Record (SOR) / Source-of-Truth (SOT)** framing: many candidate sources of the same fact can exist; designating one as authoritative is itself a **governance act**, separate from the data's existence.
Source: [W3C PROV-O](https://www.w3.org/TR/prov-o); [MBSE Wiki — Authoritative Source of Truth](https://www.omgwiki.org/MBSE/doku.php?id=mbse%3Aauthoritative_source_of_truth); [IBM — SOR vs. SOT](https://www.ibm.com/think/topics/system-of-record-vs-source-of-truth).

**Classification:** N/A — this is the negative-result confirmation the addendum implicitly wants: the Authority Firewall (`observation_status` ≠ `authority_status`) is genuinely SGSL-specific per addendum §2's own test, not something to reuse from ontology tooling.

**Reuse:** **Do not cite PROV-O as precedent for the Authority Firewall** — it would be a category error (conflating "traceable" with "authoritative," exactly the collapse the firewall forbids). Cite SOR/SOT only as a **loose motivating analogy**, not borrowed vocabulary. Document the firewall in the eventual PRD/EXEC as confirmed-novel software-governance semantics, which is itself evidence the addendum's classification test is doing real work (not every component turns out to be generic plumbing).

**Informs:** reference-architecture §13 (Authority Firewall); confirms this is exactly where SGSL's value concentrates, per reference-architecture §1.

---

### 2.10 Unsupported-scope / error taxonomy — also not precedented (lower confidence)

**Finding:** OSDK models "unsupported" at **generation time** (the codegen statically skips unsupported property/parameter types per language — documented exhaustive lists), not as a runtime response class. At runtime, the only modeled split found is binary: `actionValidation` (structured, expected) vs. `unknown` (unstructured, unexpected). No richer taxonomy (`contested`, `insufficient_evidence`, etc.) was found in primary docs.

**Classification:** Doesn't transfer — reflects a generated-client model ("unsupported" = doesn't compile) fundamentally different from Lane 1's runtime governed-uncertainty model.

**Reuse:** **Not applicable** as a pattern to copy. Reference-architecture §16's richer result-class taxonomy (`SUPPORTED+CONTESTED`, `INSUFFICIENT_EVIDENCE`, `UNSUPPORTED_SCOPE`, etc.) is *more* sophisticated than anything found in OSDK and should be built as originally specified in that document — a second confirmed SGSL-specific requirement.

**Confidence:** **Medium** — this is an absence-of-precedent claim; a Palantir "query function fails gracefully at runtime for an unmapped subject" doc may exist but wasn't surfaced by search. Treat as inference-from-absence, not a confirmed negative, and re-check if a future EXEC needs stronger grounding here.

**Informs:** reference-architecture §16.

---

## 3. Consolidated reuse matrix

| # | OSDK / precedent pattern | Classification | Recommendation | Lane 1 concern |
|---|---|---|---|---|
| 2.1 | Schema-as-data → scoped codegen, explicit-publish variant | Generic plumbing | Adopt-the-idea | DTOs, `graph_version` |
| 2.2 | Cardinality-aware typed links, 3-hop cap, fail-loud not truncate | Generic plumbing + policy precedent | Adopt cap mechanism; reject exposing per-link methods publicly | `trace_authority`, §17 |
| 2.3 | Object Sets: allowlist + hard ceilings + lazy composition | Generic plumbing | Adapt-with-changes | `query_governance` |
| 2.4 | Storage hidden behind stable object contract (leaky in practice) | Generic plumbing, intent only | Adopt intent; close the leak Lane 1 must not repeat | §8, §15 |
| 2.5 | Actions: validate-before-execute, per-constraint structured result | Generic plumbing | Adopt-the-idea (2nd precedent for SHACL-style shape) | `evaluate_seam` shape |
| 2.6 | Query/Action split from one Functions substrate | Generic plumbing | Adopt-the-idea | §9 Query/Evaluate split |
| 2.7 | OMCP allowlist + PMCP proposal/review workflow | Mixed — allowlist is governance-relevant | Adapt-with-changes — adopt as literal design rule | §4, §14, Authority Firewall |
| 2.8 | SHACL `sh:focusNode`/`sh:sourceShape` vocabulary | Directly reusable structural precedent | Adopt — add `focus_ref` field | §5, §11 finding schema |
| 2.9 | PROV-O / SHACL / SOR-SOT vs. observation-ratification split | **No real precedent** | Document Authority Firewall as SGSL-original | §13 |
| 2.10 | OSDK unsupported-type handling vs. runtime error taxonomy | **No real precedent** (medium confidence) | Build §16 taxonomy fresh, as specified | §16 |

Two rows (2.9, 2.10) are the confirmed SGSL-specific core — everything else is candidate reusable/adaptable plumbing. This split is itself the deliverable the addendum's §2 test was designed to produce.

---

## 4. Addendum §5 Implementation Gate — pre-filled answers

The addendum requires the design to document five things before implementation architecture freezes (§5). This section answers them now, from the pattern catalog above, so the eventual PRD/EXEC inherits rather than re-derives this analysis.

**1. Which proposed components are generic ontology-access concerns?**
Schema-to-typed-contract derivation (2.1), bounded/typed traversal accessors (2.2), a governed query-builder abstraction over one collection (2.3), transport/storage hiding (2.4), structured validate-before-apply results (2.5), the read/write namespace split (2.6), and curated capability exposure to agents (2.7).

**2. How does Palantir OSDK (or a comparable pattern) address each?**
See §2.1–2.7 above — each entry states the mechanism with a primary-source citation.

**3. Which patterns can be reused or adapted?**
Adopt-the-idea: 2.1, 2.5, 2.6, 2.8, and the fail-loud-bound half of 2.2. Adapt-with-changes: 2.3, 2.7, and the codegen/versioning half of 2.1 (deferred to post-v0 per reference-architecture §19). Adopt-intent-only (no code to borrow): 2.4.

**4. Which capabilities remain genuinely SGSL-specific?**
The Authority Firewall / observation-vs-ratification split (2.9) — confirmed no precedent exists in PROV-O, SHACL, or Palantir's own model. The richer runtime error/uncertainty taxonomy of reference-architecture §16 (2.10) — confirmed absent from OSDK's generation-time-only unsupported-type handling (medium confidence). Both should be built as originally specified in the reference architecture, not deferred to SDK-pattern research.

**5. Why is any bespoke generic ontology-access machinery necessary?**
None is, at the plumbing layer, based on this investigation — every generic concern identified has an adopt-or-adapt precedent. The only justified bespoke work is the two SGSL-specific items in point 4, which is exactly the addendum's intended outcome ("burden of justification belongs to the bespoke implementation").

---

## 5. Delivery recommendation

**Deliver this as a committed local markdown file (this document), not as a set of external links for agents to fetch at build time.**

Rationale:
- This repo's governance skills (`agentic-harness-authority`, `split-brain-authority`, `system-canon-propagation-authority`, and this arc's own `30-reference/` pair) are already versioned, git-diffable, locally-read authorities — a knowledge base that instead pointed an agent out to `palantir.com/docs` at implementation time would be inconsistent with that pattern, non-reproducible (Palantir's docs can change or move), and would require live web access during EXEC authoring that this repo's other authorities don't need.
- The addendum's own §3 stance — OSDK is "a required architectural reference, not a required dependency" — implies the *reference* itself should be durable and repo-local, since nothing about it depends on Palantir's docs staying reachable or unchanged.
- Citations are retained inline throughout §2 for human verification and deeper follow-up, but the *extracted, classified, judgment-bearing* content (the reuse recommendations, the matrix, the pre-filled gate answers) is what the future PRD/EXEC actually consumes — that judgment can't live externally because it doesn't exist externally; it's this investigation's output.
- If OSDK's docs materially change before Lane 1 implementation starts, the right move is to re-run the fork-based investigation pattern used to build this document and diff the result — not to have depended on live links in the interim.

This document is filed under `30-reference/` per the SGSL folder taxonomy (compass, non-authoritative) alongside the reference-architecture and addendum it grounds — never `40-deliverables/`, which is reserved for the actual semantic-service module and schema once built.

---

## 6. Open gaps and follow-ups

- **2.10's confidence is medium** — an absence-of-precedent claim from search, not a confirmed negative. If a future EXEC needs stronger grounding for the §16 error taxonomy's novelty, re-run a targeted search specifically for Palantir Function-execution runtime error handling (not action validation).
- **2.9's negative result could be strengthened** — a deeper OWL/RDF trust-framework literature search (belief revision, defeasible reasoning, epistemic vs. deontic ontologies) might surface a closer match to the observation/ratification split than was in scope here. Treat the current "SGSL-original" conclusion as sound but not exhaustively adversarially tested.
- **The OpenAPI-fallback claim in 2.1/2.4's sibling research** (Palantir publishes an OpenAPI spec as a language-agnostic contract) was corroborated via docs + one third-party writeup but the actual spec file was not inspected — if Lane 1 ever needs OpenAPI-level fidelity comparison, that inspection is still open.

---

## Governing reminder

Per the addendum §6: **build the software-governance semantics that are specific to the problem (§2.9, §2.10 above); reuse or adapt established ontology-access patterns for the plumbing beneath them (everything else in §2).** This document exists to make that split visible before implementation architecture freezes — it does not authorize freezing it.
