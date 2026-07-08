/** @jest-environment jsdom */

import { renderHook, act } from '@testing-library/react';

import { usePrintReward } from '../hooks/use-print-reward';
import type { PrintResult } from '../types';

// Mock printReward — the hook's only downstream dependency. It returns a
// PrintJob whose promise we resolve manually per test with the invocation-only
// result shape (BINV-1/BINV-4): { invocation, error? } — never { success }.
const mockCleanup = jest.fn();
let mockPromiseResolve: (value: PrintResult) => void;

jest.mock('../print-reward', () => ({
  printReward: jest.fn(() => ({
    promise: new Promise<PrintResult>((resolve) => {
      mockPromiseResolve = resolve;
    }),
    cleanup: mockCleanup,
  })),
}));

// Run the hook's 2x requestAnimationFrame yield synchronously so print() is
// reached without advancing real frames.
beforeEach(() => {
  jest.clearAllMocks();
  jest
    .spyOn(window, 'requestAnimationFrame')
    .mockImplementation((cb: FrameRequestCallback) => {
      cb(0);
      return 0;
    });
});

afterEach(() => {
  (window.requestAnimationFrame as jest.Mock).mockRestore();
});

const COMP_PAYLOAD = {
  family: 'points_comp' as const,
  ledger_id: 'uuid',
  reward_id: 'r',
  reward_code: 'C',
  reward_name: 'N',
  face_value_cents: 100,
  points_redeemed: 10,
  balance_after: 90,
  player_name: 'P',
  player_id: 'pid',
  casino_name: 'Casino',
  staff_name: 'Staff',
  issued_at: '2026-01-01T00:00:00Z',
};

describe('usePrintReward (invocation-only states)', () => {
  it('initial state is idle with null error', () => {
    const { result } = renderHook(() => usePrintReward());
    expect(result.current.state).toBe('idle');
    expect(result.current.error).toBeNull();
  });

  it('print() takes only a payload — no invocation-mode argument survives', () => {
    const { result } = renderHook(() => usePrintReward());
    // Regression guard: PrintInvocationMode was deleted (WS1). The hook's
    // print() signature is unary; asserting arity here fails loudly if a mode
    // parameter is ever reintroduced.
    expect(result.current.print).toHaveLength(1);
  });

  it('transitions to printing when print() called', () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    expect(result.current.state).toBe('printing');
  });

  it('transitions to print_dialog_opened when the dialog is invoked (never "success")', async () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    await act(async () => {
      mockPromiseResolve({ invocation: 'print_dialog_opened' });
    });

    // BINV-1: the invoked-dialog state is NOT a completion claim; the type has
    // no "success" member (WS1) so the observable state is print_dialog_opened.
    expect(result.current.state).toBe('print_dialog_opened');
    expect(result.current.error).toBeNull();
  });

  it('transitions to print_unavailable with the diagnostic error on the unavailable path', async () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    await act(async () => {
      mockPromiseResolve({
        invocation: 'print_unavailable',
        error: 'Could not access iframe document',
      });
    });

    expect(result.current.state).toBe('print_unavailable');
    expect(result.current.error).toBe('Could not access iframe document');
  });

  it('falls back to a generic error string when print_unavailable carries none', async () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    await act(async () => {
      mockPromiseResolve({ invocation: 'print_unavailable' });
    });

    expect(result.current.state).toBe('print_unavailable');
    expect(result.current.error).toBe('Print unavailable');
  });

  it('resets to printing on a subsequent print() call (manual reprint, BINV-5)', async () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });
    await act(async () => {
      mockPromiseResolve({ invocation: 'print_dialog_opened' });
    });
    expect(result.current.state).toBe('print_dialog_opened');

    // Second print — manual reprint is just re-calling print(); resets to printing.
    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    expect(result.current.state).toBe('printing');
  });

  it('reset() returns to idle state', async () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });
    await act(async () => {
      mockPromiseResolve({ invocation: 'print_dialog_opened' });
    });
    expect(result.current.state).toBe('print_dialog_opened');

    act(() => {
      result.current.reset();
    });

    expect(result.current.state).toBe('idle');
    expect(result.current.error).toBeNull();
  });

  it('calls cleanup on the previous print job when re-printing', () => {
    const { result } = renderHook(() => usePrintReward());

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    act(() => {
      result.current.print(COMP_PAYLOAD);
    });

    expect(mockCleanup).toHaveBeenCalled();
  });
});
