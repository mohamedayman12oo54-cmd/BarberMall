# Barber Booking & Management System — PD-00 | Opportunity Brief

**Version:** 1.3 (supersedes v1.2 for current interpretation; preserves earlier evidence provenance)  
**Date:** 2026-10-29  
**Phase:** Product Discovery — Active  
**Status:** DRAFT — NOT APPROVED  
**Product identity:** Reusable, white-label Barber Booking & Management System; product name TBD.  
**Potential first customer:** Doshma, not the shared platform identity.

> **Decision discipline:** The product proposer's stated design preference is not proof of shop-owner adoption or a validated market-wide business rule. An example with sample minutes is an illustration, not a service-level commitment. Preserve the distinction between `First-hand account`, `Reported`, `Interpretation`, `Proposal`, `Proposer direction`, `Open/TBD`, and `Approved`.

## 1. Executive Summary

The product is intended to be a reusable, separately branded barbershop website and operational booking/dashboard system that can be delivered to different shops without building customer-specific forks. The proposer prefers selling branded sites and retaining the right to reuse the common codebase, not launching a subscription SaaS initially. Deployment and legal licensing details are not yet approved.

The strongest emerging customer need is **a predictable appointment with a specifically selected barber**, with fair treatment, access to current offers and no public exposure of other customers' booking identities. The product proposer now prefers changing shop operations toward **one authoritative booking record**, rather than recreating the current informal walk-in queue.

A leading solution **hypothesis** is **appointment-first scheduling** in which website, phone/WhatsApp and walk-in interactions ultimately write to the same appointment calendar. Services and some offer bundles have defined time requirements, with reasonable configurable extra time/buffers. The customer sees only valid available appointment starts; the salon's authorized staff can see private booking details. Availability must reflect the chosen barber's actual shift, breaks, service capability, reservations and occupied time. The proposer has now **explicitly selected a channel-neutral 10-minute lateness grace period for every confirmed appointment recorded in the one authoritative schedule** (whether website-originated or staff-entered). The proposer has also agreed to a **simple staff-operated check-in through the salon dashboard** as the initial arrival-recognition approach (not yet salon-tested). The primary intended buyer segment is salons with a receptionist/front-desk operator; salons without a dedicated receptionist can use the *same* check-in flow through an authorized barber or owner, without building a separate self-check-in mechanism for the initial release. How to handle a missed check-in, grace expiry, release authorization, capacity implications, exceptions and salon-owner adoption remains open. Precise business rules remain BA/owner decisions. The proposer additionally confirmed multiple distinct promotion forms from personal observation (percentage reductions, special displayed prices, bundled services, and complimentary added services). Product benchmarking suggests other patterns, but no advanced promotion engine or checkout/payments scope is approved. **The proposer has now explicitly selected both directly bookable offers and contact/inquiry-only advertisements** as supported product experiences. This is a confirmed product-direction choice, not yet a validated salon-owner demand or an approved complete MVP feature specification. **The proposer has now explicitly chosen free reservations with no deposit and no online payment in the initial release**. This is a deliberate initial-scope boundary, not evidence that no salon will ever want deposits or that no-shows are resolved. A salon owner has now reportedly expressed verbal readiness to buy and pay (E-29), and the proposer has clarified that **no amount or price range was discussed** (E-31). This is stronger than product enthusiasm but **does not validate any price, budget, paid pilot, signed agreement, or representative market demand**. Product ownership/licensing and ongoing hosting/support terms remain open.

## 2. Evidence & Source Record

| ID | Input | Evidence status | What it cannot establish |
|---|---|---|---|
| E-01 | Proposer wanted to inspect Doshma offers and book online | First-hand reported experience | Market-wide demand |
| E-02 | Proposer searched but did not find Doshma website | First-hand search account | Proof no site exists |
| E-03 | Proposer personally waited during salon visit | First-hand account | Average wait duration |
| E-04 | Doshma reacted positively to idea | Proposer-reported conversation | Signed contract or financial commitment |
| E-05 | Social media publishes ongoing offers | Proposer report | Confirmed promotions workflow |
| E-06 | More than one barber liked the product idea | Proposer-reported conversations | Willingness to pay |
| E-07 | Shops can have one barber or owner plus a team | Proposer's market observation | Exact staffing distribution |
| E-08 | Many customers seek a specific barber and dislike forced substitution | Proposer's qualitative account | Universal customer policy |
| E-09 | Walk-ins often wait in person | First-hand + general observation | Walk-in share across target market |
| E-10 | Proposer saw later arrivals served earlier and heard explanations involving prior phone/WhatsApp bookings | First-hand account of events and explanations | Whether those earlier bookings were genuine or whether favoritism occurred |
| E-11 | Phone/WhatsApp bookings coexist with walk-ins | Proposer's reported context | Staff will register all bookings consistently |
| E-12 | When favorite barber is absent/busy, customer may wait, leave, return or switch | Proposer's general observation | Frequency or financial impact |
| E-13 | Customers benefit from clear service commitment rather than unexplained queue changes | Interpretation of E-09–E-12 | Validated market-wide outcome |
| E-14 | Proposer prefers **one binding shop-wide booking system** to the existing informal process | Product proposer direction (2026-10-28) | Owner/staff acceptance or enforcement |
| E-15 | Proposer expresses privacy concern about displaying names on a public queue | Proposer-raised risk | That public identities are necessary for queue or appointment systems |
| E-16 | Proposer says shops can estimate average haircut duration and offer-specific service time | Proposer's operational hypothesis | Actual duration variability and accuracy of estimates |
| E-17 | Proposer believes a modest delay could still be much better than historic long waits | Proposer's expectation | Guarantee of at-most-15-minute waiting or quantified improvement |
| E-18 | Proposer states that a website-confirmed booking may be up to 10 minutes late; after that its holder loses the reserved time | Product proposer policy direction (2026-10-29) | Authorized salon approval, how arrival is proven, effect on other reservations, application to phone/walk-in confirmations |
| E-19 | Proposer suggests an on-site walk-in may wait to use a forfeited slot, or book another available time themselves/with staff | Product proposer solution scenario | Availability of enough remaining time, first-in-line precedence, operational agreement |
| E-20 | Proposer suggests future safeguards: max one booking per day, temporary four-day restriction for repeat missed bookings, escalation to bans | Future policy ideas, explicitly deferred | Approved thresholds or fair enforcement; anti-abuse feasibility; identity validation |
| E-21 | Proposer expects that treating bookings as one reliable system will help salon credibility | Product hypothesis | Measured effect on punctuality, retention, fairness or actual compliance |
| E-22 | Proposer expressly agrees that the same 10-minute grace applies to **any confirmed appointment recorded in the system**, regardless of booking channel | Explicit proposer policy selection (2026-10-29) | Salon-owner operational buy-in, exact expiry/check-in mechanics, and exceptions |
| E-23 | Proposer enthusiastically agrees to staff recording the physically arriving customer’s presence via the salon dashboard (simple check-in) | Explicit proposer approval of candidate operational approach (2026-10-29) | Whether busy staff can do this reliably, proof/correction of late entry, or salon-owner agreement |
| E-24 | Proposer reports some salons have reception personnel and some have barbers handling arrivals; defines receptionist-equipped salons as the **primary intended segment**, while allowing an authorized barber to perform exactly the same dashboard check-in where there is no receptionist | Product proposer market account and explicit target/operating direction (2026-10-29) | Actual proportion of equipped salons, willingness to operate a shared schedule, check-in reliability under load, and commercial adoption |
| E-25 | Proposer has seen salon offers consisting of a percentage haircut discount, a stated special price without mentioning percentage, a combined-service package, or an added service at the original price | First-hand qualitative observation (2026-10-29) | Relative frequency, exact redemption conditions, and whether specific salons will need all types in initial release |
| E-26 | Booksy documents Flash Sale, Happy Hours and Last Minute Discount; Square documents fixed/percentage, quantity/BOGO, scheduled and customer group discounts; Fresha documents bundles and time-limited deals | Vendor documentation, external desk research (2026-10-29) | Demand among our target Egyptian barbershops or a requirement to implement advanced campaigns |
| E-27 | Proposer explicitly selects **two offer experiences**: bookable offers with direct appointments, and advertising/inquiry-only offers for salon contact instead of online booking | Explicit proposer direction (2026-10-29) | Which salons need each mode in their first release, exact contact channels, lead tracking needs, or verified shop-owner approval |
| E-28 | Proposer explicitly agrees that the **initial version will provide free appointment reservations, without customer deposits or online payment** | Explicit proposer product scope decision (2026-10-29) | Salon-owner acceptance, customer no-show rate, monetization of the developer’s product, or the need for payments in later releases |
| E-29 | Proposer reports discussing payment briefly with at least one barber/salon owner, who verbally agreed he would buy and pay for the system | Proposer-reported buyer conversation (2026-10-29); early positive purchase-intent signal | Agreed price, budget, decision timeline, signed order, deposit, payment, deployment commitment, or demand across multiple shops |
| E-30 | That barber reportedly stated that **most barbers would pay and buy** such a system | Second-hand market opinion from one interested individual (2026-10-29) | Representative survey, validated market size, purchase conversion or guaranteed future sales |
| E-31 | Proposer explicitly clarifies that the interested barber's willingness to buy was **only an in-principle verbal response; no specific amount or price range was discussed** | Proposer clarification of E-29 on 2026-10-29 | Accepted price, ability to pay, agreed package, deposit, purchasing commitment, implementation/pilot consent, or expected conversion rate |

## 3. Need, Opportunity and Desired Outcomes

### Current problem (hypothesis)
Informal walk-in order and unrecorded telephone/chat appointments can produce uncertain starts, unclear precedence, extended or repeated visits, and reduced confidence in the salon. Customers may want their preferred barber without disclosing their visit/identity to other customers. Published promotions are often harder to browse than a branded, current offers page.

### Future product promise (candidate)
- A client can find and book an **available start time with a specifically selected barber**, without seeing who occupies other time slots.
- Reservations entering through any accepted channel update **one authoritative schedule** before being treated as confirmed.
- Each shop can set realistic service durations and staff schedules; offers that change service workload must change the required booked duration or refer to constituent services.
- Customers receive clear confirmation and a stated lateness/changes policy; the system does **not** promise absolutely zero delay.
- Salon staff can view the operational schedule and maintain it without routinely involving the developer.
- Each client shop has its own brand/domain and data, with a reusable common platform codebase.

### Outcomes to measure later (no target numbers invented)
- Actual wait between scheduled start and service start.
- Appointment-start punctuality and accumulated daily delays.
- Number of double-bookings, overrides and manual corrections.
- Walk-in share and how often unscheduled visits can be accepted without harming confirmed bookings.
- No-show/late-arrival rates, and scheduling workload for staff.
- Customer booking completion and shop satisfaction.

## 4. Candidate Booking Models and Product Direction

| Candidate | Pros | Limitations | Current status |
|---|---|---|---|
| Public visible queue with customer names | Shows sequence to everyone | Privacy concerns, variable service length, possible embarrassment | **Not preferred**; public naming unnecessary |
| Private queue (own position only) | Privacy-compatible queue experience | Wait estimate/sequence still variable; new operational UI | Alternative, not excluded solely by privacy |
| Appointment-first with named barber and service-specific durations | Directly addresses planned arrival and preferred barber; can reveal free/busy only | Requires disciplined calendar upkeep and realistic service durations | **Leading product-proposer preference**, not externally validated |
| Hybrid appointment and formal walk-in register | Allows spontaneous arrivals while maintaining commitments | Staff must record walk-ins and handle the gaps | Can be operational policy within appointment-first; not a separate public queue requirement |

**Crucial distinction:** **one authoritative record** need not mean **only the customer-facing website may initiate a booking**. A phone booking recorded immediately by staff in the same system, or a walk-in assigned a bookable slot, preserves one schedule. A verbal booking not recorded cannot be assumed accounted for.

## 5. Service Time, Offers and Appointment Slots — Concepts to Validate

- Candidate base catalog: a service has a *planned duration*, bookability, permitted barbers and optionally price. Durations are configurable shop-wide or, if warranted, per barber; avoid per-client custom-code forks.
- A price discount alone does not necessarily change duration. A bundle/promotion involving additional steps may have its own planned total duration, or derive from included services. The owner determines actual workload, not the UI designer.
- Consider a configurable **buffer/padding** (for cleaning, changeover or natural variation). Buffer affects booking capacity. The value should be informed by representative timing samples, not hard-coded from one anecdote.
- Sample only: 18:00 start + 30 minutes planned haircut + 10 minutes blocked buffer ⇒ next start could be 18:40. If actual service ends at 18:35 the buffer helps. If it ends at 18:50, the next client may still be delayed by 10 minutes. A series of overruns can accumulate.
- Candidate controls: staff shifts/breaks/absences; prevent overlapping appointments on the same barber; check that the **whole** booked duration fits before shift end or the next event; optional block off unavailable times.
- Do not equate the displayed start time with a guaranteed exact start, or presume 15-minute maximum lateness. Establish customer-facing wording and an escalation/notification approach if repeated late starts matter.
- In the first release, complex predictive AI/real-time ETAs and dynamic global optimization are not justified by existing evidence.

### External product benchmark (context, not requirement)
- Booksy publicly documents service-specific time and buffer/padding settings, plus each staff calendar: https://biz.booksy.com/features/calendar-scheduling
- Square describes service durations and additional blocked time after appointment: https://squareup.com/help/us/en/article/6487-create-a-service-from-the-square-appointments-app
- Fresha documents schedule slots and the interaction with booked durations: https://www.fresha.com/help-center/knowledge-base/calendar/496-optimize-online-schedule-availability

These references support **feasibility of the concepts**, not which choices the target shops will accept or what limits to configure.


## 5A. Lateness, Walk-in Reallocation and Capacity — New Discovery Discussion (2026-10-29)

### Proposer-selected operating policy, not yet salon-approved

1. **Any confirmed appointment registered in the authoritative schedule**, whether booked on the website or entered by authorized salon staff after phone, WhatsApp or walk-in contact, is protected for a proposer-selected **10-minute grace period** from its scheduled start. A client who arrives within the grace period should not be marked absent simply because check-in has not yet been recorded. Define an authoritative arrival/check-in event later.
2. After grace expiry with no verified arrival, the slot may transition to a **released/forfeited** appointment; the original customer would need to seek another available time. **Exact expiry boundary** (at 10:00 or strictly after), status authority, exceptions, and notifications are **TBD**.
3. A walk-in may wait for an opportunity created by a no-show, ask staff for a bookable slot, or book using the website. No walk-in can be given a time that compromises existing confirmations.
4. A released reservation is **not automatically a usable slot for every service**. Re-check the remaining contiguous free window, required service duration, buffers, the barber's shift, and all subsequent bookings at the moment of assignment. A last-minute no-show may release less usable time than the original appointment allocation.
5. Do **not** transfer a freed time solely on the basis of someone waiting while the confirmed customer's grace time is still active; do not assume a queue can reveal other people's identities.
6. Reserving grace time and booking buffers can affect punctuality of *later* appointments: if a 19:00 booking arrives at 19:09 and needs 30 minutes of service, its expected completion is 19:39 before any buffer. If another confirmed booking starts at 19:40, the buffer and downstream punctuality may be affected. This requires a realistic service promise rather than an impossible guarantee.
7. **Channel parity is now explicitly selected by the proposer:** website bookings and confirmed staff-entered phone/WhatsApp/walk-in appointments share the same 10-minute grace rule. This does not grant an unrecorded verbal promise confirmed status. Salon-owner adoption and exact operational mechanics still require validation.

### Arrival verification candidate — proposer agreed (2026-10-29)

- An authorized salon employee records **Check-in / Arrived** when the booked customer physically appears. This records arrival only; it must **not** be conflated with **service actually started**.
- A timely physically present customer should not unfairly lose a booking merely because a staff member was occupied or forgot to press the check-in control.
- **New protective proposal, NOT approved rule:** after grace expiry without recorded arrival, flag the appointment as **attendance needs verification** and require authorized staff to verify non-arrival before releasing its time to another customer. This is a low-complexity approach but its practicality depends on actual salon staffing and volume.
- An absent or incorrectly recorded check-in is a staff/process exception, not automatic proof of customer no-show. Specific correction rights, timestamps, possible audit needs and automated transitions will be established in BA / technical design only after validation.
- **Segment and operator decision (D-17):** prioritize salons with a receptionist or designated booking/arrival operator. The shop may instead authorize its owner or a working barber to perform *the same dashboard check-in*; do not branch the check-in flow according to job title. A receptionist is **not** a universal eligibility requirement. Do not expand first-release scope to customer self-check-in, GPS, or QR just to accommodate shops without reception.
- **Validation still needed:** check that designated staff can use this control reliably during rush periods, and establish a fair correction path if an on-time arrival was not recorded promptly. This is an operational usability risk, not a reason to change the chosen initial check-in mechanism without evidence.

### Explicit policy/implementation questions to return to BA

- Does `10 minutes late` mean after 19:10:00 or exactly at that moment? What happens if the customer reaches the shop within the grace period but staff neglect to check them in?
- Who can confirm/check in an arrival, release the appointment, and manually override a late/no-show status? What evidence/history is needed for disputes?
- What if the salon/barber is running late, closed unexpectedly, or fails to serve a customer who arrived on time?
- What is the walk-in acceptance order if several walk-ins are waiting for one newly released slot, without exposing identities?
- How will staff reliably and promptly register a phone/WhatsApp/walk-in booking before promising a time, and what defines confirmation? (Equal grace across registered confirmations is now proposer-selected.)
- Should the product ship with 10 minutes as a default policy or permit per-shop configuration? Proposer selected a 10-minute grace for the proposed model, not a validated global mandate for every salon.

### Deferred booking-abuse policy register — **NOT MVP commitments**

| ID | Future idea (proposer) | State / review trigger | Fairness & abuse-control considerations |
|---|---|---|---|
| FUT-01 | Limit a customer to one active booking in a day | Deferred hypothesis; revisit in BA policy discovery or post-pilot | Definition of active booking, rescheduling, multiple services, and households; avoid punishing legitimate booking changes |
| FUT-02 | Repeated no-shows within a rolling week may produce a four-day booking restriction | Deferred hypothesis; revisit after measuring real no-show rates | Threshold count not yet selected; cancellation window, verified customer identity, mistakes and appeals |
| FUT-03 | Escalating sanctions, possibly a ban, for repeated abuse | Deferred hypothesis; not approved | Proportionality, staff accountability, appeal/unban, customer privacy, salon-caused delays excluded |

*Do not automatically count early cancellations, salon-caused cancellations, delayed service by a barber, or staff data-entry failures as customer no-shows. No ban-related feature, threshold, enforcement or customer profiling is authorized for implementation at this stage.*

## 5B. Promotion / Offer Discovery — Types, Scope and Booking Impact (2026-10-29)

### Source-backed patterns and confidence

**Proposer-observed locally (E-25):**
1. **Percentage discount on one service** — e.g., hair service with N% off. Discount changes price, usually not the time required.
2. **Promotional fixed price** — the salon advertises a specified promotional price without necessarily displaying a discount rate. Do not fabricate a crossed-out original price.
3. **Same-visit combined-service offer** — e.g., hair + beard at a single promotional price. The combined planned duration must be assessed, not assumed to equal haircut duration.
4. **Complimentary additional service** — e.g., hair + beard included for the hair-only price. The money benefit and *actual work performed* must both be represented; the added service may lengthen the slot.

**External vendor evidence (market patterns, not user-requested capabilities):**
- **Flash/seasonal limited-time promotions**; price reductions restricted by date or booking window (Booksy): https://support.booksy.com/hc/en-us/articles/16485226884370-How-do-I-set-up-and-use-promotions
- **Off-peak / Happy Hours** by weekday or hour and **last-minute slot discounts** (Booksy): same source.
- **Fixed amount, percentage, automatic quantity/BOGO, minimum spend, scheduled and customer-group discounts** (Square): https://squareup.com/help/ca/en/article/3955-create-and-manage-discounts
- **Multi-session prepaid packages** (Fresha, Square): https://www.fresha.com/help-center/knowledge-base/memberships-packages-and-gift-cards/100670-packages-overview and https://squareup.com/help/us/en/article/8268-create-and-manage-packages-with-square-appointments
- **Service booking add-ons with their own durations and prices** (Square): https://squareup.com/help/us/en/article/6487-create-a-service-from-the-square-appointments-app
- **Offer presentation metadata (title, time window, terms, image/link/coupon)** in Google Business Profile posts: https://support.google.com/business/answer/7342169?hl=en-GB

**Important vocabulary:** a **same-visit service bundle** combines activities into ONE booked visit; a **prepaid multi-visit package** entitles a customer to future redemptions and needs accounting, balances, validity, and potentially payments. These are not interchangeable. Avoid unintentionally adding multi-visit prepaid packages to MVP.

### Lean candidate direction (NOT approved requirements)

- **Keep a service catalog independent from offer presentation**. Candidate basic offer patterns: discount percentage, a declared final promo price, or a same-visit multi-service bundle with fixed final price. A complimentary extra service is a *bundle with promotional pricing*, not necessarily a unique engine type.
- **Each bookable offer must be schedulable**: it must resolve to concrete services/activity and an owner-defined total planned duration. Discount-only offers usually retain service duration, while combined/add-on services may change it. Avoid claiming exact additivity; a shop may know real total duration differs due to shared steps.
- **Public presentation should be trustworthy and usable**: title, short description, clear promotional price, inclusions, photo if available, terms, visibility/active state, applicable booking dates, and availability of an eligible barber. Any crossed-out original price must reflect a genuine reference price and needs owner-supplied evidence.
- **Salon controls**: create/edit/pause/reactivate offer; start/end date, service eligibility, direct booking entry from the card. More advanced timing/group/codes/redemption caps are discovery candidates, not first-release commitments.
- **Protect existing commitments**: promotion edits/expiry must not silently rewrite a previously confirmed booking's quoted price or reserved workload; determine policy for legacy bookings, expired offers and staff modifications in BA. If a promotional offer is selected for a future date, distinguish the booking date from the appointment/service date before computing eligibility.
- **No hidden combinability assumptions**: whether two offers can stack, and whether offers apply to all or selected barbers, must be shop-approved rules. Suggest a simple non-stacking default to validate, not an automatic decision.
- **No premature engine**: don't create a generalized coupon/rule DSL, loyalty platform, prepaid subscription, multivisit wallet or POS system unless actual first-customer evidence warrants it.

### Offer patterns for prioritization

| Pattern | Evidence | Candidate priority | Duration consequence |
|---|---|---|---|
| Percentage discount for one service | Proposer observed; Square corroborates category | MVP candidate | Usually unchanged |
| One service for special stated price | Proposer observed | MVP candidate | Usually unchanged |
| Same-visit bundle at one price | Proposer observed; Fresha/Square support package concepts | MVP candidate | Shop-defined combined time |
| Free extra service included | Proposer observed; Fresha reward patterns | MVP candidate, can fit same-visit bundle | Additional work must be included |
| Scheduled seasonal / limited-time offer | Industry evidenced | Lean metadata likely useful; validation pending | Depends on included service(s) |
| Off-peak / last-minute promotion | Booksy documented | Post-MVP candidate | Normally no change; time eligibility adds rules |
| Discount code / redemption limit | Fresha documented | Post-MVP candidate | No direct effect; anti-abuse/eligibility rules |
| Group / first-time client targeting | Square/Fresha documented | Post-MVP candidate | No direct effect; identity/eligibility rules |
| Prepaid multi-visit package / membership | Fresha/Square documented | Explicitly out of initial scope until business demand | Multiple appointments + redemption tracking |

### High-impact unanswered scope question for next user discussion

**Must all offers visible on the branded website support direct appointment booking, or may some be display-only campaigns that require inquiry, on-site confirmation, or non-bookable purchase?** Affects product promise, customer flow, offer categorization and what data are necessary. Owner validation remains necessary for selected business behaviors.

## 5C. Offer Interaction Modes — Proposer Selection (2026-10-29)

**Decision D-19 (proposer-confirmed direction; shop validation pending): The same reusable salon product should allow BOTH modes of promotional content.**

| Mode | Customer expectation | Scheduling consequence | Example / caution |
|---|---|---|---|
| **Directly bookable offer** | Sees the offer's relevant services/price/terms, selects eligible barber and available appointment, then completes booking | A booking may be confirmed ONLY through the authoritative appointment schedule; planned service workload must fit the barber's available time | A priced hair+beard bundle with a shop-defined duration |
| **Advertising / inquiry-only offer** | Sees an invitation to ask the salon for details via its configured contact channel; no instant appointment is promised | Merely opening a contact link or submitting an inquiry does **not** create or hold a booking; once details and an available slot are agreed, authorized staff must record the actual confirmed appointment in the same schedule | An individually tailored bridal/groom preparation campaign requiring consultation |

**Guardrails / lean candidates to examine in BA/design rather than claim as requirements today:**
- Offer display must make its action unmistakable: e.g., `Book now` versus `Ask salon / Contact salon`; never present inquiry-only content as reservable or imply a slot is held.
- For a contact/inquiry-only campaign, the salon may supply a phone, WhatsApp, or other suitable contact path; specific provider, capture method and consent/access practices are still TBD. There is no evidence of a need for a full lead-management CRM at launch.
- A campaign can be paused/hidden/expired by authorized staff, subject to the already recorded general offer controls. Any existing confirmed booking must remain traceable and must not be silently invalidated by edits to promotional content.
- If inquiry converts into an appointment, staff must record the confirmed barber/time/services/planned duration/price or agreed quote as appropriate; the exact pricing/confirmation business rule remains TBD.
- **Not selected**: making every offer directly bookable, automatically creating a booking when WhatsApp opens, a generic promotions rule engine, customer targeting or prepaid multi-visit entitlements.

**Customer-facing example (illustrative, not UI specification):**
- `Haircut - 20% off` → `Book now` → select barber/time → confirmed appointment.
- `Premium Groom Preparation` → `Ask about the offer` → contact salon → salon may subsequently create an appointment once details are agreed.

**Remaining validation:** Ask 1–2 target salons to show actual examples of each mode and what they do when an enquiry becomes a reservation. Test whether customers distinguish a direct booking from a non-booking inquiry. Avoid interpreting interest as willingness to pay.

## 5D. Appointment Payment Scope — Explicit Initial-Release Direction (2026-10-29)

**D-20 / E-28 — Proposer-selected scope:** In the first release, customers may reserve available appointments **for free, without any deposit or online payment step**. This concerns the act of *reserving*; it does **not** mean the haircut/service itself is free. The shop's service and offer prices still need to be communicated clearly; service payment occurs separately under shop practice, which is not yet studied or approved as product functionality.

**Scope implications:**
- Do **not** design an online checkout, payment gateway, deposit collection, refund ledger, payment verification or payment provider integration for the first release just to complete a booking.
- Avoid the requirement to own a payment card or digital wallet as a prerequisite to reserve an appointment.
- Keep the existing appointment attendance/check-in, time-grace, confirmation and cancellation questions distinct from payment mechanics. Free booking makes no-show/abuse handling an operational hypothesis to validate, not an excuse to import deferred bans into MVP.
- Record a future revisit trigger only if target salons show concrete lost-capacity evidence and a defensible need for deposits. Do not assert any deposit feature or promise a costless future migration.
- **Separate customer payment from developer revenue.** The proposed one-time sale/licence of the branded salon system and ongoing fees for hosting, domain, maintenance or updates are **commercially open**; this decision does not establish the sales price or buyer willingness to pay.

**Commercial clarification resolved (E-31):** The reported willingness to purchase is in principle, and **no price or range was discussed**. The next meaningful question is whether a specific owner will agree to be an actual first-shop validation/pilot partner, including an operational walkthrough, rather than whether a price was previously mentioned. Pricing acceptance, package, support terms and budget remain untested.

## 5E. Commercial Validation — New Buyer Signal (2026-10-29)

### What was actually reported
- At least one barbershop owner verbally expressed willingness to **buy and pay** for the proposed system after a brief discussion of payment (E-29). This is a stronger signal than praise alone, but its terms and follow-through are unknown.
- The same contact reportedly believes most other barbers would also buy (E-30). This is **an opinion**, not independent willingness-to-pay evidence from those owners.
- No explicit price, budget, written quote, paid deposit, signed purchase order, target delivery date, accepted hosting fee, support plan, or agreement to the proposed workflow is yet supported by the conversation. Do not assume any of these occurred.

### Lean next validation
1. **Resolved from proposer (E-31):** Verbal willingness was expressed **without any price or price range**. No further repeat question on whether a price was discussed.
2. Check whether a named prospective first salon is willing to participate in a small **operational validation / first-shop pilot** (observe its appointment process, share example services/shifts, review the proposed one-calendar/check-in/grace policy); do not assume such willingness exists.
3. When a realistic MVP scope and actual cost basis exist, present an honest, scoped **price proposal** (branded website + booking + staff dashboard + offers) to the actual buyer and request budget feedback and a concrete next commercial step. No synthetic benchmark price or commitment should be recorded as validated.
4. Distinguish **one-off development/licence proceeds** from **recurring domain, hosting, maintenance, backup, support and renewal costs**. A free appointment for the end customer does not mean free software for the salon.
5. Keep the intended seller's right to reuse shared code and the buyer's rights to its brand, data and domain visible as future contract decisions. Do not equate delivery of a branded site with exclusive transfer of the common source code.
6. Validate at least one real shop's operating fit (one schedule, staff check-in, 10-minute grace, durations, promotions) before approving a general product promise or MVP scope.

**Status:** Commercial desirability is **partially supported**, not validated. Pricing, sale/licensing structure and service obligations remain open; no commercial deal is approved or implied by this record.

## 5F. Purchase-Intent Clarification & Next Concrete Evidence (2026-10-29)

- **New evidence:** E-31 confirms that the buyer's response was an in-principle verbal willingness to purchase; there was **no discussion of any amount or price range**. This refines E-29 and does not supersede the reported interest.
- **Do not misclassify:** A verbal statement about buying without scope, price, owner-acceptance testing or a next step is **not** a validated willingness-to-pay at a given price. The statement about other barbers buying remains second-hand opinion (E-30).
- **Business model still hypothesized:** one-time licensed branded rollout, seller retains reusable common code; annual domain/hosting/maintenance/support responsibility, pricing, warranty, access rights and exit/data-export arrangements are TBD.
- **Suggested smallest next experiment:** secure one specific prospective shop's consent to review an actual booking-day scenario (website bookings + staff-entered calls/WhatsApp + arrivals + 10-minute grace) and, if feasible, participate in a controlled initial deployment/pilot. Determine whether the shop can realistically operate one appointment register; record counterexamples. The user's current clarification does **not** establish any such consent.
- **Later price test, not an invented price:** after a bounded package and actual delivery/operating costs are estimated, present a transparent price/terms proposal to the decision maker and capture an accept/reject/revise response. No fictitious budgets, price ranges or forecast conversions.
- **Phase readiness:** Detailed salon booking exceptions and formal rules belong in BA. Discovery can end with explicit unresolved commercial/operational risks if the next-step decision owner agrees to a conditional handoff; it need not become an endless feature interview.

## 6. Privacy and Fairness Guardrails (Discovery Hypotheses)

- Public customer interface should show barber profiles and available times, **not other bookers' names, numbers, photos, booking reason or appointment details**.
- The booking owner may retrieve their own confirmation/changes using an appropriate private mechanism; exact identity verification belongs in later design.
- Salon users see only data necessary for their assigned roles, with privacy and retention to be addressed in BA/design.
- A publicly visible queue is **not** required to achieve scheduling transparency. Transparency can mean showing which slots are bookable and honoring confirmed commitments, without exposing identities.
- Any owner-approved override, rebooking, substitution, lateness, cancellation or priority change should have an explicit policy and avoid surprising/quietly disadvantaging confirmed customers. Whether change history is required and at what level is BA scope.
- Customer-selected barber substitution should not occur silently; customer opt-in/approval is a strong proposed rule pending shop confirmation.

## 7. Risks, Uncertainties and Research Priorities

| Priority | Uncertainty | Why it matters | Lightweight way to check |
|---|---|---|---|
| High | Will owner/staff consistently record phone and walk-in reservations before confirming them? | Offline booking conflicts undermine the one-calendar promise | Walk through a busy-day case with 1–2 shop owners and working barbers |
| High | Are planned durations stable enough to book fixed start times? | Repeated overruns cause downstream waits | Sample several real service durations by service, bundle and barber; ask about variability |
| High | Can a proposed 10-minute grace period be enforced fairly without affecting later appointments? | Check-in disputes, released-window fit, late starts | Review real arrival and completion scenarios with owner/staff; simulate peak-day bookings |
| High | Will shop owners and staff agree to the proposer-selected single calendar and **equal 10-minute grace across confirmed channels**? | A product policy without real operating compliance may recreate unfairness | Validate policy with salon owner and working barbers; review actual busy-day examples |
| High | What happens when a walk-in arrives and the next reserved slot is close? | Fairness and throughput trade-off | Scenario walkthrough with shop staff |
| Medium | Will customers accept approximate starts + reasonable delays? | Core promise depends on realistic expectations | Show mock slot/confirmation wording to a few customers |
| Medium | Do different barbers take materially different time for same service? | Might change configuration level | Compare service timings and scheduling practices |
| Medium | Which observed offer types should be bookable in MVP versus only displayed or deferred? | Determines product scope, offer representation and honest capacity/price promises | Show 4 observed patterns and ask which must support booking end-to-end |
| Medium | Who is allowed to see customer contact and bookings? | Privacy, trust and support burden | Confirm owner/staff roles and minimum data collection |
| Medium | What exactly is sold and who operates updates, hosting, renewals and backups? | Commercial/IP and support sustainability | Buyer conversation and written scope/contract |
| Medium | Do initial customers need inquiry-only advertising campaigns and can staff convert them to a properly recorded appointment? | Prevents ambiguous customer promises and calendar conflicts | Ask a target salon for real inquiry→booking examples and test two distinct CTAs |
| Medium | Will target salon owners accept initially **free reservations without deposit or online checkout**? | Selected by proposer; some businesses may prefer deposits for costly/long services | Validate with candidate shop owners without expanding MVP scope before evidence |
| High | Can the **reported unpriced verbal willingness to buy** become a verified first-shop commitment and eventually a priced purchase? | E-29 + E-31 confirm only in-principle verbal interest; price acceptance and buying decision remain unverified | Ask whether the owner will act as a first-shop validation/pilot partner; after MVP scoping and cost estimation, test a real written quote and concrete buyer next step. Do not invent a commitment. |

## 8. Decision Register — Current Status

| ID | Direction / decision | State | Authority or next action |
|---|---|---|---|
| D-01 | Generic, reusable barber system; Doshma as possible first client | **Proposer direction confirmed** | Preserve across phases |
| D-02 | Preferred-barber selection central to customer journey | Strong hypothesis | Validate shop/customer expectation |
| D-03 | Branded website delivery with common-code reuse rights rather than subscription SaaS at launch | Proposer commercial direction | Clarify contract/maintenance obligations |
| D-04 | Independent deployment per salon vs tenant-based deployment | Not selected | Later technical design against shop/data/operational realities |
| D-05 | Choose lean initial MVP and confirmation policy | Open | Discovery, then BA validation |
| D-06 | Treat perceived queue unfairness and informal offline bookings as important problems | Discovery framing | Confirm via broader interviews |
| D-07 | Prefer appointment-start slots rather than a **public name-list queue** | **Proposer preference, leading concept** | Validate owner buy-in and customer tests |
| D-08 | One authoritative salon schedule regardless of intake channel | **Proposer preferred target operating model** | Owner/staff agreement; BA defines rules |
| D-09 | Public customers must not see other customers' booking identities | **Strong product/privacy principle proposed** | Confirm minimum data exposure and access roles |
| D-10 | Time estimates by service/offer + potential buffer | **Leading scheduling hypothesis** | Actual timings and capacity/late-start validation |
| D-11 | Promised maximum wait of 15 minutes | **NOT APPROVED; no evidence for guarantee** | Measure first; agree customer-facing service expectation |
| D-12 | 10-minute grace for **all confirmed reservations entered in the authoritative schedule**; after expiry and no verified arrival, the booking may be forfeited | **Proposer-selected policy (2026-10-29); salon-owner validation and boundary details pending** | Reconcile check-in, expiry, exceptions and next-customer fit in BA |
| D-13 | Walk-ins may take a forfeited slot only if there is sufficient usable time and all other bookings remain protected | **Proposed fairness/capacity principle** | Validate operating practice; BA rules and tests |
| D-14 | Limits on booking frequency and escalating repeated no-show sanctions (possible four-day suspension and later ban) | **DEFERRED — not approved for MVP** | Revisit after no-show evidence + fairness/privacy/identity policy review |
| D-15 | Apply grace rules equally to website bookings and staff-entered confirmed bookings | **Explicitly selected by product proposer (2026-10-29), not validated by salon owners** | Test adoption and document precise BA rule |
| D-16 | Initial arrival recognition via **authorized staff check-in in salon dashboard**, separated from actual service start | **Proposer explicitly agrees (2026-10-29); target shop not yet validated** | Investigate operational ownership and forgotten check-ins; defer precise exception and release rules to BA |
| D-17 | **Receptionist-equipped salons are the primary target segment**; if no receptionist exists, an authorized owner/barber may complete the **same staff-dashboard check-in** without alternative customer-facing check-in methods at launch | **Explicit proposer target-segment and operating decision (2026-10-29), owner/staff validation pending** | Validate peak-time usability and clarify role permissions in BA, without changing the core check-in flow |
| D-18 | Support observed diverse promotion forms (percentage, fixed advertised price, same-visit bundle, complimentary service) in a lean, brandable product; separate multi-visit prepaid packages and dynamic discounts as later options | **Observed patterns + candidate offer scope; not an approved MVP feature list** | Confirm whether all offers are directly bookable; owner validation and prioritization |
| D-19 | Support **both** directly bookable offers and advertising/inquiry-only campaigns, with explicit distinct customer actions and no phantom booking on inquiry | **Explicit proposer product direction (2026-10-29); salon-owner validation pending** | Define minimal content and confirmation rules in BA; validate actual examples and avoid premature CRM |
| D-20 | **First release allows free appointment reservation with no deposit and no online payment integration**; payment for salon services is a separate matter | **Explicit proposer decision (2026-10-29); buyer adoption unvalidated** | Keep checkout/refunds outside MVP; revisit only with evidence; do not confuse free booking with free haircuts |

## 9. Phase Boundaries and Handoff

**Discovery:** Is the operational change desirable, usable and viable for target shops? What is the lean promise, who benefits, and what evidence/assumptions support it?

**Business Analysis:** Owner-approved rules for walk-ins, late arrivals, no-shows, absences, breaks, booking precedence, booking modifications, duration settings, offer bundles, privacy roles and exceptions; verifiable requirements and acceptance criteria.

**System Design:** Logical components, journeys, data flows, interfaces, relevant diagrams, configuration and deployment strategy decisions.

**Backend Architecture:** Booking consistency and concurrency safeguards, data structures, APIs, auth/authz, privacy protections, reliability, backup and technical implementation contracts.

**Frontend/Implementation + QA/DevOps:** UI flow, mobile usability, tests of happy and failure cases, deployment/operations and shop handover. Testing is prepared early and runs throughout implementation, not just at the end.

### Next meaningful discussion / decision
**D-20 settled at proposer level:** Customers reserve appointments without deposits or online payment in the initial release. The direct-bookable versus inquiry-only promotion decision (D-19) also remains settled as a product direction; neither is independently validated by salon owners.

**Next high-value Discovery uncertainty: identifying a real first-shop validation partner.** At least one owner reportedly said he would buy and pay (E-29), but **no amount or range was discussed (E-31)**; another statement about most barbers buying (E-30) is one individual’s market opinion. Determine whether an interested owner will commit to **reviewing the real operating workflow or participating in an initial pilot**. Then finish lean MVP-scope review, test a properly scoped price/hosting/support proposal against actual buyer feedback, and preserve reuse/IP boundaries. Do not invent pricing, contract, pilot permission, or broad demand.

In parallel and before final MVP freeze, validate with an actual target salon the one-calendar discipline, practical service durations, staff check-in, 10-minute grace, offer-to-booking conversion, and its actual ability to operate the flow. Preserve decisions and avoid premature technical architecture commitments.

**Approval:** Product Discovery remains **DRAFT — NOT APPROVED**. The proposer has confirmed D-20 and previous proposer-level choices and clarified E-31 (no price discussed). The buyer signal is verbal and unpriced; there is no evidenced written/signed or paid purchase, first-shop pilot commitment, validated operating-policy adoption, or measured feasibility. Business Analysis readiness may be evaluated as a **conditional handoff** once the remaining high-consequence owner/operations questions and explicit scope boundaries are recorded, without pretending all commercial unknowns must be solved first.
