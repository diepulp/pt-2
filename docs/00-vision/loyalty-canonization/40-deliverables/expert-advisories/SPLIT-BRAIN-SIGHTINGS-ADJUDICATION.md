---
arc: loyalty-accrual-architecture-discovery
phase: 2
advisory: split-brain-sightings-adjudication
skill: split-brain-authority
date: 2026-09-18
status: advisory — not governance truth (FIB §7.4)
scope: CR-01 ruling 1 — A1 items 2–3 only (material meanings; S-01…S-10). No CD-row classification, no SIGP disposition, no decay mapping, no site selected.
---

# Split-Brain Sightings Adjudication (Phase 2, advisory)

**Summary.**
1. **No sighting warrants a HALT.** None of S-01…S-10 shows the system *depending* on two contradictory meanings that naming cannot separate; every divergence found is one meaning implemented several ways, a label/representation defect, or a policy gap already routed to Phase 6 (S-10).
2. **S-03 (theo) is not a HALT, but it is the closest call.** "theo" folds four separate axes together: in-flight vs settled; the `estimated` authority class; dollars vs cents; and the default values. Only the first is a real product distinction, and governed intent already treats it as one formula used two ways (ADR-019 D1/D3). It needs two *names* (settled vs in-flight estimate), not two *meanings*.
3. Who owns theo (measurement fact vs Loyalty derivation) is an **authority** question, not a **meaning** question, as long as both readings evaluate ADR-019 D1 over the same inputs. CR-01 §4 is the right guard: it fires only if a candidate changes the *inputs* (frozen vs live bet, pause-included vs excluded duration).
4. All five S-08 items can be classified. All are **implementation accidents** against stated or inferable governed intent, so the §18 "cannot distinguish intent from accident" stop is not met.
5. S-06, S-09 and S-10 remain **real gates for later phases** (Phase 6 SRL amendment; any system-wide propagation candidate; unrecorded business policy). They are not halts now.

Evidence shorthand: `CD-nn` = `30-references/COMPLEXITY-DUPLICATION-REGISTER.md`; "map §n" = `30-references/CURRENT-STATE-ARCHITECTURE-MAP.md`. Anchors I re-verified in the tree on 2026-09-18 are cited in full.
Verified correction: the "accrual authority audit" (L-16…L-21) does not exist in the worktree. Nothing below relies on it.

## Material meanings

| Meaning | Verdict | Evidence (1–3 lines) |
|---|---|---|
| **theo-as-accrual-basis** | **One meaning, divergent implementations** | One formula is governed: ADR-019 D1 `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:38-45`. T2/T3/T5 all call the same T1 body `supabase/migrations/20251227170840_harden_accrual_json_casting.sql:23-66`. They differ in transaction, unit, failure value (default-0 vs RAISE) and read time (CD-01, CD-06). The backfill uses a different bet precedence (CD-04). |
| **open-slip live estimate** | **One meaning (same quantity), a governed second posture, divergent implementations** | ADR-019 D3 allows TS "for UI previews/suggestions" `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:61-65`. T7 falls back to 0/60/0 `supabase/migrations/20260424024019_prd070_rename_modal_bff_total_cash_out.sql:185-208`, while T6 uses 1.5/70/10 and returns 0 on an open slip (CD-02). T9/T10 sum open and paused slips with no defaults (CD-03). The fallbacks are `COALESCE` defaults, not a stated intent to estimate differently. |
| **minted points** | **One meaning; one minting site; divergent estimators** | P1 is the only durable mint (FLOOR). P2–P4 use ROUND and P5 applies a multiplier (dead) (CD-13). ADR-019 D1 says `round`, but the mint floors: a governed-intent conflict, so S-10 applies (CD-13 `[A]`). |
| **durable accrued fact** | **One meaning; lifecycle ambiguity, not two meanings** | The `base_accrual` ledger row is the only durable fact (map §1). Its existence is not guaranteed: 2 of 4 live close paths accrue, both from a browser hook (CD-41). Absence cannot be read as failed / ineligible / never attempted (CD-37). The metadata envelope is not shared (CD-40). |
| **balance** | **One meaning (net of ledger deltas) with an accidental second authority** | The cache has 7 writers under 3 locking disciplines and no conserving control (CD-18, CD-19). Reconciliation surfaces are dead (CD-20). "Portfolio balance" (CD-23) *is* a different meaning (a cross-property aggregate), but it lies outside FIB §4.4 and is unmounted. |
| **liability** | **One meaning; consumer-side composite defect** | Outstanding points × valuation rate as of a date (ADR-039 Art. 4). The DTO pairs the snapshot `$` with a separately fetched live rate (CD-34). The producer has no caller (CD-35). Per CR-01 this is outside §4.4: the target owes liability only a consumer obligation. |
| **duration** | **One intended meaning (rated active play time), three derivations** | Close excludes pauses. Move includes them `supabase/migrations/20260329173121_add_exclusion_enforcement_to_slip_rpcs.sql:522`. Two readers use `rating_slip_pause`, which nothing writes (CD-26, CD-30). No Class A record defines how pauses are treated; if none is found, that definition is an S-10 item. |
| **policy-at-accrual** | **One meaning (policy pinned at slip start, ADR-019 D2), divergent constructors and stores** | 3 constructors with different literals and keys (CD-17, CD-33). 4 policy tables (CD-32). Two incompatible rounding vocabularies, `nearest` vs `round` (CD-15). `point_multiplier` is captured and never applied (CD-14). Whether the policy of record or the pinned copy governs is not written down (CD-32). |
| **provenance** | **Missing more than duplicated; one labelling defect** | Same quantity, two source labels: `loyalty.theo` `services/loyalty/mappers.ts:218-224` vs the governed `rating_slip.theo` `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:93`. No `fact_class` / `origin_label` on ledger rows (CD-40). The sentinel `0` carries provenance inside the value (CD-08). |

**Candidate responsibilities (named with evidence; none selected):**
- **R-a: "measurement publishes settled theo at close."**
  - For: ADR-039 Artifact 1 materialises it. The Wave-1 source label is `rating_slip.theo` (`:93` above). CD-01 consumers read the column.
  - Against: ADR-039 D1 §5 says "derived, not authoritative" (S-06). Four writers, two of which bypass the helper (CD-09).
- **R-b: "Loyalty derives theo from pinned measurement inputs."**
  - For: ADR-019 Path 1 / D2 / D3. T5 is the only evaluation whose output mints (CD-01).
  - Against: `house_edge` / `dph` are game parameters rather than loyalty policy (CD-32). The graph marks D3 as `bypassed` at T5 (CD-01 `[A]`).
- **R-c: "in-flight estimate is a render-only projection of the same formula."**
  - For: ADR-019 D3.
  - Against: three independent bodies exist today (CD-02, CD-03).
- ADVICE: the responsibility model should treat R-a vs R-b as an owner choice for the human (S-06), not as a choice between definitions.

## Sightings adjudication S-01…S-10

| Id | Classification | Recommendation | Reason |
|---|---|---|---|
| S-01 | Labelling defect (Class A graph annotation) | **CONTINUE-WITH-VOCABULARY-CURE** | Node label "loyalty accrual basis / current balance" and `l_codes [L-03]` point at the balance, while `authority_scope` points at theo (`docs/00-vision/agentic-loop/agentic-harness/40-deliverables/D3LT-ORGANISM-GRAPH-v0.yaml:452-460`). In code the two are separately named facts (CD-18 vs CD-06). ADVICE: the model should carry them as two meanings; any graph correction belongs to a successor act, not this arc (§17). |
| S-02 | Implementation accident | **CONTINUE-AS-ACCIDENT** | `duration_seconds`: one meaning, with move counting pause time and dead-table readers (CD-26, CD-30). `final_average_bet`: coalesced vs uncoalesced (CD-27). `policy_version`: three literals for one event (CD-17). No consumer relies on the difference. The pause-treatment definition goes to S-10 if no Class A record exists. |
| S-03 | Labelling defect plus implementation accident (**not** a §18 two-meanings stop) | **CONTINUE-WITH-VOCABULARY-CURE** | (i) In-flight estimate vs settled basis is a real product distinction, but it uses the same D1 formula; governed intent already allows it (D3). It needs two names, not two meanings. (ii) `estimated` is the governed authority class for *all* rating-slip theo (theoretical, not actual win) `docs/issues/gaps/financial-data-distribution-standard/actions/WAVE-1-CLASSIFICATION-RULES.md:47`. It collides with "estimated = in-flight" and needs a vocabulary fix. (iii) Dollars vs cents is representation; the DTO doc says "(cents)" for a dollar value `services/loyalty/dtos.ts:153`. (iv) Defaults and ROUND/FLOOR/RAISE are divergent implementations or policy (S-10). No consumer reads settled and estimated together (CD S-03 note). |
| S-04 | Implementation accident | **CONTINUE-AS-ACCIDENT** | R13 is a stub: `v_points_earned := 0` `supabase/migrations/20260403202628_fix_function_search_path_sec_s3.sql:296` (comment: "table doesn't exist yet"). R14 is the same meaning at per-event grain. The reason-filter drift (`>0` vs `base_accrual, promotion`) is accidental (CD-16). ADR-029 D5 binds the vocabulary. |
| S-05 | Implementation accident: (a) in-scope; (b) outside §4.4 | **CONTINUE-AS-ACCIDENT** | (a) The modal shows *one* meaning ("suggested points"), computed by two formulas selected by env flag (CD-02, CD-25). That is one meaning implemented twice, not contradictory meanings. (b) The widget pairs a snapshot-date `$` with a live rate, which is one meaning at two dates (CD-34). It is a consumer defect owed a stable projection (CR-01 fact-class paragraph). |
| S-06 | Real hard gate (§8.3(1)), deferred | **CONDITIONAL** | Holds at Phase 6: naming the owner for theo/accrual is an SRL §9.2 amendment, and the SRL has zero loyalty terms (CD-42). Nothing stops Phases 2–5. |
| S-07 | Sentinel overload (value vs lifecycle state), curable by representation and vocabulary | **CONTINUE-WITH-VOCABULARY-CURE** | `0` stands for zero play, unknown/malformed, *and* abandoned (CD-08). The stale-rollover comment "abandoned, no meaningful theo" `supabase/migrations/20260310004409_player_exclusion_enforcement.sql:166-167` is a local choice, not governed intent. It is cured by separating state from value. Whether abandoned play earns theo is an S-10 item. |
| S-08 | All five: **implementation accident** (item table below) | **CONTINUE-AS-ACCIDENT** | Each item contradicts a stated governed intent or a sibling path. None is ambiguous enough to meet the §18 "cannot distinguish" stop. |
| S-09 | Conditional system-boundary gate | **CONDITIONAL** | Fires only if a Phase 3 candidate proposes a cross-context command or a system-wide propagation architecture (CD-38, CD-41). It is not triggered by fixing the non-durable close→accrual obligation itself. |
| S-10 | Genuine policy gap: must not be invented | **CONDITIONAL** (→ §8.3(2) list) | Rounding is a Class A conflict: ADR-019 D1 `round` vs the wiring note's `floor` (CD-13). Also: defaults (CD-02), precision (CD-06), abandoned-slip theo (CD-08), `point_multiplier` (CD-14), pause treatment (S-02). ADVICE: Phase 3/5 should list these as human decisions and not resolve them. |

**S-08 item classification**

| Item | Governed intent or accident | Evidence |
|---|---|---|
| (a) `rounding_policy` pinned only on start | **Accident**: incomplete rollout of an intent; no behavioural effect today | The migration header cites ADR-019 D2 ("all accrual-affecting values frozen") and fixes only the start path `supabase/migrations/20260318131945_snapshot_rounding_policy.sql:8-15`. P1 COALESCEs to floor (CD-17). |
| (b) `ActiveSlipsPanel` close never accrues | **Accident** against intent | ADR-019 Path 1 trigger is "Rating slip close" `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:33`. The panel calls `closeRatingSlip` only, with no comment or exemption `components/dashboard/active-slips-panel.tsx:120-149`. ADR-049 names the hook orchestration a smell (CD-41). |
| (c) liability RPC has no scheduler | **Accident**: governed intent was never built | ADR-039 states "Daily batch via SECURITY DEFINER RPC" `docs/80-adrs/ADR-039-measurement-layer.md:170`. There is no caller or cron (CD-35). |
| (d) header `IssueRewardButton` passes no balance | **Accident** (defect) | `currentBalance = 0` default `components/player-360/header/issue-reward-button.tsx:71`. The modal path passes the real balance. The ruling containment (2) forbids client recomputation (CD-22). |
| (e) snapshot `avg_bet` key never written | **Accident** (dead branch); intent is silent | ADR-019 D2's required list omits `avg_bet` `docs/80-adrs/ADR-019-loyalty-points-policy_v2.md:53-57`. T1 reads the key and then falls back to the live column (CD-28). Whether the bet *should* freeze at close is a measurement-responsibility question for Phase 3, not an intent-vs-accident blocker. |

## Stop-condition / hard-gate sightings

| § | Status after this advisory | Trip-wire for later phases |
|---|---|---|
| §18 two meanings, one label | **Not met.** S-01, S-03 and S-07 are cured by vocabulary; S-02 and S-04 are accidents. | CR-01 §4 fires if a candidate defines theo with **different inputs or formula**, not merely a different owner. |
| §18 consumer depends on contradictory meanings | **Not met** (S-05) | Re-open if a target renders settled and in-flight theo in one field without a posture qualifier. |
| §18 intent vs accident indistinguishable | **Not met** (S-08: 5/5 classified) | Pause-treatment and bet-freeze definitions are routed to S-10 or Phase 3, not stops. |
| §8.3(1) constitutional authority | Real; Phase 6 (S-06) | — |
| §8.3(4) / §18 system-wide propagation | Conditional (S-09) | Any candidate with a cross-context command or a new bus. |
| §18 inventing business policy | Conditional (S-10) | Any candidate that fixes rounding, defaults, precision, abandoned theo, multiplier or pause treatment. |

## Questions the responsibility model must answer

1. Which names separate **settled theo** (accrual basis) from **in-flight theo estimate**, given that `estimated` is already the governed authority class for all rating-slip theo (Wave-1 `:47`)?
2. Is the settled theo basis a **measurement fact published at close** (R-a) or a **Loyalty derivation from pinned inputs** (R-b)? Do both candidates use identical inputs, so that CR-01 §4 does not fire?
3. Which inputs must freeze at close (bet, duration with or without pauses, policy pin)? Which of those are measurement's to stabilise (FIB §10) rather than Loyalty's?
4. How does the model represent "no theo / abandoned / failed" separately from a zero value (S-07, CD-08, CD-37)?
5. Who owns the obligation "a closed rated slip produces exactly one accrual or a visible reason why not" (CD-37, CD-41), without a browser hook as the owner?
6. Is `current_balance` a projection of the ledger, with one conserving control, or does any consumer need it as an authority (e.g. the debit guard, ADR-044 D6)?
7. Which source label is used for theo across contexts (`rating_slip.theo` vs `loyalty.theo`)? Does the ledger row carry provenance (policy version, snapshot ref, origin) as one envelope?
8. Which of these are §8.3(2) human decisions, not model choices: rounding, default parameters, pause treatment, abandoned-slip earning, `point_multiplier`?
