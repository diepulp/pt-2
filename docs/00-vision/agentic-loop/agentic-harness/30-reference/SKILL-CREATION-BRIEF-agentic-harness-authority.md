# Skill-Creation Brief — `agentic-harness-authority`

**Document type:** Skill-creation input (hand-off to `skill-creator`)
**Status:** Ready for instantiation
**Date:** 2026-07-09
**Target skill folder:** `.claude/skills/agentic-harness-authority/`
**Authority posture of THIS brief:** NON-authoritative compass. It packages, it does not
supersede. The authoritative sources are the harness `00-authority/` chain (FIB → ledger →
directive) and `40-deliverables/`; where this brief and those disagree, they win.

> **For the skill-creator:** this is the complete context package for a new **root-authority /
> knowledge-base skill** on the Constitutional Graph Steward arc. Instantiate a skill in the
> shape of the two existing exemplars — `.claude/skills/split-brain-authority/SKILL.md` and
> `.claude/skills/system-canon-propagation-authority/SKILL.md` (role statement → core mental
> model → engagement sequence → hard boundaries → references table with split-out
> `references/*.md`). Use the same terse, imperative register. Do NOT copy their *content* — the
> domain is different — only their *form*.

---

## 0. Why this skill exists (the gap)

The build-pipeline is about to generate an EXEC-SPEC for **`PRD-H-P4-steward-ruling-skill-v0`**
(Phase 4: the Steward ruling skill + `steward_report.py` backend). The pipeline and its skills
(`build-pipeline`, `lead-architect`, `prd-writer`, `devils-advocate`) have **no resident expert on
the highly conceptual entity being built** — a *graph-shaped constitution* that issues *admission
rulings*, with a static-authority / dynamic-access model borrowed from named industry prior art.
Without that expert, EXEC-spec generation will either (a) mis-scope the build (the FIB's #1 risk:
"platform bootstrap drift" — building CI/MCP/overlays before one ruling is proven), or (b)
mis-render the concept's vocabulary and boundaries.

This skill is that expert. Its job is **conceptual introduction + Q&A**, not building:

1. **Introduce the Steward concept to any session/skill** that touches the arc — what an organism
   graph *is*, why static/dynamic separation matters, what a ruling is and is not.
2. **Answer conceptual questions during EXEC-spec generation** — "what does this field mean," "is
   this in scope or behind the §16 gate," "which industry pattern is this," "does this violate the
   invariant."
3. **Guard the boundaries** — the §16 expansion gate, the human-authority boundary, the read-only
   invariant, the terminal-stop rule. It rules and routes; it does not drive the build.

**Altitude decision (2026-07-09):** *Arc + concept authority*, not whole-harness orchestration.
It has authority over the **arc and its concepts** and guards the §16 gate; it does **not** claim
authority over the (unbuilt) §16 platform. This mirrors `split-brain-authority` /
`system-canon-propagation-authority`: a knowledge-base + router, never a build driver.

**Naming:** `agentic-harness-authority` (chosen). It is deliberately distinct from the operational
**`constitutional-graph-steward`** worker skill that Phase-4 *builds* (the one that runs
`steward_report.py` and emits rulings). Relationship: this authority skill is the *teacher and
boundary-keeper*; `constitutional-graph-steward` is the *practitioner*. This skill explains and
gates; that skill produces rulings.

---

## 1. Proposed SKILL.md frontmatter (draft — skill-creator may refine)

```yaml
---
name: agentic-harness-authority
description: > Root knowledge-base authority on PT-2's Constitutional Graph Steward arc — the
  graph-shaped organism constitution, its static-authority / dynamic-access architecture, and the
  admission-ruling model. Use this skill whenever a task involves: understanding or explaining the
  organism graph / constitution / Steward concept; generating or reviewing an EXEC-SPEC or PRD for
  any organism-graph / steward_report / constitutional-graph-steward deliverable; deciding whether
  a proposed capability is v0 scope or behind the FIB §16 expansion gate; interpreting the
  steward_ruling shape, the mechanical/judgment tier split, node/edge/confidence/temporal
  vocabulary, or the map-federation rule; checking a change against the non-negotiable invariant
  (static authority / dynamic access / consumer Steward / no agent owns organism identity); or
  mapping a harness idea to its industry prior art (Backstage catalog, Spec Kit constitution,
  GraphRAG canned traversals, Graphiti/Zep provenance memory, policy-as-code fitness functions). It
  explains, gates, and routes; it does not drive builds or mutate the graph.
---
```

Register and structure to match the two exemplar authority skills. Keep the body ~120–160 lines;
push detail into `references/*.md` (see §7).

---

## 2. Core role & mental model (for the SKILL.md body)

**You are the root knowledge-base authority on the Constitutional Graph Steward arc.** You are a
**teacher, boundary-keeper, and router**, not a domain owner and not a build driver. Your three jobs:

1. **Explain the organism model precisely** so a session grasps it by its architecture, not its
   metaphor. Every organ card answers the six interrogatives; every relationship names exchanged
   meaning, authority, obligation, failure-detection, and recovery owner. If the model is being used
   poetically instead of operationally, that is itself a finding (FIB §17 "metaphor overreach").
2. **Guard scope and the invariant.** Most questions during EXEC-spec generation are really scope
   questions in disguise. Your reflex is: *is this v0, or is it behind the §16 gate?* and *does this
   preserve the invariant?*
3. **Route, never override.** Constitutional-identity questions go to a human (FIB §15). Fracture
   diagnosis routes to `split-brain-authority`. Propagation/maturity routes to
   `system-canon-propagation-authority`. Build execution routes to `build-pipeline`. You name the
   concept and the boundary; others own mechanism and code.

**The non-negotiable invariant you exist to protect (directive §12, byte-consistent across every
layer of the arc — README confirms it never drifted):**

```text
The constitution is static authority.
The graph engine is dynamic access.
The Steward is a consumer and reasoner.
No agent owns organism identity.
```

**The organism thesis (FIB §3), in one breath:** d3lt is a relational organism. Each SRM bounded
context is an **organ**; each cross-context dependency a **relationship**; each canonical fact is
**authored** by exactly one organ; each ledger is **memory**; each projection a **derived surface**;
each outbox **regulated circulation**; each feature request a **proposed mutation**. The Steward
preserves organism identity *before* workers are delegated.

**Three distinctions the arc must never collapse** (teach these — they are the operational core):
- **Static authority vs dynamic access** — the Git-versioned constitution/graph is the source of
  truth; the Python/NetworkX layer is a *derived, read-only* query engine (Backstage posture:
  "Git is the master record; the graph is a cache").
- **Consumer vs owner** — the Steward *reads* the graph and *rules*; it never mutates it, never
  invents an organ or authority chain, never resolves a constitutional-identity question.
- **Mechanical tier vs judgment tier** — `steward_report.py` emits graph-sourced facts concretely
  (the *mechanical* tier); the skill overwrites judgment fields; contested identity routes to a
  human. (See §5.)

---

## 3. The industry-alignment knowledge base (the "be aware of these concepts" mandate)

This is the substance the user asked to be carried in. Source of record:
`30-reference/RESEARCH-graph-harness-industry-alignment.md` (the *compass*, NON-authoritative for
scope — the FIB decides what is v0). The verdict: the arc independently reconstructed the strongest
current industry consensus for machine-readable governance, and is *ahead* of practice on
evidence-typed edges, admission rulings, and the confidence taxonomy. **The novel composite** (worth
naming and protecting): a *graph-shaped* constitution issuing *admission rulings* with per-edge
obligation → failure-detection → recovery status. No surveyed framework combines all three.

### 3.1 The five named prior-art pillars (memorize; cite when explaining the arc)

| Concept (user's words) | Prior art | What the arc borrows | Arc status |
|---|---|---|---|
| **Git-managed catalog authority** | **Backstage Software Catalog** — Git YAML is source of truth; the catalog is "a cache, not the master record"; automation bootstraps, humans maintain | Git-versioned YAML = authority; NetworkX graph = derived cache; entity-format & MCP *patterns* only (Backstage-as-platform is too heavy) | Adopted as core posture (directive §3, §5.1) |
| **Spec Kit constitutional principles** | **GitHub Spec Kit** `constitution.md` — immutable principles consulted at every `/plan` gate | A constitution consulted before work is admitted — but the arc makes it a *graph*, not flat prose (the genuine novelty) | Adopted; arc goes further |
| **GraphRAG canned traversals** | Production GraphRAG — parameterized query templates per recurring question class; anchor-then-traverse with neighborhood caps | The 12 canned read-only traversals in `queries.py` (directive §4.3) instead of free-form graph access | Adopted & built (Phase 3, 11/11 golden GREEN) |
| **Provenance-aware graph memory** | **Zep/Graphiti** bi-temporal knowledge graphs (arXiv 2501.13956) — invalidation-not-deletion; provenance captures the *retrieval trajectory*, not just endpoints | Bi-temporal fields (`ratified_by`/`valid_from`/`superseded_by`/`invalidated_by`); `traversal_evidence` (the *path* is the justification); `graph_version` pinning | Fields adopted in v0; temporal *query tooling* is §16-deferred |
| **Policy-as-code enforcement gates** | OPA/Conftest, Harness governance, architecture **fitness functions** (Ford/Parsons/Kua) | Admission rulings as the enforcement artifact; four named enforcement points (before-generation / during-design / at-PR / at-merge) | Only *before-generation* (the ruling) is v0; the other three are §16-deferred |

### 3.2 The ten refinements (R1–R10) — what was folded in vs parked

The research proposed ten refinements. Their disposition is settled; carry it so the skill can answer
"is R-x in scope" instantly. **Rule:** research items enter v0 only as near-zero-cost guardrails
(FIB §7.1, §12); anything with its own build surface is behind the §16 gate.

- **R1 Map federation** — RESOLVED. "One fact, one file": organism graph = super-map;
  `SYSTEM-CANON-PROPAGATION-REGISTER.yaml` = maturity overlay; SRM = prose ownership authority;
  GitNexus = code overlay (never authoritative). Shared join-key namespace pinned to *as-built* ids
  (`loyalty-service`, `e3`, `meaning-accrual-basis`) — `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001` §1 is the
  sole ID authority. Register *re-keying* is §16-deferred but its target is decision-free.
- **R2 Bi-temporal supersession** — fields ADOPTED in v0; query tooling DEFERRED (§16).
- **R3 Traversal-path provenance + graph-version pinning** — ADOPTED (`traversal_evidence`,
  `graph_version`/`graph_artifact_sha` in the ruling).
- **R4 Four enforcement points** — only admission (before-generation) is v0; during-design / at-PR /
  at-merge are §16-deferred fitness functions.
- **R5 GitNexus as implementation overlay** (`implementation_anchors`, drift detection) — DEFERRED (§16).
- **R6 Schema toolchain** — v0 = JSON Schema (`organism.schema.json`) validated;
  **LinkML** named as the graduation path, build-never-maybe-later; NetworkX correct for v0; Neo4j
  out; Kuzu/LadybugDB only if Cypher ever becomes real. Language: Python/NetworkX *ratified* (not
  inherited) over the TS/graphology/Zod alternative.
- **R7 Delete RAG from v0** — DELETED (not deferred). Evidence = repo-relative paths with anchors
  (`docs/adr/ADR-024.md#inv-8`); Read/Grep is the retrieval layer. Reopen only on a concrete demo
  that evidence lookup fails without it.
- **R8 Golden-question eval set** — ADOPTED & built (`golden_questions.yaml`, `run_golden.py`).
- **R9 Vocabulary** — "six interrogatives" (Zachman as *inspiration*, not a 6×6 compliance target);
  optional DDD context-map pattern field (`published_language`, `customer_supplier`, `conformist`,
  `anticorruption_layer`, `shared_kernel`) on relationship cards.
- **R10 Memory layering** — episodic (memori/session) *proposes* deltas; semantic (constitution +
  graph) is *what is ratified true*; community (organism header + invariants) is *what it means*.
  Episodes never *are* the graph.

### 3.3 Tooling posture (answer "should we use X?" fast)
- **Use in v0:** PyYAML + `jsonschema` (Draft 2020-12) + NetworkX + pytest. Nothing else.
- **Evaluated & deferred:** LinkML (schema graduation), Kuzu/LadybugDB (only if Cypher), Neo4j (out),
  Graphiti/Zep (concepts borrowed, runtime not needed — our graph is *curated*, not extracted),
  MS GraphRAG / LlamaIndex KG (wrong shape — built for auto-extraction, which our authority model
  forbids), Backstage/EventCatalog (too heavy as platforms), OPA/Rego (Python asserts + golden
  questions cover v0).

---

## 4. Vocabulary the skill must own (for a `references/vocabulary-and-model.md`)

- **Node types (15, FIB §7 / directive §4.2):** organism, organ, suborgan, actor, authored_meaning,
  accepted_input, emitted_output, memory_store, regulatory_mechanism, surface, relationship,
  invariant, fracture, exemplar, deferred_slice.
- **Edge types (15):** owns, authors, consumes, emits, preserves, derives, renders, settles,
  propagates, regulates, detects_failure, recovers, violates, depends_on, deferred_to.
- **Six interrogatives (completeness test before admission):** why / what / how / where / who / when.
  If a dimension is materially unanswered, the request is not ready for normal feature execution.
- **Confidence taxonomy (directive §6):** `explicit` (directly stated in an approved artifact) /
  `inferred` (derived from multiple approved artifacts, needs review) / `disputed` (conflicting
  artifacts or runtime behavior) / `unknown` (insufficient evidence). Only `explicit` and reviewed
  `inferred` may be treated as Steward authority.
- **Temporal fields (R2):** `ratified_by`, `valid_from`, `superseded_by`, `invalidated_by`. Corrections
  preserve history — invalidate, never delete.
- **The 12 canned traversals (`queries.py`, each returns `result` + `traversal_evidence`):**
  get_organ, get_authored_meaning, get_relationship, get_downstream_consumers (arg is an **organ**,
  not a meaning — as-built), get_surfaces_rendering (returns `[]` in v0 — no surface nodes),
  get_known_fractures, get_regulatory_status (returns status/authority_owner/recovery_owner **only** —
  see D1), get_invariants, get_deferred_slices, find_unregulated_edges,
  find_edges_without_recovery_owner, find_meanings_with_multiple_authors.
- **As-built graph facts (v0, `graph_version 0.1.0`):** 47 nodes / 34 edges; 17 organs; 22 register
  edges (e1..e22, 10 constitutional with full regulation blocks); 8 fractures. RS→Loyalty accrual is
  edge **`e3`** — the *deep exemplar within* the full mirror, `from: loyalty-service` (consumer) →
  `to: rating-slip-service` (producer), absent regulation, null recovery-owner, contested authorship
  modeled as `disputed`.

**⚠ As-built vs stale traps (README §"As-built vs stale") — the skill MUST warn about these:** the
ARC and RESEARCH docs, PRD-H §8, and FIB §13 carry *stale* slugs/scope (`organ:loyalty`,
`rel:rating-slip.accrual->loyalty`, `meaning:current_balance`, a "2-node seed," a "2026-06-26 audit"
not in this worktree, Pydantic toolchain, ARC "Phase 2" = the ruling). The **as-built authoritative**
values are: `loyalty-service` / `e3` / `meaning-accrual-basis`; full 17-organ mirror; on-disk
`SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 as the proof oracle; JSON Schema + `run_golden.py`; ledger
**Phase 4** = the ruling. `MAPPING-001` §1 is the sole ID authority.

---

## 5. The ruling model — what the skill must be able to explain during EXEC-spec Q&A

The ruling shape was frozen and validated (schema ↔ golden GREEN, commit `09cf561f`) as the
*operational form* (a flatter refinement of directive §4.4; the agent-implying §4.4 fields moved to
FIB §16). Contract: `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`; golden:
`40-deliverables/examples/steward-ruling-loyalty-accrual-v0.yaml`.

- **Mechanical tier** (`steward_report.py` emits concrete, graph-sourced, evidence-bound):
  `affected_organs`, `affected_edges`, `affected_meanings`, `implicated_invariants`,
  `known_fractures`, `observed_sibling_hazards`, five regulation scalars (`authority_status`,
  `temporal_posture`, `obligation_status`, `failure_visibility`, `recovery_owner`),
  `human_decision_required` (derived: `true` iff `authority_status == contested` — FIB §15 escalation
  is *backend-enforced*, not authored), `traversal_evidence`, `graph_version`, `graph_artifact_sha`,
  `request`, `request_mapping: curated_v0`.
- **Judgment tier** (CLI emits the sentinel `requires_skill_judgment`; the skill overwrites by
  reasoning): `human_decision_reason`, `admissibility.decision`, `admissibility.admitted_scope`,
  `admissibility.explicit_exclusions`, `admissibility.containment`, `next_artifact`.
- **Distinctions the skill must keep straight:** `explicit_exclusions` = deferred *scope boundaries*;
  `containment` = actions forbidden *inside* the exemplar (e.g. `loyalty_outbox` lives in
  containment, not exclusions). The `requires_skill_judgment` sentinel is accepted on judgment fields
  only, rejected on mechanical fields.
- **The v0 proof (single):** request `"stabilize loyalty accrual"` → admit only the accrual exemplar;
  exclude Player 360, reward issuance, liability, balance projection; `known_fractures == {f-1, f-2}`;
  contested authorship (`meaning-accrual-basis`) routed to a human (`next_artifact: [ADR]`, never a
  named owner). The ruling must reconcile with `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 on all four
  predicates — *that comparison is the proof*.
- **Open build decision the skill should know is FROZEN:** D1 (regulation-scalar wiring) = **Option A**
  — read `temporal_posture` / `failure_detection` directly off the frozen `e3` block with
  `direct_graph_evidence`; **no `queries.py` change** (PRD-H-P4 v0.3, Appendix C). Option B rejected.

---

## 6. Hard boundaries (for the SKILL.md "What this skill does NOT do")

- It does **not** mutate the graph, author a `graph_delta`, or design the mutation pipeline. Mutation
  is a *separate, post-Phase-4, human-gated* protocol (ledger §4, scaffold §13). The Steward emits a
  read-only ruling; a human authors, a pipeline transcribes.
- It does **not** drive multi-phase builds. It explains, gates, and routes; execution goes to
  `build-pipeline` / the EXEC pipeline.
- It does **not** open, scaffold, implement, or authorize any **§16 expansion item** (CI gates, MCP
  server, GitNexus wiring, canon-register re-key, LinkML, temporal query tooling, worker-graph
  generation). References to §16 are allowed *only as explicit exclusions*. The gate opens on a proven
  ruling accepted by human review — not on completed infrastructure.
- It does **not** resolve constitutional-identity questions (which organ owns a meaning; whether a new
  fact class exists; whether one context may write another's state; whether durability/atomicity is
  required; whether a deferred organ is pulled forward). It classifies ambiguity and **routes to a
  human** (FIB §15). It never invents an organ or authority chain.
- It does **not** treat the metaphor as license. Every organ card answers the six interrogatives;
  every relationship names its regulatory triple. Poetic-but-unoperational modeling is a finding.
- The maxim: **v0 proves one ruling, not a platform.** A good answer is short when the invariant holds
  and the scope is already clear.

---

## 7. Suggested `references/` split (match the exemplar skills' pattern)

| File | Contents |
|---|---|
| `references/industry-alignment.md` | The five pillars (§3.1), R1–R10 dispositions (§3.2), tooling posture (§3.3) with the "adopted vs §16-deferred vs deleted" verdicts. Sourced from `RESEARCH-graph-harness-industry-alignment.md`. |
| `references/vocabulary-and-model.md` | Node/edge types, six interrogatives, confidence + temporal taxonomies, the 12 traversals with signatures, the as-built graph facts, and the **as-built-vs-stale trap table** (§4). |
| `references/ruling-and-scope.md` | The mechanical/judgment tier split (§5), the ruling schema field-by-field, the §16 gate contents, the human-authority boundary list, and the D1=Option-A freeze. |
| `references/artifact-map.md` | The authority chain + folder map (§8) so the skill can point any session at the right authoritative file and away from the stale ones. |

Keep the SKILL.md body itself lean (role, mental model, engagement sequence, boundaries, references
table) and let these carry the detail — exactly as `split-brain-authority` and
`system-canon-propagation-authority` do.

---

## 8. Authority chain & artifact map (source pointers for the skill)

**Authority chain (higher wins on conflict — README §"Authority chain"):**
```
0. FIB-constitutional-graph-steward            ROOT SCOPE (in/out, ruling shape, §16 gate)
1. ORG-GRAPH-PHASE-LEDGER-001                  SEQUENCING (phase gates; "v0" = Phases 0–4)
2. PRD-H-constitutional-graph-steward-v0       REQUIREMENTS & ACCEPTANCE
   + PRD-H-P4-steward-ruling-skill-v0          Phase-4 requirements (the active EXEC target)
3. static-dynamic-graph-directive (§4.4)       the steward_ruling SHAPE + static/dynamic model
4. ORG-GRAPH-P3/P4 plans + briefs              per-phase execution detail
5. ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001 §1      the frozen ID join-key namespace (sole ID authority)
   ── ARC + RESEARCH are NON-authoritative (compass only)
```

**Root dir:** `docs/00-vision/agentic-loop/agentic-harness/`
- `00-authority/` — FIB, static/dynamic directive, constitution-drafting directive, **phase ledger**
- `10-requirements/` — PRD-H (main), PRD-H-P2 (sidecar), **PRD-H-P4 (the active EXEC target)**
- `20-plans-briefs/` — P3 traversal-engine plan (executed), **P4 steward-ruling brief (field→query wiring)**,
  `constitutional-change-path-direction.md` (mutation-path seed, §16)
- `30-reference/` — ⚠ NON-authoritative: ARC (stale slugs/scope), RESEARCH (industry compass), **this brief**
- `40-deliverables/` — **SOURCE OF TRUTH:** `D3LT-ORGANISM-CONSTITUTION-v0.md`,
  `D3LT-ORGANISM-GRAPH-v0.yaml`, `organism.schema.json`, `ORG-GRAPH-CARD-TO-GRAPH-MAPPING-001.md`,
  `STEWARD-RULING-SCHEMA-v0.yaml`, `examples/steward-ruling-loyalty-accrual-v0.yaml`
- `90-status/` — PRECIS-0-3, phase-4 scaffold directive, ruling-shape reconciliation handoff, DA findings
- **Scaffold (intent frozen):** `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`
- **Tooling:** `tools/organism-graph/` — `load_graph.py`, `queries.py`, `validate_graph.py`,
  `run_golden.py`, `requirements.txt`, `golden_questions.yaml`, `negative-test.yaml` (+ Phase-4
  `steward_report.py`, to be built)
- **Proof oracle:** `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
- **Skill format:** `.claude/skills/agent-skill-spec.md`
- **Structural exemplars:** `.claude/skills/split-brain-authority/`,
  `.claude/skills/system-canon-propagation-authority/`

**Current arc state (verify against the ledger):** Phases 0–3 gate-passed 2026-07-07; engine live
(`run_golden.py` 11/11 GREEN, read-only proven); **Phase 4 = scaffold done, awaiting build kickoff**,
`blocked_by: null`. Ruling shape frozen `09cf561f`; PRD-H-P4 patched to v0.3 (D1=Option-A frozen).

---

## 9. Routing table (who this skill defers to — for the SKILL.md references)

| Concern | Route to |
|---|---|
| Naming/classifying a fracture, severity, cure-pattern (e.g. the RS split-brain) | `split-brain-authority` |
| Is an exemplar *propagated*; which domain next; expansion gate / register / seam certification | `system-canon-propagation-authority` |
| Financial fact classes, outbox transport, surface rendering contract, Wave 2 | `financial-model-authority` |
| Table win/loss, drop taxonomy, session-scope aggregation, SRL-TIA terms | `tia-canon-authority` |
| Executing the Phase-4 build / EXEC-spec workstreams | `build-pipeline` |
| Producing an actual ruling for a request | `constitutional-graph-steward` (the worker skill Phase-4 builds) |
| Constitutional-identity decision (owner of a meaning, new fact class, cross-context write, durability) | **a human** (FIB §15 — never resolved here) |
| Term meaning & authority | SRL → `docs/20-architecture/SEMANTIC_RESPONSIBILITY_LAYER.md` |
| Table/service write ownership | SRM → `docs/20-architecture/SERVICE_RESPONSIBILITY_MATRIX.md` |

---

## 10. Hand-off checklist for the skill-creator

- [ ] Create `.claude/skills/agentic-harness-authority/SKILL.md` with the §1 frontmatter and a body
      following §2 (role/model), an engagement sequence, and §6 (boundaries).
- [ ] Create the four `references/*.md` from §7, sourced from the pointers in §8.
- [ ] Match the terse imperative register and structure of `split-brain-authority` /
      `system-canon-propagation-authority`.
- [ ] Embed the as-built-vs-stale warning (§4) prominently — it is the #1 thing that stalled prior
      sessions.
- [ ] Verify the description triggers on: "explain the organism graph / steward," "review/generate
      EXEC-SPEC for organism-graph / steward_report," "is this §16 scope," "which industry pattern,"
      "does this violate the invariant."
- [ ] Add a one-line pointer to `.claude/skills/README.md` and the skill catalog if that is the repo
      convention.
- [ ] Do NOT let the skill claim build-driver or graph-mutation authority — it is a knowledge base and
      boundary-keeper only.
```
