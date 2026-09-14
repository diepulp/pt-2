/** @jest-environment jsdom */

import { render, screen, fireEvent } from '@testing-library/react';

import type { CompIssuanceResult, IssuanceResultDTO } from '@/services/loyalty';

import { IssuanceResultPanel } from '../issuance-result-panel';

/**
 * PRD-095 WS4 D3 — symmetric NEGATIVE surface proof (P1-2 / FR-9 / BINV-3).
 *
 * With the pilot flag unset/`controlled`, clicking Print MUST route through the
 * controlled handler and MUST NOT touch the browser transport: no `iframePrint`,
 * no `iframe.contentWindow.print()`, no `usePrintReward` browser entrypoint, and
 * no `BrowserPrintBadge`. This is the mirror of the happy-path test and guards
 * against a silent transport bleed (BINV-3).
 */

const ENV_KEY = 'NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT';

// --- Browser-transport spies: assert they are NEVER reached ---
const iframePrintSpy = jest.fn();
jest.mock('@/lib/print/iframe-print', () => ({
  iframePrint: (...args: unknown[]) => {
    iframePrintSpy(...args);
    return {
      promise: Promise.resolve({ invocation: 'print_unavailable' }),
      cleanup: jest.fn(),
    };
  },
}));

const usePrintRewardSpy = jest.fn();
jest.mock('@/lib/print/hooks/use-print-reward', () => ({
  usePrintReward: () => {
    usePrintRewardSpy();
    return { print: jest.fn(), state: 'idle', error: null, reset: jest.fn() };
  },
}));

// --- Controlled hook: capture that Print routes here ---
const controlledPrintSpy = jest.fn();
jest.mock('@/hooks/loyalty/use-controlled-print', () => ({
  useControlledPrint: () => ({
    print: controlledPrintSpy,
    reprint: jest.fn(),
    state: 'idle',
    isPending: false,
    outcome: null,
    failure: null,
    attempt: null,
    error: null,
    reset: jest.fn(),
  }),
}));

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

describe('IssuanceResultPanel — controlled default is untouched when the flag is off (WS4 D3)', () => {
  let savedEnv: string | undefined;

  beforeEach(() => {
    jest.clearAllMocks();
    savedEnv = process.env[ENV_KEY];
    // Explicitly force the non-pilot resolution.
    delete process.env[ENV_KEY];
  });

  afterEach(() => {
    if (savedEnv === undefined) {
      delete process.env[ENV_KEY];
    } else {
      process.env[ENV_KEY] = savedEnv;
    }
  });

  it('does not mount the browser hook (usePrintReward is never called)', () => {
    render(<IssuanceResultPanel {...BASE_PROPS} />);
    expect(usePrintRewardSpy).not.toHaveBeenCalled();
  });

  it('routes Print through the controlled handler and never through the browser transport', () => {
    render(<IssuanceResultPanel {...BASE_PROPS} />);

    fireEvent.click(screen.getByRole('button', { name: /^print$/i }));

    // Controlled path was driven...
    expect(controlledPrintSpy).toHaveBeenCalledTimes(1);
    // ...and the browser transport was never reached.
    expect(iframePrintSpy).not.toHaveBeenCalled();
    expect(usePrintRewardSpy).not.toHaveBeenCalled();
  });

  it('renders no BrowserPrintBadge (distinct-namespace badge stays absent)', () => {
    render(<IssuanceResultPanel {...BASE_PROPS} />);
    fireEvent.click(screen.getByRole('button', { name: /^print$/i }));

    expect(screen.queryByText(/dialog opened/i)).not.toBeInTheDocument();
    expect(screen.queryByText(/print unavailable/i)).not.toBeInTheDocument();
  });
});
