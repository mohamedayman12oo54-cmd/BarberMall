# Barber System — System Design Kickoff v0.1

**Date:** 2026-12-13  
**Phase:** System Design — SD-00/SD-01 initiated (architecture not yet approved)  
**Trigger:** Founder phase signoff `E-BA-035 / BA-SIGNOFF-001`  
**Requirements authority:** `Barber_System_Requirements_Baseline_v1.0_APPROVED.md`; **handoff:** `Barber_System_BA06_System_Design_Handoff_v1.0_APPROVED.md`; **historical evidence/decisions:** `Barber_System_Business_Analysis_v2.16.md`.  
**Status:** **KICKOFF DRAFT** — frames design work, but adopts **NO** stack, deployment architecture, data model, vendor, or interface contracts.  
**Test evidence:** 140 written acceptance scenarios, **zero executed**.

## 1. SD-00 — Intake complete: what must be designed

The first MVP is an owner-first, hosted, multi-tenant booking SaaS for solo barbers, single shops, or multi-branch businesses, with a standard branded public storefront. Online guests verify via email OTP; in-person guests are booked by authorized branch staff into the **same authoritative appointment resource model**. For every booking there is one predefined normal/composite service, a planned start at branch-local quarter-hour increments, a duration and barber eligibility/assignment, and separately recorded real-world check-in/start/finish. Real haircuts may overrun without automatic cascade, and the customer has a **scheduled appointment, not a separate queue ticket**.

The baseline requires strict tenant/branch/guest scope, consistent and fair eligible barber assignment, no double-confirmed barber overlap, exact No-Show grace semantics, immutable previously agreed terms, well-defined cancellation/rescheduling cutoffs, controlled subscription expiry/renewal, minimized customer data, and purpose-limited access.

**Not design scope:** customer accounts, in-branch private management link/QR, dedicated queue engine, precise ETA, mandatory barber account, dynamic multi-service selection, paid SMS, marketing campaigns using booking data, automated billing/payments, HR/inventory, forced haircut duration, mandatory buffers/off-grid operator bypass, unverified overnight features.

## 2. SD-01 — Priority architecture drivers (initial assessment; not ADR decisions)

| ID | Driver | Approved evidence | Architectural design question | Impact / next proof |
|---|---|---|---|---|
| `SD-DR-01` | **Atomic booking integrity across both channels** | `INV-01`, `FR-BKG-03`, `AC-BA5-08`, `BA-D-021/024` | Where is single source of booking truth, and how can simultaneous slot requests avoid incompatible confirmed allocations? | CRITICAL; model shared commit/failed changes and concurrent race acceptance. |
| `SD-DR-02` | **Tenant/branch/guest isolation** | `INV-07`, `BA-D-001/015/016/029`, `QR-SEC-01` | Which boundaries and checks consistently prevent cross-tenant/branch/booking read/write? | CRITICAL; negative role/ownership matrix and cross-tenant tests. |
| `SD-DR-03` | **Booking state, deadlines and corrections** | `BA-D-006…010/019/020/023`, `INV-04/05` | How are check-in, auto-No-Show, service progress and reasoned repair made unambiguous under races? | HIGH; state transition table, scenarios and failure outcomes. |
| `SD-DR-04` | **OTP and external email partial failure** | `BA-D-014/016`, `QR-REL-01` | How can emailed proof be time-limited, resistant to replay/abuse, and never cause false confirmed bookings? | HIGH; sender validation, delayed delivery and timeout flows. |
| `SD-DR-05` | **Branch-local time and full-duration availability** | `BA-D-018/024/025/032`, `QR-TIME-01` | How to reason about :00/:15/:30/:45, opening at odd minute, absences, crossing local dates, DST where relevant? | HIGH; deterministic edge cases against verified pilot hours. |
| `SD-DR-06` | **Commercial state and scope changes** | `BA-D-027/031/033`, `INV-08/10` | Where to enforce live active/expired entitlement, verified manual renewal, and progressively narrower owner access? | HIGH; race & access tests at final commit. |
| `SD-DR-07` | **Agreed terms, fair assignment and evolution** | `BA-D-002/011/017/022/026`, `INV-03/06` | How to preserve snapshots, a transparent fair auto-assign rule, and isolated changeable policies without a rules platform? | HIGH; explicit tradeoffs and audit examples. |
| `SD-DR-08` | **Personal-data lifecycle and audit** | `BA-D-028…030`, `INV-09` | How can booking-only collection/access, attributable changes and eventual lawful erasure work safely? | HIGH; preliminary data inventory; final retention rules from legal owner. |
| `SD-DR-09` | **Low-cost pilot simplicity** | MVP-first Discovery + approved deferments | What is smallest understandable deployable system with reliable booking and adequate ops? | DESIGN TRADE-OFF; compare options before selecting a deployment style. |

Impact ratings are analyst prioritization based on approved safety/consistency expectations; not user-approved nonfunctional numeric targets. No explicit performance/availability SLA, budget, user count or RPS is assumed.

## 3. System context — actors and external responsibilities (conceptual, not component design)

```text
Public Online Guest ── storefront / booking / fresh-email-OTP ─┐
                                                            │
Business Owner ── tenant, services, schedules, own bookings ─┤
                                                            │
Branch Operator ── assigned-branch assisted booking/check-in ├── Barber System (BOUNDARY TO DESIGN)
                                                            │
Platform Commercial Operator ── verified manual renewal ────┤
                                                            │
External Transactional Email Provider ── code delivery ─────┘

Inside boundary: exact ownership, internal modules, persistence, runtime and
hosting are UNDECIDED. Shop guests do not require customer logins.
```

**External provider dependencies:** transactional email (not vendor-selected), the operating business/operator, hosting/run environment (not selected), and a yet-to-be-defined manual renewal verification process (not an automated payment integration). Scope of any privacy/legal processing must be independently confirmed before live user data.

## 4. First slice to design — Booking Integrity (SD-02 candidate workflow)

**User story:** online guest and authorized in-branch operator simultaneously request the same barber and eligible quarter-hour. Exactly one incompatible confirmed booking can result; the other request receives a safe failure/alternative, without any ghost confirmation or side effect on the winner.

**Initial scenario sequence (logical requirements; not an API design):**

1. Resolve authorized tenant, branch, actor/channel and active subscription.
2. Resolve selected service, approved agreed duration/price terms, service eligibility, working hours and clock-aligned start.
3. If Any Barber, pick only among eligible currently available candidates while preserving fair rotation intentions.
4. Online channel establishes email-verification proof before a final availability/terms check; assisted channel uses scoped staff authority instead.
5. Under a **single authoritative final decision**, reject stale/incompatible allocation or commit one valid appointment with its agreed snapshot; handle safe retries and explicit failure without duplicating side effects.
6. Customer/staff receives truthful confirmation or rejection. Actual service progresses later and does **not** retroactively change the scheduled allocation.

**Questions for design, not assumed answers:** exact transaction/locking/unique-exclusion strategy, booking idempotency request identifiers, candidate barber fairness tie policy, failure/retry semantics, OTP lifetime and abuse control, branch time-zone representation, and audit/progress visibility.

## 5. Architecture quality scenarios to verify

| ID | Trigger and context | Expected outcome; no invented numeric SLA | Primary source |
|---|---|---|---|
| `SD-QAS-01` | Two channels simultaneously request same confirmed incompatible barber slot | At most one valid confirmation; losing actor is told no confirmation occurred | `INV-01`, `AC-BA5-08` |
| `SD-QAS-02` | Assigned branch operator manipulates URL/IDs to another tenant/branch | No access, update or disclosure outside assigned branch | `INV-07`, `QR-SEC-01` |
| `SD-QAS-03` | Customer checks in at exact owner-grace deadline while auto-No-Show is evaluated | Timely committed arrival survives; state is coherent and repairable if incorrectly rejected | `INV-04`, `AC-BA5-45…52` |
| `SD-QAS-04` | Owner reduces barber hours covering a confirmed appointment | Change rejected until owner resolves affected booking; existing confirmation stays intact | `BA-D-021`, `AC-BA5-53…56` |
| `SD-QAS-05` | Email OTP delivery fails, code expires, or link/session proof invalid | No unauthorized read/write or false online confirmation | `BA-D-014/016`, `QR-REL-01` |
| `SD-QAS-06` | Subscription expires while existing booking is being used; renewal races new booking | Existing eligible obligations remain safe; no new confirmation unless verified active state was committed first | `INV-08/10`, `AC-BA5-133…140` |
| `SD-QAS-07` | Service actually overruns and another already-checked-in guest is waiting | No forced finish or automatic rebooking; latest permitted status visible; no cross-guest leakage | `INV-03`, `BA-D-026` |

## 6. Work plan and decision gates

| Step | Work item | Outcome / decision criterion | State |
|---|---|---|---|
| `SD-00` | Approved source intake, frozen business scope, carry-forward gates | This file, traceable source refs, no unapproved feature invention | **Started** |
| `SD-01` | Context, drivers, trust/responsibility boundaries, prioritized quality scenarios | Founder review that the design is solving the correct risks | **Prepared for review** |
| `SD-02` | Booking/domain data ownership, states, availability, concurrency and safe retries | Document candidate responsibilities, alternative consistency strategies and race scenarios; request approval for substantive choices | **Not started** |
| `SD-03` | Guest security, staff roles, OTP, lifecycle/no-show, subscription and privacy | Threat/authorization matrix and main runtime flows with failure branches | **Not started** |
| `SD-04` | Deployment and module boundaries, cost/operability tradeoffs, integration contracts | Document alternatives and ADRs, no framework choice before evidence | **Not started** |
| `SD-05` | Final integration of architecture views, scenario validation and handoff | Founder-approved design baseline and specific implementation-stage gate | **Not started** |

The steps are a **flexible design agenda**, not a mandatory waterfall sequence. They can be rearranged as risks require. **No source code or database schema is being authorized or created in this phase by this document.**

## 7. Open information to gather without blocking conceptual design

- First pilot tenant/branch operating hours, potential past-midnight opening, and actual operator handling of busy-shop arrivals.
- Concurrency and usage volume, any real performance/uptime constraints, target hosting and budget limits (if/when available).
- Confirmation of accountable privacy/legal reviewer and applicable processing jurisdiction(s) to approve finite retention/erasure rules **before live personal-data use**.
- Real transactional email sending setup and whether it meets deliverability/abuse requirements.
- Fair Rotation tie scenarios and manual renewal commercial operator/runbook, before pilot activation.

**If a new business policy becomes necessary during design:** send a bounded change request for founder approval rather than interpreting an open technical edge case as permission to change approved BA behavior.

## 8. Version control and immediate next discussion

- Baseline v1.0 and BA-06 v1.0 are **APPROVED** on 2026-12-13; neither is evidence of an implemented system.
- Kickoff v0.1 is an **initial design analysis**, not an approved architecture or ADR.
- **First substantive System Design discussion:** define **Booking & Tenant Boundaries** and compare the smallest deployment/ownership choices that can guarantee `SD-QAS-01/02` (no double booking, no cross-tenant read/write). After that, examine state transition/no-show and OTP risks.
- Handoff focus: preserve approved BA rule IDs on each design view, use hypothesis/evidence tags, and update ADRs only upon explicit technical choice approval.
