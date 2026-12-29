# Barber System — Product Discovery Working Record

**Version:** 1.5  
**Date:** 2026-11-27  
**Stage:** Product Discovery — PD-05 handoff closure  
**Status:** PD-05 complete; Discovery closed **for BA handoff** (not validated commercial success, not production release authorization). Hybrid is one appointment system with two booking channels; in-branch visitors get actual reservations. Trial results, operator feasibility and commercial terms remain unverified and explicitly owned for BA/pilot tests.  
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

**PD-01.2 answer:** Yes. Founder has personally witnessed disputes in peak periods; see §8A E-PD-002 below.


## 8A. PD-01.2 — Experienced consequences in peak periods (2026-11-26)

**Evidence ID:** E-PD-002  
**Source:** Founder, first-person recollection of incidents personally witnessed at barbershops.  
**Evidence type:** Reported direct observation; not an independently interviewed or quantified account from a named pilot.  
**Relationship:** Extends E-PD-001 rather than superseding it.

### What the founder actually reported

1. Informal mixed booking and walk-in handling has caused **actual problems**, particularly during peak periods.
2. Walk-in customers who arrived earlier may become very upset if a customer who previously arranged an appointment with the barber is served first.
3. Some walk-ins perceive this priority as preferential or VIP treatment, leading on some occasions to arguments with the barber.
4. In some incidents, the informally booked customer joins the argument, creating a multi-party conflict.
5. When an informally booked customer arrives as agreed but the barber remains busy, the customer may be irritated; according to the founder's qualitative account, the customer **usually waits**.
6. The barber feels stressed by competing expectations, especially if the barber has started serving an earlier walk-in and anticipates a substantial delay to the booked customer.

### Discovery interpretation and limits

- **PS-001 / Problem Statement (supported locally):** In the observed informal mixed appointment/walk-in context, unclear or inconsistent priority expectations can lead to customer complaints, occasional arguments, possible appointment delays and barber stress, especially at peak periods.
- **Confirmed from witness testimony:** customer disputes and barber stress are reported as having occurred in places the founder observed; they are no longer merely hypothetical.
- **Not yet confirmed:** actual incident counts, proportions of affected bookings, measurable delay duration, loss of customers/revenue, willingness to pay, which of the initial 3–4 pilots experience the same pattern, and whether a digital process alone would solve expectations.
- **Working opportunity (still a hypothesis):** provide clearer, shared expectations for booked vs walk-in arrivals and support reliable real-time queue/availability management without unnecessarily excluding walk-ins.
- **No policy or feature approved yet:** booked-first, first-arrived-first-served, hybrid priority, guaranteed starts, walk-in queue UI, notification system, or booking deposits. These must follow operational discovery and trade-off analysis.

### Next question — PD-01.3 (one high-leverage inquiry)

**When the shop gets busy and several customers arrive without appointments, who actually organizes their order and assigns them to specific barbers, and how do they keep track of whose turn is next?** Capture a real example rather than an ideal process; if practice varies between shops, label the shop type.

### Decision status

**PD-01.2: Completed as qualitative problem-existence discovery.** Severity, cross-pilot generalizability, and business priority remain for lean validation; no need for a lengthy research loop before continuing current-state process mapping.


## 8B. PD-01.3 — Walk-in intake, informal queue ownership, and barber preference (2026-11-26)

**Evidence ID:** E-PD-003  
**Source:** Founder account of familiar barbershop operations, including situations previously observed.  
**Evidence status:** Founder-reported qualitative operating patterns; the percentage below is an unverified estimate, not a measured prevalence statistic or market research result.

### Founder-reported current behavior

1. The founder estimates that **around 90%** of barbershops they know do not have a designated receptionist or staff member coordinating incoming customers. **Do not repeat 90% as a verified Egypt-wide figure.** The estimate needs a defined sample if quantified prevalence becomes decision-critical.
2. A barber may informally track customers who appear to be regulars/personal customers and remember roughly when they arrived.
3. Some customers have a **specific-barber preference** and wait for that barber.
4. Other customers are **barber-flexible** and will accept service from whoever becomes available.
5. In a conflict the founder described, a flexible customer waiting longer may see a later-arriving customer served first by an available barber, leading to resentment about queue fairness.
6. In some shops, a senior/lead barber informally watches arrivals and coordinates the order.
7. In many observed contexts, the process is based on staff and customer familiarity rather than a standardized, visible queue.

### Current-state flow (descriptive only)

```text
Customer enters without prior booking
   |
   +-- Wants a named barber --> Waits for that barber's informal turn
   |
   `-- Any barber is acceptable --> Waits for any available barber
                                      |
                                      `-- Another customer may be served earlier
                                           despite arriving later --> perceived unfairness/dispute

Coordination varies: individual barber memory/observation, sometimes lead-barber coordination;
no dedicated receptionist in the founder's typical examples.
```

### Important analytical distinction

- **Arrival order**, **barber choice**, **prior appointment commitment**, **actual availability**, and **service start time** are five separate operational facts.
- Different queue expectations could be legitimate simultaneously; **a single shop-wide FIFO queue is not established as the right solution**.
- A booking system also needs a realistic operational owner for walk-ins, but **no software intake feature or role is approved yet**. If barbers are busy working and no receptionist exists, any manual arrival-recording requirement may be ignored.
- This creates **H-PD-003: Low-friction coordination is critical for adoption in shops with no receptionist**. Must test with real pilots; not an implementation requirement yet.

### Decision and validation outcome

- **PD-01.3: Sufficiently completed** to describe informal intake, staff allocation, and queue expectations for the current-state baseline.
- **PD-01 current-state work: conditionally complete** from founder-reported experience for the next discovery question; confirm material differences directly with pilots before finalizing MVP rules.
- **PS-001 strengthened:** Conflict is not limited to prior WhatsApp appointments vs walk-ins; confusion can occur **among walk-ins themselves** when personal-barber loyalty and first-available service coexist.
- **No solutions approved:** dedicated receptionist, tablet check-in, public queue display, automatic barber assignment, strict first-arrived-first-served, mandatory prebooking, and booking deposits remain options only.

### Next question — PD-02.1 (focus on actual purchaser motivation)

**When the 3–4 interested pilot barbers asked for a website and booking system, what reason did each of them actually give for wanting it?** Distinguish customer quotes from founder interpretations. This identifies whether queue disputes, marketing/brand identity, new customer acquisition, staff coordination, or something else is the primary buying trigger. Do not ask for hypothetical feature lists yet.

## 8C. PD-02.1 — Reported buying motivations and desired outcomes (2026-11-26)

**Evidence ID:** E-PD-004  
**Source:** Founder describing reported reasons of interested barbers and his interpretation of customer behavior.  
**Evidence status:** Founder-relayed, aggregate account; not separately attributed to any named pilot interview. No independent confirmation of willingness to pay or actual customer acquisition impact.

### What was reported

1. Interested barbers want to **organize appointments and reduce disorder**.
2. They see **waiting time** as a significant customer frustration. They believe a more predictable booking experience could help **attract customers**.
3. They want a **professional branded website** to display their business identity, professional images, promotions and offerings, and support marketing.
4. They want **clearer/more consistent service prices** instead of payment being determined by the customer's personal discretion or social norms.

### Opportunity framing

Two linked value categories emerged:

- **Operational:** booking coordination, reduced queue conflict and uncertainty, price clarity.
- **Commercial:** credible brand presentation, offers and marketing, possibility of customer acquisition.

**Working value proposition (hypothesis):** A branded online presence and practical appointment-management service may help barbershops communicate their services and prices, coordinate bookings and walk-ins more predictably, and offer customers a clearer experience.

### Key distinctions and limits

- These are reported **buyer motivations**, not a prioritized needs list verified independently per pilot.
- "People will choose a shop with booking/no waiting" is the founder's **market hypothesis**, not a proven conversion or zero-wait outcome.
- A software booking system cannot promise **zero waiting**; honest outcomes to investigate are reduced delays, more predictable appointments and clearer communication.
- "Fixed prices" might mean no published list, a customary list with discretionary payments, negotiation, informal tips, or other practices. **Do not decide pricing enforcement, online prepayment or tipping policy without clarification.**
- No numeric waiting-time baseline, booking volumes, price variation, marketing conversion or willingness-to-pay measures have been established.

### Refined problem / hypothesis register

- **PS-001 (existing):** Ambiguous mixed appointment/walk-in priority and informal queue coordination can produce disputes and waiting uncertainty.
- **H-PD-004:** Accessible brand presentation and clear services/offers could improve perceived professionalism and customer discovery; customer conversion remains untested.
- **H-PD-005:** Transparent service prices may reduce payment ambiguity/friction; need to identify actual causes and controls before selecting a solution.
- **H-PD-006:** Customers and owners may value **reduced/unpredictable waiting**, not necessarily a guarantee of immediate service; test expectations with pilots and end customers.

### PD-02.1 status and next question

**PD-02.1: Qualitatively sufficient to proceed, pending attribution and prioritization by the 3–4 pilots.** Do not prolong by collecting a comprehensive survey now.

**PD-02.2, one material clarification:** When a customer "controls the barber's pay," is there **no fixed or posted service price** and the customer offers whatever they like, or does the barber have a standard price that some customers try to negotiate or pay less than? Ask for the actual shop practice before deciding what pricing capability belongs in the MVP.


## 8D. PD-02.2 — Pricing practice: customer-discretionary payment (2026-11-26)

**Evidence ID:** E-PD-005  
**Source:** Founder directly describing familiar barbershop pricing practices and reported desire among barbers to change them.  
**Status:** Founder-reported qualitative evidence; the prevalence claim ("most barbers") is not a measured population statistic, and no separate pilot/barber interview has yet substantiated it.

### Reported current practice

1. In the reported shops, service prices are **not set or posted as fixed amounts**.
2. Customers determine what they consider appropriate to pay, making compensation discretionary.
3. The founder reports that many barbers would like to stop this practice but feel socially uncomfortable discussing or enforcing prices with regular customers.
4. According to the founder, relatively few barbers in the contexts known to him have adopted fixed prices.
5. The founder expects the Barber System to eliminate this ambiguity and disorder by introducing consistent service pricing. **This is a proposed product outcome, not a validated result.**

### Problem statement and key distinction

**PS-002 — Informal discretionary service payment:** In barbershops with no explicitly agreed service prices, customers may determine what to pay after service, while barbers reluctant to negotiate or object have limited ability to establish predictable charges. This creates pricing ambiguity and potentially affects revenue predictability; the size of any monetary impact is not yet measured.

- **Price communication** (publishing a menu/service fee) is achievable through a storefront and can help set expectations.
- **Price agreement** (customer sees/accepts the stated amount during booking) requires an appropriate customer journey and clear terms.
- **Payment enforcement** (the barber actually collects the amount) is a separate human and operational behavior. A website alone does not physically or contractually guarantee that a walk-in or post-service payer will pay the advertised amount.
- Fixed price need not prohibit **voluntary tips**, authorized discounts, or additional services; their policies remain unselected.
- A full online payment gateway, advance payment, receipts, cash register, and exception policy are **candidate options**, not yet approved features or MVP requirements.

### Opportunity and risks

- **H-PD-005 refined:** Clear posted prices and explicit pre-service price acknowledgment may reduce ambiguity and give barbers a neutral reference when requesting payment. Validate with pilots and real customer acceptance.
- **H-PD-007:** Owners/staff will actually apply published prices consistently instead of continuing to accept whatever amount is offered. This is a high-leverage behavioral assumption: if false, a published price list alone will not meet the claimed goal.
- Avoid promising the product will "completely prevent" discretionary payment until operating policy and observed adoption support that claim.

### Discovery checkpoint

**PD-02.2: Sufficiently clarified** as an actual reported pricing model/problem. No additional survey required now. One essential question remains about enforcement behavior, before selecting a solution or MVP scope.

**PD-02.3 / next question — realistic shop behavior:** If a customer booked a service shown as EGP 150 and tried to pay EGP 100 in cash after it, would the barber/owner genuinely request the full EGP 150, or still accept the smaller amount because of social pressure? Ask based on observed behavior or direct pilot intention, not hypothetical ideal adoption.

## 8E. PD-02.3 — Expectation of price collection after advance disclosure (2026-11-26)

**Evidence ID:** E-PD-006  
**Source:** Founder’s judgment, based on long personal familiarity with barbershop practices, in response to a concrete hypothetical (service shown as EGP 150; customer offers EGP 100 after service).  
**Evidence status:** Founder-reported behavioral expectation, **not** an independently witnessed paid-price experiment or pilot interview; 150/100 EGP is an illustrative scenario, not validated local price data.

### What the founder said

- In the founder’s expectation, when a customer has seen a fixed advertised price before the visit, the barber would normally feel able to request the remaining balance.
- Occasionally a barber might still accept less, but the founder expects repeated short payments to make the barber more willing to insist on the stated fee.
- An advance understanding through the booking platform is viewed as an important source of confidence and a neutral reference when collecting the fee.
- The founder used an informal "one case in 100" illustration to convey rarity, **not a measured rate**; do not report as a metric.

### Interpretation and decision

- **PS-002 is strengthened qualitatively:** price clarity addresses not only customer information but also the barber’s discomfort in requesting payment.
- **H-PD-007 updated:** Showing a service price clearly before booking, recording the customer’s acknowledgment, and normalizing a fixed-price policy **may make staff more willing to ask for the agreed price**. This remains a behavioral hypothesis for observation with pilots.
- **Discovery decision PD-D-002 (provisional value-level):** Explicit service-price communication **before booking** belongs in the leading candidate MVP outcomes. It is *not yet* an approved implementation requirement, payment gateway, price-enforcement mechanism, or claim of guaranteed collection.
- This evidence does **not** justify mandatory online prepayment, deposits, an integrated POS, a full billing module, or the promise that every payment will match the list price.
- Validate with each initial pilot: whether it will post prices, tell customers prices before performing walk-in services, and actually collect them in practice.

**PD-02 pricing inquiry status:** Qualitatively sufficient to move forward. Do not repeat the same hypothetical or inflate the founder’s estimated frequency.

## 8F. PD-03 — Lean alternatives scan (2026-11-26)

**Evidence ID:** E-PD-007  
**Source type:** Public vendor self-descriptions; capabilities shown, not independent claims of results, adoption or local market share.

| Alternative | What its public material says it offers | Relevance / evidence limit |
|---|---|---|
| Existing manual process | Walk-in plus direct WhatsApp agreements as founder observed | Actual current behavior; not a software vendor |
| Jaylak (Egypt) | Barber/salon appointment scheduling, walk-in and WhatsApp/phone entries in a shared calendar, team and services with prices | Directly relevant product claims; pilot access and user adoption unknown. Sources: https://jaylak.co/ar/features/bookings and https://jaylak.co/ar/features/team |
| Fresha | Barber appointment management and walk-in support; business calendar and booking | International feature reference; not proof of fit for initial pilots. Source: https://www.fresha.com/for-business/barber |
| Booksy | Online booking, team management, marketing and business features | International reference, not proof of local availability, price suitability or differentiation. Source: https://biz.booksy.com/ |

**Initial takeaway:** Online booking, staff scheduling, walk-in support, and published prices exist in competing products. Barber System’s differentiated value (e.g., local onboarding, owned-feeling branded storefront, real-world booking-plus-walk-in workflow) is **a hypothesis, not verified competitive advantage**.

**PD-03.1 update:** One pilot reportedly built a website and an internal customer-data tool using Claude and tried the latter privately, without publicly deploying the website. See E-PD-008 (section 8G). The reason for non-public launch remains unknown.

## 8G. PD-03.1 — Pilot's prior DIY tool created using Claude (2026-11-26)

**Evidence ID:** E-PD-008  
**Source:** Founder account of one of approximately 3–4 interested pilot barbers.  
**Evidence status:** Founder-relayed account of a specific pilot's past behavior. No direct tool inspection, interview, usage analytics, or client confirmation yet.

### What is known

1. At least **one interested barber independently created a system and a website for his brand using Claude**.
2. The barber **did not deploy the website to public hosting or connect a domain**.
3. He **used the tool for a period of time privately to organize customer information**.
4. It is **not yet known** whether the tool had working customer-facing booking, what customer data it stored, whether it is still used, whether it met his needs, or why the website was not made public.
5. This is evidence of **initiative and hands-on experimentation with a digital alternative**, not evidence of a failed product or proven willingness to pay for Barber System.

### Interpretation — not yet validated

- **DIY AI-assisted building is a real alternative to buying a software service** for at least one pilot, alongside manual WhatsApp, competing booking tools and agencies.
- Potential additional value of Barber System may lie in **deployment, ongoing operations, reliable public booking, support and upkeep**, *if* those are the actual gaps; do not claim them as the pilot's objections yet.
- Private customer-record organization and a public customer-booking website are different workflows. His use of the first does not prove the second is needed or working.

### Decision and narrow next inquiry

**PD-03.1: Prior digital alternative documented.** The reasons for non-public launch were subsequently reported in E-PD-009. Avoid presuming technical failure or lack of product need.

**PD-03.2 — One high-value question to founder:** Why did this barber not put the website online? Did he only intend an internal customer-data tool, or want a public booking/brand website but face a specific obstacle (cost, setup, functionality, trust, or something else)? If unknown, ask him directly and record the answer as a separate primary-source observation.


## 8H. PD-03.2 — Non-launch reasons and fear of losing customer relationships (2026-11-26)

**Evidence ID:** E-PD-009  
**Source:** Founder relays the pilot barber's stated concerns and describes his own, distinct opinion.  
**Evidence status:** Reported customer objection via founder (second-hand pilot statement); not yet confirmed in a direct recorded pilot interview, and no observed post-launch business impact.  

### Reported reasons for not launching the DIY site

1. **Deployment effort:** The barber perceived hosting and domain setup as extra work and lost motivation to complete public launch. This is a reported convenience/operations barrier, not proof that actual hosting cost was prohibitive.
2. **Relationship and adoption risk:** The barber feared moving to a booking system could damage relationships with established regulars, despite expecting possible added visibility. Two concrete feared scenarios:
   - An existing customer arrives without a booking, is turned away or told to return later, and interprets this as disrespect.
   - A walk-in waits in the shop, sees a newly arriving booked customer served first, and feels unfairly treated even though the appointment has priority.
3. These are **anticipated harms** voiced by the barber, not proof that a production booking system has already caused such losses in this shop. Nevertheless, prior witnessed priority disputes (E-PD-002 / E-PD-003) make the underlying mechanism plausible.
4. The founder separately expresses a more assertive preference for standardized booking, and believes possible lost walk-in customers could be replaced by newly acquired customers. **This is a strategic hypothesis, not evidenced retention/acquisition economics.**

### Key discovery insight / additional problem hypothesis

**PS-003 — Adoption and relationship friction:** Transitioning from informal visit/priority practices to structured reservations may create perceived unfairness and anxiety for loyal walk-in customers, and may discourage barbers from activating a public booking system. The concern is commercially material because an owner must use and promote the system for the product to deliver value.

**Two separate customer jobs:**
- Owner wants less uncertainty and greater operational control without antagonizing valued regulars.
- End customer wants to know whether an appointment is required, whether walk-ins are accepted, and why someone else is served first.

### Alternatives at the policy level (NOT approved MVP features)

| Policy candidate | Advantage | Risk / caveat |
|---|---|---|
| Appointment-only | Clear scheduling and advance allocation | High transition friction for legacy walk-in trade |
| Mixed bookings + walk-ins with explicit priority | Protect booked times while still allowing unbooked customers | Needs a simple, communicated capacity and handoff rule; some waiting remains |
| Walk-in-first / purely informal | Familiar to legacy patrons | Continues disputes and can make booked times unreliable |

**Working recommendation to test:** a mixed operating policy with clearly communicated booking precedence and realistic walk-in availability. This is a testable policy direction, **not** an automatic choice of queue algorithm, check-in UI, or promise of zero waiting. Staff may only fit a walk-in before an upcoming booking when the expected service duration permits; an idle five-minute gap does not justify a 25-minute service that would overrun a protected slot.

### External feasibility / market practice check

- Booksy publicly documents a sample walk-in policy that welcomes walk-ins but gives scheduled appointments priority: https://support.booksy.com/hc/en-us/articles/33391748628626-How-to-set-up-my-policies . It shows coexistence is a known policy option; it does not establish acceptance by Egyptian pilots.
- Square documents optional appointment waitlists and staff-added walk-ins: https://squareup.com/us/en/appointments/features/waitlist-software . This is an example of an existing product capability, **not** a commitment to build a comparable waitlist in our MVP.

### Discovery judgment, minimal validation and next decision

- **PD-03 closed sufficiently for next-stage exploration:** We now understand the relevant DIY alternative, concrete reasons for non-launch, and a significant adoption objection. Do not re-open broad competitor research absent a decision-changing gap.
- **H-PD-008:** A combined booking/walk-in policy, explained transparently to customers, may reduce the barber's fear of alienating regulars while improving appointment reliability. Validate with the concerned pilot and at least one other shop before deciding the pilot rule.
- **H-PD-009:** The business benefit of new customer acquisition could compensate for churn of dissatisfied regulars. **Unverified:** no churn, conversion, revenue, or replacement rates supplied. Do not use this to justify losing customers as a default rollout strategy.
- **Fast evidence option, no code required:** Walk the pilot through the two specific conflict scenarios and compare appointment-only vs mixed booking/walk-in rules; if willing, trial a visible written policy with a basic manually maintained appointment list on a busy shift. Observe customer complaints, lateness, owner effort, actual handling of walk-ins and willingness to continue. No fabricated numerical improvement targets.
- **One narrow next question for PD-04:** Would the concerned pilot be willing to test a **mixed appointment + walk-in** policy with explicit communicated priority, rather than converting his shop to mandatory booking from day one? Record willingness/refusal and why.

### Decision level

**PD-D-003 — Lean adoption direction (provisional):** Do not assume "all customers must pre-book" or make loss of regulars an accepted cost. Treat acceptance of a practical mixed policy as a key pilot feasibility test. Final operating rules move to BA after validation. This does not alter the team-agreed multi-tenant architecture.


## 8J. PD-04.1 — Conditional pilot adoption of hybrid bookings (2026-11-26)

**Evidence ID:** E-PD-010  
**Evidence source:** Founder relays a follow-up conversation with the same pilot barber who voiced customer-relationship concerns.  
**Type/status:** Reported customer willingness, second-hand; a decision to **try** an operating approach after software is ready, **not** proof of feasibility or observed customer acceptance.

### Exact reported outcome

- Founder proposed allowing **online bookings and walk-ins together**.
- The pilot barber said it was the **best option considered so far**, wished to proceed with it, and expressed uncertainty about how it would work in practice.
- The pilot prefers to try the model when the system is delivered and adapt if issues occur.
- This does **not** establish that customers will understand priority, that wait times will fall, that staff will consistently manage walk-ins, or that revenue will rise.

### Decision PD-D-004 — Pilot operating direction

**Status: Approved for exploration/pilot design, conditional on live testing.**

Adopt a **hybrid appointment + walk-in model** as the preferred direction for the first pilot. Maintain clear commitment to advance bookings while offering walk-in customers an honest alternative when staff and service duration allow. Do not commit to mandatory online bookings, zero waiting, or a complex digital queue as an MVP requirement. BA will clarify the priority, late-arrival, capacity, service-duration, handoff, and exception rules with the shop.

### Lean validation strategy

The barber's proposed timing (test when the system is ready) is recorded accurately; early, no-code walkthrough of two conflict cases remains optional if convenient, not a gate that delays the pilot. After first use, observe: appointment-start delays and reasons, actual handling of walk-ins, disputes or dissatisfaction, additional steps imposed on busy barbers, and whether the owner wants to continue. Quantitative targets and frequency will be decided after baseline measurement; do not invent impact numbers.

### Incremental MVP consequences (candidate, not fully prioritized)

- A public branded booking surface with explicit booked time/service selection.
- Basic barber/service availability management and tenant-restricted owner controls.
- A *minimal* process for accommodating and explaining walk-ins without silently displacing confirmed appointments; exact UI or queue feature is **not yet approved**.
- Pricing visibility and agreement plus brand presentation remain previously reported customer goals.
- Multiple branches/staff are known customer contexts, but the minimum first-pilot slice and role requirements require explicit selection.

### Next focused inquiry

Select the **first anchor pilot** (single-barber shop vs multi-barber/multi-branch brand) to prevent the first build from trying to serve every variant at once. Preserve shared-core flexibility, but derive the first operational workflow from one real shop, then check the remaining pilots for differences.

## 8K. PD-04.2 — Pilot segmentation and reference workflow (2026-11-27)

**Evidence ID:** E-PD-011  
**Source:** Founder report in conversation; first-hand founder knowledge and relayed prospective-customer intentions.  
**Status:** REPORTED — no individual pilot contract, start date, test access, or public deployment established.

### New customer-context facts as reported

1. The prospective customer who accepted trying the hybrid appointment + walk-in approach operates **a brand with multiple branches, and each branch has multiple barbers**.
2. It is **not established that this business will be the first live pilot**, although the owner has expressed an intention to try the platform.
3. Other interested parties include **independent barbers** and **single-branch barbershops with multiple barbers**; founder says they intend to use the software when ready.
4. “Ready when finished” is **reported willingness**, not a confirmed commitment or proof of adoption or payment.

### Pilot archetypes to cover (not necessarily separate products)

| Archetype | Business shape | Key discovery concern | Approach |
|---|---|---|---|
| P-A | Individual barber | Simplest scheduling and owner operation | Treat as single-location, one-barber case |
| P-B | Single branch, multiple barbers | Individual barber choice vs any-available barber; overlapping appointments | **Recommended reference workflow** for detailing first use cases |
| P-C | Multiple branches, multiple barbers | Branch-specific availability and oversight | Validate against the shared reference workflow with an additional branch dimension |

### Decision PD-D-005 — Working pilot reference strategy

**Proposed, non-blocking operating decision:** Do **not** designate the multi-branch operator the guaranteed first customer. Choose **single-branch, multi-barber** as the *reference workflow*, because it exercises staff scheduling and barber assignment while remaining simpler to reason about than multiple branches. Validate this reference against P-A and P-C using targeted edge cases. This reference does **not** exclude multi-branch users from the pilot or commit to postponing all branch support.

**Product-shape implication, not technical design approval:** The first product should conceptually account for a business having one or more branches and one or more barbers. Whether every multi-branch administration feature belongs to MVP must follow from concrete customer workflows, not be assumed. Advanced cross-branch analytics, franchises, and other speculative complexity are not implied.

### Evidence and uncertainty boundaries

- Customer types: supported by founder's reports, not representative market statistics.
- Multi-branch owner hybrid willingness: one prospective customer's expressed intention, not a demonstrated operating result.
- First actual participating/paying customer, how frequently owners/staff use the dashboard, and who updates walk-in/appointment status remain to be verified. Do not let choice of a named anchor prevent the next step.

### Next highest-value PD-04 question

Who actually operates appointment administration in each shop: **owner only**, **individual barbers managing their own schedules**, or **a branch manager/another person**? This influences adoption burden and the minimum MVP role/workflow set. Focus the immediate inquiry on the multi-barber shop; note differences for single-barber and multi-branch operations only if material.

## 8L. PD-04.3 — Appointment Dashboard Ownership (2026-11-27)

**Evidence ID:** E-PD-012  
**Source:** Founder deliberation, informed by previously reported shop operating conditions.  
**Status:** Founder/team design preference and product recommendation; no direct multi-role usability trial yet.

### Decision context

- The founder considered two competing MVP choices: (a) owner alone manages all barbers' bookings, and (b) each barber logs in and manages his/her own bookings.
- The founder explicitly wants the initially selected approach to remain extensible to the other later, and wants to avoid overengineering at this stage.
- Prior field evidence: informal walk-in coordination, few receptionists in the observed shops, simultaneous barber-specific and any-available customer flows, plus interested multi-branch prospects. The previously stated ~90% no-reception figure is a personal estimate, **not** a market statistic.

### Options considered

| Option | Benefit | Material operational cost/risk | Disposition |
|---|---|---|---|
| Owner-only account for all booking actions | Minimal access and training | Owner may be occupied or offsite; especially weak in multi-branch shops | Not preferred as an absolute rule |
| Every barber must use an individual booking dashboard | Staff-level ownership and local updates | Higher onboarding burden; adoption depends on busy barbers constantly using the tool | Defer as a mandatory MVP requirement |
| Owner-led operations with optional delegated branch operator | Owner retains oversight while branches can act locally; avoids forcing full staff accounts | Needs minimal branch-scoped access and clear responsibility | **Recommended MVP working decision** |

### PD-D-006 — Lean operational-access decision (proposed for team confirmation)

1. The **business owner** is the primary accountable administrator with access to that tenant's authorized branches and appointment views.
2. Every barber exists as a **schedulable staff resource**, with services/availability/bookings, **without requiring a login** in MVP.
3. A branch can optionally designate a **branch operator** (e.g., senior barber or branch manager) to perform booking operations in that branch when the owner cannot be present; this is an operational role, not a mandatory receptionist role.
4. **Online reservations are created by customers and reflected automatically**, not re-entered by the owner or each barber. Exact handling of walk-in registration, appointment starts/completion, delays and changes remains a lean BA workflow design decision; do not require manual tracking of every physical action unless validated.
5. Access boundaries: owner and branch operators must use their **own accounts**, not share a common password. Operator access is constrained to assigned branch(es); unrelated tenant data remains isolated.
6. Future individual barber portal remains possible **without restructuring tenant/branch/appointment ownership**: staff identity can later be linked to an authorized user account, with barber-limited views and actions. This is an *evolution constraint*, not a requirement to ship individual barber dashboards now.
7. If the earliest live pilot has no capable branch operator and the owner cannot practically maintain walk-in/appointment accuracy during busy periods, the workflow must be revisited **before asserting operational fitness**. Do not imply delegated access alone resolves peak-time friction.

### What is established vs not established

- **Established in project dialogue:** founder is undecided owner-only vs staff-only, values right-sized MVP and future evolvability.
- **Supported hypothesis from discovery:** forcing every barber to operate the app could add friction; owner-only could bottleneck multi-branch shops.
- **Not yet validated:** which user can reliably perform two or three crucial operations during real peak hours; actual need for a branch operator at each pilot; feasibility of minimal walk-in handling without slowing barbers.

### Focused validation (no new research loop)

At pilot onboarding, identify who will (1) monitor bookings, (2) handle an arriving walk-in or changed appointment, and (3) resolve a conflict if the owner is absent. Confirm by a brief walkthrough with the actual shop; log a named responsible **role**, not necessarily a named person. If owner-only works in a solo shop, do not force delegation. If multi-branch branch actions are required, enable the minimal operator role. No full personnel management or employee self-service platform is implied.

### Next step

PD-04: consolidate candidate MVP jobs and exclusions from evidence, then do one lean fit check against the solo, single-branch multi-barber and multi-branch pilot cases. Keep actual implementation/RBAC model for BA/System Design rather than prescribing technical details here.

## 8M. PD-04.4 — Lean MVP Scope Prioritization (2026-11-27)

**Evidence:** Synthesized from E-PD-001…E-PD-012 and proposed PD-D-004…PD-D-006. **Type:** product inference and working recommendation; not newly gathered field evidence. No new pilot customer interview, commitment, pricing acceptance, or measured operational outcome is implied.

### Prioritization rule

A candidate is **MVP Core** when removing it makes the initial promised customer journey impossible or makes a specifically observed/relayed core problem unaddressed. A candidate is **Conditional** when valuable but dependent on an observed operator workflow or low-effort feasibility. A candidate is **Later / Out** when not needed to test the first value proposition or is a separate commercial service. This is qualitative prioritization, not fabricated scoring.

### PD-D-007 — Recommended MVP boundary (PROPOSED; owner/team confirmation pending)

**MVP product promise:** Give a barbershop a branded public booking link, clear service prices, controlled appointment availability, and simple owner-led operations in which customers can reserve remotely or be booked by an operator at the branch from the very same appointment availability. Do not promise zero waiting, automated acquisition of new customers, or that published prices force collection.

| ID | Capability / customer job | Priority | Why and evidence | Scope boundary |
|---|---|---|---|---|
| M-01 | Shop onboarding, identity, unique working public booking URL | Core | Brand presence and low deployment friction E-PD-004/009; agreed product direction | One standard storefront shared by tenants; no user-built page editor |
| M-02 | Logo/name, contact information, simple portfolio/gallery and offers | Core (lean) | Reported value in branding, professional images, marketing/offers E-PD-004 | Basic content fields only, no advanced CMS or campaign platform |
| M-03 | Service catalog with published prices and expected durations | Core | Pricing ambiguity E-PD-005/006; booking feasibility | No online checkout, POS or revenue automation |
| M-04 | At least one branch; support branch-specific barbers/services/schedules when >1 branch | Core (lean) | Actual prospective pilot archetypes E-PD-011 | Branch selection + scoped operating data; no franchise analytics |
| M-05 | Staff/barber profiles, their service eligibility and availability | Core | Specific barber vs any barber E-PD-003 | No mandatory staff login or full HR management |
| M-06 | Customer online booking with branch/service/barber or any-available choice and explicit confirmation | Core | Booking organization and customer clarity E-PD-001/004/010 | Customer account optional/deferred; no zero-wait guarantee |
| M-07 | Prevent conflicting reservations regardless of booking channel; keep one common availability calendar | Core; necessary trust/safety | Peak-time conflicts E-PD-002; clarified single booking workflow E-PD-013 | Define concurrency, capacity, duration and allocation rules during BA/System Design |
| M-08 | **In-branch assisted booking of an available appointment for arriving Walk-ins**, using the same booking engine as online reservations | **Core** | Founder clarification E-PD-013; prospective pilot interest E-PD-010 | Operator offers closest available suitable slot; customer may wait or return; no separate waitlist, occupancy-only button, or queue algorithm required by this clarified model |
| M-09 | Owner booking overview, **operator-created branch reservations**, change/cancel and clear status | Core | Owner-led operation E-PD-012; two-channel reservation intake E-PD-013 | Online booking happens automatically; in-branch action is actual reservation creation, not a detached occupancy flag |
| M-10 | Optional branch-scoped operator account, separate login | Core for branches needing delegation; otherwise conditional | Risk of owner unavailable in multi-branch E-PD-011/012 | No per-barber dashboards in MVP |
| M-11 | Visible booking confirmation and reliable minimal method to surface new bookings to operator | Core outcome; channel to resolve in BA | Prevent silent bookings and operational surprises | Do not assume WhatsApp Business API/SMS or automated reminders are needed |
| M-12 | Lightweight tenant creation, trial/paid activation, basic subscription status administered by platform | Core operational enabler | Agreed service-led SaaS direction | Manual billing/payment links acceptable initially; no full automated recurring engine |
| M-13 | Tenant data separation and authorized branch access | Non-negotiable cross-cutting safeguard | Shared-tenant platform direction and data sensitivity | Technical security design and proof in downstream phases |

### Explicitly deferred / outside first MVP

- Individual barber account/portal and self-service staff dashboard (future extension already anticipated).
- Full electronic waitlist, predicted waiting times, kiosk/check-in, algorithmic walk-in queuing and fairness engine.
- Online service prepayment, merchant payouts, cash register/POS, financial management, tips, invoice features beyond agreed service-level basic pricing.
- Advanced CRM, loyalty, campaign automations, SMS/WhatsApp API integrations, no-show prediction and AI features.
- Advanced analytics, cross-branch performance/reporting, inventory, payroll, sophisticated staffing or franchise control.
- Visual website builder, many themes/templates, self-service layout editing. **Custom-designed frontends remain a separately scoped paid service** built by the team on shared platform APIs, not a requirement for validating the standard storefront MVP.
- Full automated recurring subscription billing; leave invoice/payment link and operator-managed activation for initial pilots.

### Reference workflows — fit check

| Archetype | Expected MVP fit | Main pilot check |
|---|---|---|
| Solo barber / one branch | One barber schedule, online plus owner-assisted in-branch reservation, published prices | Can solo barber offer and create a suitable available appointment promptly during the day? |
| Single branch / several barbers — reference case | Per-barber availability, specific or any-available choice, both remote and in-branch reservations | Can owner or delegated operator register branch arrivals quickly and communicate the offered time? |
| Multi-branch brand | Branch-specific staff/schedules/bookings and owner oversight; optional operator per branch | Is ownership/delegation and cross-branch visibility sufficient without advanced operations? |

### Revised operational risk after founder clarification (see §8N)

**H-PD-010 — SUPERSEDED:** The earlier imagined requirement that each unbooked Walk-in immediately starting service triggers a separate “barber busy” occupancy action **does not represent the founder's intended MVP workflow**. Do not implement or re-question this as a required feature.

**H-PD-011 — REMAINS TO VALIDATE:** An owner or optional delegated branch operator can offer and create an **actual appointment** in a shared calendar for a customer who has arrived without booking, with reasonable effort during busy times. The customer then waits until that appointment or returns later. This avoids creating unscheduled work *within the designed flow*, but real-world deviations (barber starts a service without entering a reservation, service runs late, or staff ignores slots) and appointment conflict handling remain BA/pilot topics. No receptionist is assumed to exist in each shop.

### Acceptance / measurement direction for first live pilots (without invented targets)

- Are public bookings received and visible to the correct branch/barber?
- Can online and in-branch reservations share one reliable availability calendar without overbooking?
- Are conflicts and delays observed and recorded by cause?
- Can the owner/branch operator create an in-branch reservation quickly enough during busy periods?
- Do customers understand published prices and booking expectations?
- Is the shop willing to keep using and pay for the service? Record actual decision, not only stated intent.

### Discovery-to-BA boundary

This section identifies *which user jobs and broad capabilities* matter in the MVP; it does **not** approve screen designs, exact permissions matrix, booking state machine, timing algorithms, API contracts, database schema, technology stack or payment provider. BA should formalize booking rules, exception paths, role decisions, service duration, cancellation/no-show behavior, customer confirmation, and acceptance criteria only to the depth necessary for first delivery. Pricing amounts and URL packaging are commercial decisions to confirm with pilot customers; they are not blockers to beginning BA once operational risks are owned.


## 8N. PD-04.5 — Founder correction: Walk-in means in-branch appointment booking (2026-11-27)

**Evidence ID:** E-PD-013  
**Source:** Founder explicitly clarified the **intended product workflow** in conversation.  
**Status:** DECIDED founder-defined product behavior, NOT observed post-launch validation. This supersedes the assistant's earlier speculative occupancy-first interpretation in §8J/§8M, while preserving historical reports of current informal practice in §8/§8A/§8B.

### Corrected meaning of the hybrid model

- **Online:** Customer books remotely through the public website, selecting relevant service, branch, barber preference and an available time.
- **Walk-in:** Customer arrives at a physical branch **without an existing appointment**. A staff/owner/operator uses a device in the branch to look up available time slots in **the same system** and offers the nearest suitable slot; customer agrees or declines. If accepted, the operator **creates a real reservation for the customer**.
- The customer may **stay in the shop and wait** until the booked time, or **leave and return** at the agreed time.
- An online reservation and a reservation created in person are **equivalent schedule commitments** under the same conflict-prevention rules. “Walk-in” describes the customer's arrival/channel of booking; **it is not an automatically served unreserved customer or a second untracked service queue**.
- The founder's example uses a receptionist conversationally, **not as a requirement to employ a receptionist**. Because prior testimony says many shops do not have one, the owner or a delegated branch operator can fulfill this role in the proposed MVP. Feasibility must be tested, particularly in solo shops.

### Shared workflow (conceptual, not a UI or API specification)

```text
Customer wants a haircut
  |- Remote customer -> public booking website -> sees available slots -> selects -> confirms
  `- Customer arrives without booking -> branch operator uses dashboard -> offers available slots
                                                   |- declines -> no reservation
                                                   `- accepts -> reservation created -> waits or returns
                   BOTH CHANNELS -> one shared availability and confirmed appointment register
```

**Operational example:** An arriving customer at 5:00 PM is told the first suitable open time is 6:30 PM. The operator offers 6:30; if accepted, it is immediately reserved in the common schedule. The customer may wait or return. **The offered time is illustrative, not a promised universal time or fixed policy**.

### Scope corrections and decision impact

1. **PD-D-008 — Clarified hybrid booking definition (DECIDED as proposed MVP product direction):** Two booking **channels**, one booking **system** and one availability/assignment logic. Explicitly replace “online bookings plus separately tracked unreserved walk-in service” in the solution proposal. This does not rewrite evidence of today's informal shop behavior.
2. **M-08 revised:** Branch-assisted appointment creation is a **core** MVP capability, not an experimental “busy barber” shortcut. A separate instantaneous occupancy button is **not required** by the clarified journey.
3. **M-07 strengthened:** Both channel submissions must check current capacity and avoid overlapping/conflicting commitments; exact atomicity, buffers, durations, any-barber assignment and exceptions belong to BA/System Design.
4. **M-09 aligned:** Dashboard manual booking is not an incidental administrative feature; it is the branch-side booking channel and must be simple enough for the actual operator.
5. **Outside MVP remains:** full separate electronic queue management, kiosk/check-in and estimated wait time prediction. **Do not confuse “wait physically for a booked slot” with building a digital waiting queue.**
6. **H-PD-010 superseded by H-PD-011:** The risk is now whether staff can record in-branch appointments and consistently respect the calendar, plus delays/late arrivals/manual bypass—not whether they can tap “occupied” every time service starts.

### Minimal pilot validation and handoff

Test with a real person acting as branch operator: while several future slots are occupied online, have an arriving Walk-in request a named or any-available barber. Does the operator see the correct next available slot, record the appointment without overlap, and clearly communicate whether the customer should wait or return? Observe exceptions (duration overrun, missed appointments, manual service outside the system), without inventing success figures. This does not require implementation of a separate queue system.

**PD-04.4 impact:** The *candidate* MVP boundary is clearer, with reduced technical scope. Continue to PD-05 handoff/validation planning; there is no need to revisit the previous “press busy” question.

## 8P. PD-05 — Validation strategy and Discovery → Business Analysis closure (2026-11-27)

**Evidence type:** synthesis of E-PD-001…013, not new customer interviews. **Stage decision:** sufficient qualitative evidence and scoped assumptions exist to initiate Business Analysis. The team has *not* established actual live booking usage, reduced waiting, price collection success, pilot payments or operator usability.

### PD-05 outcome

- **Problem frame:** PS-001 appointment/queue ambiguity, PS-002 discretionary service pricing, PS-003 adoption fear around established walk-in customers, plus branded visibility and DIY deployment effort.
- **Primary customer jobs:** owner manages barber/branch time and customer expectations; a customer sees price and books; an in-branch arrival receives a real next-available reservation; owner presents a branded website.
- **Product direction:** M-01…M-13 (working, scoped capability candidates). PD-D-008 is definitive founder clarification: one calendar, two creation channels. PD-D-006 owner-first with optional branch operator is still a working role/access proposal needing a real-operator check. Named/any-barber, branch and pricing information belong in the customer journey.
- **Exclusions retained:** no independent queue engine or busy-barber button, mandatory per-barber dashboards, web-builder, payments/POS, complex CRM/AI, advanced analytics. Custom frontend is a separate offered service, not the core MVP.
- **Pilots:** ~3–4 founder-reported interested parties; no first live pilot confirmed and no willingness-to-pay validated. One multi-branch operator agrees to *trial* hybrid; not proven.

### PD-05 lean validation and checkpoints

| ID | Hypothesis / quality | Validation point |
|---|---|---|
| V-01 | Actual owner/operator can assist walk-ins at busy times | Workflow walkthrough prior to pilot, live follow-up |
| V-02 | Single calendar prevents channel conflicts | BA acceptance definition and engineering/QA concurrent booking tests |
| V-03 | Walk-in understands offered time and can wait/return | Pilot observation / customer feedback |
| V-04 | Appointments are reasonably reliable; delays understandable | Compare confirmed vs actual starts and categorize causes |
| V-05 | Posted prices and prior disclosure affect collection | Pilot owner/customer observation; measure exceptions if possible |
| V-06 | Business actually publishes/uses branded link | Observe published URL and real customer traffic/booking source |
| V-07 | Prospects continue usage and show paying interest | Real pilot review and explicit commercial discussion |
| V-08 | Reference workflow fits solo and multi-branch variants | Targeted scenario checks; no broad speculative research |

No invented baselines, performance percentages, market statistics or fixed revenue assumptions. Operator presence, cancellation/no-show rules, service durations, any-barber allocation, overlaps, rescheduling, roles, and customer notification methods require BA precision; these are not blockers to **starting** BA. Tenant/branch data isolation and booking conflict safety are release-blocking requirements.

### Decision PD-D-009 — Discovery closure / controlled handoff

**DECIDED to proceed to Business Analysis** on the existing scope with uncertainties explicitly assigned, not to start coding. Source of detailed final handoff: `Barber_System_Product_Discovery_Final_Handoff_v1.0.md` (executive decision, actor table, problems, current vs future state, M-01…M-13, evidence E-PD-001…013, decisions PD-D-003…009, V-01…08 checks, risk owners, first BA backlog and recipient-specific handoff).

**Discovery reopen trigger:** material contradiction from a named pilot (e.g., staff cannot make in-branch appointments, regulars reject the process, or core price assumptions fail). Otherwise refine workflows within BA and keep historical reported evidence separate from tested outcomes.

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

- **v0.3 — 2026-11-26:** Added founder-witnessed peak-time disputes (E-PD-002), PS-001 problem statement and evidence limits; marked PD-01.2 qualitative inquiry complete; moved next question to walk-in queue ownership and staff assignment (PD-01.3). No booking priority rules approved.

- **v0.4 — 2026-11-26:** Added founder-reported no-reception informal queue coordination and separate specific-barber vs any-barber customer paths (E-PD-003). Flagged the ~90% figure as unverified. Completed PD-01.3 at qualitative level, strengthened PS-001, recorded adoption hypothesis H-PD-003, and moved to pilot buying motivations (PD-02.1). No feature implementation or priority rule decided.

- **v0.5 — 2026-11-26:** Recorded aggregate founder-relayed motivations for booking organization, shorter/more predictable waiting, brand marketing, and pricing clarity (E-PD-004). Introduced H-PD-004/005/006; separated commercial hypotheses from demonstrated results, flagged zero-wait promise as unsafe to claim, and identified a pricing-practice clarification for PD-02.2. No feature, pricing-enforcement policy, or MVP scope has been approved.

- **v0.6 — 2026-11-26:** Clarified that reported service payment is customer-discretionary in shops without a fixed list (E-PD-005); added PS-002 and behavioral enforcement hypothesis H-PD-007, distinguishing published price, customer agreement and actual collection. PD-02.2 qualitatively sufficient; next inquiry is enforcement behavior in practice. No payment feature approved.

- **v0.7 — 2026-11-26:** Recorded founder expectation that prior price disclosure and agreement make barbers more comfortable asking for the published charge (E-PD-006); retained behavioral validation limitation and kept payment-tech decisions unapproved. Closed pricing inquiry at qualitative level and began a brief alternatives scan (E-PD-007) citing current official vendor materials. Next inquiry: whether initial pilots have tried alternatives.

- **v0.8 — 2026-11-26:** Logged one pilot's Claude-built website and short-term private customer-data tool (E-PD-008), without presuming failure, real booking capability, or reason for not publishing. Added DIY AI-assisted building as a relevant alternative and selected one targeted follow-up about the non-public launch.

- **v0.9 — 2026-11-26:** Recorded founder-relayed pilot reasons for not launching Claude-built system (deployment friction and concern over regular-customer relationships) as E-PD-009. Added PS-003, H-PD-008/009 and provisional PD-D-003. Noted an external policy precedent (Booksy) and optional waitlist practices (Square), with relevance limits. PD-03 sufficiently closed; moved to focused PD-04 adoption/rollout validation question.

- **v1.0 — 2026-11-26:** Logged reported pilot acceptance of an online-booking-plus-walk-in trial (E-PD-010); adopted conditional PD-D-004 as a pilot direction, clearly separated willingness from proven success; recorded low-burden live validation and a lean anchor-pilot decision before formal MVP scope.

- **v1.1 — 2026-11-27:** Logged E-PD-011: concerned prospective pilot is a multi-branch, multi-barber brand, but not confirmed as first live pilot; other prospective customers cover solo and single-branch/multi-barber cases. Recorded proposed PD-D-005 to use a one-branch, multi-barber reference workflow without requiring a named anchor pilot, while validating solo and multi-branch variations. Next inquiry targets actual dashboard and appointment ownership.

- **v1.2 — 2026-11-27:** E-PD-012 recorded owner-only vs every-barber account dilemma; proposed PD-D-006: owner-led appointment operations, optional delegated branch operator, barber staff as schedulable profiles without mandatory logins in MVP. Distinguished recommended direction from unverified field usability; preserved future individual barber access; next step consolidates MVP job scope and exclusions.

- **v1.3 — 2026-11-27:** Consolidated E-PD-001…012 into PD-04.4 lean MVP candidate priorities, exclusions and three-archetype fit check; proposed PD-D-007 and isolated H-PD-010 (busy-period walk-in occupancy). No newly observed field validation, paid commitment, or final BA-level feature specification asserted.

- **v1.4 — 2026-11-27:** E-PD-013 captured explicit founder correction: hybrid means remote online reservation + operator-assisted **in-branch reservation in one shared schedule**, not unreserved walk-in service or an occupancy-only action. PD-D-008 defined corrected scope, M-07/M-08/M-09 and pilot fit adjusted; H-PD-010 marked SUPERSEDED, H-PD-011 now covers operator usability and real-world bypass. Historical current-state observations remain unchanged. PD-05 validation/handoff now next.

- **v1.5 — 2026-11-27:** Closed PD-05 for BA handoff via PD-D-009 without asserting validated pilot or market outcomes. Linked standalone final handoff report, V-01…V-08 validation, pilot risks, evidence boundaries and BA first work package. Corrected stage status.
