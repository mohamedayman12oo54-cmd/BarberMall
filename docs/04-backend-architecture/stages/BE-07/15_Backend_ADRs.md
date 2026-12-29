# BE-ADR-037–042 — proposed with conditions

## BE-ADR-037 — Same-release DB-backed durable work
Status: PROPOSED; founder gate BE07.
Decision: DB worker + periodic bounded discovery; durable intent atomic where needed.
Alternatives: In-memory / callback-only loses work; broker/workflow engine extra complexity.
Consequences and verification: Polling/DB load; bounded claim/discovery and tests OV01–OV14.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.

## BE-ADR-038 — Scoped claim leasing and fenced effects
Status: PROPOSED; founder gate BE07.
Decision: JCP-01 short claim then CP-01; epoch-checked business effect and resolution.
Alternatives: Long-held job transaction or process-local locks unsafe; remote fencing not claimed.
Consequences and verification: Retry/recovery and implicit locks must be proved OV03–OV09 OV21 OV37.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.

## BE-ADR-039 — Bounded dependency failure and staged adapters
Status: PROPOSED; founder gate BE07.
Decision: REL-01 email/asset adapter, unknown review, safe retry and private staging.
Alternatives: Blind retry and synchronous external calls rejected.
Consequences and verification: Delivery duplication possible; no proof from acceptance; asset/keys/provider held OV15–OV28.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.

## BE-ADR-040 — Durable admission budgets and measured capacity
Status: PROPOSED; founder gate BE07.
Decision: CAP-01 shared DB accounting candidate, bounded pools/intake; SA16.
Alternatives: Process-local/per-challenge only insufficient; Redis not justified.
Consequences and verification: Extra contention and fixed-window boundary burst; H04/H05/H08 OV22–OV24 OV40–OV41.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.

## BE-ADR-041 — Purpose-limited observability and readiness
Status: PROPOSED; founder gate BE07.
Decision: OBS-01 safe metrics/logs/health, per-capability degradation.
Alternatives: Broad raw logs or provider-dependent global liveness rejected.
Consequences and verification: Need retention, thresholds, responder roles and redaction OV29–OV32.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.

## BE-ADR-042 — Recoverable compatible deployment and restoration
Status: PROPOSED; founder gate BE07.
Decision: OPS-01/DR-01, isolated environments, compatible rollout, backup/PITR candidate and reconcile.
Alternatives: Blind rollback/reopen or HA assumption rejected.
Consequences and verification: Provider/cost/RPO/RTO/retention and restore gap proof OV33–OV39 OV42–OV44.
Preserve SD-ADR-021–028, BE-ADR-001–036, CP-01, IAM-01/AZ-01/GV-01/OA-01/DP-01/API-01, all holds; no release authorization.
