# The runtime boundary — LangGraph as mechanics only

Source: **ADR-067-B** (`docs/80-adrs/ADR-067-lane-2-coordination-boundary.md` §2.1–§2.8), plus the SEC note's
placement controls. Read the ADR when a claim matters.

## The division of ownership

| The runtime **may** provide | The runtime may **never** own |
|---|---|
| graph execution | governance truth |
| conditional edges | authority resolution |
| fan-out and fan-in | constitutional mutation |
| field reducers | convergence **meaning** |
| checkpoint persistence | semantic invalidation **rules** |
| interrupt and resume | build authorization |
| state history, selective replay or fork | |

Read the right column as a list of things that are **PT-2-owned semantics** the runtime happens to sit
beneath. `StateGraph`, reducers, conditional edges, `Send`, `interrupt`, `Command` and checkpointing may
*execute* coordination decisions; they never *define* governance truth, eligibility meaning, convergence
meaning, or authority.

The clearest single test: if replacing the runtime would change what the system *means* rather than how it
*runs*, the runtime has taken ownership it may not have.

## Admissible product surface

**Only the embedded, in-process OSS library.**

**Denied — not discouraged, denied:** the Platform/Server product, its client SDK, any remote-client
construction, hosted control-plane dependencies, mandatory tracing-SaaS coupling. Ratification authorized
*embedding the library as bounded mechanics for one exemplar*; *adopting a platform* remains deferred and is
an expansion trigger.

## The documentation-authority rule (§2.3) — read this before citing any runtime behavior

> A claim about runtime behavior is admissible **only** when sourced from the in-process OSS documentation
> surface. A claim sourced from the Platform/Server surface is **inadmissible even when factually true of that
> product**, because it describes a surface this ADR denies.

This rule exists because of an observed failure, not a hypothetical one: asking a live documentation index how
to fork from a prior checkpoint returned the **denied Server/Platform client API as the top result**, while the
same question against in-process documentation returned the correct pattern. **The determining variable was
which documentation surface was queried, not how the question was phrased.**

The practical consequence for you: an implementer working unsupervised from retrieval can wire Lane 2 to the
denied surface **without seeing a warning**. If you are working from search results or a documentation MCP,
assume you have been handed the denied surface until you have checked which one you are reading. Say which
surface a claim came from when you cite it.

**The admissible fetch, made concrete (HARD REQUIREMENT, human ruling 2026-09-04).** Use context7
(`mcp__context7__query-docs`) with library id **`/websites/langchain_oss_python_langgraph`** — that id resolves to
`docs.langchain.com/oss/python/langgraph`, the in-process surface. Do not use `/langchain-ai/langgraph` (mixed
repo surface incl. Platform docs) or any id containing `langsmith`, `platform`, or `server`. One fetch per
runtime concept, in the same phase as the claim, cited at the claim with URL and date. The retro-sourcing pass of
2026-09-04 (checkpoint `retro_sourcing_pass_2026_09_04`) is the worked example: four of the arc's behaviours
turned out to have NO documentation on that surface and are now marked probe-only rather than implied-documented.

## The pin (§2.4) — claims are direction, not warrant, until verified

An exact runtime version is pinned as the **evidentiary baseline**, because insufficiency findings are
meaningless against a moving target. Until the evidence packet's version-relative claims are re-verified
against that pin, they are **direction, not warrant**.

Current repo state **(updated 2026-09-03, EXEC-097 WS11 — the pin has LANDED)**:
`tools/organism-graph/requirements.txt` pins **`langgraph==1.2.11`** and
**`langgraph-checkpoint-sqlite==3.1.1`**. AC-18 is **discharged** — `verify_lane2_runtime_pin.py` exit 0,
7/7, on Python 3.14.6, with E3-R3/R4/R5 each CONFIRMED by executed probe (not a docs reading). Claims
re-verified in `LANE-2-RUNTIME-PIN-RECORD.md` are now **warrant**; any claim not in that record is still
**direction**. Per **O-1**, no further dependency may be added — doing so fails the `requirements-delta`
gate and requires re-opening a pin record a human signed.

This is where **`verifying-external-behavior`** does real work: the claim to verify is not "does the docs page
say X" but "does the pinned version actually behave as X". Record, claim by claim, whether the pin
**CONFIRMS**, **REFUTES**, or **CANNOT SETTLE** each assertion — "cannot settle" is a legitimate and useful
outcome, and collapsing it into either of the other two is how an unpinned claim becomes a false warrant.

Claims worth verifying at minimum: fan-out/join (`Send`), human interrupt (`interrupt()` and its checkpointer
coupling), file-backed restart/resume, and fork-from-arbitrary-checkpoint (`get_state_history()` +
state-update) — each against the pinned version's actual API.

## Reopening is semantic; fork is machinery

**Reopening is semantic invalidation** — marking dependent case state stale so deterministic eligibility
reactivates only the affected reasoning path. Runtime replay or fork is machinery that may *serve* that
operation; **it is never the operation itself.**

Reopening must be **non-destructive**: the superseded lawful path stays readable as evidence, and **this
property is authoritative regardless of what any library actually does.** State the requirement independently
of the mechanism that may serve it — an earlier evidence note described the same runtime mechanism as an
*overwrite* rather than a branch, and that distinction decides whether selective reopening destroys or
preserves the prior lawful audit trail.

`invalidation_marks[]` is **additive, never destructive**. A full case re-run, a rollback, an overwrite, or a
discard falsifies P10.

## The smallest-mechanism checklist

Before adding **any** runtime construct or PT-2 wrapper over one:

1. **Which `e3` execution exercises this?** Name it. If you cannot name one, the construct is unexercised
   generality — and P11a-ii is non-discretionary, so this falsifies the exemplar outright rather than scoring
   as a finding.
2. **Is a smaller mechanism sufficient?** The ratified coordination semantics are already fixed; pick the
   smallest thing that satisfies them, not the most idiomatic thing the framework offers.
3. **Is this a PT-2-authored construct?** A third-party library is not itself a construct Lane 2 introduced —
   but **any generic PT-2 wrapper over the runtime is one**, and gets enumerated. Adapters and shims are the
   thinnest thing that works.
4. **Would replacing the runtime require changing coordination logic?** If yes, coordination has coupled to
   mechanism. Replaceability *is* the test.

The instinct to cultivate: **treat unused framework capability as suspect.** A LangGraph expert is genuinely
dangerous on this arc, because they know many elegant runtime features this design explicitly does not want.

## Placement (controls C1 and C8)

- Coordination module at `tools/organism-graph/lane2/` — **outside `sgsl/`**. `sgsl/*.py` is forbidden direct
  filesystem I/O, enforced package-wide by `test_f_sgsl_package_performs_no_filesystem_io`. Lane 2's
  checkpointer *must* do I/O, so placing it under `sgsl/` would either fail that guard or force it to be
  relaxed — and relaxing it would repeat the exact history it was written to prevent.
- The guard globs `sgsl/*.py` **only**, so a sibling `lane2/` satisfies C8 **structurally by placement, not by
  convention**. That is why placement is not negotiable for import convenience.
- Checkpoint store **file-backed** and git-ignored. In-memory is inadmissible: the durability check is
  literally *kill the process, resume*.
- **Not** in the PT-2 Supabase application database. That would require an SRM entry, a migration, and RLS
  policies — none authorized here. Creating any of the three is an expansion trigger.
- Never truncated or compacted; no retention or GC policy in v0. Non-destructiveness governs the store too.

## Re-evaluation trigger (§2.8) — frozen verbatim

> If the exemplar demonstrates that **E3-R6 is not load-bearing**, the runtime selection MUST be re-evaluated
> against the remaining **E3-R1..R8** criteria **before EXEC**. The existing selection **may survive** that
> re-evaluation; it **may not silently persist without it.**

Two facts any such re-examination must weigh: the evidence packet calls fork-from-checkpoint *"the single
strongest technical differentiator found across both research passes"*; and of E3-R1…R8, PT-2 owns **R1**
(typed case state), **R2** (deterministic routing), **R7** (authority preservation) and **R8** (build-boundary
preservation) **outright**, leaving the runtime supplying only **R3** (fan-out/join), **R4** (human interrupt)
and **R5** (checkpoint/resume).

The ADR's own note governs the posture: *"Removing one criterion mandates a comparative re-examination, not a
presumption of collapse."* This is a decision for the gate, not for implementation code — if you find yourself
reasoning about it while writing a module, you are in the wrong document.
