// lib/print/transport-config.ts — PRD-095 WS3 print transport selector

/**
 * Loyalty print transport, selected PER-DEPLOYMENT at BUILD time.
 *
 * DEC-CONFIG1 (closed enum): the transport is chosen by the EXACT value of
 * `NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT`:
 *   - `'browser_iframe_pilot'` → the browser iframe pilot transport (lib/print)
 *   - anything else (missing, '', 'true', 'browser', 'pilot', a typo, …)
 *     → `'controlled'`
 * The browser transport is reachable ONLY on an EXACT `'browser_iframe_pilot'`
 * match. This is a governance boundary (BINV-3), NOT a convenience boolean — a
 * closed enum prevents accidental truthiness / environment drift from silently
 * activating the browser path. There is NO runtime fallback between transports.
 *
 * DEC-CONFIG2 (granularity): `NEXT_PUBLIC_*` is inlined by Next.js at build
 * time, so one deployment = one transport for ALL of its clients. Flipping this
 * to `'browser_iframe_pilot'` activates the browser path for the WHOLE
 * deployment, not a single workstation. The pilot runs as a dedicated
 * deployment; switching transport requires a REDEPLOY, never a workstation
 * toggle. Per-workstation runtime selection is explicitly out of scope.
 *
 * Framework-agnostic (no React) so it can be consumed by both the operator
 * surface and the lib/print utilities, and unit-tested directly (the env var is
 * read at CALL time, not module-init, so tests can vary it).
 */
export type PrintTransport = 'controlled' | 'browser_iframe_pilot';

/** The single enum value that activates the browser iframe pilot transport. */
export const BROWSER_IFRAME_PILOT: PrintTransport = 'browser_iframe_pilot';

/** The default transport — the PRD-092/093 controlled path. */
export const CONTROLLED: PrintTransport = 'controlled';

/**
 * Resolve the active print transport from the closed-enum env flag.
 *
 * Every value other than the exact string `'browser_iframe_pilot'` — including
 * missing/empty/garbage — resolves to `'controlled'`. Never truthiness, never a
 * runtime fallback (BINV-3 / FR-9).
 */
export function getPrintTransport(): PrintTransport {
  return process.env.NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT ===
    BROWSER_IFRAME_PILOT
    ? BROWSER_IFRAME_PILOT
    : CONTROLLED;
}

/** True only when the browser iframe pilot transport is explicitly selected. */
export function isBrowserIframePilot(): boolean {
  return getPrintTransport() === BROWSER_IFRAME_PILOT;
}
