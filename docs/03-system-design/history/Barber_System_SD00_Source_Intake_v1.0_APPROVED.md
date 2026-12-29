# Barber System — SD-00: Source Intake & Design Boundaries

Version: 1.0 APPROVED — intake and design roadmap only
Date: 2026-12-13
Method: System Design Skill v1.0.0, §§2–5, 8–10
Upstream authorization: BA-SIGNOFF-001 / E-BA-035, 2026-12-13

## 1. Source integrity and authority
All three ZIPs opened and CRC checks passed. All five project documentation SHA-256 values matched the respective PACKAGE_INDEX.md. This verifies the supplied archive contents, not a separate legal signature or field validation.

| ID | Source | SHA-256 of supplied document |
|---|---|---|
| SRC-PD-01 | Barber_System_Product_Discovery_v1.5.md | c69af968ad4f33952367b49397db1c726d2a08c5b77ceeedd4161f24dbdc14d2 |
| SRC-PD-02 | Barber_System_Product_Discovery_Final_Handoff_v1.0.md | 431eb0d10af8ac2ef0e1883acd63906ade73f9dd5bff35781b0b8ff374beb858 |
| SRC-BA-01 | Barber_System_Business_Analysis_v2.16.md | 5a5ed3318e74062930ac16ddbed0b9070e39579d9876aa053635cdc219bfbbfd |
| SRC-BA-02 | Barber_System_Requirements_Baseline_v1.0_APPROVED.md | 5888e4b44136688e1c0b97a9979b1715e8546e90fd44944017b6d0721feee92d |
| SRC-BA-03 | Barber_System_BA06_System_Design_Handoff_v1.0_APPROVED.md | 258accfc02e1d50b3cddbc692fadae4803e4d7f9e03dd5e81e4ce3b89387dcd6 |
| SRC-SD-01 | system-design-skill/SKILL.md v1.0.0 | 41cc54c0fecab7899defa686398b7f8fdcae0da3415172c139c1cf0a40544d2e |

Current business authority: the approved v1.0 baseline, BA-06 v1.0 and latest approved BA decisions in v2.16; PD supplies rationale and evidence. Superseded historical drafts do not override current decisions. The package name BarberMall does not change internal Barber System terminology.

Review scope: full skill and key handoff/baseline content reviewed; historical records inspected for decision chronology, source references and selected high-risk policies. A comprehensive scenario-by-scenario audit and exhaustive historical cross-reference audit have not been completed. Carry these into SD-01/SD-02 as relevant rather than claim verification.

Documentation findings (nonblocking for intake): BA-06 §6 references BA v2.15 for acceptance catalog while the supplied v2.16 and Baseline §8 specify the latest revisions. Use v2.16 as current source, pending any actual semantic conflict review. BA-06 §7 includes historic pending founder signoff wording, superseded by §8 and BA §42. Referenced pre-signoff review copies and kickoff v0.1 were not in the archives; their stated hashes/contents cannot be independently checked. No upstream document edited. No assumption that BA-D-034 exists; BA §42 explicitly says the signoff is not a new policy.

## 2. Product understanding
Standard hosted, tenant-branded, owner-first multi-tenant SaaS for solo, one-branch multi-barber and multi-branch businesses. A shared scheduled-appointment calendar accepts online guests and staff-assisted in-branch guests. Discovery describes informal priority disputes, price ambiguity and branded web presence needs; approximately 3–4 interested prospects are founder-reported, not contracted or validated pilots. One-branch multi-barber is the reference journey, not the only supported business shape.

Core actors: tenant owner, assigned branch operator (optional), online guest, in-branch guest, barber as schedulable resource, platform commercial operator. No compulsory barber/customer accounts. Tenant, branch and verified individual booking boundaries must remain distinct.

Scope includes storefront, catalog, hours, barber eligibility, named/Any Barber, one ordinary or preconfigured composite service, quarter-hour starts, full-duration booking consistency, OTP for online booking and fresh management access, check-in and actual progress, no-show correction, protected agreed terms, manual subscription lapse/renewal, booking-only data and closure/retention direction. Exclusions: standalone queue, precise ETA, forced end or cascading changes, off-grid bypass, dynamic multi-service cart, mandatory buffers, in-branch guest QR self-service, checkout/automatic recurring billing, marketing CRM/SMS/WhatsApp, HR/payroll/inventory, dynamic permission builder, automatic erasure on lapse. Bespoke site work separate.

## 3. Inherited design constraints (not new decisions)
| Invariant | Design obligation | Representative AC references (AC-BA5-) |
|---|---|---|
| INV-01 | No incompatible confirmed allocation for same barber/time across channels, including races | 08,73,74,131 |
| INV-02 | Branch-local :00/:15/:30/:45 start; full agreed duration fits availability | 125–132 |
| INV-03 | Planned vs actual execution separated; no forced finish or downstream cascade | 77–84 |
| INV-04 | Check-in exactly at grace boundary timely; auto-No-Show strictly after | 45–52 |
| INV-05 | Ordinary changes strictly before original scheduled start | 63–68 |
| INV-06 | Confirmed service price/currency/duration retained against catalog edits | 57–62 |
| INV-07 | Tenant/branch/booking authorization; no phone/name proof or marketing use | 21–28,93–108 |
| INV-08 | Ordinary lapse blocks new/rescheduled/replacement bookings, protects prior commitments and eligible cancellation | 85–92,117–124 |
| INV-09 | Lapse distinct from formal closure; legally approved data disposition needed | 109–116 |
| INV-10 | Verified platform-only manual renewal; public informational storefront; narrow owner access after obligations | 133–140 |

33 approved policies, 140 authored acceptance specifications, 0 executed. Preserve latest revisions to AC 44, 50–52. A complete design traceability matrix is a later output.

## 4. Initial architecture driver candidates (not ADRs)
| ID | Concern | Source | Consequence |
|---|---|---|---|
| DR-01 | Booking integrity | INV-01/02, FR-SLOT-02, QR-CONS-01 | Shared authority, concurrency and atomic mutation semantics |
| DR-02 | Scoped authorization/isolation | INV-07, QR-SEC-01, FR-AUTH-01 | Tenant/branch/booking trust boundaries and access decisions |
| DR-03 | Lifecycle/time | INV-03/04/05, QR-TIME-01 | Planned/actual state, clock and conflicting transitions |
| DR-04 | Agreed terms and schedule changes | INV-06, FR-AVL-04, FR-AGR-01 | Historical agreement and safe changes |
| DR-05 | Verified guest access | FR-OTP-01, FR-ACCESS-01, QR-REL-01 | Email failure, verification and abuse control |
| DR-06 | Subscription continuity | INV-08/10, QR-SUB-02/03 | Commercial gating and safe concurrent state transitions |
| DR-07 | Privacy/data lifecycle | INV-07/09, TR-PRIV-01/02 | Purpose limitation, access, retention/closure |
| DR-08 | Operational usability and fair allocation | QR-USAB-01, BA-D-011 | Simple assisted workflow, eligible rotation and review |

DR-01 and DR-02 are inherited first-priority concerns per BA §42.5. No numeric score or service target is asserted.

## 5. Readiness and unresolved items
Design entry: authorized by BA signoff. Architecture approval: not granted. No technology, deployable service count, database, cloud, queue, framework, SLA, throughput, retention days or OTP parameters selected. No coding/procurement/production authorized.

| Item | Status / owner / gate |
|---|---|
| Exact rotation ties and ordering | Design proposal + founder/pilot operator review |
| Branch-local time/DST/midnight and grace ranges | SD and real pilot eligibility; no assumed overnight support |
| OTP sender, delivery, expiry/replay/abuse controls | SD + QA/operations before online pilot |
| Legal jurisdiction, lawful retention/trigger, rights, backup erasure, exceptions | Privacy/legal authority; blocker before live personal data |
| Manual verified renewal procedure and actual operator assignment | Platform operations before pilot |
| Pilot consent and busy-shop walkthrough | Founder + operator before pilot |
| Isolation/concurrency/lifecycle tests | Engineering/QA release gate; 0 executed |
| Workload/cost/capacity targets | Not established in intake; obtain evidence/owner when needed for options |
| Security/fraud suspension, special post-start exception | Not approved; change control if required |

## 6. Approved adaptive work map
SD-00 intake and scope; SD-01 drivers/quality scenarios/context and responsibility boundaries; SD-02 booking-integrity priority flow and competing requests; SD-03 lifecycle/time/assignment; SD-04 logical decomposition and ownership; SD-05 conceptual/logical data model and consistency; SD-06 contracts and runtime flows; SD-07 authorization/security/privacy and subscription continuity (security constraints considered from SD-01 onward); SD-08 deployment/operations/capacity and resilience at design depth; SD-09 design validation, traceability and handoff. The ten-workstream map is now founder-approved under SD-APR-001; it remains adaptive, not a waterfall, and is not a new upstream business policy. ADRs, risks, decisions and review evidence are maintained throughout. Select only useful views/diagrams. Physical implementation and code are outside this phase.

## 7. Decision process / next action
For each consequential choice, record source and driver, alternatives, benefits/costs, failure behavior, security/operational impact, reversibility, proposal, explicit founder decision, validation and affected artifacts. Business change must return through approved change control. Status transitions are Proposed → Accepted/Rejected/Deferred/Superseded; no accepted design ADR yet.

SD-00 approved. SD-01 is open for driver/context review, starting with DR-01. SD-02 will compare mechanisms for shared booking authority. No technical mechanism or new business policy approved.

## 8. Approval and version history

- Approval ID: SD-APR-001 (new documentation identifier).
- Date: 2026-12-13.
- Authority: project founder, explicit approval in conversation.
- Approval statement: «أعتمد SD-00 وخريطة العمل المقترحة رسميًا. وثّق الاعتماد وابدأ SD-01 خطوة بخطوة، وناقش معي أول Architecture Driver.»
- Scope: SD-00 source intake, boundaries, and adaptive ten-workstream roadmap. Candidate drivers and unresolved items are retained; no architecture ADR accepted.
- Supersedes: SD-00 v0.1 DRAFT (preserved unchanged), SHA-256 `4be55d6a9f924761b76ef642010a39ca00c7714e079b23281ff490aa800e3de1`.
- Progress: 1/10 workstreams approved; SD-01 in progress; SD-02–SD-09 pending. This is a workstream count, not effort completion.
- Upstream baselines remain unchanged. Prior review limitations remain open; this signoff does not claim new verification.
