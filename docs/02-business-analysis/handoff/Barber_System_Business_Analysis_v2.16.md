# Barber System — Business Analysis Working Record

**Version:** 2.16  
**Date:** 2026-12-13  
**LATEST AUTHORITATIVE STATUS — READ FIRST:** Founder **EXPLICITLY APPROVED** the exact `Requirements Baseline v1.0` AND `BA-06 System Design Handoff v1.0` in conversation on 2026-12-13 (`E-BA-035 / BA-SIGNOFF-001`). **Business Analysis is formally CLOSED; System Design is AUTHORIZED to begin** under the approved MVP scope and continuing pilot/release/legal/QA controls. Official approved copies: `Barber_System_Requirements_Baseline_v1.0_APPROVED.md` and `Barber_System_BA06_System_Design_Handoff_v1.0_APPROVED.md`; full scope of signoff, original review-artifact hashes and downstream gates in **§42**. Prior BA-D count remains **33** (signoff is a stage gate, not a new feature decision). `AC-BA5-01…140` remain **140 written / ZERO executed**. Original `v2.15` and all lower-section pre-signoff headings are historical provenance where they say PENDING. **NO permission to code or deploy** was granted by signoff.  
**Phase:** Business Analysis — **FORMALLY CLOSED** (2026-12-13)  
**HISTORICAL v2.15 STATUS — SUPERSEDED BY v2.16 SIGNOFF (§42):** Founder explicitly APPROVED **BA-05.19** operational bundle (`E-BA-034 / BA-D-033`, 2026-12-13). Only a **platform-authorized commercial operator** may reactivate a commercially lapsed subscription after verifying renewal; the **basic public business storefront remains accessible while new reservations are clearly unavailable**; after the final existing booking obligation is resolved, an expired tenant owner has **limited subscription/status/renewal access**, not open-ended customer-record access. No self-activation, automated billing, automatic data purge, or independent security-suspension policy is implied. Authoritative full decision is **§41**. All `BA-D-001…033` are decision-backed business policies; **140 written acceptance specifications, ZERO executed** after `AC-BA5-133…140`. **Requirements Baseline v1.0 approval-review and BA-06 v1.0 handoff are prepared, NOT YET SIGNED OFF.** Legal data retention parameters, pilot validation, email deliverability, operational branch opening edge cases, QA and production gates remain separate obligations. Older OPEN statuses in §§0–40 are historical when superseded by §41 or an explicit later approved BA-D.  
**HISTORICAL v2.14 status — SUPERSEDED BY v2.15 ABOVE:** Founder **APPROVED BA-05.18 Choice A: Clock-Aligned 15-minute Appointment Start Grid** (`E-BA-033 / BA-D-032`, 2026-12-13). Eligible scheduled starts fall on the branch's applicable local wall-clock quarter-hours **:00, :15, :30, :45**; the first start after a 10:10 opening is **10:15**, subject to full service duration, barber/branch effective availability, and the shared authoritative conflict guard. No online or operator off-grid override is authorized. This **closes the grid-origin part** of `BA05-Q02-START` but does not approve a default buffer, a new overnight schedule feature, or a separate queue engine. See §40 and Requirements Candidate v0.14 §26. **132 written, ZERO executed acceptance scenarios; Baseline still CANDIDATE / NOT APPROVED.** Prior core rules, including `BA-D-026` planned appointment with turn-aware actual execution and `BA-D-027/031` expiry protections, remain unchanged. Legal retention specifics, manual reactivation procedure, expired storefront behavior, and real pilot/operator validation remain OPEN. Earlier status summaries are historical unless expressly reaffirmed here.
**Prior policy:** `BA-D-020` approves on-deadline check-in and strictly post-deadline auto-No-Show, with coherent state updates; see §28. All prior Discovery and BA decisions remain in force except explicitly superseded historical drafts.  
**Previous activity:** BA-05.4 barber schedule/availability policy **APPROVED** (`BA-D-018`; see §26). Branch operating hours are inherited by default; the business owner may configure a different barber schedule and periods/days of unavailability when needed. No mandatory full workforce/shift-management subsystem. The service-composition part of `BA05-Q02` was previously closed by `BA-D-017`; barber-hours policy is now closed under `BA-D-018`. Specific slot increment, buffers, and effective-time conflict handling remain open, not silently approved. Fresh email OTP (`BA-D-016`), guest booking, and in-branch assisted booking scope limitations (`BA-D-015`) remain unchanged. BA-05 acceptance requirements remain **DRAFT / NOT BASELINED**.  
**Status:** BA-05.1–05.3 DRAFT requirements & acceptance review prepared (not baselined); BA-01 closed; BA-02 core flows complete; BA-03 core booking policies approved (`BA-D-001…011`). Guest booking without accounts (`BA-D-012`), mandatory mobile contact (`BA-D-013`) and channel-based email verification (`BA-D-014`) remain approved. Online customer self-cancel/reschedule is within MVP, strictly before booked start (`BA-D-009/010` **as narrowed by `BA-D-015`**). In-branch reservations are created and changed with authorized owner/operator assistance in MVP; no independent in-branch booking-access handoff is promised. Operator-only arrival check-in, automatic no-show after owner-set grace, false no-show recovery, status progress, and fair barber rotation remain approved directions with outstanding detailed edge-case specifications.  
**Latest policy scope:** Each appointment selects exactly **one owner-defined active service**, which may itself be a fixed composite (e.g. Haircut + Beard), with its own displayed price and standard duration (`BA-D-017`). There is no multi-service cart, dynamic sum or concatenated schedule in first MVP. For online-originated reservations, a new management session requires a fresh email OTP delivered to the originally verified booking email (`BA-D-016`); no permanent guest login or publicly usable booking-reference access. Phone required both channels; online booking requires email plus email OTP before confirmation; in-branch email optional without verification prerequisite. Email OTP verifies email possession, **not phone ownership**. No paid SMS/WhatsApp provider assumed, no mandatory customer account, and no new optional feature can enter MVP without an explicit justified scope decision. Historical language in §§2, 15, 19–22 claiming in-branch guest self-management as an MVP obligation is **superseded by §21.3 / BA-D-015**; it remains a **post-pilot option**. Do not mistake this for canceling in-branch assisted booking itself.  
**Upstream stage gate:** Product Discovery closed **for BA handoff**, not for coding/implementation approval.

## 0. Reading guide and evidence conventions

Use the following labels strictly:
- **DECIDED (product direction):** choice expressly made by the founder/team during Discovery. Still subject to detailed BA policy rules.
- **REPORTED:** founder account of field experience or a prospective barber's statements; not independently verified.
- **PROPOSED:** analyst's suggested treatment; not an approved business policy.
- **HYPOTHESIS:** plausible expected result to validate with an actual operator/customer.
- **OPEN:** requires business-owner/appropriate policy-owner confirmation before a dependent rule is finalized.
- **DEFERRED:** outside the first release or subject to a later commercial decision.

**Historical BA05.4 refinement (later decisions supersede open-status wording):** §25 / BA-D-017 closes service-combination policy; §26 / BA-D-018 closes barber schedule inheritance and owner-managed exceptions. Earlier `BA05-Q02-REM` OPEN wording in §§23–25 is historical and is superseded on this specific matter. Start-time increment, optional buffers and how later schedule changes affect previously confirmed appointments are still OPEN.

**Latest approved scope decision:** BA-D-015 defers in-branch private access link/QR, guest self-service and independent personal progress retrieval for in-branch-originated reservations in the MVP. Earlier BA-D-009/012 rights are revised for the MVP **by source channel**; see §21.3. BA-D-013/014 contact and online OTP remain approved. Earlier OPEN/proposal language is historical evidence, not a current MVP commitment.

### Sources actually reviewed

| Source ID | Artifact | Use |
|---|---|---|
| SRC-01 | `Barber_System_Product_Discovery_Final_Handoff_v1.0.md` (2026-11-27) | Official Discovery phase gate, working scope M-01…M-13, evidence E-PD-001…013, risks and first BA work package |
| SRC-02 | `Barber_System_Product_Discovery_v1.5.md` (2026-11-27) | Detailed historical finding/decision chronology, including corrections to the walk-in definition |
| SRC-03 | `Business-Analysis-Skill.md`, v1.0.0 | Adaptive BA process, authority/evidence separation, useful minimum artifacts, handoff quality controls |
| SRC-04 | Founder statements reported during Product Discovery | Underlie SRC-01/SRC-02; no independent interviews or pilot operations audited by BA |

Neither SRC-01 nor SRC-02 represents confirmed willingness to pay, final operational policies, a tested pilot, or engineering specifications. Earlier informal walk-in practices describe **as-is** behavior, not the approved **to-be** process.

---

## 1. BA-01 — Business context and need

### 1.1 Business context

Barber System is a proposed multi-tenant SaaS offering one standard business-branded hosted website and a shared scheduling platform to barbershop owners. A tenant corresponds to one business/brand and may contain one or multiple branches with one or more barbers. A separate paid custom storefront implementation may be offered by the team; it is not a visual website builder and is not a prerequisite for the standard MVP.

**Prospective pilot evidence:** founder reports about 3–4 interested parties across solo, one-branch/multiple-barber, and multiple-branch/multiple-barber cases. One multi-branch prospect tried a private Claude-generated tool and was reluctant to publish it due to hosting effort and concerns about old walk-in customers. That prospect accepted **trying** the hybrid booking concept, but no first pilot or paying customer has been confirmed.

### 1.2 Problems, needs, and desired outcomes

| Need ID | Need / problem | Source | Desired business outcome | Evidence status |
|---|---|---|---|---|
| BN-01 | Informal WhatsApp arrangements and unclear service priority cause waiting, complaints, or friction (PS-001) | E-PD-001/002/003 | Appointments are understandable and less likely to conflict; customers know what time is offered | REPORTED; frequency and improvement unmeasured |
| BN-02 | Unposted, discretionary prices place awkward negotiation on the barber (PS-002) | E-PD-004/005/006 | Service price is visible before commitment; operator can refer to posted price | REPORTED; actual collection improvement HYPOTHESIS |
| BN-03 | Barbers want professional presentation of brand, services, images and offers | E-PD-004/008/009 | Published, usable branded presence with a booking entry point | REPORTED motivation; commercial value unmeasured |
| BN-04 | Shop owners fear that rigid new appointment practices will upset familiar customers (PS-003) | E-PD-009/010 | Existing walk-in customers can be offered a normal future appointment in person | REPORTED fear; actual retention impact unmeasured |
| BN-05 | The business needs a low-friction hosted service and consistent access to branch/barber schedules | E-PD-008/011/012/013 | Owner can manage the operation without maintaining a custom software deployment | Founder/product direction; adoption untested |

**Do not claim:** zero waiting, increased revenue or customer acquisition, a proven shop market percentage without reception, guaranteed price enforcement, or validated paid demand.

### 1.3 Operating models to accommodate

1. **Solo barber:** one person may simultaneously own the business, perform haircuts and manage appointments.
2. **One branch / multiple barbers:** working *reference scenario* for analysis; named-barber and any-barber requests coexist.
3. **Multi-branch business:** shared owner oversight, distinct branches/staff schedules, potential local delegated booking operator.

The reference scenario does not mandate which prospective shop becomes the first live pilot.

### 1.4 Business boundary (product-level)

**In candidate MVP scope:** M-01…M-13 from SRC-01, including onboarding, standard branded storefront, services/prices/durations, branch/staff profiles, online self-booking, assisted in-branch booking, **one authoritative appointment calendar**, basic appointment changes, owner-facing operation, conditional branch delegate, minimal confirmation, subscription activation and tenant/branch data safeguards.

**Outside the candidate MVP:** compulsory separate barber dashboards, independent walk-in queue, automated wait prediction, standalone 'barber busy' feature, forced online haircut payments, POS, advanced CRM/loyalty/inventory/payroll, AI, rich marketing automation, advanced reporting, visual website builder and automated recurring subscription charging. Custom storefronts are a separately arranged team service.

**Important boundary:** commercial packaging and payment link approach are working directions, not validated final prices or subscription acceptance rules.

---

## 2. BA-01 — Stakeholder, operational responsibility and authority register

| Stakeholder ID | Stakeholder / perspective | Performs / needs | Authority already supported by evidence | Authority NOT yet established |
|---|---|---|---|---|
| ST-01 | **Platform founder / product owner** | Defines product scope, pilot conditions, commercial packaging and company-level product intent | Founder has made PD-D-008 two-channel one-calendar direction and set candidate MVP direction | Who approves all final platform policies and commercial terms; should be explicit in BA signoff |
| ST-02 | **Tenant business owner** (buyer / account administrator) | Oversees business profile, barber/branch operations, appointments, commercial relationship with platform | **BA-D-001 approved:** owner controls prices, services, base hours, branch setup and delegation; can manage owned-business appointments | Exceptional booking overrides and precise cancellation/late/no-show policies still OPEN |
| ST-03 | **Delegated branch operator** (conditional role) | Makes in-person appointments, checks offered time, helps customers; could be a senior barber rather than receptionist | **BA-D-001 approved:** assigned-branch appointment viewing, creation, modification and cancellation under standard rules; **BA-D-002 approved:** may manually pick an eligible available barber or use automatic choice for in-branch any-barber requests | Booking override authority, late/no-show exceptions and cancellation deadlines remain OPEN; no cross-branch or pricing policy rights implied |
| ST-04 | **Barber / service provider** | Delivers services, is listed as schedulable staff, has service eligibility and availability | No mandatory barber user account in MVP; operational profile distinct from login | Who reports unavailability, overruns and leave; whether barber can override own reservations; future portal deferred |
| ST-05 | **End customer (online)** | Sees service/price, chooses branch/barber or any, reserves a time; can request own cancellation or new time via website | Online booking and **self-service cancellation/rescheduling APPROVED — BA-D-009**, subject to secure access and booking policy | Whether a customer account is required, precise verification method, editable fields, required contact data and privacy choices remain OPEN; **self-service cutoff DECIDED BA-D-010** |
| ST-06 | **End customer (arrives without reservation)** | Is offered a suitable slot by an owner/authorized operator, accepts/declines, waits or returns; may later self-manage own booking through secure website access | Same booking object and availability rules; **BA-D-009 applies regardless of creation channel** | Required identifiers/contact data and verification mechanism OPEN; **self-service cutoff DECIDED BA-D-010** |
| ST-07 | **Platform admin / support** | Provision tenant, activate plan, help resolve platform issues | Simple SaaS provisioning/activation is within candidate scope | Operational access to customer/tenant data, support-impersonation authority, audit controls OPEN; no unrestricted access assumed |
| ST-08 | **Implementation / QA / operations team** | Specify, build, validate and operate the approved capability | Responsible for downstream technical assurance after BA policies are agreed | Cannot invent pricing, cancellation, precedence, access or exception policies |

**Authority principle:** being the person who enters or edits an appointment does not automatically grant authority to change business policy or the shop's published prices. Similarly, access to a calendar does not imply access to another tenant's records. Policies should be owned by the business role accountable for their outcomes, then expressed as testable requirements.

### 2.1 Operating accountability (founder-approved authority boundary; detailed BA rules pending)

| Activity | Shop owner | Delegated operator | Barber profile | Customer | Status |
|---|---|---|---|---|---|
| Public online reservation | Not required to enter it | Not required to enter it | Target resource | Creates reservation | DECIDED channel, detailed rules OPEN |
| Assisted in-branch reservation | Can act | Can act for authorized branch | Target resource | Accepts/refuses offered time | Product direction, subject to operator feasibility |
| View branch appointment calendar | Oversee owned branches | View assigned branch as needed | No required login | Only own reservation information if made available | PROPOSED access boundary |
| Manage service prices, services and basic shop working hours | **Authorized owner** | **Not authorized** | No required login | No | **DECIDED — BA-AUTH-01** |
| Edit/cancel appointments within approved booking rules | **Authorized owner** | **Authorized in assigned branch** | No required login | **Own booking only, via secure website access** | **APPROVED BA-D-001 and BA-D-009**; timing/verification/eligible states TBD |
| Manage branches, create/revoke delegated operator access | **Authorized owner** | **Not authorized** | No | No | **DECIDED — BA-AUTH-01** |
| Change rules, prices or base shop opening hours | **Authorized owner** | **Not authorized** | No required login | No | **DECIDED — BA-AUTH-01** |
| Overbook, bypass validation, waive fees or override appointment policy | **OPEN** | **NOT implied by booking permission** | No implied role | No implied right | Exceptional authority OPEN; do not implement by default |
| Manage subscription activation | Own subscription/plan requests | No automatic authority | No | No | Platform staff operational authority remains to define |

---

## 3. Business-level context diagram and invariants

```text
Customer using branded website -------+
                                       |
                                       v
                                 Appointment service <---- Tenant owner / authorized branch operator
                                       |                        (in-branch assisted reservation)
                                       v
                           One shared availability calendar
                                       |
                                       v
                            Branch / service / barber schedule
                                       |
                              Owner / operator visibility

Platform admin -> tenant/plan provisioning (tenant access limited by policy)
```

**Known business invariants / requirement candidates:**
1. A reservation created from either channel is a reservation under the same availability and conflict rules (**DECIDED product intent**; acceptance behavior to specify in BA-02/03).
2. A customer arriving without a reservation is offered a time; if accepted, it is **booked in the system** and the customer may wait or return (**DECIDED product intent**).
3. A customer can request a named barber or any suitable barber. With **any barber**, website reservations are automatically assigned to one eligible available barber, while an authorized in-branch operator may select an eligible available barber manually or invoke automatic assignment (**APPROVED BA-D-002**). Tie-break criteria among multiple available barbers are OPEN for BA-03.
4. Separate tenants must not see one another's business/customer records (**mandatory safeguard**).
5. Delegated branch operators must not automatically receive authority over other branches (**safeguard**, detailed permission matrix OPEN).
6. Service prices and expected durations should be disclosed before confirmation (**MVP candidate**); actual collection control is a business adoption question, not a guaranteed product result.
7. No separate queue engine, untracked default walk-in service, or compulsory individual barber login is required for MVP (**current scope exclusion**). BA-D-004 now approves simple manually reported service progress as MVP direction; an exact live countdown or automated arrival time is NOT approved. See §10.

---

## 4. BA approach — lean route and decision gates

| BA work package | Main question | Useful output | Approval/next decision |
|---|---|---|---|
| **BA-01 — Context & authority** | Who acts, owns policy and can approve changes? | Stakeholder/authority matrix, context, scope and specific open decisions | **COMPLETED — BA-AUTH-01 approved (choice A)** |
| **BA-02 — Future workflows** | How do the two booking channels work, including exceptions? | Short online/in-branch processes, alterations and fail cases | **Core paths documented:** BA-02.1 drafted, BA-02.2 choice C approved, and change/cancellation paths drafted; timing and exception policies move to BA-03 |
| **BA-03 — Rules & lifecycle** | What makes a slot bookable, and what happens for late/no-show/overrun/change? | Business rule IDs, decision tables and booking lifecycle | Founder/appropriate tenant policy owner signs off on behavior |
| **BA-04 — Data, access, quality** | Which fields, roles and safeguards are needed? | Minimal glossary, authorization boundaries and quality scenarios | Privacy, tenant isolation and identity assumptions resolved |
| **BA-05 — Requirements & acceptance** | Can each core capability be tested and traced? | Prioritized business/stakeholder/functional/quality/transition requirements | Verify and validate; no orphan features or untestable terms |
| **BA-06 — Release/pilot handoff** | Is there enough clarity for System Design? | Baseline, open items, pilot responsibilities, downstream handoff | GO for System Design, or HOLD dependent items |

**Not yet doing:** UI layouts, database schema, API endpoints, code, capacity claims, fixed SLA, final tech stack or System Design.

---

## 5. Open decisions, hypotheses and risks

| Ref | Question or risk | Status / significance | Accountable role | Required evidence and timing |
|---|---|---|---|---|
| **BA-AUTH-01** | Branch operator authority vs owner authority | **DECIDED — Choice A, 2026-11-27:** branch-scoped booking management only; owner alone changes prices, services, base working hours and delegates access | Founder/product; pilot tenant owner for adoption review | Preserve branch scope in requirements and QA; revisit only on explicit change |
| BA-OPS-01 | What happens if a solo barber has no free person to create in-branch appointments during a haircut? | OPEN / launch adoption risk | Founder + pilot operator | Demonstrate workflow with a real shop before pilot go-live |
| BA-BOOK-01 | What are modification, cancellation, late/no-show and overrun policies? | **PARTIALLY DECIDED:** BA-D-005 ordinary overrun; BA-D-006 automatic no-show; BA-D-007 operator-only check-in; BA-D-008 false-no-show recovery; **BA-D-009 customer self-service cancel/reschedule with operator fallback; BA-D-010 self-service available strictly before scheduled start**. Eligible checked-in state and access/verification details OPEN. | Founder/product + tenant owner | See BA-03.7/03.8 (§§15–16); test all transitions before release |
| **BA-BOOK-02** | Who assigns the barber for an any-barber request? | **DECIDED — Choice C (BA-D-002):** automatic online; optional manual or automatic in-branch. **Fair Rotation is APPROVED (BA-D-011); implementation-independent fine rules remain for BA-04/05 review.** | Founder/product | Preserve explicit customer preference and branch-specific eligibility; detail tie-break in BA-03. |
| **BA-ARRIVE-01** | Who records customer arrival, distinct from booking creation or service start? | **DECIDED — BA-D-007:** only tenant owner or authorized operator for the booking's branch records `Checked In`; no customer self-check-in for MVP. Physical presence without a recorded event remains an operational false-no-show risk. | Founder/product; pilot owner/operator verify usability | Preserve limited branch scope; check-in event must precede no-show processing, and missed-check-in recovery remains **OPEN** under BA-ARRIVE-02. |
| **BA-ARRIVE-02** | If a customer arrived but staff forgot check-in and auto no-show ran, who can correct the record and what happens to the released slot? | **DECIDED — BA-D-008 (2026-11-29):** owner/authorized branch operator records mistake/reason; restores original booking only when still feasible with no conflict, else offers new available booking requiring customer acceptance. Preserve history; never displace another customer. | Founder/product approved; shop owner validates in pilot | Detailed timing, false-no-show event classification and concurrent correction to be verified BA-04/05 and tests; see §14. |
| **BA-BOOK-03** | Which eligible barber is selected automatically when several qualify? | **DECIDED — BA-D-011 (2026-11-29): Fair Rotation among eligible and available barbers** for automatic choices; specific named-barber and manually assigned in-branch choices are unaffected. Rotation scope, exceptional skip/tie handling and interaction with manual assignments remain fine-detail items to specify without changing this policy. | Founder/product + pilot owner to validate operational suitability | §17; test eligibility, skip, non-conflict and fairness qualitatively; do not promise equal total workload. |
| **BA-DUR-01** | How is expected service duration defined for scheduling? | **APPROVED BA-D-003:** one business-owner-defined standard duration per service, common to all barbers of the business. No barber-specific duration setting in MVP. | Founder decision, 2026-11-27 | Define interval and conflict rules using the configured duration; do not use actual variability to imply an exact completion time. |
| **BA-VIS-01** | Can a customer see meaningful progress of their own booking without a fictitious countdown? | **APPROVED MVP DIRECTION — BA-D-004 and BA-D-005:** manually record start/end, show privacy-preserving last-known service progress; ordinary overruns do not trigger mandatory rebooking, automated ETA or cascade. | Founder/product + pilot branch operator | Validate updates with pilots; specify access/freshness in BA-04; see §§10–11. |
| **BA-BOOK-04** | Who can perform voluntary cancellation / rescheduling? | **DECIDED — BA-D-009 / BA-D-010:** customer may securely manage own eligible appointment **before booked start time**, with owner/authorized branch operator as fallback; applies to both booking origins. Verification and post-cutoff staff exception policy remain OPEN. | Founder/product | Reflect in future-state paths and BA-04 access matrix; §15 |
| **BA-BOOK-05** | What cancellation and rescheduling cutoff applies? | **DECIDED — BA-D-010 (2026-11-29):** simple self-service cutoff at the **original scheduled start**, with no owner-configurable advance-notice duration in MVP. No customer self-change at or after scheduled start. Other eligibility, staff exceptions and any fees remain OPEN. | Founder + pilot tenant owner | Preserve BA-D-010, add boundary tests; any change requires founder approval |
| BA-CUST-01 | What minimum contact fields, ownership verification and delivery/confirmation channel are needed for a guest to access a booking? | **OPEN:** guest model approved, but phone/email requirement, ownership proof, message delivery, in-branch handoff and recovery remain to specify. | Product + pilot owner | BA-04.3 review and acceptance tests; see §19. |
| **BA-CUST-02** | Mandatory customer account vs guest booking? | **DECIDED — BA-D-012 (2026-11-29): Guest Booking + Secure Individual Booking Access for both online and in-branch reservations.** | Founder/product | Do not require signup/login to book or manage own individual appointment. Implement secure ownership verification after separate mechanism decision. |
| BA-PILOT-01 | Which interested shop agrees to become the first live pilot and give access to an operator? | OPEN / no contract claimed | Founder | Obtain explicit participation/feedback arrangement before go-live |
| BA-COMM-01 | Which subscription price/package, billing cycle, setup fee and simple URL packaging will be offered? | OPEN / commercial | Founder/product | Commercial choice and willingness-to-pay test; not a reason to pause BA-02 |
| BA-SEC-01 | How will isolation and permission checks be verified? | Release-blocking safeguard | BA specifies access; System Design/Architecture/QA prove | Document access matrix and tests before release |

### Initial measurable pilot learning goals

Track, where practical and privacy-appropriate: reservation source, branch, assigned barber/service, promised appointment time vs actual service start, conflict attempts, canceled/late/no-show cases, operator burden, in-branch offer acceptance, and customer complaints. **All quantitative baselines and targets are TBD; none are fabricated or presumed validated.**

---

## 6. BA-01 closure and decision log

**BA-01 status: CLOSED for the current analysis stage.** Founder explicitly selected **Choice A** on 2026-11-27. The owner governs prices, services, basic opening hours and delegation. A branch operator may view, create, edit and cancel appointments for **their assigned branch only**, subject to the same booking policies as the owner. These actions do not include overbooking or business-rule overrides unless later explicitly authorized. The barber profile remains schedulable without a compulsory account.

| Decision ID | Statement | Authority / evidence | Status | Design implication to preserve (without designing solution yet) |
|---|---|---|---|---|
| **BA-D-001 / BA-AUTH-01** | Use **Owner Policy Control + Branch-Scoped Booking Operations** for first MVP | Founder explicit choice in current conversation, 2026-11-27 | **APPROVED founder decision** | Differentiate user sign-in role and barber resource; protect tenant and branch boundaries; an operator cannot change price, service definitions or base hours. |

Business owner/pilot shop validation is still needed before release, particularly where an operator is a barber with limited time to use a device. This does **not** reopen the founder's approved product direction.

---

## 7. BA-02.1 — Future-state booking processes (2026-11-27)

**Purpose:** translate the approved two-channel booking model into consistent business flows without making unapproved cancellation, timing or exception policies. **Model type:** to-be process; it is NOT a description of all current shops' existing behavior.

### 7.1 Booking process boundaries and actors

- **Trigger:** customer requests a barber service and appointment time either through the shop's branded website or in person at a branch.
- **Success end condition:** a reservation is *confirmed in the shared schedule* for an eligible service, branch, barber/resource and time, with visible price and basic confirmation information. Confirmation delivery mechanics and identifiers are not yet approved.
- **No-booking end condition:** no acceptable time, customer declines, invalid information, or a conflicting time is no longer available; no confirmed appointment is silently created.
- **Actors:** customer; owner or branch-scoped operator for in-person route; schedulable barber profile (not necessarily a logged-in actor); platform booking capability.
- **Business record:** one appointment model and one authoritative logical availability source across booking channels. Individual barber/branch availability remains distinct, not one undifferentiated chair/calendar.

### 7.2 FLOW-01 — Customer self-service online booking

| Step | Actor | Business activity | Known vs unresolved |
|---|---|---|---|
| O1 | Customer | Open the barbershop's branded booking website. | DECIDED, PD-D-008 |
| O2 | Customer | Select branch when relevant, service(s), and preferred named barber or **any eligible barber**. | M-04/M-05/M-06; for **any barber**, assignment is automatic (BA-D-002); multiple-service combinations TBD |
| O3 | Booking capability | Show service price, expected duration and times consistent with that branch's working hours and barber availability. | Display and common availability DECIDED direction; precise slot granularity/eligibility BA-03 |
| O4 | Customer | Select a suitable time, supply only required details, review and confirm. | Core flow supported; mandatory fields and consent TBD BA-04 |
| O5 | Booking capability | Recheck availability at confirmation. For **any barber**, automatically select one eligible and available barber and confirm a reservation associated with that specific barber. If the resource/slot is no longer valid, do not confirm it. | **APPROVED BA-D-002 + M-07**; BA-D-011 Fair Rotation and exact conflict handling BA-03 |
| O6 | Booking capability | Make reservation visible to owner/authorized branch operator and provide confirmation to customer. | Core M-09/M-11; channel and format TBD |

### 7.3 FLOW-02 — Staff-assisted booking for an arriving customer ("Walk-in")

| Step | Actor | Business activity | Known vs unresolved |
|---|---|---|---|
| W1 | Customer | Arrive at the branch without a reservation and ask for service. | DECIDED corrected interpretation, E-PD-013 |
| W2 | Owner / branch operator | Look up the SAME schedule, taking account of requested service and named/any barber preference. For **any barber**, operator may select an eligible, available barber or request automatic assignment. | **APPROVED BA-D-001 + BA-D-002**; branch-scoped permissions apply |
| W3 | Owner / branch operator | Explain price, expected service duration and closest suitable open appointment; offer customer the option. | Product direction; method of choosing "closest" remains candidate rule |
| W4 | Customer | Accept offered appointment or decline. | DECIDED; decline means no confirmed appointment |
| W5 | Owner / branch operator | If accepted, confirm appointment in the SAME booking system against the selected or automatically assigned eligible available barber. Recheck availability at confirmation; do not overbook. | M-07/M-08, **APPROVED BA-D-002**; Fair Rotation is approved when automatic (BA-D-011); exact rotation mechanics pending |
| W6 | Customer | Either wait at the shop or leave and return at the appointed time. | DECIDED; not a separate queue status |

**Correction preserved:** In-branch booking is not a separate live walk-in queue, an occupancy marker, a mandatory reception role or permission to serve someone outside the booking record by default. If no operator is available, operational compliance is a **pilot risk**, not a feature silently added.

### 7.4 Shared business constraints (candidate rule IDs)

| Rule candidate | Meaning | Status / authority |
|---|---|---|
| **BR-C01** | Both creation channels use a shared availability and confirmed-appointment record. | **DECIDED product direction** PD-D-008 |
| **BR-C02** | A conflicting second reservation cannot be confirmed for the same required barber/resource/time. | **DECIDED correctness goal**, exact conflict criteria BA-03 |
| **BR-C03** | Show price and expected duration before customer confirms/accepts appointment. | **MVP candidate**, to express as acceptance requirement |
| **BR-C04** | Operators can book/alter/cancel appointments only in authorized branches and cannot modify shop price/service/base hours. | **APPROVED**, BA-D-001; cancellation limits TBD |
| **BR-C05** | A shop's tenant data and another shop's records are isolated. | **Required release safeguard**, access detail BA-04 |
| **BR-C06** | For **online any-barber** booking, the system automatically assigns one eligible available barber at confirmation; for **in-branch any-barber**, owner/operator may choose a specific eligible available barber or use automatic selection. Named-barber requests must respect the customer's explicit choice. | **APPROVED founder policy — BA-D-002**, automatic Fair Rotation APPROVED by later BA-D-011 (§17); detailed mechanics OPEN |

### 7.5 Important exception paths (not arbitrarily resolved)

| Exception | Minimum safe expected behavior | Details not yet approved |
|---|---|---|
| No available time | No booking made; show/offer alternatives or decline | How far ahead to search; future dates; special request policy |
| Two channels request same slot concurrently | Only one conflicting booking may succeed; other must be re-offered another time | Time hold, retry, selection ordering, final confirmation UX |
| Requested named barber unavailable | Do not silently assign a different barber | Whether to offer any-barber alternative requires customer agreement |
| Customer says "any barber" | Online: automatic eligible-barber assignment; in-branch: operator manually picks eligible barber or invokes automatic assignment | **BA-D-002 approved**, Fair Rotation approved by later BA-D-011 (§17) |
| Customer cancels or requests new time | **BA-D-009:** customer self-service via secure website access to own booking; owner/operator helps for authorized branch. Always validate rules and current availability. | **Self-service cutoff decided BA-D-010**; proof of ownership, notifications, exact editable fields TBD; see §§15–16 |
| Customer arrives early/late or fails to appear | Avoid silently overriding existing confirmed commitments | Grace period, no-show definition, freed slot treatment TBD |
| Haircut runs beyond estimated duration | Preserve original confirmed times; actual service may start late; progress displays last recorded service state without exact ETA; no automatic rebooking | **BA-D-005 APPROVED**; deliberate separate change requests follow normal policy (still OPEN) |
| Branch has no available operator | Cannot assume in-branch booking was entered | Operational fallback/solo scenario needs pilot walkthrough |
| Customer asks for price exception | Operator cannot edit the service's published price | Discounts/tips/payment handling and override authority TBD |

### 7.6 Preliminary business booking lifecycle (unapproved policy)

```text
Request / Inquiry
   |-- no suitable time / customer declines --> No booking
   `-- price, service, resource and time agreed --> Confirmed appointment
          |-- service takes place --> Completed [candidate]
          |-- approved cancellation --> Cancelled [candidate]
          |-- late / no-show --> Resolution policy [OPEN]
          `-- change request --> Recheck availability, then replace/revise [OPEN]
```

`Inquiry` and `No booking` are **business process events**, not mandated database status values. `Completed`, `Cancelled` and `No-show` behaviors and required timestamps are **BA-03 candidates**, not approved system state transitions.

### 7.7 Reference tests and cross-segment fit

| Scenario ID | Case | Expected / knowledge boundary |
|---|---|---|
| **AT-01** | One customer books online while operator books overlapping time for same barber | At most one conflicting booking becomes confirmed; no silent double assignment (known intent) |
| **AT-02** | Walk-in accepts earliest suitable appointment and waits or returns | Same confirmed reservation appears in branch calendar; no separate queue booking (known intent) |
| **AT-03** | Customer chooses specific barber unavailable at requested time | Offer eligible times; do not silently substitute barber (proposed confirmation control) |
| **AT-04** | Operator assigned to Branch A attempts to modify Branch B booking, prices or base hours | Access denied for prohibited action (approved role boundary) |
| **AT-05** | Solo barber is cutting hair, and arriving customer requests in-person booking | Operational feasibility unknown; observe pilot, do not fabricate a receptionist |
| **AT-06** | Online customer books with "any barber" while two barbers are eligible/free | Confirmation identifies one eligible available barber automatically; never leave assignment blank. Fair Rotation applies under BA-D-011; the exact first choice depends on the business rotation state. |
| **AT-07** | In-branch operator books for "any barber" | May select an eligible available barber manually **or** request automatic assignment; same availability/conflict checks as online. |
| **AT-08** | Operator manually selects barber who cannot perform service or is unavailable | No conflicting/ineligible appointment is confirmed; show alternative availability or request a new choice. |
| **AT-09** | In-branch operator attempts manual assignment to barber in another branch or tenant | Reject unauthorized or wrong-branch assignment; do not expose another tenant's information. |
| **AT-10** | Appointment is moved to a different slot/resource | Check authorization and new slot availability before applying; original confirmed appointment remains intact if the requested change fails; deadline/customer permissions TBD. |

All performance, delay, capacity, conversion and willingness-to-pay numbers remain TBD until evidence exists.

---


### 7.8 BA-02.2 — Any-barber allocation policy (founder decision; 2026-11-27)

**BA-D-002 / BA-BOOK-02 — APPROVED (Choice C).** The founder expressly approved:

1. **Online self-booking:** if the customer selects **Any Available Barber**, the booking capability automatically assigns an **eligible available barber**.
2. **In-branch assisted booking:** if the customer selects **Any Available Barber**, the authorized owner/branch operator can **manually choose an eligible available barber** **or** use automatic assignment.
3. **Named-barber request:** the customer-selected barber must be honored if eligible and available; never silently replace a named barber with another.
4. **Both channels use the same confirmed-appointment records** and enforce the same time/resource non-overlap constraints, with revalidation at confirmation. An operator does not receive overbooking privileges merely because they can choose a barber.
5. **An actual barber must be associated with each confirmed appointment**, regardless of channel. "Any barber" describes how a barber is selected, not a permanent unassigned resource or a separate calendar.

**Current policy update (2026-11-29):** BA-D-011 in §17 now APPROVES Fair Rotation for automatic selection, superseding the historical OPEN tie-break discussion in the paragraphs below. Detailed rotation policy remains to refine.

**Business meaning / boundary:** this choice covers **who selects a barber in each channel**. At the time of BA-D-002 this did **not** approve how the chooser prioritizes equally eligible barbers; **this historical gap was later resolved at policy level by BA-D-011 / Fair Rotation in §17.** No algorithm or numeric service-time rule is invented here.

#### Decision table — customer preference and channel

| Channel | Customer barber preference | Authorized selector | Allowed result | Not allowed |
|---|---|---|---|---|
| Online | Named barber | Customer identifies specific barber | Confirm that barber if eligible/available | Silent substitution; conflicting confirmation |
| Online | Any available | System selects | Confirm one eligible/available barber automatically | Manual intervention as default prerequisite; unassigned confirmed booking |
| In-branch | Named barber | Customer identifies; operator records | Confirm that barber if eligible/available | Operator changing preferred barber without customer agreement |
| In-branch | Any available | Operator chooses manually OR requests system choice | Confirm one eligible/available barber under same rules | Unavailable or unqualified assignment, unauthorized branch, forced overbooking |

**Eligibility concept to refine in BA-03:** the barber must belong to the selected branch, be able to perform the selected service, and have compatible working availability covering the full booked interval. The specifics of service duration, breaks, leave, buffers and changes of working hours remain business-policy questions, not predefined code design.

### 7.9 BA-02.3 — Basic modification / cancellation business paths (historical draft; updated by BA-D-009 in §15)

**Why here:** scope M-09 includes basic appointment changes and cancellations. Record the normal process now, leaving limits and authority for edge cases to BA-03.

**Change request (original v0.3 staff-assisted path; supplemented/superseded by §15):** customer **may now directly request a new time through secure website access to their own booking (BA-D-009)**, or seek assistance from the owner/authorized operator. The actor must be authorized; the requested change must be allowed (**deadline/conditions OPEN**); new availability and barber eligibility are rechecked; if confirmation is impossible, **the original confirmed booking is retained**. Staff cannot exceed branch scope. See §15 for the approved channel and test scenarios.

**Cancellation request (reconciled with §15):** a customer may **cancel their own reservation from the website through secure booking access (BA-D-009)** or ask an authorized owner/operator to do so. Check actor authorization and the cancellation policy (**window/conditions OPEN**); if permitted, record cancellation and release the affected reservation commitment consistently. Otherwise leave the original booking unchanged. Exact customer confirmation delivery remains OPEN.

**No-show, late arrival, haircut overrun:** remain exception analysis for **BA-03**. No grace-period minutes, financial penalties or automatic forfeiture are inferred.

### 7.10 Working business requirements / traceability (not implementation specs)

| Candidate requirement ID | Business-level statement | Source / reason | Status | Illustrative acceptance evidence |
|---|---|---|---|---|
| **FR-BK-01** | Self-service bookings using the 'any available' option shall receive an eligible available barber automatically upon confirmation. | BA-D-002; BN-01; M-06/M-07 | Approved direction, wording for BA-05 review | An online 'any barber' confirmed booking shows an actual eligible barber. |
| **FR-BK-02** | An authorized branch operator shall be able to manually select an eligible available barber or use automatic selection for an in-branch 'any barber' appointment. | BA-D-002; M-08/M-10 | Approved direction, wording for BA-05 review | Both alternatives create a normal confirmed appointment in that branch. |
| **FR-BK-03** | Both booking channels shall refuse confirmation that conflicts with an existing commitment for the assigned barber's required time. | PD-D-008; M-07; BN-01 | Decided goal; detailed interval rules pending | Concurrent incompatible requests cannot both become confirmed for same barber. |
| **FR-BK-04** | A request for a specific barber shall not result in another barber being assigned without customer agreement. | E-PD-003 / customer expectation; protective constraint | Proposed safeguard for BA-03 review | Unavailable named barber results in alternatives, not silent substitution. |
| **FR-BK-05** | A branch operator shall not book or alter appointments outside authorized branch scope or change business-owner policies. | BA-D-001; M-10/M-13 | Approved boundary; implementation details BA-04/05 | Operator in Branch A cannot create a Branch B appointment. |

**Historical status update (at v1.0):** customer self-service cancellation/rescheduling rights are **APPROVED (BA-D-009)**; late/no-show and overrun directions were approved as detailed in §§11–14. The **cutoff was OPEN at v1.0 but is RESOLVED in §16 (BA-D-010)**. Still open now: some state eligibility, secure booking verification, allocation tie-break, precise service interval/buffer handling, confirmation delivery, and pilot metrics. Shop-wide standard service duration remains approved (BA-D-003).

## 8. BA-02 status and next decision

**BA-01:** CLOSED and approved. **BA-02.1:** core online and in-branch flows documented. **BA-02.2:** **APPROVED founder choice C**, with branch and eligibility safeguards. **BA-02.3:** basic change/cancellation request paths drafted without inventing policy deadlines. **BA-02:** core process mapping **sufficient to move to BA-03**; real-shop operator usability remains a pilot validation risk.

**Historical status at BA-02 close (later updated in §§9–18) — BA-03 (Scheduling Rules & Appointment Lifecycle):** standard service duration and simple manually recorded progress are approved directions (BA-D-003/004); continue with slot buffers, appointment changes, late/no-show and overrun policies, access controls and assignment tie-break. Refer to §10 for the newest state.

**Next high-value founder question (BA-03.2):** The founder proposed that booked customers may view the progress of those ahead or a countdown when a service overruns. Is this actual live progress (requiring start/finish status events from a responsible operator), or only a timetable-based estimate? Who can maintain trustworthy status during busy periods? This decides whether and how such visibility belongs in MVP without inventing live data.


## 9. BA-03.1 — Standard service duration and delayed-service visibility (2026-11-27)

### 9.1 Evidence and explicit decision

**Source: founder's explicit answer to BA-03.1 (2026-11-27).** Reported context: real barbers take somewhat different times to perform the same service, but the founder considers those differences limited enough that **one standard expected duration for each service, defined by the business owner, is sufficient for MVP**. The founder expects occasional overruns and regards them as tolerable if customers can understand how far earlier appointments have progressed. This is a **founder policy decision plus a proposed visibility concept**, not independent operational measurement or confirmed customer acceptance.

**BA-D-003 / BR-TIME-01 — APPROVED (founder).**

1. Each service has an **expected duration** configured by its tenant business owner. It applies to every eligible barber delivering that service within the business; per-barber overrides are **not an MVP requirement**.
2. The expected duration contributes to evaluating whether the selected barber has enough uncommitted time for the requested appointment. Other governing constraints (working hours, breaks, unavailable periods, multi-service handling, buffer and slot granularity) remain to be specified in BA-03.
3. Actual service duration may differ. The expected duration is **planning data, not a guaranteed exact end time**, and approved appointments must not be silently overwritten, reassigned, cancelled or moved solely because a previous service ran late.
4. Only the **business owner** may change the service's standard duration, because service configuration is part of BA-D-001 owner policy control. A branch operator may book appointments but may not change the configured service duration.

**Illustration, not actual pilot data:** If a haircut is configured as 30 minutes, the booking interval requires 30 scheduled minutes for any eligible barber; a haircut completed after 35 minutes is an operational overrun that needs an appropriate response, not evidence that the next previously confirmed booking has silently shifted by 5 minutes.

### 9.2 Separate concept: live service progress and countdown (BA-VIS-01 — OPEN as of v0.4; resolved in §10)

The founder described a customer looking at the website at 3:45 PM for a 4:00 PM appointment and seeing that someone before them has not yet been served, or following a counter/progress indicator. This is a newly elicited **desired outcome**: customers can understand likely lateness before traveling or waiting. It was NOT part of the approved two-channel booking-only model and must not be presented as already functioning or intrinsically available from a scheduled calendar.

| Information | Can be inferred from booked appointments alone? | Business qualification |
|---|---|---|
| Customer's own confirmed appointment time | Yes | Show as agreed schedule; don't silently revise it |
| Number of earlier **scheduled** appointments for the same barber | Potentially | A schedule count, not proof those services have started/finished; never count across unrelated barbers |
| Actual service in progress / actual number physically ahead | **No** | Requires someone or a reliable operational source to record start/finish or equivalent real events |
| Accurate live countdown to service start | **No** | Cannot promise exact minutes from configured durations alone; overrun, early completion, breaks and no-shows introduce uncertainty |
| Estimated delay | Only provisionally | Would require clear estimation assumptions, freshness indication and safe wording; no estimation algorithm approved |

**Implementation-independent operational dependency:** A live progress feature implies a **service execution lifecycle** and trustworthy update responsibility; a booking confirmation does not itself prove the customer arrived or haircut began. This is distinct from the previously rejected separate 'barber busy' button for unrecorded walk-in work. All customers are intended to receive a booking; recording actual service progress, if desired, would be a new activity on those bookings.

**Minimal initial treatment proposed, not approved:** Retain the promised time and confirmation clearly; avoid automatically publishing false 'X minutes remaining' or asserting 'only one person ahead' without actual operational data. Defer advanced live ETA/queue engine. Resolve whether a simple real service status (e.g., not started / in service / completed, updated by an authorized operator) is worth including in the first MVP and workable in the pilot setting.

**Safety/privacy note:** Do not show other customers' names, phone numbers, or booking details in another customer's status page. Confirm authorization and data minimization in BA-04.

### 9.3 Candidate requirements and acceptance checks (not all approved)

| ID | Statement | Status | Acceptance / verification idea |
|---|---|---|---|
| **BR-TIME-01** | A tenant owner establishes one expected duration per service for all barbers serving that service. | **APPROVED — BA-D-003** | Same service uses same published planning duration for two different barbers; authorized owner can change it, operator cannot. |
| **FR-SCH-01** | Availability checks reserve sufficient scheduled time for the configured expected duration when confirming an appointment on a particular barber. | Draft requirement derived from approved policy, for BA-03 review | Appointments with overlapping required intervals for one barber cannot both be confirmed. |
| **BR-TIME-02** | A previous service running late does not automatically alter later confirmed reservations. | **APPROVED — BA-D-005**, with no required operator schedule edits for ordinary overruns | Original scheduled time stays visible; service execution state may indicate previous service still active. |
| **SR-VIS-01** | The customer may see meaningful own-booking timing/progress information without other customers' personal data. | **OPEN candidate**, scope and data truthfulness unapproved | Display can distinguish scheduled estimate from live measured status; does not show other customers' identities. |

### 9.4 BA-03 next action / decision question (historical v0.4; see §10 for latest)

**BA-03.2 / BA-VIS-01:** Does the first MVP need **genuine live progress** of the customer's turn? If so, who can mark when a service starts and ends for each appointment, including in a branch without reception? A mere calendar-based countdown must not be described as actual progress. Separately settle late/no-show and overrun policies without assuming automatic reallocation of promised bookings.

**Phase status:** BA-03.1 **APPROVED** for standard service duration; BA-03 broader rules remain **IN PROGRESS**. No coding, architecture, per-barber duration feature or live ETA feature has been approved by this section.


## 10. BA-03.2 — Manual service progression and customer visibility (2026-11-27)

### 10.1 New founder evidence and its limits

**Source:** founder's explicit BA-03.2 response on 2026-11-27 (**E-BA-004**). The founder considers marking a booked service **started** and **completed** operationally feasible: a shop may appoint a receptionist/branch operator, and where it has none a barber often has a short break (the founder estimated roughly two to five minutes) between customers in which an update could be made. The founder also expects a simple future frontend interaction to reduce effort.

**Evidence classification:** REPORTED founder field understanding and operational expectation; no pilot observation, verified proportion of shops able to staff reception, measured average break time, update compliance rate, or usability test is available. Hiring reception must not become a prerequisite of the product; a simple UI is a design objective, not evidence of feasibility.

### 10.2 Decision: BA-D-004 — APPROVED as MVP direction, not yet pilot-validated

**Founder-supported business direction:** for **existing confirmed bookings**, allow an authorized person to record actual service **start** and **finish** as lightweight actions. This is a **service execution update on the unified reservation**, not a separate walk-in queue or an 'unbooked barber busy' mechanism. Customers may check minimal progress related to their own appointment and whether the preceding service is still marked in progress, when credible status data is available.

**Boundaries:**

1. Booking **scheduled time** and **service execution status** are different concepts. Recording a delayed service does not by itself reassign or move later confirmed reservations.
2. Initial operator authority follows **BA-D-001**: business owner and delegated operator for their authorized branch may record service events. A barber who is also the owner or authorized delegate may do so. **Whether every barber receives a narrowly scoped status-only action without an individual dashboard/login remains OPEN** for BA-04; no implicit shared credentials or unapproved cross-branch access.
3. Public/customer view must show only information needed to understand the **customer's own appointment** (including non-identifying previous-slot status if authorized), and must not disclose another customer's identity, telephone, service or private booking details.
4. A status labelled real or current depends on recorded events. Show last-known update or an equivalent freshness/staleness indication; if no update exists, do **not** display fabricated live progress or a confident 'only N minutes left'.
5. **Exact countdown, automatic ETA, real-time queue position, predicted departure time, and automatic cascading reschedule** remain outside the approved MVP direction; treat any such concept as a later hypothesis.
6. No specific number of clicks, seconds per action, or required break duration is asserted. Time-to-update and compliance should be observed with real operators in pilot testing.

### 10.3 Provisional lifecycle slice and responsibility

```text
Confirmed booking
    |  Authorized user records actual start (when service begins)
    v
In Service (start recorded; customer may see appropriately scoped status)
    |  Authorized user records actual finish
    v
Completed (finish recorded)
```

These are **business events and candidate lifecycle states**, not prescribed database columns or a complete state machine. Cancelled, late, missed, mistaken taps, early arrivals, reversals and overrun interactions still require BA-03 policy and BA-04 authorization/data controls. An operator must not mark a service as started or completed unless that event actually occurred.

### 10.4 Requirements and validation scenarios

| ID | Working statement / business control | Status | Acceptance or field-validation idea |
|---|---|---|---|
| **BR-PROG-01** | A confirmed booking can be marked as started and subsequently completed by an appropriately authorized actor, representing real service events. | **BA-D-004 direction APPROVED; exceptions to refine** | Start/finish action updates the relevant booking, not unrelated records; timestamps reflect actual recording/event conventions TBD. |
| **FR-PROG-01** | Owner and authorized branch operator can perform simple start/finish updates for bookings within their permitted scope. | **MVP candidate derived from BA-D-004** | Operator for Branch A cannot update Branch B; price/service/base-hours settings remain inaccessible. |
| **SR-PROG-01** | Customer can see their own booking progress and non-identifying status context when service updates are present. | **MVP direction APPROVED; exact display/access TBD** | Customer sees own time and last-known relevant status; no previous customer's name, phone or booking specifics shown. |
| **QR-PROG-01** | Display does not imply a live update where no recent actual update is known. | **Proposed quality safeguard for BA-04** | No start event -> no fabricated 'in service' state; stale data labelled rather than automatically advanced by elapsed time. |
| **TR-PROG-01** | Shop operators can practically record status without disrupting haircuts or appointments. | **Pilot validation pending** | Observe update completion/lag and operator burden in a real single-branch and, if possible, a multi-branch setting. |

### 10.5 Historical proposal: actual overrun versus confirmed time (**RESOLVED / SUPERSEDED by §11**)

**BA-03.3 — BA-BOOK-01 / BR-TIME-02:** Suppose a customer booked **4:00 PM**, but the prior appointment is still *In Service* at **3:55 PM** and is likely to run over. Preferred safe policy to confirm with founder/tenant policy owner:

- Retain the customer's originally confirmed **4:00 PM** unless an authorized rescheduling action explicitly changes it.
- Display a truthful notice that an earlier service is still underway and a **delay may occur**, rather than claiming a precise new start time.
- Do not automatically postpone all later confirmed reservations based only on elapsed service time.
- Specify who may contact the customer, offer an alternative and approve a changed time if the delay becomes significant. No numeric threshold is invented here.

Historical proposal status: **SUPERSEDED**. The founder confirmed a simpler, narrower policy in **BA-D-005 / §11**: preserve booked times, provide Live Progress only, and impose no obligatory operator rescheduling or delay notice for ordinary overruns. At that historical stage, grace period, no-show, cancellation and allocation tie-break remained OPEN; **later decisions resolve these as described in §§12–17**.

### 10.6 BA status

**BA-03.1:** closed for standard expected duration. **BA-03.2:** founder approved the manual status-updating approach as a practical MVP direction; **operational validation and limited-action authorization still pending**. **BA-03 overall:** in progress. Overrun decision subsequently approved in **BA-D-005 / §11**. Next decision: late arrival and no-show treatment.


## 11. BA-03.3 — Ordinary service overruns: progress-only policy (2026-11-27)

### 11.1 Founder statement and clarification — E-BA-005

The founder explicitly directed that the MVP should **only use Live Progress to handle ordinary haircut delays**, with no added complexity to reschedule booked appointments. A customer arriving at the agreed time may wait a short period; the business does not want the system to cascade/change later slots or routinely require the shop owner/operator to edit booking times when a service overruns. This expresses a **product policy decision**, not a measured claim that every customer will accept all delays.

**Status:** DECIDED — **BA-D-005** (founder/product authority). Pilot acceptance under genuine delays remains a validation activity. No numerical delay threshold or tolerance has been established.

### 11.2 Approved business behavior / limits

1. A confirmed appointment retains its originally booked **scheduled time** even when the preceding service is still marked `In Service`. Actual service start can be later than that time.
2. The customer's progress view shows **last-recorded progress** of their own booking and appropriate non-identifying preceding-service information where available. No numeric wait prediction, precise countdown, automatic revised start time or asserted realtime status without actual updates.
3. An ordinary delay **does not** create an obligation for the owner/operator to edit downstream reservation times or send individualized rescheduling messages. The system does **not** automatically cascade, reassign or cancel confirmed reservations because a service exceeds its planned duration.
4. A customer may continue to rely on the original confirmed booking time, recognizing that a short operational wait can happen. The progress feature is informational, **not permission to arrive late** or an automatic amendment to the reservation.
5. Recording the service's real `Started` and `Completed` events remains part of approved BA-D-004, with source/freshness safeguards and operator usability validation. If updates are absent or stale, the system does not manufacture progress.
6. **Separate intentional rescheduling or cancellation** remains possible through authorized booking operations, but its permissions, deadlines and rules are subject to the existing BA-03 process-policy decisions. Do not interpret BA-D-005 as prohibiting all voluntary changes.
7. If delay leads to a late arrival, absentee customer, or request to give away a booked slot, **do not infer an automatic forfeiture rule**; these remain separate BA-03.4 decisions.

### 11.3 Business rules and scenario acceptance candidates

| ID | Statement / behavior | Decision status | Test scenario / expected outcome |
|---|---|---|---|
| **BR-TIME-02** | Ordinary overrun does not alter booked start times of downstream confirmed appointments. | **APPROVED — BA-D-005** | 15:30 service still in progress at 15:55; next appointment scheduled at 16:00 stays scheduled 16:00. |
| **BR-PROG-02** | Customer progress is a view of recorded status, not an automatic revision of promised times. | **APPROVED direction**, display/access particulars for BA-04 | Customer sees last-known earlier service state, but no implied new confirmed time or precise remaining minutes. |
| **BR-TIME-03** | A late finish does not automatically require operator edits to all later bookings. | **APPROVED — BA-D-005** | Mark prior appointment completed late; next reservation's booked time and assignment are unchanged. |
| **QR-PROG-02** | Outdated/missing execution updates must not be represented as exact live data. | **Proposed safety/quality refinement** | If no service update was recorded, no invented current status or countdown appears; last-recorded information remains distinguishable from a prediction. |

### 11.4 Deliberately outside this decision

- Grace periods, when to mark `Late` or `No-show`, whether/when a missed slot is released, and any customer communication policy.
- Late customer treatment, including the difference between a late-arriving person and a barber running behind.
- Cancellation and voluntary change deadlines, operator override authority, and service-status correction actions.
- An automated allocation tie-break when multiple qualified barbers are free.

**Next analysis — BA-03.4:** decide what to do when a **customer** arrives late or does not arrive, rather than when the **barber** is running late. Do not assume the two are equivalent.

### 11.5 Stage status

**BA-03.1:** CLOSED (uniform standard duration, BA-D-003). **BA-03.2:** MVP direction APPROVED (manual start/end progress, BA-D-004; pilot practicality still untested). **BA-03.3:** CLOSED for ordinary overruns (BA-D-005). **BA-03 overall:** IN PROGRESS, next targeted decision is late/no-show policy. No architecture or coding initiated.

## 12. BA-03.4 — Late arrivals, configurable grace, and automatic no-show cancellation (2026-11-28)

### 12.1 Founder input — E-BA-006

The founder explicitly rejects requiring a barber/operator to repeatedly cancel and free up unattended appointments. Their **approved MVP direction** is for the **tenant business owner to configure a grace period** for late customers, after which **an appointment for a genuinely absent customer should be cancelled automatically**. Rationale: minimize routine staff interaction with the platform and reduce operator fatigue. This is a business/product decision from the founder, not evidence of pilot adoption, an approved specific grace length, or a technically complete arrival-detection design.

**Decision BA-D-006 — APPROVED at policy direction level:** tenant-owner-configurable grace period, automatic no-show cancellation of an unarrived appointment after the configured period. No universal 10/15/20-minute default is approved. Whether the period is defined per business or branch, and valid minimum/maximum values, remain detailed policy decisions; initial interpretation: owner manages the policy, branch operators cannot change it under BA-D-001.

### 12.2 Necessary distinction: Arrival vs service progress

`Confirmed` means an appointment exists. `Arrived / Checked in` means the customer is recorded as **physically present**. `In Service` means the barber actually started; `Completed` means finished. **A customer can arrive on time but legitimately remain unserved because the preceding haircut ran late.** Therefore: (a) absence of a service-start update is **not** proof of no-show; (b) no automatic cancellation may be based *solely* on a barber's delay or the customer's waiting for a chair. Keeping the original booked time for ordinary overruns (BA-D-005) is compatible with this distinction.

The automated action needs a trustworthy, low-friction **arrival-recognition event**. The source and permissions for this event are **OPEN — BA-ARRIVE-01**. Candidate MVP approaches for founder decision: customer self check-in **at the shop** (e.g., location-bound/branch QR or another practical arrival evidence mechanism) with an operator one-action fallback; or operator-only one-tap check-in. The QR idea is an *option*, not yet an approved technical security design; a photographed/shared code may permit fraudulent remote check-in unless verified. Conversely, owner-only check-in risks accidental cancellation when the shop is busy.

### 12.3 Business rules — approved direction versus proposed safeguards

| ID | Rule | Status | Rationale / test |
|---|---|---|---|
| **BR-NS-01** | The tenant owner configures a grace period applicable to late customer arrival; operator cannot change the policy. | **Approved direction BA-D-006**, scope/range TBD | Confirm owner can view/change authorized policy, operator cannot. |
| **BR-NS-02** | Once a confirmed appointment exceeds its configured grace deadline **without a trustworthy registered arrival**, the system automatically ends that reservation as a no-show and ceases treating it as an active confirmed commitment. | **Approved intended behavior BA-D-006**, dependent on BA-ARRIVE-01 | A verified absent customer past deadline is not held indefinitely and requires no manual cancellation. |
| **BR-NS-03** | If the customer **has arrived/checked in**, the appointment must **not** be auto-cancelled as an absent no-show solely because their barber is late or the service has not begun. | **Proposed necessary correctness/safety constraint**, seek founder confirmation as part of arrival decision | 16:00 booking; on-time arrival recorded; previous service overruns beyond grace → keep booking. |
| **BR-NS-04** | No-show is distinguishable from a customer-requested cancellation, for operational history and possible future reporting. | **Proposed information/business-history rule** | Auto no-show event is attributed to policy, not falsely attributed to customer/operator. |
| **BR-NS-05** | Release availability only when the resulting time interval is genuinely available under remaining branch/barber commitments and service duration; never double-book. | **Existing no-overlap invariant applies**; exact release semantics TBD | Late expiry at 16:15 does not imply a past 16:00 time is still bookable; conflicting future slots remain blocked. |
| **BR-NS-06** | Do not auto-reschedule or auto-cancel later customers because of barber overrun. | **Approved BA-D-005 remains in force** | Distinguish customer absenteeism from shop-side delay. |

### 12.4 Illustrative process and cases

```text
Confirmed appointment (agreed date/time; owner-set grace interval)
              |
       Customer reaches branch?
       /                  \
  yes, arrival           no verified arrival
  recorded                     |
       |                    deadline passes?
  Arrived / check-in             /       \
       |                       no       yes
  Wait or In Service            |         |
  (no auto no-show)           retain    automated No-show
       |                       booking    cancellation
  Completed                                |
                                  safely release applicable
                                    future availability
```

- **C1 — Absence:** 16:00 appointment, grace *configured by owner* (e.g., 15 minutes purely for this test), customer absent at 16:15; auto no-show cancellation is the approved goal, assuming absence is reliably established.
- **C2 — Customer physically present but barber overruns:** arrival recorded at 15:55; barber still busy at 16:20. Do **not** cancel due to no start; BA-D-005 preserves scheduled time.
- **C3 — Customer physically present but nobody recorded arrival:** at deadline the system may *incorrectly* mark no-show. This is a **release blocker** for a safe implementation until arrival procedure and failure mitigation are agreed; the founder has not yet authorized a check-in method.
- **C4 — In-branch booking created for later:** booking at 15:00 for 17:00 is not by itself proof that the customer stayed until 17:00. A customer may leave and return; arrival confirmation must be tied to the relevant appointment/arrival window, rule TBD.
- **C5 — Booking already In Service:** a real start event is evidence service was initiated; automated no-show cancellation must not supersede in-progress/completed work. Required event ordering and corrections in BA-04/System Design.

### 12.5 Decision gap, owner and immediate next question

**Historical decision gap BA-ARRIVE-01 — RESOLVED in §13 (BA-D-007):** owner/authorized branch operator performs one-action check-in; customers do not self-check-in for the MVP. The **remaining gap BA-ARRIVE-02** is safe correction if the responsible person forgets to record arrival and automatic no-show has already fired; follow §13 rather than the historical candidate options. No exact check-in window, no-show notification, rebooking-after-expiry policy, retroactive correction authority, grace-policy limits, or payment penalty has been separately approved.

**Historical BA-03 status (at v0.7):** 03.1/03.2/03.3 complete or approved direction; 03.4 auto no-show direction approved. **For current status, see §13:** BA-ARRIVE-01 resolved by BA-D-007; missed-check-in correction and other policy specifics remain open. This is not an implementation-ready technical spec.


## 13. BA-03.5 — Operator-only arrival check-in and no-show decision analysis (2026-11-28)

### 13.1 Founder decision and distinction from the earlier proposal

**New evidence E-BA-007 — founder's direct explicit choice:** “أعتمد B في BA-03.5: تسجيل الحضور يتم عن طريق صاحب المحل أو مسؤول الفرع فقط بإجراء سريع.” The founder rejects the earlier recommendation of customer self-check-in for the MVP. This is a **product/business authority decision**, not yet a validated statement that all pilot operators can record every arrival on time.

**BA-D-007 — APPROVED:** in the first MVP, only the tenant business owner or an **authorized branch operator for that reservation's branch** records the customer's actual arrival through a quick check-in action. The booking channel does not change this: both online and in-branch appointments require actual arrival recognition. **No customer-operated QR/self-check-in is required or authorized in MVP scope.** No mandatory full barber portal is implied. A barber who is also the owner or delegated operator can act under that authorization.

Arrival check-in is different from creation of a booking, from the customer's choice to wait at the branch, and from actual service start/completion; the latter remain the separate BA-D-004 progress events.

### 13.2 Unified target process for late arrival / no-show

```text
Online or assisted in-branch booking -> Confirmed (booked start T)
          |
          +-- Owner/authorized branch operator records physical arrival
          |       before relevant no-show decision -> Checked In
          |                    |
          |              Wait (even if barber overruns)
          |                    |
          |             In Service -> Completed
          |
          +-- Grace deadline reached and NO recorded arrival
                  AND appointment has not entered service/completed
                  -> automatic No-Show; no routine staff cancellation
                              |
                      Applicable availability released safely
                      (never override other confirmed bookings)
```

**Decision logic:** automate only the absence-of-registered-arrival rule, not inference of physical absence. The system cannot infer the real-world location of a client from silence. A missed check-in is therefore the main residual risk and must have an agreed operational remedy before production acceptance.

### 13.3 Refined business rules and source/status

| Rule | Statement | Status and authority | Acceptance / edge case |
|---|---|---|---|
| **BR-ARR-01** | Only the business owner or branch-scoped authorized operator may confirm arrival of a customer at the branch for that booking. | **APPROVED — BA-D-007 / BA-D-001** | Branch A operator cannot check in a booking in Branch B; customer cannot mark own arrival. |
| **BR-ARR-02** | A check-in is a separate event from reservation creation and from service start; check-in means the customer is physically present, not merely that a slot was offered or booked. | **Necessary derived rule, based on BA-D-007** | In-branch booking for a future return time cannot silently imply arrival at the later appointment. |
| **BR-NS-01** | Business owner configures the late-arrival grace period; branch operator cannot change it. | **APPROVED direction — BA-D-006/BA-D-001**; per-business vs per-branch and bounds TBD | Owner sets a valid value; operator can view relevant rule but cannot edit. |
| **BR-NS-02** | After the applicable booked-time plus grace deadline, a booking without a registered arrival becomes automatic `No-Show` and is no longer an active confirmed slot. | **APPROVED direction — BA-D-006**, dependent on documented event ordering | If no check-in and no service-start/completion, system records no-show without staff clicking Cancel. |
| **BR-NS-03** | A booking with a registered check-in must not be automatically declared `No-Show` because the barber is still busy or progress is slow. | **Necessary correctness safeguard derived from BA-D-006/007 and BA-D-005** | 16:00 booking; operator checked in customer by 15:55; preceding haircut ends 16:20; booking retained. |
| **BR-NS-04** | A booking already `In Service` or `Completed` is ineligible for automatic no-show, even if its check-in event was accidentally omitted. | **Proposed essential safety constraint; founder approval of exception details pending** | Service started at 16:05, grace expires at 16:15 -> do not change to No-Show. |
| **BR-NS-05** | Automatic no-show is distinguished in the booking history from voluntary customer/owner cancellation. | **Proposed for accountability** | Audit shows policy-triggered no-show, not fictitious operator action. |
| **BR-NS-06** | Releasing an absent booking does not promise that a past start time is newly available; any new reservation must still fit remaining branch/barber schedule. | **Existing no-overlap invariant; detailed release semantics pending** | Grace expires 16:15 on a 16:00 slot; never offer a conflicting 16:00 start as if it were in the future. |
| **BR-ARR-03** | Check-in must be recorded **before the no-show decision** to prevent false expiration; exact time-boundary and late-event conflict handling need explicit treatment. | **Derived timing invariant; conflict policy OPEN** | Simultaneous check-in and expiry must produce a consistent single final decision. |
| **BR-ARR-04** | If arrival was not registered and an automatic no-show was incorrect, appropriately authorized staff can document and correct the mistake without overbooking or displacing another reservation. | **APPROVED — BA-D-008, see §14 for recovery outcomes** | Never restore over a new confirmed booking; if original time is no longer viable, new booking requires customer consent. |
| **BR-TIME-02** | Ordinary barber overrun does not cascade rescheduling of future confirmed reservations. | **APPROVED — BA-D-005 unchanged** | Arrival-checked customers may wait; existing promised start times are not auto-shifted. |

### 13.4 Decision table — no-show eligibility (current proposal)

| Recorded arrival | Recorded service start/completion | Grace deadline | Expected handling | Approval scope |
|---|---|---|---|---|
| Yes | Any | Passed or not | Keep appointment out of no-show; process its real service stage | **Safeguard derived from approved direction** |
| No | Yes | Passed | Do **not** automatically mark no-show; resolve missing check-in operationally | **Proposed protective exception** |
| No | No | Not yet passed | Keep confirmed; check-in still possible | **Approved direction** |
| No | No | Passed | Auto-transition to No-Show (no staff cancellation) | **Approved BA-D-006**, with false-no-show risk |
| No (but physically arrived) | No | Passed | System would see unrecorded arrival as absent: potential **false no-show** | **Operational risk — recovery not yet approved** |

### 13.5 Concrete acceptance scenarios (working, not release sign-off)

- **T-ARR-01 — Operator check-in:** an authorized operator for the booked branch checks in an online customer before their grace period ends; booking remains valid even if haircut starts late.
- **T-ARR-02 — Owner check-in:** owner can check in an in-branch booking when that customer actually arrives for service; simply making the in-branch reservation earlier does not mark them present if they leave and plan to return.
- **T-ARR-03 — Access boundaries:** branch operator attempts check-in for another branch and customer attempts self check-in; both disallowed by MVP authority model.
- **T-NS-01 — Absent:** no recorded arrival by grace deadline, no service begun; auto no-show and record the reason without manual cancellation.
- **T-NS-02 — Staff-side delay:** checked-in customer waits through preceding barber's overrun beyond grace; do not auto-cancel or auto-reschedule.
- **T-NS-03 — Event conflict:** check-in and expiry processing occur almost simultaneously; one deterministic disposition, without double booking, must be specified/verified later in System Design after BA chooses ordering rule.
- **T-NS-04 — Missed check-in:** client actually arrived, staff forgot; auto no-show is possible. **Business recovery policy required before release**, including when the freed slot has already been rebooked.

### 13.6 Open decisions and near-term priorities

**BA-ARRIVE-01 CLOSED** by BA-D-007. **Historical open candidate BA-ARRIVE-02 is now APPROVED by BA-D-008 in §14:** a mistaken auto-No-Show can be documented and corrected by an authorized operator, without harming a later reservation. This paragraph remains as historical pre-decision context; §14 is authoritative for the approved correction policy.

Other detailed policy issues to resolve proportionately in BA-03 or BA-04: grace period scope (business-wide vs branch-specific) and constraints; exact boundary for deadline; late arrivals after no-show; check-in allowed time window, whether reminders are necessary; cancellation/rescheduling rights; barber auto-assignment tie-break; service-start event vs check-in if staff missed the arrival tap. Do **not** introduce customer QR check-in, automatic cascading rescheduling, real-time ETA or a separate queue system as a prerequisite.

**BA-03 status:** uniform per-service duration and progress-only response to barber overrun APPROVED; manual start/finish progress MVP direction APPROVED (pilot validation pending); owner-configured grace + automatic no-show APPROVED; **operator-only check-in APPROVED**. BA-03 remains **IN PROGRESS** solely for unresolved rules/exception decisions. BA-04 data/authorization and BA-05 requirement formalization are next. No software implementation is authorized by this BA draft alone.


## 14. BA-03.6 — Correcting an erroneous automatic No-Show (2026-11-29)

### 14.1 Decision evidence and authority

**E-BA-008 — Founder approval, 2026-11-29:** After the analyst proposed controlled recovery for a customer who was physically present but had not been checked in, the founder explicitly agreed ("أوافق جدا جدا") and requested continuation of Business Analysis. The approval applies to the **specific proposal** in the preceding conversation: an authorized owner/branch operator may correct a false no-show, reinstate the booking only if still schedulable without conflicting with a subsequent commitment, or offer another available time and obtain the customer's agreement. The business must preserve a correction reason / accountability record.

**BA-D-008 — APPROVED by founder/product:** operator-assisted recovery of **false No-Show** events is an MVP business policy. The approval does not prove that any particular operator workflow has been pilot-tested and does not approve overriding a valid competing reservation, arbitrary grace extensions or changing other appointments.

### 14.2 Policy and no-displacement invariant

1. **Who:** the business owner, or an authorized branch operator **only for the booking's branch**, may correct an erroneous automatic No-Show. A customer does not directly reverse a No-Show in the MVP.
2. **Why:** the operator verifies the customer actually attended and that the no-show was due to a **missing/mistaken check-in**; records a correction reason. A customer claim by itself is not a system-side automatic reversal.
3. **When original booking remains viable:** if the originally reserved barber/service time can still be honored **without conflict with any other active/confirmed service** and the service can be performed, the operator may restore the appointment. The system rechecks viability at the time of correction, rather than assuming the slot is still free because it was free before auto-cancellation.
4. **When original booking cannot be honored:** the operator offers a different valid slot through the **same unified booking rules**. The replacement becomes confirmed **only after the customer accepts**; refusal means no replacement appointment is silently created. An eligible alternate barber, if proposed, requires any necessary customer agreement and follows BA-D-002.
5. **Do not displace:** no previously confirmed customer booking can be cancelled, reassigned, shifted or overwritten to implement this correction. No overbooking or unauthorized branch crossing.
6. **Preserve accountability:** maintain the original automated no-show event, correction actor, correction reason and resulting restoration/replacement outcome in a traceable history. The incorrect event must be distinguishable from an actual unattended No-Show for operational review; exact reporting representation is a BA-04 data choice.
7. **Scope of authorization:** this exception does not allow operators to change prices, services, working hours or grace-period rules (BA-D-001, BA-D-006, BA-D-007 remain in force).
8. **Separate processes:** ordinary delay due to a preceding haircut remains **Live Progress Only** (BA-D-005); false-No-Show correction is an exceptional action, not automatic rescheduling of later appointments.

**Illustrative scenario, not a product default:** Appointment at 16:00; operator inadvertently omits check-in; shop-configured grace period expires and auto-No-Show is recorded. If another customer subsequently receives the only remaining feasible 16:20 service interval, the affected customer cannot be silently reinstated into it. Staff offer a later non-conflicting appointment for explicit acceptance. No specific number of grace minutes, service interval, or cancellation deadline is implied by the illustration.

### 14.3 Decision table — approved correction outcomes

| Actual situation after false No-Show | Decision / outcome | Guardrails |
|---|---|---|
| Verified missed check-in, original commitment still operably available | Authorized owner/operator records correction reason and restores booking | Recheck same barber/service interval and current state; no conflict; preserve history |
| Verified missed check-in, original interval occupied or no longer usable | Offer available alternative; confirm **only after customer accepts** | No displacement, no invalid past-time booking, normal shared-calendar conflict validation |
| New time offered, customer declines | Leave no new active confirmed booking; record correction attempt/outcome | Do not fabricate a new booking; record error without treating it as a genuinely absent customer |
| Correction initiated for a different branch by unauthorized operator | Reject action | Respect branch-scoped BA-D-001/007 authority |
| Two actors attempt correction/rebooking at once | Never create two active conflicting reservations | Atomic/state-consistent outcome; exact technical mechanism deferred to System Design |
| No verified error, genuinely absent customer | Do not use false-No-Show correction | Normal approved No-Show policy still applies |

### 14.4 New or revised business rules and requirement candidates

| ID | Business statement | Status/source | Acceptance example |
|---|---|---|---|
| **BR-REC-01** | Only owner/authorized branch operator may initiate false-No-Show correction within their permitted branch scope. | **APPROVED BA-D-008**, authority BA-D-001/007 | Branch A operator cannot restore Branch B appointment. |
| **BR-REC-02** | A false No-Show may be reinstated only when the original appointment can still be honored without a conflict. | **APPROVED BA-D-008** | New confirmed appointment occupying needed interval blocks reinstatement. |
| **BR-REC-03** | Otherwise, a substitute slot is confirmed only with customer acceptance under normal availability and barber-preference rules. | **APPROVED BA-D-008** | Customer declines alternative -> no replacement booking. |
| **BR-REC-04** | Corrective action must document the reason and preserve history of the original automatic No-Show and correction outcome. | **APPROVED BA-D-008** | Audit shows what occurred, why correction was made, and who did it. |
| **BR-REC-05** | Correcting a missed check-in cannot invalidate a different customer's confirmed appointment. | **APPROVED BA-D-008**, core no-overlap invariant | Existing customer's appointment stays confirmed and unchanged. |
| **FR-REC-01** | Provide authorized staff with a limited false-No-Show correction action offering restoration if feasible or alternate booking if not. | **MVP requirement candidate** from approved business policy; BA-05 refinement needed | Happy-path and blocked-restoration scenarios are testable. |
| **QR-REC-01** | Concurrent no-show processing, check-in and correction must not lead to inconsistent active appointments or double reservation. | **Necessary quality safeguard**; technical mechanism TBD | Near-deadline/concurrent tests produce one coherent result; no conflict. |

### 14.5 Traceability and validation

- **BN-01**: reliable, understandable appointments -> **BA-D-006** auto-No-Show + **BA-D-007** manual check-in + **BA-D-008** controlled error recovery -> **BR-REC-01..05 / FR-REC-01 / QR-REC-01** -> tests **T-REC-01..06**.
- **T-REC-01:** customer arrived, missed check-in led to No-Show; original booking remains genuinely usable -> authorized operator restores and records reason.
- **T-REC-02:** original slot subsequently occupied by another confirmed customer -> restoration refused; later available time offered; customer accepts -> new valid confirmed booking.
- **T-REC-03:** customer declines alternative -> no replacement appointment created, and erroneous No-Show is marked as corrected/misclassified in the operational history.
- **T-REC-04:** unauthorized actor/cross-branch operator attempts correction -> rejected without data leakage or state change.
- **T-REC-05:** staff attempts correction during concurrent online confirmation -> no double booking or overwritten commitment.
- **T-REC-06:** a genuine absentee was validly marked No-Show -> no false-no-show recovery without verified operational error.

**Remaining data/authorization detail for BA-04:** data field and retention choices for correction reason, event timestamps, history, customer identification and source of verified attendance. Pilot staff should test whether this unusual recovery path is understandable; no claim that it prevents all missed check-ins.

### 14.6 BA-03 remaining decisions and next gate

**BA-ARRIVE-02 is CLOSED by BA-D-008.** Core no-show behavior now has a founder-approved recovery path. The following are still intentionally OPEN and must not be silently chosen by analysts or developers:

- **BA-BOOK-04 historical open item — CLOSED by BA-D-009 (§15):** customer may cancel or reschedule own booking securely via the website; authorized staff fallback. A mandatory customer account and the verification mechanism remain UNDECIDED.
- Cancellation/change cutoffs, rights when service already started, customer notifications and any exceptions; no fixed cutoffs or penalty amounts approved.
- Owner-configured grace period applicability (per tenant vs per branch), reasonable allowable values, and exact boundary/check-in-versus-expiry ordering.
- **Historical at that stage:** automatic any-barber tie-break was pending (BA-BOOK-03); **now Fair Rotation is approved in §17**. Service interval/buffer rounding remains for release correctness.

**Next decision as of v1.0:** actor/channel settled by BA-D-009 (§15). Set the cancellation/rescheduling cutoff policy (BA-BOOK-05) and then proceed with security/access verification in BA-04 and acceptance requirements in BA-05. No System Design or coding has started.

## 15. BA-03.7 — Customer self-service cancellation and rescheduling (2026-11-29)

### 15.1 Founder instruction and evidence — E-BA-009

The founder **explicitly approved Choice A**: a customer may **cancel or reschedule their own appointment directly from the barbershop website using secure booking access**, and the tenant owner or appropriately authorized branch operator can assist when necessary. This was selected to reduce repeated shop communications and operational burden. This approval applies to **both online-originated and staff-assisted in-branch reservations**, because both use the same appointment model; the verification method for accessing an in-branch booking is **OPEN for BA-04**, not an implicit requirement for an account, OTP, link or phone number.

**Decision BA-D-009 — APPROVED (founder/product authority):** secure customer self-service for voluntary cancellation and rescheduling, with an owner/operator fallback under existing branch-scope authority. It does **not** approve a cancellation/change cutoff, fee, penalty, arbitrary override, edits to another customer's booking, or any specific authentication mechanism. Detailed tenant policy adoption remains subject to pilot shop review.

**BA-BOOK-04 = CLOSED** for actor/channel. **Historical status at v1.0: BA-BOOK-05 was OPEN; it is CLOSED by BA-D-010 in §16**. Some state eligibility/exception rules remain open.

### 15.2 Future-state business paths

**FLOW-03 — Customer cancellation (new self-service path):**

1. Customer accesses **their own** existing confirmed appointment through a verified, authorized website path. How proof of control is established is BA-04's access decision.
2. System evaluates whether the appointment is currently eligible for voluntary cancellation under the **future approved policy**. No deadline or charge is yet set.
3. Customer confirms intent; if allowed, the appointment becomes voluntarily cancelled and its future reserved interval is no longer held as an active confirmed commitment, consistently with the shared schedule.
4. The outcome is visible to customer and authorized branch operators; audit/history distinguishes customer-initiated cancellation from automated No-Show and staff correction.
5. If access, status or policy checks fail, the booking remains unchanged and the user receives an understandable refusal. Specific messaging channel remains TBD.

**FLOW-04 — Customer rescheduling (new self-service path):**

1. Customer securely accesses own booking; selects an alternative eligible date/time under the future approved change window, preserving existing service/branch/barber choice **unless the customer expressly changes an option permitted by a separately agreed policy**.
2. The same unified calendar displays availability and revalidates the newly requested slot on final confirmation, respecting any-barber allocation decision BA-D-002 and duration BA-D-003.
3. Upon successful confirmation, update/revise the appointment commitment and release the old reserved interval consistently; preserve the change history.
4. If the new time is gone, invalid or access/policy checks fail, **retain the original confirmed appointment**, not a partial cancellation.
5. Owner or delegated operator may carry out the same eligible operation for their authorized branch when helping a customer. Such assistance does not grant policy override or cross-branch privileges.

**Boundary with other approved rules:** BA-D-005 forbids *automatic* cascading of ordinary overrun delays but does not block a customer's intentional change. BA-D-006 automatic No-Show after grace expiry is **distinct from voluntary cancellation**. BA-D-008 false-No-Show correction is an authorized staff recovery action, not a way for customers to reinstate expired bookings through an ordinary self-service change.

### 15.3 Rules, candidates and authority

| ID | Business rule / requirement | Status and source | Verification/acceptance example |
|---|---|---|---|
| **BR-SELF-01** | A customer may request voluntary cancellation or rescheduling of **their own** appointment using secure website access, regardless of how it was originally created. | **APPROVED BA-D-009**; identity verification BA-04 TBD | Online and in-branch booked customers can each access their own eligible booking; neither can manage another person's booking. |
| **BR-SELF-02** | Authorized owner or branch operator may assist with allowed cancellation/rescheduling, but a delegate acts only within the assigned branch. | **APPROVED BA-D-001 + BA-D-009** | Branch A operator cannot cancel a Branch B reservation; owner can manage own business. |
| **BR-SELF-03** | Confirming a reschedule requires valid current availability and eligibility; failed attempts do not destroy the original confirmed booking. | **Required correctness safeguard** inferred from shared calendar and BA-D-009 | Competing online reservation takes new slot just before customer confirms -> reschedule fails; old booking retained. |
| **BR-SELF-04** | Customer-initiated cancellation is distinguishable from staff cancellation and automatic No-Show in operational history. | **PROPOSED audit/accountability safeguard**, confirm in BA-04/05 | Customer cancellation event is not labeled automatic No-Show. |
| **BR-SELF-05** | A change cannot be made by an unauthenticated/unauthorized actor, or in a way that creates double booking. | **Required access/integrity safeguard** | Guessing or reusing a different customer's booking identifier cannot authorize cancellation; simultaneous modifications do not overbook. |
| **BR-SELF-06** | Customer-initiated self-service cancellation/rescheduling must be **completed before the original scheduled appointment start** (`decision time < scheduled start`), regardless of service overrun or no-show grace; at or after the start self-service change is unavailable. | **APPROVED — BA-D-010**; precise state eligibility remains under BA-04/05 | At 16:59:59 for a 17:00 booking, an otherwise eligible change may succeed; at 17:00:00 it must fail. Authorization and availability remain necessary. |
| **FR-SELF-01** | The website offers authorized customers a way to cancel their eligible own reservation and see whether the action succeeded. | **MVP candidate derived from BA-D-009**, BA-05 refinement required | Successful self-cancel releases one slot, updates owner/operator view and does not change unrelated reservations. |
| **FR-SELF-02** | The website offers authorized customers a way to change their eligible own reservation to an available time; authorized operator fallback exists. | **MVP candidate derived from BA-D-009**, BA-05 refinement required | Successful self-reschedule yields one valid commitment; failed change leaves existing one intact. |

**Data/access consequences to analyze in BA-04:** per-booking management authorization and revocation/revalidation, minimally necessary customer identification, source/channel of creation, action attribution, timestamps/history, distinct change/no-show/correction causes and retention; prohibit cross-tenant, cross-customer and cross-branch disclosure. No mandatory customer account, OTP, signed link or specific authentication mechanism has been decided.

### 15.4 Acceptance examples for BA-05

- **T-SELF-01:** Customer who booked via website securely cancels own future eligible reservation -> appointment no longer reserves capacity; shop sees changed status.
- **T-SELF-02:** Customer booked by operator in a branch securely reschedules own reservation -> new eligible slot confirmed; original appointment time released consistently.
- **T-SELF-03:** Customer tries to access another customer's booking -> no personal data, cancel or reschedule ability exposed.
- **T-SELF-04:** Customer begins reschedule, but another booking claims the replacement interval first -> change fails without modifying original appointment.
- **T-SELF-05:** Operator for Branch A tries to modify Branch B reservation -> denied; branch scope preserved.
- **T-SELF-06:** Customer tries to modify an appointment that is already auto-No-Show/Completed/Cancelled -> no silent recreation or invalid active appointment; **cutoff is decided in §16**, while related state eligibility/exception policy remains under refinement.
- **T-SELF-07:** Customer self-cancels and another immediately books the released slot -> only one coherent capacity commitment and correctly attributed history.
- **T-SELF-08 (updated):** For a 17:00 booked start, authorized customer cancellation/rescheduling **completed at 16:59** succeeds if otherwise eligible; a request finalized at 17:00 or later is denied without mutating the reservation. Being within the no-show grace period does not extend self-service rights.
- **T-SELF-09 (new):** Service previously started earlier than scheduled -> customer cannot self-cancel an In Service appointment even if clock time precedes booked start (lifecycle safeguard).
- **T-SELF-10 (new):** Customer starts a reschedule before cutoff but attempts final confirmation at/after booked start -> reject without losing existing appointment or incorrectly freeing time.
- **T-SELF-11 (new):** Another booking claims the proposed replacement slot during reschedule -> preserve original; never double-book; cutoff of original reservation still applies.

### 15.5 Remaining decisions / status

**Approved in BA-03:** BA-D-001 owner/operator boundaries; BA-D-002 any-barber channels; BA-D-003 standard service duration; BA-D-004 start/end progress; BA-D-005 no automatic cascade for ordinary overrun; BA-D-006 shop owner-set grace and auto-No-Show; BA-D-007 owner/operator check-in only; BA-D-008 correction of erroneous No-Show; **BA-D-009 customer self-service cancellation and rescheduling**.

**Historical BA-03 status at v1.1:** BA-BOOK-05 cutoff was closed under BA-D-010 while barber selection tie-break was still pending. **Current update:** BA-BOOK-03 is also closed at policy level under BA-D-011 (§17); eligible checked-in state, staff after-start exception policy, rotation fine detail, grace period scope/deadline boundary, and possible scheduling buffer/slot granularity decisions still need assessment. Verify security and customer identity/access in BA-04 and test behavior in BA-05. Avoid imposing a full-featured customer account, payment flow, exact wait counter or employee portal without separate approval.

**Historical next founder decision (RESOLVED in §16):** founder selected the simple booked-start cutoff, not an owner-configured notice period. Continue with the any-barber tie-break question (BA-BOOK-03).

## 16. BA-03.8 — Simple customer self-service booking cutoff (2026-11-29)

### 16.1 Evidence and formal founder decision

**E-BA-010 (direct founder instruction):** “أعتمد A في BA-03.8: الزبون يقدر يلغي أو يعيد جدولة الحجز ذاتيًا لحد بداية ميعاده المحدد.” The founder explicitly chooses the **simple cutoff** instead of owner-customizable notice periods in the first release.

**BA-D-010 — APPROVED:** customer-initiated self-service cancellation or rescheduling is allowed **strictly before the booking's scheduled start**, conditional on ownership verification and otherwise eligible reservation state. At or after the booked start time, the customer cannot initiate/complete these actions via the self-service path. This cutoff is uniform in MVP; it is not configured separately by each tenant. No price, fee, payment penalty, per-service cutoff or customer-account scheme is authorized by this decision.

**Terminology:** the cutoff refers to **scheduled appointment start** (business local time), **not** actual service start, clock time when the customer opened the form, the end of a late-arrival grace period or a projected live-progress ETA. Timezone conversion and robust time comparison are for System Design; BA requires an unambiguous boundary at the final commit.

### 16.2 Updated rule / lifecycle integration

| ID | Business rule or safeguard | Authority / status | Testable implications |
|---|---|---|---|
| **BR-SELF-06** | Eligible customer may complete cancel/reschedule **only while now < scheduled_start**. | **APPROVED BA-D-010** | At scheduled start, deny; operation begun earlier but not completed by cutoff is denied. |
| **BR-SELF-07** | No-show grace and live service overrun do **not** extend or shift customer self-service cutoff. | **Derived from BA-D-005, BA-D-006, BA-D-010** | Customer at 17:05 with 15-minute no-show grace cannot self-cancel 17:00 reservation; appointment still subject to check-in/no-show processing. |
| **BR-SELF-08** | A reservation already `In Service`, `Completed`, `Cancelled` or `No-Show` cannot be silently self-cancelled/rescheduled into a new active booking; policy for `Checked In` prior to scheduled start to be confirmed separately. | **Required state-integrity safeguard; checked-in state OPEN** | Deny active-service changes, terminal resurrection, and inappropriate post-cutoff self-service; do not treat false-no-show recovery as an ordinary self-reschedule. |
| **BR-SELF-09** | A reschedule is confirmed only if the replacement remains eligible/available *and* the original appointment remains eligible before the cutoff. A failed attempt retains the original booking. | **Required consistency safeguard from BA-D-009/010** | Two competing changes cannot produce duplicate commitments; failing validation must not free original capacity. |
| **BR-SELF-10** | Owner / authorized branch operator fallback remains available for helping customers with permitted changes **before** cutoff. Any **after-start** intervention is a separate exception policy and is NOT implicitly authorized by BA-D-009. | **APPROVED normal fallback; post-cutoff staff authority OPEN** | Customer cannot evade deadline by switching channels; no unapproved override of another confirmed appointment. |

**Important boundary:** whether a customer who **already Checked In**, but is not `In Service` and is before scheduled start, may voluntarily cancel/reschedule through self-service is a small edge-policy question for BA-04/BA-05. Do not silently assume yes or no. Operator correction of a false No-Show remains governed by **BA-D-008**, with no displacement of another reservation.

### 16.3 Business examples (acceptance-candidate scenarios)

| Scenario | Input | Expected behavior |
|---|---|---|
| **AC-CUT-01** | 17:00 appointment, verified customer self-cancels at 16:59, otherwise eligible | Accept cancellation; record reason/type and safely free availability. |
| **AC-CUT-02** | Same appointment, customer confirms cancel or reschedule at 17:00 exactly | Deny self-service action; existing booking / no-show lifecycle remain intact. |
| **AC-CUT-03** | Customer began selecting a new time at 16:58 but final confirmation occurs at 17:00 | Deny; preserve original booking and no conflicting release. |
| **AC-CUT-04** | 17:00 appointment, barber starts late at 17:10 | Cutoff is still 17:00; progress visibility does not grant permission to self-reschedule. |
| **AC-CUT-05** | 17:00 appointment, grace period extends to 17:15 | Grace does not allow self-cancellation during 17:00–17:15; check-in or automatic No-Show rules operate independently. |
| **AC-CUT-06** | Customer tries to modify a reservation that already began service at 16:55, with booked start at 17:00 | Deny self-service due to service lifecycle, even though it is before cutoff. |
| **AC-CUT-07** | Customer requests replacement time and it becomes unavailable during confirmation | Reject reschedule; retain original if still active; never double-book. |
| **AC-CUT-08** | Owner/operator wants to change booking after 17:00 for exceptional operational reasons | **OPEN separate exception policy**; do not silently infer right from routine booking-management access. |

### 16.4 Requirement trace and downstream boundaries

| Trace | Business meaning |
|---|---|
| **BN-01 → BA-D-009 + BA-D-010 → BR-SELF-01/03/05/06/09 → FR-SELF-01/02 → AC-CUT-01/02/03/07** | Reduce manual booking admin while preserving reliable service times, authorization and no-double-booking integrity. |
| **BA-D-005 + BA-D-010 → BR-SELF-07 → AC-CUT-04** | Ordinary barber overrun does not trigger cascading schedule changes or extend self-service rights. |
| **BA-D-006/007/008 + BA-D-010 → BR-SELF-07/08 → AC-CUT-05/06/08** | No-show, arrival and exception-recovery policies are distinct from ordinary customer-initiated cancellation. |

**BA-04 handoff:** define the minimum customer booking access and confirmation information needed for both online-created and in-branch-created appointments; permission checks, state/event ownership, source attribution and non-disclosure. **BA-05:** verify cutoff boundary, race conditions, business access, proper state protection and scenario sign-off. No OTP, login, link scheme, database schema, scheduler or UI was selected by this step.

### 16.5 Remaining decisions and next useful BA step

- **CLOSED:** BA-BOOK-05 (customer-initiated cutoff). No owner-configurable advance-notice period in MVP.
- **Historical next decision at v1.1, now CLOSED in §17:** BA-BOOK-03 / Fair Rotation for any-barber tie-break was approved in BA-D-011.
- **OPEN / can be deferred to structured BA-04/05 refinement:** eligibility of `Checked In` before scheduled start, exceptional staff-managed changes after cutoff, exact grace deadline event ordering and configuration limits, scheduling granularity/buffers if pilot operating evidence warrants them, security and contact/identity model for customer self-management.
- **No downstream authorization** for compulsory haircut payment, penalty fees, automatic schedule shifts, advanced virtual queue or full barber portals.

## 17. BA-03.9 — Fair Rotation for automatic barber assignment (2026-11-29)

### 17.1 Decision and source

- **Evidence E-BA-011 — founder decision in conversation:** founder explicitly selected option **A: Fair Rotation** among available, eligible barbers when automatic assignment is used, while **preserving operator manual selection for assisted in-branch reservations**.
- **Decision BA-D-011 — APPROVED:** online `Any Available Barber` selections, and in-branch `Any Available Barber` selections *when the operator chooses automatic assignment*, follow a fair rotational policy among barbers who are eligible for the selected service and available for the requested time interval. Existing **BA-D-002** channel and named-barber rules remain unchanged.
- **Decision boundary:** this is a *business allocation policy*, not approval of a specific database counter, sorting algorithm, cache, priority scheme, or fairness KPI. It does not guarantee equal total bookings or revenue: named-barber requests, operator manual choices, shifts, service eligibility and availability naturally differ.

### 17.2 Business rules (approved direction vs detail to refine)

| Rule ID | Business rule / boundary | Authority / status | Verification intent |
|---|---|---|---|
| **BR-ASG-01** | Automatic allocation must consider **only** barbers in the selected branch who can deliver the requested service and are available for the *entire* scheduled service interval. | Existing BA-D-002 / BA-D-003 / confirmed no-double-booking invariant; **APPROVED business direction** | Unavailable, unqualified, other-branch or other-tenant barber is never assigned. |
| **BR-ASG-02** | When multiple barbers qualify, system-driven assignment follows **Fair Rotation**, giving eligible alternatives turns rather than always favoring a fixed barber. | **APPROVED — BA-D-011** | Over a series of comparable automatic requests with stable eligibility, selection rotates among candidates. |
| **BR-ASG-03** | An ineligible or unavailable barber must not be selected to satisfy turn order; the system uses another eligible available candidate or declines to confirm when none qualifies. | **Necessary safeguard** from BA-D-002/011 | No overriding bookings just to preserve a rotation position. |
| **BR-ASG-04** | Named-barber requests and operator's authorized manual selection remain respected; the rotation rule applies **only if selection is automatic**. | **APPROVED — BA-D-002 / BA-D-011** | Customer-requested named barber is not silently substituted for balancing. |
| **BR-ASG-05** | Allocation and availability must be validated when the appointment is confirmed; two competing reservations must not both claim incompatible time on the same barber. | Existing approved integrity boundary; **REQUIRED** | Concurrent online/branch requests cannot double-book a barber. |
| **BR-ASG-06** | The fairness rotation's counting/window boundary, treatment of manually assigned bookings, simultaneous-request ordering and behavior after staff availability changes are **OPEN detail**. | **OPEN** / product owner with pilot operator; resolve in BA-05 or System Definition where implementation-dependent | Do not silently choose a quota, historical workload score or guarantee of strict global equality. |

### 17.3 Illustrative process (not a hidden algorithm commitment)

1. Customer selects branch, service, appointment time and `Any Available Barber`.
2. System identifies the eligible barbers who can fit the full service interval.
3. If none exists: no confirmation; show alternatives according to the normal booking flow.
4. If several exist: use the **approved rotational policy** to select a candidate; if only one exists, select that barber.
5. Before confirmation, ensure the candidate and interval are still free. If not, reevaluate or reject safely; do not double-book.
6. Store the actual assigned barber as part of the confirmed appointment, and record that the allocation mode was automatic as useful business history. Customer's named-barber preference and authorized manual choice remain separate paths.

### 17.4 Acceptance candidates

| Acceptance ID | Scenario | Expected outcome |
|---|---|---|
| **AC-ASG-01** | Three equally eligible/available barbers and sequential comparable automatic bookings | Selection follows a rotational pattern rather than always choosing the first barber; exact starting order not specified here. |
| **AC-ASG-02** | Next candidate in rotation is on leave / already booked | Candidate is skipped for that appointment; eligible alternative considered without double booking. |
| **AC-ASG-03** | Customer chooses a named barber | Only that barber is considered unless customer explicitly changes preference; rotation does not override it. |
| **AC-ASG-04** | In-branch operator requests manual selection | Authorized choice honored if eligible and available; no automatic balancing replaces the manual assignment. |
| **AC-ASG-05** | In-branch operator requests automatic selection | Same approved eligibility + Fair Rotation rule as online. |
| **AC-ASG-06** | Two channels simultaneously request conflicting intervals | At most one conflicting appointment per barber is confirmed; remaining attempt is reevaluated/rejected without violating schedule integrity. |
| **AC-ASG-07** | One barber is free for the selected interval, the others not | The one eligible available barber can be selected; do not wait for an unavailable barber to satisfy turn order. |
| **AC-ASG-08** | Branch A requests `Any Barber` while Branch B has free staff | Branch B barber is not eligible for Branch A booking, irrespective of fairness order. |

**Trace:** `E-BA-011 → BA-D-011 → BN-01 + BA-D-002 → BR-ASG-01…06 → FR-BK-01/02 + FR-ASG-01 → AC-ASG-01…08`.

**Candidate functional requirement FR-ASG-01 (for BA-05 review):** For eligible `Any Available Barber` requests using automatic assignment, assign a qualifying available barber through a fair rotational policy without overriding specific preferences, manual choices or confirmed commitments.

**BA-03 gate:** core appointment/business policies are now sufficiently defined to **begin BA-04**, not to claim production-ready scheduling. Open details include interval boundaries/buffers, grace-window exact ordering, checked-in self-change eligibility, staff exceptional after-start change authority and rotation fine detail. These remain visible and must be resolved before affected acceptance signoff; they do not justify reopening settled policies.

---

## 18. BA-04.1 — Minimum business data, actors, permissions and quality considerations (2026-11-29)

**Status:** analyst's structured first pass, **not an approval of customer login/verification or final data schema**. Derives from prior founder-approved booking decisions and is meant to identify the smallest information/authority decisions needed for first release. No database tables, APIs or interface mockups are being chosen here.

### 18.1 Business information glossary and minimum fields

| Business concept | Minimum business information to maintain / expose appropriately | Source, decision status and caveat |
|---|---|---|
| **Tenant / brand** | Business identity, branding, public website information, subscription status, policy owner | Product Discovery M-01/M-02/M-11; individual legal/billing fields TBD. |
| **Branch** | Tenant ownership, branch identity and basic public location/contact details, relevant opening hours | BA-D-001; whether all hours are inherited or branch-specific needs refinement. |
| **Barber profile** | Branch affiliation, display name, eligible services, base availability | BA-D-002 / BA-D-011; no personal user login required for each profile. |
| **Service** | Name/description, public price, owner-defined standard duration, applicable barbers | BA-D-003, BN-02; what happens to an existing booking's agreed price after a price change is a pending business-rule clarification. |
| **Customer contact / identifier** | Enough information to distinguish booking owner, communicate confirmation and support **secure access** to their own reservation | **BA-CUST-01 OPEN**: required name and usable contact channel not yet founder-approved; minimize unnecessary collection. |
| **Appointment** | Tenant and branch, service, named/any preference, assigned barber, scheduled start and derived reserved interval, customer reference, source (`online`/`in-branch`), booking state | Approved unified booking direction / BA-D-002/011, BA-D-009; multiple services and buffers still TBD. |
| **Arrival & service events** | Authorized arrival check-in, service start and completion, event time and actor/source, last-known progress | BA-D-004/007; arrival not equivalent to booking or haircut start. Customers must not see other customers' identifying information. |
| **Change / cancellation history** | Original and replacement booking time (when relevant), who acted, action time, cancellation type, automatic no-show status, false-no-show correction and reason | BA-D-006/008/009/010; privacy retention period is not yet approved. |
| **Fair Rotation context** | Enough operational context to apply approved turn-taking among eligible candidates and distinguish automatic vs manual assignment | BA-D-011; **technical representation intentionally deferred**; no quotas or fixed reset window approved. |

**Data minimization:** do not require customers to provide unrelated sensitive personal information. Preserve enough booking history to correct an erroneous No-Show, confirm agreed terms and investigate real conflicts, but retention/deletion periods are **OPEN** for appropriate policy review. Note that a link to a reservation must not give broad access to customer or branch records.

### 18.2 Initial access and decision-authority matrix

| Operation | Tenant owner | Assigned branch operator | Customer | Platform support | Status |
|---|---|---|---|---|---|
| Public view of brand, offered services, prices, availability | Yes | Yes | Yes | Public only | In MVP direction; no private booking identities publicly disclosed. |
| Create online reservation | May act as customer if desired | May act as customer if desired | Yes | Not presumed | Approved public flow; booking verification/required customer fields OPEN. |
| Create/view/manage booking within owned branches | Yes | **Only assigned branch(es)** | **Only own booking through secure access; before-start self-change rules** | **No routine unrestricted access assumed** | BA-D-001/009/010; staff after-start exceptions OPEN. |
| Select barber manually for assisted in-branch booking | Yes | Yes, assigned branch only | Only their own named/any preference | No | BA-D-002/011. |
| Record physical arrival and service start/end | Yes | Yes, assigned branch only | **No check-in privileges** | No default privilege | BA-D-004/007. |
| Correct erroneous auto-No-Show | Yes | Yes, assigned branch only | Cannot override booking state | No default privilege | BA-D-008; no displacement or unauthorized restore. |
| Edit service catalog, prices, standard durations or base hours | Yes | **No** | No | No automatic access | BA-D-001/003. |
| Assign/revoke branch operators, manage branches | Yes | No | No | Provisioning may be distinct from tenant policy | BA-D-001; detailed provisioning separation OPEN. |
| Edit another tenant's appointment, customer or policy data | **Never** | **Never** | **Never** | Not presumed; emergency support process OPEN | Cross-tenant protection required. |

**Important distinction:** `Barber Profile` is a schedulable person/resource and is **not automatically a User Account** with permissions. Adding a barber login later should not require redefining who owns historic bookings or their tenant/branch context.

### 18.3 Quality and security scenarios (candidate requirements, BA-05 refinement)

| Quality ID | Situation | Needed behavior | Acceptance evidence / decision still needed |
|---|---|---|---|
| **QR-ACC-01** | A branch operator uses a valid account to inspect a different branch | Deny access to the other branch's private bookings, customers and operations | Authz test across branches; scope decision approved BA-D-001. |
| **QR-ACC-02** | An authenticated actor from tenant A probes tenant B's booking link/identifier | No cross-tenant private data disclosure or mutation | Multi-tenant isolation tests; mechanism for System Design. |
| **QR-ACC-03** | Someone knows only another customer's name or a publicly guessable booking reference | They cannot manage or learn private details of the other customer's booking | Secure booking-ownership verification decision BA-CUST-01 OPEN. |
| **QR-ACC-04** | Two actors attempt to book/reschedule the same barber interval concurrently | No incompatible confirmed reservations; an unsuccessful change preserves the previous appointment | Concurrency tests based on approved core invariant. |
| **QR-ACC-05** | Arrival event and no-show automation contend at the grace boundary | A consistent single outcome is recorded, with no disappearance of an actual active service and a controlled correction path | Exact boundary/event precedence OPEN. |
| **QR-ACC-06** | Customer opens own progress view | Display only permitted own-booking information and non-identifying last-recorded progress; do not claim an accurate future ETA | BA-D-004/005; how to express staleness/open notification channel TBD. |
| **QR-ACC-07** | Owner changes public price after a booking was confirmed | Confirmed booking's originally communicated commercial expectation remains explainable/auditable | Proposed price-snapshot policy pending shop-owner/founder confirmation; do not invent re-pricing rules. |

### 18.4 BA-04 critical next decision — customer access to a booking

**BA-CUST-02 (HISTORICAL OPEN — RESOLVED by BA-D-012 in §19):** Is an end customer required to create a registered account before booking and self-managing reservations, or can they make **guest bookings** and later access an individual booking securely?

- **Option A — Guest Booking + Secure Individual Booking Access (analyst recommendation):** fewer signup steps for existing walk-ins and online bookers; works with BA-D-009's self-service promise, **if** a trustworthy contact/delivery/ownership-verification method can be established. A guessed reference or phone number alone must not authorize changes. Link/token/OTP delivery and expiration choices are **not approved yet**.
- **Option B — Mandatory Customer Account:** repeated bookings may be easier to find after login, but account creation/recovery adds adoption friction to both the digital customer and a shop-assisted booking.

**At v1.2 this was a recommendation, not a decision. Founder has since approved Option A (BA-D-012, §19).** BA now defines the minimally necessary contact fields and verifies the ownership path for **both** online-created and in-branch-created reservations. Avoid making SMS/WhatsApp/email provider or infrastructure choices in Business Analysis unless they materially change business policy/cost.

### 18.5 BA status and handoff discipline

- **BA-03:** founder-approved core rules through **BA-D-011**; detailed schedule/security exception rules still **OPEN, explicitly tracked**. Do not claim BA complete or coding approved.
- **BA-04:** base glossary, authority matrix and quality scenarios **DRAFTED**. Guest booking user-experience policy **APPROVED BA-D-012**; minimum contact and secure delivery/verification choices **OPEN**, subject to customer/operator review. See §19.
- **BA-05 / BA-06:** requirements, tests, prioritization, baseline and handoff remain future work; validate requirements with a pilot owner/operator before declaring System Design readiness.

---

## 19. BA-04.2 — Guest Booking + Secure Individual Booking Access (2026-11-29)

### 19.1 Decision and provenance

- **Evidence E-BA-012 (REPORTED DIRECT FOUNDER DECISION):** founder explicitly agrees strongly with **Option A** and considers it the most suitable model for the Barber System MVP. This approves the proposed *guest booking without mandatory end-customer account*, not any named authentication technology or messaging provider.
- **Decision BA-D-012 (APPROVED):** A customer can make a reservation **without registering or signing in to a customer account**. A customer with a reservation, whether booked independently online or created by an operator inside the branch, must be able to **securely access and self-manage that individual eligible reservation** under BA-D-009 and BA-D-010. Owner/authorized branch operator fallback remains possible in their respective scopes.
- **Why:** reduce adoption friction while retaining the founder-approved self-service value and keeping booking operations accessible to longstanding walk-in customers.
- **Scope boundary:** this does not mean anonymous unrestricted modifications, absence of a customer/contact record, or permission to view other customers' bookings. Registered customer accounts, loyalty dashboards and full historical self-service profiles are **not necessary** for first MVP.

### 19.2 Minimal future-state journeys (business level; exact technology TBD)

| Journey | Expected business behavior | Status / dependency |
|---|---|---|
| **Guest online booking** | Customer selects branch, service, eligible barber/Any Barber and available start; provides the *minimum necessary* booking contact/identification details and agrees to displayed price; reservation is confirmed with access instructions. | **APPROVED accountless booking principle**; exact fields, price acknowledgment format, confirmation channel OPEN. |
| **Guest in-branch booking** | Authorized owner/operator creates the same appointment type for the customer, including minimum contact info and a way for that customer to access/manage it afterward; creation is **not** proof of arrival at the service time. | **APPROVED booking + channel parity**; contact handoff/verification OPEN; separate operator-only arrival per BA-D-007. |
| **Guest self-management** | Verified holder can see only their eligible appointment and cancel/reschedule strictly **before booked start**, subject to state, availability and rules. Failed reschedule preserves existing appointment. | **APPROVED BA-D-009/010/012**; verification scheme OPEN. |
| **Guest progress view** | Customer accesses their own permitted progress without learning another customer's identity or private booking details. | **APPROVED visibility direction BA-D-004/005**; authorization/freshness mechanism OPEN. |
| **Lost access / contact mismatch** | Do not reveal or modify booking based on a name, phone number or guessable booking reference alone; offer a controlled verified-help path. | **REQUIRED security intent**; exact self-recovery/fallback rules OPEN. |

### 19.3 Business rules and access boundaries

| Rule ID | Business-language rule | Status / source | Acceptance example |
|---|---|---|---|
| **BR-GST-01** | Booking must not require customers to create a registered account. Applies to online and assisted in-branch flows. | **APPROVED BA-D-012** | A new customer with no account completes a valid reservation on both channels. |
| **BR-GST-02** | Self-service cancellation/rescheduling must be available for a guest's **own** verified eligible booking, subject to cutoff and booking-state rules. | **APPROVED BA-D-009/010/012** | A guest successfully changes own eligible appointment before start; another person's booking is protected. |
| **BR-GST-03** | A booking number, customer name or claimed telephone number **by itself** is not sufficient authority to expose private booking information or modify a reservation. | **REQUIRED privacy/security safeguard; verification method OPEN** | Knowing a public/guessable number cannot cancel someone else's appointment. |
| **BR-GST-04** | The same guest-access policy applies irrespective of reservation source; an in-branch-made booking must not be locked to operator-only changes. | **APPROVED BA-D-009/012** | A guest whose booking was created at reception can later securely self-reschedule. |
| **BR-GST-05** | Customer guest access is limited to permitted **individual reservation** information; no automatic cross-booking, cross-branch or cross-tenant browsing privileges. | **REQUIRED isolation boundary from BA-D-001/012** | Own link/access doesn't expose another tenant or another person's appointments. |
| **BR-GST-06** | Guest access does not override owner/operator-only arrival check-in; booking created at branch at an earlier time is not automatically `Checked In`. | **APPROVED BA-D-007/012** | Customer cannot bypass No-Show rules by claiming arrival through guest access. |
| **BR-GST-07** | Owner/operator may assist with guest booking management only under their normal authorization and booking policies; neither may silently displace other confirmed appointments. | **APPROVED BA-D-001/008/009/012** | Operator in branch A cannot edit branch B booking; failed rescheduling never causes double booking. |

### 19.4 Minimum customer data: proposed, not yet approved

Data minimization means recording what is required for an appointment and its secure ownership/recovery path, not collecting extra profile information because a future CRM may want it.

| Information | Why needed | Current decision |
|---|---|---|
| Booking identifier, business/branch, service, barber, scheduled slot, status, origin | Operational reservation and no-double-booking record | **Core business information established**; exact schema for System Design. |
| Customer display/name | Identify arriving guest to operator | **PROPOSED minimum**; exact mandatory/optional form OPEN. |
| **Reachable contact method (e.g. phone)** | Return booking confirmation/access or support ownership recovery without an account | **PROPOSED as mandatory**; founder must decide required channel/field. No claim that a bare phone number proves identity. |
| Evidence of lawful access / ownership verification | Prevent unauthorized reading, cancellation or reschedule | **REQUIRED outcome**; secure link/one-time verification/other mechanism OPEN; expiration/reissue controls to be specified. |
| Optional address, birthdate, full profile, social account, marketing preferences | Not necessary to deliver one booking | **OUT of default minimum**; marketing consent and additional fields require separate justification. |

### 19.5 Acceptance candidates and test coverage

| ID | Example acceptance scenario | Expected result |
|---|---|---|
| **AC-GST-01** | Customer without registration books online | Successful eligible booking without account creation. |
| **AC-GST-02** | Operator creates a guest reservation inside the branch | Customer can later receive/access own booking by an agreed secure method; no forced account signup. |
| **AC-GST-03** | Guest tries to manage their booking before cutoff with valid ownership proof | Permitted self-cancellation or rescheduling; same business rules apply to both channels. |
| **AC-GST-04** | Another individual only knows the customer name, phone or a guessable reference | No private details exposed; no cancellation/reschedule permitted. |
| **AC-GST-05** | Verified guest attempts access to unrelated branch/customer/tenant booking | Denied; no foreign customer data displayed. |
| **AC-GST-06** | Guest changes appointment at or after scheduled start | Denied under BA-D-010 regardless of guest access validity. |
| **AC-GST-07** | Guest has an earlier in-branch booking for a later time and opens progress view | No automatic check-in; only authorized operator records actual arrival. |
| **AC-GST-08** | A secure guest access mechanism is lost or customer contact cannot be reached | No unsafe fallback; controlled recovery or authorized operator assistance per approved future rule. |

### 19.6 Traceability, open dependency, and next decision

- **BN-01 / BN-04 → BA-D-009/010/012 → BR-GST-01/02/04/06 → AC-GST-01/02/03/06/07:** easier booking and self-service for online/walk-in customers without losing arrival integrity.
- **BA-D-001/012 + BA-SEC-01 → BR-GST-03/05/07 → AC-GST-04/05/08:** private guest booking access and tenant/branch isolation.
- **BA-CUST-02 is CLOSED** at policy level: no mandatory customer accounts in MVP.
- **BA-CUST-01 remains OPEN:** choose the minimal **required reachable contact field** and a secure way for online/in-branch guests to receive and regain booking access. Business owner/product approval needed. Subsequent System Design chooses implementation after policy/experience needs are set.
- **Next focused BA-04.3 decision:** Is a **customer mobile number mandatory for every booking**, including bookings assisted at the branch, so there is one contact path for confirmations and future secure access? Alternative channels, contacts without phones, messaging costs and recovery will then be evaluated pragmatically. **Analyst recommends one reachable contact method; proposes mobile as MVP default but it is not yet approved.**
- **BA stage remains open:** no final authentication provider, paid notification channel, database schema, customer account stack, messaging integration, or implementation permission implied.

---

## 20. BA-04.3 — Mandatory mobile contact, email verification and guest-booking access (2026-11-29)

**Status:** `E-BA-013` recorded; `BA-D-013` approved at the business contact-field level; proposed channel-specific email/ownership policy under `BA-CUST-03` **AWAITING FOUNDER APPROVAL**. No email sending provider, OTP implementation or technical identity architecture is selected in BA.

### 20.1 Founder statement, intent and constraint

The founder accepted the previous proposal to collect a mobile number for every appointment, and raised a concrete operational constraint: the MVP cannot currently fund/provide a paid SMS or WhatsApp verification service. He proposed **also collecting email and sending a verification code to email** to confirm the reservation, asking whether both email and phone should be collected.

**Important distinction:** a successful email code shows access to the **email inbox**, **not ownership of the submitted mobile number**. Phone number cannot by itself be used as secure proof of booking ownership without another trusted factor. The inability to use SMS/WhatsApp is a current project constraint, not proof that email transport is completely free or automatically reliable.

### 20.2 Source-supported decision: minimum mobile contact

- **BA-D-013 (APPROVED):** collect a customer mobile contact number for **online and in-branch** bookings. Business rationale: direct shop contact/identification and a common reachability field.
- **BR-CNT-01 (APPROVED):** mobile number is mandatory for either booking channel, but its format validation does not prove number possession or owner identity. The system must not grant access/cancellation based on mobile number alone.
- Customer display name is a **PROPOSED** minimum to support check-in; name mandatory status needs a separate lightweight decision or owner signoff in BA-05.

### 20.3 Options: email/contact behavior by booking channel

| Option | Online booking | In-branch assisted booking | Advantage | Main cost/trade-off | Status |
|---|---|---|---|---|---|
| **O1 — Mandatory phone + mandatory email for all** | Email OTP required | Email OTP also required before booking completion | Simple universal recovery/access rule | Friction for walk-ins without usable email or immediate mailbox access; operator may have to wait | FOUNDER SUGGESTION to evaluate, not approved |
| **O2 — Mandatory phone for all; email mandatory & verified online, optional in branch** | Email OTP before confirmation | Authorized operator can confirm without email; provide secure booking-access handoff if available, operator fallback otherwise | Protects self-service online booking without penalizing an in-person customer missing an email | More than one access/handoff scenario; lost non-email access may require staff assistance | **ANALYST RECOMMENDATION**, awaiting approval |
| **O3 — Mandatory phone, optional email for both** | No email required; can issue secure manage link at checkout | Similar secure link handoff | Lowest entry friction | Harder booking legitimacy/recovery; losing a secret link may force staff-assisted recovery; increased unwanted-booking risk | Alternative, not approved |

**Recommended O2** for the initial MVP to balance online verification with the business requirement to preserve the in-branch booking experience. The founder should approve/replace this recommendation before requirements are baselined. The system may offer email for in-branch guests when available and verified, but making email a universal gate is *not yet approved*.

### 20.4 Proposed future-state behavior, conditional on O2

**Online booking:**
1. Guest provides required contact mobile, email, and minimal identification information as agreed later.
2. System sends an **email one-time code** to demonstrate mailbox access; the booking is **not confirmed** solely because data were entered or a code was requested.
3. Successful code verification allows final booking submission; recheck the real appointment availability and policy at confirmation. If the selected interval was taken while the user verified, show alternatives rather than double-book or silently confirm.
4. Guest receives a confirmation and an appropriately protected way to return to the **same** booking; self-service cancellation/rescheduling remains strictly before booked start as established in BA-D-010.
5. Undelivered codes, repeated failures, expiry, retries and abuse must have safe bounded behavior; exact numerical timeouts/attempt limits remain System Design/security acceptance inputs rather than fabricated policies.

**In-branch assisted booking:**
1. An authorized owner/branch operator takes required mobile and minimum booking data and reserves a suitable appointment in the **shared calendar**. The person's physical attendance at booking creation is not `Checked In` for a future service time (BA-D-007).
2. Email is optional in O2. If available, send confirmation and allow email-based verification for later self-service.
3. Without email, **candidate** secure delivery options include presenting a high-entropy per-booking private management link/QR code directly to the customer for saving, or a printed secure access receipt if feasible. **Not a design mandate:** secure possession, safe storage/expiry/revocation, accessibility, practical handoff and data exposure need System Design/UX validation. A readable booking reference or mobile number alone must NOT authorize a change.
4. If the guest cannot retain/use the secure access credential, the authorized branch operator is the supported recovery/fallback path after appropriate in-person identity/context checks. Remote unverified caller claims (name/phone/reference) are **not** sufficient to override a booking. Exact recovery checks remain OPEN.

**No customer account is required** in either channel. OTP is not a customer password or proof of the physical arrival needed for operator check-in. A phone value remains *unverified* unless a future proof mechanism is approved.

### 20.5 Security, reliability and privacy requirements (candidate BA-05)

| ID | Requirement / invariant | State |
|---|---|---|
| **BR-CNT-02** | Possessing another customer's phone number or public booking ID is insufficient to read/change/cancel that booking | Required control, derived from BA-D-012 |
| **BR-CNT-03** | Email OTP must be short-lived, single-purpose, one-use and resistant to guessing/repeated requests; treat codes and management links as secrets | Proposed security constraint; precise mechanisms deferred |
| **BR-CNT-04** | A pending email verification is not a confirmed reservation; final confirmation must atomically respect availability and Fair Rotation rules | Proposed, conditional on O2 |
| **BR-CNT-05** | Booking-management access must be scoped to one reservation and its tenant, and must not reveal any other customer's identity in Live Progress | Required, from BA-D-012/tenant boundaries |
| **BR-CNT-06** | Failure to send an email must not produce a falsely confirmed online booking; offer clear retry/failure behavior | Proposed, conditional on O2 |
| **BR-CNT-07** | Automated email sending needs a configured and tested sending channel. No assumption that personal free email accounts are sufficient for production, or that delivery is guaranteed | Operational dependency |
| **BR-CNT-08** | In-branch creation without an email, if O2 approved, must have a trustworthy booking-access handoff or a safe operator assistance path | Proposed, conditional on O2 |

**Infrastructure dependency (not a provider selection):** outbound transactional email is still required for OTP, even though SMS/WhatsApp is deferred. Validate SMTP/email sending service viability, limits and sending-domain deliverability configuration before testing, and monitor undelivered emails. Rate-limit code requests/attempts; never log the codes or sensitive booking-access tokens. See public security references: OWASP *Email Validation and Verification*, *Forgot Password*, and *Authentication* Cheat Sheets (`https://cheatsheetseries.owasp.org/cheatsheets/Email_Validation_and_Verification_Cheat_Sheet.html`, `.../Forgot_Password_Cheat_Sheet.html`, `.../Authentication_Cheat_Sheet.html`).

### 20.6 Candidate acceptance scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| **AC-CNT-01** | Online guest submits valid phone/email but no OTP | No confirmed booking yet; no unverified private access |
| **AC-CNT-02** | Online guest enters correct nonexpired email OTP | Email possession accepted; final slot/eligibility rechecked before confirmation |
| **AC-CNT-03** | Online guest requests OTP, during which another guest confirms conflicting slot | At most one confirmed incompatible slot; alternative offered, not double booking |
| **AC-CNT-04** | A person knows another guest's mobile and public reservation ID | Cannot read private details or cancel/reschedule |
| **AC-CNT-05** | In-branch walk-in has phone but no email (if O2 approved) | Authorized operator can create reservation; customer receives safe access handoff if feasible, otherwise authorized operator fallback |
| **AC-CNT-06** | Online mail provider unavailable or message never arrives | No false success; explicit retry/support option that avoids bypassing verification |
| **AC-CNT-07** | OTP is guessed, expired or reused | Rejected; attack mitigation and appropriate throttling apply |
| **AC-CNT-08** | Guest with valid private manage access tries another tenant/booking | No cross-booking/cross-tenant data access or mutation |
| **AC-CNT-09** | Customer booked for 5pm in person at noon | Reservation exists at noon, but check-in at 5pm still requires owner/operator action |

### 20.7 Decision and handoff status

- `BA-CUST-01` **PARTIALLY RESOLVED:** mobile contact required for all (`BA-D-013`). Exact email obligation, name, and verification mechanism remain conditional pending approval.
- `BA-CUST-03` **OPEN:** choose universal mandatory email (O1), online-only mandatory email (O2), or optional email both channels (O3). **Recommended O2**.
- No downstream discipline may interpret the illustrative QR/secure link as approved UI, a unique chosen authentication scheme, or a guarantee of self-service recovery without email.
- After founder decision, BA-04 can close customer minimum data/ownership policy at business level and proceed to BA-05 requirements/acceptance modeling. Technical sending provider, exact OTP parameters and privileged recovery safeguards remain visible System Design/security review inputs.

---


### 20.8 Founder approval of option O2 (E-BA-014 / BA-D-014, 2026-11-29)

**E-BA-014 — REPORTED DIRECT FOUNDER DECISION:** after the BA analyst recommended mandatory phone for both channels, mandatory email plus email one-time verification for online booking, and optional email for operator-assisted in-branch booking, the founder stated emphatic agreement with that recommendation. No approval was given for a particular sending vendor, QR implementation, code expiry, recovery identity-check mechanism or other technical design.

**BA-D-014 — APPROVED / Option O2:**
1. **Online self-service booking:** contact mobile **required** (BA-D-013); reachable email **required** and possession checked by one-time email verification **before a reservation is confirmed**. Guest account registration remains unnecessary (BA-D-012). Verification is not proof of mobile ownership.
2. **In-branch assisted booking:** mobile **required**; email **optional**, and absence of email/OTP **does not block** an authorized owner/branch operator from confirming an otherwise eligible appointment in the common calendar.
3. **Any booking:** private booking management and progress access must remain possible without a customer account in a secure, scope-limited manner consistent with BA-D-009/010/012. Phone/name/reference alone grant no access. For in-branch no-email bookings, the precise secure access handoff and loss/recovery procedure is an **OPEN operational decision**, with authorized staff fallback as an existing approved capability.
4. **Both channels:** confirmation is subject to a final availability/concurrency check and barber assignment policy; a pending verification attempt may not be falsely counted as a confirmed appointment. In-branch creation is not check-in for a later appointment.

**Scope:** the policy is approved for first MVP; no SMS/WhatsApp provider is currently available. Transactional email sending and deliverability are operational dependencies to verify prior to pilot. No numeric rate-limit/code-expiry values or vendor commitments are invented in BA.

**Decision effects:** `BA-CUST-03` **CLOSED** (O2 chosen). `BA-CUST-01` **PARTIALLY RESOLVED:** mobile and online email obligations and online verification are decided; required display name and in-branch access handoff/recovery still need refinement. In §20.3–20.7, earlier words such as "awaiting approval" represent pre-decision history and are superseded by this §20.8.

---

## 21. BA-04.4 — Guest-access handoff for in-branch customers (decision preparation)

**Purpose:** make BA-D-009/012 real for customers who book at the branch without mandatory email. Operator fallback is approved, but making it the *only* way to change an in-branch booking would contradict the founder-approved guest self-service principle. We need a simple and secure way to hand off individual booking access when the customer is at the counter, without a paid message provider.

### 21.1 Practical business alternatives

| Option | Customer experience | Trade-off | Decision |
|---|---|---|---|
| **H1 — Provide private manage-access at the branch** | After authorized staff confirms the reservation, the guest can immediately open/save a **private individual booking-access link**, e.g., a QR presentation at the counter or another direct handoff method. If lost, authorized branch assistance is the controlled fallback. | Must ensure the secret is not visible to bystanders and cannot be guessed or accidentally disclosed; revocation/recovery path needed. Exact UI/security scheme for downstream design. | **ANALYST RECOMMENDATION — OPEN** |
| **H2 — Operator-only changes where no email** | In-branch booking remains possible without email but customers without email must return/contact branch for each change. | Reduces self-service and potentially **conflicts with BA-D-009/012**; requires an explicit product-policy exception to those decisions. | **NOT RECOMMENDED — OPEN** |

**Recommendation:** H1. No dedicated customer account, mandatory email, reception employee, printed receipt, or dedicated barber login required. The branch owner/operator is an **operational role**, not necessarily a full-time receptionist. Do not claim H1 is already approved. A QR code is merely a candidate presentation; the business requirement is trustworthy, usable credential handoff.

### 21.2 Security and edge cases for H1 (requirements pending decision)

- A public appointment number, customer name or mobile value must **never** operate as an access credential.
- Private access should reveal only the appropriate reservation, not other customers' identities, another barber's personal data or another tenant's bookings.
- Staff must not show a reusable secret on a shared public-facing display or pass it to the wrong customer; practical handoff and confirmation of recipient require usability/security review.
- If a credential is lost or compromised, authorized staff can support recovery only under a documented sufficient verification procedure; a claimed phone number alone is not proof. Replacement credentials must invalidate compromised access where appropriate.
- If the booking is already canceled/no-show/completed or after the booked start, guest self-change restrictions still apply; possession of a link does not bypass BA-D-010.
- When the guest supplied an optional email, the email-based recovery/verification alternative needs a consistent behavior; do not assume that an unverified email address is a trustworthy recovery factor.

**BA-CUST-04 — OPEN:** Should **H1** (give the customer private booking-management access at the counter and provide operator fallback if lost) be the default for all operator-assisted in-branch reservations, including those without email? Product owner decision required before baseline signoff.

**Current status update:** **CLOSED — DEFERRED by BA-D-015 below.** The text in §21.1–21.2 is the pre-decision alternative assessment, not the new MVP scope.


### 21.3 Founder scope decision — defer in-branch guest-access feature (E-BA-015 / BA-D-015; 2026-11-29)

**E-BA-015 — FOUNDER DECISION / DIRECT:** Founder expressly rejects adding the proposed private link/QR handoff for in-branch guests to the MVP. Rationale: the core booking operating model has **not** yet been validated in a live pilot and may need revision. Investing in additional access/delivery features first could waste time and reduce learning speed. Founder wants to freeze **new optional capabilities** until the core system is tested and successful. This does **not** withdraw previously approved core scheduling, online guest management, or basic manual service progress capabilities.

**BA-D-015 — APPROVED (supersedes earlier general-channel self-service claims only for first MVP):**
1. **In-branch-originated appointments:** staff-assisted creation, viewing, cancellation and eligible rescheduling by the shop owner/authorized branch operator. No private link, QR, customer-portal access token delivery, independent self-service modification/cancellation, or self-service individual Live Progress access is **required for first MVP**, **even when the customer voluntarily supplies an email**. Customer can ask authorized shop staff to check their current status. No automatic email-access privilege is inferred from an unverified optional email field.
2. **Online-originated appointments:** existing approved account-free online self-service cancellation and rescheduling remains in scope, with secure reservation-specific access based on an authorized verification path (to be refined for BA-05) and strictly-before-booked-start rule. Online customers may see permitted latest-known personal appointment progress where the verified access flow supports it. **An email verification code at booking confirmation is not by itself an indefinitely valid management credential.**
3. **Both channels:** all bookings use one availability calendar, rules against double booking, service and no-show lifecycle, operator-only check-in, automatic no-show expiry, authorized correction and other previously approved core policies. Operator fallback never permits unauthorized cross-branch access, collision overrides, or edits to another tenant's data. Staff-assisted cancellation/rescheduling must respect ordinary eligibility/cutoff rules; after-start exceptions remain a separately owned OPEN policy.
4. **Later evaluation:** private in-branch self-service handoff/QR and independent progress can be revisited **only after actual pilot evidence**, with business value vs. operational effort reviewed. **BA-CUST-04 closed as deferred; no vendor/UI design commitment.**

**Explicit change impact / traceability:** BA-D-015 narrows BA-D-009 and BA-D-012's previously universal self-management text, as well as BR-SELF-01, BR-GST-02/04 and FR-SELF-01/02 **for the first MVP only**; the original wording is preserved as decision history and for possible future expansion. BA-D-010 time cutoff remains for eligible online self-service and is the proposed ordinary rule for staff-assisted changes, pending exceptional after-start policy. BA-D-014 optional in-branch email remains unchanged.

**Trade-off accepted:** staff workload may rise for in-branch guest changes or status inquiries, but the scope reduction is deliberate to avoid unvalidated feature investment. Measure assisted change requests and customer friction during pilot. **Do not quietly re-introduce in-branch links, QR, mandatory email or universal guest self-management into an MVP requirement or architecture acceptance test.**


---

## 22. BA-05 — Starter requirements & verification outline (DRAFT; not baselined)

**Why begin now:** most operational policies and the channel-specific contact policy have been decided. The final handoff can be built incrementally while BA-CUST-04 is resolved. These entries are candidate business-/stakeholder-/solution-level statements. They do not select database, framework, OTP vendor, algorithm internals or frontend screens.

| Requirement ID | Candidate testable requirement | Trace | Readiness |
|---|---|---|---|
| **FR-BKG-01** | A guest can create an eligible online booking without registering a customer account; online submission includes phone and a verified email before confirmation. | BA-D-012/013/014; BN-01 | **DRAFT — decision-backed** |
| **FR-BKG-02** | Owner/authorized branch operator can make a booking for a walk-in customer with phone and without email; staff-selected or auto-selected eligible available barber is supported. | BA-D-001/002/011/014 | **DRAFT — decision-backed** |
| **FR-BKG-03** | Both sources compete for the same authoritative barber availability; conflicting overlapping reservations must not both confirm. | PD-D-008; BA-D-002/011 | **DRAFT — core invariant** |
| **FR-BKG-04** | System-assigned Any-Barber reservations use fair rotation among currently eligible, available providers without overriding a customer-named provider or operator's authorized manual selection. | BA-D-002/011 | **DRAFT — rotation tie detail open** |
| **FR-CUS-01** | **Online-originated** guests with validated booking-specific authority can self-cancel/reschedule only their eligible reservations strictly before booked start; status/availability and privacy rules apply. | BA-D-009/010/012 **re-scoped by BA-D-015** | **DRAFT — online secure re-access method to refine** |
| **FR-CUS-02** | Private in-branch independent guest-management access (link/QR/handoff) and independent in-branch guest progress retrieval. | BA-D-009/012/014 **superseded in MVP by BA-D-015** | **DEFERRED — out of first MVP; post-pilot reassessment** |
| **FR-OPS-01** | Authorized owner/operator can record customer arrival and service begin/end for its permitted branch; an arrival recorded before valid No-Show expiry protects the booking from auto-No-Show. | BA-D-004/007 | **DRAFT — exact boundary OPEN** |
| **FR-OPS-02** | At the owner-configured grace expiry, an eligible booking without recorded arrival may transition automatically to No-Show, while started service and valid check-in are protected. | BA-D-006/007 | **DRAFT — boundary rules OPEN** |
| **FR-OPS-03** | An erroneous automatic No-Show can be corrected by authorized staff without displacing another booked customer; alternative times require affected customer consent. | BA-D-008 | **DRAFT — decision-backed** |
| **FR-OPS-04** | A customer can see permitted, appropriately labeled last-known service progress, not another person's identity or a guaranteed exact wait countdown. | BA-D-004/005 | **DRAFT — freshness policy OPEN** |
| **FR-CAT-01** | Only authorized owner may set service catalog, public price, shared service duration and base working hours; authorized branch operator may manage bookings only in assigned branch. | BA-D-001/003 | **DRAFT — decision-backed** |
| **QR-SEC-01** | No guest can access another booking or another tenant's records by guessing a booking ID, knowing a mobile number or tampering with an access link. | BA-D-012/014; BA-SEC-01 | **DRAFT — negative acceptance required** |
| **QR-REL-01** | If email code delivery or verification fails, the system must not falsely confirm an unverified online reservation, and shall provide an understandable safe retry or support outcome. | BA-D-014 | **DRAFT — delivery validation dependency** |

### 22.1 High-value acceptance paths for BA-05

1. Online user without account receives code, verifies email, and gets confirmation only if slot remains available; the phone number is recorded **but not claimed verified**.
2. In-branch guest without email is booked by a scoped operator without customer login/OTP/QR; subsequent allowed changes and status inquiries are handled by authorized shop staff (BA-D-015).
3. Two customers race for the same barber time (including online email OTP pending vs operator booking); one eligible confirmed outcome; no conflicting double booking.
4. Another customer knows the booking reference and phone number but cannot read/edit/delete that booking.
5. **Online** guest with validated private reservation access attempts to reschedule at/after scheduled start; deny self-service action without affecting existing reservation.
6. Checked-in guest waits after planned start because prior service overran; no automatic No-Show; original appointment is not automatically moved.
7. Owner/operator corrects false No-Show; no displacing another booking or unapproved reschedule.

**BA-05 next:** BA-CUST-04 is CLOSED/DEFERRED by BA-D-015. Refine minimal display name field, online guest secure re-access, scheduling availability/booking exceptions and exact grace-period boundary. After stakeholder verification, build a compact requirement baseline and traceability/acceptance handoff. The BA is **not yet closed**, and MVP implementation has **not** been authorized.


### 22.2 Scope-adjusted BA-05 requirement and acceptance delta (BA-D-015)

The table above is a **working catalog**, not a signed implementation baseline. This delta governs any conflicting historical row:

| ID | MVP requirement / status | Acceptance illustration |
|---|---|---|
| **FR-CUS-03** | **DRAFT / MUST candidate:** authorized shop owner/branch operator can assist an in-branch customer with an eligible cancel/reschedule, subject to the same calendar integrity and branch access controls. | Guest booked without email requests change in person; staff changes only that shop's eligible reservation; failed new-slot attempt preserves existing booking. |
| **FR-CUS-04** | **DRAFT / MUST candidate:** online guest can independently manage the verified online-originated booking; no customer account required, secure re-access scheme remains to be selected and tested. | Unauthorized person with booking ref/mobile cannot access; validated online guest can change own eligible booking before start. |
| **FR-CUS-02** | **DEFERRED:** in-branch secret-link/QR/self-service-management access; individual remote progress for in-branch guests without an approved private access path. | Absent from first MVP acceptance gate, re-evaluate after pilot. |
| **FR-OPS-04** | **SCOPE CLARIFIED:** responsible owner/operator can see last-known service state; online guests with authorized access can see permitted own progress, with no exact ETA guarantee or exposure of other customers. | Operator updates start/end; authorized online guest sees last-known label and freshness; in-branch guest may ask staff rather than log in remotely. |

**Scope freeze:** no additional customer-account system, SMS/WhatsApp, QR links, independent in-branch self-service or advanced analytics in MVP merely to cover hypothetical future needs. Retain already-approved minimal service lifecycle and no-show safeguards; the feature reduction does **not** bypass required security or double-booking correctness.

**Remaining decisions before BA sign-off:** (1) minimal guest display name and reasonable contact collection, (2) online verified-guest booking re-access and recovery without making email possession an unrestricted permanent credential, (3) exact no-show grace expiry and check-in race precedence, (4) time-slot granularity/operating hours constraints and specific eligible service combinations, (5) how staff handle unusual after-start changes. Prioritize only decisions needed for testable core booking requirements; do not use these open items to reopen deferred features.


---

## 23. BA-05.1 — MVP Requirements & Acceptance Review Pack (2026-11-29)

**Purpose / consumer:** a proportionate, testable requirements review for the founder, first pilot shop, Business Analyst, System Design, Engineering and QA. This section consolidates the current **MVP** scope without overwriting historical source decisions. It must be used together with §21.3 (`BA-D-015`) where older general guest-access wording differs. **Status: DRAFT FOR REVIEW — not an approved requirement baseline, not an implementation authorization.**

### 23.1 Method, priorities, and authority

- **Approval authority for product scope:** founder/product owner. **Actual operating practice:** pilot tenant owner/operator confirms feasibility at pilot setup; no pilot has yet validated the flows.
- `MUST candidate` = necessary for the presently approved core MVP direction, but the exact requirement still requires review. `SHOULD candidate` = potentially useful but can be scoped down without violating a core approved rule. `DEFERRED` = must not become a release acceptance condition.
- `DECISION-BACKED` means a founder decision establishes the behavior, **not** that implementation or acceptance passed. `DERIVED-SAFEGUARD` means necessary to avoid contradictions/security risks but details may need approval. `OPEN-DEPENDENCY` blocks final wording for the affected requirement only.
- Do not silently invent time increments, service buffers, grace-period numbers, price-change effects, OTP provider, password/account model, retention period, operational SLAs, fees or precise fairness algorithm.
- Customer identity and slot validity must be checked again at final confirmation; completion of a contact verification step is not proof that an unheld booking interval is still free.

### 23.2 Business and stakeholder outcomes (acceptance measured in pilot, not promised)

| ID | Outcome / stakeholder need | Source | Validation evidence / status |
|---|---|---|---|
| **BQR-01** | A tenant offers customers a clear, consistent way to agree on services, advertised prices and appointment times. | BN-01/02; PD-D-008; BA-D-003/014 | Walkthrough of live booking/published service catalog; DECISION-BACKED, commercial impact not proven. |
| **BQR-02** | Existing walk-in customers can obtain an appointment at the shop without needing a customer account or email address. | BN-04; BA-D-012/014/015 | In-branch operator test and pilot observation; DECISION-BACKED. |
| **BQR-03** | Tenant operators perform routine scheduling without constant manual cancellation or schedule shifting. | BN-05; BA-D-005/006/007 | Count staff interactions, false no-show cases, booking conflicts; targets TBD; DECISION-BACKED with pilot uncertainty. |
| **BQR-04** | Each tenant presents its own branded hosted public presence with services, prices, photos and offers. | BN-03; Discovery MVP M-01/02 and merchandising scope | Publish/read a pilot branded storefront; DECISION-BACKED product direction; final content obligations need review. |
| **BQR-05** | Tenant and branch authority boundaries protect business and customer records. | BA-D-001; BA-SEC-01 | Negative role/branch/tenant access tests; necessary safeguard, no pilot measurement substitute. |

### 23.3 Consolidated core functional requirement catalog

The stable IDs first introduced in §22 remain authoritative for the same business meaning. New IDs below cover missing MVP abilities; they do not replace existing IDs or introduce separate applications.

| ID / priority | Verifiable candidate requirement | Decision/need trace | Status / acceptance cross-reference |
|---|---|---|---|
| **FR-WEB-01 / MUST** | The platform shall publish a tenant-branded standard public storefront that displays the active business name/branding, relevant branch information, offered services, current advertised prices and available gallery/offers content configured for that tenant. | BN-02/03; Discovery M-01/02; BA-D-001 | DRAFT; `AC-BA5-01`, content edit ownership owner-only where commercially material. |
| **FR-TNT-01 / MUST** | A tenant owner shall manage its owned business and the branch/barber profiles required for booking; a solo business remains valid with one branch and one barber. No barber user account is mandatory. | BA-D-001/002; PD-D-005; M-04/05 | DRAFT; `AC-BA5-02`. |
| **FR-CAT-01 / MUST** | Only the owner may configure offered services, advertised prices, shared service durations and basic operating hours, within owned business scope. | BA-D-001/003; BN-02 | Existing ID refined; `AC-BA5-03`. |
| **FR-BKG-01 / MUST** | An online guest can request an eligible appointment without an account using mandatory mobile plus email; confirmation requires successful email-code verification **and** final availability checks. Phone ownership is not thereby verified. | BA-D-012/013/014 | Existing ID; `AC-BA5-04/05`. |
| **FR-BKG-02 / MUST** | The owner/authorized branch operator can create an in-branch appointment with mobile contact and without a mandatory email or customer account; the customer may wait or return for the accepted time. | BA-D-001/002/014/015 | Existing ID; `AC-BA5-06`. |
| **FR-BKG-03 / MUST** | All booking origins and eligible amendments must share one authoritative branch/barber availability record, such that two overlapping, incompatible confirmed reservations for the same barber cannot coexist. | PD-D-008; BA-D-002/003 | Existing ID; `AC-BA5-07/08`. |
| **FR-BKG-04 / MUST** | System-driven any-barber assignments shall use fair rotation only among service-qualified, branch-applicable barbers available for the full required interval, without overriding a named-barber choice or an authorized manual selection. | BA-D-002/011 | Existing ID; `AC-BA5-09/10`; rotation reset/order fine details open. |
| **FR-SCH-01 / MUST** | Before confirmation or eligible rescheduling, the system shall check the offered service's owner-configured standard duration against applicable branch hours, barber working/absence windows and already committed appointments. | BA-D-001/003; BR-TIME-01 | Existing ID refined; `AC-BA5-07/10`; time precision/buffers open. |
| **FR-OPS-01 / MUST** | Owner/authorized branch operator shall record actual customer arrival and service start/completion for a booking within an authorized branch, with a distinct recorded state and event history for each action. | BA-D-004/007 | Existing ID; `AC-BA5-11/12`; no mandatory individual barber login. |
| **FR-OPS-02 / MUST** | When the configured grace period expires, an eligible unarrived booking without recorded service start/completion shall automatically become a clearly classified No-Show; checked-in or in-service/completed bookings are protected. | BA-D-006/007; BR-NS-01…04 | Existing ID; `AC-BA5-12/13`; exact same-instant precedence open. |
| **FR-OPS-03 / MUST** | Authorized shop staff shall correct a mistaken auto-No-Show with a reason, restoring only when feasible with no overlap, or making an alternative offer that requires customer consent. | BA-D-008 | Existing ID; `AC-BA5-14`. |
| **FR-OPS-04 / MUST candidate** | Authorized online guests shall view appropriately labeled latest-known personal booking/service status; staff shall view latest-known states for their authorized branch; the system shall not promise exact completion or automatically shift other commitments when a service runs late. | BA-D-004/005/015 | Existing ID scope narrowed; `AC-BA5-15`; source freshness disclosure open. In-branch guest's independent view **DEFERRED**. |
| **FR-CUS-01 / MUST** | A verified online-originated guest with booking-specific authorization may cancel or reschedule only their own eligible booking strictly **before scheduled start**; failed rescheduling shall preserve the original booking. | BA-D-009/010 as narrowed by BA-D-015 | Existing ID; `AC-BA5-16/17`; secure repeat access method open. |
| **FR-CUS-03 / MUST** | Owner/authorized branch operator may assist with eligible cancellation/rescheduling for in-branch-originated bookings within branch scope; normal before-start restrictions apply, with after-start exceptions not yet authorized. | BA-D-001/009/010/015 | Existing ID; `AC-BA5-18`. |
| **FR-AUTH-01 / MUST** | Tenant owners may change owned-business policy and delegate branch booking operators; operators can view/perform booking and state actions only in assigned branch, and cannot modify price, services or base hours. | BA-D-001 | DRAFT; `AC-BA5-03/19`. |
| **FR-SUB-01 / MUST candidate** | Platform staff can record and activate a tenant's basic subscription/access state for a manually administered pilot; the standard storefront/booking service is not dependent on integrated automated recurring payments. | Discovery M-11; product packaging direction | DRAFT, commercial activation/expiry behavior OPEN; `AC-BA5-20` partial. |
| **FR-OTP-01 / MUST** | Online confirmation shall require an email verification challenge with safe invalid/expired/retry failure behavior; unsuccessful validation shall not result in a silently confirmed booking. | BA-D-014; QR-REL-01 | DRAFT; `AC-BA5-04/05`; exact provider, limits and delivery reliability deferred to design and launch validation. |
| **FR-ACCESS-01 / MUST** | Verified online guests shall have a practical account-free means to regain **booking-specific**, time/permission-limited access for management and progress; knowledge of booking number/mobile alone is not sufficient. | BA-D-009/012/014/015; QR-SEC-01 | DRAFT — **OPEN-DEPENDENCY** `BA05-Q01` (how re-access is proved); `AC-BA5-16/19`. |

**Explicit DEFERRED requirement — `FR-CUS-02`:** no in-branch guest secret-link/QR handoff, independent remote booking management, or independent remote progress required in first MVP. Also deferred: per-barber dashboards, exact ETA/countdown, auto-shifting bookings on overrun, separate walk-in queue, automatic SMS/WhatsApp, compulsory guest signup, advanced CRM and payment collection for the haircut. A human working as branch operator is a role, **not** a mandated paid reception employee.

### 23.4 Quality and transition requirements — scenario-based and bounded

| ID / priority | Quality/transition requirement and verification approach | Trace / maturity |
|---|---|---|
| **QR-SEC-01 / MUST** | Negative tests show no cross-tenant or unauthorized cross-branch read/write, and no access to a third person's private appointment with only reference/phone/name. | BA-D-001/012/014/015; DECISION-BACKED safeguard; `AC-BA5-19`. |
| **QR-REL-01 / MUST** | Failure or expiry of email verification does not confirm a booking; after any attempted confirmation, booking status is truthful and unambiguous to the user. | BA-D-014; `AC-BA5-05`. |
| **QR-CONS-01 / MUST** | Concurrent confirmation, cancel, reschedule, check-in, auto-No-Show and correction leave a consistent booking lifecycle and no mutually conflicting confirmed barber intervals. | BA-D-005…010; existing QR-ACC-04/05; `AC-BA5-08/13/14/17`. Exact boundary ordering open. |
| **QR-PRIV-01 / MUST** | Guests see only authorized booking information and non-identifying progress; staff access only assigned branches; event history contains enough provenance for correction and review. | BA-D-001/004/008/012/015; `AC-BA5-15/19`; retention schedule OPEN. |
| **QR-USAB-01 / MUST candidate** | An owner/operator can create an in-branch appointment and record check-in/start/finish using a low-friction flow during service handoffs; validate with actual pilot operators, not a fabricated fixed time threshold. | BN-05; E-BA-004/006; pilot usability test pending. |
| **TR-PIL-01 / MUST before pilot** | Have at least one consenting trial shop with owner/operator, branch/barber catalog, opening hours, standard service durations, configured grace, a staff procedure for recording arrival/status and an escalation path for incorrect No-Show. | BA-D-003/006/007/008; BA-PILOT-01 OPEN; pilot readiness gate. |
| **TR-PIL-02 / MUST before live online confirmation** | Validate email delivery and recovery from unavailable email service under pilot conditions; do not claim customer notifications work until actually tested. | BA-D-014; QR-REL-01; email transport dependency. |

**Not yet set:** quantitative performance/availability SLA, verification-code durations/attempt counts, grace period allowed range, data retention/deletion periods, customer notification channels beyond current confirmed email path, accepted start-time increment, and cancellation fees (none has been approved). Those remain business-policy and operational choices, not values to guess in architecture.

### 23.5 High-value acceptance scenarios (Given / When / Then)

| ID | Given | When | Then |
|---|---|---|---|
| **AC-BA5-01** | Tenant A has a published standard website and configured public service/price/brand content | Customer visits Tenant A storefront | Only Tenant A's public content is presented; current advertised price is visible before booking. |
| **AC-BA5-02** | Business X has one branch/one barber, Business Y has several branches | Owner configures owned branch/barber service profiles | Each can present eligible bookable resources; no barber login is demanded as a booking prerequisite. |
| **AC-BA5-03** | Operator belongs to Branch 1 | Operator tries changing a service price or base hours | Operation is rejected; owner of that business can perform authorized policy change. |
| **AC-BA5-04** | Online guest has no account and enters mobile + email | Guest successfully verifies delivered email code for an eligible still-free slot | Booking is confirmed, with mobile stored as contact but **not** labeled phone-verified. |
| **AC-BA5-05** | Online email code is wrong/expired or email service is unavailable | Guest attempts to finalize booking | No false confirmation; customer sees recoverable failure. Slot retention/release semantics follow separately approved rules. |
| **AC-BA5-06** | In-branch customer supplies mobile but no email | Authorized operator selects an eligible available barber/slot and confirms | Normal in-branch reservation exists in same calendar; no OTP, guest account or QR handoff required. |
| **AC-BA5-07** | Two available barbers' schedules and service standard durations are configured | Customer requests an interval too short for the service or outside applicable hours | System does not confirm an invalid barber-time commitment. |
| **AC-BA5-08** | Online request and in-branch operator both target a conflicting interval for the same barber | Both attempt final confirmation concurrently | At most one conflicting confirmed booking; unsuccessful request receives clear outcome, no double-booking. |
| **AC-BA5-09** | Multiple eligible available barbers and repeated automatic Any-Barber requests | System assigns several independent bookings | Assignment rotates among eligible available candidates rather than always privileging same barber, subject to real availability. |
| **AC-BA5-10** | Selected preferred barber is busy but another is free | Customer requests preferred barber | System does not silently switch barber; named choice is respected, or customer explicitly agrees to change. |
| **AC-BA5-11** | Customer booked for future return during earlier in-branch visit | Staff records the booking | Booking creation alone does **not** count as actual check-in for the future service time. |
| **AC-BA5-12** | Customer checked in and previous appointment runs late beyond grace expiry | No-show processing evaluates booking | Booking remains valid and is not automatically shifted or canceled. |
| **AC-BA5-13** | No actual arrival was recorded by grace expiry and service has not begun | Automatic expiry evaluates eligible booking | One No-Show transition is recorded; simultaneous check-in conflict needs final ordered rule before test signoff. |
| **AC-BA5-14** | Staff missed a check-in; auto-No-Show released the interval and another customer booked it | Authorized operator requests correction | New booking is preserved; original is not restored over conflict; customer must consent to any alternative. |
| **AC-BA5-15** | Online guest authorized for their own booking | Guest views progress while preceding service still marked in progress | Last-recorded permitted status shown without other customers' identities or exact ETA guarantee; original scheduled time not silently changed. |
| **AC-BA5-16** | Online guest holds booking-specific authorization | Guest requests cancellation just before booked start vs at booked start | Before-start valid action allowed; at/after-start self-service denied; No-Show grace does not extend cutoff. |
| **AC-BA5-17** | Online guest attempts eligible reschedule | Chosen alternate time becomes occupied during confirmation | Original booking remains valid and unchanged; duplicate reservation not created. |
| **AC-BA5-18** | In-branch-originated guest without email asks for a date change | Authorized assigned-branch operator handles an eligible request | Staff-assisted change possible; guest not required to use self-service link/QR; after-start exception remains pending. |
| **AC-BA5-19** | Different tenant/branch staff or unrelated guest knows a reservation reference/mobile | Actor tries to view or alter private booking | Access denied without rightful authority; no cross-tenant or cross-branch leakage. |
| **AC-BA5-20** | Platform team manually provisions an authorized pilot tenant | Team sets approved subscription state | Tenant access is governed by clear subscription state without requiring automated recurring billing; activation/expiry policy still needs approval. |

Acceptance scenarios are **specification proposals**, not successful test reports. Pilot observation remains necessary for workload, customer understanding, staff consistency, deliverability and willingness to pay.

### 23.6 Traceability and explicit gaps before baseline / System Design handoff

| Need → decision | Requirement(s) | Acceptance proof |
|---|---|---|
| BN-01 / PD-D-008 / BA-D-002/003/011 | FR-BKG-01…04, FR-SCH-01 | AC-BA5-04/06/07/08/09/10 |
| BN-02/03 / BA-D-001/003 | FR-WEB-01, FR-CAT-01 | AC-BA5-01/03 |
| BN-04 / BA-D-012/014/015 | FR-BKG-02, FR-CUS-03, FR-ACCESS-01 (online only) | AC-BA5-06/18/19 |
| BN-05 / BA-D-004…008 | FR-OPS-01…04, QR-USAB-01, TR-PIL-01 | AC-BA5-11…15 + pilot operational trial |
| BA-D-009/010 **as narrowed by BA-D-015** | FR-CUS-01 / FR-CUS-03; FR-CUS-02 **DEFERRED** | AC-BA5-16/17/18 |
| BA-D-013/014 | FR-BKG-01, FR-OTP-01, QR-REL-01 | AC-BA5-04/05 |
| BA-D-001 / shared SaaS isolation | FR-AUTH-01, QR-SEC-01, QR-PRIV-01 | AC-BA5-03/19 |

**Open decisions with the highest value (avoid asking all at once):**

1. **`BA05-Q01 — Online guest re-access` (NEXT PRODUCT DECISION):** how a guest who has already booked online proves their entitlement each time they later open the reservation to cancel/reschedule or see private progress. Candidate A: send a **fresh email verification code** to the previously verified reservation email for a new management session; Candidate B: send a **short-lived private management link** to that email. Neither is currently approved; in both cases access remains booking-specific and recoverable without a customer account. These are **online-only** and do not reintroduce deferred in-branch QR/links. Exact security token/session parameters belong in System Design.
2. **`BA05-Q02 — Time and eligibility` (owner/product):** supported barber schedule exceptions, operating-hours constraint interpretation, slot increment and service combination policy. Avoid inventing 5/10/15-minute slot increments, buffer times, and multiple-service booking unless justified.
3. **`BA05-Q03 — No-show boundary` (owner/product):** exact simultaneous arrival check-in versus auto-expiry precedence; owner sets grace but permitted range and whether tenant-/branch-level remains unresolved. Final acceptance must not leave a race capable of invalidating arrival/active service.
4. **`BA05-Q04 — After-start staff exceptions` (owner/product):** any staff authority to cancel/move after scheduled start; not granted by BA-D-001 and not covered by online guest self-service cutoff.
5. **`BA05-Q05 — Commercial and data integrity` (owner/product):** whether already confirmed booking retains original agreed price when owner changes published price; minimum display name; subscription activation/expiry; data retention/privacy; email delivery operational viability. These are distinct, can be prioritized for BA-06/pilot and do not all require a new conversation turn now.

**Status / next gate:** BA-05.1 catalog and examples **prepared for founder review**. No hidden policy change is approved by writing draft requirements. Next: agree `BA05-Q01`, refine the few release-blocking edge cases, verify requirements for consistency and owner authority, and produce an explicit BA-06 pilot/System Design handoff. **BA is not closed and implementation is not authorized**.


### Change log

- **v1.7 — 2026-11-29:** BA-05.1 review pack (DRAFT, not approved): consolidated founder-backed MVP capability catalog, business/stakeholder outcomes, quality and pilot transition requirements, twenty Given/When/Then acceptance scenarios, traceability and high-value unresolved decisions (starting with online guest repeat booking access). Preserved BA-D-015 limitation on in-branch guest self-service, all earlier decisions, and separation between draft business requirements and implementation approval.



- **v1.6 — 2026-11-29:** E-BA-015 / **BA-D-015** recorded founder MVP scope freeze: no in-branch private booking-management link/QR/independent self-management or independent customer remote-progress access in first MVP; operator-assisted changes/status remain available. Explicitly narrowed previously universal BA-D-009/012 language **for first MVP**, closed BA-CUST-04 as DEFERRED, updated FR-CUS-01/02 and BA-05 acceptance scope; all previous core scheduling, email-OTP online confirmation, no-show/check-in, progress and Fair Rotation decisions retained.

- **v1.5 — 2026-11-29:** `E-BA-014` captured founder approval of recommended channel-specific contact/verification O2; `BA-D-014` approved mandatory mobile for all, mandatory email + OTP before online confirmation, optional email for in-branch bookings, no mandatory guest account. Closed `BA-CUST-03`. Added BA-04.4 handoff decision `BA-CUST-04` as OPEN with H1 recommended and H2 trade-off, and BA-05 starter requirement/acceptance catalog. Preserved prior decisions and historical drafts; no exact OTP vendor, QR solution or recovery procedure fabricated.

- **v1.4 — 2026-11-29:** Founder accepted mandatory customer mobile contact for both channels (`E-BA-013` / `BA-D-013`) and proposed adding email OTP due to no current SMS/WhatsApp provider. Documented **three alternatives** for mandatory email and verification without prematurely assuming universal email; recommended O2 (online email required + OTP; in-branch email optional with secure access handoff/operator fallback) as **PENDING APPROVAL**. Added §20 candidate booking workflows, security controls, acceptance tests and email delivery dependency; no vendor/tech selection or unsupported phone verification claimed.

- **v1.3 — 2026-11-29:** Founder expressly approved **Choice A / Guest Booking** in BA-04.2 (**E-BA-012 / BA-D-012**), for both online and operator-created in-branch reservations, with secure individual booking management and no compulsory customer account in MVP. Closed BA-CUST-02, clarified minimal data and privacy conditions, introduced §19 BR-GST-01…07 and AC-GST-01…08. **BA-CUST-01 required contact and secure access delivery/verification still OPEN; next BA-04.3 decision is whether mobile contact is required for every booking.** No implementation design, identity scheme or messaging provider approved.

- **v1.2 — 2026-11-29:** Founder explicitly approved **Choice A / Fair Rotation (E-BA-011 / BA-D-011)** for system-driven `Any Available Barber` allocations while preserving named-barber preference and in-branch manual choice. Closed BA-BOOK-03 at policy level, added §17 (BR-ASG-01…06, FR-ASG-01, AC-ASG-01…08, traceability); exact allocation mechanics documented as bounded refinements, not invented. Started **BA-04.1** with §18 minimal business data glossary, access/authority matrix, quality scenarios and **BA-CUST-02 guest vs account** as the next material policy decision. BA not yet complete.


- **v1.1 — 2026-11-29:** E-BA-010 / **BA-D-010** founder approved choice A in BA-03.8: self-service voluntary cancellation/rescheduling until strictly before original booked start, uniform across shops. Closed BA-BOOK-05; refined BR-SELF-06, §16 BR-SELF-07..10, acceptance scenarios AC-CUT-01..08 and T-SELF-08..11. Distinguishes booked-start cutoff from no-show grace or late service; remaining exceptions explicit. Preserves v1.0 history and continues with BA-BOOK-03.

- **v1.0 — 2026-11-29:** **E-BA-009 / BA-D-009** founder approved Customer Self-Service + Owner/Operator Fallback for secure voluntary cancellation/rescheduling of own booking, regardless of online/in-branch booking origin. Closed BA-BOOK-04 (actor/channel), added §15, FLOW-03/04, BR-SELF-01..06, FR-SELF-01..02, T-SELF-01..08, and BA-BOOK-05 cutoff as the next policy decision. Preserved full v0.9 history and explicitly left secure access mechanism, fees, timings and other detailed policy rules undecided.

- **v0.9 — 2026-11-29:** E-BA-008 / **BA-D-008**: founder approved authorized correction of false automatic No-Shows. Closed BA-ARRIVE-02, aligned BA-D-006/007 with no-displacement and customer-consent safeguards; added §14, BR-REC-01..05, FR-REC-01, QR-REC-01 and T-REC-01..06. Ordinary voluntary cancellation/rescheduling rights and cutoffs remain OPEN.


- **v0.8 — 2026-11-28:** E-BA-007 / BA-D-007: founder explicitly chose **B (owner / authorized branch operator-only one-action arrival check-in)** over self check-in. Updated BA-ARRIVE-01 to DECIDED; reconciled operator check-in with BA-D-006 automatic no-show and BA-D-005 progress-only overrun. Added §13, BR-ARR-01..04, eligibility decision table, T-ARR/T-NS scenarios, and BA-ARRIVE-02 missing-check-in recovery gap; no unapproved grace defaults, check-in windows, correction permissions or booking override invented.


- **v0.7 — 2026-11-28:** E-BA-006 / BA-D-006: founder approved owner-configurable grace and automatic no-show cancellation after missed arrival as MVP direction to avoid frequent manual cancellations. Highlighted BA-ARRIVE-01 as a critical dependency: **arrived != service started**; keep on-time customers waiting through barber overruns, preserve BA-D-005, and define a low-friction trustworthy check-in path before implementing. Added BR-NS-01..06 and scenarios C1..C5; no grace duration, check-in design or customer penalties invented.

- **v0.6 — 2026-11-27:** E-BA-005 / BA-D-005: approved **Live Progress only** for ordinary barber overruns; keep agreed booked times, no automatic cascades, no routine manual changes or mandatory delay-contact workflow. Superseded §10.5 recommendation and updated BR-TIME-02 / BA-BOOK-01; late/no-show treatment next.

- **v0.1 — 2026-11-27:** BA kickoff from Discovery Final Handoff v1.0, Discovery Working Record v1.5 and Business Analysis Skill v1.0.0. Context, source index, stakeholder/authority map, scope, booking invariants, BA plan and BA-AUTH-01 assembled. No business-policy approval or pilot result claimed.
- **v0.2 — 2026-11-27:** Founder approved choice A / BA-D-001: owner-only price/service/base-hours policy; branch-scoped operators manage bookings. BA-02.1 online vs in-branch future-state process flows, shared constraints, exceptions, initial lifecycle and test examples drafted. BA-BOOK-02 remained open.
- **v0.3 — 2026-11-27:** Founder explicitly approved BA-D-002 / Choice C for any-barber allocation (online automatic; in-branch authorized operator manual or automatic). Updated stakeholder responsibility, workflow steps, business rules, exceptions, test cases, and candidate requirements; documented basic change/cancel flows. Auto-selection tie-break and scheduling duration rules remain open for BA-03.
- **v0.4 — 2026-11-27:** Founder approved BA-D-003 / BR-TIME-01: owner-set expected duration per service, common across barbers; per-barber duration customisation not needed for MVP. Differentiated scheduled times from actual progression; introduced BA-VIS-01 as open live-progress candidate, privacy/operational dependencies, relevant tests and decision point. No approval implied for real-time counter or ETA.
- **v0.5 — 2026-11-27:** E-BA-004: founder considers start/finish updates feasible through reception or barber handoff windows; approved BA-D-004 as MVP direction for low-friction manual service status and limited customer progress visibility. Preserved no exact ETA/countdown, no implied mandatory barber login, no disclosure of other customers, and pending operational validation. Proposed (not approved) explicit overrun warning without automatic time-shifting for BA-03.3.

## 24. BA-05.2 — Fresh Email OTP for online guest re-access (2026-11-29)

### 24.1 Founder approval and decision provenance

**`E-BA-016` — FOUNDER-APPROVED PRODUCT POLICY:** When presented with the two options for repeat secure access to an existing **online-originated** booking, the founder explicitly agreed to **Option A — Fresh Email OTP** and asked to continue Business Analysis. The approval concerns the **business authentication approach**; it does not approve a particular email vendor, code length/expiry, attempt limit, browser session implementation or account system.

**`BA-D-016` — APPROVED, closes `BA05-Q01`:** To open a **new** management session for an online-originated guest reservation, the platform sends a **fresh verification code to the email address already verified for that reservation**. After successful verification, the customer gains **time-limited, reservation-scoped** ability to inspect permitted personal progress and, if still eligible, cancel or reschedule the booking under `BA-D-009/010/015`. No customer account is required. Each **new management session** requires new verification; an accepted code is not a perpetual credential. Earlier email OTP at initial booking confirmation does not grant indefinite access.

**Boundary preserved:** An in-branch-originated booking, including one with an optional email provided to staff, does **not** gain independent customer self-management, QR/private handoff or independent remote progress as part of first MVP (`BA-D-015`). An owner/authorized branch operator handles requests for that booking within ordinary eligibility and branch-scope rules. This decision neither changes those rules nor adds SMS/WhatsApp.

### 24.2 Updated access policy and candidate requirements

| Reference | Requirement / business rule | Status | Notes / trace |
|---|---|---|---|
| `FR-ACCESS-01` (amend existing) | An online guest with an already-confirmed booking can initiate a **new booking-specific management session**; access is granted only after a **fresh email OTP sent to the booking's previously verified email address** has been accepted. Access remains limited to this reservation and expires; no mandatory account. | **POLICY APPROVED; specification DRAFT** | `BA-D-009/010/012/014/015/016`; `AC-BA5-16/19/21…27` |
| `BR-ACC-01` | A booking reference, name or phone alone does not prove authorization. Request initiation must not disclose booking/customer existence or private details to unrelated users. | **DERIVED SAFEGUARD** | `QR-SEC-01`, `BA-D-012/016` |
| `BR-ACC-02` | A management OTP is sent **only** to the existing verified online reservation email; the requester cannot redirect it by typing a different email. | **DERIVED SAFEGUARD** | Prevents account/booking takeover; email change/recovery policy remains separate |
| `BR-ACC-03` | The fresh OTP is single-use, bound to its intended verification purpose and booking/request, and subject to expiration, throttling, and retry/attempt safeguards. | **REQUIRED SECURITY OUTCOME / design parameters TBD** | No numeric timeout, digit count or vendor is approved in BA |
| `BR-ACC-04` | A verified management session is booking-specific and time-bounded; authorization and booking-state eligibility are checked again **when an action is committed**. | **POLICY APPROVED + DERIVED SAFEGUARD** | Checking an OTP does not guarantee the booking is still eligible or a new slot remains free |
| `BR-ACC-05` | Cancellation/rescheduling is self-service only while the online booking remains eligible and current time is **strictly before** its scheduled start. Changing slots must not alter the original booking if confirmation fails. | **PREVIOUSLY APPROVED, RECONFIRMED** | `BA-D-010`, `FR-CUS-01`, `AC-BA5-16/17` |
| `BR-ACC-06` | When email delivery or OTP validation is unavailable, no unverified booking management or unauthorized override is permitted; show a recoverable outcome and provide an appropriately verified operator assistance path. | **DERIVED SAFEGUARD / implementation TBD** | Do not claim an email service has already been tested |
| `BR-ACC-07` | The system does not disclose another customer's identity through progress, and a verified OTP for Booking A cannot access Booking B or a different tenant. | **REQUIRED BOUNDARY** | `QR-PRIV-01`, `QR-SEC-01`, `BA-D-015/016` |
| `FR-CUS-01` (existing) | Customer self-service cancel/reschedule remains **online-originated only**, before scheduled start and after booking-specific verification. | **UNCHANGED** | No in-branch private self-service expansion |
| `FR-CUS-02` (existing) | In-branch customer private link/QR and independent management/progress | **DEFERRED** | `BA-D-015` still controls |

**Clarification:** Verification-code delivery for **initial online booking confirmation** (`FR-OTP-01`) and **returning to manage an already confirmed booking** (`FR-ACCESS-01`) are distinct business actions. They may reuse an underlying email-verification capability later, but BA does not prescribe implementation architecture.

### 24.3 Flow — repeat access for an online reservation (business level)

1. Guest requests to manage **an existing online-originated reservation** using a non-authoritative lookup/request method; private booking data remains hidden pending verification.
2. Platform resolves the intended verified reservation **without disclosing its existence to unauthorized requesters**, and sends a **fresh OTP to that reservation's previously verified email** if allowed by throttling and eligibility.
3. Guest supplies the code. Incorrect, expired, reused or over-attempted submissions fail securely without creating a privileged management session.
4. On valid verification, guest receives limited access to **their individual reservation**, including permitted current/last-reported progress and eligible cancellation or rescheduling.
5. At the moment of cancellation or rescheduling the system rechecks authority, current booking state, the **scheduled-start cutoff** and, for rescheduling, availability. A failed change does **not** destroy or silently replace the original reservation.
6. New management sessions require fresh OTP. When verified access expires, private data/actions are again gated; users can retry safely subject to abuse controls. A customer who loses email access does not automatically gain access via phone number alone; staff-assisted recovery requires a documented verification process.

**Not approved by this decision:** free/paid provider selection, a password-based customer portal, universal magic links, phone OTP, sending codes to newly asserted email addresses, or private in-branch guest access.

### 24.4 New acceptance scenarios — appended to BA-05.1 catalog

| ID | Given | When | Expected result |
|---|---|---|---|
| `AC-BA5-21` | Online booking confirmed with a verified email | Guest starts a **new** management session and verifies a fresh OTP received at that email | Reservation-scoped, expiring access granted without creating an account. |
| `AC-BA5-22` | Requester knows another guest's mobile and booking reference | Requester tries to view booking or supply their own email to receive the code | No private booking data; code cannot be redirected to requester-controlled email. |
| `AC-BA5-23` | An OTP has expired, already been used or is incorrect | Guest attempts to verify it | No new management session; clear safe failure and throttling/limits apply. |
| `AC-BA5-24` | Valid OTP used to open management session | Guest attempts action after scheduled start or after booking became canceled/no-show | Self-service cancellation/reschedule denied, existing record remains consistent. |
| `AC-BA5-25` | Guest has valid access to Booking A | Guest attempts direct access/mutation of Booking B, another barber's customer or another tenant | Access denied without disclosing other customer's identity or data. |
| `AC-BA5-26` | Online guest has verified a valid new management session | Guest tries to change booking, but proposed slot gets taken concurrently | Original confirmed reservation remains intact and clear conflict/alternatives appear. |
| `AC-BA5-27` | Email transport is unavailable | Returning guest requests a fresh OTP | No unauthorized fallback or falsely successful authentication; clear retry or secure operator-assistance option. |
| `AC-BA5-28` | In-branch-originated booking includes an optional email | Customer requests direct online management of that booking | The email's presence does **not** confer self-service rights; authorized shop staff remains the supported MVP route. |

All acceptance scenarios remain **proposed specifications**, not executed tests. Precise OTP expiration, rate controls, session policies and email transport constraints require System Design/security validation, while the business authorization semantics above are now approved.

### 24.5 Interim requirements verification and handoff boundary

**Reviewed for contradictions:** `BA-D-016` resolves `BA05-Q01` while preserving initial-confirmation OTP, `BA-D-015`'s in-branch deferral, `BA-D-010` cancellation cutoff, `BA-D-007` staff-only arrival check-in and all tenant/branch scopes. The decision **does not** require a second verified phone factor. **No performance claims, test pass results or verified pilot outcomes are implied.**

**Open policy items before final BA baseline** (carried from §23.6, now priority order):

1. **`BA05-Q02` — Schedule eligibility scope:** define which time windows are bookable (business/branch hours, barber availability/exceptions) and whether one booking may combine services. Select only necessary schedule granularity; no arbitrary slot size/buffers in BA.
2. **`BA05-Q03` — Auto-No-Show expiry boundary:** lock the policy for exactly-at-deadline check-in vs expiry and concurrent updates, and resolve reasonable owner grace-setting scope; keep false-No-Show correction, no-displacement and in-service protection.
3. **`BA05-Q04` — After-start staff changes:** choose whether staff may make exceptional cancel/reschedule decisions after booked start, rather than silently letting administrative access override normal cutoff.
4. **`BA05-Q05` — Price-at-booking and minimum data/commercial essentials:** agreed price preservation, minimum personal data, manual subscription activation/expiry, and privacy/retention ownership; separate critical release items from later pilot optimizations.
5. **Operational readiness, not assumption:** practical sending of email OTP, branch operator check-in discipline, grace expiry correctness, no double booking and isolated tenant access must all be verified before any actual pilot launch.

**BA stage status:** BA-05.2 access decision **CLOSED**; BA requirements remain **DRAFT/NOT BASELINED**. No approval to proceed straight to implementation; BA-06 System Design handoff follows final stakeholder decisions and requirements/acceptance review. Do not let technical designers invent unapproved business-policy defaults.

---

### Change log — v1.8

- **v1.8 — 2026-11-29:** `E-BA-016` founder approved **Option A / Fresh Email OTP** for each new management session for **online-originated** guest bookings. `BA-D-016` closed `BA05-Q01`, amended `FR-ACCESS-01`, added `BR-ACC-01…07` and acceptance scenarios `AC-BA5-21…28`, preserved `BA-D-015` in-branch self-management deferral and core booking policies. Outlined high-priority remaining BA rule gaps without claiming a signed baseline or live tests.


---

## 25. BA-05.3 — One service per appointment, including preconfigured composite services (2026-11-29)

### 25.1 Source, founder decision, and reason

**E-BA-017 — FOUNDER EXPLICIT APPROVAL:** Founder accepted **Option A** from the BA-05.3 question: **one service per booking**, while allowing the business owner to define **ready-made composite services**, such as `Haircut + Beard`, and requested that BA continue and the document be updated. This is a founder **product/business policy decision**, not pilot evidence that composite services have been used or that their prices/durations have been validated.

**BA-D-017 — APPROVED / MVP:**

1. One confirmed appointment refers to **exactly one** currently bookable service choice from the tenant's appropriate branch catalog.
2. An owner may define an ordinary service or a preconfigured **composite service** (e.g., `Haircut + Beard`) as a **single bookable offering** with its **own** advertised price and **own** owner-configured standard duration under `BA-D-001` and `BA-D-003`.
3. The customer cannot assemble an arbitrary cart of separate services within one appointment in the MVP. If the intended combination is not offered as a configured composite, there is **no automatic multi-service bundle**; staff may explain the available offering or separately book services only where the separately chosen appointments are individually eligible under ordinary rules (not an approved automated bundling experience).
4. The barber for this one selected service must be suitable/authorized to provide it, belong to the requested branch, and be available for the complete standard duration. Named-barber selection remains binding; any-barber automation continues to use owner-approved Fair Rotation **among eligible available barbers** (`BA-D-002/011`).
5. A composite's duration and price are **explicitly configured** by the owner; BA does not infer that either equals the arithmetic sum of its component offerings. A composite booking consumes **one continuous service interval** in the existing calendar, subject to schedule validity and collision checks.
6. Whether later changes to the published service price or duration affect an already confirmed reservation is **not** resolved by this decision. Preserve the policy question `BA05-Q05` for review; do not silently rewrite agreed booking terms. No data model or internal packaging schema is mandated at BA stage.

**Business rationale:** keep online and in-branch booking, interval checking, and price presentation simple while still offering popular combined haircut/beard packages. This is deliberately a **scope reduction**, not a new cart/bundle subsystem.

**Status impact:** the *service-combination* part of `BA05-Q02` is **CLOSED**. Remaining time/schedule eligibility policy (branch hours, barber shifts/absence, available start granularity, optional breaks) stays **OPEN for owner decision** before final baseline. Previous undecided wording in §§23–24 is historical and superseded by this section only for service selection.

### 25.2 Business rules and requirement deltas (DRAFT requirement wording; governing policy approved)

| ID | Rule / requirement | Status | Trace / notes |
|---|---|---|---|
| **BR-SVC-01** | One appointment selects one and only one published, currently eligible service choice. | **POLICY APPROVED** | `BA-D-017`, `FR-BKG-01/02` |
| **BR-SVC-02** | A predefined combination is offered as **one** service with owner-defined price and duration, rather than a customer-built set of separate services. | **POLICY APPROVED** | `BA-D-001/003/017` |
| **BR-SVC-03** | A booking for a composite consumes one uninterrupted interval equal to that composite's configured duration; no automatic price or duration summation from underlying offerings is implied. | **POLICY APPROVED / DERIVED** | `FR-SCH-01`, `BA-D-003/017` |
| **BR-SVC-04** | Only a barber eligible to provide the selected service may be assigned; availability must cover the entire required interval. | **REQUIRED, existing-policy clarification** | `BA-D-002/011`, `FR-BKG-04` |
| **BR-SVC-05** | The same single-service rule applies to the online booking channel and staff-assisted in-branch channel. | **POLICY APPROVED** | `PD-D-008`, `BA-D-017` |
| **BR-SVC-06** | Customer-built carts of several services, dynamic composite generation, and composite-component-specific stages are **not** MVP booking capabilities. | **DEFERRED / explicitly out of scope** | Avoid scope creep |
| **FR-SVC-01 / MUST candidate** | The owner can define a bookable ordinary or composite service, each with an owner-set display name, advertised price, and standard duration that applies across eligible barbers. | **DRAFT, DECISION-BACKED** | `BN-02`, `FR-CAT-01`, `BA-D-001/003/017` |
| **FR-SVC-02 / MUST candidate** | Both booking channels shall accept one currently bookable service choice per appointment and enforce its duration and staff eligibility when offering and confirming availability. | **DRAFT, DECISION-BACKED** | `FR-BKG-01/02/03/04`, `FR-SCH-01`, `BA-D-017` |

**Scope note:** Existing base service duration is **one duration for the offering**, not custom per barber. The new `FR-SVC` entries clarify existing `FR-CAT-01`, `FR-BKG-01/02`, and `FR-SCH-01`; they do not create a separate service-management product or add another user role.

### 25.3 Acceptance scenarios — additions to BA-05 catalog

| ID | Given | When | Expected outcome |
|---|---|---|---|
| **AC-BA5-29** | Owner has published `Haircut` and `Beard Trim` separately | Guest starts a normal reservation | Guest selects **one** offering for that reservation; no multi-service cart appears. |
| **AC-BA5-30** | Owner has published a `Haircut + Beard` composite with explicit price and standard duration | Guest selects that composite | It behaves as **one** service reservation; the configured composite price/duration are shown before confirmation. |
| **AC-BA5-31** | Composite duration exceeds the available contiguous interval for the selected barber | Guest tries to confirm the composite | Slot is rejected/not offered; the booking cannot be confirmed by considering only the duration of a component service. |
| **AC-BA5-32** | Barber A is available but not eligible for the composite, and Barber B is eligible and available | Online guest selects Any Barber for that composite | Automatic assignment excludes A and considers only eligible available candidates according to Fair Rotation. |
| **AC-BA5-33** | Guest specifically requests an ineligible barber for a composite | Guest attempts confirmation | System does not silently assign another barber or confirm an invalid reservation; presents suitable alternatives needing customer choice. |
| **AC-BA5-34** | Authorized branch operator assists an in-branch guest with a composite | Operator creates an appointment | Exactly one selected composite is recorded in the **same** shared booking calendar under ordinary conflict rules. |
| **AC-BA5-35** | A composite is inactive/not published in the relevant booking context | Online guest attempts to select it | New booking cannot confirm for that unpublished/unavailable choice; historical bookings remain an independent integrity question, not deleted. |
| **AC-BA5-36** | Two booking requests target overlapping intervals for the same barber, one choosing a composite | Both attempt final confirmation | At most one incompatible booking is confirmed; composite service is not exempt from `AC-BA5-08` concurrency protection. |

**Examples are illustrative:** service names `Haircut`, `Beard Trim` and `Haircut + Beard` and all prices/durations, if shown elsewhere, are examples; the actual pilot's configured catalog is authoritative. These are **written acceptance criteria, not executed tests**.

### 25.4 Schedule eligibility: the next material business-policy boundary

The service-combination decision lets BA specify **what interval** a booking needs, but not yet every rule for **which intervals can be offered**. A sound minimal business rule is that an eligible reservation must be inside applicable **branch operating hours**, when its **selected barber is actually available**, and must not overlap another incompatible commitment. This is a **requirement candidate** under `FR-SCH-01`, not consent to invent a complete roster, breaks, vacations, or calendar-exception UI.

**BA05-Q02-REM — OPEN (owner decision):** For the first MVP, should each barber have an owner-managed **individual recurring working schedule and unavailable days** within branch hours, or should all barbers inherit branch hours, with the owner/operator recording limited ad-hoc unavailability when necessary? This matters because a barber may be off even while their branch is open. Avoid inventing fixed booking slot increments and buffer values until a business policy or pilot requirement supports them.

**Other existing OPEN items remain visible:**

- `BA05-Q03` — exactly-at-grace-boundary arrival check-in versus automated expiry ordering, and owner grace-setting application scope; protection of `Checked In`, `In Service`, `Completed` remains a necessary invariant.
- `BA05-Q04` — whether authorized staff may carry out exceptional after-start cancellation/rescheduling; no implied override exists yet.
- `BA05-Q05` — treatment of the booked price/duration when published settings change; minimal customer-identifying data; subscription activation/expiry; privacy and data retention ownership. Prioritize release-blocking outcomes, not feature additions.
- **Pilot validation gate:** email OTP delivery, staff check-in discipline, automatic no-show correctness, no double booking, cross-tenant isolation, and actual operator usability have not been observed/tested live.

**Baseline state:** BA-05 requirements remain **DRAFT / NOT APPROVED AS A BASELINE**. `BA-D-017` authorizes the service-selection policy only; it does not approve architectural design, frontend specification, software implementation, or a broader MVP scope.

### Change log — v1.9

- **2026-11-29:** `E-BA-017` founder approval of Option A: **one owner-defined bookable service per appointment; composite services preconfigured as single catalog choices**. Recorded `BA-D-017`; clarified `FR-SVC-01/02`, `BR-SVC-01…06`, and `AC-BA5-29…36`; closed the service-combination dimension of `BA05-Q02`, retained unresolved time/eligibility details, and preserved all prior `BA-D-001…016` decisions and `BA-D-015` in-branch guest self-management deferral. No baseline approval or implementation readiness claimed.


---

## 26. BA-05.4 — Branch hours and barber availability policy (2026-12-01)

### 26.1 Elicitation, scope and approval

**Evidence `E-BA-018` — FOUNDER APPROVAL (2026-12-01).** The founder explicitly agreed with the proposed MVP approach: use **branch opening hours as the default for every barber**, while permitting the business owner to define a **different working schedule or specific periods/days of unavailability for an individual barber when needed**. The founder's agreement establishes the product policy, not actual observed opening hours, workforce calendars, or operator usability for the prospective pilot shops.

**Decision `BA-D-018` — APPROVED / MVP:**

1. Each branch has business-owner-controlled opening hours. An eligible appointment must fit wholly within the branch's applicable open interval.
2. A barber assigned to that branch **inherits the branch's opening hours by default** for scheduling purposes. Owners are not required to fill out a separate work roster for every barber when the default applies.
3. The owner can, as needed, set a **different barber-specific availability schedule** (within the branch's open hours) and declare **individual unavailability**, such as a day off or a blocked period. A barber's effective availability is always constrained by the branch's opening hours.
4. A booking must fit **fully** within the intersection of branch hours, the particular barber's effective availability, the one chosen service's owner-configured standard duration, and existing non-overlapping appointment commitments; both online and assisted in-branch bookings use this same test.
5. Named-barber preferences must be honored. **Fair Rotation** for `Any Available Barber` includes only service-eligible barbers with sufficient actual availability and does not prefer a barred or unavailable barber to satisfy rotation.
6. **Owner authority only** for published branch hours, barber schedule policy and individual unavailability settings, consistent with `BA-D-001`. A branch operator remains authorized to manage assigned-branch bookings, check-in and service progress within existing policies, but has **no newly implied authority** to change working hours or barber availability configuration.
7. **Not in MVP:** payroll, attendance tracking, auto-generated shifts, HR leave approval, employee time clock, and complex workforce scheduling. A schedule exception is for booking eligibility, not proof of actual attendance.
8. **Existing confirmed appointments are not automatically canceled or moved when the owner changes hours or barber availability.** The treatment of any newly created schedule conflicts requires a specific business policy before signoff; do not silently remove or rewrite prior customer commitments. This preserves the existing `BA05-Q05` dependency rather than approving a new unilateral scheduling rule.

**Example (illustrative only):** Branch open 10:00–00:00; Barber A inherits branch hours; Barber B has an owner-defined later start; Barber C is unavailable today. The booking system must not offer Barber B outside their defined window or Barber C while unavailable. No real shop hours were measured or approved by this example.

**Clarification on staff update:** The founder's earlier experience that a barber can report service progress between customers does **not** authorize every barber to edit branch hours, personal availability, service prices or business settings. No mandatory individual barber login has been added.

### 26.2 Rules and requirements — policy vs draft specification

| ID | Requirement / rule | Status | Trace / rationale |
|---|---|---|---|
| **BR-AVL-01** | Default barber schedule inherits his assigned branch's active opening hours, unless the owner defines an applicable barber-specific schedule. | **APPROVED policy** | `BA-D-018`, `BN-01/05` |
| **BR-AVL-02** | Owner may restrict a barber's bookable availability with individual working windows and unavailable dates/periods; effective availability remains within branch open hours. | **APPROVED policy** | `BA-D-001/018` |
| **BR-AVL-03** | Offered and confirmed appointment intervals must be fully contained in effective availability and long enough for the selected standard service duration, without conflict. | **APPROVED / derived safeguard** | `BA-D-003/017/018`, `FR-SCH-01` |
| **BR-AVL-04** | Auto-assignment uses only qualifying available barbers and respects named choice and Fair Rotation. | **APPROVED / derived** | `BA-D-002/011/018` |
| **BR-AVL-05** | Only authorized owner can edit branch hours or barber availability configuration. Operator has booking authority only within assigned branch. | **APPROVED authority** | `BA-D-001/018`, `QR-SEC-01` |
| **BR-AVL-06** | Shift planning, payroll, time clock and automated employee rota optimization are out of MVP. | **DEFERRED** | `BA-D-018` scope control |
| **FR-AVL-01 / MUST candidate** | Owner can configure branch hours, inherit them by default for each assigned barber, and define relevant barber-specific availability exceptions when needed. | **DRAFT; decision-backed** | `BR-AVL-01/02`, `FR-SCH-01` |
| **FR-AVL-02 / MUST candidate** | Both booking channels and rescheduling validate the complete intended service interval against effective barber and branch availability and conflicting reservations. | **DRAFT; decision-backed** | `BR-AVL-03/04`, `FR-BKG-01…04`, `QR-CONS-01` |
| **FR-AVL-03 / MUST candidate** | Only owner-authorized operations can change opening hours or barber-availability settings; unsuccessful/unauthorized attempts have no side effects. | **DRAFT; decision-backed** | `BR-AVL-05`, `FR-AUTH-01` |

### 26.3 Acceptance scenarios — BA-05 additions

| ID | Given | When | Then |
|---|---|---|---|
| **AC-BA5-37** | Owner creates barber without a custom schedule under an open branch | Customer views the barber's free times | Slots use branch opening hours as default, subject to service duration and existing bookings. |
| **AC-BA5-38** | Branch opens 10:00 and a barber's owner-defined start is 16:00 | Online guest requests 11:00 for that barber | 11:00 is not offered/confirmed for that barber. |
| **AC-BA5-39** | Barber is marked unavailable for a particular date | Owner/operator or guest attempts to book that date | No new appointment for that barber is confirmed within the unavailable period. |
| **AC-BA5-40** | Branch closes at 20:00; an owner-defined service takes 45 minutes | Guest requests 19:30 on an otherwise free barber | Booking is rejected/not offered because the full service would extend past closing. |
| **AC-BA5-41** | A named barber is absent and another barber is available | Guest explicitly selected the absent barber | System does not silently assign the other barber; an alternative requires customer choice. |
| **AC-BA5-42** | Three barbers exist; only two are eligible and available for a requested service/time | Guest chooses Any Barber | Fair Rotation selects only from those two qualifying candidates. |
| **AC-BA5-43** | A branch operator can create/edit bookings but cannot manage hours | Operator tries changing branch hours or a barber's blocked periods | Change is denied without affecting future availability. |
| **AC-BA5-44** | Owner modifies barber availability that would overlap an existing confirmed appointment | Schedule-change action is attempted | Existing confirmed reservation is **not silently canceled, moved or deleted**; specific conflict-resolution and owner-facing consequence must be finalized before baseline acceptance. |

**Test status:** These eight scenarios are specifications, **not executed evidence**; the BA-05 working catalog now has **44 written acceptance scenarios** (`AC-BA5-01…44`). Scenario 44 contains a deliberately visible business-policy dependency and cannot be marked fully accepted until resolved.

### 26.4 Baseline implications and next decisions

- **Closed:** `BA05-Q02-REM` branch-hours inheritance versus optional barber-specific availability and absence (owner policy) by `BA-D-018`. `BA05-Q02` service combinations were closed earlier by `BA-D-017`.
- **Still OPEN, and not silently decided:** booking-start granularity, buffer periods, overnight schedule interpretation where relevant, and owner edits that would render existing confirmed bookings inconsistent. Do not invent fixed minute increments, minimum breaks, forced customer rescheduling, or an owner override for conflicts.
- **Next material rule `BA05-Q03`:** auto-No-Show versus arrival check-in at the exact grace deadline and if the two operations contend; owner-configured grace's scope (per business or per branch) also remains to be clarified. `Checked In` / `In Service` / `Completed` commitments must never be auto-expired as absent; false-No-Show recovery `BA-D-008` remains approved.
- **Other items retained:** `BA05-Q04` after-start administrative exceptions, `BA05-Q05` customer-agreed booking terms when prices, duration or schedule change, minimum private customer data/retention and simple platform-subscription activation. These remain visible, prioritized for baseline/pilot relevance.
- **Release gate:** Requirements **remain draft**, pending necessary policy signoff, explicit requirements review and delivery readiness; this is not permission to begin System Design or implementation.

### Traceability addition

`E-BA-018` → `BN-01 / BN-05` → `BA-D-018` → `BR-AVL-01…06` → `FR-AVL-01…03` + `FR-SCH-01` → `AC-BA5-37…44` → future System Design/QA work.

### Change log — v2.0

- **2026-12-01:** Founder agreed with branch-hours-as-default and optional owner-controlled barber-specific hours/unavailability for MVP. Approved `BA-D-018`; added `E-BA-018`, six availability business rules, three draft functional requirements, and eight written acceptance scenarios. Closed the barber schedule-inheritance element of `BA05-Q02` without committing to shift management or changing prior appointments. Retained `BA05-Q03/04/05` as visible open matters and prior Guest Booking/OTP/in-branch access decisions without alteration. No baseline signoff is claimed.


---

## 27. BA-05.5 — Business-wide No-Show grace and baseline preparation (2026-12-01)

### 27.1 Source, explicit decision and status

**Evidence `E-BA-019` — FOUNDER EXPLICIT APPROVAL (2026-12-01):** The founder selected **Choice A**, a **single grace period configured by the business owner and applicable to all branches under the brand**. The founder also requested review of No-Show and preparation of a Requirements Baseline. This consent does **not** separately approve unasked-for exact boundary ordering, default minutes, permitted range, fees, or technical scheduling behavior.

**`BA-D-019` — APPROVED PRODUCT POLICY:**
1. Each tenant/brand has **one** owner-configured late-arrival grace-period setting used for all of its branches; it is not branch-specific in the MVP.
2. Branch operators may use/view the applicable period for booking operations but **cannot edit it**, consistent with `BA-D-001`.
3. The shared setting applies to **online-originated and in-branch-originated** appointments equally and uses the **scheduled appointment start** as its basis; neither booking source nor delayed service progress changes it.
4. An eligible unarrived booking becomes **No-Show automatically after** the applicable grace period, without requiring repetitive manual cancellation. Checked-in or already started/completed appointments must not be marked absent by this automation, and erroneous outcomes remain recoverable under `BA-D-008`.
5. Neither a fixed grace duration nor a setting range has been agreed; do not fill one in merely to make the requirement appear ready for deployment.

**Supersession notice:** Earlier discussions/sections in this working record that treated the owner grace scope as per-business-vs-per-branch OPEN are historical. `BA-D-019` resolves **scope only**; it does not resolve `BA05-Q03-BOUNDARY`.

### 27.2 No-Show policy and requirement delta

| ID | Business wording | Status / evidence | Requirement/test implications |
|---|---|---|---|
| `BR-NS-07` | The business owner maintains one effective late-arrival grace period per tenant; every branch and booking channel uses it, and no branch operator may override it. | **APPROVED** (`BA-D-019`, `BA-D-001`) | `FR-NS-01` candidate; `AC-BA5-45…47`. |
| `BR-NS-08` | A booking with duly recorded `Checked In`, `In Service`, or `Completed` status is not eligible for an automatic No-Show, regardless of ordinary barber delay. | **DERIVED SAFEGUARD**, consistent with approved `BA-D-005/006/007` | `FR-OPS-02`, `AC-BA5-48/49`. |
| `BR-NS-09` | **Proposed boundary:** operator check-in recorded at or before the exact grace deadline counts as timely; automatic No-Show is eligible only strictly after the deadline and only if the booking remains unarrived and unstarted when the state change commits. | **PROPOSED / NOT APPROVED**; `BA05-Q03-BOUNDARY` | `AC-BA5-50…52` are conditional until approved. Do not implement as settled policy. |
| `FR-NS-01 / MUST candidate` | Owner can set one business-wide grace period; the platform evaluates all branches' eligible reservations against that single value and prevents branch operator modifications. | **DRAFT, DECISION-BACKED** | `BR-NS-07`; `AC-BA5-45…47`. |
| `FR-OPS-02` | Refine existing requirement to reference the **business-wide** configured grace deadline, protecting any recorded arrival/started/completed service and preserving no-show history. | **DRAFT amendment to existing ID** | `BR-NS-01…09`, `AC-BA5-12/13/45…52`; boundary clause still conditional. |

### 27.3 No-Show review — current decision table

| Recorded operational state at evaluation | Grace | Eligible for automatic No-Show? | Evidence/qualification |
|---|---|---|---|
| `Confirmed`, no check-in/start, before grace deadline | Not passed | **No** | Approved direction. |
| `Checked In`, service may be delayed | Any | **No** | Approved protection; an arrived guest may wait. |
| `In Service` or `Completed`, check-in accidentally missing | Any | **No** | Essential safeguard; prevent obviously contradictory No-Show. |
| `Confirmed`, no recorded arrival/start, beyond grace deadline | Passed | **Yes**, conditional on authoritative latest state | Approved direction; safe transition/transaction still must be specified. |
| Check-in exactly at computed deadline | Exact boundary | **PROPOSED: accept check-in** | `BA05-Q03-BOUNDARY` awaits founder signoff. |
| Check-in and background No-Show contend | Concurrent | **One consistent result only**; cannot both win | Necessary correctness invariant; exact business precedence/serialization remains open. |
| Auto No-Show was wrong; original slot still feasible | Previously expired | Staff may restore with recorded reason | `BA-D-008` approved; revalidate availability. |
| Auto No-Show was wrong; original slot already committed to another client | Previously expired | No displacement; offer new available slot requiring customer's consent | `BA-D-008` approved. |

**Do not infer physical absence from missing check-in.** Operationally, lack of a recorded check-in can be a staff omission. A fully automated policy is only as good as timely arrival recording. Real pilot operating guidance must make the check-in action obvious and establish a clear correction path.

**Proposed rule requiring founder approval (smallest next decision):** Accept a valid operator check-in **up to and including** the grace deadline, and attempt auto No-Show only **after** that deadline. Simultaneous edits are resolved against the latest authoritative booking state atomically; a late check-in cannot silently overwrite an already committed No-Show but may invoke authorized false-No-Show correction. This is an *analysis proposal*, not a user-approved exact-time policy or implementation algorithm. No assumption is made about a particular database/queue/scheduler.

### 27.4 Additional BA-05 acceptance scenarios (specifications; not run)

| Test ID | Given | When | Then | Status |
|---|---|---|---|---|
| `AC-BA5-45` | Business with two branches, grace period configured by its owner | Unarrived bookings reach their respective grace deadlines | Both branches use the **same business-wide configured period**. | **DECISION-BACKED draft** |
| `AC-BA5-46` | Branch operator is entitled to manage appointments for Branch A | Operator tries to alter the late-arrival grace period | Change is denied; tenant-wide setting is unchanged. | **DECISION-BACKED draft** |
| `AC-BA5-47` | Tenant X and Tenant Y have independent grace values | Bookings in each reach expiry | Each uses its own business setting; neither sees or changes the other's policy. | **DECISION-BACKED draft** |
| `AC-BA5-48` | Customer has been checked in, but barber runs past the grace deadline | Auto No-Show runs | Booking remains arrived/active; it is not automatically canceled or shifted. | **REQUIRED safeguard** |
| `AC-BA5-49` | Service has already started, but check-in event was omitted | Auto No-Show runs after grace | Active service is not reclassified as a missed appointment. | **REQUIRED safeguard** |
| `AC-BA5-50` | Operator check-in is committed at the exact computed grace deadline | Auto No-Show evaluator runs | **PROPOSED:** timely check-in is retained and automated No-Show does not win. | **BLOCKED — boundary signoff** |
| `AC-BA5-51` | Unarrived `Confirmed` booking, deadline just passed, no service started | Eligible automatic expiry is processed | **PROPOSED:** booking becomes `No-Show` once, with recorded cause, releasing only genuinely future bookable availability. | **PARTLY DECISION-BACKED; exact-boundary signoff needed** |
| `AC-BA5-52` | Check-in and No-Show processing overlap, or staff reports false No-Show after another appointment was confirmed | Both actions are attempted | Exactly one coherent booking disposition; no double booking, history preserved, correction cannot displace later commitment. | **REQUIRED correctness; boundary precedence pending** |

**Catalog count:** prior `AC-BA5-01…44` plus these eight = **52 written acceptance scenarios**, of which 50–52 contain explicit conditional or unresolved details. None are executed test evidence.

### 27.5 Requirements Baseline Candidate — preparation, not signoff

The separate companion artifact **`Barber_System_Requirements_Baseline_Candidate_v0.1.md`** is the review snapshot for `BA-05` and the input to future `BA-06` readiness assessment. It:
- carries forward `BQR-01…05`, the current consolidated functional catalog and subsequent requirement deltas (`FR-SVC-01…02`, `FR-AVL-01…03`, `FR-NS-01`, confirmed `FR-ACCESS-01` decision);
- clearly excludes `FR-CUS-02` (independent in-branch guest link/QR and self-management); preserves no customer account requirement, two booking channels, online OTP and tenant isolation;
- maintains `Must` **priority proposals**, with **DRAFT** specification status; approved policies are not the same as an approved requirements baseline;
- traces requirements to major approved decision IDs and corresponding acceptance scenarios;
- treats `BA05-Q03-BOUNDARY` (exact grace deadline), `BA05-Q04` (after-start staff exceptions), `BA05-Q05` (commercial/data/schedule conflict effects), and remaining slot details as explicitly unresolved, with owners and impact;
- records **baseline recommendation: HOLD formal approval** of the complete requirements package, while allowing further BA review/validation, because release-critical policy ambiguity remains.

**Required before BA-06 System Design handoff:** obtain necessary business-policy signoffs; run founder-led requirement review for internal contradictions; review a representative scenario with at least one prospective pilot operator when feasible; determine any requirements allowed to proceed as conditional vs blocked; then explicitly approve a versioned baseline. No build authorization is inferred from preparation.

### Change log — v2.1

- **2026-12-01:** Founder selected **Choice A**, one owner-configured grace period per business across all branches, and requested No-Show review and Requirements Baseline preparation. Recorded `E-BA-019` / **approved** `BA-D-019`; added `BR-NS-07/08`, proposed-but-unapproved `BR-NS-09`, draft `FR-NS-01`, and `AC-BA5-45…52`. Updated `FR-OPS-02` interpretation and explicit latest-status note without erasing historical policies. Prepared companion Requirements Baseline Candidate v0.1 **for review, not final approval**; retained all open decisions and strict MVP exclusions.

---

## 28. BA-05.6 — Exact No-Show Grace Boundary and Concurrent Check-in (2026-12-01)

### 28.1 Approval, authority, and supersession

**`E-BA-020` — FOUNDER APPROVAL:** In response to BA-05.6, the founder explicitly approved the analyst proposal that an operator check-in at the **exact** computed grace deadline is timely, and that automatic expiration is allowed only once the deadline has been exceeded, with safeguards against concurrent/contradictory updates. This is product-policy approval, **not** a passed implementation test or proof of operational performance.

**`BA-D-020` — APPROVED (closes `BA05-Q03-BOUNDARY`):**

1. Compute the applicable deadline from the booking's **scheduled start** plus the one **business-wide owner-set grace period** (`BA-D-019`). Actual barber delay and booking origin do not modify this deadline.
2. A valid arrival check-in **recorded by an authorized owner/operator on or before** the exact deadline is considered timely, including precisely at the boundary.
3. The automated No-Show transition is permitted only **after** the deadline, and only when the latest authoritative appointment state is eligible (still `Confirmed`, without arrival/service start). `Checked In`, `In Service`, and `Completed` appointments are protected.
4. A check-in and automatic expiry must **never both become the active outcome**. Any attempt to update a superseded state must be rejected or re-evaluated against the current committed state. Choosing the transactional/locking implementation is a System Design concern; correctness here is mandatory.
5. If No-Show was **already committed** before a late check-in attempt, the operator does **not** silently overwrite it. A truly present customer goes through the **approved false-No-Show correction** (`BA-D-008`): restore only when no conflicting commitment exists, otherwise seek customer consent for an alternative appointment without displacing another customer.
6. Recorded event timing, actor, and reason/history for any correction must support an auditable explanation of the result. A device clock or a backdated staff claim must not silently override an already committed result; exact timestamp infrastructure is deferred to System Design.

**Supersession:** §27.2 `BR-NS-09`, §27.3 and §27.4 `AC-BA5-50…52`, and the earlier document header were written when the boundary rule was merely *PROPOSED*. They remain historical records, but **this §28 is the current authoritative approved policy**. The review companion v0.2 reflects the new status. Neither this approval nor §27 grants signoff on the full Requirements Baseline.

### 28.2 Business-rule and requirement updates

| ID | Current wording | Status / source | Linked acceptance |
|---|---|---|---|
| `BR-NS-09` (revised) | An authorized recorded check-in **at or before** the deadline is on time; the auto-No-Show rule applies **strictly after** the deadline and only to still-unarrived, unstarted bookings. | **APPROVED** — `BA-D-020`, replaces §27 proposal | `AC-BA5-50/51` |
| `BR-NS-10` (new safeguard) | Concurrent check-in and auto-expiry cannot both succeed on the same active booking; a late check-in must not overwrite a completed No-Show, and correction follows `BA-D-008`. | **DECISION-BACKED** business invariant; mechanism TBD | `AC-BA5-52` |
| `FR-OPS-02` (refined) | Apply No-Show only strictly after the tenant-wide grace deadline, testing current eligible status; do not expire recorded arrivals or services. | **DRAFT REQUIREMENT; POLICY APPROVED** | `AC-BA5-12/13/48…52` |
| `QR-CONS-01` (refined) | Conflicting booking, check-in, auto-expiry and recovery attempts must end with one coherent disposition and no overlapping protected appointments. | **DRAFT QUALITY REQUIREMENT; MUST safeguard** | `AC-BA5-08/50…52` |

### 28.3 Revised acceptance scenarios (replace the provisional status of §27.4 rows 50–52)

| ID | Given | When | Expected outcome | Status |
|---|---|---|---|---|
| `AC-BA5-50` | Confirmed unarrived appointment, operator authorized, recorded check-in exactly at the computed grace deadline | Automated No-Show attempts evaluation after that deadline | Check-in is timely and persists; automated No-Show does not replace the arrived state | **DECISION-BACKED DRAFT; no test executed** |
| `AC-BA5-51` | Confirmed appointment has no recorded arrival or service start, and the grace deadline has **strictly passed** | Auto-expiry validates its latest state | Exactly one `No-Show` outcome is recorded, without violating other bookings or pretending already elapsed time is available | **DECISION-BACKED DRAFT; no test executed** |
| `AC-BA5-52` | Concurrent arrival/expiry requests, or a No-Show already committed before a claimed late arrival | Both actions try to affect the same booking | Exactly one coherent active state; no lost check-in, double booking, silent overwrite or displaced third-party booking; if already No-Show, use authorized correction with reason and revalidation | **DECISION-BACKED DRAFT; no test executed** |

**Time/ordering clarification:** Equal timestamps at the deadline are accepted **only for a valid check-in recorded as a timely action**. Late requests cannot masquerade as on-time merely because a prior device time was provided. No particular time source, storage engine or scheduler has been approved at BA level.

### 28.4 Updated baseline-readiness review

- **CLOSED:** `BA05-Q03-SCOPE` (`BA-D-019`) and `BA05-Q03-BOUNDARY` (`BA-D-020`). No-Show acceptance examples 50–52 now have an **approved policy basis**, but they remain **unexecuted specifications** and require engineering/QA verification later.
- **OPEN business decisions affecting final signoff:** `BA05-Q05-SCHEDULE` (changes to work hours with booked customers), `BA05-Q05-PRICE` (accepted price when catalog changes), `BA05-Q04` (staff actions after booking start), `BA05-Q02-START` (slot increment/buffers), and `BA05-Q05-COMMERCIAL` (subscription expiry behavior). `BA05-Q05-DATA` needs privacy/retention ownership before production use. The interested pilot is not yet a committed operational validation (`BA-PILOT-01`).
- **Next highest-impact policy to decide:** `BA05-Q05-SCHEDULE`. Recommended question: when an owner changes barber hours or adds an absence that overlaps a **confirmed future reservation**, should the change be refused for those commitments unless they are separately and explicitly resolved? No silent cancellation, shifting or overwriting is acceptable; a specific owner-approved rule is required.
- **Gate:** **REQUIREMENTS BASELINE CANDIDATE**, not approved. Proceed with targeted BA decisions; do **not** infer permission for System Design signoff or implementation. See `Barber_System_Requirements_Baseline_Candidate_v0.2.md`.

### Change log — v2.2

- **2026-12-01:** Founder approved BA-05.6 exact grace boundary (`E-BA-020`, `BA-D-020`). Promoted `BR-NS-09` to **APPROVED**, added `BR-NS-10`, refined `FR-OPS-02`, `QR-CONS-01` and `AC-BA5-50…52`, closed `BA05-Q03-BOUNDARY`, and prepared Requirements Baseline Candidate v0.2 while retaining outstanding blockers and all previous evidence.


## 29. BA-05.7 — Protect confirmed appointments when editing schedules (2026-12-01)

### 29.1 Founder authorization, scope and evidence

**`E-BA-021` — FOUNDER APPROVAL (2026-12-01):** The founder selected option **A** in BA-05.7, explicitly stating: block working-hours changes that would conflict with confirmed appointments **until the business owner explicitly resolves the affected bookings**, with **no automatic cancellation or rescheduling**. This is an authorized product business-policy decision. It is not evidence of pilot behavior, implemented software or completed QA tests.

**`BA-D-021` — APPROVED / closes `BA05-Q05-SCHEDULE`:**

1. Before an owner-proposed change to a **branch opening schedule**, **individual barber working hours** or a **barber absence/unavailable period** becomes effective, evaluate its consequences for existing active, customer-committed appointments in the affected branch/barber interval.
2. If the proposed effective availability would make any still-active confirmed booking's **full reserved service interval** invalid, **reject that schedule change**. Keep the *existing schedule* and *existing bookings* unchanged; identify the conflicting appointments to the authorized owner so the owner can resolve them explicitly. Do not make the edit partially effective or leave the system claiming mutually inconsistent commitments.
3. The owner may resolve affected future bookings through separately authorized booking actions consistent with the established cancellation/rescheduling rules, respecting customer consent where required. **This decision does not authorize a bulk cancel, force reassignment, post-start override or automatic change to promised appointments.** After all conflicts are resolved, the owner can retry the schedule change, which must be checked against the **current** state again.
4. When an edit affects **no active booked interval**, it may be accepted, subject to other approved availability and authority rules. Future offered slots must thereafter reflect the updated effective availability.
5. If a **new confirmed appointment is created concurrently** with the owner applying the schedule edit, both operations must respect the same authoritative commitments. The outcome cannot be a newly invalid confirmed appointment or an effective owner schedule change that silently displaces it. System Design chooses how to enforce this invariant, not the business analyst.
6. Only the **business owner** may change those settings (`BA-D-001/018`). An authorized branch operator can assist with bookings in their assigned branch but does not acquire owner configuration rights.
7. **Boundary:** This rule governs planned configuration changes to bookability. It does **not** imply a barber must physically work despite an emergency, nor does it settle exceptional staff editing/cancellation **after** a booking's scheduled start (`BA05-Q04` remains open). Actual staff absence can occur despite a blocked configuration edit and needs human handling of existing commitments.

**Supersession:** Historical §26 `AC-BA5-44` and §28 references to `BA05-Q05-SCHEDULE` as *OPEN* describe the pre-approval state. This §29 is the **authoritative current rule**; older passages remain intact for decision provenance. This is not a global Requirements Baseline signoff.

### 29.2 Approved business rules, draft requirements and traceability

| ID | Statement | Status / authority | Acceptance |
|---|---|---|---|
| **`BR-AVL-07`** | Proposed owner edits to branch/barber hours or unavailability cannot be committed if they invalidate any already-active confirmed appointment interval; proposed change fails without changing either schedule or reservations until the owner separately resolves conflicts. | **APPROVED** (`BA-D-021`) | `AC-BA5-44`, `53`, `54`, `55` |
| **`BR-AVL-08`** | Applying a schedule change and accepting overlapping new reservations must not jointly result in an impossible existing commitment; owner settings and reservation decisions are checked against authoritative state. | **APPROVED invariant** (`BA-D-021`, prior booking-consistency decisions) | `AC-BA5-56` |
| **`FR-AVL-04`** | Before finalizing an owner-initiated schedule/absence configuration edit, detect booked-interval conflicts and reject the edit without side effects where conflicts exist; present actionable information to the owner; allow a later reattempt after independent resolution. | **DRAFT requirement / approved policy basis** | `AC-BA5-44`, `53…56` |
| **`QR-CONS-01`** (extended) | Booking and schedule-edit concurrency preserves one conflict-free authoritative state; neither operation may silently invalidate a confirmed customer reservation. | **DRAFT quality requirement / approved invariant** | `AC-BA5-08`, `44`, `56` |

**Traceability:** `E-BA-021` → customer booking reliability `BN-01`, operational control `BN-05` → `BA-D-021` → `BR-AVL-07/08` → `FR-AVL-04` + `FR-AVL-02/03`, `FR-SCH-01`, `QR-CONS-01` → `AC-BA5-44/53…56` → later System Design and QA. The exact UI pattern for displaying conflicting bookings is **not** mandated; adequate actionable visibility to the owner **is** required.

### 29.3 Authoritative acceptance scenario revision and additions (NOT EXECUTED)

`AC-BA5-44` **replaces** the old provisional wording in §26.3:

| ID | Given | When | Expected result |
|---|---|---|---|
| **`AC-BA5-44` (revised)** | Owner proposes reducing a barber's hours or blocking the barber, and at least one active confirmed appointment overlaps the newly unavailable interval. | Owner attempts to save the change. | Save is **rejected**; original hours/availability and all bookings remain unchanged; affected bookings are identified to the owner for explicit resolution, with no implicit cancellation, move or reassignment. |
| **`AC-BA5-53`** | A valid owner edit to branch or barber hours has **no** conflicts with active confirmed reservations. | Owner saves it. | Change is accepted and only eligible future appointment slots are offered under the revised hours. |
| **`AC-BA5-54`** | An owner edit was blocked by a confirmed booking. The affected future booking has subsequently been resolved through an independently authorized path, and no conflicts remain. | Owner retries the same edit. | System re-checks current state and accepts the edit only if there is now no conflict; no prior booking is silently modified. |
| **`AC-BA5-55`** | A branch-hours change would invalidate reservations belonging to different barbers in the branch. | Owner attempts to save reduced branch hours. | Entire proposed change is rejected; reservations for all affected barbers remain intact; the owner can identify impacted bookings. |
| **`AC-BA5-56`** | An online/assisted booking request and an owner schedule edit target overlapping availability at approximately the same time. | Both are submitted concurrently. | The resulting committed state is coherent: it never contains both a newly invalid confirmed appointment and an effective contradictory schedule edit; one action is rejected/revalidated as needed. |

There are now **56 written BA-05 acceptance scenario IDs** (`AC-BA5-01…56`), including the revised `44` and new `53…56`; **none has been executed**. `BA-D-021` resolves business policy, not the concurrency implementation or production feasibility.

### 29.4 Requirements Baseline checkpoint and next decision

- **CLOSED now:** `BA05-Q05-SCHEDULE` via `BA-D-021`; `AC-BA5-44` is decision-backed and ready for review, **not executed**. Its old wording in §26 is historical.
- **REMAIN OPEN before relevant signoffs:** `BA05-Q05-PRICE` (preserving the service price and duration originally accepted after later catalog edits), `BA05-Q04` (exceptional staff edit/cancel after scheduled start), `BA05-Q02-START` (offered slot start increments/buffers), `BA05-Q05-COMMERCIAL` (subscription expiry impact), `BA05-Q05-DATA` (minimum customer data, privacy/retention ownership). `BA-PILOT-01` and outbound email feasibility are launch validation dependencies; they are not silently completed.
- **Next targeted policy:** `BA05-Q05-PRICE`. Proposed business principle, **NOT yet approved:** retain the price/service duration agreed when a booking was confirmed even if the owner later edits the published service catalog; revised catalog values would apply to **new** bookings only. Need explicit founder authorization.
- **Gate:** `Barber_System_Requirements_Baseline_Candidate_v0.3.md` remains **CANDIDATE / NOT BASELINED**; continue targeted BA decisions and integrity review before formal signoff or `BA-06` handoff.

### Change log — v2.3

- **2026-12-01:** Founder approved option A in BA-05.7 (`E-BA-021`, `BA-D-021`). Closed schedule-change blocker, added `BR-AVL-07/08`, draft `FR-AVL-04`, extended `QR-CONS-01`, revised `AC-BA5-44`, added `AC-BA5-53…56`, and prepared Candidate v0.3. All other open decisions retained without inferred approval.


---

## 30. BA-05.8 — Price and duration protection for confirmed appointments (2026-12-01)

### 30.1 Founder authorization and decision

**`E-BA-022` — FOUNDER EXPLICIT APPROVAL:** In reply to the specific Choice A in BA-05.8, the founder expressly approved keeping the **price and service duration agreed when the appointment was confirmed** even when the shop owner later changes those values in the public service catalog. This is a product/business policy approval—not evidence of a live booking, a collection guarantee, or an implemented system.

**`BA-D-022` — APPROVED; closes `BA05-Q05-PRICE` for later *catalog edits*:**

1. At **confirmation**, each online or operator-assisted booking establishes the customer's agreed **service identity, stated price/currency, and standard reserved duration** for that appointment. The confirmation must not silently use terms different from those the customer agreed to.
2. Later owner changes to a service's **published price or standard duration** affect **newly confirmed bookings prospectively**; they must not rewrite the agreed terms or reserved interval of already-confirmed bookings.
3. This policy applies equally to ordinary and owner-defined composite services (`BA-D-017`), to both creation channels (`PD-D-008`), and to all branches within the relevant service offering's applicability.
4. The booking must remain identifiable and enforceable for its original agreed interval even if the catalog listing is later changed or unpublished; a service-catalog edit is **not** an implicit cancellation, re-price, move, or replacement of existing appointments. Owner schedule changes remain subject to `BA-D-021` and overlap protection.
5. If catalog terms change **while an online booking is still pending email OTP verification**, the customer must not be confirmed under a price/duration they did not accept. A candidate requirement is to re-present changed terms and obtain an explicit new confirmation before final booking commit. This is a **derived consent safeguard**, not permission to reserve conflicting slots or invent a temporary hold policy.
6. **Not decided by this approval:** owner/staff discretionary overrides of an existing appointment's agreed terms, a customer request to **change the service itself**, after-start administrative exceptions (`BA05-Q04`), payment collection method, discounts and refunds. A time-only reschedule's pricing semantics are to be checked against the agreement principle at final requirements review; **no silent new price** is authorized.
7. The system's agreed price is an agreed **service amount**, not proof that cash was collected or a guarantee of payment. No online payment requirement is added to the MVP.

### 30.2 Rules, draft requirements and traceability

| ID | Business wording | Status | Related items |
|---|---|---|---|
| `BR-PRICE-01` | Confirmed booking retains the originally agreed service price/currency and service duration/interval irrespective of subsequent catalog price/duration edits. | **APPROVED policy** (`BA-D-022`) | `BQR-01`, `BN-02`, `FR-AGR-01`, `AC-BA5-57/58` |
| `BR-PRICE-02` | Revised catalog values govern **new confirmations** after the change, while earlier confirmed appointments keep their original commitments. | **APPROVED policy** | `FR-CAT-01`, `FR-AGR-01`, `AC-BA5-59` |
| `BR-PRICE-03` | Unpublishing/renaming/editing a service must not silently alter, cancel, reprice or shorten/extend existing confirmed service commitments. | **DECISION-BACKED safeguard** | `BA-D-017/021/022`, `AC-BA5-60/61` |
| `BR-PRICE-04` | Where service terms offered at selection change before final confirmation, prevent a customer from silently accepting different terms without renewed agreement. | **DERIVED safeguard / requirement review needed** | `FR-BKG-01`, `AC-BA5-62` |
| `FR-AGR-01 / MUST candidate` | On final confirmation, preserve the agreed service identity, price/currency and reserved duration for the booking and keep them unaffected by later catalog edits; use current terms for new confirmations. | **DRAFT requirement backed by approved policy** | `BR-PRICE-01…03`, `FR-CAT-01`, `FR-SVC-01`, `AC-BA5-57…61` |
| `FR-BKG-01` (refinement) | Do not confirm an online booking if the customer has not accepted the current terms at final confirmation, in addition to OTP verification and availability checks. | **DRAFT derived integrity/consent safeguard** | `BR-PRICE-04`, `AC-BA5-62` |
| `QR-CONS-01` (refinement) | Catalog edits and booking confirmations cannot produce a committed appointment with unagreed service terms, nor mutate pre-existing confirmed terms. | **DRAFT quality safeguard** | `BA-D-022`, `AC-BA5-57…62` |

**Traceability:** `E-BA-022` → `BN-02` / `BQR-01` (clear agreed pricing) + `BN-01` (predictable reservation duration) → `BA-D-022` → `BR-PRICE-01…04` → `FR-AGR-01`, `FR-CAT-01`, `FR-BKG-01`, `QR-CONS-01` → `AC-BA5-57…62`. System Design will decide how to preserve agreed information, not whether to preserve it.

### 30.3 Acceptance examples — DRAFT / NOT EXECUTED

| ID | Given | When | Expected result |
|---|---|---|---|
| `AC-BA5-57` | An online booking was confirmed for a haircut at an agreed price and 30-minute duration | Owner raises the catalog price and changes default duration | The original confirmed appointment still shows and retains the original agreed price, currency and 30-minute reserved interval; no silent repricing or rescheduling. |
| `AC-BA5-58` | Operator confirms an in-branch appointment at an agreed catalog price and duration | Owner edits that service's price/duration later | The in-branch appointment retains its own agreed terms just like an online booking. |
| `AC-BA5-59` | Owner has published revised service price and duration | A **new** customer reviews and confirms a booking afterward | The new confirmation uses the revised values as shown and accepted; earlier confirmed bookings remain unchanged. |
| `AC-BA5-60` | A composite service was already booked as one published offering | Owner changes the composite's price and standard duration | Existing composite appointment retains its agreed amount and full original duration; new bookings use revised catalog values. |
| `AC-BA5-61` | A service has active confirmed future bookings | Owner edits or removes that offering from publication | Existing confirmed appointments remain identifiable with original terms and intact reservations; new offerings follow the current catalog/availability rules. |
| `AC-BA5-62` | Guest has selected a service and is verifying email before booking confirmation | Owner updates that service's terms before the final commit | No confirmation silently applies changed price/duration; the guest sees the change and must explicitly accept current terms before a valid new confirmation, which still requires free availability. |

The amounts and example 30-minute duration are illustrative only. **Six new written scenarios**, bringing the BA-05 review catalog to **62 scenario IDs (`AC-BA5-01…62`)**, **none executed**. Earlier examples about price display are supplemented, not overwritten; historical OPEN flags in older sections are superseded by this §30 **only for the catalog-edit policy**.

### 30.4 Baseline checkpoint and next targeted issue

- **CLOSED:** `BA05-Q05-PRICE` for confirmed-booking protection against later catalog price/duration edits (`BA-D-022`). `BA05-Q05-SCHEDULE` remains closed under `BA-D-021`.
- **OPEN:** `BA05-Q04` narrow administrative actions **after scheduled start**, `BA05-Q02-START` offered slot start granularity and buffer choice, `BA05-Q05-COMMERCIAL` subscription-expiry consequences, and `BA05-Q05-DATA` minimal client data/privacy/retention authority. Operator/pilot workflow validation and transactional email deliverability remain release dependencies, not facts.
- **Scope safeguard:** no new client accounts, forced online payments, dynamic multi-service cart, or in-branch guest link/QR are introduced. `BA-D-015` deferral remains in force.
- **Handoff gate:** `Barber_System_Requirements_Baseline_Candidate_v0.4.md` is still **CANDIDATE / NOT APPROVED**. Continue targeted decisions and review before BA-06 handoff.

### Change log — v2.4

- **2026-12-01:** Founder approved BA-05.8 option A (`E-BA-022`, `BA-D-022`). Added agreed price/duration preservation rules, draft `FR-AGR-01`, consent safeguard, six acceptance scenarios `57…62` and related traceability; closed `BA05-Q05-PRICE` for later catalog edits. Baseline signoff remains pending.

## 31. BA-05.9 — Strict post-start administrative policy & future change boundary (2026-12-01)

### 31.1 Source, decision and authority

**`E-BA-023` — FOUNDER APPROVAL (direct):** the founder selected **Choice B**, preferring to prevent abuse/manipulation. The founder specifically requested that implementation be organized so a future change to a narrow Choice-A-type exception would not require disproportionate rework. This is a **policy and evolvability decision**, not evidence that fraud is prevalent and not an authorization to implement Choice A now.

**`BA-D-023` — APPROVED (closes `BA05-Q04` for ordinary changes):**

1. **Before** the original scheduled start instant: authorized owner/branch operator may perform ordinary customer-assisted cancellation or rescheduling within the already-approved rules, preserving booking integrity and branch authorization. For online-originated bookings, properly authenticated customer self-service remains available strictly before the same instant (`BA-D-009/010/015/016`).
2. **At or after** the booking's scheduled start: **neither owner nor branch operator may routinely cancel or reschedule that booking**, regardless of channel, even if the service has not begun. No exception can be inferred from merely being the owner. Customer self-service is already closed at this boundary (`BA-D-010`).
3. **Still permitted according to existing, separately approved policies:** owner/operator check-in before or at the configured No-Show grace deadline (`BA-D-007/020`), updating legitimate service progress (`BA-D-004`), automatic No-Show processing after the business-wide grace deadline if no attendance/service is recorded (`BA-D-006/019/020`), and false-No-Show recovery **only** under `BA-D-008` (with cause, conflict check and customer consent if a new slot is needed). These are **not** generic staff cancellation or rescheduling overrides.
4. Ordinary denied changes must not silently mutate booking, barber, reserved interval, price, status, other customers' bookings or existing audit evidence. Any follow-up outside the approved transition paths requires a distinct business decision; staff cannot accomplish a forbidden cancel/reschedule by relabeling it as a correction.
5. **Evolvability constraint (authorized intent, not feature implementation):** keep the **authorization role** (owner vs branch operator), **booking lifecycle/status**, and **change-policy eligibility** conceptually separate. An eventual change to Choice A would require a new policy decision specifying eligible booking states, actors, reasons, audit, conflict protections, and acceptance tests. The MVP **must not** silently implement an emergency override, a configurable permission engine, or a generic policy-builder UI.

**Important boundary nuance:** Scheduled start is the policy cutoff, **not** actual barber service start or the time the customer checks in. The No-Show grace window still exists after scheduled start for attendance recording and auto-expiry. It does not extend ordinary cancel/reschedule rights.

**Exception left visible (not silently resolved):** a customer checked in but leaves *after* scheduled start *before* receiving a service, or a branch emergency interrupts booked service. The strict rule deliberately excludes ordinary post-start cancellation. Whether a future distinct `Left Without Service` / administrative resolution is needed is **UNVALIDATED**, to be assessed against pilot evidence or an explicit new founder decision. Do not force a workaround by overwriting history or altering an unrelated booking.

### 31.2 Formal business rules and candidate requirement

| ID | Rule / requirement wording | Authority / status | Acceptance |
|---|---|---|---|
| `BR-POST-01` | Ordinary owner/operator cancel or reschedule is eligible only if the original booking's scheduled start **has not yet occurred**; at and after start it is denied. | **APPROVED** `BA-D-023`; role permissions continue to apply | `AC-BA5-63/64` |
| `BR-POST-02` | The post-start ban applies across online and branch-assisted origins, to owner as well as branch operator; no owner-only implicit override. | **APPROVED** `BA-D-023` | `AC-BA5-64/65` |
| `BR-POST-03` | Timely check-in, valid service-progress updates, eligible automatic No-Show and authorized false-No-Show recovery remain distinct existing operations; none grants ordinary post-start cancellation/rescheduling. | **APPROVED** `BA-D-023` in context of `BA-D-004/006/007/008/019/020` | `AC-BA5-66/67` |
| `BR-POST-04` | Denied administrative requests leave committed booking/customer rights unchanged and must not bypass authorization, state or overlap protections. | **APPROVED** integrity invariant | `AC-BA5-64/65/68` |
| `FR-POST-01` | Enforce the approved scheduled-start cutoff and role/state distinctions for ordinary owner/operator cancellation/rescheduling while preserving explicitly approved lifecycle/No-Show recovery paths. | **DRAFT SOLUTION REQUIREMENT** backed by approved policy; architecture TBD | `AC-BA5-63…68` |
| `QR-CHG-01` | Subsequent product-policy change must be assessed as a versioned change with preserved invariants and linked requirements/tests; do not hardwire unrestricted status mutation into business operations. | **DRAFT maintainability/change-quality requirement**; not a configurable-rule feature | Review + future change impact |

### 31.3 New reviewable acceptance scenarios (not executed)

| ID | Given | When | Expected outcome |
|---|---|---|---|
| `AC-BA5-63` | Authorized operator, booking still eligible, current authoritative time strictly **before** scheduled start | Operator requests normal cancel or reschedule | Request may proceed under established eligibility/availability rules; no new override granted |
| `AC-BA5-64` | Authorized owner or branch operator, booking scheduled start is **exactly now** | Actor requests ordinary cancellation | Rejected; booking and any allocated interval/history remain unchanged |
| `AC-BA5-65` | Booking scheduled start already passed, service not yet started and customer may be checked in | Owner/operator attempts ordinary rescheduling or cancellation | Rejected for both channels; being physically late/unserved does not reopen ordinary action rights |
| `AC-BA5-66` | Scheduled start has passed but owner-configured grace deadline has not, and arrival is recorded in time by an authorized staff member | Staff checks in customer | Permitted per `BA-D-020`; No-Show must not erase timely attendance |
| `AC-BA5-67` | A false No-Show was committed even though customer had arrived, and an authorized actor starts the approved recovery flow | Actor provides correction reason and system rechecks availability/conflicts | Recovery allowed solely by `BA-D-008`; never displaces another customer's confirmed booking; if conflict, obtain consent for a new alternative |
| `AC-BA5-68` | Booking is active/committed and a disallowed post-start change is submitted, including repeated attempts | Any actor or channel attempts bypass | No ordinary cancel/reschedule, no booking mutation, no cross-tenant/branch rights bypass; retain appropriate change/audit evidence |

**Acceptance catalog:** previous `AC-BA5-01…62` plus new `63…68` = **68 written, unexecuted scenarios**. Existing `AC-BA5-50…52` boundary/concurrency cases remain authoritative and consistent. No QA test has been run.

### 31.4 Baseline and handoff checkpoint

- **CLOSED:** `BA05-Q04` for the ordinary post-start staff cancel/reschedule policy (`BA-D-023`). Choice A remains **DEFERRED**, not a latent allowed override.
- **OPEN / requires targeted review:** `BA05-Q02-START` (booking start slot granularity/buffers, with cross-midnight where relevant); `BA05-Q05-COMMERCIAL` (manual subscription expiry and existing customer commitments); `BA05-Q05-DATA` (minimum customer data and privacy/retention policy ownership). Edge case of customer checking in then leaving before service requires **new policy if observed**, not unapproved scope expansion. Founder/pilot review, email-delivery feasibility and real operator use remain validation dependencies.
- **Gate:** companion `Barber_System_Requirements_Baseline_Candidate_v0.5.md` remains **CANDIDATE / NOT APPROVED**; no System Design or implementation baseline signoff is implied.

### Change log — v2.5

- **2026-12-01:** Founder approved Choice B for post-start administrative actions (`E-BA-023`, `BA-D-023`) while requesting cheap future adaptability to a separately authorized Choice-A-type exception. Closed `BA05-Q04` for routine behavior; added `BR-POST-01…04`, draft `FR-POST-01`/`QR-CHG-01`, six draft acceptance scenarios `AC-BA5-63…68`, and updated baseline dependencies without granting a general post-start override or altering the approved No-Show recovery path.


## 32. BA-05.10 — Fixed Appointment Start Intervals (2026-12-12)

### 32.1 Elicitation, evidence, and authorized policy

**`E-BA-024` — FOUNDER CHOICE (direct, 2026-12-12):** The founder expressly chose **A — Fixed Start Intervals** and directed a review of the appropriate minute increment while guaranteeing that the entire service duration fits and that bookings never conflict. This is approval of the **start-time method**, not of a particular numerical increment, buffering scheme, resource-management subsystem, or automatic optimization feature.

**`BA-D-024` — APPROVED PRODUCT POLICY:** In the MVP, eligible appointment starts are offered on a predictable, fixed increment/time grid; a candidate start is **not** confirmable merely because its start is on the grid. The full reserved duration of the selected ordinary/composite service must fit applicable branch and barber availability with no incompatible confirmed booking overlap. Both online and authorized in-branch appointment creation draw from the same authoritative availability/eligibility rules. Rescheduling before the approved cutoff also rechecks the newly requested interval. **Specific grid size/anchor are pending**, so this policy does **not** silently require a 15-minute increment. It does **not** authorize off-grid privileged booking or a separate walk-in queue.

**Why / constraints:** An organized set of times is easier to explain and operate than arbitrary start instants. But displaying a regular grid does not justify shortening a 40-minute service to 30 minutes, double-assigning a barber, ignoring barber exceptions, or overriding price/duration snapshots. An authorized owner/branch operator creating an assisted booking does not bypass shared eligibility. Selection of Any Barber continues to be governed by `BA-D-002/011` only among eligible barbers.

### 32.2 Proposed rules and draft requirements; authority clearly separated

| ID | Statement | Authority / maturity | Related acceptance |
|---|---|---|---|
| `BR-SLOT-01` | Appointment offered **start times** use fixed intervals; the numerical interval, time anchor and relevant timezone/overnight interpretation still require a recorded configuration/policy decision. | **APPROVED method** `BA-D-024`; parameter details **OPEN** | `AC-BA5-69/70` |
| `BR-SLOT-02` | A grid-aligned start is eligible only if the **complete agreed reserved duration** fits the effective branch hours, barber hours/absence and no-overlap conditions. Do not round or truncate a service/composite duration to match the grid. | **APPROVED / decision-backed safeguard** `BA-D-003/017/018/021/022/024` | `AC-BA5-70…72` |
| `BR-SLOT-03` | Online and in-branch booking channels, and eligible rescheduling, use the **same** underlying time-grid and commitment rules. Staff authority is not a hidden off-grid or conflicting-booking override in MVP. | **APPROVED method / derived consistency safeguard** `BA-D-001/024` | `AC-BA5-73/74/76` |
| `BR-SLOT-04` | For Any Barber, a barber is eligible only if they can accommodate the entire selected duration from the requested fixed start; fair rotation selects among eligible candidates, never an unavailable barber. | **APPROVED prior policies + derived eligibility** | `AC-BA5-75` |
| `BR-SLOT-05` | Scheduled start used for customer/staff ordinary-change cutoff and grace-period expiry remains the **committed scheduled instant**, not a rounded service-progress estimate; do not change prior confirmed commitments by changing future offered start rules. | **Derived safeguard**, policy interaction with `BA-D-010/019/020/022/023` | `AC-BA5-76` |
| `FR-SLOT-01` | Present only candidate appointment starts on an agreed fixed-start grid; show a start as bookable only when the selected service's **entire** duration is eligible for the relevant barber/branch. | **DRAFT functional requirement**; grid value TBD | `AC-BA5-69…72/75` |
| `FR-SLOT-02` | At final booking confirmation, staff booking creation and pre-start rescheduling, revalidate authoritative availability and prevent concurrent competing confirmations; any failed attempt does not alter existing commitments. | **DRAFT integrity requirement**, backed by previously approved overlap rules | `AC-BA5-73/74/76` |
| `FR-SLOT-03` | Apply identical fixed-start eligibility to both customer-online and staff-assisted booking, without requiring a login per barber or in-branch customer self-service. | **DRAFT functional requirement** | `AC-BA5-73` |

**Interpretation:** Fixed intervals define the *start points*, not the service's length. A 40-minute service retains a 40-minute reservation even when displayed starts are 15 minutes apart (15 is **illustrative**, not approved). Back-to-back start feasibility depends on the actual end of the earlier reservation and any later-approved buffer; no automatic buffer amount has been approved. Already-confirmed bookings retain their original scheduled starts and agreed durations.

### 32.3 Options review — NUMERICAL STEP NOT YET APPROVED

| Illustrative interval | Potential advantage | Drawback / unknown | Decision status |
|---|---|---|---|
| 5 minutes | More flexible start choices, may fit unusual durations | More crowded list, more complex daily operation | Example only |
| 10 minutes | Middle ground with flexible start choices | Still a relatively dense schedule | Example only |
| **15 minutes** | Simple quarter-hour starts; familiar scheduling language | Some service lengths may leave unusable gaps; shop fit unverified | **RECOMMENDED CANDIDATE**, not founder-approved |
| 30 minutes | Very few options, easy to read | Often wastes capacity when services take 15/20/40/45 minutes | Example only |

**Recommendation for next operational review:** Explore **15-minute fixed starts** as a first-pilot candidate, subject to founder/pilot operator agreement; avoid adding per-branch and per-barber slot increment settings without evidence. The **anchor** (e.g., aligned to the wall clock vs. first branch/barber opening instant), representation of days spanning midnight, and whether any **additional buffer** is necessary must be confirmed before final slot eligibility test signoff. Existing owner-configurable absence and working hours are already approved; they are not automatically buffer policy. Do not infer that an unselected option is available.

### 32.4 New acceptance scenarios — written specifications, NOT test results

To avoid assuming an unapproved increment, let **G** denote the reviewed fixed-start increment. Time examples below use **G = 15 minutes** solely as an illustrative test fixture; changing G after founder approval must update relevant test data while preserving the invariants.

| ID | Given | When | Expected result / testable invariant |
|---|---|---|---|
| `AC-BA5-69` | Branch/barber effective schedule exists, illustrative G = 15 min | Customer opens available times for an eligible service | Offered starts follow the chosen grid, not arbitrary minute offsets; no unsupported interval is hardcoded as a business decision. |
| `AC-BA5-70` | Existing appointment from 16:15 to 16:55 (40-minute duration); proposed new starts on a quarter-hour example grid | Customer requests a start of 16:30 or 16:45 for the **same barber** | Both attempts are unavailable because they overlap the full existing interval; an adjacent-looking start is not made eligible merely by being on-grid. |
| `AC-BA5-71` | Standalone composite service reserves 45 minutes | Customer attempts to book it at a valid grid start | Full 45-minute span is reserved, not shortened or split into independently bookable Haircut/Beard intervals. |
| `AC-BA5-72` | A grid start exists, but full service would finish after branch closing or in a barber's blocked/absent window | Either channel asks for that time | Slot is not eligible and cannot be confirmed; applicable owner schedule rules are upheld. |
| `AC-BA5-73` | Online customer and authorized in-branch operator view a common tenant schedule | Both request candidate starts; one submits a start outside the agreed grid | Both channels use the same allowed start grid; an off-grid request is rejected, including staff submission, unless a **future separately approved** policy permits it. |
| `AC-BA5-74` | One eligible start/barber is offered to two users at the same time | Online and in-branch confirmation attempts race | Only one incompatible reservation may be committed; the other receives an unavailable/retry outcome without affecting the committed booking. |
| `AC-BA5-75` | Any Barber is selected; one barber is absent/unqualified or lacks a full free service interval | System considers automatic assignment at an otherwise on-grid start | Only actually qualified and available barbers are candidates for approved Fair Rotation; no conflict or invalid assignment. |
| `AC-BA5-76` | A booking has an agreed scheduled start/duration and a customer attempts a **before-start** reschedule | New on-grid start is evaluated while existing commitments exist | New interval is fully revalidated; failed reschedule preserves original booking, agreed price/duration, and cutoff/No-Show calculation; successful one does not violate existing commitments. |

**Count:** Previous catalog `AC-BA5-01…68`; this section adds `69…76`, totaling **76 written acceptance scenarios, zero executed**. No founder signoff of the numerical interval has occurred.

### 32.5 Traceability, baseline blockers, and next decision

**Traceability:** `E-BA-024` → `BN-01/BN-04/BN-05`, `BQR-01…03` → `BA-D-024` → `BR-SLOT-01…05` → draft `FR-SLOT-01…03`, existing `FR-SCH-01`, `FR-BKG-03`, `FR-BKG-04`, `FR-AVL-02`, `FR-AGR-01`, `QR-CONS-01` → `AC-BA5-69…76` → future System Design and QA. All new requirements are **candidate wording**, despite the approved method.

- **PARTIALLY CLOSED:** `BA05-Q02-START`: choice between Fixed Start Intervals and Next Available Start is **CLOSED** by `BA-D-024`. **Still OPEN:** exact increment in minutes; time-grid anchoring/overnight handling if applicable; explicit choice about buffers if operationally needed. Do not mark the entire slot-policy issue closed merely because the method is approved.
- **OPEN, material for release/business approval:** `BA05-Q05-COMMERCIAL`: what happens to **already confirmed appointments** and staff/customer access when a manually administered business subscription expires or is disabled; do not silently delete/destroy commitments. `BA05-Q05-DATA`: minimum customer identity fields, controller/tenant responsibilities, access and retention/deletion policy with appropriate privacy review. For customer email, phone, guest booking and OTP, previous approvals remain in force.
- **VALIDATION / launch dependencies:** real owner/operator walkthrough, actual consenting pilot, email deliverability and security, no invented pricing, performance SLAs, legal compliance signoff or measured outcome.
- **Gate:** `Barber_System_Requirements_Baseline_Candidate_v0.6.md` is a **review artifact**, not the approved baseline; `BA-06 / System Design` handoff remains pending explicit signoff and carefully classified residual unknowns.

### Change log — v2.6

- **2026-12-12:** Founder approved BA-05.10 Option A (Fixed Start Intervals) (`E-BA-024`, `BA-D-024`) with full-duration/no-overlap constraint. Appended `BR-SLOT-01…05`, draft `FR-SLOT-01…03`, comparative interval review and eight unexecuted scenarios `AC-BA5-69…76`. Closed method selection only; preserved TBD numerical interval/anchor/buffer, manual-subscription effects, customer-data controls and baseline approval gate. No new MVP features authorized.


## 33. BA-05.11 — Fifteen-minute display increment and customer-turn priority clarification (2026-12-12)

### 33.1 Two distinct kinds of evidence; do not merge them into a fabricated policy

**`E-BA-025` — DIRECT FOUNDER APPROVAL / DECIDED PARAMETER.** The founder said "موافق" in direct answer to whether **15 minutes** should be the first-MVP fixed start-time increment, reviewed with the initial pilot. The **specific 15-minute increment is approved as an initial display/offered-start configuration** under `BA-D-024`, subject to possible revision after a real operator trial. It is not an approved hard cap on haircut time, a forced service length, or a promise that every barber starts a haircut exactly at the indicated minute.

**`BA-D-025` — APPROVED LIMITED PARAMETER.** Use a **15-minute fixed start-time increment** for the *currently documented fixed-start booking proposal* in MVP/pilot planning, without shortening an owner-defined service's expected/reserved duration or permitting overlapping incompatible commitments. The time-grid anchor, cross-midnight interpretation and buffer policy remain OPEN. Recording this numeric increment does **not** authorize a new queue engine or redefine the commercial booking commitment.

**`E-BA-026` — DIRECT FOUNDER OPERATIONAL INTENT / CLARIFICATION (not yet fully specified).** The founder elaborated: **"أنا فعلا مش عايز نقيد الحلاق بوقت معين ف احنا هنعتمد أكتر على الدور من الوقت بس دا ميمنعش ان يبقى فيه وقت برضو"**. Therefore **customer turn/order appears to be primary and time should remain useful without imposing minute-by-minute barber performance**. This founder statement is significant new evidence, not merely an acceptance of the analyst's prior strict time-slot model. However "الدور" can mean (i) order/priority for already confirmed scheduled appointments when services run long, or (ii) an actual **turn-first reservation** whose time is an approximate arrival window. These imply materially different business rules; no silent selection is legitimate.

**Change-request flag `CR-BA-001`:** Clarify the meaning of "الدور" and determine whether the target model needs an explicit change to Discovery `PD-D-008`, `BA-D-024` or the service-duration/reservation logic. Do not mark the entire booking model finalized until its commercial promise is explicit. This is business-model fidelity, not scope creep.

### 33.2 Impact assessment — two honest readings

| Area | **Option A — Time-reservation first, turn-aware execution** | **Option B — Customer-turn first, time indicative** |
|---|---|---|
| Customer's commitment | A confirmed time interval/resource slot; service start may slip due to ordinary overruns, with turn/order used to maintain practical fairness. | A confirmed place/priority in a managed sequence; provided time is an estimated arrival/attendance indication, **not** a precise reserved service start. |
| Entry to unified system | Both channels create a real booked appointment, as already approved. | Both channels still need one authoritative system; must **separately decide** exactly what a booking promises and how order is determined. |
| Barber execution | Staff starts and completes services manually; no exact-minute performance enforcement; existing `BA-D-004/005` already permits ordinary overrun. | Actual service progresses in turn order as barbers become available; policies must define arrival, priority and barber selection; a true queue model may be a major model change. |
| Duration / capacity | Standard duration is planning/reserved occupancy and full-interval conflict protection remains meaningful. | Standard duration may be an **estimate**, requiring review of capacity, anti-overbooking and whether a specific future start can be guaranteed. |
| Grace / No-Show / cutoff | Current approved rules refer to committed **scheduled start**. | Must clarify whether the anchor is an **arrival window** or something else; cannot preserve old cutoff semantics without review. |
| Customer experience | Customer chooses advertised available time; should see clear expectation that real service may be delayed. | Customer joins a service turn with approximate arrival time; needs explicit priority/arrival expectation and realistic communication. |
| Scope | May be achievable without a separate queue engine; existing manual progress is sufficient for basic turn awareness. | A true persistent queue/order engine was **explicitly deferred** in Discovery; changing this requires a deliberate MVP scope/change decision, not an invisible add-on. |

**Analyst recommendation (PROPOSED, NOT APPROVED):** Directly ask the founder to distinguish the two *business promises*, rather than interpreting "الدور" as automatic consent to a full queue system. Prefer the simplest operating model that actually meets the founder's intended workflow, not one chosen solely to preserve previously written technical requirements. Do not invent number-based ticketing, virtual waiting lists, auto-reordering, ETA prediction, forced overrun reschedules or a separate untracked walk-in lane.

### 33.3 Current non-negotiable guardrails pending that answer

- **APPROVED and retained unless expressly amended:** same authorized online/assisted entry into a unified booking record; explicit service/price agreement; tenant/branch security; staff check-in vs actual in-service distinct; no silent displacement of confirmed customers; owner/operator permissions; no barber forced login; no automatic cascading rebooking; no fabricated exact ETA; Fair Rotation among qualified barbers for eligible Any Barber requests.
- **INTERPRETATION, not an additional business approval:** the approved **15-minute grid offers candidate start-time choices** but is not a mandated 15-minute haircut pace; fixed estimated service duration is a planning input and not a performance disciplinary measure.
- **REOPEN FOR IMPACT REVIEW IF OPTION B IS SELECTED:** `BA-D-003` expected duration versus hard reservation; `BA-D-005` delay semantics; `BA-D-006/019/020` grace deadline reference; `BA-D-009/010/023` change cutoff; `BA-D-011` distinction between barber rotation and customer queue; `BA-D-021` schedule edits; `BA-D-022` confirmed duration snapshot; `BA-D-024/025` start-grid eligibility and no overlap; customer-facing promises in `BQR-01`/`FR-BKG-03`/`FR-SLOT-01…03`/`FR-NS-01`/`FR-POST-01`.
- **No new approved scope** for digital queue engine, FIFO ticketing, position numbers, real-time queue updates or ETA. Even if Option B is preferred, obtain business rules and explicit MVP scope impact approval before baselining.

### 33.4 Requirements and test impact tracking

| ID | Status | Review item / next acceptance evidence |
|---|---|---|
| `BR-SLOT-06` | **APPROVED limited numeric parameter** | For current grid method, offered-start step **G = 15 minutes** as first-pilot setting, reviewable after actual usage. This does not determine anchor/timezone or define customer-turn rights. |
| `BR-PRIO-01` | **OPEN / DO NOT IMPLEMENT FROM THIS TEXT** | Define what "the customer has a turn" legally/operationally means: ordering source, priority exceptions, identity of the barber, effect of arrival delays, impact on previously confirmed customers. |
| `FR-SLOT-01` | **DRAFT / numeric portion refined** | Update its test fixture to **15-minute** offered-start increment under existing scheduling interpretation. Revisit its overall eligibility contract if founder selects turn-first. |
| `FR-PRIO-01` | **HOLD / NOT IN APPROVED MVP SCOPE** | Customer queue ordering/tracking only if founder explicitly approves a turn-first model and its scope/rules. |
| `AC-BA5-69…76` | **DRAFT / REASSESS BEFORE BASELINING** | They currently verify reserved-interval, fixed-start assumptions. Replace former illustrative G with approved candidate **G=15 minutes** in test fixtures, but DO NOT claim queue-first semantics passed or proved. |
| `AC-PROBE-01` | **PROPOSED, NOT counted as accepted scenario** | A service overruns by 20 minutes; what exact right/priority does the next remote customer retain? Observe/agree with real pilot operator. |
| `AC-PROBE-02` | **PROPOSED, NOT counted** | A walk-in joins while a booked customer is expected soon; who is next, and does taking the walk-in displace a commitment? |
| `AC-PROBE-03` | **PROPOSED, NOT counted** | A customer arrives later than the 15-minute indicated time but before their service turn; which grace/no-show clock applies? |
| `AC-PROBE-04` | **PROPOSED, NOT counted** | Customer chose a named barber versus Any Barber; does the customer order remain branch-wide or barber-specific? |

**Scenario count remains `AC-BA5-01…76` = 76 unexecuted draft acceptance scenarios.** Four `AC-PROBE` discussion prompts are **not** newly approved acceptance tests. No pilot observations have yet been performed.

### 33.5 Decision gate and next question

**OPEN blocker `BA05-Q06-TURN-PRIORITY` (highest priority):** Which of the two contracts accurately represents the intended MVP?

- **A:** Booking guarantees a reserved planning slot/time; barber can run late, actual service proceeds in sensible order. This retains current no-overlap rules and no stand-alone queue engine.
- **B:** Booking principally secures an ordered service turn; customer-visible time is indicative rather than a reserved start. This changes current slot model and needs a bounded revised operating flow, no-show/late-arrival rules and scoped MVP decision before a baseline can be adopted.

No answer to this A/B question has been recorded in this turn. Consequently **DO NOT approve the Requirements Baseline or open BA-06 design handoff**. Still OPEN after the distinction: grid anchor/overnight applicability, buffers, manual-subscription expiration, customer-data minimums/privacy/retention, and pilot/email feasibility. **Business Analysis is still in progress.**

### Change log — v2.7

- **2026-12-12:** Founder approved provisional 15-minute start increments (`E-BA-025 / BA-D-025`), immediately highlighted turn/order over rigid minute-level service timing (`E-BA-026`), and triggered `CR-BA-001` / `BA05-Q06-TURN-PRIORITY`. Recorded two alternative operating-contract readings and dependency impact, explicitly preserved unconfirmed queue semantics as OPEN and kept test count at 76 (not executed). Updated companion baseline candidate to v0.7; no design or implementation authority granted.


## 34. BA-05.12 — Confirmed scheduled booking, turn-aware real-world execution (2026-12-12)

**Evidence `E-BA-027` (founder explicit approval):** “أعتمد A في BA-05.12: الحجز بموعد مخطط، والدور ينظم التنفيذ عند التأخير، مع عدم تقييد الحلاق بموعد انتهاء صارم. كمل مراجعة المتطلبات وحدث التوثيق.” This is an affirmative selection of the earlier **Option A** distinction, not merely an analyst guess about the meaning of `E-BA-026`.

**Decision `BA-D-026` — APPROVED.** The MVP promises a **confirmed planned start and a reserved standard-duration planning interval on the unified booking calendar**. Staff execute services in a practical turn/order informed by confirmed bookings if actual durations overrun. The standard duration is used to protect planned capacity and calculate offered starts, **not** to force a barber to finish, automatically move later customers, or guarantee the exact minute a service begins. No independent customer-ticket/queue engine, live position numbers, predictive ETA or separate walk-in queue is authorized. This **resolves** `CR-BA-001 / BA05-Q06-TURN-PRIORITY` by selecting Option A; Discovery `PD-D-008`, `BA-D-003/004/005`, `BA-D-024/025` are retained rather than superseded.

### 34.1 Approved operational contract and consistency rules

| Rule ID | Policy / requirement boundary | Authority & evidence status |
|---|---|---|
| `BR-TURN-01` | Both guest-online and authorized staff-assisted customers receive a scheduled confirmed appointment, with the barber and one service's planned reserved interval. Its published time is a **planned appointment start**, not a guaranteed actual start or imposed actual service end. | **APPROVED** `BA-D-026`, with `BA-D-003/017/022/024/025` |
| `BR-TURN-02` | The unified calendar continues to reject incompatible confirmed reservations based on **the complete agreed standard duration**, including when 15-minute start markers fall inside another reserved interval. A real service overrun is operational delay, **not permission to overbook planned intervals**. | **APPROVED / consistency** `BA-D-003/005/024/025/026` |
| `BR-TURN-03` | On ordinary delay, preserve original scheduled start and confirmed booking; record customer arrival, service start and completion through authorized manual state changes. Do not automatically cancel, reschedule, cascade or issue precise ETA. Barber is not required to finish at the planned end. | **APPROVED** `BA-D-004/005/007/026` |
| `BR-TURN-04` | Actual waiting/turn management must respect already-confirmed customer commitments; arriving in person does not create a separate priority lane or permit staff to overwrite a booked interval. **Detailed tie-breaking, arrival lateness and manual priority exceptions have not been approved.** | **Decision-backed guardrail; detailed precedence OPEN** `BA-D-001/005/026` |
| `BR-TURN-05` | The agreed scheduled start, **not the later actual service start**, continues to anchor the online/staff ordinary change/cancel cutoff (`BA-D-010/023`) and business-wide attendance grace/No-Show (`BA-D-006/019/020`). An authorized check-in at/before the grace deadline protects an arrived waiting customer even if barber service is late; do not infer arrival from a busy barber. | **APPROVED / policy reconciliation** `BA-D-006/007/010/019/020/023/026` |
| `BR-TURN-06` | Explain to bookers that time is planned and some delay is possible; do **not** advertise guaranteed minute-precision service start, exact real-time waiting duration or queue number. Individual progress remains staff-reported and privacy-safe. | **Derived customer-clarity requirement**, validate wording with actual pilot shop |

**Model distinction:** **Fixed start increment G=15 minutes** (`BA-D-025`) controls **candidate start markers** only. An owner-configured per-service standard length (e.g. 40 minutes) controls **planned occupancy**; actual service may be shorter or longer. Those three are separate values. A 16:00 reservation for 40 minutes blocks incompatible same-barber reservations before 16:40; a 16:45 start can be offered only if the entire requested interval also fits hours and other commitments. If the 16:00 job in fact lasts 50 minutes, the 16:45 customer's confirmed appointment is **not** automatically shifted, canceled or converted to a queue ticket. Timely recorded check-in still applies. All numbers here are illustrative except the approved G=15 minute increment.

**Important visible tradeoff for pilot:** an arrived, checked-in guest might wait beyond the planned start; because `BA-D-023` bans ordinary post-start cancellation/rescheduling even by staff, the delay does **not** itself grant a special cancellation exception. No-Show still depends on the scheduled-start grace and **recorded check-in**, despite barber delays. Capture whether this frustrates customers/operators during pilot; do **not** silently modify `BA-D-023`, `BA-D-020` or `BA-D-005`.

### 34.2 Requirements and acceptance additions (all DRAFT specifications; none executed)

| ID | Candidate requirement | Trace |
|---|---|---|
| `FR-TURN-01` | Maintain distinct values for confirmed scheduled start, agreed planned service duration and actual manually recorded service start/finish; overtime neither forces finish nor shifts future confirmed bookings. | `BA-D-003/004/005/022/024/025/026`; `BR-TURN-01…03`; `AC-BA5-77…79` |
| `FR-TURN-02` | Permit operator check-in for an on-time arriving customer even if barber is still serving a prior customer; use original scheduled-start grace to determine attendance and preserve non-overlapping planned commitments. | `BA-D-007/019/020/026`; `BR-TURN-04/05`; `AC-BA5-80/81/84` |
| `QR-TURN-01` | Customer-facing booking and personal progress descriptions distinguish scheduled appointment from guaranteed start, show only recorded personal state and never fabricate real-time wait precision. | `BA-D-004/005/026`; `BR-TURN-06`; `AC-BA5-83` |

| Acceptance ID | Given | When | Then |
|---|---|---|---|
| `AC-BA5-77` | Appointment A scheduled 16:00, standard planned 30 minutes; appointment B scheduled 16:30; B checked in at 16:35 with permissible grace | A's actual service runs to 16:50 | B stays confirmed and checked-in, with unchanged scheduled start. It may start later via staff update; no automatic cancellation/cascade. |
| `AC-BA5-78` | A 30-minute standard service starts at 16:00 | Barber completes at 16:50 | No hard 16:30 forced completion, invented attendance penalty, automatic service-end or auto-reschedule; real completion is staff-recorded. |
| `AC-BA5-79` | Standard duration 40 minutes; G=15; reservation 16:00–16:40 for a particular barber | New customer requests 16:15 or 16:30 with that same barber | Both conflict and cannot be confirmed, although each is a valid start marker; turn-aware execution does not create overbooking capacity. |
| `AC-BA5-80` | Appointment B at 16:30, owner grace 15 minutes; earlier customer service is running late | Authorized operator records B's physical arrival at exactly 16:45 | Check-in is timely and No-Show ineligible. If no check-in is recorded and deadline passes, normal existing No-Show policy still applies; actual barber delay does not reset clock. |
| `AC-BA5-81` | Customer has a previously confirmed appointment on the same barber/calendar | A walk-in asks an operator for a conflicting interval or priority | Operator cannot confirm the overlapping reservation or silently displace the customer; walk-in requires a valid new slot. |
| `AC-BA5-82` | B is checked in but still waiting after its 16:30 scheduled start because barber ran late | B or staff requests ordinary cancel/reschedule at 16:35 | Existing strict `BA-D-010/023` cutoff still blocks the ordinary action; only separately approved state/recovery operations remain. This is a documented pilot usability risk, not an endorsement of a new exception. |
| `AC-BA5-83` | B has an online booking with appropriate fresh-OTP access | B checks personal progress during a delay | Show only authorized most-recent staff-reported state; no exact real-time ETA, other customers' identity or queue ticket number, and no automatic shifting. |
| `AC-BA5-84` | B checked in within grace and the system's No-Show task subsequently executes while the previous barber service still overruns | Automatic task reevaluates B | B cannot be marked absent merely because B's service has not begun; current authoritative check-in prevails. |

**Acceptance catalog:** `AC-BA5-01…84` = **84 written draft acceptance scenarios**, **zero executed**. Newly added `77…84` address the booking promise and the interaction with old rules; previously published `AC-BA5-01…76` remain traceable and subject to a final baseline consistency review. Discussion-only `AC-PROBE-01…04` from §33 are **not** part of the 84.

### 34.3 Latest requirements review — BA-05 before signoff

| Gate / item | Result after decision | Why it matters / authority |
|---|---|---|
| `BA05-Q06-TURN-PRIORITY` and `CR-BA-001` | **CLOSED by `BA-D-026`** | Option A approved; no standalone queue system introduced. |
| `BA05-Q02-START` method and numeric increment | **CLOSED for G=15 and fixed-start method** | `BA-D-024/025`; exact grid anchor/local-day interpretation, overnight intervals and *whether* any buffer exists remain specification questions; do not silently impose one. |
| No-Show / check-in / ordinary change cutoffs on delay | **RECONFIRMED — no policy reset** | `BA-D-006/007/010/019/020/023/026`; protected checked-in status; no after-start exceptions. |
| Schedule changes / saved price and duration / concurrency | **RECONFIRMED** | `BA-D-021/022`; no silent displacement or repricing; simultaneous writes still require testing. |
| `BA05-Q05-COMMERCIAL` | **OPEN — MATERIAL** | What tenant users, public booking and **already confirmed customer commitments** can do when a manually tracked subscription expires; don't delete data or strand customers by inference. |
| `BA05-Q05-DATA` | **OPEN — MATERIAL** | Minimum identifying name needed for assisted booking, purpose/access boundaries, retention/deletion decisions, correction history, tenant closure and incident response; no invented durations or consent/legal claims. |
| Real pilot and outgoing mail delivery | **NOT VALIDATED** | Evidence gate before first live customer test; cannot claim operational success or email delivery. |
| Overall Requirements Baseline | **CANDIDATE / NOT APPROVED** | Founder signoff on resolved policy, commercial/privacy choices, and full consistency review needed. |

**Targeted follow-up proposal (NOT APPROVED): Subscription expiry.** The simplest customer-protective operating direction is to block **new reservations** while keeping already confirmed bookings viewable and capable of normal fulfillment/check-in/progress until completed or otherwise legitimately resolved; owner/platform access for resolving existing commitments must be specified. Competing direction is immediate suspension of all booking operations. Neither policy has been authorized by `BA-D-026` and none should be implemented from this analyst proposal.

### Change log — v2.8

- **2026-12-12:** Approved founder Option A for `BA-05.12`; added `E-BA-027 / BA-D-026`, settled turn-priority `CR-BA-001` without a new queue engine, reconciled scheduled-start cutoffs with customer waiting, added `BR-TURN-01…06`, `FR-TURN-01/02`, `QR-TURN-01`, and `AC-BA5-77…84` (84 written, zero executed). Classified subscription lapse and minimum client data/retention as material BA blockers. Updated companion Requirements Baseline Candidate to v0.8; no system architecture or implementation approved.


## 35. BA-05.13 — Protect Confirmed Bookings on Ordinary Subscription Expiry (2026-12-13)

### 35.1 Founder evidence, decision authority and exact boundary

- **Evidence `E-BA-028` — FOUNDER EXPRESS APPROVAL (DECIDED):** After being offered **Option A, protect existing confirmed bookings, suspend new reservations, keep limited staff access necessary to fulfill existing appointments, do not remove data on subscription expiration alone**, versus Option B, full suspension, founder stated: “أتفق معاك ي عربااوي، نعتمد A”.
- **Decision `BA-D-027` — APPROVED:** For an **ordinary lapse/expiry/nonrenewal of the manually administered SaaS subscription**, the tenant must cease confirming **new** bookings in all channels while keeping already confirmed customer commitments intact, and must allow necessary limited, authorized operating access to run those commitments through valid lifecycle states. No deletion solely because the subscription ended.
- This choice relates to normal commercial expiry. **It does not authorize a specific policy for fraud, severe security compromise, abuse, or regulatory/legal holds**, which may demand different controls. Do not copy ordinary-lapse behavior automatically into an emergency platform lock.
- **What the founder did NOT decide in this reply:** whether a pre-start guest self-cancellation and especially **rescheduling** is permitted while expired; whether the public storefront remains visible; exact renewal/re-activation grace, data retention/deletion window, tenant-closure workflow or platform staff support model. Items below distinguish minimal derived safeguards from these OPEN decisions. No integrated billing, payment gateway, paid-message provider, or subscription automation is approved.

### 35.2 Approved rules and conservative implementation-neutral safeguards

| ID | Business rule / invariant | Classification / source |
|---|---|---|
| `BR-SUB-01` | When a tenant's manually maintained paid/subscribed access lapses through ordinary expiration, its **ability to confirm additional appointments** is suspended across the online site and authorized in-branch assisted channel. Old public slot views do not authorize stale confirmations. | **APPROVED** `BA-D-027`; cross-channel consistency **derived** from `BA-D-001/014/024`. |
| `BR-SUB-02` | Existing confirmed bookings do not automatically become cancelled/No-Show, lose the agreed price/duration, or move when the business subscription expires. | **APPROVED** `BA-D-027`, consistent with `BA-D-021/022/026`. |
| `BR-SUB-03` | The business owner and properly scoped branch operator retain limited capability to **view and run already committed appointments**: staff check-in, in-service/completed updates, and lawful normal no-show/correction paths. Staff still cannot cross branch/tenant authority, override no-overlap, or bypass post-start restrictions. | **APPROVED limited fulfillment direction** `BA-D-027`; scope constrained by `BA-D-001/008/019/020/023`. |
| `BR-SUB-04` | Expiry **alone** does not trigger deletion of appointments or customer information. Future retention, closed-tenant handling and authorized deletion require an explicit privacy/data-policy decision. This does not imply indefinite retention. | **APPROVED non-deletion at lapse** `BA-D-027`; retention **OPEN** `BA05-Q05-DATA`. |
| `BR-SUB-05` | After authorized commercial reactivation, new bookings can be accepted subject to all normal validity checks; reactivation neither re-creates expired/past booking opportunities nor changes old confirmed booking terms. | **Derived consistency safeguard** from `BA-D-027`; timing/eligibility workflow **OPEN**. |
| `BR-SUB-06` | A user cannot bypass commercial booking suspension by using another booking channel, a stale displayed slot, delayed email verification or competing confirmations; no false confirmation may occur. | **Derived safety invariant** from `BA-D-014/024/027`. |
| `BR-SUB-07` | Online billing, automated collection, subscription auto-renewal and arbitrary role-based exception builders remain **outside first MVP**; a manually controlled subscription state is adequate for the BA direction. | **DECISION-BACKED scope** from Discovery + `BA-D-027`. |

**Explicit unresolved distinction:** An **already confirmed** booking is protected. A **reschedule** may consume a **new future slot** and therefore may conflict with the rule to stop *new* reservations. The founder's choice does not by itself decide whether to deny all rescheduling on lapse, permit limited shifts within existing commitments, or handle exceptions. Similarly, online-customer self-cancellation of an existing booking can release capacity without creating new demand, but needs explicit customer-access treatment. The conservative design handoff must carry `BA05-Q05-COMMERCIAL-DETAILS` as **OPEN**, not invent permissions. Any false-No-Show recovery that needs **creating a different new booking** likewise requires consistent policy or an authorized exception; existing-customer restoration without displacement remains under `BA-D-008`.

### 35.3 Candidate functional and quality requirements — NOT baseline-approved

| ID | Candidate requirement / desired behavior | Related rule | Status |
|---|---|---|---|
| `FR-SUB-02` | Reject and refrain from confirming new online and in-branch bookings for an ordinarily expired tenant, including while a pending OTP flow or concurrent confirmation completes; do not advertise a successfully confirmed reservation on failure. | `BR-SUB-01/06` | **DRAFT, decision-backed**; `AC-BA5-85/86/92` |
| `FR-SUB-03` | Preserve previously confirmed bookings and allow authorized owner/branch-scoped staff sufficient limited appointment view, check-in, valid service progress, completion and normal No-Show operation after lapse. | `BR-SUB-02/03` | **DRAFT, decision-backed**; `AC-BA5-87…89` |
| `FR-SUB-04` | Support authorized manual reinstatement of new-booking eligibility without changing existing booking agreements or restoring cancelled/past slots; operational timing and platform authority to be finalized. | `BR-SUB-05/07` | **DRAFT derived**; `AC-BA5-91` |
| `QR-SUB-01` | Ordinary subscription lapse must be non-destructive to booking/customer records; enforce access boundaries and preserve coherent state transitions, even with simultaneous expiry and booking requests. | `BR-SUB-02/03/04/06` | **DRAFT quality safeguard**; `AC-BA5-90/92` |

**No mechanism chosen here:** database flags, state machine diagrams, access middleware, expiration jobs, notification transport, account UI, and exact retention controls are downstream design/privacy work, not product decisions.

### 35.4 New acceptance scenarios `AC-BA5-85…92` — WRITTEN, NOT EXECUTED

| ID | Given | When | Then |
|---|---|---|---|
| `AC-BA5-85` | Tenant expires normally; public online booking interface was visible | Guest requests and attempts to confirm a new online reservation | No new confirmed reservation is created; no false success appears, even if a start looked available earlier. |
| `AC-BA5-86` | Tenant is ordinarily expired; owner/authorized branch operator has a valid login | Operator tries to add an in-branch guest booking | New confirmation is refused; operator permissions cannot override ordinary subscription suspension. |
| `AC-BA5-87` | Customer confirmed haircut at agreed price, duration, barber and start **before** tenant expired | Expiry is applied | Existing booking remains committed with same agreement; no auto-cancel, auto-No-Show or calendar displacement solely for lapse. |
| `AC-BA5-88` | Active previously confirmed booking and tenant now expired; operator assigned to that branch | Customer arrives; operator checks in, starts and completes service | Authorized ordinary lifecycle processing succeeds without granting new-booking privilege or access to another branch. |
| `AC-BA5-89` | An older appointment reaches No-Show deadline or a wrong No-Show is recorded while business subscription is expired | Authorized staff processes the existing appointment under already-approved rules | No-Show boundary and reasoned correction remain safe; no displacement of another booking; creating a **replacement new booking** stays subject to explicit unresolved lapse-reschedule/exception policy. |
| `AC-BA5-90` | Business subscription expires without a separate authorized tenant-deletion workflow | Platform/user inspects existing records and privacy boundaries | Subscription expiry itself has not deleted prior booking/customer records; access remains tenant-/branch-scoped. No indefinite retention period inferred. |
| `AC-BA5-91` | Commercial access is manually reactivated by authorized platform process | New booking is requested | New confirmation is eligible again only if normal hours, grid, verification, service and overlap checks pass; old bookings remain unchanged. |
| `AC-BA5-92` | Online guest was verifying email while subscription was active and lapse occurs before final confirmation | Guest submits valid OTP and tries to confirm | Authoritative lapse status is rechecked at final commit; no booking is confirmed while expired; competing actions cannot bypass the restriction. |

**Scenario count:** `AC-BA5-01…84` prior + `AC-BA5-85…92` new = **92 written draft acceptance scenarios; ZERO executed**. These are analyst-specified expected behaviors, not tested system evidence.

### 35.5 Traceability and remaining release gates

`E-BA-028` → existing commercial continuity need (`BQR-01/02/03`, previously approved tenant subscription packaging) → `BA-D-027` → `BR-SUB-01…07` → draft `FR-SUB-02…04`, `QR-SUB-01`, existing `FR-SUB-01`, `FR-BKG-01/02/03`, `FR-OPS-01…03`, `QR-CONS-01/QR-SEC-01` → `AC-BA5-85…92` → future design/QA verification.

| Gate | Status after `BA-D-027` | Detail |
|---|---|---|
| `BA05-Q05-COMMERCIAL` | **CORE LAPSE DECISION CLOSED; DETAILS OPEN** | New confirmations stop; already confirmed protected/fulfillable; no expiry-only deletion. Still clarify self-cancel/reschedule treatment, exactly which guest/staff read actions remain permitted, authorized manual reactivation/access, and whether an expired business retains a public catalogue. |
| `BA05-Q05-DATA` | **OPEN / material** | Minimal display name, collected contact purpose, access audit, business/platform responsibilities, customer correction, retention/deletion and closure/incident policy; obtain appropriate legal/privacy review before production. |
| `BA05-Q02-START` | **PARTIAL** | 15-minute starts approved. Grid anchoring and cross-midnight handling if relevant, as well as whether any additional buffer exists, remain specification decisions; avoid guessing. |
| End-to-end BA requirement review / signoff | **NOT APPROVED** | Baseline candidate v0.9 next; pilot validation and email delivery remain unverified; no coding or System Design phase authorization from this one approval. |

### Change log — v2.9

- **2026-12-13:** `E-BA-028 / BA-D-027` founder selected Option A for ordinary manual-subscription expiration. Defined `BR-SUB-01…07`, draft `FR-SUB-02…04`, `QR-SUB-01` and eight new unexecuted acceptance cases `AC-BA5-85…92`. Preserved prior booking rules, separated decided core lapse behavior from unapproved cancellation/rescheduling/data-retention rules, and left Requirements Baseline approval ON HOLD pending concentrated BA review.


## 36. BA-05.14 — Minimum customer display name for both booking channels (2026-12-13)

### 36.1 Evidence and approved decision

- **`E-BA-029` — EXPLICIT FOUNDER APPROVAL (DECIDED):** In response to the exact Option A question, *“كل حجز لازم يكون فيه اسم بسيط يعرف بيه المسؤول الزبون... مش لازم الاسم القانوني الكامل... هل نعتمد A؟”*, the founder answered: **“أنا أتفق معاك ي عربااوي، نعتمد A”**.
- **`BA-D-028` — APPROVED:** Every **new** online or authorized in-branch appointment must include a **customer-provided simple display name** sufficient for branch staff to recognize/reference the booking. This is not a legal identity verification requirement. A single ordinary name (e.g., “أحمد”) can be acceptable; no mandatory surname, state identity number, national ID scan or birth date is authorized.
- Preserve approved contact rules exactly: **mobile required in both channels** (`BA-D-013`); **email required and email-possession OTP verification before online confirmation** (`BA-D-014`); in-branch email remains optional and need not be verified; online-originated new management sessions use **fresh email OTP** (`BA-D-016`). The display name is **never** a password or substitute for email proof, and duplicate names are possible.
- **Scope:** Required field applies prospectively to new confirmations, not a unilateral cancellation of earlier confirmed bookings. Do not impose an account-registration flow, identity-document capture, CRM/marketing subscription, customer-wide record merge or guest self-service for assisted bookings. **No extra customer data fields are approved by this choice.**

### 36.2 Business rules and derived minimum safeguards

| Rule ID | Rule | Authority / classification |
|---|---|---|
| `BR-DATA-01` | Before confirming a new appointment **from either channel**, the guest/assisting staff supplies a **nonempty human-readable customer display name** for identifying the appointment in authorized branch operations. No legal full-name verification is required. | **APPROVED** `BA-D-028`; input sanity **derived requirement**. |
| `BR-DATA-02` | Name must **not** replace the mobile/email fields or online OTP; a matching name alone grants no access, alteration or ownership of a booking. | **APPROVED consistency** `BA-D-012…016/028`. |
| `BR-DATA-03` | A name is a display label, not a unique person identifier; customers with identical names must not be automatically merged or given each other's access. | **Necessary privacy/correctness safeguard**, derived from `BA-D-001/012/016/028`. |
| `BR-DATA-04` | Staff can see the name only in appointment information they are authorized to handle in their business and branch; public progress or unrelated guest views must not disclose it. | **Required access safeguard** `BA-D-001/004/015/016/028`; scope within existing roles. |
| `BR-DATA-05` | Do not require government ID, full legal name, birth date, compulsory customer account, or marketing consent as a prerequisite for MVP booking. This decision adds one display field, **not** those features. | **Approved minimum-data intent** `BA-D-028`; broader data processing policy **OPEN**. |
| `BR-DATA-06` | A subscription's ordinary lapse does not erase booking names/contact or invalidate previous confirmations; deletion/retention timing, closure, correction authority, staff activity logs, lawful use, and incident handling remain undecided. | `BA-D-027` and **OPEN** `BA05-Q05-DATA` — not an indefinite-retention approval. |

**Policy interpretation:** A chosen informal name can be accepted without demanding proof of legal identity. Data validation must reject blank/whitespace-only labels and support the languages of the intended storefront; exact length and abuse-prevention thresholds belong to System Design/security review, not invented BA business limits. The approved policy requires **a name**, not a unique verified identity. Do not silently make telephone possession a verified condition.

### 36.3 Candidate requirements — MUST draft; no final baseline approval

| Requirement ID | Candidate requirement | Trace / status |
|---|---|---|
| `FR-DATA-01` | Collect a nonempty display name on **every new online and in-branch booking**; reject confirmation without it, independent of mobile/email channel rules. | `BA-D-028`, `BR-DATA-01/02`; DRAFT, `AC-BA5-93…95`. |
| `FR-DATA-02` | Show the booking display name to correctly scoped staff for recognition/check-in without making it public or equivalent to identity proof. | `BA-D-001/007/016/028`, `BR-DATA-03/04`; DRAFT, `AC-BA5-96…99`. |
| `QR-DATA-01` | Guest/staff data visibility must honor tenant/branch/individual-booking authority; matching names must not produce data merging, access escalation or disclosure. | `BA-D-001/012/015/016/028`, `BR-DATA-02…04`; DRAFT, `AC-BA5-96…99`. |

**Requirement boundary still OPEN:** data correction and audit trail, exact retention/deletion window, tenant closure/export, legitimate use and marketing permissions, and privacy/legal owner. Do not mark privacy signoff completed because name was approved.

### 36.4 New acceptance scenarios `AC-BA5-93…100` — written, NOT executed

| ID | Given | When | Then (expected invariant) |
|---|---|---|---|
| `AC-BA5-93` | An otherwise valid online booking has mobile, verified email and an eligible time | Customer submits an empty/whitespace-only display name | Confirmation is refused and no confirmed appointment is created. |
| `AC-BA5-94` | Authorized branch operator is making an assisted in-branch booking with required mobile; email is absent | Operator tries to confirm without any display name | Confirmation is refused for missing name, **not** for missing optional email. |
| `AC-BA5-95` | Customer enters a nonempty simple name (including a single given name), plus all required channel-specific contacts | Booking is confirmed by the channel's approved flow | Name is retained as the appointment display name; no legal surname, identity document or account is demanded. |
| `AC-BA5-96` | An outsider knows a customer's display name and mobile number but has no valid authorized booking access | Outsider attempts guest management or another booking's lookup | Name/phone alone is not authorization; existing email-OTP/booking-scope and role checks still apply. |
| `AC-BA5-97` | Two unrelated customers both use display name “أحمد” | They have bookings in the same or different branches | Booking identity, contact fields, statuses and guest-access boundaries remain distinct; no automatic merge or cross-access. |
| `AC-BA5-98` | An operator has booking access only for Branch A | Operator tries to view the display name of a customer booked exclusively in Branch B or another tenant | Access is denied; name is not leaked through booking lists, search or progress. |
| `AC-BA5-99` | One online guest is viewing their own booking/progress through valid booking-scoped access | Another customer's booking is pending or being served | The guest sees no other customer's name or phone/email, regardless of relative turn/order. |
| `AC-BA5-100` | A previously confirmed appointment exists when the new display-name requirement takes effect | Existing appointment is processed or business subscription lapses | No automatic cancellation, data deletion or forced identity-document submission occurs solely due to this new field policy. |

**Count:** Previous `AC-BA5-01…92` plus `AC-BA5-93…100` = **100 written draft acceptance scenarios; ZERO executed.** New test cases are expected behavior for future QA, not evidence of an implemented system.

### 36.5 Traceability, requirements review and remaining decisions

`E-BA-029` → `BA-D-028` → `BR-DATA-01…06` → draft `FR-DATA-01/02`, `QR-DATA-01`, existing `FR-BKG-01/02`, `FR-OPS-01`, `FR-AUTH-01`, `FR-ACCESS-01`, `QR-PRIV-01` → `AC-BA5-93…100` → future System Design/QA.

| Gate | Status after BA-05.14 | Still needed |
|---|---|---|
| Minimum booking display name | **CLOSED via BA-D-028** | All new bookings require a simple name, not verified legal identity. |
| `BA05-Q05-DATA` overall | **PARTIAL / MATERIAL OPEN** | Define permitted customer-data uses and staff purpose/scope, correction/audit accountability, records retention/deletion/closure, privacy owner and applicable legal review; no invented retention years. |
| Normal-expiry residual access | **OPEN** | Whether existing guest online cancellations/progress remain available while tenant expired, and treatment of attempted rescheduling; reactivation/read policies. |
| Minor booking-grid policy | **PARTIAL OPEN** | 15-minute fixed starts decided; grid anchor, overnight behavior where relevant and explicit buffer policy not yet confirmed. |
| Baseline authorization and pilot | **NOT APPROVED / NOT EXECUTED** | Focused founder policy signoff, final consistency check, then BA-06 handoff; real pilot and OTP deliverability still unverified. |

### Change log — v2.10

- **2026-12-13:** Founder approved **BA-05.14 Option A** (`E-BA-029 / BA-D-028`), requiring a simple guest display name on all new online and in-branch bookings; non-legal, not a verification credential. Added `BR-DATA-01…06`, candidate `FR-DATA-01/02`, `QR-DATA-01`, and eight unexecuted acceptance scenarios `AC-BA5-93…100`. Updated the requirements companion to v0.10. Closed minimum-name question **only**; privacy/retention, expiry privileges, minor grid rules and final Requirements Baseline approval remain explicitly OPEN.


## 37. BA-05.15 — Customer Data Purpose Limitation & Deferred Marketing (2026-12-13)

### 37.1 Founder evidence, explicit authorization, and boundary

- **Evidence `E-BA-030` — founder APPROVED Option A:** In response to *“بيانات الزبائن تُستخدم لإدارة الحجوزات والتواصل التشغيلي المرتبط بها فقط ... مفيش إرسال حملات تسويقية باستخدام بيانات الحجز في الـ MVP ... هل نعتمد A؟”*, the founder answered **“أتفق معاك ي عرباوي، خلينا نعتمد A”**.
- **Decision `BA-D-029` — APPROVED:** Personal details gathered for online or in-branch appointments are collected and used to operate bookings and the associated necessary customer communications, not to initiate marketing campaigns, loyalty/CRM targeting or unsolicited promotional contact using booking records in the MVP. The approved minimum contact and guest authentication policies are unchanged. **Marketing/data reuse is deferred** pending its own justification, privacy/legal assessment, and separate informed opt-in/other lawful basis as appropriate to the jurisdiction; booking creation is never an implied marketing subscription.
- **Already-approved access boundaries retained:** owner can access legitimate business/branch booking records within the *same tenant*; an authorized branch operator accesses only assigned-branch booking information necessary for operations; online guest gets only their verified booking data; no data may cross unrelated tenants. The decision does not introduce new marketing opt-ins, bulk campaign sending, general-purpose CRM, contact exports for advertising, analytics/tracking features, or a customer account requirement.
- **Scope clarification:** The business-branded website can continue to publish **public offers/prices/gallery** as approved in Discovery/`FR-WEB-01`. A public offer is different from using someone's booking mobile/email to send targeted campaigns. OTP and strictly service-related booking communications remain permitted; adding automated notification channels not previously approved is NOT authorized by this decision.
- **Limits:** User's approval fixes **purpose and MVP scope**, not an exact retention period, account-closure handling, backup erasure procedure, data-subject request workflow, claim of legal compliance, customer-correction/audit implementation, or incident response policy. These remain explicit review gates.

### 37.2 Decision-backed business rules and bounded safeguards

| Rule ID | Rule / acceptance boundary | Authority & status |
|---|---|---|
| `BR-PRIV-01` | Customer name, mobile, email (where available), appointment details and service status are processed for **booking confirmation, scheduling, arrival/service operation, necessary clarification and authorized correction**; not independent advertising. | **APPROVED** purpose limit `BA-D-029`; actual communication channels stay constrained by `BA-D-013/014/016`. |
| `BR-PRIV-02` | **No CRM/marketing campaigns, promotional use of reservation phone/email, contact-list remarketing, or automatic marketing enrollment** are included in the first MVP. | **APPROVED** scope exclusion `BA-D-029`; future review required. |
| `BR-PRIV-03` | Completing a booking must not require an unrelated marketing opt-in. It does not automatically establish a lawful marketing permission or create a new marketing-subscriber list. | **Derived non-coercion rule** from `BA-D-029`; applicable privacy notice/law remain to validate. |
| `BR-PRIV-04` | Owner sees customer booking information only for their own tenant's legitimate operations; branch operator sees only assigned-branch records needed to carry out booking/check-in/lifecycle actions. No new operator privileges for promotion or unrestricted customer-directory browsing. | **APPROVED** operator scope `BA-D-001` + purpose `BA-D-029`; least-privilege candidate. |
| `BR-PRIV-05` | No sharing, querying or reusing one tenant's customer information for another tenant's marketing or operations; guest booking-scoped online OTP access cannot reveal another person's reservation. | **Security/privacy invariant** derived from `BA-D-001/012/016/028/029`. |
| `BR-PRIV-06` | Public business website content (e.g. service prices, owner-published offers) may be shown openly; showing offers does **not** authorize direct marketing using details taken from a customer's booking. | **Scope reconciliation** with approved Discovery storefront and `BA-D-029`. |
| `BR-PRIV-07` | During ordinary subscription lapse, existing limited appointment-fulfillment operations remain allowed, but lapse provides no license to repurpose stored customer details for promotions. Expiry alone does not delete data. | **APPROVED consistency** `BA-D-027/029`; specific guest rights in lapse still OPEN. |
| `BR-PRIV-08` | Setting retention duration, record deletion/anonymization, tenant closure/export, correction history, access audits, privacy notices, and rights-request workflows needs **separate policy/legal review**. Neither indefinite retention nor immediate erasure is approved. | **OPEN** subdecisions of `BA05-Q05-DATA`; do not conflate with the decided purpose limitation. |

### 37.3 Draft requirements — policy approved, baseline pending

| Requirement | Proposed testable statement | Trace and authority |
|---|---|---|
| `FR-PRIV-01` | Customer contact and appointment records support **necessary reservation/service operation only** in online and in-branch flows; do not implement campaign creation, contact-based advertising, or an automatic marketing-contact list for the MVP. | `BA-D-029`, `BR-PRIV-01…03`, `AC-BA5-101…104` — candidate DRAFT. |
| `FR-PRIV-02` | Owner/operator booking views and lookups show only data necessary for authorized **same-tenant / assigned-branch** appointment operations; the verified online guest sees only their own booking. | `BA-D-001/016/028/029`, `BR-PRIV-04/05`, `AC-BA5-105…107` — candidate DRAFT. |
| `QR-PRIV-02` | No marketing use follows merely from a confirmed booking; tenant/branch/guest data access controls remain effective during active and ordinarily expired subscription states. Public storefront offers do not become direct-marketing authorization. | `BA-D-027/029`, `AC-BA5-103…108` — candidate DRAFT. |
| `TR-PRIV-01` | Before any **live** personal-data use, assign accountable privacy/legal reviewer and validate suitable notices, lawful processing, retention/deletion requests and commercial closure obligations for applicable jurisdiction(s). | Implementation-readiness gate / **OPEN legal review**, not an approved retention number or claim of regulatory compliance. |

**No marketing feature is needed to satisfy this release.** No forced unsubscribe/preferences center has been added, because there is no direct-marketing campaign in first MVP. That does not remove operational-message transparency and email anti-abuse requirements already flagged for System Design and testing.

### 37.4 Acceptance scenarios `AC-BA5-101…108` — written only, NOT EXECUTED

| ID | Given | When | Then — acceptance expectation |
|---|---|---|---|
| `AC-BA5-101` | A guest enters an online booking with name, phone, valid email verification and eligible appointment | The guest does not opt into promotional messages | The guest can still confirm under normal booking rules; no marketing enrollment is implied. |
| `AC-BA5-102` | A staff member creates a valid assisted booking with name and phone, without an email | They confirm the appointment | The booking completes without any advertising consent or automatic marketing subscription; optional email absence remains acceptable. |
| `AC-BA5-103` | A verified guest needs an OTP or essential clarification regarding their booking | System or authorized operator uses customer contact details for that **booking-related** action | The operation is supported as approved; it does not silently create campaign delivery or a promotional-contact preference. |
| `AC-BA5-104` | A tenant owner wants to advertise to all previous booking contacts | The owner looks for a bulk promotional messaging, import-to-marketing-list or remarketing workflow based on appointment records | No such MVP feature exists or is automatically activated; a future release requires a separate decision and lawful use review. |
| `AC-BA5-105` | A branch operator is assigned only to Branch A | They attempt to read Branch B's names/phones/emails or use Branch B's appointments for outreach | Booking data access is denied outside authorized branch, even when both branches belong to the same business. |
| `AC-BA5-106` | A tenant owner is authorized for Business A | They try to view/copy the booking contacts of Business B | Cross-tenant information is not disclosed or reused. |
| `AC-BA5-107` | An online guest has freshly verified their own booking via OTP | They attempt to read another guest's contact details or see identities in progress | Only their booking is returned and unrelated guest identifiers are withheld. |
| `AC-BA5-108` | A branded storefront displays a public service discount while some existing bookings are kept after ordinary subscription lapse | The discount is published or staff fulfill a previously confirmed appointment | Public promotion does not trigger contact-based advertising; subscription lapse does not broaden data use or automatically erase previous booking records. |

**Count:** 100 previously documented cases + 8 = **108 written draft acceptance scenarios; ZERO executed**. A successful implementation is not evidenced yet.

### 37.5 Updated traceability, remaining gates, and handoff boundary

`E-BA-030` → `BA-D-029` → `BR-PRIV-01…08` → proposed `FR-PRIV-01/02`, `QR-PRIV-02`, `TR-PRIV-01`; retained `FR-DATA-01/02`, `FR-BKG-01/02`, `FR-AUTH-01`, `FR-ACCESS-01`, `QR-SEC-01/QR-DATA-01`, `FR-SUB-03` → `AC-BA5-101…108` → later System Design and QA.

| Open/closed BA gate | Status after BA-05.15 | Next action before final baseline/launch |
|---|---|---|
| Minimum guest display name + channel contacts | **CLOSED** `BA-D-013/014/028` | Existing policy retained; no legal-ID requirement. |
| `BA05-Q05-DATA` booking-data purpose, marketing, role/tenant visibility | **CLOSED for policy** `BA-D-001/015/016/029` | Implement and verify restrictions later; staff access specifics undergo quality/security test. |
| `BA05-Q05-DATA-RETENTION` deletion, closure, archival, exit/portability, requests, logs, lawful notices | **OPEN / MATERIAL** | Set bounded data-lifecycle policy, identify privacy/legal owner and applicable obligations; no guessed number of years/days. |
| `BA05-Q05-COMMERCIAL-DETAILS` expired-tenant guest cancellation/reschedule/read and staff privileges once existing commitments fulfilled | **OPEN / MATERIAL** | Explicit policy, no scope inference from `BA-D-027`. |
| `BA05-Q02-START` grid anchoring, cross-midnight, buffer | **PARTIAL OPEN** | Validate simple consistent defaults separately; 15-minute starts approved. |
| Requirements Baseline authority and pilot evidence | **NOT APPROVED / NOT VALIDATED** | Founder complete signoff after targeted decisions; owner/operator pilot and email feasibility not falsely represented as complete. |

### Change log — v2.11

- **2026-12-13:** Founder approved **BA-05.15 Option A** (`E-BA-030 / BA-D-029`): booking-only personal data usage and operational communications, no marketing based on booking contacts in first MVP. Defined `BR-PRIV-01…08`, draft `FR-PRIV-01/02`, `QR-PRIV-02`, `TR-PRIV-01`, eight written acceptance cases `AC-BA5-101…108`. Closed usage/marketing policy, did **not** approve retention/closure or marketing infrastructure, preserved tenant and branch boundaries, normal-lapse protections, and historical decision trail. Updated Baseline Candidate to v0.11; formal signoff remains on HOLD.


## 38. BA-05.16 — Controlled Retention & Deletion after Formal Account Closure (2026-12-13)

### 38.1 Evidence, approved direction and non-approvals

- **Evidence `E-BA-031`:** The founder explicitly responded **“أتفق معاك ي عربااوي، نعتمد A”** to BA-05.16 Option A — *Controlled Retention & Deletion*: after honoring existing bookings and obligations on a requested **permanent business-account closure**, keep eligible data for a limited, approved recovery/export period, then delete or effectively anonymize it subject to legally required preservation.
- **Decision `BA-D-030` — APPROVED (high-level business policy):** Select **controlled, time-bounded retention followed by deletion or de-identification** for data eligible for removal on permanent tenant closure; support a legitimate recovery/export opportunity where appropriate and lawful. Permanent closure and ordinary subscription expiry are distinct events. Business data must not be retained indefinitely merely because a tenant account once existed.
- **Unchanged prior commitments:** `BA-D-027` still protects already-confirmed reservations during ordinary subscription expiry; no expiry-triggered erasure or automatic reservation cancellation. `BA-D-021` protects booked commitments from silent schedule changes; `BA-D-015/016` still constrain guest access by originating channel; `BA-D-029` still bans booking-contact marketing. Permanent closure must not silently wipe an active reservation or override existing customer commitments.
- **This approval does NOT establish:** specific retention length (30, 60, 90 days, etc.), when the retention clock starts, how the tenant requests closure, if/how data are exported, real-time deletion, backup expiration mechanics, customer-initiated deletion-right workflow, legal exceptions by jurisdiction, a privacy notice wording, automatic post-closure reactivation, or a claim of statutory compliance. Those need privacy/legal and product-owner review. An export **capability** and dedicated UI are not automatically MVP features merely because the policy mentions an authorized opportunity for recovery/export.
- **Evidence maturity:** founder business-direction approval only; no external legal counsel opinion, tenant/operator walkthrough, deletion-system prototype, or executed acceptance test has been presented.

### 38.2 Business rules — do not confuse policy intent with technical mechanism

| Rule ID | Business rule / safe boundary | Authority and status |
|---|---|---|
| `BR-RET-01` | **Ordinary subscription lapse is NOT permanent tenant closure**. An expired subscription must not by itself start permanent data purge or silently invalidate protected confirmed appointments. | **APPROVED** `BA-D-027/030`. |
| `BR-RET-02` | Permanent account closure is a **separate deliberate request/event** and cannot be treated as consent to erase or abandon still-outstanding confirmed bookings. Existing customer commitments must be addressed explicitly before final disposition. | **APPROVED direction** `BA-D-030` plus booking integrity `BA-D-021/027`; exact closure-in-progress procedure **OPEN**. |
| `BR-RET-03` | Data associated with a formally closed tenant have a **finite, expressly approved retention/recovery period**, not default indefinite storage. The period's duration, start event and accountable approver are **TBD** before production. | **APPROVED policy direction** `BA-D-030`; numeric parameters **OPEN**. |
| `BR-RET-04` | Following the authorized retention interval, eligible personal/business records are deleted or effectively de-identified; do not preserve identifying data merely for convenience. | **APPROVED policy direction** `BA-D-030`; method, backup lifecycle and final legal schedule **OPEN**. |
| `BR-RET-05` | Preserve narrowly scoped records only where a validated legal or legitimate required retention obligation applies; continued access stays restricted and not repurposed for marketing or tenant-to-tenant reuse. | **APPROVED conditional exception** `BA-D-029/030`; jurisdiction-specific basis and period **OPEN / LEGAL GATE**. |
| `BR-RET-06` | Legitimate recovery/export of eligible tenant information may be supported **during** an authorized window, only after appropriate authorization and legal/privacy checks. No unrestricted branch-operator export, cross-tenant restoration, or permanent online customer account is implied. | **APPROVED policy aim**, product delivery mechanism **OPEN**. |
| `BR-RET-07` | Account-closure, retention and deletion decisions must be reviewable, authorization-bound and free from silent loss or disclosure of unrelated customers' data; no anonymous/phone-only access or cross-brand exposure. | **Derived guardrail** `BA-D-001/012/016/028/029/030`; detailed audit/security method **DESIGN/LEGAL REVIEW**. |
| `BR-RET-08` | Corrections, access requests, deletion-right requests, contractual duties, privacy notice language, security incident exceptions, backup restoration and regulatory obligations require accountable review for the applicable jurisdiction(s) **before live use**. | **OPEN operational/legal gate**, not fully authorized by Option A. |

### 38.3 Candidate requirements and scope boundaries (DRAFT, not baselined)

| ID | Reviewable requirement / condition | Policy trace | Gate |
|---|---|---|---|
| `FR-RET-01` | Distinguish *active*, *ordinary subscription expired*, and *formal closure requested/closed* business conditions so lapse does not accidentally purge protected bookings and a closure request is not silently taken as a completed closure. | `BA-D-027/030`, `BR-RET-01/02` | DRAFT; closure states/workflow detail for System Design plus policy approval. |
| `FR-RET-02` | Do not irreversibly dispose of records necessary for outstanding customer bookings; once closure obligations and all preconditions are resolved, subject eligible records to an approved finite retention then deletion/de-identification policy. | `BA-D-021/027/030`, `BR-RET-02…05` | DRAFT; retention schedule, trigger and lawful exception list OPEN. |
| `FR-RET-03` | Support appropriately authorized, legally permissible information recovery/export **where the finalized policy requires it** during the permitted window; do not grant general data-export powers or invent a new customer account. | `BA-D-001/016/029/030`, `BR-RET-06` | **CONDITIONAL candidate**; method and MVP delivery scope OPEN. |
| `QR-RET-01` | Enforce tenant/branch isolation and protection against unauthorized disclosure, indefinite default personal-data retention and premature irreversible erasure, including backup/archive retention review. | `BA-D-001/027/029/030`, `BR-RET-03…08` | DRAFT; privacy/security verification OPEN. |
| `TR-PRIV-02` | Before production customer-data processing, designate the responsible privacy/legal reviewer and obtain an approved, jurisdiction-appropriate retention schedule, deletion/backup handling, permitted exceptions, closure/rights procedure and customer-facing information. | `BA-D-030`, `BR-RET-03…08` | **REQUIRED RELEASE GATE; NOT COMPLETE**. No invented calendar duration. |

**Explicit exclusions:** This policy does not create automatic deletion on ordinary subscription expiry, a full self-service data portal, guaranteed export/download screen, immediate automatic erasure despite future reservations or lawful holds, dynamic retention editing for every tenant, SMS/WhatsApp messaging, CRM or marketing data reuse.

### 38.4 Acceptance scenario delta `AC-BA5-109…116` — specifications only; ZERO executed

| ID | Given | When | Then — expected verifiable outcome |
|---|---|---|---|
| `AC-BA5-109` | Business subscription expires normally while confirmed future appointments exist | Subscription changes to expired | Existing bookings/data are not deleted as an effect of lapse; approved limited fulfillment continues; new reservations remain blocked under `BA-D-027`. |
| `AC-BA5-110` | Business owner requests permanent closure with confirmed future appointments still unresolved | Closure handling begins | The system/business process does not silently erase bookings or claim all obligations resolved; closure completion is blocked/pending explicit authorized resolution per final closure procedure. |
| `AC-BA5-111` | A permanent closure was validly completed after customer obligations were addressed | An authorized retention interval begins | Eligible records follow a finite configured **approved** window; no ad-hoc indefinite personal-data retention. Numeric length/start trigger remain TBD and cannot be marked verified yet. |
| `AC-BA5-112` | An eligible closed-tenant record reaches the end of a properly approved retention window, with no documented required-retention exception | Retention disposition is due | Eligible identifying data are deleted or effectively de-identified under the approved procedure, with suitable audit evidence; no continued ordinary access or marketing reuse. |
| `AC-BA5-113` | A particular record is covered by a validated legally required retention exception | General account-closure purge occurs | Only justified information remains restricted under the applicable obligation; exception neither expands tenant/operator access nor repurposes data for marketing. |
| `AC-BA5-114` | Authorized business owner seeks legitimate recovery/export inside an approved window | A permitted recovery/export route is used (if included in finalized delivery) | Access is authenticated/authorized and scoped to their own eligible records; no disclosure of other tenants or unauthorized branch data. Exact mechanism is NOT YET CHOSEN. |
| `AC-BA5-115` | An assigned-branch operator or unrelated tenant attempts to access closed-tenant personal data | They try to search, download or restore records outside their rights | Access is refused; closure/lapse creates no privilege escalation or cross-tenant sharing. |
| `AC-BA5-116` | A retention notice, numeric schedule, lawful exceptions, backup handling or privacy/legal approval is still missing | Production go-live approval is requested | The corresponding privacy/data-lifecycle gate is marked **NOT READY**; no claim that a built feature is lawful or verified solely from approving Option A. |

**Authoritative catalog:** `AC-BA5-01…108` already written + 8 new `109…116` = **116 WRITTEN draft scenarios; ZERO executed**. Scenarios contingent on not-yet-approved numbers or methods are not passable until those decisions are recorded. No final QA signoff or implemented behavior is claimed.

### 38.5 Traceability, changed gate status and next review

`E-BA-031` → `BA-D-030` → `BR-RET-01…08` → candidate `FR-RET-01/02/03`, `QR-RET-01`, `TR-PRIV-02` → `AC-BA5-109…116` → privacy/legal signoff and later System Design/QA.

| Gate | Status after BA-05.16 | Needed next |
|---|---|---|
| `BA05-Q05-DATA-RETENTION` — choose data lifecycle policy direction | **CLOSED for APPROVED Option A (`BA-D-030`)** | Preserve controlled finite retention/deletion principle. |
| Retention numeric window, start event, exceptions, backups, closure/export rights and named privacy/legal reviewer | **OPEN — MATERIAL legal/product parameters** | Agree scope/owners and jurisdiction-specific retention/deletion rules before live personal-data handling. |
| `BA05-Q05-COMMERCIAL-DETAILS` — guest/staff cancellation, read, rescheduling during ordinary subscription lapse and reactivation | **OPEN — MATERIAL** | Founder to approve narrow service-continuity policy without contradicting `BA-D-027`. |
| `BA05-Q02-START` — 15-minute grid anchor, cross-midnight hours and optional buffers | **PARTIAL OPEN** | Close proportionate boundaries for build/test; never assume added buffer. |
| Pilot onboarding, email delivery, final Requirements Baseline approval | **NOT COMPLETE** | Review with real owner/operator and validate mail before pilot; require explicit founder baseline signoff. |

**Change impact:** Update `FR-SUB-01…03`, `FR-PRIV-01/02`, `QR-PRIV-01/02`, `TR-PRIV-01` only where necessary to distinguish normal subscription lapse from owner-requested permanent closure. Do not introduce routine automatic purging on lapse, and do not invent customer-facing account deletion or recovery UX. No technical architecture selection in BA.

### Change log — v2.12

- **2026-12-13:** Founder approved **BA-05.16 Option A** for permanent tenant closure (`E-BA-031 / BA-D-030`): after resolving outstanding commitments, use a finite approved recovery/retention window followed by delete/de-identification of eligible data, with validated required-retention exceptions. Added `BR-RET-01…08`, draft `FR-RET-01…03`, `QR-RET-01`, `TR-PRIV-02` and eight unexecuted acceptance scenarios `AC-BA5-109…116`. Retention **policy direction** CLOSED, legal/numeric details and closure/export implementation OPEN. Updated companion Candidate to v0.12; 116 written scenarios total; NO baseline approval.


## 39. BA-05.17 — Limited Access and No Rescheduling During Ordinary Subscription Expiry (2026-12-13)

### 39.1 Evidence, decision and relationship with prior policy

- **Evidence `E-BA-032` — FOUNDER EXPRESS APPROVAL (DECIDED):** After comparing Option A *“Protect, View & Cancel Only”* with Option B allowing rescheduling of existing appointments during ordinary subscription expiry, the founder answered **“أتفق معاك ي عربااوي، نعتمد A”**.
- **Decision `BA-D-031` — APPROVED:** Following an **ordinary subscription lapse**, maintain access needed to honor and monitor *already-confirmed* bookings, including online-guest viewing/latest-known progress and eligible cancellation. **Do not allow a reschedule to consume a new slot until subscription is commercially reactivated**, even if it originates from an older booking. Preserve all previously approved constraints on customer identity, role scope, check-in, state, grace, protected booking price/duration, and post-scheduled-start restrictions.
- This narrows unresolved details from `BA-D-027 / BR-SUB-01…07` and **does not** authorize a generic marketing/customer portal, customer accounts, online billing, promotional access, an exception workflow, or independent in-branch self-service. `BA-D-015/016/023/027/029/030` all remain binding.
- **Distinction:** Ordinary commercial lapse differs from a security/fraud suspension and from permanent tenant closure. The latter's retention rules are governed by `BA-D-030`, not by this policy. The exact manual reactivation authorization/process, storefront state after expiry, post-commitment access window and privacy/legal retention schedule are still OPEN.

### 39.2 Approved business rules and narrow derived safeguards

| Rule | Requirement / invariant | Authority |
|---|---|---|
| `BR-SUB-08` | An existing **online-originated** confirmed booking remains individually viewable during ordinary lapse to its legitimate guest after a **new email OTP** for each new management session; disclose only that booking and latest-recorded progress, never other clients' information. | **APPROVED** `BA-D-031`, within `BA-D-015/016/029`. |
| `BR-SUB-09` | Guest may **self-cancel** an existing online booking during lapse only **strictly before its original scheduled start**, after secure booking-scoped access; a canceled booking cannot be transformed into a new confirmed one during lapse. | **APPROVED** `BA-D-031`, bounded by `BA-D-009/010/023`. |
| `BR-SUB-10` | Authorized owner/operator may view and process existing bookings within their tenant/assigned branch, and may cancel an eligible **in-branch-assisted** booking before scheduled start; normal after-start cancellation stays prohibited. | **APPROVED** limited operation `BA-D-027/031`, `BA-D-001/015/023`. |
| `BR-SUB-11` | **Reject all ordinary rescheduling** (online or staff-assisted) of any existing booking during ordinary lapse, without altering the original booking upon failed attempt. No role/channel/previous-OTP bypass. | **APPROVED** `BA-D-031`. |
| `BR-SUB-12` | While lapsed, no one can commit a **replacement new booking** as part of missed-appointment correction, cancellation, rescheduling or another route. Restore an erroneous No-Show only where its **original commitment** is valid and can be safely restored with the approved reason/availability checks; otherwise record the issue and defer a new alternative until commercial reactivation and necessary customer consent. | **Derived cross-policy safeguard** `BA-D-008/027/031`; details to verify before QA. |
| `BR-SUB-13` | Remaining original appointments can still be checked in, started, completed and handled under the same grace/No-Show and service-progress rules despite lapse; operators never obtain new global/other-branch permissions. | **APPROVED** `BA-D-027/031` plus existing `BA-D-001/004/007/019/020`. |
| `BR-SUB-14` | Renewal/reactivation can restore eligibility for valid future confirmations and ordinary pre-start rescheduling **only after** an authorized active subscription state is in force; no retroactive auto-rescheduling, restoration or resetting agreed historical prices. | **Derived consistency constraint**, `BA-D-022/027/031`; actual reactivation operation remains OPEN. |

**No assumption that every existing booking is indefinitely visible:** once ordinary booking obligations are fulfilled, access scope/closure/retention follows separate approved privacy and account-lifecycle policy; exact operational restriction is unresolved and must be reviewed. Cancel after original scheduled start remains prohibited even where a barber is late, as already approved under `BA-D-023/026`.

### 39.3 Candidate requirements — NOT YET BASELINED

| ID | Intended, reviewable behavior | Trace | Status |
|---|---|---|---|
| `FR-SUB-05` | For ordinarily expired tenants, permit OTP-verified **existing online booking** read/progress and original-booking **cancellation before scheduled start**; deny all rescheduling and new confirmations, preserving old booking on failure. | `BA-D-009/010/015/016/023/027/031`, `BR-SUB-08/09/11` | **DRAFT; decision-backed**, `AC-BA5-117…120`. |
| `FR-SUB-06` | Limit owner/branch staff to assigned existing-booking view and fulfillment, including pre-start operator-assisted cancellation when eligible, without enabling rescheduling, new/replacement booking creation or cross-branch access. | `BA-D-001/008/015/023/027/031`, `BR-SUB-10…13` | **DRAFT; decision-backed**, `AC-BA5-121…123`. |
| `QR-SUB-02` | Consistently enforce lapse gate at the final state transition and during concurrent attempts, without losing prior commitments, revealing unrelated booking data or returning false success. | `BA-D-016/020/021/027/031`, `BR-SUB-11…14` | **DRAFT quality**; `AC-BA5-119/120/123/124`. |

Update existing candidate requirements `FR-SUB-01…04`, `FR-CUS-01/03`, `FR-ACCESS-01`, `FR-OPS-01…03` only for this new **ordinary-lapse-specific restriction**; all previously approved active-tenant booking rules remain unchanged. No cancellation payment refund, notification, fees, or new UX is authorized.

### 39.4 Acceptance scenarios `AC-BA5-117…124` — WRITTEN, NOT EXECUTED

| ID | Given | When | Then — expected outcome |
|---|---|---|---|
| `AC-BA5-117` | Tenant is ordinarily expired; an existing online booking is confirmed and belongs to a guest with verified email | Guest starts a new management session and successfully completes fresh email OTP | Guest can view **their own existing booking** and latest recorded progress only; no other guest/tenant bookings are visible. |
| `AC-BA5-118` | Online appointment was confirmed before lapse and its **original scheduled start is still in the future** | Correctly OTP-verified guest requests cancellation while expired | Existing booking is canceled under pre-start policy; no replacement booking or later slot is created. |
| `AC-BA5-119` | Existing online booking is confirmed, subscription is expired and start is in the future | Guest uses an authenticated management session to reschedule | Request is refused due to lapse; original booking remains unchanged and confirmed; no new slot is consumed. |
| `AC-BA5-120` | Existing online booking is in the past or exactly at booked start, but barber has not yet started service | Guest attempts self-cancel during ordinary lapse | Ordinary cancellation is refused under pre-existing strict post-start rule; lapse does not introduce override. |
| `AC-BA5-121` | In-branch-originated appointment was confirmed before lapse and has not reached scheduled start | Assigned branch operator requests assisted cancellation | Authorized pre-start cancellation succeeds under normal rules; no independent guest link/QR is issued; no rescheduling/new slot allowed. |
| `AC-BA5-122` | Existing confirmed appointment remains valid while ordinary subscription expires | Scoped operator checks in an arrived guest, records service progress/completion or handles eligible No-Show | Legitimate lifecycle processing remains available; original booking data and approved rules remain intact, without booking creation. |
| `AC-BA5-123` | Booking was wrongly marked No-Show during ordinary lapse | Authorized operator requests restoration or a replacement alternative | Safe restore of **original eligible slot** may occur with reason if feasible; creation of replacement/new booking is refused until renewal; never displace another confirmed customer. |
| `AC-BA5-124` | Two requests race across a lapse transition: booking reschedule/new confirmation and guest cancellation or operations | They reach final state validation | At most authorized cancellation/fulfillment on existing booking can commit; no new or rescheduled booking is confirmed while expired; data/branch isolation and coherent state preserved. |

**Acceptance coverage totals:** `AC-BA5-01…116` earlier + `117…124` = **124 written draft scenarios; ZERO executed**. Tests include policy expectations, not proof of working code, compliance or successful live pilot.

### 39.5 Traceability, remaining gates and next step

`E-BA-032` → `BA-D-027/031` → `BR-SUB-01…14` → draft `FR-SUB-02/03/04/05/06`, `FR-CUS-01/03`, `FR-ACCESS-01`, `QR-SUB-01/02`, `QR-CONS-01` → `AC-BA5-85…92/117…124` → later System Design & QA.

| Gap / gate | Current assessment | Next required review |
|---|---|---|
| `BA05-Q05-COMMERCIAL-DETAILS`: view/cancel/reschedule for existing bookings during ordinary lapse | **CLOSED for customer/staff access to existing appointments and the no-rescheduling rule** (`BA-D-031`). | Keep narrow role/channel enforcement; no reopened policy by inference. |
| Authorized manual commercial reactivation and access after all existing booking obligations complete | **OPEN — bounded operations** | Agree who can reactivate and how expired tenants are handled once no active commitments remain; do not give indefinite general portal access. |
| Storefront visibility during expiry and separate emergency/security suspension | **OPEN**, not implied by ordinary-expiry decision | Clarify only if relevant to MVP user journey; security override is separate. |
| `BA05-Q02-START` grid origin, cross-midnight availability and buffers | **PARTIAL — fixed 15-minute starts APPROVED** (`BA-D-024/025`), finer rules OPEN | Short final operator review; do not silently add setup buffers or late-start acceptance. |
| `BA05-Q05-DATA-RETENTION` numeric window, start trigger, exceptions, backups, closure rights and accountable privacy/legal signoff | **OPEN release-blocking inputs**, controlled-retention direction approved (`BA-D-030`) | Obtain preproduction approval for actual jurisdictions; no guessed retention period. |
| Pilot operator walkthrough, mail deliverability and founder Requirements Baseline signoff | **PENDING / NOT DONE** | Review versioned requirements, classify remaining assumptions and launch gates; then BA-06 handoff. |

**Change log — v2.13:** 2026-12-13, founder approved Option A for BA-05.17 (`E-BA-032/BA-D-031`), narrowing normal-expiry permissions to existing booking view/eligible cancellation/fulfillment, prohibiting all rescheduling or replacement booking confirmations until renewal. Added `BR-SUB-08…14`, draft `FR-SUB-05/06`, `QR-SUB-02`, and eight unexecuted acceptance scenarios `AC-BA5-117…124`. Updated Candidate v0.13; **baseline remains NOT APPROVED**.


## 40. BA-05.18 — Clock-Aligned 15-Minute Appointment Start Grid (2026-12-13)

### 40.1 Decision, context, and evidence

- **Founder evidence:** in this conversation the founder expressly approved **Option A** following the question about a branch opening at **10:10** and the contrast between wall-clock aligned starts and starts anchored to branch opening.
- **Evidence ID:** `E-BA-033` (explicit founder approval; NOT a completed operator interview, experiment or live deployment).
- **Decision ID:** `BA-D-032` — **APPROVED, business policy**. The start-time grid for each applicable branch/business-local scheduling view uses **15-minute, clock-aligned starts** at minutes **00 / 15 / 30 / 45**. The earliest eligible start is the first grid point **at or after** effective opening/available time; do not backdate into closed or unavailable time.
- **Illustration (not real shop data):** if the branch opens at **10:10**, candidate starts begin **10:15, 10:30, 10:45…**, but an individual start is confirmable only if its selected service interval fits **entirely** within the effective branch and eligible barber's available time and does not conflict with an existing committed reservation.
- **Reaffirmed, not modified:** `BA-D-024` fixed starting intervals; `BA-D-025` initial increment 15 minutes; `BA-D-003/017/022` standard expected and agreed duration per service, including composite service; `BA-D-002/011/018/021` barber eligibility, Fair Rotation, work-hour constraints and protected existing appointments; `BA-D-026` planned appointment + turn-aware execution without a guaranteed real-time finish; `BA-D-007/019/020` check-in and grace boundary; `BA-D-027/031` no new/rebooked slot during ordinary subscription lapse.

### 40.2 Business rules and bounded design inferences

| ID | Rule / testable intent | Status and authority |
|---|---|---|
| `BR-SLOT-06` | The initial MVP start grid is aligned to quarter-hours of the applicable branch-local clock: `HH:00`, `HH:15`, `HH:30`, `HH:45`. A candidate start need **not** coincide with the branch's opening minute. | **APPROVED** `BA-D-032` (with step `BA-D-025`). |
| `BR-SLOT-07` | The first permitted offered start is the first aligned grid point **at or later than** effective branch and assigned barber availability; if no full reservation can fit, do not offer that slot. | **APPROVED intent** `BA-D-032` + **derived eligibility safeguard** `BA-D-018/024`. |
| `BR-SLOT-08` | A start on the grid is only a **candidate**. Online and assisted confirmations must validate the full fixed committed duration, applicable schedule, selected barber eligibility, non-overlap and tenant/subscription rules at commit time. | **Derived consistency safeguard** `BA-D-002/017/021/024/027/031/032`. |
| `BR-SLOT-09` | The same grid applies to self-booked and authorized assisted bookings; no special off-grid owner/operator bypass has been approved for MVP. | **APPROVED scope** `BA-D-024/032` plus `BA-D-001` role boundary. |
| `BR-SLOT-10` | Actual haircut service may overrun the **planned** end without being forcibly stopped or causing automatic downstream shifting; grace timing remains anchored to the guest's original scheduled start. | **Unchanged approved** `BA-D-005/020/023/026`; this decision is **not a queue-engine change**. |

**Material limits not authorized by this answer:** a mandatory break/setup buffer, different per-barber start grids, an off-grid operator exception, an exact countdown/wait-time guarantee, a new overnight/24-hour scheduling capability, or automatic crossing-midnight booking acceptance. The applicable **branch-local civil-time definition**, DST and midnight schedule representation belong to System Design verification; any *new policy meaning* found there returns for founder/operator approval. An owner-published schedule that extends past midnight must not be interpreted arbitrarily, nor should appointments be accepted when full availability cannot be demonstrated.

### 40.3 Candidate requirements (remain DRAFT, not baselined)

| Requirement | Updated reviewable behavior | Authority / evidence |
|---|---|---|
| `FR-SLOT-01` (revised) | Offer potential starting times every **15 minutes aligned to local clock quarter-hours**; take the first allowed aligned start at/after effective opening; confirm only full-duration eligible service intervals. | `BA-D-024/025/032`; `BR-SLOT-06/07`; `AC-BA5-125…128`. |
| `FR-SLOT-02` (retained) | Apply final atomic/equivalent conflict protection when a candidate is confirmed or rescheduled; a visible grid start does not guarantee a commit. | `BA-D-024/032`, `BR-SLOT-08`; `AC-BA5-129/131`. |
| `FR-SLOT-03` (revised wording) | Same start-grid eligibility for all booking channels/authorized staff; do not infer a special off-grid appointment. | `BA-D-001/024/032`, `BR-SLOT-09`; `AC-BA5-130/132`. |
| `QR-TIME-01` (new candidate) | Correct time-zone/day boundary handling and stable presentation are required for supported pilot branch schedules; daylight-saving and overnight scenario coverage to be selected by actual pilot jurisdictions and operating hours. | Derived quality/verification need, **not** approval of expanded operational hours. |

### 40.4 Added acceptance specifications `AC-BA5-125…132` — NONE EXECUTED

| ID | Given | When | Then |
|---|---|---|---|
| `AC-BA5-125` | Branch available from **10:10** and a barber can cover a selected service; clock-aligned G=15 | Guest or staff requests available starts | **10:15** is first possible grid start, followed by 10:30; **10:10** is not offered as a booking start. |
| `AC-BA5-126` | Branch and barber are available from exactly **10:00** and the service fully fits | Start candidates are calculated | **10:00** may be offered; alignment is inclusive of opening time. |
| `AC-BA5-127` | Branch opens **10:10** or assigned barber begins at **10:20** | Guest requests 10:00 or barber's first start | **10:00** is unavailable when branch closed; barber with 10:20 start has **10:30** earliest possible aligned start, if full service fits. |
| `AC-BA5-128` | A proposed **10:45** start with standard 40-minute service would finish after the effective available window | Customer attempts to confirm it | Candidate is rejected even though 10:45 lies on the grid; full duration is required. |
| `AC-BA5-129` | Barber has an existing confirmed reservation covering part of **10:15–10:55** | Another online customer requests overlapping 10:30 start | Overlapping candidate is not confirmed; previous reservation remains unchanged. |
| `AC-BA5-130` | Authorized branch operator uses staff booking for a client who walks in at **10:10** | Operator requests immediate off-grid 10:10 start | Off-grid booking cannot be confirmed; same valid quarter-hour candidates/availability rules apply. |
| `AC-BA5-131` | Online guest and in-branch operator both see **10:30** for the same barber | They independently confirm in parallel | At most one incompatible confirmation succeeds; no overlapping confirmed reservations. |
| `AC-BA5-132` | Two branches have different opening times, but same adopted 15-minute grid policy | Guest checks each branch's slots | Grid minutes stay **00/15/30/45**, while only full-duration starts inside each distinct branch/barber effective availability are eligible; branch isolation remains intact. |

**Result:** `AC-BA5-01…132` = **132 WRITTEN acceptance specifications; ZERO executed**. They are not evidence of successful implementation. A further overnight/DST acceptance scenario cannot be made passable without clarifying the actual pilot schedule and supported jurisdiction.

### 40.5 Consolidated BA closeout — stop micro-feature decisions

| Category | Status after `BA-D-032` | Downstream action / owner |
|---|---|---|
| **Clock grid** | **CLOSED:** fixed 15-minute start step and quarter-hour wall-clock anchor. | System Design implements policy; QA tests `125…132`. |
| **Appointment meaning** | **CLOSED:** scheduled appointment, turn-aware real execution; not queue-ticket / guaranteed start. | Pilot owner/operator walkthrough; no new business flow unless evidence warrants. |
| **Optional service buffer** | **NOT APPROVED:** no automatic extra buffer requirement authorized; standard committed duration remains the source of planned slot use. | System Design must not invent extra buffer. If operational buffers matter, return a narrow policy change request. |
| **Overnight / daylight saving / clock locale** | **CONDITIONAL / operational validation:** actual supported branch hours and location/time-zone behavior still need design QA. | Systems team records supported cases, verifies with pilot operator; return only material policy conflict. |
| **Expired tenant reactivation, storefront visibility, after-last-booking access** | **OPEN business/ops details** despite `BA-D-027/031` base policy. | Founder/platform operations approve a **single bounded policy bundle**. |
| **Formal closure / data retention timing, backups, lawful exceptions, access requests** | **APPROVED direction, OPEN legally material parameters** (`BA-D-030`). | Responsible privacy/legal reviewer approves before personal-data pilot/production; do not invent a default 30/90-day duration. |
| **Operator walkthrough, email deliverability, pilot participation** | **NOT VERIFIED**; founder decisions are not customer evidence. | Pilot readiness owners verify; not proof of requirement failure or execution success. |
| **Requirements Baseline and BA-06 handoff approval** | **NOT SIGNED OFF** | Present condensed final review bundle and request explicit founder signoff after classifying open gates. |

**Disposition:** Prepare a concise **BA-06 Handoff Review Draft** from the current authoritative policy, catalog and exclusions; include the above gates rather than silently assuming their resolution. Some legal and technical verification items may be pre-launch gates; business policy changes must come back to founder. Do not start implementation from this record alone.

### Change log — v2.14

- **2026-12-13:** Founder approved BA-05.18 Option A (`E-BA-033 / BA-D-032`): fixed 15-minute **clock-aligned** start candidates (`:00/:15/:30/:45`) subject to open hours, barber availability, entire planned service duration and conflict prevention. Added `BR-SLOT-06…10`, updated draft `FR-SLOT-01/03` and eight written/unexecuted `AC-BA5-125…132`; closed the grid-origin element of `BA05-Q02-START`. Working Record remains **not baselined**, with 132 acceptance scenarios and explicit remaining operational/legal signoff gates. Companion Candidate v0.14 and BA-06 review draft prepared.
## 41. BA-05.19 — Expired Subscription Operations: Renewal Authority, Storefront and Post-Obligation Access (2026-12-13)

### 41.1 Evidence, authority and decision

- **`E-BA-034` — DECIDED:** After being shown the **three-part subscription-operations bundle** (manual platform-controlled reactivation, public informational storefront with booking disabled during lapse, and owner-only narrow subscription access after the last existing booking obligation), the founder expressly replied **«اوافق ي بطل🔥💪، يلا بينااا»**, approving the offered bundle as a whole.
- **`BA-D-033` — APPROVED:** All three proposed business operations become MVP policy, limited to **ordinary commercial subscription lapse**; no automated online billing, customer-data marketing, forced deletion or novel payment feature is authorized.
- **Trace:** `BA-D-027` safeguards already confirmed bookings during lapse; `BA-D-031` prohibits new bookings/rebooking and rescheduling during lapse, but preserves individual view and eligible pre-start cancellation; `BA-D-001/015/016/029/030` control identity, branch scope, guest OTP, booking-only purpose and separate permanent-closure retention.
- **Decision scope:** H-01/H-02/H-03 of BA-06 draft v0.1 and the commercial operations part of `BA05-Q05-COMMERCIAL` are **CLOSED by BA-D-033**. Security-related account suspension and legal data retention parameters **are not automatically decided** by this approval.

### 41.2 Business rules — approved policy and necessary guards

| Rule ID | Operational rule / required behavior | Authority / classification |
|---|---|---|
| `BR-SUB-15` | Only an **authorized platform commercial operator** may change an ordinarily expired subscription back to active **after confirming valid renewal**; a tenant owner, branch operator or guest cannot self-reactivate the service. | **APPROVED** `BA-D-033` |
| `BR-SUB-16` | Activation/re-activation is an **explicit, attributable commercial action** tied to verified renewal; no automatic assumption of payment from visiting the storefront or attempting a booking. | **Derived accountability safeguard** for `BA-D-033`; no digital payment integration required. |
| `BR-SUB-17` | On ordinary lapse, the public **basic brand/branches/services/prices informational storefront** stays available, but booking requests are visibly unavailable; no public path can confirm a new reservation or reschedule. | **APPROVED** `BA-D-033` under `BA-D-027/031` |
| `BR-SUB-18` | An informational public storefront may **not reveal private booking lists, contacts, personal progress or other customer data**, whether active or expired. | **Existing privacy safeguard** `BA-D-001/016/029` applied to `BA-D-033` |
| `BR-SUB-19` | During expiry **while confirmed obligations exist**, permitted staff/guest booking fulfillment, check-in, progress, original eligible pre-start cancellation and No-Show correction continue only within the rules already approved. | **Reaffirmed** `BA-D-027/031`; no new booking or automatic reschedule. |
| `BR-SUB-20` | **After the last unresolved original booking obligation is completed or otherwise validly closed**, a still-expired tenant owner retains **only narrow account subscription-status, renewal information and specifically authorized administrative actions**, not ordinary broad customer booking-history browsing. | **APPROVED** `BA-D-033`; privacy/access review required before production. |
| `BR-SUB-21` | Renewal restoring active state **does not revive canceled/no-show bookings, change agreed historical prices or silently reschedule old commitments**. Any new booking then obeys all active-tenant rules and final availability validation. | **Derived consistency safeguard** `BA-D-022/027/031/033`. |

**Scope clarification:** A lapse is **not** a permanent closure or a security/fraud suspension. Normal account closure has a controlled retention/deletion direction (`BA-D-030`) but **numeric periods, backups and lawful exceptions require separate review**. A general emergency suspension/override workflow is not approved and must not be fabricated. No system may imply the store is bookable simply because public service/price content remains visible.

### 41.3 Requirement updates — now decision-backed, still awaiting release-baseline signoff

| ID | Reviewable requirement statement | Business trace | Acceptance trace |
|---|---|---|---|
| `FR-SUB-01` (revised) | Keep a manually administered commercial subscription state; only appropriately authorized platform staff may reactivate an ordinarily expired tenant after verified renewal. An owner/operator cannot directly set the tenant active. | `BA-D-027/031/033`; `BR-SUB-15/16` | `AC-BA5-133/134/138` |
| `FR-SUB-07` (new) | An ordinary expired tenant's **public informational storefront** remains accessible while all new online and assisted booking/rebooking routes clearly reject confirmation and do not consume a time slot. | `BA-D-027/031/033`; `BR-SUB-17/18` | `AC-BA5-135/136/137` |
| `FR-SUB-08` (new) | Upon resolution of all pre-existing booking obligations during commercial lapse, narrow owner access to subscription status, renewal and justified permitted admin actions; disallow unrestricted customer/history lookup and avoid exposing unrelated tenant data. | `BA-D-001/029/030/033`; `BR-SUB-20` | `AC-BA5-139/140` |
| `QR-SUB-03` (new) | Enforce commercial activation authority, expired-public visibility, last-obligation scope and booking gating consistently across all public/staff/owner access and concurrent status changes. Audit renewal action without leaking personal customer data. | `BA-D-001/027/029/031/033` | `AC-BA5-133…140` |
| `TR-SUB-01` (new) | Before pilot, assign authorized platform subscription operator(s) and establish a verifiable manual renewal check and escalation route, without implying online payments/automated billing. | `BA-D-033` | Operational walkthrough and `AC-BA5-133/134` |

Retain `FR-SUB-05/06` and `QR-SUB-02`: during expiry secure prior-booking view and **pre-start eligible cancellation** remain available, while **rescheduling remains blocked even for a previously confirmed booking**. A new active state has to be authoritative before any new confirmation. Technical decisions for status changes, persistence, authentication and UI do **not** belong to BA.

### 41.4 Acceptance specifications added — `AC-BA5-133…140` (WRITTEN; ZERO EXECUTED)

| ID | Given | When | Then — expected outcome |
|---|---|---|---|
| `AC-BA5-133` | Tenant is ordinarily expired, renewal verified and platform commercial operator has appropriate authority | Operator explicitly reactivates subscription | Active subscription may be restored through the authorized action; the action is attributable; a future new booking still needs all standard availability/eligibility checks. |
| `AC-BA5-134` | Tenant is expired and owner, branch operator or unauthorized person lacks platform commercial renewal permission | They attempt to mark subscription active, with or without a claim that payment was made | Reactivation is denied, subscription stays expired and no new booking confirmation bypass appears. |
| `AC-BA5-135` | Subscription has ordinarily expired and tenant has public branding, branches, services and published prices | Anonymous visitor opens the standard public storefront | Business information remains available without private customer data; the system communicates that new booking is unavailable. |
| `AC-BA5-136` | Tenant is expired and its public storefront is visible | Visitor requests a new online booking or follows a previously loaded booking path | No new reservation is confirmed or slot consumed; the visitor is not misled into believing booking succeeded. |
| `AC-BA5-137` | Tenant is expired with existing confirmed appointments | Scoped staff attempts assisted new booking or guest requests reschedule, while other staff process an existing appointment | New/rescheduled confirmations are denied, original valid booking fulfillment remains possible, and no active booking is silently mutated. |
| `AC-BA5-138` | Renewal action and new booking attempt are concurrent | Both reach final eligibility/authorization check | Booking can confirm only after the authorized active commercial status is committed and its own slot checks pass; no inconsistent outcome from stale status. |
| `AC-BA5-139` | Tenant remains expired, and all **existing booking obligations** have reached valid final outcomes | Business owner opens the account | Owner can see only permitted subscription/status/renewal information and justified account actions; broad routine customer browsing is unavailable. |
| `AC-BA5-140` | Tenant is expired with no unresolved booking obligations and a branch operator or unauthorized principal attempts old customer-record lookup | They request former booking history or another tenant's records | No broad operational/history access is granted through lapsed accounts; all tenant/branch isolation and legitimate legal/admin access restrictions still apply. |

**Total:** `AC-BA5-01…140` are **140 authored acceptance specifications only; none has been executed or passed**. Existing scenarios `85…92` and `117…124` remain valid; the new commercial rules do not supersede permitted handling of prior booking commitments.

### 41.5 Business Analysis closeout classification and downstream gates

| Area | Current disposition | Next accountable work |
|---|---|---|
| Scheduled-booking model, services, grid, barber availability, No-Show, guest channels, scoped administration, price protection | **DECIDED** `BA-D-001…026/032` | Founder versioned baseline approval; System Design + QA verification after authorized handoff. |
| Commercial expiry, existing commitments, manual renewal, public storefront and access after final obligation | **DECIDED** `BA-D-027/031/033` | Manual renewal SOP and authorized operator validation before pilot; security and concurrency tests at implementation. |
| Data use, no MVP marketing, controlled retention/deletion direction | **DECIDED** `BA-D-028…030` | **Before live customer-data use:** jurisdiction, real retention period/trigger, notices, rights/erasure, backup and legal exceptions reviewed and signed by responsible privacy/legal owner. |
| Cross-midnight schedule, local-time/DST behavior and pilot's actual hours | **DESIGN/OPERATIONAL CHECK, NOT a new feature approval** | Prove correct support or explicitly limit first pilot to verified operating hours; escalate new product-policy meaning to founder. |
| Automated buffers, off-grid override, dynamic queue, in-branch QR self-management, payments, paid marketing | **OUT OF MVP / NOT APPROVED** | Do not build or silently infer. |
| Pilot shop/owner consent, email OTP sender/deliverability, on-site operator walkthrough, executed security/concurrency tests | **NOT YET VALIDATED** | Required for respective pilot/release gates, not evidence of existing functionality. |
| Requirements Baseline and BA-06 System Design Handoff | **PREPARED FOR EXPLICIT FOUNDER SIGNOFF, NOT APPROVED** | Founder reviews `v1.0` approval-review documents as a whole. No coding/System Design authorization is implied by this BA-05.19 decision alone. |

**Bounded, known remaining refinements (not to be falsely closed):** Fair Rotation exact tie rule (`BA-D-011`); supported branch locale, overnight crossing and DST if relevant to actual pilot; grace value and security parameters are owner-configurable/tech security details but **no numeric defaults were approved**; the concrete permanent-closure process, data retention intervals, legal roles/approvals and backup disposition remain **open before go-live**. No required automatic setup buffer was approved. These must be assigned to the proper gate rather than transformed into many new MVP features.

### 41.6 Change log — BA v2.15

- **2026-12-13:** Founder approved all three BA-05.19 subscription operations proposals (`E-BA-034 / BA-D-033`): authorized platform-only verified manual renewal, informational storefront visible but new booking disabled on lapse, narrow tenant-owner account/renewal access after final booking obligation. Closed H-01/H-02/H-03. Added `BR-SUB-15…21`, `FR-SUB-07/08`, revised `FR-SUB-01`, `QR-SUB-03`, `TR-SUB-01`, and `AC-BA5-133…140` (8 written; none executed). Produced coherent **Requirements Baseline v1.0 approval-review** and **BA-06 v1.0 handoff approval-review**, retaining explicit signature/legal/field-validation gates.


## 42. BA Final Formal Signoff and System Design Start Authorization (2026-12-13)

### 42.1 Approval evidence — `E-BA-035 / BA-SIGNOFF-001`

- **Decision type:** phase signoff and controlled handoff — **NOT** `BA-D-034`, not a new booking/product rule.
- **Approver:** Founder/product owner, approving expressly in project conversation (in-chat business approval; not a cryptographic/legal signature).
- **Founder statement:** “أعتمد رسميًا Barber System Requirements Baseline v1.0 وBA-06 System Design Handoff v1.0، وأوافق على إغلاق Business Analysis والانتقال إلى System Design مع الحفاظ على كل شروط التحقق قبل الإطلاق. وثّق الاعتماد النهائي وحدد نقطة انطلاق System Design.”
- **Effective date:** 2026-12-13.
- **Exact reviewed Requirements Baseline artifact:** `Barber_System_Requirements_Baseline_v1.0_Approval_Review.md`; SHA-256 `f28ecc2a81d4b2048034429ab0a6a9ba16e4c10f1363e6991d189bac4100e283`.
- **Exact reviewed BA-06 Handoff artifact:** `Barber_System_BA06_System_Design_Handoff_v1.0_Approval_Review.md`; SHA-256 `65c9bbabd943afcbc4918e90f34347590b9f4b9ae7a925d161063dbb37d0288f`.
- **Final approved release copies:** `Barber_System_Requirements_Baseline_v1.0_APPROVED.md` and `Barber_System_BA06_System_Design_Handoff_v1.0_APPROVED.md` (same approved substantive scope with signoff metadata). Historical review copies are retained without overwriting.

### 42.2 Formal gate disposition

| Gate | Final BA decision | Interpretation |
|---|---|---|
| Product Discovery → BA | Prior closed | Discovery authority was already handed into BA; historical source stays available. |
| BA-D-001…033 | **APPROVED** | Founder-approved business policies; do not add or silently replace rules during technical design. |
| Requirements Baseline v1.0 | **APPROVED** | Bounded MVP requirement authority for System Design, including deferred-feature exclusions. |
| BA-06 Handoff v1.0 | **APPROVED** | Source-controlled handoff to System Design; phase BA closed. |
| System Design phase | **AUTHORIZED TO START** | Analysis of design alternatives, responsibilities, interactions, ADRs and validation plan may begin. |
| Coding / tooling purchases / hosting deployment | **NOT AUTHORIZED BY THIS GATE** | Require separate implementation decisions and permissions. |
| Security/QA, operator/pilot, lawful privacy/retention, production | **NOT VERIFIED / INDEPENDENT GATES** | Carry forward explicitly; do not mark done due to document approval. |

### 42.3 Handoff invariants and MVP perimeter

The **same 33 approved BA business decisions** remain authoritative: multi-tenant owner-first hosted SaaS; shared appointment calendar for online guest and in-branch staff; one regular or fixed composite service; branch/barber availability and clock-aligned 15-minute start points; full scheduled duration conflict protection; no forced real service finish or independent queue engine; owner/operator powers separated; verified-email online OTP and fresh management OTP; in-branch no QR/self-manage; one business-wide grace, check-in before/on deadline, coherent No-Show repair; fixed prior booking price/duration; normal subscription lapse blocks new/rebook/reschedule but protects prior commitments; platform-only verified manual reactivation; booking-only customer data; controlled future deletion direction without invented retention days.

**Acceptance specifications:** 140 cases `AC-BA5-01…140` written and traceable; **0 executed, 0 passed**. Keep the latest superseding revisions as defined in Requirements Baseline §8. No unverified statement about real pilot, production, legal certification or emailing performance may be made.

### 42.4 Responsibility transfer and open gate register

| Concern / item | Responsible next gate | Status at handoff |
|---|---|---|
| Design architecture drivers, logical boundaries, data/state ownership, tenant/security model, booking concurrency, OTP integration, operational observability | **System Design** | **START NOW**; technology/architecture choices UNDECIDED |
| Exact Fair Rotation ties, initial branch-local times, midnight/DST eligibility and technical grace/time semantics | **System Design + real pilot operator review** | Open **technical/edge validations**; avoid inventing new customer promises |
| Legal jurisdictions, numeric retention intervals, deletion/triggers, backups, privacy notices and rights/exception handling | **Accountable privacy/legal owner BEFORE live personal-data use** | **BLOCKING** until reviewed/approved separately |
| Authorized commercial operator, manual verified renewal and lapse handling | **Platform operations BEFORE pilot** | SOP/actual operator assignment unvalidated |
| Consenting first shop/operator walkthrough; observed busy-shop usability/turn sequencing | **Founder + operator BEFORE pilot** | Reported interest only; no validation claim |
| Verified email sender/deliverability, OTP recovery/failure and abuse controls | **System Design + engineering/QA BEFORE online pilot** | Not validated |
| Tenant-isolation, race, No-Show, subscription concurrency, authorization negatives and implementation test results | **Engineering + QA implementation/release gate** | Unexecuted |
| Any new feature, post-start exception or scope change | **Founder/product change control** | OUT unless expressly requested/approved |

### 42.5 System Design entry and revision procedure

The approved handoff opens **SD-00: Source intake and design boundaries** followed by **SD-01: Architecture Drivers and System Context**. First design attention is on **authoritative booking allocation under concurrency** and **multi-tenant/branch/booking access protection** because failures would break key approved business invariants. Document the design considerations, at least two proportionate architectural options where a real trade-off exists, assumptions and validation before approving any ADR. Do not start with a mandatory microservices/queue/CQRS/framework decision; no backend/frontend technology is selected by this signoff.

**Starter artifact:** `Barber_System_System_Design_Kickoff_v0.1.md` (draft design-phase kickoff; NOT architecture approval). Preserve versioned change control: propose business change → founder approval → update BA baseline/acceptance & handoff → revise affected design decisions, rather than rewriting signed-off v1.0 silently.

**Change log — v2.16:** 2026-12-13 explicit founder signoff `E-BA-035 / BA-SIGNOFF-001`; approved exact v1.0 Requirements Baseline and BA-06 Handoff; BA formally CLOSED; System Design stage opened; retained 33 prior approved business decisions, 140 unexecuted acceptance specifications, and distinct legal/pilot/security/production gates.
