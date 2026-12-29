# Barber System — SD-01 Architecture Drivers & System Context
Version: 0.1 DRAFT | 2026-12-13 | SD-00 approved (SD-APR-001)
Status: DR-01 under founder review. DR-02–DR-08 and system context not yet reviewed/approved in SD-01. No accepted architecture ADR.

## 1. Method and source authority
System Design Skill v1.0.0 §§5.B–D, 7.1, 7.3, 10. Sources: approved Requirements Baseline v1.0 §§5–7; BA-06 approved handoff §§5–6; BA Working Record v2.16 (current acceptance catalog; latest revisions prevail); SD-00 v1.0. The existing BA requirements are binding; new design interpretations/scenarios are proposed, not business policy changes.

## 2. Driver register
| ID | Name | Review status |
|---|---|---|
| DR-01 | Booking Integrity & Concurrency | Under review |
| DR-02 | Tenant, Branch & Booking Isolation | Pending |
| DR-03 | Lifecycle & Time Correctness | Pending |
| DR-04 | Booking Agreement & Schedule Protection | Pending |
| DR-05 | Secure Guest Verification | Pending |
| DR-06 | Subscription Continuity | Pending |
| DR-07 | Privacy & Data Lifecycle | Pending |
| DR-08 | Operational Usability & Fair Assignment | Pending |

## 3. DR-01 — Booking Integrity & Concurrency
- Source/evidence: INV-01/02; FR-BKG-03; FR-SLOT-02; FR-AVL-04; QR-CONS-01; BA-06 §5 booking concurrency and idempotent outcomes; related BA-D-002/020/021/024/031/032/033. Cross-driver links: INV-05/06/08/10, QR-SUB-02/03, FR-AGR-01, FR-OPS-03.
- Concern: committed planned reservations must never overlap incompatibly for the same eligible barber, regardless of booking channel, and related mutations must maintain coherent state. Candidate display and final confirmation are distinct; a displayed candidate is not a reservation guarantee. Both channels obey the same rules.
- Impact: High; existing business priority MUST; evidence confidence Confirmed for business constraints, implementation mechanism unresolved. High design impact; technical feasibility under target workload not yet measured.
- Architectural implications (proposed framing): shared logical booking authority; final validation and mutation must be atomic or equivalently conflict-safe; failure must preserve existing commitments; one logical request should not create duplicate effects under retries; no false confirmation on uncertain/failed outcomes. Authority does not imply one physical database/service. Availability reads may become stale; final success may not be based on stale state alone.
- Decisions affected: logical ownership, consistency boundary, planned interval representation, coordination among booking/schedule/subscription/lifecycle mutations, retry/result contract, recovery and testing.
- Owner/review: founder for design priorities; design team for mechanisms; QA for verification; pilot operator for operational suitability. No real workload or latency target approved.
- Open: mechanism selection and scope of conflict coordination (SD-02); idempotency identity/lifetime and unknown-result handling (SD-02/06); lifecycle edge ordering (SD-03); time representation (SD-03/05); quantitative performance and workload (SD-08 or earlier if needed). No slot-hold/priority policy assumed. If required, escalate for explicit approval.

## 4. Quality attribute scenarios (proposed SD records, inherited expected outcomes)
| ID | Source / stimulus | Environment / affected artifact | Expected response | Measure / source | Status |
|---|---|---|---|---|---|
| QAS-01 | Verified online guest and authorized operator concurrently confirm incompatible intervals for one eligible barber | Normal concurrent operation; authoritative planned reservations | At most one incompatible confirmation; unsuccessful attempt has unavailable/retry outcome, no change to successful reservation | Zero incompatible confirmed overlaps; AC-BA5-08/74/131 | Business expectation confirmed; SD framing pending; not executed |
| QAS-02 | Guest/operator requests a different on-grid start overlapping an existing reservation | Normal operation; full agreed interval | Reject overlapping interval even when start values differ | Zero incompatible overlaps; existing booking unchanged; AC-BA5-129, INV-02 | Same |
| QAS-03 | Authorized eligible pre-start reschedule conflicts with competing allocation | Concurrent update; original booking and target interval | Revalidate target; failed reschedule preserves original commitment and agreed terms; no partial mutation | Zero lost originals from failed moves; zero incompatible overlaps; AC-BA5-76, FR-SLOT-02 | Same |
| QAS-04 | Owner schedule edit races with overlapping online/assisted confirmation | Normal concurrency; effective schedule and reservation authority | Reject or revalidate conflicting action; never commit contradictory schedule and booking | Zero newly invalid confirmed intervals due to jointly committed conflicting edits; AC-BA5-56, FR-AVL-04 | Same |
| QAS-05 | New/rescheduled booking races with subscription lapse or verified renewal | Commercial transition; final booking eligibility | No confirmation while lapsed; renewal must be authorized/committed and booking checks pass; existing obligations protected | Zero unauthorized new/rescheduled confirmations; AC-BA5-124/138, INV-08/10 | Same |
| QAS-06 | Same logical confirmation retried after response loss | Degraded communication; booking result and mutation | Proposed design validation: recover a coherent outcome without duplicate booking effect or false success; identity and protocol TBD | At most one logical booking effect per identified operation; BA-06 §5 idempotent outcomes; additional design-derived test, not an existing numbered BA acceptance case | Candidate; not executed |

All scenario measures above are safety/correctness criteria, not measured system performance. Response latency, workload, retry budget and operational targets TBD, owner founder/design team with pilot evidence. No new numeric SLA. QAS-05/06 cross-link to DR-06/SD-06; check-in/no-show/correction races remain covered by DR-03 later and are not waived here.

## 5. Design direction for discussion (not selected mechanism)
Strict conflict-safe final confirmation with one logical authoritative model is required. Independently confirming in each channel and reconciling overlaps later violates the baseline. A shared final guard can be designed through transactional coordination or serialized conflict-domain commands (or justified equivalent); both must protect all relevant mutation paths, failures and scope boundaries. Transactional coordination may reduce moving parts but creates contention and retry considerations; serialized commands can simplify ordering but introduce coordination, recovery and potential queue latency. Neither is chosen here; compare concrete options in SD-02 after sufficient context. No implementation or stack selection.

## 6. Review gate
SD-REV-001: approve DR-01 as a high-impact mandatory architecture driver, with proposed shared-authority/final conflict-safe framing and QAS-01–06 as initial validation scenarios (QAS-06 remains design-derived, protocol TBD). This is not a new business policy or architecture-pattern ADR. Founder may request revisions. Next upon approval: record result/version, then DR-02. SD-01 completion also requires context/responsibility views and remaining driver review. All inherited 140 acceptance specifications remain unexecuted; no validation claim.
