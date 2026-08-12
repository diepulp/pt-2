---
id: ADR-064
title: Governance Ruling-Schema Re-Freeze (Org-Graph Retrofit)
status: Accepted
date: 2026-08-06
owner: Human (constitutional ratification, FIB §6/§11)
decision_scope: >
  Records the human ratification of the Steward ruling-shape re-freeze that admits the
  governance binding tier (governing_decisions, control_coverage, authority_site_facts,
  permitted_sdlc_routes, required_sdlc_artifact, selected_route_reason), overturns the
  DEC-BUILD-1 comment-form workaround for these fields, narrows human_decision_required,
  and mandates content-hash tamper-evidence. Decision-only; mechanics belong to the EXEC-SPEC.
triggered_by: >
  FIB-org-graph-governance-retrofit.md §6 (ratified 2026-08-12 — corrected; see scope_authority note). The base ruling schema is
  additionalProperties:false and admits none of the governance fields; extending the graph
  from anatomy to governance requires re-freezing a frozen constitutional contract — a
  human-ratified act, not a PRD assumption.
scope_authority: FIB-org-graph-governance-retrofit.md (ratified 2026-08-12)
scope_authority_note: >
  CORRECTED 2026-08-12 (DA-EXEC-094 VER-1). This field previously read "ratified 2026-08-06."
  No ratification record substantiated that date, and the FIB's own Status block still read
  "Proposed — awaiting human ratification" until 2026-08-12. The actual ratification act is
  dated 2026-08-12 and is recorded in that document's Ratification Record. This ADR therefore
  PREDATES its own scope authority's ratification — recorded plainly rather than smoothed over.
  The ADR's own decision date (2026-08-06) is unchanged; only the claim about the FIB is corrected.
records_ratification_of: D-1 (feature org-graph-retrofit, RFC §4 / §6)
related:
  - FIB-org-graph-governance-retrofit.md
  - ADR-039  # Measurement Layer §D3 (close-time theo materialization) — first bound decision
  - ADR-065  # observed-vs-ratified authority firewall (companion)
supersedes_workaround: DEC-BUILD-1 (comment-form provenance) for the governance fields only
---

# ADR-064: Governance Ruling-Schema Re-Freeze (Org-Graph Retrofit)

## Status

Accepted — this ADR **records** the human ratification performed 2026-08-06 under FIB §6/§11. It does not *make* the decision; the re-freeze is a constitutional act reserved to the human. The graph, the Steward, and the feature-pipeline never self-authorize it.

## Context

The base Constitutional Graph Steward arc froze the `steward_ruling` shape as `additionalProperties: false` and validated it (schema ↔ golden GREEN). That shape rules over **anatomy**. The ratified org-graph governance retrofit extends the Steward from anatomy to **governance** — binding ratified decisions, control obligations, authority-site facts, and SDLC routing into the ruling as read-only connective tissue.

Because the frozen contract admits none of these keys, admitting them is a **re-freeze of a frozen constitutional contract** — an act the FIB (§6) and the human-authority boundary (§11) reserve to a human. A build-time refinement (DEC-BUILD-1) previously carried `direct_graph_evidence` provenance as **inline YAML comments** precisely *because* the schema could not be amended in-EXEC. The retrofit requires these governance fields to be **first-class**, so the comment-form workaround must be overturned for them.

## Decision

The human ratifies the following re-freeze of the `steward_ruling` contract:

1. **Admit the governance binding tier as formal fields** (not comments): `governing_decisions`, `control_coverage`, `authority_site_facts`, `permitted_sdlc_routes` (mechanical tier), and `required_sdlc_artifact` / `selected_route_reason` (judgment tier). The mechanical/judgment split is preserved: mechanical fields are graph lookups over ratified bindings, never reasoned into existence; the route *selection* is judgment and must be a member of the mechanically-derived permitted set. **Terminology refinement (part of this ratification):** within `authority_site_facts`, authority is named `authoritative_site` (ratified authority) with an `authority_status` of `ratified | contested | provisional` (supersession is carried separately by `superseded_by: <reference | null>`, mirroring the decision-lifecycle separation — a superseded authority is not an active status), plus `authority_scope` / `ratified_by` / `effective_from` — **not** `canonical_author`. "Canonical" is reserved for durable semantic identity, not current architectural authority (see ADR-065); a violation reads "bypasses current ratified authority," never "non-canonical."

2. **Overturn DEC-BUILD-1's comment-form** for these fields. Governance provenance is carried as validated schema fields, not inline comments. (DEC-BUILD-1 remains untouched for anything outside this governance tier.)

3. **Narrow `human_decision_required`.** It fires only on genuine constitutional need: (a) authority is contested or unratified; (b) a frozen-decision conflict requires amendment or supersession; (c) ownership or constitutional semantics must be established. Other non-implementation outcomes yield `admissibility.decision = defer`, **not** a human escalation. This narrows the FIB §6 trigger-(c) wording and reconciles into the §6 text as part of this ratification.

4. **Mandate content-hash tamper-evidence.** Every ruling records content digests (graph, ruling-schema, governance-binding contract, and the acceptance oracle), because matching version *labels* do not prove compatibility. Incompatible or unrecognized combinations are rejected. **The EXEC-SPEC must define the exact byte source and hashing method for each digest** — otherwise reproducibility drifts across serializers or normalized YAML output.

The re-freeze binds **decisions into** the graph; it never makes the graph the **source of authority** (map-federation, FIB §12). The ADR corpus, SRM, and SDLC taxonomy remain their own single sources of truth.

## Consequences

**Positive.** The Steward can cite which ratified decision governs a meaning, whether it is implemented or bypassed, and whether an invariant's required controls have bound evidence — the machine-readable connective tissue the RCA showed was missing. Tamper-evidence makes a half-applied or altered retrofit fail closed rather than emit a plausible-but-wrong ruling.

**Negative / cost.** The frozen contract is now versioned across a re-freeze. **Pre-re-freeze rulings remain valid under their original schema version** (the proven base-arc ruling is not retroactively invalidated) — they are simply **not valid inputs to the governance-retrofit contract**. The governance vocabulary is harness-internal (not a runtime SRL term set), but it is still a semantic extension of the harness ontology — this ratification *is* its admission gate.

**Boundary preserved.** The graph reports **binding-present, never binding-correct** (FIB §4). Nothing here lets the graph declare an invariant "controlled" because a control list is populated, decide a governance question, or assign an authority-site — those remain §11 human acts (see ADR-065).

## Non-Goals

- Not defining the JSON Schema bodies, field types, enums, or emission code — those are EXEC-SPEC content produced by build-pipeline.
- Not executing any control, ingesting any corpus, or discovering authority sites from code (FIB §8/§13).
- Not ratifying any authoritative-site (that is ADR-065's firewall; the theo authority remains contested).
