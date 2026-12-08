---
artifact: conceptual contract (pre-FIB). Defines a relationship; authorizes no build, admits no dependency,
          ratifies no ruling. Every C-R below is PROPOSED and needs a human gate.
follows: ARCH-RESEARCH-FINDINGS-SEMANTIC-SUBSTRATE-HARNESS-AUGMENTATION.md
precedes: the FIB (not drafted here)
date: 2026-09-28
status: PROVISIONAL / FOR REVIEW
verified_against: SEMANTIC_RESPONSIBILITY_LAYER.md §6/§10/§11 · SRL-TIA-001 (read in full) ·
                  organism.schema.json $defs · sgsl/contract.py SemanticMediationResult ·
                  sgsl/assembler.py semantic_mediation · scripts/semantic/srl_intake_lint.py ·
                  AM-01 §2 (AM-1…AM-10) — all read 2026-09-28
---

# The Four-Part Contract — declaration · observed fact · binding edge · mediation

## 0. What this pins, and why it is worth one pass

The research findings narrow the move to: *read the ratified canon, extract the implementation facts, join
them with a human-promoted edge, bind one gate.* That sentence contains four nouns and one verb — and the
verb (**join**) is the only genuinely new thing the programme builds. Everything else already exists in some
form.

A join is defined by its **type discipline**, not by its storage. This document fixes the types. It is short
by design: if the four parts are typed correctly, the FIB gets to be a workstream list rather than an
architecture.

> **The one-sentence contract.**
> The declaration plane is the only source of *meaning*; the observed plane is the only source of
> *mechanism*; the binding edge is the only place the two are allowed to touch, and only a human puts one
> there; mediation may **report** the join and may never **complete** it.

---

## 1. The four parts, typed

| | **1 · SRL declaration** | **2 · Observed fact** | **3 · Binding edge** | **4 · Mediation** |
|---|---|---|---|---|
| **Artifact** | SRL §10 record (+ ratified ADR decision clauses) | `observed/.snapshots/OBSERVED-<sha>.json` | `bindings/*.yaml` in the new package | `SemanticMediationResult`-shaped briefing |
| **Authority** | **Authoritative.** Admitted via SRL §9 human paths | **Never authoritative.** A cache of the code (AM-1) | **Authoritative only after human promotion** | **None.** Composes; decides nothing |
| **Speaks** | semantic predicates | physical predicates | one typed pair | both, plus the seam state |
| **Answers** | *what does this term mean, and who may author it* | *what does the code do* | *which mechanism realizes this meaning* | *what is governed, what is observed, what is unbound* |
| **Grain** | term | symbol / relation / column / value-predicate / policy | (term, symbol) pair | subject (term or seam) |
| **Mutation** | human ADR-backed admission | regenerate per revision; never hand-edited | human promotion; supersession, never deletion | read-only by construction |
| **Provenance** | `adr_basis[]`, ratification date | repo SHA + catalog head + extractor id/version + `evidence_class` | promoter, date, basis, both sides' addresses | `derivation_record` (already exists) |
| **Clock** | ratification time | observation time | promotion time (must cite both) | read time |
| **Today** | format ratified, 1 record, 6 terms, **0 parsers** | **not built** | **does not exist** | built, ratified, cardinality-1 |

### 1.1 The vocabularies are closed, and disjoint

This is the load-bearing rule; everything else is bookkeeping.

```text
SEMANTIC predicates   means · owns · authors · may_derive · may_render · must_not_rederive · reserves
  source: declaration plane ONLY. An extractor may never emit one. Not even as a candidate.

PHYSICAL predicates   writes · reads · calls · invokes_rpc · emits · consumes · defines · tested_by
                      · policy_admits · grants · security_mode
  source: observed plane ONLY. A declaration may never assert one as fact (it may *require* one —
  that requirement is what a binding is later tested against).

RELATIONAL predicate  realized_by
  the ONLY predicate whose two ends live in different planes. Human-promoted. Exactly one per (term, role).
```

**C-R1 (proposed).** The predicate firewall is a *type* rule, not a convention: no observed-plane emitter
has a code path capable of producing a semantic predicate, and this is asserted structurally
(`assert not hasattr(plane, "authors")`), not reviewed. This is directive Q24's answer and P0-1's minimal
fix made mechanical: an observed plane that counts six ledger inserters can only say
`writes(loyalty_ledger) × 6`. It has no vocabulary in which to say "six authors" — which is the exact error
(E-1) the arc exists to stop repeating.

---

## 2. Arrow 1 — declaration → observed: **the addressability problem**

Measured on the one populated record (SRL-TIA-001, read in full): **no field in an SRL record is a
machine-resolvable address.**

| SRL §10 field | Value in the real record | Resolvable? |
|---|---|---|
| `source_inputs` | `opening_inventory_cents`, `fills_cents` … | column-*ish* names, **unqualified by table** |
| `may_be_derived_by` | `TableContextService.TableInventoryAccounting` | a service name, not a module |
| `boundary_contract.dto` | `TableInventoryAccountingProjection` | a type name, not a path |
| `enforcement` | `"DTO contract test"`, `"formula test (5-operand)"` | prose, not test ids |
| `may_be_authored_by` | `none` / `- none` | a sentinel, not an address |

So the declaration plane is **joinable in principle and unjoinable in practice**. There are two ways out,
and the choice materially changes the size of the FIB:

- **(a) Amend SRL §10** to carry resolvable targets. Cost: amending a canonical doc (SRL §9 admission,
  re-ratification, every future record heavier), to make the *authoritative* artifact carry
  *implementation-shaped* fields — which quietly couples meaning to mechanism, the coupling the firewall exists
  to prevent.
- **(b) Put both addresses on the binding edge.** The declaration stays exactly as ratified. The burden of
  resolution moves onto the new, non-authoritative, human-promoted artifact.

**C-R2 (proposed) — the binding edge is self-addressing; SRL §10 is not amended.**

```yaml
binding:
  id: bind-0001
  declaration_ref:                        # address INTO the declaration plane
    record: SRL-TIA-001
    term: projected_table_win_loss_cents
    role: may_be_derived_by               # which semantic predicate this binding realizes
  observed_ref:                           # address INTO the observed snapshot
    kind: sql_function
    id: public.fn_table_result(uuid)
    anchor: supabase/migrations/2026…sql:L812-L860
  evidence_class: statically_inferred     # what the extractor could actually see
  promotion:
    status: candidate | ratified | superseded
    promoted_by: <human>                  # absent while candidate
    basis: [ADR-0NN-D2]
    promoted_at: <date>
  observed_at: { repo_sha: …, catalog_head: … }   # the clock at promotion time
```

Consequences worth naming, because each one removes work from the FIB:

1. SRL §9/§10/§11 need **no amendment** — no re-ratification path, no canonical-doc edit in scope.
2. An unbound term is not a defect in the record. It is a **state of the join** (§5), reportable.
3. `role` makes the edge cardinality honest: a term may be *derived by* one site and *rendered by* five;
   these are different bindings, not one fuzzy "implements".

**Well-formedness (Arrow 1).** A term is *bindable* only if it passes SRL §11 checks 1 and 2 — owner
binding and record completeness. Both are **specified and unimplemented** today (finding C-6); only check 3
(ambiguity) exists in code. Implementing 1 and 2 is therefore a prerequisite of binding, not a nicety, and
is the smallest honest extension of `srl_intake_lint.py` beyond its hardcoded phrase table.

---

## 3. Arrow 2 — observed → binding: **candidacy, not inference**

**C-R3 (proposed) — the binding target grain must include a value predicate.**

P0-1 is not an edge case; it is the shape of the hardest real finding. Authorship of a `loyalty_ledger` row
is discriminated by a **column value** — `p_reason = 'base_accrual'` — not by a function, table or column.
An observed ontology whose finest grain is `column` cannot express the target of that binding at all, and
C-2 stays permanently unreachable no matter how good the extractor is.

```text
observed node kinds (binding-target lattice, coarse → fine)

  relation ─┬─ column ──── column_value_predicate     ← C-R3: the grain P0-1 requires
            │                 e.g. loyalty_ledger.reason = 'base_accrual'
  sql_function ── rpc_callsite
  ts_symbol
  event_type
  policy · grant · security_mode                      ← N-1; plpgsql_check is blind to all three
  unresolved_call                                     ← never a guessed edge (AM-5)
```

**C-R4 (proposed) — promotion is one-way, human, and never destructive.**
An extractor emits `status: candidate` and nothing else; there is no automatic promotion path and no
confidence threshold that stands in for a human. A binding that stops holding is **superseded**
(`valid_to` + `superseded_by`, the `provenance` `$def` the organism schema already defines) — never deleted,
never auto-invalidated. This is where Graphiti's borrowed bi-temporal pattern stops: its
`resolve_edge_contradictions` auto-invalidates, which would silently collapse exactly the contested truth
this arc exists to preserve.

**Well-formedness (Arrow 2).** A candidate binding is admissible only if: its `observed_ref` resolves in the
cited snapshot; its `evidence_class` is not stronger than the method that produced it (regex ⇒
`statically_inferred`, never `directly_observed`); and the surface it came from is named in the coverage
manifest. A binding whose observed side is unreachable is not filtered out — it is reported as a coverage
gap, because a silent miss is the failure mode AM-5 was written against.

---

## 4. Arrow 3 — binding → mediation: **report the join, never complete it**

**C-R5 (proposed) — unknown is a first-class return value.**
Mediation may say, for a subject: here is the declaration; here are the observed facts; here are the
promoted bindings; here is what is **unbound**. It may never close a gap by inference. Concretely, for the
loyalty case the only honest output is:

```text
writes(loyalty_ledger)            → 6 sites, with anchors            [observed]
authors(loyalty_ledger.points)    → unknown — requires semantic declaration   [declaration absent]
```

That second line is a **pass**, not a miss (research R-2). A harness that returns "6 authors" has reproduced
E-1 with better tooling.

**C-R6 (proposed) — two clocks, staleness computed at read.**
The declaration clock is ratification date; the observed clock is repo SHA + catalog head. A binding is
`stale` when either side has moved since `promoted_at`. Computed per query, never stored (AM-2). Mediation
reports staleness beside the fact, so a fresh-looking answer built on a stale binding is not possible.

**C-R8 (proposed) — the consumer boundary does not move at v0.**
`semantic_mediation`'s envelope is ratified (ADR-066/067, Gate H9) and AM-10 holds `sgsl/` and `lane2/` to
**zero edits**, proven by content hash. So: the join is assembled by a **sibling** briefing function in the
new package, shaped like `SemanticMediationResult` and reusing its field discipline (status vocabulary,
`derivation_record`, `coverage`). Adopting implementation facts *into* the ratified envelope is a separate
ratification — a later gate, named now so it is not smuggled in as an implementation detail.

Note what this preserves: mediation's existing character — *it briefs, it never decides* — is exactly the
character the join needs. The fourth part of this contract required no redesign. That is the strongest
evidence the first three are typed correctly.

---

## 5. The state of a term — computed, never stored

The join has exactly five states, and the whole programme is the ability to tell them apart:

```text
                     no SRL record          → UNDECLARED        (SA-1 lives here)
SRL record exists ─┬─ no binding            → DECLARED_UNBOUND  (the honest C-2 answer)
                   ├─ candidate binding     → PROPOSED          (extractor output; not evidence of meaning)
                   ├─ ratified binding      → BOUND
                   └─ ≥2 ratified bindings on the same (term, role)
                                            → CONTESTED         (preserved, never auto-resolved)

orthogonal:          either side moved since promotion → STALE
```

`CONTESTED` is the split-brain detector: two ratified authors for one meaning in one authority scope is the
disease, stated as a graph predicate rather than as an investigation.

---

## 6. Where the reserved-term index sits (it is not a fifth part)

**C-R7 (proposed).** The reserved-term index is a **projection of the declaration plane** — never a source,
never citable on its own. It has two populations with different standing:

| Population | Source | Standing |
|---|---|---|
| structured | SRL §10 records | a declaration; citable |
| `harvested_from_prose` | ADR decision clauses (`# 2. Decision`, `## Decision`, …) | a **pointer** to a clause; the clause is cited, never the index row |

Two mechanical consequences: heading extraction needs a tolerant parser plus a coverage manifest naming
every ADR it could not parse (P2-1), and the **7 duplicate ADR ids** (P1-3) must be resolved first — an index
keyed on ADR id is ambiguous today, which also makes `adr_basis: [ADR-064]` ambiguous in any SRL record.
Registry integrity (one id, one file) is the cheapest candidate for the one bound control (R-3).

---

## 7. The four errors this contract makes structurally impossible

Each with the test that proves it, since a contract that cannot fail is decoration.

| Error | Contract mechanism | Falsifying test |
|---|---|---|
| Counting writers and calling them authors (E-1) | C-R1 predicate firewall | observed plane exposes **no** `authors()` symbol at all |
| Term reserved elsewhere in canon, never looked up (SA-1) | C-R7 index over decision clauses | index surfaces `settled` → ADR-053/054 on the F0 tree; does **not** fire NC-3 |
| Label points at a differently-named symbol (AM-9 / HF-001) | C-R2 both addresses on the edge | `find_unresolvable_labels()` returns the known drift pair |
| A fresh answer built on a moved fact | C-R6 two clocks | mutate one side; the same query returns `stale` without a rebuild |

---

## 8. What this contract does **not** settle

Named so the FIB does not inherit them silently. These are human decisions; none is resolvable by analysis.

1. **Ratify AM-1** — the observed plane is never authoritative; bindings are human-promoted. *(Invariant-level.)*
2. **Who promotes a binding**, and whether promotion requires an ADR or a lighter record. §5's `CONTESTED`
   state is only meaningful if promotion has a named gatekeeper.
3. **Local catalog as an admissible evidence source** (one developer's stack, stated migration head — P1-2).
4. **Dependency delta** — `pglast` and a driver, or shell to `psql`. Decided after probes, not before.
5. **Blind-validation domain** (AM-8) — accept financial outbox / TIA fill-credit, or replace it. Must be
   named *before* the ontology is shaped, not after.
6. **Whether C-R3's `column_value_predicate` grain is in v0** — it is what makes C-2 reachable, and it is
   also the single largest extractor cost in the plan.

---

## 9. Non-goals preserved

Authorizes nothing. No database, no RDF/SHACL/OWL plane, no GraphRAG, no second code indexer, no new
runtime dependency, no LinkML (§16-gated), no edit to `sgsl/` or `lane2/`, no edit to SRL, no constitution
mutation, no domain induction. Phase 6 remains on **INTEGRITY HOLD**; `e3` remains **FAIL-CLOSED**; ADR-068
remains a human's decision. The next artifact is the FIB, and drafting it is a separate act.
