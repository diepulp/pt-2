---
artifact: decision brief for D-11. Prepares a human ruling; does not make one.
question: Is the realization binding an extension of ratified `authority_site_facts`, or a separate artifact?
raised_by: PRE-FIB-SEMANTIC-INTEGRITY-REVIEW.md F-1
date: 2026-09-28
status: AWAITING HUMAN RULING
---

# D-11 — Realization binding: extension or separate artifact?

## 0. The question has changed shape

The review filed D-11 as *"both are coherent; it is a re-ratification-exposure trade."* Reading the schema
as a schema shows that is **not the case**. Extension is blocked four ways, structurally. What remains is a
narrower choice plus one scope ruling the evidence surfaces.

---

## 1. Why extension is blocked (four independent reasons)

| # | Constraint | Locator | Consequence |
|---|---|---|---|
| **E-1** | `governance_binding` attaches to **edges only**; `node` carries no such property | `organism.schema.json` `$defs.node` / `$defs.edge` | A realization binding's subject is an **SRL term**. Terms are not graph edges. There is nothing to hang it on |
| **E-2** | `governance_binding.meaning` must be *"stable id of the authored meaning (e.g. `meaning-accrual-basis`)"* — a **graph node id** | `$defs.governance_binding.properties.meaning` | Using it requires promoting every SRL term to an `authored_meaning` node in the constitution — **that is Alternative A**, already rejected (breaks invariant line 1) |
| **E-3** | `additionalProperties: false` on both `governance_binding` and `authority_site_facts`; `governance_binding.required` = `[meaning, governed_by, decision_binding, control_coverage, authority_site]` | same | Recording a realization would require supplying a decision lifecycle and control coverage — fields unrelated to meaning→mechanism. The container demands tribute it has no reason to want |
| **E-4** | *"Sites enter ONLY from a human-ratified investigation or accepted review; **never code-discovered** (FIB §5.3, PATCH-2)."* And `provenance.ratification_record` is **required** | `$defs.authority_site_facts.observed_competing_sites` | The structure **forbids extractor output by ratified patch**. Candidacy — the realization binding's entire first half — cannot exist inside it |

E-4 is decisive on its own. `authority_site_facts` was patched specifically to keep machine-discovered
material out of the authority record. A realization binding whose extractors emit `candidate` entries is the
exact input that patch exists to exclude.

## 2. What F-1 still gets right

The finding stands on its second leg: the **vocabulary and axioms** are ratified and must not be re-minted.

```text
observation_status ∈ {ratified, unratified}      — is the OBSERVATION ratified
authority_status   ∈ {ratified, contested, provisional}  — is AUTHORITY settled
"a ratified observation of a contested authority is the normal state, not a contradiction"  (AC-11)
authoritative_site MUST be null while contested; non-null requires a resolvable ratified_by  (DEC-094-6)
code_evidence = {path, anchor, claim, cited_by}
AC-11: at most one active ratified authoritative_site per (meaning, authority_scope)
```

Every one of these is something the contract's C-R2/C-R4/C-R5 re-invented under new names.

## 3. The three options, after evidence

### Option A — Amend `organism.schema.json` to host realization bindings
Requires: lifting `additionalProperties: false`, reversing PATCH-2's never-code-discovered rule, and
promoting SRL terms to constitutional nodes (Alternative A). Mutates the constitutional plane, which AM-1
reserves to a governed mutation path that is **unbuilt**. **Assessed: blocked, not merely costly.**

### Option B — Separate artifact with its own vocabulary
What the contract currently describes. Cheap, unblocked — and leaves F-1 standing: a second ratified-looking
authority vocabulary for the same relation. **Assessed: available, but reproduces the arc's defining failure.**

### Option C — Separate artifact, ratified vocabulary adopted **by citation**, terminal handoff *(recommended)*

The realization binding lives in the new package and holds only the **pre-ratification** states. It:

- **reuses by citation**, never redefinition: `authority_status` / `observation_status` values and their
  independence axiom; `code_evidence`'s `{path, anchor, claim}`; AC-11's `(meaning, scope)` cardinality rule;
  `authoritative_site`-null-while-contested;
- **holds `candidate` and `proposed` only.** It has no field capable of expressing a ratified authority;
- **terminates by handoff:** promotion to ratified means a human writes an `authority_site_facts` block in
  the constitution. The harness never performs it.

This is the move the arc already made three times — borrow the pattern, reject the runtime (Graphiti's
bi-temporal axes, SHACL's report vocabulary, Palantir's Object Sets). Same discipline, applied inward.

**Why it is structurally better than B, not just tidier:** under C the non-authoritative artifact is
*incapable* of representing ratified authority, because ratified authority exists only in the constitutional
schema. That is C-R1's firewall extended to the authority axis — structural impossibility over convention,
which is the rule the contract already adopted for the predicate firewall.

---

## 4. The scope ruling this surfaces

Under Option C, **promotion is an act of constitutional ratification, not a harness operation.** AM-1
reserves constitutional mutation to a governed mutation path that does not exist. Therefore:

> At v0 the harness's terminal state is **`PROPOSED`**. **`BOUND` is reachable only by a human hand-ratifying
> a constitutional `authority_site_facts` block** — the same process that maintains the graph today.

Consequences, stated so they are chosen rather than discovered:

- The FIB contains **no promotion tooling workstream**. One workstream removed.
- The term-state lattice has a state (`BOUND`) that no harness operation can enter. This must be documented,
  or a future reader will file it as a defect.
- Nothing in the resume criteria requires promotion: R-2's honest answer is `writes()` plus
  *unknown — requires semantic declaration*; R-3's bound control is a registry check. **Both pass with zero
  promotions.**
- This is the *"semantic non-closure is an expected system state"* premise arriving as a concrete
  consequence rather than as a slogan.

---

## 5. Bonus — AC-11 resolves F-4 without inventing a cardinality

D-10 asked whether `may_be_derived_by` is exclusive, and F-4 needed a rule making `CONTESTED` unambiguous.
AC-11 supplies the ratified form:

> *at most one active ratified `authoritative_site` per (`meaning`, `authority_scope`)*

`authority_scope` is the ratified analogue of the contract's `role`. So:

| SRL role | Is it an authority claim over the meaning? | AC-11 applies? |
|---|---|---|
| `may_be_authored_by` | yes | yes → ≥2 ratified = `contested` |
| `may_be_derived_by` | **open — this is exactly D-10** | undetermined |
| `may_be_rendered_by` | **no** — rendering claims no authority | **out of AC-11's domain; cannot be contested** |
| `must_not_be_rederived_by` | prohibition, not a claim | out of domain → `VIOLATION` (F-6) |

F-4 is therefore closed by ratified text rather than by invention: **rendering is not an authority claim, so
plural renderers can never be `CONTESTED`.** D-10 narrows to one question — *is derivation an authority over
the meaning?* — which is genuinely a human call and stays open.

---

## 6. What the ruling unblocks

| Ruling | Then |
|---|---|
| **C** (recommended) | Contract patch: rename to `realization_binding`, adopt the cited vocabulary, drop the `ratified` promotion state, document `BOUND` as constitution-only. F-4, F-5, F-7 close mechanically. D-12 proceeds |
| **B** | Same patch minus the citations; F-1 remains open as a standing duplication finding and should be recorded as accepted risk |
| **A** | Blocked — requires the unbuilt governed mutation path plus reversal of PATCH-2. Would need its own FIB |
