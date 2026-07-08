/**
 * PRD-095 WS2 — Transport Isolation Boundary guardrail (FR-13c / E2 / E4).
 *
 * The controlled loyalty print orchestration (`services/loyalty/printing/**`,
 * `hooks/loyalty/use-controlled-print.ts`, and the controlled route
 * `app/api/v1/loyalty/printing/**`) must stay *isolated* from the dormant
 * browser iframe transport (`lib/print/*`):
 *
 *  (a) it must never IMPORT `lib/print/*` — importing it would reintroduce the
 *      silent-fallback edge that BINV-3 / PRD-093 INV-5 forbid, and
 *  (b) it must never INVOKE a browser DOM `.print()` (window / contentWindow /
 *      any alias) — the controlled path prints via the server transport only.
 *
 * The no-`.print()` guarantee for `services/loyalty/printing/**` rests SOLELY on
 * the WS2 import ban (eslint.config.mjs) + THIS test — the amended NFR-5 lint
 * block deliberately does NOT lint that path (it globs the loyalty *surface*
 * only). See EXEC-095 WS2.
 *
 * Scan uses the TypeScript AST (not text grep) so that doc-comments which merely
 * NAME the forbidden vocabulary — e.g. `use-controlled-print.ts` says "Replaces
 * the legacy `window.print()` path" in a comment — are never false-flagged.
 *
 * Discriminator for (b): the DOM `print()` API takes ZERO arguments, whereas the
 * sanctioned controlled-service call `printing.print(input)` takes one. We flag
 * only zero-argument member `.print()` calls — mirroring the lint selector — so
 * the controlled service's own `print(input)` method call is never caught.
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
    return acc; // directory absent — surfaced by the non-empty-scan assertion
  }
  for (const entry of entries) {
    const full = join(dir, entry);
    const st = statSync(full);
    if (st.isDirectory()) {
      if (entry === '__tests__') continue;
      walkSourceFiles(full, acc);
    } else if (/\.tsx?$/.test(entry) && !/\.(test|spec)\.tsx?$/.test(entry)) {
      acc.push(full);
    }
  }
  return acc;
}

interface IsolationFindings {
  libPrintImports: string[];
  browserPrintCalls: string[];
}

const LIB_PRINT_SPECIFIER =
  /(^@\/lib\/print(\/|$))|(\/lib\/print(\/|$))|(^\.{1,2}\/(?:.*\/)?lib\/print(\/|$))/;

/** Parse `source` and report lib/print import edges + zero-arg browser .print() calls. */
function analyzeSource(fileName: string, source: string): IsolationFindings {
  const sf = ts.createSourceFile(
    fileName,
    source,
    ts.ScriptTarget.Latest,
    /* setParentNodes */ true,
    ts.ScriptKind.TSX,
  );

  const libPrintImports: string[] = [];
  const browserPrintCalls: string[] = [];

  const recordSpecifier = (node: ts.Node, spec: string) => {
    if (LIB_PRINT_SPECIFIER.test(spec)) {
      const { line } = sf.getLineAndCharacterOfPosition(node.getStart(sf));
      libPrintImports.push(`${fileName}:${line + 1} -> ${spec}`);
    }
  };

  const visit = (node: ts.Node): void => {
    // static `import ... from '...'`
    if (
      ts.isImportDeclaration(node) &&
      ts.isStringLiteral(node.moduleSpecifier)
    ) {
      recordSpecifier(node, node.moduleSpecifier.text);
    }
    // re-export `export ... from '...'`
    if (
      ts.isExportDeclaration(node) &&
      node.moduleSpecifier &&
      ts.isStringLiteral(node.moduleSpecifier)
    ) {
      recordSpecifier(node, node.moduleSpecifier.text);
    }
    if (ts.isCallExpression(node)) {
      // dynamic `import('...')`
      if (
        node.expression.kind === ts.SyntaxKind.ImportKeyword &&
        node.arguments[0] &&
        ts.isStringLiteral(node.arguments[0])
      ) {
        recordSpecifier(node, node.arguments[0].text);
      }
      // `require('...')`
      if (
        ts.isIdentifier(node.expression) &&
        node.expression.text === 'require' &&
        node.arguments[0] &&
        ts.isStringLiteral(node.arguments[0])
      ) {
        recordSpecifier(node, node.arguments[0].text);
      }
      // zero-argument member `.print()` — window / contentWindow / any alias
      if (
        ts.isPropertyAccessExpression(node.expression) &&
        node.expression.name.text === 'print' &&
        node.arguments.length === 0
      ) {
        const { line } = sf.getLineAndCharacterOfPosition(node.getStart(sf));
        browserPrintCalls.push(`${fileName}:${line + 1}`);
      }
    }
    ts.forEachChild(node, visit);
  };

  visit(sf);
  return { libPrintImports, browserPrintCalls };
}

function analyzeFile(file: string): IsolationFindings {
  return analyzeSource(file, readFileSync(file, 'utf8'));
}

const CONTROLLED_FILES: string[] = [
  ...walkSourceFiles(join(REPO_ROOT, 'services', 'loyalty', 'printing')),
  join(REPO_ROOT, 'hooks', 'loyalty', 'use-controlled-print.ts'),
  // The controlled print ROUTE (app/api/v1/loyalty/printing/**) is deliberately
  // excluded from the surface `.print()` lint rule — it legitimately calls the
  // controlled service method `printing.print(input)`. This test is its
  // COMPENSATING browser-print guard (EXEC-095 WS2): the route path must still
  // contain no ZERO-ARG browser `.print()` and must not import lib/print/*. The
  // controlled 1-arg call is not flagged; a browser print here would be.
  ...walkSourceFiles(
    join(REPO_ROOT, 'app', 'api', 'v1', 'loyalty', 'printing'),
  ),
];

describe('PRD-095 WS2 — controlled/browser transport isolation (FR-13)', () => {
  it('scans a non-empty controlled-path surface (guards against a vacuously-passing glob)', () => {
    expect(CONTROLLED_FILES.length).toBeGreaterThan(0);
    // sanity: the controlled service index must be in the scan set
    expect(
      CONTROLLED_FILES.some((f) => f.endsWith(join('printing', 'index.ts'))),
    ).toBe(true);
  });

  it('the analyzer actually detects a violating lib/print import and a browser print() call (positive control)', () => {
    const violating = [
      "import { iframePrint } from '@/lib/print/iframe-print';",
      'export function bad(w: Window, iframe: HTMLIFrameElement) {',
      '  w.print();',
      '  iframe.contentWindow!.print();',
      '}',
    ].join('\n');
    const findings = analyzeSource('synthetic.ts', violating);
    expect(findings.libPrintImports.length).toBeGreaterThan(0);
    expect(findings.browserPrintCalls.length).toBe(2);
  });

  it('the analyzer does NOT flag a comment mentioning window.print() or a controlled .print(input) call (negative control)', () => {
    const clean = [
      '// Replaces the legacy `window.print()` path with the controlled printer.',
      "const spec = 'window.print()'; // string literal, not a call",
      'export async function ok(printing: { print: (i: unknown) => void }) {',
      '  printing.print(spec); // one argument — controlled service method',
      '}',
    ].join('\n');
    const findings = analyzeSource('synthetic-clean.ts', clean);
    expect(findings.libPrintImports).toEqual([]);
    expect(findings.browserPrintCalls).toEqual([]);
  });

  it('controlled orchestration does not import the browser iframe transport (lib/print/*) (E2)', () => {
    const offenders = CONTROLLED_FILES.flatMap(
      (f) => analyzeFile(f).libPrintImports,
    );
    expect(offenders).toEqual([]);
  });

  it('controlled orchestration performs no zero-arg browser .print() invocation (E4)', () => {
    const offenders = CONTROLLED_FILES.flatMap(
      (f) => analyzeFile(f).browserPrintCalls,
    );
    expect(offenders).toEqual([]);
  });
});
