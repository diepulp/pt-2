# Windows print-agent gotchas — symptom → diagnosis → fix

Each entry below is a real defect found by running the PRD-093 scripts on a Windows host
(2026-06, commit `1c4cc28c`). The official runbook does **not** surface these. When a
provisioning/printing step fails, find the matching symptom here first.

All fixes are already applied in the repo's `scripts/print-agent/` (and the bundled
`references/scripts/`). This file explains *why*, so you can diagnose a regression or a fresh host.

---

## GAP-1 — Service account: use the virtual account

**Symptom:** `Provision-PrintAgent.ps1` aborts at the ACL step with
`Exception calling "AddAccessRule" ... Some or all identity references could not be translated`.

**Diagnosis:** `-ServiceAccount` is fed only into `Set-LeastPrivilegeAcl` (the FileSystemAccessRule
principal). The WinSW service identity is hardcoded in `PrintAgentService.psm1` as the **virtual
account** `NT SERVICE\d3lt-print-agent`. The runbook's `.\d3lt-print-agent` resolves to a *local*
account `MACHINE\d3lt-print-agent` that does not exist → `IdentityNotMappedException`.

**Fix:** pass `-ServiceAccount "NT SERVICE\d3lt-print-agent"`. Provision now guards against the
`.\` form and rejects it with a clear message.

**Related (GAP-6 ordering):** the NT SERVICE virtual-account SID is only resolvable **after** the
service is installed (WinSW creates it). So ACLs must be applied **after** `Install-PrintAgentService`,
not before — Provision was reordered accordingly.

---

## GAP-2 — verify-integrity consumes a directory, not the zip

**Symptom:** Provision aborts at step 2 with `REJECT reason=manifest_missing` (or hashes nothing).

**Diagnosis:** `verify-integrity.ts` CLI entry treats argv[2] as an **expanded package directory** —
it reads `<dir>/manifest.json` and hashes member files on disk. Provision originally passed the
`.zip` path and only `Expand-Archive`d afterward, so the verifier saw no `manifest.json`.

**Fix:** Provision expands the package to the install dir **first**, then runs
`verify-integrity.js <installDir>`, then continues. (Expand-then-verify.)

---

## GAP-3 — Authenticode cannot sign a raw .zip (real-cert path blocked)

**Symptom:** signature verdict is always `signature_invalid` even with a valid code-signing cert +
`signtool` installed; `package-agent.ps1 -SigningCertThumbprint ...` fails or produces a package that
`verify-integrity` still rejects.

**Diagnosis:** `package-agent.ps1` builds `signtool sign ... <package.zip>` and `verify-integrity.ts`
runs `signtool verify /pa <package>`. **A ZIP (or a directory) is not an Authenticode subject** —
valid subjects are PE/.cat/.msi/.cab/.ps1. So there is no signed artifact `signtool` can validate.

**Interim fix (validation only):** `Provision-PrintAgent.ps1 -ValidationMode` sets
`PRINT_AGENT_SKIP_SIGNATURE=1`, which stubs the signature check (every file hash is still enforced).
**Never use this for a real Gate W-B / Gate E2 certification.**

**Real fix (proposed, awaiting approval):** sign `manifest.json` with a detached CMS/PKCS-7
signature (`manifest.json.p7s`); the verifier checks the manifest signature + pins the signer to the
recorded authority, then checks file hashes. Since the manifest hashes every file, one signature over
it secures the whole package. Full design: `references/docs/GAP-3-SIGNING-MODEL-AMENDMENT.md`.

---

## GAP-4 — UTF-8 BOM from PowerShell 5.1 breaks JSON.parse

**Symptom:** the service starts then immediately stops; `d3lt-print-agent.err.log` shows
`SyntaxError: Unexpected token '﻿', "﻿{ ... is not valid JSON` at `loadConfig`. Or Provision step 2
fails `manifest_malformed: manifest is not valid JSON`.

**Diagnosis:** Windows PowerShell 5.1 `Set-Content -Encoding UTF8` prepends a **UTF-8 BOM** (U+FEFF).
`JSON.parse` rejects a leading BOM. Two writers are affected: `package-agent.ps1` (manifest.json) and
`Provision-PrintAgent.ps1`'s `New-AgentConfigFile` (agent-config.json).

**Fix:** strip a leading BOM at both readers before `JSON.parse`:
`readFileSync(path,'utf8').replace(/^﻿/, '')` — applied in `verify-integrity.ts` (manifest) and
`agent-service-entry.ts` (`loadConfig`). Reader-side stripping is robust regardless of which writer/PS
version produced the file.

---

## GAP-5 — WinSW service does not inherit the shell's PRINT_AGENT_CONFIG

**Symptom:** service registers and "starts" but is Stopped; err.log:
`PRINT_AGENT_CONFIG env var (path to agent config json) is required`.

**Diagnosis:** Provision set `$env:PRINT_AGENT_CONFIG` in the **provisioning shell**, but the WinSW
service is launched by the Windows SCM in a separate process tree that does **not** inherit that env
var. The WinSW XML had no `<env>` for it.

**Fix:** `New-PrintAgentServiceXml` emits `<env name="PRINT_AGENT_CONFIG" value="...agent-config.json" />`
and `Install-PrintAgentService` forwards the config path. The SCM-launched node process now sees it.

---

## GAP-6 — Health probe races the bind; ACL ordering

**Symptom (a):** Provision throws at the health probe: `Unable to connect to the remote server` even
though the service is fine a second later.
**Symptom (b):** ACL step `IdentityNotMapped` (see GAP-1).

**Diagnosis:** WinSW `start` returns once the process is launched, but node binds `127.0.0.1:9099` a
moment later — an immediate single probe races it. And the virtual-account SID isn't resolvable until
the service exists.

**Fix:** `Invoke-HealthProbe` retries with a short readiness loop (default 10 × 500 ms). ACLs are
applied **after** `Install-PrintAgentService` so the SID resolves.

---

## GAP-7 — Hardened agent requires the /authorize → /print handshake

**Symptom:** posting a job straight to `/print` returns
`{"spoolerOutcome":"rejected","rejectionReason":"auth_rejected: missing_token"}`.

**Diagnosis:** the production Windows agent wires a `JobTokenAuthorizer` (ADR-063 D1–D4), so `/print`
requires a single-use token bound to `(jobKey, printerTargetId)`. The Linux exemplar HTTP client
(`createHttpLoopbackAgentClient`) POSTs `/print` with no auth — fine for the Linux agent (no
authorizer), rejected by the Windows agent.

**Fix:** `createAuthorizingHttpLoopbackAgentClient` (in `loopback-agent.ts`) mints a token via
`POST /authorize` (header `x-agent-credential: <serviceCredential>`, body `{jobKey, printerTargetId}`)
then delegates `/print` with the token injected. `http.ts` selects it when
`LOYALTY_PRINT_AGENT_CREDENTIAL` is set. The service credential is the 64-char hex value in
`C:\ProgramData\d3lt\print-agent\agent-config.json`.

**Manual handshake (to test a live print without the app):**
```powershell
$cred = (Get-Content "C:\ProgramData\d3lt\print-agent\agent-config.json" -Raw | ConvertFrom-Json).serviceCredential
$jobKey = "manual-$(Get-Random)"; $target = "loyalty-receipt-printer"
$auth = Invoke-RestMethod -Method Post "http://127.0.0.1:9099/authorize" -ContentType application/json `
  -Headers @{ "x-agent-credential" = $cred } -Body (@{ jobKey=$jobKey; printerTargetId=$target } | ConvertTo-Json)
Invoke-RestMethod -Method Post "http://127.0.0.1:9099/print" -ContentType application/json -Body (@{
  jobKey=$jobKey; printerTargetId=$target; contentType="application/escpos"
  body="D3LT TEST`nhandshake ok`n"; authToken=$auth.token } | ConvertTo-Json)
# expect: {"spoolerOutcome":"accepted","spoolerJobId":"N"} + a printed receipt
```

---

## PORT GOTCHA — Epson APD registers the queue on the serial port

**Symptom:** the Epson APD wizard finished, a queue `EPSON TM-T88V Receipt` exists, but the Windows
test page fails and `Get-Printer` shows `PrinterStatus: Error, UserIntervention`. A print job sits in
the queue as `Error, Printing, Restarted`.

**Diagnosis:** the APD `PrinterReg` wizard created the queue on **`ESDPRT002`** which maps to **COM4
(serial)**, while the printer is connected over **USB**, which the APD's `TMUSB` controller exposes as
**`ESDPRT001` (USB)**. `Get-PrinterPort` shows: `ESDPRT001 → USB`, `ESDPRT002 → COM4`. The queue points
at the empty serial port.

**Fix:** repoint the queue to the USB port and clear the stuck job:
```powershell
Set-Printer -Name "EPSON TM-T88V Receipt" -PortName "ESDPRT001"
Get-PrintJob -PrinterName "EPSON TM-T88V Receipt" | Remove-PrintJob
```
Status returns to `Normal`. (`scripts/Fix-EpsonQueuePort.ps1` automates the detection + repoint +
optional ESC/POS test print.)

**Also:** the APD wizard can **hang** with the `TMUSB` USB controller + driver staged but the queue
not yet created. In that state `ESDPRT001` + the driver INF (`ea5instmt88v.inf`) already exist, so you
can register the queue yourself rather than waiting on the wizard:
`Add-Printer -Name "EPSON TM-T88V Receipt" -DriverName "EPSON TM-T88V Receipt" -PortName "ESDPRT001"`.

---

## Driver acquisition note

The Epson TM POS series uses the **Advanced Printer Driver (APD)**, **not** the consumer Epson apps in
winget. `APD_513_T88V_EWM.zip` (v5.13E, ~72 MB) downloads from Epson's POS support site behind a
EULA gate — the operator must click through the download; it cannot be fetched headlessly (the old
`epson-biz.com` host closed 2024-06, `setupnavi` returns 403, and the CDN paths are unguessable). Once
downloaded, the install (and everything after) can be driven from PowerShell.
