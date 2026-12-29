# Seven proposed ADRs — pending SD03 approval

## SD-ADR-014 — Scoped fixed-role and resource authorization
Context: SEC01–04; approved BA/SD01/SD02 constraints apply.
Alternative considered: Roles alone / unrestricted platform admin.
Decision candidate: Current scoped grant + object/action/purpose/eligibility guards; no dynamic builder.
Consequences / validation: More checks at authoritative decision; negative tests and revocation races required.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-015 — Purpose-bound guest verification and expiring access
Context: RT01–03; approved BA/SD01/SD02 constraints apply.
Alternative considered: Universal customer account / phone or email presence alone.
Decision candidate: Separate confirmation proof and fresh booking management session; original verified email only; no assisted self-service.
Consequences / validation: Email dependence; bounded parameters and delivery/recovery gates.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-016 — Single lifecycle authority and actual-fact separation
Context: LC01–03; approved BA/SD01/SD02 constraints apply.
Alternative considered: Independent operational state / queue engine.
Decision candidate: R05 authoritative state with atomic actual facts; strict transition and timing guards; no general override.
Consequences / validation: Unsettled early/exception policies stay held; state/concurrency tests.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-017 — Effective commercial eligibility and obligation-scoped access
Context: LC04 RT07; approved BA/SD01/SD02 constraints apply.
Alternative considered: Simple active boolean / blanket expiry lockout.
Decision candidate: Effective expiry + authoritative outstanding obligation projection; manual verified renewal.
Consequences / validation: Narrow access changes with settlement; correction-after-final-lapse policy held.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-018 — Bounded runtime collaboration and reconciliation
Context: RT01–10; approved BA/SD01/SD02 constraints apply.
Alternative considered: Always asynchronous / external work within transaction.
Decision candidate: Authoritative synchronous decisions; deferred non-authoritative delivery/evaluation; unknown-outcome reconciliation.
Consequences / validation: Requires durable evidence and recovery; scheduler/delivery topology SD04.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-019 — Privacy-minimized accountability and gated disposition
Context: GOV; approved BA/SD01/SD02 constraints apply.
Alternative considered: Broad logs / automatic deletion on lapse.
Decision candidate: Minimal scoped audit and approved closure/disposition; protect retained records.
Consequences / validation: Legal and backup approvals required; conditional export not implemented.
Status: PROPOSED; does not resolve open business policies or implementation details.

## SD-ADR-020 — Latest-known progress without queue semantics
Context: RT05; approved BA/SD01/SD02 constraints apply.
Alternative considered: Precise ETA / realtime queue or automatic cascading.
Decision candidate: Scoped own status and last recorded timestamp; staff records actual events; bounded refresh candidate.
Consequences / validation: Freshness/usability and busy shop pilot measurements pending.
Status: PROPOSED; does not resolve open business policies or implementation details.
