# Incident runbooks — design candidates
All responders are role placeholders, not designated persons. Record sanitized incident ID, observed facts, impact, scope, containment, evidence and decisions; only approved actors execute. Escalate where authority or outcome unknown. No automatic cancellation, fraud suspension, broad tenant access or post-start override.
| Incident | Detect and contain | Recover and reopen criterion | Responsible role |
|---|---|---|---|
| DB unavailable / commit uncertain | readiness fail, stop decisive/private actions; mark unknown | trusted primary restored, CP-01 and authorized outcome reconciliation; safe absence only with coverage | Backend + Ops + QA |
| Worker dead / backlog | heartbeat/oldest due age; stop unsafe intake, preserve obligations | recover expired claims, validate current state and epochs, bounded catch-up; no early no-show | Ops + Backend |
| Email outage / unknown | separate provider health; stop unsafe sends; neutral status | reconcile provider result or approved new challenge; proof never inferred; assisted independent | Ops + Security |
| Asset missing/orphan | safe placeholder; quarantine private staging | verify immutable object/ref and scope; approved republish/cleanup only | Ops + M03 owner |
| Cross-scope or invariant incident | isolate affected actions; preserve restricted evidence | investigate, verify fixes and negative tests; approved scope reopen, no new commercial sanction | Security + Backend + QA |
| Key compromise/loss | restrict dependent capability, revoke under approved SOP | restore/rotate purpose keys; reconcile valid authority/retention and proofs, do not blindly accept old token | Security + Ops |
| Restore gap | fence old primary/worker, isolated recovery | DR-01 checklist, prove continuity or hold affected scope; authorized signoff | Ops + Founder + Privacy + QA |
| Migration failure | freeze incompatible paths, classify partial/unknown | verify model/schema/data; safe compatible rollback or forward fix/isolated recovery | Backend + Ops |
| Abuse/backpressure | rate-limit by approved scope; keep critical work | bound load, verify no lost intent, gradually resume with current authorization | Ops + Security |
| Privacy/disposition interruption | halt destructive actions; preserve legitimate obligations | reconcile authorized case, deletion and backups; no inferred success | Privacy + Ops |
| Audit persistence failure | refuse required mutations, no partial effect | restore durable evidence path, reconcile unknown outcomes | Backend + Ops |
| Clock anomaly | stop affected temporal decisions; no time override | verify time sources and actual deadline semantics; H14 proof | Ops + Backend + QA |
Runbook drill requires isolated synthetic data, approved environment, named responders, incident evidence and objective reopen gate; none executed.
