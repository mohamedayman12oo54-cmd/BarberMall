# SD-04 ADRs — PROPOSED, all subject to single SD04 approval

## SD-ADR-021 — Modular monolith with explicit logical ownership
Context: AD-01 AD-04 AD-05 AD-11 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Unstructured monolith; coarse services; microservices; serverless decomposition.
Decision: One codebase and release, explicit R01–R10 owner interfaces, shared transaction boundary; web and worker roles.
Consequences: Lower coordination burden; shared release/blast radius; enforce dependency boundaries.
Validation: QAS-01 02 07 09 18 19 22; conformance review and actual integration tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-022 — Shared relational tenancy and scoped persistence
Context: AD-02 AD-08 AD-11 AD-13. Prior ADR001–020 unchanged.
Alternatives: Schema per tenant; DB per tenant; hybrid.
Decision: Shared schema with constrained tenant identity, scoped data access and DB defense in depth; separated privileged identities.
Consequences: Lower provisioning overhead; cross-tenant risk and shared recovery require tests and legal gate.
Validation: QAS-03 13 14 15 18 21; negative and restore tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-023 — Single authoritative relational primary and derived views
Context: AD-01 AD-03 AD-05 AD-06 AD-12. Prior ADR001–020 unchanged.
Alternatives: Document-only; distributed authoritative stores; separate read store.
Decision: ACID relational primary; PostgreSQL preferred candidate, version/provider gate; exact active-interval protection; public/read views derived.
Consequences: Single primary failure domain; constraints/versioning must be verified, no physical schema yet.
Validation: QAS-01 02 04 05 09 10 19 21; engine proof.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-024 — Tenant-coordinated atomic mutations
Context: AD-01 AD-02 AD-03 AD-04 AD-06 AD-09 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Resource locks; optimistic SERIALIZABLE; application locks; saga.
Decision: DB-backed tenant guard, fresh decisive facts, active non-overlap enforcement, version and outcome/audit atomic; global revocation coordination explicit.
Consequences: Conservative throughput; time boundary between decision and commit remains proof/interpretation gate.
Validation: QAS-01 02 03 04 06 08 10 11 16 19 20; real concurrent transactions and clock cases.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-025 — Same-release durable background work
Context: AD-04 AD-07 AD-10 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Inline mail; broker; workflow engine.
Decision: Separate worker using durable primary-backed intents and bounded due scan; current domain guards; scoped idempotent processing.
Consequences: DB load/lease recovery, possible duplicate external delivery; no network in critical transactions.
Validation: QAS-06 12 17 19 20; provider and worker crash tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-026 — Revocable sessions and bounded external adapters
Context: AD-02 AD-07 AD-08 AD-11 AD-12. Prior ADR001–020 unchanged.
Alternatives: Stateless long-lived tokens; independent customer accounts; embedded asset binaries.
Decision: Server-managed revocable staff and scoped guest sessions; transactional email adapter and durable scoped assets; no provider chosen.
Consequences: Requires credential/recovery policy, delivery/asset checks, shared persistence, protected media.
Validation: QAS-03 12 13 14 18; security/provider tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-027 — Minimal recoverable deployment and operational separation
Context: AD-02 AD-08 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Single unprotected host; full HA multi-region; orchestration cluster.
Decision: Initially web + worker, one primary, durable assets, protected backups, separate synthetic environments; prefer managed where feasible.
Consequences: Single failure domains; RPO/RTO, legal residency, budget and drills required.
Validation: QAS-15 19 20 21; backup restore and cost review.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-028 — Evidence-triggered scaling and evolution
Context: AD-09 AD-10 AD-11 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Premature cache, queue, service split, replica or HA.
Decision: Measure capacity, contention, delivery, cost and freshness; scale only on observed bottleneck or approved requirement.
Consequences: No numeric SLA claim; further ADRs when justified.
Validation: QAS-16 17 18 20 21 22; benchmark and operator pilot.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.
