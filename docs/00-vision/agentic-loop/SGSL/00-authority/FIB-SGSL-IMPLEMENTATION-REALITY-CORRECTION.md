# FIB Correction — SGSL Implementation-Reality Reconciliation

**Status:** Corrective companion to `FIB-software-governance-semantic-layer-AUTHORITATIVE.md`  
**Date:** 2026-08-29  
**Applies to:** Lane 1 — Software Governance Semantic Layer (SGSL)  
**Basis:** Post-FIB Org-Graph Programmatic API Reality Investigation and SGSL Capability Gap Map  
**Intent:** Correct assumptions in the authoritative FIB that were falsified or materially narrowed by implementation discovery. This correction does not reopen the Lane 1 direction.

---

## 1. Correction Trigger

The authoritative SGSL FIB was drafted before the existing Org Graph programmatic API and Steward mechanical backend were fully documented.

The subsequent implementation-reality investigation established that a substantial portion of the proposed SGSL capability already exists as tested, deterministic Python machinery.

The implementation baseline therefore changes the Lane 1 starting assumption from:

> build a new semantic service layer over the Org Graph

to:

> **extract, normalize, document, and semantically harden the already-existing Org Graph / Steward programmatic capability, adding only gaps demonstrated by the implementation baseline.**

The proposed SGSL architecture remains valid as a public semantic boundary. The amount and location of new implementation work are materially smaller than the original FIB implied.

---

## 2. Current-Reality Adjudication

The investigation produced a sharply split hybrid outcome.

### Outcome A — capability substantially exists

The following SGSL concerns already substantially exist in proven implementation:

- graph query capability;
- traversal evidence;
- deterministic governance derivation;
- authority-state representation;
- human-decision escalation;
- permitted SDLC route derivation;
- required SDLC artifact derivation;
- selected-route reasoning representation;
- machine-readable ruling construction;
- programmatic Python invocation;
- CLI access over reusable Python machinery;
- transport-neutral core behavior.

For these concerns, Lane 1 is primarily:

```text
RETAIN + EXTRACT + ADAPT / NORMALIZE
                ↓
      SGSL public semantic contract
```

No replacement engine is authorized merely to conform implementation naming to provisional SGSL vocabulary.

### Outcome C — one substantive semantic boundary remains unresolved

The genuine unresolved capability is the **generative interpretation of `evaluate_seam`** if that operation means:

> deterministically select one route, judgment, or remediation direction from the set of governance-permitted alternatives.

The current deterministic backend does not perform that selection. That absence is intentional rather than merely incomplete.

The existing implementation already derives the **permitted semantic space** and conditions requiring human judgment. Selection among lawful alternatives remains outside the deterministic graph machinery.

---

## 3. Corrected Meaning of `evaluate_seam`

For Lane 1 v0:

> **`evaluate_seam` evaluates a seam against deterministic governance constraints and returns what follows mechanically from current authority, evidence, and rules. It does not select among governance-permitted alternatives.**

A conforming evaluation may determine:

```text
authority state
observation state
constraint findings
violations
permitted SDLC routes
required SDLC artifact
human-decision triggers
supporting evidence
derivation provenance
governed uncertainty
```

It must not independently determine:

```text
the preferred lawful route
the final remediation choice
a new policy judgment
a human-owned architectural decision
```

Conceptually:

```text
evaluate_seam(e3)
        ↓
deterministic governance evaluation
        ↓
what is permitted / forbidden?
what evidence supports it?
what authority state applies?
is judgment still required?
        ↓
bounded semantic possibility space
        ↓
Steward reasoning / human judgment / future authorized consumer
        ↓
selection among permitted alternatives
```

The SGSL constrains judgment. It does not silently replace judgment.

---

## 4. Preserve Existing Route Semantics

The FIB's illustrative `next_capability` field must not replace the richer distinction already present in implementation:

```text
permitted_sdlc_routes
required_sdlc_artifact
selected_route_reason
```

These represent different semantics:

- `permitted_sdlc_routes` — what governance allows;
- `required_sdlc_artifact` — what artifact/process obligation follows;
- `selected_route_reason` — why a route was selected at the judgment tier.

Lane 1 SHALL preserve this distinction unless the PRD demonstrates an equivalent or stronger typed representation.

A `next_capability` field may exist as an advisory projection for future coordination consumers, but it must not collapse or replace the underlying governance state.

---

## 5. Existing Implementation Takes Precedence Over Illustrative FIB Shapes

The serialized structures shown in the authoritative FIB are illustrative.

Where implementation discovery proves that an existing tested structure:

- expresses a stronger semantic distinction;
- preserves more provenance;
- separates authority from judgment more rigorously; or
- already satisfies the intended machine-readable obligation,

the existing structure SHALL be retained or adapted rather than replaced merely for schema uniformity.

The final SGSL contract must therefore be derived from both:

1. semantic obligations frozen by the authoritative FIB; and
2. actual proven contracts identified by the implementation baseline.

---

## 6. Corrected Lane 1 Implementation Posture

### 6.1 EXTRACT

Expose already-proven mechanical/governance capabilities through a documented semantic module boundary.

Do not rewrite working graph/query/ruling machinery merely to create a new `sgsl` implementation identity.

### 6.2 NORMALIZE

Harden existing machine contracts where evidence demonstrates a gap, including where applicable:

- consistent per-finding subject/source binding;
- governed uncertainty representation;
- evidence/result normalization;
- derivation provenance;
- stable typed public contracts.

Normalization must preserve existing semantic distinctions.

### 6.3 INDEX / EXPOSE

Provide independently addressable evidence access where required by `get_evidence(...)`.

This is an access-layer addition over evidence already produced by the system, not authorization to construct a second evidence model.

### 6.4 PRESERVE THE JUDGMENT BOUNDARY

Keep selection among governance-permitted alternatives outside deterministic SGSL evaluation unless a later human-ratified decision explicitly changes that invariant.

No implementation work may infer that the existence of `evaluate_seam` authorizes deterministic route selection.

---

## 7. Corrected Public-Surface Interpretation

The proposed operation families remain useful semantic names:

```python
query_governance(...)
evaluate_seam(...)
get_evidence(...)
```

However, they are **contract-level capabilities**, not mandates to create three new engines or duplicate existing callables.

For each operation, the PRD/EXEC must classify implementation as:

```text
RETAIN
ADAPT
EXTRACT
COMPOSE
NEW
DEFER
```

The implementation should prefer the smallest justified delta.

The existence of a new public semantic name does not imply a new internal implementation.

---

## 8. Internal Anti-Reinvention Gate

The anti-reinvention rule is extended from external architecture to the repository itself.

Before introducing any new SGSL component, implementation must answer:

1. Does this capability already exist in the Org Graph API?
2. Does it already exist in the Steward's deterministic backend?
3. Can it be safely composed from existing tested primitives?
4. Is it trapped only behind CLI/report presentation?
5. Is the proposed work semantic hardening, or actual new semantics?

A new implementation is justified only after those questions are answered.

> **Do not reinvent our own architecture because its existing programmatic surface was undocumented.**

---

## 9. Transport and Packaging Remain Secondary

The implementation-reality investigation reinforces transport neutrality.

The current Python machinery already demonstrates programmatic reachability. Lane 1 v0 therefore does not require MCP, HTTP, RPC, or another transport to prove SGSL.

Required sequence:

```text
existing Python capability
        ↓
documented / hardened SGSL contract
        ↓
e3 semantic parity
        ↓
optional agent-facing adapter
        ↓
MCP remains preferred candidate
```

Any later MCP adapter SHALL expose curated SGSL capabilities and SHALL contain no independent governance semantics.

Raw graph or raw query-language exposure remains forbidden.

---

## 10. Revised Proof Obligation

The central Lane 1 proof is no longer:

> Can a new semantic layer be built over the Org Graph?

It is:

> **Can the already-proven Org Graph / Steward mechanical capability be exposed as a stable, bounded, machine-readable software-governance semantic contract without duplicating existing machinery, weakening the Authority Firewall, or crossing the existing judgment boundary?**

The Loyalty `e3` exemplar remains the acceptance target.

Semantic parity must be demonstrated against existing deterministic behavior before improvement or generalization.

---

## 11. PRD Decision Required — Judgment Selection

One issue remains deliberately unresolved and must be surfaced explicitly during PRD adjudication:

> **Should SGSL ever select one answer from a set of governance-permitted alternatives, or must it permanently stop at deterministic constraint/evidence evaluation and escalate selection to a reasoning/human tier?**

For v0, this correction establishes the conservative answer:

> **SGSL stops at deterministic evaluation.**

Any expansion beyond that boundary requires explicit human ratification because it would alter an invariant already encoded in the existing architecture.

The feature pipeline must not resolve this question implicitly through implementation convenience.

---

## 12. Effect on the Authoritative FIB

This correction does **not** invalidate:

- the SGSL identity;
- the ontology-based semantic-layer direction;
- the Authority Firewall;
- Query / Evaluate / Evidence as semantic capability families;
- curated capability exposure;
- per-finding subject binding;
- evidence/provenance discipline;
- governed uncertainty;
- transport neutrality;
- the Lane 1 / Lane 2 separation;
- the Palantir / Neo4j / W3C anti-reinvention posture;
- the Loyalty `e3` exemplar boundary.

It **does** supersede any reading of the FIB that implies:

- SGSL requires a new semantic engine;
- the existing Org Graph API is merely raw graph plumbing;
- `evaluate_seam` deterministically chooses a preferred lawful route;
- `next_capability` should replace the richer existing route-state model;
- new SGSL-named functions must duplicate existing proven callables;
- programmatic reachability itself is still absent.

---

## 13. Feature-Pipeline Entry Condition

Lane 1 may enter the feature pipeline once this correction is accepted as companion authority to the SGSL FIB.

The pipeline should begin from implementation reality:

```text
CURRENT PROVEN MACHINERY
        ↓
RETAIN / ADAPT / EXTRACT / COMPOSE
        ↓
NEW only where proven necessary
        ↓
SGSL CONTRACT HARDENING
        ↓
LOYALTY e3 PARITY
```

The pipeline is expected to discover implementation details.

It is not authorized to rediscover or replace the existing architecture without evidence.

---

## Governing Maxim

> **Expose and harden what already works before building what appears to be missing.**

And, specifically for the semantic boundary:

> **SGSL determines what follows under governed rules; judgment chooses among what remains lawfully possible.**
