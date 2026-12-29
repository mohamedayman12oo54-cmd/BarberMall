# Barber System — BA-06: System Design Handoff v1.0 — APPROVED

**Version:** v1.0 — **FOUNDER APPROVED / RELEASED TO SYSTEM DESIGN** (2026-12-13)  
**Prepared:** 2026-12-13  
**Upstream authority:** `Barber_System_Business_Analysis_v2.16.md` (approved closeout; 33 business decisions and 140 acceptance specifications) and `Barber_System_Requirements_Baseline_v1.0_APPROVED.md`. Reviewed originals and SHA-256 evidence are recorded in §8. Product Discovery handoff as indexed in the Working Record.  
**Latest decision:** `E-BA-034 / BA-D-033`: founder approved manual authorized renewal, informational lapsed storefront with no new booking, and narrow owner status/renewal access after final existing appointment.  
**Stage gate:** **PASSED** by explicit founder signoff `BA-SIGNOFF-001 / E-BA-035` on 2026-12-13. This is an approved business-to-design handoff, **not** an approved software architecture, authority to code, QA pass, privacy/legal signoff or pilot success story.

## 1. Project intent and evidence bounds

Build a standard branded **multi-tenant** barbershop SaaS MVP for independent barbers, one branch, or multi-branch brands. The first outcome to validate: whether the shop and customers can rely on **a single scheduled-booking calendar** supporting advance online guests and operator-created in-branch bookings, reducing informal priority disputes and improving published service pricing/brand presence. Execution at the chair remains **turn-aware and not rigidly time-limited**. This is **not** a standalone numbered queue product.

Business rationale is drawn from founder-provided shop conversations and Discovery. Prospective pilot interest is reported, not a signed pilot or validated willingness-to-pay; no production system or successful acceptance test is claimed.

## 2. Scope for System Design — no unapproved features

**In scope:** Hosted standard branded storefront for branches, services, rates, gallery/offers; business owner control; optional branch booking operator; barber resource profiles rather than mandatory logins; one active service/composite per booking; planned duration and confirmed agreed terms; branch-based hours with optional owner barber exceptions; 15-minute clock quarter-hour start grid with full-duration availability/atomic no-overlap protection; named barber and fair eligible Any-Barber auto-assignment; online guest email OTP verification + fresh OTP for later management; in-branch staff-assisted booking without email requirement; check-in, service status, latest-known progress, owner grace, no-show and reasoned recovery; strict pre-start modification cutoff; role and tenant separation; manual subscription commercial state, expiry/renewal protection, public informational storefront during lapse, and minimum owner status access after obligations; separate controlled permanent closure/data lifecycle policy subject to legal review.

**Out of MVP:** In-branch customer self-service private URL/QR; customer accounts; dynamic multi-service booking cart; mandatory every-barber login; queue ticket engine, exact ETA, automatic cascading, forced duration limit; online payments, recurring billing, SMS/WhatsApp/CRM campaigns, shop HR/payroll/inventory; dynamic staff permissions; forced setup buffers or booking off the fixed grid; unapproved cross-midnight capacity; automatic deletion on ordinary expiry. Bespoke website may be offered separately, not a prerequisite for standard SaaS.

## 3. Actors, trusted authority and privacy

| Actor | Business authority | Must deny |
|---|---|---|
| Platform commercial operator | Manually confirm renewal and explicitly restore tenant active state under assigned permissions | Customer-data access merely due to billing role, arbitrary unverified reactivation |
| Business owner | Configure own tenant, branch, service/price/duration, barber work hours, one tenant-wide grace period and applicable bookings | Cross-tenant access, unsafe schedule edit, self-reactivation of lapsed tenant |
| Branch operator | Assigned-branch booking creation, check-in, updates, eligible assisted cancellation and reasoned No-Show correction | Other branch/tenant data, service/catalog/business-policy edits, post-start ordinary cancellation, off-grid booking |
| Online guest | Guest booking after email OTP and own-booking access via **fresh OTP each new management session** | Access via mobile/display name only; other bookings; post-start ordinary edits; reschedule during lapse |
| In-branch guest | May provide simple display name + phone, optionally email, for staff-created booking | No independent in-branch management QR/private link in first MVP |
| Barber | Selected/assigned operational resource, eligible to provide services | Mandatory barber dashboard or independent workforce manager |

**Data/business concepts (not an ERD):** tenant, branch, barber/service eligibility, service offer and price/currency/expected duration, opening-hours/absence exceptions, original scheduled appointment and actual check-in/start/finish, immutable agreed terms, customer contact by booking channel, verified online email access, statuses/auditable corrections, tenant commercial state, and time-limited tenant closure/retention policy. Structure/API/database choice is deferred to System Design.

## 4. Six principal user journeys

1. **Online confirmation:** choose tenant/branch → one ordinary/composite service → named barber or Any Barber → eligible quarter-hour start → simple display name + phone + email → one-time email verification → final subscription/price/availability validation → confirm or safely reject. Online management later requires new email OTP, booking-scoped, with pre-start self-cancel/reschedule only while active.
2. **In-branch booking:** owner/assigned operator enters simple name + phone (email optional), service, eligible barber/Any Barber, valid slot; commits to the **same authoritative availability**. The customer cannot self-manage the resulting reservation by a private in-branch QR/link in the MVP.
3. **Actual service:** authorized staff confirms arrival separately from start, updates In Service/Completed manually; latest recorded progress shown to eligible online guest. Overrun never forces automatic new start, downstream booking shift or unfinished haircut cutoff.
4. **Late/no-show and repair:** one tenant-wide owner-set grace; check-in at/before grace deadline is timely; automatic No-Show strictly afterward if still unarrived. Reasoned correction may restore only safely available original commitment; a new customer cannot be displaced.
5. **Owner change:** changing service catalog affects future booking agreements only; historical confirmed agreed service price/currency and planned duration remain unchanged. Work-hour or barber-availability edits conflicting with already confirmed bookings are refused pending explicit resolution.
6. **Commercial expiry/closure:** ordinary expiry blocks every new and rescheduled confirmation while preserving prior booking view, eligible original pre-start cancellation and staff fulfillment. Public informational storefront stays available, booking clearly disabled; platform-only authorized verified manual renewal may restore new-booking eligibility. Once all original obligations end, owner sees only subscription/status/renewal access, not customer history by default. Distinct permanent closure needs approved finite retention/deletion and legal exception rules before live use.

## 5. Architectural questions to answer WITHOUT choosing architecture in BA

| Design workstream | What System Design must demonstrate | Related business decisions |
|---|---|---|
| Multi-tenant authorization | Tenant isolation, assigned-branch access, owner and platform billing role separation, online booking-scoped proof; negative authorization tests | `BA-D-001/012/015/016/028/029/033` |
| Booking concurrency and idempotent outcomes | No incompatible confirmed allocations across both channels; no incomplete mutation on failed reschedule, OTP, No-Show race, expiry/renewal race | `BA-D-002/020/021/024/031/032/033` |
| Planning versus actual service | Keep planned starts/end and recorded actual check-in/start/finish separate without forced finish or downstream cascade | `BA-D-003/004/005/026` |
| Branch-local time | Correct quarter-hour grid and full-duration booking under first pilot's verified working hours and barber exceptions; validate time-zone/midnight/DST edges if used | `BA-D-018/021/024/025/032` |
| Barber allocation fairness | Simple auditable Fair Rotation among eligible barbers, preserving named choice and manual eligible operator assignment; propose tie behavior for operator/founder review | `BA-D-002/011/018` |
| Email ownership and guest access | OTP delivery, rate limits/expiry/replay prevention/abuse mitigations, secure per-booking session, no phone-only proof | `BA-D-012/013/014/016/029` |
| State/lapse/renewal audit | Check-in vs auto-No-Show exact boundary; attributable platform renewal; public shop still visible but unbookable; owner access narrows after last fulfilled original booking | `BA-D-007/008/019/020/023/027/031/033` |
| Customer-data lifecycle | Minimize data, booking-only purpose, lawful record retention/backup/deletion/rights and access restrictions with separate privacy/legal approval | `BA-D-028/029/030` |

**Design freedoms vs. business restrictions:** It is legitimate to propose technical data structures, atomic consistency guards, authorization mechanism, time-zone representation, transactional email vendor and OTP safety parameters. It is **not** legitimate to add unapproved business policy, a queue engine, mandatory buffers, SMS service, booking bypass, alternate cancellation cutoff, or assumed legal retention period. If a real scenario requires a new customer-facing policy, return it for founder decision.

## 6. Business invariants and test coverage handoff

| Invariant | Must remain true | Representative authored tests |
|---|---|---|
| `INV-01` | Confirmed appointments for same eligible barber never overlap incompatibly, across online/staff races | `AC-BA5-08/73/74/131` |
| `INV-02` | Start grid is approved clock-aligned 15-minute policy; full service must fit hours and eligibility | `AC-BA5-125…132` |
| `INV-03` | Overrun never enforces actual finish or cascades other booked appointments | `AC-BA5-77…84` |
| `INV-04` | On-deadline check-in protects booking; auto-No-Show strictly after deadline | `AC-BA5-45…52` |
| `INV-05` | Ordinary customer/owner/operator changes forbidden at/after original scheduled start | `AC-BA5-63…68` |
| `INV-06` | Original confirmed terms unchanged by catalog edits | `AC-BA5-57…62` |
| `INV-07` | Tenant/branch/booking data isolation and guest email proof; no hidden marketing use | `AC-BA5-21…28/93…108` |
| `INV-08` | Expired tenant stops new and rescheduled bookings, but fulfills prior ones and allows eligible pre-start cancellation | `AC-BA5-85…92/117…124` |
| `INV-09` | Permanent closure and lapse are separate; protected commitments and lawful data disposition | `AC-BA5-109…116` |
| `INV-10` | Only verified platform commercial reactivation; lapsed public shop unbookable; post-obligation owner data access narrow | `AC-BA5-133…140` |

**Canonical verification reference:** `AC-BA5-01…140` in `Barber_System_Business_Analysis_v2.15.md`, including revised historically duplicated scenarios. **140 specification scenarios are written; ZERO have been executed, passed, or automated.** A design/QA implementation must produce its own executable tests and retain traceability back to these expectations.

## 7. Items after BA closeout — controlled routing, not unresolved silent assumptions

| Topic | Gate and responsible owner | How to keep it from becoming scope creep |
|---|---|---|
| Founder approval of exact v1.0 baseline + handoff | **NOW: explicit founder signoff** | Do not call documents approved on basis of BA-05.19 consent alone. |
| Commercial manual renewal SOP, role assignment and verified receipt of renewal | **Before pilot — platform commercial/operations owner** | No automated recurring billing or owner toggle. |
| Customer-data jurisdictions, actual retention period/trigger, backup/erasure, exceptions, lawful notice and access requests | **Before any live processing — privacy/legal accountable reviewer** | BA-D-030 sets direction, not numeric legal claims. |
| Consent from first pilot shop and operator walkthrough; check-in, front desk, durations, fairness and no-show repair | **Before pilot — founder and shop operator** | Record actual evidence; founder proposals are not proof of field usability. |
| Real email sender, deliverability and OTP anti-abuse/expired verification behavior | **Before online pilot — System Design + QA/operations** | Prefer low cost if safe; don't assume provider or successful delivery. |
| Branch schedule/DST/midnight, grace configuration ranges, Fair Rotation exact tie | **System Design with pilot operator check** | Confirm only verified supported scenarios; escalate any material new customer promise. |
| Negative tenant isolation, simultaneous booking, No-Show race, subscription reactivation race, stale permissions | **Engineering/QA release gate** | No tests claimed passed until executed against working system. |
| Independent security/fraud suspension policy and special post-start cancellation exceptions | **NOT APPROVED** | Not merged into ordinary commercial lapse; introduce only through explicit change review. |

## 8. BA-to-System-Design acceptance — SIGNED OFF

**Signoff ID:** `BA-SIGNOFF-001` / `E-BA-035`. **Date:** 2026-12-13. **Approver:** founder / product owner (explicit in-chat consent; not an external/electronic cryptographic signature).

**Founder approved together:**
- `Barber_System_Requirements_Baseline_v1.0_Approval_Review.md` — SHA-256 `f28ecc2a81d4b2048034429ab0a6a9ba16e4c10f1363e6991d189bac4100e283`.
- `Barber_System_BA06_System_Design_Handoff_v1.0_Approval_Review.md` — SHA-256 `65c9bbabd943afcbc4918e90f34347590b9f4b9ae7a925d161063dbb37d0288f`.

**Result:** BA closes and System Design phase starts, anchored to `Barber_System_Requirements_Baseline_v1.0_APPROVED.md` and `Barber_System_Business_Analysis_v2.16.md`. Design decisions may now be analyzed and submitted for approval with rationale, trade-offs and scenario checks. **Coding, procurement, pilot execution, production launch, privacy/legal signoff, and test passage are not authorized or established by this approval.**

**Downstream starting point:** `Barber_System_System_Design_Kickoff_v0.1.md` — SD-00 intake, SD-01 drivers/context/responsibility boundaries and SD-02 booking-integrity priority flow (preliminary plan, NOT architecturally approved).

**Maintained exit gates:** responsible legal/privacy owner and actual retention policy before live customer-data processing; first-pilot operator participation; verified OTP email delivery and abuse control; branch-local schedule edge behavior; authorized manual renewal SOP; actual tenant/isolation/concurrency/lifecycle security tests; change control for any policy revision. **140 tests written; zero run.**

## 9. Change control / revision log

- **2026-12-13 v1.0 APPROVED RELEASE:** Founder approved exact v1.0 Requirements Baseline and BA-06 handoff (`BA-SIGNOFF-001 / E-BA-035`). Release status and accountable handoff references updated; no architecture, new business rule, legal conclusion or QA success implied.

- **2026-12-13 v1.0 Approval Review:** supersedes the **review draft** BA-06 v0.1 for current-state interpretation; closes H-01/H-02/H-03 based on founder `BA-D-033`; carries forward all `BA-D-001…033`; defines 140 written/unexecuted acceptance tests, and routes privacy, pilot and System Design details to correct responsible gates. No code, legal approval, pilot validation or final signoff implied.
