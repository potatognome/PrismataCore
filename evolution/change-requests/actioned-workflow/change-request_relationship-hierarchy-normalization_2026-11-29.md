# KADD Change Request: Relationship Hierarchy Normalization

**Status:** Actioned  
**Actioned Date:** 2026-12-14  
**Date Approved:** 2026-12-14
**Date Submitted:** 2026-11-29  
**Priority:** Critical  
**Submitted By:** KADD Integrity & Cohesion Analysis

## Finding

`2-03-relationships.yaml` hierarchy still risks misclassification of peer relationship groups in graph/tooling workflows.

## Suggested Change

- Normalize all relationship groups as peer keys under their intended top-level sections.
- Add validation checks that fail on misnested relationship group keys.

## Impact

- Improves machine-readability and graph reliability.
- Reduces ambiguous cross-layer edge derivation.

## Dependencies

- `evolution/kadd/2-architecture/2-03-relationships.yaml`
- Relationship validator updates in canonical governance tooling.
