/** @jest-environment node */

/**
 * PRD-095 WS4 D7 — XSS escaping through the REAL receipt templates.
 *
 * A hostile payload in an operator-visible receipt field (reward_name /
 * player_name / validation_number) must be HTML-escaped by the real template
 * builders before it reaches `iframeDoc.write` — never written raw. The
 * templates are exercised directly (NOT mocked) so this proves the actual
 * escaping path, not a stand-in.
 */

import { buildCompSlipHtml } from '../templates/comp-slip';
import { buildCouponHtml } from '../templates/coupon';
import type {
  CompFulfillmentPayload,
  EntitlementFulfillmentPayload,
} from '../types';

const SCRIPT_PAYLOAD = '<script>alert(1)</script>';
const IMG_PAYLOAD = '"><img src=x onerror=alert(1)>';

describe('receipt template XSS escaping (WS4 D7)', () => {
  it('escapes a script/img payload in a comp-slip reward_name & player_name', () => {
    const payload: CompFulfillmentPayload = {
      family: 'points_comp',
      ledger_id: '550e8400-e29b-41d4-a716-446655440000',
      reward_id: 'r-001',
      reward_code: 'MEAL_25',
      reward_name: SCRIPT_PAYLOAD,
      face_value_cents: 2500,
      points_redeemed: 500,
      balance_after: 1500,
      player_name: IMG_PAYLOAD,
      player_id: 'p-001',
      casino_name: 'Grand Casino',
      staff_name: 'Jane Doe',
      issued_at: '2026-03-20T00:00:00Z',
    };

    const html = buildCompSlipHtml(payload);

    // Raw executable markup must NOT survive.
    expect(html).not.toContain('<script>alert(1)</script>');
    expect(html).not.toContain('<img src=x onerror=alert(1)>');
    // Escaped forms MUST be present instead.
    expect(html).toContain('&lt;script&gt;alert(1)&lt;/script&gt;');
    expect(html).toContain('&lt;img src=x onerror=alert(1)&gt;');
  });

  it('escapes a script/img payload in a coupon reward_name, player_name & validation_number', () => {
    const payload: EntitlementFulfillmentPayload = {
      family: 'entitlement',
      coupon_id: 'c-001',
      validation_number: IMG_PAYLOAD,
      reward_id: 'r-002',
      reward_code: 'MATCH_50',
      reward_name: SCRIPT_PAYLOAD,
      face_value_cents: 5000,
      required_match_wager_cents: 5000,
      expires_at: null,
      player_name: IMG_PAYLOAD,
      player_id: 'p-002',
      player_tier: 'Gold',
      casino_name: 'Grand Casino',
      staff_name: 'Jane Doe',
      issued_at: '2026-03-20T00:00:00Z',
    };

    const html = buildCouponHtml(payload);

    expect(html).not.toContain('<script>alert(1)</script>');
    expect(html).not.toContain('<img src=x onerror=alert(1)>');
    expect(html).toContain('&lt;script&gt;alert(1)&lt;/script&gt;');
    expect(html).toContain('&lt;img src=x onerror=alert(1)&gt;');
  });
});
