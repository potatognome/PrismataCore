# KADD Change Request: Requirement Evidence Envelope

**Status:** Draft  
**Date Submitted:** 2026-11-29  
**Priority:** High  
**Submitted By:** KADD Execution Analysis

## Finding

Requirement records do not consistently include source ADR, linked risk, roadmap mapping, verification method, and acceptance evidence.

## Suggested Change

Add required fields to requirement records:

- `source-adr`
- `linked-risk-ids`
- `roadmap-item-ids`
- `verification-method`
- `acceptance-evidence`
- `implementation-owner`

## Impact

- Enables deterministic requirement traceability and auditability.
- Improves readiness for automated completion checks.

## Dependencies

- `canonical/kadd/3-planning/3-01-requirements.yaml`
- `canonical/kadd/2-architecture/2-04-decisions.yaml`
- `canonical/kadd/3-planning/3-02-risks.yaml`
- `canonical/kadd/3-planning/3-03-roadmap.yaml`
