/**
 * Fail-closed package integrity verifier (PRD-093 WS_W4, DEC-WIN-04, NFR-7)
 *
 * Verifies a release package before the agent is installed/started:
 *   1. the `manifest.json` SIGNATURE is valid (GAP-3 Option C2 — Authenticode cannot
 *      sign a raw ZIP, so the named authority signs the manifest with a detached
 *      CMS/PKCS-7 signature `manifest.json.p7s`; the signer is PINNED). The injected
 *      verifier drives this; the real CMS check runs on the Windows host. THEN
 *   2. SHA-256 of EVERY file matches the `manifest.json` entry — this is how the
 *      pinned WinSW wrapper + native helper hashes (DEC-WIN-01/02) are enforced, AND
 *   3. CLOSED-WORLD: the package contains NO file that is absent from the manifest
 *      (security constraint 10.7 — blocks DLL-planting / sideload adjacent to the
 *      absolute-path-spawned helper, which a listed-files-only check would miss).
 *
 * FAIL-CLOSED (NFR-7): any missing/malformed manifest, invalid/absent signature,
 * missing file, hash mismatch, or unlisted file → REJECT. There is exactly ONE
 * signing system (no dual-signing), and there is NO permissive default — when no
 * signature verifier is supplied the result is `signature_invalid`, never a silent
 * pass. Since the manifest hashes every file, one signature over it secures the
 * whole package (GAP-3 amendment §4.1; LA §9 + security §10).
 *
 * This module is the trust anchor `Provision-PrintAgent.ps1` (WS_W9) calls before
 * swapping/installing the agent, and `rollback-agent.ps1` (this WS) calls before
 * restoring a pinned previous version. The real code-signing certificate and the
 * signed binary are supplied MANUALLY on the certification host (Gate W-B) — this
 * logic is what proves they fail closed when tampered.
 *
 * @see PRD-093 / EXEC-093 WS_W4
 * @see docs/00-vision/epson/prd-093/PRD-093-WINDOWS-CERTIFICATION-DECISION-LEDGER.md (DEC-WIN-04)
 */

import { spawnSync } from 'child_process';
import { createHash } from 'crypto';
import { existsSync, readdirSync, readFileSync } from 'fs';
import { isAbsolute, join, normalize, relative, sep } from 'path';

/** One manifest entry: a package-relative path and its expected lowercase-hex SHA-256. */
export interface ManifestFileEntry {
  /** Package-root-relative path, forward-slash separated. */
  path: string;
  /** Expected lowercase hex SHA-256 digest of the file contents. */
  sha256: string;
}

/** The package manifest shipped inside the signed ZIP (DEC-WIN-04). */
export interface PackageManifest {
  package_version: string;
  protocol_version: number;
  files: ManifestFileEntry[];
}

/** Bounded rejection reasons — fail-closed, no free-form leakage of internals. */
export type IntegrityRejectionReason =
  | 'manifest_missing'
  | 'manifest_malformed'
  | 'signature_invalid'
  | 'file_missing'
  | 'hash_mismatch'
  | 'unsafe_path'
  | 'unlisted_file';

export interface IntegrityOk {
  ok: true;
  packageVersion: string;
  protocolVersion: number;
  verifiedFileCount: number;
}

export interface IntegrityRejected {
  ok: false;
  reason: IntegrityRejectionReason;
  detail: string;
}

export type IntegrityResult = IntegrityOk | IntegrityRejected;

/** Verdict of a package-signature check (signtool / Authenticode on Windows). */
export interface SignatureVerdict {
  valid: boolean;
  detail?: string;
}

/** Injected signature verifier — the seam that lets CI fixtures drive the logic. */
export type SignatureVerifier = () => SignatureVerdict;

/** Injectable filesystem seam (defaults to node `fs`) for deterministic tests. */
export interface FileSystemPort {
  exists(path: string): boolean;
  read(path: string): Buffer;
  /**
   * Recursively list every FILE under `dir`, returned as package-root-relative,
   * forward-slash paths. Powers the closed-world check (security constraint 10.7):
   * any on-disk file not in the manifest is a rejection.
   */
  listFiles(dir: string): string[];
}

function walkFiles(dir: string, root: string): string[] {
  const out: string[] = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const abs = join(dir, entry.name);
    if (entry.isDirectory()) {
      out.push(...walkFiles(abs, root));
    } else if (entry.isFile()) {
      out.push(relative(root, abs).split(sep).join('/'));
    }
  }
  return out;
}

const NODE_FS: FileSystemPort = {
  exists: (p) => existsSync(p),
  read: (p) => readFileSync(p),
  listFiles: (dir) => walkFiles(dir, dir),
};

/**
 * FAIL-CLOSED default verifier. Returned when NO signature verifier is supplied:
 * an unsigned/unverified package is treated as invalid, never as a pass.
 */
function failClosedSignatureVerifier(): SignatureVerdict {
  return {
    valid: false,
    detail: 'no signature verifier configured (fail-closed, NFR-7)',
  };
}

/**
 * Parse + structurally validate a manifest. A malformed manifest is a rejection,
 * not a throw — callers fail closed on the result.
 */
export function parseManifest(
  raw: string,
):
  | { ok: true; manifest: PackageManifest }
  | { ok: false; reason: 'manifest_malformed'; detail: string } {
  let parsed: unknown;
  try {
    parsed = JSON.parse(raw);
  } catch {
    return {
      ok: false,
      reason: 'manifest_malformed',
      detail: 'manifest is not valid JSON',
    };
  }
  if (typeof parsed !== 'object' || parsed === null) {
    return {
      ok: false,
      reason: 'manifest_malformed',
      detail: 'manifest is not an object',
    };
  }
  const m = parsed as Partial<PackageManifest>;
  if (typeof m.package_version !== 'string' || m.package_version.length === 0) {
    return {
      ok: false,
      reason: 'manifest_malformed',
      detail: 'package_version missing',
    };
  }
  if (
    typeof m.protocol_version !== 'number' ||
    !Number.isInteger(m.protocol_version)
  ) {
    return {
      ok: false,
      reason: 'manifest_malformed',
      detail: 'protocol_version missing/not-integer',
    };
  }
  if (!Array.isArray(m.files) || m.files.length === 0) {
    return {
      ok: false,
      reason: 'manifest_malformed',
      detail: 'files[] missing/empty',
    };
  }
  for (const entry of m.files) {
    if (
      typeof entry !== 'object' ||
      entry === null ||
      typeof (entry as ManifestFileEntry).path !== 'string' ||
      typeof (entry as ManifestFileEntry).sha256 !== 'string' ||
      !/^[0-9a-f]{64}$/.test((entry as ManifestFileEntry).sha256)
    ) {
      return {
        ok: false,
        reason: 'manifest_malformed',
        detail: 'a files[] entry is malformed',
      };
    }
  }
  return { ok: true, manifest: m as PackageManifest };
}

/**
 * Reject manifest paths that escape the package root (no absolute paths, no `..`
 * traversal). A crafted manifest must not be able to hash a file outside the
 * package and pass it off as verified.
 */
function isPathSafe(relPath: string): boolean {
  if (isAbsolute(relPath)) return false;
  const normalized = normalize(relPath);
  return !normalized.startsWith('..' + sep) && normalized !== '..';
}

/**
 * Verify a package against its manifest, fail-closed. Signature first (cheapest
 * decisive reject), then per-file existence + SHA-256.
 */
export function verifyPackageIntegrity(opts: {
  packageDir: string;
  manifest: PackageManifest;
  verifySignature?: SignatureVerifier;
  fs?: FileSystemPort;
}): IntegrityResult {
  const fs = opts.fs ?? NODE_FS;
  const verifySignature = opts.verifySignature ?? failClosedSignatureVerifier;

  const sig = verifySignature();
  if (!sig.valid) {
    return {
      ok: false,
      reason: 'signature_invalid',
      detail: sig.detail ?? 'package signature invalid/expired',
    };
  }

  for (const entry of opts.manifest.files) {
    if (!isPathSafe(entry.path)) {
      return {
        ok: false,
        reason: 'unsafe_path',
        detail: `manifest path escapes package root: ${entry.path}`,
      };
    }
    const absPath = join(opts.packageDir, entry.path);
    if (!fs.exists(absPath)) {
      return {
        ok: false,
        reason: 'file_missing',
        detail: `manifest file missing on disk: ${entry.path}`,
      };
    }
    const actual = createHash('sha256').update(fs.read(absPath)).digest('hex');
    if (actual !== entry.sha256) {
      return {
        ok: false,
        reason: 'hash_mismatch',
        detail: `sha256 mismatch for ${entry.path}`,
      };
    }
  }

  // CLOSED-WORLD (security constraint 10.7): every on-disk file must be accounted
  // for in the manifest. A listed-files-only check would pass a package with an
  // EXTRA unlisted file planted (e.g. a DLL next to the absolute-path-spawned
  // helper, or a sideloaded .js) — that file is not in the manifest, so its hash
  // is never checked, yet it sits in the trusted install dir. Reject any extra.
  // The signature artifact itself is exempt: `manifest.json` is the signed content
  // and `manifest.json.p7s` is its detached signature; neither is a manifest entry.
  const SIGNATURE_ARTIFACTS = new Set(['manifest.json', 'manifest.json.p7s']);
  const listed = new Set(opts.manifest.files.map((f) => normalize(f.path)));
  for (const onDisk of fs.listFiles(opts.packageDir)) {
    if (SIGNATURE_ARTIFACTS.has(onDisk)) continue;
    if (!listed.has(normalize(onDisk))) {
      return {
        ok: false,
        reason: 'unlisted_file',
        detail: `package contains a file not in the manifest: ${onDisk}`,
      };
    }
  }

  return {
    ok: true,
    packageVersion: opts.manifest.package_version,
    protocolVersion: opts.manifest.protocol_version,
    verifiedFileCount: opts.manifest.files.length,
  };
}

/**
 * Load a manifest from disk and verify the package — the end-to-end fail-closed
 * entry. `manifest.json` lives at the package root.
 */
export function loadAndVerifyPackage(opts: {
  packageDir: string;
  verifySignature?: SignatureVerifier;
  fs?: FileSystemPort;
}): IntegrityResult {
  const fs = opts.fs ?? NODE_FS;
  const manifestPath = join(opts.packageDir, 'manifest.json');
  if (!fs.exists(manifestPath)) {
    return {
      ok: false,
      reason: 'manifest_missing',
      detail: 'manifest.json not found in package',
    };
  }
  // GAP-4: Windows PowerShell 5.1 `Set-Content -Encoding UTF8` prepends a UTF-8 BOM
  // (U+FEFF). JSON.parse rejects a leading BOM, so strip it before parsing.
  const manifestText = fs.read(manifestPath).toString('utf8').replace(/^﻿/, '');
  const parsed = parseManifest(manifestText);
  if (!parsed.ok) {
    return { ok: false, reason: parsed.reason, detail: parsed.detail };
  }
  return verifyPackageIntegrity({
    packageDir: opts.packageDir,
    manifest: parsed.manifest,
    verifySignature: opts.verifySignature,
    fs,
  });
}

/**
 * The PowerShell that performs the real detached-CMS verification on the Windows
 * host. STATIC (no interpolation) — the dynamic inputs (package dir, pinned
 * thumbprints) arrive via the `PA_PKG_DIR` / `PA_PINS` environment variables so
 * there is no command-injection surface. Emits exactly one `VERIFY_RESULT=` line.
 *
 * Security properties realized here (GAP-3 amendment §10):
 *  - 10.8 exact-bytes: the CMS is verified over the EXACT on-disk `manifest.json`
 *    bytes (BOM included). No re-serialization. The BOM-strip elsewhere is for
 *    JSON.parse only and never touches these bytes.
 *  - chain: `CheckSignature($false)` validates the signer chain to a trusted root.
 *  - 10.9 digest floor: reject any CMS digest weaker than SHA-256.
 *  - 10.10 signer pin: the signer cert's SHA-256 fingerprint must be in the pin set.
 *  - 10.3 NOTE: expired-cert tolerance via the RFC-3161 timestamp is a documented
 *    LIMITATION of this first cut — `CheckSignature` requires the signer cert to be
 *    currently valid, so an expired cert is rejected (fail-closed, the safe
 *    direction). The signer still applies a timestamp for a future enhancement.
 */
const MANIFEST_CMS_VERIFY_PS = [
  "$ErrorActionPreference='Stop'",
  'try {',
  '  $dir = $env:PA_PKG_DIR',
  "  $pins = @($env:PA_PINS -split ',' | ForEach-Object { ($_ -replace '[^0-9A-Fa-f]','').ToUpper() } | Where-Object { $_ })",
  "  if ($pins.Count -eq 0) { 'VERIFY_RESULT=INVALID:no_pin'; exit 0 }",
  "  $manifestPath = Join-Path $dir 'manifest.json'",
  "  $sigPath = Join-Path $dir 'manifest.json.p7s'",
  "  if (-not (Test-Path $sigPath)) { 'VERIFY_RESULT=INVALID:missing_p7s'; exit 0 }",
  '  $content = [System.IO.File]::ReadAllBytes($manifestPath)',
  '  $sig = [System.IO.File]::ReadAllBytes($sigPath)',
  '  $ci = New-Object System.Security.Cryptography.Pkcs.ContentInfo(,$content)',
  '  $cms = New-Object System.Security.Cryptography.Pkcs.SignedCms($ci, $true)',
  '  $cms.Decode($sig)',
  '  $cms.CheckSignature($false)',
  "  $sha256 = @('2.16.840.1.101.3.4.2.1','2.16.840.1.101.3.4.2.2','2.16.840.1.101.3.4.2.3')",
  '  foreach ($si in $cms.SignerInfos) {',
  "    if ($sha256 -notcontains $si.DigestAlgorithm.Value) { 'VERIFY_RESULT=INVALID:weak_digest'; exit 0 }",
  '    $h = [System.Security.Cryptography.SHA256]::Create().ComputeHash($si.Certificate.RawData)',
  "    $tp = ([BitConverter]::ToString($h) -replace '-','').ToUpper()",
  "    if ($pins -notcontains $tp) { 'VERIFY_RESULT=INVALID:signer_not_pinned'; exit 0 }",
  '  }',
  "  'VERIFY_RESULT=VALID'",
  "} catch { 'VERIFY_RESULT=INVALID:exception' }",
].join('\n');

/**
 * Real Windows signature verifier (GAP-3 Option C2): validates the detached CMS
 * signature `manifest.json.p7s` over `manifest.json`, pinned to the named
 * authority's SHA-256 thumbprint(s). Any failure to run, malformed/absent
 * signature, weak digest, or non-pinned signer is a fail-closed INVALID verdict
 * (10.1). Only meaningful on the Windows cert/provisioning host; CI drives the
 * injected `SignatureVerifier` seam instead, so this is never exercised in tests.
 */
export function createManifestSignatureVerifier(
  packageDir: string,
  pinnedThumbprints: string[],
): SignatureVerifier {
  return () => {
    const encoded = Buffer.from(MANIFEST_CMS_VERIFY_PS, 'utf16le').toString(
      'base64',
    );
    const result = spawnSync(
      'powershell',
      [
        '-NoProfile',
        '-NonInteractive',
        '-ExecutionPolicy',
        'Bypass',
        '-EncodedCommand',
        encoded,
      ],
      {
        encoding: 'utf8',
        env: {
          ...process.env,
          PA_PKG_DIR: packageDir,
          PA_PINS: pinnedThumbprints.join(','),
        },
      },
    );
    if (result.error || result.status !== 0) {
      return {
        valid: false,
        detail: `manifest signature verifier failed to run (status ${result.status ?? 'spawn-error'})`,
      };
    }
    const out = (result.stdout ?? '').trim();
    if (out.includes('VERIFY_RESULT=VALID')) {
      return { valid: true };
    }
    const m = out.match(/VERIFY_RESULT=INVALID:(\S+)/);
    return {
      valid: false,
      detail: `manifest signature invalid (${m ? m[1] : 'unknown'})`,
    };
  };
}

// Direct execution entry: `node verify-integrity.js <packageDir>` — used by
// Provision-PrintAgent.ps1. Exits non-zero on any rejection (fail-closed).
if (require.main === module) {
  const packageDir = process.argv[2];
  if (!packageDir || !isAbsolute(packageDir)) {
    process.stderr.write(
      'usage: node verify-integrity.js <absolute-package-dir>\n',
    );
    process.exit(2);
  }
  // VALIDATION-MODE SEAM (PRD-093 GAP-3 §5 / §9.5): when PRINT_AGENT_SKIP_SIGNATURE=1
  // is set EXPLICITLY, the signature is stubbed and ONLY manifest-hash + closed-world
  // integrity are enforced — for pre-cert pipeline validation, NEVER for Gate W-B/E2.
  // Production leaves this env unset → fail-closed CMS manifest-signature verification.
  const skipSignature = process.env.PRINT_AGENT_SKIP_SIGNATURE === '1';
  // Pinned signer SHA-256 thumbprint(s) recorded in SUPPLY-CHAIN-ACCEPTANCE.md
  // (comma-separated supports a current+previous set across cert rotation — 10.11).
  const pinnedThumbprints = (process.env.PRINT_AGENT_SIGNER_THUMBPRINT ?? '')
    .split(',')
    .map((t) => t.trim())
    .filter(Boolean);
  const verifySignature: SignatureVerifier = skipSignature
    ? () => ({
        valid: true,
        detail:
          'signature check stubbed (PRINT_AGENT_SKIP_SIGNATURE=1) — validation mode only, NOT for cert/production',
      })
    : createManifestSignatureVerifier(packageDir, pinnedThumbprints);
  if (skipSignature) {
    // NOTE: stdout, not stderr — a stderr write here is promoted to a terminating
    // error by the caller's `$ErrorActionPreference='Stop'` even on exit 0.
    process.stdout.write(
      'NOTICE: PRINT_AGENT_SKIP_SIGNATURE=1 — signature verification STUBBED (validation mode only, NOT for cert/production)\n',
    );
  }
  const result = loadAndVerifyPackage({
    packageDir,
    verifySignature,
  });
  if (result.ok) {
    process.stdout.write(
      `OK package_version=${result.packageVersion} protocol_version=${result.protocolVersion} files=${result.verifiedFileCount}\n`,
    );
    process.exit(0);
  }
  process.stderr.write(
    `REJECT reason=${result.reason} detail=${result.detail}\n`,
  );
  process.exit(1);
}
