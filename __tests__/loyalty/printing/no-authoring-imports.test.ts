/** @jest-environment node */

/**
 * PRD-095 WS4 D8 — No-authoring import ban (P2-1 / BINV-2).
 *
 * The browser iframe pilot transport authors NO domain fact: it writes no
 * `promo_coupon` / ledger row, emits no `finance_outbox` event, records no
 * `print_attempt`, and touches no Supabase client or server action. This is an
 * ADR-058 `authors_domain_fact: false` classification.
 *
 * This test enforces that at the import graph: `lib/print/**` and
 * `browser-print-badge.tsx` must not VALUE-import any authoring surface. The scan
 * is AST-based (NIT-3), not text grep, so comments, string literals, and — most
 * importantly — TYPE-ONLY imports/re-exports are never false-flagged. In
 * particular `lib/print/types.ts` does `export type { ... } from
 * '@/services/loyalty/dtos'`, which is erased at compile and must not trip the ban.
 */

import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';

import ts from 'typescript';

const REPO_ROOT = resolve(__dirname, '..', '..', '..');

/** Recursively collect non-test .ts/.tsx files under a directory. */
function walkSourceFiles(dir: string, acc: string[] = []): string[] {
  let entries: string[];
  try {
    entries = readdirSync(dir);
  } catch {
    return acc; // absence surfaced by the non-empty-scan assertion
  }
  for (const entry of entries) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) {
      if (entry === '__tests__') continue;
      walkSourceFiles(full, acc);
    } else if (/\.tsx?$/.test(entry) && !/\.(test|spec)\.tsx?$/.test(entry)) {
      acc.push(full);
    }
  }
  return acc;
}

// Authoring surfaces the browser transport must never value-import (BINV-2).
const BANNED: Array<[label: string, pattern: RegExp]> = [
  ['supabase client', /supabase/i],
  ['server action', /server-actions?(\/|$)/i],
  ['promo_coupon', /promo[_-]?coupon/i],
  ['ledger', /ledger/i],
  ['finance_outbox', /finance[_-]?outbox/i],
  ['print_attempt', /print[_-]?attempt/i],
];

interface Offender {
  location: string;
  specifier: string;
  banned: string;
}

/** True if this import declaration loads the module at runtime (value import). */
function isValueImport(node: ts.ImportDeclaration): boolean {
  const clause = node.importClause;
  if (!clause) return true; // side-effect import 'x'
  if (clause.isTypeOnly) return false; // import type { ... }
  if (clause.name) return true; // default value binding
  const bindings = clause.namedBindings;
  if (!bindings) return false;
  if (ts.isNamespaceImport(bindings)) return true; // import * as ns
  if (ts.isNamedImports(bindings)) {
    return bindings.elements.some((el) => !el.isTypeOnly);
  }
  return false;
}

/** True if this re-export pulls a runtime value (value re-export). */
function isValueReexport(node: ts.ExportDeclaration): boolean {
  if (node.isTypeOnly) return false; // export type { ... } from 'x'
  const clause = node.exportClause;
  if (!clause) return true; // export * from 'x'
  if (ts.isNamedExports(clause)) {
    return clause.elements.some((el) => !el.isTypeOnly);
  }
  return true;
}

function checkSpecifier(
  spec: string,
  node: ts.Node,
  sf: ts.SourceFile,
  fileName: string,
  offenders: Offender[],
): void {
  for (const [label, pattern] of BANNED) {
    if (pattern.test(spec)) {
      const { line } = sf.getLineAndCharacterOfPosition(node.getStart(sf));
      offenders.push({
        location: `${fileName}:${line + 1}`,
        specifier: spec,
        banned: label,
      });
    }
  }
}

/** Parse `source` and report VALUE imports/re-exports that hit a banned surface. */
function analyzeSource(fileName: string, source: string): Offender[] {
  const sf = ts.createSourceFile(
    fileName,
    source,
    ts.ScriptTarget.Latest,
    /* setParentNodes */ true,
    ts.ScriptKind.TSX,
  );
  const offenders: Offender[] = [];

  const visit = (node: ts.Node): void => {
    if (
      ts.isImportDeclaration(node) &&
      ts.isStringLiteral(node.moduleSpecifier) &&
      isValueImport(node)
    ) {
      checkSpecifier(node.moduleSpecifier.text, node, sf, fileName, offenders);
    }
    if (
      ts.isExportDeclaration(node) &&
      node.moduleSpecifier &&
      ts.isStringLiteral(node.moduleSpecifier) &&
      isValueReexport(node)
    ) {
      checkSpecifier(node.moduleSpecifier.text, node, sf, fileName, offenders);
    }
    if (ts.isCallExpression(node)) {
      // dynamic import('...') and require('...') are always value loads
      const isDynamicImport =
        node.expression.kind === ts.SyntaxKind.ImportKeyword;
      const isRequire =
        ts.isIdentifier(node.expression) && node.expression.text === 'require';
      if (
        (isDynamicImport || isRequire) &&
        node.arguments[0] &&
        ts.isStringLiteral(node.arguments[0])
      ) {
        checkSpecifier(node.arguments[0].text, node, sf, fileName, offenders);
      }
    }
    ts.forEachChild(node, visit);
  };

  visit(sf);
  return offenders;
}

function analyzeFile(file: string): Offender[] {
  return analyzeSource(file, readFileSync(file, 'utf8'));
}

const SCANNED_FILES: string[] = [
  ...walkSourceFiles(join(REPO_ROOT, 'lib', 'print')),
  join(REPO_ROOT, 'components', 'loyalty', 'browser-print-badge.tsx'),
];

describe('PRD-095 WS4 — browser transport authors no domain fact (BINV-2)', () => {
  it('scans a non-empty browser-transport surface (guards against a vacuous glob)', () => {
    expect(SCANNED_FILES.length).toBeGreaterThan(1);
    // sanity: the transport entrypoints must be in the scan set
    expect(SCANNED_FILES.some((f) => f.endsWith('iframe-print.ts'))).toBe(true);
    expect(
      SCANNED_FILES.some((f) => f.endsWith('browser-print-badge.tsx')),
    ).toBe(true);
  });

  it('positive control: the analyzer flags a banned VALUE import', () => {
    const violating = [
      "import { createClient } from '@/lib/supabase/server';",
      "import { voidPromoCoupon } from '@/services/loyalty/promo_coupon';",
    ].join('\n');
    const offenders = analyzeSource('synthetic-bad.ts', violating);
    expect(offenders.map((o) => o.banned).sort()).toEqual([
      'promo_coupon',
      'supabase client',
    ]);
  });

  it('negative control: the analyzer does NOT flag a type-only import/re-export of a banned surface', () => {
    const clean = [
      "import type { PromoCouponRow } from '@/services/loyalty/promo_coupon';",
      "export type { LedgerRow } from '@/services/loyalty/ledger';",
      "import { type FinanceOutbox } from '@/services/finance_outbox/types';",
    ].join('\n');
    expect(analyzeSource('synthetic-clean.ts', clean)).toEqual([]);
  });

  it('lib/print/** and browser-print-badge.tsx value-import no authoring surface', () => {
    const offenders = SCANNED_FILES.flatMap(analyzeFile);
    // Surface the offenders for a readable failure.
    expect(offenders).toEqual([]);
  });
});
