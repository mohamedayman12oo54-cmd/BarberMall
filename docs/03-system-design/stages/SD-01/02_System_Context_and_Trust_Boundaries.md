# System context and trust boundaries — candidate
Authority: approved BA baseline §§2–7, BA-06 §§1–5, Discovery final §§1–5, SD-SIGNOFF-001. No technology or deployment choice.

## Context
BarberMall is the hosted product boundary, not a shop's physical workflow or a payment system. External actors: public visitor (public storefront only); online guest (online booking with required name/mobile/email and verification; fresh original-email OTP for new management session); in-branch guest (name/mobile, optional email, mediated by staff; no direct private self-service); owner (own business and authorized operations); assigned branch operator (assigned branch only, no policy/catalog changes); platform commercial operator (verified renewal only); barber (schedulable resource; no required login; physical service external). One individual can hold distinct business roles but no privilege inferred. External email delivery capability required, vendor undecided. Commercial payment/renewal verification occurs outside automated platform billing, operator records authorized verified result; no bank/payment API required. Privacy/legal reviewer and consenting pilot operator are external decision authorities, not automatically new software roles. Device/browser and network are untrusted external environment, not trusted because in the shop. No external queue, SMS, WhatsApp, CRM, payment, AI, analytics or identity provider assumed.

```mermaid
flowchart LR
 V[Public visitor] -->|Public read| S[BarberMall SaaS]
 G[Online guest] <-->|Book and fresh verified own-booking access| S
 W[In-branch guest] <-->|Provide contact and accept terms| O[Owner / assigned branch operator]
 O <-->|Scoped operations and owner configuration| S
 C[Platform commercial operator] -->|Verified manual renewal| S
 X[External renewal evidence] --> C
 S -->|Necessary transactional email request| E[Email delivery capability - provider TBD]
 E -->|Email delivery| G
 O <-->|Physical service updates| B[Barber / chair activity]
 L[Accountable privacy/legal authority] -.->|Approved policy before live data| S
```
Arrows are semantic interactions, not REST endpoints or physical network routes. Physical haircut is outside system; actual recorded events are inside. Email delivery is not verification; provider cannot commit appointments. Neither manual payment receipt nor delivery callback alone grants authority. Public view is not a reservation guarantee.

## Trust boundaries and allowed purpose
| ID | Boundary | Allowed crossing | Required outcome / negative condition | Owner / follow-up |
|---|---|---|---|---|
| TB-01 | Public internet → public storefront | Public tenant brand, branches, offers, prices and appropriate availability | No private records; lapsed storefront remains informational and visibly unbookable | R01/R08, SD-03 |
| TB-02 | Guest → booking/verification | Booking intent + necessary contact; fresh proof to original verified email on management | No access by name/phone; only verified booking scope; no independent in-branch private access | R07/R05, SD-03 |
| TB-03 | Staff device → tenant/branch | Identity + authorized action in current scope | Owner only own tenant; operator assigned branch only; role not enough without object scope | R02/R05, SD-03 |
| TB-04 | Tenant ↔ tenant | No routine private crossing | Shared software does not imply shared data; scope of reads, writes, jobs, public projections and recovery | R02/R09, SD-03/04 |
| TB-05 | Commercial privilege → tenant state | Verified renewal and minimum necessary commercial facts | No unrestricted booking data, no owner self-reactivation, no bypass of lapse | R08/R02, SD-03 |
| TB-06 | Platform → email delivery | Minimum necessary address and transactional message | Provider failure cannot create proof; no contact marketing; delivery evidence distinct from verification | R07, SD-03 |
| TB-07 | Operations/backup/diagnostics → protected records | Only separately authorized necessary access under approved policy | No raw OTP logging or broad browsing; scope preserved in restore/disposition; legal parameters TBD | R09/R10, SD-03/04 |

## Logical relationships
```mermaid
flowchart TB
 P[Public / guest / staff / commercial channels]
 P --> R01[Public storefront R01]
 P --> R02[Authority R02]
 P --> R07[Guest verification R07]
 P --> R08[Commercial R08]
 R01 --> R03[Catalog R03]
 R01 --> R04[Availability R04]
 R01 --> R08
 R02 --> R05[Appointment authority R05]
 R07 --> R05
 R08 <--> R05
 R03 <--> R05
 R04 <--> R05
 R06[Service operations R06] <--> R05
 R02 --> R06
 R09[Privacy governance R09] -. policy .-> R05
 R05 -. evidence .-> R10[Accountability R10]
 R06 -. evidence .-> R10
 R08 -. evidence .-> R10
 R07 -. evidence .-> R10
```
Selected important semantic dependencies, not exhaustive call graph. R05 is single authority for reservations and booking lifecycle; R06 records accepted actual event facts and derived progress, not an independent state machine with conflicting write authority. R04 owns configuration and availability derivation, R05 guards changes that affect commitments. R08 owns commercial facts and consumes R05 obligation facts; commit eligibility and access must be coherent under changes. R02 owns role grants and tenant-wide grace; R05/R06 consume authoritative policy. R03 owns current terms, R05 historical agreement. R09 owns approved policy/case state, never an extra contact database. R10 captures evidence without becoming a competing source of business truth. Logical cycles imply coordination, not distributed calls or a required broker. 

## Boundary-level review of six BA journeys
| Journey | Logical collaboration | Required guarantee | Detailed design |
|---|---|---|---|
| Online confirmation | R01/R03/R04 → R07 → R05 with R08/R02 | Email proof, fresh full interval/eligibility, accepted terms, authoritative result | SD-02/03 |
| Assisted confirmation | R02 → R03/R04 → R05 with R08 | Same rules; no email prerequisite; no off-grid bypass | SD-02 |
| Actual service | R02 → R06/R05 → R10; own guest progress R07 | Arrival distinct from service; no auto-shift | SD-03 |
| Late/no-show & repair | R02 grace → R06 → R05 with R08/R10 | Exact deadline; feasible original restoration only; no replacement at lapse | SD-02/03 |
| Owner edits | R02/R03/R04 ↔ R05 | Immutable confirmed terms; no unsafe schedule changes | SD-02 |
| Lapse/renewal/closure | R08 ↔ R05/R02/R01; R09 separately | Prior obligations preserved; verified renewal, narrow access, legal closure gate | SD-03/05 |

## Candidate boundary decisions
Physical topology, databases, processes, caches, brokers, protocols, authentication implementation, scheduling trigger and deployment vendor remain open. R01–R10 are logical responsibilities, can share process/storage subject to enforceable ownership. See ADR register and workload/risks note.
