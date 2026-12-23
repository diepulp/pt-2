---
name: windows-epson-provisioning
description: >-
  Expert workflow for provisioning the Epson TM-T88V loyalty receipt printer and the D3LT
  loopback print agent (Windows Service) on a Windows host, and wiring the PT-2 app to it.
  Use this whenever the task involves the Windows print agent, Provision-PrintAgent.ps1,
  the loyalty receipt printer, "EPSON TM-T88V", the d3lt-print-agent service, the loopback
  print agent on 127.0.0.1:9099, building/signing the print-agent package, installing the
  Epson APD driver, or the windows_spooler print adapter — and especially when something is
  failing: the receipt won't print, the service won't start, the evidence report has a FAILED
  step, /print returns auth_rejected, or a test page goes nowhere. Pull this skill in even when
  the user just says "set up the printer on Windows" or "the agent won't start" without naming
  PRD-093 — it encodes hard-won gotchas the runbook alone does not surface.
---

# Windows Epson Printer Provisioning (D3LT Loyalty Print Agent)

This skill captures a **proven end-to-end workflow** for standing up the PRD-093 Windows loyalty
print path: a locally-attached **Epson TM-T88V** (USB `04b8:0202`) fronted by the **D3LT loopback
print agent** (a WinSW-hosted Node service bound to `127.0.0.1:9099`), with the PT-2 Next.js app
wired to the `windows_spooler` adapter.

The governed scripts live in `scripts/print-agent/` in the repo (copies bundled under
`references/scripts/`). The official runbook is `references/docs/WINDOWS-DEPLOYMENT-RUNBOOK.md`.
**The runbook is necessary but not sufficient** — it omits several defects that only surface when
you actually run the scripts on Windows. Those are captured in `references/gotchas.md` and
summarized below. Read `references/gotchas.md` before debugging any failure.

## Environment preconditions (check first, every time)

- **Use native PowerShell, not desktop-commander.** The `desktop-commander` MCP is frequently
  `Failed to connect`; the `PowerShell` tool (Windows PowerShell 5.1) is the reliable CLI path.
- **Windows PowerShell 5.1 reads non-BOM UTF-8 `.ps1` as ANSI.** Keep any `.ps1` you author
  ASCII-only — a literal em-dash (`—`) inside a double-quoted string corrupts tokenization. Use `--`.
- **PS 5.1 `Set-Content -Encoding UTF8` writes a UTF-8 BOM** that breaks `JSON.parse` downstream
  (this is GAP-4 — see gotchas).
- Run elevated (local admin) for service install. Confirm: `whoami /groups` or the readiness audit.

## Run the preflight audit first

`scripts/Preflight-PrintAgentReadiness.ps1` checks every prerequisite in one shot (admin, node,
WinSW binary + hash, the TM-T88V device state, signing cert, MSVC/vswhere, the existing service,
port 9099, the Epson queue). Run it before anything else and resolve every ❌ it reports:

```powershell
.\.claude\skills\windows-epson-provisioning\scripts\Preflight-PrintAgentReadiness.ps1
```

## The workflow (6 phases)

Paths below assume repo root `C:\Users\diepu\MyProjects\pt-2` and a scratch `RepoRoot` you choose
for build artifacts. Adjust to the actual host.

### Phase 1 — Readiness audit
Run the preflight script. The TM-T88V can be in `CM_PROB_FAILED_INSTALL` (no driver yet) — that's
expected before Phase 4. You need: admin ✅, node ✅, `vendor\WinSW-x64.exe` ✅. MSVC + signing cert
are only needed for a real cert build (Phases 2 / Gate W-B).

### Phase 2 — Build + package the agent
Only needed if you don't already have a `dist\d3lt-print-agent-<ver>.zip`.
1. **Pin WinSW** (or reuse the existing `vendor\WinSW-x64.exe`): `Resolve-WinSwPin.ps1 -Version v2.12.0 -OutputDir .\vendor` prints the SHA-256 to feed the build. If the binary is already present, just compute `(Get-FileHash vendor\WinSW-x64.exe -Algorithm SHA256).Hash.ToLower()`.
2. **Install VS Build Tools** (MSVC v143 + Win SDK) if `vswhere` finds nothing:
   `winget install --id Microsoft.VisualStudio.2022.BuildTools --override "--quiet --wait --add Microsoft.VisualStudio.Workload.VCTools --includeRecommended" --accept-package-agreements --accept-source-agreements` (multi-GB; run in background).
3. **Build the stage** (compiles the native helper via MSBuild — put MSBuild on PATH first):
   ```powershell
   $env:PATH = "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin;" + $env:PATH
   .\scripts\print-agent\Build-PrintAgent.ps1 -StageDir .\stage `
     -WinSwSourcePath .\vendor\WinSW-x64.exe -WinSwExpectedSha256 <hash> `
     -Configuration Release -Platform x64 -NodePath node
   ```
   (`Build-PrintAgent.ps1` runs msbuild on `services/loyalty/printing/agent/native/winspool-print-helper.vcxproj` + esbuild bundle + pinned WinSW + operator scripts.)
4. **Package** (unsigned for validation): `.\scripts\print-agent\package-agent.ps1 -StageDir .\stage -OutputDir .\dist -PackageVersion 0.93.0 -ProtocolVersion 1`.
   - Signing note: omit `-SigningCertThumbprint` for validation. For a signed package, pass the thumbprint: the script signs `manifest.json` with a detached CMS signature (the GAP-3 fix). Production certification is a separate gate (W-B / E2) and still needs a real certificate — see `references/docs/GAP-3-SIGNING-MODEL-AMENDMENT.md`.

### Phase 3 — Provision (Gate W-A)
```powershell
.\scripts\print-agent\Provision-PrintAgent.ps1 `
  -PrinterQueue   "EPSON TM-T88V Receipt" `
  -ServiceAccount "NT SERVICE\d3lt-print-agent" `
  -ConfigPath     "C:\ProgramData\d3lt\print-agent" `
  -PackagePath    ".\dist\d3lt-print-agent-0.93.0.zip" `
  -Port 9099 -PrinterTargetId "loyalty-receipt-printer" `
  -ValidationMode
```
- **`-ServiceAccount` MUST be `NT SERVICE\d3lt-print-agent`** (GAP-1). The runbook's `.\d3lt-print-agent` is a nonexistent local account and aborts at the ACL step.
- **`-ValidationMode`** stubs the package signature (manifest hashes still enforced) so an unsigned package passes — for non-certification runs only (GAP-3).
- `-PrinterQueue` must equal the real queue name from Phase 4. If you provision before the driver exists, step 9 (queue) reports FAIL but provisioning still completes; re-run after the queue exists (re-runs are idempotent).
- Output: `provisioning-evidence-report.{json,md}` under `-ConfigPath`. Target **ALL PASS (13/13)**.

### Phase 4 — Epson driver + queue (human-gated download)
The TM-T88V needs Epson's **Advanced Printer Driver (APD)** — it is **not in winget**, and the
download is **EULA-gated**, so the operator must download `APD_513_T88V_EWM.zip` from Epson's POS
support site and run the installer. After install:
- The device binds the **`EPSON USB Controller for TM/BA/EU Printers` (`TMUSB`)** and an Epson port
  **`ESDPRT001` (USB)** appears; the driver `EPSON TM-T88V Receipt` (INF `ea5instmt88v.inf`) is staged.
- **PORT GOTCHA (most common failure):** the APD `PrinterReg` wizard often registers the queue on
  **`ESDPRT002` (= COM4, serial)** while the printer is on **USB (`ESDPRT001`)** → status
  `Error, UserIntervention`, test page fails. **Fix:** `scripts\Fix-EpsonQueuePort.ps1` (or
  `Set-Printer -Name "EPSON TM-T88V Receipt" -PortName "ESDPRT001"`), then clear any stuck job.
- The wizard can also hang with the driver/USB layer installed but the queue not yet created — you
  can register the queue yourself once `ESDPRT001` + the driver are present.

Confirm a real print path before wiring the app:
```powershell
.\.claude\skills\windows-epson-provisioning\scripts\Fix-EpsonQueuePort.ps1 -TestPrint
```

### Phase 5 — Wire the PT-2 app to the agent
Add to `.env.local` (gitignored, host-local). The adapter is **config-driven** (`http.ts`):
```
LOYALTY_PRINT_ADAPTER=windows_spooler
LOYALTY_PRINT_AGENT_URL=http://127.0.0.1:9099
LOYALTY_PRINT_TARGET_ID=loyalty-receipt-printer     # MUST match the agent queueMap key
LOYALTY_PRINT_AGENT_CREDENTIAL=<serviceCredential from agent-config.json>
```
- `LOYALTY_PRINT_TARGET_ID` must equal the agent's `queueMap` key (from `Provision -PrinterTargetId`,
  default `loyalty-receipt-printer` → resolves to the real queue server-side).
- **The credential is required (GAP-7):** the hardened Windows agent enforces the ADR-063
  `/authorize → /print` token handshake; a bare `/print` is rejected `auth_rejected: missing_token`.
  Setting `LOYALTY_PRINT_AGENT_CREDENTIAL` makes the app use the authorizing HTTP client.

### Phase 6 — Verify
- Evidence report: `Get-Content C:\ProgramData\d3lt\print-agent\provisioning-evidence-report.md` → ALL PASS.
- Service: `Get-Service d3lt-print-agent` → Running / Automatic.
- Loopback-only: `Get-NetTCPConnection -LocalPort 9099 -State Listen` → LocalAddress `127.0.0.1` only.
- Health: `Invoke-RestMethod http://127.0.0.1:9099/health` → `{ ok = True }`.
- Live print (the real proof — authorize then print): see the handshake snippet in `references/gotchas.md` (GAP-7), or drive the app route `POST /api/v1/loyalty/printing` (role pit_boss/admin).

## Critical gotchas (the expert value)

Each was a real defect found by running the scripts; full symptoms + fixes are in
`references/gotchas.md`. Read it before debugging.

| # | Symptom | Root cause → fix |
|---|---------|------------------|
| GAP-1 | Provision aborts at ACL: `IdentityNotMapped` | `-ServiceAccount .\d3lt-print-agent` is a nonexistent local account → use `NT SERVICE\d3lt-print-agent` |
| GAP-2 | verify-integrity `manifest_missing` | it consumes the **expanded dir**, not the `.zip` → expand before verify |
| GAP-3 | signature always `signature_invalid`, even with a cert | Authenticode can't sign a `.zip` → fixed by signing the manifest instead; rebuild the package with the current `package-agent.ps1`. Unsigned packages still need `-ValidationMode` |
| GAP-4 | service crashes: `Unexpected token '﻿'` / `not valid JSON` | PS 5.1 `Set-Content -Encoding UTF8` BOM breaks `JSON.parse` → strip leading BOM at readers |
| GAP-5 | service starts then stops; `PRINT_AGENT_CONFIG ... required` | SCM service doesn't inherit the shell env → inject via WinSW `<env>` element |
| GAP-6 | health probe fails right after start; ACL `IdentityNotMapped` | bind races `start` → readiness retry; apply ACLs **after** service install (virtual-account SID) |
| GAP-7 | `/print` → `auth_rejected: missing_token` | hardened agent needs `/authorize → /print` → authorizing client + service credential |
| PORT | test page fails; queue status `Error` | APD registered queue on `ESDPRT002` (serial) not `ESDPRT001` (USB) → `Set-Printer -PortName ESDPRT001` |

## Reference map

- `references/gotchas.md` — deep-dive on every gotcha (symptom → diagnosis → exact fix + code refs). **Read first when debugging.**
- `references/scripts/` — the actual governed print-agent scripts (Provision, build, package, verify, service module, agent entry, etc.).
- `references/docs/WINDOWS-DEPLOYMENT-RUNBOOK.md` — the official runbook (treat as a map, not gospel).
- `references/docs/PRD-093-WINDOWS-CERTIFICATION-DECISION-LEDGER.md` — DEC-WIN-01..04 (the binding decisions; don't re-inflate dropped mechanisms).
- `references/docs/GATE-E2-CERTIFICATION-CHECKLIST.md` — the real-device certification gate (physical Y/N rows + machine cases).
- `references/docs/PROVISIONING-EVIDENCE-REPORT-TEMPLATE.md` — the 13-step evidence report shape.
- `references/docs/GAP-3-SIGNING-MODEL-AMENDMENT.md` — the implemented signing model (sign the manifest, not the zip) and its open follow-ups.
- `references/docs/SUPPLY-CHAIN-ACCEPTANCE-TEMPLATE.md` — where the WinSW pin + signer authority are recorded.

## Scope discipline

This path is for **one locally-attached TM-T88V, one loopback agent, one operator, no LAN exposure**.
Anything beyond that (fleet, remote printing, multi-tenant host) is a FIB-H §L amendment — stop and
escalate, don't expand the threat model. Vocabulary stays `requested|submitted|failed|unknown`; never
introduce `printed`/`acknowledged`/`device` failure domains, and never add a `window.print()` browser
fallback (INV-2 / INV-5). The PRD-095 iframe print pilot is a separate transport and does not lift this rule.
