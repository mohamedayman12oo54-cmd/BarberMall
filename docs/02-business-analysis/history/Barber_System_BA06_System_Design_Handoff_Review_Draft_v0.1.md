# Barber System — BA-06: System Design Handoff (REVIEW DRAFT)

**Version:** 0.1 — Draft / not authorized as implementation baseline  
**Prepared:** 2026-12-13  
**Source of truth:** `Barber_System_Business_Analysis_v2.14.md` (decisions and detailed scenarios), `Barber_System_Requirements_Baseline_Candidate_v0.14.md` (candidate requirements)  
**Upstream:** Product Discovery Final Handoff v1.0 / Discovery v1.5 as referenced in BA Working Record  
**Approval:** **NOT APPROVED — NEEDS founder signoff of Requirements Baseline and bounded policy follow-up.** No executed tests, paid pilot results, legal signoff, architecture decision or production readiness is asserted.

## 1. Purpose, scope and evidence

**Problem:** barbershops have informal booking and priority disputes, inconsistent customer-facing pricing, and limited branded online presence. Barber System proposes a centrally hosted, **multi-tenant** SaaS with a branded storefront and one shared appointment calendar covering online guest and staff-assisted in-branch bookings. Target patterns: solo barber, one shop/multiple barbers, and multi-branch brand. Storefront customization beyond the standard template is separately scoped, never a prerequisite for core MVP.

**Evidence quality:** founder business decisions `BA-D-001…032` are product-policy approval. Reported interest from prospective shop pilots is **not** evidence of implementation success, willingness to pay, verified usability or delivered commercial impact. No shop operator walkthrough or complete feasibility test is yet recorded.

**MVP philosophy:** prove that a real branch can use hybrid appointment scheduling without creating a separate physical queue subsystem, forcing haircut completion by deadline, mandatory staff accounts, customer registration, a payment platform or unnecessary messaging integrations.

## 2. Roles and access boundaries

| Role | Necessary access | Must NOT do |
|---|---|---|
| Platform commercial operator | Manually administer tenant subscription status under an **approved, still-pending reactivation procedure** | Read tenant customer data without appropriate separate authorization, imply subscription lapse equals closure |
| Business owner | Manage tenant profile, branches, barbers, services, prices, standard durations, working schedules, grace period; manage bookings scoped to business | Cross-tenant data access; automatically disrupt confirmed appointments through schedule edits |
| Authorized branch operator | Manage eligible bookings and arrival/service progress for **assigned branch only** | Change owner-controlled prices, services, work-hour policies; see other tenant/branch customers |
| Online guest | Confirm booking after email OTP; view only owned booking via fresh OTP in a new session; self-cancel/reschedule **before scheduled start** when tenant active | Browse other bookings; use name/phone as sole proof; ordinary post-start edits |
| In-branch guest | Provide display name + phone to staff for assisted booking; email optional | Independently manage/view original in-branch reservation using link/QR in MVP (feature deferred) |
| Barber | Service resource/personnel profile, eligible for assignment | Dedicated personal login/dashboard is not required in MVP |

## 3. MVP boundaries, data contracts at a business level

**Scope:** standard hosted branded storefront showing branch/service/price/gallery/offers; owner admin; service can be an ordinary item or a preconfigured composite but **exactly one service per booking**; one standard expected duration per service; mixed channel booking, named barber and Fair Rotation on eligible Any-Barber requests; branch hours plus owner-defined barber exceptions; 15-minute clock-aligned planned starts; booking lifecycle including owner/operator check-in, manually updated in-service/completed states, automatic missed-arrival handling; booking-scoped online guest access by email OTP; ordinary commercial subscription activation/lapse controls; strong tenant/branch separation and no marketing reuse of booking contacts.

**Essential business-level data:** Tenant/brand, branch, barber/resource, service catalog entry (ordinary/composite, published price/currency and standard duration), owner-defined opening hours/barber exceptions, approved tenant-wide grace period, booking (channel, customer display name, phone, optional/required email based on channel, selected service and qualified assigned barber, original planned start, committed duration and price/currency, current state, actual check-in/start/finish where entered), booking access/verification evidence, reasoned corrections and auditable transitions, subscription status. Exact persistence fields and data structures belong to System Design.

**Deferred:** independent in-branch guest QR/private self-management, multi-service cart, registered guest accounts, barber-specific login requirement, smart queue/ETA, automatic cascade on overruns, online haircut payments, recurring billing integration, SMS/WhatsApp, paid CRM/marketing campaigns, HR/payroll/inventory, service-time tracking performance surveillance, dynamic permission-builder, unexplained buffer insertion or off-grid staff bookings.

## 4. Primary future-state journeys (all planned, not tested)

1. **Online**: choose tenant/branch, one service, named barber or Any Barber, eligible clock-aligned start; provide name + phone + email; verify email through OTP; recheck terms, eligibility and subscription status before confirming. Later access only owned booking through **new OTP** and exercise permitted pre-start cancellation/rescheduling while tenant is active.
2. **In branch**: owner/authorized operator enters simple customer display name + mobile, optionally email, selects existing one service, eligible barber and a valid grid start from the **same schedule**; confirms; hands over an ordinary staff-assisted booking outcome **without a separate private guest-access link/QR requirement**.
3. **Service delivery**: staff checks physical arrival within business-wide grace, records service started/completed as work happens; visible online progress is latest recorded state only. Delays do not automatically move later confirmed appointments or force a hard haircut finish. An erroneous automatic No-Show may be corrected only with reason and no displacement; customer consent for any safe future alternative where permitted.
4. **Owner config**: change catalog prices/durations only for new confirmations; already agreed booking terms stay intact. Change work hours only where no active confirmed appointments would be invalidated, otherwise refuse and identify affected bookings for separate resolution.
5. **Ordinary expired subscription**: **no newly confirmed/rescheduled bookings** in either channel; permit narrow existing booking view/progress, eligible original pre-start cancellation and staff fulfillment. No irreversible data deletion merely from expiry; renewal and post-obligation operation require a separate approved process.
6. **Permanent tenant closure**: distinct from commercial expiry, protect unresolved booking obligations, then apply an approved finite retention/deletion/de-identification policy and lawful exceptions. **Numerical retention and procedure not yet approved.**

## 5. Key business invariants for System Design and QA

| Invariant ID | Must always hold | Source / key candidate tests |
|---|---|---|
| `INV-01` | One authoritatively managed reservation timeline: never double-confirm incompatible barber allocations, even when online and operator requests race. | `BA-D-002/024/032`, `AC-BA5-08/73/74/131` |
| `INV-02` | Start candidates align to applicable branch-local **:00/:15/:30/:45**, do not precede effective availability, and full committed service duration must fit. | `BA-D-024/025/032`, `AC-BA5-125…130/132` |
| `INV-03` | A planned duration is **not** a physical haircut maximum, and an overrun does not auto-cascade or invalidate later confirmed appointments. | `BA-D-005/026`, `AC-BA5-77…84` |
| `INV-04` | A timely arrival check-in at or before original start + approved tenant-wide grace protects the booking; auto-No-Show may commit only **after** the boundary if still eligible. | `BA-D-019/020`, `AC-BA5-45…52` |
| `INV-05` | Ordinary guest/staff cancel/reschedule cannot occur at or after original scheduled start; approved reasoned false-No-Show correction remains separate. | `BA-D-010/023`, `AC-BA5-63…68` |
| `INV-06` | Confirmed service price/currency and committed expected duration survive later catalog edits; no surprise repricing. | `BA-D-022`, `AC-BA5-57…62` |
| `INV-07` | Authorization and booking proof are tenant/branch/booking scoped. Phone or name alone never authorizes remote self-management. | `BA-D-001/015/016/028/029`, `AC-BA5-21…28/93…108` |
| `INV-08` | Expired tenant cannot confirm new, replacement or rescheduled bookings by any route; original valid appointments and eligible pre-start cancellation remain functional. | `BA-D-027/031`, `AC-BA5-85…92/117…124` |
| `INV-09` | Business data are not automatically purged on subscription lapse or closure request while unresolved obligations exist; retention/disposal is policy/authorization bound. | `BA-D-030`, `AC-BA5-109…116` |
| `INV-10` | A failed attempt (OTP, slot booking, schedule edit, cancellation, reschedule, lapse transition) cannot silently mutate previously confirmed legitimate bookings. | Multiple decisions; negative/concurrency acceptance tests in Working Record |

## 6. Suggested requirement verification groupings (no tests executed)

| Area | Requirement IDs (candidate) | Scenario families |
|---|---|---|
| Storefront, tenant, services and composite choice | `FR-WEB-01`, `FR-TNT-01`, `FR-CAT-01`, `FR-SVC-01/02` | `01…03`, `29…36` |
| Online/assisted booking, eligibility, fairness | `FR-BKG-01…04`, `FR-SCH-01`, `FR-SLOT-01…03`, `FR-AVL-01…04` | `04…10`, `37…44`, `53…56`, `69…76`, `125…132` |
| Turn-aware execution and No-Show | `FR-TURN-01/02`, `FR-OPS-01…04`, `FR-NS-01` | `11…15`, `45…52`, `77…84` |
| Customer access, privacy, frozen booking terms | `FR-CUS-01/03`, `FR-OTP-01`, `FR-ACCESS-01`, `FR-DATA-01/02`, `FR-PRIV-01/02`, `FR-AGR-01` | `16…19`, `21…28`, `57…68`, `93…108` |
| Commercial expiry and tenant closure | `FR-SUB-01/05/06`, `FR-RET-01…03`, `TR-PRIV-02` | `20`, `85…92`, `109…124` |

**Verification status:** **132 acceptance scenarios are written requirements specifications; ZERO executed.** Test IDs `AC-BA5-01…132` are in the Working Record (historically incremental); none is a recorded execution result or regulatory signoff. Scenario details with `TBD` remain conditional until policy signoff.

## 7. Open decision bundle (ask once, not piecemeal)

**Founder / platform operator must review a compact commercial/operational proposal** before accepting a full release baseline:

| ID | Decision still open | Controlled default suggestion — **NOT APPROVED** |
|---|---|---|
| `H-01` | **Who can manually renew/reactivate** tenant after ordinary subscription lapse? | Platform commercial operator with proof of payment/authorization; owner cannot directly flip commercial active state. |
| `H-02` | **Public storefront while lapsed** | Keep basic public service/branding information available but remove/disable new booking controls clearly; no guest misrepresentation. |
| `H-03` | **Post-obligation access** after the final old booking has been fulfilled/cancelled but account remains expired | Owner may get limited subscription-renewal/status access only; no open-ended customer record browsing absent operational/legal reason. |
| `H-04` | **Overnight / time-zone support for first pilot** | Record actual branch opening hours and locale; commit only to accurately represented periods and full service coverage. Escalate if shifts cross midnight or DST introduces business ambiguity. |
| `H-05` | **Additional automatic scheduling buffer** | **None has been approved.** Don't introduce hidden added minutes unless founder approves a new policy supported by operator feedback. |

**Classification:** H-01..03 are business decisions; H-04 primarily design/pilot eligibility check; H-05 currently a scope exclusion unless new authority requests it. Choosing a specific implementation, buffer value, renewal form, or general customer data export is not authorized by this handoff draft.

## 8. Mandatory release / evidence gates distinct from baseline approval

- **Data privacy/legal:** responsible reviewer establishes jurisdictions, actual retention/deletion/de-identification period and commencement, backups, required exceptions, access/erasure process, customer-facing notices, lawful data handling and closure/export implications (`BA-D-030`, `TR-PRIV-02`). No unsupported assumed 30/90-day retention period.
- **Operator validation:** walkthrough with at least relevant real pilot staff for online + in-branch booking, check-in, late-arrival handling, grace, pricing and no-show correction; record acceptance/rejection and revise only affected rules.
- **Email OTP feasibility:** verify a real email sender/delivery workflow and recovery/abuse controls with realistic pilot conditions, before live use; email verification must not be equated with phone ownership.
- **Security/QA:** cross-tenant and assigned branch isolation, replay/unauthorized access, concurrency and policy guards must be verified by executable tests and deployment reviews later. None is reported as passed.
- **Pilot/commercial readiness:** prospective pilot participation and operational owner signoff not yet verified; no claim of validated willingness to pay or market demand.

**BA approval versus go-live:** after founder approves the business baseline, System Design may still need to work on technical specifics and operational QA; legal and live readiness remain separate mandatory checks. If unresolved H-01..03 change authorization or customer exposure, return to Business Analysis before finalizing those design areas.

## 9. Next-step signoff checklist

- [x] Record founder approval of `BA-D-032` clock-aligned start grid; preserve prior decisions.
- [x] Put 15-minute full-duration, no-overlap and no-queue semantics into traceable requirements.
- [x] Draft BA-06 handoff with explicit excluded features and unapproved areas.
- [ ] Get founder approval of **H-01…03** commercial bundle or explicitly classify it as a blocking decision for affected design.
- [ ] Validate any H-04 overnight edge case against a real pilot branch; no unverified functionality guarantee.
- [ ] Nominate responsible privacy/legal approver and complete the release-blocking data lifecycle schedule.
- [ ] Carry out operator walkthrough, delivery verification and implementation-level security/QA checks at their appropriate stages.
- [ ] Founder explicitly approves the final **versioned Requirements Baseline** and **BA-06 Handoff**; candidate documents remain review drafts until then.

**Change control:** later changes to scheduled appointment meaning, customer channels, closure/expiry behavior, confirmed price, booking override or retention terms must be traced from founder/pilot evidence → updated decision/rule → requirement(s) → acceptance scenario(s) → downstream design/test impact. No implicit approval from this packet.
