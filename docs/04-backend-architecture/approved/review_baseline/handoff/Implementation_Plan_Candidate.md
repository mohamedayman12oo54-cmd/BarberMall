# Dependency-aware implementation plan — proposal, NOT AUTHORIZED
Read Implementation_Work_Packages.csv as the controlling scope, dependencies, acceptance evidence and role placeholders. IP00–IP10 are work packages, not committed sprint dates or effort estimates. BE-SIGNOFF-008 would approve design only. Implementation scope and plan need express separate approval, and any technical spike, tool installation, infrastructure, migration or live data requires its own permitted scope. H16 exact schema before physical implementation; IP02 includes authorized schema validation planning, not permission to implement all unresolved tables. H14 policy/proof may be investigated in isolated synthetic proof before enabling affected workflows; no implicit new deadline interpretation. H17 and H20 require evidence before private/live mutations. No code is included or executed here.
## Dependencies and execution gates
```mermaid
flowchart TD
 IP00 --> IP01 --> IP02 --> IP03 --> IP04 --> IP05
 IP05 --> IP06
 IP05 --> IP07
 IP03 --> IP07
 IP06 --> IP08
 IP06 --> IP09
 IP07 --> IP09
 IP08 --> IP10
 IP09 --> IP10
```
IP00 policy/authority work may proceed in parallel with document-only frontend design, but neither authorizes runtime changes. IP06 contracts and IP07 jobs can be developed in parallel only after shared transaction and data/authority prerequisites; integrate against same release. Documentation, QA case refinement and policy decisions can run concurrently under their authorization. Sequence is conservative; revise via change control, no fabricated time estimates. Owners remain roles until explicitly assigned.
## CI/CD and quality
After authorization, lock exact supported dependency versions and environment, use synthetic fixtures only. Establish automated domain unit, database/migration, independent-connection concurrency, scoped authorization, API schema/contract, end-to-end and fault-injection suites. Use real PostgreSQL for engine constraints and concurrency, not SQLite. Keep runtime identities non-owner and migration identity separate; inspect DB catalog and RLS, no raw secrets in CI logs; no real credentials or personal data in test artifacts. Include import-boundary checks, owner-write review, artifact/version parity, approved CI runner and dependency/security maintenance. Fail the affected increment on missing evidence. Full OpenAPI validation and route-specific error/field review before implementing contract clients. Reconcile duplicate verification records into a runnable test catalogue with evidence IDs and expected assertions, rather than inflate totals. V01–10 are acceptance packages; no test is marked executed by this plan.
## Release / rollback / recovery
Future release only after explicit pilot decision, legal/privacy review and approval of workload/cost/config, designated commercial/operational staff, all applicable policy and critical proof gates. Fresh synthetic staging rehearsal; compatible schema and web/worker release, quiesce incompatible writes and reconcile claims/commits, verify migration and rollback/forward-fix plan, restore drill and scoped health. On failure hold affected routes, preserve committed facts, use current authorization and reconcile; no blind rollback of business data or repeated uncertain sends. Reopen only with attributable evidence. No production data or actual provisioning authorized.
## Definition of ready / done
Ready: authorized bounded scope, exact dependency/environment proof, relevant schema/contract decision and hold state, assigned accountable roles, defined evidence and synthetic fixtures. Done: code/DDL only in authorized increment; automated behavior/negative/consistency and failure evidence; source trace, explicit unverified items and reviewed migration/rollback; documented change control, acceptance by responsible owner. Design closure is distinct from implementation done and live release. H05 blocks real personal data; H12/H13 exclude unapproved features; unresolved H14/H17/H20 block affected release. H07/H09/H11 need actual field evidence; do not claim pilot demand or performance.
