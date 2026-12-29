# Barber System — Product Discovery Working Record

**Version:** 0.1  
**Date:** 2026-11-26  
**Stage:** Product Discovery — Official Kickoff  
**Status:** Active / PD-01 in progress  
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

## 8. Design decisions explicitly not being finalized in Product Discovery kickoff

- Exact MVP feature details and booking policies — need real process evidence.
- Pricing amounts, package limits and default URL packaging — require customer/value/cost validation.
- Technology/frameworks, database ERD and API implementation — later BA and architecture stages.

**Existing team direction remains the baseline; these are not being reopened without evidence that warrants it.**

## 9. Handoff package at the end of Discovery

A single concise living document is enough if it clearly contains: discovery synthesis, evidence/assumptions, user segments and journey, problems/opportunities, alternatives, MVP boundary, success criteria, key decisions, and actionable BA handoff. Supplementary diagrams only when they materially clarify the workflow.

## 10. Change Log

- **v0.1 — 2026-11-26:** Official discovery kickoff; recorded team directions, evidence rules, adaptive work plan, market orientation and PD-01 initial question. No validated user interview yet.
