# Runtime and operating topology
Candidate baseline: one web instance initially plus one separately supervised worker role from same codebase/release, one authoritative primary DB, durable assets, email adapter, TLS ingress. Single region initially subject to legal/data residency, provider, cost, recovery targets. Managed DB/asset service preferred if verified affordable and meets required constraints/backup/restore; self-managed single host alternative only with approved operating capacity and isolated backups. No actual provider/region/price/version selected; no HA/SLA claim. Single primary and web instance are failure domains; correctness first, downtime possible. Multiple web/worker replicas only after coordinated DB guards, claims, connection budgets and test proof. No Kubernetes, Kafka, Redis, separate search or service mesh baseline.
```mermaid
flowchart LR
  subgraph dev[Local / synthetic]
    D[Web + worker + test DB]
  end
  subgraph staging[Staging / synthetic]
    T[Web + worker] --> TD[(Isolated DB)]
    T --> TE[Email test adapter]
  end
  subgraph live[Future controlled pilot - NOT authorized]
    I[TLS ingress] --> W[Web role]
    W --> P[(Primary DB private network)]
    J[Worker role] --> P
    J --> E[Email provider]
    W --> A[Durable assets]
    P --> B[Restricted backup]
  end
```
Separate environment secrets/accounts/storage; no production customer records in test. Deployment unit same application version for web and worker; compatible migration first only where safe, pause incompatible writes/jobs, backup/rehearse migration, release gates, smoke and negative tests, rollback code only if schema/semantic compatibility proved; otherwise forward fix or isolated recovery with reconciliation, not blind data rollback. DB inaccessible publicly; encrypted transport/storage, separate runtime/migration/backup privileges, secret rotation and restricted diagnostics. Auth direction: revocable server-managed staff sessions backed by shared persistent authority; browser secure cookie controls and request-forgery protection; scoped guest challenge/grant distinct from staff; privileged step-up/MFA recommended subject to approved enrollment/recovery SOP and tested mechanism. Exact parameters and libraries deferred. No bypass on mail/auth outage.
## Deferred jobs
Database-backed durable work for transactional email (challenge + delivery intent atomic; minimize/encrypt sensitive ephemeral content, expiry and controlled purge; never log secret; exact mechanism Backend), periodic due No-Show scan with current version/time/authority guards, authorized retention cases only after policy, diagnostic export if necessary. Worker bounded claims/lease, recover abandoned work, retry/backoff and terminal review; duplicate delivery possible, provider status not proof. Resend uses current valid challenge policy, no expired challenge dispatch; unknown provider acceptance cannot promise exactly once. Due scan advisory, idempotent C07 with current state, no early or automatic cascading. No separate queue engine for shop customers. One worker outage does not disable legitimate assisted booking if primary and authority available; online verification degraded. Use bounded polling or refresh for latest-known personal progress; stale/unavailable explicitly indicated, no websocket default.
## Reliability and recovery
| Failure | Response |
|---|---|
| Web outage | Restart/redeploy; no offline booking; reconcile unknown outcomes |
| Primary unavailable | Fail safe for decisive/private operations, no cached confirmation; public informational read only if safely supported |
| Worker unavailable | Track lag, resume durable work and due re-evaluation; no lapse bypass |
| Email degraded | Preserve assisted workflow; no alternative proof; delivery/verification independent |
| Asset store unavailable | Safe degraded public display; no private fallback |
| Restore | Isolate, verify tenant scope, constraints, later bookings/outcomes/grants/disposition before traffic; lost data may prevent reliable reconciliation; escalate, do not reopen blindly |
Backups encrypted, restricted and separated from failure domain; DB + asset metadata consistency and assets recoverability; point-in-time recovery capability preferred if affordable and validated. Backup period/retention/RPO/RTO TBD; legal review controls copies and disposition, no automatic erasure on lapse. Recovery drill with synthetic data before pilot. Monitor booking outcomes/conflicts, lock wait, duration, DB connections, worker lag, unknown outcomes, email delivery, unauthorized denials, audit failures, restore and costs; no PII/secret labels. Critical invariant incident: contain affected action, retain authorized evidence, reconcile, validate recovery; not a new commercial suspension policy. Named operations owners, incident contacts, alert limits and provider choices pending.
