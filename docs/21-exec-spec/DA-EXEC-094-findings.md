# Devil's Advocate Findings — EXEC-094 Org-Graph Governance Retrofit

**Target:** `docs/21-exec-spec/EXEC-094-org-graph-governance-retrofit-exemplar.md`
**Date:** 2026-08-11
**Method:** three independent adversarial audits, dispatched in parallel with non-overlapping
mandates and no visibility into each other's findings.
**Status:** report for review. **No remediation applied.**

---

## 0. Verdict

**Do not start the build.**

Three front-door preconditions are unmet, and none is liftable by this build:

1. The **scope authority is unratified.** `FIB-org-graph-governance-retrofit.md` reads
   *"Status: Proposed — awaiting human ratification"* in its header and again in its 2026-07-29
   revision note. No ratification record exists in `00-authority/`.
2. The **oracle is unratified.** `LOYALTY-DECAY-GENEALOGY-RCA.md` reads
   *"Status: Forensic investigation / Method: 4 parallel evidence agents"*, and a grep for
   `ratif` over the file returns **zero matches** — while PRD AC-1 and AC-2 both describe it as
   "a **human-ratified** investigation finding."
3. **C8 change-control is unmet**, and the EXEC's escape from it is not authorized upstream.

Beyond the front door, the audits found the spec **unusually disciplined in prose and unusually
undefended in structure**. Its constitutional firewalls are stated as intent and implemented as
documents an agent writes; several of its controls are routed so they cannot fail visibly; and
four of five automated gate commands are unrunnable or misbound as written.

---

## 1. Audit Angles

| Angle | Mandate | Method used |
|---|---|---|
| **Executability** | Can an engineer run this? DAG, gate commands, digest mechanics | Ran the actual gate commands against the live repo; read the tool sources |
| **Constitutional integrity** | Does the build violate the firewall it enforces? Exemplar-vs-platform drift | Read the full authority chain (FIB, PRD, RFC, ADR-064/065, SEC-NOTE, FEATURE_BOUNDARY) |
| **Evidence falsifiability** | Are the ACs falsifiable? Can a lazy agent produce a green build? | Verified every cited anchor on disk; mapped AC→gate coverage |

Independence was the point: findings that two angles reached by different methods carry more
weight than any single auditor's P0.

---

## 2. Consensus Findings — reached independently by 2+ auditors

### CONS-1 — WS1's gate cannot see what WS1 builds *(executability + evidence)*

The workstream authoring the constitutional binding passes a gate that proves none of what the
gate claims.

- The evidence auditor found it empirically: ran `validate_graph.py` on the **untouched**
  repository and got GREEN, satisfying the gate's stated criteria before any work is done.
- The executability auditor found it structurally: `check_evidence()`
  (`validate_graph.py:139-156`) walks only `n.get("evidence")` / `e.get("evidence")`. A
  `governance_binding`'s `governed_by`, `decision_binding.*.evidence`, and `control_evidence`
  paths are invisible to it. `check_tier_b_exemplar` (`:235-248`) checks the `regulation` scalar,
  not `governance_binding.authority_site`.
- The module that *would* see them, `validate_governance.py`, is a **WS5 output in Phase 2** —
  one phase after the gate fires.

The gate's success criteria ("every governance binding evidence path resolves on disk; e3
authority pin holds") are structurally impossible to evaluate at the time it runs.

*Independently confirmed:* the GREEN banner's counts are a hardcoded f-string at
`validate_graph.py:387-388`, not computed.

### CONS-2 — SEC C2's fifth component was silently dropped *(evidence + constitutional)*

`SEC-NOTE:78-80` defines C2 with **five** components: present, resolves, allowed type,
**section-supports**, ratification-recorded — split 3 mechanical / 2 human. PRD AC-9 repeats all
five. The EXEC (WS5 AC) lists **four**, dropping `section-supports`, while retaining the
disposition clause *"the first three fail closed; the last two unmet raise
`human_decision_required`."*

**Four items cannot split into three-plus-two.** That leftover clause is direct textual proof of
a deletion. Without the check, provenance validation degrades to `os.path.isfile()`.

The consequence is demonstrable inside the EXEC itself: it cites **`ADR-064 §3` three times**, and
ADR-064 has no numbered sections — the triggers live in Decision item 3, line 47. Under the
four-component C2, that broken anchor passes.

### CONS-3 — Route vocabulary and cardinality conflict *(all three auditors)*

All three reached this field from different directions; only the constitutional auditor found the
deepest layer.

- `next_artifact.items.enum` is `[FIB, scaffold, ADR, PRD, no_action]`
  (`STEWARD-RULING-SCHEMA-v0.yaml:264-271`), and the schema **twice** records
  `requires-investigation` as rejected for v0 (lines 20, 235).
- PRD AC-4 mandates `permitted_sdlc_routes: [ADR, investigation]` verbatim.
- **`ADR-065:50` — status Accepted, owner "Human (governance rule, FIB §5/§11)" — states the
  same State-5 route: `[ADR, investigation]`.**

DEC-094-7 resolves the conflict by citing *only* RFC §6.1 and dismissing it as "pre-DA text." It
never names ADR-065 §4, which is not pre-DA text, is dated the same day, and is ratified. The EXEC
then instructs the validator to **reject** the two-member form — making a ratified ADR's operative
clause unvalidatable by build decision.

### CONS-4 — Negative fixtures cannot distinguish fail-closed from fall-over *(evidence + executability)*

The `script-test` gate accepts *"exit non-zero with the validation error on stderr."* A
`SyntaxError`, missing import, unhandled `KeyError`, or typo'd filename all satisfy that. Four
negative fixtures can be four different crashes and read GREEN.

Prior art shows the pattern is real: `negative-test.yaml` carries two deliberate defects and
produces **nine** errors; `validate_graph.py:376-381` asserts only `if rep.ok: fail`. Separately,
`validate_graph.py --negative` is hardwired to that single file (`:60, :368`) and cannot reach the
new `fixtures/negative/*.yaml` at all — so "every negative fixture correctly REJECTED" has no
runner.

### CONS-5 — Provenance rests on self-declaration *(evidence + constitutional)*

Two independent instances of the same pathology:

- **`source_type`** is a plain enum with no relationship to `path`; an agent binding any document
  can declare `source_type: adr`. The e3 edge **already** carries the mismatch —
  `D3LT-ORGANISM-GRAPH-v0.yaml:556` declares `source_type: adr` on a `.sql` migration with a
  grep-string anchor.
- **`ratified_by`** (DEC-094-6) lifts the AC-3 authority bar on "resolvable, allowed-type." Since
  only resolve+type fail closed and "ratification recorded" degrades to `human_decision_required`
  — already `true` here via the contested-authority trigger — an agent can author
  `docs/80-adrs/ADR-0XX-*.md` and lift the bar itself. This reopens T1 (authority capture, the
  SEC-NOTE's dominant threat) through the one door the firewall exists to close.
  `ADR-065:60`: *"Any future ratification of the authoritative site is a **separate human act**."*

---

## 3. Single-Auditor Findings — independently verified by me

### VER-1 — Scope authority denies its own ratification *(constitutional; I verified)*

FIB header: **"Status: Proposed — awaiting human ratification."** 2026-07-29 revision note:
**"Status is unchanged: this remains a direction awaiting human ratification."**
`00-authority/` contains only the two FIBs, the constitution draft, the phase ledger, and the
directive — no ratification record.

Meanwhile PRD-094, the RFC, FEATURE_BOUNDARY, ADR-064 and ADR-065 all assert "(ratified
2026-08-06)". The only evidence of that human act is the frontmatter of two ADRs authored
downstream of the claim.

### VER-2 — The oracle is an agent-authored investigation *(constitutional; I verified)*

RCA lines 4-6: `Status: Forensic investigation`, `Method: 4 parallel evidence agents`.
Grep for `ratif` → **zero matches**.

FIB §5.1/§5.3 and ADR-065 §3 admit normalized effects, postures, and authority-site facts **only**
via a human-ratified finding. Every WS1 binding cites this document as ratified. The detection is
designed to be invisible: an unrecorded ratification produces no observable difference in the
ruling, because it routes to a flag that is already `true`.

### VER-3 — `pytest` gate exits 5 *(executability; I verified)*

`python -m pytest tools/organism-graph/ -q` → **rc=5** (`EXIT_NOTESTSCOLLECTED`), "no tests ran".

Every existing `test_*.py` is a plain-script harness with zero `test_*` functions
(`test_steward_report.py`'s public names are `check_a_*` … `main`, with
`raise SystemExit(main())` at `:319-320`). `test_validate_regression.py:17` states the idiom
explicitly: *"Local-only, no pytest dependency (matches the tool's plain-script idiom)."* pytest is
absent from `requirements.txt`, which `README:3-5` declares the single source of truth for deps.

The `test-pass` gate's `&&` chain could never pass. Also: `test_validate_regression.py` is part of
the regression surface and is never mentioned anywhere in the EXEC.

### VER-4 — `lifecycle: accepted` contradicts its own source *(evidence)*

WS1 mandates `lifecycle: accepted`, insisting it is "LOOKED UP from a ratified finding."

- `ADR-039-measurement-layer.md:4` — `status: "Approved (conditional — see Approval Conditions)"`
- `:357-359` — "Approved for implementation planning and Phase 1 migrations — subject to Approval
  Conditions above."
- Approval Condition 3 — status **"must not advance to 'Accepted'"** until SRM registration is
  complete.

An agent that genuinely performs the lookup must either report a conflict or fabricate compliance.
The gate as written rewards fabrication. PRD AC-1 carries the same defect, so this is an upstream
correction, not a build choice.

### VER-5 — AC-1's evidence test is satisfiable by two doc anchors *(evidence)*

The EXEC's own risk register names this "the single most-likely-to-be-faked acceptance criterion,"
then mitigates it by requiring only that the two posture paths be **distinct**.
`ADR-039.md#D3` ≠ `RCA.md#5` — distinct. Test passes.

But an ADR proves *a decision was made*, never *that code implements it*, so State 1 ("present **&
implemented**") is never actually proven. The criterion is defeated by satisfying its letter.

The real code evidence exists and the EXEC does not use it. `RCA:144` (evidence-provenance
appendix) supplies two independently-checkable migration line-ranges, both verified on disk:
`20260307114918_...sql:114-124` (materialization) and `20260318131945_...sql:270-276` (the mint
recomputing).

### VER-6 — `widen` vs `narrow` inversion *(evidence)*

The EXEC says **"widen `human_decision_required`"** three times. `ADR-064:47` Decision item 3 is
titled **"Narrow `human_decision_required`"** and states it *"narrows the FIB §6 trigger-(c)
wording."* The EXEC copies the narrowing consequence verbatim while labelling the change a
widening. An implementer following the verb inverts a ratified constitutional decision.

### VER-7 — All human gates are agent-executed *(constitutional)*

WS0, WS3, WS8 are each `executor: general-purpose / executor_type: task-agent`, and each declares
**the authorization record itself** as its output. The `decision-approved` gate's command is
`"(human gate — no automated command)"` — no artifact signature, no digest binding.

Nothing binds *what was ratified* to *what is consumed*: WS4 depends only on WS3 completing. If the
candidate is edited post-ratification, no check detects it — despite DEC-094-3 already defining
`ruling_schema_sha` for exactly this purpose.

**The base arc did this correctly and the EXEC departed from it:** `EXEC-H-P4:142-148` reads
`executor: general-purpose  # ledger-note authoring only; the GATE itself is human review`, with a
distinct gate `human-terminal-proof-review` stating *"This gate is NOT automatable."*

### VER-8 — WS0's attestation substitute is invented *(constitutional)*

`SEC-NOTE:150-169` carries `unmet_trigger: fail_closed` with **no** waiver, exception, or
residual-risk clause. PRD AC-8's attestation is an attestation **that** the controls cover the
paths — an alternative *verification method for a control that exists* — and the same sentence ends
"Absent/unconfigured → fail_closed."

The EXEC converted it into an alternative **to** the control ("attestation accepting the weaker
control"), and applied it to T8, which the SEC-NOTE gate checklist requires to have a
**preventive, not documentary** control.

*Related:* the C8 trigger has **already fired**. ADR-064 (the accepted schema re-freeze) and
ADR-065 (an accepted authority-site rule) were both accepted 2026-08-06 under the unprotected
repository. DEC-094-8 narrows the trigger to "WS1 commits real bindings," understating it.

### VER-9 — WS2's candidate lands on the authoritative path *(executability)*

WS2's output is `40-deliverables/STEWARD-RULING-SCHEMA-v0.yaml` — the canonical filename.
`steward_report.py:68` self-validates against that exact path and returns 1 on any error
(`:330-343`). DEC-094-5's own rationale states the retrofit **ADDS required fields**.

Therefore from WS2 (Phase 1) until WS4 (Phase 4), `steward_report.py` exits 1 — and WS5's gate
(Phase 2) *is* `steward_report.py`. The gate is unpassable, and WS3's own acceptance criterion
("no downstream workstream has run against the candidate before this gate") is violated by the
pipeline's own Phase-2 gate.

### VER-10 — The fail-closed direction is undemonstrable *(executability)*

The `script-test` gate requires *"both directions must be demonstrated."* `steward_report.py`'s
argparse declares only `--request` (`:320`) and calls `load_graph()` with no argument (`:328`), so
it always resolves `SIDECAR_PATH`. There is no way to point it at a fixture — and the fixtures are
WS6 outputs, two phases after the gate's first use.

### VER-11 — The terminal deliverable has no mechanical validation *(executability)*

AC-4 (single-route), AC-6/AC-7 (no owner named) are the load-bearing safety checks on the one
artifact this build exists to produce. Nothing runs them against it. DEC-094-2 names two call
sites, but `steward_report.py` emits only **sentinels** for `next_artifact` and `admissibility`
(`:291-297`) — the adjudicated values never pass through it. WS7's gate is `artifact-review`:
human eyeball only.

### VER-12 — DEC-094-1 self-exempts a second frozen contract *(constitutional)*

DEC-094-1 declares `organism.schema.json` constitutional for the control that is *absent* (C8) and
non-constitutional for the control that is *present* (the FIB §6 re-freeze) — in one paragraph,
marked `verification: assumption`.

`FEATURE_BOUNDARY:5` is restrictive ("may **only** touch…") and its Writes list (`:16-21`) does
**not** include `organism.schema.json`. The upstream reasoning that makes the ruling schema
constitutional applies verbatim: `SEC-NOTE:18` — *"the schema is the enforcement boundary; an
un-ratified amendment becoming authoritative is a constitutional bypass (FIB §6)"* — and
`SEC-NOTE:47` names "weakening `additionalProperties: false`" as a T8 attack vector.

*The technical choice (one nested block) is sound and survives audit. Only the authorization is
invented.*

### VER-13 — WS7 pre-authors the judgment tier *(constitutional)*

WS7 fixes `required_sdlc_artifact: ADR`, `next_artifact: [ADR]`, **and the content of the
rationale** as pass/fail acceptance criteria — before the worker runs.

`FIB:329` (§10) is explicit: the next artifact *"is conditioned on the resolved posture… It does
**not** preordain `[ADR]`."* If the worker selects `investigation` — a member of the mechanically
permitted set, named co-equally by ADR-065 §4 — WS7's gate **fails**. This is a governance decision
made in the spec and then attributed to the Steward's judgment.

It also destroys the base arc's independence property (`EXEC-H-P4:278` — the skill run is fed only
the CLI stdout; the golden is the oracle, never an input).

**Compounding:** `selected_route_reason` is specified to cite ADR-065 for the proposition that
*"only an ADR discharges"* the gap. ADR-065 says no such thing — `:50` routes to
`[ADR, investigation]`, and its Non-Goals disclaim resolving what constitutes ratification. That is
the C2 `section-supports` failure mode applied to the ruling's own reasoning.

---

## 4. Unowned Acceptance Criteria

Mapping every AC to a workstream + gate surfaced three with no falsifiable owner:

| AC | Owner | Problem |
|---|---|---|
| **AC-11** | WS2, `artifact-review` only | A machine-checkable cardinality invariant (at most one active ratified `authoritative_site` per `(meaning, authority_scope)`) that **nothing checks** |
| **AC-2** | WS1/WS4/WS6 | "No invariant reported controlled" is defended only by a risk-register note telling reviewers to eyeball it |
| **AC-7** | WS7, `artifact-review` | "no control executed / no corpus ingested / no site discovered from code" — unobservable at document review |

Also unowned: **byte-stability**. WS4 asserts *"Output remains byte-stable across runs"*; its gate
is a **single** invocation, and WS6 lists no such test. No existing harness asserts determinism.
`steward_report.py:345` uses `sort_keys=False` (insertion-order dependent) and `:103-117` shells
out to `git hash-object` against the working tree.

---

## 5. Adjudicated Conflicts

Where auditors disagreed, or where I checked a claim myself:

| Claim | Source | Verdict |
|---|---|---|
| Gate "22 edges" is wrong (34 actual), gate unpassable | Constitutional | **Refuted.** 34 total, but exactly 22 register edges (`e1..e22`). Validator exits 0 printing that string. The count is a hardcoded f-string, but the substance is checked by the Tier-A set diff. Gate is passable. |
| `permitted_sdlc_routes` fix = pin a derivation table emitting `investigation` | Evidence | **Incomplete.** Ignores that `investigation` is not in the frozen enum. |
| `permitted_sdlc_routes` fix = substitute `[ADR, PRD]` | Executability | **Incorrect.** Silently narrows ratified PRD AC-4 text on build authority. |
| DEC-094-3 has a circular/self-invalidating hash | *my hypothesis* | **Refuted.** Digests are written into the *ruling*, never the file being hashed. `$defs/edge` contains no digest field. |
| DEC-BUILD-1 overturn is a build self-authorization | *my hypothesis* | **Refuted.** `ADR-064:45` (Accepted, owner "Human") explicitly overturns it, scoped to governance fields only. Properly authorized. |
| The unresolvable-slug risk is self-contradictory | *my hypothesis* | **Refuted, but the risk text is stale.** f-2 was already remediated (`D3LT-ORGANISM-GRAPH-v0.yaml:485-488`) and carries the note "the 2026-06-26 audit does not exist and is NOT cited." The gate is GREEN and stays GREEN. The risk register described a graph state that no longer exists. |
| Anchors don't resolve | Evidence | **Mostly refuted.** ADR-039 §D3 at exactly line 199; RCA §5 at 108; RCA §7 at 128; RFC §6.1 at 169 — all exact. **One failure:** `ADR-064 §3` does not exist (no numbered sections). |
| DAG has a cycle / WS3↔WS5 deadlock | *my hypothesis* | **Refuted.** Topologically consistent; every `depends_on` resolves to a strictly earlier phase. |

---

## 6. Ranked Blocking List

**Front door — resolve before any workstream runs:**

1. **VER-1** — FIB scope authority unratified
2. **VER-2** — RCA oracle unratified; every WS1 binding depends on it
3. **VER-8** — C8 unmet, and the attestation escape is not authorized

**Structural — resolve before the build starts:**

4. **VER-7** — human gates agent-executed, no digest binding ratified→consumed
5. **CONS-2** — C2 `section-supports` restored
6. **CONS-1** — WS1 gates on checks WS5 builds (false green)
7. **VER-12** — `organism.schema.json` self-exemption
8. **VER-9** — candidate contract on the authoritative path
9. **VER-3** — pytest gate exits 5

**Correctness — resolve before the exemplar ships:**

10. **CONS-3 / VER-6** — route vocabulary + cardinality vs ratified ADR-065; `widen`/`narrow` inversion
11. **VER-4** — `lifecycle: accepted` contradicts ADR-039
12. **VER-5** — AC-1 evidence paths should be code, not documents
13. **VER-13** — WS7 pre-authors judgment; citation unsupported by its source
14. **CONS-5** — self-declared provenance (`source_type`, `ratified_by`)
15. **VER-10 / VER-11** — no fixture entry point; terminal ruling unvalidated
16. **CONS-4** — negative fixtures assert no specific error
17. **§4** — AC-11, AC-2, AC-7, byte-stability unowned

---

## 7. Remediation Classification

Findings split into two categories that should be handled separately and in this order.

### 7a. Defect corrections — stay inside the existing architecture

These make the spec *true* without changing its shape. Low risk, independently verifiable:

- pytest → the repo's plain-script harness idiom (VER-3)
- `widen` → `narrow`, and `ADR-064 §3` → `ADR-064 Decision item 3 (line 47)` (VER-6, CONS-2)
- `lifecycle: accepted` → transcribed status, with the conflict surfaced upstream (VER-4)
- C2's fifth component restored from SEC-NOTE/PRD (CONS-2)
- WS2 candidate path split from the authoritative path (VER-9)
- AC-1 evidence paths → the two migration line-ranges the RCA already supplies (VER-5)
- Honest scoping of what the Phase-1 gate proves (CONS-1)
- Stale slug risk corrected; docstring-as-control replaced by a test
- `permitted_sdlc_routes` derivation table pinned; digest canonicalization pinned (loader +
  `width=4096`, both forks reproduced)

### 7b. Structural changes — these reopen architecture

**These should not be applied until the front-door blockers resolve**, because their premises
depend on how the human answers §8:

- Splitting the generic `decision-approved` gate into distinct named non-automatable gates
- Adding human-precondition workstreams for FIB and RCA ratification (changes the phase graph)
- Adding digest bindings (`ratified_schema_sha`, `oracle_pin`) to bind ratified→consumed
- New tool surface: `--ruling` and `--graph` CLI entry points

**Note the irony worth weighing:** an audit substantially about FIB §14 platform-bootstrap drift
produces remediation that *adds validator surface*. `--ruling`, `--graph`, and `oracle_pin` are new
capability. Each needs justification against §13 rather than assumption — the alternative is
accepting a narrower, honestly-scoped claim about what this exemplar proves.

---

## 8. Questions Requiring a Human Decision

1. Did a human ratify the FIB on 2026-08-06? If so, why does it still read "awaiting human
   ratification," and where is the record?
2. Who ratified `LOYALTY-DECAY-GENEALOGY-RCA.md`? If nobody, PRD AC-1/AC-2's "human-ratified
   investigation finding" is false and every WS1 binding is an agent observation.
3. Must the WS3 ratification record be a separate human commit binding a digest, or is an
   agent-authored record acceptable?
4. Is `organism.schema.json` a constitutional contract requiring the §6 gate? DEC-094-1 answers
   both ways.
5. Does ADR-065 §4's `[ADR, investigation]` yield to PRD AC-4's `[ADR]` — and by which human act?
6. If the worker independently selects `investigation`, is that a WS7 pass or a failure?
7. Is `check-constitutional-change-control.sh` guaranteed never to be wired into CI (FIB §13)?
8. Does C8's already-fired scope (ADR-064/065 accepted under an unprotected repo) get recorded as
   residual exposure, or does it require retroactive treatment?

---

## 9. What Survives Attack

Worth recording, since a review that only lists defects misrepresents the document:

- **DEC-BUILD-1's overturn is properly authorized** — `ADR-064:45`, Accepted, human-owned, scoped
  to governance fields only. I expected a self-authorization and did not find one.
- **DEC-094-4** (no `queries.py` change) correctly honors the frozen D1 = Option A.
- **The §13 gate is cited correctly throughout.** No §13 item is opened; out-of-scope items are
  carried as explicit exclusions.
- **The bare-slug handling is the spec's best moment** — it correctly instructs that C2 should fail
  closed rather than inventing a path.
- **DEC-094-3** discharges ADR-064's digest mandate with a defensible 40-hex/64-hex split.
- **AC-1 fake-detection** correctly identifies the most-fakeable criterion, even though its
  mitigation is too weak.
- **The DAG is sound.** No cycles; every dependency resolves to an earlier phase.
- **Four of six citation anchors are exact** — better than typical for a document this size.

---

## 10. Meta-Finding

The recurring pattern across all three angles is worth stating on its own, because it is the same
defect the feature exists to instrument, occurring inside the instrument:

> **FIB §4: "binding-present ≠ binding-correct." A populated `required_controls` list is a claim,
> not a control.**

The EXEC violates this in at least six places: a docstring mitigating platform drift; C2's
ratification check routed into an already-true flag; `source_type` self-declaration; the
`ratified_by` escape hatch; a gate asserting checks it cannot perform; and three constitutional
gates whose enforcement is an agent writing a document that says the gate passed.

The spec describes the disease accurately and then contracts it.
