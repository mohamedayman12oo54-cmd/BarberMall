# Barber System — MVP Requirements Baseline v1.0 — APPROVED

**Version:** 1.0 — **FOUNDER APPROVED / BASELINED** (2026-12-13; see §10)  
**Prepared:** 2026-12-13  
**Phase:** Business Analysis — **CLOSED**; source of truth for System Design initiation  
**Business decision authority:** founder/product owner; pilot-operator validation and privacy/legal approval are separate responsibilities.  
**Cumulative authoritative sources:** `Barber_System_Business_Analysis_v2.16.md` (full decisions `BA-D-001…033`, business rules, and written `AC-BA5-01…140`), `Barber_System_Requirements_Baseline_Candidate_v0.14.md` (historical candidate chronology), and Product Discovery final handoff as referenced by the Working Record.  
**Evidentiary status:** 33 founder-approved BA policies; **140 written acceptance specifications, ZERO executed**; live operator validation, email service validation, privacy/legal approval and production readiness **not proven**.  
**Signoff gate:** **PASSED — explicit founder approval of this v1.0 Requirements Baseline AND BA-06 v1.0 handoff received 2026-12-13** (`E-BA-035 / BA-SIGNOFF-001`). Approval authorizes System Design, **not** coding, legal compliance claims, pilot readiness or launch.

## 1. Decision control and current source of truth

- Founder approval **`E-BA-034 / BA-D-033`** closes all three BA-06 draft commercial questions `H-01/H-02/H-03`: platform-authorized manual verified subscription reactivation, public informational storefront while expired with bookings clearly unavailable, and limited expired owner status/renewal access after last prior booking obligation.
- `BA-D-032` keeps initial **15-minute clock-aligned** start grid (`:00/:15/:30/:45`) with no bypass. `BA-D-026` ensures a planned appointment, **not** a hard actual haircut end-time or independent queue engine.
- `BA-D-027/031` protect old bookings and eligible pre-start cancellation during ordinary lapse; all new and rescheduled bookings are suspended until authorized reactivation.
- `BA-D-028/029/030` require minimum display-name contact, **booking-only data use**, and controlled finite deletion/retention **direction**, without inventing actual legal periods.
- **No old 'OPEN H-01/H-02/H-03' label controls the product after this v1.0 review.** Historical prior drafts remain audit records, not active policy authority.

## 2. MVP boundaries and priorities

**MUST for first MVP:** Multi-tenant owner-first SaaS covering solo/single/multi-branch shops; standard branded hosted storefront; owner-managed branches, barbers, gallery/offers, services/prices/durations; **one** ordinary or owner-defined composite service per booking; one authoritative combined online guest + operator-assisted in-branch booking timetable; chosen barber or Any-Barber fair eligible assignment; default branch hours with owner-set barber exceptions; full-duration availability and nonoverlap at scheduled **quarter-hour** starts; staff check-in and service lifecycle; business-wide configurable grace and correct No-Show; secure booking-only online fresh email OTP; scoped booking and customer privacy; snapshot agreed price/currency and duration; manual subscription state with protected existing obligations and narrow expired access; controlled closure and deletion direction.

**MUST-not / DEFERRED for MVP:** Independent in-branch customer link/QR self-management, multi-service shopping cart, mandatory customer accounts, mandatory barber login, separate dynamic queue/estimated-live-wait engine, automatic reschedule cascading, forced haircut completion times, payment checkout/auto-billing, SMS/WhatsApp paid messaging, marketing use of booking contact data, HR/payroll/inventory, dynamic role-policy builder, hidden service buffers, off-grid booking bypass, and automatic erasure solely on commercial expiry. A bespoke website offering is separately commercially scoped and not required to ship the standard SaaS.

**Business examples, not defaults:** a grace period of 15 minutes in illustrative scenarios is not an approved default; actual grace is configured by owner across tenant branches. Booking start **grid** is 15 minutes, which is **not** a service length or automatic buffer. No subscription price, payment SLA, OTP expiry/attempt limit, specific retention days or precise live ETA is silently approved.

## 3. Actors and information boundaries

| Actor | Access allowed in MVP | Exclusions |
|---|---|---|
| Platform commercial operator | Manually handle verified renewals and authorized tenant commercial state | No default unrestricted tenant customer-data browsing; no self-proclaimed payment success |
| Tenant owner | Owned business/branches, services, catalog price/duration, barber schedules and grace; business-scoped booking operations | Cannot change another tenant or automatically disrupt confirmed bookings; cannot self-reactivate lapsed service |
| Assigned branch operator | Booking creation/check-in/progress, eligible correction and pre-start assisted cancellation in **assigned branch** | Cannot set catalog prices, policy/hours or access other branches/tenants |
| Online guest | Guest email-verified confirmation; own prior booking read/progress and eligible cancellation/reschedule before start after **fresh OTP each new session** | No phone/name-only identity; no other customers' records; no reschedule during commercial lapse |
| In-branch guest | Has assisted booking created by authorized staff, with mandatory name/phone and optional email | No independent private QR/link management or own remote self-service in MVP |
| Barber | Assigned service resource/profile | Dedicated barber identity/login/dashboard not required in MVP |

## 4. Business requirements (outcomes)

| ID | Outcome | Evidence and acceptance approach | Status |
|---|---|---|---|
| `BQR-01` | Customers can agree to clearly displayed services/prices and appointment times. | `BN-01/02`; observe actual booking and presentation | DECISION-BACKED; pilot unverified |
| `BQR-02` | Walk-in clients can book at the branch without a customer account or email. | `BN-04`; assisted-booking pilot trial | DECISION-BACKED; pilot unverified |
| `BQR-03` | Staff can run bookings with limited repetitive rebooking/no-show administration. | `BN-05`; operator feedback and activity measurement | DECISION-BACKED; benefit unmeasured |
| `BQR-04` | Each business gets its own branded public presence for services, prices, photos and offers. | `BN-03`; storefront review | DECISION-BACKED |
| `BQR-05` | Tenant/customer records are accessed only under legitimate branch/business authority. | `BA-D-001`; negative permission tests | MANDATORY SAFEGUARD |

## 5. Functional requirements — consolidated register

All **in-scope** requirements below are **approved and baselined as business-intent specifications** (implementation and verification still pending); expressly conditional or deferred entries are **not** newly authorized MVP features. 'Decision-backed' means the founder approved the policy, **not** that the feature exists or passed tests. Test numbers refer to the authoritative written acceptance catalog in the BA Working Record v2.16. The earlier Candidate v0.14 maturity labels are retained as provenance where still useful; **current commercial renewal is no longer OPEN**.

| ID | Testable requirement — MVP business intent / explicit qualification | Source | Acceptance IDs (`AC-BA5-`) | Maturity |
|---|---|---|---|---|
| `FR-WEB-01` | Publish standard tenant-branded storefront showing configured identity, branches, services/prices, gallery and offers. | Discovery M-01/02; `BA-D-001` | 01 | DD |
| `FR-TNT-01` | Owner manages owned business, branches, barber profiles; solo and multi-branch both supported; no barber login required. | `BA-D-001/018` | 02, 37 | DD |
| `FR-CAT-01` | Only owner configures service catalog, price and standard duration of service. | `BA-D-001/003/017` | 03, 29–36 | DD |
| `FR-AGR-01` | Preserve each confirmed booking’s agreed service identity, price/currency and reserved duration against later service-catalog changes; apply revised catalog terms to **new** confirmations only. | `BA-D-022` | 57–61 | DD+DS; acceptance unexecuted |
| `FR-BKG-01` | Online guest requests a booking without account; mobile/email required; email-code verification and final availability before confirmation, with explicit re-acceptance if offered terms changed before commit. | `BA-D-012…014/022` | 04, 05, 07, 62 | DD+DS |
| `FR-BKG-02` | Authorized owner/operator creates an in-branch booking; mobile required, email not required; no account. | `BA-D-001/014/015` | 06 | DD |
| `FR-BKG-03` | Both channels and changes use one authoritative availability model and fixed-start grid (initial G=15 minutes under `BA-D-025`); **scheduled reservation with turn-aware execution** (`BA-D-026`), not a queue ticket; no overlapping incompatible confirmed barber reservations. | `PD-D-008`; `BA-D-002/003` | 07, 08, 17 | DD+DS |
| `FR-BKG-04` | Named choice honored; eligible Any-Barber bookings use Fair Rotation; operator may assign manually in branch. | `BA-D-002/011/018` | 09, 10, 42 | DD |
| `FR-TURN-01` | Preserve planned appointment start, agreed reserved standard duration and separately recorded actual start/finish; a real overrun must not force a finish or automatically cancel/shift later confirmed appointments. | `BA-D-003/004/005/022/026` | 77–79 | DD+DS; scenarios unexecuted |
| `FR-TURN-02` | Staff may check in an arrived customer within the original scheduled-start grace even while a barber is still serving another; protect checked-in booking against automatic No-Show and preserve protected prior commitments. | `BA-D-007/019/020/026` | 80, 81, 84 | DD+DS; scenarios unexecuted |
| `FR-SCH-01` | Entire **planned standard-duration reservation** fits branch opening hours, barber availability and absence, and already-booked commitments; actual service overrun does not void later bookings. | `BA-D-003/017/018` | 07, 10, 37–42 | DD+DS |
| `FR-SLOT-01` | Offer **clock-aligned quarter-hour** planned starts (`:00/:15/:30/:45`), beginning with first aligned start at/after effective branch/barber availability. Confirm only where the **full agreed service interval** fits and no incompatible confirmed booking exists; actual service start is not guaranteed. Do **not** infer extra buffers or off-grid overrides. | `BA-D-024/025/026/032` | 69–72, 75, 79, 125–128 | DD; grid origin CLOSED; midnight/timezone operational review |
| `FR-SLOT-02` | Recheck authoritative full-duration availability, subscription eligibility and absence of incompatible confirmed allocations at every booking/rescheduling commit, including concurrent channels. | `BA-D-002/018/021/024/027/031/032` | 73–76, 129, 131 | Policy DECIDED; BASELINED; implementation and QA pending |
| `FR-SLOT-03` | Enforce exactly the same clock-aligned quarter-hour booking eligibility for online and staff-assisted operations; no off-grid override. | `BA-D-001/024/025/032` | 73, 125–132 | Policy DECIDED; BASELINED; implementation and QA pending |
| `FR-SVC-01` | Each booking selects precisely one active owner-defined ordinary/composite service with single price and duration. | `BA-D-017` | 29–32 | DD |
| `FR-SVC-02` | Owner manages composite services as independently listed offerings; no dynamic multiple-service cart. | `BA-D-017` | 33–36 | DD |
| `FR-AVL-01` | Barber inherits branch hours unless owner assigns alternate constrained windows/absence. | `BA-D-018` | 37–40 | DD |
| `FR-AVL-02` | Both channels and rescheduling validate full barber effective availability. | `BA-D-018` | 38–42 | DD |
| `FR-AVL-03` | Operator cannot change branch or barber base availability configuration. | `BA-D-001/018` | 43 | DD |
| `FR-AVL-04` | Reject owner schedule/absence changes that would invalidate active confirmed bookings; preserve previous settings and bookings, identify conflicts, and permit retry after explicit separate resolution. | `BA-D-021` | 44, 53–56 | DD+DS; scenarios unexecuted |
| `FR-OPS-01` | Authorized staff records arrival distinct from service start and completion, with event history. | `BA-D-004/007` | 11, 12, 48 | DD+DS |
| `FR-NS-01` | Owner sets a **single tenant-wide grace period**; same value in all branches, editable by owner only. | **`BA-D-019`** | 45–47 | DD |
| `FR-OPS-02` | Auto-No-Show applies to eligible unarrived bookings after tenant-wide grace; checked-in, started, completed protected. | `BA-D-006/007/019` | 12, 13, 48–52 | DD; boundary approved by BA-D-020; acceptance unexecuted |
| `FR-OPS-03` | Authorized staff may correct a mistaken No-Show **with a reason**, restoring only a feasible original commitment without displacing others; a new replacement booking is not permitted during commercial lapse. | `BA-D-008/027/031` | 14, 52, 123 | Policy DECIDED; BASELINED; implementation and QA pending |
| `FR-OPS-04` | Online guest can see latest-known privacy-safe personal service progress; no exact ETA and no auto-shifting. Staff have scoped views. | `BA-D-004/005/015` | 15 | DD; freshness format TBD |
| `FR-CUS-01` | Online guest cancel/reschedule own eligible booking after secure OTP, strictly before booked start; failed change leaves old booking intact. | `BA-D-009/010/015/016` | 16, 17, 21–28 | DD |
| `FR-CUS-03` | Owner/operator can assist in-branch bookings in authorized branch; ordinary cancellation/rescheduling at or after booked start are forbidden, consistent with the approved No-Show correction exception. | `BA-D-001/009/010/015/023` | 18, 63–68 | DD; Q04 CLOSED by BA-D-023; BASELINED requirement |
| `FR-AUTH-01` | Owner controls business settings and delegated operator; operator restricted to booking operations in assigned branches. | `BA-D-001` | 03, 19, 43, 46 | DD+DS |
| `FR-SUB-01` | Platform commercial operator alone may reactivate an ordinarily lapsed tenant **after verified renewal**, via an attributable manual commercial action; owner/operator may not self-toggle active. No automated recurring billing required. | `BA-D-027/031/033` | 20, 85–92, 117–124, 133–134, 138 | Policy DECIDED; BASELINED; implementation and QA pending |
| `FR-SUB-05` | During ordinary lapse, online guest may OTP-verify and view own existing booking/progress, and cancel it strictly before original start; **no rescheduling** or new booking. | `BA-D-009/010/016/023/027/031` | 117–120 | BASELINED; approved policy, QA pending |
| `FR-SUB-06` | Scoped owner/operator may manage/fulfill existing bookings and eligible staff-assisted cancellations; no rescheduling or creation of replacement slots during lapse. | `BA-D-001/008/015/023/027/031` | 121–124 | BASELINED; approved policy, QA pending |
| `FR-OTP-01` | Online confirmation needs valid email verification; failure/expiry must not create confirmed appointment. | `BA-D-014` | 04, 05 | DD+DS |
| `FR-ACCESS-01` | Each new guest online management session requires fresh OTP sent only to originally verified booking email, with booking-scoped limited access. | `BA-D-016` | 16, 19, 21–28 | DD+DS |
| `FR-DATA-01` | Require a nonempty simple display name on each **new** guest-online and in-branch booking; keep prior channel mobile/email/OTP requirements. No legal-name verification or account prerequisite. | `BA-D-028` | 93–95, 100 | DD+DS; BASELINED, implementation/QA pending |
| `FR-DATA-02` | Display customer name to appropriately scoped booking staff only, without disclosing third-party names via guest progress, and without treating name as booking proof. | `BA-D-001/016/028` | 96–99 | DD+DS; BASELINED, implementation/QA pending |
| `FR-PRIV-01` | Support booking/service-related necessary use of name/contact and appointments; no advertising campaign, booking-contact marketing list, or automatic marketing enrollment in MVP. | `BA-D-029`, `BR-PRIV-01…03` | 101–104, 108 | DD+DS; BASELINED, implementation/QA pending |
| `FR-PRIV-02` | Restrict staff/guest personal booking views and lookups to own tenant, assigned branch and individually verified booking respectively; no cross-tenant marketing or operating access. | `BA-D-001/016/028/029` | 105–107 | DD+DS; BASELINED, implementation/QA pending |
| `FR-RET-01` | Distinguish ordinary subscription expiry from deliberately requested permanent account closure. Neither event may silently erase unresolved confirmed appointments, and expiry alone must not start irreversible purge. | `BA-D-027/030`, `BR-RET-01/02` | 109–110 | DD+DS; BASELINED, implementation/QA pending; closure workflow OPEN |
| `FR-RET-02` | Once valid closure and obligations-resolution preconditions are satisfied, apply approved finite retention and later deletion/de-identification of eligible records, subject to required retention exceptions. | `BA-D-030`, `BR-RET-03…05` | 111–113 | DD+DS; BASELINED, implementation/QA pending; duration/start/legal exceptions OPEN |
| `FR-RET-03` | If part of finalized delivery, enable only eligible, appropriately authorized recovery/export during the permitted period without cross-tenant data disclosure. | `BA-D-001/029/030`, `BR-RET-06` | 114–115 | CONDITIONAL, **not** approved as MVP user-facing feature; lawful process must be established before release |
| `FR-SUB-07` | Keep lapsed tenant public brand/branch/service/price information visible; clearly disable new booking confirmations online and by staff, with no customer personal-data exposure. | `BA-D-027/031/033` | 135–137 | Policy DECIDED; BASELINED; implementation and QA pending |
| `FR-SUB-08` | When all existing booking obligations are settled while a tenant remains expired, permit tenant owner only narrow subscription/status/renewal and other expressly authorized actions, not routine broad customer-history access. | `BA-D-001/029/030/033` | 139–140 | Policy DECIDED; BASELINED; implementation and QA pending |
### 5.1 Reconciliation rules and clarifications

1. **Rescheduling and existing terms:** preserve original booking on failed change; after a valid customer-requested reschedule while active, evaluate the proposed slot against applicable current availability and display any changed offered terms before confirmation. No unapproved automatic repricing or changing of an existing confirmed appointment on catalog edit.
2. **In-branch guest self-service:** historical `FR-CUS-02` is **explicitly deferred by `BA-D-015`**; in-branch assisted cancellation/updates use authorized staff only.
3. **Commercial lapse:** all new, rescheduled or replacement bookings blocked, **even by owner/operator**; view/cancel existing online bookings via fresh email OTP and fulfill already confirmed staff bookings within normal role/grace and start-cutoff rules. After last obligation, expired owner-only subscription/status access is narrow; it is **not** an invitation to delete records or bypass legal retention obligations.
4. **Fair Rotation:** required among only eligible barbers for auto-assign (`BA-D-011`); the exact defensible fairness tie rule is a **System Design proposal / operator review item**, not evidence of approved algorithm detail. Never ignore named-barber choice or override manual eligible assignment.
5. **Service overrun and No-Show:** actual overrun does not alter future committed starts; timely guest check-in by authorized staff on/before scheduled start + owner grace prevents auto-No-Show. Auto-No-Show strictly after deadline on an eligible unchanged state; reasoned correction is distinct from ordinary after-start cancellation.
6. **Temporal scope:** only verified first-pilot local operating schedules may be committed; cross-midnight and DST ambiguities are release/pilot checks, not implicit new supported capabilities.

## 6. Quality, safeguards and transition requirements

| ID | Quality / transition requirement | Business trace | Required verification/status |
|---|---|---|---|
| `QR-SEC-01` | Negative tests prevent cross-tenant, unauthorized cross-branch, and guessed-booking read/write. | `BA-D-001/012/015/016` | BASELINED MUST; verification pending |
| `QR-REL-01` | Expired/failed email verification never silently confirms a booking. | `BA-D-014` | BASELINED MUST; verification pending |
| `QR-CONS-01` | Concurrent booking, changes, check-in, no-show and recovery end in one coherent nonoverlapping state. | `BA-D-006…010/019/020/021/022` | BASELINED MUST; verification pending; grace boundary and schedule-policy approved |
| `QR-PRIV-01` | Progress avoids revealing other customer identities; history supports authorized correction; retention authority still TBD. | `BA-D-004/008/015` | BASELINED MUST; verification pending |
| `QR-DATA-01` | Equal names are not unique person identifiers or access credentials; all customer information remains booking-/branch-/tenant-scoped and cannot be merged or disclosed by name matching. | `BA-D-001/012/016/028` | BASELINED MUST; verification pending; `AC-BA5-96…99` |
| `QR-PRIV-02` | Booking-data use and scoped access remain purpose-limited even for normally expired tenants; public offers never imply direct marketing from reservation contacts. | `BA-D-027/029` | BASELINED MUST; verification pending; `AC-BA5-103…108` |
| `TR-PRIV-01` | Before live personal-data processing, designate a privacy/legal owner and validate lawful processing notices, retention, data-rights requests and closure policy for served markets. | `BA-D-029`; applicable legal review OPEN | Transition MUST before launch; no fixed retention duration approved |
| `QR-RET-01` | Prevent premature erasure, indefinite default retention and unauthorized access to closed-tenant personal records; preserve tenant isolation during retention, exception and restoration handling. | `BA-D-001/027/029/030` | BASELINED MUST; verification pending; `AC-BA5-109…115` |
| `QR-SUB-02` | Enforce lapse policy at final state transitions/races; no new/rescheduled booking, unauthorized access, or loss of original agreement. | `BA-D-016/020/027/031` | BASELINED MUST; verification pending; `AC-BA5-119/123/124` |
| `TR-PRIV-02` | Before production, obtain accountable approval of jurisdiction-appropriate numeric retention periods/starts, required exceptions, backup handling, closure/rights procedures and notices. | `BA-D-030`, `BR-RET-03…08` | Transition MUST before launch; NOT READY; `AC-BA5-116` |
| `QR-TURN-01` | Booking wording and personal progress show **planned** start and verified latest recorded states, not guaranteed minute-starts, forced service durations, precise live wait times or other customers’ data. | `BA-D-004/005/026` | BASELINED MUST; verification pending; `AC-BA5-83` |
| `QR-USAB-01` | Assisted booking/check-in/start/finish flows are feasible during busy shop operation; validate with real operator, no invented timing threshold. | Founder operational estimate | BASELINED MUST; unvalidated in pilot |
| `TR-PIL-01` | Obtain consenting pilot, staffed workflow, catalog, hours, grace period, and false-no-show correction process before launch. | Discovery/pilot risks | Transition MUST before pilot |
| `TR-PIL-02` | Demonstrate adequate outgoing email delivery and failure behavior before live online bookings. | `BA-D-014/016` | Transition MUST before online go-live |
| `QR-SUB-03` | Protect reactivation permission and verified renewal, lapsed-public display and post-obligation scoped access under status changes, concurrent requests, and audits. | `BA-D-001/027/029/031/033` | Required review; 133–140 written, not executed |
| `TR-SUB-01` | Before pilot, designate authorized platform renewal operators and validate a manual verification/escalation procedure without building online billing. | `BA-D-033` | Required before pilot activation |
| `QR-TIME-01` | Check branch-local time, calendar-day, DST and midnight cases only to the extent required by real pilot operating hours, escalating any ambiguous business policy. | `BA-D-018/024/025/032` | Design and operational test; no assumed overnight support |

## 7. Ten non-negotiable cross-feature invariants

| ID | Must hold across every flow |
|---|---|
| `INV-01` | At most one incompatible confirmed reservation for a barber/time window across both booking channels, including races. |
| `INV-02` | Initial eligible planned starts are branch-local `:00/:15/:30/:45`, strictly inside effective availability for the full agreed service duration. |
| `INV-03` | Scheduled duration is a planning estimate, not a hard physical service limit; delays never automatically shift or revoke next confirmations. |
| `INV-04` | Check-in at the exact grace boundary is timely; automatic No-Show begins strictly after and cannot overwrite a timely recorded arrival or service progress. |
| `INV-05` | Ordinary cancel/reschedule by customer or staff is unavailable at/after the original booked start; explicit false-No-Show correction follows separate approved rules. |
| `INV-06` | Historical agreed price/currency and duration persist despite later owner catalog edits. |
| `INV-07` | Tenant/branch/booking-scoped authorization applies; phone or display name is not self-service proof; guest data never leak between bookings. |
| `INV-08` | Ordinary lapsed tenants cannot gain any new/rescheduled/replacement booking; already confirmed work can be fulfilled; eligible original pre-start cancellation preserved. |
| `INV-09` | Ordinary lapse is not permanent closure, and no automatic customer-data purge/indefinite access may be inferred; closure must use legally approved bounded disposition. |
| `INV-10` | Platform-only verified renewal, informative-but-unbookable expired storefront and post-obligation owner-minimum-access rules apply coherently under concurrent tenant-status changes. |

## 8. Acceptance and traceability register

**Acceptance catalog:** `AC-BA5-01…140`, authored across Working Record `v2.16` §§23–41 (includes historical examples and later superseding/revised cases). **140 specifications written; zero executed/passed; no QA automation or live validation performed.** The **latest** text for repeated/revised cases `44`, `50…52` controls over earlier historical drafts. If an acceptance test depends on an unapproved numerical/security detail or data lifecycle duration, mark it CONDITIONAL rather than 'PASS'.

| Scope | Test sets | Current authority |
|---|---|---|
| Storefront, tenant/catalog, guest booking + verification | `01…10` | `BA-D-001…003/012…014/017` |
| Check-in, progress, guest self-service, fair assignment | `11…28` | `BA-D-004…016` |
| Composite service + staff hours/schedule protection | `29…44`, `53…56` | `BA-D-017/018/021` |
| No-Show exact-boundary and concurrency | `45…52` | `BA-D-006…008/019/020` |
| Confirmed price/duration agreement + strict post-start | `57…68` | `BA-D-022/023` |
| Fixed slots, overrun/turn semantics and clock alignment | `69…84`, `125…132` | `BA-D-024/025/026/032` |
| Expiry protection and eligible in-lapse operations | `85…92`, `117…124` | `BA-D-027/031` |
| Name, booking-only privacy, tenant closure direction | `93…116` | `BA-D-028…030` |
| Manual renewal, lapsed public website and owner narrow access | `133…140` | `BA-D-033` |

**Traceability requirement:** `E-PD/E-BA` → need/business outcome (`BN/BQR`) → approved business decision (`BA-D`) → business rule (`BR`) → requirement (`FR/QR/TR`) → acceptance specification (`AC`) → later design requirement/QA outcome. Any change to a business rule must update affected links and assess impact before implementation. **Do not treat 'decision-backed' as 'implemented'.**

## 9. Final BA decision/ownership review — no false closure

| Item | BA status | Correct gate / owner |
|---|---|---|
| H-01 platform-only renewal, H-02 lapsed storefront, H-03 owner after last obligation | **CLOSED** `BA-D-033` | Verify manual renewal procedure and role scope before pilot; System Design implementation later. |
| Scheduled booking and service overruns, slot grid, named/Any Barber, grace/no-show and cancellations | **CLOSED business intent** `BA-D-001…026/032` | Technical implementation and field operator usability validation later. |
| No mandatory extra setup buffer, no off-grid override | **OUT OF MVP / no approval** | No implementation until new decision-backed need. |
| Numeric lawful retention period, start trigger, required exceptions, rights/backup erasure, deletion/recovery after closure | **OPEN RELEASE BLOCKER** (policy direction approved `BA-D-030`) | Name privacy/legal approver, confirm jurisdiction(s), adopt concrete policy **before live personal data processing**. |
| Renewal verification SOP and platform role provisioning | **OPERATIONAL GATE** | Platform commercial owner before subscription pilot. |
| Pilot branch hours crossing midnight / DST / unavailable locale | **PILOT ELIGIBILITY + DESIGN GATE** | Check actual branch schedule; support and verify correctly or limit pilot to explicitly verified branch hours; founder approves any new customer-facing rule. |
| OTP sender/deliverability + abuse/recovery controls, concurrency, auth isolation | **IMPLEMENTATION/SECURITY GATE** | System Design, QA and operation teams; no evidence of passed tests. |
| Pilot shop/operator consent and walk-through | **PILOT EVIDENCE GATE** | Founder + consenting shop/operator; no completed pilot assumed. |
| Fair Rotation tie-break exact definition | **DESIGN / FAIRNESS REVIEW ITEM** | Propose auditable simple tie rule compatible with founder's fairness intent; confirm meaningful operator edge cases. |

**External validation:** no verified price willingness-to-pay, validated shop deployment, operator acceptance, legal-compliance certification, or performance claims are supplied by this BA documentation. This approved business baseline authorizes starting System Design and requirements interpretation, **not automatic code release**.

## 10. Founder signoff record — APPROVED

- **Signoff ID:** `BA-SIGNOFF-001` / founder evidence `E-BA-035`.
- **Date:** 2026-12-13.
- **Authorized approver:** Project founder / product owner, expressing approval in the project conversation. This is a recorded **in-chat product approval**, not a cryptographic or external legal signature.
- **Founder decision:** “أعتمد رسميًا Barber System Requirements Baseline v1.0 وBA-06 System Design Handoff v1.0، وأوافق على إغلاق Business Analysis والانتقال إلى System Design مع الحفاظ على كل شروط التحقق قبل الإطلاق. وثّق الاعتماد النهائي وحدد نقطة انطلاق System Design.”
- **Exact reviewed artifact 1:** `Barber_System_Requirements_Baseline_v1.0_Approval_Review.md`; SHA-256 `f28ecc2a81d4b2048034429ab0a6a9ba16e4c10f1363e6991d189bac4100e283`.
- **Exact reviewed artifact 2:** `Barber_System_BA06_System_Design_Handoff_v1.0_Approval_Review.md`; SHA-256 `65c9bbabd943afcbc4918e90f34347590b9f4b9ae7a925d161063dbb37d0288f`.
- **Approved release copy:** `Barber_System_Requirements_Baseline_v1.0_APPROVED.md`; business-content equivalent to reviewed v1.0, with status/closeout metadata added and historical review text updated.
- **Companion approved handoff:** `Barber_System_BA06_System_Design_Handoff_v1.0_APPROVED.md`.
- **Authoritative historical decision record:** `Barber_System_Business_Analysis_v2.16.md`, §42.
- **Decision scope:** Close BA and authorize **System Design** using the bounded MVP requirements, deferred-feature exclusions and carried-forward validation gates. **NOT** authorization for coding, procurement, production release, blanket legal compliance or claims of tested functionality.
- **Change control:** Any material product-scope or business-rule modification after signoff requires a traceable change proposal and approval, with affected requirements, acceptance scenarios, handoff and architecture artifacts revised together. Technical design alternatives that preserve the baseline do not require reopening BA.
- **Reading note:** Old `candidate`, `DRAFT`, or `pending signoff` labels in provenance/history refer to their *preapproval review state*, not the authoritative status of this release. **All 140 acceptance scenarios remain written but unexecuted.**

## 11. Revision history

- **2026-12-13 / v1.0 APPROVED RELEASE:** Explicit founder signoff `BA-SIGNOFF-001 / E-BA-035` on the exact v1.0 review package; no new business feature or requirement content was approved beyond that reviewed text. Status changed to baselined. All prior release, security, privacy, commercial and pilot gates remain open.

- **2026-12-13 / v1.0 Approval Review:** consolidated prior v0.14 review-candidate requirements and approved `BA-D-033`; updated platform-only renewal, expired public storefront and narrow post-obligation owner access; added `FR-SUB-07/08`, `QR-SUB-03`, `TR-SUB-01` and references to eight `AC-BA5-133…140`. Marked no test execution, operator/pilot validation and lawful retention specifics as pending. **No formal baseline signoff recorded.**
