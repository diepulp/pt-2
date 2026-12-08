# D-12 EVIDENCE PASS DIRECTIVE — Declaration Authority and Authorship Precedence

**Status:** INVESTIGATION ONLY  
**Decision:** D-12  
**Question:** Does the declaration plane include the constitution's `authored_meanings`, and what takes precedence when SRL and the constitution disagree about an author?  
**Authority:** Evidence gathering only. This directive does **not** make the D-12 ruling, amend canon, or authorize implementation.

---

## 0. Purpose

D-12 arose because the proposed declaration plane was described primarily in terms of SRL declarations, while repository review found that the ratified constitutional graph already contains `authored_meanings`.

Both sources appear capable of making statements relevant to semantic authorship.

The immediate risk is therefore not merely missing coverage. It is that the semantic-integrity harness could:

- classify a meaning as `UNDECLARED` even though the constitution already declares it;
- create a second authorship authority beside an existing one;
- silently choose one ratified source over another;
- collapse two artifacts that actually govern different semantic scopes;
- invent a universal precedence rule where no concrete collision requires one.

This pass exists to establish the repository facts necessary for a **minimal human D-12 ruling**.

Do not solve a broader ontology, declaration-plane, or authority architecture problem.

---

# 1. Governing Compass

Apply the current direction alignment:

> **Do not require global semantic closure. Require only the semantic precision necessary to make the current boundary and Phase-6 work safe.**

And:

> **Do not eliminate semantic ambiguity by invention. Make unresolved authority explicit and stop unsafe propagation where necessary.**

Therefore, the investigation must distinguish:

1. an actual authority conflict;
2. complementary scopes;
3. different semantic grain;
4. duplicate representation of the same authority;
5. an abstract conflict that does not occur in populated data.

Do not assume that two ratified artifacts imply a precedence problem.

---

# 2. Primary Question

Determine from repository evidence:

> **What semantic-authority relationship actually exists between SRL authorship declarations and constitutional `authored_meanings`, and what is the smallest human ruling required so the harness can classify declared/undeclared authorship without inventing precedence?**

---

# 3. Investigation A — Constitutional `authored_meanings`

Read the actual constitutional schema and populated records.

Establish:

### A1. Schema

Report the exact structure governing `authored_meanings`, including:

- identity;
- meaning identifier;
- author/authority representation;
- scope;
- provenance;
- ratification requirements;
- cardinality;
- status;
- relevant constraints;
- relationships to `authority_site_facts`;
- relationships to `governance_binding`, if any.

Do not infer semantics from field names alone.

### A2. Normative semantics

Locate the ratified clauses that establish what `authored_meanings` means.

Answer:

- What does an `authored_meaning` claim?
- Does it declare semantic meaning, semantic authorship, authority over a meaning, or some narrower concept?
- What entity is allowed to author one?
- What does its scope mean?
- Is authorship exclusive?
- What distinguishes an authored meaning from an authoritative site?
- Can an authored meaning exist without an `authority_site_facts` realization?

Cite the governing clauses.

### A3. Population

Enumerate the current populated `authored_meanings` sufficiently to establish:

- total count;
- bounded contexts represented;
- identifier pattern;
- whether Loyalty/Visit/Rating Slip/Casino/Finance meanings are present;
- whether the Phase-6/e3 concepts are represented.

Do not perform domain-wide semantic analysis beyond what D-12 requires.

---

# 4. Investigation B — SRL Authorship Semantics

Read the ratified SRL specification and populated §10 records.

Establish:

### B1. Exact authorship fields

Identify the fields capable of expressing authorship or authorship prohibition, including at minimum where applicable:

- `may_be_authored_by`;
- `may_be_derived_by`;
- `may_be_rendered_by`;
- `must_not_be_rederived_by`.

Do not treat these roles as equivalent.

### B2. Normative meaning

For `may_be_authored_by`, determine:

- what SRL says the field means;
- whether it identifies an authority, implementation site, bounded context, service, or another category;
- whether `none` has explicit normative semantics;
- whether the field is exclusive;
- what ratification/admission makes the assertion authoritative;
- whether SRL claims precedence over other semantic-governance artifacts.

### B3. Population

Report:

- number of populated SRL §10 records;
- number of admitted terms;
- which contain authorship declarations;
- their owning contexts;
- their `may_be_authored_by` values.

The purpose is to establish actual overlap, not estimate theoretical coverage.

---

# 5. Investigation C — Existing Precedence and Authority Rules

Search existing ratified canon for any rule governing the relationship between:

- SRL;
- constitutional graph;
- `authored_meanings`;
- `authority_site_facts`;
- semantic authorship;
- semantic-class admission;
- conflicting ratified sources.

Specifically answer:

### C1.

Does any ratified artifact explicitly state that SRL is authoritative over constitutional `authored_meanings`?

### C2.

Does any ratified artifact explicitly state the reverse?

### C3.

Does canon instead assign them different responsibilities?

### C4.

Is there an existing conflict-resolution or precedence mechanism applicable to two ratified semantic claims?

### C5.

Does chronology/supersession establish precedence anywhere, or would using recency here be an invented rule?

Return:

`FOUND — <rule + locator>`

or:

`NONE FOUND`

Do not manufacture precedence from architectural intuition.

---

# 6. Investigation D — Actual Overlap

This is the load-bearing part of the pass.

Compare **populated records**, not merely schemas.

For every SRL term for which a plausible corresponding constitutional `authored_meaning` exists, classify the relationship as exactly one of:

### `AGREEMENT`

Both artifacts make materially equivalent authorship/authority claims.

### `CONTRADICTION`

Both artifacts make claims about the same semantic subject and scope that cannot simultaneously hold.

### `DIFFERENT_SCOPE`

The apparent conflict disappears because the artifacts govern different bounded contexts, authority scopes, lifecycle stages, or other explicitly supported scopes.

### `DIFFERENT_GRAIN`

The artifacts describe related but non-equivalent semantic subjects.

### `DUPLICATE_REPRESENTATION`

Both appear to encode the same authority relationship through different structures without a canonical projection relationship.

### `NO_MATCH`

No constitutional meaning can responsibly be mapped to the SRL term from existing evidence.

Do not use fuzzy semantic similarity as proof of identity.

Any proposed identity between differently named concepts must cite evidence.

---

# 7. Investigation E — Phase-6 Critical-Path Test

Do not ask what declaration architecture would be ideal.

Ask what Phase 6 actually requires.

For each relevant known Phase-6/e3 failure, determine whether correct classification requires:

1. SRL alone;
2. constitutional `authored_meanings` alone;
3. both;
4. neither;
5. an unresolved human authority decision.

Specifically test the consequence for:

`UNDECLARED`

If the harness reads only SRL, identify concrete meanings that would be falsely reported as undeclared because they exist constitutionally.

If the harness reads both, identify whether any populated case would produce competing declarations.

The investigation must answer:

> **Can the Phase-6 resume oracle be satisfied without resolving a universal SRL-vs-constitution precedence rule?**

If yes, state the narrower rule actually required.

---

# 8. Investigation F — Test the Candidate Models

Evaluate these models only against repository evidence.

### Model 1 — SRL-only declaration plane

```text
Declaration authority
        │
       SRL
```

Identify concrete false negatives or authority omissions.

### Model 2 — Constitution-only declaration plane

```text
Declaration authority
        │
authored_meanings
```

Identify what SRL semantics would be lost.

### Model 3 — Composite declaration view

```text
SRL declarations ───────┐
                        ├── read-only declaration view
authored_meanings ──────┘
```

No precedence is assumed unless an actual collision occurs.

Evaluate whether this is mechanically sufficient for Phase 6.

### Model 4 — Explicit precedence

```text
SRL > Constitution
```

or:

```text
Constitution > SRL
```

Evaluate only if repository evidence establishes such precedence or populated contradiction makes a human precedence ruling unavoidable.

Do not recommend Model 4 merely because it produces a simpler algorithm.

---

# 9. Anti-Regression Constraints

This investigation must **not**:

- design a new semantic authority system;
- introduce another declaration vocabulary;
- amend SRL;
- amend the constitutional graph;
- define a complete d3lt ontology;
- resolve D-10;
- reopen D-11;
- design promotion tooling;
- expand GraphRAG/KG scope;
- introduce a generalized conflict-resolution framework;
- require semantic closure across all bounded contexts.

D-11 is treated as resolved to **Option C**:

> Realization evidence is non-authoritative; the harness terminates at `PROPOSED`; ratified authority remains an existing human constitutional-governance act.

The D-12 investigation must not undermine that ruling unless repository evidence demonstrates an actual contradiction.

---

# 10. Required Output

Produce one concise artifact:

`D-12-DECLARATION-AUTHORITY-EVIDENCE-BRIEF.md`

Use this structure.

## 1. Executive Finding

Maximum five paragraphs.

State what the repository actually establishes and what remains a human decision.

## 2. Authority Comparison

| Property | SRL | Constitutional `authored_meanings` |
|---|---|---|
| Semantic subject | | |
| Authority claimed | | |
| Scope | | |
| Ratification | | |
| Cardinality | | |
| Population | | |
| Implementation addressability | | |
| Existing precedence | | |

## 3. Populated Overlap

| SRL term | Constitutional meaning | Classification | Evidence |
|---|---|---|---|

Use only the classifications defined in §6.

## 4. Phase-6 Consequence

State concretely what breaks under:

- SRL-only;
- constitution-only;
- composite view;
- unresolved conflict.

## 5. Precedence Evidence

Return one of:

`EXPLICIT PRECEDENCE FOUND`

`SCOPED AUTHORITY FOUND — NO UNIVERSAL PRECEDENCE`

`NO PRECEDENCE RULE FOUND`

Include exact evidence.

## 6. Minimum Human Ruling Required

Phrase the smallest possible decision.

Examples of acceptable shapes:

> “Include both ratified sources in the declaration view; no universal precedence is required because no populated collision exists.”

or:

> “A concrete populated authorship collision exists for X; a human must rule its authority before Phase 6 can classify X.”

Do **not** enlarge the ruling beyond the evidence.

## 7. D-12 Readiness

Return exactly one:

**READY FOR HUMAN RULING**

or:

**INSUFFICIENT EVIDENCE**

For insufficient evidence, name exactly what repository fact is missing.

---

# 11. Acceptance Criteria

The evidence pass succeeds only if:

1. `authored_meanings` is read from actual schema and populated data;
2. SRL authorship semantics are read from ratified source text;
3. the two are compared by semantic subject and scope, not field-name similarity;
4. existing precedence is searched rather than assumed;
5. actual populated overlap is tested;
6. Phase-6 impact is demonstrated concretely;
7. no universal precedence rule is proposed unless required by evidence;
8. uncertainty remains explicit;
9. no new authority vocabulary is invented;
10. the resulting human decision is the smallest one capable of unblocking the Phase-6 critical path.

---

## Exit Condition

The pass ends when a human can answer D-12 without having to infer:

- what either ratified source actually claims;
- whether they actually overlap;
- whether they actually conflict;
- or whether Phase 6 requires a universal precedence rule at all.

**Do not solve a theoretical conflict that populated repository evidence does not contain.**