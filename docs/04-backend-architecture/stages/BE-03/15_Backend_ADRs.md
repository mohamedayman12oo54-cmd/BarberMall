# BE-ADR-013–018 — proposed with conditions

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
