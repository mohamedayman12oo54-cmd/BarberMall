# Internal interaction and consistency design
The workflow entry is an application boundary, not a new domain owner. For every C01–C10, see 08_Command_Ownership.csv; RT01–RT10 in 08a. All owner capabilities return minimal typed values/decisions, not ORM objects. Scope, expected version, operation identity and authorization requirements inherit SD02/03. Business refusals distinct from transient or unknown commit outcomes; no blind retry. Specific error catalog and DTOs BE06. Tables list possible writers, not universal authority; only required effects for an accepted action. R05 retains D19 even for coordinated operations; whether other operation families need technical outcome subrecords is BE03/04, no second authoritative booking outcome. Critical evidence M11 atomic; critical job intent atomic where required, not a network call. Read and mutation paths separate.
## Interface families
| Port / capability | Owner | Callers | Contract and failure |
|---|---|---|---|
| CurrentPrincipal / CurrentGrant | M02 | workflows | resolved actor, current revision/scope; invalid/unavailable denies; never rely on session alone |
| TenantResourceFacts / GracePolicy | M03 | workflows | resource relationship, configured version; reject missing/ambiguous policy |
| CurrentOffer / Eligibility | M04 | workflows | exact accepted terms comparison, eligible resources; stale terms require acceptance |
| EffectiveWindows | M05 | workflows | exact eligible windows, prospective schedule; no reservation or hold |
| ProtectedCommitments / DecideCommitment | M06 | workflows | versioned interval/state/agreement/rotation, authoritative outcome, no competing state |
| ActualFact / OwnProgress | M07 + M06 | workflows | actual observed/recorded facts, authorized state and latest-known status; missing facts not inferred |
| GuestProof / Verify / Consume | M08 | workflows | bound purpose/email/intent or booking, expiry and current scope; delivery != proof |
| EffectiveEligibility / Renew | M09 | workflows | current clock-dependent eligibility, verified commercial authority; no customer browsing |
| DispositionCase | M10 | workflows | approved policy case and owner scopes; legal hold stops affected work |
| AppendCriticalEvidence | M11 | workflows | minimal attributable record or durable atomic evidence intent; unavailable -> no unsafe commit |
| Coordination / AuthoritativeClock | platform via ports | workflows | begin scoped atomic boundary, acquire relevant guards, fresh decision facts; no external IO; failures rollback or unknown |
| DurableJobIntent / Delivery | platform via ports | workflows / worker | durable scoped intent, technical job bookkeeping, separate delivery status; no state authority |
| AssetStage / Publish | platform via ports | authorized workflows | scoped staged validated asset, publication metadata by M03/M04; orphan cleanup subject to policy |
| PublicProjection | M01 | public read workflow | allowlisted public fields from owner projections; lapsed informational-only, never authorize private action |

## Confirm example (conceptual sequence, not implementation)
```mermaid
sequenceDiagram
 participant E as Web or worker entry
 participant W as Workflow
 participant G as Coordination port
 participant A as Identity / proof / current facts
 participant B as M06 Booking
 participant H as M11 Evidence
 E->>W: Named intent and actor context
 W->>G: Coordinate relevant principal + tenant and transaction
 W->>A: Resolve fresh scope, proof, time, offer, schedule, eligibility
 W->>B: Decide and persist authoritative commitment
 W->>H: Persist critical evidence with effects
 W->>G: Commit or rollback
 G-->>W: Durable outcome or unknown
 W-->>E: Authorized result or reconciliation required
```
M08 proof consumption and M06 outcome/rotation participate when required. Read facts after coordination, no call to provider or user while holding boundary. Revalidate before decisive mutation. Booking mutation does not own catalog, schedule, or actual facts. Schedule edit workflow obtains protected commitments and R05 compatibility decision before M05 writes; no circular import. C06 workflow validates M07 actual facts and R05 transition together; both persisted in one boundary. C09 renewal checks commercial principal only, M06 obligation facts are minimal, no routine contact access. RT02/03 challenge issuance/verification via M08 and durable job port; no slot reservation. RT09 current scope before outcome replay, distinguish old result from current state. RT10 disposition M10 coordinates each owner via approved case; no bulk generic delete, no unapproved export; interrupted effects reconciled, backup treatment gated.
## H14 / H17 early interface design
H14: capture fresh authoritative instant after waiting, not request clock/transaction-start. A clock port supplies current fact; distinction between observed/recorded event, logical acceptance and durable commit is mandatory. BE04 must establish semantics consistent with FR-SLOT-02/strict cutoffs or seek explicit founder interpretation; locks/timeouts alone do not prove physical commit before expiry. H17: M02 owns principal status and scoped grants (including distinct platform grants); M03 owns resource scope; all private readers/mutations use current authority. Candidate coordination interface includes principal scope plus tenant scope, with order designed in BE04; global revocation must order against all affected tenant decisions or use equivalent proven protocol. Do not design cross-tenant booking; no broad global lock assumed. Current private reads revalidate at authorized response decision; stale session/cache cannot grant. Both holds OPEN_CRITICAL_PROOF. H16 technical schema, H20 replay retention, exact lock/isolation and session design later.
