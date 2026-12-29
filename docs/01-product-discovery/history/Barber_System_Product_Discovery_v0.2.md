# Barber System — Product Discovery Working Record

**Version:** 0.2  
**Date:** 2026-11-26  
**Stage:** Product Discovery — Official Kickoff  
**Status:** Active / PD-01.1 current-state journey documented; impact validation next  
**Next phase:** Business Analysis (only after a fit-for-purpose handoff)

## 1. Mission

Understand the actual appointment-management work and unmet needs of the initial barbers/barbershops, validate the business opportunity, and agree on a right-sized pilot/MVP **before** designing or implementing the system.

**Operating principle:** Evidence before assumption; right-sized discovery, not maximum paperwork. Record decisions and deliverable handoffs.

## 2. Baseline — already agreed / known

| Statement | Evidence status | Consequence |
|---|---|---|
| The team reports approximately 3–4 interested pilot customers. | Founder/team-reported, not independently interviewed | Prioritize speaking with these people instead of broad speculative research. |
| Pilot types include individual barbers and branded shops with multiple staff/branches. | Founder/team-reported | Explore both operation types. |
| Product direction: multi-tenant SaaS backend and shared database with tenant isolation. | Team design direction; technically plausible, not a validated requirement | Preserve as solution hypothesis; avoid implementation details in discovery. |
| Standard branded storefront with shop identity, content and booking. | Team product direction; business value unvalidated | Investigate actual customer value and must-have elements. |
| Optional full custom website produced by Barber System team. | Team commercial/offer direction; willingness-to-pay unvalidated | Test who values and pays for this service. |
| Owner management through shared login/dashboard. | Team product direction | Validate roles, actors and workflows. |
| Commercial model: recurring SaaS subscription plus one-time design/setup fee as applicable. | Team commercial direction; prices and demand unvalidated | Test payment preferences and sustainable unit economics. |

## 3. Adaptive Discovery Roadmap

| ID | Focus | Sufficient outcome |
|---|---|---|
| PD-01 | Customer context and current work | At least one real appointment journey, main actors, single vs multiple branches, exceptions. |
| PD-02 | Problems and needs | Specific painful situations, frequency/severity where evidence exists, workarounds, responsible users. |
| PD-03 | Existing alternatives and value | Relevant competitor/alternative scan, differences and customer-reported relevance (not just vendor claims). |
| PD-04 | MVP and value proposition | Named first user and payer, defined first pilot jobs, must-have vs later, exclusions, success signals. |
| PD-05 | Validation and handoff | Decisions, evidence ledger, critical assumptions with test owners, concise Discovery → BA handoff. |

**Stop rule:** Stop expanding discovery when remaining uncertainty is low enough for the next phase or explicitly owned with a test. Do not grow the process to resemble a much larger venture.

## 4. Evidence discipline

- **DECIDED:** team decision, not automatically a verified market need.
- **REPORTED:** user or interviewee statement, attributable but not yet independently corroborated.
- **OBSERVED:** first-hand observed behavior, screenshot, workflow record, or directly witnessed event.
- **PUBLIC SOURCE:** statement supported by an external source; distinguish vendor assertions from independently verified facts.
- **ASSUMPTION:** testable belief still unproven.
- **OPEN / BLOCKING:** unresolved question preventing a downstream decision. Other unknowns may be deferred with owner and trigger.

## 5. Preliminary market orientation (not market validation)

Public product pages show that appointment scheduling, public booking links, staff calendars and barbershop management have existing alternatives:

- Fresha (official): https://www.fresha.com/for-business/features/scheduling
- Booksy Biz (official): https://biz.booksy.com/
- Jaylak, Egypt (vendor's website): https://jaylak.co/ar
- Stylx, Egypt (vendor's website): https://www.stylxapp.com/

These sources establish **offered product capabilities**, not proven market share, product quality, pilot willingness-to-pay, or that every customer needs those capabilities. Relevance to our pilots remains unvalidated.

## 6. Initial working opportunity statement — draft hypothesis

> Individual barbers and barbershop operators may benefit from a simple way to communicate their brand and enable reliable client bookings, while reducing the effort of managing appointments manually.

The statement above is a **hypothesis**, not a validated problem statement. Discovery must check whether booking friction, brand presence, staffing or another issue is the actual highest-priority problem.

## 7. PD-01 — First field inquiry

Start with one actual interested pilot or a concrete recent booking case. Ask the founder to reconstruct the journey **as it happened**, not how the software might ideally work:

**A customer wants a haircut: How does the appointment happen today, from first contact through attendance/completion?**

Record: initial channel (call / WhatsApp / walk-in / Instagram / other), who responds and controls availability, how staff/branch/time is chosen, whether the slot is written anywhere, confirmation/cancellation/no-show, and any real incident. Ask for a second independent account or real evidence only if a high-impact claim changes the proposed product.

## 8. PD-01.1 — Appointment journey and handling walk-ins (2026-11-26)

### Field evidence

**Source: founder's first-hand familiarity with barber operations, relayed in chat. Evidence ID: E-PD-001. Type: REPORTED.** This is a description of one or more familiar operational situations and has not yet been corroborated by a named pilot or activity record. Do not generalize to all barbershops.

1. Established/regular customers who personally know their barber may arrange a visit by WhatsApp directly with that barber.
2. The barber estimates a suitable appointment time from memory and replies to the customer.
3. When the booked customer arrives and the barber is already occupied, the customer waits until the barber is available; the verbal/WhatsApp time does not necessarily guarantee immediate service.
4. If a booked customer and a walk-in arrive at the same time, the described barber tends to prioritize the booked customer.
5. If a walk-in arrives before the booked customer, one response is to assign that walk-in to another available barber.
6. If other barbers are occupied and the primary barber is idle, the primary barber may start serving the earlier walk-in rather than wait for the booked customer's arrival. This may delay the later-arriving booked customer.
7. In this case, appointment agreements are informal and mainly used with customers personally known to the barber.

### Current-state conditional flow (descriptive, not proposed software rules)

```text
Regular customer knows barber
  -> WhatsApp message to barber
  -> Barber estimates time from memory
  -> Customer arrives
       |- Barber busy -> customer waits
       |- Booked and walk-in arrive together -> booked customer generally preferred
       `- Walk-in arrived earlier
            |- Another barber available -> redirect walk-in
            `- Other barbers busy and primary barber free -> primary barber may serve walk-in first
```

### Initial actors and operational concepts

- **Regular customer with informal agreement** (not yet proven to be a formal reservation).
- **Walk-in customer** (arrives without advance agreement).
- **Primary barber** (estimates time and decides whom to serve).
- **Other barbers in shop** (may absorb walk-ins when available).
- **Potential concepts for BA investigation:** time estimates vs promised start times; customer priority; barber assignment; occupancy and duration; branch-level rules (not determined yet).

### Research interpretation, not confirmed universal problems

**H-PD-001:** Informal appointment arrangements without a reliable shared schedule may contribute to uncertainty about start times and appointment priority; *we have not yet established severity, frequency, actual losses, or whether the barbers see this as worth paying to solve*.

**H-PD-002:** Combining appointments with walk-ins may be core to the operating model; a software process that mandates booked-only service could be counterproductive. Validation required.

### Important boundaries: what the account does NOT establish

- No verified incident of lost revenue, customer conflict, cancellations, or no-shows was provided.
- No direct interview of a pilot customer recorded so far.
- The shop's exact method of tracking incoming walk-ins, service duration, pricing, payment, and staff roles remains unknown.
- No formal prioritization or allocation rule is yet approved for the future system.

**Next high-value question:** Have these conflicts or waits caused a specific problem for the barber or customers in a real incident? If yes, record what happened, to whom, and the consequence; if no, note this may be a tolerable behavior rather than the primary product pain.

## 9. Design decisions explicitly not being finalized in Product Discovery kickoff

- Exact MVP feature details and booking policies — need real process evidence.
- Pricing amounts, package limits and default URL packaging — require customer/value/cost validation.
- Technology/frameworks, database ERD and API implementation — later BA and architecture stages.

**Existing team direction remains the baseline; these are not being reopened without evidence that warrants it.**

## 10. Handoff package at the end of Discovery

A single concise living document is enough if it clearly contains: discovery synthesis, evidence/assumptions, user segments and journey, problems/opportunities, alternatives, MVP boundary, success criteria, key decisions, and actionable BA handoff. Supplementary diagrams only when they materially clarify the workflow.

## 11. Change Log

- **v0.1 — 2026-11-26:** Official discovery kickoff; recorded team directions, evidence rules, adaptive work plan, market orientation and PD-01 initial question. No validated user interview yet.

- **v0.2 — 2026-11-26:** Logged founder-reported informal WhatsApp booking and walk-in precedence cases (E-PD-001); formalized H-PD-001 and H-PD-002; prioritized checking experienced consequences before assuming pain severity. No new feature or architecture decisions approved.
