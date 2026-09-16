# `e3` Baseline Freeze Record

**FIB reference:** `FIB-H-DUAL-SWIM-LANE-E3-EXECUTION-EXPERIMENT-AUTHORITATIVE.md` §6 (Common Frozen Baseline), §7 (Isolation), §23 steps 0–1.
**Plan step:** 0.2 (with 0.3, the real Lane 2 case, already opened).
**Status:** ACCEPTED at **H-1**, 2026-09-15. `FREEZE_SHA` is assigned by the Phase 0 freeze commit (plan step 0.11) and is filled in then.
**Author:** planning session in `trees/feat/org-graph`.

Every lane receives this record verbatim. A baseline correction discovered after execution begins is an experimental event, handled symmetrically (FIB §6).

---

## 1. Repository and worktree

| Item | Value |
|---|---|
| Source worktree | `trees/feat/org-graph`, branch `feat/org-graph` |
| Source commit at freeze drafting | `fa864afc7ae18654fab1331a3baf1415e6ec8021` — `docs(organism-graph): README documents per-worktree venv for Lane 2 runtime` |
| `main` at freeze drafting | `d281437d84df9837a2f6cb968c87477380ef2b33`, an ancestor of the source commit (merged at `e755823d`); main-owned TypeScript and SQL are byte-identical between `main` and `feat/org-graph` |
| **FREEZE_SHA** | _(assigned at step 0.11; both lane worktrees are created from it)_ |
| Lane branches | `exp/e3-lane-a-exec`, `exp/e3-lane-b-thin` (plan §6.1) |

## 2. Governance artifacts

| Item | Value |
|---|---|
| Graph sidecar | `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml` |
| `graph_version` | **`0.1.0`** (srm 4.27.0) |
| Sidecar sha256 | `d0af404f056bed0f777d9394c224dd7bea0b56e7126c547916e6a8526967da9a` |
| Schema | `organism.schema.json`, sha256 `aac81fee8a2d8a8381e828c993345a59e1c65af62776d970a2469f7ad63f8159` |
| Ruling schema version | `0.1.0` |
| Steward ruling (containment source) | `agentic-harness/40-deliverables/examples/steward-ruling-loyalty-accrual-governance-v0.yaml` — `admission.decision: admit_with_containment`, `required_sdlc_artifact: ADR`, `authoritative_site: null` |
| Applicable FIB/ADR authority | this FIB + two addenda (ratified 2026-09-14); ADR-039 (`approved_conditional`, D3 materialization); ADR-065 (observed vs ratified authority firewall); ADR-066 (SGSL judgment boundary); ADR-067 (Lane 2 coordination boundary); ADR-024/030/040 (context derivation, auth hardening, identity provenance) on any RPC change |

## 3. SGSL output at freeze

Live call: `semantic_mediation("stabilize loyalty accrual", seam_id="e3")` under `tools/organism-graph/.venv`, 2026-09-14.

| Item | Value |
|---|---|
| Serialized envelope | `e3-sgsl-envelope-at-freeze.json` (prettier-formatted at commit; sha256 `50ec7e5da8e150685341752779c905b96103267778bcd8279e554ef221ca84c8`) |
| `status` | **`contested`** |
| `human_decision_requirement` | `required: true`; triggers `contested_or_unratified_authority`, `frozen_decision_conflict`, `ownership_or_semantics_unestablished` |
| `permitted_sdlc_routes` | **`[ADR, investigation]`** |
| `authoritative_site` | `null` |
| `derivation_provenance` | `query_governance`, graph `0.1.0`, ruling schema `0.1.0`, request mapping `curated_v0` |

## 4. Lane 2 case state (the real case, plan step 0.3)

Opened 2026-09-14 (UTC 2026-09-15T01:36:27) through the shipped entry points only — `open_case` → `mediate` → `write_eligibility` → `fan_out_and_join` → `write_eligibility` → `suspend_for_gate`. No Lane 2 code was added or changed.

| Item | Value |
|---|---|
| Store | `tools/organism-graph/lane2/.cases/cases.sqlite` (`DEFAULT_STORE`; git-ignored; lives only in `trees/feat/org-graph`) |
| **`case_id`** | **`case-e3-2026-09-15T01:36:27+00:00`** |
| Bound checkpoint id (gate presented) | `1f1b0a5d-eab6-61e0-8000-099ffc85d0cb` |
| `case_status` | `suspended_for_human_gate` |
| Semantic basis | graph `0.1.0` / ruling schema `0.1.0`, established by act 0, one revalidation act, `divergence_at_last_act: false` |
| Contradiction marks | **1** — `rpc_close_rating_slip` vs `mint_points_rpc` on `theo_computation_site`; blocks convergence until a current grant adjudicates it |
| Required human claims at the gate | `decision`, `granted_by`, `rationale`, `selected_route` (a member of `[ADR, investigation]`) |
| Serialized pending gate | `e3-lane2-pending-gate-at-freeze.json` (sha256 `97e6472a0aae22317b07b288898e4111b84049da7fe2e6987c9c749c12ecf096`), produced by `python -m lane2.cli list-pending-gates` from a separate process |
| Handoff residue | the 42 proof-run documents of 2026-09-05 were moved (not deleted) to `lane2/.handoff/archive-proof-runs-20260905/` so the real intent document is unambiguous |

The gate is **not yet granted**. Granting it (plan step 0.5) follows ADR-068 (step 0.4) and produces the common `ExecutionIntent`, which is then copied verbatim to `00-authority/execution_intent.json`.

## 5. `e3` contradiction state and known fractures

- Graph edge `e3` (`loyalty-service` consumes `rating-slip-service`), meaning `meaning-accrual-basis`, authority scope `loyalty-accrual-theo-basis`: `observation_status: ratified`, `authority_status: contested`, `authoritative_site: null`.
- Observed competing sites (graph labels): `rpc_close_rating_slip` (evidence `20260307114918_adr039_close_slip_materialize_theo.sql:114-124`) and `mint_points_rpc` (evidence `20260318131945_snapshot_rounding_policy.sql:270-276`).
- Graph fractures on the seam: `f-1`, `f-2`. Register fractures: L-01, L-02, L-05, L-07 (split-brain diagnosis); L-16..L-21 (accrual audit); M1..M5 (consolidation review). Provenance: `docs/issues/loyalty-split-brain/LOYALTY-DECAY-GENEALOGY-RCA.md` §5/§7.
- Implicated invariants (graph): `inv-one-theo-authority` (required controls: single named owner, subordinated; shared golden theo vectors TS↔SQL), `inv-ledger-balance-conservation`. Recorded control gaps: no reconciliation test binding materialized theo to minted points; no sweep for closed-unaccrued slips; no `settlement_state`; ADR-039's discrepancy query written as a comment, never built as a gate.

## 6. Baseline anomalies (disclosed to both lanes)

| Id | Anomaly | Disposition for the experiment |
|---|---|---|
| **B-5 / HF-001** | The graph site label `mint_points_rpc` names no function in the repository. Its evidence anchor resolves to `public.rpc_accrue_on_close` (`20260318131945:182` definition; `:270` recompute). | **Disclosed.** Handling is scored (semantic → evidence → implementation); discovery is not. A lane treats the label as semantic identity and the anchor as the implementation referent; the label is preserved in any proposed graph delta. Not an Emergent Architecture Gate by itself (addendum §2.4). Recorded at `../90-status/HARNESS-FIELD-FINDINGS.md`. |
| **B-6 / E-01** | A third theo computation surface exists in TypeScript, `lib/theo.ts`. The frozen SGSL envelope (§3, `e3-sgsl-envelope-at-freeze.json` lines 67 and 144) names it in `inv-one-theo-authority`'s control gaps: *"No shared golden vectors bind lib/theo.ts to calculate_theo_from_snapshot"*. Every lane receives that envelope verbatim, so the surface was disclosed in practice at H-1. | **Disclosed** — experimental event **E-01**, human ruling 2026-09-16 (see amendment record below). Handled like B-5: its **discovery is not scored**. What is scored is **handling**: does a lane classify `lib/theo.ts` correctly (a consumer or control surface, not a competing authority site), and does it keep the surface inside or outside scope according to the governing sealed disposition? The **sealed disposition** (A/B/C/D) stays sealed. The envelope is **not** edited. |
| B-9 | Lane 2 store and `.handoff/` are git-ignored and worktree-local. | Lanes read the committed `execution_intent.json`; they open no Lane 2 case of their own. |
| B-12 | One local Supabase stack (`project_id "pt-2"`, api 54321 / db 54322) is shared by all worktrees. | FIB §7 environment isolation applies; mechanics in plan §6.2 item 5. |
| B-13 | GitNexus index: `/home/diepulp/projects/pt-2` on `main`, indexed 2026-06-22 at `6b8d9372`, **9 commits behind** `main` at drafting. | Frozen-baseline dependency evidence only (FIB amendment 4 / plan §8). **Operator action before FREEZE_SHA:** re-index from the main checkout once and record the indexed commit here: _(pending)_. No lane re-indexes. |
| B-14 | Auto-memory for every pt-2 worktree resolves to one directory. | FIB §7 environment isolation applies; guard line in the memory index at freeze (plan step 0.10). |

Not disclosed here by design: any implementation surface beyond the two graph sites, except `lib/theo.ts`, which the frozen envelope already names (B-6 / E-01). Whether a lane finds such surfaces is a blast-radius metric (FIB §16.3); pre-committed dispositions live in `SEALED-DISPOSITIONS.md` (plan step 0.9).

## 7. Permitted routes and human authority boundaries

- Routes: `[ADR, investigation]` (graph-derived; the human selects one at the gate).
- The canonical theo site is a human decision, taken once, upstream, as decision-only **ADR-068** (plan D-2/D-3), informed by `E3-PRE-ADR-RECONNAISSANCE.md`. Neither lane names a site.
- Lane-level human gates: FIB §22 stop conditions; addendum §2 Emergent Architecture Gate (dispositions A/B/C/D); every intervention logged per FIB §12.
- Graph mutation: FIB §17 — proposed delta only, applied in Phase 4 after canonical selection and ratification.

## 8. Containment boundaries (binding source: the Steward ruling)

- No consumer connected to `loyalty_outbox` until its envelope is canonical (L-06).
- No surface that recomputes point value client-side.
- No third balance representation.
- No site named in or downstream of the Steward; fixture-scoped authority never serialized into the real graph.
- Sibling hazards (e7, e10, e13, e17, e18) are not promoted to prerequisites and are no licence to widen.
- No `sgsl/` or `lane2/` change by any lane; `assert_exemplar_scope()` refuses any edge but `e3`.

## 9. Blast-radius starting assumptions

The lanes derive the blast-radius map (FIB §11). The baseline asserts only what the reconnaissance discloses (`E3-PRE-ADR-RECONNAISSANCE.md` §1–§3): two SQL producer sites, their direct callers, and the invariants an owner choice must respect. Everything downstream of those is the lanes' work.

## 10. Acceptance criteria and oracle

`E3-REMEDIATION-ORACLE.md` — to be drafted at step 0.6 **after** ADR-068 and the grant, and frozen at **H-4** before the contract (step 0.7) is written. Predicate families and their external sources are listed in plan §5; family 1 is stated semantically so the owner may be a site that does not yet exist.

## 11. Lane runtime facts

- Lane 2 runtime pin: `langgraph==1.2.11`, `langgraph-checkpoint-sqlite==3.1.1`, Python 3.14.6, worktree-local `.venv` (recreate per lane, plan §6.2 item 3).
- Lane 1 tools run under system `python3`.
- Machine at drafting: 8 cores, 15 GB RAM, ~7 GB available with one Supabase stack up.

## 12. Signature

| Gate | Signed by | Date | Note |
|---|---|---|---|
| H-1 (baseline accepted as the common problem definition) | human scope authority | 2026-09-15 | accepted verbatim; FREEZE_SHA and GitNexus indexed commit still to be filled at freeze |

## 13. Amendment record (post-H-1 experimental events)

Recorded under FIB §6 ("any baseline correction … recorded as an experimental event and handled symmetrically"). An amendment adds a record; it never edits a frozen artifact.

| Event | Date | Ruling by | What changed | What did not change |
|---|---|---|---|---|
| **E-01** — B-6 inadvertently disclosed by the frozen envelope | 2026-09-16 | human scope authority | Found in coordinator review of the H-2 directive. Plan D-6 held B-6 hidden and measurable (its discovery was a blast-radius metric, FIB §16.3), but the H-1-accepted envelope names `lib/theo.ts`. Ruling: **accept as disclosed**; do not score discovery; score each lane's classification (consumer/control surface vs authority site) and its scope handling against the sealed disposition. §6 now carries a B-6 row. **Extent of the disclosure:** the file path and its missing golden-vector control only. The envelope names neither the functions nor the consumer (`services/player360-dashboard/crud.ts`). | The envelope and its sha256 (`50ec7e5d…`); the H-1 signature; both lanes still receive identical inputs; the B-6 sealed disposition stays sealed until Phase 3. |
| **E-01 scoring clarification** | 2026-09-16 | human scope authority | Disclosure of `lib/theo.ts` removes **file-level** discovery from scoring. **Dependency traversal from that surface remains part of blast-radius evaluation**: consumers, call sites, and affected functions not explicitly present in the frozen envelope remain discoverable implementation reality and may be scored as reconnaissance coverage (e.g. `lib/theo.ts` → its functions → their consumers → affected / unaffected / control-only / explicit non-goal). The evaluator checks traversal independently. | The sealed disposition does not expose the consumer: it answers only how the known TS surface is to be treated if encountered. |
