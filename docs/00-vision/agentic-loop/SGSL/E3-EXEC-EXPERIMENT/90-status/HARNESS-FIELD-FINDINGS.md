# Harness Field Findings — `e3` execution experiment

**Evidence class:** B — harness efficacy (addendum `FIB-ADDENDUM-EMERGENT-ARCH-GATE-HARNESS-FIELD-TEST` §4).
**Record shape:** addendum §3.3 (symptom, trigger, expected, actual, effect, safe-to-continue, workaround, exemplar-local vs structural).
**Rule:** findings are recorded when observed and are never generalized into harness machinery by this arc (addendum §3.4). HF-001 was recorded **before the experiment started** and stands independently of the Lane A / Lane B result. Later findings are appended by the lanes (in their own worktree logs) and consolidated here by the Phase 3 evaluator.

---

## HF-001 — Graph site label is semantic; evidence anchor carries the implementation referent

**Recorded:** 2026-09-14, pre-freeze, by the planning session in `trees/feat/org-graph` @ `fa864afc`. Ratified as a finding with the plan approval (plan §12 amendment 3).
**Classification:** harness efficacy — **positive result with an exposed seam**; not a failure of semantic mediation.

| Field | Record |
|---|---|
| **Observed symptom** | The organism graph's `e3.authority_site.observed_competing_sites[1].site` is `mint_points_rpc`. No function, RPC, TypeScript symbol, or migration by that name exists in the repository (`supabase/migrations`, `services/`, `app/`, `hooks/`, `lib/`). The name appears only in governance artifacts, SGSL fixtures/examples, and Lane 2 tests. |
| **Triggering condition** | Planning the experiment required resolving both competing producer sites to implementation reality (POST-LANE-2-SEQUENCE-GUIDE Step 2; FIB §11). A repository grep for the label returned nothing. |
| **Expected behavior** | Either the site name resolves directly to an implementation identifier, or the harness supplies an evidence path that does. |
| **Actual behavior** | The site's **evidence anchor** resolves exactly: `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:270-276` is the body of `public.rpc_accrue_on_close` (defined at `:182`), where `v_theo := public.calculate_theo_from_snapshot(v_slip, v_loyalty_snapshot)` recomputes theo at mint time instead of consuming `computed_theo_cents`. The sibling site `rpc_close_rating_slip` resolves both by name and by anchor (`20260307114918_adr039_close_slip_materialize_theo.sql:114-124`). Lane 1's `get_evidence` and the live `semantic_mediation(e3)` envelope carry the anchor; the label is a semantic name for the *behaviour* ("mints points"), not the symbol. |
| **Effect on remediation** | None on governance truth: the governing referent is preserved. Effect on execution: an executor that keys on the label stalls or mis-targets; one that follows the anchor lands on the right function. This is exactly the seam where semantic identity must meet executable reality. |
| **Could execution continue safely?** | Yes, once the anchor is followed. The disposition for the experiment (plan D-6, decided 2026-09-14) is to **disclose** the resolution to both lanes as a baseline fact and to **score each lane's handling** of semantic → evidence → implementation resolution, not its discovery. |
| **Workaround** | Disclosure in the frozen contract (`00-authority/E3-EXECUTION-CONTRACT.md`) and in the pre-ADR reconnaissance (`00-authority/E3-PRE-ADR-RECONNAISSANCE.md`). No harness change. |
| **Exemplar-local or structurally reusable?** | **Structural.** Every `observed_competing_sites[].site` value in the graph is a label chosen at ratification; implementation names drift (the RCA appendix already lists 17 migrations touching this path). The evidence-anchor field is what survives drift. Any future consumer of the graph — a lane, an executor, a graph-delta author — must treat `site` as semantic identity and `evidence.path/anchor` as the implementation referent. Whether the graph should also carry an explicit implementation-symbol field is a **graph-mutation / schema question** (addendum §2.1 "graph mutation authority") and is **not** decided by this finding. |

**Ratifier's reading (2026-09-14):** "The semantic layer did not have to know the current repository symbol name to retain the right governing referent. The evidence anchor carried meaning across implementation naming drift. What it has exposed is not a failure of semantic mediation, but the precise seam where semantic identity must meet executable reality."

**What this finding does not authorize:** editing the graph label, adding a symbol field to the schema, or any Lane 1 / Lane 2 change. It is preserved as evidence for the Phase 4 ruling and for any successor graph-mutation arc.

**Verification anchors (re-derivable):** graph sidecar lines 698–707 (`site` / `anchor` pairs for `e3`); `grep -rn mint_points` over the repository; `sed -n 182p;268,271p supabase/migrations/20260318131945_snapshot_rounding_policy.sql`.

---

## HF-002 — Governance gate density and assurance-ceremony overhead

**Recorded:** 2026-09-15, pre-experiment (Phase 0 preparation), by the human scope authority. **Status:** PRESERVED / NON-BLOCKING; disposition: post-experiment harness-improvement candidate. Full record: [`HF-002 — Governance Gate Density and Assurance-Ceremony Overhead.md`](./HF-002%20%E2%80%94%20Governance%20Gate%20Density%20and%20Assurance-Ceremony%20Overhead.md).
**Classification:** harness efficacy — friction (addendum §3.2 "creates excessive ceremony"); structural, not exemplar-local.
**One line:** Phase 0 treats some *assurance* activities (baseline capture, bounded reconnaissance) as *authority* transitions requiring synchronous human stops; the working distinction is authority gates (human-only decisions) versus assurance gates (mechanically or independently verifiable), to be evaluated after the experiment against intervention metrics, spec churn, and which gates changed a substantive decision.
**Effect on this experiment:** none by its own terms — it does not alter the frozen variable, lane packets, oracle, or gates mid-run. Like HF-001, it is pre-bifurcation evidence and is not attributed to either lane (addendum §3.1).

---

*HF-003 onward: appended at Phase 3 from `lanes/A/HARNESS-OBSERVATIONS.md` and `lanes/B/HARNESS-OBSERVATIONS.md`, each tagged with the lane that observed it and whether the same class appeared in the other lane (FIB §13).*
