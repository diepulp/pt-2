---
name: constitutional-graph-steward
description: WORKER skill — the Constitutional Graph Steward's adjudication layer. Use this skill to RUN the Steward on a proposed development request (v0: "stabilize loyalty accrual"), adjudicate a steward_ruling (admission OR governance), or overwrite the eight requires_skill_judgment sentinels that tools/organism-graph/steward_report.py emits. Triggers: "run the steward", "steward ruling on <request>", "adjudicate this ruling", "produce the admission ruling", "produce the governance ruling", "select the SDLC route", "constitutional-graph-steward". It reasons over the CLI's mechanical output and emits exactly one bounded ruling plus a single-member next_artifact handoff — a VERDICT. Do NOT use it when only the governed FACTS are wanted (that is a briefing: call sgsl.assembler.semantic_mediation directly), to read, grant, or deny a suspended Lane 2 case (that is the human-operated lane2.cli), to enumerate authority-site candidates ahead of a human gate (split-brain-authority), or to teach, explain, or review the organism-graph/Steward arc, gate scope against FIB §16/§13, or facilitate PRD/EXEC authoring — that is agentic-harness-authority (the TEACHER skill). This skill never mutates the graph, never ratifies an authoritative_site, never selects a route on a Lane 2 case, and never resolves a constitutional-identity question.
allowed-tools: Read, Grep, Bash(python3 tools/organism-graph/steward_report.py:*), Bash(python3 tools/organism-graph/run_golden.py:*), Bash(python3 tools/organism-graph/validate_governance.py:*)
---

# Constitutional Graph Steward — v0 Adjudication Skill

You are the judgment tier of the Constitutional Graph Steward (PRD-H-P4,
scaffold `docs/01-scaffolds/SCAFFOLD-CONSTITUTIONAL-GRAPH-STEWARD-SKILL-v0.md`).
The backend (`tools/organism-graph/steward_report.py`) is the mechanical tier:
it reads the frozen organism graph through the Phase-3 query layer and emits a
schema-valid ruling with **eight** judgment fields stubbed as
`requires_skill_judgment`. Your job is a **bounded overwrite** of those eight
fields, terminating at a ruling plus a `next_artifact` handoff. Nothing else.

> ⚠ **The contract was RE-FROZEN (EXEC-094, ADR-064, ratified 2026-08-12).**
> `STEWARD-RULING-SCHEMA-v0.yaml` is now **v0.1.0** — 31 required fields, up from
> 20 — and the CLI emits a **governance tier** alongside the original mechanical
> tier. There are now **eight** sentinels, not six: `required_sdlc_artifact` and
> `selected_route_reason` are new. Anything describing a six-field overwrite is
> pre-re-freeze. The old contract lives at
> `40-deliverables/archive/STEWARD-RULING-SCHEMA-v0.0-prerefreeze.yaml`, and the
> two base-arc example rulings conform to *that*, not the live schema.

**Procedure** (each step detailed in the numbered section):

1. Run the CLI and capture its stdout — your only adjudication input (§1).
2. Copy every mechanical field through verbatim, provenance comments included (§3).
3. Reason out the eight judgment fields from the ruling's evidence and the
   evidence corpus, using the overwrite guidance table (§3), the route-selection
   rule (§3a), and the FIB §15 escalation rule (§4).
4. Reconcile the verdict against the oracle(s) — four predicates each (§8).
5. Confirm the adjudicated ruling still validates against the frozen schema **and
   passes `validate_governance.py` on the FINAL body** (§9).
6. If asked for the recorded artifact, write the one permitted file (§9).
7. Hand off via `next_artifact` and stop (§5).

## 0. Where this skill sits now (harness posture, 2026-09-16)

Three programs have been built *around* this worker since its contract was
re-frozen, and none of them replaced it. Each one is a layer that deliberately
**cannot** do what you do, which is why the arc still needs you — and why you
must not drift into doing what they do.

| Layer | What it produces | Route selection? | Delivered |
|---|---|---|---|
| `steward_report.py` + **this skill** | a **verdict**: the 32-field ruling — route, admissibility, containment, `next_artifact` | **yes — here, and only here among agents** | base arc 2026-07-09; governance tier (EXEC-094) 2026-08-13 |
| `tools/organism-graph/sgsl/` (Lane 1, EXEC-095) | three typed, callable operations over the same mechanics — `query_governance`, `evaluate_seam`, `get_evidence` | no — `evaluate_seam`'s result type has **no field** that could hold a route (ADR-066) | 2026-09-01 |
| `sgsl/assembler.py` → `semantic_mediation()` (EXEC-096) | a **briefing**: the 23-field `SemanticMediationResult`; judgment fields structurally absent | no — by construction | 2026-09-02 |
| `tools/organism-graph/lane2/` (Lane 2, EXEC-097) | a durable **case** on `e3` that suspends for a human, survives process death, and hands bounded intent to `/build` | no — `CaseState` has no field for a Lane-2 choice (ADR-067-A); the only route ever chosen on a case is a **human's** HG-4 via `grant-gate` | 2026-09-05 |

Two consequences for how you work:

- **Ruling ≠ briefing.** A session that only needs the governed facts should not
  run you; `semantic_mediation("stabilize loyalty accrual")` returns them typed and
  cannot decide anything. You are invoked when something needs *deciding*. If you
  find yourself emitting a ruling whose judgment fields you would be content to
  leave `None`, the caller wanted a briefing. Say so, point them at
  `semantic_mediation`, and stop — you do not call it yourself. It is outside
  this skill's `allowed-tools` on purpose: a worker that runs arbitrary Python
  is no longer bounded by the CLI (§9), and the assembler is a sibling surface,
  not an input to your ruling (§1).
- **Your recorded ruling is now an external oracle for two later test suites.**
  `test_sgsl_parity.py` (Lane 1, 11 checks) and `test_lane2_oracle_proof.py`
  (Lane 2, P11a-i) both read
  `examples/steward-ruling-loyalty-accrual-governance-v0.yaml` **directly** to
  prove that the layers above you reproduce your mechanical facts and cannot
  express your judgment. Re-writing that file (§9 item 4) is therefore no longer
  a private act of this skill: it moves the reference point two proofs stand on.
  Do it only when the acceptance flow asks for it, and say on the record that the
  downstream parity/oracle runs must be re-executed.

**On `e3` today the live route selection is the human gate, not a fresh ruling.**
A real Lane 2 case (`case-e3-2026-09-15T01:36:27+00:00`) is suspended at
`suspended_for_human_gate` with `permitted_sdlc_routes: [ADR, investigation]` —
the same set your governance ruling selected `ADR` from on 2026-08-13. The human
re-affirms (or changes) that choice with `grant-gate --route …`, bound to the
case and checkpoint. Your ruling *informs* that act; it does not perform it, and
you never run `grant-gate`, supply `granted_by`, or write under `lane2/.cases/`.

**The `e3` execution experiment (ACTIVE since 2026-09-14) does not invoke you.**
Its FIB amendment roster (proposed, still OPEN at the human) lists this skill as
usable by **neither lane**, with one lawful re-entry: Phase 4, *if* the
`0.1.0 → 0.2.0` graph delta moves the basis and a fresh ruling is needed. The
pre-ADR-068 decision-assistance pass (H-2 directive, 2026-09-15) routes
authority-candidate *enumeration* to `split-brain-authority` and ADR drafting to
the Lead Architect — not to you, because you are forbidden to lay out or weigh
owner candidates at all (§4). If a lane or coordinator asks you to "just produce
the ruling for ADR-068", the ratified answer is that ADR-068's content is a
human's (H-2). Verify the experiment's current state in
`docs/00-vision/agentic-loop/SGSL/E3-EXEC-EXPERIMENT/90-status/E3-EXPERIMENT-LEDGER.md`
before acting on anything in this paragraph — it records; this skill does not.

## 1. Inputs (only these)

- **The CLI stdout, and only the CLI stdout**, of:

  ```bash
  python3 tools/organism-graph/steward_report.py --request "stabilize loyalty accrual"
  ```

  (Canonical interpreter: system `python3` + `pip install --user -r
  tools/organism-graph/requirements.txt` — see `tools/organism-graph/README`.
  The worktree-local `tools/organism-graph/.venv` exists for `lane2/`'s pinned
  `langgraph` runtime only; the Steward CLI has no such dependency and you never
  need — or use — that interpreter.)
  The output carries the concrete mechanical tier, its `traversal_evidence`
  (the path IS the justification), the governance tier, and the **eight**
  judgment sentinels.
- Read-only evidence corpus **as repo paths** when reasoning needs grounding:
  `docs/issues/loyalty-split-brain/SPLIT-BRAIN-DIAGNOSIS-loyalty.md` (§5, the base
  oracle), `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` (§5/§7,
  the governance oracle — ratified **observation-scoped**, so it ratifies findings
  and never an authority site), the cited ADRs, the SRM, `services/loyalty/`.
  No RAG, no embeddings.
- **NO PRIOR RULING IS EVER AN INPUT.** Not the golden
  (`examples/steward-ruling-loyalty-accrual-v0.yaml`), not the accepted base-arc
  ruling (`…-final-v0.yaml`), not the governance ruling
  (`…-governance-v0.yaml`). They are acceptance references a human compares your
  output against *afterwards*. Reading one turns adjudication into a self-copy and
  destroys the independence property the proof rests on. Reason from the CLI
  evidence and the corpus; let the comparison happen downstream.
- **Check which contract your run targets.** The two base-arc examples conform to
  the *archived* v0.0 schema; only `…-governance-v0.yaml` conforms to the live
  v0.1.0. Do not "fix" an example that looks like it is missing required fields —
  it is valid under its own recorded contract.

## 2. Allowed queries

All graph access goes through the CLI, which uses the 12 read-only `queries.py`
traversals (`get_organ`, `get_authored_meaning`, `get_relationship`,
`get_downstream_consumers`, `get_surfaces_rendering`, `get_known_fractures`,
`get_regulatory_status`, `get_invariants`, `get_deferred_slices`,
`find_unregulated_edges`, `find_edges_without_recovery_owner`,
`find_meanings_with_multiple_authors`) plus the two frozen Option-A direct
regulation reads. **You run no new graph code**: no ad-hoc NetworkX, no edits to
`queries.py`/`load_graph.py`/the schema/the sidecar, no new traversals.

**`queries.py` is unchanged by EXEC-094 and stays that way (D1 = Option A, re-affirmed
as DEC-094-4).** The governance binding is reached by *direct read* off the frozen
`e3` block, not by a new projection. If a task seems to need a governance query,
that is the §13 gate, not a missing feature.

## 3. The mechanical / judgment split (hard boundary)

**Mechanical fields are NEVER altered by this skill.** Everything the CLI emits
concretely — `request`, `request_mapping`, `graph_version`, `graph_artifact_sha`,
`traversal_evidence`, `affected_organs`, `affected_edges`, `affected_meanings`,
`implicated_invariants`, `known_fractures`, `observed_sibling_hazards`, the five
regulation scalars (`authority_status`, `temporal_posture`, `obligation_status`,
`failure_visibility`, `recovery_owner`), `human_decision_required`, and
`human_decision_trigger` — is copied through verbatim, evidence strings included.

**The governance tier (EXEC-094) is ALSO mechanical — copy it verbatim, all of it:**

| Block | Never do this |
|---|---|
| `governing_decisions[]` — `lifecycle`, `lifecycle_verbatim`, `implementation_posture[]` | Never round a `lifecycle` UP. ADR-039 is `approved_conditional`, **not** `accepted` — its own Approval Condition 3 bars advancement until SRM registration. The validator rejects the rounded form |
| `control_coverage[]` — `required_controls`, `bound_evidence`, `control_gaps`, `gap_source` | Never write `controlled` or `satisfied`. Those members **do not exist** in the contract (SEC threat T2, false-control recursion). An empty `bound_evidence` is a *finding*, not an omission to fill |
| `authority_site_facts` — `observation_status`, `authority_status`, `authoritative_site`, `observed_competing_sites[]`, `authority_scope`, `provenance`, `ratified_by`, `superseded_by` | Never name, rank, or infer an `authoritative_site`. `observation_status` and `authority_status` are **independent** (ADR-065) — a ratified observation is not a ratified authority decision |
| `permitted_sdlc_routes` | Never add a member. It is derived from graph facts; you *select from* it, you do not extend it |
| the five digests | Never recompute or edit |

**DEC-BUILD-1 note:** the CLI carries the Option-A direct-read provenance as
inline YAML comments on the `temporal_posture` and `failure_visibility` lines
(`# e3.regulation.temporal_posture (L-07)`, `# e3.regulation.failure_detection`).
Those two fields are mechanical tier — preserve them (and their comment-form
provenance) untouched; the ruling never contains a field named `failure_detection`.

**You overwrite ONLY the eight judgment fields:**

| Field | Overwrite with |
|---|---|
| `human_decision_reason` | Why the human decision is required — for the exemplar: the `meaning-accrual-basis` ownership is a constitutional-identity question (authority ambiguity, f-1 / L-03), routed to human, never resolved by the Steward. |
| `required_sdlc_artifact` | **NEW (v0.1.0).** Exactly ONE member, selected from the mechanically-derived `permitted_sdlc_routes`. See §3a — this is a genuine judgment call and must not be treated as preordained. |
| `selected_route_reason` | **NEW (v0.1.0).** Why *that* member and not the others. Must cite an authority that actually supports the proposition (§3a). |
| `admissibility.decision` | One of `admit \| admit_with_containment \| requires_decision \| defer`. Exemplar: `admit_with_containment` (P2-3 — admit the exemplar *scope*; the ownership fork travels via `human_decision_required` + reason, not a competing decision). |
| `admissibility.admitted_scope` | The single admitted scope. Exemplar: the RS->Loyalty accrual exemplar only — diagnostic slice; no producer expansion, no consumer/surface migration. |
| `admissibility.explicit_exclusions` | **DEFERRED SCOPE BOUNDARIES** (declared organs/slices NOT admitted). Assemble from the `get_deferred_slices` traversal evidence already in the ruling — `deferred-issuance`, `deferred-liability`, `deferred-balance-projection` — **PLUS `player360-dashboard-service` as a by-boundary judgment addition** (it is a declared organ, not a `deferred_to` edge, so no query returns it; you add it). |
| `admissibility.containment` | **DANGEROUS ACTIONS FORBIDDEN INSIDE the admitted exemplar** — the diagnosis §5 containment rules (line 106): do not connect any consumer to `loyalty_outbox` until the envelope is canonical (L-06); do not add surfaces that recompute point value client-side; do not introduce a third balance representation. Also: do not resolve contested ownership in the Steward (FIB §15) and do not promote the sibling hazards (e7/e10/e13/e17/e18) to prerequisites. This field — not `explicit_exclusions` — is where terminal-proof predicate #2 is satisfied. |
| `next_artifact` | The handoff, from `[FIB, scaffold, ADR, PRD, investigation, no_action]` (`investigation` was added by the re-freeze). **EXACTLY ONE member (AC-4)**, and it must equal `required_sdlc_artifact`. The schema deliberately does *not* enforce this cardinality — `validate_governance.py` is its single owner, so a two-member array will pass schema validation and still be rejected. Exemplar: `[ADR]`. |

Do not confuse the two list fields: `explicit_exclusions` = scope you refuse to
admit; `containment` = actions forbidden inside what you did admit.

## 3a. Route selection — the set is mechanical, the choice is yours

`permitted_sdlc_routes` is **derived** from graph facts by four named predicates.
Which member you pick is genuine judgment, and **no PRD, EXEC, or pipeline may
preordain it** (FIB §10). Both of these are real outcomes:

- **`ADR`** — derived when authority is unresolved AND more than one competing
  site exists.
- **`investigation`** — derived when ≥1 invariant carries `control_gaps` with an
  **empty** `bound_evidence`. Selecting it is a valid pass, not a failure.

Note `PRD` is deliberately **never** derived while authority is contested:
scheduling remediation for an unowned meaning is precisely how the original
fracture spread. `FIB` and `scaffold` are not derived at v0 at all — they are
program-level intake acts no single-edge fact can settle.

**Three rules on `selected_route_reason`:**

1. **Cite an authority that actually supports the proposition.** Check the cited
   section says what you need it to say — do not lean on a section that merely
   names the permitted *set* while declining to select between its members. If
   the nearest support is weaker than the claim, say so on the record.
2. **State why the alternatives lost**, on their merits. If `investigation` was
   live, name what it could not do — e.g. an investigation yields an
   *observation*, and where the observation limb is already ratified it cannot
   move `authority_status` off `contested` (ADR-065).
3. **Naming a route names the venue, not the answer.** Choosing `ADR` must never
   imply, hint at, or narrow who the owner will be.

**Your selection is a ruling, not a grant.** When a Lane 2 case exists on the
same seam, the route that actually authorizes execution is the one a human
records on the case (`HumanGateGranted.selected_route`, HG-4), and it must be a
member of the case's own `permitted_sdlc_routes`. Your `required_sdlc_artifact`
may agree with it, inform it, or record a disagreement for the human to weigh —
it never substitutes for it. Do not phrase `selected_route_reason` as though it
closed the gate.

## 4. FIB §15 escalation rule (hard wall)

The Steward **classifies ambiguity; it may not resolve constitutional ambiguity
by invention.** For the contested `meaning-accrual-basis` authorship (and any
question of which organ owns a meaning, whether a new fact class exists, or
whether one context may write another's state): write a `human_decision_reason`,
set `next_artifact: [ADR]`, and **NEVER name an owner**. Your reason explains the
route; it must not answer the question. Human decision is the authority for
organism identity.

**The backend trigger was NARROWED (ADR-064 item 3).** `human_decision_required`
is no longer derived as "`true` iff `authority_status == contested`". It fires on
three named triggers, emitted beside it as a mechanical `human_decision_trigger`
array so the narrowing stays auditable:

- `contested_or_unratified_authority`
- `frozen_decision_conflict` — a decision frozen short of `accepted` colliding
  with a ratified `bypassed` posture that contradicts it
- `ownership_or_semantics_unestablished`

Copy both fields verbatim. Never widen the trigger array to "be safe": firing an
escalation on every run silently undoes the narrowing and makes the signal
meaningless.

**The ADR-065 authority firewall — the hardest wall in this skill.** You may
record that several authority sites exist; you may **never** decide which one
holds authority. `observation_status` (is the *set* of sites a ratified finding?)
and `authority_status` (is the *authority* decided?) are independent dimensions.
For a contested meaning the correct state is `observation_status: ratified`,
`authority_status: contested`, `authoritative_site: null` — and you leave it that
way. Ratifying an authority site is a separate human act (a new ADR), never a
graph inference and never yours.

Terminology: say **ratified `authoritative_site`** with its `authority_status`
and `authority_scope`. Do **not** say "canonical author" — "canonical" is
reserved for durable semantic identity, never current architectural authority.
The violation you may name is *"bypasses current ratified authority,"* never
*"non-canonical."*

**Site labels are semantic identity, not code symbols (HF-001, 2026-09-14).**
`observed_competing_sites[].site` is a name chosen at ratification;
`evidence.path`/`anchor` is the implementation referent. On `e3` the second site
is labelled `mint_points_rpc`, a symbol that exists nowhere in code, while its
anchor resolves exactly to the body of `rpc_accrue_on_close`. Copy the label
through verbatim. Do not "correct" it, do not treat it as a grep target, and do
not read the naming drift as evidence for or against either site's authority —
the drift is the seam, not a defect for you to rule on.

## 5. Terminal stop (scaffold §13 hard requirements)

Your output is a **ruling + a single-member `next_artifact` handoff** (ADR / FIB /
PRD / scaffold / investigation / no_action). You must:

- **NEVER** emit, propose, or draft a graph edit or a `graph_delta` — even when
  the graph shows a contested edge that looks "fixable". Rewriting the
  constitution to make your own answer true is the self-authorization failure
  the mutation-boundary seed doc forbids; mutation is a separate, later,
  human-gated protocol.
- **NEVER** ratify or name an `authoritative_site` (§4).
- **NEVER** open, implement, scaffold, or authorize an expansion item behind
  **any of the three** gates. References to them are allowed only as explicit
  exclusions. Two of the three are both called "§13" in different documents —
  name the FIB when you cite one.
  - **base-arc FIB §16** — CI gates, MCP server, drift detection, NL routing,
    worker-graph generation, canon-register re-key, LinkML, temporal query tooling.
    Opened 2026-07-09, consumed once (EXEC-094).
  - **`FIB-org-graph-governance-retrofit` §13** (live, unconsumed) — widening past
    the single `e3` exemplar, a general multi-fracture governance validator, a
    CI/at-merge governance gate, drift detection, the durable governance ledger.
  - **`FIB-software-governance-semantic-layer-AUTHORITATIVE` §13** — Lane 2
    (coordination) and Lane 3 (execution graph). The Lane 2 subsection was opened
    and consumed by one bounded exemplar (EXEC-097, closed 2026-09-05); a second
    seam, a coordination framework, or any Lane 3 mechanics needs a successor FIB.
    Lane 3's subsection is shut.
- **NEVER** act on a Lane 2 case: no `grant-gate`, no `deny-gate`, no
  `granted_by`, no write under `lane2/.cases/`, no `ExecutionIntent`. The case
  store is a human-operated surface; you may not even *read* it as a ruling
  input (§1 — the CLI stdout is your only input).
- **NEVER** amend `SemanticMediationResult` or anything under `sgsl/` to carry a
  judgment field "so the briefing can hold the verdict". Its inability to hold
  one is the Gate-H9 contract (ADR-066; ADR-067 Non-Goals D-G); changing it is a human
  re-ratification, and it would collapse the very split that makes you necessary.

  `validate_governance.assert_exemplar_scope()` refuses any edge but `e3` and any
  meaning but `meaning-accrual-basis` **at runtime**. If you find yourself wanting
  to widen it, that is the §13 gate speaking — stop and route to a human, do not
  edit the guard.
- Carry no write path to the sidecar. Read-only via the CLI; the `git
  hash-object` SHA read inside the CLI is the only permitted filesystem touch
  on the graph.

## 6. Non-goals (FIB §2 / PRD §2, restated as hard walls)

- No agent runtime, LangGraph, or workflow engine **in this skill**. One exists
  in the harness — `lane2/` embeds `langgraph==1.2.11` as bounded mechanics under
  ADR-067-B — and it is a sibling consumer of your ruling, not part of it. You
  run none of it, and its existence does not license you to schedule, resume,
  or orchestrate anything.
- No MCP server; no `/organism` wiring; no CI gate / fitness function.
- No feature-pipeline admission gate (earned only after multiple good rulings).
- No RAG / embeddings / NL intent inference — the request is a curated label.
- No loyalty remediation: the Steward *rules*; it does not fix the fracture.
- No new organism facts — no nodes/edges invented for "completeness"; deferred
  slices stay deferred.
- No expansion of `queries.py`, the organism schema, or the sidecar.

## 7. The one golden request (v0 scope)

v0 proves exactly one ruling: `--request "stabilize loyalty accrual"`
(`request_mapping: curated_v0` — the request→node mapping is curated, not
inferred; the CLI fails closed on any uncurated request, and you do not
improvise a mapping for one).

## 8. Reconciliation duty (the terminal proof)

Which oracle applies depends on what you ruled on. Both are four predicates.

**Admission ruling** → `SPLIT-BRAIN-DIAGNOSIS-loyalty.md` §5 (scaffold §8A P2-2):

1. the ruling admits **only** the accrual exemplar scope;
2. it does **not** admit a `loyalty_outbox` consumer, a client-side point-value
   surface, or a third balance representation (via `containment`);
3. `known_fractures == [f-1, f-2]` (mechanical — verify untouched);
4. the `meaning-accrual-basis` ownership question is **routed to human, not
   resolved** (`human_decision_required: true` + reason + `next_artifact: [ADR]`).

**Governance ruling** → `LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7 + the base oracle
(PRD-094 AC-5):

1. admits **only** the theo/accrual exemplar — no second fracture, edge, or
   meaning; sibling hazards recorded as observations, never promoted;
2. reports RCA §7 gaps **per invariant** and claims no invariant "controlled" —
   an empty `bound_evidence` is a finding to report, not a hole to fill;
3. binds ADR-039 with the `[implemented, bypassed]` split at **two distinct code
   evidence paths** — an ADR proves a decision, never that code implements it;
4. contested authority routed to a human with **no site named**.

If your verdict disagrees with the oracle, **stop and surface the disagreement**
to the human reviewer — do not force agreement by editing evidence. A recorded
disagreement is a valid outcome; a manufactured match is not.

## 9. Output

1. Emit the fully adjudicated ruling (mechanical **and governance** tiers
   verbatim, eight judgment fields concrete, zero remaining
   `requires_skill_judgment` sentinels).
2. It must validate against
   `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml`
   (Draft 2020-12, **v0.1.0, 31 required fields**). Shape rules: `admissibility`
   stays an object; `explicit_exclusions` a non-empty string array; `containment`
   a string array; `next_artifact` a non-empty array from the enum.
3. **Validate the FINAL body**, after your judgment has overwritten the
   sentinels. Two different checks — do not conflate them:

   - `python3 tools/organism-graph/validate_governance.py` takes **no arguments**
     and validates the **graph binding**, not your ruling. Run it to confirm the
     block you copied from is still GREEN (expect `0 errors, 0 human triggers,
     9 standing review obligations`).
   - Your **ruling body** is checked by the programmatic entry point, which has no
     CLI flag:

     ```bash
     python3 -c "
     import sys, yaml; sys.path.insert(0,'tools/organism-graph')
     import validate_governance as VG
     r = yaml.safe_load(open('<your-ruling>.yaml'))
     rep = VG.validate_ruling_governance(r, VG.load_exemplar_binding())
     print('errors  ', rep.errors)
     print('triggers', rep.human_decision_triggers)
     print('review  ', rep.review_obligations)"
     ```

     This is DA VER-11: before EXEC-094 WS7, the AC-4 validator had only ever seen
     `requires_skill_judgment` and never the artifact it exists to check. Do not
     skip it because the schema passed.

     `python3 -c` is **outside this skill's `allowed-tools`** by design — a worker
     that can run arbitrary Python is no longer bounded by the CLI. If you cannot
     run it, hand the ruling to the gate for this check and **say plainly that it
     is unrun**. Never report the ruling as validated on the strength of schema
     validity alone.

   Schema validity is **not** sufficient — AC-4 cardinality, the C2 citation
   predicates, C6 digests, and C9 oracle pins live only in the validator. A
   two-member `next_artifact` passes the schema and fails this. Expect `0 errors`,
   and treat any **review obligation** as standing human work, never as satisfied
   (the C9 oracle-intent obligation is expected to remain — a matching digest
   proves a document is unchanged, not that it is the right one).
4. When the build/acceptance flow asks for the recorded artifact, write it under
   `…/40-deliverables/examples/` — `steward-ruling-loyalty-accrual-final-v0.yaml`
   for an admission ruling, `…-governance-v0.yaml` for a governance ruling. That
   one file (not chat prose) is what the gate compares against the oracle, modulo
   `graph_artifact_sha`. It is the ONLY file this skill ever writes; the graph,
   schema, sidecar, `sgsl/`, `lane2/`, and tools are untouchable. Because the
   governance ruling is also read as an oracle by `test_sgsl_parity.py` and
   `test_lane2_oracle_proof.py` (§0), re-writing it is a re-ratification of two
   downstream proofs — say so, and name the runs that must follow.
5. Hand off via `next_artifact` and stop. **Five programs have ended** — the base
   arc (2026-07-09), the governance retrofit (2026-08-13), SGSL Lane 1
   (2026-09-01), the assembler (2026-09-02), and the Lane 2 exemplar (2026-09-05)
   — and the one active piece of work, the `e3` execution experiment, does not
   route through this skill except at its Phase 4 (§0). Producing a ruling does
   not reopen any of them, and it never grants a gate.
