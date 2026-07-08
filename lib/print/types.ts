// lib/print/types.ts — Type definitions for the print module (no runtime code)

export type {
  FulfillmentPayload,
  CompFulfillmentPayload,
  EntitlementFulfillmentPayload,
} from '@/services/loyalty/dtos';

/**
 * Invocation-only outcome of a browser print (BINV-1, BINV-4).
 *
 * This vocabulary is deliberately DISTINCT from the controlled transport's
 * `requested | submitted | failed | unknown` contract — the browser path can
 * observe only whether the native print dialog was *invoked*, never whether
 * paper physically printed. It therefore NEVER carries a `success`/`submitted`
 * label.
 *
 * - `print_dialog_opened` — `iframeWin.print()` returned without throwing; the
 *   native dialog was invoked. This is NOT a claim that anything printed.
 * - `print_unavailable` — SSR, iframe access failure, or `print()` threw. The
 *   originating `error` string is propagated so the state is diagnosable.
 */
export type PrintInvocation = 'print_dialog_opened' | 'print_unavailable';

/** Result of a browser print invocation. Carries the invocation outcome and,
 *  when unavailable, the diagnostic error string. Never asserts completion. */
export interface PrintResult {
  invocation: PrintInvocation;
  error?: string;
}

/** Observable state of the print hook — invocation-only (BINV-1/BINV-4).
 *  Committed, closed set: no `success`/`submitted` label, no "transient
 *  states if needed" hedge. WS4's "no success-labeled state" assertion keys
 *  on exactly this set. */
export type PrintState =
  | 'idle'
  | 'printing'
  | 'print_dialog_opened'
  | 'print_unavailable';

/** Return value from iframePrint — pairs the async result with an
 *  idempotent cleanup function for React unmount handling. */
export interface PrintJob {
  promise: Promise<PrintResult>;
  cleanup: () => void;
}
