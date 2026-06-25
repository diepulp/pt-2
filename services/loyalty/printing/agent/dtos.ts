/**
 * Loopback agent wire-protocol DTOs (PRD-092 WS5 / PRD-093 WS_W3)
 *
 * The data shapes exchanged across the adapter↔agent loopback boundary and the
 * agent's downstream CUPS spooler seam. Centralized here per the service-layer
 * DTO standard (DTOs live in a `dtos.ts`, never inline in behavior modules).
 * These are transport contracts AT/BELOW the adapter boundary (GATE-PLATFORM-1):
 * CUPS-specific vocabulary is permitted here and is never re-exported through the
 * OS-neutral printer port. `loopback-agent.ts` re-exports these for its consumers
 * so the public surface is unchanged.
 *
 * @see PRD-092 / EXEC-092 WS5
 * @see ADR-063 D5/D6 (idempotency, truthful failure) / DEC-WIN-03 (auth token)
 */

/**
 * A print job handed from the cups adapter to the agent. `jobKey` is the
 * adapter-derived D5 idempotency key (a digest of the rendered payload); the
 * agent dedupes submitted jobs on it.
 */
export interface AgentPrintJobRequest {
  /** D5 idempotency key — repeat submissions of the same key are not re-spooled. */
  jobKey: string;
  /** Opaque deployment-configured target id (the agent resolves it to a queue). */
  printerTargetId: string;
  /** MIME-ish content type of `body` (e.g. `text/plain`). */
  contentType: string;
  /** Serialized transport payload to spool. */
  body: string;
  /**
   * DEC-WIN-03 (PRD-093): single-use authorization token bound to this
   * `(jobKey, printerTargetId)`. REQUIRED when the agent is configured with an
   * authorizer (Windows production); ignored by the Linux exemplar (no authorizer).
   */
  authToken?: string;
  /**
   * ADR-063 D4 caller<->agent protocol version. Checked fail-closed when the agent
   * enforces auth; absent/incompatible is rejected pre-spool.
   */
  protocolVersion?: number;
}

/**
 * Spooler-level outcome the agent reports for a one-way submission.
 *   - `accepted`  — the spooler queued the job.
 *   - `completed` — the spooler reports the job left the queue. This is a
 *     SPOOLER-transport concept; the adapter collapses it to `submitted`
 *     (submitted ≠ printed). It is NEVER promoted to a stronger lifecycle state.
 *   - `rejected`  — the spooler refused the job (D6 truthful; no fabrication).
 */
export type SpoolerOutcome = 'accepted' | 'completed' | 'rejected';

/**
 * The agent's truthful response for a submission. `spoolerJobId` is present iff
 * the job reached the spooler (`accepted`/`completed`); `rejectionReason` is
 * present iff `rejected`.
 */
export interface AgentPrintJobResponse {
  spoolerOutcome: SpoolerOutcome;
  spoolerJobId?: string;
  rejectionReason?: string;
}

/** Agent health snapshot. `host` echoes the loopback bind for observability. */
export interface AgentHealth {
  ok: boolean;
  host: string;
}

/** A successful spool: the job reached the queue. */
export interface CupsSubmitAccepted {
  outcome: 'accepted' | 'completed';
  jobId: string;
}

/** A spooler refusal (D6 truthful — surfaced, never hidden). */
export interface CupsSubmitRejected {
  outcome: 'rejected';
  reason: string;
}

export type CupsSubmitResult = CupsSubmitAccepted | CupsSubmitRejected;

/** Arguments for a single spooler submission. */
export interface CupsSubmitInput {
  /** Resolved CUPS queue name (the agent maps `printerTargetId` → queue). */
  queue: string;
  contentType: string;
  body: string;
}
