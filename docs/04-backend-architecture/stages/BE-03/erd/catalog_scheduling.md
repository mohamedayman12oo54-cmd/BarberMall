# Catalog Scheduling — physical relationship view
All scoped FK details and cardinalities are normative in the catalogue. Parent one, child many unless unique relationship; optional FK child may have no parent. Cross-view references show external owner.
```mermaid
erDiagram
    offer_revision o|--o| service_offer : FK002
    schedule_revision o|--o| schedule_policy : FK003
    tenant ||--o{ public_promotion : FK009
    tenant ||--o{ service_offer : FK011
    tenant ||--o{ offer_revision : FK012
    tenant ||--o{ service_eligibility : FK013
    tenant ||--o{ schedule_policy : FK014
    tenant ||--o{ schedule_revision : FK015
    tenant ||--o{ schedule_window : FK016
    tenant ||--o{ absence_window : FK017
    branch ||--o{ service_eligibility : FK034
    branch ||--o{ schedule_policy : FK035
    branch ||--o{ absence_window : FK036
    barber_branch ||--o{ service_eligibility : FK047
    barber_branch ||--o{ absence_window : FK048
    barber_branch o|--o{ schedule_policy : FK049
    service_offer ||--o{ offer_revision : FK052
    service_offer ||--o{ service_eligibility : FK053
    schedule_policy ||--o{ schedule_revision : FK056
    schedule_revision ||--o{ schedule_window : FK057
```
