# Risks, constraints, open decisions and gates
No inferred numeric targets; named accountable people not yet confirmed except founder as product authority. Owner names below describe responsible roles.
| ID | Type / topic | Owner and route | Gate / mitigation |
|---|---|---|---|
| SD00-O01 | Fair Rotation counting/window/manual selection/ties and simultaneous request order (BA §17) | SD-02 + founder/operator | Propose auditable eligible-only rule; review before dependent design approval. |
| SD00-O02 | Actual pilot hours, branch-local timezone, midnight/DST and exact opening boundaries | SD-02 + pilot operator | Verify actual schedule or constrain pilot; no new business promise. |
| SD00-O03 | Grace configuration bounds and technical time semantics, changes to active booking grace where not settled | SD-02/03 + founder if policy | No 15-minute grace default; 15 minutes applies to start grid. |
| SD00-O04 | OTP expiry, single-use, retry/rate limits, delivery provider, session duration, recovery and abuse | SD-03 + QA/operations | Safe verification design, actual delivery/security before online pilot. |
| SD00-O05 | Lawful processing markets, retention trigger/period, backup handling, rights, exceptions, notices and closure/recovery | Accountable privacy/legal reviewer; SD-03/05 | BLOCK live personal data until approved; no assumed numeric duration or blanket lawfulness. |
| SD00-O06 | Manual renewal verified SOP, authorized platform commercial role assignment | Platform operations; SD-03/05 | Operational gate before pilot; no online billing or owner self-toggle. |
| SD00-O07 | Consenting shop, staffed operator, busy-shop workflow, catalog, grace, No-Show repair | Founder + pilot operator; SD-05 | Pilot gate; reported 3–4 prospects not confirmed adopters. |
| SD00-O08 | Workload, expected peak concurrency, latency/availability/recovery targets, budget, environment/team constraints | Founder + design; SD-01/04 | Propose measurable scenarios and bounds; TBD until evidence or explicit approval. |
| SD00-O09 | Guest progress freshness and operator usability; after-start waiting friction | SD-03 + operator | Latest recorded state only; no automatic cascade, exact ETA or special cancellation exception. |
| SD00-O10 | Cross-tenant/branch isolation, reservation races, no-show and lapse/renewal races, stale authority | SD-02/03/05 + engineering/QA | Design assurance then actual negative/concurrency tests before release. |
| SD00-O11 | Paid demand, revenue/collection improvement and customer retention | Founder/pilot | Business hypotheses, not architecture performance targets. |
| SD00-O12 | Independent fraud/security suspension and special post-start exceptions | Founder change control | NOT APPROVED; not inferred from ordinary lapse. |
| SD00-O13 | Closure export/recovery user feature FR-RET-03 | Founder + legal | CONDITIONAL; not approved MVP user feature; lawful process required. |
## Design boundaries / change control
Business scope changes require founder approval, updates to requirement, rule, AC and downstream trace. A design alternative preserving scope does not reopen BA. No selected data store, architecture style, topology, auth stack, vendor, or capacity assumptions. All constraints are input for SD-01 and subsequent approved stages.
