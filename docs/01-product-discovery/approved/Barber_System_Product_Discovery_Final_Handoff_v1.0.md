# Barber System — Product Discovery Final Report & Business Analysis Handoff

**Version:** 1.0 (PD-05 closure package)  
**Date:** 2026-11-27  
**Project:** Barber System  
**Stage:** Product Discovery (PD-01 through PD-05)  
**Disposition:** **DISCOVERY COMPLETE FOR BUSINESS ANALYSIS HANDOFF** — sufficient qualitative problem and product direction to start BA. **Not** a statement of validated commercial viability, completed pilot testing, customer purchase commitment, or approved engineering specification.  
**Evidence archive:** `Barber_System_Product_Discovery_v1.5.md` (complete running decision/evidence history, PD-01–PD-05).  
**Next stage:** Business Analysis, followed by System Design → Frontend/Backend Architecture → Implementation Plan → Implementation. No code or production deployment authorized by Discovery closure alone.

---

## 1. Executive decision and stage-gate

**GO to Business Analysis; HOLD implementation until core business rules and acceptance criteria are specified.** The concept addresses founder-reported barber problems of informal appointment/arrival conflicts, discretionary pricing, lack of an easy professional branded web presence, and friction moving from informal arrangements to consistent operations. The first candidate product is a **tenant-branded hosted website plus a shared appointment system** accepting reservations through **two channels**: customer self-service online and staff-assisted booking for someone arriving at the branch. Both produce regular appointments in **one availability calendar**.

The founder reports ~3–4 interested potential pilots covering solo, single-branch multi-barber, and multi-branch operations. One multi-branch prospect specifically accepted **testing** the hybrid booking direction while remaining unsure it will work. No one has been observed using a production release; paid willingness, waiting-time reduction, reliable booking adoption, and customer retention are unproven. This is **sufficient for requirements discovery, not proof of product-market fit**.

### Stage scorecard

| Discovery checkpoint | Result | Confidence / caution |
|---|---|---|
| PD-01 Current practice | **Completed qualitatively** | Founder-described experience; no formal measured shop observation |
| PD-02 Problems and buyer jobs | **Completed qualitatively** | Clear pain narratives; prevalence and financial impact not measured |
| PD-03 Alternatives and adoption | **Completed proportionately** | Public vendor scan and one real DIY attempt; competitive advantage unproven |
| PD-04 MVP direction | **Working product boundary set** | Team/founder intent; operational rules move to BA |
| PD-05 Validation & handoff | **Closed with named checks** | Pilots, payment and usability remain pending, with explicit timing |

## 2. Actors and customer segmentation

| Actor / segment | Current understanding | MVP implication |
|---|---|---|
| Business owner (buyer/admin) | Wants appointment control, price clarity, branded presentation | Primary account/dashboard; scope to owned tenant and branches |
| Solo barber | One person may run work and bookings | Single branch, one barber; no compulsory extra user role |
| Single-branch multi-barber | Barber-specific and any-barber choices overlap | **Reference booking journey**; independent staff availability |
| Multi-branch brand | At least one interested prospective customer has multiple branches and barbers | Branch-specific schedules, owner oversight, optional delegated branch operator |
| Branch operator | Could be owner, senior barber or other entrusted person, not necessarily a receptionist | Optional branch-limited login for in-branch reservations |
| Barber as schedulable staff | Can be chosen/booked without needing to log in | Staff profile ≠ account; optional individual barber portal deferred |
| End customer | Wants a dependable offered time, barber choice and clear prices | Simple online self-booking or booking with a staff member on arrival |

**First live pilot customer remains unselected.** Stated willingness to try the platform on completion is not a signed commitment. Do not make the multi-branch prospect a compulsory anchor. Use one-branch multi-barber as the *reference workflow*, then test solo and multi-branch variants.

## 3. Current-state problem inventory (preserve observed vs proposed)

| Problem | Evidence | User / business consequence | Limit of knowledge |
|---|---|---|---|
| **PS-001: informal appointment and queue conflicts** | E-PD-001/002/003 | WhatsApp time estimates, remembered arrival order, priority disputes; reported waiting and barber stress | No measured dispute rate, wait baseline, or net customer loss |
| **PS-002: customer-discretionary service pricing** | E-PD-004/005/006 | No posted fixed prices in described cases; owner may feel social discomfort requesting full fee | Published price and pre-booking agreement expected to help; actual fee collection unmeasured |
| **PS-003: transition/relationship friction** | E-PD-008/009/010 | Prospective multi-branch pilot fears upsetting longstanding walk-ins by giving booked customers priority | Risk perceived, not observed post-launch harm; hybrid solution approved **for trial** only |
| **Brand and deployment friction** | E-PD-004/008/009 | Desire for professional portfolio/promotions and booking website; one DIY Claude-built tool never publicly hosted | One DIY attempt is evidence of effort, not proof of widespread willingness to buy hosted solution |

A founder estimate that ~90% of shops lack dedicated reception is **not validated market data**. Do not repeat it as a measured Egypt-wide statistic. Likewise, do not claim 'no waiting,' guaranteed customer acquisition, guaranteed price enforcement, or replacement of any lost regular customers.

## 4. Target experience and **corrected** hybrid definition

### Customer self-service channel

1. Customer opens that business's branded booking website.
2. Chooses branch (when multiple), service(s), and named barber or any available barber where supported.
3. Sees a service price, expected duration, and suitable available appointment times.
4. Confirms appointment; it is committed to the shared calendar and visible to the authorized branch/owner.

### In-branch assisted channel (the intended meaning of "Walk-in")

1. Customer arrives without a prior appointment.
2. Owner/authorized branch operator uses a device to check the **same calendar**.
3. Operator offers a suitable open time; customer accepts or declines.
4. If accepted, a **real appointment** is created using the same booking availability rules.
5. Customer **waits at the shop or leaves and returns** for the reserved time.

**Invariance:** Channel of creation does not alter the validity of the reserved slot. Both channels must prevent conflicting commitments. There is no separate untracked 'walk-in queue,' no required 'barber busy' button, no mandatory receptionist, and no automatic service without a booking in the *intended* operating model. Real staff may still bypass the process: that is an adoption risk to test, not assumed resolved. Booking start/delay, cancellations, arrivals, no-shows and overrides require BA rules.

### Logical flow

```text
Remote customer -> public branded site ---------+
                                                 +-> Same availability -> confirmed appointment -> branch schedule
Arriving customer -> owner/branch operator ------+
                     |-- offers available slot --|
                     `-- customer declines -> no booking
```

## 5. Working MVP boundary (PD-D-007, corrected by PD-D-008)

The list is a **prioritized capability boundary**, not a finalized UI, data model or implementation backlog.

| ID | MVP candidate | MVP status / guardrail |
|---|---|---|
| M-01 | Business onboarding and branded hosted booking URL | Core; simple onboarding, shared standard storefront |
| M-02 | Business profile, logo/contact, basic images/gallery, offers | Core lean; no complex CMS |
| M-03 | Services, advertised prices and expected durations | Core; explicit display before confirmation; no forced online payment |
| M-04 | Branches and branch-specific schedules/staff | Core lean; supports one or more branches, not enterprise franchise tools |
| M-05 | Barber profiles, eligibility, availability | Core; profiles need no barber login in MVP |
| M-06 | Customer self-service reservation | Core; branch/service/named or any barber/time; confirmation |
| M-07 | Shared availability and prevention of conflicting bookings | Core correctness prerequisite across both channels |
| M-08 | Operator-assisted in-branch reservation | Core; **creates appointment**, not an occupancy marker |
| M-09 | Owner appointments dashboard with manual booking and basic changes/cancels | Core; BA to define exact actions/statuses |
| M-10 | Optional branch-scoped operator with a separate account | Core where multi-branch pilot requires; otherwise conditional |
| M-11 | Basic booking confirmation and booking visibility | Core outcome; delivery channel not preselected |
| M-12 | Light tenant provisioning/subscription state and activation | Core SaaS operational enabler; manual renewal/links acceptable |
| M-13 | Isolation between tenants and proper authorized branch access | Mandatory safeguard; later phases design and verify |

**Out/deferred:** forced per-barber dashboard login; digital waiting-list engine, queue prediction, check-in kiosks; checkout, POS, tips/payroll, inventory; rich CRM/loyalty/AI; automated WhatsApp/SMS campaign machinery; advanced analytics; a visual website builder or multiple custom themes; automated recurring subscription billing. **Optional bespoke website work remains a separate paid service** by the team, using the same platform booking capabilities, and should not delay the standard MVP.

## 6. Approved directions and items explicitly NOT established

| Ref | Product-level direction | Status at Discovery closure |
|---|---|---|
| PD-D-003 | Do not assume appointment-only operation or loss of regulars is acceptable by default | Provisional adoption principle |
| PD-D-004 | Explore blended online/in-branch appointments with pilot owner | **Prospect agrees to try**, not deployed or proven |
| PD-D-005 | One-branch multi-barber reference workflow; accommodate other archetypes | Working analysis strategy |
| PD-D-006 | Owner-first dashboard; optional branch operator; barber profiles separate from user accounts | Recommended for MVP; real operator practicality to confirm |
| PD-D-007 | Core M-01…M-13 and explicit exclusions | Working feature boundary; BA to formalize and resolve conditions |
| **PD-D-008** | **One booking engine, two channels**; in-branch walk-in becomes an appointment | **Founder clarification / decided product intent** |
| Commercial direction | Shared multi-tenant SaaS + subscription; optional one-time custom design/setup fee | Business direction; payment amount, packaging and demand not validated |

No decision has yet established required monthly fee, tenant-specific public URL style, hosting provider, exact RBAC matrix, slot interval, cancellation policy, deposits, no-show handling, payment gateway, concurrency mechanism, database schema, API endpoints, or frontend framework.

## 7. Evidence ledger — what supports the direction

| ID | Source and content | Evidence classification |
|---|---|---|
| E-PD-001 | Founder-reported WhatsApp/remembered appointments, informal walk-ins | Reported current operation |
| E-PD-002 | Founder reports priority arguments and busy-day stress | Founder-reported direct observation |
| E-PD-003 | Informal arrival coordination, named vs any-barber customers; no-reception estimate | Founder reported; prevalence unverified |
| E-PD-004 | Interested barbers want booking order, less waiting, branding and pricing clarity | Founder-relayed motivations, aggregated |
| E-PD-005 | Shops with discretionary customer-decided payment and socially uncomfortable staff | Founder reported |
| E-PD-006 | Founder predicts pre-announced/accepted prices strengthen barber's ability to request full price | Forecast, not measured result |
| E-PD-007 | Lean public-vendor alternatives scan (Fresha, Booksy, Jaylak, Stylx) | Official vendor claims / examples, not pilot validation |
| E-PD-008 | One prospective pilot privately used a Claude-built site/tool to organize customer data | Founder-relayed user behavior |
| E-PD-009 | Same prospect did not deploy due to perceived hosting effort and fear of hurting walk-in relationships | Founder-relayed reasons |
| E-PD-010 | Multi-branch prospect says hybrid is best option considered and agrees to test | Reported intention, not outcome |
| E-PD-011 | Interested customer types: solo, one-branch/multi-barber, multi-branch; no confirmed first pilot | Founder report |
| E-PD-012 | Founder weighs owner-only vs per-barber UI; wants future extensibility | Product-team preference; no usability trial |
| E-PD-013 | Founder clarifies walk-in = **in-branch reservation**, not a separate unbooked queue | Explicit founder product decision |

Detailed chronology, exact interpretations and public alternative URLs are retained in the working record.

## 8. Lean validation plan (PD-05) — no fictional statistics

**Who and when:** Founder/product owner recruits available pilot shops. Before the first live pilot, BA/product run a brief workflow walkthrough with the actual operator(s); after initial deployment, observe behavior and a small number of real cases. Engineering/QA instrument minimal booking diagnostics when implementation begins. Do not require a broad market survey before starting BA.

| Check / risk | Realistic validation action | Observable evidence | Owner / checkpoint |
|---|---|---|---|
| **V-01 — Operator feasibility** (H-PD-011) | Have real owner/operator offer and enter an in-branch booking during a realistic busy scenario | Completion, time/steps, confusion, workarounds | Product + pilot operator; before pilot release / live week |
| **V-02 — Unified calendar correctness** | Online and in-branch users attempt intersecting time slots; try named & any-barber cases | No double reservation; correct available slot and branch/barber | BA acceptance + QA; before pilot release |
| **V-03 — Walk-in communication and trust** | Ask arriving customer to choose wait or return after seeing next available time | Customer understood price, time and booked status; disputes logged | Pilot operator; live pilot |
| **V-04 — Appointment reliability** | Compare promised start vs actual start, note long service/no-show/late arrival exceptions | Delays, reason and resolution; do not claim zero waiting | Pilot operator + product; live pilot |
| **V-05 — Price disclosure/adherence** | Show menu price before both online and in-branch booking; capture payment experience | Whether posted price was understood and requested, reasons for deviations | Pilot owner + product; live pilot |
| **V-06 — Brand/website usage** | Observe whether prospect activates/promotes link and displays real content | Published site, valid content, actual customer booking source | Product + pilot owner; pilot onboarding/live |
| **V-07 — Adoption and willingness to pay** | Ask for decision to continue and proposed fee after hands-on trial | Actual repeat use/renewal decision and stated/paid commitment | Founder; pilot review |
| **V-08 — Multi-shape fit** | Walk through solo, single-branch/multi-barber, multi-branch scenarios with available interested pilots | Gaps identified per archetype without adding unneeded complex features | Product + BA; specification review/pilot onboarding |

**Measurement baseline (do not invent thresholds):** capture date, branch, booking channel, service and barber assignment, promised vs actual start where practical, overbooking/conflict incidents, operator actions, customer complaints, accepted vs refused in-branch offers, and whether customer returned or waited (only when useful and privacy-appropriate). Define feasible sample/cadence and go/no-go acceptance targets with pilots during BA/onboarding; **none are currently validated**.

### No-code/pre-release test cases (cheap, optional, do not block BA)

1. A walk-in asks for a named barber booked until later: offer nearest truly free slot and let them wait or return.
2. A walk-in accepts **any barber** while one barber has a reservation soon: offer only a duration-feasible interval.
3. Two users try to reserve the same slot through different channels: only one may commit it.
4. Owner is absent from a multi-branch shop: delegated operator can reserve **only for authorized branch(es)**.
5. Solo barber is busy and nobody else is operating a device: assess whether the in-branch booking method is realistic; do not hide this risk.

### Test-outcome policy

- **Proceed:** operators can manage bookings, schedules do not conflict, and real customers understand the offer; prioritize issues by business severity.
- **Revise:** repeated out-of-calendar services, significant staff burden, confusing priority rules or persistent avoidable conflicts; correct policy/workflow before expanding features.
- **No fabricated outcome:** testing acceptance of a plan is not successful testing of the deployed system.

## 9. Risks, assumptions, dependencies and decision owners

| Priority | Open question / risk | Impact if false | Next action and accountable role | Blocking stage? |
|---|---|---|---|---|
| **High** | Can the actual shop operator enter every intended in-branch booking at busy times? | Availability untrustworthy if staff bypasses calendar | Product + pilot operator: walkthrough, live observation; BA fallback process | Blocks **pilot go-live**, not BA start |
| **High** | Booking conflicts, duration overruns and any-barber assignment | Double booking and broken appointments | BA: explicit business rules; QA: acceptance cases; architecture: atomicity | Blocks **implementation sign-off**, not discovery close |
| **High** | Who owns a booking change if owner absent; no-show/late arrival | Unresolved operational conflicts | BA with sample operator and owner; minimal permission/process rules | Blocks business rules freeze |
| **Medium** | Customer trusts appointment priority; old regulars feel valued | Prospect hesitant to adopt/publish site | Pilot: explain wait/return choice and track objections | Pilot learning |
| **Medium** | Published price leads to actual collection | Desired commercial value may be weaker | Owner: pilot observation and policy for discounts/tips | Pilot learning |
| **Medium** | Paying demand and viable plan structure | Subscription economics unclear | Founder: agree trial/plan/price with interested pilots; record actual willingness | Blocks pricing claims/scale, not BA start |
| **Medium** | First confirmed pilot, contact and operator access | Lack of real-world feedback | Founder: confirm who will onboard, run and review test | Blocks actual pilot scheduling |
| **Low/medium** | Website URL form; optional custom site service contract | Packaging and customer messaging | Product/commercial: choose initial default and document custom offering | BA/launch packaging |
| **High safeguard** | Tenant and branch data access; customer contact information | Privacy and cross-business exposure | BA: access requirements; architecture/QA: isolation/security verification | Blocks release |

## 10. Success criteria for the first pilot (observable, thresholds to be negotiated)

**Business-side:** at least one interested shop is actually onboarded; owner/operator can regularly use the system; shop is willing to keep using it after trying; explicit pricing/continued-use response is recorded.  
**Customer-side:** real online and in-branch reservations are created, understandable, and consistent; service/price/branch/barber information is visible; customers can wait or return to the reserved time.  
**Operational:** conflict prevention works; differences between planned and actual starts, out-of-system service, staff burden and disputes are observed and addressed.  
**Technical assurance:** tenant/branch isolation and correct access; no duplicate committed appointment for a conflicting slot.  

**Do not assign fabricated percentages** for reduced waiting, revenue growth, conversion, dispute reduction, conversion-to-paid or throughput. Agree sample, baseline and numeric acceptance only when a real pilot operator/data exist.

## 11. BA handoff — first work package, in pragmatic order

1. **BA-01 — Context and scope confirmation:** validate actors (owner/branch operator/barber/customer/platform admin), branch archetypes, service definitions; preserve M-01…M-13 and exclusions.
2. **BA-02 — To-be workflows and exception stories:** online reservation, in-branch assisted booking, named/any barber, wait-or-return, change/cancel, early/late arrival, no-show, overrun, manual service and operator absence. Keep real cases central.
3. **BA-03 — Business rules:** eligibility by branch/barber/service, published prices and duration, opening/closing and time-off, slot availability, schedule overlap, priority, status transitions, amendments, booking acknowledgement.
4. **BA-04 — Roles, permissions and data requirements:** owner vs operator vs barber profile, branch scope, tenant separation, customer contact fields, only essential record retention/privacy, opt-in notifications when relevant.
5. **BA-05 — Acceptance/traceability:** convert each core capability into testable requirements with positive, negative and concurrency scenarios, trace to evidence/problems/validation checks.
6. **BA-06 — Release constraints and ownership:** choose first actual pilot, operator, minimal support procedure, subscription activation/plan and simple storefront URL; package handoff for System Design and Frontend/Backend Architecture.

**Do not start architecture by selecting technologies yet.** BA supplies unambiguous rules; System Design decides system behavior/boundaries; Architecture decides implementation patterns; QA tests from acceptance criteria. Specific use case diagrams, ERD, APIs and technical stack are **not** Product Discovery deliverables.

### Handoff consumers

| Recipient | Receives / must preserve |
|---|---|
| Founder / Product Owner | Value promise, customer segments, pilot risks, unresolved commercial terms |
| Business Analyst | Workflows, evidence register, decisions, capabilities, exceptions, pilot validation questions |
| UX / Frontend | Two entry channels; branded site, visible time/price, low-friction operator action; no invented queue UI |
| System Designer | One appointment source of truth; branch/barber/time relationships; outstanding policies |
| Backend / Security | Cross-channel availability safety, tenant/branch authorization, future account-to-barber linkage |
| QA | V-01…V-08; conflict, exception, authorization and realistic busy-period scenarios |
| Operations / Pilot Contact | Who creates in-branch bookings; how to handle missed slots; what feedback and outcomes to record |

## 12. Explicit exclusions from claims and final call

- This is not a documented direct independent interview set. Founder-relayed prospective-customer statements are recorded as such.
- No pilot has yet proved fewer delays, reduced revenue leakage, improved retention, or commercial viability.
- No particular first anchor pilot, provider, package price, domain architecture or implementation technology is fixed.
- Historical unstructured walk-in behavior in **current-state evidence** is not the **future-state proposal**, where both channels result in appointments.
- Founder acceptance to move to the next stage is sufficient to **start BA**, but all MVP requirements and policies still require suitable owner/BA sign-off before implementation.

**Final PD-05 decision: CLOSE DISCOVERY FOR BA HANDOFF.** Keep this evidence and decision history as baseline; reopen discovery only if a real pilot contradicts a material assumption. Proceed with focused Business Analysis next, without requiring another round of generic Discovery questions.
