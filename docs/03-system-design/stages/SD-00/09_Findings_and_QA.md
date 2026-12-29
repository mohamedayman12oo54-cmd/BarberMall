# Intake findings and documentary quality checks
| ID | Finding | Disposition |
|---|---|---|
| F-01 | BA-06 §6 cites v2.15 while §8 and approved baseline identify v2.16. | Proposed precedence: v2.16 for current signoff and AC catalogue; v2.15 reference historical. No source edited. |
| F-02 | BA-06 §7 says founder approval NOW, while header/§8 and BA §42 already record BA-SIGNOFF-001. | Historical wording; signoff controls, not a new missing approval. |
| F-03 | AC-BA5-44 and 50–52 have older and revised rows. AC-BA5-69…76 is a range-level historical reassessment note, not an extra individual case. | Latest individual versions retained as controlling; history retained; AC69 interpreted with latest clock-aligned D-032 / AC125–132. |
| F-04 | INV-02 in baseline says “strictly inside” availability; FR-SLOT-01 and AC126 permit aligned opening instant. | Flag wording; recommend reading per explicit D-032/AC126 at-or-after opening if full duration fits; founder confirm with SD-00 approval, no silent edit. |
| F-05 | FR table explicitly references 137 of 140 AC IDs; AC83 and AC116 have explicit QR-TURN-01 and TR-PRIV-02 links; AC82 is in handoff group but not explicit individual requirement row. | Candidate links AC82 → FR-CUS-01/03 and INV-05 based on exact AC text; no upstream changes. |
| F-06 | Kickoff v0.1 and historical approval-review files referenced but not contained in supplied ZIPs. | Current approved roadmap plus approved v1.0 files are usable intake authority; historical review hashes cannot be independently checked. |
## Structural checks
- Three ZIP CRC checks: PASS; source/member hashes recorded; source rows copied without modification.
- Baseline: 5 BQR + 42 FR (including 1 conditional FR-RET-03) + 12 QR + 5 TR = 64 requirement rows; 10 separate INV rows. Unique IDs verified.
- Decision index: 33 approved policy IDs as declared in approved documents/§42, routed to source sections. Signoff separate, not BA-D-034.
- AC catalogue: 140 unique individual IDs, 144 source rows including 4 superseded duplicates, no missing ID 01–140. Zero executed, no passing test implied.
- FR direct scenario IDs: 137; all explicit FR/QR/TR links combined: 139; missing explicit requirement link(s): [82]. Candidate links clearly labeled. Structural check only, not semantic coverage certification.
- Business rule source inventory: 160 row occurrences, 149 distinct row IDs (historical statuses, not a count of approved active rules). Not a normalized canonical rule register; latest policies govern.
- Review limitation: no actual product implementation, security, concurrency, legal, field or performance tests; historical working-record review targeted by sections and source rows, not a line-by-line adjudication of all historical proposals. No independent validation of reported market evidence.
## Readiness
Documentary intake candidate ready for founder review; no unresolved blocking source-access failure. F-04 wording and F-05 trace proposal are explicit in approval request. SD-01 can start upon approval without freezing unresolved technical/operational questions. Live/implementation readiness not established.
