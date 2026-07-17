/** @jest-environment jsdom */

import { render, screen } from '@testing-library/react';

import { BrowserPrintBadge } from '../browser-print-badge';

/**
 * BrowserPrintBadge — invocation-only rendering (PRD-095 WS4 D5/D6).
 *
 * The badge renders only whether the native print DIALOG was invoked; it makes
 * NO completion claim (BINV-1). Its vocabulary is a namespace deliberately
 * distinct from PrintOutcomeBadge's controlled contract (BINV-4).
 */
describe('BrowserPrintBadge', () => {
  it('renders the print_unavailable state with the diagnostic error (not blank, not success)', () => {
    render(
      <BrowserPrintBadge
        state="print_unavailable"
        error="Could not access iframe document"
      />,
    );

    // The unavailable label renders...
    expect(screen.getByText(/print unavailable/i)).toBeInTheDocument();
    // ...and the propagated diagnostic error is surfaced, not swallowed.
    expect(
      screen.getByText(/could not access iframe document/i),
    ).toBeInTheDocument();
  });

  it('falls back to a generic message when print_unavailable carries no error', () => {
    render(<BrowserPrintBadge state="print_unavailable" error={null} />);
    expect(screen.getByText(/print unavailable/i)).toBeInTheDocument();
    expect(
      screen.getByText(/could not open a print dialog/i),
    ).toBeInTheDocument();
  });

  it('renders the print_dialog_opened state', () => {
    render(<BrowserPrintBadge state="print_dialog_opened" />);
    expect(screen.getByText(/dialog opened/i)).toBeInTheDocument();
  });

  it('renders nothing for the transient idle / printing states', () => {
    const { container: idle } = render(<BrowserPrintBadge state="idle" />);
    expect(idle).toBeEmptyDOMElement();

    const { container: printing } = render(
      <BrowserPrintBadge state="printing" />,
    );
    expect(printing).toBeEmptyDOMElement();
  });

  // BINV-1 copy-scan: neither invocation state may render any string that
  // implies paper physically came out. The browser cannot observe completion,
  // so the copy must never claim it.
  const BANNED = /printed|sent|success|complete|done/i;

  it('emits ZERO completion-implying strings in the print_dialog_opened copy (BINV-1)', () => {
    const { container } = render(
      <BrowserPrintBadge state="print_dialog_opened" />,
    );
    expect(container.textContent ?? '').not.toMatch(BANNED);
  });

  it('emits ZERO completion-implying strings in the print_unavailable copy (BINV-1)', () => {
    const { container } = render(
      <BrowserPrintBadge
        state="print_unavailable"
        error="Could not access iframe document"
      />,
    );
    expect(container.textContent ?? '').not.toMatch(BANNED);
  });
});
