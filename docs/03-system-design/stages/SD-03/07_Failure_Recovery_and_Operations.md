# Failure, recovery and operations
Design contracts not infrastructure. Synchronous authoritative decision required for C01–C06/C08–C10 and verification acceptance; user can see explicit unknown outcome if response lost. C07 scheduled evaluation, transactional mail delivery and diagnostic export may be asynchronous; durable intent/outcome if required, no broker or outbox product chosen. Delivery acceptance not verification and not confirmation. Do not hold commitment coordination during external work or user input. Public and scoped read views may be derived; label staleness, never grant rights from them. Correctness takes priority when decisive data unavailable.
| Failure | Safe behavior | Recovery / evidence |
|---|---|---|
| OTP provider unavailable | Online verification cannot succeed without valid proof; assisted independent legitimate staff flow may continue | Bounded retry/resend, safe error; no phone fallback; delivery check before live |
| Delivery accepted but response lost | Delivery unknown; no booking confirmation | Check authoritative challenge status; controlled resend; no arbitrary duplicate emails |
| OTP expired/invalid/used | No proof or session | Fresh challenge subject to limits; safe response |
| Grant or scope revoked | Deny current unauthorized action even with prior session | Reauthenticate/resolve scope; attributable grant change |
| Terms/availability changed | No silently changed booking | Re-present terms/alternatives; failed reschedule retains old |
| Atomic operation rolls back | No partial commitment/evidence/rotation | Safe retry only if known transient and same intent |
| Commit response lost | Unknown, not definitive failure | Scoped lookup D19; no blind second operation |
| Audit required but durable evidence unavailable | Do not commit critical action without durable atomic record/intent | Restore storage, reconcile; diagnostic export outage alone not same as audit failure |
| No-Show evaluator delayed/restarted | Never evaluate early; latest guards on retry | Track lag and overdue count; catch up safely |
| Concurrent lapse/renewal | Current effective state at final decision | C09 evidence; no auto-resurrection |
| Stale guest progress | Latest-known with timestamp or unavailable, no exact ETA | Refresh scoped view; no inferred events |
| Store/authority unavailable | No new private response or decisive mutation from stale data | Explicit unavailable; recover authoritative store; reconcile unknown outcomes |
| Backup restore | No unvalidated reopening of access or deleted personal records | Isolated restore, scope checks, reconcile later commitments/grants/disposition under approved policy before serving; RPO/RTO TBD |
| Closure/disposition job interrupted | No assumed successful erasure or broadened access | Idempotent authorized case reconciliation; legal exception and backup policy needed |
| Staff incorrectly records event or customer leaves after start | No invented cancel or completion | Escalate to authorized business process; unresolved exception policy blocks affected pilot case |
## Operational evidence and recovery expectations
Metrics: booking success/conflict/refusal/unknown counts, invariant violation signals (any detected violation critical), scoped authorization denials, verification aggregate attempts/delivery status, worker lateness, retry/unknown backlog, critical audit persistence failures, restoration/disposition evidence, service progress age and operator task feedback. Avoid PII or secrets in metric labels; correlate by non-sensitive operation identifiers, tenant-restricted access. Alert thresholds, owners/on-call procedures, SLO/RPO/RTO, environment, backup frequency and budget pending SD04/05. Incident containment candidate: stop affected unsafe operation, preserve authorized evidence, investigate and reconcile with current facts, validate restoration before normal traffic; no newly approved commercial suspension or unilateral rebooking policy. Actual recovery exercise, load test, negative tests and privacy review not executed.
