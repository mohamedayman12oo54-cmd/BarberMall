# Proposed backend ADRs — BE-ADR-007–012

All proposed with conditions; Founder approval required. Refine approved SD and BE01; no new product policy.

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
