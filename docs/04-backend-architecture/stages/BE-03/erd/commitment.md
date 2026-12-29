# Commitment — physical relationship view
All scoped FK details and cardinalities are normative in the catalogue. Parent one, child many unless unique relationship; optional FK child may have no parent. Cross-view references show external owner.
```mermaid
erDiagram
    tenant ||--o{ appointment : FK018
    tenant ||--o{ booking_agreement : FK019
    tenant ||--o{ commitment_revision : FK020
    tenant ||--o{ booking_contact : FK021
    tenant ||--o{ rotation_state : FK022
    tenant ||--o{ service_fact : FK023
    tenant ||--o{ operation_outcome : FK028
    branch ||--o{ appointment : FK037
    branch ||--o| rotation_state : FK038
    principal ||--o{ service_fact : FK045
    barber_branch ||--o{ commitment_revision : FK050
    barber_branch o|--o| rotation_state : FK051
    service_offer ||--o{ booking_agreement : FK054
    offer_revision ||--o{ booking_agreement : FK055
    appointment ||--o{ booking_agreement : FK058
    appointment ||--o| booking_contact : FK059
    appointment ||--o{ commitment_revision : FK060
    appointment ||--o{ service_fact : FK061
    appointment o|--o{ operation_outcome : FK062
    commitment_revision ||--o| appointment : FK065
    appointment o|--o{ appointment : FK066
    booking_contact ||--o| appointment : FK067
    booking_agreement ||--o{ commitment_revision : FK068
    grace_revision o|--o{ commitment_revision : FK069
    commitment_revision ||--o{ service_fact : FK070
    commitment_revision o|--o{ operation_outcome : FK071
```
