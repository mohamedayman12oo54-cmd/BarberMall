# Identity Tenancy — physical relationship view
All scoped FK details and cardinalities are normative in the catalogue. Parent one, child many unless unique relationship; optional FK child may have no parent. Cross-view references show external owner.
```mermaid
erDiagram
    grace_revision o|--o| tenant : FK001
    tenant ||--o{ branch : FK004
    tenant ||--o{ barber : FK005
    tenant ||--o{ barber_branch : FK006
    tenant ||--o{ grace_revision : FK007
    tenant ||--o{ tenant_asset : FK008
    tenant ||--o{ staff_grant : FK010
    branch ||--o{ barber_branch : FK032
    branch o|--o{ staff_grant : FK033
    principal ||--o{ staff_grant : FK040
    principal ||--o| commercial_grant : FK041
    principal ||--o{ staff_session_binding : FK042
    principal ||--o{ grace_revision : FK043
    barber ||--o{ barber_branch : FK046
```
