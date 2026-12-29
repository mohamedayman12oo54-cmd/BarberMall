# BE-ADR-025–030 — Proposed with explicit conditions

## BE-ADR-025: Framework Sessions with Current Owner Authority
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Stateless bearer-only; custom auth; framework DB sessions with owner binding.
Decision: Select database-backed Django sessions plus authoritative M02 binding, secure same-origin browser handling and CP-01 rechecks.
Consequences: Extra durable lookup/coordination; framework auto-save integration proof; H04 H17 H18.
Validation: IAM-01; SV06–09 SV18 SV38; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-026: Contextual Scoped Authorization and Layered Isolation
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Role-only; RLS-only; fixed role + contextual guards and RLS.
Decision: Default deny, current scoped grant/proof, state/time/purpose and projections; narrow root resolver; non-owner runtime and tenant RLS.
Consequences: Shared DB remains trust boundary; RLS not compromised-runtime guarantee; H05 H17.
Validation: AZ-01; SV01–17 SV32; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-027: Purpose-Bound Guest Email Verification
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Guest accounts; phone/name fallback; purpose-bound email possession.
Decision: Separate confirm and management grants, original email, one-time verification, atomic consumption and bounded abuse; no staff MFA claim.
Consequences: Mailbox dependence and delivery outage; parameter and recovery gates H04 H05 H08.
Validation: GV-01; SV19–27 SV40; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-028: Authenticated Bounded Operation Admission
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Bare key; persistent registry; authenticated bounded context.
Decision: Server-issued authenticated admission distinct from authorization; existing outcome current permission; SA01 narrow global identity outcomes.
Consequences: Key lifecycle and retention evidence; persistent registry fallback if proof fails; H17 H20 H05.
Validation: OA-01; SV28–31 SV40; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-029: Purpose-Limited Data, Audit and Secret Lifecycle
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Broad retention; unstructured logs; scoped evidence and governed disposal.
Decision: Minimize data and projections, critical audit atomic, restricted secrets and backups, closure distinct from lapse.
Consequences: Legal/policy and restore gates; no claim of compliance; H05 H08 H20.
Validation: DP-01; SV27 SV33–35; NOT_EXECUTED. No product scope or policy hold implicitly changed.

## BE-ADR-030: Privileged Access and Security Readiness Gates
Status: PROPOSED. Context: approved SD03 security, BE01–04, relevant holds and BA.
Alternatives: Implicit platform superuser; email as staff MFA; controlled stronger evidence and designated procedure.
Decision: No new global role; recommend stronger factor/step-up for privileged renewal and identity administration, explicit procedure and evidence before enabling.
Consequences: Operational enrollment/recovery and evidence records needed; H04 H06 H18.
Validation: IAM-01; TA03/04/10; SV11 SV38; NOT_EXECUTED. No product scope or policy hold implicitly changed.
