<#
.SYNOPSIS
  Fix the Epson APD "PORT GOTCHA": the PrinterReg wizard often binds the queue to
  ESDPRT002 (COM4 serial) while the printer is on USB (ESDPRT001), so the test page
  fails. This detects the USB Epson port, repoints the queue to it, clears stuck
  jobs, and (optionally) sends a small ESC/POS test receipt to prove the path.

.NOTES
  ASCII-only (PS 5.1 reads non-BOM UTF-8 .ps1 as ANSI).
  Idempotent: safe to re-run. Read the queue/port state, then correct only if needed.
#>
[CmdletBinding()]
param(
  [string] $PrinterQueue = 'EPSON TM-T88V Receipt',
  # Send a short ESC/POS test receipt after repointing (marks paper + cuts).
  [switch] $TestPrint
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

Write-Output "=== Epson queue port fix ==="

# 1. Show the Epson ports so the USB vs serial mapping is explicit.
$ports = Get-PrinterPort -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'ESDPRT*' }
if (-not $ports) {
  throw "No ESDPRT* ports found. Install the Epson APD driver first (Phase 4) so the TMUSB USB port (ESDPRT001) exists."
}
foreach ($p in $ports) { Write-Output ("  port {0} -> {1}" -f $p.Name, $p.Description) }

# 2. The USB port is the ESDPRT whose Description is 'USB' (typically ESDPRT001).
$usbPort = ($ports | Where-Object { $_.Description -eq 'USB' } | Select-Object -First 1)
if (-not $usbPort) {
  throw "No Epson ESDPRT port with Description 'USB' found. Is the printer connected via USB and the TMUSB controller bound?"
}
Write-Output ("USB Epson port: {0}" -f $usbPort.Name)

# 3. Find the queue.
$printer = Get-Printer -Name $PrinterQueue -ErrorAction SilentlyContinue
if (-not $printer) {
  Write-Output ("Queue '{0}' does not exist. If the APD wizard hung, you can create it:" -f $PrinterQueue)
  Write-Output ("  Add-Printer -Name '{0}' -DriverName 'EPSON TM-T88V Receipt' -PortName '{1}'" -f $PrinterQueue, $usbPort.Name)
  throw "Queue not found."
}
Write-Output ("Queue '{0}' currently on {1} (status {2})" -f $printer.Name, $printer.PortName, $printer.PrinterStatus)

# 4. Repoint if needed.
if ($printer.PortName -ne $usbPort.Name) {
  Write-Output ("Repointing '{0}' from {1} to {2} ..." -f $PrinterQueue, $printer.PortName, $usbPort.Name)
  Set-Printer -Name $PrinterQueue -PortName $usbPort.Name
  Start-Sleep -Seconds 1
} else {
  Write-Output "Queue is already on the USB port; no repoint needed."
}

# 5. Clear any stuck jobs left by the failed serial-port attempts.
$jobs = Get-PrintJob -PrinterName $PrinterQueue -ErrorAction SilentlyContinue
if ($jobs) {
  Write-Output ("Clearing {0} stuck job(s)." -f ($jobs | Measure-Object).Count)
  $jobs | Remove-PrintJob -ErrorAction SilentlyContinue
}

$printer = Get-Printer -Name $PrinterQueue
Write-Output ("Now: {0} on {1} (status {2})" -f $printer.Name, $printer.PortName, $printer.PrinterStatus)

# 6. Optional ESC/POS test receipt straight to the queue (proves the USB path).
if ($TestPrint) {
  Write-Output "Sending ESC/POS test receipt ..."
  $tmp = [System.IO.Path]::GetTempFileName()
  $bytes = New-Object System.Collections.Generic.List[byte]
  $bytes.AddRange([byte[]](0x1B, 0x40))                                   # ESC @ init
  $bytes.AddRange([System.Text.Encoding]::ASCII.GetBytes("D3LT QUEUE PORT FIX`nUSB path OK`n`n"))
  $bytes.AddRange([byte[]](0x0A, 0x0A, 0x0A))                             # feed
  $bytes.AddRange([byte[]](0x1D, 0x56, 0x01))                            # GS V 1 partial cut
  [System.IO.File]::WriteAllBytes($tmp, $bytes.ToArray())
  # Raw spool via the print queue using the OS spooler.
  $job = Start-Job { param($q, $f) Out-Printer -Name $q -InputObject (Get-Content $f) } -ArgumentList $PrinterQueue, $tmp 2>$null
  # Out-Printer rasterizes; for true RAW use the agent's helper. This is a smoke aid only.
  Write-Output "Note: for a true RAW ESC/POS proof, use the agent /authorize -> /print handshake (see gotchas.md GAP-7)."
}

Write-Output "Done. If status is 'Normal', the USB path is correct."
