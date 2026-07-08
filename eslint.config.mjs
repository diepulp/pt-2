import { dirname } from 'path';
import { fileURLToPath } from 'url';

import { FlatCompat } from '@eslint/eslintrc';

import dtoColumnAllowlist from './.eslint-rules/dto-column-allowlist.js';
import noCrossContextDbImports from './.eslint-rules/no-cross-context-db-imports.js';
import noDirectTemplate2bDml from './.eslint-rules/no-direct-template2b-dml.js';
import noDtoTypeAssertions from './.eslint-rules/no-dto-type-assertions.js';
import noForbiddenFinancialLabel from './.eslint-rules/no-forbidden-financial-label.js';
import noHeaderCasinoContext from './.eslint-rules/no-header-casino-context.js';
import noManualDTOInterfaces from './.eslint-rules/no-manual-dto-interfaces.js';
import noRawProviderMessage from './.eslint-rules/no-raw-provider-message.js';
import noReturnTypeInference from './.eslint-rules/no-return-type-inference.js';
import noServiceResultReturn from './.eslint-rules/no-service-result-return.js';
import noTemporalBypass from './.eslint-rules/no-temporal-bypass.js';
import noUnlabeledFinancialValue from './.eslint-rules/no-unlabeled-financial-value.js';
import noUnsafeErrorDetails from './.eslint-rules/no-unsafe-error-details.js';

const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const compat = new FlatCompat({
  baseDirectory: __dirname,
});

const eslintConfig = [
  ...compat.extends('next/core-web-vitals', 'next/typescript'),
  {
    ignores: [
      'node_modules/**',
      'trees/**', // Git worktrees - each has own node_modules, lint separately
      '.venv/**',
      'dist/**',
      '.next/**',
      'coverage/**',
      '.swc/**',
      '.qodo/**',
      '.cursor/**',
      '.backup/**', // Old backup files, not production code
      'types/database.types.ts', // Generated file, exclude from linting
      'types/remote/**', // Remote generated types
      'next-env.d.ts', // Next.js generated type declarations
      'cypress/**/*.{js,ts}', // Exclude Cypress files from main config
      'scripts/**', // Utility scripts are executed via node without linting
      '.eslint-rules/**', // ESLint plugin files (not production code)
      '.claude/**', // Agent configs, skills, commands (not production code)
      'memory/**', // Memory files (not production code)
      'components/landing-page/ui/**', // shadcn/ui generated components
      'components/landing-page/theme-provider.tsx', // next-themes wrapper
    ],
  },
  // Service layer specific configuration - PRD §3.3 Service Layer Standards
  // Excludes test files which have their own relaxed rules below
  {
    files: ['services/**/*.ts', 'services/**/*.tsx'],
    ignores: ['**/*.test.ts', '**/*.integration.test.ts', '**/*.spec.ts'],
    plugins: {
      'custom-rules': {
        rules: {
          'no-return-type-inference': noReturnTypeInference,
          'no-manual-dto-interfaces': noManualDTOInterfaces,
          'no-cross-context-db-imports': noCrossContextDbImports,
          'dto-column-allowlist': dtoColumnAllowlist,
          'no-dto-type-assertions': noDtoTypeAssertions,
          'no-service-result-return': noServiceResultReturn,
          'no-direct-template2b-dml': noDirectTemplate2bDml,
        },
      },
    },
    rules: {
      // ADR-030 D5 (INV-030-7): Ban direct DML against Template 2b tables
      'custom-rules/no-direct-template2b-dml': 'error',
      // Enable custom rule for ReturnType detection
      'custom-rules/no-return-type-inference': 'error',
      // Enable custom rule for manual DTO prevention (SRM canonical standard)
      'custom-rules/no-manual-dto-interfaces': 'error',
      // Enable bounded context enforcement (SRM:28-295)
      'custom-rules/no-cross-context-db-imports': 'error',
      // Enable column allowlist for sensitive tables (SRM:217-238)
      'custom-rules/dto-column-allowlist': 'error',
      // V1 FIX: Prevent DTO type assertions - use type guards (WORKFLOW-PRD-002)
      'custom-rules/no-dto-type-assertions': 'error',
      // V2 FIX: ADR-012 compliance - services throw, don't return ServiceResult
      'custom-rules/no-service-result-return': 'error',
      // Require explicit return types for service factories
      '@typescript-eslint/explicit-function-return-type': [
        'error',
        {
          allowExpressions: false,
          allowTypedFunctionExpressions: true,
          allowHigherOrderFunctions: false,
        },
      ],

      // Enforce type assertion style (PRD §3.3)
      '@typescript-eslint/consistent-type-assertions': [
        'error',
        {
          assertionStyle: 'as',
          objectLiteralTypeAssertions: 'allow-as-parameter',
        },
      ],

      // Ban ReturnType inference patterns (PRD §3.3: Ban ReturnType<typeof createXService>)
      // NOTE: DTO interface checks moved to custom-rules/no-manual-dto-interfaces.js
      // which supports RPC response exceptions via JSDoc annotations
      'no-restricted-syntax': [
        'error',
        {
          // Simpler pattern: catch any type alias with ReturnType in services
          selector:
            'ExportNamedDeclaration > TSTypeAliasDeclaration > TSTypeReference[typeName.name="ReturnType"]',
          message:
            'ANTI-PATTERN: ReturnType<typeof ...> is banned in service exports (PRD §3.3). Define explicit interface: export interface XService { methodName(): ReturnType }',
        },
        {
          // Ban direct typeof createXService inference
          selector: 'TSTypeQuery[exprName.name=/^create.*Service$/]',
          message:
            'ANTI-PATTERN: Direct typeof inference for services is banned. Define explicit interfaces.',
        },
        {
          // Ban class-based services (Error subclasses are exempt)
          selector: 'ClassDeclaration:not([superClass.name="Error"])',
          message:
            'ANTI-PATTERN: Class-based services are banned (PRD §3.3). Use functional factories instead.',
        },
        {
          // ADR-024/SEC-007: set_rls_context() was DROPPED. The string literal
          // 'set_rls_context' has no valid use in production service code.
          // Context is set internally by SECURITY DEFINER RPCs via
          // set_rls_context_from_staff() — TypeScript never calls it directly.
          selector: "Literal[value='set_rls_context']",
          message:
            'ADR-024/SEC-007: set_rls_context() was DROPPED. Use a SECURITY DEFINER RPC that calls set_rls_context_from_staff() internally. TypeScript must never call context-setting functions directly. See ADR-024.',
        },
      ],

      // Enforce named exports only in services (no default exports)
      'import/no-default-export': 'error',
      'import/prefer-default-export': 'off',

      // Ban @deprecated code patterns
      'no-warning-comments': [
        'error',
        {
          terms: ['@deprecated'],
          location: 'start',
        },
      ],

      // Forbid global state in services
      'no-restricted-globals': [
        'error',
        {
          name: 'globalThis',
          message:
            'Service factories must be pure and stateless. No global state allowed.',
        },
      ],

      // No console in services (use structured logging)
      'no-console': 'warn',
    },
  },
  // Realtime services: ban global managers and singletons
  {
    files: ['services/**/realtime*.ts', 'services/**/subscriptions*.ts'],
    ignores: ['**/*.test.ts', '**/*.spec.ts'],
    rules: {
      'no-restricted-syntax': [
        'error',
        {
          selector:
            'VariableDeclaration[kind="const"] > VariableDeclarator[id.name=/.*Manager$/]',
          message:
            'Ban global real-time managers. Use hook-scoped subscriptions instead.',
        },
        {
          selector: 'CallExpression[callee.property.name="singleton"]',
          message:
            'No singleton patterns in real-time services. Each hook manages its own subscription.',
        },
      ],
    },
  },
  // API Routes security configuration - V4 FIX (WORKFLOW-PRD-002)
  {
    files: ['app/api/**/*.ts', 'app/actions/**/*.ts', 'pages/api/**/*.ts'],
    ignores: ['**/__tests__/**', '**/*.test.ts', '**/*.spec.ts'],
    plugins: {
      'security-rules': {
        rules: {
          'no-header-casino-context': noHeaderCasinoContext,
          'no-direct-template2b-dml': noDirectTemplate2bDml,
        },
      },
    },
    rules: {
      // V4 FIX: Prevent casino context from headers - security vulnerability
      'security-rules/no-header-casino-context': 'error',
      // ADR-030 D5 (INV-030-7): Ban direct DML against Template 2b tables
      'security-rules/no-direct-template2b-dml': 'error',
      // SEC-001: Block service client in production API paths (bypasses RLS)
      'no-restricted-imports': [
        'error',
        {
          paths: [
            {
              name: '@/lib/supabase/service',
              message:
                'SEC-001: Service client bypasses RLS. Use createClient from @/lib/supabase/server. Only allowed in tests and dev middleware.',
            },
          ],
        },
      ],
    },
  },
  // ==========================================================================
  // ADR-034: RLS Write-Path enforcement for server actions, lib, and hooks
  // Prevents PostgREST DML against Category A tables outside services/ and app/api/
  // Covers: app/**/_actions.ts, app/**/actions.ts, lib/**/*.ts, hooks/**/*.ts
  // hooks/ added for Wave 2: finance_outbox and processed_messages are Category A;
  // direct DML from hook files is also prohibited (ADR-054).
  // ==========================================================================
  {
    files: [
      'app/**/_actions.ts',
      'app/**/actions.ts',
      'lib/**/*.ts',
      'hooks/**/*.ts',
    ],
    ignores: [
      'app/api/**', // Already covered by security-rules block above
      'app/actions/**', // Already covered by security-rules block above
      '**/__tests__/**',
      '**/*.test.ts',
      '**/*.spec.ts',
      'lib/supabase/service.ts', // Service client definition itself
    ],
    plugins: {
      'adr034-rules': {
        rules: {
          'no-direct-template2b-dml': noDirectTemplate2bDml,
        },
      },
    },
    rules: {
      // ADR-034: Ban direct DML against Category A tables in server actions and lib
      'adr034-rules/no-direct-template2b-dml': 'error',
    },
  },
  // ==========================================================================
  // TEMP-003 / PRD-027: Temporal governance enforcement
  // Prevents JS temporal bypass patterns in query paths (services/, app/,
  // hooks/) AND components/. The components/ scope was added after the MTL
  // compliance-dashboard drift (commit f2327702) surfaced the same bypass
  // pattern in display-layer code.
  // ==========================================================================
  {
    files: [
      'services/**/*.ts',
      'services/**/*.tsx',
      'app/**/*.ts',
      'app/**/*.tsx',
      'hooks/**/*.ts',
      'hooks/**/*.tsx',
      'components/**/*.ts',
      'components/**/*.tsx',
    ],
    ignores: [
      '**/*.test.ts',
      '**/*.test.tsx',
      '**/*.spec.ts',
      '**/*.spec.tsx',
      '**/__tests__/**',
      '**/__mocks__/**',
    ],
    plugins: {
      'temporal-rules': {
        rules: {
          'no-temporal-bypass': noTemporalBypass,
        },
      },
    },
    rules: {
      'temporal-rules/no-temporal-bypass': 'error',
    },
  },
  // ==========================================================================
  // INV-ERR-DETAILS: Error details safety enforcement
  // Prevents raw Error/PostgrestError objects in `details:` assignments that
  // cause cyclic object value crashes during JSON serialization.
  // ==========================================================================
  {
    files: ['services/**/*.ts', 'app/**/*.ts', 'lib/**/*.ts'],
    ignores: [
      '**/*.test.ts',
      '**/*.spec.ts',
      '**/__tests__/**',
      '**/__mocks__/**',
      'lib/errors/safe-error-details.ts',
    ],
    plugins: {
      'error-safety': {
        rules: {
          'no-unsafe-error-details': noUnsafeErrorDetails,
        },
      },
    },
    rules: {
      'error-safety/no-unsafe-error-details': 'error',
    },
  },
  // ==========================================================================
  // PRD-081 WS4: Client-Side Error Handling Standardization
  // Prevents raw Supabase/provider error fields (message/hint/details) from
  // crossing user-visible or client-thrown boundaries in client components,
  // hooks, and app routes.  Use normalizeClientError() or getErrorMessage().
  // ==========================================================================
  {
    files: [
      'hooks/**/*.ts',
      'hooks/**/*.tsx',
      'app/**/*.ts',
      'app/**/*.tsx',
      'components/**/*.ts',
      'components/**/*.tsx',
    ],
    ignores: [
      '**/*.test.ts',
      '**/*.test.tsx',
      '**/*.spec.ts',
      '**/*.spec.tsx',
      '**/__tests__/**',
      '**/__mocks__/**',
      'lib/errors/normalize-client-error.ts',
      'lib/errors/error-utils.ts',
    ],
    plugins: {
      'client-error-safety': {
        rules: {
          'no-raw-provider-message': noRawProviderMessage,
        },
      },
    },
    rules: {
      'client-error-safety/no-raw-provider-message': 'error',
    },
  },
  // Financial enforcement — UI surfaces (PRD-078 Phase 1.4)
  // WS2 sole owner: no-forbidden-financial-label (§4.1–4.5) + no-unlabeled-financial-value render sub-rule
  {
    files: ['components/**/*.{ts,tsx}', 'app/**/*.{ts,tsx}'],
    ignores: [
      'components/**/*.test.{ts,tsx}',
      'components/**/*.spec.{ts,tsx}',
      'app/**/*.test.{ts,tsx}',
      'app/**/*.spec.{ts,tsx}',
    ],
    plugins: {
      'financial-enforcement': {
        rules: {
          'no-forbidden-financial-label': noForbiddenFinancialLabel,
          'no-unlabeled-financial-value': noUnlabeledFinancialValue,
        },
      },
    },
    rules: {
      'financial-enforcement/no-forbidden-financial-label': 'error',
      'financial-enforcement/no-unlabeled-financial-value': [
        'error',
        { mode: 'render' },
      ],
    },
  },
  // Financial enforcement — DTO files (PRD-078 Phase 1.4)
  // WS2 sole owner: chip-identifier sub-rule (§4.5) + unlabeled-number DTO sub-rule
  {
    files: ['services/**/dtos.ts'],
    plugins: {
      'financial-enforcement': {
        rules: {
          'no-forbidden-financial-label': noForbiddenFinancialLabel,
          'no-unlabeled-financial-value': noUnlabeledFinancialValue,
        },
      },
    },
    rules: {
      'financial-enforcement/no-forbidden-financial-label': [
        'error',
        { dtoChipIdentifiersOnly: true },
      ],
      'financial-enforcement/no-unlabeled-financial-value': [
        'error',
        { mode: 'dto' },
      ],
    },
  },
  // Production paths security - Block service client (SEC-001)
  {
    files: ['lib/**/*.ts'],
    ignores: [
      'lib/supabase/service.ts', // The service client itself
      'lib/server-actions/middleware/auth.ts', // Dev bypass (gated by isDevAuthBypassEnabled)
      'lib/**/__tests__/**',
      'lib/**/*.test.ts',
    ],
    rules: {
      // SEC-001: Block service client in production lib paths
      'no-restricted-imports': [
        'error',
        {
          paths: [
            {
              name: '@/lib/supabase/service',
              message:
                'SEC-001: Service client bypasses RLS. Only allowed in service.ts, dev auth middleware, and tests.',
            },
          ],
        },
      ],
    },
  },
  // Cypress-specific configuration
  {
    files: ['cypress/**/*.{js,ts}'],
    languageOptions: {
      globals: {
        cy: 'readonly',
        Cypress: 'readonly',
        expect: 'readonly',
        assert: 'readonly',
      },
    },
    rules: {
      // Disable problematic rules for Cypress tests
      '@typescript-eslint/no-namespace': 'off',
      '@typescript-eslint/no-unused-expressions': 'off',
      '@typescript-eslint/ban-ts-comment': 'off',
      '@typescript-eslint/no-unused-vars': 'off',
      'no-unused-expressions': 'off',
      'no-unused-vars': 'off',
      'import/no-extraneous-dependencies': 'off',
      // Allow chai assertions and expect statements
      '@typescript-eslint/no-floating-promises': 'off',
      '@typescript-eslint/await-thenable': 'off',
      '@typescript-eslint/no-misused-promises': 'off',
    },
  },
  ...compat.config({
    extends: [
      'next',
      'next/core-web-vitals',
      'plugin:@typescript-eslint/recommended',
      'plugin:react/recommended',
      'plugin:react-hooks/recommended',
      'plugin:import/recommended',
      'plugin:import/typescript',
      'plugin:jsx-a11y/recommended',
      'plugin:prettier/recommended',
    ],
    plugins: [
      '@typescript-eslint',
      'react',
      'import',
      'jsx-a11y',
      'prettier',
      'no-only-tests',
    ],
    rules: {
      // ===================================================================
      // PRD Section 4: Anti-Pattern Guardrails
      // ===================================================================

      // console.* - WARN globally, ERROR in services (see service config above)
      // Allows debug logging in non-service code during development
      // Service layer enforces 'no-console': 'error' for production safety
      'no-console': ['warn', { allow: ['warn', 'error'] }],

      // Forbid 'as any' type casting
      '@typescript-eslint/no-explicit-any': 'error',

      // Ban test.only and describe.only to prevent accidental CI failures
      'no-only-tests/no-only-tests': 'error',

      // Service layer type enforcement + Supabase client restrictions
      // NOTE: The pattern for services/*/index was removed as it blocked legitimate
      // factory function imports. ReturnType inference is caught by no-restricted-syntax
      // rule "TSTypeReference[typeName.name='ReturnType']" in custom-rules section.
      'no-restricted-imports': [
        'error',
        {
          paths: [
            {
              name: '@supabase/supabase-js',
              importNames: ['createClient'],
              message:
                'Do not use createClient from @supabase/supabase-js directly. Use createClient from lib/supabase/server or lib/supabase/client.',
            },
          ],
        },
      ],

      // ===================================================================
      // Standard Rules
      // ===================================================================
      'import/no-cycle': 'error',
      'import/no-self-import': 'warn',
      'import/no-unused-modules': 'warn',
      '@typescript-eslint/no-require-imports': 'warn',
      'import/order': [
        'warn',
        {
          groups: [
            'builtin',
            'external',
            'internal',
            'parent',
            'sibling',
            'index',
          ],
          'newlines-between': 'always',
          alphabetize: { order: 'asc' },
        },
      ],
      'react/react-in-jsx-scope': 'off',
      'react/prop-types': 'off',
      '@typescript-eslint/no-unused-vars': 'off',
      '@typescript-eslint/explicit-function-return-type': 'off',
      '@typescript-eslint/explicit-module-boundary-types': 'off',
      '@typescript-eslint/no-empty-object-type': 'off',
      'react/no-unescaped-entities': 'off',
      'react-hooks/rules-of-hooks': 'error',
      'react-hooks/exhaustive-deps': 'warn',
      // Note: no-console and no-explicit-any are enforced above in anti-pattern section
      '@typescript-eslint/no-non-null-assertion': 'off',
      '@typescript-eslint/ban-ts-comment': 'off',
      // Disable accessibility rules that prevent build
      'jsx-a11y/heading-has-content': 'off',
      'jsx-a11y/anchor-is-valid': 'off',
      'jsx-a11y/click-events-have-key-events': 'off',
      'jsx-a11y/no-static-element-interactions': 'off',
      'react/no-unknown-property': 'off',
      '@next/next/no-img-element': 'off',
      'prettier/prettier': 'error',
    },
    settings: {
      react: {
        version: 'detect',
      },
      'import/resolver': {
        typescript: {},
        node: {
          extensions: ['.js', '.jsx', '.ts', '.tsx'],
        },
      },
    },
    env: {
      browser: true,
      es2021: true,
      node: true,
    },
    parser: '@typescript-eslint/parser',
    parserOptions: {
      ecmaVersion: 2021,
      sourceType: 'module',
      ecmaFeatures: {
        jsx: true,
      },
    },
  }),
  // ==========================================================================
  // PRD-022: Prevent detail panel imports from player-dashboard
  // Detail panels must be imported from components/player-360/
  // ==========================================================================
  {
    files: ['**/*.ts', '**/*.tsx'],
    ignores: [
      '**/*.test.ts',
      '**/*.test.tsx',
      '**/*.spec.ts',
      '**/*.spec.tsx',
      'components/player-dashboard/**', // Allow internal references
    ],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: [
                '@/components/player-dashboard/*Panel*',
                '@/components/player-dashboard/*Notes*',
                '@/components/player-dashboard/*Metrics*',
                '@/components/player-dashboard/*Compliance*',
                '@/components/player-dashboard/*Activity*',
                '@/components/player-dashboard/*Timeline*',
                '@/components/player-dashboard/*Profile*',
                '@/components/player-dashboard/*Loyalty*',
                '@/components/player-dashboard/*Session*',
              ],
              message:
                'Detail panels must be imported from components/player-360/. See PRD-022.',
            },
          ],
        },
      ],
    },
  },
  // ==========================================================================
  // PRD-092 WS8 (TEMPLATE-2 / NFR-5): device-encoding vocabulary boundary lint.
  // Device-brand/protocol vocabulary (Epson / ESC-POS), CUPS spooler MACHINERY
  // identifiers, and window.print() must NOT appear ABOVE the
  // renderer/adapter/agent boundary. The cups/fake adapters, the WS4 renderers,
  // and the loopback agent legitimately own transport specifics and are exempt.
  //
  // Deliberately NOT banned above the boundary (blessed OS-neutral contract
  // vocabulary): the abstract adapter KEY 'cups', the renderer/adapter FACTORY
  // names (createCupsAdapter / createCupsRenderer), and the bounded
  // TransportFailureCode 'spooler_rejected' (DEC-006). These are contract nouns,
  // not device encoding — GATE-PLATFORM-1 already passed treating them as clean.
  //
  // Selectors operate on AST nodes only, so doc-comments that NAME the forbidden
  // vocabulary (e.g. "ZERO CUPS / Epson / ESC-POS") are never flagged.
  //
  // NOTE: this block RE-DECLARES the four base service no-restricted-syntax
  // selectors because ESLint flat-config REPLACES (does not merge) a same-id rule
  // for a file matched by multiple blocks; the printing service surface must keep
  // BOTH the base service guards AND these boundary guards.
  // ==========================================================================
  {
    files: ['services/loyalty/printing/**/*.ts'],
    ignores: [
      'services/loyalty/printing/adapters/**',
      'services/loyalty/printing/renderers/**',
      'services/loyalty/printing/agent/**',
      '**/*.test.ts',
      '**/*.spec.ts',
      '**/__tests__/**',
    ],
    rules: {
      'no-restricted-syntax': [
        'error',
        // — base service guards (mirrored from the services/**/*.ts block) —
        {
          selector:
            'ExportNamedDeclaration > TSTypeAliasDeclaration > TSTypeReference[typeName.name="ReturnType"]',
          message:
            'ANTI-PATTERN: ReturnType<typeof ...> is banned in service exports (PRD §3.3).',
        },
        {
          selector: 'TSTypeQuery[exprName.name=/^create.*Service$/]',
          message:
            'ANTI-PATTERN: Direct typeof inference for services is banned. Define explicit interfaces.',
        },
        {
          selector: 'ClassDeclaration:not([superClass.name="Error"])',
          message:
            'ANTI-PATTERN: Class-based services are banned (PRD §3.3). Use functional factories instead.',
        },
        {
          selector: "Literal[value='set_rls_context']",
          message:
            'ADR-024/SEC-007: set_rls_context() was DROPPED. Use a SECURITY DEFINER RPC that calls set_rls_context_from_staff() internally.',
        },
        // — PRD-092 WS8 boundary guards (device-encoding vocabulary) —
        {
          selector:
            "MemberExpression[object.name='window'][property.name='print']",
          message:
            'NFR-5 boundary: window.print() is forbidden on the loyalty printing surface — route through the controlled print action.',
        },
        {
          selector: 'Literal[value=/epson|esc[\\s\\-/]?pos/i]',
          message:
            'GATE-PLATFORM-1 / NFR-5: device-encoding vocabulary (Epson / ESC-POS) must stay below the adapter boundary, never on the OS-neutral printing surface.',
        },
        {
          selector:
            'Identifier[name=/^(CupsSpooler|createSimulatedCupsSpooler|createCupsCommandSpooler|CupsSubmitInput|CupsSubmitResult|CupsSubmitAccepted|CupsSubmitRejected|SpoolerOutcome)$/]',
          message:
            'GATE-PLATFORM-1 / NFR-5: CUPS spooler machinery must stay below the adapter boundary (agent/adapter layer only), never on the OS-neutral printing surface.',
        },
        // — PRD-093 WS_W8 boundary guards (Windows / winspool device machinery) —
        {
          selector:
            'Identifier[name=/^(WindowsSpooler|createWindowsCommandSpooler|createSimulatedWindowsSpooler|WindowsSubmitInput|WindowsSubmitResult|toEscPosBuffer)$/]',
          message:
            'GATE-PLATFORM-1 / NFR-5: Windows spooler machinery (WindowsSpooler / winspool helper / ESC-POS byte assembly) must stay below the adapter boundary (agent/adapter layer only), never on the OS-neutral printing surface.',
        },
        {
          selector:
            'Literal[value=/winspool|startdocprinter|startpageprinter|writeprinter|endpageprinter|enddocprinter|openprinter|closeprinter|pdatatype/i]',
          message:
            'GATE-PLATFORM-1 / NFR-5: Win32 winspool API vocabulary (StartDocPrinter / WritePrinter / pDatatype=RAW, etc.) must stay below the adapter boundary, never on the OS-neutral printing surface.',
        },
      ],
    },
  },
  // PRD-092 WS8 + PRD-095 WS2: UI / hook / route loyalty printing surface —
  // ban browser print() and device-brand vocabulary. No collision: no other
  // block sets no-restricted-syntax for these paths.
  //
  // PRD-095 WS2 (FR-13b / BINV-3): the browser-print ban uses the BROAD, exact
  // selector `MemberExpression[property.name='print']` (bare property, ANY
  // object). This is the strongest form — it is alias-proof: keying on the
  // property alone catches `window.print()`, `iframeWin.print()`, AND an aliased
  // `const w = iframe.contentWindow; w.print()`, which the previous
  // `object.name='window'` selector missed. The selector is deliberately NOT
  // weakened to accommodate the one legitimate controlled-service call
  // `printing.print(input)` (app/api/v1/loyalty/printing/route.ts:85); instead
  // the FILE SET is narrowed — that route file is excluded via `ignores` below,
  // because on a server route `.print()` is a domain method, never browser
  // print (window.print() is structurally impossible server-side). The
  // controlled route's isolation is instead proven by the WS2 import ban + the
  // guardrail test (which asserts app/api/v1/loyalty/printing/** contains no
  // ZERO-ARG browser `.print()`), per EXEC-095 WS2 scoping ("the lint block is
  // for the loyalty surface; controlled-service protection is handled
  // elsewhere"). Do NOT re-broaden `ignores` to spare additional files without
  // an equivalent guardrail-test compensation.
  {
    files: [
      'components/loyalty/**/*.ts',
      'components/loyalty/**/*.tsx',
      'hooks/loyalty/**/*.ts',
      'app/api/v1/loyalty/printing/**/*.ts',
    ],
    ignores: [
      '**/*.test.ts',
      '**/*.test.tsx',
      '**/*.spec.ts',
      '**/*.spec.tsx',
      '**/__tests__/**',
      // Controlled-service print(payload) call, NOT browser print — the
      // controlled route legitimately invokes `printing.print(input)`. Excluded
      // from the broad `.print()` ban (file-set narrowing, not selector
      // weakening); browser print here is impossible (server-side) and the
      // guardrail test still proves no zero-arg browser print reaches this path.
      'app/api/v1/loyalty/printing/route.ts',
    ],
    rules: {
      'no-restricted-syntax': [
        'error',
        {
          selector: "MemberExpression[property.name='print']",
          message:
            'NFR-5 / BINV-3 boundary: browser print — window.print() / iframeWin.print() / aliased contentWindow.print() — is forbidden on the loyalty surface. The controlled path routes through useControlledPrint → POST /api/v1/loyalty/printing; the browser iframe pilot transport lives only under lib/print (PRD-095).',
        },
        {
          selector: 'Literal[value=/epson|esc[\\s\\-/]?pos/i]',
          message:
            'GATE-PLATFORM-1 / NFR-5: device-encoding vocabulary (Epson / ESC-POS) must stay below the adapter boundary, never in the loyalty UI / route surface.',
        },
        {
          selector:
            'Literal[value=/winspool|startdocprinter|writeprinter|pdatatype/i]',
          message:
            'GATE-PLATFORM-1 / NFR-5: Win32 winspool API vocabulary must stay below the adapter boundary, never in the loyalty UI / route surface.',
        },
      ],
    },
  },
  // ==========================================================================
  // PRD-095 WS2 (FR-13a / BINV-3 / PRD-093 INV-5): Transport isolation import ban.
  // The controlled print orchestration must NEVER import the dormant browser
  // iframe transport (lib/print/*) — that edge would reintroduce the silent
  // fallback BINV-3 / INV-5 forbid. VERIFIED CLEAN at spec time (no controlled
  // -path file imports @/lib/print today; lib/print has zero external consumers);
  // this ban prevents a FUTURE violation and is asserted by the WS2 guardrail
  // test (__tests__/loyalty/printing/transport-isolation.test.ts).
  //
  // NOTE: flat-config REPLACES (does not merge) a same-id rule across matching
  // blocks. This block therefore RE-DECLARES the PRD-022 player-dashboard import
  // patterns (from the **/*.ts block above, which these files also match) so the
  // lib/print ban is ADDED to — not swapped in for — the existing guardrail.
  // ==========================================================================
  {
    files: [
      'services/loyalty/printing/**/*.ts',
      'hooks/loyalty/use-controlled-print.ts',
    ],
    ignores: ['**/*.test.ts', '**/*.spec.ts', '**/__tests__/**'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: ['@/lib/print', '@/lib/print/*', '**/lib/print/*'],
              message:
                'PRD-095 FR-13a / BINV-3 / PRD-093 INV-5: the controlled print orchestration must not import the browser iframe transport (lib/print/*). The two transports are mutually exclusive with no silent fallback.',
            },
            // Re-declared from the PRD-022 **/*.ts block (flat-config replaces,
            // does not merge, a same-id rule for a file matched by both blocks).
            {
              group: [
                '@/components/player-dashboard/*Panel*',
                '@/components/player-dashboard/*Notes*',
                '@/components/player-dashboard/*Metrics*',
                '@/components/player-dashboard/*Compliance*',
                '@/components/player-dashboard/*Activity*',
                '@/components/player-dashboard/*Timeline*',
                '@/components/player-dashboard/*Profile*',
                '@/components/player-dashboard/*Loyalty*',
                '@/components/player-dashboard/*Session*',
              ],
              message:
                'Detail panels must be imported from components/player-360/. See PRD-022.',
            },
          ],
        },
      ],
    },
  },
  // ==========================================================================
  // TEST FILE OVERRIDES - Must come LAST for highest precedence
  // ADR-002: Co-located test pattern standardized (services/**/*.test.ts)
  // ==========================================================================

  // Service layer test files - relaxed rules per ADR-002 (co-located tests)
  // Note: custom-rules are already excluded via ignores in service layer config
  {
    files: [
      'services/**/*.test.ts',
      'services/**/*.integration.test.ts',
      'services/**/*.spec.ts',
    ],
    rules: {
      // Tests may use direct Supabase client for integration testing
      'no-restricted-imports': 'off',
      // Tests legitimately use type assertions for mocking
      '@typescript-eslint/consistent-type-assertions': 'off',
      // Explicit return types not required in tests
      '@typescript-eslint/explicit-function-return-type': 'off',
      // Allow console in tests for debugging
      'no-console': 'off',
      // Allow @deprecated comments in test expectations
      'no-warning-comments': 'off',
    },
  },
  // E2E test files (Playwright) - relaxed rules
  {
    files: ['e2e/**/*.ts', 'e2e/**/*.spec.ts'],
    rules: {
      // E2E tests need direct Supabase access for setup/teardown
      'no-restricted-imports': 'off',
      // E2E tests don't need explicit return types
      '@typescript-eslint/explicit-function-return-type': 'off',
      // Allow console in E2E tests
      'no-console': 'off',
    },
  },
  // Integration test files (__tests__ directory) - relaxed rules
  {
    files: [
      '__tests__/**/*.test.ts',
      '__tests__/**/*.spec.ts',
      '__tests__/**/*.integration.test.ts',
    ],
    rules: {
      // Integration tests need direct Supabase access for setup/teardown
      'no-restricted-imports': 'off',
      // Integration tests legitimately use type assertions for setup
      '@typescript-eslint/consistent-type-assertions': 'off',
      // Explicit return types not required in tests
      '@typescript-eslint/explicit-function-return-type': 'off',
      // Allow console in tests for debugging
      'no-console': 'off',
      // Allow @deprecated comments in test expectations
      'no-warning-comments': 'off',
    },
  },
];

export default eslintConfig;
