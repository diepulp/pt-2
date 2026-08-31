# PRD-094 / EXEC-094 — Milestone Precis

**Org-Graph Governance-Control-Plane Retrofit — theo/accrual exemplar (v0)**
Closed 2026-08-13 · branch `feat/org-graph` · 11 commits, 41 files, +9,084/−29 · terminus `0fcabfde`

---

## What it was

The first program admitted through the base arc's FIB §16 expansion gate. It retrofits a **governance control plane** onto the D3LT organism graph and proves it against exactly one real fracture: the RS→Loyalty theo/accrual split-brain on edge `e3`.

The thesis under test: *governance facts must be looked up from ratified findings — never inferred from prose, code topology, or the system's own convenience.*

## What shipped

|                           |                                                                                                                                                         |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Workstreams / gates**   | 9 / 9 — four of them human acts (WS0 preconditions, WS3 re-freeze, WS7 artifact review, WS8 efficacy)                                                   |
| **Constitutional change** | `steward_ruling` contract re-frozen v0.0 → **v0.1.0**; required fields 20 → 31                                                                          |
| **New enforcement**       | `validate_governance.py` — sole named owner of C2/C5/C6/C9, scope-bound in code to `e3` alone                                                           |
| **Proof surface**         | 7 fixtures (5 negative, each rejected for its *own* reason within `max_errors: 1`), 8 governance checks, 9 mutation probes confirming every check bites |
| **Standing regression**   | 17/22/8 · 0 err/0 trig/9 review · 12/12 golden · 8/8 · 7/7                                                                                              |

## The outcome — a deliberate non-resolution

The exemplar ends with the fracture **undecided and honestly labeled**: `authority_status: contested`, `authoritative_site: null`, routed to a human via three independent mechanical triggers, with two competing sites recorded and **neither ranked**. The route selected was `ADR`; `investigation` was genuinely live and is recorded as a valid alternative pass.

The terminal signature accepts the *ruling*. It does not ratify an authority site — that remains a separate future human act (ADR-065:67).

## Governance decisions that now stand

- **C8 deferred on the record, never satisfied** — and configuring branch protection or CODEOWNERS is now an **anti-requirement**: with one maintainer it routes review to the change's own author and manufactures the appearance of independence. Reverts to `fail_closed` on any of four revisit triggers; two of them are reported `indeterminate` by design and routed to a human rather than asserted.
- **FIB + RCA ratified 2026-08-12**, the RCA bounded to *observations* per ADR-065. Two ADRs had claimed a ratification date nothing substantiated; the act was dated honestly and both now record that they predate their own scope authority.
- **AC-1 superseded** — ADR-039's lifecycle is `approved_conditional`, not `accepted`, because its own Approval Condition 3 withholds that status from itself. Now enforced in code, not just on the record.

## Defects the build caught in itself

Three, all found by adversarial probing rather than by review:

1. **FIND-094-C** (WS5, its own first draft) — a substring check passed a rounded-up `accepted` because the word occurs inside the clause *forbidding* it.
2. **FIND-094-C proper** (WS6) — two coupled latent defects on the lawful-lift path, invisible because the real exemplar is null and the check returned early. The first genuinely ratified authority would have been rejected.
3. **The same trap again at WS8** — in my own terminal verification script, probing sibling-hazard ids inside the clause refusing them.

## Where it stops

Hard. Containment rule 7 forbids treating this ruling as licence to expand. Multi-fracture scope, a general governance validator, a CI gate, drift detection — all **FIB §13-gated**, all requiring a new ratified directive. Not a continuation of this build.

---

`★ Insight ─────────────────────────────────────`
**The substring trap recurred at all three layers** — in the validator, in the fixture that tests the validator, and in the script auditing both. That is the milestone's most transferable finding: a presence probe is almost never a semantic check, because the string you search for tends to appear in the sentence prohibiting the thing you're testing for. Budget an adversarial probe for the verifier, not only for the verified.

**Sequencing produced a proof for free.** Because the contract re-freeze (WS3) landed *before* the generator upgrade (WS4), `steward_report.py` genuinely exited 1 and emitted nothing during the gap — an unstaged demonstration that an un-upgraded producer meeting an upgraded contract yields *no artifact* rather than an ungoverned one. Stronger than any fixture, and reusable: change the contract first.
`─────────────────────────────────────────────────`

Want this dropped into `90-status/` as a committed milestone record, or is the summary here enough? (`post-phase-insights.md` is also still untracked if you want it in the same commit.)