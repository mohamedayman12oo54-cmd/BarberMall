# Barber System — Business Analysis Working Record

**Version:** 0.2  
**Date:** 2026-11-27  
**Phase:** Business Analysis  
**Current activity:** BA-02 — Business Process Analysis (booking workflows)  
**Status:** BA-01 completed; BA-AUTH-01 approved by founder. BA-02 future-state booking workflows drafted; detailed booking policies and pilot operator validation pending.  
**Upstream stage gate:** Product Discovery closed **for BA handoff**, not for coding/implementation approval.

## 0. Reading guide and evidence conventions

Use the following labels strictly:
- **DECIDED (product direction):** choice expressly made by the founder/team during Discovery. Still subject to detailed BA policy rules.
- **REPORTED:** founder account of field experience or a prospective barber's statements; not independently verified.
- **PROPOSED:** analyst's suggested treatment; not an approved business policy.
- **HYPOTHESIS:** plausible expected result to validate with an actual operator/customer.
- **OPEN:** requires business-owner/appropriate policy-owner confirmation before a dependent rule is finalized.
- **DEFERRED:** outside the first release or subject to a later commercial decision.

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
| ST-02 | **Tenant business owner** (buyer / account administrator) | Oversees business profile, barber/branch operations, appointments, commercial relationship with platform | Owner-first operational control was **proposed** in PD-D-006 | Exact exclusive control of price, services, opening times, delegated permissions, booking exceptions |
| ST-03 | **Delegated branch operator** (conditional role) | Makes in-person appointments, checks offered time, helps customers; could be a senior barber rather than receptionist | PD-D-006 proposed an optional branch-scoped operator; not mandatory across all shops | May change/cancel bookings? modify prices or working hours? approve exceptions? multi-branch rights? **OPEN BA-AUTH-01** |
| ST-04 | **Barber / service provider** | Delivers services, is listed as schedulable staff, has service eligibility and availability | No mandatory barber user account in MVP; operational profile distinct from login | Who reports unavailability, overruns and leave; whether barber can override own reservations; future portal deferred |
| ST-05 | **End customer (online)** | Sees service/price, chooses branch/barber or any, reserves a time | Can initiate online reservation in approved concept | Customer account mandatory? cancel/reschedule permissions? required contact information? privacy choices? OPEN |
| ST-06 | **End customer (arrives without reservation)** | Is offered a suitable slot by an owner/authorized operator, accepts/declines, waits or returns | Same booking object and availability rules apply; does **not** join a separate untracked waitlist | Identity/contact minimal data, modification/cancellation and late-arrival cases OPEN |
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
| Edit/cancel appointments within approved booking rules | **Authorized owner** | **Authorized in assigned branch** | No required login | Customer rights OPEN | **DECIDED authority boundary; modification rules pending** |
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
3. A customer may prefer a named barber or any suitable barber, where the business supports this option (**MVP candidate**, exact matching rules OPEN).
4. Separate tenants must not see one another's business/customer records (**mandatory safeguard**).
5. Delegated branch operators must not automatically receive authority over other branches (**safeguard**, detailed permission matrix OPEN).
6. Service prices and expected durations should be disclosed before confirmation (**MVP candidate**); actual collection control is a business adoption question, not a guaranteed product result.
7. No separate queue engine, untracked default walk-in service, or compulsory individual barber login is required for MVP (**current scope exclusion**).

---

## 4. BA approach — lean route and decision gates

| BA work package | Main question | Useful output | Approval/next decision |
|---|---|---|---|
| **BA-01 — Context & authority** | Who acts, owns policy and can approve changes? | Stakeholder/authority matrix, context, scope and specific open decisions | **COMPLETED — BA-AUTH-01 approved (choice A)** |
| **BA-02 — Future workflows** | How do the two booking channels work, including exceptions? | Short online/in-branch processes, alterations and fail cases | **IN PROGRESS** — BA-02.1 drafted; any-barber policy and exception handling remain |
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
| BA-BOOK-01 | What are reservation modification, cancellation, late/no-show, overrun and any-barber allocation policies? | OPEN / booking correctness | BA + relevant business-policy owner | BA-02/03 case walkthrough and rules signoff before implementation |
| BA-CUST-01 | What customer fields, access and confirmation channel are necessary? | OPEN / privacy and usability | Product + pilot owner | BA-04 data-minimization and customer journey review |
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
| O2 | Customer | Select branch when relevant, service(s), and preferred named barber or **any eligible barber**. | Product candidate M-04/M-05/M-06. Multiple-service combinations TBD |
| O3 | Booking capability | Show service price, expected duration and times consistent with that branch's working hours and barber availability. | Display and common availability DECIDED direction; precise slot granularity/eligibility BA-03 |
| O4 | Customer | Select a suitable time, supply only required details, review and confirm. | Core flow supported; mandatory fields and consent TBD BA-04 |
| O5 | Booking capability | Recheck availability at commitment and create a confirmed reservation only if the selected resource/time remains possible. | No-conflicting-commitments requirement M-07; conflict response details TBD |
| O6 | Booking capability | Make reservation visible to owner/authorized branch operator and provide confirmation to customer. | Core M-09/M-11; channel and format TBD |

### 7.3 FLOW-02 — Staff-assisted booking for an arriving customer ("Walk-in")

| Step | Actor | Business activity | Known vs unresolved |
|---|---|---|---|
| W1 | Customer | Arrive at the branch without a reservation and ask for service. | DECIDED corrected interpretation, E-PD-013 |
| W2 | Owner / branch operator | Look up the SAME schedule, taking account of requested service and named/any barber preference. | BA-D-001 determines who can do this and which branch |
| W3 | Owner / branch operator | Explain price, expected service duration and closest suitable open appointment; offer customer the option. | Product direction; method of choosing "closest" remains candidate rule |
| W4 | Customer | Accept offered appointment or decline. | DECIDED; decline means no confirmed appointment |
| W5 | Owner / branch operator | If accepted, register appointment in the SAME booking system and confirm it. | M-08; same conflict rules as online M-07 |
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
| **BR-C06** | "Any barber" appointment must be associated with an eligible available barber in a deterministic, explainable way. | **NEEDS BUSINESS DECISION** BA-BOOK-02: who selects and when? |

### 7.5 Important exception paths (not arbitrarily resolved)

| Exception | Minimum safe expected behavior | Details not yet approved |
|---|---|---|
| No available time | No booking made; show/offer alternatives or decline | How far ahead to search; future dates; special request policy |
| Two channels request same slot concurrently | Only one conflicting booking may succeed; other must be re-offered another time | Time hold, retry, selection ordering, final confirmation UX |
| Requested named barber unavailable | Do not silently assign a different barber | Whether to offer any-barber alternative requires customer agreement |
| Customer says "any barber" | Need a booking on a concrete eligible resource without overlap | **BA-BOOK-02** assignment policy OPEN |
| Customer cancels or requests new time | Owner/operator can administer an allowed change in their scope | Deadlines, customer self-service, confirmation and capacity re-release TBD |
| Customer arrives early/late or fails to appear | Avoid silently overriding existing confirmed commitments | Grace period, no-show definition, freed slot treatment TBD |
| Haircut runs beyond estimated duration | Staff recognize and handle delay; do not promise zero waiting | Shift/rebook notification and responsibility TBD |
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
| **AT-06** | Two or more barbers eligible for "any barber" and both free | **Not fully testable until BA-BOOK-02 is decided** |

All performance, delay, capacity, conversion and willingness-to-pay numbers remain TBD until evidence exists.

---

## 8. BA-02 status and next decision

**BA-01:** CLOSED. **BA-02.1:** Core process flows and known exceptions recorded; **BA-02 overall:** IN PROGRESS. The key remaining *branching business rule* for the core multi-barber reference scenario is **BA-BOOK-02 — "Any Barber" assignment policy**. Other exception policies remain scheduled for BA-03 and need not block the present flow mapping.

**Founder question:** When an online or in-branch customer chooses **"any barber"**, should the system choose an eligible available barber automatically, or should the shop owner/operator choose the barber manually? A mixed variant is possible (automatic online, operator-selected in branch), but must be decided intentionally. Ask this once; translate the answer into a business rule and acceptance tests.

### Change log

- **v0.1 — 2026-11-27:** BA kickoff from Discovery Final Handoff v1.0, Discovery Working Record v1.5 and Business Analysis Skill v1.0.0. Context, source index, stakeholder/authority map, scope, booking invariants, BA plan and BA-AUTH-01 assembled. No business-policy approval or pilot result claimed.
- **v0.2 — 2026-11-27:** Founder approved choice A / BA-D-001: owner-only price/service/base-hours policy; branch-scoped operators manage bookings. BA-02.1 online vs in-branch future-state process flows, shared constraints, exceptions, initial lifecycle and test examples drafted. BA-BOOK-02 remains open.
