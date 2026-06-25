# PRD-093 — GAP-3 Signing-Model Amendment (amends DEC-WIN-04)

**Type:** FIB-H §L amendment to **DEC-WIN-04** (packaging / signing). The signing *mechanism* is a DEC-WIN-04 contract, so this is an architecture decision, not an EXEC patch (Decision Ledger line 136).

**Status:** ☑ APPROVED (architecture) by Lead Architect 2026-06-25 — **conditional on the binding implementation constraints in §9 and the still-required mandatory rls-expert security consult before any code lands.** **Not yet implemented.**

**Raised by:** live Windows provisioning run, 2026-06-25 (commit `1c4cc28c`, branch `epson-win-dep`).

**Affected artifacts:** `scripts/print-agent/package-agent.ps1`, `scripts/print-agent/verify-integrity.ts`, `docs/.../SUPPLY-CHAIN-ACCEPTANCE*.md`, Decision Ledger DEC-WIN-04 "Integrity verification" row.

---

## 1. Defect

DEC-WIN-04 selected `signed_versioned_ZIP_with_hash_manifest` and specified:

> "the release package is signed; `verify-integrity.ts` verifies the package signature, then recomputes and compares SHA-256 of every file against the manifest."

The **as-built mechanism cannot satisfy this with a real certificate**, because **Authenticode / `signtool` cannot sign a raw `.zip` (nor a directory).** Authenticode embeds the signature inside the subject file's format; valid subjects are PE (`.exe`/`.dll`/`.sys`), `.cat`, `.msi`/`.msix`/`.appx`, `.cab`, `.ps1`/`.psm1`, and a few others — **a ZIP container is not among them.**

Evidence in the shipped code:

- `package-agent.ps1` → `New-SignToolCommand` builds `signtool sign /sha1 <thumb> /fd SHA256 /tr <ts> /td SHA256 <packagePath>` where `<packagePath>` is `d3lt-print-agent-<version>.zip`. `signtool sign` rejects a `.zip` subject ("SignerSign() failed … is not a valid file format").
- `verify-integrity.ts` → `createSigntoolVerifier(packagePath)` runs `signtool verify /pa <packagePath>`. The argument is the package **directory** (after the GAP-2 fix) or the `.zip` (per the runbook) — **neither is an Authenticode subject**, so the verdict is always `signature_invalid` and the package is rejected.

### Consequence

- The **real-certificate path is inoperable.** With a genuine code-signing cert + `signtool` installed, provisioning still aborts at the signature step. There is currently **no** input that makes the fail-closed signature gate pass legitimately.
- The only way the pipeline runs today is the GAP-3 **interim seam** added in `1c4cc28c`: `Provision-PrintAgent.ps1 -ValidationMode` / `PRINT_AGENT_SKIP_SIGNATURE=1`, which **stubs** the signature (manifest hashes still enforced). That is explicitly **validation-only and NOT certifiable** — a real Gate W-B / Gate E2 sign-off cannot use it.
- Net: **Gate W-B (signing) and the signed-artifact half of Gate E2 are blocked** until the signing subject is corrected.

This does **not** weaken any in-scope invariant today (the interim run is loopback-only, single operator, and still enforces every manifest hash); it blocks the *certification* artifact, not the runtime safety posture.

---

## 2. Constraint: what the fix must preserve (DEC-WIN-04 invariants)

The amendment must **not** re-inflate or cross any DEC-WIN-04 / Gate-0 invariant:

- **Single signing system, fail-closed** — exactly one signature operation; any invalid/absent signature or hash mismatch → abort. **No** dual independent signing system, **no** miniature PKI.
- **SHA-256 manifest stays the file-integrity anchor** — every file's hash is recomputed and compared.
- **One versioned ZIP transport**, **no self-update / side-loading**, **pinned hash-verified rollback** unchanged.
- Signer remains the single **named signing authority** recorded in `SUPPLY-CHAIN-ACCEPTANCE.md`.
- No change to lifecycle vocabulary, audit schema, printer family, browser fallback, or network scope.

---

## 3. Options considered

| # | Approach | Verdict |
|---|----------|---------|
| **A** | Keep signing the `.zip`. | **Impossible.** Not an Authenticode subject. Rejected. |
| **B** | Sign only the inner PE binaries (`winspool-print-helper.exe`, the WinSW exe). | **Insufficient alone.** PEs would be trusted, but the Node bundle + PowerShell scripts + `manifest.json` are not PEs — a tampered `agent-service-entry.js` with a matching manifest hash would still verify. Does not protect the whole package with one anchor. |
| **C1** | Sign a **security catalog (`.cat`)** that hashes `manifest.json`; verify with `signtool verify`. | **Viable, Authenticode-literal.** Keeps `signtool` on both ends. Cost: catalog authoring (CDF → `MakeCat`) adds build tooling + moving parts. |
| **C2** | Sign **`manifest.json`** with a **detached CMS / PKCS#7 signature** (`manifest.json.p7s`) using the code-signing cert; verify the detached signature + signer identity, then the file hashes. | **RECOMMENDED.** Minimal change, keeps the ZIP transport, reuses the existing injected `SignatureVerifier` seam, one signature over the integrity anchor. |
| **D** | Repackage into a signable container (signed `.msi`, `.cab`, or self-extracting signed PE). | **Heavier.** Changes the packaging/transport contract and the provisioning expand step; disproportionate for a one-printer pilot. |

---

## 4. Recommended design — Option C2 (sign the manifest)

The manifest already lists the SHA-256 of **every** file, so **signing the manifest transitively secures the whole package** with a single signature: tamper any file → its hash breaks; tamper the manifest → its signature breaks. This is the smallest change that restores DEC-WIN-04's "single signing system, fail-closed" with a *real* certificate.

### 4.1 Sign (cert host — `package-agent.ps1`, Gate W-B)

After writing `manifest.json`, when a real thumbprint is supplied:

1. Produce a **detached CMS signature** over the exact `manifest.json` bytes using the code-signing cert (`System.Security.Cryptography.Pkcs.SignedCms`, detached, SHA-256, with an RFC-3161 timestamp), writing `manifest.json.p7s` alongside the manifest.
2. The `.p7s` (and `manifest.json`) are added to the ZIP but **excluded from the manifest's own `files[]`** (same exclusion `manifest.json` already has).
3. Record the signer **certificate thumbprint + subject** in `SUPPLY-CHAIN-ACCEPTANCE.md` (the accepted authority pin). `signtool` is no longer the signing tool, but the cert/authority recording is unchanged.

Absent thumbprint → emit unsigned (no `.p7s`), exactly as today (`Write-Warning … sign on the cert host`).

### 4.2 Verify (`verify-integrity.ts` — fail-closed, WS_W4)

Replace `createSigntoolVerifier` with `createManifestSignatureVerifier(packageDir)` that, via the **existing `SignatureVerifier` seam**:

1. Reads `manifest.json` + `manifest.json.p7s`; absent/empty `.p7s` → `signature_invalid` (fail-closed, unchanged posture).
2. Validates the detached CMS signature over the manifest bytes **and** the certificate chain to a trusted root (on the Windows host, shell to a `.NET`/PowerShell `SignedCms.CheckSignature(false)` — `verify-integrity.ts` already shells to an external verifier today, so the seam and the fail-closed default are unchanged).
3. **Pins the signer:** asserts the signing cert thumbprint/subject **equals the accepted authority** recorded in `SUPPLY-CHAIN-ACCEPTANCE.md`. Without this, *any* valid code-signing cert would pass — the pin is what makes it the *named* authority (DEC-WIN-04). Mismatch → `signature_invalid`.
4. On valid signature, proceed to the existing per-file SHA-256 comparison (unchanged).

The `-ValidationMode` / `PRINT_AGENT_SKIP_SIGNATURE=1` seam is retained **only** as a CI/pre-cert affordance and remains forbidden for a real certification run (documented in the runbook).

### 4.3 Rollback parity

`rollback-agent.ps1` calls the same verifier before restoring a pinned previous version → it inherits the manifest-signature check automatically. No separate change.

---

## 5. Invariant-preservation check

| DEC-WIN-04 invariant | Preserved by C2? |
|----------------------|------------------|
| Single signing system, fail-closed | ✅ exactly one signature, over the manifest anchor; invalid/absent → abort |
| SHA-256 manifest = file integrity anchor | ✅ unchanged; now also signed |
| One versioned ZIP, no self-update/side-loading | ✅ ZIP transport unchanged; `.p7s` rides inside it |
| Pinned, hash-verified rollback | ✅ same verifier reused |
| Single named signing authority | ✅ strengthened — signer pinned to the recorded authority |
| Lifecycle vocab / audit schema / family / fallback / network scope | ✅ untouched |

No invariant is crossed; no dropped mechanism (PKI/replay/dual-sign) is re-inflated.

---

## 6. Decision Ledger edit (apply on approval)

In DEC-WIN-04 → "Integrity verification" row, replace:

> Single signing system, fail-closed: **the release package is signed**; `verify-integrity.ts` verifies the package signature, then recomputes and compares SHA-256 of every file against the manifest. …

with:

> Single signing system, fail-closed: **`manifest.json` is signed with a detached CMS/PKCS-7 signature (`manifest.json.p7s`) by the named code-signing authority** (Authenticode cannot sign a raw ZIP — GAP-3 amendment). `verify-integrity.ts` verifies the manifest signature **and pins the signer to the accepted authority**, then recomputes and compares SHA-256 of every file against the (now signed) manifest. Any invalid/absent signature, signer mismatch, or hash mismatch → abort. No dual independent signing system.

---

## 7. Implementation checklist (post-approval)

- [ ] `package-agent.ps1`: detached-CMS sign `manifest.json` → `manifest.json.p7s` when a thumbprint is supplied; exclude `*.p7s` from `files[]`.
- [ ] `verify-integrity.ts`: `createManifestSignatureVerifier` (replaces `createSigntoolVerifier`); signer-thumbprint pin; keep `PRINT_AGENT_SKIP_SIGNATURE` validation seam.
- [ ] `SUPPLY-CHAIN-ACCEPTANCE.md`: record accepted signer thumbprint + subject (the pin the verifier enforces).
- [ ] Tests: extend `__tests__/scripts/print-agent/*-command-construction.test.ts` + a fail-closed unit (tampered manifest, wrong signer, absent `.p7s` → reject).
- [ ] Runbook: state `-ValidationMode` is pre-cert only; Gate W-B requires a real `manifest.json.p7s`.
- [ ] Decision Ledger: apply the §6 edit; re-affirm Gate-0 invariants.

---

## 8. Approval

| Role | Decision | Date |
|------|----------|------|
| Lead Architect (DEC-WIN-04 owner) | ☑ **APPROVE** (architecture) — conditional on §9 constraints + rls-expert consult | 2026-06-25 |
| rls-expert (mandatory security consult — supply-chain trust anchor) | ☐ REQUIRED before implementation | |
| devops-pt2 (packaging/signing mechanism) | ☐ | |

**Interim posture until approved + implemented:** the agent may be provisioned with `-ValidationMode` for functional validation ONLY (loopback-only, single operator). **No production certification (Gate W-B / Gate E2 signed artifact) may be claimed** against a stubbed signature.

---

## 9. Lead Architect review — 2026-06-25

**Verdict: APPROVE (architecture) — Option C2.** The recommended design is technically sound, correctly scoped, preserves every binding invariant, and is the minimal correct fix. Approval is at the architecture level only; the constraints below are **binding at implementation**, and the **mandatory rls-expert security consult still gates any code change** (this touches the supply-chain trust anchor and a signer-pinning policy).

### Diligence performed (not taken on the doc's word)
- **Defect confirmed against code.** `package-agent.ps1 → New-SignToolCommand` signs `<package>.zip`; `verify-integrity.ts → createSigntoolVerifier` runs `signtool verify /pa <package>`. A ZIP (and a directory) is not an Authenticode subject, so the verdict is always `signature_invalid` → fail-closed reject. The real-cert path is genuinely inoperable. Real and decisive.
- **Scope is correct.** This changes the DEC-WIN-04 "what is signed" contract (a binding decision row, Ledger line 131/136) — a FIB-H §L amendment, not an EXEC patch. Concur.
- **Rollback parity verified.** Read `rollback-agent.ps1:77-78` — it routes through the **same** `verify-integrity.js` against an already-unpacked `-PreviousPackageDir`. So C2 is inherited on the rollback path automatically; no separate change. (It is also GAP-2-clean by design: rollback already passes a directory.)
- **Invariant matrix (§5) re-checked** against DEC-WIN-04 + the Gate-0 invariant (Ledger 133-136): single signing system ✓, SHA-256 manifest anchor ✓ (now also signed), one ZIP / no self-update ✓, pinned hash-verified rollback ✓, single named authority ✓ (strengthened — see below), no lifecycle/vocab/audit/family/fallback/network-scope change ✓.

### Why C2 over the alternatives (concur with the doc)
A is impossible; **B is correctly rejected** — signing only the inner PEs leaves the Node bundle + PowerShell scripts (the actual print logic) unprotected; C1 (signed `.cat`) is a valid Authenticode-literal fallback if org signing policy mandates `signtool`; D is disproportionate for a one-printer pilot. C2 is the smallest change that restores the DEC-WIN-04 intent (one signature anchoring trust, then per-file hashes).

### Security upgrade worth recording
The original mechanism — even hypothetically working — used `signtool verify /pa`, which validates *any* signature chaining to a trusted root and does **not** pin the publisher. C2's **mandatory signer-thumbprint pin** enforces the *named* authority (DEC-WIN-04), rejecting a valid signature from any non-pinned code-signing cert. C2 is therefore strictly **stronger** than the decision as written, not merely a workaround. This is **not** a re-inflation of DEC-WIN-03's dropped mechanisms (miniature-PKI/dual-signature were dropped for the *auth token*; code-signing/PKI was always inherent to DEC-WIN-04, and C2 remains a *single* signature).

### Binding implementation constraints (rls-expert to confirm sufficiency)
1. **Fail-closed verifier error path.** ANY failure of the CMS verification (missing PowerShell/.NET, exception, malformed or absent `.p7s`) MUST map to `signature_invalid` — never throw-past, never default-accept. Preserve the existing `failClosedSignatureVerifier` default.
2. **Signer pin is mandatory, not advisory.** Assert signer thumbprint == the value recorded in `SUPPLY-CHAIN-ACCEPTANCE.md`. A cryptographically valid signature from a non-pinned (but trusted-root) cert MUST reject.
3. **Timestamp.** Sign with an RFC-3161 countersignature. The verifier accepts a signing cert that has since expired **iff** a valid timestamp places the signing within the cert's validity window (so pinned rollback survives cert rotation); non-timestamped + expired → reject.
4. **`.p7s` exclusion.** Exclude `manifest.json.p7s` (and `manifest.json`) from the manifest's own `files[]`, consistent with current handling.
5. **Validation-seam containment.** `-ValidationMode` / `PRINT_AGENT_SKIP_SIGNATURE=1` stays a non-production affordance. The runbook must state Gate W-B / Gate E2 require a real `manifest.json.p7s` and may not be claimed against a stub. Add a test asserting the production verify path does not skip unless the env is explicitly set.
6. **Tests (Required tier, ADR-044).** Extend `__tests__/scripts/print-agent/*-command-construction.test.ts` and add fail-closed units: tampered manifest, wrong/non-pinned signer, absent/garbled `.p7s`, expired-without-timestamp → reject; valid signed manifest → accept. Deterministic, no hardware (inject the `SignatureVerifier` seam).

### Migration / operational note
Rollback always performs **real** verification (no skip seam). Once C2 lands, packages built under the interim `-ValidationMode` (no `.p7s`) are **not** valid rollback targets — the first signed package establishes the rollback floor. Document this in the runbook.

### Governance
- **§6 Ledger edit:** correct and sufficient; add "(RFC-3161 timestamped)" for durability. **Apply on implementation, not now.** A forward-reference pointer has been added under DEC-WIN-04 so the binding ledger is not silently stale in the interim.
- **SRL:** not triggered — `manifest signature` / CMS / `.p7s` are supply-chain/implementation vocabulary, not operator-visible canonical terms (no result state, surface label, or authority claim).
- **Surface Classification (ADR-041):** not triggered (no UI surface).
- **Next gate:** mandatory rls-expert security consult on constraints 1–3 (the trust-anchor + signer-pinning policy) before implementation begins.
