# Approved Architecture Decision Register
All 28 records retain original wording and rationale. Historical PROPOSED labels in source excerpts describe the time of review, not present status. Approval scope is architecture direction only, with all stated holds. No supersession of business baseline.

## SD-ADR-001 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:34`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-001 | One logical appointment/commitment authority R05 shared across channels (AD-01) | Independent channel calendars violate shared model unless one authority anyway | R04/R03/R08/R02 must coordinate decisive facts; QAS-01/02/04/10/19; physical mechanism open |
```

## SD-ADR-002 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:35`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-002 | Logical authorization scopes tenant, branch, booking and separate commercial privilege (AD-02/06/07) | Global role alone cannot enforce object access; shared infrastructure not authority | Trust boundary tests QAS-03/11/13/14; implementation choice SD-03/04 |
```

## SD-ADR-003 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:36`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-003 | Distinguish planned agreement from actual events; one lifecycle authority (AD-03/04/05) | Treating planned finish as physical finish or independent queue violates INV-03 | R05/R06 collaboration; QAS-06–09; detailed state transitions later |
```

## SD-ADR-004 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:37`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-004 | External email delivery only confirmed integration capability; renewal manual (AD-06/07) | Payment gateway/marketing channels add unapproved scope; email delivery ≠ proof | Provider failure handling QAS-11/12/13; vendor unselected |
```

## SD-ADR-005 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:38`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-005 | Adopt R01–R10 as logical ownership model, defer physical decomposition (AD-11/12/13) | Premature service-per-domain creates needless irreversible coupling; unstructured ownership unclear | Review boundaries for consistency and change; QAS-18/19/22; SD-04 options |
```

## SD-ADR-006 — SD-SIGNOFF-002
Source: `SD-01/06_Workload_Tradeoffs_and_Decisions.md:39`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-006 | No invented numerical quality or retention targets; use scenario measures and evidence gates (AD-08/10/13) | Arbitrary SLA and retention values misrepresent requirements | QAS-15/17/20/21; unresolved values explicitly assigned |
```

## SD-ADR-007 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:4`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-007 | Exact half-open intervals, local grid, full fit; no rounding | Slot bucket rounding creates hidden buffers; absolute instants + local context, ambiguous time held | QAS04/05; AC69–76/125–132 |
```

## SD-ADR-008 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:5`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-008 | Stable appointment + immutable agreement/commitment revisions | In-place overwrite loses terms/history; full event sourcing unnecessary | QAS02/09; AC57–62/76 |
```

## SD-ADR-009 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:6`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-009 | Branch circular rotation, cursor advance on committed auto selection only | Fixed first bias, per-service or least-loaded higher complexity; pilot validate fairness | QAS16; AC09/10/42 |
```

## SD-ADR-010 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:7`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-010 | One atomic coordinated commitment boundary with serializable-equivalent guards | Separate channel calendars or compensation risk broken promises; physical choice deferred | QAS01/02/06/08/10/19; AC08/44/56/74/124/131 |
```

## SD-ADR-011 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:8`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-011 | Scoped operation identity and atomic effect/outcome; reconcile unknown | Blind retry duplicates effects; unbounded retention not promised | QAS19; AC68/74/76/124 |
```

## SD-ADR-012 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:9`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-012 | Versioned authoritative time/policy and separate actual facts | Client clocks or inferred progress unsafe; grace applicability separate founder/pilot decision | QAS05/06/07/08; AC45–52/77–84 |
```

## SD-ADR-013 — SD-SIGNOFF-003
Source: `SD-02/06_Architecture_Decisions.md:10`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

```text
| SD-ADR-013 | Protect current obligations in schedule edits and commercial changes | Auto cascading/replacement conflicts with BA; whole edit rejected if conflict | QAS04/10/11; AC44/53–56/117–124 |
```

## SD-ADR-014 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:3`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-014 — Scoped fixed-role and resource authorization
Context: SEC01–04; approved BA/SD01/SD02 constraints apply.
Alternative considered: Roles alone / unrestricted platform admin.
Decision candidate: Current scoped grant + object/action/purpose/eligibility guards; no dynamic builder.
Consequences / validation: More checks at authoritative decision; negative tests and revocation races required.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-015 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:10`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-015 — Purpose-bound guest verification and expiring access
Context: RT01–03; approved BA/SD01/SD02 constraints apply.
Alternative considered: Universal customer account / phone or email presence alone.
Decision candidate: Separate confirmation proof and fresh booking management session; original verified email only; no assisted self-service.
Consequences / validation: Email dependence; bounded parameters and delivery/recovery gates.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-016 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:17`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-016 — Single lifecycle authority and actual-fact separation
Context: LC01–03; approved BA/SD01/SD02 constraints apply.
Alternative considered: Independent operational state / queue engine.
Decision candidate: R05 authoritative state with atomic actual facts; strict transition and timing guards; no general override.
Consequences / validation: Unsettled early/exception policies stay held; state/concurrency tests.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-017 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:24`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-017 — Effective commercial eligibility and obligation-scoped access
Context: LC04 RT07; approved BA/SD01/SD02 constraints apply.
Alternative considered: Simple active boolean / blanket expiry lockout.
Decision candidate: Effective expiry + authoritative outstanding obligation projection; manual verified renewal.
Consequences / validation: Narrow access changes with settlement; correction-after-final-lapse policy held.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-018 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:31`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-018 — Bounded runtime collaboration and reconciliation
Context: RT01–10; approved BA/SD01/SD02 constraints apply.
Alternative considered: Always asynchronous / external work within transaction.
Decision candidate: Authoritative synchronous decisions; deferred non-authoritative delivery/evaluation; unknown-outcome reconciliation.
Consequences / validation: Requires durable evidence and recovery; scheduler/delivery topology SD04.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-019 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:38`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-019 — Privacy-minimized accountability and gated disposition
Context: GOV; approved BA/SD01/SD02 constraints apply.
Alternative considered: Broad logs / automatic deletion on lapse.
Decision candidate: Minimal scoped audit and approved closure/disposition; protect retained records.
Consequences / validation: Legal and backup approvals required; conditional export not implemented.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-020 — SD-SIGNOFF-004
Source: `SD-03/10_Architecture_Decisions.md:45`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-020 — Latest-known progress without queue semantics
Context: RT05; approved BA/SD01/SD02 constraints apply.
Alternative considered: Precise ETA / realtime queue or automatic cascading.
Decision candidate: Scoped own status and last recorded timestamp; staff records actual events; bounded refresh candidate.
Consequences / validation: Freshness/usability and busy shop pilot measurements pending.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-021 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:3`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-021 — Modular monolith with explicit logical ownership
Context: AD-01 AD-04 AD-05 AD-11 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Unstructured monolith; coarse services; microservices; serverless decomposition.
Decision: One codebase and release, explicit R01–R10 owner interfaces, shared transaction boundary; web and worker roles.
Consequences: Lower coordination burden; shared release/blast radius; enforce dependency boundaries.
Validation: QAS-01 02 07 09 18 19 22; conformance review and actual integration tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-022 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:11`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-022 — Shared relational tenancy and scoped persistence
Context: AD-02 AD-08 AD-11 AD-13. Prior ADR001–020 unchanged.
Alternatives: Schema per tenant; DB per tenant; hybrid.
Decision: Shared schema with constrained tenant identity, scoped data access and DB defense in depth; separated privileged identities.
Consequences: Lower provisioning overhead; cross-tenant risk and shared recovery require tests and legal gate.
Validation: QAS-03 13 14 15 18 21; negative and restore tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-023 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:19`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-023 — Single authoritative relational primary and derived views
Context: AD-01 AD-03 AD-05 AD-06 AD-12. Prior ADR001–020 unchanged.
Alternatives: Document-only; distributed authoritative stores; separate read store.
Decision: ACID relational primary; PostgreSQL preferred candidate, version/provider gate; exact active-interval protection; public/read views derived.
Consequences: Single primary failure domain; constraints/versioning must be verified, no physical schema yet.
Validation: QAS-01 02 04 05 09 10 19 21; engine proof.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-024 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:27`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-024 — Tenant-coordinated atomic mutations
Context: AD-01 AD-02 AD-03 AD-04 AD-06 AD-09 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Resource locks; optimistic SERIALIZABLE; application locks; saga.
Decision: DB-backed tenant guard, fresh decisive facts, active non-overlap enforcement, version and outcome/audit atomic; global revocation coordination explicit.
Consequences: Conservative throughput; time boundary between decision and commit remains proof/interpretation gate.
Validation: QAS-01 02 03 04 06 08 10 11 16 19 20; real concurrent transactions and clock cases.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-025 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:35`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-025 — Same-release durable background work
Context: AD-04 AD-07 AD-10 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Inline mail; broker; workflow engine.
Decision: Separate worker using durable primary-backed intents and bounded due scan; current domain guards; scoped idempotent processing.
Consequences: DB load/lease recovery, possible duplicate external delivery; no network in critical transactions.
Validation: QAS-06 12 17 19 20; provider and worker crash tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-026 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:43`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-026 — Revocable sessions and bounded external adapters
Context: AD-02 AD-07 AD-08 AD-11 AD-12. Prior ADR001–020 unchanged.
Alternatives: Stateless long-lived tokens; independent customer accounts; embedded asset binaries.
Decision: Server-managed revocable staff and scoped guest sessions; transactional email adapter and durable scoped assets; no provider chosen.
Consequences: Requires credential/recovery policy, delivery/asset checks, shared persistence, protected media.
Validation: QAS-03 12 13 14 18; security/provider tests.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-027 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:51`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-027 — Minimal recoverable deployment and operational separation
Context: AD-02 AD-08 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Single unprotected host; full HA multi-region; orchestration cluster.
Decision: Initially web + worker, one primary, durable assets, protected backups, separate synthetic environments; prefer managed where feasible.
Consequences: Single failure domains; RPO/RTO, legal residency, budget and drills required.
Validation: QAS-15 19 20 21; backup restore and cost review.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.

## SD-ADR-028 — SD-SIGNOFF-005
Source: `SD-04/07_Architecture_Decisions.md:59`. Current status: APPROVED_WITH_RETAINED_CONDITIONS. Original record:

## SD-ADR-028 — Evidence-triggered scaling and evolution
Context: AD-09 AD-10 AD-11 AD-12 AD-13. Prior ADR001–020 unchanged.
Alternatives: Premature cache, queue, service split, replica or HA.
Decision: Measure capacity, contention, delivery, cost and freshness; scale only on observed bottleneck or approved requirement.
Consequences: No numeric SLA claim; further ADRs when justified.
Validation: QAS-16 17 18 20 21 22; benchmark and operator pilot.
Status: PROPOSED; no business policy, implementation or launch approval. Supersedes: none.
