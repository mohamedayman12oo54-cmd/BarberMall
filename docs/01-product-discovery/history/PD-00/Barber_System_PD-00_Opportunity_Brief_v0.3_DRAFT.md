# Barber Booking & Management System — PD-00 | Opportunity Brief

**Product working name:** Barber Booking & Management System (generic; final product name TBD)  
**First possible client / reference implementation:** Doshma Barbershop (not the product identity)  
**Version:** 0.3 (supersedes PD-00 v0.2; includes first-hand walk-in and offline-reservation evidence)  
**Date:** 2026-10-28  
**Phase:** Product Discovery (active)  
**Status:** DRAFT — NOT APPROVED  
**Source:** Project proposer’s first-hand visits, lived walk-in queue experiences, general observations, and informal discussions with Doshma and other barbers. No independent verification, paid contracts, representative research, or operational records supplied.

> **Read-first note:** A reported customer behavior or stakeholder interest is evidence of that report, not verified prevalence, readiness to pay, a business rule, or an accepted requirement. All proposed product, licensing, and architecture choices below are candidates until the appropriate owner confirms them.

## 0. Change from v0.1 and v0.2

| Area | Old framing (v0.1) | Revised framing (v0.2) | Status |
|---|---|---|---|
| Product | Website and dashboard for Doshma | Reusable, brandable booking and management product for barbershops | Product sponsor direction — to validate |
| Doshma | Product identity and first user | Potential first client / deployment; product identity remains generic | Clarified by sponsor |
| Market | Referrals were a possibility | Proposer has spoken to more than one barber who expressed interest | Reported; not confirmed sales |
| Shop staffing | Number of working barbers unknown | Target must support a shop with one or several barbers; role of owner/barber may overlap | Design requirement hypothesis |
| Customer preference | Generic appointment calendar | Booking a **specific preferred barber** is a key user need to investigate and protect | Reported behavioral insight |
| Business model | Single-client website initially | Proposed one-off branded website delivery with retained platform reuse rights; recurring support terms TBD | Sponsor preference, contractual details open |
| Deployment model | Not chosen | Compare independent per-client deployments with multi-tenant SaaS supporting custom domains | Decision open |
| Walk-ins and phone/WhatsApp bookings (v0.3) | How offline reservations coexist was unknown | Proposer describes dominant walk-in behavior, informal reservations and occasional perceived queue-order unfairness | Reported firsthand context; cross-shop validation pending |
| The customer promise (v0.3) | Book a suitable time | Distinguish reserved appointment vs fair queue position vs estimated service start; never implicitly guarantee zero waiting | Product hypothesis, policy TBD |

## 1. Opportunity and Evidence

### 1.1 Original observed/reported trigger
The project proposer searched for Doshma’s current offers and online booking, did not find a dedicated site during a personal search, visited the shop, waited, received a haircut, and raised the possibility of a branded website and management dashboard. The barber reacted positively.

### 1.2 New market and operational inputs

| Evidence ID | Statement | Category / source | Limits |
|---|---|---|---|
| E-01 | Proposer wanted to review offers and reserve a suitable time online | Proposer first-hand reported experience | One customer; not a prevalence estimate |
| E-02 | No dedicated Doshma site was found in their personal search | Proposer observation | Does not establish absolute nonexistence |
| E-03 | Proposer waited on site before the haircut | Proposer first-hand report | Frequency, duration, and cause of waiting unknown |
| E-04 | Doshma reacted positively to the website/dashboard idea | Reported informal discussion | Not a documented scope, signed order, or payment commitment |
| E-05 | Social channels are used to publish offers frequently | Proposer report | Offer rules and update process not validated |
| E-06 | Several other barbers expressed positive interest | Proposer report of additional informal conversations | Number, types of shops, operational fit, budget and buying intent not established |
| E-07 | Many shops appear to have an owner/barber working with other barbers, but this is not universal | Proposer's general market observation | Not a verified segmentation finding |
| E-08 | Customers may strongly prefer a particular barber, not necessarily the owner; unexpected replacement is unpleasant | Proposer's qualitative insight | Need direct validation and exception/policy definition |
| E-09 | The proposer reports that walk-in customers commonly arrive and wait in the shop | Firsthand experience + informal generalized observation | Proportion across target shops not measured |
| E-10 | The proposer has experienced a later-arriving visitor receiving service first, accompanied by a barber's claim of earlier phone/WhatsApp reservation or a temporarily absent visitor | Firsthand described incidents, including other parties' explanations | Explanations were not verified; do not assert dishonesty or motive |
| E-11 | Some customers reserve directly by telephone or WhatsApp while other customers walk in | Proposer's account of common practices | Process for writing down, prioritizing, or honoring appointments unknown |
| E-12 | When a preferred barber is absent, customers may leave, try again later, or accept another barber; when busy, they may wait or return later | Proposer's reported customer behavior | No frequency, delay, or economic impact measured |
| E-13 | A customer seeks a transparent and predictable order or reserved appointment rather than an unpredictable walk-in experience | Interpretation from E-09 to E-12 and the proposer's expressed desire | Requires confirmation from other customers and operators |

## 2. Revised Product Opportunity

**Problem hypothesis:** Independent barbershops may lack a transparent, trusted coordination process across walk-in arrivals, phone/WhatsApp reservations, and prospective website bookings. Customers can experience uncertain turns, uncertainty about a preferred barber, wasted visits, and opaque precedence between earlier reservations and later arrivals. A branded offers website is an additional discovery and conversion opportunity, not the whole problem. Frequency, business impact, and shop variation are unmeasured.

**Candidate solution:** A configurable barbershop website and shop-facing dashboard, reusable across individual salons while allowing separate brand identity, business content, staff, services, schedules, offers, and data.

**Desired outcomes (hypotheses; no targets invented):**
- Make current offers/services discoverable under each shop's own brand/domain.
- Let customers understand a **selected barber’s** real availability and the meaning of a confirmed appointment or queue position, with a clear outcome and no unapproved substitution.
- Help shops manage barbers, schedules, offer visibility, and incoming reservations without ongoing developer intervention for routine edits; the feasibility of recording phone/WhatsApp and walk-in commitments is not yet established.
- Support a repeatable delivery model without creating a unique fork per client.
- Maintain security, correct slot allocation, clear support responsibilities, and client data separation.

## 3. Target Customers and Stakeholders

- **Buyer / policy owner:** Individual barbershop owner or authorized manager; decides commercial terms, booking policy and staffing permissions.
- **Customer / end user:** New or returning customer, often with a preferred named barber; needs to see offers, availability and trustworthy confirmation.
- **Barber:** Provides services, has individual availability, breaks, absences and possibly service qualifications; may or may not have dashboard access.
- **Receptionist / shop administrator (optional):** Handles walk-ins, manual reservations and changes; role existence is not universal.
- **Developer / product supplier:** Maintains the reusable core, client-specific configuration, delivery and any contracted support.

**Segmentation hypothesis:** First target may be independent single-location shops with 1–N barbers (including a solo barber), seeking a branded site rather than a shared marketplace. Multi-location chains are not assumed to be in the initial target.

## 4. Commercial Offering — Separate from the Technical Platform

**Proposer's preferred direction:** Sell each client a branded website/deliverable instead of launching a subscription SaaS offering immediately, while retaining the right to reuse and enhance the common codebase for other barbershops.

**Key clarification:** SaaS and a branded custom domain are not mutually exclusive. Domain choice alone does not require independent deployments. The business model and operational responsibilities must determine the preferable approach.

**Candidate contract structure, NOT legal advice or agreed terms:**
- Client receives a defined right to use a branded delivered website for its business.
- Client's own logos, content, business data, domain ownership/control, access and export rights should be explicitly defined.
- Developer retains ownership and reuse rights to the pre-existing/common platform and general improvements **if clearly specified in a legally reviewed written agreement**.
- Whether project-specific code, design files, source-code delivery, deployment credentials or custom features transfer to the client requires explicit terms.
- Domain renewal, hosting, backups, security maintenance, upgrades, outage response and support duration require named responsibility and pricing.
- One-time delivery payment vs optional recurring maintenance/support fees are unvalidated commercial decisions, not assumed facts.

**Important risk:** Promising exclusive transfer of the 'entire site and source' without a reuse-rights clause can conflict with the intended multi-client product business. Conversely, assuming the supplier always owns custom work without clear agreement is unsafe.

## 5. Candidate Product Scope (NOT yet approved)

### 5.1 Reusable core capabilities
1. Branded public site with salon identity, shop details, contact, location and social links.
2. Service catalog and offer presentation, including visibility and applicable timing/terms.
3. Appointment workflow with service selection, **specific barber selection**, dates, available times, booking outcome and appointment status.
4. Per-barber availability where applicable: shifts, breaks, time off and relevant service eligibility.
5. Owner/admin dashboard to maintain offers, core shop data, barbers/staff, schedules and appointments.
6. Appropriate permission boundaries, customer data protections and safeguards against duplicate booking.
7. Simple configuration mechanism separating each shop's content/branding from shared business logic.

### 5.2 Critical proposed behavior to validate
- Customer can deliberately select a particular barber; no silent assignment to another barber.
- If the chosen barber is unavailable, clearly communicate it and offer alternative times; offer another barber **only as an explicit customer choice**.
- Different barbers can have different working times, breaks, days off and applicable services.
- Walk-ins and offline reservations must not make online availability unreliable; the process for recording and reconciling them is TBD, including operational responsibility and staff compliance.
- The customer promise must distinguish a fixed appointment, a queue position, and an estimated wait. Do not claim the next person is served solely in order of arrival when previously confirmed reservations exist.
- The product must not silently infer that a phone/WhatsApp reservation is invalid merely because it is not yet recorded in software.
- Service and promotional bundle duration affects the true slot length; duration logic is a business requirement to discover, not guess.
- Booking confirmation may be immediate or owner-approved; state transitions and notification policies remain TBD.
- Concurrent attempts to reserve the same slot need defined outcomes and later technical protection.

### 5.3 Client-specific configuration (proposed)
- Shop display name, logo, colors, typography/theme presets, images and relevant text.
- Domain and social/contact/location details.
- Offered services, prices, packages/promotions, terms and visibility.
- Barber profiles, role/capabilities, schedules, holidays, seat/capacity assumptions.
- Opening hours and booking rules, but only for variations established during Business Analysis.

### 5.4 Deferred unless justified
Native apps, advanced POS/accounting, complex loyalty programs, marketing automation, multi-branch management, AI, marketplace/discovery network, complex analytics, and platform-wide subscription billing. Payment gateways, WhatsApp API/SMS and complex automation have external costs and require value validation before inclusion.

## 6. Solution / Delivery Model Options (DISCOVERY comparison, not architecture sign-off)

| Model | Fit / benefit | Costs and risks | Current status |
|---|---|---|---|
| A. Shared core + independent deployment per shop | Independent domain, operational separation, client-focused delivery, simple data isolation story | Repeating deployment, monitoring, upgrades, backups, and hosting work across installations | **Working preference for evaluation** |
| B. Multi-tenant service + custom domains | Central upgrades and scale; client domains still possible | Tenant isolation, shared incident impact, tenancy/account/billing and operational complexity | Alternative, not ruled out |
| C. Copy-and-customize project forks per client | Easiest first manual clone | Diverging bugs, repeated fixes, update drift, high long-run maintenance | Discouraged unless strong exception |

**Architecture boundary:** Do not decide database, framework, repository strategy, tenant identifiers, integration or server infrastructure during discovery. The downstream System Design/Backend Architecture phases choose these after commercial and booking rules are sufficiently clear.

## 7. Highest-Risk Questions and Evidence Plan

| ID | Discovery question | Why it changes the product | Who can answer |
|---|---|---|---|
| Q-01 | How are walk-ins, phone/chat appointments, and online bookings handled together in representative shops? | Accurate availability and trust; may determine launch feasibility | **Partially answered by proposer’s account.** Confirm current rules and recording behavior with owners/barbers and observation |
| Q-02 | Is appointment time confirmed automatically or after shop approval? | Booking lifecycle, UI, workload and scheduling | Each policy owner; actual cases |
| Q-03 | Can customers book named barbers for every service, and what happens when that barber is absent/late? | Core matching promise; prevents silent substitution | Customers, barbers, shop owners |
| Q-04 | How are individual working shifts, breaks, days off and service durations managed today? | Availability model and capacity | Shop owner and representative barbers |
| Q-05 | What are the smallest common requirements across the interested shops and where do they genuinely differ? | Reusable product boundary vs configurable exceptions | At least two contrasting shop workflows |
| Q-06 | What does 'buy the complete website' mean to each buyer: ownership, source, hosting, data, updates, export? | Pricing, IP rights, operational model and customer expectations | Proposer, buyer, legal adviser when contracting |
| Q-07 | Have interested shops discussed budget, delivery fee, hosting/support charges, or made a purchase commitment? | Business feasibility and pricing | Proposer and buyers |
| Q-08 | Will staff themselves use a dashboard or only the owner/receptionist? | Access roles and operational feasibility | Shop owners and staff |
| Q-09 | What minimum customer contact details and verification are acceptable? | Spam, usability and privacy | Shop owner, prospective users |
| Q-10 | Are owners/staff willing and able to record each phone/WhatsApp reservation and meaningful walk-in occupancy in the system promptly? Who owns this during rush periods? | This behavior may make or break availability accuracy and operator adoption | Owner, barber/receptionist, real-day observation |
| Q-11 | What is promised to the customer: booked clock time, queue number, or approximate service start? How are previously reserved customers prioritized over walk-ins? | Trust and fairness depend on an explicit, feasible service policy | Owners and customers; actual exception cases |

**Next targeted discovery question:** Would a shop actually enter phone/WhatsApp reservations and relevant walk-in occupation in one shared schedule, including when busy? Who would do it, and what happens when it is not recorded? Ask this about actual operating behavior, not hypothetical preference alone.

## 8. Evidence Collection — Lightweight Plan

1. Get a short real-world walkthrough from Doshma or another interested shop: a day with walk-ins, appointments, breaks, and preferred-barber requests. Ask about a recent exception rather than only an ideal policy.
2. Confirm the same flow with at least one different-size shop, looking specifically for variation rather than just asking whether the idea sounds useful. Observe whether offline commitments are recorded and updated in rush periods.
3. Inspect a few representative service/offer lists or anonymized appointment scenarios if available; do not collect personal client data unnecessarily.
4. Explore buyer expectations: one-time purchase, domain/data ownership, support and maintenance, willingness to pay; record what was actually said.
5. Decide the smallest viable operational approach and record remaining gaps before the BA handoff.

No interview count, willingness-to-pay rate, revenue, timeline, conversion, capacity or performance SLA is asserted here.

## 9. Risks

- **False availability / double bookings:** online slots, walk-ins and manual reservations may conflict, especially when offline commitments are not recorded promptly.
- **Customer trust:** unexpected barber substitution, ambiguous turn order, and unmet booked-time promises undermine the key desired experience.
- **Operational fit:** some shops may not maintain a live calendar; a booking model can fail despite correct code.
- **Customization drift:** per-client code edits can make the common product hard to maintain.
- **Business/IP ambiguity:** a contract could transfer more rights than the supplier intends or disappoint a client expecting complete ownership.
- **Unfunded support:** client-specific sites add ongoing renewal, security patch, backup and incident responsibilities.
- **Privacy/security:** customer names, contact details and schedules require controlled access, retention and recovery.
- **Unvalidated demand:** positive interest does not prove willingness to pay.

## 10. Phase Handoff and Definition of 'Ready'

**Discovery handoff to BA is possible when:** target shop segment and problem hypothesis are credible; chosen booking approach is understood for at least representative shops; barbers/customer/owner jobs and major exceptions are visible; commercial offering boundaries are recorded; scope and key open decisions are explicit.

**Business Analysis will own:** precise booking policies, offer rules, staff roles, operational workflows, exceptions, functional/quality requirements and acceptance criteria.

**System Design will own:** component boundaries, candidate deployment/isolation model decisions, system flows and necessary diagrams.

**Backend Architecture will own:** storage choices, APIs, concurrency, authentication/authorization design, reliability and deployment-ready technical contracts.

**Implementation/testing/DevOps:** follow the approved handoff; maintain critical test coverage, deployment configuration, monitoring, backups and support runbooks proportionately.

## 11. Current Decision Log

| ID | Item | Status | Next action |
|---|---|---|---|
| D-01 | Broaden product definition beyond Doshma to a reusable barbershop solution | **Confirmed product sponsor direction** | Incorporate into all new discovery artifacts |
| D-02 | Specific-barber selection is a key experience to investigate and likely essential capability | **Strong candidate, not approved requirement** | Validate on actual shop workflows; define failure paths |
| D-03 | Prefer branded per-client website delivery with reusable core rights instead of SaaS subscriptions at launch | **Commercial direction / needs explicit terms** | Clarify buyer expectations, cost and responsibilities |
| D-04 | Use separate deployments rather than multi-tenancy | **Recommendation only; NOT decided** | Evaluate in system design against real commercial/operational needs |
| D-05 | Final MVP scope and booking confirmation policy | **Open** | Discovery interviews and BA decisions |
| D-06 | Investigate combined walk-in, offline and online booking as a first-order problem | **Discovery framing updated; not an approved feature** | Validate current workflow and desired promise with shops |
| D-07 | Appointment vs queue vs estimated wait and precedence policy | **Unresolved business decision** | Owners to decide after discovery; BA later formalizes |

## 12. External Notes (Context, Not Requirements)

- Vercel for Platforms: a SaaS platform can serve custom domains and individually branded experiences: https://vercel.com/for/platforms
- Cloudflare for SaaS custom hostnames: https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/domain-support/

These sources show technical feasibility of domains for SaaS only; they do not determine this project's business model or total costs.

---

**Approval:** Not requested yet. Sponsor confirmation is needed before freezing the discovery baseline.  
**Next step:** Verify the shop’s real commitment to a single reliable reservation record (Q-10) and its service-order promise (Q-11); then compare lean workflow options before committing to a booking model.


## 13. v0.3 Field Synthesis — Walk-ins, Trust, and Booking Reality

### 13.1 Concrete journey reconstructed from proposer’s account

1. A customer arrives without booking and waits for their preferred barber or available service.
2. A later-arriving customer may be served first. A barber may cite a pre-existing phone/chat reservation or an earlier arrival with a temporary absence.
3. The waiting customer cannot reliably verify the claimed earlier commitment or understand queue precedence.
4. If the preferred barber is busy or absent, the customer may wait, return later, leave, or voluntarily switch barber.

This is an illustrative reconstruction from the proposer's narrative, **not** a verified universal shop workflow or evidence that claimed offline reservations were false.

### 13.2 Observed/reported → problem → need (hypotheses)

| Source | Potential problem | User need / desired outcome | Uncertainty |
|---|---|---|---|
| E-09–E-11 | Unclear precedence between walk-ins and offline reservations | Understand who is expected to be served next and why | Actual priority policy, operator willingness to maintain it |
| E-10 | Unverifiable explanations for queue reordering | Transparent, trustworthy treatment without disclosing other clients' private details | How trust can be created without publishing personal information |
| E-12 | Repeat visits / waiting for preferred barber | Visibility into named barber’s schedule and reliable arrangements | Variability of shifts and service times |
| E-05 | Promotions spread across social media | Find current offers in one branded place | Buyers' and customers' relative priority of offers vs booking |

### 13.3 Alternative concepts for discovery comparison (not requirements)

- **Appointment-first:** offer reserved named-barber time slots and a clear confirmation policy. Risk: walk-ins/offline promises might make slots inaccurate.
- **Hybrid appointment register:** online + manually entered phone/WhatsApp reservations; shop records operational walk-in occupancy. Risk: administrative burden and noncompliance during busy periods.
- **Digital walk-in queue:** visible position and possible estimated wait rather than a fixed time guarantee. Risk: real-time queue upkeep and expectation errors.
- **Lightweight requests / callback:** capture customer request and have shop confirm manually. Lower initial operational automation, but may not solve time certainty or speed.

These are **comparative approaches**, not a selection. A blended concept may make sense only if actual workflows warrant it.

### 13.4 Next evidence collection (owner-focused; 5–10 minutes)

Ask at least one owner and ideally a barber who handles the flow:

1. “احكيلي عن آخر يوم كان فيه زبون داخل من الشارع وواحد حاجز بالتليفون في نفس الوقت. عرفتوا مين دوره الأول إزاي؟”
2. “الحجوزات اللي على واتساب أو بالتليفون بتتسجل فين حاليًا؟ ولو المحل زحمة، مين بيحدّثها؟”
3. “لو فيه موقع ومواعيد مؤكدة، تقدروا تسجلوا فيه أي حجز خارج الموقع أول بأول؟ وإيه اللي هيمنع ده في الشغل الحقيقي؟”
4. “الحجز عندكم معناه تبدأ الحلاقة الساعة المحددة، ولا يبقى للزبون أولوية وقتها، ولا إنه يستنى دور واضح؟”

Capture the **actual past example**, the owner's answer, disagreements and workarounds. Do not interpret “الفكرة حلوة” as evidence that staff will maintain accurate availability.

### 13.5 What we must avoid claiming yet

- No proof that most salons intentionally favor friends, or that disputed prior bookings were fabricated.
- No verified rate of queue conflicts, lost customers, waiting time, or revenue loss.
- No agreement about a guaranteed start time, queue priority policy, or notification channel.
- No proof of willingness to enter offline events into a dashboard while busy.
- No authorization to select single schedule, live queue, calendar booking, or combined mode as an approved MVP.

**Current status:** Discovery evidence improved. Operational viability and the booking promise are still high-risk unknowns; the Product Discovery baseline remains **DRAFT** pending validation and product sponsor approval.
