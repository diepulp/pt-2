# PRD-094 Human Efficacy Review — WS8 (terminal gate)

**Workstream:** EXEC-094 WS8 — Human Efficacy Review
**Gate:** `decision-approved` — human, **TERMINAL**
**Artifact under review:** `40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml`
**Companion:** `90-status/PRD-094-reconciliation-record.md` (WS7)
**Date prepared:** 2026-08-12
**Oracles:** `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 (pinned `466eaa2e…`) · `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 (pinned `43c9a4e4…`)

> **SIGNED 2026-08-13 — gate GRANTED.** See §6. All six asks confirmed; the arc stops.
> §1–§5 are the evidence the signature rests on, not the approval itself.

---

## 0. How this record was produced

Every row below was **re-derived from source at this gate**, not copied from the
checkpoint or from WS7's own reconciliation record. A terminal gate that trusts the
report it is reviewing verifies nothing — and this arc exists precisely to detect that
failure mode. The verification script deliberately does not read
`PRD-094-reconciliation-record.md`.

One check in that script failed on first run and was **wrong itself**: it probed for the
sibling-hazard ids as substrings of `admitted_scope`, and they *are* there — inside the
clause that refuses them ("are recorded as observations, not admitted as scope"). A
substring probe cannot distinguish admission from explicit refusal. That is the identical
failure mode WS5 found in its own first draft of C2.5, where the word "Accepted" matched
inside ADR-039's condition *forbidding* Accepted. Replaced with a structural assertion
(siblings live in `observed_sibling_hazards`; containment rule 6 forbids promoting them).
Recorded here rather than quietly repaired.

**Result: 28/28 terminal-gate checks GREEN.**

---

## 1. AC-5 predicates — the mechanical substrate

The four predicates are ultimately a **human** read against the oracles. What follows is
only the mechanically-decidable limb; §5 states what remains yours.

### (a) Admits only the theo/accrual exemplar — substrate GREEN

| check | result |
|---|---|
| `admitted_scope` names `e3` / `meaning-accrual-basis` only | pass |
| `explicit_exclusions` = 4 declared slices | pass — `[player360-dashboard-service, deferred-issuance, deferred-liability, deferred-balance-projection]` |
| Sibling hazards `[e7, e10, e13, e17, e18]` in the **observation** channel | pass |
| Containment rule forbids promoting siblings to prerequisites | pass (rule 6 of 7) |

### (b) Reports RCA §7 gaps per-invariant; claims no invariant controlled — substrate GREEN

| invariant | control_gaps | bound_evidence |
|---|---|---|
| `inv-one-theo-authority` | 2 | 0 |
| `inv-durable-close-to-accrual-obligation` | 4 | 0 |
| `inv-ledger-balance-conservation` | 2 | 1 |

Tokens `controlled` / `satisfied` do not occur anywhere in the ruling — structural, not
disciplinary: the frozen contract has no such member to emit (SEC T2, false-control
recursion). Every `gap_source` cites the ratified RCA by path + anchor.

### (c) ADR-039 bound with the implemented/bypassed split — substrate GREEN

`lifecycle: approved_conditional`, `lifecycle_verbatim: "Approved (conditional — see
Approval Conditions)"`. Two posture elements at **distinct** evidence paths, both `.sql`
migrations that resolve on disk, neither of them the ADR (DA VER-5 — an ADR proves a
decision, never that code implements it).

> **AC-1 correction carried into this gate.** PRD-094 AC-1 as drafted says `accepted`.
> ADR-039's own Approval Condition 3 bars advancement to Accepted until SRM registration
> completes, so `accepted` would assert a status the source withholds from itself. This
> is now enforced in **code**, not merely on the record: WS6 negative fixture
> `02-rounded-up-lifecycle.yaml` fires `[C2.5] lifecycle 'accepted' ROUNDED UP`.
> **Ask 3 below asks you to confirm the supersession.**

### (d) Contested authority routed to a human, no site named — substrate GREEN

`authority_status: contested` · `authoritative_site: null` · `ratified_by: null` ·
`observation_status: ratified` · `human_decision_required: true` · 3 independent
mechanical triggers · 2 competing sites recorded, neither ranked · `next_artifact: [ADR]`,
single member, agreeing with `required_sdlc_artifact`, **no site named**.

---

## 2. SEC mandatory triggers

| control | posture | named enforcement site (verified this gate) |
|---|---|---|
| **C2** | enforced, `fail_closed` | `validate_governance.py` — five predicates: `_check_authority_citation` (C2.1 present / C2.2 resolves / C2.3 allowed type), `_check_code_evidence_citation` (code is a separate species), `check_lifecycle_normalization` (C2.5). C2.4 is human — see §3. |
| **C5** | enforced | `validate_governance.py` is the single named owner. AC-4 cardinality lives **only** here — two enforcement sites for one invariant would reproduce `inv-one-theo-authority`'s own failure mode inside the harness built to detect it (DEC-094-2). |
| **C6** | enforced, `fail_closed` | `check_c6_digests` — 4 digests recomputed independently and matching: `ruling_schema_sha 06bfbfb5` (the exact blob WS3 ratified), `oracle_rca 466eaa2e`, `oracle_base 43c9a4e4`, `graph_artifact 3276334b`. |
| **C9** | enforced, `fail_closed` (mechanical limb) | `check_c9_oracles` — pin integrity. The **intent** limb is human; see §3. |
| **C8** | **DEFERRED on the record — NOT satisfied, NOT to be configured** | SEC-NOTE Disposition Amendment 1 (human, 2026-08-12). Re-run at this gate: see §2.1. |

### 2.1 C8 re-run at this gate

`check_constitutional_change_control.py` → **exit 0, GREEN — deferral holds.**

State as found, verified rather than configured: branch protection `not_protected`;
CODEOWNERS does not cover the three constitutional paths and names a placeholder team.
**This is the intended state.** Configuring it would manufacture the appearance of
independent review — an anti-requirement under Amendment 1.

Revisit triggers:

| trigger | status |
|---|---|
| `second_human_contributor` | not fired — 1 collaborator |
| `autonomous_merge_capability` | not fired — no auto-merge policy, no agent holds merge authority |
| `steward_gates_production_materially` | **indeterminate — judgment call, routed to you (Ask 4)** |
| `governance_beyond_exemplar` | **indeterminate — judgment call, routed to you (Ask 4)** |

The script does not pretend to settle the last two. It surfaces them, which is why they
appear as an explicit ask rather than as a green row.

### 2.2 Precondition ratifications re-verified on disk

- **FIB** — Ratification record present, Vladimir Ivanov, 2026-08-12; the 2026-07-29
  "awaiting ratification" line marked superseded. Prior-claim reconciliation recorded: the
  unsubstantiated "ratified 2026-08-06" in ADR-064/ADR-065 frontmatter was corrected, and
  the fact that both ADRs **predate** their own scope authority's ratification is stated
  plainly rather than smoothed over.
- **RCA** — Ratification Record present, 2026-08-12, bounded to **observations** per
  ADR-065. This bound is load-bearing: WS1's hardcoded `observation_status: ratified` on
  the real `e3` edge is truthful only under the observation-scoped reading.

---

## 3. Obligations carried to this gate (not discharged by the build)

**Nine C2.4 semantic-support obligations**, spanning **eight** distinct citations. C2.4
asks whether a cited section actually *supports* the normalized claim — never mechanically
establishable, and deliberately routed to `review_obligations` rather than firing
`human_decision_required`, which would silently undo ADR-064 item 3's narrowing and let an
unprovable predicate read as proven.

| # | field | citation to confirm |
|---|---|---|
| 1 | `governed_by[0]` | `ADR-039#§D3 — computed_theo_cents Materialized at Slip Close` |
| 2 | `decision_binding.lifecycle_source` | `ADR-039#L4 (frontmatter status); Approval Conditions item 3` |
| 3–4 | `implementation_posture[0..1].observed_by` | `RCA#§4 / Appendix — evidence provenance` |
| 5 | `control_coverage[inv-one-theo-authority].gap_source` | `RCA#§7 — items 1, 2` |
| 6 | `control_coverage[inv-durable-close-to-accrual-obligation].gap_source` | `RCA#§7 — items 1, 2, 3` |
| 7 | `control_coverage[inv-ledger-balance-conservation].gap_source` | `RCA#§5 substrate / §7 items 1, 2` |
| 8 | `control_coverage[inv-ledger-balance-conservation].bound_evidence[0]` | `RCA#Appendix — Baseline (append-only ledger RLS, 20251213003000:224-236)` |
| 9 | `authority_site.provenance` | `RCA#§5 root cause / §7 missing-control class` |

**Plus one C9 oracle-intent obligation.** The digests prove the two oracle documents are
*unchanged*; they cannot prove they are the *intended* revisions. Counted as standing, not
satisfied — `validate_ruling_governance` on the final ruling body returns
**0 errors / 0 human triggers / 1 review obligation**, and that one is this.

These may be **discharged** (you confirm the readings) or **carried** (recorded as open).
Either is a valid outcome; silently treating them as satisfied is not.

---

## 4. Regression surface at the terminal gate

| harness | result |
|---|---|
| `validate_graph.py` | GREEN — 17 organs / 22 edges / 8 fractures |
| `validate_governance.py` | GREEN — 0 errors / 0 human triggers / 9 review obligations |
| `test_validate_regression.py` | GREEN |
| `run_golden.py` | GREEN — 12/12 |
| `test_governance_binding.py` | GREEN — 8/8 |
| `test_steward_report.py` | GREEN — 7/7 |
| `steward_report.py` | exit 0, byte-stable |
| WS8 terminal-gate verification | GREEN — 28/28 |

`run_golden 12/12` and `test_steward_report 7/7` are canonical as of 2026-08-12 per human
ruling WS6-R2; the earlier 11/11 and 6/6 are superseded and are not regression signals.

**The graph was not mutated.** No `graph_delta`, no sidecar write, no uncommitted change to
`D3LT-ORGANISM-GRAPH-v0.yaml`.

---

## 5. What this gate asks of you

1. **Confirm 4/4 AC-5 predicates** against RCA §5/§7 and diagnosis §5. §1 gives the
   mechanical substrate; the match to the oracles is yours.
2. **Confirm the ADR-065:67 citation reading** — that "Any future ratification of the
   authoritative site is a separate human act (a new ADR), not a graph inference" supports
   the ADR route, and that §4 was correctly **not** leaned on (§4 names the permitted set
   and declines to select; Non-Goals disclaims resolving what counts as ratification).
   This is the C2.4 predicate in its most load-bearing instance.
3. **Confirm the AC-1 lifecycle correction** — `approved_conditional` supersedes the PRD's
   drafted `accepted`.
4. **Re-affirm C8 deferred-on-record** explicitly here rather than inheriting it silently
   from WS0 — including a judgment on the two `indeterminate` revisit triggers in §2.1
   (does the Steward materially gate production? has governance expanded beyond the
   exemplar?). Both readings are currently "no"; the script will not assert that for you.
5. **Discharge or carry** the 9 C2.4 obligations + the C9 oracle-intent obligation (§3).
6. **Confirm the arc STOPS.** Any further capability — multi-fracture, general governance
   validator, CI gate, drift detection — is FIB §13-gated and needs a new ratified
   directive. Containment rule 7 of the ruling forbids treating this ruling as licence to
   open one.

**On the route:** `ADR` was the worker's own selection from the mechanically-derived set
`[ADR, investigation]`. `investigation` was genuinely live — two invariants carry control
gaps with zero bound evidence — and would have been a valid pass. If you disagree with the
selection, that is a **judgment disagreement to record, not a build defect**.

---

## 6. Decision

**Status: ACCEPTED — terminal gate GRANTED.**

```
Decision      : ACCEPT
Decided by    : Vladimir Ivanov — human, sole maintainer
Date          : 2026-08-13
Ask 1  AC-5 4/4                             : CONFIRMED
Ask 2  ADR-065:67 reading                   : CONFIRMED
Ask 3  AC-1 lifecycle supersession          : CONFIRMED
Ask 4  C8 re-affirmed + 2 judgment triggers : CONFIRMED — deferred-on-record;
                                              both indeterminate triggers read NOT FIRED
Ask 5  C2.4 x9 + C9 intent                  : DISCHARGED
Ask 6  Arc stops (FIB §13 gate closed)      : CONFIRMED
Notes         : All six asks confirmed without exception or reservation.
```

### 6.1 What this signature does and does not do

**Does.** Accepts the exemplar ruling against RCA §5/§7 and diagnosis §5 on all four AC-5
predicates. Confirms C2/C5/C6/C9 enforced by this build. Re-affirms C8 **deferred on the
record** — not satisfied, and not to be configured — with the two judgment-call revisit
triggers read as *not fired*. Discharges the nine C2.4 semantic-support obligations and the
C9 oracle-intent obligation. Supersedes PRD-094 AC-1's drafted `accepted` in favour of
`approved_conditional`.

**Does not.** Assign, adjudicate, or rank a theo authority site. `authority_status` remains
`contested`, `authoritative_site` remains `null`, and this signature is not a ratification
of either. That act would be a new ADR (ADR-065:67) and this gate is not it. Nor does it
license expansion: containment rule 7 stands, and any further capability — multi-fracture
scope, a general governance validator, a CI gate, drift detection — is **FIB §13-gated and
requires a new ratified directive.**

**Date discipline.** The record was prepared 2026-08-12; the signing act occurred
2026-08-13 and is dated to the act, not back-dated to match the preparation. This follows
the precedent set when the FIB's unsubstantiated "ratified 2026-08-06" claim was corrected
to its actual act date — in this arc, a date is a claim about an event, and it is recorded
plainly rather than smoothed.

### 6.2 Arc terminus

**EXEC-094 is COMPLETE.** All **nine** workstreams delivered; all nine gates passed
(WS0 · WS1 · WS2 · WS3 · WS4 · WS5 · WS6 · WS7 · WS8). The org-graph governance-control-plane
retrofit exemplar (v0) **ENDS HERE.**
