# Integrated architecture views (Mermaid, conceptual)
```mermaid
flowchart TD
 Browser --> Transport[DRF Web transport]
 Worker[Same release worker] --> Workflows
 Transport --> Workflows
 Workflows --> Guards[CP-01 / IAM AZ GV OA]
 Guards --> Owners[M01–M11 owner interfaces]
 Owners --> DB[(PostgreSQL primary)]
 Owners --> Jobs[Durable job records]
 Jobs --> DB
 Worker --> Email[Email adapter]
 Worker --> Storage[Asset adapter]
 DB --> Recovery[Isolated backup restore reconciliation]
```
```mermaid
erDiagram
 TENANT ||--o{ BRANCH : owns
 TENANT ||--o{ BARBER : owns
 PRINCIPAL ||--o{ STAFF_GRANT : scoped
 TENANT ||--o{ STAFF_GRANT : scope
 BRANCH ||--o{ APPOINTMENT : schedules
 BARBER ||--o{ APPOINTMENT : current_resource
 APPOINTMENT ||--|{ COMMITMENT_REVISION : history
 APPOINTMENT ||--|| BOOKING_CONTACT : required
 APPOINTMENT ||--o{ SERVICE_FACT : actual
 BOOKING_AGREEMENT ||--o{ COMMITMENT_REVISION : terms
 APPOINTMENT ||--o{ OPERATION_OUTCOME : scoped_receipts
 VERIFICATION_CHALLENGE ||--o| GUEST_GRANT : proof
 VERIFICATION_CHALLENGE ||--o{ DURABLE_JOB : email_target
 DURABLE_JOB ||--o| EMAIL_DELIVERY_ENVELOPE : dispatch_evidence
 TENANT ||--o{ ABUSE_BUDGET : scoped_namespace
 PRINCIPAL ||--o{ GLOBAL_OPERATION_OUTCOME : restricted_actor
```
ERD is selected relationships only; nullable global abuse namespace excluded from diagram; exact FK/cardinality/constraints in schema plus original four BE03 views. Current appointment pointer and contact reciprocal integrity via deferred FK at commit, not two independent authorities.
```mermaid
sequenceDiagram
 actor U as Caller
 participant W as Workflow
 participant G as CP-01
 participant O as Owner modules
 participant D as Primary
 U->>W: Scoped admitted command
 W->>G: G1 then G2 then G3 as required
 W->>O: Fresh scope/time/facts and prior outcome
 O->>D: Atomic effect, receipt, evidence, intent
 alt confirmed commit
 D-->>W: Acknowledged
 W-->>U: Authorized committed result
 else unknown outcome
 W-->>U: UNKNOWN, reconcile under current authority
 end
```
```mermaid
flowchart TD
 A[Durable intent] --> B[Short claim transaction]
 B --> C[Fresh current scope and job epoch]
 C --> D{External or business effect}
 D -->|Business| E[CP-01 owner mutation + resolution]
 D -->|Email| F[Persist dispatch marker]
 F --> G[Call provider outside transaction]
 G --> H{Conclusive result?}
 H -->|Yes| I[Scoped current epoch result]
 H -->|No| J[REVIEW, no blind retry]
 E --> K[Durable outcome]
```
