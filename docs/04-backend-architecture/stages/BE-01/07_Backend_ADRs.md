# Proposed backend decisions

All decisions PROPOSED WITH CONDITIONS; user approval required. They refine SD decisions without superseding them. No implementation authority.

## BE-ADR-001 — Runtime and framework
- Decision: CPython 3.14.x + Django 5.2 LTS
- Alternatives: FastAPI; NestJS; ASP.NET Core
- Rationale and consequences: Integrated persistence, auth, sessions, migrations; team skills unknown; LTS upgrade plan
- Drivers and SD references: AD01/02/13; SD021/026
- Validation and revisit: P01, H08; BE02
- Status: Proposed with conditions; accountable approver Founder.

## BE-ADR-002 — HTTP transport
- Decision: DRF 3.18.x; transport only
- Alternatives: Plain Django HTTP; FastAPI transport
- Rationale and consequences: Consistent validation and API contracts; no default CRUD writes; added dependency
- Drivers and SD references: AD02/10/13; SD021
- Validation and revisit: P01; BE06
- Status: Proposed with conditions; accountable approver Founder.

## BE-ADR-003 — Database and driver
- Decision: PostgreSQL 18.x + psycopg 3.3.x
- Alternatives: PG17 conditional fallback; PG19 newer; other engines require SD review
- Rationale and consequences: Documented tuple; exact intervals and RLS candidate; PG-specific coupling; no host confirmed
- Drivers and SD references: AD01/02/03/13; SD022/023/024
- Validation and revisit: P01/P02/P03/P06; H08; BE03/04
- Status: Proposed with conditions; accountable approver Founder.

## BE-ADR-004 — Persistence approach
- Decision: Django ORM/migrations plus reviewed targeted SQL
- Alternatives: All raw SQL; secondary ORM
- Rationale and consequences: Built-in tooling and exact DB-specific features; ORM not ownership or authorization guarantee
- Drivers and SD references: AD01/02/05/13; SD021/024
- Validation and revisit: P02/P03/P06; BE03/04
- Status: Proposed with conditions; accountable approver Founder.

## BE-ADR-005 — Runtime and identity direction
- Decision: Sync WSGI web; same-release supervised DB worker; database-backed revocable staff sessions
- Alternatives: Async-first; broker; stateless token-only
- Rationale and consequences: Avoid async transaction mismatch; keep authority in primary; custom guest/role guards required
- Drivers and SD references: AD01/06/07/12; SD025/026/027
- Validation and revisit: P04/P05/P07/P08; BE04/05/07
- Status: Proposed with conditions; accountable approver Founder.

## BE-ADR-006 — Toolchain and provider readiness
- Decision: Reproducible pinned dependencies, real PG tests, provider-neutral minimal deploy
- Alternatives: Unpinned builds; SQLite-only tests; premature hosting commitment
- Rationale and consequences: No install/host/budget assumption; validate compatibility, restore and cost before release
- Drivers and SD references: AD08/12/13; SD027/028
- Validation and revisit: P01/P06/P09/P10; H05/H08/H10
- Status: Proposed with conditions; accountable approver Founder.
