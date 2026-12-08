---
artifact: review output (answers pre-fib-semantic-integrity-directive.md v1). Authorizes nothing.
date: 2026-09-28
status: PROVISIONAL / FOR HUMAN RULING
method: repo + machine-schema probes measured 2026-09-28; no agents spawned; every claim carries a locator
ruling: NOT READY  (see §D)
---

# Pre-FIB Semantic Integrity Review

## 0. Method and a declared conflict of interest

Executed sequentially against repository truth. Machine schemas were read as schemas (`json.load`,
`yaml.safe_load`), not as text — which is how the two new findings were reached, and is itself the method the
harness proposes for SRL.

**Declared conflict.** Three of the four items in the directive's frozen recall set (§12) were filed by the
same author now running the review. My surfacing them is therefore **not independent evidence** of the
review's reach. This is the P1-1 circularity pattern, one level up, and it is named rather than papered over.

The independent signal in this document is the material the recall set did **not** contain: **F-1, F-2, F-3,
F-5, F-11**. Two of those (F-1, F-2) changed the ruling. One (F-3) corrects a measurement in the research
findings that this reviewer wrote.

---

# A. Vocabulary Disposition

| Term | Meanings found | Fracture? | Final / qualified term | Evidence |
|---|---|---|---|---|
| `ontology` | (1) governed semantic model of d3lt; (2) its scope/completeness; (3) SIGP-style induction; (4) the observed plane's node/edge type schema | **YES — overload** | retire bare use → `semantic declaration set` · `observed mechanism schema` · `observed mechanism graph` · `semantic induction` | findings §0/§9 vs §6 vs Q6 vs AM-01 WS-A1/WS-E |
| `binding` | (1) meaning → **ratified decision** (`governance_binding`, **ratified**); (2) meaning → **mechanism** (four-part contract); (3) `bound_evidence` = a control's evidence pointer | **YES — collision with ratified vocabulary** | keep `governance_binding` untouched; rename contract's edge → **`realization_binding`** (predicate stays `realized_by`) | `organism.schema.json` `$defs.governance_binding`, `$defs.invariant_coverage.bound_evidence` |
| `gate` | (1) expansion/authorization boundary (FIB §16, retrofit §13); (2) human decision gate; (3) ratification proof (Gate H9); (4) executable check (husky/CI) | **YES — category conflation** (an authorization boundary is not an executable check) | qualify always: `authorization gate` · `decision gate` · `proof gate` · **`executable check`** | 104 / 55 / 28 / 14 measured uses across the arc |
| `lane` | (1) SGSL Lane 1/2/3 architecture layers (1,006); (2) `e3` Lane A/B swim lanes (74); (3) oracle capability tags `implementation_lane` / `adversarial_lane` (12) | **YES — overload, but contained** | SGSL and e3 canon **not renamed** (§13); new program uses `capability: implementation` / `capability: adversarial`, never bare `lane` | measured counts, arc-wide |
| `control` / `bound` | `control_coverage` states `articulated \| bound \| discharged`; `bound_evidence` (a pointer); "bound control" (AM-18, R-3) | **NO — compatible**, but `bound` must be pinned | `bound` := **executed and failing closed**, never *declared* | `invariant_coverage` description: *"binding-present != binding-correct… a populated required_controls list is a CLAIM, not a control"* |
| `projection` | constitutional projection; Projection DTO / `*ProjectionResponseDTO`; Projection Drift (SIGP type); "projected from §10" (generation) | **NO — negative control HELD** | all four reduce to *a derived view of an authoritative source*; "Projection Drift" is a fracture *about* projections, not a rival sense. Qualified forms suffice; **do not collapse** | 4 / 3 / 7 / 6 measured uses |
| `author` / `writer` / `owner` | SRL `may_be_authored_by` (service may write the fact); constitution `zachman.what.authored_meanings` (organ authors these meanings); C-R1's forbidden `authors()` predicate; SRM `owner` (table grain); oracle `second_author` | **NO overload — but see F-2**: senses 1 and 2 are the *same relation* in two ratified artifacts with no join | keep the writer/author split exactly as C-R1 states it; the defect is duplication, not ambiguity | `SRL §10`; `D3LT-ORGANISM-GRAPH-v0.yaml` `nodes[i].zachman.what.authored_meanings` |

**Tier 2 (confirm-only).** `graph`, `harness`, `substrate`, `semantic`, `declaration`, `observation`,
`mechanism`, `realization`/`realized_by`, `mediation`, `candidate`, `ratified`, `stale`, `plane`,
`evidence`/`evidence_class` — each carries one sense in the arc; no escalation warranted.
`program` — 17 uses, all denoting the development effort; clarity fix only, as the directive states.
`contested` — **escalated out of Tier 2, see F-1**: it is already a ratified enum value.

## A.1 Standing of the disposition (directive §10 — all four answered)

1. **Where it lives.** A standalone `ARC-GLOSSARY.md` in `docs/00-vision/agentic-loop/`, **not** a FIB
   section. It must outlive the FIB, and a FIB section would be consumed when the FIB is.
2. **What it binds.** The FIB and every artifact created after it. SRL §9 governs d3lt *domain* terms and
   does not reach architecture-description vocabulary, so this **creates a new admission path** —
   arc-vocabulary admission — and that is stated plainly rather than implied by analogy to SRL.
3. **Existing artifacts.** Ratified canon (SRL, `organism.schema.json`, SGSL/Lane-2 contracts, e3) is **not
   renamed**. Provisional documents receive an erratum note; **F-3 below is the first one**.
4. **How a violation is detected.** The glossary is a *candidate* for the bound control but **should not be
   the first one** — see §D-Task-D. Until it is bound, this disposition is **advisory**, and the ruling says
   so rather than implying force it does not have.

---

# B. Contract Integrity Findings

Ordered by consequence. `HD` = requires a human decision.

### F-1 — The binding edge, `CONTESTED`, and supersession are **already ratified** in `authority_site_facts` *(P0, HD)*

**Affected clause:** C-R2 (binding record), C-R4 (promotion), C-R5/C-R6 (states, clocks), §5 lattice.

**Evidence.** `organism.schema.json` `$defs.authority_site_facts`, ratified, under the ADR-065 firewall:

```text
observation_status      ∈ {ratified, unratified}
authority_status        ∈ {ratified, contested, provisional}
authoritative_site       — the promoted meaning→mechanism site
observed_competing_sites — the observed writers
ratified_by / effective_from / superseded_by
description: "observation_status and authority_status are INDEPENDENT dimensions: the graph may record
              a RATIFIED OBSERVATION that several sites exist while asserting NO ratified authoritative_site"
```

That is the four-part contract's binding + promotion + `CONTESTED` + supersession + observed/ratified
firewall, **already ratified**, at meaning grain, with the independence axiom C-R1 restates as new.

**Semantic failure class:** duplicated authority / second author — *the contract claims to eliminate the
dual-authority failure mode "by construction" while introducing a second authority for the same relation.*

**Consequence if unresolved.** The FIB writer cannot tell whether a binding is a **new artifact** or an
**extension of `authority_site_facts`**. The two produce different workstream lists, different schemas, and
different re-ratification exposure — and choosing wrong reproduces the arc's defining failure inside the
arc's own remedy.

**Proposed correction.** Define the realization binding as an **extension of `authority_site_facts`** —
reusing `authority_status`, `authoritative_site`, `observed_competing_sites`, `superseded_by` — or state
explicitly why meaning→mechanism cannot reuse a structure built for meaning→authority-site. Do not author a
parallel vocabulary silently. **→ D-11.**

### F-2 — The declaration plane omits 50 ratified authored meanings *(P0, HD)*

**Affected clause:** §1 of the contract — *"declaration plane = SRL §10 record (+ ratified ADR decision clauses)"*.

**Evidence.** `D3LT-ORGANISM-GRAPH-v0.yaml`, measured by parsing:

```text
nodes[i].zachman.what.authored_meanings   → 17 nodes, 51 strings, 50 distinct
e.g. visit-service  : [visit session, visit_kind, session lifecycle]
     player-service : [player identity, exclusion status]
     casino-service : [casino identity, casino policy/settings, staff roster, enrollment, gaming-day close signal]
```

These are ratified assertions of exactly the `authors` predicate the contract reserves to the declaration
plane — and the contract's declaration plane does not include them. SRL holds **6 admitted terms**; the
constitution holds **50 declared authored meanings**. The larger population is the one left out.

**Semantic failure class:** scope_ownership — an authoritative population excluded from the plane defined to
own it.

**Consequence if unresolved.** The harness reports `UNDECLARED` for terms the constitution already declares
(`visit_kind` is the live example — it is also oracle finding SA-4). False negatives on the plane's central
question, and no rule for what happens when SRL and the constitution disagree about an author.

**Proposed correction.** Declaration plane := {SRL §10 records, ratified ADR decision clauses, constitution
`zachman.what.authored_meanings`}, each tagged with its source and grain (term vs organ), plus a stated
precedence rule for conflicts. **→ D-12.**

### F-3 — ERRATUM: "1 `authored_meaning` of 47" counts node types, not semantic content *(P1, no HD)*

**Affected artifact:** `ARCH-RESEARCH-FINDINGS-…md` §0 headline, §1 table, Q4, and Alternative A's rejection.
**Authored by this reviewer.**

**Evidence.** Both numbers are correct and they measure different things:

```text
nodes of type `authored_meaning`            : 1   (meaning-accrual-basis)
nodes carrying an authored_meanings FIELD   : 17  → 50 distinct meanings
```

The single typed node is `meaning-accrual-basis`, `confidence: disputed`, `contested: true` — the type is
used to promote a **contested** meaning to first-class status, not to hold the general population.

**Semantic failure class:** evidence_conflation — the E-1 pattern (counting one thing, reporting it as
another), committed in the report that filed E-1.

**Consequence.** The *conclusion* survives — the constitution should not become the mutable semantic model,
on invariant grounds (hand-ratified static authority, AM-1 line 4), not on a node count. But the count was
load-bearing in the prose and understates the graph's semantic content by a factor of 50. It must not be
cited again as evidence that "the graph holds almost no meaning."

**Proposed correction.** Erratum note in the findings; restate Q4's basis as the mutation model, not the
census.

### F-4 — `CONTESTED` fires on legitimate multiplicity *(P1, HD — recall item)*

**Evidence.** Contract §2 C-R2 (*"derived by one site and rendered by five"*) vs §5 (*"≥2 ratified bindings
on the same `(term, role)` → CONTESTED"*). `SRL-TIA-001.may_be_rendered_by` is plural by design.

**Proposed correction.** Cardinality is a property of the **role character**, not of the binding:

| SRL role | Character | Cardinality | ≥2 bindings means |
|---|---|---|---|
| `may_be_authored_by` | exclusive | ≤1 | `CONTESTED` |
| `may_be_derived_by` | **undetermined** | — | **blocked on D-10** |
| `may_be_rendered_by` | permissive | N | normal |
| `must_not_be_rederived_by` | prohibitive | 0 | `VIOLATION` (F-6) |

Reuse `authority_status: contested` from F-1 rather than minting a state. **→ D-10 still open.**

### F-5 — Two state vocabularies inside one document, unmapped *(P1, no HD)*

**Evidence.** Contract §5 lattice `{UNDECLARED, DECLARED_UNBOUND, PROPOSED, BOUND, CONTESTED}` + `STALE`,
versus C-R2's `promotion.status: candidate | ratified | superseded`. `candidate`↔`PROPOSED` and
`ratified`↔`BOUND` are the same states under two names; **`superseded` has no lattice state at all**, though
C-R5 requires `SUPERSEDED` to stay distinct from `STALE` and `CONTESTED`.

**Semantic failure class:** vocabulary overload, intra-artifact — the exact fracture the arc exists to detect.

**Proposed correction.** One vocabulary. Prefer `authority_status`'s ratified values (F-1) and add the
join-specific states (`UNDECLARED`, `DECLARED_UNBOUND`, `VIOLATION`) as a named extension.

### F-6 — The prohibitive role is unrepresentable *(P1, HD — recall item)*

`must_not_be_rederived_by` yields `VIOLATION`, not `CONTESTED`; and its entries are **set predicates**
(*"UI components reading raw inventory or telemetry fields"*), which `observed_ref: {kind, id, anchor}`
cannot express. A second binding form (predicate-valued) is required, or Rule 4 violations — the arc's
founding symptom — stay undetectable. **→ D-13 (cost of the second form).**

### F-7 — `binding` collides with ratified `governance_binding` *(P1, recall item)*

See A. Correction: rename the contract's edge to **`realization_binding`**; leave the predicate `realized_by`
and leave `governance_binding` untouched. Subsumed by F-1 if the extension route is taken.

### F-8…F-10 — `gate`, `lane`, `ontology` *(P2, recall items)*

Dispositioned in A. `gate` is the one with operational bite: Task D cannot name an attach point until the
`authorization gate` / `executable check` split is fixed in the FIB's language.

### F-11 — `column_value_predicate` is not loyalty-specific *(P1 input to D-9, no new HD)*

**Evidence.** The C3 question was framed on `p_reason = 'base_accrual'`. But the *one populated SRL record*
needs the same grain: `projected_table_win_loss_cents` is *"Non-null only when `calculation_kind =
'telemetry_drop_formula'`"*, and `partial_table_result_cents` applies *"only when `calculation_kind =
'inventory_only'`"* (`SRL-TIA-001`).

**What becomes impossible without it** (the directive asks for this, not for a decision): two SRL terms in
the same record bind to **the same function and the same column**, distinguished only by a column value. At
`column` grain they are the same target, so the harness cannot tell `projected` from `partial`, cannot detect
a surface rendering one as the other (SRL Rule 5, *no authority upgrade by surface*), and cannot represent
C-2 at all. Measured incidence: **2 of 2 domains examined** — this is the grain the declaration format
already assumes.

---

# C. Architecture Invariant (after corrections)

> **The semantic-integrity harness authors no new meaning. It machine-reads d3lt canon already ratified —
> SRL records, ADR decision clauses, and the constitution's declared authored meanings — extracts
> implementation facts in a vocabulary structurally incapable of expressing semantic authority, and joins
> the two only through human-promoted, role-scoped, two-clock realization bindings that extend the ratified
> `authority_site_facts` structure rather than duplicating it. Its results include non-correspondence —
> unbound, contested, violated, stale, uncovered — as first-class output, and at least one control is bound
> to an executable check so that those results cannot be silently routed around.**

Changes from the proposition under test: the declaration plane is enumerated (F-2); the binding is declared
an extension, not a new artifact (F-1); `violations` joins gaps and contradictions (F-6). No clause of the
original was falsified; two were under-specified.

---

# D. FIB Readiness Ruling

## **NOT READY**

Not because the architecture is wrong — no clause of the invariant failed — but because **two questions a
FIB writer must answer cannot be answered from the artifacts**, and each changes the workstream list:

1. **F-1** — is a realization binding a new artifact, or an extension of ratified `authority_site_facts`?
2. **F-2** — does the declaration plane include the constitution's 50 authored meanings, and what wins on
   conflict with SRL?

An implementation agent handed the current contract would invent an answer to both. That is the directive's
own `NOT READY` definition.

**What must be resolved before another review:** D-11 and D-12 (below). F-4/F-5/F-7 corrections are
mechanical once D-11 is answered. D-9, D-10, D-13 may remain open into the FIB as named decisions.

## Recall-set results (directive §12)

| Item | Surfaced | Independent? |
|---|---|---|
| `ontology` × 4 senses | ✅ | Filed in the directive — **not independent** |
| `binding` / `governance_binding` | ✅ | Filed in the directive — **not independent** |
| C4 `CONTESTED` contradiction | ✅ | Filed in the directive — **not independent** |
| C7 prohibitive-role gap | ✅ | Filed in the directive — **not independent** |
| **Negative control — `projection`** | **did not fire** ✅ | Four senses found, all reducing to one; reported as compatible |

**Recall 4/4, independence 0/4.** New findings not in the recall set: **F-1, F-2, F-3, F-5, F-11** — the
only evidence here of the review's actual reach.

## Task D — Enforcement integrity (answers, not implementation)

1. **`bound control` :=** an executable check that runs without being invoked, exits nonzero on violation,
   and leaves a run record. Not *declared* — the ratified schema's own warning (*"a populated
   required_controls list is a CLAIM, not a control"*) forbids the weaker reading.
2. **Attach point:** `.husky/pre-commit` — the **executable-check** sense of gate (F-8). Eight
   `pre-commit-*.sh` scripts already establish the pattern; `check-srm-links.yml` establishes the CI
   precedent for a *documentation-integrity* gate specifically.
3. **Failure:** nonzero exit naming the violating file and rule id.
4. **Silent bypass:** husky is bypassable with `--no-verify`, so the hook **alone does not discharge R-3**.
   It must be mirrored as a CI job on the protected path. (Note: branch protection is currently off — that
   is a precondition, not a detail.)
5. **Evidence it executed:** the CI run record, not the local hook.

**Recommended first control — not the glossary.** ADR registry integrity: *one ADR id, one file*. Seven
collisions exist today (`ADR-002, 024, 028, 030, 044, 045, 064`), it is ~20 lines, it is mechanically
unambiguous, and `adr_basis: [ADR-064]` is ambiguous in every SRL record until it is fixed. Vocabulary
conformance is the harder control and should follow, not lead.

## Human decisions (directive §11)

Carried: the eight from AM-01 §5 / AM-02 §4, plus D-9 (`column_value_predicate` in v0 — now informed by
F-11) and D-10 (`may_be_derived_by` exclusivity). **New:**

- **D-11 — Is the realization binding an extension of `authority_site_facts`, or a new artifact?**
  *Evidence cannot resolve it: both are coherent; it is a re-ratification-exposure trade.
  Blocks: the binding schema, F-4, F-5, F-7, and the FIB's workstream list.*
- **D-12 — Does the declaration plane include the constitution's `authored_meanings`, and what takes
  precedence when SRL and the constitution disagree about an author?**
  *Evidence cannot resolve it: both are ratified. Blocks: the plane's definition and every `UNDECLARED`
  result.*
- **D-13 — Is the predicate-valued binding form (for prohibitive roles) in v0?**
  *Evidence cannot resolve it: cost vs the arc's founding detection. Blocks: whether Rule 4 violations are
  representable.*

Ten open decisions → **thirteen**. The review resolved none of them.
