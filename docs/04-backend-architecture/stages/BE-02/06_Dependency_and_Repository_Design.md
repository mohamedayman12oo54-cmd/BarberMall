# Proposed repository and import boundaries
No directories have been created for the product. The following is a future layout specification. Django app labels/migration graph finalized in BE03; modules can be plain packages if no persistent owner. Avoid forced files for trivial capabilities.
```
barbermall/
  config/                         # settings, urls, WSGI, composition
  modules/
    storefront/
    identity_access/
    tenancy/
    catalog/
    scheduling/
    booking/
    service_operations/
    guest_access/
    commercial/
    privacy/
    accountability/
      [each as needed: public/, application/, domain/, persistence/, migrations/]
  workflows/                      # named cross-owner use cases, ports
  transport/                      # DRF, request adapters, serializers, safe response mapping
  worker/                         # job entry and dispatch; invokes workflows
  platform/                       # transaction/clock/job storage and email/asset adapters, telemetry
  shared/                         # small dependency-free value/contract primitives
  tests/                          # unit, integration, contract, architecture, concurrency, recovery
  docs/                           # authoritative architecture docs and ADRs
```
Optional `models` discovery bridge local to owner Django app; no cross-module business imports in app registration or signal handlers. ORM relationships by declared schema reference may be necessary but are not business interfaces. Framework startup, migrations and serializers never mutate state through automatic signal chains; Django admin read-only by default for protected objects, any authorized mutation delegates named workflow, not direct save/delete/bulk updates. No generic admin superuser authority for commercial operator. CLI/import and maintenance entries restricted and attributable. Exact package location for migrations may be adapted to Django discovery in BE03 without changing ownership.
## Contract discipline
Use explicit named operations and immutable value snapshots (scope, revision, timing, result category), no transport-specific type or ORM objects in public interfaces. Caller must supply resolved actor/proof or purpose-limited internal context and resource IDs; owners derive/check scope from authority, not caller-provided arbitrary tenant. Reads use minimal scoped results; application workflow performs current authorization, owners enforce data scope and projection restrictions. Changes that influence protected facts require active coordination context issued inside transaction; never trust a boolean or user-provided context. Public APIs are internal module contracts, not HTTP endpoints, not publicly callable mutators. No independently committed nested command; exceptions propagate to outer transaction and all effects roll back; never catch a failed DB statement and silently continue. External calls outside transaction; deferred durable intent persisted with initiating decision. Internal contracts use same release; incompatible changes require caller review and migration/backward-compatibility review, not independent network versioning. Exact DTO signatures, error codes, retry budgets, persistence implementation and clock semantics deferred BE04–07.
## Conformance rules and test seams
See 07_Dependency_Rules.csv and 13_Conformance_Plan.csv. Static allowed-import graph is design-level; runtime dynamic calls, model saves, signals, admin, raw SQL and worker paths require review and actual tests. Pure rule tests use injected clock facts without asserting production time guarantees; owner persistence integration uses real PG, transaction/concurrency tests independent connections, security negative tests with synthetic tenants and current grants. Provider fakes test failures without claiming real email delivery. No runtime test executed here.
