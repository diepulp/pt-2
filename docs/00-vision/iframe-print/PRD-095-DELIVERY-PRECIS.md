# Delivery Precis — Browser Iframe Receipt Printing (Pilot Transport)

- **Feature:** Browser Iframe Receipt Printing (POS loyalty receipt printing pilot)
- **PRD:** [PRD-095](../../10-prd/PRD-095-browser-iframe-receipt-printing.md) · **EXEC-SPEC:** [EXEC-095](../../21-exec-spec/EXEC-095-browser-iframe-receipt-printing.md)
- **Intake:** [FIB-H-POS-BROWSER-IFRAME-PRINTING-001](./FIB-H-POS-BROWSER-IFRAME-PRINTING-001.md) (prose-only; PRD-only build mode)
- **ADR:** [ADR-064 — Loyalty Printing Browser Iframe Pilot Transport Exception](../../80-adrs/ADR-064-loyalty-printing-browser-pilot-transport-exception.md) (extends ADR-062)
- **Status:** ✅ Complete (streamlined build path) — 4/4 workstreams delivered, all gates green
- **Date delivered:** 2026-07-08

---

## 1. What shipped

The dormant, fully unit-tested browser print transport in `lib/print/*` was **re-activated, made truthful, isolated, and wired** onto the live loyalty issuance/print-result surface as a **separate, operator-chosen, pilot-only** transport that runs entirely in the browser. The operator clicks **Print**, the receipt HTML is loaded into a hidden iframe, and `iframe.contentWindow.print()` opens the native print dialog for a workstation-connected Epson — with **zero** local service, connector, or agent install.

This is **not** a `window.print()` fallback inside the PRD-092/093 controlled path (that fallback stays forbidden — PRD-093 INV-5). The two transports are **mutually exclusive per deployment** with no silent auto-switch. The system records that a print was **invoked**; it makes **no claim** that paper physically printed.

## 2. Workstreams

| WS | Name | Outcome |
|----|------|---------|
| **WS1** | Invocation-Only Transport Core | Result vocabulary relabelled to the truth: `PrintState = idle \| printing \| print_dialog_opened \| print_unavailable`; `PrintResult { invocation, error? }`. No `success`/`sent` label survives. Deleted the inert `PrintInvocationMode` type. Error string propagated so `print_unavailable` is diagnosable. Debug visible-iframe calibration flag added (default hidden). |
| **WS2** | Transport Isolation Boundary | Real, testable BINV-3 mechanism (not prose): `no-restricted-imports` ban preventing `services/loyalty/printing/**` + `use-controlled-print.ts` from importing `lib/print/*`; NFR-5 ESLint amended to the alias-proof selector `MemberExpression[property.name='print']` (closes the `iframeWin.print()` gap); AST guardrail test proving the controlled path performs no zero-arg browser `.print()`. |
| **WS3** | Operator Surface Wiring + Invocation-Only Badge | `issuance-result-panel.tsx` reworked into a **dual-branch** `PrintActions` fork (not a hook swap) selected by the closed-enum flag `NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT`; new `transport-config.ts` selector; new `browser-print-badge.tsx` in a namespace distinct from `PrintOutcomeBadge`. Controlled path stays behaviorally equivalent when the flag is off. |
| **WS4** | Test Fidelity + DoD Proof | Stale-vocabulary tests migrated; new coverage authored for the closed-enum fallback, the real iframe invocation happy path, the symmetric controlled-off negative, the `print_unavailable` diagnostic, the BINV-1 copy-scan, the AST no-authoring import ban, and XSS escaping through the real templates. |

## 3. Governance posture (ADR-058 / ADR-064)

- **`authors_domain_fact: false`** — the browser path writes **no** `print_attempt` / `promo_coupon` / ledger row and emits **no** `finance_outbox` event. Proven at the import graph by an AST value-import ban test.
- **Selected transport:** `browser_mediated_iframe_print`, ratified as a pilot exception by ADR-064 (scopes ADR-062 D6 to the controlled renderer→adapter pipeline).
- **Normative invariants BINV-1..5** bind the whole slice and are each covered by an executable assertion:

| Invariant | How it is enforced |
|-----------|--------------------|
| **BINV-1** invocation-only truth | No `success` state exists; badge copy-scan asserts zero `/printed\|sent\|success\|complete\|done/i` strings. |
| **BINV-2** no-authoring | AST value-import ban over `lib/print/**` + `browser-print-badge.tsx` (ignores type-only edges). |
| **BINV-3** transport isolation / no silent fallback | Import ban + alias-proof lint + closed-enum fallback table (all garbage → `controlled`) + symmetric negative surface test. |
| **BINV-4** controlled vocabulary untouched | Browser labels in a distinct namespace; `submitted` never emitted. |
| **BINV-5** manual reprint only | Reprint = re-calling `print()`; no auto-retry path exists. |

## 4. Transport selection (DEC-CONFIG1 / DEC-CONFIG2)

Selection is a **closed enum**, chosen **per-deployment at build time** (`NEXT_PUBLIC_*` is inlined by Next.js):

- `NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT='browser_iframe_pilot'` → browser iframe pilot transport.
- **Any other value** (missing, empty, `'true'`, `'browser'`, typo, …) → **`controlled`** (default, unchanged). Never truthiness, never a runtime fallback.

Switching transport requires a **dedicated redeploy**, not a workstation toggle. Per-workstation runtime selection is explicitly out of scope (a FIB amendment if ever required).

## 5. Verification

| Gate | Result |
|------|--------|
| `npm run type-check` | ✅ exit 0, 0 errors (whole project) |
| `npm run lint` (touched files) | ✅ clean, exit 0 |
| Test suite (`lib/print/`, `components/loyalty/`, `__tests__/loyalty/printing/`) | ✅ **106 passing** across 15 in-scope suites |
| Gate A — test fidelity | ✅ pass (no `*.int.test.ts` touched — browser-only slice) |
| Gate B / write-path E2E mandate | n/a — `authors_domain_fact: false`, no write path |

**Key proofs authored:** real `iframe.contentWindow.print()` invocation under the pilot flag (jsdom harness: append-time `defineProperty` spy + synchronous rAF to flatten the nested 2× rAF gates); DEC-CONFIG1 fallback table; symmetric controlled-off negative; XSS escaping through the real `buildCompSlipHtml`/`buildCouponHtml`.

## 6. Files delivered

**Production source**
- `lib/print/types.ts`, `lib/print/iframe-print.ts`, `lib/print/print-reward.ts`, `lib/print/hooks/use-print-reward.ts` (invocation-only relabel — WS1)
- `lib/print/transport-config.ts` (NEW — closed-enum selector — WS3)
- `components/loyalty/browser-print-badge.tsx` (NEW — invocation-only badge — WS3)
- `components/loyalty/issuance-result-panel.tsx` (dual-branch fork — WS3)
- `eslint.config.mjs` (amended NFR-5 + import ban — WS2)

**Tests**
- `__tests__/loyalty/printing/transport-isolation.test.ts` (NEW — WS2), `__tests__/loyalty/printing/no-authoring-imports.test.ts` (NEW — WS4)
- `lib/print/__tests__/transport-config.test.ts`, `lib/print/__tests__/template-xss.test.ts` (NEW — WS4)
- `components/loyalty/__tests__/browser-print-badge.test.tsx`, `issuance-result-panel.print.test.tsx`, `issuance-result-panel.controlled.test.tsx` (NEW — WS4)
- `lib/print/__tests__/{iframe-print,iframe-print-ssr,use-print-reward,print-reward}.test.ts` (migrated off deleted vocabulary — WS4)

**Docs / governance**
- `docs/10-prd/PRD-095-*.md`, `docs/21-exec-spec/EXEC-095-*.md`, `docs/80-adrs/ADR-064-*.md`, `docs/20-architecture/specs/loyalty-printing/FEATURE_BOUNDARY.md` (pilot exception)

## 7. Residuals & known limitations (accepted, §0a)

- **R-6 — duplicate bearer copies / no browser-path audit trail.** Accepted pilot residual (product/compliance sign-off). In-system double-redemption is not live (redemption unimplemented, FR-10). Durable control (R-8) is out of scope here.
- **R-5 / GAP-C0 — no `print_attempt`, no provenance hash, no print history on this surface.** Accepted-with-disclosure (FIB §G excludes a server audit lane). A persisted invocation record remains a FIB §K amendment trigger (OQ-4/DEC-OQ4 default holds).
- **Operational note (NIT-1):** transport switch = a dedicated redeploy, not a workstation toggle.
- **Device check pending:** real-device 72mm legibility confirmation on the Epson TM-T88V (Margins:None / Scale:100%) is an operator/ops calibration step, not a code blocker.

## 8. Out-of-scope failure flagged (not introduced here)

`components/loyalty/__tests__/issue-reward-drawer.test.tsx` has one **pre-existing** failing test (`shows result panel after mutation success`) that fails at the confirm/mutation step, upstream of any print surface. It was reproduced identically with WS3's panel reverted — it is **not** caused by PRD-095 and is left for the reward-drawer owner.
