# LANE 2 — SKILL ROUTING MATRIX (FOR REVIEW)

**Status:** **ADOPTED 2026-09-03 — now binding via EXEC-097.** (Was: review draft, non-binding.)
The status line is updated rather than left standing, because "does not modify EXEC-097" became
false the moment the matrix was folded in; a stale non-binding marker on a binding document is the
same documentary-vs-mechanical gap this arc keeps catching.
**Generated:** 2026-09-03
**Subject:** `docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md` (16 workstreams)
**Build state at generation:** checkpoint `PRD-096.json` — `current_phase: 3`, `status: paused_before_phase_3`.
Complete: `WS0_BASELINE`, `WS11`, `GATE_R6`, `GATE_L2_H1`. Pending: the other 12.

**Two questions this document answers:**

1. Is `delt-python-harness`, blanket-routed to all 16 workstreams, **suitable per workstream**?
2. Where do the six newly-vendored Python skills map, and **what must be overridden** when they are used?

Rows for the four completed workstreams are retrospective; they are included because they establish
precedent for the twelve that remain and because two of them carry a routing finding.

---

## 0. The enforcement gap (read before the matrix)

`delt-python-harness/SKILL.md` lines 35–49 already publish a companion-skill table naming all six
skills, with `verifying-external-behavior` and `testing-python-libraries` marked **mandatory**. The
matrix below is therefore not proposing a new relationship — it is proposing that an existing,
**unenforced** one be made reviewable. Three verified observations:

| # | Observation | Evidence |
|---|---|---|
| **G-1** | The six companion names appear in `SKILL.md` **only** at lines 37–42. None of the eight rules cites a companion at the point of need — rule 8 points to `references/ORACLE-CHECKS.md`, rule 5 to `references/LANGGRAPH-BOUNDARY.md`. Exactly one reference file mentions a companion (`LANGGRAPH-BOUNDARY.md:60` → `verifying-external-behavior`). | `grep -n` over the skill and its references |
| **G-2** | The EXEC schema has **no slot** to record a companion. `REQUIRED_WORKSTREAM_FIELDS = {name, executor, executor_type, depends_on, outputs, gate}`; `executor` is a single scalar validated against `VALID_SKILLS`. EXEC-097 mentions the six skills **zero times**. A workstream invoking none of them validates clean and passes its gate identically to one invoking all six. | `validate-execution-spec.py:72,113,398`; `grep -c` over EXEC-097 → 0 |
| **G-3** | Four of the six are explicitly discretionary — *"invoked when their surface actually appears"*, with a warning that invoking all six is *"its own smallness problem"*. Sound advice; but it places the routing decision in-flight, under the context pressure where generic instincts are strongest. | `SKILL.md:44–45` |

**Counter-evidence, stated fairly.** In the one completed workstream where a companion was mandatory
(WS11), the method *was* applied: `LANE-2-RUNTIME-PIN-RECORD.md:64` reads *"Each row is an executed
probe, not a documentation reading"*, and E3-R5 was proved across **two separate interpreter
processes** sharing only the sqlite file. Whether `verifying-external-behavior` was formally invoked
or the discipline came from delt rule 5 **cannot be determined from the artifact.**

That is the precise shape of the gap: the practice is not absent, it is **unrecorded and
unenforced** — so it can be neither relied upon for the twelve pending workstreams nor audited
afterward.

---

## 1. Verdict taxonomy for `delt-python-harness`

| Verdict | Meaning |
|---|---|
| **CORE** | The workstream's central failure mode *is* a delt rule. No generic skill knows it. Routing is correct and load-bearing. |
| **THIN** | Routing is correct but only peripherally engaged; most of the skill is inert. Harmless, low value. |
| **PREPARER ONLY** | delt may *prepare* the claims; the authority to pass is a **human**. The `executor` field cannot express this. |
| **MISROUTED** | The workstream's act is not implementation. Another authority owns it. |

**Tally:** 12 **CORE** · 1 **THIN** (`WS0_BASELINE`) · 2 **PREPARER ONLY** (`GATE_L2_H1`,
`WS_EFFICACY`) · 1 **MISROUTED** (`GATE_R6`, interpretive half).

**Headline:** 13 of 16 are CORE or THIN — the blanket routing is **substantially correct**. The
three genuine exceptions are `GATE_R6` and the two human gates; `WS0_BASELINE` is correctly routed
but barely engages the skill.

---

## 2. The matrix

Companion codes: **VEB** `verifying-external-behavior` · **TPL** `testing-python-libraries` ·
**IPQ** `improving-python-code-quality` · **DPA** `designing-python-apis` ·
**BPC** `building-python-clis` · **WDR** `writing-defect-reports`.
Overrides **O-1…O-6** are defined in §3.

| WS | Phase | delt verdict | Why | Companions | Overrides |
|---|---|---|---|---|---|
| **WS0_BASELINE** ✅ | 0 | **THIN** | Mechanical preflight — `shasum` + `cp`. The eight rules are inert; only the *persist-then-compare* discipline (the gate command must **perform** the persistence, not print) engages. | — | — |
| **WS11** ✅ | 1 | **CORE** | Rule 5 + the **documentation-authority rule** (ADR-067-B §2.3): a Platform/Server-sourced claim is inadmissible *even when factually true*. No generic skill carries this. | **VEB** (mandatory), WDR | O-1 |
| **GATE_R6** ✅ | 2 | **MISROUTED** (interpretive half) | A §2.8 comparative re-examination **re-opens a ratified selection**. delt's own stop-list says *"Route up, don't decide… you implement inside decided boundaries; you do not move them."* Interpretation of ADR-067-B belongs to `agentic-harness-authority`; the disposition belongs to a human. delt/VEB supply only the pin evidence. Outcome was sound **because a human ruled**, not because the routing was right. | VEB *(evidence only)* | — |
| **GATE_L2_H1** ✅ | 1 | **PREPARER ONLY** | Titled "HUMAN-ONLY". delt's stop-list: *"You may prepare the claims; only a human passes the gate"* (ADR-067-A §1.5). The validator has **no `human` executor_type** — `skill` or deprecated `task-agent` only. Schema gap, not spec error. | — | — |
| **WS1** | 3 | **CORE** | Highest-value delt row. Rules 1 (provenance), 2 (derived vs produced), 7 (structural negatives). `FIELD-AUTHORITY.md` is the only place the 22 assignments live. The falsifier — a nullable `selected_route` added "for observability" — is precisely what a competent generic agent writes. | **IPQ** (primary), DPA, TPL | O-2, O-4, **O-5** |
| **WS2** | 4 | **CORE** | Rule 3 *is* the workstream: call-**site** count, not call count. Threat **T6** ("an accidental second SGSL") arrives by drift and is unknown to any generic skill. | DPA (Lane 1→2 seam), TPL | O-2, O-6 |
| **WS3** | 4 | **CORE** | Rules 1 + 4 over all 22 authority assignments, enforced **at the write path** — "the matrix exists on paper only" is threat **T3**. | **TPL** (parametrization over 22 rows) | **O-2**, O-6 |
| **WS4** | 5 | **CORE** | Rule 2 (pure derivation vs external production) is the whole predicate design. AC-4's proof is an **import allowlist** — the package's import surface is itself a deliverable. | TPL (property-based), IPQ | O-1, O-2 |
| **WS5** | 5 | **CORE** | Rule 4 verbatim: union keyed by `(capability_id, finding_id)`, **no cross-capability dedup**. *"Helpfully deduplicating identical findings from two capabilities is narrative synthesis wearing a tidier hat"* — falsifies **P3**. | **TPL** (property: dedup never occurs) | O-2, O-6 |
| **WS6** | 6 | **CORE** | **Highest-collision row.** Two surfaces: (a) interrupt/resume **ordering is binding** (DEC-097-11 — no non-idempotent side effect may precede `interrupt()`, or resume replays the append into a duplicate human-authority record); (b) the deliberately narrow CLI pair. Also DEC-097-10: `granted_by` must **not** default to any ambient principal. | **BPC**, **VEB** (interrupt-restart semantics), TPL | **O-1**, **O-3**, O-2 |
| **WS7** | 7 | **CORE** | Rule 6 verbatim — checkpoint is a cache with a stated basis (threat **T1**, *drift not attack*). *"A resume that advances on a stale basis violates the rule even if it later re-derives the same values."* | VEB (restore semantics), TPL (kill-and-resume) | O-2, O-6 |
| **WS8** | 8 | **CORE** | Rule 7: convergence's signature is **structurally incapable** of accepting `ExecutionResult` (threat **T7**). AC-11 replaceability is literally interface design — DPA's strongest row. | **DPA** (Lane 2→3 seam), IPQ, TPL | O-2, O-5 |
| **WS9** | 9 | **CORE** | Rule 3 (same boundary — DEC-097-7 forbids a second call site) + AC-12, **non-discretionary**, which FIB §Q says must be **run as a negative case**, never asserted. | **TPL** (real negative execution) | O-2, **O-6** |
| **WS10** | 10 | **CORE** | The arc's clearest "helpful agent breaks it" case: DEC-097-6 forbids re-invoking any capability on reopen, and *"a naive recompute-everything-derived implementation falsifies P2 **while passing every Lane 2 test**."* | TPL *(cannot discharge — see O-6)* | **O-6**, O-2 |
| **WS12** | 11 | **CORE** | Rule 8 in full: external oracle, `python3 test_*.py` + **exit code**, oracle may never be narrowed. WDR peaks here — an accepted-with-findings outcome **is** a defect report, and reachable-vs-theoretical is exactly oracle rule 2. | **WDR** (primary), **VEB**, TPL | **O-2**, **O-6**, O-1 |
| **WS_EFFICACY** | 12 | **PREPARER ONLY** | Human gate, `gate: decision-approved`. The reviewer must confirm the oracle was **not narrowed** — an authority judgment. delt prepares WS12's evidence; it cannot accept its own exemplar. `agentic-harness-authority` is the better preparer for the narrowing check. | WDR *(prep only)* | — |

---

## 3. Companion-skill overrides (mechanical, not stylistic)

The six skills are **generic library-craft** skills. Lane 2 is a **containment-gated** build. Their
defaults collide with gates that exit non-zero. Each override below is verified.

### O-1 — No new runtime dependency. Ever.
`PRD-096-approved-requirements-delta.txt` is **exactly two lines** (`langgraph==1.2.11`,
`langgraph-checkpoint-sqlite==3.1.1`). `verify_requirements_delta.py` proves
`requirements_after − requirements_before == approved_delta` **exactly**, anchored to
`LANE-2-RUNTIME-PIN-RECORD.md §1`, and exits non-zero on nonconformance.

> **Consequence:** BPC's Click/Typer recommendation and TPL's Hypothesis recommendation would each
> add a line that **fails the WS12 `requirements-delta` gate**. Adding one is not an edit to
> `requirements.txt` — it requires re-opening the WS11 pin record a human signed.
> **Use stdlib `argparse`; hand-roll property cases.**

### O-2 — A pytest pass count is inadmissible evidence.
delt rule 8 and PRD-096 AC-21 (oracle admissibility rule 1): every gate cites
`python3 test_lane2_*.py` **and its exit code**. Arc convention — checks *return a failure list*;
`__main__` exits non-zero.

> **The live trap:** the venv has **no pytest**; system `python3` has **pytest 9.0.1**. A
> pytest-idiom test therefore looks green when run ad hoc and is **invisible to the canonical gate**,
> which resolves `./.venv/bin/python`. This is the exact divergence delt rule 8 records for the SGSL
> modules (19/19 green under pytest; canonical runner exits 1 at RED 10/11).
> **Take TPL's *design* — fixtures, parametrization, property thinking — and reject its *runner*.**

### O-3 — `CliRunner` is unavailable.
Both `click.testing.CliRunner` and `typer.testing.CliRunner` require the dependency O-1 forbids.
Drive the `list-pending-gates` / `grant-gate` / `deny-gate` entry points in-process, or by
subprocess against `./.venv/bin/python`, asserting on **exit code**.

### O-4 — ruff / mypy are out-of-band only.
Neither is installed in the venv nor addable to `requirements.txt` (O-1). IPQ's type discipline is
wanted; its **tooling configuration is not a deliverable** and must never become a gate.

### O-5 — "Completeness" refactors are falsifiers.
IPQ and DPA will suggest filling out an API for symmetry or observability. In this arc:
a nullable `selected_route` **satisfies a reviewer and falsifies P6**; a normalized SGSL value
breaches rule 4; a display sort over `observed_competing_sites` breaches AC-15 (threat T5).
Rule 7 governs: *not nullable, not validated-empty — absent.*

### O-6 — A passing Lane 2 test never discharges an oracle predicate.
Oracle rule 2: every check names an artifact or observation **outside** the Lane 2 build. TPL's
coverage instinct cannot satisfy this. The arc's own recorded teaching point:

> *All four defects the Lane 1 build caught in itself were found by checking the artifact against
> something **outside** the build — never by the mechanical test suite passing.*

WS10 is the sharpest case: P2 falsifies **while every Lane 2 test passes**.

---

## 4. Findings for disposition

| # | Finding | Severity | Proposed disposition |
|---|---|---|---|
| **F-1** | `GATE_R6` routed to `delt-python-harness`, but a §2.8 re-examination is an **interpretive act over ratified authority**, which delt's own stop-list refuses. | Medium — **already executed**; outcome sound because a human ruled. | Record retrospectively that the interpretive half was human/`agentic-harness-authority` work and delt supplied evidence only. No re-execution. |
| **F-2** | `GATE_L2_H1` and `WS_EFFICACY` are human-authority gates carrying an implementation skill as `executor`. | Medium — **schema-forced**, not an authoring error. | Accept as-is for this build; mitigation already present (`gate: decision-approved` + "HUMAN-ONLY" in the name). Consider a `human` executor_type or a `human_gate: true` flag in the validator as follow-up. |
| **F-3** | The companion table is **unenforceable and unauditable** — no schema slot, no gate, no mention in EXEC-097 (G-1/G-2/G-3). | **High** for the 12 pending workstreams. | Adopt this matrix as the review record. Optionally add a `support_skills: []` advisory field to the validator (non-blocking) so invocation becomes recordable. |
| **F-4** | Two companions marked **mandatory** carry house styles that are **partly inadmissible** here (TPL's pytest/Hypothesis; BPC's Click/Typer). Invoking them naively fails a gate. | **High** — WS6 and WS3 are imminent. | Fold O-1…O-6 into the delt skill at the point of need (rule 8 → O-2/O-6; a CLI note → O-1/O-3), rather than leaving them only in the top table. |
| **F-5** | WS11's probe discipline was applied but **attribution is unprovable** from the artifact. | Low. | Have future workstreams name the companion invoked in their output doc — one line, no new machinery. |

---

## 5. Bottom line

The blanket routing is **substantially correct**: `delt-python-harness` is CORE to 12 of 16
workstreams, and its rules map onto their falsifiers with unusual precision. It is **not** a case of
one skill being stretched over unrelated work.

The real exposure is not *which* skill is named — it is that the **companion relationship the skill
already declares has no mechanical existence**, while two of those companions would, followed
literally, fail the containment gates this arc is built to enforce. That is a governance gap of
exactly the kind the arc names elsewhere: **evidence that looks mechanical while enforcement is
documentary** (`verify_requirements_delta.py` docstring, audit P0-1 second pass).



---

## 6. Adoption record — 2026-09-03

Folded into `docs/21-exec-spec/EXEC-097-lane-2-control-plane-e3-exemplar.md`. Every claim was
**re-verified against this environment before adoption**, not accepted on the strength of the
analysis.

### Verification of the matrix's own claims

| Claim | Verified |
|---|---|
| O-1 approved delta is exactly two lines | ✅ 2 requirement lines |
| O-3/O-4 click, typer, hypothesis, ruff, mypy absent from venv | ✅ all five absent |
| O-2 venv has no pytest; system python3 does | ✅ venv `ModuleNotFoundError`; system **pytest 9.0.1** |
| G-2 schema has no companion slot; extra fields tolerated | ✅ validator checks only for *missing* required fields, so advisory fields validate clean |
| F-1 `agentic-harness-authority` not in `VALID_SKILLS` | ✅ absent — added (third shared-infra edit, flagged) |

### O-2 is sharper than drafted — demonstrated, not argued

The matrix says a pytest-idiom test "looks green when run ad hoc and is invisible to the canonical
gate." Verified behavior is worse: run **as a script**, the module defines its test functions and
**never calls them**.

```
test_lane2_pytest_idiom.py   (2 FAILING asserts, one named "P6 falsified")  → exit 0, NO OUTPUT
   the same file under pytest                                               → 2 failed
test_lane2_arc_convention.py (returns failure list, __main__ exits)         → exit 1, correct
```

The known SGSL trap is *green under pytest, red under the script runner*. **This is the inverse and
more dangerous direction: red under pytest, GREEN under the authoritative gate.** A containment test
written in TPL's house style would report PASS while failing. Recorded verbatim in the EXEC-097
header so it is unmissable at WS1.

### Dispositions

| # | Disposition |
|---|---|
| **F-1** | `GATE_R6.executor` → `agentic-harness-authority`, `executor_role: interpretive-authority`. **Retrospective only — no re-execution.** Recorded that the outcome was sound *because a human ruled*, not because the routing was right. |
| **F-2** | `GATE_L2_H1` and `WS_EFFICACY` carry `human_authority: true` + `executor_role: preparer`. `WS_EFFICACY`'s preparer moved to `agentic-harness-authority` (the narrowing check is an authority judgment). Schema gap accepted for this build; a `human` executor_type remains follow-up. |
| **F-3** | Adopted as the review record. `support_skills` + `companion_overrides` now exist per workstream — the companion relationship has mechanical existence for the first time. |
| **F-4** | **O-1…O-6 folded into the EXEC-097 header as BINDING**, with O-2's evidence inline. This was the highest-value finding: WS3 and WS6 are imminent and both carry TPL. |
| **F-5** | `record_companions_invoked: true` on every workstream — name the companions actually invoked in the output doc, so attribution is provable from the artifact rather than inferred. |

### Not adopted

No mechanical guard against the O-2 pytest-idiom shape was built. It is cheap and would close F-4
mechanically rather than documentarily — but the instruction was to adjust *routing*, and building a
new verifier unasked is the scope creep this arc's own guardrails warn about. **Proposed, not
built.**
