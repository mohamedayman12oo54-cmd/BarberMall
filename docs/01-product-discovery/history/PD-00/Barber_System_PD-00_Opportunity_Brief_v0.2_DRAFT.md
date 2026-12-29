# Barber Booking & Management System — PD-00 | Opportunity Brief

**Product working name:** Barber Booking & Management System (generic; final product name TBD)  
**First possible client / reference implementation:** Doshma Barbershop (not the product identity)  
**Version:** 0.2 (supersedes Doshma-specific PD-00 v0.1 for the scope definition)  
**Date:** 2026-10-28  
**Phase:** Product Discovery (active)  
**Status:** DRAFT — NOT APPROVED  
**Source:** Project proposer’s first-hand visit and informal discussions with Doshma and other barbers. No independent verification, paid contracts, representative research, or operational records supplied.

> **Read-first note:** A reported customer behavior or stakeholder interest is evidence of that report, not verified prevalence, readiness to pay, a business rule, or an accepted requirement. All proposed product, licensing, and architecture choices below are candidates until the appropriate owner confirms them.

## 0. Change from v0.1

| Area | Old framing (v0.1) | Revised framing (v0.2) | Status |
|---|---|---|---|
| Product | Website and dashboard for Doshma | Reusable, brandable booking and management product for barbershops | Product sponsor direction — to validate |
| Doshma | Product identity and first user | Potential first client / deployment; product identity remains generic | Clarified by sponsor |
| Market | Referrals were a possibility | Proposer has spoken to more than one barber who expressed interest | Reported; not confirmed sales |
| Shop staffing | Number of working barbers unknown | Target must support a shop with one or several barbers; role of owner/barber may overlap | Design requirement hypothesis |
| Customer preference | Generic appointment calendar | Booking a **specific preferred barber** is a key user need to investigate and protect | Reported behavioral insight |
| Business model | Single-client website initially | Proposed one-off branded website delivery with retained platform reuse rights; recurring support terms TBD | Sponsor preference, contractual details open |
| Deployment model | Not chosen | Compare independent per-client deployments with multi-tenant SaaS supporting custom domains | Decision open |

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

## 2. Revised Product Opportunity

**Problem hypothesis:** Small and medium barbershops that market themselves through social media may lack one reliable, branded place for current offers and appointments, and their customers may struggle to secure time with their preferred barber. Shops may also lack a convenient way to maintain availability and handle incoming online bookings alongside in-person clients.

**Candidate solution:** A configurable barbershop website and shop-facing dashboard, reusable across individual salons while allowing separate brand identity, business content, staff, services, schedules, offers, and data.

**Desired outcomes (hypotheses; no targets invented):**
- Make current offers/services discoverable under each shop's own brand/domain.
- Let customers request or book a suitable time **for a chosen available barber**, with a clear outcome and no unapproved substitution.
- Help shops manage barbers, schedules, offer visibility, and appointments without ongoing developer intervention for routine edits.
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
- Walk-ins and offline reservations must not make online availability unreliable; the process for recording and reconciling them is TBD.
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
| Q-01 | How are walk-ins, phone/chat appointments, and online bookings handled together in representative shops? | Accurate availability and trust; may determine launch feasibility | Shop owners/barbers; workflow observation |
| Q-02 | Is appointment time confirmed automatically or after shop approval? | Booking lifecycle, UI, workload and scheduling | Each policy owner; actual cases |
| Q-03 | Can customers book named barbers for every service, and what happens when that barber is absent/late? | Core matching promise; prevents silent substitution | Customers, barbers, shop owners |
| Q-04 | How are individual working shifts, breaks, days off and service durations managed today? | Availability model and capacity | Shop owner and representative barbers |
| Q-05 | What are the smallest common requirements across the interested shops and where do they genuinely differ? | Reusable product boundary vs configurable exceptions | At least two contrasting shop workflows |
| Q-06 | What does 'buy the complete website' mean to each buyer: ownership, source, hosting, data, updates, export? | Pricing, IP rights, operational model and customer expectations | Proposer, buyer, legal adviser when contracting |
| Q-07 | Have interested shops discussed budget, delivery fee, hosting/support charges, or made a purchase commitment? | Business feasibility and pricing | Proposer and buyers |
| Q-08 | Will staff themselves use a dashboard or only the owner/receptionist? | Access roles and operational feasibility | Shop owners and staff |
| Q-09 | What minimum customer contact details and verification are acceptable? | Spam, usability and privacy | Shop owner, prospective users |

**Next targeted discovery question:** In the interested shops, do they accept walk-in customers alongside appointments, and how do they protect a named barber's reserved time when both channels are active?

## 8. Evidence Collection — Lightweight Plan

1. Get a short real-world walkthrough from Doshma or another interested shop: a day with walk-ins, appointments, breaks, and preferred-barber requests.
2. Confirm the same flow with at least one different-size shop, looking specifically for variation rather than just asking whether the idea sounds useful.
3. Inspect a few representative service/offer lists or anonymized appointment scenarios if available; do not collect personal client data unnecessarily.
4. Explore buyer expectations: one-time purchase, domain/data ownership, support and maintenance, willingness to pay; record what was actually said.
5. Decide the smallest viable operational approach and record remaining gaps before the BA handoff.

No interview count, willingness-to-pay rate, revenue, timeline, conversion, capacity or performance SLA is asserted here.

## 9. Risks

- **False availability / double bookings:** online slots, walk-ins and manual reservations may conflict.
- **Customer trust:** unexpected barber substitution undermines the key desired experience.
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

## 12. External Notes (Context, Not Requirements)

- Vercel for Platforms: a SaaS platform can serve custom domains and individually branded experiences: https://vercel.com/for/platforms
- Cloudflare for SaaS custom hostnames: https://developers.cloudflare.com/cloudflare-for-platforms/cloudflare-for-saas/domain-support/

These sources show technical feasibility of domains for SaaS only; they do not determine this project's business model or total costs.

---

**Approval:** Not requested yet. Sponsor confirmation is needed before freezing the discovery baseline.  
**Next step:** Resolve Q-01 (walk-ins alongside reserved named-barber appointments), then refine booking workflow and client variation evidence.
