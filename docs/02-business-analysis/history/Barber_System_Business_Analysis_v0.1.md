# Barber System — Business Analysis Working Record

**Version:** 0.1  
**Date:** 2026-11-27  
**Phase:** Business Analysis  
**Current activity:** BA-01 — Business Context & Stakeholder Analysis  
**Status:** BA started; context and actor baseline prepared; business-policy authority awaiting founder confirmation.  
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

### 2.1 Proposed operating accountability (not yet a finalized RBAC matrix)

| Activity | Shop owner | Delegated operator | Barber profile | Customer | Status |
|---|---|---|---|---|---|
| Public online reservation | Not required to enter it | Not required to enter it | Target resource | Creates reservation | DECIDED channel, detailed rules OPEN |
| Assisted in-branch reservation | Can act | Can act for authorized branch | Target resource | Accepts/refuses offered time | Product direction, subject to operator feasibility |
| View branch appointment calendar | Oversee owned branches | View assigned branch as needed | No required login | Only own reservation information if made available | PROPOSED access boundary |
| Manage service prices, staff schedule and booking policy | Default owner candidate | **OPEN BA-AUTH-01** | Unspecified | No | Not authorized yet |
| Overrule conflicts/cancellations | **OPEN** | **OPEN** | **OPEN** | **OPEN** | BA process/rules to follow |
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
| **BA-01 — Context & authority** | Who acts, owns policy and can approve changes? | Stakeholder/authority matrix, context, scope and specific open decisions | Confirm branch operator's allowed authority |
| **BA-02 — Future workflows** | How do the two booking channels work, including exceptions? | Short online/in-branch processes, alterations and fail cases | Validate with a real prospective owner/operator where feasible |
| **BA-03 — Rules & lifecycle** | What makes a slot bookable, and what happens for late/no-show/overrun/change? | Business rule IDs, decision tables and booking lifecycle | Founder/appropriate tenant policy owner signs off on behavior |
| **BA-04 — Data, access, quality** | Which fields, roles and safeguards are needed? | Minimal glossary, authorization boundaries and quality scenarios | Privacy, tenant isolation and identity assumptions resolved |
| **BA-05 — Requirements & acceptance** | Can each core capability be tested and traced? | Prioritized business/stakeholder/functional/quality/transition requirements | Verify and validate; no orphan features or untestable terms |
| **BA-06 — Release/pilot handoff** | Is there enough clarity for System Design? | Baseline, open items, pilot responsibilities, downstream handoff | GO for System Design, or HOLD dependent items |

**Not yet doing:** UI layouts, database schema, API endpoints, code, capacity claims, fixed SLA, final tech stack or System Design.

---

## 5. Open decisions, hypotheses and risks

| Ref | Question or risk | Status / significance | Accountable role | Required evidence and timing |
|---|---|---|---|---|
| **BA-AUTH-01** | Can an authorized branch operator **only manage appointments**, or also change services/prices/staff working hours? | **OPEN — BA-01's next business authority decision** | Founder/product + prospective tenant owner | Founder decision and brief pilot owner validation before role rules freeze |
| BA-OPS-01 | What happens if a solo barber has no free person to create in-branch appointments during a haircut? | OPEN / launch adoption risk | Founder + pilot operator | Demonstrate workflow with a real shop before pilot go-live |
| BA-BOOK-01 | What are reservation modification, cancellation, late/no-show, overrun and any-barber allocation policies? | OPEN / booking correctness | BA + relevant business-policy owner | BA-02/03 case walkthrough and rules signoff before implementation |
| BA-CUST-01 | What customer fields, access and confirmation channel are necessary? | OPEN / privacy and usability | Product + pilot owner | BA-04 data-minimization and customer journey review |
| BA-PILOT-01 | Which interested shop agrees to become the first live pilot and give access to an operator? | OPEN / no contract claimed | Founder | Obtain explicit participation/feedback arrangement before go-live |
| BA-COMM-01 | Which subscription price/package, billing cycle, setup fee and simple URL packaging will be offered? | OPEN / commercial | Founder/product | Commercial choice and willingness-to-pay test; not a reason to pause BA-02 |
| BA-SEC-01 | How will isolation and permission checks be verified? | Release-blocking safeguard | BA specifies access; System Design/Architecture/QA prove | Document access matrix and tests before release |

### Initial measurable pilot learning goals

Track, where practical and privacy-appropriate: reservation source, branch, assigned barber/service, promised appointment time vs actual service start, conflict attempts, canceled/late/no-show cases, operator burden, in-branch offer acceptance, and customer complaints. **All quantitative baselines and targets are TBD; none are fabricated or presumed validated.**

---

## 6. BA-01 status and next step

**Completed now:** read and inherited official Discovery handoff; context and boundary; stakeholder and authority register; distinction between as-is walk-in behavior and the designed two-channel appointment future state; initial BA-01 risks/decision ownership; proportionate BA route.

**Not yet approved:** detailed authority model, booking policies, operational adoption with busy barbers, first pilot identity, payment terms, acceptance thresholds.

**Next decision — BA-AUTH-01 (ask founder):** If the business owner delegates an account to the branch operator, should that operator be allowed only to view/create/manage bookings for their branch, while the business owner alone controls published service prices, working hours and other policies? Or can the operator also change those shop settings? Explain which authority is intended for the first MVP.

**Next analysis after decision:** BA-02, starting with a single-branch multi-barber future-state customer booking flow, then exceptions and solo/multi-branch variants. Do not repeat Discovery questions that have already been answered.

### Change log

- **v0.1 — 2026-11-27:** BA kickoff from Discovery Final Handoff v1.0, Discovery Working Record v1.5 and Business Analysis Skill v1.0.0. Context, source index, stakeholder/authority map, scope, booking invariants, BA plan and BA-AUTH-01 assembled. No business-policy approval or pilot result claimed.
