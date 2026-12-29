# 42 original ADR records

Approval status is controlled by 01_Approval_Register.md; original wording below remains intact.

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

## BE-ADR-007 — Domain-first pragmatic layering
- Context/alternatives: Global layers; strict Clean/Hexagonal everywhere; unstructured Django apps
- Decision: Domain modules + selective pure rules/ports, private Django persistence
- Consequences and trade-offs: Clear cohesion and tests; review cost of abstractions; no unnecessary repository per table
- Drivers/verification: SD021; AD01/13; V10
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-008 — Explicit owner modules and identity split
- Context/alternatives: One R02 package; one app per entity
- Decision: 11 business packages; M02 identity/grants and M03 tenancy/resources both R02
- Consequences and trade-offs: H17 boundary explicit; collaboration required; not deployment units or fixed Django app count
- Drivers/verification: SD001/002/021; AD02/13; H17; V04/V10
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-009 — Workflow composition without peer imports
- Context/alternatives: Direct module calls; event bus; generic service
- Decision: Thin named workflow composes public owner capabilities, no peer imports or second R05 authority
- Consequences and trade-offs: DAG easier to review; orchestration discipline needed; no nested commit
- Drivers/verification: SD001/003/010/024; AD01/05; V01/V02/V10
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-010 — Owner-only persistence and scoped projections
- Context/alternatives: Shared models everywhere; generic CRUD repositories
- Decision: Private owner ORM/SQL, reviewed scoped read contracts, schema-only reference exception
- Consequences and trade-offs: Extra interface mapping; prevents hidden write paths; RLS and actual proof later
- Drivers/verification: SD002/022/024; AD01/02; V04/V10
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-011 — Explicit platform ports and shared kernel
- Context/alternatives: Global utilities and service locator; blanket abstractions
- Decision: Narrow transaction/clock/job/adapter interfaces and minimal shared primitives; composition root wires
- Consequences and trade-offs: Test seams without duplicating domain; technical records H16; H14/H17 remain open
- Drivers/verification: SD010/018/025/026; AD03/12/13; V03/V05/V06
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-012 — Unified entrypoints and conformance controls
- Context/alternatives: Separate worker rules; admin direct edits; manual review only
- Decision: Web/worker/maintenance delegate same workflows; planned import and writer conformance checks
- Consequences and trade-offs: No generic bypass; needs actual runtime/architecture checks; review on framework changes
- Drivers/verification: SD016/021/024/025; AD01/02/13; V10
- Revisit if conformance, proof, team or platform evidence invalidates assumptions; change through ADR review.

## BE-ADR-013 — Scoped surrogate keys and relational integrity
Status: PROPOSED, founder approval required.
Decision: UUIDv4 single PK plus scoped nonpartial UNIQUE target tuples and composite FK.
Alternatives and consequences: Composite PK complicates Django relations; global UUID only cannot protect tenant linkage. Extra indexes and reviewed custom constraints; validate catalog and cross-scope failures.
Drivers: AD-02 AD-13. Verification: V04 V08, NOT_EXECUTED. Holds: H02 H16.

## BE-ADR-014 — Current appointment interval with constrained projection
Status: PROPOSED, founder approval required.
Decision: Appointment current endpoints/resource FK-bound to immutable same-booking commitment; partial GiST exclusion.
Alternatives and consequences: Separate occupancy table needs completeness invariant; history flag duplicates authority; app-only overlap unsafe. Wider FK/index and deferred pointer needed; prove transaction and exact state semantics.
Drivers: AD-01 AD-03 AD-05. Verification: V01 V02 V03, NOT_EXECUTED. Holds: H02 H14 H19.

## BE-ADR-015 — Normalized versioned configuration and agreements
Status: PROPOSED, founder approval required.
Decision: Owner-specific current pointers, immutable revisions, exact numeric/minutes, separate facts.
Alternatives and consequences: Mutable catalog/reference alone corrupts history; full event sourcing excessive. Intentional agreement snapshot and current projection; no inferred grace applicability.
Drivers: AD-03 AD-04 AD-05 AD-09. Verification: V02 V03 V07, NOT_EXECUTED. Holds: H01 H02 H03 H15 H19.

## BE-ADR-016 — Explicit identity, verification and durable technical subrecords
Status: PROPOSED, founder approval required.
Decision: Global principal + scoped grants, sessions, proof/grant, outcomes, typed jobs, restricted envelope.
Alternatives and consequences: One mixed user/guest or generic payload store blurs purpose and authority. More lifecycle coordination; H04/H17/H20 and worker proof remain.
Drivers: AD-02 AD-06 AD-07 AD-12. Verification: V04 V05 V06 V08, NOT_EXECUTED. Holds: H04 H16 H17 H20.

## BE-ADR-017 — Layered row isolation and controlled data lifecycle
Status: PROPOSED, founder approval required.
Decision: Scope-aware FK, app authorization, tenant row policies and restricted runtime; no cascade; evidence/retention case.
Alternatives and consequences: RLS only insufficient; app-only no additional DB defense. Role/context complexity, legal and security review required.
Drivers: AD-02 AD-08 AD-12. Verification: V04 V06 V08, NOT_EXECUTED. Holds: H05 H13 H17.

## BE-ADR-018 — Access-pattern indexes and staged migration
Status: PROPOSED, founder approval required.
Decision: Minimal candidate indexes, owner migrations, verified expand/contract and AC100 legacy path.
Alternatives and consequences: Index everything/partition early costly; destructive rebuild unsafe. Need actual plans, migration/restore evidence; no live execution.
Drivers: AD-01 AD-08 AD-13. Verification: V08 V09 V10, NOT_EXECUTED. Holds: H08 H10 H16 H20.

## BE-ADR-019 — Explicit coordinated Read Committed unit
Context: SD-ADR-024, INV-01/06/08, AD-01/03/05/06. Alternatives: global/branch locks, optimistic Serializable, per-request atomic. Decision: CP-01 one explicit outermost transaction with database root guards, fresh statements, owner writes and independent constraints. Consequence: per-tenant serialization, principal contention, operational discipline; bounded waits. Verification: R01–10/R30/R32/R36, V01/02/09. H10/H14/H17 open.

## BE-ADR-020 — Principal-before-tenant ordering
Context: H17, INV-07, AD-02/07. Alternatives: epoch check alone, fan-out tenant revocation, global lock. Decision: canonical actor+target principal locks then tenant roots and owner details; global disable increments epoch, current session and grant checked. Consequence: same-principal requests serialize; no general cross-tenant access. SA01 proposed technical addition. Verify R21–25/R31, V04/V06; H17 open.

## BE-ADR-021 — Explicit temporal evidence and H14 hold
Context: FR-SLOT-02, INV-04/05/08, AD-03/06. Alternatives: literal commit deadline, logical serialized decision, guard margin. Decision: fresh primary clock after waits, record decision distinct from commit, no success before commit; recommend explicit founder interpretation of logical decision time, not adopted as business policy. Literal rule not proved; affected live flow held. Verify R09/R11/R27/R33/R34. H14 open.

## BE-ADR-022 — Atomic scoped outcomes and bounded reconciliation
Context: SD-ADR-011/018, AD-01/07/12. Alternatives: in-memory cache, key-only dedup, stored raw responses. Decision: scoped durable identity, protected fingerprint, same-transaction effect/evidence/outcome; authorize current projection; no unknown blind retry. Admission and retention H20. Verify R15–20/R25/R35/R38, V05.

## BE-ADR-023 — Whole-command failure and bounded retry
Context: atomic reschedule, AD-01/12, SD-ADR-010/013. Alternatives: partial retry, universal retry, compensation. Decision: explicit rollback/unknown distinction, classified SQLSTATE, whole-command fresh retry on confirmed transient rollback, no external I/O inside guard; metrics. No invented numeric budgets. Verify R04/R30/R36 and V01/05/08.

## BE-ADR-024 — Coordinated lifecycle and durable technical work
Context: SD-ADR-016/025, AD-04/08/09/12. Alternatives: independent state writer, delayed rotation, worker-only locks. Decision: owner fact/state/cursor updates together, durable intent, fenced job completion and current due recheck; same protocol for web/worker/admin. Consequence: job and guard sequencing must be proved, no exactly-once email. Verify R03/R11–14/R26/R28/R29/R37, V07/V08. BE07 elaboration pending.

## BE-ADR-025: Framework Sessions with Current Owner Authority
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Stateless bearer-only; custom auth; framework DB sessions with owner binding.
Decision: Select database-backed Django sessions plus authoritative M02 binding, secure same-origin browser handling and CP-01 rechecks.
Consequences: Extra durable lookup/coordination; framework auto-save integration proof; H04 H17 H18.
Validation: IAM-01; SV06–09 SV18 SV38; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-026: Contextual Scoped Authorization and Layered Isolation
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Role-only; RLS-only; fixed role + contextual guards and RLS.
Decision: Default deny, current scoped grant/proof, state/time/purpose and projections; narrow root resolver; non-owner runtime and tenant RLS.
Consequences: Shared DB remains trust boundary; RLS not compromised-runtime guarantee; H05 H17.
Validation: AZ-01; SV01–17 SV32; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-027: Purpose-Bound Guest Email Verification
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Guest accounts; phone/name fallback; purpose-bound email possession.
Decision: Separate confirm and management grants, original email, one-time verification, atomic consumption and bounded abuse; no staff MFA claim.
Consequences: Mailbox dependence and delivery outage; parameter and recovery gates H04 H05 H08.
Validation: GV-01; SV19–27 SV40; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-028: Authenticated Bounded Operation Admission
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Bare key; persistent registry; authenticated bounded context.
Decision: Server-issued authenticated admission distinct from authorization; existing outcome current permission; SA01 narrow global identity outcomes.
Consequences: Key lifecycle and retention evidence; persistent registry fallback if proof fails; H17 H20 H05.
Validation: OA-01; SV28–31 SV40; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-029: Purpose-Limited Data, Audit and Secret Lifecycle
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Broad retention; unstructured logs; scoped evidence and governed disposal.
Decision: Minimize data and projections, critical audit atomic, restricted secrets and backups, closure distinct from lapse.
Consequences: Legal/policy and restore gates; no claim of compliance; H05 H08 H20.
Validation: DP-01; SV27 SV33–35; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-030: Privileged Access and Security Readiness Gates
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Implicit platform superuser; email as staff MFA; controlled stronger evidence and designated procedure.
Decision: No new global role; recommend stronger factor/step-up for privileged renewal and identity administration, explicit procedure and evidence before enabling.
Consequences: Operational enrollment/recovery and evidence records needed; H04 H06 H18.
Validation: IAM-01; TA03/04/10; SV11 SV38; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-031 — Versioned REST-oriented command/query interfaces
Context: R05 single authority, BE02 workflows and DRF selected. Alternatives: generic CRUD, RPC-only, GraphQL. Decision: JSON HTTP `/api/v1`, explicit lifecycle commands, owner workflow delegation, internal jobs not endpoints. Consequence: more named routes/DTOs, clearer semantics; no generic state mutation. Drivers AD01/02/04/12. Verify CT route tests and V10; H14/H17 remain.

## BE-ADR-032 — Closed input schemas and authorized response projections
Alternatives: expose ORM models, generic serializers, explicit contract DTOs. Choose explicit narrow schemas, exact decimal/time/version representation, strict input validation plus domain validation. Separate public/guest/staff/commercial, materialize under current authority. Consequence: mapping effort and SA13/15; prevents accidental broad disclosure by design, proof pending. AD02/03/05/08; V04/V06.

## BE-ADR-033 — Explicit admission and outcome reconciliation transport
Alternatives: bare key, retry every failed HTTP request, OA01 bounded admission and reconciliation. Choose typed per-operation admission, protected context and scoped historical receipts; no repeat effect or new key after unknown. Consequence: extra request and UI states; H20 retention/key/restore proof, SA13/14. AD01/06/07/12; V05.

## BE-ADR-034 — Stable problem and temporal/lifecycle contract semantics
Alternatives: ad hoc strings, generic 200 errors, RFC9457 profile. Choose stable problem codes and outcome classification, 409 body version conflict, 403 cookie auth convention, 202 only acknowledgement, unknown distinct. H14 no implicit deadline interpretation, H03/H15/H19 affected branches held. AD01/03/04/06/12; V01–03/V07.

## BE-ADR-035 — Scoped bounded query and same-origin browser integration
Alternatives: offset/unbounded list, arbitrary filtering, push/WebSocket, bounded cursor and latest-known refresh. Choose explicit scope/filter/sort, bounded cursor, no counts by default, same-origin secure cookies and CSRF, stale progress labeling, no push required. Consequence: cursor drift and extra scope/size verification, H08/H09/SA15. AD02/08/10/11/13; V04/V06/V09.

## BE-ADR-036 — Contract-first evidence and held integration boundaries
Alternatives: implicit framework-generated API, external service for each interaction, authored OpenAPI plus internal contracts. Choose reviewed OpenAPI 3.1.1 JSON, test catalogue, compatibility/versioning, provider-independent internal seams, H18 procedures and FR-RET-03 excluded, all routes gated. Consequence: maintain spec/implementation conformance and unresolved provider/tool/limits; no deployment. AD12/13; V06/V10. BE07/08 review; no claimed runtime proof.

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
