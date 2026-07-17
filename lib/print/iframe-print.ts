// lib/print/iframe-print.ts — Hidden iframe print utility (ADR-045 D1)

import type { PrintResult, PrintJob } from './types';

/**
 * Debug-only visible-iframe flag for pilot calibration (OQ-2 / DEC-OQ2).
 *
 * Defensive guarded read — WS1 does not depend on `transport-config.ts`
 * (a WS3 output) so it type-checks standalone. `transport-config.ts` is the
 * canonical owner of transport flags; this reads the same build-time
 * `NEXT_PUBLIC_*` constant directly as a self-contained fallback. Default is
 * hidden off-screen; the visible branch repositions on-screen with real
 * dimensions (flipping `visibility` alone on a -9999px iframe shows nothing).
 */
function isDebugVisibleIframe(): boolean {
  return (
    typeof process !== 'undefined' &&
    process.env?.NEXT_PUBLIC_LOYALTY_PRINT_DEBUG_VISIBLE_IFRAME === 'true'
  );
}

/**
 * Print an HTML document via a hidden iframe + browser print dialog.
 *
 * Returns a PrintJob with:
 * - `promise` — resolves to PrintResult once the print dialog is *invoked*
 *   (`print_dialog_opened`) or the transport is `print_unavailable`. It makes
 *   NO claim that paper physically printed (BINV-1).
 * - `cleanup` — idempotent function to remove the iframe (for React unmount)
 *
 * Never throws. All errors are captured in the PrintResult as
 * `print_unavailable` with the originating error string.
 */
export function iframePrint(htmlContent: string): PrintJob {
  // SSR guard
  if (typeof window === 'undefined') {
    return {
      promise: Promise.resolve({
        invocation: 'print_unavailable',
        error: 'Not in browser environment',
      }),
      cleanup: () => {},
    };
  }

  let iframe: HTMLIFrameElement | null = null;
  let timeoutId: ReturnType<typeof setTimeout> | null = null;
  let cleaned = false;

  const removeIframe = () => {
    if (cleaned) return;
    cleaned = true;

    if (timeoutId !== null) {
      clearTimeout(timeoutId);
      timeoutId = null;
    }

    if (iframe && iframe.parentNode) {
      iframe.parentNode.removeChild(iframe);
    }
    iframe = null;
  };

  const promise = new Promise<PrintResult>((resolve) => {
    try {
      iframe = document.createElement('iframe');

      if (isDebugVisibleIframe()) {
        // Pilot calibration only (OQ-2): reposition on-screen with real
        // dimensions so the 72mm layout can be eyeballed before committing
        // paper. Never the production default. Height is sized to the receipt
        // content AFTER it is written (below) so the preview reflects the TRUE
        // printed length — not a full viewport of blank paper.
        iframe.style.position = 'fixed';
        iframe.style.left = '0';
        iframe.style.top = '0';
        iframe.style.width = '80mm';
        iframe.style.height = 'auto';
        iframe.style.visibility = 'visible';
        iframe.style.zIndex = '2147483647';
        iframe.style.border = '2px solid #000';
        iframe.style.background = '#fff';
      } else {
        // Production default — hidden off-screen.
        iframe.style.position = 'absolute';
        iframe.style.left = '-9999px';
        iframe.style.top = '-9999px';
        iframe.style.width = '0';
        iframe.style.height = '0';
        iframe.style.visibility = 'hidden';
      }

      document.body.appendChild(iframe);

      const iframeDoc = iframe.contentDocument;
      const iframeWin = iframe.contentWindow;

      if (!iframeDoc || !iframeWin) {
        removeIframe();
        resolve({
          invocation: 'print_unavailable',
          error: 'Could not access iframe document',
        });
        return;
      }

      iframeDoc.open();
      // document.write is deprecated for page-level use but is the standard
      // pattern for injecting content into same-origin iframes (no alternative)
      iframeDoc.write(htmlContent);
      iframeDoc.close();

      if (isDebugVisibleIframe()) {
        // Collapse the on-screen calibration iframe to the receipt content so
        // its rendered height equals the real receipt length (the printed
        // output is governed by @page size:80mm auto, independent of this
        // element's box). Measured after write; guarded for jsdom (scrollHeight 0).
        const contentHeight =
          iframeDoc.documentElement?.scrollHeight ||
          iframeDoc.body?.scrollHeight ||
          0;
        if (contentHeight > 0) {
          iframe.style.height = `${contentHeight}px`;
        }
      }

      // afterprint listener — fires when print dialog closes
      const onAfterPrint = () => {
        iframeWin.removeEventListener('afterprint', onAfterPrint);
        removeIframe();
      };
      iframeWin.addEventListener('afterprint', onAfterPrint);

      // Timeout fallback — 5 seconds in case afterprint never fires
      timeoutId = setTimeout(() => {
        timeoutId = null;
        iframeWin.removeEventListener('afterprint', onAfterPrint);
        removeIframe();
      }, 5_000);

      // Wait for iframe rendering via 2x requestAnimationFrame
      requestAnimationFrame(() => {
        requestAnimationFrame(() => {
          try {
            iframeWin.print();
            // Invocation only: print() returned without throwing → the native
            // dialog was invoked. NOT a claim that anything printed (BINV-1).
            resolve({ invocation: 'print_dialog_opened' });
          } catch (printErr) {
            removeIframe();
            resolve({
              invocation: 'print_unavailable',
              error:
                printErr instanceof Error ? printErr.message : 'Print failed',
            });
          }
        });
      });
    } catch (err) {
      removeIframe();
      resolve({
        invocation: 'print_unavailable',
        error:
          err instanceof Error ? err.message : 'Failed to create print iframe',
      });
    }
  });

  return { promise, cleanup: removeIframe };
}
