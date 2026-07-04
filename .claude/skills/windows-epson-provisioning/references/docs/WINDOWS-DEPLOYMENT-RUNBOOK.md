ChatGPT

WINDOWS-DEPLOYMENT-RUNBOOK.md
File
refer to the guide as I will have questions. The first one is where to put the \vendor, as it defaults to current dir. Where does it belong on windows

Put vendor inside the checked-out repository, alongside the release scripts—not in C:\Program Files, ProgramData, or a global user folder.

For example:

C:\src\d3lt\
├─ Resolve-WinSwPin.ps1
├─ Invoke-PrintAgentRelease.ps1
├─ vendor\
│  └─ WinSW-x64.exe
├─ stage\
└─ dist\

Run the command from that repository directory:

cd C:\src\d3lt

.\Resolve-WinSwPin.ps1 `
  -Version "v2.12.0" `
  -OutputDir ".\vendor"

Then this release argument resolves correctly:

-WinSwSourcePath ".\vendor\WinSW-x64.exe"

Here, .\vendor means:

C:\src\d3lt\vendor

The runbook treats vendor as a build-time, supply-chain-pinned dependency directory. It is not the production installation directory. The packaged agent is later installed under:

C:\ProgramData\d3lt\print-agent

during provisioning.

One practical improvement is to use absolute paths during the certification run, eliminating ambiguity about the current directory:

$RepoRoot = "C:\src\d3lt"

.\Resolve-WinSwPin.ps1 `
  -Version "v2.12.0" `
  -OutputDir "$RepoRoot\vendor"

Then:

-WinSwSourcePath "$RepoRoot\vendor\WinSW-x64.exe"


for the step 1b, where should I put \stage and other dir, also the repo root?

Keep all Step 1b working directories under the repository root:

C:\src\d3lt\
├─ Resolve-WinSwPin.ps1
├─ Invoke-PrintAgentRelease.ps1
├─ vendor\
│  └─ WinSW-x64.exe
├─ stage\
├─ dist\
└─ ...

So:

$RepoRoot = "C:\src\d3lt"

cd $RepoRoot

.\Invoke-PrintAgentRelease.ps1 `
  -StageDir "$RepoRoot\stage" `
  -OutputDir "$RepoRoot\dist" `
  -PackageVersion "0.93.0" `
  -ProtocolVersion 1 `
  -WinSwSourcePath "$RepoRoot\vendor\WinSW-x64.exe" `
  -WinSwExpectedSha256 "<sha256>" `
  -SigningCertThumbprint "<thumbprint>"

The roles are:

    repo root — the checked-out d3lt repository, for example C:\src\d3lt

    vendor — pinned third-party build dependency

    stage — temporary assembled package contents before ZIP creation

    dist — final release artifacts, including the ZIP and manifest

stage and dist are build directories, not production installation directories. The production host later installs the signed package into:

C:\ProgramData\d3lt\print-agent

You do not need to create stage or dist elsewhere unless the script requires a clean external build workspace. The runbook’s relative paths assume they are siblings under the current repository directory.

service account 
Library
/WINDOWS-DEPLOYMENT-RUNBOOK
Windows Deployment Runbook — Loyalty Print Agent (PRD-093)

Source of truth: commit c54c04e1 (PR #61, squash-merged to main 2026-06-24).
Primary doc: docs/00-vision/epson/prd-093/PRD-093-WINDOWS-CERTIFICATION-PLAYBOOK.md
The core idea

You do not run dozens of manual steps. The pipeline delivered two governed PowerShell commands that automate everything machine-verifiable. Your job is to (1) supply inputs, (2) physically confirm the printer behaves, and (3) sign the gates. Production rollout stays blocked behind the flag WINDOWS_CERTIFICATION_REQUIRED (ADR-062 D8) until the Gate E2 evidence report is signed.

Target hardware: one Windows production workstation + one locally-attached Epson TM-T88V (M244A), USB 04b8:0202. Loopback-only, single operator, no LAN exposure. Anything beyond that scope is a FIB-H §L amendment — stop and escalate.
The gate sequence
Gate	What it proves	Doc / artifact
Gate 0	The 4 decisions (DEC-WIN-01..04) are resolved & approved	Decision Ledger — ✅ already APPROVED 2026-06-22
Build/release	Signed package produced on the cert host	Invoke-PrintAgentRelease.ps1
WS_WIN_SMOKE	Bundle loads on Windows (no printing)	WINDOWS-ARTIFACT-SMOKE-CHECKLIST.md
Gate W-A / Provisioning	Agent installed, service running, loopback-only	Provision-PrintAgent.ps1
Gate W-C / E2	Real device prints correctly	Invoke-GateE2Certification.ps1 + checklist
Step 0 — Gather inputs & confirm Gate 0 (decisions already approved)

The four decisions are already signed off (Lead Architect, 2026-06-22), so you don't re-decide them. You just supply the concrete values they reference:
You must supply	Detail	How to get it
Printer physically installed	Epson TM-T88V (M244A), USB	Get-Printer
Service account (least-priv)	The ledger mandates virtual account NT SERVICE\d3lt-print-agent	created at provision time
Signing certificate	From your named code-signing authority	Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert
Deployment owner name	recorded in ledger	—
Firewall + credential policy approval	you approve by running	DEC-WIN-03
Local admin rights	needed for service install	whoami /groups

Then fill these supporting artifacts as you go: SUPPLY-CHAIN-ACCEPTANCE.md (from template), LOCALHOST-SECURITY-REVIEW.md (requires the mandatory rls-expert review).
Step 1 — Build & sign the package (on a Windows build box)

Requires MSVC v143 + Windows SDK + Node.

1a. Pin WinSW once (supply-chain anchor — never use "latest"):

.\Resolve-WinSwPin.ps1 -Version "v2.12.0" -OutputDir ".\vendor"
# prints the WinSW path + SHA-256 to feed below

1b. Build + package in one command:

.\Invoke-PrintAgentRelease.ps1 `
  -StageDir            ".\stage" `
  -OutputDir           ".\dist" `
  -PackageVersion      "0.93.0" `
  -ProtocolVersion     1 `
  -WinSwSourcePath     ".\vendor\WinSW-x64.exe" `
  -WinSwExpectedSha256 "<sha256 from Resolve-WinSwPin>" `
  -SigningCertThumbprint "<thumbprint>"   # OMIT on build box → unsigned; sign on the cert host

Output: dist\d3lt-print-agent-0.93.0.zip + manifest.json.

    Fail-closed: a WinSW hash mismatch, unconfigured pin, failed msbuild, or missing bundle aborts the build. The command never fabricates a signature. If you build unsigned, you must sign on the cert host before provisioning (this is Gate W-B).

Step 2 — Smoke test loadability (optional but recommended, no printer)

Per WINDOWS-ARTIFACT-SMOKE-CHECKLIST.md — proves the artifact is alive before the hardware session. This repo has no Windows CI runner, so run by hand:

npm ci
node -e "require('<stage>/agent-service-entry.js')"        # CJS bundle loads
node <stage>/agent-service-entry.js                        # with PRINT_AGENT_CONFIG set
curl http://127.0.0.1:9099/health                          # → 200
node <stage>/verify-integrity.js <pkgDir>                  # → OK …

Real printer output is not exercised here.
Step 3 — Provision (governed command #1) — Gate W-A

On the production host (local admin), with the signed package present:

.\Provision-PrintAgent.ps1 `
  -PrinterQueue   "EPSON TM-T88V" `
  -ServiceAccount ".\d3lt-print-agent" `
  -ConfigPath     "C:\ProgramData\d3lt\print-agent" `
  -PackagePath    ".\d3lt-print-agent.zip"
# optional: -Port 9099  -PrinterTargetId 'loyalty-receipt-printer'

The script runs this fail-closed, ordered sequence and writes provisioning-evidence-report.{json,md} under -ConfigPath:

    Validate prerequisites (OS, Node, native deps, admin)

    Verify package signature + manifest SHA-256 — tamper/expiry/unsigned → ABORT

    Install files → -ConfigPath

    Apply least-privilege ACLs to the service account

    Install Windows Service via WinSW (StartType=Automatic, DependOnService=Spooler)

    Configure startup + restart-on-failure recovery

    Generate agent config (opaque printerTargetId → real queue map, server-side only)

    Bind loopback 127.0.0.1 only

    Validate printer queue exists/reachable

    Start service

    Probe /health (200) + /diagnostics (protocol-compatible, native module loaded)

    Auth checks (valid token accepted; missing/invalid rejected)

    Verify NO LAN listener (no 0.0.0.0/host-IP bind, no inbound firewall allow)

    Emit evidence report

    If any step fails, the script stops and writes the failure — do not hand-patch. Correct the input and re-run; re-runs are idempotent (verify → stop → swap → reinstall → restart).

Sign-off: ▢ report shows all steps PASS · administrator ___ · date ___
Step 4 — Certify (governed command #2) — Gate W-C / E2

With the real Epson connected and loaded with paper:

.\Invoke-GateE2Certification.ps1 `
  -ConfigPath  "C:\ProgramData\d3lt\print-agent" `
  -PackagePath ".\d3lt-print-agent.zip"
# add -NonInteractive only on a runner; the physical rows still need a human

Automated: transport tests, auth + replay + expired-token rejection (each rejected before spooler submission — no duplicate job), reboot-survival, package signature re-verify, log collection → writes gate-e2-evidence-report.{json,md}.

Then it pauses for your physical Y/N confirmation — watch the printer:

Did exactly one receipt print?                  [Y/N]
Was the content legible?                         [Y/N]
Did the cutter operate correctly (feed + cut)?  [Y/N]
Was any duplicate paper output emitted?          [Y/N]   ← expected N; a Y is a FAILURE

The full 12-case distinguishability matrix (offline rejection, custody, unknown mapping, reprint lineage, reboot recovery, testPrint() writing zero print_attempt rows, loopback-only, audit contract identical to Linux) is in GATE-E2-CERTIFICATION-CHECKLIST.md — the script drives the machine cases; you confirm the physical ones.
Step 5 — Lift the rollout block

Production is authorized only when every row in the Rollout Decision Record is signed and Gate E2 is certified:

    ▢ E2 evidence report — all automated checks PASS

    ▢ all physical confirmations = expected (one receipt, legible, cut OK, no duplicate)

    ▢ Gate E2 certified by ___ / role ___ / date ___

    ▢ WINDOWS_CERTIFICATION_REQUIRED lifted — record where/how

Critical guardrails (don't trip these)

    No browser fallback, ever (INV-5). After rollback or failure, confirm no window.print() dialog appears on the loyalty surface.

    submitted ≠ printed. Vocabulary is locked to requested|submitted|failed|unknown. printed/acknowledged/completed/PrinterFault/failure_domain=device are forbidden in DTOs/UI/schema (INV-2).

    Duplicate barrier = durable jobKey dedup, not the token. The token only gates authorization.

    No self-update / side-loading (DEC-WIN-04). Updates = fetch new signed package → re-run Provision-PrintAgent.ps1. Rollback = rollback-agent.ps1 (restores pinned previous version, hash-verified).

    GATE-HW-2 (Linux/CUPS) is closed and is NOT a substitute — Gate E2 is the authoritative Windows real-device gate. You do not repeat the Linux test.

Status reminder (from prior sessions)

The Linux pipeline is code-complete and artifacts-ready, but real-device signing, provisioning, and Gate E2 remain operator-gated on the Windows cert host, and a pwsh parser validation is still pending. The PowerShell scripts ship with Linux-side *-command-construction.test.ts tests that assert command shape pwsh-free, but actual execution happens only on the Windows host.
