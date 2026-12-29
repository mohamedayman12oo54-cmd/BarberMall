# Operational views (editable Mermaid; design only)
```mermaid
flowchart TD
  U[Browser] --> T[TLS same-origin ingress]
  T --> W[Web runtime]
  W --> P[(Private relational primary)]
  J[Same-release worker] --> P
  J --> E[Email adapter]
  W --> A[Private staging / durable published assets]
  P --> B[Restricted DB backup and WAL]
  A --> I[Asset inventory / recoverable versions]
  W --> O[Restricted telemetry]
  J --> O
  P --> O
```
```mermaid
sequenceDiagram
 participant S as Scheduler
 participant J as Job claim
 participant P as Primary
 participant C as CP-01 workflow
 S->>P: Bounded scoped discovery
 J->>P: Short claim, epoch increment
 P-->>J: Claim committed
 J->>C: Current claim reference
 C->>P: G2 then G3 + fresh facts
 alt Current eligible decision
 C->>P: Atomic owner effect, outcome, evidence, resolution
 P-->>C: Commit acknowledged
 else Stale or unsafe
 C->>P: No business effect, scoped result or review
 end
```
```mermaid
flowchart TD
 A[Incident / restore request] --> B[Fence old runtime and isolate restore]
 B --> C[Verify schema, backup, assets, key custody]
 C --> D[Reconcile later authoritative facts, rights, outcomes]
 D --> E{Sufficient continuity evidence?}
 E -->|No| F[Hold affected scopes and escalate]
 E -->|Yes| G[Verify invariants, isolation and recovery tests]
 G --> H[Accountable approval before reopening]
```
## Conceptual walkthroughs (not executed)
1. Challenge committed then process killed: durable intent survives; next poll discovers eligible work; no reliance on callbacks.
2. Old worker epoch after new claim commits: stale domain completion rejected; external provider may still deliver, proof rejected if stale. No exactly-once promise.
3. Provider accepts then response lost: job remains unknown/review, guest not verified; bounded explicit resend creates new challenge only under approved limits.
4. No-show due scan races check-in: recheck current facts and deadline under CP-01; timely recorded attendance protected; H14 open.
5. Worker outage during subscription lapse: new commitment blocked by effective time, existing obligations remain; no job is commercial authority.
6. Upload succeeded then DB outcome unknown: keep private object, reconcile reference; do not delete on timeout.
7. Restore misses later grant revoke or booking: isolate, fence, reconcile; insufficient evidence holds affected operations, never reconstruct from guesses.
8. Retry surge during email outage: separate capacity pools and bounded admission, no dropping durable obligations; thresholds pending measured workload.
9. Key rotation removes needed old verifier: affected flow held; approved key coverage and retention required before rotation; no insecure fallback.
10. Incompatible migration with old worker: quiesce, drain/reconcile and validate same-release semantics; do not blindly replay old job.
