/** @jest-environment jsdom */

import { render, screen, act, fireEvent } from '@testing-library/react';

import type { CompIssuanceResult, IssuanceResultDTO } from '@/services/loyalty';

import { IssuanceResultPanel } from '../issuance-result-panel';

/**
 * PRD-095 WS4 D2 — happy-path surface proof for the BROWSER iframe pilot transport.
 *
 * Under NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT='browser_iframe_pilot', clicking
 * Print must load the receipt into a hidden iframe and invoke the REAL
 * `iframe.contentWindow.print()`, then surface an invocation-only state
 * (print_dialog_opened) — never a completion claim (BINV-1).
 *
 * jsdom harness (mandatory): jsdom no-ops window.print (and logs "Not
 * implemented"). We (a) mock requestAnimationFrame to run synchronously so the
 * hook's 2x rAF yield AND iframe-print's own 2x rAF gate both fire without
 * advancing real frames, and (b) install a spy on the iframe's contentWindow.print
 * at append time (contentWindow only exists after the iframe is in the DOM), so
 * the REAL code path reaches our spy. A plain `await` would never observe the call.
 */

const ENV_KEY = 'NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT';

const COMP_RESULT: CompIssuanceResult = {
  family: 'points_comp',
  ledgerId: '550e8400-e29b-41d4-a716-446655440000',
  pointsDebited: 500,
  balanceBefore: 2000,
  balanceAfter: 1500,
  rewardId: 'r-001',
  rewardCode: 'MEAL_25',
  rewardName: 'Meal Comp $25',
  faceValueCents: 2500,
  isExisting: false,
  issuedAt: '2026-03-20T15:30:00Z',
};

const BASE_PROPS = {
  result: COMP_RESULT as IssuanceResultDTO,
  error: null,
  playerName: 'John Smith',
  playerId: 'p-001',
  playerTier: 'Gold',
  casinoName: 'Grand Casino',
  staffName: 'Jane Doe',
  onClose: jest.fn(),
};

describe('IssuanceResultPanel — browser iframe pilot happy path (WS4 D2)', () => {
  let savedEnv: string | undefined;
  let rafSpy: jest.SpyInstance;
  let appendSpy: jest.SpyInstance;
  let printSpy: jest.Mock;

  beforeEach(() => {
    savedEnv = process.env[ENV_KEY];
    process.env[ENV_KEY] = 'browser_iframe_pilot';

    // Run rAF synchronously — flattens both the hook's and iframe-print's nested
    // 2x requestAnimationFrame gates.
    rafSpy = jest
      .spyOn(window, 'requestAnimationFrame')
      .mockImplementation((cb: FrameRequestCallback) => {
        cb(0);
        return 0;
      });

    // Install a print spy on every iframe's contentWindow as it is appended, so
    // the real `iframe.contentWindow.print()` invocation lands on our spy
    // instead of jsdom's "Not implemented" no-op.
    printSpy = jest.fn();
    const originalAppend = HTMLElement.prototype.appendChild.bind(
      document.body,
    );
    appendSpy = jest
      .spyOn(document.body, 'appendChild')
      .mockImplementation((node: Node) => {
        const appended = originalAppend(node as never) as Node;
        if (appended instanceof HTMLIFrameElement && appended.contentWindow) {
          // Define (not assign) so a non-writable jsdom Window.print cannot
          // block the override.
          Object.defineProperty(appended.contentWindow, 'print', {
            configurable: true,
            writable: true,
            value: printSpy,
          });
        }
        return appended as never;
      });
  });

  afterEach(() => {
    rafSpy.mockRestore();
    appendSpy.mockRestore();
    if (savedEnv === undefined) {
      delete process.env[ENV_KEY];
    } else {
      process.env[ENV_KEY] = savedEnv;
    }
    document.querySelectorAll('iframe').forEach((el) => el.remove());
  });

  it('renders a manual Print button (no auto-print on issuance)', () => {
    render(<IssuanceResultPanel {...BASE_PROPS} />);
    const btn = screen.getByRole('button', { name: /^print$/i });
    expect(btn).toBeInTheDocument();
    // No invocation badge until the operator clicks.
    expect(screen.queryByText(/dialog opened/i)).not.toBeInTheDocument();
    expect(printSpy).not.toHaveBeenCalled();
  });

  it('invokes the real iframe.contentWindow.print() and surfaces print_dialog_opened', async () => {
    render(<IssuanceResultPanel {...BASE_PROPS} />);

    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: /^print$/i }));
      // Flush the promise microtask queue that carries the invocation result
      // back into the hook's state.
      await Promise.resolve();
      await Promise.resolve();
    });

    // The physical dialog invocation happened via the real transport.
    expect(printSpy).toHaveBeenCalledTimes(1);

    // The surface shows the invocation-only state — never a completion claim.
    expect(screen.getByText(/dialog opened/i)).toBeInTheDocument();
    // Reprint stays available (BINV-5) — the action button relabels to Reprint.
    expect(
      screen.getByRole('button', { name: /reprint/i }),
    ).toBeInTheDocument();
  });
});
