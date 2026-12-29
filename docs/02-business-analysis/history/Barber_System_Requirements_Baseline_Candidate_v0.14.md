# Barber System — MVP Requirements Baseline Candidate

**Version:** 0.14 — Review Candidate  
**Prepared:** 2026-12-13  
**Stage:** Business Analysis / BA-05 requirement verification  
**Decision:** **NOT YET APPROVED / NOT BASELINED**. Prepared for founder/pilot reviewer signoff.  
**Primary supporting record:** `Barber_System_Business_Analysis_v2.14.md` (full decisions, detailed requirements, and `AC-BA5-01…132`).  
**Upstream sources:** `Barber_System_Product_Discovery_Final_Handoff_v1.0.md` and `Barber_System_Product_Discovery_v1.5.md`.  
**Authority:** founder/product owner approves cross-tenant product policy and release scope; each prospective pilot owner/operator validates local workability. No live pilot/implementation result claimed.

**LATEST AUTHORITY / SUPERSEDING STATUS (2026-12-13):** `BA-05.18` **Option A APPROVED** (`E-BA-033 / BA-D-032`): use clock-aligned **15-minute** booking-start grid at minute `00/15/30/45` of the applicable branch's local clock; first eligible start after **10:10** opening is **10:15** if full service, barber and branch availability permit. Same grid for online and assisted creation; no off-grid override. **Grid origin CLOSED**, while no extra buffer has been approved, actual overnight/timezone support is for bounded operational/technical verification, and expiry reactivation, privacy/legal retention specifics and baseline signoff remain open. **132 written acceptance specifications; ZERO executed. Formal baseline NOT APPROVED**. Current details: Working Record **v2.14 §40**, Candidate **§26**. Earlier historical summaries below should not be read as current OPEN statuses where specifically superseded.

**Historical approved policy (2026-12-13):** `BA-05.17` founder APPROVED **Option A — existing bookings can be viewed and eligible pre-start canceled during ordinary subscription expiry; rescheduling is suspended until commercial renewal** (`E-BA-032 / BA-D-031`). Online guest uses fresh email OTP to access only their own pre-existing booking; authorized owner/operator can process already confirmed appointments and staff-assisted pre-start cancellations in their permitted branch. **No new/rescheduled/replacement booking may be confirmed during lapse**, including by owner/operator or false-No-Show correction; protect original booking on failed operation. Ordinary post-start cancellation remains forbidden, and no lapse-only deletion. Working Record v2.13 §39; Candidate §25. **124 written acceptance scenarios; ZERO executed. Requirements Baseline CANDIDATE, NOT APPROVED.** Reactivation process, storefront state, post-obligation access and legal data-retention parameters remain OPEN.

**Newest approved policy (2026-12-13):** Founder approved ordinary manual subscription lapse protection, `E-BA-028 / BA-D-027`: **no new confirmed online or assisted bookings while expired; retain existing confirmations and limited authorized operations necessary to fulfill them; no deletion because of lapse alone**. Includes no automatic repricing/rescheduling, no online billing mandate. Details of guest change/cancel access during lapse, subscription reactivation, minimum customer data and retention remain OPEN. See Working Record v2.9 §35 and Candidate §21. **92 written acceptance scenarios; zero executed; Baseline NOT APPROVED.**

**Newest approved policy (2026-12-12):** `BA-05.12` founder chose **Option A, scheduled booking with turn-aware execution** (`E-BA-027 / BA-D-026`), closing `CR-BA-001 / BA05-Q06-TURN-PRIORITY`. The planned slot and 15-minute candidate-start increment remain, but an actual haircut is **not** forced to finish at its expected end and later confirmed bookings are **not** cascaded on overrun; grace and post-start cutoffs still reference the original scheduled start. No independent queue engine is in MVP. See Working Record **v2.8 §34** and Candidate **§20**. **84 acceptance scenarios existed at this v0.8 milestone, none executed**; core lapse policy is NOW DECIDED by `BA-D-027` while details, customer privacy/retention and slot subrules remain open. Baseline is NOT APPROVED.

**Latest approved method `BA-D-024` (2026-12-12):** founder selected **Fixed Start Intervals** for offered appointment start times; no start is confirmed unless the entire selected service interval is inside effective branch/barber availability without conflict. Applies consistently across online and staff-assisted bookings, with final authoritative conflict recheck. **The numerical start increment has NOW BEEN APPROVED as 15 minutes** (`BA-D-025`), while grid origin/overnight details and buffer policy remain OPEN and the turn-aware scheduled booking contract has since been approved by `BA-D-026`. Source: Working Record **v2.8 §34**; new written, unexecuted acceptance `AC-BA5-69…76`. **Baseline still NOT APPROVED.**

**Latest policy amendment `BA-D-023` (2026-12-01):** founder **APPROVED Choice B**, strict post-scheduled-start restrictions for owner/operator ordinary cancellation and rescheduling. Preserves timely check-in, valid service progress, automatic No-Show and narrowly approved false-No-Show recovery (`BA-D-008`). The related business policy is closed, **not** the whole requirements baseline. Future Choice-A-type exceptions require new business authorization and impact review; no generic permission builder is part of MVP. Source: Working Record **v2.5 §31**; new unexecuted acceptance `AC-BA5-63…68`.

## 1. Decision snapshot and change control

**Previously approved decision `BA-D-020` (2026-12-01):** operator check-in recorded **at or before** the exact business-wide grace deadline is timely. Automatic No-Show applies **strictly after** the deadline, after checking the booking's current committed state; a previously committed No-Show is corrected through `BA-D-008` rather than silently overwritten. `BA05-Q03-BOUNDARY` is CLOSED. `BA-D-019` continues to define a single owner-configured grace period for all branches.


**New explicit decision `BA-D-021` — APPROVED (2026-12-01):** the owner may not commit work-hours/availability edits that conflict with existing active confirmed bookings. The system refuses the edit without altering schedules or customer commitments and identifies affected bookings; the owner must separately resolve conflicts before retrying. `BA05-Q05-SCHEDULE` is **CLOSED**. Authoritative rules `BR-AVL-07/08`, draft requirement `FR-AVL-04`, revised `AC-BA5-44` and new `AC-BA5-53…56` are in Working Record **v2.3 §29**. This does **not** approve a full requirements baseline or emergency post-start overrides.

**New explicit decision `BA-D-022` — APPROVED (2026-12-01):** each confirmed online or assisted booking keeps the **service price/currency and standard reserved duration that the customer agreed to**, even if the business owner later edits the catalog. Updated catalog terms apply to **newly confirmed bookings only**. `BA05-Q05-PRICE` is **CLOSED for later catalog edits**. Detailed authoritative decision, rules `BR-PRICE-01…04`, draft `FR-AGR-01`, and six unexecuted acceptance scenarios `AC-BA5-57…62` are in Working Record **v2.4 §30**. No payment collection, refund, post-start override or complete baseline approval is implied.

The following approved decisions are retained: `BA-D-001` owner-first roles/branch-scoped booking operators; `002` any-barber assignment choices; `003` common owner-defined service duration; `004/005` manually updated progress without cascade or exact ETA; `006/007/008` automatic No-Show after owner grace, operator-only arrival check-in, and false-No-Show recovery; `009/010` online self-service change/cancel before booked start; `011` Fair Rotation only among eligible available barbers; `012…016` guest model, contact/channel OTP and secure online re-access, with `015` postponing in-branch guest self-management; `017` one defined service per appointment, including standalone composite products; `018` default inheritance of branch hours plus owner-defined barber exceptions; `019` business-wide grace period; `020` exact-deadline check-in and conflict-safe auto-expiry; `021` protect existing confirmed bookings against conflicting owner schedule edits; `022` preserve agreed price/duration after later catalog edits.

**Evidence classification:** founder approvals justify business policies; all detailed requirement statements and acceptance examples remain DRAFT; pilot usability, willingness to pay, email deliverability, and execution reliability are unverified.

## 2. Baseline boundary

**IN SCOPE (MVP candidate):** ordinary expired-tenant restriction on new reservations **and all rescheduling**, while preserving secure viewing, eligible pre-start cancellation and limited staff fulfillment of existing commitments (`BA-D-027/031`); one multi-tenant, owner-managed SaaS; shared branded storefront per business; branches and barbers; service catalog with published prices and one owner-set duration per service, with **confirmed booking price/currency and reserved-duration commitments protected against later catalog edits**; one chosen service per appointment (including predefined composite service); guest online email-verified confirmation, mobile+email, and secure new management session via fresh email OTP; in-branch operator-assisted mobile-only booking without mandatory email; a single authoritative schedule offering fixed-interval starts (initial G=15 minutes at local wall-clock quarter-hours under `BA-D-032`; no automatic extra buffer approved; overnight/timezone verification still pending), with full-duration/no-overlap booking eligibility; named barber or Fair Rotation; branch hours with owner barbers' exceptions; owner/authorized operator check-in and service progress; tenant-wide owner grace, automated No-Show, and safe erroneous-No-Show correction; online-originated guest self-rescheduling/cancellation strictly before scheduled start; in-branch booking changes assisted by authorized operator; basic manual platform subscription activation; isolated customer and tenant records.

**DEFERRED (not release criteria):** guest in-branch personal link/QR, independently managing or viewing booking remotely when in-branch originated; dedicated barber login/dashboard; multi-service cart; exact real-time ETA/countdown; automated cascading reschedules on service delay; standalone queueing; customer registration prerequisite; online payment for haircut; integrated recurring billing/payment collection; SMS/WhatsApp provider; advanced CRM/loyalty, payroll, HR, inventory or staffing optimizer; do-it-yourself website builder.

**Data/privacy control:** a simple display name and mobile are mandatory for each NEW booking; online email is required and verified (not the mobile), in-branch email optional. Display name is no identity proof. **`BA-D-029` limits personal booking data to reservation operations/related necessary contact; no customer marketing/CRM contact targeting in MVP.** Owner/operator/guest scopes remain restricted, with no other guest identity exposed via progress. **Controlled finite retention/deletion on formal account closure is APPROVED (`BA-D-030`); exact duration, start trigger, required exceptions, account-closure/export delivery and jurisdiction-specific privacy review remain OPEN.** Neither unlimited retention nor an arbitrary numeric limit is approved.

## 3. Business requirements — desired outcomes

| ID | Outcome | Evidence and acceptance approach | Status |
|---|---|---|---|
| `BQR-01` | Customers can agree to clearly displayed services/prices and appointment times. | `BN-01/02`; observe actual booking and presentation | DECISION-BACKED; pilot unverified |
| `BQR-02` | Walk-in clients can book at the branch without a customer account or email. | `BN-04`; assisted-booking pilot trial | DECISION-BACKED; pilot unverified |
| `BQR-03` | Staff can run bookings with limited repetitive rebooking/no-show administration. | `BN-05`; operator feedback and activity measurement | DECISION-BACKED; benefit unmeasured |
| `BQR-04` | Each business gets its own branded public presence for services, prices, photos and offers. | `BN-03`; storefront review | DECISION-BACKED |
| `BQR-05` | Tenant/customer records are accessed only under legitimate branch/business authority. | `BA-D-001`; negative permission tests | MANDATORY SAFEGUARD |

## 4. Functional requirement register — MUST candidates, not yet signed off

In the table: **DD** means an approved founder direction backs the capability; **DS** means a necessary derived control. Every row remains a **DRAFT specification** until baseline approval. Cross-referenced acceptance IDs are defined in the full Working Record v2.8; they are specifications, not executed results.

| ID | Requirement statement / acceptance boundary | Source | Test IDs | Maturity |
|---|---|---|---|---|
| `FR-WEB-01` | Publish standard tenant-branded storefront showing configured identity, branches, services/prices, gallery and offers. | Discovery M-01/02; `BA-D-001` | 01 | DD |
| `FR-TNT-01` | Owner manages owned business, branches, barber profiles; solo and multi-branch both supported; no barber login required. | `BA-D-001/018` | 02, 37 | DD |
| `FR-CAT-01` | Only owner configures service catalog, price and standard duration of service. | `BA-D-001/003/017` | 03, 29–36 | DD |
| `FR-AGR-01` | Preserve each confirmed booking’s agreed service identity, price/currency and reserved duration against later service-catalog changes; apply revised catalog terms to **new** confirmations only. | `BA-D-022` | 57–61 | DD+DS; acceptance unexecuted |
| `FR-BKG-01` | Online guest requests a booking without account; mobile/email required; email-code verification and final availability before confirmation, with explicit re-acceptance if offered terms changed before commit. | `BA-D-012…014/022` | 04, 05, 07, 62 | DD+DS |
| `FR-BKG-02` | Authorized owner/operator creates an in-branch booking; mobile required, email not required; no account. | `BA-D-001/014/015` | 06 | DD |
| `FR-BKG-03` | Both channels and changes use one authoritative availability model and fixed-start grid (initial G=15 minutes under `BA-D-025`); **scheduled reservation with turn-aware execution** (`BA-D-026`), not a queue ticket; no overlapping incompatible confirmed barber reservations. | `PD-D-008`; `BA-D-002/003` | 07, 08, 17 | DD+DS |
| `FR-BKG-04` | Named choice honored; eligible Any-Barber bookings use Fair Rotation; operator may assign manually in branch. | `BA-D-002/011/018` | 09, 10, 42 | DD |
| `FR-TURN-01` | Preserve planned appointment start, agreed reserved standard duration and separately recorded actual start/finish; a real overrun must not force a finish or automatically cancel/shift later confirmed appointments. | `BA-D-003/004/005/022/026` | 77–79 | DD+DS; scenarios unexecuted |
| `FR-TURN-02` | Staff may check in an arrived customer within the original scheduled-start grace even while a barber is still serving another; protect checked-in booking against automatic No-Show and preserve protected prior commitments. | `BA-D-007/019/020/026` | 80, 81, 84 | DD+DS; scenarios unexecuted |
| `FR-SCH-01` | Entire **planned standard-duration reservation** fits branch opening hours, barber availability and absence, and already-booked commitments; actual service overrun does not void later bookings. | `BA-D-003/017/018` | 07, 10, 37–42 | DD+DS |
| `FR-SLOT-01` | Offer **clock-aligned quarter-hour** planned starts (`:00/:15/:30/:45`), beginning with first aligned start at/after effective branch/barber availability. Confirm only where the **full agreed service interval** fits and no incompatible confirmed booking exists; actual service start is not guaranteed. Do **not** infer extra buffers or off-grid overrides. | `BA-D-024/025/026/032` | 69–72, 75, 79, 125–128 | DD; grid origin CLOSED; midnight/timezone operational review |
| `FR-SLOT-02` | Recheck availability at online/assisted confirmation and rescheduling; never commit incompatible barber overlaps even under simultaneous attempts. | `BA-D-024`, `BA-D-002/018/021` | 73, 74, 76 | DD+DS; scenarios unexecuted |
| `FR-SLOT-03` | The same authorized fixed-start eligibility rules govern online and in-branch booking creation; staff does not obtain an unapproved off-grid override. | `BA-D-001/024` | 73 | DD+DS; scenarios unexecuted |
| `FR-SVC-01` | Each booking selects precisely one active owner-defined ordinary/composite service with single price and duration. | `BA-D-017` | 29–32 | DD |
| `FR-SVC-02` | Owner manages composite services as independently listed offerings; no dynamic multiple-service cart. | `BA-D-017` | 33–36 | DD |
| `FR-AVL-01` | Barber inherits branch hours unless owner assigns alternate constrained windows/absence. | `BA-D-018` | 37–40 | DD |
| `FR-AVL-02` | Both channels and rescheduling validate full barber effective availability. | `BA-D-018` | 38–42 | DD |
| `FR-AVL-03` | Operator cannot change branch or barber base availability configuration. | `BA-D-001/018` | 43 | DD |
| `FR-AVL-04` | Reject owner schedule/absence changes that would invalidate active confirmed bookings; preserve previous settings and bookings, identify conflicts, and permit retry after explicit separate resolution. | `BA-D-021` | 44, 53–56 | DD+DS; scenarios unexecuted |
| `FR-OPS-01` | Authorized staff records arrival distinct from service start and completion, with event history. | `BA-D-004/007` | 11, 12, 48 | DD+DS |
| `FR-NS-01` | Owner sets a **single tenant-wide grace period**; same value in all branches, editable by owner only. | **`BA-D-019`** | 45–47 | DD |
| `FR-OPS-02` | Auto-No-Show applies to eligible unarrived bookings after tenant-wide grace; checked-in, started, completed protected. | `BA-D-006/007/019` | 12, 13, 48–52 | DD; boundary approved by BA-D-020; acceptance unexecuted |
| `FR-OPS-03` | Authorized staff corrects mistaken No-Show with reason; restore only if feasible, otherwise customer-consented alternative; never displace new booking. | `BA-D-008` | 14, 52 | DD |
| `FR-OPS-04` | Online guest can see latest-known privacy-safe personal service progress; no exact ETA and no auto-shifting. Staff have scoped views. | `BA-D-004/005/015` | 15 | DD; freshness format TBD |
| `FR-CUS-01` | Online guest cancel/reschedule own eligible booking after secure OTP, strictly before booked start; failed change leaves old booking intact. | `BA-D-009/010/015/016` | 16, 17, 21–28 | DD |
| `FR-CUS-03` | Owner/operator can assist in-branch bookings in authorized branch; ordinary cancellation/rescheduling at or after booked start are forbidden, consistent with the approved No-Show correction exception. | `BA-D-001/009/010/015/023` | 18, 63–68 | DD; Q04 CLOSED by BA-D-023; DRAFT requirement |
| `FR-AUTH-01` | Owner controls business settings and delegated operator; operator restricted to booking operations in assigned branches. | `BA-D-001` | 03, 19, 43, 46 | DD+DS |
| `FR-SUB-01` | Platform team may manually activate/deactivate basic tenant subscription state; automated recurring billing not required. | Discovery packaging; `BA-D-027/031` | 20 (partial), 85–92, 117–124 | DRAFT; lapse access decided, reactivation workflow OPEN |
| `FR-SUB-05` | During ordinary lapse, online guest may OTP-verify and view own existing booking/progress, and cancel it strictly before original start; **no rescheduling** or new booking. | `BA-D-009/010/016/023/027/031` | 117–120 | DRAFT; approved policy, QA pending |
| `FR-SUB-06` | Scoped owner/operator may manage/fulfill existing bookings and eligible staff-assisted cancellations; no rescheduling or creation of replacement slots during lapse. | `BA-D-001/008/015/023/027/031` | 121–124 | DRAFT; approved policy, QA pending |
| `FR-OTP-01` | Online confirmation needs valid email verification; failure/expiry must not create confirmed appointment. | `BA-D-014` | 04, 05 | DD+DS |
| `FR-ACCESS-01` | Each new guest online management session requires fresh OTP sent only to originally verified booking email, with booking-scoped limited access. | `BA-D-016` | 16, 19, 21–28 | DD+DS |
| `FR-DATA-01` | Require a nonempty simple display name on each **new** guest-online and in-branch booking; keep prior channel mobile/email/OTP requirements. No legal-name verification or account prerequisite. | `BA-D-028` | 93–95, 100 | DD+DS; DRAFT |
| `FR-DATA-02` | Display customer name to appropriately scoped booking staff only, without disclosing third-party names via guest progress, and without treating name as booking proof. | `BA-D-001/016/028` | 96–99 | DD+DS; DRAFT |
| `FR-PRIV-01` | Support booking/service-related necessary use of name/contact and appointments; no advertising campaign, booking-contact marketing list, or automatic marketing enrollment in MVP. | `BA-D-029`, `BR-PRIV-01…03` | 101–104, 108 | DD+DS; DRAFT |
| `FR-PRIV-02` | Restrict staff/guest personal booking views and lookups to own tenant, assigned branch and individually verified booking respectively; no cross-tenant marketing or operating access. | `BA-D-001/016/028/029` | 105–107 | DD+DS; DRAFT |
| `FR-RET-01` | Distinguish ordinary subscription expiry from deliberately requested permanent account closure. Neither event may silently erase unresolved confirmed appointments, and expiry alone must not start irreversible purge. | `BA-D-027/030`, `BR-RET-01/02` | 109–110 | DD+DS; DRAFT; closure workflow OPEN |
| `FR-RET-02` | Once valid closure and obligations-resolution preconditions are satisfied, apply approved finite retention and later deletion/de-identification of eligible records, subject to required retention exceptions. | `BA-D-030`, `BR-RET-03…05` | 111–113 | DD+DS; DRAFT; duration/start/legal exceptions OPEN |
| `FR-RET-03` | If part of finalized delivery, enable only eligible, appropriately authorized recovery/export during the permitted period without cross-tenant data disclosure. | `BA-D-001/029/030`, `BR-RET-06` | 114–115 | CONDITIONAL; delivery form/MVP feature NOT APPROVED |

**Not an active MVP requirement:** `FR-CUS-02` — in-branch guest self-service link/QR and independent progress/management — **DEFERRED by BA-D-015**, despite earlier historical wording in the Working Record.

## 5. Quality and transition requirements

| ID | Testable behavior / validation approach | Source | Status |
|---|---|---|---|
| `QR-SEC-01` | Negative tests prevent cross-tenant, unauthorized cross-branch, and guessed-booking read/write. | `BA-D-001/012/015/016` | MUST candidate; DRAFT |
| `QR-REL-01` | Expired/failed email verification never silently confirms a booking. | `BA-D-014` | MUST candidate; DRAFT |
| `QR-CONS-01` | Concurrent booking, changes, check-in, no-show and recovery end in one coherent nonoverlapping state. | `BA-D-006…010/019/020/021/022` | MUST candidate; DRAFT; grace boundary and schedule-policy approved |
| `QR-PRIV-01` | Progress avoids revealing other customer identities; history supports authorized correction; retention authority still TBD. | `BA-D-004/008/015` | MUST candidate; DRAFT |
| `QR-DATA-01` | Equal names are not unique person identifiers or access credentials; all customer information remains booking-/branch-/tenant-scoped and cannot be merged or disclosed by name matching. | `BA-D-001/012/016/028` | MUST candidate; DRAFT; `AC-BA5-96…99` |
| `QR-PRIV-02` | Booking-data use and scoped access remain purpose-limited even for normally expired tenants; public offers never imply direct marketing from reservation contacts. | `BA-D-027/029` | MUST candidate; DRAFT; `AC-BA5-103…108` |
| `TR-PRIV-01` | Before live personal-data processing, designate a privacy/legal owner and validate lawful processing notices, retention, data-rights requests and closure policy for served markets. | `BA-D-029`; applicable legal review OPEN | Transition MUST before launch; no fixed retention duration approved |
| `QR-RET-01` | Prevent premature erasure, indefinite default retention and unauthorized access to closed-tenant personal records; preserve tenant isolation during retention, exception and restoration handling. | `BA-D-001/027/029/030` | MUST candidate; DRAFT; `AC-BA5-109…115` |
| `QR-SUB-02` | Enforce lapse policy at final state transitions/races; no new/rescheduled booking, unauthorized access, or loss of original agreement. | `BA-D-016/020/027/031` | MUST candidate; DRAFT; `AC-BA5-119/123/124` |
| `TR-PRIV-02` | Before production, obtain accountable approval of jurisdiction-appropriate numeric retention periods/starts, required exceptions, backup handling, closure/rights procedures and notices. | `BA-D-030`, `BR-RET-03…08` | Transition MUST before launch; NOT READY; `AC-BA5-116` |
| `QR-TURN-01` | Booking wording and personal progress show **planned** start and verified latest recorded states, not guaranteed minute-starts, forced service durations, precise live wait times or other customers’ data. | `BA-D-004/005/026` | MUST candidate; DRAFT; `AC-BA5-83` |
| `QR-USAB-01` | Assisted booking/check-in/start/finish flows are feasible during busy shop operation; validate with real operator, no invented timing threshold. | Founder operational estimate | MUST candidate; unvalidated in pilot |
| `TR-PIL-01` | Obtain consenting pilot, staffed workflow, catalog, hours, grace period, and false-no-show correction process before launch. | Discovery/pilot risks | Transition MUST before pilot |
| `TR-PIL-02` | Demonstrate adequate outgoing email delivery and failure behavior before live online bookings. | `BA-D-014/016` | Transition MUST before online go-live |

## 6. No-Show boundary — APPROVED policy, DRAFT requirements

**`BA-D-019` APPROVED:** one owner-controlled grace period per tenant across branches, based on each appointment's scheduled start and independent of booking channel.

**`BA-D-020` APPROVED — closes `BA05-Q03-BOUNDARY`:** an authorized operator check-in recorded **on or before** the exact deadline, including the deadline itself, is timely. Automatic No-Show is eligible **strictly after** the deadline **only** if the latest committed booking state is still unarrived and unstarted. An already checked-in, in-service or completed appointment cannot expire. No double active disposition is valid: concurrent actions must be reconciled against the authoritative state. After a No-Show is already committed, do not silently overwrite it; use the approved error-recovery path `BA-D-008` with a reason and no customer displacement.

**Rules:** `BR-NS-07/08` continue unchanged; `BR-NS-09` is now **APPROVED**; `BR-NS-10` captures the conflict/no-overwrite safeguard. **Draft requirements:** `FR-NS-01`, `FR-OPS-02`, `QR-CONS-01`. **Decision-backed but unexecuted acceptance:** `AC-BA5-50…52`. Their authoritative revised wording is in Working Record **v2.2 §28**. The design team must select a correct transaction/scheduling mechanism without inventing policy; recorded presence is not equivalent to inferred physical presence.

**Important:** this closes the *policy* ambiguity. It does not prove that the system works, or authorize the complete Requirements Baseline.

## 7. OPEN decisions & explicit baseline blockers

| ID | Missing decision | Why it matters | Owner / recommended resolution | Gate |
|---|---|---|---|---|
| `BA05-Q02-START` | **CLOSED for start grid:** method G=15 and quarter-hour clock anchor APPROVED (`BA-D-024/025/032`). **REVIEW** actual cross-midnight/timezone support. **NO AUTHORIZATION** for extra buffer. | Supported branch opening-time and full-service fit | Operator + System Design + QA; founder for any new business exception | Do not invent off-grid staff override, mandatory gap or extended hours |
| `BA05-Q04` | **CLOSED**: strict ban on ordinary staff/owner cancellation/rescheduling at or after booked start. Existing No-Show and progress paths remain distinct; Choice A deferred. | Preserve booking/state integrity without creating override loopholes. | `BA-D-023` / Working Record v2.5 §31 | `AC-BA5-63…68` drafted, not executed |
| `BA05-Q05-SCHEDULE` | **CLOSED**: owner edits blocked when they conflict with active confirmed bookings; explicit resolution required. | Booking integrity preserved; no automatic displacement. | `BA-D-021` / Working Record v2.3 §29 | `AC-BA5-44/53…56` draft, not executed |
| `BA05-Q05-PRICE` | **CLOSED**: confirmed bookings keep agreed price/currency and service duration when catalog changes; new bookings use updated terms. | Protect original customer agreement; no silent repricing. | `BA-D-022` / Working Record v2.4 §30 | Draft `AC-BA5-57…62`; confirm any service-change/reschedule exception separately |
| `BA05-Q05-DATA` | **Display name and booking-only purpose CLOSED** (`BA-D-028/029`); **finite controlled-retention policy direction CLOSED** (`BA-D-030`). **OPEN:** concrete lawful retention periods/triggers, account closure/export delivery, backup deletion, requests/corrections, authorized privacy/legal signoff. | Avoid indefinite or premature retention/erasure and unsupported legal claims. | Founder + privacy/legal owner; System Design for verified implementation. | Critical before live personal data processing |
| `BA05-Q05-COMMERCIAL` | **CORE + in-lapse guest/staff view, eligible cancel and NO reschedule CLOSED via BA-D-027/031.** Still OPEN: exact renewal authority/procedure, storefront exposure, post-obligation access, independent emergency security suspension | Protects reservations without creating new commitments during lapse | Founder/product + security/privacy owner | Narrow operational review only; see latest §25 |
| `BA-PILOT-01` | Which of the interested shops will consent to a live pilot? | Validate practical check-in, self-booking and fairness | Founder; recruit shop and nominate operator | Before pilot launch, not necessarily BA baseline |

**CLOSED:** `BA05-Q03-BOUNDARY` via `BA-D-020`, `BA05-Q05-SCHEDULE` via `BA-D-021`, and `BA05-Q05-PRICE` (later catalog edit) via `BA-D-022`. Associated acceptance examples `AC-BA5-44`, `50…56` remain reviewable, not executed.

**Other configurable but unspecified values:** no invented grace duration or allowed range, OTP attempt/time parameters, performance SLAs or subscription price. For scope and operational review, specify what is needed; for detailed security parameters, System Design can propose values subject to security/test validation.

## 8. Acceptance catalog and traceability integrity

- The authoritative acceptance catalog is in `Barber_System_Business_Analysis_v2.13.md`: `AC-BA5-01…124`. **They are written scenarios only**, never passed tests. `AC-BA5-44` is revised under approved schedule-change policy `BA-D-021`; `AC-BA5-50…52` now reflect approved boundary policy under `BA-D-020` (see v2.2 §28).
- Traceability chain: `Evidence (E-PD/E-BA)` → `Need (BN/BQR)` → `Approved decision (BA-D)` → `Business rule (BR)` → `Candidate functional/quality/transition requirement (FR/QR/TR)` → `Acceptance scenario (AC)` → (later) `System Design / QA test`.
- Changes to accepted booking terms must consider `BA-D-017/022`, `BR-PRICE-01…04`, `FR-AGR-01`, `FR-CAT-01`, `FR-BKG-01` and `AC-BA5-57…62`. Changes to schedule policy must consider `BA-D-018/021`, `BR-AVL-01…08`, `FR-AVL-01…04`, `FR-SCH-01`, `QR-CONS-01`, and `AC-BA5-37…44/53…56`. Changes to No-Show policy must consider at minimum `BA-D-019/020`, `BR-NS-07…10`, `FR-NS-01`, `FR-OPS-02`, `QR-CONS-01`, `AC-BA5-45…52`. Changes to in-branch self-service must explicitly reconsider `BA-D-015` rather than silently reviving old wording.
- Check that each MUST requirement has a decision/need and acceptance approach; negative tests are mandatory for tenant isolation and booking conflicts. Acceptance conditions containing `TBD` or unapproved policy cannot be marked passed.

## 9. Baseline review and signoff gate

| Review gate | Status | Owner / outcome required |
|---|---|---|
| Founder accepts core MVP scope and approved policy set | **PARTIALLY READY** | Founder approves complete revised requirement wording and remaining material policy decisions |
| Requirements consistent, unambiguous, traceable | **REVIEW IN PROGRESS** | BA checks conflicts/duplicates, checks the newly decision-backed schedule policy affecting AC-44/53…56; AC-50…52 are decision-backed draft scenarios requiring later verification |
| Operational walkthrough with prospective owner/operator | **NOT YET DONE** | Confirm check-in, booking and recovery are usable |
| Tenant boundary, concurrency and guest security acceptance defined | **DRAFTED; NOT EXECUTED** | System Design/QA later propose implementation and verification |
| Pilot participation and email feasibility | **OPEN** | Founder verifies before pilot, not represented as completed |
| Explicit requirements baseline authorization | **ON HOLD** | Founder signs off a versioned baseline after blockers classified/resolved |

**Current gate: HOLD formal baseline approval; CONTINUE targeted BA review.** Preparing a review candidate is complete. No permission for code, architecture choices or production is implied. Once the remaining policy blockers are resolved, the approved baseline becomes an input to `BA-06` and subsequent System Design handoff.

## 10. Change log

- **v0.2 / 2026-12-01:** Accepted `BA-D-020` for exact grace deadline and concurrency-safe disposition; closed `BA05-Q03-BOUNDARY`, updated `BR-NS-09/10`, `FR-OPS-02`, `QR-CONS-01`, `AC-BA5-50…52` references and retained all other blockers. Baseline remains **NOT APPROVED**.
- **v0.1 / 2026-12-01:** Built a reviewable requirements candidate from v2.0 and founder BA-05.5 decision. Preserved every major approved booking policy and explicit MVP exclusion; formalized business-wide No-Show grace (`BA-D-019`), added test references `AC-BA5-45…52`, isolated exact deadline decision as PROPOSED, and recorded blockers/owners/gates instead of inventing policy or claiming signoff.


## 11. Schedule policy decision delta — APPROVED policy, draft requirements

`E-BA-021` → `BA-D-021` → `BR-AVL-07/08` → draft `FR-AVL-04` plus `QR-CONS-01` → authoritative revised `AC-BA5-44` and new `AC-BA5-53…56` (Working Record v2.3 §29). A conflicting owner change to branch hours, individual barber hours or unavailability **fails without side effects** while committed appointment intervals are affected. Owner must separately resolve existing bookings before a new attempt; no silent cancellation, shift or reassignment. Valid no-conflict changes proceed subject to permissions and consistency safeguards.

This closes only the schedule-change **business policy**. It did **not**, at Candidate v0.3, decide customer price snapshots, post-start exceptions, booking slot increments, subscription-expiry handling or data retention. **Price snapshots are now closed in v0.4 by `BA-D-022`; the remaining issues are still open.** QA outcomes and MVP pilot acceptability remain unverified; the Baseline is **NOT APPROVED**.

## 12. Change log — Candidate v0.3

- **2026-12-01:** Reflected explicit founder approval of BA-05.7 option A (`BA-D-021`). Closed `BA05-Q05-SCHEDULE`, linked `FR-AVL-04`, revised test 44 and added tests 53–56, updated review source to BA v2.3 and preserved other baseline blockers. **No signoff granted.**


## 13. BA-05.8 decision delta — CONFIRMED APPOINTMENT TERMS

**`BA-D-022` — APPROVED POLICY (2026-12-01):** A confirmed reservation retains the service price/currency and standard duration agreed at confirmation, regardless of subsequent owner edits to the public catalog; revised catalog terms apply to new bookings. Same rules for online and branch-assisted reservations and standalone composite services. Editing or unpublishing a catalog entry does not silently cancel, reprice, move, or alter a previously confirmed appointment. No mandatory online payment or payment guarantee is implied.

**New traceability:** `E-BA-022` → `BN-02` / `BQR-01`, `BN-01` → `BA-D-022` → `BR-PRICE-01…04` → candidate `FR-AGR-01` plus refinements to `FR-BKG-01`, `QR-CONS-01` → `AC-BA5-57…62` (**not executed**). Working Record v2.4 §30 is authoritative. Any pricing rule for customer **service substitution**, and exceptional owner-initiated post-start booking edits, requires independent review; it is not silently authorized by this decision.

**Gate update:** `BA05-Q05-PRICE` **CLOSED** for catalog edits. `BA05-Q04`, `BA05-Q02-START`, `BA05-Q05-COMMERCIAL`, and `BA05-Q05-DATA` remain **OPEN** as described in §7. Pilot participation, operational acceptance and email delivery remain unverified. **Candidate v0.4 is NOT BASELINED and NOT APPROVED**; no implementation signoff.

## 14. Change log — Candidate v0.4

- **2026-12-01:** Recorded founder approval `BA-D-022`, updated confirmed-appointment terms, linked draft requirement `FR-AGR-01`, refined guest confirmation guard and added test references `57…62`; closed the catalog-edit price blocker while preserving every remaining blocker and MVP deferral. Full source is Working Record v2.4.

## 15. BA-05.9 decision delta — STRICT POST-START POLICY

**Decision:** `E-BA-023` → **APPROVED** `BA-D-023` → `BR-POST-01…04` → draft `FR-POST-01` and `QR-CHG-01` → `AC-BA5-63…68` (**specified but not executed**). Policy cutoff is the **original scheduled booking start**. At or after that instant, **owner and branch operator cannot use ordinary cancellation or rescheduling**, even if service has not begun. Before start, existing actor/channel rules still apply.

**Exception boundaries retained:** after scheduled start, authorized staff may still register timely check-in during the previously approved grace window, update service progress, and use the expressly limited false-No-Show recovery flow after a real error (including reason and non-displacement). Auto-No-Show retains its previously approved late deadline and consistency rules. These paths are not ordinary edit/cancel privileges, and do not create a broad owner override. No customer self-service after start.

**Extensibility requirement:** separate role authority, lifecycle state and change-policy eligibility in future solution design; record future policy changes with impact to rules, data/history and acceptance. **Do not build Choice A, generic permission configuration, arbitrary state override, or complex rule engine as part of MVP.** If pilot exposes a need to handle a checked-in customer leaving before service, obtain a distinct business policy instead of silently altering a committed appointment.

**Readiness change:** `BA05-Q04` is **CLOSED for ordinary post-start cancel/reschedule**. Remaining policy owners and open blockers: `BA05-Q02-START`, `BA05-Q05-COMMERCIAL`, `BA05-Q05-DATA`, plus operational reviewer/pilot confirmation and email-delivery validation. **Candidate v0.5 remains NOT APPROVED / NOT BASELINED.** Source of truth is Working Record **v2.5 §31**.

## 16. Change log — Candidate v0.5

- **2026-12-01:** Reflected founder approval of strict post-start Option B (`BA-D-023`) and bounded future evolvability intent. Reconciled the open-decision matrix, preserved all previous commitments and explicit MVP deferrals, updated acceptance references to `01…68`; formal requirements baseline signoff remains **ON HOLD** until remaining material policy/data decisions and review.


## 17. BA-05.10 decision delta — FIXED START TIMES, NOT FIXED SERVICE LENGTH

**Approved founder choice:** `E-BA-024` → **`BA-D-024`**, selecting **Fixed Start Intervals** for the MVP. The fixed grid governs **start instants** only; it must never truncate a service duration, create barber double bookings or ignore branch/barber absence. This applies across online booking, authorized operator-assisted booking and eligible rescheduling. Named-barber selection and Any Barber + Fair Rotation retain their previous eligibility and authorization rules. A confirmed booking retains the agreed duration and price under `BA-D-022`.

**Provisional method review:** 5/10/15/30-minute comparison is presented in Working Record v2.6 §32.3. **15-minute starts are a recommended candidate, not an approved setting**. Grid anchoring with irregular barber hours, treatment of cross-midnight periods when applicable and any service/break buffer remain pending scoped confirmation. No approved extra buffer or generalized off-grid operator override exists.

**Traceability update:** `E-BA-024` → `BN-01/04/05`, `BQR-01…03` → `BA-D-024` → `BR-SLOT-01…05` → draft `FR-SLOT-01…03`, plus existing `FR-SCH-01`, `FR-BKG-03/04`, `FR-AVL-02`, `FR-AGR-01`, `QR-CONS-01` → **`AC-BA5-69…76`** in Working Record v2.6 §32.4. **All 76 acceptance scenarios are authored examples, not executed tests.**

**Review status:** `BA05-Q02-START` is **CLOSED only for method selection; OPEN for numerical increment, applicable anchoring/overnight behavior and buffer policy**. `BA05-Q05-COMMERCIAL`, `BA05-Q05-DATA` remain open, alongside pilot/operator validation and transactional-email feasibility. **Baseline v0.6 remains NOT APPROVED / NOT BASELINED**. No subsequent design or code authority is implied.

## 18. Change log — Candidate v0.6

- **2026-12-12:** Recorded founder approval for BA-05.10 Choice A (`BA-D-024`), added three draft slot requirements and eight unexecuted acceptance scenarios (69…76), changed slot-method status to partial close and retained numerical/granularity and cross-midnight/buffer caveats. Existing scope exclusions, including separate walk-in access link/QR, no barber login requirement and the strict post-start rule, remain unchanged. Baseline approval gate **ON HOLD** pending material decisions and review.


## 19. Historical v0.7 snapshot — 15-minute increment approved; customer-turn clarification was OPEN (NOW CLOSED by §20)

**Historical snapshot before `BA-D-026` (superseded by §20):** Founder authority / evidence: `E-BA-025` → **`BA-D-025` APPROVED** numeric start-time increment of **15 minutes** for initial MVP/pilot configuration. `E-BA-026` explicitly says barber work should not be bound to a rigid minute-by-minute start/end, and **turn/order should matter more than time**, while still retaining useful time indications. The latter is **founder intent with OPEN operational semantics**, **not** a silent approval to replace previously agreed appointment reservations with a queueing product. Details/alternatives are in Working Record **v2.7 §33**.

### 19.1 Authoritative status overlay — supersedes stale historical OPEN descriptions

| Item | v0.7 status | Required follow-up |
|---|---|---|
| `BA05-Q02-START` numeric increment | **CLOSED for initial G=15 minutes** (`BA-D-025`) | Revise after first pilot if evidence supports it; decide grid anchor, overnight handling if needed and buffer explicitly. |
| `BA05-Q06-TURN-PRIORITY` | **OPEN — NEW MATERIAL BLOCKER (`CR-BA-001`)** | Founder clarifies whether bookers receive a reserved future start/interval (with real-world delays and service order) or a place in a customer-turn sequence with an indicative attendance time. |
| `FR-SLOT-01…03`, `FR-BKG-03`, `FR-NS-01`, `FR-POST-01` | **DRAFT / BUSINESS CONTRACT AT RISK OF CHANGE** | If turn-first is approved, rederive eligibility, deadlines, double-commitment rules, and customer promise; do not silently assert the old fixed-reservation model. |
| `AC-BA5-69…76` | **DRAFT**, now using 15-minute *candidate-start* fixture | Tests reflect current reserved-interval model; revisit after priority-model decision, **not** proof of a functioning queue. |
| `BA05-Q05-COMMERCIAL`, `BA05-Q05-DATA` | **OPEN** | Confirm manual subscription expiry/active booking continuity and minimal customer data/retention authority. |
| Signoff | **ON HOLD** | No BA-06 handoff or implementation signoff yet. |

**Preserved constraints unless explicitly changed later:** one source of truth for customer/staff-assisted bookings; no separate untracked walk-in lane; no barber mandatory login; approved service/price/duration disclosure; owner/operator permissions; no overlapping incompatible booking commitments under the current reserved-interval model; no automatic moving of confirmed bookings; verified online email access; strict privacy; no fabricated exact ETA. A full queue/ticketing engine is **not currently approved** and was originally deferred in Discovery; founder may choose to reopen this consciously without adopting unnecessary additional features.

### 19.2 Candidate wording / verification not yet authorized as final

- **Updated candidate `BR-SLOT-06`:** `G=15 minutes` for initial offered-start markers, but not a mandated service length or exact actual-service-start promise; service-length and no-overlap safeguards currently remain as in `BA-D-024` until business model clarification.
- **Candidate priority requirement `FR-PRIO-01`:** **HOLD — NOT AUTHORIZED IN MVP**. Only if turn-first semantics are explicitly selected, define customer order/priority and how late arrival, named barber and online-vs-in-branch booking interact without displacing confirmed customers.
- **Discussion probes:** service overrun, walk-in arriving near online booking, delayed customer before their service turn, named-versus-any barber. These four probes are *not added to approved or counted acceptance scenarios*; the count stays **76 written, zero executed**.

### 19.3 Change log — Candidate v0.7

- **2026-12-12:** Updated primary record to BA v2.7; recorded numerical 15-minute approval (`BA-D-025`) and founder's stronger customer-turn emphasis (`E-BA-026`). Created CR-BA-001 and the new highest-priority baseline blocker. Reclassified earlier '15-minute not approved' statements as historical. Kept draft requirement and acceptance status, other business/data blockers and pilot assumptions transparent. No automatic reversion of previous decisions; no replacement queue design presumed.


## 20. Candidate v0.8 — BA-05.12 booking semantics APPROVED; baseline review continues

**Authoritative update over historical §§1–19 and dated v0.7 OPEN descriptions:** The founder has now decided **Option A**. `E-BA-027 / BA-D-026` closes `CR-BA-001 / BA05-Q06-TURN-PRIORITY` (historically OPEN in §19). `BA-D-024/025` fixed offered starts at **G=15 minutes** are retained. Planned start and reserved standard service duration protect calendar capacity; an actual service end is **not** a mandatory cutoff. Turn/order applies to handling ordinary overrun and waiting customers, **not** to a new ticketing or queue engine. The **scheduled start remains the reference for grace / No-Show and ordinary after-start change restrictions**. No automatic cascading or exact ETA. Full decision/rules/acceptance wording in Working Record **v2.8 §34**.

### 20.1 Decision and baseline status reconciliation

| ID | Updated status | Scope / evidence |
|---|---|---|
| `BA-D-026`, `CR-BA-001`, `BA05-Q06-TURN-PRIORITY` | **APPROVED / CLOSED** | Founder selected scheduled booking with turn-aware execution; previously open v0.7 contrast now resolved; no independent queue added. |
| `BR-TURN-01…06` | **APPROVED policy or explicitly noted derived guardrail** | Preserves planned time, full-duration booking eligibility, real-world service overruns, ordinary cutoffs and no precise ETA. See Working Record §34.1. |
| `FR-TURN-01/02`, `QR-TURN-01` | **DRAFT requirements; decision-backed** | Preserve separation of scheduled/actual time, allowed check-in during waiting and truthful customer presentation. |
| `AC-BA5-77…84` | **8 NEW WRITTEN SCENARIOS, none executed** | Overrun, no forced service finish, overlap prevention, on-time check-in, walk-in non-displacement, post-start cutoff, personal progress and No-Show protection. |
| `AC-BA5-01…76` | **Retained for final consistency review; none executed** | Especially `AC-BA5-69…76` still test planned reserved intervals and do not imply a hard actual finish. |
| `BA05-Q02-START` | **PARTIAL CLOSE** | G=15 approved. Calendar alignment/grid anchor, overnight shifts if used, and any optional buffer remain explicitly OPEN. |
| `BA05-Q05-COMMERCIAL` | **OPEN / MATERIAL** | Expired manual tenant subscription: public booking, assisted booking, customer access, existing confirmed commitments, owner/platform access and reactivation. |
| `BA05-Q05-DATA` | **PARTIAL / MATERIAL OPEN** | Minimum display name CLOSED by BA-D-028, and channel contacts by BA-D-013/014; purpose/permissions, retention/deletion owner/rules, correction audit and tenant closure OPEN. |
| Baseline approval | **NOT APPROVED** | 84 draft written acceptance scenarios, **zero executed**; signoff after remaining business policy and requirement review. |

### 20.2 Change-impact / operational correctness checks

- `FR-SCH-01`, `FR-SLOT-01…03`, `FR-BKG-03`: *at confirmation* evaluate scheduled planned reservation vs the existing protected calendar, not how quickly the barber might actually cut. **No double booking** or staff override from the turn wording.
- `FR-OPS-01…04`, `FR-NS-01`, `FR-CUS-01`, `FR-CUS-03`: staff-recorded arrival is separate from in-service, can occur while prior service is running late; grace and post-start restrictions remain tied to the *original confirmed scheduled start*, unless a future approved business decision revises that policy.
- `QR-CONS-01`, `QR-TURN-01`, `QR-PRIV-01`: defend concurrent updates, avoid false No-Show for checked-in booking, avoid invented ETA and exposing other customers' identities.
- `BA-D-021/022/023`: no unilateral owner schedule invalidation; no changed price/duration for already confirmed catalog agreements; no ordinary post-start cancellation/reschedule exception even where a customer is waiting. The last item is a **pilot friction risk** to measure, not a hidden approved exception.

### 20.3 Material next gate — proposed subscription-expiry policy (NOT YET APPROVED)

**Business decision required:** When an owner-managed manual subscription reaches its expiry/inactive state, compare **(A) protect existing commitments and suspend creation of new bookings** while keeping limited authorized access needed to fulfill/check-in/complete and resolve those commitments; versus **(B) immediately shut off all booking activity**, which can leave already-confirmed customers stranded. Whether historical owner data remains accessible, and exact reactivation/retention scope, must be specified before signoff. Neither approach has been automatically approved by selecting Option A for appointment scheduling; they are unrelated decisions.

**Parallel data/privacy review (OPEN):** verified online email and required contact phone per prior decisions; assisted email optional; minimum customer display name is not yet authorized; retain only what operations require with tenant/branch access checks; retention windows/deletion/closure and audit evidence must be agreed explicitly before production. Do not claim GDPR/Egyptian-law compliance solely from a draft policy or invent retention durations. System Design may propose implementation mechanics once business authority and risk ownership are clear.

### Change log — Candidate v0.8

- **2026-12-12:** Updated main BA source to v2.8; approved `BA-D-026`, resolved `CR-BA-001`, revised candidate `FR-BKG-03`, `FR-SCH-01`, `FR-SLOT-01`, added `FR-TURN-01/02`, `QR-TURN-01` and references to eight new draft scenarios `AC-BA5-77…84`. Corrected stale top-level statements on numeric 15-minute approval and scenario catalog. Retained explicit commercial/privacy, minor grid, pilot and signoff blockers; baseline NOT APPROVED, no code/system architecture committed.


## 21. Candidate v0.9 — BA-05.13 ordinary subscription expiry protection APPROVED; baseline review ongoing

### 21.1 Decision and scope delta

**Founder decision:** `E-BA-028 / BA-D-027` = **Option A**, ordinary subscription expiry: stop all *new* confirmed reservations online and in-branch while preserving previously confirmed bookings and the minimum authorized operations to check in, perform, complete, apply existing No-Show rules and safely correct errors for those commitments. Subscription expiration **does not itself delete data**. No subscription billing or collection engine required. This does **not** define handling of emergency security suspensions or indefinite data retention. This policy aligns with the previously approved manual subscription concept and owner/operator branch scoping.

**Customer-facing promise:** a booking already confirmed before a normal expiry is not silently voided because the business failed to renew. Conversely a customer should never receive a positive new-booking confirmation while that tenant is commercially expired, even after a previously loaded slot page or late OTP verification.

**Still OPEN for business confirmation:** whether self-cancel of an existing online appointment stays available during lapse and whether rescheduling, which could consume a new slot, must be blocked; whether storefront and existing booking read/progress are available to guests while expired; operator access limits after all commitments complete; exact manual reactivation controls; data retention/deletion, incident and tenant closure. Do not infer these from the general phrase “limited access”.

### 21.2 Requirement deltas — DRAFT; mandatory behavioral intent to review

| ID | Description | Evidence / Rules | Acceptance (written only) | Maturity |
|---|---|---|---|---|
| `FR-SUB-01` | Manual platform subscription activation, lapse and authorized reactivation; no integrated billing. | Discovery + `BA-D-027` | `AC-BA5-20/91` | Existing draft refined |
| `FR-SUB-02` | With ordinary expired tenant, prohibit new online and operator-assisted confirmations including stale slot/OTP and concurrent expiry. | `BA-D-027`, `BR-SUB-01/06` | `AC-BA5-85/86/92` | New decision-backed draft |
| `FR-SUB-03` | Keep existing confirmed bookings and limited authorized scoped fulfillment operations after lapse without changing prior agreed service price/duration. | `BA-D-001/008/019/020/022/027`; `BR-SUB-02/03` | `AC-BA5-87…89` | New decision-backed draft |
| `FR-SUB-04` | Authorized manual renewal permits new valid confirmations without resurrecting expired/past reservations or changing original commitments. | `BR-SUB-05/07`; `BA-D-027` | `AC-BA5-91` | New derived draft; procedure OPEN |
| `QR-SUB-01` | Ordinary commercial lapse is non-destructive; access remains correctly scoped and expiry/confirmation races cannot create illegal booking states. | `BA-D-027`, `BR-SUB-02…06` | `AC-BA5-90/92` | New derived quality candidate |

Related existing requirements to re-check at baseline: `FR-BKG-01/02/03`, `FR-CUS-01`, `FR-ACCESS-01`, `FR-OPS-01…04`, `FR-NS-01`, `QR-CONS-01`, `QR-SEC-01`, `QR-PRIV-01`. A cross-reference to those requirements **does not approve** new guest privileges during expiry. Detailed rules `BR-SUB-01…07` and complete acceptance wording are in Working Record **v2.9 §35**.

### 21.3 Acceptance catalog delta and verification gate

**New scenarios:** `AC-BA5-85…92` cover online block, branch-assisted block, preservation of agreed earlier booking, completion/check-in while inactive, safe No-Show handling, non-deletion and isolation, authorized reactivation, expiry/OTP race. The canonical master catalog is **Working Record v2.9 §35**. Total is **92 written scenarios**, **none executed**; these do not certify a working system.

**Trace:** `E-BA-028` → `BA-D-027` → `BR-SUB-01…07` → `FR-SUB-01…04`, `QR-SUB-01`, existing booking/attendance controls → `AC-BA5-85…92` → future System Design and QA. No user accounts, customer-payment gateway, SMS or separate in-branch link/QR added.

| BA-05 closeout item | Status | Required outcome |
|---|---|---|
| Ordinary subscription-expiry core | **APPROVED `BA-D-027`** | Stop new bookings; preserve and fulfill earlier bookings; expiry alone does not delete records. |
| Expired-tenant remaining guest/owner privileges | **OPEN** | Explicit policy for existing customer cancel/reschedule and read/progress during lapse; owner/operator view after obligations complete; reactivation details. |
| `BA05-Q05-DATA` | **OPEN / material** | Minimum name + channel-specific contact already decided, privacy purpose/scope, retention/deletion/closure authority, access/correction audit and legal review. |
| `BA05-Q02-START` | **PARTIAL** | G=15 and fixed starts approved; grid wall-clock/branch anchor, overnight scope and optional buffers still need coherent documentation. |
| Actual owner/operator trial, transactional email delivery | **NOT VALIDATED** | Operational validation/pilot readiness distinct from policy approval. |
| Formal Requirements Baseline authorization | **HOLD — NOT APPROVED** | Founder signoff on versioned complete requirement set and documented residual risks; then BA-06 handoff. |

### Change log — Candidate v0.9

- **2026-12-13:** Updated companion to v2.9, incorporated `E-BA-028 / BA-D-027`, added draft `FR-SUB-02…04` and `QR-SUB-01`, eight **unexecuted** acceptance scenarios `AC-BA5-85…92`; marked normal-expiry core **CLOSED**, deliberately left guest access, privacy/retention and minor slot-specific rules OPEN. No coding, System Design implementation or formal baseline signoff granted.


## 22. BA-05.14 — Minimum Guest Display Name: Approved Business Rule / Draft Requirements (2026-12-13)

**Founder decision:** `E-BA-029 / BA-D-028` — **Option A** approved: a simple **nonempty customer display name is mandatory for every NEW online and branch-assisted booking**. First name or otherwise recognizable informal name is acceptable; neither legal full name nor ID card, birth date or account registration is a new requirement. Name is **not** a unique person ID and is not a guest authorization method.

**Continuing rules:** mobile is mandatory in both channels; online guest email plus verification remains mandatory before confirmation; in-branch email remains optional; new online management sessions require fresh email OTP; in-branch guest personal management links/QR remain deferred; staff operator visibility remains restricted by branch. A name cannot replace any of these conditions. Older confirmed appointments must not be invalidated retroactively.

| Rule | Candidate requirements | Acceptance scenarios | Status |
|---|---|---|---|
| `BR-DATA-01/02` — require simple display name while preserving channel contacts and OTP | `FR-DATA-01`, existing `FR-BKG-01/02`, `FR-OTP-01` | `AC-BA5-93…96` | Business decision approved; requirements DRAFT |
| `BR-DATA-03/04` — not unique identity, protect visibility by branch/tenant and booking | `FR-DATA-02`, `QR-DATA-01`, existing `QR-SEC-01/QR-PRIV-01` | `AC-BA5-96…99` | Security/privacy derived safeguards; DRAFT |
| `BR-DATA-05/06` — no added compulsory ID/CRM/account, protect earlier appointments | Existing `FR-SUB-03`, `QR-SUB-01` | `AC-BA5-95/100` | Scope decision/consistency; retained data policy OPEN |

**Authoritative full wording:** Business Analysis Working Record **v2.10 §36**, including `BR-DATA-01…06`, proposed `FR-DATA-01/02`, `QR-DATA-01` and acceptance cases `AC-BA5-93…100`. **Total acceptance catalog: 100 written testable scenarios, zero executed.** These are future QA acceptance specifications, not test results.

### 22.1 Consolidated focused closeout — no hidden approvals

| Remaining decision | Status / boundary |
|---|---|
| Customer minimum display name | **CLOSED** `BA-D-028`. |
| `BA05-Q05-DATA` permitted purpose, visibility, corrections, retention/deletion/closure and privacy ownership | **OPEN**, independent of name requirement; do not invent years, customer marketing use, advertising consent, legal compliance or deletion workflow. |
| `BA05-Q05-COMMERCIAL-DETAILS` ordinary expired-tenant guest self-cancel/reschedule and limited visibility | **OPEN**, core suspension of NEW bookings and protection of existing confirmations already APPROVED `BA-D-027`. |
| `BA05-Q02-START` grid anchor/overnight/buffer | **PARTIAL**; fixed 15-minute starts APPROVED, finer rules still for bounded validation. |
| Full baseline signoff / handoff | **HOLD** until review and founder approval; real pilot, outgoing email feasibility and code/QA execution not yet claimed. |

### Change log — Candidate v0.10

- **2026-12-13:** Synchronized with Business Analysis v2.10 and founder `BA-D-028`; updated active requirements register with `FR-DATA-01/02`, `QR-DATA-01`; added traceability and eight future acceptance scenarios `AC-BA5-93…100` (100 written, **0 executed**). Clarified minimum name closed, but privacy/retention still requires a separate agreement, and baseline remains NOT APPROVED.


## 23. BA-05.15 — Booking-Only Personal Data Purpose: Approved Policy / Draft Requirements (2026-12-13)

**Founder authority:** `E-BA-030 / BA-D-029` — **Option A APPROVED:** use guest display name, mobile, email (where required/provided) and booking details for normal booking/service operations and necessary booking-related communications. **Do not reuse reservation contact details for unsolicited or contact-based marketing campaigns, marketing customer lists, CRM outreach, loyalty targeting or promotional mass messaging in the MVP.** The appointment itself is not a marketing sign-up. Do not impose a marketing opt-in as a condition of booking.

**Unchanged product features:** The public branded storefront can still list services, prices, pictures and general offers; online booking OTP, secure guest re-access, assisted in-branch reservations, branch-scoped operator access and own-business owner access continue under their existing approved conditions. No paid SMS, CRM, generic campaign system, marketing consent center or bulk customer outreach is now approved. Whether separate lawful consent or another basis would be appropriate for future direct marketing is **future scope subject to legal review**.

### 23.1 Traceable decision delta and candidate requirements

| Trace | Business/requirement boundary | Acceptance examples | Status |
|---|---|---|---|
| `BA-D-029`, `BR-PRIV-01…03` | `FR-PRIV-01`: customer data is for booking-related activity/necessary communications, not direct marketing; booking needs no unrelated marketing opt-in. | `AC-BA5-101…104` | Business purpose **APPROVED**, requirement **DRAFT** |
| `BA-D-001/016/028/029`, `BR-PRIV-04/05` | `FR-PRIV-02`: own-tenant owner, assigned-branch operator, OTP-verified individual online guest; no other person's data. | `AC-BA5-105…107` | Existing roles **APPROVED**, detailed test requirement **DRAFT** |
| `BA-D-027/029`, `BR-PRIV-06/07` | `QR-PRIV-02`: no marketing reuse on lapse, no direct marketing implied by public offers. | `AC-BA5-103/108` | Purpose **APPROVED**, implementation/verification **DRAFT** |
| `BR-PRIV-08`, `TR-PRIV-01` | Privacy/legal owner, notices, applicable retention/closure/data requests still need named review and signoff before live processing. | **No pass claims until reviewed** | **OPEN material gate**, not an approved data-retention policy |

**Scenario source of truth:** Working Record **v2.11 §37.4** defines `AC-BA5-101…108`; complete continuous register is `AC-BA5-01…108`: **108 written specifications, none executed**.

### 23.2 Remaining issues and explicit non-approvals

| Gate | Current state | Correct next step |
|---|---|---|
| Minimum customer data and legitimate data purpose | **CLOSED for stated policy** (`BA-D-013/014/028/029`) | Preserve limits in design and future QA. |
| `BA05-Q05-DATA-RETENTION` (formal tenant closure, retention timing, data deletion/anonymization, portability, corrections, access/audit and regulatory obligations) | **OPEN / MATERIAL** | Founder chooses high-level lifecycle; privacy/legal owner validates applicable obligations and numeric windows; avoid made-up durations. |
| `BA05-Q05-COMMERCIAL-DETAILS` (cancel/reschedule/read for old bookings during ordinary lapse, after obligations finish) | **OPEN / MATERIAL** | Founder approves coherent guest/owner/operator policy. |
| `BA05-Q02-START` (15-minute grid anchor, overnight overlap, optional buffers) | **PARTIAL** | Proportionate final booking-grid validation before signoff. |
| Pilot/operator review, mail delivery and Requirements Baseline approval | **NOT COMPLETED** | Review with prospective pilot, verify mail feasibility, and obtain explicit founder baseline signoff. |

**Status:** Candidate v0.11 remains **NOT BASELINED / NOT APPROVED**. No implementation, design choices, specific retention numbers, or legal-conformity statements are authorized by this privacy decision. This is the approved BA policy boundary and an engineering/QA input, not a built feature.

### Change log — Candidate v0.11

- **2026-12-13:** Incorporated `E-BA-030 / BA-D-029`; data purpose = booking/related necessary communication only; marketing via booking contacts deferred. Added draft `FR-PRIV-01/02`, `QR-PRIV-02`, transition gate `TR-PRIV-01`, explicit `BR-PRIV-01…08` trace, and eight future acceptance cases `AC-BA5-101…108`; updated active requirement tables. Confirmed 108 unexecuted scenarios; purpose is closed, retention and commercial/slot details remain open; baseline not approved.


## 24. BA-05.16 — Formal Tenant Closure: Controlled Retention & Deletion (2026-12-13)

**Founder authorization:** `E-BA-031 / BA-D-030` — Option **A APPROVED** for permanent account closure. Confirmed appointment obligations are addressed before irreversible final disposition; eligible data have an **approved finite retention/recovery window**, then are deleted or effectively de-identified unless a specific, validated continued-retention duty applies. **Ordinary subscription lapse does NOT constitute closure; existing booking obligations and data remain protected by `BA-D-027`.**

**Boundary:** The policy direction is binding; **no numeric retention period, clock trigger, export UI/workflow, backend purge algorithm, legal basis, backup-retention period or jurisdiction-specific compliance statement** has been approved. Privacy/legal validation and final MVP delivery mechanism are release gates, not inferred features.

### 24.1 Reviewable requirement delta and test coverage

| Candidate | Intended behavior / trace | Acceptance source | Status |
|---|---|---|---|
| `FR-RET-01` | Distinguish expired vs permanently closed account and preserve unresolved bookings (`BR-RET-01/02`, `BA-D-027/030`). | `AC-BA5-109/110` | Policy approved; detailed workflow DRAFT. |
| `FR-RET-02` | Implement approved finite retention, eligible deletion/de-identification and narrow required-retention exemptions, **once exact lawful timing is signed off** (`BR-RET-03…05`). | `AC-BA5-111…113` | Business direction approved, numeric/legal inputs OPEN. |
| `FR-RET-03` | If explicitly authorized in delivery, permit privacy-safe account recovery/export during applicable approved window, restricted to correct tenant owner (`BR-RET-06`). | `AC-BA5-114/115` | CONDITIONAL; do not scope a feature by inference. |
| `QR-RET-01` | No silent purge on expiry, premature deletion, indefinite uncontrolled storage, or cross-tenant access on closure/recovery (`BR-RET-01…08`). | `AC-BA5-109…115` | Candidate quality rule DRAFT. |
| `TR-PRIV-02` | Name privacy/legal owner and finalize data retention/closure schedule, data rights, lawful exceptions, backup treatment and notices before production. | `AC-BA5-116` | **OPEN RELEASE GATE**. |

**Acceptance source of truth:** Working Record **v2.12 §38.4**, `AC-BA5-109…116`; historical `AC-BA5-01…108` remain in force subject to baseline review. **116 scenarios written, ZERO executed.** Any scenario awaiting an approved retention period, exception classification or mechanism is NOT currently passable.

### 24.2 Closing-policy direction vs genuine outstanding blockers

| Decision/review | Status | Next permitted action |
|---|---|---|
| Whether closed-tenant data may remain forever / must be immediately deleted | **CLOSED — neither extreme; BA-D-030** | Preserve finite, justified lifecycle with required exceptions. |
| Exact retention length, start event, lawful exception catalogue, backup deletion/archiving, privacy notice/rights ownership | **OPEN — release-blocking legal/policy inputs** | Establish accountable reviewer and approved schedule; do not guess 30/90 days. |
| Tenant closure operational steps and whether a recovery/export **feature** is in first release | **OPEN** | Validate smallest operational mechanism with owner/legal reviewer without adding unsupported UI. |
| Ordinary subscription lapse: guest/owner/operator access, cancellations, reschedules, reactivation | **OPEN — BA05-Q05-COMMERCIAL-DETAILS** | Founder chooses narrow behavior compatible with protected commitments. |
| 15-min slot anchor, overnight effective hours, buffer inclusion | **PARTIAL OPEN** | Proportionate operational review, no unapproved buffer. |
| Pilot interview/walkthrough, verified email delivery and final founder signoff | **NOT COMPLETE** | Prepare approval packet; baseline remains candidate until explicitly accepted. |

### Change log — Candidate v0.12

- **2026-12-13:** Incorporated `E-BA-031 / BA-D-030` controlled finite retention and eligible deletion/de-identification after formal closure, while keeping ordinary subscription lapse and existing booking protection separate. Added `BR-RET-01…08` trace, draft `FR-RET-01/02/03`, `QR-RET-01`, `TR-PRIV-02`, and eight **written only** acceptance cases `AC-BA5-109…116`. Retention **business direction** closed, numeric/jurisdictional and closure/export delivery gates remain open. Formal Requirements Baseline **NOT APPROVED**.


## 25. BA-05.17 — Expired Subscription: Existing Booking View/Cancel Only, No Rescheduling (2026-12-13)

**Founder approved:** `E-BA-032 / BA-D-031`, Option A. During **ordinary subscription expiry**, protect all preexisting valid commitments, allow limited role-/booking-scoped viewing and normal fulfillment, and allow only cancellations already authorized by ordinary *pre-original-start* rules. **Reject all rescheduling** in both channels and all new/replacement booking confirmations until authorized commercial reactivation. Ordinary expiry is not formal account closure and is not an emergency security suspension.

### 25.1 Active policy and requirement deltas

| Policy/requirement | Business behavior | Acceptance source | Status |
|---|---|---|---|
| `BR-SUB-08/09`; `FR-SUB-05` | Existing online guest gets fresh-email-OTP booking-scoped view/progress and may cancel strictly before original booked start. | `AC-BA5-117/118/120` | **APPROVED policy**; DRAFT requirement; future QA |
| `BR-SUB-10/13`; `FR-SUB-06` | Staff sees/fulfills existing appointments in assigned branch, may perform valid pre-start assisted cancellation, check-in/progress/No-Show correction; no wider privileges. | `AC-BA5-121/122` | **APPROVED policy**; DRAFT requirement |
| `BR-SUB-11/12`; `FR-SUB-05/06` | Rescheduling is blocked even for existing bookings while expired; new alternative/replacement booking is also blocked; preserve original booking on failure. | `AC-BA5-119/123` | **APPROVED no-reschedule rule**, derived cross-policy safeguard |
| `BR-SUB-14`; `QR-SUB-02` | At concurrent transitions the final commercial state is respected; return to normal booking eligibility only upon valid commercial reactivation; no retroactive booking changes. | `AC-BA5-124`, earlier `AC-BA5-91/92` | DRAFT QA constraint; exact reactivation process OPEN |

**No loss of previous rules:** `BA-D-023` bans ordinary cancellation at/after original start, including late barber scenarios; `BA-D-008` permits only safe reasoned correction of a false No-Show (not an unapproved replacement reservation during expiry). For in-branch-originated guest reservations, **self-service link/QR remains DEFERRED** by `BA-D-015`; owner/operator assistance persists in its approved scope. No marketing use of customer contact data or broad guest-identity search is authorized.

### 25.2 Traceability and count

`E-BA-032` → `BA-D-027/031` → `BR-SUB-08…14` → `FR-SUB-05/06`, `QR-SUB-02`, previously approved candidate requirements → `AC-BA5-117…124` (fully specified in Working Record v2.13 §39). There are now **124 WRITTEN, ZERO EXECUTED** acceptance scenarios; old scenarios `01…116` remain on record, and any unsatisfied preconditions are not considered tested or passed.

### 25.3 Final review packet / handoff readiness

| Topic | Current decision state | Required action before next stage / launch |
|---|---|---|
| Booking model, 15-minute starting grid, turn-aware service, no overlap, strict post-start and grace boundary | **APPROVED core** | Confirm grid anchor, overnight interval handling, and explicit buffer inclusion/exclusion; record concise operator walkthrough. |
| Normal subscription expiry access and prohibition on reschedule | **APPROVED `BA-D-027/031`** | Agree minimal commercial reactivation authority/process and handling of site/public access after expiry; security emergency suspension separate. |
| Booking-only data use, named guest, tenant isolation, finite retention upon formal closure | **APPROVED policy direction `BA-D-028…030`** | Before live use, approve exact lawful retention schedule/triggers, backups, data rights/notice and accountable reviewer. |
| Fair Rotation among eligible barbers and false No-Show restoration | **APPROVED principle** | System Design may propose deterministic tie handling and race-safe restoration; no forced balancing KPI or custom queue engine by assumption. |
| Acceptance tests/pilot and deliverability | **NOT EXECUTED / NOT VERIFIED** | Future tests, email delivery and operator pilot; do not claim feature success or commercial validation. |
| Requirements Baseline formal signoff and BA-06 handoff | **NOT YET APPROVED** | Review remaining bounded decisions, then seek explicit founder approval for signed versioned baseline. |

### Change log — Candidate v0.13

- **2026-12-13:** Approved `BA-D-031`, ordinary-lapse existing-booking secure view/pre-start cancellation only, all rescheduling/new or replacement bookings blocked until renewal. Added draft `FR-SUB-05/06`, `QR-SUB-02` and full link to eight unexecuted `AC-BA5-117…124`. Updated active functional register and commercial-open gate. Requirement baseline **NOT APPROVED** pending focused final review and accountable signoff.


## 26. BA-05.18 — Quarter-Hour Clock-Alignment APPROVED; final baseline review packet (2026-12-13)

### 26.1 Source and approved policy (latest authoritative interpretation)

- **Decision:** `E-BA-033 / BA-D-032` — founder approved **clock-aligned** fixed start times, with pre-approved step **15 minutes** (`BA-D-025`). Candidate starts are `HH:00 / HH:15 / HH:30 / HH:45` in the applicable branch-local clock. A branch opening at **10:10** does not create a 10:10 appointment; the earliest possible candidate is **10:15** when full service interval and barber availability fit.
- **Unchanged:** no finished-service hard deadline, no independent queue engine, no overlap at confirmation, no owner/operator off-grid privileges, no new or rescheduled bookings during ordinary subscription lapse, and no retroactive change to agreed price/duration.
- **NOT APPROVED:** extra per-booking/setup buffer, shift/overnight scheduling enhancement, guaranteed ETA and automatic cascade on delayed service. Handling overnight opening hours, time zone/DST representation and calendar days requires bounded operational validation; the design may not invent a business opening-hours exception.

### 26.2 Requirements, verification, and traceability delta

| Draft requirement | Delta | Business trace | Acceptance trace |
|---|---|---|---|
| `FR-SLOT-01` | Express 15-minute **clock** anchor and first aligned at/after effective availability; keep full service duration. | `BR-SLOT-06/07`, `BA-D-024/025/032` | `AC-BA5-125…128` |
| `FR-SLOT-02` | Retain authoritative no-overlap and final conflict recheck; a displayed candidate does not reserve the barber. | `BR-SLOT-08`, `BA-D-024/032` | `AC-BA5-129/131` |
| `FR-SLOT-03` | Same policy for operator and online channels; staff cannot create off-grid confirmed slots. | `BR-SLOT-09`, `BA-D-001/032` | `AC-BA5-130/132` |
| `QR-TIME-01` (new, DRAFT) | Verify branch-local civil time/day-boundary calculation for specifically supported pilots; escalate real policy ambiguities. | Derived quality safeguard; not new operating hours | Operator/test review; no invented pass claim |

**Eight new written acceptance specifications:** `AC-BA5-125…132` are specified verbatim in Working Record v2.14 §40.4 (branch opens 10:10, exactly aligned opening, barber later start, insufficient duration, overlap, no staff off-grid bypass, parallel booking conflict, distinct branch-hour applicability). Total **132 draft scenarios; ZERO executed**.

### 26.3 Consolidated closeout gates, not a sequence of unnecessary microdecisions

| Item | Classification | Required follow-up / signoff |
|---|---|---|
| Core appointment flow, schedule grid, service composition, No-Show, post-start restriction, privacy purpose, expiry booking continuity | **FOUNDER APPROVED business intent** (`BA-D-001…032`; historical BA-D numbering contiguous; verify current register) | Check operator workflows and full traceability; do not redesign. |
| Optional extra buffer | **NOT APPROVED / NO MVP requirement** | Don't add a scheduling gap implicitly. Propose only if actual operators identify a need. |
| Overnight hours, time-zone/DST and date crossover | **BOUNDED DESIGN/OPERATIONAL REVIEW** | Confirm actual pilot opening schedules, run tests; seek business decision only if intended behavior would change. |
| Manual subscription renewal, expired storefront display, expiry access after last obligation | **UNRESOLVED BUSINESS / OPERATIONS POLICY** | Founder/platform owner reviews **one compact policy bundle** rather than one chat per edge case. |
| Permanent closure numeric retention period, start event, exceptions, backups, rights and privacy notice | **RELEASE-BLOCKING LEGAL/OPERATIONAL DETAILS** | Responsible reviewer/owner and applicable legal jurisdictions approve before personal data live use. |
| User/pilot walkthrough, email OTP deliverability, real operational acceptance | **EVIDENCE PENDING** | Conduct target shop operator walkthrough and practical pilot validation; no claim of field proof. |
| Formal v1.0 Requirements Baseline signoff | **NOT APPROVED** | Founder reviews coherent release set, gaps and conditions, expressly approves before System Design handoff. |

**This document remains a Candidate.** A BA-06 Handoff Review Draft is separately prepared for controlled discussion, not yet authorization to design/build. Context from earlier Candidate §§1–25 remains historical when contradicted by this latest section and first-read authority.

### Change log — Candidate v0.14

- **2026-12-13:** Founder approved BA-05.18 Clock-Aligned 15-Minute Grid (`E-BA-033 / BA-D-032`), closing the appointment-grid anchor. Updated `FR-SLOT-01`, open-decision register and traceability; added `QR-TIME-01` candidate and references to `AC-BA5-125…132` (132 written; none executed). Prepared BA-06 review draft without claiming baseline approval or settling unapproved operational/legal parameters.
