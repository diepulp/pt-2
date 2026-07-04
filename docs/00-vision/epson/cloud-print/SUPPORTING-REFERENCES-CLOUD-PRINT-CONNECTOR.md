# Supporting References — Cloud-to-Local Print Connector

**Purpose:** Supporting reference list for `FIB-H-POS-CLOUD-PRINT-CONNECTOR-001`.  
**Use:** Link from the FIB as a supporting artifact, or fold into the FIB as an appendix.  
**Scope:** High-level production cloud-to-local print delivery concepts only.

---

## 1. Primary mechanism reference — outbound local connector

### Microsoft Universal Print connector overview

Reference: https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-connector-overview

**Why it matters:**  
Establishes the industry pattern of a locally installed connector bridging cloud print authority to printers reachable from the local environment. PT-2 is not adopting Universal Print, but the connector topology validates the selected mechanism:

```text
cloud authority
→ local connector
→ locally configured printer
```

### Microsoft Universal Print connector installation

Reference: https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-connector-installation

**Why it matters:**  
Useful for understanding production concerns around connector installation, registration, service hosting, and local machine responsibility.

### Microsoft Universal Print FAQ

Reference: https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-faqs

**Why it matters:**  
Useful caveat: Universal Print connector support is Windows-centered. PT-2 should preserve both Windows Winspool and Linux CUPS local execution paths instead of copying Universal Print directly.

---

## 2. Vercel production constraints and cost model

### Vercel Functions usage and pricing

Reference: https://vercel.com/docs/functions/usage-and-pricing

**Why it matters:**  
Vercel does not meter “print jobs.” It meters function invocations, compute, and related platform usage. For PT-2, the main risk is not `1000+` print jobs/day; it is excessive empty polling from many connectors.

### Vercel Functions overview

Reference: https://vercel.com/docs/functions

**Why it matters:**  
Confirms that production PT-2 runs in a serverless/function-oriented environment rather than as a permanently reachable server process beside the printer.

### Vercel Queues — poll mode

Reference: https://vercel.com/docs/queues/poll-mode

**Why it matters:**  
Useful pattern reference for off-platform consumers polling cloud work. Even if PT-2 uses a Postgres/Supabase delivery table instead of Vercel Queues, the off-platform polling model supports the selected connector direction.

### Vercel Queues concepts

Reference: https://vercel.com/docs/queues/concepts

**Why it matters:**  
Useful background for leasing, delivery, consumer behavior, and at-least-once style job processing semantics.

### Vercel Queues API reference

Reference: https://vercel.com/docs/queues/api

**Why it matters:**  
Only relevant if the feature pipeline evaluates Vercel Queues instead of a PT-2-owned delivery table.

### Vercel Queues observability

Reference: https://vercel.com/docs/queues/observability

**Why it matters:**  
Useful if the connector arc later needs minimal backlog or delivery-health visibility. This should remain bounded and must not become a general observability platform.

---

## 3. Rejected comparison path — browser-to-localhost printing

### QZ Tray getting started

Reference: https://qz.io/wiki/getting-started

**Why it matters:**  
Represents the browser-to-local-print bridge pattern. This is a useful comparison point, but it is not the selected PT-2 mechanism.

### QZ Tray signing

Reference: https://qz.io/docs/signing

**Why it matters:**  
Shows why browser-mediated local printing needs explicit signing/authorization and why anonymous browser-to-printer behavior is unsafe.

### QZ Tray print server

Reference: https://qz.io/docs/print-server

**Why it matters:**  
Useful for understanding the operational complexity introduced by local browser bridges, localhost services, and local HTTPS setup.

### Chrome Local Network Access

Reference: https://developer.chrome.com/blog/local-network-access

**Why it matters:**  
Browser access to local/private-network resources is increasingly permission-gated. This is one reason browser-to-localhost relay is rejected as the primary production mechanism.

### ChromeStatus — Local Network Access restrictions

Reference: https://chromestatus.com/feature/5152728072060928

**Why it matters:**  
Browser-platform signal that local network restrictions are real and evolving.

---

## 4. Internal governance references

### Feature Intake Brief form

Reference: `FEATURE_INTAKE_BRIEF_FORM.md`

**Why it matters:**  
The FIB is the human scope authority. Downstream scaffold/RFC/ADR/PRD/EXEC artifacts may elaborate the approved feature, but may not expand it without an explicit intake amendment.

### Transactional Outbox Knowledge Base

Reference: `outbox-knowledge-base.md`

**Why it matters:**  
The connector will inherit the same delivery reality as outbox-style systems: at-least-once delivery is normal, so duplicate-safe processing and idempotent result handling must be designed in from the beginning.

### Overengineering Guardrail — Transactional Outbox / Wave 2

Reference: `OVERENGINEERING_GUARDRAIL_OUTBOX_WAVE2.md`

**Why it matters:**  
Useful precedent for this connector arc: build a bounded transport guarantee, not a generic infrastructure platform.

### Exemplar Slice Discipline

Reference: `EXEMPLAR_SLICE_DISCIPLINE.md`

**Why it matters:**  
The first connector implementation should prove the smallest end-to-end production path before expanding to multiple document families, fleet management, cross-property routing, or broad observability.

---

## 5. Recommended FIB link block

```md
## Supporting references

Cloud-to-local print delivery references are maintained in:

`SUPPORTING-REFERENCES-CLOUD-PRINT-CONNECTOR.md`

These references are non-authoritative. They support mechanism investigation only. The FIB remains the scope authority; downstream artifacts may not expand the feature based on these links without an approved FIB amendment.
```
