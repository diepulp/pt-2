---
id: ADR-065
title: Observed-vs-Ratified Authority Firewall (Org-Graph Steward)
status: Accepted
date: 2026-08-06
owner: Human (governance rule, FIB §5/§11)
decision_scope: >
  The durable rule that the graph may record RATIFIED OBSERVATIONS of authority sites
  (that several sites exist) without ever asserting a ratified authoritative_site.
  observation_status and authority_status are independent; authoritative_site stays null
  while contested; the Steward exposes authority ambiguity and routes it to a human,
  never resolving it. Reserves "canonical" for durable semantic identity, not current authority.
triggered_by: >
  Feature org-graph-retrofit D-3. The FIB §9 five-state proof presumes a ratified theo
  authoritative-site, but the on-disk loyalty/accrual authority is contested (audit verdict
  requires_architecture_decision; e3 authority_owner=contested). Resolving that by inventing
  an owner would violate the retrofit's own represent-vs-decide firewall.
scope_authority: FIB-org-graph-governance-retrofit.md (ratified 2026-08-12)
scope_authority_note: >
  CORRECTED 2026-08-12 (DA-EXEC-094 VER-1). This field previously read "ratified 2026-08-06."
  No ratification record substantiated that date, and the FIB's own Status block still read
  "Proposed — awaiting human ratification" until 2026-08-12. The actual ratification act is
  dated 2026-08-12 and is recorded in that document's Ratification Record. This ADR therefore
  PREDATES its own scope authority's ratification — recorded plainly rather than smoothed over.
  The ADR's own decision date (2026-08-06) is unchanged; only the claim about the FIB is corrected.
records_decision: D-3 (feature org-graph-retrofit, RFC §6.1)
related:
  - FIB-org-graph-governance-retrofit.md
  - ADR-064  # ruling-schema re-freeze (companion)
  - SPLIT-BRAIN-DIAGNOSIS-loyalty.md  # §5 oracle
---

# ADR-065: Observed-vs-Ratified Authority Firewall (Org-Graph Steward)

## Status

Accepted. Records the durable governance rule resolving D-3 for the org-graph retrofit.

## Context

The retrofit's central risk is **authority capture**: the graph converting evidence that several authority sites exist into a decision about which site *should* prevail. The Loyalty theo/accrual fracture is the exact case — theo is computed/settled across multiple sites, and the loyalty-accrual audit's verdict was `requires_architecture_decision` (no authority ratified). The graph edge `e3` stores `authority_owner: contested`.

The FIB §9 five-state proof presumes a *ratified* theo authoritative-site so it can demonstrate State 4 (a proposed competing author against a ratified site). No such ratification exists on disk. The tempting "fix" — assert an owner so State 4 can be shown — is precisely the forbidden act (FIB §5.3: *assigning* an authority-site where none is ratified; §11: *which organ owns a meaning* is a human decision).

**Terminology (deliberate).** This ADR avoids "canonical author." "Canonical" implies *timeless, universal, context-free* identity and collapses remediation into a binary — canonical vs violation — when real authority is frequently *provisional*, *settlement-only*, *scoped to one bounded context*, *superseded*, or merely an *observed implementation site*. The graph therefore speaks of a **ratified `authoritative_site`** with an explicit `authority_status` and `authority_scope`, and reserves "canonical" for durable *semantic identity* (a meaning's stable identity), never for current architectural authority.

## Decision

A **ratified observation is not a ratified authority decision.** A human may ratify *that multiple authority sites exist* without ratifying *which site holds authority for the meaning*. The graph and Steward observe this firewall:

1. **Two independent dimensions.** `observation_status` (is the *set* of sites a ratified finding?) and `authority_status` (is the *authority* decided?) are separate. `authority_status` carries `ratified | contested | provisional`; supersession is recorded separately by `superseded_by` (a superseded authority is not an active status, mirroring the decision-lifecycle separation). For a contested meaning: `observation_status: ratified`, `authority_status: contested`, `authoritative_site: null`.

2. **Scoped authority when ratified.** When authority *is* ratified, it is recorded with scope and provenance — `authoritative_site`, `authority_scope` (e.g. settlement-only, one-bounded-context, global), `ratified_by`, `effective_from`, `superseded_by` — so a ratified authority is never mistaken for a timeless universal one.

3. **Observed competing sites may be recorded** as ratified investigation findings; the `authoritative_site` is **never invented** by the Steward or inferred from prose or code topology.

4. **Contested authority routes to a human.** When no ratifying artifact resolves the authority, the ruling sets `human_decision_required: true` and routes to `[ADR, investigation]` with **no site named** (the exemplar's real outcome — State 5).

5. **The violation is "bypasses current ratified authority," not "non-canonical."** A finding is tied to an actual ratified decision and its scope: a proposed change that mints/settles a meaning at a new site, against a *ratified* `authoritative_site`, **bypasses current ratified authority** and is routed under that existing authority (not a fresh ADR). This detection is proven only as a **conditional capability**, exercised against an explicitly-ratified *test fixture* — never by asserting the real Loyalty authority is resolved. A fixture's ratified `authoritative_site` must remain fixture-scoped and must never be serialized into the real organism graph.

## Consequences

**Positive.** The graph honestly exposes the split-brain crack and the missing authority decision without repairing constitutional ambiguity itself. Scoped, status-bearing authority avoids the over-rigid canonical/violation binary while *preserving* the split-brain protection. The invariant is: **at most one active ratified `authoritative_site` exists for a given `(meaning, authority_scope)` pair.** This preserves single-authority protection without forcing one global authority across intentionally-partitioned scopes (e.g. estimate authority vs settlement authority vs reporting authority) — and each ratified authority's provisionality and scope stay visible and revisable.

**Negative / cost.** The exemplar cannot demonstrate State 4 concretely against real Loyalty data until a human ratifies a theo authoritative-site; State 4 is proven as a conditional rule only. This is accepted: an invented authority would be worse than a deferred one.

**Boundary preserved.** Authority capture (the dominant SEC-note threat, T1) is contained by construction: the firewall makes authority-assignment structurally impossible for the Steward. Any future ratification of the authoritative site is a separate human act (a new ADR), not a graph inference.

## Non-Goals

- Not assigning, adjudicating, or ranking the competing theo authority sites.
- Not defining the field schemas or emission mechanics (EXEC-SPEC content).
- Not resolving whether the loyalty-accrual audit finding constitutes ratification of an authority — it does not; it ratifies observed sites only.
