## Status: the Loyalty exemplar (RS→Loyalty accrual, edge `e3`)

**Yes — the retrofit produced one new terminal output**, and it's a different *kind* of ruling than what existed before.

|                   | Base arc (2026-07-09)                          | Post-retrofit (EXEC-094, 2026-08-13)                                                     |
| ----------------- | ---------------------------------------------- | ---------------------------------------------------------------------------------------- |
| File              | `steward-ruling-loyalty-accrual-final-v0.yaml` | `steward-ruling-loyalty-accrual-governance-v0.yaml`                                      |
| Contract          | v0.0 (20 required fields)                      | **v0.1.0** (31 required fields)                                                          |
| Question answered | "Should this proposed change be admitted?"     | "Is this already-diagnosed seam actually *controlled*, or does it just look controlled?" |
| Verdict           | `admit_with_containment`                       | `admit_with_containment` (same decision class, new evidence)                             |

I read the live file directly rather than trust the base-arc example — the two examples predate the re-freeze and don't validate against the current contract, which is exactly the trap the skill's vocabulary reference warns about.

The governance ruling adds facts the admission ruling never had: it names ADR-039 as the governing decision and reads its *real* lifecycle (`approved_conditional`, not `accepted` — the ADR's own Approval Condition withholds full acceptance), then checks implementation posture per site — `rpc_close_rating_slip` is `implemented`, `mint_points_rpc` is `bypassed` (it recomputes theo from the snapshot instead of consuming the materialized value). Three per-invariant `control_gaps` blocks are recorded with **empty `bound_evidence`** — meaning the controls the RCA called for (single theo owner, close-and-accrue as one obligation, ledger-conservation enforcement) don't exist in code yet, only in prose.

## Did remediation happen? No — and the ruling is explicit that it can't.

`admissibility.admitted_scope` says outright: *"Admits the governance binding on this one edge and this one ruling about it. Admits **no remediation** of the fracture..."* This was never meant to fix anything — it was meant to prove the governance layer can tell the difference between "we agree it's broken" (`observation_status: ratified`) and "we decided who's right" (`authority_status: contested`, `authoritative_site: null`). Those two stayed deliberately unequal the whole way through (ADR-065's observed-vs-ratified firewall).

I checked `docs/80-adrs/` for anything post-dating EXEC-094 that names an authority for `meaning-accrual-basis` — nothing exists. The two ADRs this arc produced (ADR-064, ADR-065) govern the *ruling schema* and the *firewall rule*, not the accrual seam itself.

## How to proceed

The ruling already computed the answer to "what artifact comes next," and it's not something I can pick for you:

- **`permitted_sdlc_routes: [ADR, investigation]`** — mechanically derived from the graph.
- **`required_sdlc_artifact / next_artifact: ADR`** — the ruling's own judgment call, reasoned in `selected_route_reason`: an investigation would just re-observe what's already `ratified`; only an ADR can discharge a `frozen_decision_conflict` (ADR-039 held short of `accepted` while a ratified `bypassed` posture contradicts it in practice).
- **`human_decision_reason`** is unambiguous: *which site holds authority* is a constitutional-identity question. Per FIB §15 and ADR-065:55, the Steward — and I — never invent or infer that site.

So the concrete next step is: **a human authors an ADR** that either (a) ratifies one of the two observed sites — `rpc_close_rating_slip` (materializes at close) or `mint_points_rpc` (recomputes from snapshot) — as authoritative for the theo/accrual basis, or (b) supersedes ADR-039 with a design that resolves the conflict outright. That ADR is the thing that would let a *future* steward ruling move `authority_status` from `contested` to `ratified`.

While that's pending, six `containment` clauses in the ruling bound what not to do meanwhile — the two most load-bearing: don't connect any new consumer to `loyalty_outbox` until the envelope is canonical, and don't introduce a third balance representation. I'd flag those to anyone touching this seam before the ADR lands.

**What is explicitly not the next step:** widening the governance validator to a second fracture, adding a CI gate, or drift detection. All of that sits behind the *live* **FIB §13** gate and needs its own ratified directive — containment rule 7 forbids treating this ruling as license to open it.

`★ Insight ─────────────────────────────────────`
The reason this couldn't have gone differently: `observation_status` and `authority_status` are tracked as **independent fields**, not one collapsed "is it settled" boolean (ADR-065). That's what lets the ruling honestly say "we have ratified evidence of two competing implementations" *and* "authority is still contested" in the same document without contradiction — most systems conflate "we agree there's a bug" with "we picked the fix," which is precisely the crack split-brains survive in.
`─────────────────────────────────────────────────`

Two side notes from what I found while grounding this: `PRD-094-PRECIS.md` and `LEARNING-NOTE-steward-agency-post-PRD-094.md` (the docs `git status` shows as untracked) are the retrospective record of exactly what I just summarized — they're still uncommitted, same as the prior arc's deliverables. If you want, I can stage and commit those alongside `post-phase-insights.md` so the milestone record isn't sitting only in the worktree. And if you want to actually start the ADR, that's `lead-architect` territory (or a human decision outright) — I can route you there, but naming the site isn't something I or that skill should do unilaterally per the FIB §15 boundary.