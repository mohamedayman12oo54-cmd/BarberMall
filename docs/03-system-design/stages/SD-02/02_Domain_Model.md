# Domain and logical data model
R01 public projection is derived from R02/R03/R08 and has no private booking truth. R04 offers derived availability, not inventory of preallocated 15-minute rows. R05 owns Appointment, CommitmentRevision, BookingAgreement, BookingContact, RotationState, OperationOutcome. R06 owns actual service facts but no independent lifecycle. R02 owns tenant/branch/barber/grants/grace; R03 owns current offer and eligibility; R08 commercial state; R07 proof; R09 disposition; R10 audit. See entity catalogue. IDs are logical keys, not physical SQL. Every private relationship must preserve tenant scope, branch assignment and current authorization. Stable booking identity across successful time-only reschedule is a candidate; historical revisions append, never overwrite agreement. A correction replacement is a separately accepted new commitment linked to original no-show; an original restore is not a new booking. Contact data belongs to booking, not shared marketing/customer directory. Keep only needed historical information subject to approved legal retention; immutable while legitimately retained does not mean retained forever.

```mermaid
erDiagram
 TENANT ||--o{ BRANCH : contains
 TENANT ||--o{ STAFF_GRANT : grants
 TENANT ||--o{ GRACE_POLICY_REVISION : configures
 TENANT ||--|| COMMERCIAL_STATE : has
 COMMERCIAL_STATE ||--o{ RENEWAL_EVIDENCE : records
 BRANCH ||--o{ BARBER_PROFILE : has
 TENANT ||--o{ SERVICE_OFFER : owns
 SERVICE_OFFER ||--|{ OFFER_REVISION : versions
 BARBER_PROFILE ||--o{ SERVICE_ELIGIBILITY : qualifies
 SERVICE_OFFER ||--o{ SERVICE_ELIGIBILITY : for
 BRANCH ||--o{ SCHEDULE_POLICY : defines
 BARBER_PROFILE ||--o{ ABSENCE_WINDOW : excludes
 BRANCH ||--o{ APPOINTMENT : books
 APPOINTMENT ||--|{ COMMITMENT_REVISION : history
 BARBER_PROFILE ||--o{ COMMITMENT_REVISION : assigned
 APPOINTMENT ||--|{ BOOKING_AGREEMENT : accepts
 BOOKING_AGREEMENT ||--o{ COMMITMENT_REVISION : applies
 OFFER_REVISION ||--o{ BOOKING_AGREEMENT : source
 APPOINTMENT ||--|| BOOKING_CONTACT : contact
 APPOINTMENT ||--o{ ACTUAL_SERVICE_FACT : records
 BRANCH ||--o| ROTATION_STATE : tracks
 APPOINTMENT o|--o{ VERIFICATION_EVIDENCE : scoped
 APPOINTMENT o|--o{ OPERATION_OUTCOME : references
 TENANT ||--o{ AUDIT_EVIDENCE : records
 TENANT ||--o{ DISPOSITION_CASE : governs
```
## Cardinality clarifications
A confirmed appointment has exactly one current commitment and agreement and one assigned barber. Proposed/failed requests are not confirmed appointments. An offer may have many revisions; one ordinary/composite offer per booking; component descriptions are catalog metadata, no independent reservations. A branch can have zero barbers; only eligible resources offered. A barber's authoritative identity must cover all incompatible commitments; if shared staffing across branches is later approved, cross-branch overlap must be enforced on the same real resource, not duplicated IDs. Current MVP branch-associated resource model does not assert shared staffing policy. Schedule policies may target branch or barber; absences constrained by actual scope. Proof may be request-bound before booking exists or booking-bound for management; actual security lifecycle deferred. Operation outcomes may refer to no booking (definitive refusal). Audit references are minimal; no universal PII duplication. Data lifecycle/closure workflow and legal terms remain held.
## Invariants / queries
INV01/02: all active protected current planned intervals for same resource mutually nonoverlap and fit effective availability when committed; owner edits must not invalidate protected reservations. INV03/04: plan independent of actual timestamps; recorded arrival protects against expiry. INV05/06: authoritative time cutoff, immutable agreement revision. INV07–10: scoped relationships, current authorization, commercial state and obligations; lapse distinct from closure. Queries: public offer view, eligible full-duration starts, branch booking calendar, guest booking-scoped progress, impacted commitments for schedule edits, due unarrived bookings, outstanding obligations, rotation cursor, operation outcome. Read models must not become new sources of truth. No indexes or physical persistence selected.
