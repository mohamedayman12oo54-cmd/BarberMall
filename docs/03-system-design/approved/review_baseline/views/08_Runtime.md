# RT — Verification and runtime collaborations
## RT01 online confirmation
R01/R03/R04 provide public offers and candidate slots (not holds). R07 creates purpose-bound challenge to entered email for a specific online booking intent; R07 verifies submitted proof and issues short-lived scoped confirmation authority. R05 receives accepted offer, requested time/mode, contact, proof, operation identity. Validate current authorization, active state, terms, full availability, grid and conflicts; atomic consumption/binding of confirmation authority, commitment, outcome, rotation and evidence. If terms change re-present and require explicit acceptance; if slot lost offer current alternatives; no silent change. Challenge proof need not be consumed by a transient failure; exact retry window and intent renewal TBD. Never send provider network request within commitment coordination. Assisted C01 uses R02 staff grant, required name/mobile optional email, no OTP prerequisite, identical commitment rule. No automatic check-in on assisted creation.
```mermaid
sequenceDiagram
 participant G as Guest
 participant V as R07 Verification
 participant E as Email provider
 participant B as R05 Commitment
 participant A as R02/R03/R04/R08
 G->>V: Request scoped challenge
 V->>E: Transactional email request
 E-->>V: Delivery status (not proof)
 G->>V: Verify code
 V-->>G: Scoped confirmation authority
 G->>B: Confirm accepted intent + operation ID
 B->>A: Current facts in consistency boundary
 B->>V: Validate and bind/consume proof atomically
 alt Valid commitment
 B-->>G: Confirmed outcome
 else Conflict or changed terms
 B-->>G: Safe refusal or re-acceptance required
 end
```
## RT02/RT03 guest access, OTP and sessions
R07 owns D18. Separate purpose CONFIRM_INTENT vs MANAGE_BOOKING; proof is never interchangeable. Challenge lifecycle: issued → verified/consumed, expired, invalidated or attempt-limited. Delivery state separate (pending/accepted by provider/failed/unknown); only valid proof verifies. New management session always fresh code sent exclusively to originally verified email of online-origin booking, even during ordinary lapse. Neutral initiation response avoids existence disclosure; no redirect to newly supplied address, no name/phone fallback, no guest access for assisted origin. Session is expiring, revocable, booking-bound and purpose-limited; revalidate scope, current lifecycle and subscription on each operation. Management proof not consumed per ordinary read but challenge itself single-use; confirmation proof bounded to one intended commitment and atomic success, not generic access token. Resend invalidates superseded challenge by coordinated decision; old delivery may arrive late and must not re-enable it. Secure random codes, protected verifier storage, server-controlled expiry, bounded attempts/resends and abuse limits per relevant scope; no plaintext code in logs or business record. Numeric entropy/expiry/rate budgets/session lifetime/retry budget not approved: SD04/backend security review before launch; validate delivery and abuse resistance. Staff-assisted existing legitimate operations remain subject to staff scope and identity process; no insecure remote proof substitute. If mailbox lost, no self-service rebind to caller email; route to approved staff process; exact identity/recovery policy unresolved. Never expose raw contact/proof on status lookup. Cookies/tokens/provider choice deferred. D18 logically distinguishes challenge, verification and scoped access grant (subrecords, not new physical tables); D03 distinguishes staff principal/session and grant reference, without changing approved D01–22 count. D19 retains scoped outcome, D20 evidence. R01 public media/config metadata remains R02/R03-owned projection; detailed asset schema deferred SD04/backend.
## RT04 cancellation/reschedule
R07 own online proof or R02 staff grant → R05 C03/C02 → current R08 and R04/R03 guards. Before current committed start only, eligible state. Lapse permits valid pre-start cancellation not reschedule. C02 failure leaves previous version/terms/slot, operation outcome reconciled. No CheckedIn pre-start rule assumed. No general after-start override. Read/query and mutation separate.
## RT05 actual service and progress
R02 scoped staff → R06 actual fact proposal → R05 C06 current version and state guard → atomically record D14, D10 state and critical evidence. R07 verified guest → R05/R06 read authorized own projection, scheduled start, status, last recorded update and privacy-safe delay indication only; no unrelated identity, count implying identities, guaranteed time or automatic cascading. Show latest-known rather than live truth; if stale/unavailable indicate inability to update. Candidate refresh on page/focus/manual refresh or bounded polling (not push requirement); interval/freshness/usability target TBD with pilot. Staff sees only scoped operational detail. No external queue engine.
## RT06 due evaluation and recovery
Proposed periodic or scheduled evaluation by purpose-limited internal worker (physical scheduler TBD). Due list advisory; current C07 eligibility and time authoritative, version guard and evidence atomic. Restart reevaluates eligible due records, no early action or duplication. Worker lag observable; no guarantee instant No-Show. C08 reasoned correction follows LC03, and does not displace another booking. Alternative C01 only with active status and acceptance. No generic workflow engine.
## RT07 commercial operations
R08 supplies effective expiry and verified manual renewal. C09 atomic/coordinated with R05 commitment and R02 scope; R01 projection may lag but booking final decision cannot. Renew only after evidence check by current authorized actor; no payment gateway; no contact access from commercial privilege. Record evidence reference/minimal metadata, not full payment data by default. SOP, effective renewal period and roles designated before pilot. After final obligation, owner narrowed access; no broad history. No automatic erasure.
## RT08 owner config and grants
C04/C05/C10 coordinated with R05; no conflicting schedule edit, no historical repricing; grant change invalidates authority at next decision; no hidden grace changes. Configuration guard errors return scoped impacted bookings only to authorized actor. Retention/disposition separate.
## RT09 outcome and failure reconciliation
R05 D19 scoped by tenant/caller/proof context/operation type; current authority before lookup and permitted projection of original outcome. Fresh verified same booking/intent subject may recover authorized result without repeat effect; exact binding across sessions and retention horizon required SD04/backend; after retention cannot promise dedup, do not blindly replay unknown old command. Same key/different semantics denied. Committed success+outcome+critical evidence atomic. Unknown result is not refusal; show pending confirmation, reconcile authoritative state before alternate action. No external delivery equates to booking. A lost email response yields unknown delivery, not verification; resend only via bounded policy and current challenge state. Transient technical failures bounded retry/backoff; definitive domain refusal requires changed intent/new command, no retry loop; never retry unauthorized or invalid input automatically. Numeric budgets not invented. No claims of exactly-once delivery.
## RT10 privacy lifecycle
R09 evaluates case under approved legal procedure; R05/R08 check outstanding work; R10 minimal audit; authorized jobs only after approved policy and eligibility. No irreversible erasure by lapse, no legal claim. See GOV.
