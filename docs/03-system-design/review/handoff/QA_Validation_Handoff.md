# QA and verification handoff
No actual working system has been tested. BA 140 acceptance specifications and 22 QAS are unexecuted. 66 abstract checks rerun in SD05 only test isolated predicates. Preserve original text/IDs and use latest revisions 44/50–52, with approved SD00 inclusive opening and AC82 linkage. Conditional FR-RET-03 not required product delivery until approved. Annotated historical AC18/20/69/89 are interpreted by latest approved BA, not silently rewritten.
## Evidence plan
Use `registers/Acceptance_Semantic_Review.csv`, `Requirement_Semantic_Review.csv`, `Quality_Scenario_Review.csv`, `Validation_Plan.csv` and `Scenario_Walkthroughs.csv`. Each executable test records source AC/QAS/INV, environment/version, fixture, preconditions, action and expected assertions, actual evidence, pass/fail/blocked status, defect link and rerun after fix. Do not mark desk-aligned as test-passed; blocked until required policy and actual environment exist. Use synthetic tenant A/B, assigned/unassigned branches, online/assisted guests, named/auto barbers; valid scoped identities in authorized isolated environment.
| Package | Required real verification |
|---|---|
| V01 | Concurrent real DB requests across web/worker or independent connections; overlap 40min/adjacent/off-grid/gaps/full fit; atomic old/new allocation and rotation, compare same-resource vs independent tenants |
| V02 | Both orderings of schedule/catalog/grant/lapse/renewal changes vs booking; current facts after guard; no incompatible state; multi-tenant identity revocation |
| V03 | Exact start/grace equality, wait across deadline and deliberate commit delay, clock/timezone/midnight supported cases; no silent reinterpretation |
| V04 | Negative authorized test fixtures for tenant/branch/booking scope, revoked grants, platform commercial boundary, derived/public projections, media, jobs, pooled connections, audit and backup access |
| V05 | Same semantic operation and conflicting payload, duplicate concurrency, rollback, lost acknowledgment, restart/claim recovery; at-most-one within approved horizon |
| V06 | Real test sender/delivery, provider failure/unknown, purpose/email binding and expiration, resend/attempt/recovery policy, no booking without proof |
| V07 | Full lifecycle, actual overrun, check-in/no-show ordering, correction feasibility, no cascade; operator tasks and rotation with consented pilot after legal gate |
| V08 | Isolated DB+asset restore, later grants/outcomes/disposition reconciliation, schema migration/rollback rehearsal; approved recovery objectives |
| V09 | Exploratory 2/5/10/20 contention, independent tenant mix, reads/writes/mail/jobs, latency/lock wait/lag/throughput/cost; targets approved before judging performance |
| V10 | Conformance to owner interfaces and scoped access; standard storefront for all three topologies; regression/change-impact review |
## Release decisions
Critical correctness invariants require zero observed incompatible confirmations, unauthorized effects/disclosure and forbidden state transitions in the approved suite; no claim of universal proof from testing alone. Resolve H14/H17 before affected releases. No numerical SLA or coverage threshold invented. Founder/operator approves usability/exception policy, privacy reviewer approves lawful handling, Ops owns recovery/delivery evidence. Report all failures and blocked cases. Test signoff separate from pilot/production approval.
