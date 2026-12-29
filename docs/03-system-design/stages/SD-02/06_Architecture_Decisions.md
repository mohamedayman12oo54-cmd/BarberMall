# SD-02 candidate ADRs (pending one stage approval)
| ID | Decision / rationale | Alternatives and consequences | Verification |
|---|---|---|---|
| SD-ADR-007 | Exact half-open intervals, local grid, full fit; no rounding | Slot bucket rounding creates hidden buffers; absolute instants + local context, ambiguous time held | QAS04/05; AC69–76/125–132 |
| SD-ADR-008 | Stable appointment + immutable agreement/commitment revisions | In-place overwrite loses terms/history; full event sourcing unnecessary | QAS02/09; AC57–62/76 |
| SD-ADR-009 | Branch circular rotation, cursor advance on committed auto selection only | Fixed first bias, per-service or least-loaded higher complexity; pilot validate fairness | QAS16; AC09/10/42 |
| SD-ADR-010 | One atomic coordinated commitment boundary with serializable-equivalent guards | Separate channel calendars or compensation risk broken promises; physical choice deferred | QAS01/02/06/08/10/19; AC08/44/56/74/124/131 |
| SD-ADR-011 | Scoped operation identity and atomic effect/outcome; reconcile unknown | Blind retry duplicates effects; unbounded retention not promised | QAS19; AC68/74/76/124 |
| SD-ADR-012 | Versioned authoritative time/policy and separate actual facts | Client clocks or inferred progress unsafe; grace applicability separate founder/pilot decision | QAS05/06/07/08; AC45–52/77–84 |
| SD-ADR-013 | Protect current obligations in schedule edits and commercial changes | Auto cascading/replacement conflicts with BA; whole edit rejected if conflict | QAS04/10/11; AC44/53–56/117–124 |
All seven are candidate design decisions. SD-ADR-001–006 approved unchanged. ADR012 approves representation and strict boundary, not a retroactive grace policy. ADR009 explicitly proposes fine-detail scope/tie behavior; owner/pilot validation remains. No framework, DB, lock primitive, API path, or physical architecture authorized.
