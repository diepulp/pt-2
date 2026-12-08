---
artifact: amendment (planning input — NOT a FIB, NOT authorization, NO implementation)
amends: PROVISIONAL-HARNESS-DEVELOPMENT-DIRECTION.md (same folder)
extends: HARNESS-DIRECTION-AMENDMENT-01-ORG-GRAPH-RETROFIT-PLAN.md (AM-1…AM-10 stand unchanged)
driven_by: docs/00-vision/loyalty-canonization/90-status/PROTOCOL-COMPLIANCE-CORRECTION-PHASE-6.md
           docs/00-vision/loyalty-canonization/90-status/SEMANTIC-AND-SCOPE-INTEGRITY-AUDIT.md
date: 2026-09-19
status: PROVISIONAL / FOR REVIEW
adds: AM-11…AM-18
---

# Amendment 02 — "The graph also needs to see its own governance running"

Amendment 01 answered *the graph cannot see the system*. Phase 6 of the loyalty arc then failed for a
different reason, and the forensic record is now in hand.

> **The controls that were supposed to prevent the Phase-6 semantic failure already existed, in writing,
> and had already been exercised twice. They were not run, and nothing in the harness — graph, Steward,
> SGSL, or assurance — could report that they had not been run.**

Extending observation to SQL, TypeScript, events and tests makes the harness see the **application**.
It does not make the harness see **its own process**. That is the gap this amendment adds.

Nothing here is implementation. AM-1…AM-10 are unchanged and carry forward, including AM-10's containment
(`sgsl/` and `lane2/` receive zero edits).

---

## 1. Evidence baseline (measured 2026-09-19, not recalled)

| Surface | Measured | Consequence |
|---|---|---|
| ADR corpus vs graph | **76** ADR files in `docs/80-adrs/`; the constitution graph cites **11 distinct ADR ids** across **4 `adr` nodes** | Governance corpus coverage is the same lower-bound problem as SQL — and direction §8's P1–P5 never names it as an ingestion target |
| Control vocabulary | `control_coverage` carries `required_controls`, `control_gaps`, `bound_evidence: []`, with the inline comment *"No invariant is reported 'controlled' — the vocabulary has no such value"* | The schema can record a control **gap**; it cannot record a control **discharge** |
| `regulatory_mechanism` nodes | **4**, all runtime/DB: RLS context injection, `audit_log` append-only, gaming-day temporal authority, `loyalty_ledger.idempotency_key` | No node class represents a **process** control — a required review, a preflight, a precedence obligation |
| SIGP / SRL as protocols | **0 nodes.** "SRL" occurs only as an anchor string inside SRM evidence entries | The two protocols whose non-execution caused the hold are absent from the graph in every form |
| Enforcement substrate | **8** pre-commit hooks, **7** CI workflows, **28** scripts | The repo *can* bind controls. SIGP and a general SRL preflight were simply never bound to it |
| Status lifecycle | ADRs: 32 `Accepted`, 9 `Proposed`, 3 `ACCEPTED`, 1 `DRAFT`, 1 literal `Acceptedq`; `docs/70-governance/`: 3 `Proposed`, 2 `Draft`, 1 `Proposed canonical protocol` | Status is free-text prose, not an enum. A non-terminal status carries no age, owner, or expiry |

### 1.1 The forensic case in one paragraph

SIGP §4.1 fires **mandatorily** on the loyalty arc on at least four counts (item 4 loyalty aggregates;
item 7 a new term affecting authority/lifecycle/attribution; item 9 a bounded-context crossing; item 10
two services owning one fact). Its §7.5/§7.2/§7.6/§7.1 passes ask precisely the questions that would have
surfaced SA-1, SA-3, SA-4, SC-1 and E-1; its §8 fracture taxonomy already contains every category the
post-hoc sweep produced. `docs/70-governance/EXEMPLAR_SLICE_DISCIPLINE.md:232` (status **Adopted**)
requires the review to *precede* exemplar selection. None of it ran: the arc froze five rulings and swept
afterwards, and the removal is recorded in the arc's own ledger at
`docs/00-vision/loyalty-canonization/90-status/LEDGER.md:39`. Loyalty was never inducted into the SRL —
the registry holds only SRL-TIA-001 — and `scripts/semantic/srl_intake_lint.py`'s eight hard-fail rules
are all TIA drop vocabulary. Full record and anchors:
`docs/00-vision/loyalty-canonization/90-status/PROTOCOL-COMPLIANCE-CORRECTION-PHASE-6.md`.

### 1.2 Why this is a harness finding and not a loyalty finding

Per direction §15, the test is whether the concept is reusable. These are: **protocol, trigger condition,
required output, enforcing artifact, discharge record, status lifecycle.** None is loyalty-specific.
The measured `bound_evidence: []` on *every* invariant, and ADR-039's discrepancy query written as a SQL
comment and never built as a gate (already recorded in the constitution graph's `control_gaps`), show the
same mechanism operating outside loyalty entirely.

---

## 2. Amendments

**AM-11 — A third plane: governance execution (extends AM-1).** Amendment 01 established two planes:
constitutional (static authority, hand-ratified) and observed (machine-extracted from code, never
authoritative). Neither answers *did a required process run?* The constitutional plane records **what was
decided**; the observed plane records **what the code is**; neither records **what the process owes and
whether it was discharged**. Add a third machine-derived, never-authoritative plane whose facts are:

```text
protocol            (SIGP, SRL admission, EXEMPLAR_SLICE_DISCIPLINE, FEATURE-DEVELOPMENT-GATE)
trigger_condition   (SIGP §4.1 items; SRL Rule 8 "before admission")
required_output     (SIGP §5.1/5.2/5.3; SRL record shape §10)
enforcing_artifact  (hook | CI job | lint rule | test | none)
discharge_record    (the artifact that proves the protocol ran, or its absence)
precedence_edge     (X must precede Y — EXEMPLAR_SLICE_DISCIPLINE:232)
```

Its source is the governance corpus, the filesystem registry layout, and CI/hook config — not `pg_proc`.
AM-1's firewall applies unchanged: it may **propose** that a protocol went undischarged; it may never
block, rule, or edit the constitution.

**AM-12 — Model the control, not only the gap (amends the `control_coverage` vocabulary).** The graph's
own comment states the vocabulary has no value for "controlled". Add the missing axis:

```text
articulated   the control is written down          (today: every invariant)
bound         a named artifact executes it         (today: bound_evidence == [] everywhere)
discharged    it ran for this act, with a record
```

`bound` requires naming an artifact that *runs* — a hook, a CI job, a lint rule, a test. Prose citing an
ADR is `articulated`, never `bound`. This makes the ADR-039 pattern (control articulated in a SQL comment,
never built) and the SIGP pattern (protocol written, never wired) the **same queryable state**, which is
the generalization worth having.

**AM-13 — Governance corpus ingestion is P0, not absent (amends §8).** Direction §8 orders SQL → TS →
bridge → events → tests and tacitly assumes governance is already modeled. 11 of 76 ADRs says otherwise.
Ingest, with provenance per AM-2: ADR id, status, supersession chain; protocol documents with their
trigger conditions and required outputs; registry directories and their admission conventions; SRL and SRM
records. This is the cheapest high-leverage ingestion in the program — the corpus is small (76 + 48 files),
already semi-structured (frontmatter and stable headings), and it is where the reserved vocabulary lives.

**AM-14 — Reserved vocabulary is an extraction problem before it is a retrieval problem (amends the
disposition doc's capability 1 and direction §10).** The hold directive asks first for embedding/vector
retrieval. SA-1 is the test case and it argues for the opposite order: *settled* is reserved by
`docs/80-adrs/ADR-053-financial-system-scope-boundary.md:55`,
`docs/80-adrs/ADR-054-financial-event-propagation-surface-contract.md:29` and
`docs/80-adrs/ADR-058-feature-classification-and-transport-selection.md:400` — **already written down, in
ratified prose, and already the exact mechanism of SRL hard-fail lists.** A governed-term index extracted
from those sources answers *is this word already owned, and by whom?* deterministically, cheaply, and
explainably, and it fails closed. Embeddings remain the right tool for the unknown-unknown case and should
follow, not lead. `DETECTION-AND-TOOLING-EVIDENCE.md`'s own lexical baseline supports this: recall was
complete and **precision** was the failure — a governed-term set is precisely a precision filter.

**AM-15 — Generalize the one gate that works (the cheapest item in the program).** `srl_intake_lint.py@0.1.0`
is a working deterministic preflight whose `HARD_FAIL_RULES` table HF-01…HF-08 is entirely TIA drop
vocabulary. TIA reached `CANONICAL`; loyalty has no SRL record at all. **The measured difference between
the two domains is one executable file.** Reusable shape: the hard-fail rule set becomes per-domain and is
loaded from the SRL record itself, so *admitting a semantic root creates its own gate*. This converts a
control from `articulated` to `bound` (AM-12) and is the natural candidate for AM-18.

**AM-16 — `find_unexecuted_protocol()`, the dual of `find_unimplemented_governance()` (extends §10 and
AM-9).** §10 already proposes surfacing governed claims unsupported by repository reality. The forensic
case runs the other way: a protocol whose **triggers fired** and whose **required outputs do not exist**.

```text
find_unexecuted_protocol(act)
  → protocols whose trigger_condition matches the act
  → their required_output list
  → which outputs exist, which are absent
  → coverage: complete | lower_bound(reasons[])      # AM-5 applies
```

Two sub-cases measured in the corpus, both of which extend AM-9's unresolvable-label query into the
governance kind rather than needing a new one:

- a **claimed Review ID with no registry entry** — `SIGP-003` is cited as an accepted trigger by
  `docs/issues/loyalty-split-brain/LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md:5` while
  `docs/issues/loyalty-split-brain/SYSTEM-CANON-PROPAGATION-REGISTER.yaml:72` still reads `candidate`;
- a **registry that is not mechanically maintained** — SIGP-001 exists byte-identical at two paths, and a
  third protocol artifact (`docs/issues/rating-slip/avg-aggregation-problem/SIGP-AVG-BET-FINDINGS-001.md`,
  *"Draft — pending human sign-off"*) sits outside the registry entirely.

Output is a finding for the governed mutation path. Never a block (AM-1).

**AM-17 — Status is an enum with an age, not a string.** Measured: `Accepted` / `ACCEPTED` / `Acceptedq`
(a typo that survived into a ratified corpus because nothing validates the field); 9 `Proposed` ADRs;
SIGP itself `Proposed canonical protocol` since 2026-05-17 and wired into no gate; SIGP-003 `candidate`;
`temporal_snapshot_rule` `candidate_standard`. Non-terminal status is where authority goes to expire
silently. Add `find_stalled_authority()` — artifacts in a non-terminal status past a horizon with no named
owner. Per AM-2's rule, staleness is **computed** from the artifact's own date, never stored or
hand-maintained.

**AM-18 — The program must ship a binding, not only a detection (amends §16 pass conditions and §19).**
This is the recursion clause, and it is the most important line in this amendment.

SIGP is a well-written, correct diagnostic protocol, exercised twice, that nothing obliged anyone to run —
and it was skipped, on the arc it was most needed for. The program as planned in Amendment 01 §4 delivers
**queries** (WS-C1) proven against an **oracle** (WS-C2). That is the same shape: a correct capability with
no obligation attached. Shipping it unchanged reproduces the failure one abstraction higher, which is
exactly direction §19's drift risk in its governance form.

Therefore the exemplar pass condition should additionally require **at least one control moved from
`articulated` to `bound`**. AM-15 is the proposed candidate: small, already prototyped for one domain, and
its absence is the measured difference between TIA and loyalty. Restating §19's screening question in the
form this evidence produces:

> **Does this capability get run by something other than a human remembering to run it?**

If not, it is a finding-generator, and finding-generators are what failed here.

---

## 3. Effect on the frozen integrity fixture (a finding, not an edit)

`docs/00-vision/agentic-loop/SGSL/30-reference/LOYALTY-PHASE6-INTEGRITY-FIXTURE/INTEGRITY-ORACLE.yaml`
is FROZEN at v1.0.0 (sha256 `aec47575…af4d`): 18 findings in 12 classes, 4 negative controls, must-hit set
SA-1, SA-2, SC-1, SC-2, B2, C-2, N-1. **Every one of them is a semantic or scope finding.** None asserts
"the required SIGP review was never run" or "this domain has no SRL record".

Consequence, stated plainly:

> A harness that scores **100% on the current fixture** would still have let Phase 6 proceed exactly as it
> did, because the fixture tests rediscovery of the *consequences* and never tests detection of the
> *unexecuted control* that allowed them.

Proposal — **not taken here**, and deliberately not an edit to a frozen file: a **second oracle class,
protocol-execution findings**, delivered as a further evidence installment in the manner of installment 1.
Candidate must-hit items, all measured above: SIGP §4.1 triggers fired and no review exists; SIGP-003 never
left `candidate`; the EXEMPLAR_SLICE_DISCIPLINE:232 precedence obligation was inverted; loyalty has no SRL
record while its terms were being frozen; `srl_intake_lint.py` covers one domain.

---

## 4. Human decisions this amendment adds

Amendment 01 §5 lists four. These are additional, and all are genuine authority boundaries.

5. **Ratify the third plane (AM-11)** — accept governance-execution as its own machine-derived,
   never-authoritative plane, or fold its facts into the observed plane. Plane structure is invariant-level.
6. **Accept governance-corpus ingestion as P0 (AM-13)** — this re-orders direction §8, which currently
   starts at SQL.
7. **Accept that the program's definition of done includes one bound control (AM-18)** — this changes the
   deliverable from "the graph can answer" to "one control now runs", and is the only decision here that
   changes program scope rather than ordering.
8. **Decide the fixture's second oracle class (§3)** — add a protocol-execution installment, or record
   explicitly that protocol non-execution is out of the harness's remit.

---

## 5. Non-goals and containment

This amendment does **not**:

- authorize any implementation, extractor, schema change, or package — it is planning input to the same
  single FIB Amendment 01 §3 identifies;
- edit the frozen oracle, any frozen loyalty ruling, or the constitution;
- edit `sgsl/` or `lane2/` (AM-10 carries unchanged);
- resume loyalty Phase 6, which remains on INTEGRITY HOLD;
- decide whether SIGP graduates from `Proposed` to `Adopted` or gets wired into
  `docs/70-governance/FEATURE-DEVELOPMENT-GATE.md` — that is governance's call, already recorded as an
  out-of-arc successor act in the correction note. The harness program may *report* the gap; it may not
  close it by fiat.

---

## 6. Thesis

> **Amendment 01's thesis — expand semantic coverage before expanding coordination machinery — is
> unchanged and correct. This amendment adds its twin: a harness that can see everything and binds nothing
> will be routed around at the point of need, exactly as SIGP was. Coverage makes findings possible;
> binding makes them unavoidable. The loyalty arc is now evidence for both halves.**
