# DIRECTION ALIGNMENT — Conventional SDLC Lessons for Semantic-Integrity Harness Development

**Status:** PROVISIONAL DIRECTION ALIGNMENT  
**Date:** 2026-09-28  
**Scope:** Semantic-integrity harness development arc  
**Application under governance:** d3lt  
**Purpose:** Preserve the lesson learned through the Phase-6 regression arc and constrain further harness development against recursive semantic/governance expansion.

---

## 0. Why this note exists

The Phase-6 hold began with concrete Loyalty/e3 failures. Investigation correctly exposed semantic ambiguity, insufficient cross-context visibility, and controls that were articulated but not operationally bound.

The response then expanded:

`Loyalty stabilization → Phase 6 → e3 forensics → semantic substrate → GraphRAG/ontology research → four-part contract → semantic-integrity review → D-11/D-12`

This expansion produced useful discoveries, but it also reproduced the failure class under investigation. Terms such as `projection`, `ontology`, `program`, `binding`, and `contested` accumulated unstable or competing meanings inside the governance machinery itself. Each attempt to eliminate ambiguity exposed another semantic distinction and threatened another review cycle.

The conventional SDLC comparison supplies the corrective principle:

> **Mature software development does not eliminate semantic ambiguity globally. It makes partial knowledge safe through bounded contexts, explicit ownership, interfaces, executable checks, review, escalation, and incremental change.**

The semantic-integrity harness should extend those proven mechanisms for agentic development, not replace them with an attempt at universal semantic closure.

---

## 1. Core lesson

The harness is **not** a machine for achieving perfect semantic coherence.

It is a machine for preventing unresolved, contradictory, or context-dependent semantics from silently acquiring authority and propagating downstream.

Therefore:

> **Semantic non-closure is an expected system state. It must be representable, attributable, and capable of stopping unsafe progression where required.**

An ambiguity discovered by the harness is not automatically a defect in the harness. If the machinery can name the condition honestly — for example `UNDECLARED`, `DECLARED_UNBOUND`, `PROPOSED`, `CONTESTED`, `STALE`, `VIOLATION`, `UNKNOWN`, or a coverage gap — then the ambiguity is contained rather than silently converted into truth.

Only ambiguity that prevents the harness from representing the state, identifying the responsible authority, or determining the next bounded work should reopen architecture.

---

## 2. Conventional SDLC compass

Large engineering organizations do not depend on every developer possessing one globally synchronized semantic model.

They make partial knowledge safe through a distributed error-correction system:

| Conventional mechanism | Function | Agentic/harness analogue |
|---|---|---|
| Bounded context | Meaning is stable locally; global uniformity is unnecessary | Context-qualified semantic declaration |
| Code/domain ownership | Identifies who may decide when meaning is unclear | Declared semantic authority / human decision boundary |
| API/interface/schema | Limits what neighboring contexts must know | Boundary contract / role-scoped semantic use |
| Static analysis | Reports what code physically does | Observed mechanism graph |
| Type system | Makes invalid states or operations unrepresentable | Predicate firewall / typed integrity rules |
| Code review | Tests a change against context another engineer carries | Human promotion / semantic review where judgment is required |
| Tests | Preserve executable invariants | Deterministic integrity predicates |
| CI / protected branch | Makes selected controls unavoidable | Bound, non-bypassable control |
| Escalation | Stops local disagreement from becoming accidental architecture | `human_decision_required` |
| ADR/history | Preserves why a decision exists | Ratified semantic/governance evidence |
| Small change sets | Bound reasoning and blast radius | Failure-driven incremental harness work |

The lesson is not to imitate these mechanisms cosmetically. It is to preserve their governing property:

> **Require only enough shared semantic precision to make the current boundary and change safe.**

---

## 3. Boundary crossing, not polysemy, is the primary hazard

The same word may legitimately mean different things in different bounded contexts.

The semantic crack occurs when a meaning crosses a boundary **without the crossing being explicit**, or when one context silently acquires authority over another context's meaning.

Therefore the harness should not attempt to enforce one universal d3lt dictionary.

Its stronger target is:

1. identify the context in which a meaning is authoritative;
2. identify the authority responsible for that meaning;
3. make cross-context consumption or translation explicit where it matters;
4. observe the physical implementation crossing independently;
5. expose undeclared, contradictory, or unauthorized crossings;
6. stop progression only where the resulting uncertainty makes the current change unsafe.

This reframes semantic integrity from **global vocabulary normalization** to **boundary integrity**.

---

## 4. Consequence for the emerging harness

The narrowed model is:

### Canon says what d3lt means

Ratified semantic declarations and existing constitutional authority remain the source of semantic authority.

The harness authors no new meaning.

### Observation says what d3lt implementation does

The observed mechanism graph reports physical facts such as calls, reads, writes, RPC invocation, events, schema objects, tests, policies, and provenance.

Its vocabulary is structurally incapable of asserting semantic authority such as `authors`, `owns`, `means`, or `governs`.

### The harness may propose correspondence

Where implementation evidence appears to realize a declared semantic role, the harness may produce a structured, non-authoritative proposal.

It does not ratify that proposal.

### Existing governance decides authority

Human ratification remains outside the harness where existing constitutional machinery already owns that function.

D-11 materially sharpens this boundary: v0 need not build constitutional mutation or promotion tooling. The harness can terminate at `PROPOSED`; ratified authority remains a human governance act.

### Mediation reports both matches and gaps

A useful result is not merely:

`semantic declaration ↔ implementation realization`

It may instead be:

`writes(loyalty_ledger) → six observed sites`

`authors(loyalty_ledger.points) → unknown — requires semantic declaration`

The second line is an integrity-preserving success.

### Bound controls make selected findings unavoidable

Representation alone is insufficient. At least one control must move from articulated to bound so that the development path cannot silently route around a known integrity condition.

---

## 5. Regression prevention rule

The regression arc exposed a dangerous pattern:

`ambiguity → more architecture → more vocabulary → more ambiguity → another review`

Further development must therefore use a concrete critical-path test.

For every new semantic question, architecture proposal, node kind, edge kind, workstream, or human decision ask:

> **Is this required to make a known Phase-6 failure mechanically visible, preserve an honest unknown, or make a required integrity control non-bypassable?**

If **yes**:

- resolve only the minimum semantics necessary;
- build the smallest representation required;
- prove it against the known failure;
- bind the control where required.

If **no**:

- record the question if useful;
- defer it;
- do not expand the current FIB or hold Loyalty stabilization hostage to it.

This is the principal regression-prevention mechanism.

---

## 6. Failure-driven growth rule

Harness capability should grow from concrete failures rather than ontology ambition.

Use this sequence:

```text
known failure
    ↓
smallest representation capable of naming it
    ↓
smallest deterministic predicate capable of detecting it
    ↓
explicit unknown/human boundary where determinism ends
    ↓
bound control where progression must stop
    ↓
blind proof against the failure corpus
    ↓
return to product work
```

Do not use:

```text
model the whole application
    ↓
complete the semantic substrate
    ↓
resolve every ambiguity
    ↓
eventually return to Phase 6
```

The latter has no natural termination condition.

---

## 7. Architecture-reopening threshold

Finding another ambiguity does **not** automatically authorize another architectural review.

Reopen architecture only if at least one of the following is true:

1. **Unrepresentable state** — the current model cannot name a failure required by the Phase-6 oracle.
2. **Authority ambiguity blocks action** — the system cannot determine which existing human/governance authority must decide.
3. **Unsafe false inference is unavoidable** — the current types force observation to masquerade as semantic authority.
4. **Required control cannot be bound** — a resume criterion cannot be made operational under the current model.
5. **The next bounded work cannot be specified without inventing meaning.**

Otherwise, preserve the ambiguity as a named state and continue.

This is the termination rule for meta-analysis.

---

## 8. D-11 disposition under this compass

D-11 is retained because it reduced scope rather than expanding it.

Repository evidence showed that extending existing `authority_site_facts` is structurally blocked, while inventing an independent ratified authority vocabulary would reproduce the duplication failure being remediated.

The useful outcome is the terminal handoff:

- the harness may hold non-authoritative candidate/proposed realization evidence;
- it reuses existing authority vocabulary by citation rather than redefinition;
- it has no capability to express ratified authority;
- v0 terminates at `PROPOSED`;
- promotion is an existing human constitutional act;
- no promotion tooling or constitutional mutation workstream is required.

This is the conventional SDLC pattern: tooling supplies evidence; existing ownership/governance decides architectural authority.

D-11 therefore **narrows the FIB** and should close once the human ruling is recorded.

---

## 9. Test for D-12 and remaining decisions

D-12 and every remaining open decision must now pass the same test:

> **Is the ruling necessary to satisfy a concrete Phase-6 resume criterion or to prevent the harness from inventing semantic authority?**

If it is required, resolve it.

If it is merely desirable for a more complete semantic model, defer it.

No remaining decision should stay on the critical path merely because the architecture would be conceptually cleaner after resolving it.

---

## 10. FIB target after this correction

The FIB should no longer mean:

> Build the semantic substrate for d3lt.

Its bounded objective should be:

> **Build the minimum semantic-integrity harness required to independently rediscover the known Phase-6 failure class, preserve unresolved semantics honestly, and bind the minimum unavoidable controls necessary for safe progression.**

The FIB succeeds when the harness can demonstrate, against a blind failure corpus, that it:

1. retrieves the necessary existing semantic authority;
2. observes the necessary implementation mechanism;
3. does not infer semantic authority from implementation behavior;
4. exposes required correspondence and non-correspondence;
5. preserves unknowns instead of fabricating closure;
6. rediscovers the required known failures;
7. binds at least one required control so it cannot be silently bypassed.

It does **not** need to establish a complete d3lt ontology, populate every bounded context, implement GraphRAG, or build the final semantic infrastructure of the application.

---

## 11. Return path to the original objective

The harness exists to unblock safe development, not become the new product.

The intended path is:

```text
D-11 / only critical-path human rulings
        ↓
bounded FIB
        ↓
minimum harness implementation
        ↓
blind Phase-6 failure-corpus proof
        ↓
resume Phase 6
        ↓
Loyalty stabilization
```

Any proposed work that lengthens this path must identify the concrete Phase-6 failure or resume criterion that requires it.

Absent that evidence, defer it.

---

## 12. Governing principle

The conventional SDLC did not solve the Tower of Babel by giving every developer the same complete mental model.

It made disagreement and partial knowledge survivable through boundaries, ownership, contracts, executable invariants, review, escalation, and incremental integration.

The agentic harness should do the same.

> **Do not attempt to eliminate semantic ambiguity. Prevent unacknowledged ambiguity from becoming authoritative, crossing a boundary silently, or propagating through the development arc.**

And:

> **Do not require global semantic closure to resume bounded product work. Require only the semantic precision and executable controls necessary to make the current change safe.**

These principles are the compass for further semantic-integrity harness development and the guard against another recursive governance detour.
