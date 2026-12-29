# Booking interactions (logical sequence, not APIs)
```mermaid
sequenceDiagram
 participant G as Guest or staff
 participant A as R04 Availability
 participant V as R07 Proof / R02 Staff authority
 participant C as R05 Commitment authority
 participant F as R02 R03 R04 R08 authoritative facts
 G->>A: Browse service and candidate starts
 A-->>G: Advisory candidates
 G->>V: Obtain required proof / staff authorization
 G->>C: Confirm intent + accepted terms + operation identity
 C->>F: Atomic coordinated revalidation
 C->>V: Validate current scoped proof or grant
 alt All guards pass
 C->>C: Commit appointment, agreement, allocation, outcome, evidence
 C-->>G: Confirmed result
 else Conflict, stale terms or disallowed
 C-->>G: No commitment; reason or new offer for acceptance
 end
```
No slot held merely by OTP request or availability read; valid proof never guarantees slot. Online mandatory display name/mobile/email and verified email; assisted name/mobile required, email optional, no independent guest QR. Named/manual only requested eligible resource; automatic rotation selects eligible current resource. Availability conflict and expired subscription do not create commitment. Proof scope and security contract SD03.

```mermaid
sequenceDiagram
 participant U as Authorized actor
 participant C as R05
 participant F as Current facts
 U->>C: Reschedule booking/version and accepted new proposal
 C->>F: Validate current scope, state, cutoff, commercial eligibility and full interval
 alt New slot and all guards valid
 C->>C: Atomically replace allocation + append revision + outcome
 C-->>U: New committed schedule
 else Any guard fails
 C-->>U: Original remains unchanged
 end
```
## Operational exception pathways
Cancel before scheduled start only, including eligible prior bookings during lapse. Check-in distinct from service start; on-deadline arrival protects against No-Show even if prior haircut still active. No-show worker can evaluate after deadline, never force service end. Correcting wrong no-show requires verified attendance and reason, original still operably feasible and no overlap. Restore original agreement only; alternative requires affirmative consent and active commercial state; separate linked new booking, original history preserved. A correction does not assert an elapsed interval is newly bookable. Physical ability to serve must be confirmed by authorized staff; exact feasibility guard for partially elapsed original interval and missed check-in remains SD03/pilot. When uncertainty exists refuse automatic restore; no displacement. Schedule edit checks all affected branch/barber commitments, rejects whole conflicting proposal. Commercial lapse blocks C01/C02/new alternative, preserves approved old obligations; public info remains. R08 verifies renewal, no owner toggle. Privacy/closure/access scope, detailed state machine, OTP and failure contracts continue SD03. All cases remain unexecuted as system tests.
