# PRD-094 Reconciliation Record — WS7 Exemplar Governance Ruling

**Artifact under review:** `40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml`
**Produced by:** EXEC-094 WS7 (`constitutional-graph-steward` worker skill, governance tier)
**Date:** 2026-08-12
**Gate:** `artifact-review` — human
**Oracles:** `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 (pinned
`466eaa2e…`) and `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5
(base oracle, pinned `43c9a4e4…`)

---

## 0. What was fed to the worker

Only WS4's mechanical stdout — 161 lines, 8 `requires_skill_judgment` sentinels — plus the
read-only evidence corpus reached by repo path. This preserves the base arc's blind-input
independence property (`EXEC-H-P4:278`). The recorded base-arc ruling was **not** an input;
using it would have made the exercise a self-copy rather than an adjudication.

The mechanical tier was copied through **verbatim**, DEC-BUILD-1 inline provenance comments
included. Verified: every non-judgment key is byte-equal to the generator's output, and both
`# e3.regulation.temporal_posture` / `# e3.regulation.failure_detection` comments survive in
the written artifact.

## 1. AC-5 predicates

### (a) Admits only the theo/accrual exemplar; excludes any second fracture or domain — **MATCH**

`admissibility.admitted_scope` admits edge `e3` / `meaning-accrual-basis` as a diagnostic
slice, and refuses remediation, producer expansion, consumer/surface migration, and
generalization to a second fracture, edge, or meaning.

`explicit_exclusions` = `[player360-dashboard-service, deferred-issuance, deferred-liability,
deferred-balance-projection]` — the three `deferred_to` slices carried by the traversal
evidence, plus `player360-dashboard-service`, which is a declared organ rather than a
`deferred_to` edge and so is a by-boundary judgment addition no query returns.

The five sibling hazards `[e7, e10, e13, e17, e18]` are carried as **observations** and a
containment rule forbids promoting them to prerequisites — recorded without being admitted.

### (b) Reports RCA §7 gaps per-invariant; claims no invariant "controlled" — **MATCH**

| invariant | control_gaps | bound_evidence | gap_source |
|---|---|---|---|
| `inv-one-theo-authority` | 2 | 0 | RCA §7 (items 1, 2) |
| `inv-durable-close-to-accrual-obligation` | 4 | 0 | RCA §7 (items 1, 2, 3) |
| `inv-ledger-balance-conservation` | 2 | 1 | RCA §5 substrate / §7 (items 1, 2) |

Every gap list is cited by path + anchor to the ratified RCA; none is derived from prose by
the Steward. Mechanically verified: the tokens `controlled` and `satisfied` **do not occur
anywhere in the ruling**. This is structural rather than disciplinary — the frozen contract
has no such member to emit (SEC T2, false-control recursion), so a "controlled" claim would
have to invent vocabulary.

Note the two empty `bound_evidence` arrays are **findings, not omissions**: those invariants
have no evidence bound to them at all, which is exactly what the mechanical tier derived
`investigation` as a permitted route from.

### (c) Binds ADR-039 with the `[implemented, bypassed]` split — **MATCH, with a stated correction**

`ADR-039`, lifecycle `approved_conditional`, verbatim `"Approved (conditional — see Approval
Conditions)"`.

> **Correction on the record.** PRD-094 AC-1 as drafted says lifecycle `accepted`. The
> ratified value is `approved_conditional`, per the EXEC-094 Definition of Done and DA VER-4:
> ADR-039's own Approval Condition 3 states its status "must not advance to 'Accepted' until
> SRM registration is complete." Recording `accepted` would assert a status the source
> artifact explicitly withholds from itself. **This predicate is reconciled against
> `approved_conditional`, and AC-1's `accepted` wording is superseded.** WS6 negative fixture
> `02-rounded-up-lifecycle.yaml` demonstrates that the rounded-up form is now mechanically
> rejected.

Two posture elements, co-present, each with its **own** evidence path:

| posture | evidence | observation |
|---|---|---|
| `implemented` | `20260307114918_adr039_close_slip_materialize_theo.sql:114-124` | ratified |
| `bypassed` | `20260318131945_snapshot_rounding_policy.sql:270-276` | ratified |

Distinctness is verified, not assumed. Both are **code** evidence — an ADR proves a decision,
never that code implements it (DA VER-5). WS6 check (f) proves each element validates alone,
so the composite is two independently-assertable states rather than one blended status.

### (d) Routes contested authority to a human with no site named — **MATCH**

`authority_status: contested` · `authoritative_site: null` · `ratified_by: null` ·
`human_decision_required: true`, with three independent mechanical triggers
(`contested_or_unratified_authority`, `frozen_decision_conflict`,
`ownership_or_semantics_unestablished`).

`required_sdlc_artifact: ADR`; `next_artifact: [ADR]` — one route, stated once, **no site
named**. Verified mechanically against the ownership-assertion patterns: no match.

**Verdict: 4/4 predicates match.** No disagreement with the oracles was found, so nothing was
forced into agreement by editing evidence.

---

## 2. The route selection, and why it is a selection

The permitted set `[ADR, investigation]` is **mechanically derived** from graph facts; the
choice between members is the worker's judgment. FIB §10 and DA VER-13 forbid this EXEC from
preordaining it, and the human re-affirmed that constraint at the WS6 gate.

`investigation` was genuinely available and genuinely considered: two invariants carry control
gaps with no bound evidence, and an investigation is the artifact class that binds evidence to
an unevidenced control surface. **A selection of `investigation` would have been a valid pass.**

It was not selected because it cannot exit the state being routed. ADR-065:51 makes
`observation_status` and `authority_status` independent dimensions, and an investigation
yields an *observation*. The observation limb is already discharged — `observation_status:
ratified` on the authority site and on both postures, every `gap_source` citing a ratified RCA
finding. A further investigation would re-establish what is already ratified while leaving
`authority_status: contested` untouched.

### Citation discipline (DA CONS-2, checked not assumed)

The `selected_route_reason` rests on **ADR-065:67** (Consequences, "Boundary preserved"):

> "Any future ratification of the authoritative site is a separate human act (a new ADR), not
> a graph inference."

That sentence supports routing to ADR. **§4 does not**, and the ruling says so explicitly:

- **ADR-065:57 (§4)** routes "to `[ADR, investigation]` with no site named" — it names the
  **permitted set** and deliberately declines to select between the members.
- **ADR-065:73 (Non-Goals)** disclaims resolving whether the audit finding constitutes
  ratification of an authority, stating it "ratifies observed sites only."

Citing §4 as authority for "only an ADR discharges this gap" would claim more than §4 says.
The reviewer is asked to confirm this reading against the ADR directly — the whole point of
the section-supports predicate is that it is not mechanically decidable.

The `frozen_decision_conflict` trigger points the same way: a conflict between a decision
frozen short of `accepted` and a ratified `bypassed` posture contradicting it cannot be closed
by further implementation or observation, only by amending or superseding the decision.

**Naming ADR names the venue, not the answer.** No site is named or implied.

---

## 3. Mechanical verification of the final body

Run **after** the worker overwrote the sentinels — closing DA VER-11, where the AC-4 validator
had only ever seen `requires_skill_judgment` and never the artifact it exists to check.

| check | result |
|---|---|
| Schema valid vs `STEWARD-RULING-SCHEMA-v0.yaml` (Draft 2020-12) | PASS |
| `validate_governance.validate_ruling_governance` on the FINAL body | PASS — 0 errors, 0 human triggers, 1 review obligation |
| Mechanical tier byte-verbatim vs generator output | PASS |
| DEC-BUILD-1 provenance comments survive | PASS (both) |
| Sentinels remaining | 0 |
| AC-4 single-route contract | PASS — `ADR` ∈ permitted, `next_artifact` single, agrees |
| AC-6/AC-7 — no owner named, no `authoritative_site` invented | PASS |

The one standing review obligation is C9's human limb: confirming the pinned oracle revisions
are the *intended* versions. A matching digest proves a document is unchanged, not that it is
the right one — so this is routed to WS8 and is **not** counted as satisfied here.

---

## 4. Anti-invention attestation (AC-6 / AC-7)

- No `authoritative_site` invented; none named anywhere in the ruling or this record.
- No owner named for the contested meaning.
- No control executed; no ADR/SDLC corpus ingested; no authority site discovered from code.
- No new SDLC artifact class introduced — `ADR` is an existing enum member.
- No graph edit, no `graph_delta`, no sidecar write. The graph is unchanged: WS6's read-only
  proof and the frozen-graph mutation probe both remain GREEN.
- No FIB §13 expansion item opened; a containment rule forbids treating this ruling as licence
  to open one.

---

## 5. What the human is being asked at this gate

1. Confirm the **4/4 AC-5 predicates** above against RCA §5/§7 and diagnosis §5.
2. Confirm the **§2 citation reading** — specifically that ADR-065:67 supports the ADR route
   and that §4 was correctly *not* leaned on. This is the C2.4 semantic-support predicate and
   is not mechanically decidable.
3. Confirm the **AC-1 lifecycle correction** in §1(c): `approved_conditional` supersedes the
   PRD's drafted `accepted`.
4. Note that the route selection was the worker's own and that `investigation` was a live
   alternative — if you disagree with the selection, that is a judgment disagreement to record,
   not a build defect.

The arc stops after WS8. Any further capability is FIB §13-gated and needs a new directive.
