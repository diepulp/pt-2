# C8 Change-Control Verification Record — PRD-094 / EXEC-094 WS0

> **Verdict: C8 is DEFERRED on the record — not satisfied, and not to be configured.**
> Governing disposition: [SEC-NOTE Disposition Amendment 1](../../../../30-security/SEC-NOTE-ORG-GRAPH-RETROFIT.md) (human, 2026-08-12).
> Produced by EXEC-094 WS0. Verified, never configured (PRD AC-8 verification / DA P1-4 / DEC-094-8).

| Field | Value |
|---|---|
| Control | SEC-NOTE **C8** — change-control on constitutional files |
| Posture | `deferred_for_single_maintainer_exemplar` |
| Satisfied | **No** — deferral is not satisfaction |
| Verified | 2026-08-12 |
| Re-runnable check | `python tools/organism-graph/check_constitutional_change_control.py` |
| Check result | **GREEN — deferral holds** (exit 0, no revisit trigger fired) |

---

## 1. State as found

Recorded exactly as observed. Nothing was configured to improve this state, and nothing below is characterized as met.

**Branch protection — `not_protected`.**
`gh api repos/:owner/:repo/branches/main/protection` → `404 "Branch not protected"`. The default branch has no protection rules.

**CODEOWNERS — does not cover the constitutional paths.**
`.github/CODEOWNERS` exists but covers only Player-360 frontend surfaces (`/components/player-360/**`, `/lib/navigation/**`, `/hooks/player-360/**`, `/components/player-dashboard/**`). None of the following are covered:

- `docs/00-vision/agentic-loop/agentic-harness/00-authority/`
- `docs/00-vision/agentic-loop/agentic-harness/40-deliverables/`
- `tools/organism-graph/`

The existing entries additionally name `@pt2-frontend-team`, which the file itself annotates *"Replace with actual GitHub team/user"* — so there is no live owner even on the paths that are listed.

**Single-maintainer premise — independently confirmed.**
`gh api repos/:owner/:repo/collaborators --jq length` → **1**. The operating-model assumption underpinning Amendment 1 is verified rather than asserted.

> **Note on a working-tree change made and reverted during this build (2026-08-12).** CODEOWNERS entries naming `@diepulp` for the constitutional paths were added to the working tree, reviewed against this disposition, and **reverted** before commit. The decision was to defer the whole enforcement limb rather than half of it, keeping the record and the reality in exact alignment. Recorded here so the reversion is legible as a deliberate governance choice rather than an accident.

## 2. Why deferred rather than configured

Under a single-maintainer model, CODEOWNERS routes review of a change to the same human who authored it, and branch protection gates a merge that same human approves. That is ceremonial separation, not separation of duty: it produces an audit trail that *reads* as independent review while providing none.

Configuring it would make the control harder to reason about later, because a future reviewer would see an enforced C8 and reasonably infer a second pair of eyes existed. **Under Amendment 1, configuring branch protection or CODEOWNERS for these paths is an anti-requirement.**

## 3. Accepted residual risk

Carried verbatim from Amendment 1:

- no independent repository enforcement of constitutional-file mutation
- governance artifacts rely on sole-maintainer review discipline
- direct `main` mutation remains technically possible

**Threat-model consequence:** SEC-NOTE **T8** (constitutional-artifact mutation) drops from *preventively* controlled to **detectively** controlled. A mutation is no longer prevented; it remains evident.

## 4. Temporary controls

| Control | Status | Carried by |
|---|---|---|
| Human ratification remains mandatory | **Engineered** | WS3 re-freeze gate, WS8 efficacy gate |
| Record exact artifact hashes | **Engineered** | C6 / DEC-094-3 — five digests emitted by WS4 |
| Keep provenance and final ruling validation | **Engineered** | C2/C5/C9 (WS5) + WS7 post-judgment re-validation |
| Inspect governance diff before commit | *Operator discipline* | Maintainer — no tooling enforcement |
| Do not grant additional write access casually | *Operator discipline* | Maintainer — partially observable via the collaborator-count trigger |

Three of five are controls this build actually implements. The tamper-evidence property C8 was protecting — no silent mutation of the graph, schema, or oracle — therefore survives via content digests and fail-closed validation rather than via branch permissions. What is genuinely lost is **independent review**, which is single-maintainer-inherent and accepted above by name.

The two operator-discipline rows are the ones with no tooling behind them, and so the ones that decay silently. That is why the check script covers the mechanically-detectable revisit triggers rather than leaving all four to memory.

## 5. Revisit triggers — evaluated 2026-08-12

| Trigger | State | Basis |
|---|---|---|
| Second human contributor gains write access | **not fired** | 1 collaborator (mechanically verified) |
| Autonomous merge / write capability introduced | **not fired** | No auto-merge policy; no agent holds merge authority |
| Steward begins materially gating production work | *judgment — surfaced* | v0 is one exemplar ruling, gating nothing in production |
| Governance layer expands beyond the v0 exemplar | *judgment — surfaced* | Bounded to `e3`; anything further is FIB §13-gated |

The two judgment triggers are surfaced for human evaluation at the WS0 and WS8 gates rather than machine-decided. The check script reports them as `indeterminate` by design and does not treat its own inability to judge them as a pass.

**On revisit:** C8 reverts to its original `fail_closed` posture and independent enforcement must be configured before further constitutional artifacts are accepted. At that point CODEOWNERS becomes substantively valuable rather than ceremonial.

## 6. WS0 acceptance criteria — disposition

- [x] Branch protection state recorded (**not protected**)
- [x] CODEOWNERS coverage recorded (**not covered**; placeholder owner noted)
- [x] Controls **deliberately not configured** (anti-requirement under Amendment 1)
- [x] Amendment 1 cited as governing disposition; residual risk / temporary controls / revisit triggers reproduced
- [x] Record states plainly that C8 is deferred, **not** satisfied
- [x] No revisit trigger fired
- [x] Check is re-runnable (`check_constitutional_change_control.py`), covering the mechanically-detectable triggers

**C8 item: RESOLVED for WS0 purposes** — by disposition change, not by satisfying the control.

---

*Scope: this record disposes of the C8 item only. The FIB and RCA ratification items are recorded separately in [`PRD-094-ratification-state-verification.md`](./PRD-094-ratification-state-verification.md); neither has a deferral lane, and Amendment 1 does not reach them.*
