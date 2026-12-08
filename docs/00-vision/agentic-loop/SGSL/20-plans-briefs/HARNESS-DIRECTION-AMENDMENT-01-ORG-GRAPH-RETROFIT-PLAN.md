---
artifact: amendment + retrofit plan (planning input — NOT a FIB, NOT authorization)
amends: PROVISIONAL-HARNESS-DEVELOPMENT-DIRECTION.md (same folder)
driven_by: docs/00-vision/loyalty-canonization/90-status/HARNESS-FINDINGS.md (LH-01…LH-11)
consulted: agentic-harness-authority (scope/gates/invariant), delt-python-harness (package boundaries, proof discipline)
date: 2026-09-18
status: PROVISIONAL / FOR REVIEW
extended_by: HARNESS-DIRECTION-AMENDMENT-02-GOVERNANCE-EXECUTION-PLANE.md (2026-09-19; AM-11…AM-18 — governance-execution plane. AM-1…AM-10 below stand unchanged.)
---

# Amendment 01 — "The graph needs to see the system"

The provisional direction is accepted as the agenda correction. This document does three things it
does not: (1) grounds it in probes run against the repo on 2026-09-18, (2) amends it where those probes
change the plan, and (3) lays out a retrofit plan up to — and stopping at — the point where a human must
ratify a FIB. Nothing here opens a gate.

## 1. Evidence baseline (measured 2026-09-18, not recalled)

| Surface | What exists | What the organism graph sees | What GitNexus sees |
|---|---|---|---|
| Constitution graph | `D3LT-ORGANISM-GRAPH-v0.yaml`: 47 nodes / 34 edges; node types organ(17), invariant(9), fracture(8), … **authored_meaning(1)** | — | — |
| Evidence model | `organism.schema.json` `evidence_item.source_type` ∈ {srm, adr, fib, prd, sec, exemplar, rollout, drift_diagnosis, precis, test_proof} | **no implementation evidence class exists** — a node cannot cite a migration, function, or call site as `source_type` | — |
| SQL functions | 416 `CREATE FUNCTION` statements in 325 migrations → 161 distinct names; 178 compiled `public` functions in the local catalog; e.g. `rpc_start_rating_slip` redefined 15×, `rpc_accrue_on_close` 10× | 0 | 343 `.sql` files as `File` nodes, **0 symbols defined inside them** |
| TS → RPC | 124 non-test `.rpc(` sites: 90 single-line literal, 30 multi-line literal, **≥2 dynamic dispatchers** (`services/recognition/crud.ts`, `services/table-context/table-session.ts`) | 0 | no `.rpc()` edge type; `QUERIES` = 36 edges, file-granular `.from()` only |
| Events | `event_type` literals in 46 outbox-touching migrations (`buyin.recorded`, `fill.recorded`, …) | 3 `propagates` edges (prose-anchored) | `PUBLISHES_TO`/`CONSUMES_FROM` = 0 rows |
| Typed contract | `types/database.types.ts` `Functions` block (e.g. `rpc_accrue_on_close` @4755) | — | — |

**Probe P-1 (decisive).** In a rolled-back transaction on the local stack, `CREATE EXTENSION plpgsql_check`
then `plpgsql_show_dependency_tb(oid)`:

```text
rpc_accrue_on_close(uuid,uuid)  → FUNCTION calculate_theo_from_snapshot, set_rls_context_from_staff
                                  RELATION loyalty_ledger, player_loyalty, rating_slip, visit
rpc_close_rating_slip           → FUNCTION calculate_theo_from_snapshot, set_rls_context_from_staff, auth.uid
                                  RELATION audit_log, rating_slip
```

One catalog query recovered the arc's headline finding — *two production RPCs independently evaluate
theo through the same helper* — which cost Phase 1 hundreds of lines of grep reconstruction (LH-03).
Limits, stated now so they are not discovered later: it reports **relations, not read-vs-write**; it is
blind to `EXECUTE` dynamic SQL; it sees the compiled catalog of *one* database at *one* migration head.

## 2. Amendments to the provisional direction

**AM-1 — Two planes, one invariant (amends §4, §7, §15).** The direction never says who may write the new
nodes. The four-line invariant (*constitution = static authority; graph engine = dynamic access; Steward =
consumer; no agent owns organism identity*) forces the answer:

- **Constitutional plane** — today's hand-ratified YAML. Unchanged by this program. Mutated only through a
  future governed mutation path (still unbuilt; human-gated).
- **Observed plane** — machine-extracted from the repo + local catalog, **regenerated per revision, never
  hand-edited, never authoritative.** "Git is the master record; the graph is a cache" applied literally:
  the observed plane is a cache of the *code*, not of the constitution.
- **Binding edges** (`realized_by`: meaning/organ → implementation symbol) are the only cross-plane seam
  and the only place semantic identity touches code. An extractor may *propose* a binding with
  `evidence_class: statically_inferred`; only a human ratification promotes it. This is ADR-065's
  observed-vs-ratified firewall extended to a new edge class — not a new principle.

Without AM-1 the program becomes "an agent that writes the organism graph from code," which breaks line 4
of the invariant on day one.

**AM-2 — Provenance is a schema change, and needs orthogonal axes (amends §7, §9).** The direction lists
seven states (`observed, governed, inferred, ratified, derived, stale, contested`) and five evidence classes
in one breath. The existing schema already carries three independent axes that must not be collapsed into
that list: `confidence` (explicit/inferred/disputed/unknown), `observation_status`, `authority_status`
(ADR-065). Proposal: add exactly **one** new axis on observed-plane facts — `evidence_class ∈
{directly_observed, statically_inferred, runtime_observed}` — plus a `provenance` record (repo SHA, source
path + range or catalog oid, extractor id + version, observed_at). `governed`/`ratified`/`contested` stay
where they already live; `stale` is **computed** (fact's SHA ≠ current head), never stored.

**AM-3 — Compiled catalog first for SQL; migration text second (amends §8 P1).** With 416 definitions
over 161 names, parsing migration text means replaying `CREATE OR REPLACE` ordering — reimplementing
Postgres. The local catalog *is* that replay, already done. Plan: `pg_proc` + `pg_get_functiondef` +
`plpgsql_show_dependency_tb` for the function/relation/call set (`directly_observed`); migration text only
to attach **file:line anchors** and **definition history** (which migration last defined each function).
Read-vs-write classification needs a statement parser over each body — candidate `pglast`
(`libpg_query` binding, would be a new dependency): **probe-only until verified** (see §4 WS-A2).
Regex classification is permitted only as `statically_inferred` and never as `directly_observed`.

**AM-4 — GitNexus is an input adapter, not the store (amends §3.4, §8 P2).** Keep it for TS
imports/callers (LH-02 proved its value). Do not rebuild a TS indexer. But: its index is on `main` only
(9 commits behind at time of probe), so every GitNexus-sourced fact records the **index commit** and the
extractor refuses to mix it with a different-SHA catalog snapshot for the same surface. The organism
program owns exactly what GitNexus lacks: SQL symbols, the `.rpc()` bridge, and event edges.

**AM-5 — Coverage is an output, not a footnote (amends §9, §17 criterion 10).** LH-03's real sting was that
`context()` said *lower-bound* without saying *why*. Every extractor emits a **coverage manifest**:
surfaces seen, surfaces skipped, and named blind spots (dynamic `.rpc(name)` dispatch, `EXECUTE`, triggers
if unextracted, test-only files). Every query result carries `coverage: complete | lower_bound(reasons[])`.
A dynamic dispatcher becomes an `unresolved_call` node, never a guessed edge.
*Extended by AM-12:* coverage applies to **controls** as well as surfaces — a control is `articulated | bound | discharged`, and today `bound_evidence` is empty on every invariant.

**AM-6 — Neo4j is out of this program (tightens §7, §18).** Projected size: ~47 constitutional nodes +
~180 functions + ~100 relations + a few hundred TS symbols + ~20 event types — trivially within NetworkX,
which the harness already freezes and validates. The bottleneck measured above is *coverage*, not storage
or query language. Re-open only if Phase C queries prove inexpressible or slow — with that evidence.

**AM-7 — The exemplar oracle already exists; freeze it before building (amends §16 Phase B).** The loyalty
arc wrote the answers down, with anchors: `ACCRUAL-CORE.md` T1–T11 (theo surfaces), P1–P10 (points),
§3 close→accrual chain, §4 ledger writers; `DOWNSTREAM-CONSUMERS.md`; CR-01's four root causes. Phase B
therefore needs no new investigation — only a frozen extraction of *which findings the graph must
re-derive, and which it is allowed to miss with a named coverage reason*. Frozen before WS-A1 so the build
cannot write its own success test (the Lane 2 oracle precedent).
*Extended by AM-02 §3:* the frozen oracle's 18 findings are **all semantic/scope**. A harness scoring 100% on it would still have let Phase 6 proceed, because nothing in it tests detection of the unexecuted control. A second oracle class (protocol-execution) is proposed there as a further installment — not an edit to the frozen file.

**AM-8 — Choose the second domain now (amends §16 Phase E, §19).** "Apply to an unrelated seam later" is
exactly how exemplar overfit happens: by the time Phase E runs, the ontology is already shaped. Name the
blind-validation domain at FIB time and forbid looking at it during Phases A–C. Recommendation:
**financial outbox / table-inventory fill-credit flow** — it exercises P4 (events), which loyalty barely
does (its outbox "has no reader", CR-01), and has its own ratified semantic root (SRL-TIA-001) to compare
against.

**AM-9 — Label/referent drift becomes a query, not an archaeology finding (extends §10).** HF-001
(`mint_points_rpc` label, anchor resolves to `rpc_accrue_on_close`) and LH-04 (`meaning-accrual-basis`
labels the balance, scopes theo) are exactly what a bound observed plane detects mechanically:
`find_unresolvable_labels()` — constitutional labels with no observed symbol, and evidence anchors whose
range lands in a differently-named function. Output is a **finding for the governed mutation path**;
the program never edits the constitution to fix it.

**AM-10 — Nothing in SGSL or Lane 2 changes (adds a containment clause).** The Gate-H9 envelope is not
extended with implementation facts in this program; `sgsl/` and `lane2/` receive zero edits (content-hash
baseline, EXEC-095 WS0 precedent). New queries live in the new package. Steward/Lead-Architect consumption
(§16 Phase D) is a *later* ratification: feeding observed-plane facts into a ruling or envelope changes a
ratified contract.

## 3. Gate position (from agentic-harness-authority)

This is a **new program**. It does not fit inside any open gate and must not be smuggled through one:
base-arc FIB §16 was consumed by EXEC-094; `FIB-org-graph-governance-retrofit` §13 gates "drift detection"
and "widening past `e3`" — both of which this program *does*; SGSL FIB §13's Lane 3 subsection is shut
and this is not Lane 3. Therefore: **one new FIB**, which should cite the retrofit-§13 items it consumes
(drift detection → AM-9; widening → observed plane over all of `public`) as explicit, bounded admissions.
Planning and read-only probes (this document, P-1) need no gate. The loyalty arc's Phase 6 (H-1…H-6) and
ADR-068 are **independent**: the exemplar validates against *current code*, and the program must never
answer "who owns theo" — it can only report how many sites produce it.

## 4. Retrofit plan (workstream sketch — input to the FIB, not an EXEC)

Package: `tools/organism-graph/observed/` (sibling of `sgsl/`, `lane2/`; flat-import posture per
delt-python-harness). Output: `observed/.snapshots/OBSERVED-<sha>.json` (git-ignored; the oracle-proof
snapshot is committed once). Separate schema `observed.schema.json` — `organism.schema.json` untouched.

| WS | Delivers | Discharges | Evidence class |
|---|---|---|---|
| **A0** | Containment baseline: hashes of `sgsl/`, `lane2/`, constitution YAML + schema, `requirements.txt` | AM-10 | — |
| **A1** | Ontology + `observed.schema.json`: node kinds {sql_function, relation, column, trigger, ts_symbol, rpc_callsite, event_type, test, unresolved_call}; edge kinds {calls, reads, writes, invokes_rpc, emits, consumes_event, tested_by, defined_in, realized_by(candidate)}; provenance + coverage records (AM-2, AM-5) | direction §5–6, §9 | — |
| **A2** | Probes (throwaway, `verifying-external-behavior`): plpgsql_check limits (overloads, `EXECUTE`, trigger functions, `SECURITY DEFINER`); `pglast` plpgsql + statement parse on 3 real bodies; decide dependency delta | AM-3 | — |
| **B1** | SQL extractor: catalog → functions, relations, calls; migration text → anchors + definition history; statement classifier → reads/writes | P1 | directly_observed / statically_inferred |
| **B2** | TS bridge: GitNexus adapter (imports/calls, index-SHA pinned) + own `.rpc()` site extractor (literal, multi-line, dynamic → `unresolved_call`); cross-check each name against `database.types.ts` `Functions` **and** `pg_proc` | P2, P3 | directly_observed |
| **B3** | Event extractor: `event_type` authoring sites, relay, consumers | P4 | statically_inferred |
| **B4** | Test extractor: test files → exercised RPC/function | P5 | statically_inferred |
| **C1** | Queries (pure reads over frozen NetworkX): `producers_of`, `trace_fact`, `evaluate_authority` (counts only — never selects), `impact_of`, `find_ungoverned_implementation`, `find_unresolvable_labels`; every result carries coverage | direction §10, AM-9 | — |
| **C2** | Oracle proof: run against the frozen AM-7 oracle; external checks read the snapshot and the oracle file, never a test count | AM-7 | — |
| **E** | Blind run on the AM-8 domain with the ontology frozen; a required ontology change is a *finding*, recorded, not patched in | AM-8, §19 | — |

Deferred to a later ratification (explicitly out): Phase D Steward/Lead-Architect intake, any
constitution mutation, CI/at-merge gating, Neo4j, runtime tracing, UI.

**Proof discipline (delt-python-harness rule 8, carried over).** Test modules return a failure list and
exit non-zero; evidence is canonical-runner exit codes plus external checks against the snapshot and the
oracle file. A pytest pass count is not admissible. Every new gate is made to fail on purpose once before
being trusted green (the Lane 2 mutation-testing method).

**Pass condition for the exemplar (restating §16 Phase B as tests).** From the snapshot alone, with no
fixture naming the answer: (1) `producers_of(theo)` returns the helper T1 and its callers T2, T3, T5, T6
with anchors, and T9/T10 via the TS plane; T7 (modal BFF) and T8 (backfill) are **inline copies** that
call no helper — the graph must either find them through their reads of the same inputs (`house_edge`,
`decisions_per_hour`, `average_bet`) or report them as a named coverage gap. This is the hardest oracle
item and the best test of whether the ontology sees re-derivation rather than only reuse; (2) the close→accrual chain shows no durable edge from close to
mint (the discontinuity); (3) `writes(player_loyalty.current_balance)` enumerates the balance writers the
recon counted; (4) policy capture sites (`rounding_policy`, `points_conversion_rate` writes) vs application
sites differ; (5) the live consumer set matches `DOWNSTREAM-CONSUMERS.md`, including "zero callers" results.
A miss with a named coverage reason is a finding. A silent miss fails.

## 5. Human decisions needed before a FIB can be drafted

Only genuine authority boundaries (direction §12); everything else above is mechanical or reversible.

1. **Ratify AM-1** — the observed plane is never authoritative and binding edges are human-promoted. This is
   an invariant-level ruling.
2. **Local catalog as an evidence source** — extraction reads a local Supabase stack at a stated migration
   head, with `plpgsql_check` created only inside a rolled-back transaction (never a migration, never
   remote). Confirms runtime-derived facts are admissible.
3. **Dependency delta** — accept up to one parser dependency (`pglast`) and a DB driver *or* shell out to
   `psql` via `docker exec` (zero new deps, but couples extraction to the local container). Decided after A2.
4. **Blind-validation domain** (AM-8) — accept or replace the recommendation.

**Amendment 02 §4 adds four more** (third plane; governance-corpus ingestion as P0; one bound control in the definition of done; the fixture's second oracle class).

Once these are answered, the next artifact is the FIB — and drafting it is the next act, not part of
this document.
