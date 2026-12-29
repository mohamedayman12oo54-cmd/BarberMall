# Workload, trade-offs and candidate ADRs
## Evidence and workload model
Discovery final §§1–3: ~3–4 interested prospects is founder-reported; first consenting pilot not selected, no measured traffic, branch sizes, durations, staffing, conversion, workload, budget or SLA. Solo, one-branch multi-barber (reference), multi-branch are supported product shapes, not measured deployment sizes. No assumed Egypt-only operating zone or overnight behavior. 

| Dimension | Workload variables | How to obtain | Owner / due |
|---|---|---|---|
| Population | active tenants T, branches B_t, eligible barbers H_b, services S_b | First pilot inventory, then actual onboarding cohort | Founder/operator SD-04/05 |
| Availability | branch-local windows W, service durations D, lookahead L, exceptions, query rate Q | Real schedule/catalog and observed browse/refresh | SD-02 domain, SD-04 load |
| Booking | per-channel arrivals, peak simultaneous commands per barber/branch, retry rate | Synthetic contention fixtures then permitted pilot aggregate metrics | Engineering/QA SD-02/04 |
| OTP | challenge and management sessions, delivery failure/retry, provider quotas | Select/test provider under approved test data | SD-03/05 |
| Lifecycle | check-in/start/finish events, no-show due events, expiry bursts | Simulated clock/event fixture and consenting shop | SD-03/05 |
| Storage | booking/event count, gallery bytes, logs, backup, closure retention | Measure synthetic record sizes; legal policy before live retention estimate | SD-04 + privacy reviewer |
| Operations | team support capacity, monthly infrastructure/email spend, acceptable recovery | Founder/team cost limit and recovery tradeoff review | SD-04 |

Planning identities (not forecasts): total barbers = sum across branches; candidate start count per window depends on grid-aligned first start and full service duration; sum over eligible barbers is an upper bound before conflicting reservations/absence exclusions. Workload mix separates public reads, availability reads, contested writes, OTP, operational events, and background deadlines. Booking commitment load ≠ public visits. Storage and spend estimates need record sizes, retention and provider pricing. Do not extrapolate reported prospects to capacity.

Synthetic evaluation shapes (proposed fixtures only): solo one branch/one barber; one branch with three barbers (one ineligible for a chosen service) to probe fairness; two tenants with two branches each and overlapping local time labels; mixed online/staff competing for one resource; concurrent independent reservations; busy operator workflow with a late service and on-time next arrival; provider delivery failure; concurrent lapse/check-in/retry. Use a concurrency sweep starting at 2 competing commands, then 5/10/20 as exploratory lab inputs, not sizing targets or actual traffic. Separate same-resource contention from independent-resource throughput; hold all invariant checks constant. Collect p50/p95/p99 latency by operation and outcome, throughput, conflicts vs errors, duplicate effects, queue/deadline lag if relevant, memory/CPU/storage/OTP volume and cost, restore time and data loss. Quantitative SLA, RPO/RTO, availability, freshness, volume, cost and delivery thresholds TBD. QA/engineering measure before SD-04 selection if authorized separately; founder sets acceptable bounds, pilot operator confirms usability, privacy owner sets lawful retention. No actual benchmark run in SD-01.

## Trade-off review
| Question | Alternative / consequence | Candidate direction & reason | Decision deferred |
|---|---|---|---|
| One commitment authority vs channel-specific calendars | Separate calendars ease channel independence but require reconciliation and risk conflicting promises | Shared logical authority required by FR-BKG-03; channel-specific views allowed | Mechanism SD-02 |
| Explicit logical boundaries vs one unstructured responsibility | Coarse design reduces ceremony but mixes policies; many deployables create coordination overhead | R01–R10 logical grouping, no independent services implied | Physical style SD-04 |
| Strong commit consistency vs stale/optimistic reads | Public reads can be derived; stale authorization/eligibility for confirmed writes unsafe | Revalidate decisive facts at commit; no reservation inferred from display; freshness TBD | Enforcement SD-02/03 |
| Guest convenience vs proof | Phone/name lookup convenient but unapproved; OTP adds delivery/abuse risk | Booking-scoped email proof required | OTP contract SD-03 |
| Audit detail vs privacy | More detail helps correction but increases sensitive data and retention burden | Minimal attributable evidence; no raw OTP; scope and policy TBD | SD-03/04 |
| Commercial fail-closed vs service continuity | Blocking all lapsed actions violates protected obligations; unrestricted access violates policy | Deny new/rescheduled/replacement, preserve approved old operations; narrow after settlement | SD-03 |
| Fairness vs simplicity | Complex weighting may be hard to explain; naive allocation can bias or violate eligibility | Eligible-only auditable rotation; compare simple rules and review tie semantics | SD-02 |
| Low spend vs resilience | Added redundancy may improve recovery but increase burden; too little recovery risks commitments | Evaluate measured workload, recovery/cost bounds; no selected topology | SD-04 |

## ADR catalogue — all proposed, pending single SD-01 approval
| ID | Context & candidate decision | Rejected alternative / rationale | Consequence & verification |
|---|---|---|---|
| SD-ADR-001 | One logical appointment/commitment authority R05 shared across channels (AD-01) | Independent channel calendars violate shared model unless one authority anyway | R04/R03/R08/R02 must coordinate decisive facts; QAS-01/02/04/10/19; physical mechanism open |
| SD-ADR-002 | Logical authorization scopes tenant, branch, booking and separate commercial privilege (AD-02/06/07) | Global role alone cannot enforce object access; shared infrastructure not authority | Trust boundary tests QAS-03/11/13/14; implementation choice SD-03/04 |
| SD-ADR-003 | Distinguish planned agreement from actual events; one lifecycle authority (AD-03/04/05) | Treating planned finish as physical finish or independent queue violates INV-03 | R05/R06 collaboration; QAS-06–09; detailed state transitions later |
| SD-ADR-004 | External email delivery only confirmed integration capability; renewal manual (AD-06/07) | Payment gateway/marketing channels add unapproved scope; email delivery ≠ proof | Provider failure handling QAS-11/12/13; vendor unselected |
| SD-ADR-005 | Adopt R01–R10 as logical ownership model, defer physical decomposition (AD-11/12/13) | Premature service-per-domain creates needless irreversible coupling; unstructured ownership unclear | Review boundaries for consistency and change; QAS-18/19/22; SD-04 options |
| SD-ADR-006 | No invented numerical quality or retention targets; use scenario measures and evidence gates (AD-08/10/13) | Arbitrary SLA and retention values misrepresent requirements | QAS-15/17/20/21; unresolved values explicitly assigned |

All ADRs are engineering proposals, not new product policies. Approval applies only to logical direction and planned evidence, not final mechanisms. New business rules require founder change review. Open SD00-O01–O13 unchanged; see inherited register. No additional stage gate introduced.
