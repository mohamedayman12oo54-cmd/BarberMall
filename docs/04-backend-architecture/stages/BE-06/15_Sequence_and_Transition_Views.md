# Sequence and state views — expected design, not executed
## Online confirm
```mermaid
sequenceDiagram
 participant G as Guest browser
 participant P as Public projection
 participant V as M08 Verification
 participant W as Durable email worker
 participant A as Admission
 participant B as M06 Booking / CP01
 G->>P: Read terms and candidate slots
 G->>V: Start bound intent
 V-->>G: Neutral request receipt (202)
 V-->>W: Durable delivery intent
 G->>V: Verify code in current initiation context
 V-->>G: Scoped proof receipt and cookie
 G->>A: Admit exact confirm intent
 A-->>G: Key and bounded context (not proof)
 G->>B: Confirm with current proof and admission
 alt Committed
 B-->>G: Historical receipt (201)
 else Conflict / changed terms
 B-->>G: Problem (409), no booking effect
 else Unknown commit
 B-->>G: Unknown (503) or lost response
 G->>B: Authorized reconciliation
 end
```
## Assisted booking and reschedule
```mermaid
sequenceDiagram
 participant S as Scoped staff
 participant A as Admission
 participant W as Workflow / CP01
 participant M as Owner modules
 S->>A: Admit exact assisted or reschedule intent
 S->>W: Command + operation identity
 W->>M: G1 G2 G3, fresh scope/terms/availability
 alt valid and committed
 M-->>W: Effect + receipt + evidence
 W-->>S: Authorized receipt
 else rejected
 W-->>S: Original remains intact; conflict/refusal
 end
```
## Online management
Fresh challenge using booking locator, original email only, then verify -> management cookie -> own scoped read -> admission -> eligible cancellation/reschedule -> receipt -> fresh read. Lapse blocks reschedule, not eligible pre-start cancellation or legitimate own read. No anonymous lookup of booking details.
## State view (inherited)
```mermaid
stateDiagram-v2
 [*] --> CONFIRMED: C01 commit
 CONFIRMED --> CONFIRMED: C02 new revision
 CONFIRMED --> CANCELLED: C03 strict pre-start
 CONFIRMED --> CHECKED_IN: C06 timely recorded arrival
 CHECKED_IN --> IN_SERVICE: C06 actual start
 CONFIRMED --> IN_SERVICE: C06 legitimate omitted check-in path
 IN_SERVICE --> COMPLETED: C06 actual finish
 CONFIRMED --> NO_SHOW: C07 strictly after deadline and unarrived
 NO_SHOW --> CHECKED_IN: C08 verified feasible original restoration
```
All arrows conditional on current authority, state/version, business guards and H14; early/exception policies held. Replacement is distinct C01, not a NO_SHOW -> CONFIRMED rewrite. No time-driven forced finish or cascade. Infeasible correction records only authorized evidence; H15 before affected flow.
## Commercial and recovery
Effective eligibility timestamp governs even when projection delayed. ACTIVE -> LAPSED_WITH_OBLIGATIONS -> LAPSED_SETTLED derived from current obligations; verified renewal under current commercial authority can reactivate but does not resurrect bookings. No broad history. Unknown outcome -> scoped reconciliation -> historical committed/refused receipt OR proven safe same-key retry OR unknown escalation. Closure request -> review -> approved closure only after obligations/legal checks -> finite restricted retention -> separately authorized disposition. No purge on expiry.
