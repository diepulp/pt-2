<#
.SYNOPSIS
  Preflight readiness audit for the D3LT Windows loyalty print agent (PRD-093).
  Reports PASS/FAIL for every prerequisite so you resolve blockers before building
  or provisioning. Read-only: makes no changes.

.NOTES
  ASCII-only on purpose: Windows PowerShell 5.1 mis-reads non-BOM UTF-8 .ps1 as ANSI.
  Run from the repo root (so vendor/ resolves), or pass -RepoRoot.
#>
[CmdletBinding()]
param(
  [string] $RepoRoot = (Get-Location).Path,
  [string] $ConfigPath = 'C:\ProgramData\d3lt\print-agent',
  [int]    $Port = 9099,
  [string] $PrinterQueue = 'EPSON TM-T88V Receipt',
  [string] $UsbDeviceId = 'USB\VID_04B8&PID_0202'
)

function Line($label, $ok, $detail) {
  $mark = if ($ok) { '[PASS]' } else { '[FAIL]' }
  Write-Output ("{0} {1,-34} {2}" -f $mark, $label, $detail)
}

Write-Output "=== D3LT print-agent readiness audit ==="
Write-Output ("RepoRoot: {0}" -f $RepoRoot)
Write-Output ""

# Admin
$admin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
Line 'Local administrator' $admin (whoami)

# Node
$node = (Get-Command node -ErrorAction SilentlyContinue)
Line 'Node.js present' ([bool]$node) $(if ($node) { (& node --version) } else { 'node not found' })

# WinSW vendor binary + hash
$winsw = Join-Path $RepoRoot 'vendor\WinSW-x64.exe'
if (Test-Path $winsw) {
  $hash = (Get-FileHash $winsw -Algorithm SHA256).Hash.ToLower()
  Line 'WinSW vendor binary' $true "$winsw"
  Line 'WinSW SHA-256 (pin)' $true $hash
} else {
  Line 'WinSW vendor binary' $false "missing: $winsw (run Resolve-WinSwPin.ps1)"
}

# Build toolchain (MSVC v143 via vswhere) - only needed for a real native-helper build
$vswhere = "${env:ProgramFiles(x86)}\Microsoft Visual Studio\Installer\vswhere.exe"
if (Test-Path $vswhere) {
  $vc = & $vswhere -latest -products * -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath 2>$null
  Line 'VS Build Tools (MSVC v143)' ([bool]$vc) $(if ($vc) { $vc } else { 'VC.Tools not installed (needed only for cert build)' })
} else {
  Line 'VS Build Tools (MSVC v143)' $false 'vswhere not found (needed only for cert build)'
}

# signtool (Windows SDK) - only needed for a real signed build
$signtool = (Get-Command signtool -ErrorAction SilentlyContinue)
Line 'signtool (Win SDK)' ([bool]$signtool) $(if ($signtool) { $signtool.Source } else { 'absent (cert build only; GAP-3 caveat applies)' })

# Code-signing cert - only needed for a real signed build
$cert = Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert -ErrorAction SilentlyContinue | Select-Object -First 1
Line 'Code-signing certificate' ([bool]$cert) $(if ($cert) { $cert.Thumbprint } else { 'none (cert build only)' })

# TM-T88V device
$dev = Get-PnpDevice -ErrorAction SilentlyContinue | Where-Object { $_.InstanceId -like "$UsbDeviceId*" } | Select-Object -First 1
if ($dev) {
  $okDev = ($dev.Status -eq 'OK')
  Line 'TM-T88V USB device' $okDev ("{0} / {1} / Problem={2}" -f $dev.FriendlyName, $dev.Status, $dev.Problem)
  if (-not $okDev) { Write-Output '       -> CM_PROB_FAILED_INSTALL is expected before the Epson APD driver is installed (Phase 4).' }
} else {
  Line 'TM-T88V USB device' $false "no device matching $UsbDeviceId (printer unplugged?)"
}

# Epson ports
$ports = Get-PrinterPort -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'ESDPRT*' }
if ($ports) {
  foreach ($p in $ports) { Write-Output ("       port {0} -> {1}" -f $p.Name, $p.Description) }
}

# Printer queue
$printer = Get-Printer -Name $PrinterQueue -ErrorAction SilentlyContinue
if ($printer) {
  $usb = ($printer.PortName -eq 'ESDPRT001')
  Line 'Printer queue' $true ("{0} on {1} ({2})" -f $printer.Name, $printer.PortName, $printer.PrinterStatus)
  if (-not $usb) { Write-Output "       -> queue is NOT on ESDPRT001 (USB). PORT GOTCHA: run Fix-EpsonQueuePort.ps1." }
} else {
  Line 'Printer queue' $false "no queue '$PrinterQueue' (install Epson APD, Phase 4)"
}

# Existing service
$svc = Get-Service -Name 'd3lt-print-agent' -ErrorAction SilentlyContinue
if ($svc) { Line 'd3lt-print-agent service' ($svc.Status -eq 'Running') ("{0} / {1}" -f $svc.Status, $svc.StartType) }
else { Line 'd3lt-print-agent service' $false 'not installed (run Provision-PrintAgent.ps1)' }

# Port bind
$conn = Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if ($conn) {
  $loopbackOnly = -not ($conn | Where-Object { $_.LocalAddress -ne '127.0.0.1' -and $_.LocalAddress -ne '::1' })
  Line "Agent port $Port listener" $loopbackOnly (($conn | ForEach-Object { $_.LocalAddress }) -join ', ')
  if (-not $loopbackOnly) { Write-Output '       -> NON-loopback bind detected. This violates the loopback-only invariant (D1).' }
} else {
  Line "Agent port $Port listener" $false 'nothing listening (service not started?)'
}

# Health
try {
  $h = Invoke-RestMethod "http://127.0.0.1:$Port/health" -TimeoutSec 3
  Line '/health' ([bool]$h.ok) (($h | ConvertTo-Json -Compress))
} catch {
  Line '/health' $false $_.Exception.Message
}

# Config + credential presence
$cfgFile = Join-Path $ConfigPath 'agent-config.json'
if (Test-Path $cfgFile) {
  try {
    $cfg = Get-Content $cfgFile -Raw | ConvertFrom-Json
    $hasCred = [bool]$cfg.serviceCredential
    Line 'agent-config.json' $true ("queueMap=" + (($cfg.queueMap.PSObject.Properties | ForEach-Object { $_.Name }) -join ','))
    Line 'serviceCredential present' $hasCred $(if ($hasCred) { "len=$($cfg.serviceCredential.Length) (set LOYALTY_PRINT_AGENT_CREDENTIAL)" } else { 'missing' })
  } catch { Line 'agent-config.json' $false "unparseable: $($_.Exception.Message)" }
} else {
  Line 'agent-config.json' $false "absent: $cfgFile (provision first)"
}

Write-Output ""
Write-Output "Next: resolve every [FAIL] above. See SKILL.md (phases) and references/gotchas.md."
