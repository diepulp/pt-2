I'll explain the Constitutional Graph Steward concept, grounded in what's actually built (Phases 0-4, gate-passed) and what EXEC-094 is retrofitting onto it.

## The Core Problem It Solves

PT-2's split-brain investigations (loyalty accrual being the proven case) kept finding the same shape of failure: a fact gets computed in two places, decisions about who owns it get made informally or never, and by the time someone notices, nobody can answer basic questions like "was this control actually implemented, or just decided and then quietly bypassed?" The RCA on loyalty accrual (`LOYALTY-DECAY-GENEALOGY-RCA.md`) found exactly this — an architectural decision (ADR-039) that was *implemented* on one path but *bypassed* on another, with no machine-checkable record connecting the decision to its enforcement.

## The Organism Model

The Steward treats the codebase's bounded contexts as a **graph, not a document pile**: each SRM bounded context is an "organ," each cross-context dependency is a "relationship," each canonical fact has exactly one authoring organ. This isn't decorative — it's what lets a script traverse "which organs touch this meaning" instead of a human grepping across ADRs, SRM, and code by hand.

Two layers stay strictly separated:
- **Constitution** (Git-versioned YAML) — static, human-ratified authority
- **Graph engine** (Python/NetworkX) — dynamic, read-only query surface over it

The invariant that's never allowed to blur: *the constitution is static authority, the graph is dynamic access, the Steward is a consumer/reasoner, and no agent owns organism identity.* If a change would let the graph itself become authoritative (i.e., editable in a way that changes what's "true"), that's an architecture violation, not a feature.

## What the Steward Actually Does (Phase 4, already shipped)

Given a request like "stabilize loyalty accrual," `steward_report.py` traverses the graph and emits a **ruling** with two tiers:
- **Mechanical tier** — concrete, graph-sourced facts (affected organs, known fractures, invariants) that the script computes directly, never invents
- **Judgment tier** — fields like `admissibility.decision` that a reasoning skill (the `constitutional-graph-steward` worker) fills in, and that route to a human when authorship is contested

The accepted v0 ruling correctly admitted only the accrual exemplar, excluded adjacent areas (Player 360, issuance, liability), and — critically — refused to invent an owner for the contested fact, instead routing to a human decision.

## What EXEC-094 Adds

Phase 4 proved the Steward can reason about *anatomy* (who touches what). EXEC-094 is extending it to reason about **governance** — the chain `ownership → decision → invariant → required control → evidence → SDLC gate` — for that same one fracture (edge `e3`, the theo/accrual split). Concretely it:

1. Binds ADR-039's decision to the edge, with **separately-evidenced** `implemented` and `bypassed` postures (this is the mechanism that makes "decided but not enforced" a queryable fact instead of tribal knowledge)
2. Adds a fail-closed **governance validator** so a claimed control can't be reported "satisfied" without a resolvable, ratified evidence path
3. Produces one ruling that says, mechanically and honestly: this decision exists, it's partially bypassed, authority over the fact is contested, and the only route that can resolve contested authority is a new ADR — not more investigation, not auto-assigning an owner

`★ Insight ─────────────────────────────────────`
1. **The "sentinel" pattern is the load-bearing idea.** Fields like `required_sdlc_artifact` are literally emitted as a placeholder string (`requires_skill_judgment`) by the mechanical script, then overwritten by a *separate* reasoning pass. This physically prevents a deterministic script from quietly making a judgment call it has no authority to make — the two tiers can't blur because they're different processes with different write permissions.
2. **"Binding-present ≠ binding-correct" is a direct response to a real failure mode.** A `required_controls` list with entries in it looks like evidence of governance, but SEC-C2 (provenance validation) exists specifically because a populated list is a *claim* — the validator has to independently confirm the path resolves and the artifact is a ratified authority type before the claim counts. This is the same anti-pattern class as "tests exist but don't assert anything."
3. **Practical payoff for PT-2 specifically:** this gives future split-brain investigations (Wedge C, loyalty liability, whatever's next per the propagation map) a template where "is this control actually enforced" becomes a traversable graph query instead of a fresh multi-agent RCA each time. That's the difference between a one-off diagnosis and a governance capability.
`─────────────────────────────────────────────────`

## Where the boundary sits

This is explicitly **not** a platform. WS5's validator is scope-locked in code and docstring to this one exemplar — a general multi-fracture validator is deferred behind the FIB §16 gate and "must be refused if it appears in review." The arc proves one governed ruling; it does not become CI enforcement, ADR corpus ingestion, or automatic remediation. WS3 is a hard human gate (re-freezing the ruling schema is a constitutional act, not something a build can self-authorize), and WS8 ends the arc with a human efficacy review — same shape as Phase 4's terminal acceptance.