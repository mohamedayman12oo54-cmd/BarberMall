# Commercial Security Jobs — physical relationship view
All scoped FK details and cardinalities are normative in the catalogue. Parent one, child many unless unique relationship; optional FK child may have no parent. Cross-view references show external owner.
```mermaid
erDiagram
    tenant ||--o| commercial_state : FK024
    tenant ||--o{ renewal_evidence : FK025
    tenant ||--o{ verification_challenge : FK026
    tenant ||--o{ guest_grant : FK027
    tenant ||--o{ disposition_case : FK029
    tenant ||--o{ durable_job : FK030
    tenant ||--o{ email_delivery_envelope : FK031
    branch ||--o{ verification_challenge : FK039
    principal ||--o{ renewal_evidence : FK044
    appointment o|--o{ durable_job : FK063
    appointment o|--o{ verification_challenge : FK064
    verification_challenge ||--o| guest_grant : FK072
    appointment o|--o{ guest_grant : FK073
    tenant o|--o{ audit_evidence : FK074
    branch o|--o{ audit_evidence : FK075
    verification_challenge o|--o{ durable_job : FK076
    disposition_case o|--o{ durable_job : FK077
    durable_job ||--o| email_delivery_envelope : FK078
```
