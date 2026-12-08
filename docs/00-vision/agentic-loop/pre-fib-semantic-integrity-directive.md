# PRE-FIB DIRECTIVE — Semantic Integrity Review of the Semantic-Integrity Harness

**Status:** PROVISIONAL REVIEW DIRECTIVE (v1 — supersedes v0 2026-09-28; v0 preserved out-of-tree)
**Stage:** Pre-FIB semantic integrity gate
**Subject:** Semantic-integrity harness / semantic-substrate development arc
**Application under governance:** d3lt
**Authority:** Review only. Authorizes no implementation, canonical mutation, architecture expansion, or
resumption of the Phase-6 hold.

---

## 0. Purpose

Before a FIB is drafted for the semantic-integrity harness, review the **architecture language** describing
that harness for the same class of semantic failure the harness is meant to detect in d3lt: one term
acquiring multiple meanings across artifacts until downstream reasoning silently conflates them.

Known instances already measured: **`ontology`** carries four materially different meanings, and **`binding`**
collides with a *ratified* schema definition (§5). Both sit in documents a FIB writer must read.

> **Objective — establish that the architecture describing the semantic-integrity harness has a stable,
> referentially precise vocabulary and an internally coherent conceptual contract before it is translated
> into a FIB.**

The review dogfoods the discipline being built. A `NOT READY` outcome is a success condition, not a failure.

---

## 1. Architecture Under Review

The model under review is the four-part contract as ratified-in-draft, **not restated here**:

> `ARCH-CONTRACT-SEMANTIC-SUBSTRATE-FOUR-PART.md` — parts **1 declaration** (§1, §2), **2 observed fact**
> (§1.1, C-R1), **3 binding edge** (§2 C-R2, §3 C-R3/C-R4), **4 mediation** (§4 C-R5/C-R6/C-R8), plus the
> term-state lattice (§5) and the reserved-term index's standing (§6 C-R7).

Read it before reviewing. **Do not redesign it merely because a review exists — falsify it, do not replace
it.** Where this directive and the contract differ, the contract is the subject and this directive is the
test.

**Part 5 — bound control.** Stated here because the contract does *not* carry it as an architectural part
(one passing mention, `:236`). An architecture that only produces findings is incomplete: at least one
semantic-integrity control must become **bound to the development path** such that its failure cannot be
silently routed around. This is the difference between an advisory forensic instrument and an operational
integrity harness, and it is Review Task D's whole subject.

**Proposition under test.** This sentence exists only here — it is not the contract's own §0 one-liner, and
there is nothing to point at. Treat it as a claim to falsify clause by clause against artifacts and
repository state, not as assumed truth. Do not improve it stylistically; report any clause that cannot be
defended from evidence.

> **The semantic-integrity harness authors no new meaning: it machine-reads d3lt canon that is already
> ratified, builds a separate observed mechanism graph from d3lt implementation in a vocabulary structurally
> incapable of expressing semantic authority, joins the two only through human-promoted, role-scoped,
> two-clock bindings, and binds at least one control so that exposed gaps, violations and contradictions
> cannot be silently routed around.**

---

## 2. Review Scope

Repository truth over summaries when the two differ. At minimum:

- architectural research findings; current retrofit/build plan (AM-01, AM-02) and their AM decisions;
- `ARCH-CONTRACT-SEMANTIC-SUBSTRATE-FOUR-PART.md`;
- SIGP; SRL §§9–11 and the existing §10 record (`SRL-TIA-001`);
- organism-graph / SGSL architecture at this boundary; EXEC-095 / EXEC-096 where they establish existing
  machine interfaces;
- Phase-6 failure-forensics / integrity-hold artifacts;
- any artifact defining the observed-plane node/edge schema or the Phase-E frozen-schema requirement.

**Machine schemas are in scope, not only prose.** `organism.schema.json` `$defs`, `observed.schema.json` (when
it exists), the steward ruling schema, and `sgsl/contract.py` dataclass field names are *ratified or
implemented vocabulary*. A term already defined there outranks the same term in a provisional document, and
the collision in §5.2 was found in `$defs` — not in any document.

---

## 3. Review Task A — Vocabulary Integrity

Triage before auditing. Precision is preferred over lexical economy: **do not normalize genuinely different
concepts merely to reduce vocabulary.**

**Tier 1 — known or suspected fracture. Full treatment:**
`ontology` · `binding` · `gate` · `lane` · `control` / `bound` · `projection` ·
`author` / `authorship` / `writer` / `owner`

**Tier 2 — confirm-only.** One search, one line of disposition each; escalate to Tier 1 only on evidence:
`graph` · `program` · `harness` · `substrate` · `semantic` · `declaration` · `observation` · `mechanism` ·
`realization` / `realized_by` · `mediation` · `candidate` · `ratified` · `contested` · `stale` · `plane` ·
`evidence` / `evidence_class`

For every Tier 1 term:

1. enumerate materially distinct meanings across the arc **and the machine schemas**;
2. cite the artifact and locator for each meaning;
3. determine whether the uses are compatible;
4. classify: vocabulary overload, category conflation, relative definition, authority ambiguity, or
   referential ambiguity;
5. propose one stable definition, an explicit qualified form, or retirement of the term from operational
   architecture language.

---

## 4. Required Disposition of `ontology`

Treat as a known fracture requiring explicit disposition. Measured senses:

1. the governed semantic model of d3lt (findings §0/§9: *"do not build an ontology"*);
2. completeness/scope of that model (findings §6: *"complete enterprise ontology"*);
3. SIGP-style semantic induction/discovery (findings Q6: *"ontology-induction protocol in prose"*);
4. the node/edge type schema of the observed implementation graph (**AM-01 WS-A1** delivers
   *"Ontology + `observed.schema.json`"*; **WS-E** runs *"with the ontology frozen"*).

Senses 1 and 4 appear in documents a FIB writer reads together, and one instructs against building what the
other schedules as a workstream. Confirm the four in the source artifacts; if confirmed, **bare `ontology`
may not survive as an operational term.**

Preferred replacements, provisional — do not impose if repository evidence shows they distort existing canon:

- **semantic declaration set** — admitted SRL semantic declarations;
- **observed mechanism schema** — the allowed physical node/edge vocabulary;
- **observed mechanism graph** — extracted implementation facts conforming to that schema;
- **semantic induction** — the discovery/reconciliation process, where SIGP actually performs it.

---

## 5. Further Known Fractures Requiring Disposition

Three measured collisions, filed so the review starts from evidence rather than rediscovery. Verify each; if
a measurement is wrong, say so and record the correction.

### 5.1 `binding` — collides with ratified schema vocabulary

`organism.schema.json` `$defs.governance_binding` (ratified, PRD-094/EXEC-094 D-2) binds *"an edge's authored
meaning to the **ratified decision** that governs it"* — meaning → **decision**, with `decision_binding` and
`control_coverage` nested beneath it. The four-part contract's `binding` is meaning → **mechanism**.

Two distinct relations, one word, one of them already ratified. This is the SA-1 pattern (a term reserved by
a ratified artifact elsewhere) occurring inside the contract written to prevent SA-1. Disposition required
before the FIB names the artifact.

### 5.2 `gate` — four senses, and it is §8's load-bearing noun

Measured across the arc: expansion/authorization gate (base-arc FIB §16, retrofit FIB §13); human decision gate; ratification proof
gate (Gate H9); executable check (pre-commit / CI). An *authorization boundary* and an *executable check* are
different objects. §8 asks where the first control attaches — a FIB writer reading "bind a control to a gate"
must not have to guess which sense is meant.

### 5.3 `lane` — three unrelated senses

SGSL Lane 1 / Lane 2 / Lane 3 (architecture layers); `e3` Lane A / Lane B (execution swim lanes); the
oracle's `implementation_lane` / `adversarial_lane` (capability tags). All three appear in arc documents.
Determine whether qualified forms suffice or a rename is required in the new program's own vocabulary only —
**SGSL and e3 canon are not to be renamed** (§13).

---

## 6. Review Task B — Referential Integrity

Determine whether every load-bearing noun identifies one stable architectural object. Distinguish explicitly:

- **d3lt** — the application whose semantics and implementation are under governance;
- **semantic-integrity harness** — the machinery being designed;
- **harness development arc** — the governance/design sequence producing that machinery;
- **runtime/consumer machinery** — components consuming harness outputs, including SGSL / Lane-2 surfaces.

`program` is a **Tier 2** item: measured use is consistent (17 occurrences, all denoting the development
effort), so this is a clarity fix, not a fracture. Apply the distinction above and move on; do not spend
Tier 1 effort on it. Find genuine referential ambiguities elsewhere.

---

## 7. Review Task C — Contract Coherence

Audit the four-part contract for internal contradiction. Do not reopen accepted architecture without
evidence.

**C1 — Predicate firewall.** Verify observed-mechanism emitters are structurally incapable of producing
semantic-authority predicates. Distinguish a type-level impossibility from a procedural instruction.

**C2 — Addressability.** Verify SRL declarations need not carry implementation-resolvable addresses, and that
the binding structure can carry both declaration reference + semantic role and observed mechanism target.
Identify any case the binding cannot address without changing SRL. **See C7 — at least one such case is
already known.**

**C3 — Grain.** Test whether the observed mechanism target lattice can name the implementation distinctions
the known Phase-6/e3 failures require, in particular the unresolved `column_value_predicate` question.
**Do not decide whether it enters v0.** Report what becomes impossible to represent if it does not.

**C4 — Role cardinality.** The contract asserts both that a term may legitimately be *rendered by* five sites
and that ≥2 ratified bindings on one `(term, role)` yields `CONTESTED`. As written, `CONTESTED` fires on the
normal case. Determine whether cardinality is a property of the **semantic role** rather than of the binding,
and specify the rule that makes `CONTESTED` mechanically unambiguous.

Note SRL §10's four roles have different characters — `may_be_authored_by`, `may_be_derived_by`,
`may_be_rendered_by`, `must_not_be_rederived_by`. **Do not invent canonical cardinalities SRL does not
establish** (see §11 D-10).

**C5 — Temporal semantics.** Verify that declarations and observations have separate clocks; staleness is
derived, never independently asserted; supersession preserves evidence; and `STALE`, `SUPERSEDED` and
`CONTESTED` stay semantically distinct.

**C6 — Negative knowledge.** Verify the architecture represents non-correspondence and uncertainty as
first-class results, distinguishing where supported: `UNDECLARED`, `DECLARED_UNBOUND`, `PROPOSED`, `BOUND`,
`CONTESTED`, `VIOLATION` (C7), `STALE`, coverage gap, and *unknown — requires semantic declaration*.

```text
writes(loyalty_ledger)            → six observed sites
authors(loyalty_ledger.points)    → unknown — requires semantic declaration
```

must remain an integrity-preserving result, never auto-classified as extractor failure.

**C7 — The prohibitive role.** SRL §10 carries a **negative** role, `must_not_be_rederived_by`, enforcing
Rule 4 (no consumer re-derivation). `SRL-TIA-001` populates it with *dashboard components, route-local
formula paths, shift metric RPCs, UI components reading raw inventory or telemetry fields*. Two consequences
the contract does not currently handle:

1. An observed realization of a prohibited role is **not `CONTESTED`** — it is a distinct state
   (`VIOLATION`). Determine whether this is the harness's highest-value detection, since an observed
   re-derivation at a forbidden site *is* the split-brain pattern the arc was opened to find.
2. Its entries are **set predicates, not addresses** ("any UI component reading raw inventory fields"). A
   binding shape of `{kind, id, anchor}` cannot express one. Determine whether a second binding form is
   required, and what that costs.

Report C7 as an architecture finding, not a naming finding.

---

## 8. Review Task D — Enforcement Integrity

Test whether the architecture escapes the failure mode that produced the Phase-6 hold: *a correct control
exists as prose or produces a correct finding, but nothing requires the development path to execute or honor
it.*

Identify: (1) what `bound control` means; (2) where the first control can attach to an unavoidable
development path; (3) what constitutes failure; (4) what prevents silent bypass; (5) what evidence
demonstrates the control actually executed.

Questions 3–5 are mandatory, not thorough. The ratified `organism.schema.json` already anticipates this
failure in `invariant_coverage`'s own description:

> *"There is deliberately NO 'controlled' or 'satisfied' field anywhere in this schema: binding-present !=
> binding-correct (FIB §4), and a populated required_controls list is a CLAIM, not a control (SEC T2 false
> control recursion)."*

So `bound` must mean *executed and failing closed*, never *declared*. Resolve against §5.2's `gate`
disposition: name which sense of gate the control attaches to.

Do not implement the control. Do not broaden this into a general policy engine. The purpose is to establish
that **enforcement is part of the architecture**, not a future operational detail.

---

## 9. Review Task E — SIGP Dogfood Pass

Apply SIGP's semantic-fracture discipline to this arc itself, using the §3.4 classification plus SIGP's own
types: author/writer conflation, hidden alternate authors, ownership ambiguity, foreign-context assumptions,
meaning changing between artifacts, referents depending on unstated context.

Treat findings against the harness architecture with the same seriousness as equivalent findings against a
d3lt domain. **Do not exempt planning documents because they are provisional** — a FIB writer reads them
anyway, which is what makes their vocabulary operational.

---

## 10. Standing of the Disposition

**Required before the review runs, not after.** A vocabulary disposition with no home and no standing is a
correct finding nothing obliges anyone to honor — the precise failure §8 exists to escape, reproduced one
level up.

The review must therefore state, and the human must confirm:

1. **Where the disposition lives** — a named glossary artifact in the arc, or a section of the FIB itself.
2. **What it binds** — at minimum the FIB and all artifacts created after it. SRL §9 governs d3lt *domain*
   terms and does not reach architecture-description vocabulary, so no existing admission path applies;
   say plainly which one is being created.
3. **What happens to existing artifacts** — ratified canon (SRL, organism schema, SGSL contracts) is **not
   renamed** (§13). Provisional documents receive an erratum note, not a rewrite.
4. **How a violation is detected** — whether the disposition is itself a candidate for the §8 bound control,
   or explicitly is not.

A disposition that cannot answer (2) and (4) is advisory, and the review must say so in its ruling rather
than implying more force than it has.

---

## 11. Human Decisions

Identify but **do not silently resolve**. Carried forward: the existing eight open decisions (AM-01 §5 four,
AM-02 §4 four), plus:

- **D-9 — Does `column_value_predicate` belong in the v0 observed mechanism target lattice?**
  *(Deterministic evidence cannot resolve it: it is a cost/coverage trade. Blocks: whether C-2-class findings
  are representable at all.)*
- **D-10 — Is `may_be_derived_by` exclusive?** SRL Rule 4 grants derivation authority explicitly but never
  states that only one grantee may exist. Declaring it exclusive would invent a canonical cardinality;
  leaving it plural makes `CONTESTED` undecidable for the derivation role.
  *(Blocks: C4's mechanical rule.)*

Additional genuine decisions discovered by the review are enumerated separately with: the exact decision, why
deterministic evidence cannot resolve it, and what stays blocked until it is decided. **Do not convert
ordinary implementation choices into human architectural decisions.**

---

## 12. Terminality and Recall Set

**This review is terminal.** No pre-review of this directive is authorized. If its own vocabulary is found
wanting, record it as a finding inside the review output; do not open another review stage.

**Frozen recall set** — fixed before the review runs so it cannot grade itself. The review must independently
surface:

- `ontology` at four senses (§4);
- the `binding` / `governance_binding` collision (§5.1);
- the C4 `CONTESTED` contradiction (§7);
- the C7 prohibitive-role gap (§7).

**Negative control:** `projection` must **not** be collapsed if its senses (constitutional projection /
Projection DTO / Projection Drift) are genuinely distinct. Reporting a fracture there where the uses are
compatible is a false positive, and precision is reported beside recall.

Missing a recall item, or firing the negative control, is reported in the ruling.

---

## 13. Non-Goals

The findings' §10 non-goals and AM-01's deferred list carry in full and are not restated. Additionally, this
directive authorizes no: FIB drafting; SRL amendment or re-ratification; renaming of ratified canon (SRL,
organism schema, SGSL/Lane-2 contracts, e3 artifacts); domain-wide semantic induction; population of d3lt
bounded contexts; organism-graph mutation; SGSL or Lane-2 modification; resolution of Phase 6.

External technology research already dispositioned graph databases, RDF/OWL/SHACL, GraphRAG, vector
retrieval and additional repository indexers. This review concerns the semantic integrity of the architecture
presently proposed for d3lt.

---

## 14. Required Output

One artifact: `PRE-FIB-SEMANTIC-INTEGRITY-REVIEW.md`, containing four sections.

**A. Vocabulary Disposition** — a compact table, followed by definitions for the resulting load-bearing
vocabulary, and the §10 standing statement.

| Term | Meanings Found | Fracture? | Final/Qualified Term | Evidence |
|---|---|---|---|---|

**B. Contract Integrity Findings** — per finding: id; affected clause; evidence; semantic failure class;
consequence if unresolved; proposed correction; whether a human decision is required. Must explicitly include
C4 (role cardinality / `CONTESTED`) and C7 (prohibitive role).

**C. Architecture Invariant** — the shortest defensible statement of the architecture after corrections. It
restates §1's proposition with corrections applied; do not re-enumerate the contract's parts.

**D. FIB Readiness Ruling** — exactly one of:

- **READY** — vocabulary and conceptual contract are coherent enough for FIB drafting.
- **READY WITH NAMED HUMAN DECISIONS** — coherent; listed decisions remain for the human gate; no unresolved
  fracture makes the FIB itself ambiguous.
- **NOT READY** — one or more fractures would force the FIB writer or an implementation agent to invent
  meaning. State precisely what must be resolved before another review.

Report recall-set results (§12) alongside the ruling.

---

## 15. Acceptance Criteria

The review's **output** passes only if:

1. every term a FIB writer must interpret has one stable referent or an explicitly qualified form;
2. each §12 recall item is surfaced independently, and the negative control did not fire;
3. the §10 standing statement answers all four of its questions;
4. `CONTESTED` is defined so it does not classify legitimate multiplicity as split-brain, and `VIOLATION` is
   either defined or explicitly deferred with its cost named;
5. enforcement is explicit rather than deferred;
6. no finding requires an implementation agent to infer missing semantic meaning;
7. existing and newly found human decisions remain visibly human;
8. the resulting architecture can be described without contradicting the artifacts it was derived from.

---

## 16. Governing Principle and Exit Condition

The harness exists because semantic ambiguity discovered late propagates into governance artifacts and then
into implementation. Therefore:

> **The harness specification may not receive a lower semantic-integrity standard than the application it is
> intended to govern.**

Preserve discovered ambiguity as a named finding and stop progression where necessary. Do not normalize it
away to reach the FIB.

This directive ends when the review can answer:

> **Can a FIB writer now describe exactly what the semantic-integrity harness must operationalize without
> having to decide what any load-bearing architectural term means?**

Only an affirmative answer licenses FIB drafting.
