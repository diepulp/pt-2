<#
.SYNOPSIS
  package-agent.ps1 — build the signed, versioned release package for the D3LT
  loyalty print agent (PRD-093 WS_W4, DEC-WIN-04).

.DESCRIPTION
  Produces ONE signed, versioned ZIP `d3lt-print-agent-<version>.zip` per the
  approved DEC-WIN-04 model: a single signing system with a SHA-256 hash manifest.
  The ZIP contains the Node agent bundle, the native helper (DEC-WIN-01), the
  pinned WinSW wrapper + XML (DEC-WIN-02), the PowerShell scripts/modules, and a
  `manifest.json` listing every file with its SHA-256, `package_version`, and
  `protocol_version`.

  Signing (GAP-3 Option C2, approved 2026-06-25): Authenticode cannot sign a raw
  ZIP, so the named authority signs `manifest.json` -- the anchor that hashes every
  file -- with a DETACHED CMS/PKCS-7 signature `manifest.json.p7s` (one signature
  secures the whole package). The REAL code-signing certificate and the act of
  signing happen on the certification host (Gate W-B); an absent thumbprint means
  "manifest unsigned -- sign on cert host", and this script NEVER fabricates a signature.

  Fail-closed downstream: `verify-integrity.ts` re-verifies the manifest signature
  (signer PINNED to the recorded SHA-256 thumbprint), every manifest hash, AND
  closed-world (no unlisted file) before install (NFR-7, GAP-3 §10). There is NO
  self-update and NO side-loading (DEC-WIN-04) -- distribution is a manual managed
  update via Provision-PrintAgent.ps1.

.NOTES
  PowerShell parser validation + deterministic command construction are asserted by
  __tests__/scripts/print-agent/ps-command-construction.test.ts (pwsh-free CI path).
#>

[CmdletBinding()]
param(
  [Parameter(Mandatory = $true)][string] $StageDir,
  [Parameter(Mandatory = $true)][string] $OutputDir,
  [Parameter(Mandatory = $true)][string] $PackageVersion,
  [Parameter(Mandatory = $true)][int] $ProtocolVersion,
  # Code-signing certificate thumbprint. OMITTED on a build box: the package is
  # produced unsigned and MUST be signed on the certification host (Gate W-B).
  [Parameter(Mandatory = $false)][string] $SigningCertThumbprint
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function New-PackageManifest {
  <#
    Walk $StageDir, compute SHA-256 for every file (excluding manifest.json
    itself), and return the manifest object. Paths are stored package-relative
    with forward slashes so verify-integrity.ts compares them deterministically.
  #>
  [CmdletBinding()]
  param(
    [Parameter(Mandatory = $true)][string] $RootDir,
    [Parameter(Mandatory = $true)][string] $Version,
    [Parameter(Mandatory = $true)][int] $Protocol
  )

  # Exclude the signature artifacts: manifest.json is the signed CONTENT and
  # manifest.json.p7s is its detached signature (GAP-3 C2, security 10.4) — neither
  # is a manifest entry, so the closed-world verifier exempts them too.
  $files = @()
  Get-ChildItem -Path $RootDir -Recurse -File |
    Where-Object { $_.Name -ne 'manifest.json' -and $_.Extension -ne '.p7s' } |
    ForEach-Object {
      $relative = $_.FullName.Substring($RootDir.Length).TrimStart('\', '/').Replace('\', '/')
      $hash = (Get-FileHash -Path $_.FullName -Algorithm SHA256).Hash.ToLower()
      $files += [pscustomobject]@{ path = $relative; sha256 = $hash }
    }

  return [pscustomobject]@{
    package_version  = $Version
    protocol_version = $Protocol
    files            = $files
  }
}

function New-ManifestSignature {
  <#
    GAP-3 Option C2 (Lead Architect + rls-expert approved 2026-06-25). Authenticode/
    signtool CANNOT sign a raw .zip, so the named authority signs `manifest.json`
    -- the integrity anchor that already hashes every file -- with a DETACHED
    CMS/PKCS-7 signature written to `manifest.json.p7s`. One signature over the
    manifest secures the whole package.

    Security constraints realized here:
      - 10.8 exact-bytes: signs the EXACT on-disk manifest bytes (BOM included),
        the same bytes the verifier reads. No JSON re-serialization.
      - 10.9 digest floor: SHA-256 digest.
      - single signing system, fail-closed: executes ONLY on the cert host when a
        real thumbprint resolves to a code-signing cert; never fabricates a signature.
    The verifier PINS the signer's SHA-256 fingerprint (10.10), recorded separately
    in SUPPLY-CHAIN-ACCEPTANCE.md. NOTE: RFC-3161 timestamp tolerance for expired
    certs (10.3) is a documented follow-up; the verifier is fail-closed on expiry.
  #>
  [CmdletBinding()]
  param(
    [Parameter(Mandatory = $true)][string] $ManifestPath,
    # Store thumbprint (SHA-1, the conventional cert-selection id) of the signing cert.
    [Parameter(Mandatory = $true)][string] $Thumbprint
  )
  $normalized = ($Thumbprint -replace '[^0-9A-Fa-f]', '').ToUpper()
  $cert = Get-ChildItem Cert:\CurrentUser\My, Cert:\LocalMachine\My -CodeSigningCert -ErrorAction SilentlyContinue |
    Where-Object { $_.Thumbprint.ToUpper() -eq $normalized } |
    Select-Object -First 1
  if ($null -eq $cert) {
    throw "manifest signing aborted: no code-signing certificate found for thumbprint $Thumbprint (fail-closed, never fabricate a signature)"
  }
  $bytes = [System.IO.File]::ReadAllBytes($ManifestPath)
  $content = New-Object System.Security.Cryptography.Pkcs.ContentInfo(, $bytes)
  # detached = $true: the signature does NOT embed the content.
  $cms = New-Object System.Security.Cryptography.Pkcs.SignedCms($content, $true)
  $signer = New-Object System.Security.Cryptography.Pkcs.CmsSigner($cert)
  $signer.DigestAlgorithm = New-Object System.Security.Cryptography.Oid('2.16.840.1.101.3.4.2.1')
  $cms.ComputeSignature($signer)
  $sigPath = "$ManifestPath.p7s"
  [System.IO.File]::WriteAllBytes($sigPath, $cms.Encode())
  return $sigPath
}

function Invoke-PackageAgent {
  [CmdletBinding()]
  param(
    [Parameter(Mandatory = $true)][string] $Stage,
    [Parameter(Mandatory = $true)][string] $Output,
    [Parameter(Mandatory = $true)][string] $Version,
    [Parameter(Mandatory = $true)][int] $Protocol,
    [Parameter(Mandatory = $false)][string] $Thumbprint
  )

  if (-not (Test-Path -Path $Stage)) {
    throw "stage dir not found: $Stage"
  }
  if (-not (Test-Path -Path $Output)) {
    New-Item -ItemType Directory -Path $Output -Force | Out-Null
  }

  # 1. Manifest (SHA-256 of every file) — the integrity trust anchor (DEC-WIN-04).
  $manifest = New-PackageManifest -RootDir $Stage -Version $Version -Protocol $Protocol
  $manifestPath = Join-Path $Stage 'manifest.json'
  $manifest | ConvertTo-Json -Depth 5 | Set-Content -Path $manifestPath -Encoding UTF8

  # 2. Sign the MANIFEST (GAP-3 C2) — detached CMS -> manifest.json.p7s — BEFORE the
  #    ZIP so the signature ships INSIDE the package. Only when a real thumbprint is
  #    supplied (cert host); otherwise the manifest is emitted UNSIGNED (no .p7s) and
  #    must be signed before acceptance (Gate W-B). Never fabricate a signature.
  $signed = $false
  if ($Thumbprint) {
    $sigPath = New-ManifestSignature -ManifestPath $manifestPath -Thumbprint $Thumbprint
    $signed = (Test-Path -Path $sigPath)
  }
  else {
    Write-Warning 'No signing thumbprint supplied: manifest is UNSIGNED (no manifest.json.p7s). Sign on the certification host (Gate W-B) before acceptance.'
  }

  # 3. One versioned ZIP (includes manifest.json + manifest.json.p7s when signed).
  $packageName = "d3lt-print-agent-$Version.zip"
  $packagePath = Join-Path $Output $packageName
  if (Test-Path -Path $packagePath) {
    Remove-Item -Path $packagePath -Force
  }
  Compress-Archive -Path (Join-Path $Stage '*') -DestinationPath $packagePath

  return [pscustomobject]@{
    PackagePath  = $packagePath
    ManifestPath = $manifestPath
    Version      = $Version
    Signed       = $signed
    FileCount    = $manifest.files.Count
  }
}

# Entry point.
Invoke-PackageAgent -Stage $StageDir -Output $OutputDir -Version $PackageVersion `
  -Protocol $ProtocolVersion -Thumbprint $SigningCertThumbprint
