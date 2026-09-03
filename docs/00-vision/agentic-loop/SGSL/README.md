# Software Governance Semantic Layer (SGSL) — Artifact Index

> **Looking for the bigger picture?** This README indexes the SGSL arc only — the third,
> independent program in the org-graph line of work. For the two prior arcs it **consumes
> without amending** (the base Constitutional Graph Steward and the governance-control-plane
> retrofit), see [`../agentic-harness/README.md`](../agentic-harness/README.md) and
> [`../agentic-harness/AGENTIC-HARNESS-TOPOLOGY.md`](../agentic-harness/AGENTIC-HARNESS-TOPOLOGY.md)
> for how all of it fits alongside PT-2's other remediation skills.

**What this is:** Lane 1 of a three-lane direction that wraps the proven Steward substrate
in a bounded, read-only, typed semantic API (`query_governance` / `evaluate_seam` /
`get_evidence`) — so other agents can query governance state, request evidence, and
evaluate a seam without shelling out to a CLI and parsing prose. It reuses established
ontology-SDK patterns (Palantir OSDK as reference, not dependency) for generic
ontology-access plumbing and builds only the software-governance-specific semantics.
Lane 2 (coordination) and Lane 3 (execution) are named but explicitly **not** built here —
see the FIB's own expansion gate (§13). Lane 2's own pre-ratification artifacts (its FIB,
coordination-plane direction, and runtime evidence) live in the sub-arc
[`LANE-2/`](LANE-2/README.md), which inherits this same taxonomy one level down. **That gate's
Lane 2 subsection was OPENED on 2026-09-02** by human ratification of the Lane 2 FIB; Lane 3's
subsection remains closed.

**Folder taxonomy reused verbatim from `agentic-harness/`** (2026-08-17), so a session
already oriented in the base/retrofit arcs finds the same shape here: `00-authority` (what
you must obey) → `10-requirements` (what to build) → `20-plans-briefs` (how it executes) →
`30-reference` (compass, non-authoritative) → `40-deliverables` (source of truth,
tool-consumed) → `90-status` (where things are). Reusing the taxonomy is deliberate: it is
the same discipline the FIB itself enforces at the interface layer — one shape, cited by
reference, never reinvented per-arc.

---

## Current state (read this first)

- **FIB drafted, Status: Proposed.** `00-authority/FIB-software-governance-semantic-layer.md`
  is a direction awaiting its own independent human-ratification act — it is **not**
  admissible through either prior arc's expansion gate (see the FIB's own adjudication
  block, top of file, for why).
- **No PRD, no EXEC, no build.** `10-requirements/`, `20-plans-briefs/`, `40-deliverables/`,
  and `90-status/` are scaffolded empty, ready for the exemplar PRD → EXEC → parity-proof
  cycle the FIB's build path (§16) describes, once ratified.
- **Nothing here amends the live `steward_ruling` v0.1.0 contract or the `e3` governance
  binding.** Both stay exactly as EXEC-094 left them; SGSL v0 wraps them, never edits them.

---

## Authority chain (when documents conflict, higher wins)

```text
0. FIB-software-governance-semantic-layer   ROOT SCOPE AUTHORITY for this arc
                                             (in/out, capability surface, its own §13 gate)
   ── consumes, never amends, the base-arc and governance-retrofit authority chains
      in ../agentic-harness/00-authority/ — see that folder's own chain for those two.
1. LANE-1-...-DIRECTIVE-REVISED             the SGSL identity + required capability surface
                                             the FIB consolidates (00-authority/)
   ── REFERENCE-ARCHITECTURE + ADDENDUM are NON-authoritative (see 30-reference/)
2. [not yet written] exemplar PRD           REQUIREMENTS & ACCEPTANCE for SGSL v0
                                             (10-requirements/, once the FIB is ratified)
3. [not yet written] semantic_mediation     the request/response contract — its own
   schema freeze                            separate human-ratified act, parallel to
                                             ADR-064 (see FIB §6, §14)
```

---

## Folders

| Folder | Role | Contents |
|---|---|---|
| **00-authority/** | What you MUST obey | FIB (root scope, own expansion gate), the Lane-1 directive (identity + required capability surface) |
| **10-requirements/** | What to build | *(empty — awaiting the exemplar PRD, gated on FIB ratification)* |
| **20-plans-briefs/** | How it executes | *(empty — awaiting the EXEC-SPEC)* |
| **30-reference/** | ⚠ **NON-AUTHORITATIVE** — compass only, do NOT build from | reference-architecture (pattern survey: Neo4j, Palantir OSDK, SHACL, OBA, ontology-to-tools compilation), OSDK anti-reinvention addendum (guardrail — mandatory to *apply* per FIB §5.3, but the document itself is compass, not the frozen gate text), OSDK pattern-extraction knowledge base (cited, classified primary-source research pre-answering the addendum's §5 Implementation Gate — grounds FIB §5.3's context7/tavily house rule), Neo4j pattern-extraction research directive + its resulting knowledge base (complementary pass: how ontology-backed meaning is selected/grounded/presented, cross-validated against the OSDK KB — same non-authoritative standing) |
| **40-deliverables/** | **THE SOURCE OF TRUTH**, once built — tool-consumed | *(empty — will hold the semantic-service module, the `semantic_mediation` schema, and parity-proof example results, mirroring the base arc's `examples/`/`archive/`/`candidate/` split)* |
| **90-status/** | Where things are | *(empty — awaiting précis/handoff/efficacy-review artifacts once a build starts)* |
| **LANE-2/** | Sub-arc — the coordination lane, **ratified and active** | Its own `00-authority` / `10-requirements` / `20-plans-briefs` / `30-reference` / `40-deliverables` / `90-status` mirroring this table one level down. This arc's FIB §13 Lane 2 subsection was **opened 2026-09-02** by ratification of `FIB-H-LANE-2-E3-COORDINATION-001-AUTHORITATIVE`; next artifact is its REQUIRED ADR. See [`LANE-2/README.md`](LANE-2/README.md) |

Empty folders are scaffolded now, per the FIB's build path (§16), so future sessions have a
fixed home for each artifact class instead of re-deriving where things go.

---

## Reading order for a new session

```text
1. This README                                          (orient)
2. 00-authority/FIB-software-governance-semantic-layer   (the adjudication + scope: what
                                                            v0 is, what it is not, why it
                                                            needed its own FIB)
3. 00-authority/LANE-1-...-DIRECTIVE-REVISED              (the full identity + capability
                                                            surface the FIB consolidates)
4. 30-reference/*                                         (pattern survey + reuse guardrail
                                                            — rationale ONLY, never a plan)
   ── consult ../agentic-harness/00-authority/ for the base-arc and governance-retrofit
      FIBs this arc consumes without amending
   ── do not start 10-requirements/ or 20-plans-briefs/ work until the FIB is ratified
      by a human (see the FIB's Status block)
```
