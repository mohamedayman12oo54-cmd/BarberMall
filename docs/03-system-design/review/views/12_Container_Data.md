# Selected physical direction (candidate)
```mermaid
flowchart TD
  U[Public / Guest / Staff / Commercial browser] -->|HTTPS| E[TLS ingress / route boundary]
  E --> W[Web application runtime]
  W -->|owner interfaces / domain commands| DB[(Shared relational primary)]
  S[Same-release background worker] -->|durable jobs and domain commands| DB
  S -->|transactional email only| M[Email provider]
  W -->|scoped media metadata / writes| A[(Public storefront asset storage)]
  U -->|public media only| A
  DB --> B[Protected backups / isolated recovery]
  W --> L[Restricted metrics and diagnostics]
  S --> L
```
C4 container-level direction: browser-facing UI (public storefront and protected owner/operator/commercial/guest journeys); web runtime; same-code worker; authoritative relational store; asset store; external email. Ingress and monitoring/backup are operational infrastructure, not business modules. Public media access only after publication approval; original/private media staging not publicly listed. Asset store may be managed object storage or durable filesystem for isolated local development; production durable store independent of ephemeral web instance. Non-atomic asset upload: stage, validate, commit metadata/publication then publish/read only eligible assets; compensate/orphan cleanup under policy; no cross-tenant asset access. Static frontend delivery and routing are candidate, no domain name scheme selected.
## Tenancy comparison
| Approach | Benefit | Drawback | Disposition |
|---|---|---|---|
| Shared database/shared schema, tenant-keyed rows | One transaction domain; one migration path, low operational burden | Shared blast radius, strict isolation needed | Select with defense in depth |
| Schema per tenant | Namespace isolation, potential tenant maintenance | Migration fan-out, connection/search-path discipline; shared instance remains | Defer |
| Database per tenant | Stronger resource/backup separation potential | Routing, provisioning, upgrades, cross-tenant commercial metadata and recovery coordination | Defer unless legal/contract/evidence requires |
| Hybrid | Selective isolation for specific clients | Operational complexity and policy differences | Future only via migration ADR |
Every tenant-owned record carries or is unambiguously constrained by tenant ownership; tenant-aware references prevent linking to foreign tenant/branch. Global platform principals and public routing metadata separate from customer-data scope. Explicit application-level action/tenant/branch/booking checks on every private query and command; default deny and scoped projection. DB row policies (PostgreSQL RLS candidate required as defense for applicable tenant data), restricted non-owner runtime role, no broad bypass for normal worker or commercial actor; test pool reuse and public projections, migration/backup identities separated. RLS alone cannot prove branch/booking/purpose or commercial rules. Privileged maintenance separated and attributable. All access paths including assets, jobs, logs and backups require scope. No routine global staff/customer list. No tenant-specific custom code.
## Storage decisions
Relational ACID primary preferred over document-only or distributed stores: relational identity, referential integrity, exact intervals, conditional transitions, atomic outcomes/audit and operational queries. PostgreSQL is preferred candidate, not a pinned version or installed system. Engine capability gates: transaction row coordination across sessions, exact timestamp/range representation, exclusion or equivalent enforced non-overlap, scoped unique/reference constraints, row policies, supported backups and restore. Official PostgreSQL docs: https://www.postgresql.org/docs/current/rangetypes.html ; https://www.postgresql.org/docs/current/explicit-locking.html ; https://www.postgresql.org/docs/current/ddl-rowsecurity.html . Verify against actual supported version/provider; feature existence does not prove our schema or authorization. D01–D22 remain logical; implementation subrecords for principal/session/challenge/durable delivery jobs are technical, not new business entities. Public/read/availability projections derived, no independent authority; no external cache baseline. No replica used for decisive facts. Asset binaries outside relational store; metadata scoped in primary. Retention periods/backup jurisdiction not decided.
