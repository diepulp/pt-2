Confirmed the wiring. `steward_report.py` internally does `import queries` and `from load_graph import load_graph`, runs them, and `print`s YAML to stdout (lines 63–65, 328, 347). That one fact dissolves the puzzle. Here is the plain mental map.

---

## 1. The misconception, resolved: **the CLI *is* the API**

`queries.py` is **not** exposed to the skill, and it doesn't need to be. It sits *behind* the CLI:

```
queries.py + load_graph.py  →  imported by  →  steward_report.py  →  prints YAML text
   (NetworkX, in-process)                          (the CLI)              (stdout)
```

The skill never imports NetworkX, never holds the graph object, never calls `get_organ(...)`. It runs a **subprocess** and reads **text**. The process boundary is the interface. So:

- **What the skill can touch:** two shell commands (`steward_report.py`, `run_golden.py`) + `Read`/`Grep` on repo files.
- **What it gets back:** a schema-valid YAML ruling on stdout — mechanical fields filled in, six judgment fields stubbed `requires_skill_judgment`.
- **What it never gets:** a live graph handle. That's deliberate, not a gap (more in §4).

A second mental-model correction worth making: **"the skill" is not a running service.** It's a Markdown instruction sheet + a tool allowlist that activates when its trigger fires ("run the steward on X"). When active, *the LLM* (me, or a build-pipeline agent) becomes the judgment tier and follows the skill's procedure. Nothing daemonizes.

---

## 2. The mechanics mental map

```
        ┌─────────────────────────────────────────────────────────────┐
        │  HUMAN / build-pipeline:  "run the steward on <request>"      │
        └───────────────────────────────┬─────────────────────────────┘
                                         │ triggers
                                         ▼
   ╔═══════════════════════════ JUDGMENT TIER ══════════════════════════╗
   ║  constitutional-graph-steward  (SKILL.md = instructions + allowlist)║
   ║  = the LLM, boxed in by 4 tools and a 9-step procedure              ║
   ║                                                                     ║
   ║   step 1:  Bash → run the CLI ────────────────┐                     ║
   ║   step 2:  copy mechanical fields verbatim     │  (text in/out)     ║
   ║   step 3:  REASON the 6 judgment fields        │                    ║
   ║   step 4:  reconcile vs diagnosis §5 (4 preds) │                    ║
   ║   step 5:  validate against frozen schema      │                    ║
   ║   step 6:  write final-v0.yaml (its ONLY write)│                    ║
   ║   step 7:  next_artifact handoff → STOP        │                    ║
   ╚════════════════════════════════════════════════│════════════════════╝
                                                     │
                                 subprocess (stdout) │
                                                     ▼
   ┌──────────────────────────── MECHANICAL TIER ───────────────────────┐
   │  steward_report.py  (deterministic Python CLI — the "API")         │
   │    load_graph()  →  frozen NetworkX MultiDiGraph (read-only)        │
   │    queries.py    →  12 pure traversals (evidence-carrying)          │
   │    assemble YAML →  facts concrete, judgment = sentinels            │
   │    self-validate →  Draft 2020-12, fail-closed (bad → exit 1)       │
   └────────────────────────────────┬───────────────────────────────────┘
                                     │ reads (never writes)
                                     ▼
   ┌────────────────────────── STATIC AUTHORITY ────────────────────────┐
   │  D3LT-ORGANISM-GRAPH-v0.yaml  (frozen sidecar) + organism.schema    │
   │  + SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5  (the proof oracle)          │
   └────────────────────────────────────────────────────────────────────┘
```

**Read it as three bands, top to bottom:**
- **Judgment tier** = the LLM under the skill's rules. Handles *opinion* (scope, exclusions, containment, escalation). Non-deterministic, bounded to six fields.
- **Mechanical tier** = the CLI. Handles *fact* (who/what/which-invariants/evidence). Deterministic, byte-stable, read-only. **This is the only thing that "runs the queries."**
- **Static authority** = the frozen graph + the diagnosis. Never mutated by anything above it.

The load-bearing rule: **facts flow *up* as text; the skill's judgment never flows *down* into the graph.** That one-directionality is the "no agent owns identity" invariant made physical.

---

## 3. How it's invoked, practically

**Mode A — standalone (what you'd do at a terminal / in chat):**
```bash
# the mechanical half alone — anyone can run it, deterministic:
python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
```
That prints the ruling-with-sentinels. To get the *adjudicated* ruling you invoke the skill: say *"run the steward on 'stabilize loyalty accrual'"* → the LLM loads SKILL.md, runs that same CLI via Bash, fills the six judgment fields, reconciles, and emits the finished ruling.

**Mode B — inside build-pipeline (what already happened in WS4):** a pipeline agent was dispatched with the skill; it produced `final-v0.yaml`, and the acceptance harness (`test_steward_report.py`) + human gate judged it.

Either way the **contract is fixed**: one curated request in → one bounded ruling out → stop. The CLI **fails closed** on any request that isn't the curated one, so you cannot accidentally drive it off-exemplar.

---

## 4. Why the boundary is drawn here (so you don't "fix" it later)

The instinct is "give the skill the graph so it can query directly." Resisting that is the design:

| If the skill held the graph                                  | Because the CLI mediates instead                              |
| ------------------------------------------------------------ | ------------------------------------------------------------- |
| It could run ad-hoc traversals → results vary run-to-run     | Mechanical tier is **byte-stable & auditable**                |
| It could `add_node`/rewrite → self-authorize a fracture away | Skill **physically cannot write** the graph                   |
| Facts and opinion blur in one blob                           | The **sentinel boundary** shows exactly where judgment starts |
| No reproducibility spine                                     | CLI pins `graph_version` + `graph_artifact_sha`               |

The CLI is a **deterministic facade** whose narrow stdout is the entire attack surface the LLM sees. That's what makes the ruling trustworthy.

---

## 5. Forward direction — mapping the nascent skill's growth

The skill today is a **single-shot, single-slice, manual adjudicator with no memory.** Here's the maturation map. **Critical gate:** everything past Tier 0 is behind the **FIB §16 expansion gate** and requires a *new directive* before a phase opens — the arc deliberately ended at Tier 0. I'm mapping the terrain, not authorizing the walk.

```
TIER 0 — TODAY (v0, proven)                          [DONE, no directive needed]
  • 1 curated request · 1 exemplar (e3) · manual skill run
  • judgment tier = human-in-loop LLM · reconciliation = human accept
  • no persistence: each ruling is ephemeral prose + one example file

TIER 1 — HARDEN THE EXEMPLAR                          [small; low §16 risk]
  • ruling archive: write every run to a dated ledger (audit trail)
  • a 2nd and 3rd *curated* request over the SAME e3 slice
  • a "steward run log" so rulings are comparable over time
  → tests durability of the contract without widening scope

TIER 2 — BREADTH (more slices)                        [§16 — needs directive]
  • add a 2nd fracture (e.g. another split-brain edge) to the curated map
  • prove the mechanical/judgment split holds on a slice you didn't design for
  • surface-node projection (get_surfaces_rendering stops returning [])
  → this is where "one good ruling" becomes "a habit of good rulings"

TIER 3 — INTEGRATION                                  [§16 — needs directive]
  • MCP server / `/organism` wiring  → the Steward becomes callable in-loop
  • NL request mapping (retire curated_v0)  → intent inference, carefully
  • feature-pipeline admission gate  → EARNED only after many good rulings

TIER 4 — MUTATION (the hard wall)                     [§16 — separate protocol]
  • constitutional_graph_delta_protocol: request→ruling→HUMAN decision→
    pipeline-authored graph_delta→CI validation→HUMAN merge
  • the Steward STILL never mutates; a separate, human-gated pipeline does
  • drift detection / worker-graph generation ride alongside
```

**The single decision that unlocks Tier 1→2:** whether to widen the curated request map / add a fracture. That's not a coding decision — it's a scope decision, and it belongs to **`agentic-harness-authority`** (the teacher/gatekeeper skill), which gates exactly these §16 questions. My recommendation for the *next* step is **Tier 1 only** (ruling archive + a second request on e3): it strengthens the proof and generates the evidence base that Tier 2/3 admission actually requires, all without tripping the §16 gate.

Want me to (a) draft the Tier-1 "ruling archive + second curated request" directive so it's ready to run through the pipeline, or (b) route the Tier-2 scope question through `agentic-harness-authority` to get the canonical gate ruling on what's admissible next?