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

## HF-003 — The harness detects a human decision but neither routes nor records it

**Recorded:** 2026-09-16, pre-freeze, by the coordinator during review of the H-2 directive, from live read-only runs in `trees/feat/org-graph` @ `0b5d9626`. **Status:** PARKED — post-experiment harness-improvement candidate; does not block execution.
**Classification:** harness efficacy — structural; not exemplar-local.

| Field | Record |
|---|---|
| **Observed symptom** | Each layer sees the authority question and then drops it. SGSL: `semantic_mediation(e3).human_decision_requirement.reason == "requires_skill_judgment"` while `next_capability == null` — it knows expertise is needed and names none. Lane 2: the gate's required claims are `decision / granted_by / rationale / selected_route`; there is no field for the decided owner. `_contradictions_adjudicated` (`lane2/convergence.py:219`) is satisfied by *any* current grant, so selecting the ADR route marks the contradiction adjudicated although the outcome lives only in ADR-068's prose. `ExecutionIntent.scope` is the seam id (`convergence.py:348`) and carries no reference to the deciding ADR. |
| **Triggering condition** | Preparing the ADR-068 decision; the H-2 directive had to name `split-brain-authority` and the Lead Architect by hand. |
| **Expected behavior** | The requirement names the expertise that frames the decision, and the case/intent can reference the ratified decision record. |
| **Actual behavior** | Routing is done by a human directive; linkage to the decision is possible only through the free-text `--rationale`. |
| **Effect on remediation** | None on governance truth. Traceability from intent → decision is manual. |
| **Could execution continue safely?** | Yes. |
| **Workaround** | The human cites `docs/80-adrs/ADR-068-….md` (path + blob SHA) in `grant-gate --rationale`. For this experiment, the Lead Architect receives a bounded, one-time brief (`../20-plans-briefs/H-2-LEAD-ARCHITECT-INVOCATION-BRIEF.md`); the skill itself is not changed. |
| **Exemplar-local or structurally reusable?** | Structural. Any seam whose human decision is an authority assignment hits the same shape. Whether a requirement should carry an advisory expert route, or a grant a decision reference, is an SGSL Gate-H9 / ADR-067 re-ratification question and is **not** decided by this finding. |

**Related:** HF-002 (gate density vs authority density) — this finding is its complement: the one real authority gate lacks routing and linkage. HF-005 (architect intake) is the intake half of the same gap.

**Coordinator's reading (2026-09-16, human-endorsed):** the harness is already good at detecting where authority must stop, and weak at carrying the resulting human decision back into machine-readable state. This is the most consequential harness gap found so far.

---

## HF-004 — Graph / ADR temporal-state mismatch: authority may be decided while the graph still says contested

**Recorded:** 2026-09-16, pre-freeze, same session and evidence base as HF-003. **Status:** PARKED — post-experiment; does not block execution given the guard below.
**Classification:** harness efficacy — structural consequence of the static-authority design.

| Field | Record |
|---|---|
| **Observed symptom** | After H-2 ratifies ADR-068, the graph stays at `0.1.0` with `authority_status: contested`, `authoritative_site: null`, `ratified_by: null` until the Phase 4 delta. Every `semantic_mediation(e3)` call during Phases 1–3, including Lane 2's resume revalidation, still reports `contested`. |
| **Triggering condition** | Planning ADR-068 and the grant that follows it. |
| **Expected behavior** | A consumer reading authority can tell that a ratified decision exists but has not yet reached the graph. |
| **Actual behavior** | The lag is by design (FIB §17: graph mutation only at Phase 4), but nothing in the briefing signals it. A consumer that reads only the briefing sees an undecided seam. |
| **Effect on remediation** | Risk only: a lane, evaluator, or oracle author could read `contested` as "not decided". |
| **Could execution continue safely?** | Yes, with the guard. |
| **Workaround / guard** | ADR-068 lists the graph authority fields (ADR-065 §2 set) as Phase 4 deferred obligations. The remediation oracle (H-4) must not use SGSL `authority_status` as a pass predicate before the delta. |
| **Exemplar-local or structurally reusable?** | Structural. It is one concrete shape of the "governed mutation path" the post-Lane-2 sequence guide already names as missing; not decided here. |

---

## HF-005 — Architect intake is not harness-aware

**Recorded:** 2026-09-16, pre-freeze, same session. **Status:** PARKED — post-experiment harness-improvement candidate; does not block execution (bounded brief in place).
**Classification:** harness efficacy — structural (intake / skill layer).

| Field | Record |
|---|---|
| **Observed symptom** | `lead-architect` has no knowledge of SGSL, the Steward, or Lane 2, and its defaults conflict with a decision-only ADR on a harness-governed seam: atomic SRM update, an actionable implementation plan, SRL record creation, "select the recommended option", and "canonical owner" vocabulary. `agentic-harness-authority` also still says ADR-068 is drafted only after the human decides, which the H-2 directive supersedes. |
| **Triggering condition** | The H-2 directive names the Lead Architect as the ADR-068 drafter. |
| **Expected behavior** | The architecture intake knows when a decision sits on a harness-governed seam and switches to a decision-only mode that consumes frozen harness artifacts. |
| **Actual behavior** | Harness awareness has to be supplied per invocation. |
| **Effect on remediation** | Without a brief: an ADR that edits canonical docs before the freeze, carries an implementation plan, or presents a recommendation as a decision. |
| **Could execution continue safely?** | Yes, with the brief. |
| **Workaround** | `../20-plans-briefs/H-2-LEAD-ARCHITECT-INVOCATION-BRIEF.md` — bounded to ADR-068, expires at H-2, with an explicit override table for the skill's defaults. A permanent integration (a harness-governed ADR mode in `lead-architect` plus a reciprocal routing fix in `agentic-harness-authority`) was drafted and **reverted the same day** (`f01259c7` → `19f65d39`), keeping both skills at baseline. |
| **Exemplar-local or structurally reusable?** | Structural. Evaluate after the experiment, with the brief's performance at H-2 as evidence: which overrides were actually load-bearing. |

---

# Governance-control findings (GF)

Findings about governance-record and validator mechanics, as distinct from the harness's own efficacy. Same record shape and the same no-fix-mid-experiment rule.

## GF-001 — Validator back-annotation timing trap for partial ADR supersession

**Recorded:** 2026-09-16, pre-freeze, same session. **Status:** PARKED — post-experiment; does not block execution given the guard below.

| Field | Record |
|---|---|
| **Observed symptom** | `validate_governance.py` check C2.5 requires ADR-039's verbatim status `Approved (conditional — see Approval Conditions)` to appear in `docs/80-adrs/ADR-039-measurement-layer.md`. If ADR-068 supersedes only D3, the normal practice of back-annotating ADR-039's status turns the `e3` governance binding RED. |
| **Triggering condition** | The "conform to or supersede ADR-039 D3" half of the ADR-068 decision. |
| **Expected behavior** | A partial supersession can be recorded on the superseded ADR without destroying tamper evidence. |
| **Actual behavior** | Tamper evidence (the verbatim-status check) and supersession bookkeeping collide. The validator cannot tell an honest partial-supersession note from a rounded-up lifecycle claim. |
| **Effect on remediation** | Risk only: a RED governance binding mid-experiment, read as a harness failure. |
| **Could execution continue safely?** | Yes, with the guard. |
| **Workaround / guard** | Record any supersession in ADR-068's own text only. List ADR-039 back-annotation as a Phase 4 deferred obligation, performed together with the binding update. Carried in the Lead Architect brief §6. |
| **Exemplar-local or structurally reusable?** | Structural for any partially superseded ADR bound by the validator. How supersession should be represented is not decided here. |

---

*HF-006 / GF-002 onward: appended at Phase 3 from `lanes/A/HARNESS-OBSERVATIONS.md` and `lanes/B/HARNESS-OBSERVATIONS.md`, each tagged with the lane that observed it and whether the same class appeared in the other lane (FIB §13).*
