# Constitutional Graph Steward — Skill & Graph Introduction: Efficacy Evaluation

> **Status:** Evaluation (post-arc). Independent of the arc's own acceptance test.
> **Date:** 2026-07-17
> **Question:** Does the Steward ruling (`steward-ruling-loyalty-accrual-final-v0.yaml`) *substantiate or refute* the claims produced by the pre-graph loyalty investigation, does it *surface new issues*, and — therefore — how *efficacious* was introducing the graph + Steward skill into the system?
> **Method:** 3 parallel evidence agents (pre-ruling claims inventory; Steward/graph machinery trace; independent code verification against the live codebase, blind to the docs) + the `agentic-harness-authority` model + the diagnosis proof-oracle (`SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`).
> **Evidence base:** `steward_report.py`, `D3LT-ORGANISM-GRAPH-v0.yaml` (SHA `7b32b4c3…` — verified match), `test_steward_report.py`, the `constitutional-graph-steward` SKILL, and the pre-graph artifacts under `trees/ref/loyalty-canon/docs/issues/loyalty-split-brain/`.

---

## 0. One-paragraph verdict

The ruling **substantiates** the pre-graph investigation and **refutes nothing** — it is a faithful, schema-validated, deterministically-gated *compression* of an investigation that already existed. It **surfaces no new loyalty issue**; its only net-new observation is topological (five sibling edges share a null-recovery-owner gap the loyalty-scoped humans could not see). Independent code verification confirms the underlying fractures are **real, not document-asserted**. The honest efficacy split: as an **admission-control gate** the graph+Steward is efficacious and does exactly what the arc claimed — deterministic, fail-closed, human-escalating, containment-faithful. As a **discovery/diagnosis engine** it is redundant with, and lossier than, the 6-agent split-brain investigation that preceded it — and because the graph was *hand-transcribed from that investigation*, its "confirmation" of §5 is partly **circular**: the acceptance test measures transcription fidelity + skill judgment, not independent re-derivation. The introduction was worth it **for what it is** (a reproducible gate), not for what the metaphor implies (an organism that finds its own diseases).

---

## 1. What each layer actually produced

| Layer | Produced by | Output | Fidelity |
|---|---|---|---|
| **Investigation** | 6 parallel `split-brain-authority` agents + accrual-authority audit (pre-graph) | 15 fractures (L-01..L-15) + 6 audit fractures (L-16..L-21) + 5 sibling hazards (M1–M5), 12 invariants, P1–P7 proof obligations, empirical Symptom-B test (4/4) | High, specific, code-cited |
| **Graph** | Human transcription → `D3LT-ORGANISM-GRAPH-v0.yaml` | 17 organs, 22 edges, 8 fractures, 9 invariants; loyalty exemplar = `e3`, `meaning-accrual-basis` (contested), `f-1` (`l_codes: L-03,L-06,L-07`), `f-2` (gates A–E FAIL) | Lossy compression of the investigation |
| **CLI** | `steward_report.py` (deterministic) | Mechanical tier concrete + 6 judgment fields as `requires_skill_judgment` sentinels | Faithful, fail-closed, read-only |
| **Skill** | `constitutional-graph-steward` (judgment) | `admit_with_containment`, 4 exclusions, 5 containments, `next_artifact:[ADR]`, names no owner | Faithful to §5 + FIB §15 |

The critical structural fact (confirmed by the machinery agent): **the graph is a hand-authored YAML projection of a markdown constitution, which is itself a human synthesis of the SRM + this very diagnosis.** Every graph fact carries a *resolvable documentary evidence path*, but the validator checks only that the path exists — not that the cited anchor substantiates the claim. `f-1 → violates → inv-01/inv-09` is an *authored edge*, not a computed one.

---

## 2. Substantiate / refute — claim-by-claim reconciliation

The ruling represents a **strict subset** of the investigation. Legend: ✅ represented in the ruling · ➖ dropped from the ruling's surface (survives only as a pointer via `f-2`/`l_codes`, or as deferred scope) · **[code]** = independently confirmed real by the blind codebase agent.

### 2a. Claims the ruling SUBSTANTIATES (represented)

| Pre-ruling claim | Ruling element | Independent code verdict |
|---|---|---|
| Contested dual authorship of the accrual basis at the settlement boundary (C-8, C-9) | `meaning-accrual-basis` `contested: true`, two `authors` edges (RS + Loyalty) | **[code]** CONFIRMED — theo computed in ≥4 sites, formula duplicated SQL vs `lib/theo.ts` |
| Narrow rating-slip exemplar only; Player 360 + issuance over-scoped (C-59/60/61) | `admitted_scope` = accrue-on-close slice only | n/a (scope judgment) |
| Do not connect a consumer to `loyalty_outbox` until envelope canonical (L-06, C-44) | `containment[0]` | **[code]** CONFIRMED — base accrual emits to no outbox; only promo/coupon/cadence write it |
| Do not add surfaces that recompute point value client-side (C-12, C-47) | `containment[1]` | **[code]** CONFIRMED — live estimators recompute theo independently |
| Do not introduce a third balance representation (C-35, C-47) | `containment[2]` | **[code]** ledger + `current_balance` are genuinely single-source; a SUM-projection DTO *would* be a third rep |
| Contested ownership routes to a human, no owner invented (C-63 partial, FIB §15) | `next_artifact:[ADR]`, `human_decision_required: true`, "names no owner" | n/a (governance routing) |
| Deferrals: issuance, liability, balance projection, Player 360 (C-28/40/64) | `explicit_exclusions` (4 members) | **[code]** all four exist and are unwired to the minting path |

**On the arc's own four acceptance predicates, the ruling passes 4/4** (admits only the exemplar / forbids the three dangerous connections / `known_fractures == {f-1,f-2}` / ownership routed to human). This is real and verified — the containment block reproduces diagnosis §5's containment rule almost verbatim.

### 2b. Claims the ruling DROPS (not on its surface) — the fidelity cost

These are **S4 (implementation-blocking) or code-confirmed** fractures the investigation named explicitly, which the ruling does **not** enumerate. They survive only as an opaque pointer (`f-2: "gates A–E FAIL"` and `f-1.l_codes`), invisible to a reader of the ruling alone:

| Dropped claim | Sev | In code? |
|---|---|---|
| **M1 / 5th theo path** — ADR-039 `computed_theo_cents` materialized at close but *unconsumed by the minting path* (C-46) | S3–S4 | **[code] INDEPENDENTLY RE-FOUND** — accrual recomputes theo; the materialized column is read only by measurement/discrepancy |
| **Theo formula duplicated across languages** (SQL vs `lib/theo.ts`) — the strongest real fracture | — | **[code] CONFIRMED**, plus a prior unit-mismatch bug already recorded (`20251231160008_fix_house_edge_unit_mismatch`) |
| **L-18 silent-zero settlement** — missing/malformed policy → award 0, no integrity signal (C-18) | S4, prod-proven | consistent with code (BFF conv-rate default 0) |
| **L-20 non-atomic fire-and-forget settlement** — close writes nothing loyalty; accrual is a swallowed browser promise (C-24/25) | S4, LIVE | **[code] CONFIRMED** — accrual is a separate `/api/v1/loyalty/accrue` call, decoupled from close |
| **L-01/L-02 valuation re-pricing** — liability snapshot re-prices held points, live in shift-report PDF (C-23/39) | S4, LIVE | **[code]** liability RPC sums `current_balance × is_active rate` |
| **L-16 policy-default split-brain / house_edge unit hazard** (C-10/11) | S4 | **[code]** two-unit CHECK still admits both forms |
| **M2/M3/M5** — Recognition cross-context writer, divergent reward-issuance models, 6 cache writers under an unlocked race (C-42/43/45) | S3–S4 | **[code]** consistent |
| **L-05 absent reversal RPC, L-08/L-09 mid-session reason + spoofable staff** (C-48/49) | S4 | not re-checked |
| **12 non-negotiable invariants, P1–P7 proof obligations, 4-posture temporal taxonomy** (C-53/57/20) | — | n/a |

**Interpretation.** This is loss *by design* — the ruling is a bounded admission gate for one exemplar, not a fracture catalogue. But the consequence is concrete: the single most important, code-confirmed fracture (theo computed in four places; the ADR-039 materialization ignored by the minting path) is **not visible anywhere in the ruling**. A downstream reader who trusts the ruling as the loyalty picture would miss it. The graph's `f-1.l_codes` = `[L-03, L-06, L-07]` even *mis-weights* the emphasis: L-03 (balance aggregate) is, per independent verification, the **cleanest** part of the system (ledger + balance are single-source), while the actual fire — theo-formula duplication — maps to L-07/L-18/L-21/M1, only one of which (L-07) is cited.

### 2c. Claims the ruling REFUTES

**None.** The ruling contradicts no pre-graph claim. The one *tension* (not a refutation): the pre-graph `DIRECTION-ALIGNMENT` down-graded the single-interpreter ownership question to a **consolidation invariant (drift removal), explicitly NOT an ADR** (C-63), reserving a possible short ADR only for the settlement-lifecycle choice. The Steward, applying FIB §15 mechanically (`authority_owner: contested` ⇒ `human_decision_required: true` ⇒ `next_artifact:[ADR]`), **re-opens** ownership as ADR-worthy. Whether that is a safety feature (forces explicit human ratification of an owner the humans only *proposed*) or friction (re-litigates settled analysis) is itself a human call — but it is a genuine divergence worth flagging.

---

## 3. Did the ruling surface NEW issues?

**Substantively, no.** Every fracture, containment, and exclusion in the ruling pre-existed in the investigation the graph was transcribed from. The graph cannot surface what was not authored into it, and it was authored *from* the diagnosis.

**One structural exception.** `observed_sibling_hazards: [e7, e10, e13, e17, e18]` is computed mechanically as `find_edges_without_recovery_owner` minus the affected edge — i.e. *every constitutional edge in the whole 17-organ mirror that shares `recovery_owner: null` with `e3`* (Finance→MTL, Player→Visit exclusion, sources→Measurement, finance_outbox, loyalty_outbox). This is a **system-wide pattern a loyalty-scoped investigation structurally could not produce** — the six split-brain agents were pointed only at loyalty. It is the single genuinely additive contribution of the graph lens.

Two caveats on that contribution: (1) it is *coarse* — a topological "these five edges also lack a recovery owner," not the domain-specific M1–M5 contamination the human review found; and (2) it is **recorded, never promoted** — the ruling correctly refuses to convert it into prerequisites. So the graph adds a wide-but-shallow signal, exactly inverse to the human review's narrow-but-deep one.

---

## 4. Efficacy of the skill + graph introduction

Judged against three different jobs, because the answer differs sharply by job:

| Job | Efficacy | Basis |
|---|---|---|
| **Admission-control gate** ("preserve organism identity before workers are delegated") | **HIGH ✅** | Deterministic curated-request→node mapping; 8 read-only traversals; SHA-pinned frozen graph; schema-validated fail-closed output; `human_decision_required` **mechanically forced** true on contested authority (§15 cannot be forgotten); a regex harness that *proves* the ruling names no owner; containment lifted verbatim from §5. This is the thesis — "v0 proves one ruling, not a platform" — and it is met. |
| **System-wide lens** | **MODEST ✅** | The 17-organ mirror surfaces the shared null-recovery-owner topology across 5 edges — the one thing loyalty-scoped humans could not see. Wide but shallow; recorded not acted. |
| **Discovery / diagnosis engine** | **LOW / REDUNDANT ⚠️** | Found nothing new about loyalty and *dropped* several code-confirmed S4 fractures (theo duplication, non-atomic settlement, silent-zero, 5th theo path). Discovery was done by the 6 split-brain agents + audit; the graph re-expresses a subset of their output. |

### The circularity caveat (most important honesty point)

The arc's acceptance test is *"reconcile the ruling against `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5` on four predicates."* But the graph's `f-1.l_codes`, the contested `meaning-accrual-basis`, and the containment strings were **authored by reading that same §5.** So the test largely measures **transcription fidelity + the skill's bounded judgment**, not the graph's ability to independently derive fractures. Passing 4/4 proves the pipeline can faithfully *carry* a known diagnosis into a gated, machine-checkable, human-escalating ruling. It does **not** prove the graph can *find* a diagnosis. The independent codebase agent — the only truly blind check in this whole chain — is what actually establishes that the fractures are real; the graph did not establish that, it inherited it.

### Cost posture

The graph is hand-authored and hand-maintained; its evidence discipline guarantees *resolvable paths*, not *substantiated claims*; its own drift self-test reconciles organs "by count of §-sections only" and defers renames to human review. So the ongoing cost is a **human-maintained transcription that can silently drift from both the constitution and the code**, with integrity guarantees that cover reproducibility of *reading*, not correctness of *content*.

---

## 5. Bottom line & recommendation

1. **Substantiated, not refuted.** The ruling confirms the pre-graph investigation on all four acceptance predicates, and independent code verification confirms the underlying fractures are real. Nothing is refuted.
2. **No new loyalty issue surfaced.** The graph re-encoded a subset. Its only additive signal is the coarse, system-wide null-recovery-owner topology.
3. **Efficacy is real but narrow.** The introduction succeeds as a *deterministic, fail-closed, human-escalating admission gate* — genuinely useful, and hard to get from prose. It does *not* succeed as a discovery engine, and its "confirmation" of the diagnosis is partly circular by construction.
4. **The gate is lossy in a way that matters.** The strongest code-confirmed fracture (theo computed in four places; ADR-039 materialization unconsumed by the minting path) is invisible in the ruling, and `f-1.l_codes` mis-weights toward the cleanest subsystem (L-03 balance). If the graph is to be trusted as more than a gate, `f-1` should be re-authored to cite the formula-fork / silent-zero / 5th-theo-path fractures (L-18/L-21/M1) that independent code verification ranks highest — and the balance-aggregate emphasis (L-03) softened.

**Net:** introducing the graph + Steward was worth it as an *identity-preserving gate over an already-completed investigation*. It should be presented and future-scoped as **admission control**, not as a fracture-finder — and the §16 expansion gate should stay closed until a ruling is produced against a graph fact the humans had **not** already written down, which would be the first real test of the discovery claim.

---

## Appendix — evidence provenance

- **Graph machinery / mechanical-vs-judgment tier / SHA match:** `tools/organism-graph/steward_report.py` (build_ruling L172-298; `human_decision_required` derivation L250; sentinels L289-297), `load_graph.py` (freeze L103), `validate_graph.py` (`check_evidence` L139-156, drift self-test L288-338), `D3LT-ORGANISM-GRAPH-v0.yaml` (git-blob SHA `7b32b4c32a99ecca5746f3eb8bc3231e42952afe` — exact match to ruling).
- **Pre-ruling claims (68 catalogued):** `trees/ref/loyalty-canon/docs/issues/loyalty-split-brain/` — `SPLIT-BRAIN-DIAGNOSIS-loyalty.md`, `core-loop-stabilization/{CORE-LOYALTY-AUTHORITY-CONSOLIDATION-PROPOSAL, LOYALTY-ACCRUAL-AUTHORITY-AUDIT, DIRECTION-ALIGNMENT, *REVIEW}.md`, `LOYALTY-CANONIZATION-REMEDIATION-STRATEGY.md`, `SYSTEM-CANON-PROPAGATION-REGISTER.yaml`.
- **Independent code verification (blind to docs):** SQL `calculate_theo_from_snapshot` (`20251213010000_prd004_loyalty_rpcs.sql`) vs TS `lib/theo.ts:78,101,158`; `rpc_accrue_on_close` (`20260304172336_prd043_d2…:98-100`); ADR-039 materialization (`20260307114435/114918/115101`); `loyalty_outbox` promo-only writers; `player_loyalty.current_balance = SUM(loyalty_ledger.points_delta)`.
- **Proof oracle & model:** `SPLIT-BRAIN-DIAGNOSIS-loyalty.md §5`; `agentic-harness-authority` skill (invariant §12, mechanical/judgment split, FIB §15/§16 boundary).
