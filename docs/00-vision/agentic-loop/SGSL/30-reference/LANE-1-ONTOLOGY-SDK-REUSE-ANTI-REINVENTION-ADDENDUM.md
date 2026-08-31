# Lane 1 Addendum — Existing Ontology SDK Reuse / Anti-Reinvention

**Status:** Architectural caveat / implementation guardrail  
**Date:** 2026-08-17  
**Applies to:** Lane 1 Software Governance Semantic Layer (SGSL) Directive and Lane 1 Reference Architecture  
**Primary external precedent:** Palantir Ontology SDK (OSDK)

---

## 1. Purpose

The Lane 1 direction remains valid.

Subsequent research identified that mature ontology platforms already provide patterns for typed, programmatic access to ontology resources. Palantir's Ontology SDK (OSDK) is a particularly relevant precedent: ontology-backed objects, links, queries, functions, and related capabilities are exposed through generated developer-facing interfaces rather than requiring consumers to operate directly on the ontology's storage representation.

This does not eliminate the need for the Constitutional / Org Graph or the SGSL.

It introduces an implementation guardrail:

> **Do not rebuild generic ontology-access infrastructure where an established ontology SDK pattern can be reused, adapted, or learned from. Bespoke implementation must be justified by software-governance semantics rather than by unfamiliarity with existing ontology tooling.**

---

## 2. Required Design Distinction

Every proposed Lane 1 component should be classified before implementation:

```text
proposed SGSL capability
        │
        ▼
Is this specific to software-governance semantics?
        │
   ┌────┴────┐
  yes       no
   │         │
   ▼         ▼
design /    compare against established
implement   ontology SDK patterns first
   │         │
   └────┬────┘
        ▼
implement only the justified delta
```

### Domain-semantic differentiation

Examples include:

- authority versus observation;
- ADR lifecycle interpretation;
- governed seam evaluation;
- authoritative-site status;
- software-governance conformance;
- evidence-backed permitted conclusions;
- human-decision requirements;
- graph reachability versus remediation authority;
- governance-accretion controls.

These are part of the SGSL's specific value.

### Generic ontology-access plumbing

Examples include:

- typed ontology objects and links;
- schema-derived client types;
- object/link query interfaces;
- application-scoped ontology projections;
- serialization contracts;
- generated client interfaces;
- transport adapters;
- ontology capability discovery;
- SDK versioning and regeneration patterns.

These should be reviewed against existing ontology SDK approaches before bespoke implementation.

---

## 3. Palantir OSDK as Required Reference, Not Required Dependency

Palantir OSDK should be treated as a **required architectural reference** during Lane 1 implementation design.

It is not, by this addendum, selected as:

- a runtime dependency;
- the SGSL implementation;
- a replacement for the Constitutional Graph;
- a replacement for current MultiDiGraph infrastructure;
- a required Palantir platform adoption;
- the semantic authority model for d3lt.

The purpose of studying OSDK is to identify which problems are already solved at the ontology-access layer and avoid confusing generic SDK engineering with SGSL-specific innovation.

---

## 4. SGSL Boundary Remains Stronger Than Generic Ontology Access

The SGSL is not intended to become merely an SDK over `MultiDiGraph`.

Its public contract remains semantically governed:

```text
query_governance(...)
evaluate_seam(...)
get_evidence(...)
trace_authority(...)
check_conformance(...)
```

rather than raw ontology manipulation.

The distinction is:

```text
generic ontology SDK
    exposes typed ontology capabilities

SGSL
    exposes bounded software-governance
    questions, evaluations, and evidence
    over an ontology-backed substrate
```

Existing SDK patterns may therefore supply or inspire the lower-level access machinery while the SGSL retains the domain-specific semantic mediation boundary.

---

## 5. Implementation Gate

Before Lane 1 implementation architecture is frozen, the design should document:

1. which proposed components are generic ontology-access concerns;
2. how Palantir OSDK or comparable ontology SDK patterns address those concerns;
3. which patterns can be reused or adapted;
4. which capabilities remain genuinely SGSL-specific;
5. why any bespoke generic ontology-access machinery is necessary.

The burden of justification belongs to the bespoke implementation.

---

## 6. Governing Maxim

> **Build the software-governance semantics that are specific to the problem; reuse or adapt established ontology-access patterns for the plumbing beneath them.**

The Constitutional Graph remains the ontology substrate.

The SGSL remains the governed semantic boundary.

Existing ontology SDKs become implementation references so that neither layer is burdened with infrastructure the industry has already learned how to build.
