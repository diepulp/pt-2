---
id: ADR-064
title: Loyalty Printing — Browser Iframe Pilot Transport Exception
status: Accepted
date: 2026-07-07
deciders: [lead-architect, product-owner]
affects: [LoyaltyService]
extends: ADR-062
depends_on: ADR-062
classification: [CLS-007 external_integration]
references:
  - docs/80-adrs/ADR-062-loyalty-instrument-printing-controlled-path.md
  - docs/80-adrs/ADR-063-loyalty-print-agent-deployment-standard.md
  - docs/80-adrs/ADR-045-pilot-reward-instrument-fulfillment.md
  - docs/10-prd/PRD-095-browser-iframe-receipt-printing.md
  - docs/00-vision/iframe-print/FIB-H-POS-BROWSER-IFRAME-PRINTING-001.md
  - docs/20-architecture/specs/loyalty-printing/FEATURE_BOUNDARY.md
  - docs/20-architecture/specs/loyalty-printing/SEC_NOTE.md
  - docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.yaml
---

# ADR-064: Loyalty Printing — Browser Iframe Pilot Transport Exception

> **Short, decision-only ADR (extends ADR-062).** Authorizes one bounded, single-surface pilot
> exception and scopes two ADR-062 clauses. It does **not** reopen ADR-062/ADR-063 transport
> selection, does **not** modify ADR-062 D1–D8 or ADR-063 D1–D7, and does **not** touch the
> controlled agent path, `print_attempt`, or ADR-045's off-surface `window.print()` usage.

## Status note

Raised by **PRD-095 (Browser Iframe Receipt Printing — Pilot Transport)** as the resolution of its
`Draft → Approved` approval blocker **GATE-BOUNDARY-1**. Scope authority for the feature is the frozen
**FIB-H-POS-BROWSER-IFRAME-PRINTING-001** (P0). This ADR is *additive* — it mirrors how ADR-063
`depends_on` ADR-062 and how ADR-062 `extends` ADR-045; ADR-062 remains **Accepted (Frozen)** and
pristine.

## Context

ADR-062 established the controlled loyalty print path: `FulfillmentPayload → ReceiptDocument →
renderer (ESC/POS/fake) → adapter → managed local agent → OS spooler → printer`, with a durable
`print_attempt` audit lifecycle and the four-state result vocabulary `requested | submitted | failed
| unknown`. In the deployed pilot topology the app runs on Vercel cloud and **cannot reach the
operator workstation's loopback agent** (`127.0.0.1:9099`) — production dispatch for the controlled
path is unresolved and owned by a separate successor arc (the cloud-print connector). The FIB
authorizes a **browser-mediated** alternative for the pilot: render the receipt as HTML, load it into
a hidden iframe, and call `iframe.contentWindow.print()` so the operator selects the connected Epson
via the native dialog — **zero local-service install, invocation-only truth, no server audit lane**.

This creates an apparent contradiction with two ADR-062 statements on the named loyalty redemption
surface, which is why the reconciliation is an ADR-altitude act rather than a downstream-spec edit:

1. **ADR-062 D6** — *"HTML/iframe is demoted to preview-only on this surface — never the production
   payload."*
2. **ADR-062 D4 / ADR-063 D7** — a browser-print fallback on that surface is *"never automatic — it
   requires an explicit operational decision"* and *"does NOT silently revert to `window.print()`"*.

Neither clause is a **categorical** ban on browser-native printing: D4/D7 forbid only *automatic /
silent* fallback (to preserve duplicate-safety), and D4 **explicitly contemplates** browser printing
on the surface via *"an explicit operational decision."* D6's *"production payload"* is the
renderer→adapter pipeline term — it governs which renderer may feed the **controlled adapter**, which
is exactly what the `html-preview-renderer` `canonical:false` runtime guard enforces. But because
these are **frozen ADR decisions**, and because the CLS-007 classification standard requires an ADR
*"if … delivery … [is] affected"* (a new delivery mechanism on a governed surface **is** affected),
a FEATURE_BOUNDARY amendment alone cannot authoritatively scope them. This ADR records that decision.

## Decision

### D1: Authorize the browser iframe pilot transport as ADR-062 D4's "explicit operational decision"
On the named loyalty redemption surface, a **browser-mediated iframe print transport** (PRD-095;
`iframe.contentWindow.print()` over receipt HTML) is **authorized as a bounded pilot transport**. It
is the concrete realization of the *"explicit operational decision"* escape valve ADR-062 D4 /
ADR-063 D7 already contemplated but never instantiated. It is **additive to** and **mutually
exclusive with** the ADR-062 controlled agent path — selected per deployment/configuration, never a
runtime or error-recovery fallback.

### D2: Scoped exception to ADR-062 D6 ("HTML preview-only / never the production payload")
Two things, kept honest and separate:

1. **Interpretation (no change to D6):** D6's operative clause governs the **controlled pipeline's
   renderer selection** — a transport-specific renderer produces the production payload and the adapter
   sends it to the device; the HTML/preview renderer MUST NOT feed the **controlled adapter/agent**
   (the `canonical:false` runtime guard and the NFR-5 ESLint ban both **stand, unchanged**). The
   browser pilot transport does not render into or submit through the controlled pipeline, so it does
   not touch that clause.
2. **Narrow exception (this ADR relaxes one surface guarantee):** a reasonable reader also took D6 +
   the FEATURE_BOUNDARY line to mean *"on the loyalty redemption surface, the thing that physically
   prints is always the certified canonical payload."* This ADR **does relax that guarantee** — under
   the explicitly-configured browser pilot config, the thing that prints is the `lib/print` HTML
   render, which carries **no `receipt_document_hash` provenance**. This is a deliberate, bounded
   exception, **not** a claim that D6 "only ever meant the pipeline." For the **controlled config the
   canonical-payload guarantee holds unchanged**; the relaxation is confined to the browser pilot
   config and the constraints of D3. (An extends-ADR is the correct vehicle for a scoped exception; it
   does not reopen or amend ADR-062, which stays Frozen.)

### D3: Binding constraints (PRD-095 BINV-1..5) — the exception is valid only under all of these
1. **Invocation-only truth** — the transport may record only that the print dialog was invoked
   (`afterprint`/timeout are UI signals). It MUST NEVER claim physical print success.
2. **No `print_attempt` authored** — the browser path writes **no** `print_attempt` row and adds
   **no** new RLS policy, execution role, or server audit lane.
3. **No controlled-path fallback** — ADR-062 D4 / ADR-063 D7 **INV-5 preserved verbatim**: the
   controlled path never silently reverts to `window.print()`; the two transports never intermix.
4. **No four-state vocabulary reuse** — ADR-062 D3 / PRD-093 **INV-2 untouched**: the browser path
   MUST NOT emit `submitted` (a spooler-custody claim it cannot make) or reuse `requested | submitted
   | failed | unknown`. Its labels live in a **distinct namespace** (e.g. `print_dialog_opened`).
5. **No physical-print success claim**, and **explicit pilot configuration only** — mutually
   exclusive with the controlled agent path.

These constraints preserve the SEC_NOTE controls that motivated D4/D6: **T1/C1 no-authoring** (a
print never mints/mutates a `promo_coupon`), **T7 duplicate-safety** (no silent fallback + manual
reprint only → a duplicate *print* cannot mint a duplicate *instrument*), and **T8
preview-as-production** (structurally moot — there is no controlled/certified device path on this
configuration to substitute into; the browser transport is quarantined from the controlled adapter).

### D4: Classification — CLS-007 without CLS-003 (no authoring)
The browser transport is **CLS-007 External Integration** (the Epson/browser print pipeline is
outside PT-2). **CLS-003 Authoring does not apply**: CLS-003's admission test is *"if the feature
changes what the system knows to be true"* — this transport writes **no** domain fact (no
`print_attempt`, no `promo_coupon` mutation, no DB write), so it changes nothing the system knows to
be true. Dropping CLS-003 relative to ADR-062/PRD-093 (which are CLS-007 + CLS-003) is **correct**,
not an anomaly. This ADR is the CLS-007 *"adr_if delivery affected"* record; its required-property
posture: **failure model** = invocation-only + manual retry (no fabricated success); **data
ownership** = no new store, no `print_attempt`; **casino scoping** = inherits the surface's ADR-024
authoritative context, no new RLS lane; **retention/observability** = nothing persisted, pilot-only.

### D5: No reopening; pilot-scoped; expansion is a new artifact
This ADR does not modify ADR-062 D1–D8, ADR-063 D1–D7, the `print_attempt` schema/lifecycle/RPCs, the
controlled adapter/agent, or ADR-045's retained off-surface `window.print()`. Any of the following is
a **new FIB/ADR**, not covered here: a persisted browser-invocation signal / audit lane; use on any
surface beyond the single named loyalty redemption surface; a cloud-to-local connector; or any claim
of physical-print success. These mirror the FIB §K/§L expansion triggers.

### D6: Enforcement posture — the exception is codified, not just documented
The preview-only posture this ADR scopes is enforced in **three** places, all of which the pilot must
handle explicitly: ADR-062 D6, the FEATURE_BOUNDARY, and the **active NFR-5 ESLint rule**
(`eslint.config.mjs`, PRD-092 WS8) that bans `window.print()` on `components/loyalty/**` +
`hooks/loyalty/**`. The pilot MUST amend that rule **surgically** — permit the transport only via the
sanctioned `lib/print` entrypoint, without re-permitting bare `window.print()` — and MUST add a real
module-boundary guard (controlled orchestration may not import `lib/print/*`), because the existing
selector matches only literal `window.print` and does **not** catch the `iframeWin.print()` form. A
wholesale rule-disable is a violation of this decision, not an implementation shortcut. (PRD-095
FR-13.)

### D7: Sunset — the exception does not become permanent policy by default
This exception is **pilot-bound**. It **expires and requires re-review** when either (a) the browser
printing pilot concludes, or (b) the cloud-print connector successor arc lands a production dispatch
path — whichever is first. On expiry, the surface reverts to controlled-path-only unless a successor
ADR explicitly re-authorizes the browser transport. This prevents a bounded pilot relaxation of a
Frozen controlled-path guarantee from silently ossifying into standing architecture policy.

## Consequences

**Positive**
- Unblocks the FIB-authorized pilot with **zero local-service install**, sidestepping the unresolved
  Vercel→workstation topology that blocks the controlled path.
- **Preserves controlled-path integrity and duplicate-safety**: INV-2/INV-5, the `print_attempt`
  audit, the `canonical:false` guard, and the no-authoring invariant are all untouched.
- Keeps **ADR-062 frozen and pristine** — the exception is an additive extends-ADR, not an amendment
  to the controlled-path standard.
- Records the D4/D6 interpretation **durably**, so the cloud-connector successor arc and any future
  print surface inherit a clear precedent instead of re-deriving it.

**Negative / accepted**
- **Epistemic downgrade on the browser configuration** (explicitly accepted by the FIB, P0): no
  provenance hash, no server audit row, no server-observed outcome — the browser cannot prove physical
  print. Operator copy must carry invocation-only truth (D3.1).
- **Uncertified-render risk (SEC_NOTE T8) is accepted, not eliminated (D2.2):** the HTML render that
  physically prints has no `receipt_document_hash` provenance link. Bounded by using the reviewed
  `lib/print` templates (the prior ADR-045 production renderers) and pilot scope — **not** by any
  server-side layout-integrity guarantee.
- **Reopens ADR-045 GAP-C0 on this surface:** no `print_attempt` print-history record. A dispute over
  whether a coupon was printed has no server evidence either way. Accepted for pilot; restoring a
  record is a successor decision (FIB §K).
- **Physical-duplicate safety is a forward dependency, not a current guarantee:** the browser path has
  no idempotency key / no `print_attempt` uniqueness, so N clicks = N papers with the same validation
  identifier. Coupon **redemption is unimplemented today** (`cleared` is a post-v0 placeholder), so
  in-system double-redemption is not a live vector — but the durable control (single-use `issued →
  cleared`, row-locked, modeled on `rpc_void_promo_coupon`) **binds the future redemption slice** for
  **both** transports (PRD-095 FR-10 / R-8). Residual: a bearer coupon could be manually honored twice
  with no browser-path audit trail — an accepted pilot risk under product/compliance sign-off (R-6).
  Manual-reprint-only (BINV-5) does **not** bound physical duplicates. `promo_coupon_validation_unique`
  keeps identifier→row 1:1.
- Two transports exist for the same surface; they are **mutually exclusive per deployment** (D1/D3.5),
  so no runtime ambiguity, but reviewers must hold both models in mind.
- Reversing the pilot = disable the browser-transport configuration; there is no residual browser
  printing under the controlled configuration.

## Downstream obligations

- **PRD-095:** GATE-BOUNDARY-1 is **satisfied** by this ADR; PRD-095 may proceed `Draft → Approved`
  once its remaining content-only open questions (OQ-1 width, OQ-2 hidden/visible, OQ-3 result label)
  are dispositioned. PRD-095 §9 ADR-058 block (CLS-007 without CLS-003) is ratified by D4.
- **FEATURE_BOUNDARY:** the "Pilot Transport Exception" section is ratified **by this ADR** (authority
  = ADR-064), not by a standalone reviewer sign-off.
- **Terminology:** the browser-transport labels are **local integration-contract vocabulary** in a
  namespace distinct from the four-state contract; per ADR-062's terminology posture, **SRL admission
  is not required** (`srl_required: false`) — a local glossary + operator-copy review + the
  invocation ≠ printed invariant govern them.
- **SRM:** no change — this is a posture decision within the existing `LoyaltyService.InstrumentPrinting`
  submodule (ADR-062 D1); no new bounded context, no SRM row, no SRM version bump.
- **FIB:** no amendment required — FIB-H-POS-BROWSER-IFRAME-PRINTING-001 already scopes this transport.
