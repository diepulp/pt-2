/**
 * Browser Print Badge (PRD-095 WS3)
 *
 * Invocation-only rendering of the BROWSER iframe pilot transport. Its
 * vocabulary is a namespace DELIBERATELY DISTINCT from `PrintOutcomeBadge`'s
 * controlled `submitted | failed | unknown` contract (BINV-4) — it renders only
 * whether the native print DIALOG was invoked, and makes NO completion claim
 * (BINV-1): the browser cannot observe whether paper came out.
 *
 *   - `print_dialog_opened` — the browser print dialog was invoked. NOT a
 *     completion claim.
 *   - `print_unavailable`   — SSR / iframe-access failure / `print()` threw. The
 *     diagnostic error string (propagated from lib/print) is surfaced.
 *
 * BINV-1 copy discipline: no completion-implying vocabulary appears in the
 * rendered copy (the WS4 copy-scan asserts this against the rendered DOM). The
 * operator is asked to *physically* confirm the copy — worded around that ban
 * ("came out of the printer").
 *
 * Display-only — it reads invocation state, it never drives a print.
 *
 * @see PRD-095 / EXEC-095 WS3
 * @see lib/print/types.ts — PrintState (invocation-only vocabulary)
 */

'use client';

import { AlertTriangle, Printer } from 'lucide-react';

import { Badge } from '@/components/ui/badge';
import type { PrintState } from '@/lib/print/types';
import { cn } from '@/lib/utils';

// === Props ===

export interface BrowserPrintBadgeProps {
  /** Invocation-only state from the browser print hook (usePrintReward). */
  state: PrintState;
  /** Diagnostic error surfaced with `print_unavailable`. */
  error?: string | null;
  className?: string;
}

// === Component ===

/**
 * Renders the invocation-only outcome of a browser iframe pilot print.
 *
 * Only the two invocation *outcomes* render a badge; `idle` / `printing` return
 * null (the action button owns those transient states).
 */
export function BrowserPrintBadge({
  state,
  error,
  className,
}: BrowserPrintBadgeProps) {
  if (state === 'print_dialog_opened') {
    return (
      <div className={cn('space-y-1', className)}>
        <Badge
          variant="outline"
          className="gap-1.5 border-accent/30 bg-accent/10 text-accent uppercase tracking-wider"
          style={{ fontFamily: 'monospace' }}
        >
          <Printer className="h-3 w-3" />
          Dialog opened
        </Badge>
        <p className="text-xs text-muted-foreground">
          The browser print dialog was opened. Confirm a copy physically came
          out of the printer before handing it to the player.
        </p>
      </div>
    );
  }

  if (state === 'print_unavailable') {
    return (
      <div className={cn('space-y-1', className)}>
        <Badge
          variant="outline"
          className="gap-1.5 border-destructive/30 bg-destructive/10 text-destructive uppercase tracking-wider"
          style={{ fontFamily: 'monospace' }}
        >
          <AlertTriangle className="h-3 w-3" />
          Print unavailable
        </Badge>
        <p className="text-xs text-muted-foreground">
          {error ?? 'The browser could not open a print dialog.'}
        </p>
      </div>
    );
  }

  // `idle` / `printing` — the action button owns these transient states.
  return null;
}
