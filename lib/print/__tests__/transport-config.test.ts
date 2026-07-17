/** @jest-environment node */

import {
  BROWSER_IFRAME_PILOT,
  CONTROLLED,
  getPrintTransport,
  isBrowserIframePilot,
} from '../transport-config';

/**
 * DEC-CONFIG1 closed-enum fallback table (PRD-095 WS4 D4).
 *
 * The browser iframe pilot transport is a governance boundary (BINV-3), NOT a
 * convenience boolean. `getPrintTransport()` must return `browser_iframe_pilot`
 * ONLY on an EXACT `NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT === 'browser_iframe_pilot'`
 * match; every other value — missing, empty, truthy-looking, near-miss typo —
 * resolves to `controlled`. This is the exact environment-drift the closed enum
 * exists to stop, and it is proven nowhere else.
 */
describe('getPrintTransport — DEC-CONFIG1 closed-enum fallback', () => {
  const ENV_KEY = 'NEXT_PUBLIC_LOYALTY_PRINT_TRANSPORT';
  let saved: string | undefined;

  beforeEach(() => {
    saved = process.env[ENV_KEY];
  });

  afterEach(() => {
    if (saved === undefined) {
      delete process.env[ENV_KEY];
    } else {
      process.env[ENV_KEY] = saved;
    }
  });

  it('resolves to browser_iframe_pilot ONLY for the exact enum value', () => {
    process.env[ENV_KEY] = 'browser_iframe_pilot';
    expect(getPrintTransport()).toBe(BROWSER_IFRAME_PILOT);
    expect(getPrintTransport()).toBe('browser_iframe_pilot');
    expect(isBrowserIframePilot()).toBe(true);
  });

  // Every value that is NOT the exact enum string must fall back to controlled.
  // These are the drift vectors: booleans-as-strings, partial matches, empties,
  // and near-miss typos that a truthiness check would wrongly activate.
  const GARBAGE_VALUES: Array<[label: string, value: string]> = [
    ['literal "true"', 'true'],
    ['literal "1"', '1'],
    ['bare "browser"', 'browser'],
    ['bare "pilot"', 'pilot'],
    ['empty string', ''],
    ['whitespace', '   '],
    ['case variant', 'Browser_Iframe_Pilot'],
    ['trailing space', 'browser_iframe_pilot '],
    ['near-miss typo', 'browser-iframe-pilot'],
    ['controlled itself', 'controlled'],
    ['unrelated', 'yes'],
  ];

  it.each(GARBAGE_VALUES)(
    'falls back to controlled for %s',
    (_label, value) => {
      process.env[ENV_KEY] = value;
      expect(getPrintTransport()).toBe(CONTROLLED);
      expect(getPrintTransport()).toBe('controlled');
      expect(isBrowserIframePilot()).toBe(false);
    },
  );

  it('falls back to controlled when the variable is unset', () => {
    delete process.env[ENV_KEY];
    expect(getPrintTransport()).toBe(CONTROLLED);
    expect(isBrowserIframePilot()).toBe(false);
  });

  it('reads the env at call time (not module-init), so a later flip is observed', () => {
    delete process.env[ENV_KEY];
    expect(isBrowserIframePilot()).toBe(false);
    process.env[ENV_KEY] = 'browser_iframe_pilot';
    expect(isBrowserIframePilot()).toBe(true);
  });
});
