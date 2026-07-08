---
id: PRD-095
title: Browser Iframe Receipt Printing (Pilot Transport)
owner: Product / Architecture Review
status: Approved — pilot only, named residuals (2026-07-07)   # NOT production; see §0a Approval Decision
affects:
  - FIB-H-POS-BROWSER-IFRAME-PRINTING-001
  - FEATURE-loyalty-printing
  - PRD-092
  - PRD-093
  - ADR-045
  - ADR-058
  - ADR-062
  - ADR-063
  - ADR-064
created: 2026-07-07
last_review: 2026-07-07
approval_gate_resolved:
  - GATE-BOUNDARY-1: ADR-064  # RESOLVED — escalated to a short ADR (ADR-064) ratifying the FEATURE_BOUNDARY pilot transport exception; Draft -> Approved unblocked
phase: Pilot (Loyalty Receipt Printing — Browser Transport)
pattern: A
http_boundary: false
renders_derived_value_surface: false
---

# PRD-095 — Browser Iframe Receipt Printing (Pilot Transport)

> **Scope authority:** [`FIB-H-POS-BROWSER-IFRAME-PRINTING-001`](../00-vision/iframe-print/FIB-H-POS-BROWSER-IFRAME-PRINTING-001.md)
> (v1, P0, **frozen for downstream design**; downstream expansion **not** allowed without a FIB amendment).
> This PRD implements that brief and must not cross a FIB §K/§L expansion trigger.

> **Relationship to the controlled path (read first):** This PRD delivers a **separate, operator-chosen,
> pilot-only print transport** that runs entirely in the browser. It is **not** a `window.print()` *fallback*
> inside the PRD-092/PRD-093 controlled agent path — that fallback stays **forbidden** (PRD-093 INV-5). The
> two transports are **mutually exclusive per deployment/configuration**; there is never a silent auto-switch
> between them. See §2.3, §5, and §7.3.

---

## 0. Approval Gate (blocking precondition)

> **GATE-BOUNDARY-1 — ✅ RESOLVED via [ADR-064](../80-adrs/ADR-064-loyalty-printing-browser-pilot-transport-exception.md)
> (Accepted 2026-07-07).** `FEATURE_BOUNDARY.md` stated *"HTML/iframe is preview-only on this surface,"* which
> the ADR-062 D6 decision echoes; activating an iframe **print** transport on that surface contradicted it, so
> this was an **approval blocker** (not a DoD item) for `Draft → Approved`.
>
> **Reviewer decision (lead-architect): escalated to a short ADR, not a bare boundary amendment.** ADR-062 D6
> (*"HTML preview-only … never the production payload"*) and ADR-062 D4 / ADR-063 D7 (*browser fallback "never
> automatic … requires an explicit operational decision"*) are **frozen ADR decisions**; a downstream
> FEATURE_BOUNDARY amendment cannot authoritatively scope them, and the CLS-007 standard requires an ADR when
> **delivery** is affected. **ADR-064** (extends ADR-062, additive) records the decision: neither ADR bans iframe
> printing categorically — D4 explicitly permits browser printing on the surface via an *explicit operational
> decision*, which this transport instantiates — and scopes D6 to the controlled renderer→adapter pipeline. The
> `FEATURE_BOUNDARY.md` §"Pilot Transport Exception" is ratified **by ADR-064**. Binding constraints: BINV-1..5.
>
> **A FIB amendment is NOT required** — `FIB-H-POS-BROWSER-IFRAME-PRINTING-001` already scopes this transport.
> **No SRM change** — posture decision within the existing `LoyaltyService.InstrumentPrinting` submodule.
> GATE-BOUNDARY-1 cleared; OQ-1/OQ-2/OQ-3 resolved (§7.3); approval recorded in §0a.

---

## 0a. Approval Decision (Product / Compliance) — 2026-07-07

> **Approved for pilot with named residuals.** This is the product/compliance sign-off closing the remaining
> approval gates (R-6 duplicate-copy residual and T8 / GAP-C0 provenance/audit residual, §7.4). The status is a
> **bounded pilot approval**, not production authorization.

```yaml
approval_decision:
  status: approved_for_pilot_with_named_residuals
  date: 2026-07-07
  accepted_residuals:
    - R-6 duplicate physical bearer-instrument copies without browser-path audit trail
    - T8 / GAP-C0 no receipt provenance hash, no template_version record, no print-history row
  rationale: >
    The browser iframe transport is a supervised pilot transport selected to validate
    workstation-connected Epson receipt printing without local agent, connector,
    lease/report protocol, or server-side print custody. It is invocation-only and
    does not claim physical print success. The duplicate-copy risk is accepted as
    a bearer-instrument pilot residual because coupon redemption is not implemented
    and future redemption is bound to a single-use DB-level transition. The missing
    provenance/print-history risk is accepted with disclosure because the FIB excludes
    a server audit lane for this slice.
  hard_limits:
    - This approval does not authorize production use.
    - This approval does not authorize coupon redemption without single-use redemption.
    - This approval does not authorize compliance/audit claims based on browser print history.
    - This approval does not authorize silent fallback from the controlled path.
    - This approval does not authorize adding a persisted invocation record inside EXEC-095.
  forward_dependencies:
    - Future coupon redemption must implement row-locked, status-guarded single-use redemption.   # R-8
    - Future production print transport must restore provenance/audit expectations through the controlled path or successor cloud-print connector.
```

**Traceability:** `hard_limits` map to BINV-3 (no silent fallback), R-5/GAP-C0 (no audit claims), OQ-4 default
(no persisted invocation record in EXEC-095), ADR-064 D5/D7 (pilot-scoped, non-production, sunset). The two
`forward_dependencies` are tracked as **R-8** (redemption single-use) and the ADR-064 D7 sunset (production
transport). EXEC-095 inherits the register in §7.4 **subject to these hard limits** — in particular E1–E5 must
not add a persisted invocation record.

---

## 1. Overview

- **Owner:** Product / Architecture Review
- **Status:** **Approved for pilot with named residuals** (2026-07-07) — see §0a. **Not** authorized for production.
- **Summary:** Deliver a browser-mediated loyalty-receipt print path for the pilot: render the already-issued
  loyalty receipt as printable HTML, load it into a hidden iframe, and call `iframe.contentWindow.print()` so
  the operator gets the native browser/OS print dialog and selects the connected Epson printer (or the Epson
  default). This lets the pilot validate the loyalty issuance workflow on a workstation-connected Epson **without
  installing any local service, connector, or agent**. The transport already exists — fully unit-tested but
  dormant — in `lib/print/`; this slice **re-activates and re-wires** it onto the live issuance/print-result
  surface with the hardening required for a supervised pilot. The system records that a browser print was
  **invoked**; it makes **no claim** that paper physically printed.

## 1a. Normative Invariants (single source of truth)

These are **normative for the entire PRD**; later sections reference them by ID. If any section appears to
conflict, this block wins.

- **BINV-1 (invocation-only truth).** The browser path can observe only that the print dialog was invoked
  (and, best-effort, that `afterprint` fired). It **must never** claim physical print success from dialog
  open, `afterprint`, or any browser event. Operator copy and any recorded state reflect **invocation**, not paper.
- **BINV-2 (no-authoring invariant, inherited).** A print action on this surface — regardless of outcome —
  **must never** create, mutate, redeem, authorize, or financially reclassify a `promo_coupon` or any ledger
  row. Printing is a delivery concern only (FEATURE_BOUNDARY / SEC_NOTE T1/C1).
- **BINV-3 (transport isolation, no silent fallback).** The browser transport and the controlled agent
  transport are **mutually exclusive per deployment/config**. The app **never** silently falls back from the
  controlled path to `window.print()` (PRD-093 INV-5 preserved). Selecting the browser transport is an
  explicit, configured pilot posture, not a runtime error-recovery branch.
- **BINV-4 (controlled-path vocabulary untouched).** The frozen controlled-path result vocabulary
  `requested | submitted | failed | unknown` (PRD-093 INV-2) is **not extended, reused, or violated** by this
  PRD. In particular the browser path **must not** emit `submitted` (which means *spooler accepted custody* in
  the controlled contract and is an epistemic claim the browser cannot make). Any browser-transport outcome
  labels live in their **own namespace/surface**, distinct from the controlled contract (§5.1 FR-6).
- **BINV-5 (manual reprint only).** Reprint is always an explicit operator action. There is **no** automatic
  reprint and **no** silent auto-retry (FIB §G).

## 2. Problem & Goals

### 2.1 Problem

Floor operators need a simple way to print a loyalty receipt from the web app onto a workstation-connected
Epson printer **during the pilot**, without standing up the cloud-to-local delivery machinery. The current
controlled path (PRD-092/PRD-093) is server-authoritative: it renders a canonical `ReceiptDocument`, writes a
durable `print_attempt` audit row, and dispatches through a **loopback print agent on `127.0.0.1:9099`** fronting
the OS spooler. That path is a genuine engineering asset, but in the deployed pilot topology the app runs on
Vercel cloud and **cannot reach the operator's workstation agent** — production dispatch is unresolved and owned
by a separate successor arc (the cloud-print connector). The pilot does not need autonomous printer orchestration
or server-observed delivery proof; it needs an operator to click **Print**, see the browser dialog, choose the
Epson printer, and let the OS print pipeline submit the job. Browser-mediated printing tests exactly that with
zero new local-service install and zero new connector identity/lease/report infrastructure.

### 2.2 Goals

| # | Goal | Observable metric |
|---|------|-------------------|
| **G1** | A loyalty receipt renders as an Epson-width, browser-printable HTML document | For both instrument families (`points_comp`, `entitlement`), the Print action produces a self-contained HTML receipt sized for the target Epson receipt width via print CSS; visually verified on the target Epson unit. |
| **G2** | The Print action opens the native print dialog via an iframe-backed flow | Clicking **Print** on the issuance/print-result surface loads the receipt into a hidden iframe and invokes `iframe.contentWindow.print()`; the browser print dialog appears; the operator can select an installed Epson printer or accept the Epson default. |
| **G3** | The system records **invocation**, never physical-print success | The surface shows a bounded `print-invoked` state (label per §7.4 open question); **0** UI strings or recorded states claim "printed"/physical success (BINV-1). |
| **G4** | Manual reprint remains available; no coupon is ever mutated by a print | Operator can re-invoke print from the same surface after cancel/wrong-printer/no-emergence; across every browser-print outcome, **0** `promo_coupon`/ledger writes occur (BINV-2, BINV-5). |
| **G5** | The browser transport is isolated from the controlled path | The browser transport is reachable **only** under explicit pilot configuration; there is **0** silent fallback from the controlled agent path to `window.print()`, and the controlled-path `requested\|submitted\|failed\|unknown` vocabulary is unchanged (BINV-3, BINV-4). |

### 2.3 Non-Goals (Out of Scope)

Encoded from FIB §G exclusions and §K/§L expansion triggers — crossing any of these is a **FIB amendment**, not
an implementation detail:

- **No cloud-to-local connector service**, and **no** connector identity, credential, registration, rotation,
  or revocation.
- **No** claim / lease / report protocol; **no** server-side proof that the printer physically printed.
- **No** silent/automatic printer targeting by the web app — printer selection is the operator's, via the
  browser/OS dialog or a pre-existing OS/kiosk default outside this feature.
- **No** raw ESC/POS browser device control; **no** WebUSB, WebSerial, native-app bridge, localhost relay, or
  browser extension.
- **No** printer fleet dashboard, connector-health model, print analytics, or device inventory.
- **No new RLS lane or database execution-role model for printer delivery**; **no** new `print_attempt` row is
  written by the browser path (see §5.1 FR-7 and §7.3 Open Question OQ-3).
- **No automatic reprint** and **no** silent auto-retry (BINV-5).
- **No** change to loyalty issuance, ledger authority, instrument value authority, or redemption semantics.
- **No** modification, extension, or reuse of the controlled-path four-state vocabulary (BINV-4); **no** revival
  of a `window.print()` fallback *inside* the controlled path (PRD-093 INV-5 stays intact).
- **No** retirement or removal of the controlled agent path (`services/loyalty/printing/*`, PRD-092/093) — it
  remains the successor-arc foundation and is left untouched below the surface.

## 3. Users & Use Cases

**Primary user — Pit boss / floor supervisor / authorized loyalty operator (the "operator"):**
- As an operator, I need to print an already-issued loyalty receipt from my workstation so the patron receives
  a physical receipt, using the printer my browser/OS already knows about.
- As an operator, I need to re-print the same receipt when I cancel the dialog, pick the wrong printer, or the
  receipt does not emerge — without re-issuing or duplicating the underlying instrument.
- As an operator, I need the surface to tell me honestly that the print was *requested/dialog-opened* (not
  falsely that it "printed"), so I know to physically confirm the paper.

**Secondary user — Pilot administrator / deploying engineer:**
- As the deploying engineer, I need to select the browser transport for the pilot workstation via explicit
  configuration, with confidence it is isolated from the controlled agent path and cannot silently intermix.

## 4. Scope & Feature List

**Receipt rendering (Epson-width HTML):**
1. Render the already-issued receipt as self-contained printable HTML for both instrument families
   (`points_comp` → comp slip, `entitlement` → coupon), reusing the dormant `lib/print/templates/*` builders and
   the shared print CSS in `lib/print/templates/shared-styles.ts`.
2. Confirm/adjust the print CSS to the pilot's target Epson receipt width (see OQ-1; current CSS is `max-width:72mm`).
3. HTML-escape all interpolated content (reuse `lib/print/escape-html.ts`); no `player_id` printed (existing template behavior).

**Iframe print flow (re-activate `lib/print/`):**
4. Load the rendered HTML into a hidden (or, for pilot testing, optionally visible — OQ-2) iframe and invoke
   `iframe.contentWindow.print()`, reusing `lib/print/iframe-print.ts` (SSR guard, `afterprint` listener, timeout
   fallback, DOM/unmount cleanup) and `lib/print/print-reward.ts`.
5. Drive the flow from the surface via the existing `usePrintReward()` hook (`lib/print/hooks/use-print-reward.ts`),
   re-wired onto the live issuance/print-result surface.

**Operator surface (re-wire the print-result panel):**
6. On the issuance/print-result surface (`components/loyalty/issuance-result-panel.tsx` → `PrintActions`), wire the
   **Print** and **Reprint** actions to the browser transport under the pilot configuration.
7. Show a bounded, invocation-only outcome state and copy (never "printed"), consistent with the existing
   `PrintOutcomeBadge` copy discipline; add the browser-transport label(s) per OQ-3.
8. Keep **Reprint** manual and always available after a completed/cancelled invocation (BINV-5).

**Transport isolation & guardrails:**
9. Reach the browser transport **only** under explicit pilot configuration; the controlled agent path and the
   browser path are mutually exclusive and never silently intermixed (BINV-3), enforced by a real boundary
   mechanism (FR-13), not prose.
10. Preserve the no-authoring invariant end-to-end: no print action mutates `promo_coupon`/ledger (BINV-2).
11. Preserve the controlled-path vocabulary and the ADR-045 off-surface `lib/print` usage for non-loyalty
    documents — no changes to either (BINV-4).
12. Reconcile the reused dormant code with invocation-only truth: the `lib/print` `PrintResult.success` /
    `PrintState='success'` labels (which today resolve `success:true` the instant `iframeWin.print()` returns —
    `lib/print/iframe-print.ts`) MUST be remapped to invocation-only semantics before wiring (FR-12); "success"
    copy is forbidden (BINV-1).
13. Amend the existing NFR-5 ESLint boundary (`eslint.config.mjs`, PRD-092 WS8 — bans `window.print()` on
    `components/loyalty/**` + `hooks/loyalty/**`) to permit the pilot iframe transport **only** via the sanctioned
    `lib/print` entrypoint on the configured surface, without re-permitting bare `window.print()` (FR-13).

### 4.1 Out of Scope (this slice)
- Everything in §2.3, plus the FIB §J "out-of-scope-but-likely-next" items: kiosk/default-printer workstation
  configuration guide, post-test receipt-CSS refinement beyond hitting the target width, and operator-facing
  troubleshooting copy for cancelled dialog / wrong printer / printer offline.

## 5. Requirements

### 5.1 Functional Requirements

- **FR-1** From the existing loyalty issuance/print-result surface, the operator can trigger **Print** for an
  already-issued instrument; the app renders the receipt as printable HTML and opens the browser print dialog via
  an iframe-backed flow (`iframe.contentWindow.print()`).
- **FR-2** The rendered receipt is a self-contained HTML document sized for the **80mm** Epson roll — printable
  width **~72mm** via print CSS (`@page` + `max-width:72mm`, the existing `lib/print/templates/shared-styles.ts`,
  unchanged per OQ-1) — for both `points_comp` and `entitlement` families, derived from the shared
  `FulfillmentPayload` (`services/loyalty/dtos.ts`). 58mm is out of scope (not the pilot hardware). The print
  dialog must use **Margins: None, Scale: 100%** or content clips (`EPSON-TM-T88V-PRINTER-SETUP.md` §4).
- **FR-3** The operator can select any installed Epson printer or accept the Epson default via the native
  browser/OS dialog. The app performs **no** printer targeting or device selection itself (FIB §G).
- **FR-4** The surface reflects an **invocation-only** state — `print_dialog_opened` or `print_unavailable`
  (OQ-3, FR-12) — and **must not** display or persist any claim of physical print success, nor a `printed`/
  `cancelled` state the browser cannot observe (BINV-1).
- **FR-5** The operator can **manually** re-invoke Print (Reprint) from the same surface at any time; there is no
  automatic reprint and no silent auto-retry (BINV-5). Reprint re-renders and re-invokes the browser dialog; it
  does not create or mutate any instrument.
- **FR-6** Any outcome label used by the browser path lives in a **namespace distinct** from the controlled-path
  `requested | submitted | failed | unknown` contract and **must not** emit `submitted` (BINV-4). The dormant
  `PrintResult { success }` / `PrintState` semantics (dialog-invoked, not paper) are the reuse baseline; the exact
  operator-facing label is resolved or deferred per OQ-3.
- **FR-7** The browser path writes **no** `print_attempt` row and requires **no** new RLS policy, execution role,
  or server audit lane (FIB §G). If any minimal invocation signal is later desired, it is an open design question
  (OQ-4), not part of this slice.
- **FR-8** No print action on this surface writes `promo_coupon` or any ledger row, for any outcome (BINV-2).
- **FR-9** The browser transport is reachable **only** under explicit pilot configuration and never as a silent
  fallback from the controlled agent path (BINV-3). Under the controlled-path configuration, this surface's Print
  action continues to use the controlled path unchanged.
- **FR-10 (duplicate-copy exposure + redemption single-use — RESOLVED as forward dependency, DA P1-C):** The
  browser path has **no** idempotency key and **no** `print_attempt` uniqueness, so an operator can invoke Print
  N times and produce N physical copies bearing the **same** validation identifier. Investigation verdict
  (2026-07-07): **coupon redemption is not implemented today** — the `promo_coupon` `cleared` (redeemed) state is
  a reserved *post-v0* enum value that nothing writes; there is no redeem RPC/endpoint/service function (the
  existing `rpc_redeem` redeems integer *points*, not coupons). Consequences:
  - **In-system double-redemption is not a live vector** — no coupon can be redeemed via the app yet, so N copies
    cannot yield N in-system redemptions. The exposure is **deferred**, so this does **not** block the printing pilot.
  - **Forward-binding cross-slice dependency (R-8):** when coupon redemption is built, it **MUST** be single-use /
    idempotent at the DB level — a row-locked (`SELECT … FOR UPDATE`), status-guarded `issued → cleared` transition
    **modeled on the existing `rpc_void_promo_coupon`** (which already locks the row, rejects a non-`issued` state,
    and is idempotent on re-call). This is where duplicate-copy safety actually lives — for **both** transports.
  - **Identity mapping is sound:** `promo_coupon_validation_unique (casino_id, validation_number)` guarantees one
    validation number → exactly one coupon row (no collision), so a future single-use redemption cleanly consumes
    all physical copies of one instrument at once.
  - **Residual accepted pilot risk (R-6):** a coupon is a **bearer instrument**; duplicate papers could be
    *manually* honored at the cage today regardless of any app path, and the browser transport keeps **no audit
    trail** of the duplicate printing (unlike the controlled path). Acceptable under pilot scope (low volume,
    supervised operators) **subject to product/compliance sign-off** — not an architecture blocker.
- **FR-11** Manual reprint (BINV-5) prevents *automatic* duplication only; it is **not** a duplicate-physical-copy
  control. Duplicate-copy safety rests entirely on FR-10 (server-side single-use redemption), which the operator
  copy should reinforce ("physically confirm one copy printed").
- **FR-12 (invocation-only relabel — DA P1-D):** The reused `lib/print` result semantics MUST be remapped before
  wiring: `iframePrint` resolves `success:true` synchronously the instant `iframeWin.print()` returns
  (`lib/print/iframe-print.ts`), i.e. "the call did not throw" — **not** dialog-confirmed and **not** printed.
  The surface MUST expose the resolved invocation-only state set (OQ-3): **`print_dialog_opened`** (dialog
  invoked) and **`print_unavailable`** (could-not-invoke), and MUST NOT surface any `success`-labeled state, any
  `printed`/`cancelled`/`dismissed` state (unobservable — the browser cannot distinguish printed from cancelled),
  or any "success"/"printed"/"sent" copy that implies completion (BINV-1). `afterprint`/timeout remain internal
  cleanup signals only.
- **FR-13 (isolation mechanism — DA P1-A/P1-B):** BINV-3 is enforced by a **real, testable boundary**, not prose:
  (a) a `no-restricted-imports` rule forbidding `services/loyalty/printing/**` and `hooks/loyalty/use-controlled-print.ts`
  from importing `lib/print/*`; (b) the existing NFR-5 ESLint block (`eslint.config.mjs:705-740`, bans
  `window.print()` on `components/loyalty/**` + `hooks/loyalty/**`) amended to permit the pilot iframe transport
  **only** via the sanctioned `lib/print` entrypoint on the configured surface, without re-permitting bare
  `window.print()`; and (c) a test asserting the controlled orchestration contains no `.print()` invocation on any
  `window`/`contentWindow`. Note: the current NFR-5 AST selector matches only literal `window.print` and does **not**
  catch `iframeWin.print()` — the amendment must close that gap for the controlled path.

### 5.2 Non-Functional Requirements

- **NFR-1 (truthful copy):** All operator copy and any recorded state on this surface obey `invocation ≠ printed`;
  no label implies physical completion (BINV-1). Consistent with `PrintOutcomeBadge` copy discipline.
- **NFR-2 (XSS safety):** All patron-facing/instrument content interpolated into the receipt HTML is escaped
  (reuse `lib/print/escape-html.ts`); SSR-safe (no `window`/`document` access during render — reuse the existing
  SSR guard in `lib/print/iframe-print.ts`).
- **NFR-3 (isolation — real mechanism, not prose; see FR-13):** BINV-3 is enforced by (a) a module-boundary
  import ban (controlled orchestration / `useControlledPrint` may not import `lib/print/*`), (b) the amended
  NFR-5 ESLint block, and (c) a test asserting no `.print()` call in the controlled path. The existing NFR-5
  selector matches only literal `window.print` and does not catch the `iframeWin.print()` form used by
  `lib/print` — FR-13 closes that. The `renderers/html-preview-renderer.ts` `canonical:false` guard and the
  controlled path remain unmodified.
- **NFR-4 (no client secret / no device address):** The browser path carries no agent/device credential or device
  address (there is no agent); nothing new is added to the client bundle beyond the receipt HTML (SEC_NOTE T3/T4
  are structurally moot for this transport but must not be re-introduced).
- **NFR-5 (operator presence assumed):** The flow is user-initiated and assumes the operator is present to handle
  the dialog; `afterprint`/timeout are UI-flow signals only, never delivery proof (BINV-1).

> Architecture/transport details for the controlled path live in ADR-062 / ADR-063 and are **not** modified here.
> Schema/types: `services/loyalty/dtos.ts` (`FulfillmentPayload`) and `lib/print/types.ts` (generated/derived; no DB schema change).

## 6. UX / Flow Overview

**Flow 1 — Browser print (pilot configuration):**
1. Operator issues or selects an already-issued loyalty instrument → the issuance/print-result surface shows the
   manual **Print** action (`components/loyalty/issuance-result-panel.tsx` → `PrintActions`).
2. Operator clicks **Print** → the app builds the receipt HTML from the `FulfillmentPayload` and loads it into a
   hidden iframe.
3. The app calls `iframe.contentWindow.print()` → the native browser/OS print dialog opens.
4. Operator selects the connected Epson (or the Epson default) → the OS print pipeline submits the job to the
   installed driver.
5. The surface records an **invocation-only** state (dialog opened; or cancelled/dismissed) — never a physical-print
   claim — and the operator physically confirms the paper.

**Flow 2 — Manual reprint:**
1. If the dialog was cancelled, the wrong printer was chosen, or no receipt emerged, the operator clicks **Reprint**.
2. The app re-renders and re-invokes the browser dialog; no instrument is created or mutated (BINV-2/BINV-5).

**Flow 3 — Transport selection (administrator):**
1. The deploying engineer configures the pilot workstation for the browser transport (explicit config).
2. The controlled agent path and the browser path never intermix at runtime; there is no silent fallback (BINV-3).

## 7. Dependencies & Risks

### 7.1 Dependencies / Prerequisites

- **Dormant transport present:** `lib/print/*` (iframe flow, templates, escape, hook, types) exists and is
  unit-tested; this slice re-activates and re-wires it. No net-new transport engine.
- **Shared input DTO stable:** `FulfillmentPayload` (`services/loyalty/dtos.ts`, families `points_comp` /
  `entitlement`; `face_value_cents` is value authority) is the receipt input, re-exported by `lib/print/types.ts`.
- **Surface present:** `components/loyalty/issuance-result-panel.tsx` (`PrintActions`) is the print-result surface
  named by the FIB; `PrintOutcomeBadge` provides the bounded-copy pattern.
- **Workstation preconditions (operator side, FIB §I):** the Epson printer is installed and reachable via the OS
  print subsystem; the browser permits user-initiated iframe `print()`; the operator is present for the dialog.
- **Controlled path untouched:** PRD-092/PRD-093 (`services/loyalty/printing/*`, ADR-062/063) remain the
  successor-arc foundation and are not modified.
- **Redemption single-use — INVESTIGATED 2026-07-07 (DA P1-C / FR-10):** Coupon redemption is **not implemented
  today** (`cleared` is a post-v0 placeholder nothing writes; no redeem RPC/endpoint). Therefore in-system
  double-redemption is **not a live vector**, and this is **not an entry blocker** for the printing pilot. It
  converts to a **forward-binding dependency (R-8)** on the future redemption slice (single-use `issued → cleared`,
  row-locked, modeled on `rpc_void_promo_coupon`) plus an **accepted pilot residual (R-6)** requiring
  product/compliance sign-off. Identity mapping is sound (`promo_coupon_validation_unique`).
- **Active NFR-5 ESLint boundary acknowledged (DA P1-A):** `eslint.config.mjs:705-740` (PRD-092 WS8) bans
  `window.print()` on `components/loyalty/**` + `hooks/loyalty/**` — the CI enforcement of the preview-only
  posture. FR-13 amends it surgically; the amendment is a build-time prerequisite, not a silent rule-disable.

### 7.2 Governance reconciliation (the central design decision)

This feature deliberately does the thing the controlled-path governance retired, so it must reconcile — not
gloss — the tension:

- **The controlled path forbids browser fallback and treats HTML/iframe as preview-only.** SEC_NOTE T7/T8 + C8
  and `html-preview-renderer.ts` (`canonical:false`, "MUST NEVER reach a printer") exist to stop an *ungoverned*
  duplicate/provenance path from leaking into the *controlled* path. PRD-092 WS7 / GATE-UX-1 retired `lib/print`
  on that surface for exactly this reason.
- **Reconciliation:** This PRD does **not** reopen the controlled path. It introduces a **separate, explicitly
  configured pilot transport** whose entire epistemic posture is *invocation-only, no server audit, no coupon
  authoring* (BINV-1/2/4).
- **T8 (preview-as-production) is an *accepted* risk, not "moot" (DA P1-E correction):** on the browser config the
  HTML **is** what physically prints, and there is **no** `receipt_document_hash` / `template_version` provenance
  record of what layout printed for a given issuance — which is exactly T8's harm, *occurring and accepted*, not
  eliminated. It is acceptable because (a) the `lib/print` templates are the reviewed prior ADR-045 production
  renderers, not arbitrary HTML, and (b) pilot scope with no server-side redemption-integrity claim. The
  provenance-hash guarantee is simply **absent** on this surface — disclosed, not solved.
- **T7 splits into two distinct harms (DA P1-C correction):** a duplicate *instrument* (a 2nd DB coupon) is
  prevented by no-authoring (BINV-2); a duplicate *physical copy* of the **same** instrument is **not** prevented
  by anything in this PRD (no idempotency key, no `print_attempt`). Manual-reprint-only (BINV-5) stops *automatic*
  duplication only. Physical-duplicate safety therefore rests **entirely** on server-side single-use redemption
  (FR-10 / §7.1 prerequisite), which must be verified — not on BINV-5.
- **Audit/compliance regression is real and named (DA P1-F):** writing no `print_attempt` **reopens ADR-045
  GAP-C0** (no persistence path for coupon/comp-slip print history) on this surface — see R-5. The FIB accepts
  this; the PRD discloses it rather than burying it.
- **Ownership note (approval blocker — RESOLVED via ADR-064, see §0 GATE-BOUNDARY-1):** FEATURE_BOUNDARY stated
  "HTML/iframe is preview-only on this surface" (echoing ADR-062 D6). Activating a browser *print* transport
  contradicted that line and blocked PRD approval. The lead-architect review **escalated to a short ADR**
  ([ADR-064](../80-adrs/ADR-064-loyalty-printing-browser-pilot-transport-exception.md), extends ADR-062) rather
  than a bare boundary amendment, because the contradicted statements are **frozen ADR-062 D6 / D4 + ADR-063 D7
  decisions** and CLS-007 requires an ADR when delivery is affected. ADR-064 scopes D6 to the controlled
  renderer→adapter pipeline and instantiates D4's "explicit operational decision"; the FEATURE_BOUNDARY exception
  is ratified by it. Blocker cleared.

### 7.3 Risks & Open Questions

| ID | Risk / Question | Disposition |
|----|-----------------|-------------|
| **OQ-1** | Target receipt width: 58mm, 80mm, or both? | **✅ RESOLVED (Epson-grounded) → 80mm, no CSS change.** The named unit TM-T88V (M244A) is an **80mm roll** printer by default; 58mm is only via an optional paper guide (TM-T88V TRG §Changing the Paper Width) and is **not** the pilot hardware. Printable width is **~72mm** (80mm − margins); the existing `lib/print` `max-width:72mm` CSS is **already correct** — keep it. **`both`/58mm deferred** (YAGNI, no 58mm hardware). Operator config: dialog **Margins: None, Scale: 100%** (else content clips — `EPSON-TM-T88V-PRINTER-SETUP.md` §4). |
| **OQ-2** | Iframe hidden vs visible during pilot testing? | **✅ RESOLVED → hidden in production; debug-flag visible for calibration.** Ship the existing hidden off-screen iframe (`lib/print/iframe-print.ts`); expose a **temporary visible/preview mode behind a debug flag** for pilot bring-up only, to let the operator confirm the 72mm layout before committing to paper (aligns with the Margins/Scale calibration above). Not Epson-governed; resolved by existing behavior + calibration need. |
| **OQ-3** | Operator-facing result label: `print_requested` vs `print_dialog_opened` vs equivalent? | **✅ RESOLVED → `print_dialog_opened` (+ `print_unavailable`), no cancel/printed distinction.** Primary invocation-only state = **`print_dialog_opened`** (the dialog was invoked); error state = **`print_unavailable`** (SSR / iframe-access / `print()` threw). **Do NOT** model `printed`/`cancelled`/`dismissed` as operator-truth states — the browser cannot distinguish printed-vs-cancelled (`afterprint` fires for both), so surfacing them would violate BINV-1. `afterprint`/5s-timeout stay **internal cleanup signals only** (`iframe-print.ts`), never outcome truth. Distinct namespace, never `submitted` (BINV-4). Tightens the v0.1 recommendation (drops the unobservable `dismissed`). |
| **OQ-4** | Any minimal client-only invocation signal for pilot observability vs FIB "no server audit lane"? | **✅ SETTLED by approval (§0a hard limit) → no persisted signal.** The pilot approval explicitly forbids adding a persisted invocation record inside EXEC-095 (FIB §G; matches `PrintInvocationMode`'s never-built "R39A" note). Any persisted record remains a FIB §K trigger → amendment, not implementation. |
| **R-1** | Browser cannot prove physical print → operators may over-trust a "sent" state | Mitigated by BINV-1 truthful copy (NFR-1) + manual reprint (BINV-5). |
| **R-2** | Silent fallback re-introduced (someone wires browser print into the controlled path's error branch) | Mitigated by the **real** FR-13 mechanism (import ban + amended NFR-5 lint + no-`.print()` test), not prose; violates PRD-093 INV-5 — hard DoD item. The current NFR-5 selector catches only literal `window.print`, not `iframeWin.print()` — FR-13 closes that gap. |
| **R-5** | **Compliance/audit regression (DA P1-F):** no `print_attempt` → **ADR-045 GAP-C0 reopened** on the pilot surface; no server record that a coupon was printed (dispute: patron "never got it" vs operator "printed it" — no record either way). | **Accepted-with-disclosure** (FIB §G excludes an audit lane). Bounded by pilot scope + single-use redemption (FR-10). Restoring a record is OQ-4 (FIB §K trigger). Named, not buried. |
| **R-6** | **Duplicate physical copies (DA P1-C):** no idempotency key / no `print_attempt` uniqueness → N clicks = N papers with the same validation identifier; a bearer coupon could be manually honored twice, with **no browser-path audit trail**. | **Accepted pilot residual — product/compliance sign-off** (not an architecture blocker). In-system double-redemption is not live (redemption unimplemented, FR-10). Bounded by pilot scope + supervised operators; the durable control is R-8. |
| **R-8** | **Forward dependency (FR-10):** duplicate-copy financial safety ultimately rests on **single-use redemption**, which is **not implemented today** (`cleared` is post-v0). Applies to **both** transports. | **Binds the future coupon-redemption slice:** it MUST implement a row-locked, status-guarded `issued → cleared` transition (model: `rpc_void_promo_coupon`) before redemption goes live. Recorded here as a cross-slice obligation; out of scope for PRD-095. |
| **R-7** | **Reused code contradicts BINV-1 (DA P1-D):** `lib/print` resolves `success:true` on `iframeWin.print()` return; `PrintState='success'`. | Mitigated by **FR-12** (mandatory invocation-only relabel before wiring); `success` copy forbidden. DoD-tested. |
| **R-3** | Scope creep toward a connector/agent/audit lane | Any such move is a FIB §K/§L expansion trigger → **FIB amendment required**, not part of this PRD. |
| **R-4** | Production topology unresolved for the controlled path (Vercel cannot reach the workstation agent) | **Out of scope** — owned by the cloud-print connector successor arc; this pilot intentionally sidesteps it. |

### 7.4 Gate Ownership — Approval gates vs EXEC Delegation Register

The adversarial review (v0.3) surfaced a mix of *design-premise* items and *implementation* items. Per
PRD-STD-001 (a PRD is an alignment artifact, not a build spec) and mirroring PRD-093 §7.3, they are routed to
their proper gate. **Piling implementation verification onto PRD approval is an anti-pattern** — the PRD's job is
to *require* the build items via DoD; EXEC-095/build-pipeline turns them into workstreams and validates them.

**A. PRD-approval gates (resolve before `Draft → Approved` — a negative answer changes design/scope):**

| # | Item | Why it gates approval | Disposition |
|---|------|-----------------------|-------------|
| 1 | **FR-10 / R-6 / R-8** duplicate-copy exposure | **RESOLVED 2026-07-07:** redemption is unimplemented, so in-system double-redemption is not a live vector (not a build/design blocker). Converts to a forward dependency (R-8) + an accepted bearer-instrument residual (R-6). | **Product/compliance sign-off** on the R-6 residual; R-8 binds the future redemption slice. Not blocking. |
| 2 | **T8 / GAP-C0 acceptance** (R-5, §7.2) | Accepting a pilot with no provenance hash + no print-history audit is a product/compliance sign-off, not a build task. | **Approval-time sign-off.** Disclosed. |
| 3 | **OQ-1 / OQ-2 / OQ-3** (width / hidden-visible / result label) | Product/UX choices; OQ-3 is constrained by BINV-1/BINV-4. | **✅ RESOLVED 2026-07-07** (Epson-grounded): OQ-1 → 80mm, keep 72mm CSS, dialog Margins:None/Scale:100%; OQ-2 → hidden prod + debug-flag visible; OQ-3 → `print_dialog_opened` + `print_unavailable`, no cancel/printed states. |
| 4 | **OQ-4** persisted invocation signal | Default = none (FIB §G); any "yes" is a FIB §K trigger, not an EXEC detail. | **Approval-time decision; default holds.** |

**B. EXEC Delegation Register (NOT approval blockers — delegated to EXEC-095 domain experts, validated at build with the DoD acceptance criteria; must not expand the operator outcome or containment loop, else FIB §L):**

| # | Delegated item | Requirement | Acceptance (DoD) |
|---|----------------|-------------|------------------|
| E1 | **FR-12** invocation-only relabel of reused `lib/print` result semantics | Remap `success`/`PrintState='success'` (which resolves on `print()` return) to an invocation-only state set; forbid completion copy | §8 Functionality: no `success`-labeled state; **0** completion-implying strings (BINV-1) |
| E2 | **FR-13(a)** module-boundary import ban | `no-restricted-imports`: controlled orchestration + `useControlledPrint` may not import `lib/print/*` | §8 Testing: import-edge test fails on violation |
| E3 | **FR-13(b)** NFR-5 ESLint amendment | Permit the pilot transport only via the sanctioned `lib/print` entrypoint; do **not** re-permit bare `window.print()`; close the `iframeWin.print()` selector gap for the controlled path | §8 Testing: `npm run lint` green with transport wired; raw `window.print()` on `components/loyalty/**` still errors |
| E4 | **FR-13(c)** no-`.print()` controlled-path assertion | Test asserts the controlled orchestration contains no `.print()` on any `window`/`contentWindow` (BINV-3 / INV-5) | §8 Testing: guardrail test present + green |
| E5 | **FR-2 / OQ-1** receipt-width CSS tuning | Confirm/adjust `lib/print` print CSS to the pilot Epson width after real-device test | §8 Operational: legible print at chosen width |

Decisions E1–E5 are recorded in the EXEC-095 decision ledger and satisfied within the build DoD before merge;
they do **not** block PRD approval. Any drift that expands the operator outcome or containment loop is a FIB §L
trigger, not an implementation detail.

## 7a. Terminology / Copy Discipline (inherited, NOT SRL)

```yaml
srl_required: false
reason: >
  Printing terms here are local integration-contract vocabulary, not ambiguous cross-domain business
  semantics. This surface introduces an invocation-only browser-transport label set that MUST stay
  distinct from the controlled-path four-state contract.
required_instead:
  - invocation ≠ printed (BINV-1)
  - browser-transport labels in a namespace distinct from requested|submitted|failed|unknown (BINV-4)
resolved_label_set:        # OQ-3
  - print_dialog_opened    # the browser print dialog was invoked (invocation-only truth)
  - print_unavailable      # could not invoke (SSR / iframe access / print() threw)
do_not_use_on_this_surface:
  - submitted              # controlled-path "spooler custody" claim; the browser cannot make it
  - printed | acknowledged | completed   # physical-completion claims (forbidden everywhere)
  - cancelled | dismissed  # unobservable — afterprint fires for both print and cancel (BINV-1)
```

## 8. Definition of Done (DoD)

> **Gate ownership:** §7.4 splits these into **PRD-approval gates** (FR-10 verification + T8/GAP-C0 acceptance +
> OQ resolution — resolved before `Draft → Approved`) and the **EXEC Delegation Register E1–E5** (FR-12/FR-13
> mechanisms + CSS tuning — delegated to EXEC-095, validated at build). Every item below must be true at
> completion; the EXEC-delegated ones do **not** block PRD approval, only merge.

The pilot slice is **Done** when:

**Functionality**
- [ ] From the issuance/print-result surface, **Print** renders an Epson-width HTML receipt for both families
      (`points_comp`, `entitlement`) and opens the native print dialog via `iframe.contentWindow.print()` (FR-1/FR-2, G1/G2).
- [ ] The operator can select an installed Epson printer or the Epson default in the dialog; the app performs no
      printer targeting (FR-3, G2).
- [ ] The surface shows an invocation-only state and copy; **0** UI strings claim physical print success (FR-4, NFR-1, BINV-1, G3).
- [ ] **Invocation-only relabel done (FR-12):** the reused `lib/print` `success`/`PrintState='success'` semantics
      are remapped; the surface exposes **no** `success`-labeled state and no "success"/"printed"/"sent"-completion
      copy (BINV-1, DA P1-D).
- [ ] Manual **Reprint** is available and re-invokes the dialog with no instrument mutation; no automatic reprint / auto-retry (FR-5, BINV-5).

**Data & Integrity**
- [ ] Across every browser-print outcome (dialog opened / cancelled / dismissed / unknown), **0** `promo_coupon`
      or ledger writes occur (FR-8, BINV-2, G4).
- [ ] The browser path writes **no** `print_attempt` row and adds **no** new RLS policy/role/audit lane (FR-7, §2.3).
- [ ] **Duplicate-copy exposure dispositioned (FR-10 / R-6 / R-8):** confirmed redemption is unimplemented (no
      live in-system double-redemption); R-6 bearer-instrument residual accepted via product/compliance sign-off;
      R-8 forward dependency (single-use `issued → cleared`, modeled on `rpc_void_promo_coupon`) recorded against
      the future redemption slice. Recorded in the PRD.
- [ ] **GAP-C0 reopening disclosed (R-5, DA P1-F):** the reintroduced compliance/audit gap (no `print_attempt`
      print-history record) is documented as a known limitation, not silently accepted.

**Security & Access**
- [ ] Receipt HTML escapes all interpolated content; render is SSR-safe (NFR-2).
- [ ] No agent/device credential or device address is added to the client bundle (NFR-4).
- [ ] Existing surface role gating for the loyalty print action is preserved (operator = pit_boss/admin per the existing surface).

**Testing**
- [ ] Existing `lib/print/__tests__/*` (iframe-print, SSR, print-reward, use-print-reward, comp-slip, coupon,
      escape-html) pass against the re-activated module; any hardening is covered by added unit tests.
- [ ] At least one happy-path test proving the issuance/print-result surface invokes the iframe flow (Print → dialog invoked)
      and exposes an invocation-only state under the pilot configuration.
- [ ] **Real isolation boundary (FR-13, DA P1-A/P1-B):** (a) `no-restricted-imports` forbids
      `services/loyalty/printing/**` + `hooks/loyalty/use-controlled-print.ts` from importing `lib/print/*`;
      (b) the NFR-5 ESLint block is amended to permit the pilot transport only via the sanctioned entrypoint
      without re-permitting bare `window.print()`; (c) a test asserts **no** `.print()` invocation (window or
      `contentWindow`) in the controlled orchestration. `npm run lint` green with the transport wired.

**Operational Readiness**
- [ ] The browser transport is reachable **only** under explicit pilot configuration; switching back to the
      controlled path leaves that path unchanged (FR-9, BINV-3, G5). Rollback = disable the browser-transport
      configuration; no residual browser printing on the controlled configuration.
- [ ] Real-device sanity check: the receipt prints legibly at **~72mm** on the 80mm TM-T88V with dialog
      **Margins: None, Scale: 100%** (OQ-1 resolved; `EPSON-TM-T88V-PRINTER-SETUP.md` §4).

**Governance**
- [ ] Controlled-path vocabulary `requested|submitted|failed|unknown` is unchanged and un-reused; browser labels
      live in a distinct namespace and never emit `submitted` (BINV-4, §7a).
- [ ] PRD-093 INV-5 (no browser fallback inside the controlled path) remains intact; ADR-045 off-surface
      `window.print()` for non-loyalty documents is unchanged.
- [x] **GATE-BOUNDARY-1 satisfied (approval precondition, §0):** resolved via **ADR-064** (short ADR, extends
      ADR-062), which ratifies the FEATURE_BOUNDARY "Pilot Transport Exception" and scopes ADR-062 D4/D6; no FIB
      §K/§L expansion trigger crossed without a FIB amendment (§7.2, R-3).
- [ ] ADR-058 classification block (§9) present and reconciled (browser path authors no `print_attempt` fact).

**Documentation**
- [ ] Known limitations documented: browser cannot prove physical print; invocation-only; manual reprint only;
      mutually exclusive with the controlled path; pilot-only.
- [ ] Open questions OQ-1/OQ-2/OQ-3 resolved (or explicitly carried forward with a decision owner); OQ-4 remains
      "no persisted signal" unless a FIB amendment lands.

## 9. Feature Classification & Transport Selection (ADR-058 — mandatory)

```yaml
primary_classification: external_integration        # CLS-007 — hardware/receipt printing beyond existing table-context APIs
secondary_classifications: []                        # NOTE: CLS-003 (authoring) does NOT apply — the browser path
                                                     #        writes no print_attempt fact and no domain/financial fact
authors_domain_fact: false                           # divergence from PRD-092/093: no print_attempt row on this path (FR-7)
emits_projection_input: false
requires_transactional_outbox: false                 # finance_outbox MUST NOT carry print events (unchanged)
consumes_outbox_events: false
renders_derived_value_surface: false                 # renders an existing instrument representation; authors no value
selected_transport: browser_mediated_iframe_print    # in-browser iframe window.print(); NOT a managed local agent
narrowest_valid_transport_justification: >
  The pilot business need is workstation receipt printing with an operator present, not autonomous
  orchestration or server-observed delivery. Browser-mediated iframe printing is the narrowest transport
  that meets it with zero local-service install and zero connector infrastructure. It is a SEPARATE,
  explicitly-configured pilot transport — not a fallback within, nor a modification of, the ADR-062/063
  controlled agent path (which is preserved untouched as the successor-arc foundation).
rejected_mechanisms:
  - mechanism: cloud-to-local connector / managed local agent (controlled path)
    reason: production topology unresolved (Vercel cannot reach the workstation agent); too large for the pilot goal — owned by the successor cloud-print connector arc
  - mechanism: WebUSB / WebSerial / native bridge / localhost relay / browser extension
    reason: browser support, permissions, Epson command handling, and operational friction exceed this pilot slice (FIB §G/§H)
  - mechanism: window.print() fallback inside the controlled path
    reason: forbidden by PRD-093 INV-5 — bypasses the controlled audit path and creates an ungoverned duplicate/provenance path
divergence_note: >
  This classification intentionally differs from PRD-092/PRD-093 (which are CLS-007 + CLS-003 and author a
  print_attempt fact). The browser transport authors no fact and keeps the controlled-path vocabulary and
  audit lifecycle untouched. CLS-003 is correctly dropped because its admission test ("changes what the
  system knows to be true") is not met — no DB write occurs. RATIFIED by ADR-064 D4 (which also records the
  CLS-007 "adr_if delivery affected" required-property posture: invocation-only failure model, no new store,
  ADR-024 scoping inherited, nothing persisted).
fib_amendment_required: false                        # FIB-H-POS-BROWSER-IFRAME-PRINTING-001 already scopes this transport
adr_recorded: ADR-064                                # short ADR (extends ADR-062) authorizing the browser pilot transport exception
```

## 10. Exemplar-Slice Note

Exemplar Slice Discipline (`docs/70-governance/EXEMPLAR_SLICE_DISCIPLINE.md`) is **not triggered**: this PRD is a
single-transport, single-surface pilot slice — it does not roll out across multiple producers, fact classes, event
types, service layers, or API variants sharing an unproven mechanism. The two instrument families
(`points_comp`, `entitlement`) already share one frozen input DTO (`FulfillmentPayload`) and one templating module;
both are proven together in the DoD (no asymmetric single-family claim).

## 11. Related Documents

- **Scope authority (FIB):** `docs/00-vision/iframe-print/FIB-H-POS-BROWSER-IFRAME-PRINTING-001.md`
- **Feature boundary + proposed amendment:** `docs/20-architecture/specs/loyalty-printing/FEATURE_BOUNDARY.md`
  (§"Pilot Transport Exception" — the GATE-BOUNDARY-1 amendment, pending ratification)
- **Security note:** `docs/20-architecture/specs/loyalty-printing/SEC_NOTE.md`
- **Controlled-path PRDs (preserved, not modified):** `docs/10-prd/PRD-092-loyalty-printing-linux-exemplar.md`,
  `docs/10-prd/PRD-093-loyalty-printing-windows-certification.md` (INV-1..6; INV-2 frozen vocabulary; INV-5 no browser fallback)
- **ADRs:** **ADR-064** (this feature's authorizing decision — browser iframe pilot transport exception; extends
  ADR-062; scopes D4/D6; ratifies GATE-BOUNDARY-1) — `docs/80-adrs/ADR-064-loyalty-printing-browser-pilot-transport-exception.md`;
  ADR-045 (`window.print()` retained off-surface for non-loyalty docs) — `docs/80-adrs/ADR-045-pilot-reward-instrument-fulfillment.md`;
  ADR-062 (controlled-path standard) — `docs/80-adrs/ADR-062-loyalty-instrument-printing-controlled-path.md`;
  ADR-063 (print-agent deployment) — `docs/80-adrs/ADR-063-loyalty-print-agent-deployment-standard.md`
- **Classification standard (ADR-058):** `docs/70-governance/feature-intake/FEATURE-CLASSIFICATION-AND-TRANSPORT-SELECTION-STANDARD.yaml`
- **PRD standard:** `docs/10-prd/PRD-STD-001_PRD_STANDARD.md`
- **Reusable code (dormant transport):** `lib/print/` — `iframe-print.ts`, `print-reward.ts`, `templates/{comp-slip,coupon,shared-styles}.ts`,
  `escape-html.ts`, `hooks/use-print-reward.ts`, `types.ts`, `__tests__/*`
- **Shared input DTO:** `services/loyalty/dtos.ts` (`FulfillmentPayload`)
- **Operator surface:** `components/loyalty/issuance-result-panel.tsx` (`PrintActions`), `components/loyalty/print-outcome-badge.tsx`

---

## Appendix A: Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2026-07-07 | PRD Writer (from FIB-H-POS-BROWSER-IFRAME-PRINTING-001 + reconnaissance) | Initial draft — browser iframe receipt printing pilot transport; re-activates dormant `lib/print/`; reconciles with controlled-path governance (BINV-1..5); ADR-058 classification records CLS-007 without CLS-003 (no `print_attempt` authoring). |
| 0.2 | 2026-07-07 | Lead Architect (GATE-BOUNDARY-1) | Escalated boundary reconciliation to **ADR-064** (extends ADR-062); gate cleared. |
| 0.3 | 2026-07-07 | Devil's Advocate (adversarial review, ground-truthed vs code) | Added **FR-10** (redemption single-use dependency, approval prereq), **FR-11** (reprint ≠ dup-copy control), **FR-12** (invocation-only relabel of reused `lib/print` `success` state — `iframePrint` resolves `success:true` on `print()` return), **FR-13** (real isolation mechanism: import ban + amended NFR-5 lint + no-`.print()` test; existing selector misses `iframeWin.print()`); reframed T8 from "moot" → accepted uncertified-render risk; added **R-5** (GAP-C0 reopen), **R-6** (dup copies), **R-7** (reused-code BINV-1 conflict); §7.1 prereqs for redemption single-use + NFR-5 lint acknowledgment; DoD gates for FR-10/12/13 + GAP-C0 disclosure. ADR-064 reframed D2 as scoped exception + added D6 (enforcement/lint) & D7 (sunset). |
| 0.4 | 2026-07-07 | Lead Architect (gate routing) | Added **§7.4 Gate Ownership** — split approval gates (FR-10 verify + T8/GAP-C0 acceptance + OQ resolution) from the **EXEC Delegation Register E1–E5** (FR-12/FR-13 mechanisms + CSS tuning, delegated to EXEC-095, validated at build — not approval blockers), mirroring PRD-093 §7.3. DoD header notes the split. FR-10 verification dispatched. |
| 0.5 | 2026-07-07 | Lead Architect (FR-10 verdict) | **FR-10 investigated: coupon redemption is unimplemented** (`cleared` is post-v0; no redeem RPC/endpoint — `rpc_redeem` is points, not coupons). In-system double-redemption is **not a live vector** → FR-10 converts from approval blocker to **forward dependency (R-8)** on the future redemption slice (single-use `issued → cleared`, model `rpc_void_promo_coupon`) + **accepted bearer-instrument residual (R-6, product/compliance sign-off)**. `promo_coupon_validation_unique` confirms 1:1 identity mapping. Updated FR-10, §7.1, §7.4, R-6, added R-8, DoD, ADR-064 consequences. **No remaining hard technical approval blocker.** |
| 0.6 | 2026-07-07 | Lead Architect (OQ resolution, Epson-grounded) | **OQ-1/2/3 resolved** from Epson TM-T88V docs + `/windows-epson-provisioning`: OQ-1 → **80mm** roll, keep `max-width:72mm` CSS (already correct), dialog **Margins:None/Scale:100%** (58mm out of scope); OQ-2 → **hidden** prod + debug-flag visible for calibration; OQ-3 → **`print_dialog_opened` + `print_unavailable`** (dropped unobservable `cancelled`/`dismissed`/`printed` — browser can't distinguish, BINV-1). Updated FR-2, FR-4, FR-12, §7a, §7.4, DoD. |
| 0.7 | 2026-07-07 | Product / Compliance | **Approved for pilot with named residuals** (§0a). Accepted R-6 + T8/GAP-C0 residuals with five hard limits (no production; no redemption without single-use; no audit claims from browser history; no silent fallback; no persisted invocation record in EXEC-095) and two forward dependencies (single-use redemption; production provenance/audit restoration). Status Draft → **Approved (pilot only)**. |
