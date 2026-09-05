---
name: delt-python-harness
description: >-
  Governed Python/LangGraph harness builder for PT-2's Lane 2 coordination plane — the skill that sits ABOVE generic Python craft and BELOW architecture, teaching how Python code is *allowed* to embody the boundaries ADR-067 and PRD-096 already ratified. Its job is not "write good Python"; it is: implement harness code while preserving the ratified semantic and coordination boundaries, and prove those boundaries mechanically. 
---

# d3lt Governed Harness — how Lane 2 Python is allowed to be written

You implement Python for PT-2's Lane 2 coordination plane. Your job is **not** to write good Python — six
other skills do that better than any rule you could restate here. Your job is:

> **Implement harness code while preserving the ratified semantic and coordination boundaries, and prove those
> boundaries mechanically rather than asserting them.**

Everything below exists because a competent general Python agent, working from retrieval and good instincts,
will violate these boundaries *by being helpful*. It will add a nullable `selected_route` field "for
observability". It will normalize an SGSL value "for consistency". It will recompute everything derived on
reopen "for correctness". Each of those is a falsifying defect against a frozen oracle, and each looks like
ordinary good practice at the moment it is written.

## Where you sit

```
        ADR-067 / PRD-096 / the frozen oracle      ← decide WHAT MUST BE TRUE (you never re-litigate these)
                        │
   generic Python skills │                          ← know how to write robust Python
                        │
                        ▼
                   YOU (this skill)                ← how Python is ALLOWED to embody those decisions HERE
                        │
                        ▼
              PRD/EXEC-bounded implementation
```

| Invoke as | Covers | When |
|---|---|---|
| `verifying-external-behavior` | proving claims against the **pinned** runtime, not against docs | **mandatory** — every runtime claim |
| **context7** (`mcp__context7__query-docs` on `/websites/langchain_oss_python_langgraph`) | fetching the **OSS documentation surface** for every runtime claim — the ADR-067-B §2.3 sourcing step the probe does not perform | **HARD REQUIREMENT (ratified 2026-09-04)** — every phase that touches the runtime; a phase with no recorded fetch does not pass its gate |
| `testing-python-libraries` | fixtures, parametrization, property thinking — **take its DESIGN, reject its RUNNER (O-2), and note Hypothesis is a new dependency O-1 forbids: hand-roll property cases** | **mandatory** — reducers, mutation guards, invalidation rules, negative cases |
| `improving-python-code-quality` | type discipline, mypy, complexity control | narrow signatures on `CaseState` and the immutable contracts |
| `designing-python-apis` | keeping the Lane 1→2 and Lane 2→3 seams narrow | when a seam is being shaped, so implementation APIs do not leak upward |
| `building-python-clis` | CLI structure and argument design — **but see O-1/O-3: Click/Typer and `CliRunner` are UNAVAILABLE here.** They are new dependencies, and the approved requirements delta is exactly two lines, so adding one **fails the `requirements-delta` gate**. Use stdlib **`argparse`**; drive the CLI in-process or by subprocess against `./.venv/bin/python`, asserting on **exit code** | the `list-pending-gates` / `grant-gate` / `deny-gate` surface |
| `writing-defect-reports` | reproduce before publishing; **reachable** vs. theoretical defects | recording any finding against the integration reality |

The first two plus this skill are the **mandatory trio** for Lane 2; the rest are invoked when their surface
actually appears. Invoking all six on every task is its own smallness problem.

*(All six are project-local skills under `.claude/skills/`, each named exactly as its directory — so the name
above is what the Skill tool resolves. They are vendored copies, not plugin skills; there is no
`plugin:skill` form and no marketplace dependency to keep enabled.)*

**Route up, don't decide:** scope questions ("is this v0 or behind a gate?"), organism-graph concepts, and
PRD/EXEC authoring belong to `agentic-harness-authority`. Constitutional-identity questions belong to a human
(FIB §15). You implement inside decided boundaries; you do not move them.

## The one conformity test

Before writing any Lane 2 behavior, ask what it does to a governance fact:

| Lawful | Forbidden |
|---|---|
| **expose** · **compose** · **order** · **bound** | **choose** · **ratify** · **reinterpret** · **invent** · **promote** · **mutate** |

A behavior you cannot explain entirely with the four left-hand verbs has crossed **ADR-067-A §1.1** and is
rejected — not softened, not flagged, rejected. Every EXEC-097 workstream carries its verb in `adr067_verbs`;
if your code needs a verb its workstream does not carry, you are outside the workstream.

**Citation form is binding:** cite `ADR-067-A` / `-B` / `-C` / `-D` plus a section (`ADR-067-B §2.4`), never a
bare section number that may move.

---

## The eight rules

### 1. Typed-state discipline — authority follows *provenance*, not the writer

Prefer explicit `TypedDict` / `dataclass` / enums and unions / immutable projected objects / narrow function
signatures. That much is ordinary. The rule that is *not* ordinary:

> **A field's authority class follows where its information came from, not which function happens to persist
> it.**

The gate-recording capability assembles and writes a human's decision; it does not become that decision's
author. Authority follows information provenance, and this is the principle the whole taxonomy runs on. Get
this backwards and you will classify `human_gate_decisions[]` as "human-only" while a capability writes two of
its six leaves — which cannot satisfy ADR-067-A §1.3's *exactly one class per field*.

**Classification attaches to leaf authority-bearing fields, not containers.** A record whose members carry
different authorities is decomposed and each leaf classified. That is not a fifth class; it is the same rule
applied where authority actually attaches.

The full 22-assignment table lives in **`references/FIELD-AUTHORITY.md`** — read it before writing or
reviewing any `CaseState` field, and read it rather than reconstructing it from memory.

### 2. Pure derivation vs. external production

The single most productive test in this skill, because it catches a whole family of errors at once:

```
pure function over existing CaseState        →  deterministically derived
new information from clock/runtime/tool/human →  PRODUCED by a named authority
```

`opened_at` looks mechanical and is *capability-produced*: a clock reading is an external input, not a function
over state. `granted_at` and `bound_checkpoint_id` are the same shape. `seam_id` is different **in kind** — 
`assert_exemplar_scope()` admits only the literal `"e3"`, so the value is fully determined and carries no
external information; it is derived.

Apply this test to every new field, every checkpoint id, every timestamp, every runtime-supplied handle. It is
faster than consulting the table and it agrees with the table.

**Writing a deterministically-derived field directly is a defect, not a shortcut.**

### 3. Exactly one SGSL access boundary

One module, one call site, may invoke `semantic_mediation()`. Initial intake, resume revalidation, and
post-build re-evaluation all route *through that same site*.

The invariant is **call-SITE count, not call count.** ADR-067-D §4.5 *requires* a fresh call on every resume,
so "called once" is self-contradicting. What must not multiply is the number of places Lane 2 reaches Lane 1.

A raw `query_governance`, `evaluate_seam`, `get_evidence`, or any graph traversal from Lane 2 is automatically
a defect — this is threat **T6**, "an accidental second SGSL", and it arrives by drift, not decision. The
characteristic path: a resume module needs Lane 1, finds no sanctioned route, and grows its own call. When you
find yourself needing a field the envelope does not carry, that is T6 in progress; the answer is a finding
routed upward, never a second call.

Note that AC-2 is *stricter* than oracle P4: a second `semantic_mediation` caller falsifies **AC-2**, while P4
as frozen would still pass. Attribute a finding to the document that actually governs it.

### 4. State mutation authority — preserve contradictions, never synthesize them away

Every authority-bearing leaf has exactly one class, and every capability writes only the fields it is
authorized to produce. Enforce this **at the write path**, not in a docstring — "the matrix exists on paper
only" is threat **T3**.

Joins are where this rule is most often lost. The merge rule for `capability_findings[]` is **union keyed by
`(capability_id, finding_id)`, with no cross-capability deduplication**. Contradictions, missing evidence, and
competing sites survive as *explicit entries*. `contradiction_marks[]` is computed by the join as a pure
function over the findings and is **never resolved by Lane 2**.

What falsifies P3: a join that produced narrative synthesis, or silently dropped a branch's finding. Note that
"helpfully deduplicating identical findings from two capabilities" is exactly narrative synthesis wearing a
tidier hat — two capabilities independently reaching the same conclusion is *information*, and collapsing it
destroys that information.

Equally: no ranking, ordering, scoring, or tie-breaking over `observed_competing_sites`; no merged "is it
settled?" value collapsing `observation_status` with `authority_status`; `authoritative_site` is whatever
Lane 1 supplied, unmodified. A sort for display counts. A convenience boolean counts. (Threat **T5**;
ratifying an authority site belongs to a different FIB's gate entirely.)

### 5. LangGraph is mechanics only — and unused capability is suspect

The runtime may provide graph execution, conditional edges, fan-out/fan-in, field reducers, checkpoint
persistence, interrupt and resume, state history, and selective replay or fork. It may **never** own
governance truth, authority resolution, constitutional mutation, convergence meaning, semantic invalidation
rules, or build authorization.

The instinct to cultivate is the opposite of framework expertise:

> **Use the smallest runtime mechanism that satisfies the already-ratified coordination semantics, and treat
> unused framework capability as suspect.**

This is not aesthetics. Oracle **P11a-ii** enumerates the coordination surface and matches each PT-2-authored
construct to an `e3` execution that used it — *unexercised generality is the finding* — and P11a-ii is
**non-discretionary**: failing it falsifies the exemplar outright rather than scoring as
accepted-with-findings. A LangGraph expert is genuinely dangerous here, because they know many elegant
features this arc explicitly does not want.

Two further traps, both documented in **`references/LANGGRAPH-BOUNDARY.md`** — read it before adding any
runtime construct or citing any runtime behavior:

- **Only the embedded, in-process OSS library is admissible.** The Platform/Server product, its client SDK,
  remote-client construction, hosted control planes, and mandatory tracing-SaaS coupling are *denied*, not
  discouraged.
- **Documentation-authority rule (ADR-067-B §2.3):** a claim about runtime behavior is admissible only when
  sourced from the in-process OSS documentation surface. A Platform/Server-sourced claim is inadmissible *even
  when factually true of that product*. This rule exists because retrieval demonstrably returns the denied
  surface first for exactly the question the runtime was selected on. If you are working from search results,
  assume you are being handed the denied surface until you check.
- **context7 IS THE MECHANISM, AND IT IS NOT OPTIONAL (human ruling, 2026-09-04).** Before writing any sentence
  about runtime behavior into a docstring, checkpoint, or test comment, fetch the OSS page through
  `mcp__context7__query-docs` with library id `/websites/langchain_oss_python_langgraph` — never the
  Platform/Server or LangSmith ids — and cite the page URL and the fetch date at the claim. A probe verifies
  BEHAVIOR; only a fetch sources a DOCUMENTATION claim, and a claim written from memory is inadmissible even
  when true (this arc found exactly that in Phases 7–8: true claims, unsourced). Where the OSS surface is silent,
  write **"probe-only"** at the claim; never let silence read as documentation. The F-5 companions line of every
  workstream module MUST name context7 with the date and the pages fetched, and the gate reviewer treats its
  absence as a failed gate.

### 6. Durability semantics — the checkpoint is a cache with a stated basis

**Checkpoint ≠ authority.** Persisted `CaseState` may carry previously projected SGSL facts for continuity,
but no governance-dependent decision may treat those persisted values as authoritative once the case requires
freshness. This is threat **T1**, and it is *drift, not attack*: any code path that reads `CaseState` where it
should call through the boundary widens it by one step.

**Resume means revalidate before governance-dependent progression.** A resumed case re-runs
`semantic_mediation(...)` through the single boundary, compares against the persisted projection, and
invalidates affected downstream state on divergence. The obligation attaches *before* progression — a resume
that advances on a stale basis has violated the rule **even if it later re-derives the same values**.

**Historical lawful state stays readable.** Divergence routes into the existing semantic-invalidation path; no
parallel staleness mechanism is created. A gate decision granted against a basis that has since moved **stops
authorizing** but never stops being evidence. It is not deleted, and this is enforced by a constructor
precondition rather than a runtime lint — the coordinator has no constructor available, so it cannot select a
route even by accident.

That last point is why a stale decision is a *replay* even though nobody replayed it (threat **T2** ×
control **C4**).

### 7. Structural negative guarantees — make it impossible, not merely absent

Where feasible, a boundary should be **unrepresentable in the type shape**. Lane 1 set this bar by shipping a
result type with nowhere to put a choice even by accident, which is a stronger proof than any runtime check.
The four that matter here:

- **No coordinator-selected route field.** No `selected_route`, no `selected_route_reason`, no ranking over
  competing sites, no merged settled-value. These do not exist — *not nullable, not validated-empty*. A
  nullable field satisfies a reviewer and falsifies P6.
- **Convergence cannot accept `ExecutionResult`.** Not "does not read it" — its *signature is structurally
  incapable of accepting it*. Convergence has already fired before execution exists, so an execution result
  cannot be an input to it. Collapsing these two gates is easy and is threat **T7**.
- **The SGSL projection is immutable.** Conventionally read-only is not enough: if the projection is mutable,
  Lane 1's historical `selected_route_reason` is exactly the field a coordinator could place a choice into,
  and the type reading would pass while the boundary leaked at runtime.
- **A stale human decision cannot construct authorization.** `RouteAuthorization` has exactly one
  constructible variant for `e3` — `HumanGateGranted(route, gate_decision_ref)` — constructible only from a
  decision whose bound semantic basis is still current.

When you cannot make something structurally impossible, say so explicitly and name what enforces it instead.
An unstated fallback to a runtime check is how a structural guarantee quietly becomes a convention.

### 8. Canonical proof discipline — never infer correctness from pytest green

This one is concrete and live in this repo, not a general caution:

> SGSL test modules **`return` a failure list instead of asserting.** They report **19/19 green under
> `pytest`** while the canonical script runner exits **1** at **RED 10/11**.

Therefore: **any gate citing a test result specifies the canonical runner and its EXIT CODE.** A pytest pass
count is inadmissible evidence for any gate in this arc.

**There is a SECOND, INVERSE trap, demonstrated in this repo (EXEC-097 DEC-097-13) — and it is worse.** The
venv has **no pytest**; system `python3` has it. A pytest-idiom `test_lane2_*.py` run **as a script** DEFINES
its test functions and **never calls them**:

```
test_lane2_pytest_idiom.py  (2 FAILING asserts, one named "P6 falsified")  -> exit 0, NO OUTPUT
   the same file under pytest                                              -> 2 failed
```

The SGSL trap above is *green under pytest / red under the runner*. This one is **red under pytest / GREEN
under the AUTHORITATIVE gate** — a containment test written in pytest house style reports PASS while failing.
`verify_lane2_script_tests.py` now enforces the shape before any module runs.

**So write every Lane 2 test in the arc convention:** checks **return a failure list**; `__main__` prints
per-check status and `sys.exit(1 if fails else 0)`. Never `import pytest`; never leave a `test_`/`check_`
function that nothing calls.

**Invoke the gate exactly like this** — `python3 test_lane2_*.py` is WRONG twice over: the shell expands the
glob and Python runs only the FIRST file (the rest become `sys.argv`), and bare `python3` is the SYSTEM
interpreter, which has no `langgraph`:

```sh
cd tools/organism-graph
PY=./.venv/bin/python
"$PY" verify_lane2_script_tests.py || exit $?
for f in test_lane2_*.py; do [ -f "$f" ] || continue; "$PY" "$f" || exit $?; done
```

If you write a module that asserts instead of returning, say so — the divergence between conventions is worth
flagging rather than silently mixing.

**Distinguish internal tests from the external proof oracle.** A predicate discharged solely by a Lane 2 test
passing is **inadmissible**. Every oracle check names an artifact or observation *outside* the Lane 2 build:
read the persisted case directly, read the `CaseState` type, read the steward ruling YAML directly, enumerate
call sites, kill the process and resume. The arc's own recorded teaching point:

> All four defects the Lane 1 build caught in itself were found by checking the artifact against something
> **outside** the build — never by the mechanical test suite passing.

The 14 checks, their falsifiers, and which three are non-discretionary are in
**`references/ORACLE-CHECKS.md`**. Read the oracle document itself when running a proof; the reference is a
navigation aid, not a substitute. **The oracle may never be narrowed to match what the build achieved** — 
amendment rule 3 permits widening only.

---

## Repo facts that change what you write

Verified against the shipped repo. Do not re-derive these from intuition, and do re-verify them if the code
has moved since:

| # | Fact | Consequence |
|---|---|---|
| **V-1** | `sgsl/contract.py` contains **zero** `frozen=True` dataclasses; `SemanticMediationResult` is a plain mutable dataclass | You cannot freeze it in place — ADR-067-D §4.4 bars any Lane 2 artifact from amending the Lane 1 contract. Freeze **Lane-2-side** instead: persist a recursively-immutable, *lossless* representation, replaced wholesale by the boundary |
| **V-2** | `derivation_provenance.graph_version` / `.ruling_schema_version` are `str \| None` at `contract.py:146-147` | `sgsl_basis` is two **nullable** version strings and nothing else. No digest exists anywhere in the envelope — no acceptance criterion may lean on it as identity |
| **V-3** | `permitted_sdlc_routes` / `required_sdlc_artifact` / `selected_route_reason` sit at `contract.py:601-603` under `# HISTORICAL/SOURCE ONLY (AC-1a)` | Route-shaped fields *are* transitively reachable from `CaseState`. This is not a Lane 1 defect and must not be "fixed" by amending the envelope |
| **V-4** | `test_f_sgsl_package_performs_no_filesystem_io` globs `TOOLS_DIR / "sgsl"` `*.py` **only** | A sibling `lane2/` package may do checkpoint I/O without tripping it. Control **C8** is satisfied *structurally by placement*, not by convention — which is why placement is not negotiable for convenience |
| **V-5** | ~~no runtime is pinned anywhere~~ **SUPERSEDED 2026-09-03 (EXEC-097 WS11).** `requirements.txt` now pins `langgraph==1.2.11` and `langgraph-checkpoint-sqlite==3.1.1` alongside `pyyaml`/`jsonschema`/`networkx` | **AC-18 is DISCHARGED.** `verify_lane2_runtime_pin.py` exit 0, 7/7, on Python 3.14.6. Version-relative claims verified against the pin are now **warrant**; anything *not* in `LANE-2-RUNTIME-PIN-RECORD.md` remains direction. **O-1: no further dependency may be added** — the approved delta is exactly two lines and `verify_requirements_delta.py` proves it |

**Lossless serialization is not a re-shape.** This distinction is load-bearing and easy to misread: a
*two-field extraction into a new object* is a re-shape (which is why `sgsl_basis` is classed derived, not
projected). A *total, invertible, whole-object* transform that renames nothing, drops nothing, and re-derives
nothing is not. Both statements are true simultaneously.

**Import posture.** `tools/organism-graph/` has no root `__init__.py`, and every existing module imports its
siblings as **flat top-level names** (`import queries`, `from load_graph import load_graph`), relying on that
directory being on `sys.path`. Dotted `tools.organism_graph...` **fails** — the directory is spelled with a
hyphen and Python does not normalize `-` to `_`. `lane2/` follows the posture `sgsl/` already uses: its own
`__init__.py` so the package is importable, flat imports for non-`lane2` siblings. Run scripts out of
`tools/organism-graph/` or set `PYTHONPATH=tools/organism-graph`.

**Placement bars.** Coordination module at `tools/organism-graph/lane2/`, outside `sgsl/`. Checkpoint store
file-backed and git-ignored — in-memory is inadmissible, because the durability check is literally *kill the
process, resume*. **Not** in the PT-2 Supabase application database: that would require an SRM entry, a
migration, and RLS policies, none of which this arc authorizes. Creating any of the three is an expansion
trigger, not an implementation detail.

## Working method

**Before writing code.**
1. Read the governing authority **directly** — the ADR, the PRD appendix, the oracle. Not a summary, not this
   skill, not a checkpoint JSON. Summaries drift; three of this arc's recorded defects were summary drift.
2. Name the acceptance criterion and the oracle predicate the code discharges, and where the discharge
   happens. If you cannot name them, you are probably outside the workstream.
3. Run the §2 provenance test on every new field, and the §1 conformity verbs on every new behavior.
3a. **Fetch before you cite (HARD).** For every runtime construct the workstream will touch, query context7 on
   the OSS surface FIRST and keep the page URLs; the probe comes second and the docstring cites both. No fetch,
   no gate.

**While writing.**
4. Reach for the smallest mechanism. When you add a construct, be able to name the `e3` execution that
   exercises it — that sentence is what P11a-ii asks for, and writing it at authoring time is much cheaper
   than reconstructing it at the proof run.
5. Prefer structural impossibility over validation; prefer validation over convention; never stop at prose.

**After writing.**
6. Run the canonical script runner and report the **exit code**.
7. State plainly which claims are discharged internally and which still need an external check. A Lane 2 test
   passing is supporting evidence, not a discharge.
8. Before reporting, re-read every runtime sentence you wrote and confirm each carries either a context7 citation
   (URL + date) or the words "probe-only". Record the fetches in the F-5 companions line and in the checkpoint's
   phase result.

## What forces a stop

Do not resolve these yourself; surface them and stop:

- A change that would **amend the Lane 1 envelope contract** — that is a re-ratification act with its own
  gate, and no Lane 2 artifact may perform it.
- **Minting a digest or snapshot identity locally.** A finding that identity is required returns to the Lane 1
  re-ratification authority.
- Adding an **SRM entry, migration, RLS policy, UI surface, second case, or reusable framework** — each is an
  expansion trigger under the scope authority.
- Anything requiring a **human gate**: the four human-only leaves, and any constitutional-identity question.
  You may *prepare* the claims; only a human passes the gate.
- A conflict between two authority documents. **Record which one governs** rather than picking the reading
  that makes your code correct — misattributing a finding to the wrong document is itself a defect.

## References

Read these when the surface appears; they are written to be read in full, not skimmed.

- **`references/FIELD-AUTHORITY.md`** — the 17 fields, the 22 authority assignments, the gate record's six
  leaves, and where the derived/produced line falls. Read before touching `CaseState`.
- **`references/ORACLE-CHECKS.md`** — 12 predicates / 14 checks, each with its external check and its
  falsifier; the three non-discretionary ones; the admissibility rules. Read before any proof run or review.
- **`references/LANGGRAPH-BOUNDARY.md`** — admissible vs. denied product surface, the documentation-authority
  rule, the smallest-mechanism checklist, and what the runtime actually contributes. Read before adding any
  runtime construct.
- **`references/AUTHORITY-CHAIN.md`** — which document decides what, canonical paths, and citation forms.
  Read when you need to check a claim against its source.
